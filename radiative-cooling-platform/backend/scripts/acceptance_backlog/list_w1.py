"""List stored S15-W1 optimization jobs with provenance (read-only)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sqlalchemy import text  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402

s = SessionLocal()
for r in s.execute(text(
        "select id, name, status, created_at, request_json, result_json from optimization_jobs "
        "where name like 'S15-W1%' order by created_at")):
    req, res = r.request_json or {}, r.result_json or {}
    ini = res.get("initialization") or {}
    best = (res.get("best") or {})
    print(str(r.id)[:8], r.name, r.created_at.strftime("%m-%d %H:%M"), "seed", req.get("seed"),
          "init", req.get("initialization"), "model", str(req.get("surrogate_model_id"))[:8],
          "strategy", ini.get("strategy"), "evals", res.get("evaluation_count"),
          "best_obj", best.get("objective_value"), "city", req.get("city_id"), req.get("months"))
