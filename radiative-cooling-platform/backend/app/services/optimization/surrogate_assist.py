"""Surrogate-assisted inverse design (Stage 21, ADR 0021)."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass, replace

import numpy as np
import pandas as pd
from scipy.optimize import differential_evolution
from scipy.stats import qmc

from app.schemas.optimization import (
    CityAggregation,
    EvaluationMetrics,
    GenerationRecord,
    OptimizationCreate,
    SurrogateAssistSpec,
    SurrogateRoundRecord,
    SurrogateSearchReport,
)
from app.schemas.surrogate import DEFAULT_MAE_THRESHOLDS, SurrogateDatasetCreate
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.objective import (
    FEASIBILITY_TOLERANCE,
    INFEASIBLE_OFFSET,
    INVALID_OBJECTIVE,
    ObjectiveFunction,
    constraint_scale,
    is_feasible,
    material_demand,
    objective_value,
)
from app.services.optimization.requirement_map import map_metric
from app.services.optimization.runner import DifferentialEvolutionOutcome, run_differential_evolution
from app.services.optimization.search_space import SearchSpace
from app.services.optimization.service import physics_de_budget
from app.services.optimization.variables import variable_value
from app.services.surrogate.anchors import anchor_material
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.inference import sample_domain_violations
from app.services.surrogate.predictor import bundle_target_mode, is_anchored, predict_table, with_features
from app.services.surrogate.screening import MAX_AGGREGATED, Accumulator

Triple = tuple[np.ndarray, np.ndarray, np.ndarray]
Tick = Callable[[], None]

SHRINK_RATIO = 0.25
EXPAND_RATIO = 0.75
SHRINK_FACTOR = 0.5
EXPAND_FACTOR = 2.0
EDGE_FRACTION = 0.2
MIN_SEPARATION_FRACTION = 0.1
PRIOR_WEIGHT = 0.5
IMPROVEMENT_TOLERANCE = 1e-9
UNRELIABLE_ROUNDS = 2
MIN_POPULATION = 5
SHARE_TOLERANCE = 1e-12
STOP_REASONS = (
    "max_rounds",
    "physics_budget",
    "no_new_candidate",
    "trust_region_converged",
    "stalled",
    "surrogate_unreliable",
    "no_physics_start_point",
)


def to_unit(x, lower: np.ndarray, upper: np.ndarray) -> np.ndarray:
    return (np.asarray(x, dtype=float) - lower) / (upper - lower)


def from_unit(u, lower: np.ndarray, upper: np.ndarray) -> np.ndarray:
    return lower + np.asarray(u, dtype=float) * (upper - lower)


def trust_box(center, radius: float) -> tuple[np.ndarray, np.ndarray]:
    c = np.clip(np.asarray(center, dtype=float), 0.0, 1.0)
    return np.maximum(0.0, c - radius), np.minimum(1.0, c + radius)


def update_radius(radius: float, ratio: float | None, on_edge: bool, *, maximum: float = 1.0) -> float:
    if ratio is None or ratio < SHRINK_RATIO:
        return radius * SHRINK_FACTOR
    if ratio > EXPAND_RATIO and on_edge:
        return min(radius * EXPAND_FACTOR, maximum)
    return radius


def select_infill(points: np.ndarray, scores: np.ndarray, count: int, *, min_distance: float,
                  exclude: np.ndarray | None = None) -> list[int]:
    taken: list[np.ndarray] = [] if exclude is None else [row for row in np.atleast_2d(exclude)]
    chosen: list[int] = []
    for i in np.argsort(scores, kind="stable"):
        if not np.isfinite(scores[i]) or scores[i] >= INVALID_OBJECTIVE:
            break
        if any(np.linalg.norm(points[i] - q) < min_distance for q in taken):
            continue
        chosen.append(int(i))
        taken.append(points[i])
        if len(chosen) >= count:
            break
    return chosen


def kernel_correction(points: np.ndarray, archive: np.ndarray, residuals: np.ndarray, *,
                      length: float, prior_weight: float = PRIOR_WEIGHT) -> np.ndarray:
    points = np.atleast_2d(points)
    residuals = np.asarray(residuals, dtype=float)
    if residuals.ndim == 1:
        residuals = residuals[:, None]
    archive = np.asarray(archive, dtype=float)
    if archive.size == 0:
        return np.zeros((len(points), residuals.shape[1]))
    d2 = ((points[:, None, :] - archive[None, :, :]) ** 2).sum(axis=-1)
    weights = np.exp(-0.5 * d2 / max(length, 1e-6) ** 2)
    return (weights @ np.nan_to_num(residuals)) / (prior_weight + weights.sum(axis=1, keepdims=True))


def surrogate_scores(predicted: dict[str, Triple], request: OptimizationCreate, objective: ObjectiveFunction,
                     parameters: Sequence[dict[str, float]], rule: str) -> np.ndarray:
    size = len(parameters)
    violation = np.zeros(size)
    for constraint in request.constraints:
        point, lower, upper = predicted[constraint.metric]
        value = point if rule == "point" else (
            upper if constraint.operator == "<=" else lower
        )
        excess = value - constraint.threshold if constraint.operator == "<=" else constraint.threshold - value
        violation += np.maximum(0.0, excess) / constraint_scale(constraint)
    demand = np.asarray([material_demand(p, request) for p in parameters], dtype=float)
    if request.objective.metric == "material_demand":
        value = demand
    else:
        value = np.asarray(predicted[request.objective.metric][0], dtype=float)
    score = objective.sign * (value - objective.reference) / objective.scale + objective.demand_weight * demand
    score = np.minimum(score, INFEASIBLE_OFFSET - 1.0)
    return np.where(violation > FEASIBILITY_TOLERANCE, INFEASIBLE_OFFSET + violation, score)


def _lhs(dimension: int, size: int, seed: int) -> np.ndarray:
    try:
        engine = qmc.LatinHypercube(d=dimension, rng=np.random.default_rng(seed))
    except TypeError:
        engine = qmc.LatinHypercube(d=dimension, seed=seed)
    return engine.random(size)


@dataclass(frozen=True)
class DayContext:
    weight: float
    values: dict[str, float]
    city_id: str = ""


COOLING_TARGETS = frozenset({"mean_skin_cooling_c", "mean_core_cooling_c", "mean_set_cooling_c"})


def aggregate_city_triples(
    per_city: Sequence[dict[str, Triple]],
    targets: Sequence[str],
    mode: CityAggregation = "mean",
) -> dict[str, Triple]:
    """Combine per-city aggregated surrogate triples using the same rule as aggregate_city_metrics."""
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


class SurrogateMetricModel:
    """Aggregated surrogate metrics of candidate garments over in-domain sample days."""

    def __init__(
        self,
        bundle: dict,
        evaluator: MaterialEvaluator,
        days: Sequence[DayContext],
        *,
        city_aggregation: CityAggregation = "mean",
    ) -> None:
        self.bundle = bundle
        self.spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
        self.targets = list(bundle["targets"])
        self.evaluator = evaluator
        self.days = list(days)
        self.city_aggregation: CityAggregation = city_aggregation
        self.prediction_rows = 0

    def predict(self, points: np.ndarray) -> tuple[np.ndarray, dict[str, Triple]]:
        points = np.atleast_2d(np.asarray(points, dtype=float))
        size = len(points)
        valid = np.zeros(size, dtype=bool)
        rows: list[dict] = []
        quantities: list[dict] = []
        for i, x in enumerate(points):
            material = self.evaluator.material_for(self.evaluator.parameters(x))
            if material is None:
                continue
            valid[i] = True
            k = len(rows)
            rows.append({"material_index": k,
                         **{n: variable_value(material, n) for n in self.spec.variable_names}})
            quantities.append({"material_index": k, **material_quantities(material)})

        out = {t: (np.full(size, np.nan), np.full(size, np.nan), np.full(size, np.nan))
               for t in self.targets}
        if not rows:
            return valid, out
        table = pd.DataFrame(rows)
        quantity_table = pd.DataFrame(quantities)
        city_order = list(dict.fromkeys(day.city_id for day in self.days if day.city_id))
        if len(city_order) <= 1:
            accumulator = Accumulator(self.targets, len(rows))
            for day in self.days:
                frame = with_features(self.bundle, self.spec, table.assign(**day.values), quantity_table)
                accumulator.add(day.weight, predict_table(self.bundle, frame))
            combined = accumulator.result()
        else:
            by_city = {cid: Accumulator(self.targets, len(rows)) for cid in city_order}
            for day in self.days:
                frame = with_features(self.bundle, self.spec, table.assign(**day.values), quantity_table)
                by_city[day.city_id].add(day.weight, predict_table(self.bundle, frame))
            combined = aggregate_city_triples(
                [by_city[cid].result() for cid in city_order],
                self.targets,
                mode=self.city_aggregation,
            )
        self.prediction_rows += len(rows) * len(self.days)
        index = np.flatnonzero(valid)
        for target, triple in combined.items():
            for full, part in zip(out[target], triple):
                full[index] = part
        return valid, out


@dataclass
class ArchivePoint:
    unit: np.ndarray
    parameters: dict[str, float]
    metrics: EvaluationMetrics
    score: float
    residual: np.ndarray


class AssistedSearch:
    def __init__(self, model: SurrogateMetricModel, spec: SurrogateAssistSpec,
                 report: SurrogateSearchReport, *, monitor_threshold: float | None,
                 tick: Tick | None = None) -> None:
        self.model = model
        self.spec = spec
        self.report = report
        self.monitor_threshold = monitor_threshold
        self.tick = tick

    @property
    def planned_generations(self) -> int:
        return self.spec.max_rounds + self.spec.polish_generations

    def _corrected(self, units: np.ndarray, points: np.ndarray, archive: list[ArchivePoint],
                   length: float) -> tuple[np.ndarray, dict[str, Triple]]:
        valid, predicted = self.model.predict(points)
        if not self.spec.residual_correction or not archive:
            return valid, predicted
        residual_units = np.vstack([a.unit for a in archive])
        residuals = np.vstack([a.residual for a in archive])
        shift = kernel_correction(units, residual_units, residuals, length=length)
        return valid, {t: tuple(arr + shift[:, j] for arr in predicted[t])
                       for j, t in enumerate(self.model.targets)}

    def _score(self, valid: np.ndarray, predicted: dict[str, Triple], points: np.ndarray,
               request: OptimizationCreate, objective: ObjectiveFunction,
               evaluator: MaterialEvaluator) -> np.ndarray:
        scores = np.full(len(points), INVALID_OBJECTIVE)
        index = np.flatnonzero(valid)
        if index.size:
            subset = {t: tuple(a[index] for a in triple) for t, triple in predicted.items()}
            parameters = [evaluator.parameters(points[i]) for i in index]
            scores[index] = surrogate_scores(subset, request, objective, parameters, self.spec.ranking)
        return scores

    def _archive_point(self, evaluator, objective, lower, upper, parameters, metrics) -> ArchivePoint:
        x = np.asarray(evaluator.vector(parameters), dtype=float)
        _, predicted = self.model.predict(x[None, :])
        residual = []
        for target in self.model.targets:
            value = getattr(metrics, target, None)
            guess = float(predicted[target][0][0])
            residual.append(0.0 if value is None or not math.isfinite(guess) else float(value) - guess)
        return ArchivePoint(to_unit(x, lower, upper), dict(parameters), metrics,
                            float(objective(metrics, parameters)), np.asarray(residual))

    def _surrogate_de(self, evaluator, request, objective, lower, upper, low, high,
                      archive, length, seed) -> tuple[np.ndarray, np.ndarray]:
        logged_points: list[np.ndarray] = []
        logged_scores: list[np.ndarray] = []

        def score_units(units: np.ndarray) -> np.ndarray:
            units = np.asarray(units, dtype=float)
            if units.ndim == 1:
                units = units[:, None]
            unit_points = units.T
            points = from_unit(unit_points, lower, upper)
            valid, predicted = self._corrected(unit_points, points, archive, length)
            scores = self._score(valid, predicted, points, request, objective, evaluator)
            logged_points.append(unit_points.copy())
            logged_scores.append(scores.copy())
            if self.tick is not None:
                self.tick()
            return scores

        differential_evolution(
            score_units, bounds=list(zip(low, high)),
            popsize=self.spec.surrogate_population_multiplier,
            maxiter=self.spec.surrogate_generations,
            rng=np.random.default_rng(seed), init="latinhypercube",
            updating="deferred", vectorized=True, polish=False,
            tol=0.0, atol=request.convergence_tolerance,
        )
        return np.vstack(logged_points), np.concatenate(logged_scores)

    def run(self, evaluator: MaterialEvaluator, request: OptimizationCreate, *,
            space: SearchSpace, objective: ObjectiveFunction,
            on_generation: Callable[[GenerationRecord], None] | None = None,
            ) -> tuple[DifferentialEvolutionOutcome, SurrogateSearchReport]:
        assist = self.spec
        report = self.report
        lower, upper = space.lower, space.upper
        dimension = len(space.names)
        seed = request.seed or 0
        history: list[GenerationRecord] = []

        def emit(record: GenerationRecord) -> None:
            record = record.model_copy(update={"generation": len(history) + 1})
            history.append(record)
            if on_generation is not None:
                on_generation(record)

        archive = [self._archive_point(evaluator, objective, lower, upper, p, m)
                   for p, m in evaluator.cached_points()]
        start = evaluator.evaluation_count
        fallback = not archive
        stop = "no_physics_start_point" if fallback else "max_rounds"
        radius = assist.initial_radius
        monitored, _ = map_metric(request)
        monitored = monitored if monitored in self.model.targets else None
        limit = None if monitored is None or self.monitor_threshold is None else (
            self.monitor_threshold * assist.max_infill_error_factor
        )
        incumbent = 0 if fallback else min(range(len(archive)), key=lambda i: archive[i].score)
        stall = unreliable = 0

        for round_number in range(1, (0 if fallback else assist.max_rounds) + 1):
            left = assist.physics_budget - (evaluator.evaluation_count - start)
            if left <= 0:
                stop = "physics_budget"
                break
            center = archive[incumbent].unit
            low, high = trust_box(center, radius)
            length = max(radius, assist.minimum_radius)
            points, scores = self._surrogate_de(
                evaluator, request, objective, lower, upper, low, high,
                archive, length, seed + round_number,
            )
            chosen = select_infill(
                points, scores, min(assist.infill_per_round, left),
                min_distance=MIN_SEPARATION_FRACTION * radius,
                exclude=np.vstack([p.unit for p in archive]),
            )
            if not chosen:
                stop = "no_new_candidate"
                break

            chosen_units = points[chosen]
            chosen_points = from_unit(chosen_units, lower, upper)
            _, chosen_predicted = self._corrected(chosen_units, chosen_points, archive, length)
            center_point = from_unit(center[None, :], lower, upper)
            valid_center, predicted_center = self._corrected(
                center[None, :], center_point, archive, length,
            )
            predicted_incumbent = float(self._score(
                valid_center, predicted_center, center_point, request, objective, evaluator,
            )[0])
            predicted_best = float(scores[chosen[0]])
            before = archive[incumbent].score

            new_indices: list[int] = []
            errors: list[float] = []
            for j, x in enumerate(chosen_points):
                metrics = evaluator.evaluate(x)
                if metrics is None:
                    continue
                archive.append(self._archive_point(
                    evaluator, objective, lower, upper, evaluator.parameters(x), metrics,
                ))
                new_indices.append(len(archive) - 1)
                if monitored is not None:
                    value = getattr(metrics, monitored)
                    guess = float(chosen_predicted[monitored][0][j])
                    if value is not None and math.isfinite(guess):
                        errors.append(abs(float(value) - guess))

            best_new = min(new_indices, key=lambda i: archive[i].score, default=None)
            best_score = math.inf if best_new is None else archive[best_new].score
            actual = before - best_score
            gain = predicted_incumbent - predicted_best
            ratio = None if gain <= IMPROVEMENT_TOLERANCE or not math.isfinite(actual) else actual / gain
            improved = best_new is not None and best_score < before - IMPROVEMENT_TOLERANCE
            on_edge = best_new is not None and (
                float(np.max(np.abs(archive[best_new].unit - center))) >= (1.0 - EDGE_FRACTION) * radius
            )
            if improved:
                incumbent, stall = best_new, 0
            else:
                stall += 1
            round_radius = radius
            radius = update_radius(radius, ratio, on_edge)
            mae = float(np.mean(errors)) if errors else None
            unreliable = unreliable + 1 if (
                mae is not None and limit is not None and mae > limit
            ) else 0

            report.rounds.append(SurrogateRoundRecord(
                round=round_number, radius=round(round_radius, 6),
                surrogate_candidates=int(len(points)), infill_count=len(new_indices),
                predicted_best_score=round(predicted_best, 6),
                physics_best_score=None if best_new is None else round(best_score, 6),
                incumbent_score=round(archive[incumbent].score, 6),
                improvement_ratio=None if ratio is None else round(ratio, 4),
                improved=improved, monitored_metric=monitored,
                monitored_mae=None if mae is None else round(mae, 6),
            ))
            best = archive[incumbent]
            emit(GenerationRecord(
                generation=0, penalised_objective=best.score,
                best_parameters=best.parameters,
                best_metric_value=objective_value(best.metrics, best.parameters, request),
                best_feasible=is_feasible(best.metrics, request),
                evaluation_count=evaluator.evaluation_count,
            ))

            if unreliable >= UNRELIABLE_ROUNDS:
                stop, fallback = "surrogate_unreliable", True
                break
            if radius < assist.minimum_radius:
                stop = "trust_region_converged"
                break
            if stall >= assist.stall_rounds:
                stop = "stalled"
                break

        report.assisted_physics_evaluations = evaluator.evaluation_count - start
        report.final_radius = round(radius, 6)
        report.stop_reason = stop

        polish_start = evaluator.evaluation_count
        if fallback:
            report.strategy = "physics_fallback"
            report.warnings.append(
                f"surrogate-assisted search stopped ({stop}); continued with plain physics "
                "differential evolution over the full search range"
            )
            run_differential_evolution(
                evaluator, request, space=space, objective=objective, on_generation=emit,
            )
        elif assist.polish_generations > 0:
            best = archive[incumbent]
            low, high = trust_box(best.unit, max(radius, assist.minimum_radius))
            sub = replace(space, lower=from_unit(low, lower, upper),
                          upper=from_unit(high, lower, upper))
            size = max(MIN_POPULATION, assist.polish_population_multiplier * dimension)
            init = qmc.scale(_lhs(dimension, size, seed), sub.lower, sub.upper)
            init[0] = np.clip(from_unit(best.unit, lower, upper), sub.lower, sub.upper)
            run_differential_evolution(
                evaluator, request, space=sub, objective=objective,
                on_generation=emit, init=init, max_generations=assist.polish_generations,
            )
        report.polish_physics_evaluations = evaluator.evaluation_count - polish_start
        report.surrogate_predictions = self.model.prediction_rows

        best_parameters, best_score = min(
            ((p, objective(m, p)) for p, m in evaluator.cached_points()),
            key=lambda item: item[1],
        )
        outcome = DifferentialEvolutionOutcome(
            x=np.asarray(evaluator.vector(best_parameters), dtype=float),
            fun=float(best_score),
            message=f"surrogate-assisted search ({report.strategy}): {stop}",
            generations=len(history), history=history,
        )
        return outcome, report


@dataclass
class AssistBuild:
    search: AssistedSearch | None
    report: SurrogateSearchReport


def physics_fallback_report(request: OptimizationCreate, reason: str, *,
                            model_id: str | None = None,
                            report: SurrogateSearchReport | None = None) -> SurrogateSearchReport:
    report = report or SurrogateSearchReport(
        strategy="physics_fallback", model_id=model_id,
        physics_de_equivalent_evaluations=physics_de_budget(request),
    )
    report.strategy = "physics_fallback"
    report.stop_reason = f"fallback: {reason}"[:300]
    report.warnings.append(
        f"surrogate-assisted search unavailable, ran physics differential evolution: {reason}"
    )
    return report


def build_assisted_search(request: OptimizationCreate, evaluator: MaterialEvaluator,
                          samples: Sequence[PreparedSample], bundle: dict, model_id: str,
                          *, tick: Tick | None = None) -> AssistBuild:
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    assist = request.surrogate_assist
    report = SurrogateSearchReport(
        strategy="surrogate_assisted", model_id=model_id,
        target_mode=bundle_target_mode(bundle), ranking=assist.ranking,
        physics_de_equivalent_evaluations=physics_de_budget(request),
    )
    anchored = is_anchored(bundle)
    anchor = anchor_material(spec) if anchored else None
    days: list[DayContext] = []
    total = inside = 0.0
    for sample in samples:
        values = weather_features(sample.interpolator, spec.duration_minutes)
        if anchored:
            values.update(anchor_context_values(sample, spec, bundle, anchor))
            report.anchor_simulations += 1
        total += sample.weight_days
        if tick is not None:
            tick()
        if sample_domain_violations(bundle, values):
            report.out_of_domain_samples += 1
            continue
        report.in_domain_samples += 1
        inside += sample.weight_days
        days.append(DayContext(float(sample.weight_days), values, sample.city_id))

    share = inside / total if total > 0 else 0.0
    report.in_domain_weight_share = round(share, 4)
    if not days or share < assist.minimum_in_domain_share - SHARE_TOLERANCE:
        reason = (f"in-domain weight share {share:.2f} is below "
                  f"{assist.minimum_in_domain_share:g} (box + context distance, ADR 0016)")
        return AssistBuild(None, physics_fallback_report(request, reason, model_id=model_id, report=report))
    if report.out_of_domain_samples:
        report.warnings.append(
            f"{report.out_of_domain_samples} sample day(s) outside the surrogate domain are ignored by "
            "the surrogate score"
        )

    thresholds = {**DEFAULT_MAE_THRESHOLDS, **bundle.get("training", {}).get("mae_thresholds", {})}
    monitored, _ = map_metric(request)
    model = SurrogateMetricModel(bundle, evaluator, days, city_aggregation=request.city_aggregation)
    search = AssistedSearch(
        model, assist, report, monitor_threshold=thresholds.get(monitored), tick=tick,
    )
    return AssistBuild(search, report)
