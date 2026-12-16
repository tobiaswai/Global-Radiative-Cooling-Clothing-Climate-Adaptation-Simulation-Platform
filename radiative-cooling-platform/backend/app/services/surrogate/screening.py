"""Surrogate screening of a material space with physics verification (Stage 15, ADR 0015).

1. Prepare sample days (weather, control run) for every requested city.
2. Anchored models: one physics anchor per day. Days outside the training
   domain are excluded from ranking and verification.
3. Predict every Sobol material on every in-domain day; aggregate with the
   same rule as compute_metrics (weighted mean, max for peaks).
4. Rank feasibility-first ("pessimistic": the unfavourable interval bound).
5. Physics-verify the top-k, a random audit set and the base garment.
Recommendations are taken from physics results only.
"""

from __future__ import annotations

import calendar
import math
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from time import perf_counter
from types import SimpleNamespace
from typing import get_args

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from app.schemas.optimization import (
    MAX_AGGREGATED_METRICS,
    METRIC_DIRECTIONS,
    CityAggregation,
    DecisionVariable,
    MetricName,
)
from app.schemas.surrogate import (
    DEFAULT_MAE_THRESHOLDS,
    ScreeningCandidate,
    ScreeningCreate,
    ScreeningEstimate,
    ScreeningResult,
    ScreeningTargetError,
    SurrogateDatasetCreate,
    TargetPrediction,
)
from app.services.optimization.evaluator import PreparedSample, SampleWindowSpec, prepare_samples
from app.services.optimization.objective import FEASIBILITY_TOLERANCE, constraint_scale, material_demand
from app.services.surrogate.anchors import anchor_material, base_parameters
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import evaluate_material
from app.services.surrogate.inference import sample_domain_violations
from app.services.surrogate.predictor import bundle_target_mode, is_anchored, predict_table, with_features
from app.services.surrogate.sampling import sample_materials

METRICS: tuple[str, ...] = get_args(MetricName)
MAX_AGGREGATED = MAX_AGGREGATED_METRICS
COOLING_TARGETS = frozenset(m for m, sense in METRIC_DIRECTIONS.items() if sense == "maximize")
AUDIT_WARNING_FACTOR = 1.5
BOUND_TOLERANCE = 1e-9
Triple = tuple[np.ndarray, np.ndarray, np.ndarray]
Progress = Callable[[int, str], None]


# --------------------------------------------------------------------------
# Validation helpers (also used by the API)
# --------------------------------------------------------------------------

def screening_variables(model_spec: SurrogateDatasetCreate,
                        overrides: Sequence[DecisionVariable] | None) -> list[DecisionVariable]:
    model_vars = {v.name: v for v in model_spec.variables}
    by_name = {v.name: v for v in overrides or []}
    unknown = sorted(set(by_name) - set(model_vars))
    if unknown:
        raise ValueError("not variables of the surrogate model: " + ", ".join(unknown))
    out = []
    for name, model_variable in model_vars.items():
        variable = by_name.get(name, model_variable)
        if (variable.lower < model_variable.lower - BOUND_TOLERANCE
                or variable.upper > model_variable.upper + BOUND_TOLERANCE):
            raise ValueError(
                f"{name}: screening range must lie inside the model range "
                f"[{model_variable.lower}, {model_variable.upper}]"
            )
        out.append(variable)
    return out


def required_metrics(request) -> set[str]:
    needed = {c.metric for c in request.constraints}
    if request.objective.metric != "material_demand":
        needed.add(request.objective.metric)
    return needed


def validate_metrics(request, targets: Sequence[str]) -> None:
    missing = sorted(required_metrics(request) - set(targets))
    if missing:
        raise ValueError("objective/constraint metrics are not surrogate targets: " + ", ".join(missing))


def screening_window(spec: SurrogateDatasetCreate, request: ScreeningCreate, city_id: str) -> SampleWindowSpec:
    return SampleWindowSpec(
        city_id=city_id, year=request.year, months=tuple(request.months),
        sample_days_per_month=request.sample_days_per_month,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes, person=spec.person,
        control_material=spec.control_material, environment_assumptions=spec.environment_assumptions,
        year_months=request.year_months,
    )


def _sampling_spec(spec: SurrogateDatasetCreate, request: ScreeningCreate, variables) -> SurrogateDatasetCreate:
    effective_strategy = request.sampling_strategy or spec.sampling_strategy
    return spec.model_copy(update={
        "variables": list(variables),
        "material_count": request.material_count,
        "seed": request.seed,
        "sampling_strategy": effective_strategy,
    })


def estimate_screening(request: ScreeningCreate, spec: SurrogateDatasetCreate, *, anchored: bool) -> ScreeningEstimate:
    variables = screening_variables(spec, request.variables)
    materials, rejected = sample_materials(_sampling_spec(spec, request, variables))
    per_city = sum(
        min(request.sample_days_per_month, calendar.monthrange(y, m)[1])
        for y, m in request.year_months
    )
    samples = per_city * len(request.city_ids)
    valid = len(materials)
    chosen = min(request.top_k, valid) + min(request.audit_count, max(0, valid - request.top_k)) + 1
    return ScreeningEstimate(
        sample_count=samples, valid_material_count=valid, rejected_material_count=rejected,
        prediction_rows=samples * (valid + 1),
        context_simulations=samples * (2 if anchored else 1),
        verification_simulations=samples * chosen if request.physics_verify else 0,
        full_physics_equivalent_simulations=samples * (valid + 2),
    )


# --------------------------------------------------------------------------
# Aggregation and ranking (pure; unit-tested)
# --------------------------------------------------------------------------

class Accumulator:
    """Weighted mean over sample days; max for peak metrics (same rule as compute_metrics)."""

    def __init__(self, metrics: Sequence[str], size: int) -> None:
        self.metrics = list(metrics)
        self.weight = 0.0
        self.values = {
            m: np.full((3, size), -np.inf) if m in MAX_AGGREGATED else np.zeros((3, size))
            for m in self.metrics
        }

    def add(self, weight: float, values: dict[str, Triple]) -> None:
        self.weight += float(weight)
        for m in self.metrics:
            stacked = np.vstack(values[m])
            if m in MAX_AGGREGATED:
                np.maximum(self.values[m], stacked, out=self.values[m])
            else:
                self.values[m] += float(weight) * stacked

    def result(self) -> dict[str, Triple]:
        if self.weight <= 0:
            raise ValueError("no sample was aggregated")
        out = {}
        for m, v in self.values.items():
            arr = v if m in MAX_AGGREGATED else v / self.weight
            out[m] = (arr[0], arr[1], arr[2])
        return out


def apply_aggregate_margins(
    triples: dict[str, Triple],
    margins: Mapping[str, float] | None,
) -> dict[str, Triple]:
    """Apply Stage 33 aggregate split-conformal margins to per-city aggregated triples."""
    if not margins:
        return triples
    out: dict[str, Triple] = {}
    for target, (point, lower, upper) in triples.items():
        if target in margins:
            m = float(margins[target])
            out[target] = (
                point,
                np.minimum(lower - m, point),
                np.maximum(upper + m, point),
            )
        else:
            out[target] = (point, lower, upper)
    return out


def aggregate_city_triples(
    per_city: Sequence[dict[str, Triple]],
    targets: Sequence[str],
    mode: CityAggregation = "mean",
) -> dict[str, Triple]:
    """Combine per-city aggregated triples using equal-city-weight mean or worst_case (ADR 0029/0030)."""
    if not per_city:
        raise ValueError("aggregate_city_triples requires at least one city")
    if len(per_city) == 1:
        return dict(per_city[0])

    out: dict[str, Triple] = {}
    for target in targets:
        stacked_point = np.vstack([c[target][0] for c in per_city])
        stacked_lower = np.vstack([c[target][1] for c in per_city])
        stacked_upper = np.vstack([c[target][2] for c in per_city])
        if mode == "worst_case":
            reducer = np.min if target in COOLING_TARGETS else np.max
        elif target in MAX_AGGREGATED:
            reducer = np.max
        else:
            reducer = np.mean
        out[target] = (
            reducer(stacked_point, axis=0),
            reducer(stacked_lower, axis=0),
            reducer(stacked_upper, axis=0),
        )
    return out


@dataclass
class Scores:
    feasible: np.ndarray
    violation: np.ndarray
    objective: np.ndarray
    sign: float
    demand: np.ndarray

    def order(self, indices: Sequence[int] | np.ndarray | None = None) -> np.ndarray:
        """Feasible first, then normalised violation, objective, material demand."""
        idx = np.arange(len(self.feasible)) if indices is None else np.asarray(indices, dtype=int)
        if idx.size == 0:
            return idx
        keys = (
            self.demand[idx],
            self.sign * self.objective[idx],
            np.where(self.feasible[idx], 0.0, self.violation[idx]),
            (~self.feasible[idx]).astype(int),
        )
        return idx[np.lexsort(keys)]


def _pick(values: dict[str, Triple], metric: str, worse_when_high: bool, rule: str) -> np.ndarray:
    point, lower, upper = values[metric]
    if rule == "point":
        return point
    return upper if worse_when_high else lower


def score(values: dict[str, Triple], request, parameters: Sequence[dict[str, float]],
          variables: Sequence[DecisionVariable], rule: str) -> Scores:
    n = len(parameters)
    violation = np.zeros(n)
    for constraint in request.constraints:
        value = _pick(values, constraint.metric, constraint.operator == "<=", rule)
        excess = value - constraint.threshold if constraint.operator == "<=" else constraint.threshold - value
        violation += np.maximum(0.0, excess) / constraint_scale(constraint)
    holder = SimpleNamespace(variables=list(variables))
    demand = np.asarray([material_demand(p, holder) for p in parameters], dtype=float)
    minimize = request.objective.sense == "minimize" or request.objective.metric == "material_demand"
    if request.objective.metric == "material_demand":
        objective = demand
    else:
        objective = _pick(values, request.objective.metric, minimize, rule)
    return Scores(
        feasible=violation <= FEASIBILITY_TOLERANCE, violation=violation,
        objective=np.asarray(objective, dtype=float), sign=1.0 if minimize else -1.0, demand=demand,
    )


def _spearman(x: Sequence[float], y: Sequence[float]) -> float | None:
    if len(x) < 3 or np.ptp(x) == 0 or np.ptp(y) == 0:
        return None
    value = float(spearmanr(x, y).statistic)
    return None if math.isnan(value) else round(value, 4)


def _errors(targets, predicted, physics, chosen, role) -> list[ScreeningTargetError]:
    js = [j for j, (_, r) in enumerate(chosen) if r == role]
    if not js or physics is None:
        return []
    positions = [chosen[j][0] for j in js]
    out = []
    for t in targets:
        y = physics[t][js]
        point, lower, upper = (a[positions] for a in predicted[t])
        error = np.abs(point - y)
        out.append(ScreeningTargetError(
            target=t, count=len(js), mae=round(float(error.mean()), 6),
            max_abs_error=round(float(error.max()), 6),
            interval_coverage=round(float(np.mean((y >= lower - 1e-9) & (y <= upper + 1e-9))), 4),
        ))
    return out


# --------------------------------------------------------------------------
# Orchestration
# --------------------------------------------------------------------------

@dataclass
class ScreeningInputs:
    request: ScreeningCreate
    bundle: dict
    model_id: str


async def run_screening(inputs: ScreeningInputs, *, progress: Progress = lambda p, s: None) -> ScreeningResult:
    started = perf_counter()
    request, bundle = inputs.request, inputs.bundle
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    targets = list(bundle["targets"])
    validate_metrics(request, targets)
    variables = screening_variables(spec, request.variables)
    anchored = is_anchored(bundle)
    anchor = anchor_material(spec)
    warnings: list[str] = []

    # 1. sample days -----------------------------------------------------------
    samples: list[tuple[str, PreparedSample]] = []
    skipped: list[dict] = []
    payloads: dict[str, str | None] = {}
    for position, city_id in enumerate(request.city_ids):
        progress(2 + round(18 * position / len(request.city_ids)), f"preparing_{city_id}")
        report = await prepare_samples(screening_window(spec, request, city_id), require_samples=False)
        skipped.extend({**item, "city_id": city_id} for item in report.skipped)
        payloads.update({f"{city_id}-{month}": sha for month, sha in report.weather_payload_sha256.items()})
        samples.extend((city_id, sample) for sample in report.samples)
    if not samples:
        raise RuntimeError("No usable sample day: every sample failed weather validation")

    # 2. weather features, anchors, domain -------------------------------------
    context_runs = len(samples)  # one control simulation per sample day
    contexts: list[tuple[str, PreparedSample, dict[str, float]]] = []
    for city_id, sample in samples:
        values = weather_features(sample.interpolator, spec.duration_minutes)
        if anchored:
            values.update(anchor_context_values(sample, spec, bundle, anchor))
            context_runs += 1
        violations = sample_domain_violations(bundle, values)
        if violations:
            skipped.append({
                "city_id": city_id, "sample_date_local": sample.start_time_local.isoformat(),
                "reason_code": "SURROGATE_OUT_OF_DOMAIN",
                "message": "outside the training range: " + ", ".join(violations),
            })
            continue
        contexts.append((city_id, sample, values))
    if not contexts:
        raise RuntimeError("every sample day lies outside the surrogate training domain")

    # 3. materials and prediction ------------------------------------------------
    sampling_spec = _sampling_spec(spec, request, variables)
    materials, rejected = sample_materials(sampling_spec)
    if not materials:
        raise RuntimeError("every sampled material is physically impossible")
    entries = [(m.index, m.parameters, m.material) for m in materials] + [(-1, base_parameters(spec), anchor)]
    n = len(materials)
    base_position = n
    material_table = pd.DataFrame([{"material_index": i, **p} for i, p, _ in entries])
    quantities = pd.DataFrame([{"material_index": i, **material_quantities(mat)} for i, _, mat in entries])

    active_cities = list(dict.fromkeys(cid for cid, _, _ in contexts))
    multi_city = len(active_cities) > 1
    aggregate_margins = {k: float(v) for k, v in (bundle.get("aggregate_margins") or {}).items()}
    interval_calibrated = bool(aggregate_margins)
    city_surrogate_results: dict[str, dict[str, Triple]] | None = None
    clock = perf_counter()
    if not multi_city:
        accumulator = Accumulator(targets, len(entries))
        for k, (_, sample, values) in enumerate(contexts):
            progress(20 + round(30 * k / len(contexts)), "surrogate_prediction")
            table = with_features(bundle, spec, material_table.assign(**values), quantities)
            accumulator.add(sample.weight_days, predict_table(bundle, table))
        predicted = apply_aggregate_margins(accumulator.result(), aggregate_margins)
    else:
        by_city = {cid: Accumulator(targets, len(entries)) for cid in active_cities}
        for k, (cid, sample, values) in enumerate(contexts):
            progress(20 + round(30 * k / len(contexts)), "surrogate_prediction")
            table = with_features(bundle, spec, material_table.assign(**values), quantities)
            by_city[cid].add(sample.weight_days, predict_table(bundle, table))
        city_surrogate_results = {
            cid: apply_aggregate_margins(by_city[cid].result(), aggregate_margins)
            for cid in active_cities
        }
        predicted = aggregate_city_triples(
            [city_surrogate_results[cid] for cid in active_cities],
            targets,
            mode=request.city_aggregation,
        )
    prediction_seconds = perf_counter() - clock

    # 4. ranking -------------------------------------------------------------------
    parameters = [p for _, p, _ in entries]
    scores = score(predicted, request, parameters, variables, request.ranking)
    order = scores.order(np.arange(n))
    surrogate_rank = np.zeros(len(entries), dtype=int)
    surrogate_rank[order] = np.arange(1, n + 1)
    top = order[: request.top_k]
    remaining = order[request.top_k:]
    rng = np.random.default_rng(request.seed + 1)
    audit = (rng.choice(remaining, size=min(request.audit_count, len(remaining)), replace=False)
             if len(remaining) and request.audit_count else np.array([], dtype=int))
    chosen = ([(int(i), "top") for i in top] + [(int(i), "audit") for i in sorted(audit)]
              + [(base_position, "base")])

    # 5. physics verification --------------------------------------------------------
    physics: dict[str, np.ndarray] | None = None
    city_physics_results: dict[str, dict[str, Triple]] | None = None
    physics_scores: Scores | None = None
    physics_rank: dict[int, int] = {}
    verification_runs = 0
    physics_seconds = 0.0
    top_k_spearman: float | None = None
    top1_confirmed: bool | None = None
    if request.physics_verify:
        clock = perf_counter()
        if not multi_city:
            physics_accumulator = Accumulator(METRICS, len(chosen))
            for k, (_, sample, _) in enumerate(contexts):
                progress(50 + round(45 * k / len(contexts)), "physics_verification")
                arrays = {m: np.empty(len(chosen)) for m in METRICS}
                for j, (position, _) in enumerate(chosen):
                    metrics = evaluate_material(sample, entries[position][2], spec)
                    for m in METRICS:
                        arrays[m][j] = float(getattr(metrics, m))
                physics_accumulator.add(sample.weight_days, {m: (a, a, a) for m, a in arrays.items()})
                verification_runs += len(chosen)
            physics = {m: v[0] for m, v in physics_accumulator.result().items()}
        else:
            phys_by_city = {cid: Accumulator(METRICS, len(chosen)) for cid in active_cities}
            for k, (cid, sample, _) in enumerate(contexts):
                progress(50 + round(45 * k / len(contexts)), "physics_verification")
                arrays = {m: np.empty(len(chosen)) for m in METRICS}
                for j, (position, _) in enumerate(chosen):
                    metrics = evaluate_material(sample, entries[position][2], spec)
                    for m in METRICS:
                        arrays[m][j] = float(getattr(metrics, m))
                phys_by_city[cid].add(sample.weight_days, {m: (a, a, a) for m, a in arrays.items()})
                verification_runs += len(chosen)
            city_physics_results = {cid: phys_by_city[cid].result() for cid in active_cities}
            combined_phys = aggregate_city_triples(
                [city_physics_results[cid] for cid in active_cities],
                METRICS,
                mode=request.city_aggregation,
            )
            physics = {m: v[0] for m, v in combined_phys.items()}
        physics_seconds = perf_counter() - clock

        chosen_parameters = [entries[p][1] for p, _ in chosen]
        physics_scores = score({m: (v, v, v) for m, v in physics.items()}, request,
                               chosen_parameters, variables, "point")
        verified = [j for j, (_, role) in enumerate(chosen) if role != "base"]
        physics_rank = {int(j): r + 1 for r, j in enumerate(physics_scores.order(verified))}
        top_js = [j for j, (_, role) in enumerate(chosen) if role == "top"]
        top_order = physics_scores.order(top_js)
        within = {int(j): r + 1 for r, j in enumerate(top_order)}
        top_k_spearman = _spearman([surrogate_rank[chosen[j][0]] for j in top_js], [within[j] for j in top_js])
        top1_confirmed = bool(top_js) and int(top_order[0]) == top_js[0]

    # 6. assemble ---------------------------------------------------------------------
    def prediction_of(position: int) -> dict[str, TargetPrediction]:
        return {t: TargetPrediction(value=round(float(predicted[t][0][position]), 6),
                                    lower=round(float(predicted[t][1][position]), 6),
                                    upper=round(float(predicted[t][2][position]), 6)) for t in targets}

    candidates: list[ScreeningCandidate] = []
    for j, (position, role) in enumerate(chosen):
        phys = None if physics is None else {m: round(float(physics[m][j]), 6) for m in METRICS}
        inside = None if phys is None else {
            t: bool(predicted[t][1][position] - 1e-9 <= phys[t] <= predicted[t][2][position] + 1e-9)
            for t in targets
        }
        per_city_surr = (
            None
            if city_surrogate_results is None
            else {
                cid: {t: round(float(city_surrogate_results[cid][t][0][position]), 6) for t in targets}
                for cid in active_cities
            }
        )
        per_city_phys = (
            None
            if city_physics_results is None
            else {
                cid: {m: round(float(city_physics_results[cid][m][0][j]), 6) for m in METRICS}
                for cid in active_cities
            }
        )
        candidates.append(ScreeningCandidate(
            material_index=entries[position][0], role=role,
            parameters={k: round(float(v), 6) for k, v in entries[position][1].items()},
            surrogate_rank=None if role == "base" else int(surrogate_rank[position]),
            surrogate=prediction_of(position),
            surrogate_feasible=bool(scores.feasible[position]),
            surrogate_objective=round(float(scores.objective[position]), 6),
            physics=phys,
            physics_feasible=None if physics_scores is None else bool(physics_scores.feasible[j]),
            physics_rank=physics_rank.get(j),
            inside_interval=inside,
            per_city_surrogate=per_city_surr,
            per_city_physics=per_city_phys,
        ))
    recommended = next((c for c in candidates if c.physics_rank == 1), None)
    top_errors = _errors(targets, predicted, physics, chosen, "top")
    audit_errors = _errors(targets, predicted, physics, chosen, "audit")

    untrained = sorted(set(request.city_ids) - set(bundle["training_cities"]))
    if untrained:
        warnings.append("cities not in the training set (generalisation only tested by leave-one-city): "
                        + ", ".join(untrained))
    out_of_domain = sum(1 for s in skipped if s["reason_code"] == "SURROGATE_OUT_OF_DOMAIN")
    if out_of_domain:
        warnings.append(f"{out_of_domain} sample day(s) outside the training domain were excluded "
                        "from ranking and verification")
    thresholds = {**DEFAULT_MAE_THRESHOLDS, **bundle.get("training", {}).get("mae_thresholds", {})}
    used = required_metrics(request)
    for error in audit_errors:
        if error.target in used and error.mae > AUDIT_WARNING_FACTOR * thresholds.get(error.target, math.inf):
            warnings.append(f"audit MAE of {error.target} ({error.mae:.4g}) exceeds "
                            f"{AUDIT_WARNING_FACTOR}x its threshold; the surrogate ranking is not reliable here")
    if top1_confirmed is False:
        warnings.append("the surrogate's rank-1 material is not the physics best within the top-k")
    if not request.physics_verify:
        warnings.append("no physics verification: results are surrogate-only and must not be reported")
    if not interval_calibrated:
        warnings.append("aggregated intervals are weighted means (max for peak metrics) of per-sample "
                        "intervals; they are not calibrated intervals of the aggregate")

    return ScreeningResult(
        model_id=inputs.model_id, model_version=bundle["model_version"],
        parameter_fingerprint=bundle["parameter_fingerprint"], target_mode=bundle_target_mode(bundle),
        ranking=request.ranking, objective=request.objective, constraints=request.constraints,
        sample_count=len(samples), in_domain_sample_count=len(contexts), skipped_samples=skipped,
        material_count=request.material_count, valid_material_count=n, rejected_material_count=rejected,
        surrogate_feasible_count=int(scores.feasible[:n].sum()),
        prediction_seconds=round(prediction_seconds, 3), physics_seconds=round(physics_seconds, 3),
        context_simulations=context_runs, verification_simulations=verification_runs,
        full_physics_equivalent_simulations=len(contexts) * (n + 2),
        candidates=candidates, top_k_spearman=top_k_spearman, top1_confirmed=top1_confirmed,
        recommended=recommended, top_errors=top_errors, audit_errors=audit_errors,
        weather_payload_sha256=payloads, warnings=warnings,
        elapsed_seconds=round(perf_counter() - started, 3),
        city_aggregation=request.city_aggregation,
        sampling_strategy=sampling_spec.sampling_strategy,
        interval_calibrated=interval_calibrated,
    )