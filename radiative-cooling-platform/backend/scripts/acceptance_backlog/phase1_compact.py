"""Compact Phase 1 numbers: latest screenings, atlases (read-only)."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from sqlalchemy import text  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402

s = SessionLocal()
print("=== latest screening per name")
seen = {}
for r in s.execute(text("select id, name, status, model_id, created_at, request_json, result_json from surrogate_screenings "
                        "order by created_at desc")):
    key = r.name.split(" ")[0]
    if key in seen:
        continue
    seen[key] = r
    res = r.result_json
    rec = res.get("recommended") or {}
    print(f"{key} {str(r.id)[:8]} model {str(r.model_id)[:8]} created {r.created_at:%m-%d %H:%M}")
    print(f"   top1_confirmed={res.get('top1_confirmed')} top_k_spearman={res.get('top_k_spearman')} "
          f"sample_count={res.get('sample_count')} in_domain={res.get('in_domain_sample_count')} "
          f"material_count={res.get('material_count')} valid={res.get('valid_material_count')}")
    print(f"   physics_seconds={res.get('physics_seconds')} elapsed={res.get('elapsed_seconds')} "
          f"verification_sims={res.get('verification_simulations')} full_equiv={res.get('full_physics_equivalent_simulations')} "
          f"context_sims={res.get('context_simulations')}")
    if res.get("full_physics_equivalent_simulations"):
        share = (res["verification_simulations"] + res.get("context_simulations", 0)) / res["full_physics_equivalent_simulations"]
        print(f"   physics share incl. context = {share:.4f}; verification only = "
              f"{res['verification_simulations'] / res['full_physics_equivalent_simulations']:.4f}")
    print("   audit_errors:", json.dumps(res.get("audit_errors"), default=str)[:600])
    print("   recommended:", json.dumps(rec, default=str)[:400])
    print("   objective:", json.dumps(res.get("objective"))[:200], "ranking:", res.get("ranking"))
    print("   request.model_id", (r.request_json or {}).get("model_id", "")[:8], "cities", (r.request_json or {}).get("city_ids"),
          "months", (r.request_json or {}).get("months"), "year", (r.request_json or {}).get("year"))
print("=== atlas request/summary highlights")
for r in s.execute(text("select id, name, status, model_id, created_at, completed_at, summary_json from surrogate_atlases "
                        "where id::text like any(array['1ea8cb6b%','60d89080%']) order by created_at")):
    sm = r.summary_json or {}
    print(str(r.id)[:8], r.name, "built in", (r.completed_at - r.created_at).total_seconds(), "s")
    print("   keys:", list(sm.keys()))
    print("   context_simulations", sm.get("context_simulations"), "sample_count", sm.get("sample_count"),
          "physics_seconds", sm.get("physics_seconds"), "elapsed", sm.get("elapsed_seconds"))
    shares = sorted(((c["city_id"], c["in_domain_share"]) for c in sm.get("cities", [])), key=lambda x: x[1])
    print("   in-domain share lowest:", shares[:4], "highest:", shares[-2:])
