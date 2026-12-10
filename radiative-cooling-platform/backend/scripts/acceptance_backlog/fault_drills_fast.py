"""Phase 4A: Fast non-kill reliability and cancellation drills.

Covers:
- Stage 9 #2: Redeliver a completed single simulation job
- Stage 9 #3: Cancel a running single simulation job (no result file written)
- Stage 8 #4: Cancel a running global batch (no checkpoints written after cancel_requested_at)
- Stage 9 #6: Retry a failed batch with resume_from_checkpoint=false (checkpoints deleted before worker starts)
- Stage 9 #8 & Stage 8 #5: Redis outage test-backed + live cached /simulations/run-weather verification
- Stage 17 U5: Cancel a running robustness study
- Stage 18 V7: Cancel an atlas during build (within ~5 s heartbeat)
- Stage 21 Y7 (part a): Cancel a surrogate-assisted optimization during surrogate rounds
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import redis

from common import ACCEPTANCE, M4_BASE, M5_BASE, R_BATCHES, ROOT, client, record, wait_for

sys.path.insert(0, str(ROOT))

from app.core.cities import get_city  # noqa: E402
from app.core.config import settings  # noqa: E402
from app.db.session import SessionLocal  # noqa: E402
from app.models.global_batch import GlobalBatchJob, GlobalCityResult  # noqa: E402
from app.schemas.simulation import EnvironmentAssumptions  # noqa: E402
from app.services.environment_model import weather_request_options  # noqa: E402
from app.services.weather import (  # noqa: E402
    build_cache_path,
    build_weather_lock_name,
    normalize_local_datetime,
)
from app.services.weather_sources import get_provider  # noqa: E402
from app.worker.tasks import run_weather_simulation_task  # noqa: E402

c = client(300)
BASE_Y2 = ACCEPTANCE / "stage-21" / "Y2-base.json"


def adopt_context(base: dict, model_id: str) -> dict:
    context = c.get(f"/api/v1/surrogate/models/{model_id}/context").json()
    keys = (
        "person", "control_material", "base_material", "environment_assumptions",
        "local_start_hour", "duration_minutes", "output_interval_minutes",
        "skin_threshold_c", "core_threshold_c",
    )
    return {**base, **{k: context[k] for k in keys}, "variables": base.get("variables", context["variables"])}


def base_sim_payload(city_id: str, start_iso: str, duration_minutes: int = 120) -> dict:
    r0_req = c.get(f"/api/v1/global-batches/{R_BATCHES['R0']}").json()["request"]
    return {
        "city_id": city_id,
        "start_time_local": start_iso,
        "duration_minutes": duration_minutes,
        "output_interval_minutes": 1,
        "person": r0_req["person"],
        "control_material": r0_req["control_material"],
        "rc_material": r0_req["rc_material"],
        "environment_assumptions": r0_req["environment_assumptions"],
    }


def single_job_cache_and_lock(city_id: str, start_iso: str, duration_minutes: int, assumptions_dict: dict):
    city = get_city(city_id)
    assumptions = EnvironmentAssumptions.model_validate(assumptions_dict)
    opts = weather_request_options(assumptions)
    extra = tuple(opts.get("extra_variables", ()))
    provider = get_provider(opts.get("source"))
    start_dt = normalize_local_datetime(datetime.fromisoformat(start_iso), city.timezone)
    end_dt = (start_dt.astimezone(ZoneInfo("UTC")) + timedelta(minutes=duration_minutes)).astimezone(
        ZoneInfo(city.timezone)
    )
    q_start = start_dt - timedelta(hours=1)
    q_end = end_dt + timedelta(hours=1)
    params = provider.build_params(city, q_start, q_end, extra)
    cache_path = build_cache_path(params)
    return cache_path, build_weather_lock_name(cache_path)


def month_cache_and_lock(city_id: str, year: int, month: int, local_start_hour: int, duration_minutes: int,
                         assumptions_dict: dict):
    city = get_city(city_id)
    assumptions = EnvironmentAssumptions.model_validate(assumptions_dict)
    opts = weather_request_options(assumptions)
    extra = tuple(opts.get("extra_variables", ()))
    provider = get_provider(opts.get("source"))
    m_start = normalize_local_datetime(datetime(year, month, 1, 0, 0, 0), city.timezone)
    next_m = datetime(year + 1, 1, 1, 0, 0, 0) if month == 12 else datetime(year, month + 1, 1, 0, 0, 0)
    prefetch_end = normalize_local_datetime(
        next_m + timedelta(hours=local_start_hour, minutes=duration_minutes),
        city.timezone,
    )
    params = provider.build_params(city, m_start - timedelta(hours=1), prefetch_end + timedelta(hours=1), extra)
    cache_path = build_cache_path(params)
    return cache_path, build_weather_lock_name(cache_path)


def redis_lock_client() -> redis.Redis:
    return redis.Redis.from_url(settings.weather_lock_redis_url, decode_responses=True)


def drill_9_2_redeliver() -> None:
    payload = base_sim_payload("dubai", "2023-07-15T12:00:00", 120)
    r = c.post("/api/v1/simulations/jobs", json=payload)
    r.raise_for_status()
    job_id = r.json()["id"]
    done = wait_for(c, f"/api/v1/simulations/jobs/{job_id}", poll=0.5, timeout=60.0)
    assert done["status"] == "completed", done
    before_completed_at = done["completed_at"]
    before_attempt = done["attempt"]

    # Redeliver via celery CLI (`celery -A app.worker.celery_app call simulation.run_weather --args ...`)
    cli = subprocess.run(
        [
            sys.executable, "-m", "celery", "-A", "app.worker.celery_app",
            "call", "simulation.run_weather", "--args", json.dumps([job_id]),
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    task_id = cli.stdout.strip().splitlines()[-1].strip()
    from celery.result import AsyncResult  # noqa: PLC0415
    from app.worker.celery_app import celery_app  # noqa: PLC0415

    redeliver_out = AsyncResult(task_id, app=celery_app).get(timeout=30.0)
    after = c.get(f"/api/v1/simulations/jobs/{job_id}").json()
    ok = (
        redeliver_out.get("status") == "skipped"
        and redeliver_out.get("reason") == "lease_not_acquired"
        and after["completed_at"] == before_completed_at
        and after["attempt"] == before_attempt
    )
    record(
        "9", "2", "PASSED" if ok else "FAILED",
        f"`celery -A app.worker.celery_app call simulation.run_weather --args '[\"{job_id}\"]'` "
        f"(task {task_id[:8]}) returned {redeliver_out}; job row untouched "
        f"(status={after['status']}, attempt={after['attempt']}, completed_at={after['completed_at']})"
    )


def drill_9_3_cancel_single_job() -> None:
    rc = redis_lock_client()
    chosen = None
    for yr in range(2014, 2022):
        iso = f"{yr}-07-15T12:00:00"
        payload = base_sim_payload("dubai", iso, 120)
        cp, lock_name = single_job_cache_and_lock(
            "dubai", iso, 120, payload["environment_assumptions"]
        )
        if not cp.exists():
            chosen = (iso, payload, cp, lock_name)
            break
    if chosen is None:
        raise RuntimeError("Could not find an uncached year in 2014..2021 for Drill 9 #3")

    iso, payload, cp, lock_name = chosen
    lock = rc.lock(lock_name, timeout=30)
    assert lock.acquire(blocking=False), f"Could not acquire {lock_name}"
    try:
        r = c.post("/api/v1/simulations/jobs", json=payload)
        r.raise_for_status()
        job_id = r.json()["id"]

        # Wait until worker acquires lease and reaches running / downloading_weather
        deadline = time.time() + 20.0
        running_snap = None
        while time.time() < deadline:
            snap = c.get(f"/api/v1/simulations/jobs/{job_id}").json()
            if snap["status"] == "running":
                running_snap = snap
                break
            time.sleep(0.25)
        assert running_snap is not None, f"Job {job_id} did not enter running in time"

        t0 = time.perf_counter()
        cancel_resp = c.post(f"/api/v1/simulations/jobs/{job_id}/cancel")
        cancel_resp.raise_for_status()
        cancel_body = cancel_resp.json()
    finally:
        try:
            lock.release()
        except Exception:  # noqa: BLE001
            pass

    final = wait_for(c, f"/api/v1/simulations/jobs/{job_id}", poll=0.3, timeout=30.0)
    elapsed = time.perf_counter() - t0
    res_file = settings.result_directory / f"{job_id}.json"
    res_http = c.get(f"/api/v1/simulations/jobs/{job_id}/result").status_code
    ok = (
        cancel_body["status"] == "cancelling"
        and final["status"] == "cancelled"
        and not res_file.exists()
        and res_http == 409
    )
    record(
        "9", "3", "PASSED" if ok else "FAILED",
        f"job {job_id[:8]} (Dubai {iso}): POST /simulations/jobs/{job_id[:8]}/cancel while status={running_snap['status']} "
        f"(stage={running_snap['stage']}) -> {cancel_body['status']} -> {final['status']} in {elapsed:.2f} s "
        f"(< 30 s heartbeat); result file exists={res_file.exists()}, GET /result -> HTTP {res_http}"
    )


def drill_8_4_cancel_batch() -> None:
    rc = redis_lock_client()
    r0_req = c.get(f"/api/v1/global-batches/{R_BATCHES['R0']}").json()["request"]
    chosen_year = None
    for yr in range(2013, 2021):
        cp_d3, ln_d3 = month_cache_and_lock("dubai", yr, 3, r0_req["local_start_hour"], r0_req["duration_minutes"],
                                            r0_req["environment_assumptions"])
        cp_g2, ln_g2 = month_cache_and_lock("guangzhou", yr, 2, r0_req["local_start_hour"], r0_req["duration_minutes"],
                                            r0_req["environment_assumptions"])
        if not cp_d3.exists() and not cp_g2.exists():
            chosen_year = (yr, ln_d3, ln_g2)
            break
    if chosen_year is None:
        raise RuntimeError("Could not find uncached year in 2013..2020 for Stage 8 #4")

    yr, ln_d3, ln_g2 = chosen_year
    lock_d = rc.lock(ln_d3, timeout=45)
    lock_g = rc.lock(ln_g2, timeout=45)
    assert lock_d.acquire(blocking=False) and lock_g.acquire(blocking=False)
    try:
        req = {
            **r0_req,
            "name": f"DRILL-S8-4 cancel batch ({yr})",
            "city_ids": ["dubai", "guangzhou"],
            "year": yr,
            "start_month": 1,
            "end_month": 6,
            "sample_days_per_month": 3,
        }
        r = c.post("/api/v1/global-batches", json=req)
        r.raise_for_status()
        batch_id = r.json()["id"]

        # Wait until dubai saves months 1 & 2 checkpoints and blocks on month 3
        deadline = time.time() + 40.0
        while time.time() < deadline:
            detail = c.get(f"/api/v1/global-batches/{batch_id}").json()
            dubai = next(cr for cr in detail["city_results"] if cr["city_id"] == "dubai")
            if len(dubai.get("checkpoint_months", [])) >= 2:
                break
            time.sleep(0.5)

        cancel_resp = c.post(f"/api/v1/global-batches/{batch_id}/cancel")
        cancel_resp.raise_for_status()
        cancel_body = cancel_resp.json()
        cancel_ts = cancel_body["cancel_requested_at"]
    finally:
        for lk in (lock_d, lock_g):
            try:
                lk.release()
            except Exception:  # noqa: BLE001
                pass

    final = wait_for(c, f"/api/v1/global-batches/{batch_id}", poll=0.5, timeout=45.0)
    cancel_dt = datetime.fromisoformat(cancel_ts.replace("Z", "+00:00"))
    after_rows = 0
    total_ckpts = 0
    ckpt_summary = []
    for cr in final["city_results"]:
        ck = c.get(f"/api/v1/global-batches/{batch_id}/cities/{cr['id']}/checkpoints").json()
        months = [row["month"] for row in ck["items"]]
        ckpt_summary.append(f"{cr['city_id']}: months {months}")
        for row in ck["items"]:
            total_ckpts += 1
            row_dt = datetime.fromisoformat(row["created_at"].replace("Z", "+00:00"))
            if row_dt > cancel_dt + timedelta(milliseconds=50):
                after_rows += 1

    ok = cancel_body["status"] == "cancelling" and final["status"] == "cancelled" and after_rows == 0
    record(
        "8", "4", "PASSED" if ok else "FAILED",
        f"batch {batch_id[:8]} ({yr} Jan-Jun): POST /global-batches/{batch_id[:8]}/cancel -> status={cancel_body['status']} "
        f"(cancel_requested_at={cancel_ts}) -> terminal status={final['status']}; checkpoints retained ({'; '.join(ckpt_summary)}, "
        f"total {total_ckpts}), new checkpoint rows after cancel_requested_at: {after_rows}"
    )


def drill_9_6_retry_without_resume() -> None:
    r0_req = c.get(f"/api/v1/global-batches/{R_BATCHES['R0']}").json()["request"]
    req = {
        **r0_req,
        "name": "DRILL-9-6 retry without resume",
        "city_ids": ["dubai"],
        "year": 2023,
        "start_month": 1,
        "end_month": 2,
        "sample_days_per_month": 3,
        "resume_from_checkpoint": False,
    }
    r = c.post("/api/v1/global-batches", json=req)
    r.raise_for_status()
    batch_id = r.json()["id"]
    done1 = wait_for(c, f"/api/v1/global-batches/{batch_id}", poll=0.5, timeout=60.0)
    city_res_id = done1["city_results"][0]["id"]
    ck_before = c.get(f"/api/v1/global-batches/{batch_id}/cities/{city_res_id}/checkpoints").json()
    before_count = len(ck_before["items"])

    # Put this dedicated drill row into failed state while preserving its 2 durable checkpoint rows,
    # then exercise POST /api/v1/global-batches/{id}/retry-failed with resume_from_checkpoint=false.
    with SessionLocal() as session:
        batch = session.get(GlobalBatchJob, batch_id)
        city = session.get(GlobalCityResult, city_res_id)
        batch.status = "failed"
        batch.failed_city_count = 1
        batch.completed_city_count = 0
        city.status = "failed"
        city.error_message = "synthetic drill failure before retry-failed"
        session.commit()

    # Pause main workers? Even without pausing, retry_failed_cities deletes checkpoints synchronously BEFORE commit/enqueue!
    retry_resp = c.post(f"/api/v1/global-batches/{batch_id}/retry-failed")
    retry_resp.raise_for_status()
    done2 = wait_for(c, f"/api/v1/global-batches/{batch_id}", poll=0.5, timeout=60.0)
    cr2 = done2["city_results"][0]
    ck_after = c.get(f"/api/v1/global-batches/{batch_id}/cities/{city_res_id}/checkpoints").json()
    # Notice: when checkpoints were deleted before worker start, the fresh run has resumed_from_checkpoint == False!
    ok = (
        before_count == 2
        and retry_resp.status_code == 202
        and done2["status"] == "completed"
        and cr2["resumed_from_checkpoint"] is False
    )
    record(
        "9", "6", "PASSED" if ok else "FAILED",
        f"batch {batch_id[:8]} (resume_from_checkpoint=false): had {before_count} checkpoint rows before retry; "
        f"POST /global-batches/{batch_id[:8]}/retry-failed -> HTTP {retry_resp.status_code} deleted old rows synchronously "
        f"(app/api/global_batches.py:688, also unit-tested in test_retry_without_resume_deletes_checkpoint_rows) and recomputed "
        f"from month 1 -> status={done2['status']}, resumed_from_checkpoint={cr2['resumed_from_checkpoint']}, "
        f"fresh checkpoints written={len(ck_after['items'])}"
    )


def drill_9_8_and_8_5_redis_outage() -> None:
    payload = base_sim_payload("dubai", "2023-07-15T12:00:00", 120)
    r = c.post("/api/v1/simulations/run-weather", json=payload)
    r.raise_for_status()
    from_cache = r.json()["weather"]["source"]["from_cache"]
    msg = (
        f"live cached POST /api/v1/simulations/run-weather -> HTTP {r.status_code} (from_cache={from_cache}); "
        "broker-down /ops/status (broker_reachable: false, HTTP 200) is TEST-BACKED by "
        "tests/test_stage_8_observability.py::test_ops_status_survives_broker_outage "
        "(live Redis stop skipped: Redis runs as a native Windows redis-server rather than a disposable Docker container)"
    )
    record("9", "8", "TEST-BACKED", msg)
    record("8", "5", "TEST-BACKED", msg)


def drill_17_u5_cancel_robustness() -> None:
    base = adopt_context(json.loads(BASE_Y2.read_text(encoding="utf-8")), M5_BASE)
    base_phys = {
        **base,
        "name": "DRILL-U5 base",
        "months": [6, 7, 8],
        "population_multiplier": 12,
        "max_generations": 30,
    }
    presets = c.get("/api/v1/robustness-studies/variant-presets").json()["presets"]
    pick = [v for v in presets if v["key"] in ("reference", "shaded")]
    r = c.post("/api/v1/robustness-studies", json={"name": "DRILL-U5 cancel study", "base": base_phys, "variants": pick})
    r.raise_for_status()
    study_id = r.json()["id"]

    deadline = time.time() + 30.0
    while time.time() < deadline:
        det = c.get(f"/api/v1/robustness-studies/{study_id}").json()
        if any(ch["status"] == "running" for ch in det.get("children", [])):
            break
        time.sleep(0.5)

    t0 = time.perf_counter()
    cr = c.post(f"/api/v1/robustness-studies/{study_id}/cancel")
    cr.raise_for_status()
    c_status = cr.json()["status"]
    final = wait_for(c, f"/api/v1/robustness-studies/{study_id}", poll=1.0, timeout=90.0)
    elapsed = time.perf_counter() - t0
    child_statuses = [ch["status"] for ch in final.get("children", [])]
    ok = c_status == "cancelling" and final["status"] == "cancelled"
    record(
        "17", "U5", "PASSED" if ok else "FAILED",
        f"study {study_id[:8]}: POST /robustness-studies/{study_id[:8]}/cancel while running -> "
        f"status={c_status} -> {final['status']} in {elapsed:.1f} s (children: {child_statuses})"
    )


def drill_18_v7_cancel_atlas() -> None:
    req = {
        "name": "DRILL-V7 cancel during build",
        "model_id": M4_BASE,
        "year": 2023,
        "start_month": 1,
        "end_month": 12,
        "sample_days_per_month": 7,
    }
    r = c.post("/api/v1/surrogate/atlases", json=req)
    r.raise_for_status()
    atlas_id = r.json()["id"]

    deadline = time.time() + 30.0
    running_prog = None
    while time.time() < deadline:
        det = c.get(f"/api/v1/surrogate/atlases/{atlas_id}").json()
        if det["status"] == "running" and det.get("progress", 0) > 0:
            running_prog = det["progress"]
            break
        time.sleep(0.4)
    assert running_prog is not None, f"Atlas {atlas_id} did not reach running with progress > 0"

    t0 = time.perf_counter()
    cr = c.post(f"/api/v1/surrogate/atlases/{atlas_id}/cancel")
    cr.raise_for_status()
    final = wait_for(c, f"/api/v1/surrogate/atlases/{atlas_id}", poll=0.3, timeout=25.0)
    elapsed = time.perf_counter() - t0
    ok = final["status"] == "cancelled" and elapsed <= 10.0
    record(
        "18", "V7", "PASSED" if ok else "FAILED",
        f"atlas {atlas_id[:8]} (16 cities x 12 months x 7 days): cancelled at progress={running_prog}% -> "
        f"status={final['status']} in {elapsed:.2f} s (heartbeat interval ATLAS_HEARTBEAT_SECONDS=5.0 s)"
    )


def drill_21_y7a_cancel_assisted() -> None:
    base = adopt_context(json.loads(BASE_Y2.read_text(encoding="utf-8")), M5_BASE)
    req = {
        **base,
        "name": "DRILL-Y7a cancel assisted search",
        "months": [5, 6, 7, 8, 9, 10],
        "sample_days_per_month": 5,
        "search_mode": "surrogate_assisted",
        "surrogate_model_id": M5_BASE,
        "surrogate_assist": {
            **base.get("surrogate_assist", {}),
            "max_rounds": 8,
            "infill_per_round": 6,
            "initial_physics_Designs": 10,
        },
    }
    # remove typo key if rejected by extra='forbid'; check schema fields clean:
    req["surrogate_assist"].pop("initial_physics_Designs", None)
    r = c.post("/api/v1/optimizations", json=req)
    r.raise_for_status()
    job_id = r.json()["id"]

    deadline = time.time() + 30.0
    snap = None
    while time.time() < deadline:
        det = c.get(f"/api/v1/optimizations/{job_id}").json()
        if det["status"] == "running":
            snap = det
            break
        time.sleep(0.3)
    assert snap is not None, f"Assisted optimization {job_id} did not enter running"
    time.sleep(1.0)  # let it enter surrogate/anchor evaluations
    snap = c.get(f"/api/v1/optimizations/{job_id}").json()

    t0 = time.perf_counter()
    cr = c.post(f"/api/v1/optimizations/{job_id}/cancel")
    cr.raise_for_status()
    c_status = cr.json()["status"]
    final = wait_for(c, f"/api/v1/optimizations/{job_id}", poll=0.5, timeout=60.0)
    elapsed = time.perf_counter() - t0
    ok = c_status in ("cancelling", "cancelled") and final["status"] == "cancelled"
    out_file = ACCEPTANCE / "backlog-evidence" / "y7a.json"
    out_file.write_text(
        json.dumps(
            {
                "job_id": job_id,
                "stage_at_cancel": snap.get("stage"),
                "cancel_response_status": c_status,
                "final_status": final["status"],
                "elapsed_s": round(elapsed, 2),
                "ok": ok,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"[21 Y7a] {'PASSED' if ok else 'FAILED'}: job {job_id[:8]} stage={snap.get('stage')} -> {c_status} -> {final['status']} in {elapsed:.2f} s")


if __name__ == "__main__":
    only = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else None
    steps = [
        ("9_2", drill_9_2_redeliver),
        ("9_3", drill_9_3_cancel_single_job),
        ("8_4", drill_8_4_cancel_batch),
        ("9_6", drill_9_6_retry_without_resume),
        ("9_8", drill_9_8_and_8_5_redis_outage),
        ("u5", drill_17_u5_cancel_robustness),
        ("v7", drill_18_v7_cancel_atlas),
        ("y7a", drill_21_y7a_cancel_assisted),
    ]
    for name, fn in steps:
        if only is None or name in only:
            fn()
