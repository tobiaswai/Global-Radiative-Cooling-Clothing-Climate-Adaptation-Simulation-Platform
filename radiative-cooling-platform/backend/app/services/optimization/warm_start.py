"""Surrogate-proposed initial population for differential evolution (Stage 15, ADR 0015).

Every member is still evaluated by the physics engine. The surrogate only
decides where the search starts, so reported results remain physics results.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any

import numpy as np
import pandas as pd
from scipy.stats import qmc

from app.schemas.assumption_variant import AssumptionVariant, resolve_variant_context
from app.schemas.optimization import CityAggregation, OptimizationCreate
from app.schemas.provenance import MATERIAL_PHYSICAL_FIELD_ORDER
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.objective import ObjectiveFunction
from app.services.optimization.search_space import build_search_space
from app.services.optimization.variables import variable_value
from app.services.surrogate.anchors import anchor_material
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.inference import sample_domain_violations
from app.services.surrogate.predictor import is_anchored, predict_table, with_features
from app.services.surrogate.sampling import scale_optical_simplex_unit
from app.services.surrogate.screening import Accumulator, aggregate_city_triples, required_metrics

MATCHED_FIELDS = (
    "local_start_hour",
    "duration_minutes",
    "output_interval_minutes",
    "skin_threshold_c",
    "core_threshold_c",
    "comfort_band_lower_set_c",
    "comfort_band_upper_set_c",
)
BOUND_TOLERANCE = 1e-9
MIN_POPULATION = 5  # scipy requires at least 5 rows in an init array


def _physical(material) -> dict:
    return {f: getattr(material, f) for f in MATERIAL_PHYSICAL_FIELD_ORDER}


def compatibility_issues(model_spec: SurrogateDatasetCreate, targets: Sequence[str],
                         request: OptimizationCreate) -> list[str]:
    """Empty list = the model's context covers the optimization request."""
    issues: list[str] = []
    for name in MATCHED_FIELDS:
        model_value, request_value = getattr(model_spec, name), getattr(request, name)
        if model_value != request_value:
            issues.append(f"{name}: model {model_value} vs request {request_value}")
    if model_spec.person.model_dump(mode="json") != request.person.model_dump(mode="json"):
        issues.append("person differs from the model context")
    if _physical(model_spec.control_material) != _physical(request.control_material):
        issues.append("control_material differs from the model context")
    if _physical(model_spec.base_material) != _physical(request.base_material):
        issues.append("base_material differs from the model context")
    model_source = model_spec.environment_assumptions.weather_source
    request_source = request.environment_assumptions.weather_source
    if model_source != request_source:  # Stage 22 (ADR 0022): named explicitly
        issues.append(f"weather_source: model {model_source} vs request {request_source}")
    if (model_spec.environment_assumptions.model_dump(mode="json", exclude={"weather_source"})
            != request.environment_assumptions.model_dump(mode="json", exclude={"weather_source"})):
        issues.append("environment_assumptions differ from the model context")

    model_vars = {v.name: v for v in model_spec.variables}
    for variable in request.variables:
        model_variable = model_vars.get(variable.name)
        if model_variable is None:
            issues.append(f"{variable.name} is not a variable of the surrogate model")
        elif (variable.lower < model_variable.lower - BOUND_TOLERANCE
              or variable.upper > model_variable.upper + BOUND_TOLERANCE):
            issues.append(f"{variable.name}: range [{variable.lower}, {variable.upper}] exceeds the model "
                          f"range [{model_variable.lower}, {model_variable.upper}]")
    for name in set(model_vars) - {v.name for v in request.variables}:
        value = variable_value(request.base_material, name)
        mv = model_vars[name]
        if value < mv.lower - BOUND_TOLERANCE or value > mv.upper + BOUND_TOLERANCE:
            issues.append(f"fixed {name} = {value:g} lies outside the model range [{mv.lower}, {mv.upper}]")

    missing = sorted(required_metrics(request) - set(targets))
    if missing:
        issues.append("objective/constraint metrics are not surrogate targets: " + ", ".join(missing))
    return issues


def variant_optimization_request(
    request: OptimizationCreate,
    variant: AssumptionVariant,
) -> OptimizationCreate:
    """Project one AssumptionVariant into an equivalent single-context OptimizationCreate."""
    v_env, v_person = resolve_variant_context(
        request.environment_assumptions,
        request.person,
        variant,
    )
    return request.model_copy(
        update={
            "environment_assumptions": v_env,
            "person": v_person,
            "assumption_variants": None,
            "variant_surrogate_model_ids": None,
            "initialization": "latinhypercube",
            "search_mode": "physics",
            "surrogate_model_id": None,
        }
    )


def _engine(kind, d: int, seed: int):
    try:  # SciPy >= 1.15
        return kind(d=d, rng=np.random.default_rng(seed))
    except TypeError:
        return kind(d=d, seed=seed)


def population_size(request: OptimizationCreate) -> int:
    return max(MIN_POPULATION, request.population_multiplier * len(request.variables))


def mix_population(ranked: np.ndarray, lower: np.ndarray, upper: np.ndarray, size: int,
                   fraction: float, seed: int | None) -> np.ndarray:
    """Top-ranked surrogate points first, the rest Latin hypercube for diversity."""
    take = min(len(ranked), max(1, round(fraction * size)), size)
    parts = [np.asarray(ranked[:take], dtype=float)]
    rest = size - take
    if rest > 0:
        unit = _engine(qmc.LatinHypercube, len(lower), (seed or 0) + 7).random(rest)
        parts.append(qmc.scale(unit, lower, upper))
    return np.vstack(parts)


@dataclass
class WarmStart:
    population: np.ndarray | None
    report: dict


def _fallback(report: dict, reason: str) -> WarmStart:
    report["strategy"] = "latinhypercube"
    report["warnings"].append(f"surrogate initialization unavailable, fell back to Latin hypercube: {reason}")
    return WarmStart(None, report)


def _sample_candidates(
    request: OptimizationCreate,
    evaluator: MaterialEvaluator,
) -> tuple[Any, int, list[tuple[np.ndarray, dict[str, float], Any]]]:
    space = build_search_space(request)
    names = space.names
    exponent = int(math.log2(request.surrogate_candidate_count))
    unit = _engine(qmc.Sobol, len(names), request.seed or 0).random_base2(m=exponent)
    has_transmittance_simplex = any(
        n in {"infrared_transmittance", "solar_transmittance"} for n in names
    )
    if has_transmittance_simplex:
        points = np.clip(
            scale_optical_simplex_unit(unit, request.variables, request.base_material),
            space.lower,
            space.upper,
        )
    else:
        points = qmc.scale(unit, space.lower, space.upper)
    candidates: list[tuple[np.ndarray, dict[str, float], Any]] = []
    for x in points:
        parameters = {n: float(v) for n, v in zip(names, x)}
        material = evaluator.material_for(parameters)
        if material is not None:
            candidates.append((np.asarray(x, dtype=float), parameters, material))
    return space, int(len(points)), candidates


def _predict_candidates(
    samples: Sequence[PreparedSample],
    candidates: Sequence[tuple[np.ndarray, dict[str, float], Any]],
    bundle: dict,
    *,
    targets: Sequence[str],
    city_aggregation: CityAggregation,
) -> tuple[dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]] | None, int, int, int]:
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    target_list = list(targets)
    # Model variables that the optimization does not vary take the value of the
    # actual candidate garment (e.g. a uniform garment has eps_g == eps), not the
    # model's base value, so the surrogate sees the garment physics will simulate.
    material_table = pd.DataFrame([
        {"material_index": i, **{n: variable_value(m, n) for n in spec.variable_names}}
        for i, (_, _, m) in enumerate(candidates)
    ])
    quantities = pd.DataFrame([
        {"material_index": i, **material_quantities(m)}
        for i, (_, _, m) in enumerate(candidates)
    ])

    anchored = is_anchored(bundle)
    anchor = anchor_material(spec) if anchored else None
    city_order = list(dict.fromkeys(s.city_id for s in samples if s.city_id))
    multi_city = len(city_order) > 1
    accumulator = None if multi_city else Accumulator(target_list, len(candidates))
    by_city = {cid: Accumulator(target_list, len(candidates)) for cid in city_order} if multi_city else {}
    in_domain = out_of_domain = anchor_runs = 0
    for sample in samples:
        values = weather_features(sample.interpolator, spec.duration_minutes)
        if anchored:
            values.update(anchor_context_values(sample, spec, bundle, anchor))
            anchor_runs += 1
        if sample_domain_violations(bundle, values):
            out_of_domain += 1
            continue
        in_domain += 1
        table = with_features(bundle, spec, material_table.assign(**values), quantities)
        raw_preds = predict_table(bundle, table)
        subset_preds = {t: raw_preds[t] for t in target_list}
        if multi_city:
            by_city[sample.city_id].add(sample.weight_days, subset_preds)
        else:
            assert accumulator is not None
            accumulator.add(sample.weight_days, subset_preds)

    if in_domain == 0:
        return None, 0, out_of_domain, anchor_runs
    if multi_city:
        active_city_results = [by_city[cid].result() for cid in city_order if by_city[cid].weight > 0]
        predicted = aggregate_city_triples(active_city_results, target_list, mode=city_aggregation)
    else:
        assert accumulator is not None
        predicted = accumulator.result()
    return predicted, in_domain, out_of_domain, anchor_runs


def _rank_and_populate(
    request: OptimizationCreate,
    space: Any,
    candidates: Sequence[tuple[np.ndarray, dict[str, float], Any]],
    predicted: Mapping[str, tuple[np.ndarray, np.ndarray, np.ndarray]],
    targets: Sequence[str],
    report: dict,
) -> WarmStart:
    objective = ObjectiveFunction(request)  # reference only shifts the score; ranking is unchanged
    scores = np.empty(len(candidates))
    for i, (_, parameters, _) in enumerate(candidates):
        metrics = SimpleNamespace(**{t: float(predicted[t][0][i]) for t in targets})
        scores[i] = objective(metrics, parameters)
    order = np.argsort(scores, kind="stable")
    ranked = np.vstack([candidates[i][0] for i in order])

    size = population_size(request)
    population = mix_population(
        ranked, space.lower, space.upper, size, request.surrogate_init_fraction, request.seed
    )
    best = int(order[0])
    surrogate_count = int(min(len(ranked), max(1, round(request.surrogate_init_fraction * size)), size))
    report.update(
        population_size=size,
        surrogate_members=surrogate_count,
        lhs_members=int(size - surrogate_count),
        predicted_best={
            "parameters": {k: round(v, 6) for k, v in candidates[best][1].items()},
            "predicted": {t: round(float(predicted[t][0][best]), 6) for t in targets},
        },
        predicted_best_physics=None,
    )
    return WarmStart(population, report)


def build_warm_start(request: OptimizationCreate, evaluator: MaterialEvaluator,
                     samples: Sequence[PreparedSample], bundle: dict, model_id: str) -> WarmStart:
    targets = list(bundle["targets"])
    report: dict = {"strategy": "surrogate", "requested": "surrogate", "model_id": model_id, "warnings": []}
    space, total_scored, candidates = _sample_candidates(request, evaluator)
    report["candidates_scored"] = total_scored
    report["valid_candidates"] = len(candidates)
    if not candidates:
        return _fallback(report, "every surrogate candidate is physically impossible")

    predicted, in_domain, out_of_domain, anchor_runs = _predict_candidates(
        samples,
        candidates,
        bundle,
        targets=targets,
        city_aggregation=request.city_aggregation,
    )
    report.update(
        in_domain_samples=in_domain,
        out_of_domain_samples=out_of_domain,
        anchor_simulations=anchor_runs,
    )
    if predicted is None or in_domain == 0:
        return _fallback(report, "no sample day lies inside the surrogate training domain")
    if out_of_domain:
        report["warnings"].append(
            f"{out_of_domain} sample day(s) outside the surrogate domain were "
            "ignored when ranking initial candidates"
        )
    return _rank_and_populate(request, space, candidates, predicted, targets, report)


def build_variant_warm_start(
    request: OptimizationCreate,
    evaluator: MaterialEvaluator,
    samples: Sequence[PreparedSample],
    bundles_by_variant: Mapping[str, tuple[str, dict]],
) -> WarmStart:
    """Multi-variant surrogate warm-start across assumption_variants (Stage 35, ADR 0035)."""
    variants = list(request.assumption_variants or [])
    if not variants:
        raise ValueError("build_variant_warm_start requires assumption_variants")
    variant_model_ids = {v.key: bundles_by_variant[v.key][0] for v in variants if v.key in bundles_by_variant}
    primary_model_id = next(iter(variant_model_ids.values()), None)
    report: dict = {
        "strategy": "surrogate",
        "requested": "surrogate",
        "model_id": primary_model_id,
        "variant_model_ids": variant_model_ids,
        "per_variant": {},
        "warnings": [],
    }
    space, total_scored, candidates = _sample_candidates(request, evaluator)
    report["candidates_scored"] = total_scored
    report["valid_candidates"] = len(candidates)
    if not candidates:
        return _fallback(report, "every surrogate candidate is physically impossible")

    first_bundle = bundles_by_variant[variants[0].key][1]
    common_targets = [
        t
        for t in first_bundle["targets"]
        if all(t in bundles_by_variant[v.key][1]["targets"] for v in variants)
    ]
    missing = sorted(required_metrics(request) - set(common_targets))
    if missing:
        return _fallback(report, "variant models do not share required targets: " + ", ".join(missing))

    variant_triples: list[dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]]] = []
    total_in = total_out = total_anchors = 0
    for variant in variants:
        v_model_id, v_bundle = bundles_by_variant[variant.key]
        v_samples = [s for s in samples if s.variant_key == variant.key]
        predicted_v, in_dom, out_dom, anchor_runs = _predict_candidates(
            v_samples,
            candidates,
            v_bundle,
            targets=common_targets,
            city_aggregation=request.city_aggregation,
        )
        report["per_variant"][variant.key] = {
            "model_id": v_model_id,
            "in_domain_samples": in_dom,
            "out_of_domain_samples": out_dom,
            "anchor_simulations": anchor_runs,
        }
        total_in += in_dom
        total_out += out_dom
        total_anchors += anchor_runs
        if predicted_v is None or in_dom == 0:
            report.update(
                in_domain_samples=total_in,
                out_of_domain_samples=total_out,
                anchor_simulations=total_anchors,
            )
            return _fallback(
                report,
                f"variant '{variant.key}' had no sample day inside its surrogate training domain",
            )
        if out_dom:
            report["warnings"].append(
                f"variant '{variant.key}': {out_dom} sample day(s) outside the surrogate domain were ignored"
            )
        variant_triples.append(predicted_v)

    report.update(
        in_domain_samples=total_in,
        out_of_domain_samples=total_out,
        anchor_simulations=total_anchors,
    )
    combined = aggregate_city_triples(
        variant_triples,
        common_targets,
        mode=request.assumption_aggregation,
    )
    return _rank_and_populate(request, space, candidates, combined, common_targets, report)