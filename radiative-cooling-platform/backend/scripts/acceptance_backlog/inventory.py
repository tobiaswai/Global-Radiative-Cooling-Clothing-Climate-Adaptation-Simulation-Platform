"""Read-only inventory of datasets, models, atlases, jobs and batches (acceptance backlog, Phase 0).

    python scripts/acceptance_backlog/inventory.py

Writes docs/acceptance/backlog-inventory.md so that names used in the acceptance tables
(D1, M3, A2023, R0, ...) can be mapped to full ids.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sqlalchemy import text  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402

OUT = ROOT / "docs" / "acceptance" / "backlog-inventory.md"


def table(session, title: str, sql: str) -> list[str]:
    result = session.execute(text(sql))
    columns = list(result.keys())
    rows = result.fetchall()
    lines = [f"## {title} ({len(rows)})", "", "| " + " | ".join(columns) + " |",
             "|" + "---|" * len(columns)]
    for row in rows:
        lines.append("| " + " | ".join("" if v is None else str(v).replace("|", "/")[:90] for v in row) + " |")
    lines.append("")
    return lines


def main() -> None:
    session = SessionLocal()
    lines = ["# Acceptance backlog inventory (generated)", ""]
    queries = [
        ("surrogate_datasets", "select id, name, status, model_version, created_at::date as created, "
                               "completed_at::date as completed from surrogate_datasets order by created_at"),
        ("surrogate_dataset_chunks (per dataset)",
         "select dataset_id, status, count(*) as n, count(anchor_file_path) as anchored "
         "from surrogate_dataset_chunks group by dataset_id, status order by dataset_id, status"),
        ("surrogate_models", "select id, name, status, accepted, accepted_uses, bundle_format, model_version, "
                             "dataset_id, created_at::date as created from surrogate_models order by created_at"),
        ("surrogate_screenings", "select id, name, status, model_id, created_at::date as created "
                                 "from surrogate_screenings order by created_at"),
        ("surrogate_atlases", "select id, name, status, model_id, created_at::date as created "
                              "from surrogate_atlases order by created_at"),
        ("optimization_jobs", "select split_part(name,' ',1) as prefix, status, count(*) as n "
                              "from optimization_jobs group by 1,2 order by 1,2"),
        ("robustness_studies", "select id, name, status, created_at::date as created "
                               "from robustness_studies order by created_at"),
        ("global_batch_jobs", "select id, request_json->>'name' as name, status, request_json->>'year' as year, "
                              "created_at::date as created from global_batch_jobs order by created_at"),
    ]
    for title, sql in queries:
        try:
            lines += table(session, title, sql)
        except Exception as error:  # noqa: BLE001 - schema differences are reported, not fatal
            session.rollback()
            lines += [f"## {title}", "", f"query failed: {str(error).splitlines()[0][:200]}", ""]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
