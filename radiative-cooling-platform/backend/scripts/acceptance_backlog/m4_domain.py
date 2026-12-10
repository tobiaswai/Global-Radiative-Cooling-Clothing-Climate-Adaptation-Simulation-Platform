"""Per-group in-domain shares of the Stage 16 models (read-only)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sqlalchemy import text  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402

s = SessionLocal()
for prefix in ("a98e5b18", "b523cd56"):
    row = s.execute(text("select name, report_json from surrogate_models where id::text like :p"),
                    {"p": prefix + "%"}).fetchone()
    print("==", row.name)
    for split in row.report_json["splits"]:
        if split["split"] in ("leave_one_city", "leave_one_season"):
            shares = split.get("group_in_domain_share") or {}
            ordered = sorted(shares.items(), key=lambda kv: kv[1])
            print(split["split"], "overall in_domain_share", split.get("in_domain_share"),
                  "lowest 3:", ordered[:3], "highest:", ordered[-2:])
            print("  in-domain MAE:", {m["target"]: m["mae"] for m in (split.get("in_domain_metrics") or [])})
    for a in row.report_json["acceptance"]:
        if a["split"] in ("leave_one_city", "leave_one_season"):
            print(f"  {a['split']:17s} {a['use']:10s} {a['target']:26s} passed={a['passed']} mae={a['mae']} spearman={a['median_spearman']} regret={a['mean_top1_regret']}")
