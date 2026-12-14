"""Raw CSV and JSON export for surrogate candidate screenings (Stage 24, ADR 0024)."""

from __future__ import annotations

import csv
import io
import json
from typing import Any

from app.schemas.surrogate import ScreeningDetail


def export_screening_csv(detail: ScreeningDetail) -> str:
    if detail.result is None:
        raise ValueError("Screening has no completed result to export")

    result = detail.result
    candidates = result.candidates
    param_names = sorted(candidates[0].parameters.keys()) if candidates else []
    metric_names = sorted(
        {
            *(c.metric for c in result.constraints),
            *(
                []
                if result.objective.metric == "material_demand"
                else [result.objective.metric]
            ),
            *(m for cand in candidates for m in cand.surrogate.keys()),
        }
    )

    header: list[str] = [
        "material_index",
        "role",
        "surrogate_rank",
        "physics_rank",
        "surrogate_feasible",
        "physics_feasible",
        "surrogate_objective",
        *param_names,
    ]
    for metric in metric_names:
        header.extend(
            [
                f"{metric}_surrogate",
                f"{metric}_lower",
                f"{metric}_upper",
                f"{metric}_physics",
                f"{metric}_inside_interval",
            ]
        )

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(header)

    for cand in candidates:
        row: list[Any] = [
            cand.material_index,
            cand.role,
            "" if cand.surrogate_rank is None else cand.surrogate_rank,
            "" if cand.physics_rank is None else cand.physics_rank,
            cand.surrogate_feasible,
            "" if cand.physics_feasible is None else cand.physics_feasible,
            cand.surrogate_objective,
            *(cand.parameters.get(p, "") for p in param_names),
        ]
        for metric in metric_names:
            pred = cand.surrogate.get(metric)
            phys = None if cand.physics is None else cand.physics.get(metric)
            inside = None if cand.inside_interval is None else cand.inside_interval.get(metric)
            row.extend(
                [
                    "" if pred is None else pred.value,
                    "" if pred is None else pred.lower,
                    "" if pred is None else pred.upper,
                    "" if phys is None else phys,
                    "" if inside is None else inside,
                ]
            )
        writer.writerow(row)

    return output.getvalue()


def export_screening_json(detail: ScreeningDetail) -> str:
    return json.dumps(detail.model_dump(mode="json"), ensure_ascii=False, indent=2)
