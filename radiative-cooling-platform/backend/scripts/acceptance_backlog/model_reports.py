"""Markdown evidence for surrogate models and datasets (acceptance backlog, Phase 1, read-only).

    python scripts/acceptance_backlog/model_reports.py

Writes docs/acceptance/backlog-evidence/models.md and datasets.md.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sqlalchemy import text  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402

OUT = ROOT / "docs" / "acceptance" / "backlog-evidence"
MODELS = ["e9a245a1", "074c8bff", "fa261ec6", "b8507ebe", "96363618", "a98e5b18", "b523cd56", "0e61a0c7", "f4a625e3"]
DATASETS = ["8c1eb022", "b5b7aeee", "b9046f14", "b67ab4d9", "e01149e0", "cc6685ce", "69cc01ae", "11ded729", "4bdc24f0"]


def f(value, spec=".4f"):
    return "-" if value is None else format(value, spec)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    session = SessionLocal()
    lines = ["# Surrogate model evidence (generated from the database)", ""]
    for prefix in MODELS:
        row = session.execute(text(
            "select id, name, accepted, accepted_uses, bundle_format, model_version, dataset_id, report_json, "
            "created_at, completed_at from surrogate_models where id::text like :p"), {"p": prefix + "%"}).fetchone()
        if row is None:
            lines += [f"## {prefix}: NOT FOUND", ""]
            continue
        r = row.report_json or {}
        lines += [f"## {row.name} (`{row.id}`)", "",
                  f"- accepted `{row.accepted}`, accepted_uses `{row.accepted_uses}`, bundle format `{row.bundle_format}`, "
                  f"model_version `{row.model_version}`, dataset `{row.dataset_id}`",
                  f"- feature_set `{r.get('feature_set')}`, target_mode `{r.get('target_mode')}`, "
                  f"acceptance_basis `{r.get('acceptance_basis')}`, report passed `{r.get('passed')}`",
                  f"- conformal_margins `{r.get('conformal_margins')}`",
                  f"- training_seconds `{r.get('training_seconds')}`, "
                  f"physics s/simulation `{r.get('physics_seconds_per_simulation')}`, "
                  f"prediction µs/row `{r.get('prediction_microseconds_per_row')}`",
                  "", "| split | use | target | basis | MAE | threshold | coverage | in-domain share | "
                  "Spearman | regret | passed |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        for a in r.get("acceptance", []):
            lines.append(
                f"| {a.get('split')} | {a.get('use', '-')} | {a.get('target')} | {a.get('basis', 'all')} | "
                f"{f(a.get('mae'))} | {f(a.get('mae_threshold'), 'g')} | {f(a.get('interval_coverage'), '.3f')} | "
                f"{f(a.get('in_domain_share'), '.3f')} | {f(a.get('median_spearman'), '.3f')} | "
                f"{f(a.get('mean_top1_regret'))} | {a.get('passed')} |")
        lines.append("")
    (OUT / "models.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# Surrogate dataset evidence (generated from the database)", "",
             "| dataset | name | status | rows | chunks completed / failed / total | anchored | first chunk start -> last "
             "chunk end |", "|---|---|---|---|---|---|---|"]
    for prefix in DATASETS:
        d = session.execute(text(
            "select id, name, status, row_count, created_at, completed_at from surrogate_datasets "
            "where id::text like :p"), {"p": prefix + "%"}).fetchone()
        if d is None:
            lines.append(f"| {prefix} | NOT FOUND | | | | | |")
            continue
        c = session.execute(text(
            "select count(*) filter (where status='completed') as done, count(*) filter (where status='failed') as failed, "
            "count(*) as total, count(anchor_file_path) as anchored from surrogate_dataset_chunks "
            "where dataset_id = :i"), {"i": d.id}).fetchone()
        lines.append(f"| `{str(d.id)[:8]}` | {d.name} | {d.status} | {d.row_count} | {c.done} / {c.failed} / {c.total} | "
                     f"{c.anchored} | {d.created_at:%Y-%m-%d %H:%M} -> {d.completed_at:%Y-%m-%d %H:%M} |"
                     if d.completed_at else
                     f"| `{str(d.id)[:8]}` | {d.name} | {d.status} | {d.row_count} | {c.done} / {c.failed} / {c.total} | "
                     f"{c.anchored} | {d.created_at:%Y-%m-%d %H:%M} -> - |")
    (OUT / "datasets.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("wrote", OUT / "models.md", OUT / "datasets.md")


if __name__ == "__main__":
    main()
