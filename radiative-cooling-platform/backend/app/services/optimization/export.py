"""Export of an optimization job as a ZIP (Stage 14)."""

from __future__ import annotations

import csv
import io
import json
import zipfile
from typing import Any, get_args

from app.schemas.optimization import CandidateEvaluation, MetricName, OptimizationJobDetail
from app.services.optimization.objective import constraint_label

METRIC_FIELDS: tuple[str, ...] = get_args(MetricName)


def _csv(header: list[str], rows: list[list[Any]]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(header)
    writer.writerows(rows)
    return output.getvalue()


def _roles(detail: OptimizationJobDetail) -> list[tuple[str, CandidateEvaluation]]:
    result = detail.result
    pairs = [("baseline", result.baseline), ("best", result.best),
             ("best_corner", result.best_corner), ("most_demanding", result.optical_upper_bound)]
    return [(role, c) for role, c in pairs if c is not None]


def candidates_csv(detail: OptimizationJobDetail) -> str:
    roles = _roles(detail)
    parameters = sorted({k for _, c in roles for k in c.parameters})
    excess = sorted({k for _, c in roles for k in c.constraint_excess})
    rows = []
    for role, c in roles:
        metrics = c.metrics.model_dump() if c.metrics else {}
        rows.append([role, c.feasible, c.objective_value, c.constraint_violation, c.material_demand,
                     *[c.parameters.get(p) for p in parameters],
                     *[metrics.get(m) for m in METRIC_FIELDS],
                     *[c.constraint_excess.get(k) for k in excess]])
    header = ["role", "feasible", "objective_value", "constraint_violation", "material_demand",
              *parameters, *METRIC_FIELDS, *[f"excess: {k}" for k in excess]]
    return _csv(header, rows)


def history_csv(detail: OptimizationJobDetail) -> str:
    parameters = sorted({k for record in detail.history for k in record.best_parameters})
    rows = [[r.generation, r.evaluation_count, r.penalised_objective, r.best_metric_value, r.best_feasible,
             *[r.best_parameters.get(p) for p in parameters]] for r in detail.history]
    return _csv(["generation", "evaluation_count", "penalised_objective", "best_metric_value",
                 "best_feasible", *parameters], rows)


def requirement_map_csv(detail: OptimizationJobDetail) -> str | None:
    grid = detail.result.requirement_map
    if grid is None:
        return None
    rows = []
    for j, y in enumerate(grid.y_values):
        for i, x in enumerate(grid.x_values):
            cell = grid.cells[j][i]
            rows.append([x, y, cell is None, None if cell is None else cell.metric_value,
                         None if cell is None else cell.constraint_violation,
                         None if cell is None else cell.feasible])
    return _csv([grid.x_variable, grid.y_variable, "physically_impossible", "metric_value",
                 "constraint_violation", "feasible"], rows)


def sensitivities_csv(detail: OptimizationJobDetail) -> str:
    rows = [[s.name, s.probe_low, s.probe_high, metric, effect]
            for s in detail.result.sensitivities for metric, effect in sorted(s.full_range_effects.items())]
    return _csv(["variable", "probe_low", "probe_high", "metric", "full_range_effect"], rows)


def readme_markdown(detail: OptimizationJobDetail) -> str:
    request, result = detail.request, detail.result
    search_lines: list[str] = []
    if result.search is not None:
        search = result.search
        search_lines = [
            "## Search", "",
            f"- Strategy: {search.strategy} (requested {search.requested}); stop: {search.stop_reason}",
            f"- Physics evaluations: {search.assisted_physics_evaluations} assisted + "
            f"{search.polish_physics_evaluations} polish (physics DE budget "
            f"{search.physics_de_equivalent_evaluations})",
            f"- Surrogate `{search.model_id}` ({search.target_mode}, {search.ranking}); in-domain weight "
            f"share {search.in_domain_weight_share}; {len(search.rounds)} round(s)", "",
        ]
    city_summary = (
        f"{', '.join(request.effective_city_ids)} ({request.city_aggregation})"
        if len(request.effective_city_ids) > 1
        else request.city_id
    )
    lines = [
        f"# {detail.name}", "",
        f"- Job: `{detail.id}`  City: {city_summary}  Year: {request.year}  Months: {request.months}",
        f"- Objective: {request.objective.sense} `{request.objective.metric}`",
        "- Constraints: " + ("; ".join(constraint_label(c) for c in request.constraints) or "none"),
        f"- Verdict: **{result.verdict}**: {result.message}", "",
        "## Best design", "",
        *[f"- `{k}` = {v:.4f}" for k, v in sorted(result.best.parameters.items())], "",
        *search_lines,
        "## Warnings", "", *([f"- {w}" for w in result.warnings] or ["- none"]), "",
        "## Provenance", "",
        f"- model_version `{result.model_version}`, parameter_fingerprint `{result.parameter_fingerprint}`",
        f"- {result.sample_count} sample day(s), {len(result.skipped_samples)} skipped, "
        f"{result.evaluation_count} evaluations, {result.simulation_count} simulations",
        *[f"- weather payload {month}: `{sha}`" for month, sha in sorted(result.weather_payload_sha256.items())],
        "",
        "Files: candidates.csv, history.csv, sensitivities.csv, requirement-map.csv (if built), result.json.",
    ]
    return "\n".join(lines) + "\n"


def build_optimization_export_zip(detail: OptimizationJobDetail) -> bytes:
    if detail.result is None:
        raise ValueError("optimization has no result")
    memory = io.BytesIO()
    with zipfile.ZipFile(memory, mode="w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("README.md", readme_markdown(detail))
        archive.writestr("candidates.csv", candidates_csv(detail))
        archive.writestr("history.csv", history_csv(detail))
        archive.writestr("sensitivities.csv", sensitivities_csv(detail))
        grid = requirement_map_csv(detail)
        if grid is not None:
            archive.writestr("requirement-map.csv", grid)
        archive.writestr("result.json", json.dumps(detail.model_dump(mode="json"), indent=2, ensure_ascii=False))
    return memory.getvalue()