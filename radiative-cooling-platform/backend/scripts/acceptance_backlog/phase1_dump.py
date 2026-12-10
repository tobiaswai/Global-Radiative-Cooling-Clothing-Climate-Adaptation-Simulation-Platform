"""Phase 1 dump: screenings, warm-start jobs and atlas summaries (read-only)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sqlalchemy import text  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402

s = SessionLocal()
print("=== screenings")
for r in s.execute(text("select id, name, status, model_id, created_at, completed_at, request_json, result_json "
                        "from surrogate_screenings order by created_at")):
    res = r.result_json or {}
    print(str(r.id)[:8], r.name, r.status, "model", str(r.model_id)[:8], r.created_at.strftime("%m-%d %H:%M"))
    print("   result keys:", list(res.keys()))
    for k in ("recommendation", "verification", "audit", "cost", "top_k", "confirmation", "summary", "warnings"):
        if k in res:
            print(f"   {k}:", json.dumps(res[k], default=str)[:700])
print("=== S15-W1 jobs")
for r in s.execute(text("select id, name, status, created_at, request_json->>'initialization' as init, "
                        "request_json->>'surrogate_model_id' as mid, request_json->>'seed' as seed, "
                        "result_json->'initialization' as ini, (result_json->>'evaluation_count') as evals "
                        "from optimization_jobs where name like 'S15-W1%' order by created_at")):
    print(r.name, r.status, str(r.id)[:8], r.created_at.strftime("%m-%d %H:%M"), "init", r.init, "model", (r.mid or "")[:8],
          "seed", r.seed, "evals", r.evals, "ini", json.dumps(r.ini, default=str)[:200])
print("=== atlases")
for r in s.execute(text("select id, name, status, model_id, created_at, completed_at, summary_json, request_json "
                        "from surrogate_atlases order by created_at")):
    print(str(r.id)[:8], r.name, r.status, "model", str(r.model_id)[:8], "built", r.created_at.strftime("%m-%d %H:%M"),
          "->", r.completed_at.strftime("%m-%d %H:%M") if r.completed_at else None)
    print("   summary:", json.dumps(r.summary_json, default=str)[:900])
