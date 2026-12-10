"""LOCO / LOSO MAE table for several models, plus per-group in-domain shares if stored (read-only)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sqlalchemy import text  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402

s = SessionLocal()
TARGETS = ["mean_skin_cooling_c", "mean_core_cooling_c", "skin_excess_degree_hours", "peak_core_temperature_c"]
print("| model | split | " + " | ".join(TARGETS) + " |")
print("|---|---|---|---|---|---|")
for prefix in ["e9a245a1", "074c8bff", "fa261ec6", "96363618", "b8507ebe", "a98e5b18", "b523cd56"]:
    row = s.execute(text("select name, report_json from surrogate_models where id::text like :p"),
                    {"p": prefix + "%"}).fetchone()
    for split in row.report_json.get("splits", []):
        if split["split"] not in ("leave_one_city", "leave_one_season"):
            continue
        by = {m["target"]: m for m in split["metrics"]}
        cells = " | ".join(f"{by[t]['mae']:.4f}" if t in by else "-" for t in TARGETS)
        print(f"| {row.name} | {split['split']} | {cells} |")
row = s.execute(text("select report_json from surrogate_models where id::text like 'a98e5b18%'")).fetchone()
r = row.report_json
print("split keys for a98e5b18:", [list(x.keys()) for x in r["splits"][:1]])
for split in r["splits"]:
    extra = {k: v for k, v in split.items() if k not in ("metrics",)}
    print(split["split"], json.dumps(extra, default=str)[:900])
