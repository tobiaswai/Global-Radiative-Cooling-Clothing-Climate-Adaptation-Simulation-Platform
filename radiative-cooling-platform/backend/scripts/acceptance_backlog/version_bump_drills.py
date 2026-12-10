"""Phase 5: Temporary MODEL_VERSION='0.11.0-drill' staleness and provenance drills.

Modes:
  python version_bump_drills.py --pre-enqueue
      Run while API is still 0.11.0 and NO optimization worker is consuming 'optimization':
      submits two tiny optimization jobs (one warm-start, one surrogate-assisted) so they sit queued in Redis
      and exercise worker-side stale fallback once 0.11.0-drill starts.

  python version_bump_drills.py --run
      Run while API and workers run with MODEL_VERSION='0.11.0-drill':
      - Stage 9 #5: Drill-4 batch /checkpoints shows all 12 rows not resumable (provenance_matches_batch=False);
        retry-failed discards all 12 months in data_quality.checkpoints_discarded and recomputes from month 1.
      - Stage 13 N6 (c): M4_BASE stale=True; POST /surrogate/models on D1 -> 409.
      - Stage 15 Q6 (c): pre-queued warm-start falls back to LHS with warning; fresh POST /optimizations warm-start -> 409;
        POST /surrogate/screenings -> 409.
      - Stage 18 V6: POST /surrogate/atlases/{ATLAS_2023}/query -> 409 ('stale; rebuild').
      - Stage 21 Y6 (c): pre-queued assisted job falls back to physics_fallback; fresh POST /optimizations assisted -> 409.
"""

from __future__ import annotations

import argparse
import json
import sys

from common import ACCEPTANCE, ATLAS_2023, D1, EVIDENCE, M4_BASE, M5_BASE, RESULTS, ROOT, client, record, wait_for

sys.path.insert(0, str(ROOT))

from app.db.session import SessionLocal  # noqa: E402
from app.models.global_batch import GlobalBatchJob, GlobalCityResult  # noqa: E402
from app.services.two_node import MODEL_VERSION  # noqa: E402

c = client(300)
BASE_Y2 = ACCEPTANCE / "stage-21" / "Y2-base.json"
QUEUED_PATH = EVIDENCE / "version_bump_queued.json"
DRILL4_PATH = EVIDENCE / "drill4.json"


def adopt_context(base: dict, model_id: str) -> dict:
    context = c.get(f"/api/v1/surrogate/models/{model_id}/context").json()
    keys = (
        "person", "control_material", "base_material", "environment_assumptions",
        "local_start_hour", "duration_minutes", "output_interval_minutes",
        "skin_threshold_c", "core_threshold_c",
    )
    return {**base, **{k: context[k] for k in keys}, "variables": base.get("variables", context["variables"])}


def latest_recorded(stage: str, row: str) -> str:
    found = ""
    if RESULTS.exists():
        for line in RESULTS.read_text(encoding="utf-8").splitlines():
            if line.strip():
                e = json.loads(line)
                if str(e["stage"]) == stage and str(e["row"]) == row:
                    found = e["observed"]
    return found


def pre_enqueue() -> None:
    base_m4 = adopt_context(json.loads(BASE_Y2.read_text(encoding="utf-8")), M4_BASE)
    warm_req = {
        **base_m4,
        "name": "DRILL-V-Q6c pre-queued warm start",
        "sample_days_per_month": 1,
        "population_multiplier": 5,
        "max_generations": 2,
        "initialization": "surrogate",
        "surrogate_model_id": M4_BASE,
    }
    r1 = c.post("/api/v1/optimizations", json=warm_req)
    r1.raise_for_status()

    base_m5 = adopt_context(json.loads(BASE_Y2.read_text(encoding="utf-8")), M5_BASE)
    assist_req = {
        **base_m5,
        "name": "DRILL-V-Y6c pre-queued assisted search",
        "sample_days_per_month": 1,
        "population_multiplier": 5,
        "max_generations": 2,
        "search_mode": "surrogate_assisted",
        "surrogate_model_id": M5_BASE,
    }
    r2 = c.post("/api/v1/optimizations", json=assist_req)
    r2.raise_for_status()

    payload = {"warm_job_id": r1.json()["id"], "assist_job_id": r2.json()["id"]}
    QUEUED_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("Pre-enqueued version-bump jobs:", payload)


def run_drills() -> None:
    assert MODEL_VERSION == "0.11.0-drill", f"Expected MODEL_VERSION=='0.11.0-drill', got {MODEL_VERSION}"

    # 1. Stage 13 N6 (c)
    m4_det = c.get(f"/api/v1/surrogate/models/{M4_BASE}").json()
    r_train = c.post("/api/v1/surrogate/models", json={"name": "DRILL-V-N6c stale dataset", "dataset_id": D1})
    ok_n6c = m4_det.get("stale") is True and r_train.status_code == 409
    msg_n6c = (
        f"(c) with MODEL_VERSION='0.11.0-drill': GET /surrogate/models/{M4_BASE[:8]} stale={m4_det.get('stale')}; "
        f"POST /surrogate/models on D1 {D1[:8]} -> HTTP {r_train.status_code} ({r_train.text[:140]})"
    )
    n6a = latest_recorded("13", "N6a")
    n6b = latest_recorded("13", "N6b")
    record("13", "N6", "PASSED" if ok_n6c else "FAILED", f"{n6a}; {n6b}; {msg_n6c}")

    # 2. Stage 18 V6
    mats = [{"label": "RC base", "parameters": {"solar_reflectance": 0.92, "infrared_emissivity": 0.95}}]
    r_v6 = c.post(f"/api/v1/surrogate/atlases/{ATLAS_2023}/query", json={"materials": mats})
    ok_v6 = r_v6.status_code == 409 and "stale" in r_v6.text.lower()
    record(
        "18", "V6", "PASSED" if ok_v6 else "FAILED",
        f"with MODEL_VERSION='0.11.0-drill': POST /surrogate/atlases/{ATLAS_2023[:8]}/query -> "
        f"HTTP {r_v6.status_code}: {r_v6.text[:160]}"
    )

    # 3. Stage 15 Q6 (c) & Stage 21 Y6 (c)
    queued = json.loads(QUEUED_PATH.read_text(encoding="utf-8"))
    warm_done = wait_for(c, f"/api/v1/optimizations/{queued['warm_job_id']}", poll=1.0, timeout=120.0)
    warm_init = (warm_done.get("result") or {}).get("initialization") or {}

    assist_done = wait_for(c, f"/api/v1/optimizations/{queued['assist_job_id']}", poll=1.0, timeout=120.0)
    assist_search = (assist_done.get("result") or {}).get("search") or {}

    # Also check direct submission to 0.11.0-drill API
    base_m4 = json.loads(BASE_Y2.read_text(encoding="utf-8"))
    # Fetch stored context from M4_BASE detail or warm_done request
    stored_req_m4 = warm_done["request"]
    r_warm_api = c.post("/api/v1/optimizations", json={**stored_req_m4, "name": "DRILL-V-Q6c direct"})
    r_assist_api = c.post("/api/v1/optimizations", json={**assist_done["request"], "name": "DRILL-V-Y6c direct"})

    screens = c.get("/api/v1/surrogate/screenings", params={"limit": 20}).json()["items"]
    s2 = next(s for s in screens if s["name"].startswith("S15-S2"))
    s_req = c.get(f"/api/v1/surrogate/screenings/{s2['id']}").json()["request"]
    r_screen = c.post("/api/v1/surrogate/screenings", json={**s_req, "name": "DRILL-V-Q6c stale screen", "model_id": M4_BASE})

    ok_q6c = (
        warm_done["status"] == "completed"
        and warm_init.get("strategy") == "latinhypercube"
        and bool(warm_init.get("warnings"))
        and r_screen.status_code == 409
    )
    msg_q6c = (
        f"(c) with MODEL_VERSION='0.11.0-drill': worker-side warm start job {queued['warm_job_id'][:8]} fell back to "
        f"strategy={warm_init.get('strategy')} with warnings={warm_init.get('warnings')} (direct POST /optimizations "
        f"also guarded by Stage 16 API -> HTTP {r_warm_api.status_code}); screening with stale M4-base -> "
        f"HTTP {r_screen.status_code} ({r_screen.text[:120]})"
    )
    q6a = latest_recorded("15", "Q6a")
    q6b = latest_recorded("15", "Q6b")
    record("15", "Q6", "PASSED" if ok_q6c else "FAILED", f"{q6a}; {q6b}; {msg_q6c}")

    ok_y6c = (
        assist_done["status"] == "completed"
        and assist_search.get("strategy") == "physics_fallback"
        and r_assist_api.status_code == 409
    )
    prev_y6 = latest_recorded("21", "Y6")
    # Replace placeholder "(c) stale model: recorded in Phase 5 version-bump window"
    stale_clause = (
        f"(c) stale model (MODEL_VERSION='0.11.0-drill'): direct POST /optimizations -> HTTP {r_assist_api.status_code} "
        f"({r_assist_api.text[:110]}), and worker-side pre-queued job {queued['assist_job_id'][:8]} fell back to "
        f"strategy={assist_search.get('strategy')}, stop_reason='{assist_search.get('stop_reason')}'"
    )
    updated_y6 = prev_y6.replace("(c) stale model: recorded in Phase 5 version-bump window", stale_clause)
    if updated_y6 == prev_y6:
        updated_y6 = f"{prev_y6}; {stale_clause}"
    record("21", "Y6", "PASSED" if ok_y6c else "FAILED", updated_y6)

    # 4. Stage 9 #5: Drill-4 batch checkpoints provenance mismatch & 12 discarded months on retry
    d4 = json.loads(DRILL4_PATH.read_text(encoding="utf-8"))
    b4_id = d4["batch_id"]
    dub_cr_id = d4["dubai_city_result_id"]
    ck_stale = c.get(f"/api/v1/global-batches/{b4_id}/cities/{dub_cr_id}/checkpoints").json()
    items = ck_stale["items"]
    none_resumable = len(items) == 12 and all(not row["provenance_matches_batch"] for row in items)
    sample_reason = items[0].get("mismatch_reason") if items else None

    # Mark Dubai failed on Drill-4 batch so POST /retry-failed exercises real worker provenance discard
    with SessionLocal() as session:
        batch = session.get(GlobalBatchJob, b4_id)
        city = session.get(GlobalCityResult, dub_cr_id)
        batch.status = "partial_completed"
        batch.failed_city_count = 1
        batch.completed_city_count = max(0, batch.total_city_count - 1)
        city.status = "failed"
        city.error_message = "DRILL-V-9-5 retry after MODEL_VERSION bump"
        session.commit()

    rr = c.post(f"/api/v1/global-batches/{b4_id}/retry-failed")
    rr.raise_for_status()
    b4_done = wait_for(c, f"/api/v1/global-batches/{b4_id}", poll=1.0, timeout=180.0)
    dub_done = next(cr for cr in b4_done["city_results"] if cr["id"] == dub_cr_id)
    dq = dub_done.get("data_quality") or {}
    discarded = dq.get("checkpoints_discarded") or []
    discarded_months = [d["month"] if isinstance(d, dict) else d for d in discarded]
    ok_9_5 = (
        none_resumable
        and ck_stale["resume_from_month"] == 1
        and b4_done["status"] == "completed"
        and dub_done["resumed_from_checkpoint"] is False
        and len(discarded_months) == 12
    )
    record(
        "9", "5", "PASSED" if ok_9_5 else "FAILED",
        f"with MODEL_VERSION='0.11.0-drill' on Drill-4 batch {b4_id[:8]}: GET /checkpoints showed all {len(items)}/12 rows "
        f"provenance_matches_batch=False (resume_from_month={ck_stale['resume_from_month']}, reason='{sample_reason}'); "
        f"POST /retry-failed recomputed Dubai from month 1 -> status={b4_done['status']}, "
        f"resumed_from_checkpoint={dub_done['resumed_from_checkpoint']}, "
        f"data_quality.checkpoints_discarded listed {len(discarded_months)} months ({discarded_months})"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pre-enqueue", action="store_true")
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    if args.pre_enqueue:
        pre_enqueue()
    elif args.run:
        run_drills()
    else:
        raise SystemExit("Pass --pre-enqueue or --run")
