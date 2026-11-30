"""Aggregation of an inverse-design study over modelling assumptions (Stage 17, ADR 0017).

Pure functions except run_cross_evaluation, which runs physics. Every number in
the result comes from physics: the per-variant optima from the child
optimization jobs, the regret matrix from re-simulating each design under each
variant.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from time import perf_counter

from app.schemas.optimization import CandidateEvaluation, OptimizationCreate, OptimizationResult
from app.schemas.robustness import (
    AssumptionVariant,
    CrossEvaluation,
    CrossEvaluationCell,
    ParameterStability,
    RequirementEnvelope,
    RobustnessResult,
    RobustnessStudyCreate,
    VariantOutcome,
)
from app.services.optimization.evaluator import MaterialEvaluator, prepare_samples
from app.services.optimization.objective import METRIC_SCALES
from app.services.optimization.requirement_map import map_metric
from app.services.optimization.service import candidate_from
from app.services.optimization.variables import demand_direction
from app.services.reproducibility import canonical_json
from app.services.two_node import MODEL_VERSION

BASELINE_DESIGN = "baseline"
FLAT_EFFECT_FRACTION = 0.01          # |effect| below this fraction of the metric scale counts as flat
REPRODUCTION_TOLERANCE = 1e-6        # diagonal of the cross-evaluation vs the child optimum
ROUND = 6

Evaluate = Callable[[str, str], CandidateEvaluation]


@dataclass
class VariantRun:
    variant: AssumptionVariant
    request: OptimizationCreate
    optimization_id: str
    status: str
    result: OptimizationResult | None

    @property
    def key(self) -> str:
        return self.variant.key


def completed_runs(runs: Sequence[VariantRun]) -> list[VariantRun]:
    return [r for r in runs if r.result is not None]


def environment_label(request: OptimizationCreate) -> str:
    a, p = request.environment_assumptions, request.person
    return (f"{a.mean_radiant_temperature_method} / {a.sky_temperature_method}, F_sky {a.sky_view_factor:g}; "
            f"{p.met:g} met, {p.walking_speed_m_s:g} m/s")


def setup_signature(request: OptimizationCreate) -> str:
    return canonical_json({
        "environment": request.environment_assumptions.model_dump(mode="json"),
        "person": request.person.model_dump(mode="json"),
    })


# --------------------------------------------------------------------------
# Per-variant summaries
# --------------------------------------------------------------------------

def summarize_outcomes(runs: Sequence[VariantRun]) -> list[VariantOutcome]:
    outcomes = []
    for run in runs:
        result = run.result
        grid = result.requirement_map if result else None
        outcomes.append(VariantOutcome(
            key=run.key, label=run.variant.label, optimization_id=run.optimization_id, status=run.status,
            verdict=result.verdict if result else None,
            best_parameters=dict(result.best.parameters) if result else {},
            best_objective=result.best.objective_value if result else None,
            best_feasible=result.best.feasible if result else None,
            best_material_demand=result.best.material_demand if result else None,
            best_metrics=result.best.metrics if result else None,
            required_x=grid.required_x_at_best_y if grid else None,
            required_y=grid.required_y_at_best_x if grid else None,
            warning_count=len(result.warnings) if result else 0,
            environment_label=environment_label(run.request),
            parameter_fingerprint=result.parameter_fingerprint if result else None,
        ))
    return outcomes


def _effect_sign(result: OptimizationResult, variable: str, metric: str, scale: float) -> int:
    sensitivity = next((s for s in result.sensitivities if s.name == variable), None)
    effect = None if sensitivity is None else sensitivity.full_range_effects.get(metric)
    if effect is None or abs(effect) <= FLAT_EFFECT_FRACTION * scale:
        return 0
    return 1 if effect > 0 else -1


def parameter_stability(
    base: OptimizationCreate, runs: Sequence[VariantRun], tolerance: float
) -> list[ParameterStability]:
    done = completed_runs(runs)
    if not done:
        return []
    metric, _ = map_metric(base)
    scale = METRIC_SCALES[metric]

    out: list[ParameterStability] = []
    for variable in base.variables:
        values = {r.key: float(r.result.best.parameters[variable.name])
                  for r in done if variable.name in r.result.best.parameters}
        if not values:
            continue
        low, high = min(values.values()), max(values.values())
        spread = (high - low) / (variable.upper - variable.lower)
        signs = {r.key: _effect_sign(r.result, variable.name, metric, scale) for r in done}
        nonzero = {s for s in signs.values() if s}
        direction = "flat" if not nonzero else ("consistent" if len(nonzero) == 1 else "mixed")
        out.append(ParameterStability(
            name=variable.name, lower=variable.lower, upper=variable.upper,
            values={k: round(v, ROUND) for k, v in values.items()},
            minimum=round(low, ROUND), maximum=round(high, ROUND), relative_spread=round(spread, ROUND),
            stable=spread <= tolerance + 1e-12, effect_metric=metric, effect_signs=signs, direction=direction,
        ))
    return out


def requirement_envelopes(base: OptimizationCreate, runs: Sequence[VariantRun]) -> list[RequirementEnvelope]:
    spec = base.requirement_map
    done = [r for r in completed_runs(runs) if r.result.requirement_map is not None]
    if spec is None or not done:
        return []
    variables = {v.name: v for v in base.variables}

    out: list[RequirementEnvelope] = []
    for axis, name, attribute in (("x", spec.x_variable, "required_x_at_best_y"),
                                  ("y", spec.y_variable, "required_y_at_best_x")):
        direction = demand_direction(variables[name])
        per_variant = {r.key: getattr(r.result.requirement_map, attribute) for r in done}
        reachable = [v for v in per_variant.values() if v is not None]
        envelope = None if not reachable else (max(reachable) if direction == "increasing" else min(reachable))
        out.append(RequirementEnvelope(
            axis=axis, variable=name, demand_direction=direction, per_variant=per_variant,
            envelope=envelope, unreachable_in=sorted(k for k, v in per_variant.items() if v is None),
        ))
    return out


# --------------------------------------------------------------------------
# Cross-evaluation
# --------------------------------------------------------------------------

def _objective_sign(base: OptimizationCreate) -> float:
    maximize = base.objective.sense == "maximize" and base.objective.metric != "material_demand"
    return -1.0 if maximize else 1.0


def build_cross_evaluation(
    base: OptimizationCreate,
    designs: Mapping[str, dict[str, float]],
    variants: Sequence[str],
    evaluate: Evaluate,
    simulation_count: int = 0,
) -> CrossEvaluation:
    metric = base.objective.metric
    scale = METRIC_SCALES[metric]
    sign = _objective_sign(base)
    grid = {(d, v): evaluate(d, v) for d in designs for v in variants}

    references: dict[str, float | None] = {}
    for v in variants:
        scored = [(c.feasible, sign * c.objective_value)
                  for d in designs if (c := grid[d, v]).objective_value is not None]
        pool = [s for feasible, s in scored if feasible] or [s for _, s in scored]
        references[v] = min(pool) if pool else None

    cells: list[CrossEvaluationCell] = []
    max_regret: dict[str, float | None] = {}
    everywhere: dict[str, bool] = {}
    worst: dict[str, float | None] = {}
    for d in designs:
        regrets: list[float | None] = []
        violations: list[float | None] = []
        feasible_all = True
        for v in variants:
            c = grid[d, v]
            regret = (None if c.objective_value is None or references[v] is None
                      else round((sign * c.objective_value - references[v]) / scale, ROUND))
            regrets.append(regret)
            violations.append(c.constraint_violation)
            feasible_all &= c.feasible
            cells.append(CrossEvaluationCell(
                design=d, variant=v, feasible=c.feasible, objective_value=c.objective_value, regret=regret,
                constraint_violation=c.constraint_violation, metrics=c.metrics,
            ))
        max_regret[d] = None if any(r is None for r in regrets) else max(regrets)
        everywhere[d] = feasible_all
        worst[d] = None if any(x is None for x in violations) else max(violations)

    demand = {d: grid[d, variants[0]].material_demand or 0.0 for d in designs}
    robust, basis = None, None
    feasible = [d for d in designs if everywhere[d] and max_regret[d] is not None]
    if feasible:
        robust = min(feasible, key=lambda d: (max_regret[d], demand[d]))
        basis = "feasible_everywhere"
    else:
        candidates = [d for d in designs if worst[d] is not None]
        if candidates:
            robust = min(candidates, key=lambda d: (worst[d], max_regret[d] if max_regret[d] is not None else math.inf))
            basis = "least_violation"

    return CrossEvaluation(
        objective_metric=metric, objective_scale=scale, designs=list(designs), variants=list(variants),
        design_parameters={d: {k: round(float(x), ROUND) for k, x in p.items()} for d, p in designs.items()},
        cells=cells, max_regret=max_regret, feasible_everywhere=everywhere, worst_violation=worst,
        robust_design=robust, robust_basis=basis, simulation_count=simulation_count,
    )


async def run_cross_evaluation(base: OptimizationCreate, runs: Sequence[VariantRun]) -> CrossEvaluation:
    """Re-simulate every variant's optimum and the baseline garment under every variant."""
    done = completed_runs(runs)
    designs: dict[str, dict[str, float]] = {BASELINE_DESIGN: dict(done[0].result.baseline.parameters)}
    for run in done:
        designs[run.key] = dict(run.result.best.parameters)

    evaluators: dict[str, MaterialEvaluator] = {}
    control_runs = 0
    for run in done:
        preparation = await prepare_samples(run.request)
        evaluators[run.key] = MaterialEvaluator(run.request, preparation.samples)
        control_runs += len(preparation.samples)

    def evaluate(design: str, variant: str) -> CandidateEvaluation:
        evaluator = evaluators[variant]
        parameters = designs[design]
        return candidate_from(parameters, evaluator.evaluate(evaluator.vector(parameters)), evaluator.request)

    cross = build_cross_evaluation(base, designs, [r.key for r in done], evaluate)
    return cross.model_copy(update={
        "simulation_count": control_runs + sum(e.simulation_count for e in evaluators.values())
    })


# --------------------------------------------------------------------------
# Conclusions and warnings
# --------------------------------------------------------------------------

def _format_parameters(parameters: Mapping[str, float]) -> str:
    return ", ".join(f"{k} = {v:.3f}" for k, v in parameters.items())


def build_conclusions(
    outcomes: Sequence[VariantOutcome],
    parameters: Sequence[ParameterStability],
    requirements: Sequence[RequirementEnvelope],
    cross: CrossEvaluation | None,
) -> list[str]:
    lines: list[str] = []
    verdicts = {o.key: o.verdict for o in outcomes if o.verdict}
    distinct = sorted(set(verdicts.values()))
    if len(distinct) == 1:
        lines.append(f"Verdict '{distinct[0]}' in all {len(verdicts)} completed variants.")
    elif distinct:
        groups = "; ".join(
            f"{v} in {', '.join(k for k, x in verdicts.items() if x == v)}" for v in distinct
        )
        lines.append(f"The verdict depends on the assumptions: {groups}.")

    for p in parameters:
        if p.stable:
            lines.append(f"Best {p.name} is stable across variants: {p.minimum:.3f}–{p.maximum:.3f} "
                         f"({p.relative_spread:.0%} of its search range).")
        else:
            low_key = min(p.values, key=p.values.get)
            high_key = max(p.values, key=p.values.get)
            lines.append(f"Best {p.name} depends on the assumptions: {p.minimum:.3f} ({low_key}) to "
                         f"{p.maximum:.3f} ({high_key}), {p.relative_spread:.0%} of its search range.")
        if p.direction == "mixed":
            up = ", ".join(k for k, s in p.effect_signs.items() if s > 0)
            down = ", ".join(k for k, s in p.effect_signs.items() if s < 0)
            lines.append(f"Increasing {p.name} raises {p.effect_metric} in {up} but lowers it in {down}: "
                         f"the direction of the material recommendation for {p.name} is assumption-dependent.")

    for e in requirements:
        symbol = "≥" if e.demand_direction == "increasing" else "≤"
        if e.envelope is None:
            lines.append(f"No variant reaches a feasible {e.variable} on its requirement map.")
        elif e.unreachable_in:
            lines.append(f"{e.variable} {symbol} {e.envelope:.3f} meets the map constraints in every variant "
                         f"where they are reachable; not reachable in {', '.join(e.unreachable_in)}.")
        else:
            lines.append(f"{e.variable} {symbol} {e.envelope:.3f} meets the map constraints in all variants "
                         "(most demanding of the per-variant readings).")

    if cross is not None and cross.robust_design is not None:
        design = cross.robust_design
        parameters_text = _format_parameters(cross.design_parameters[design])
        if cross.robust_basis == "feasible_everywhere":
            lines.append(f"Robust design: '{design}' ({parameters_text}) is feasible in every variant with the "
                         f"smallest worst-case regret ({cross.max_regret[design]:.3g} objective-scale units).")
        else:
            lines.append(f"No candidate design is feasible in every variant; '{design}' ({parameters_text}) has "
                         f"the smallest worst-case constraint violation ({cross.worst_violation[design]:.3g}).")
    return lines


def build_warnings(
    base: OptimizationCreate,
    runs: Sequence[VariantRun],
    outcomes: Sequence[VariantOutcome],
    cross: CrossEvaluation | None,
) -> list[str]:
    warnings: list[str] = []
    missing = [r.key for r in runs if r.result is None]
    if missing:
        warnings.append(f"variants without a result are excluded: {', '.join(missing)}")

    by_signature: dict[str, list[str]] = {}
    for run in runs:
        by_signature.setdefault(setup_signature(run.request), []).append(run.key)
    for keys in by_signature.values():
        if len(keys) > 1:
            warnings.append(f"variants {', '.join(keys)} have identical environment and person; "
                            "they add no information")

    for run in runs:
        if ("ground_soil_conductance_w_m2k" in run.variant.environment_overrides
                and run.request.environment_assumptions.mean_radiant_temperature_method != "ground_energy_balance"):
            warnings.append(f"variant {run.key} changes the soil conductance, which only ground_energy_balance uses")

    if base.requirement_map is not None:
        warnings.append("requirement maps fix the other variables at each variant's own optimum; the envelope "
                        "combines maps with different anchors")
    if base.objective.metric == "material_demand":
        warnings.append("objective is material_demand: regret compares material demand only; "
                        "the physics enters through feasibility")

    versions = {r.result.model_version for r in completed_runs(runs)}
    if len(versions) > 1:
        warnings.append(f"variants were computed with different model versions: {sorted(versions)}")

    if cross is not None:
        cells = {(c.design, c.variant): c for c in cross.cells}
        for outcome in outcomes:
            cell = cells.get((outcome.key, outcome.key))
            if cell is None or cell.objective_value is None or outcome.best_objective is None:
                continue
            if abs(cell.objective_value - outcome.best_objective) > REPRODUCTION_TOLERANCE * max(1.0, abs(outcome.best_objective)):
                warnings.append(f"cross-evaluation does not reproduce the optimum of {outcome.key} "
                                f"({cell.objective_value:.6g} vs {outcome.best_objective:.6g}); check weather cache")
    return warnings


def build_robustness_result(
    study: RobustnessStudyCreate,
    runs: Sequence[VariantRun],
    cross: CrossEvaluation | None,
    started: float | None = None,
) -> RobustnessResult:
    base = study.base
    outcomes = summarize_outcomes(runs)
    parameters = parameter_stability(base, runs, study.stability_tolerance_fraction)
    requirements = requirement_envelopes(base, runs)
    verdicts = {o.key: o.verdict for o in outcomes if o.verdict}
    return RobustnessResult(
        objective_metric=base.objective.metric,
        objective_sense=base.objective.sense,
        outcomes=outcomes,
        completed_variant_count=len(completed_runs(runs)),
        verdicts=verdicts,
        verdict_consistent=len(set(verdicts.values())) <= 1,
        parameters=parameters,
        requirements=requirements,
        cross_evaluation=cross,
        conclusions=build_conclusions(outcomes, parameters, requirements, cross),
        warnings=build_warnings(base, runs, outcomes, cross),
        model_version=MODEL_VERSION,
        elapsed_seconds=round(perf_counter() - started, 3) if started is not None else 0.0,
    )