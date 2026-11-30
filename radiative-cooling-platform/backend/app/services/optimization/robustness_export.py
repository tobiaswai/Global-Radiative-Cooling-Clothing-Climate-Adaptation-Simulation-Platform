"""ZIP export of a robustness study (Stage 17)."""

from __future__ import annotations

import csv
import io
import json
import zipfile
from typing import Any

from app.schemas.robustness import RobustnessStudyDetail


def _csv(header: list[str], rows: list[list[Any]]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(header)
    writer.writerows(rows)
    return output.getvalue()


def variants_csv(detail: RobustnessStudyDetail) -> str:
    result = detail.result
    names = [v.name for v in detail.request.base.variables]
    rows = [[o.key, o.label, o.optimization_id, o.status, o.verdict, o.best_objective, o.best_feasible,
             o.best_material_demand, o.required_x, o.required_y, o.environment_label,
             *[o.best_parameters.get(n) for n in names]] for o in result.outcomes]
    return _csv(["variant", "label", "optimization_id", "status", "verdict", "best_objective", "best_feasible",
                 "material_demand", "required_x", "required_y", "environment", *names], rows)


def parameters_csv(detail: RobustnessStudyDetail) -> str:
    rows = [[p.name, variant, value, p.effect_signs.get(variant), p.relative_spread, p.stable, p.direction]
            for p in detail.result.parameters for variant, value in p.values.items()]
    return _csv(["variable", "variant", "best_value", "effect_sign", "relative_spread", "stable", "direction"], rows)


def cross_csv(detail: RobustnessStudyDetail) -> str | None:
    cross = detail.result.cross_evaluation
    if cross is None:
        return None
    rows = [[c.design, c.variant, c.feasible, c.objective_value, c.regret, c.constraint_violation]
            for c in cross.cells]
    return _csv(["design", "variant", "feasible", "objective_value", "regret", "constraint_violation"], rows)


def readme(detail: RobustnessStudyDetail) -> str:
    result = detail.result
    base = detail.request.base
    lines = [
        f"# {detail.name}", "",
        f"- Study `{detail.id}`, status {detail.status}, model {result.model_version}",
        f"- City {base.city_id}, year {base.year}, months {base.months}",
        f"- Objective: {result.objective_sense} `{result.objective_metric}`",
        f"- Variants: {', '.join(v.key for v in detail.request.variants)}", "",
        "## Conclusions", "", *[f"- {c}" for c in result.conclusions], "",
        "## Warnings", "", *([f"- {w}" for w in result.warnings] or ["- none"]), "",
        "Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.",
        "Every number is a physics result; variants differ only in environment assumptions and person.",
    ]
    return "\n".join(lines) + "\n"


def build_robustness_export_zip(detail: RobustnessStudyDetail) -> bytes:
    if detail.result is None:
        raise ValueError("robustness study has no result")
    memory = io.BytesIO()
    with zipfile.ZipFile(memory, mode="w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("README.md", readme(detail))
        archive.writestr("variants.csv", variants_csv(detail))
        archive.writestr("parameters.csv", parameters_csv(detail))
        cross = cross_csv(detail)
        if cross is not None:
            archive.writestr("cross-evaluation.csv", cross)
        archive.writestr("result.json", json.dumps(detail.model_dump(mode="json"), indent=2, ensure_ascii=False))
    return memory.getvalue()