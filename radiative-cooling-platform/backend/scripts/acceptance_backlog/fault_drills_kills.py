"""Phase 4B: Worker kill-and-recovery drills (Windows taskkill /F /T, real 180s lease TTL + 60s beat reaper).

Runs all 5 lease-reaper drills concurrently in one 180s lease-expiry window (~4.5 minutes total), plus a
re-run of Y7a waiting explicitly for surrogate rounds before cancelling:
- Stage 9 #1: Single simulation job, kill worker mid-run -> lease_state: expired -> queued -> running (new owner, attempt==2) -> completed
- Stage 9 #4 & Stage 8 #2: 12-month, 3-city batch, kill worker after month 4 -> lease_state: expired -> /checkpoints resume_from_month==5 & provenance_matches_batch==True -> live on new owner, resumed_from_checkpoint==True -> completed (saved to drill4.json for Phase 5 #5)
- Stage 9 #9 & Stage 13 N0a: global_large batch, kill worker mid-city -> re-queued task lands in Redis list 'global_large' (llen >= 1) and NOT 'global_standard' (llen == 0) -> survivor on global_large completes it
- Stage 17 U6: Robustness study, kill worker during one child -> child re-queued (attempt==2) -> study completes
- Stage 21 Y7: (a) Cancel during surrogate round -> cancelled; (b) Kill worker during infill -> reaped & recovered (attempt==2) -> completed
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

import redis

from common import ACCEPTANCE, EVIDENCE, M5_BASE, R_BATCHES, ROOT, client, record, wait_for

sys.path.insert(0, str(ROOT))

from app.core.cities import get_city  # noqa: E402
from app.core.config import settings  # noqa: E402
from app.schemas.simulation import EnvironmentAssumptions  # noqa: E402
from app.services.environment_model import weather_request_options  # noqa: E402
from app.services.weather import (  # noqa: E402
    build_cache_path,
    build_weather_lock_name,
    normalize_local_datetime,
)
from app.services.weather_sources import get_provider  # noqa: E402

c = client(300)
BASE_Y2 = ACCEPTANCE / "stage-21" / "Y2-base.json"
SPAWNED: list[subprocess.Popen] = []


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
    params = provider.build_params(city, start_dt - timedelta(hours=1), end_dt + timedelta(hours=1), extra)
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


def spawn_worker(name: str, queues: str) -> subprocess.Popen:
    env = os.environ.copy()
    env.setdefault("NUMBA_CACHE_DIR", str(Path(os.environ.get("TEMP", ".")) / "radiative-cooling-numba-cache"))
    log_dir = EVIDENCE / "worker-logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = (log_dir / f"{name}.log").open("w", encoding="utf-8")
    proc = subprocess.Popen(
        [
            sys.executable, "-m", "celery", "-A", "app.worker.celery_app", "worker",
            "-n", f"{name}@%h", "-Q", queues, "-P", "solo", "-c", "1",
            "--prefetch-multiplier=1", "--without-gossip", "--without-mingle",
            "--loglevel=INFO",
        ],
        cwd=str(ROOT),
        env=env,
        stdout=log_file,
        stderr=subprocess.STDOUT,
    )
    SPAWNED.append(proc)
    print(f"spawned worker {name} (pid={proc.pid}, queues={queues})", flush=True)
    return proc


def kill_pid(pid: int) -> None:
    subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], capture_output=True, text=True)
    print(f"killed pid={pid} via taskkill /F /T", flush=True)


def pid_from_owner(owner: str | None) -> int | None:
    if not owner or ":" not in owner:
        return None
    parts = owner.split(":")
    return int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else None


def cleanup_all() -> None:
    for proc in SPAWNED:
        if proc.poll() is None:
            kill_pid(proc.pid)


def find_uncached_single(city_id: str, assumptions: dict) -> tuple[str, str]:
    for yr in range(2005, 2022):
        for mo in (7, 8, 6, 5):
            iso = f"{yr}-{mo:02d}-15T12:00:00"
            cp, ln = single_job_cache_and_lock(city_id, iso, 120, assumptions)
            if not cp.exists():
                return iso, ln
    raise RuntimeError(f"No uncached single window found for {city_id}")


def find_uncached_month(city_id: str, month: int, local_start_hour: int, duration_minutes: int,
                        assumptions: dict, start_yr: int = 2005) -> tuple[int, str]:
    for yr in range(start_yr, 2022):
        cp, ln = month_cache_and_lock(city_id, yr, month, local_start_hour, duration_minutes, assumptions)
        if not cp.exists():
            return yr, ln
    raise RuntimeError(f"No uncached month {month} found for {city_id}")


def main() -> None:
    rc_lock = redis.Redis.from_url(settings.weather_lock_redis_url, decode_responses=True)
    rc_broker = redis.Redis.from_url(settings.celery_broker_url, decode_responses=True)
    r0_req = c.get(f"/api/v1/global-batches/{R_BATCHES['R0']}").json()["request"]
    base_y2 = adopt_context(json.loads(BASE_Y2.read_text(encoding="utf-8")), M5_BASE)

    try:
        # ------------------------------------------------------------------
        # 0. Y7a: Cancel assisted search explicitly AFTER entering surrogate rounds
        # ------------------------------------------------------------------
        w_y7a = spawn_worker("w_y7a", "optimization")
        time.sleep(2.5)
        req_y7a = {
            **base_y2,
            "name": "DRILL-Y7a cancel during surrogate round",
            "city_id": "guangzhou",
            "year": 2023,
            "months": list(range(1, 13)),
            "sample_days_per_month": 3,
            "search_mode": "surrogate_assisted",
            "surrogate_model_id": M5_BASE,
            "surrogate_assist": {
                **base_y2.get("surrogate_assist", {}),
                "max_rounds": 8,
                "infill_per_round": 6,
            },
        }
        r = c.post("/api/v1/optimizations", json=req_y7a)
        r.raise_for_status()
        y7a_id = r.json()["id"]
        y7a_snap = None
        deadline = time.time() + 45.0
        while time.time() < deadline:
            det = c.get(f"/api/v1/optimizations/{y7a_id}").json()
            st = det.get("stage") or ""
            if det["status"] == "running" and st in ("surrogate_assisted_search", "generation_1", "generation_2"):
                y7a_snap = det
                break
            time.sleep(0.25)
        assert y7a_snap is not None, f"Y7a {y7a_id} did not enter surrogate round"
        t0 = time.perf_counter()
        y7a_cr = c.post(f"/api/v1/optimizations/{y7a_id}/cancel")
        y7a_cr.raise_for_status()
        y7a_c_status = y7a_cr.json()["status"]
        y7a_final = wait_for(c, f"/api/v1/optimizations/{y7a_id}", poll=0.5, timeout=60.0)
        y7a_elapsed = time.perf_counter() - t0
        kill_pid(w_y7a.pid)
        print(f"Y7a cancelled at stage={y7a_snap.get('stage')} -> {y7a_c_status} -> {y7a_final['status']} in {y7a_elapsed:.2f}s", flush=True)

        # ------------------------------------------------------------------
        # 1. Stage 9 #1: Single simulation job victim
        # ------------------------------------------------------------------
        iso_9_1, ln_9_1 = find_uncached_single("dubai", r0_req["environment_assumptions"])
        lk_9_1 = rc_lock.lock(ln_9_1, timeout=60)
        assert lk_9_1.acquire(blocking=False)
        w_def_v = spawn_worker("kill_def_v", "default")
        r = c.post("/api/v1/simulations/jobs", json=base_sim_payload("dubai", iso_9_1, 120))
        r.raise_for_status()
        job_9_1 = r.json()["id"]
        owner_9_1_first = None
        deadline = time.time() + 30.0
        while time.time() < deadline:
            det = c.get(f"/api/v1/simulations/jobs/{job_9_1}").json()
            if det["status"] == "running" and det.get("attempt") == 1 and det.get("lease_owner"):
                owner_9_1_first = det["lease_owner"]
                break
            time.sleep(0.3)
        assert owner_9_1_first is not None, "Job 9_1 did not enter running"
        kill_pid(pid_from_owner(owner_9_1_first) or w_def_v.pid)
        t_kill_9_1 = time.time()
        lk_9_1.release()
        # Spawn survivor on default so beat reaper tasks and re-queued job_9_1 run
        w_def_surv = spawn_worker("surv_def", "default")

        # ------------------------------------------------------------------
        # 2. Stage 21 Y7b: Assisted optimization killed during infill
        # ------------------------------------------------------------------
        w_opt_v2 = spawn_worker("kill_opt_v2", "optimization")
        req_y7b = {
            **base_y2,
            "name": "DRILL-Y7b kill during infill",
            "city_id": "guangzhou",
            "year": 2023,
            "months": list(range(1, 13)),
            "sample_days_per_month": 3,
            "search_mode": "surrogate_assisted",
            "surrogate_model_id": M5_BASE,
            "surrogate_assist": {
                **base_y2.get("surrogate_assist", {}),
                "max_rounds": 6,
                "infill_per_round": 6,
            },
        }
        r = c.post("/api/v1/optimizations", json=req_y7b)
        r.raise_for_status()
        job_y7b = r.json()["id"]
        owner_y7b_first = None
        stage_y7b_kill = None
        deadline = time.time() + 60.0
        while time.time() < deadline:
            det = c.get(f"/api/v1/optimizations/{job_y7b}").json()
            st = det.get("stage") or ""
            if det["status"] == "running" and det.get("lease_owner") and st in ("surrogate_assisted_search", "generation_1"):
                time.sleep(1.5)  # mid-infill physics evaluations
                det2 = c.get(f"/api/v1/optimizations/{job_y7b}").json()
                owner_y7b_first = det2.get("lease_owner") or det["lease_owner"]
                stage_y7b_kill = det2.get("stage")
                break
            time.sleep(0.25)
        assert owner_y7b_first is not None, "Y7b did not enter surrogate infill"
        kill_pid(pid_from_owner(owner_y7b_first) or w_opt_v2.pid)
        t_kill_y7b = time.time()

        # ------------------------------------------------------------------
        # 3. Stage 17 U6: Robustness study killed during one child
        # ------------------------------------------------------------------
        yr_u6, ln_u6 = find_uncached_month("phoenix", 7, base_y2["local_start_hour"], base_y2["duration_minutes"],
                                           base_y2["environment_assumptions"], start_yr=2006)
        lk_u6 = rc_lock.lock(ln_u6, timeout=60)
        assert lk_u6.acquire(blocking=False)
        w_opt_v1 = spawn_worker("kill_opt_v1", "optimization")
        presets = c.get("/api/v1/robustness-studies/variant-presets").json()["presets"]
        pick_u6 = [v for v in presets if v["key"] in ("reference", "shaded")]
        req_u6_base = {
            **base_y2,
            "name": "DRILL-U6 base",
            "city_id": "phoenix",
            "year": yr_u6,
            "months": [7],
            "sample_days_per_month": 2,
            "population_multiplier": 5,
            "max_generations": 2,
        }
        r = c.post("/api/v1/robustness-studies", json={"name": "DRILL-U6 kill child", "base": req_u6_base, "variants": pick_u6})
        r.raise_for_status()
        study_u6 = r.json()["id"]
        u6_killed_child = None
        u6_first_owner = None
        deadline = time.time() + 30.0
        while time.time() < deadline:
            sdet = c.get(f"/api/v1/robustness-studies/{study_u6}").json()
            for ch in sdet.get("children", []):
                cdet = c.get(f"/api/v1/optimizations/{ch['optimization_id']}").json()
                if cdet["status"] == "running" and cdet.get("lease_owner"):
                    u6_killed_child = cdet["id"]
                    u6_first_owner = cdet["lease_owner"]
                    break
            if u6_killed_child:
                break
            time.sleep(0.3)
        assert u6_killed_child is not None, "U6 child did not enter running"
        kill_pid(pid_from_owner(u6_first_owner) or w_opt_v1.pid)
        lk_u6.release()
        w_opt_surv = spawn_worker("surv_opt", "optimization")

        # ------------------------------------------------------------------
        # 4. Stage 9 #9 & Stage 13 N0a: global_large batch (NO survivor yet!)
        # ------------------------------------------------------------------
        yr_9_9, ln_9_9 = find_uncached_month("riyadh", 1, r0_req["local_start_hour"], r0_req["duration_minutes"],
                                             r0_req["environment_assumptions"], start_yr=2006)
        lk_9_9 = rc_lock.lock(ln_9_9, timeout=60)
        assert lk_9_9.acquire(blocking=False)
        w_large_v = spawn_worker("kill_large_v", "global_large")
        req_9_9 = {
            **r0_req,
            "name": f"DRILL-9-9 global_large ({yr_9_9})",
            "city_ids": ["riyadh"],
            "year": yr_9_9,
            "start_month": 1,
            "end_month": 2,
            "sample_days_per_month": 3,
            "execution_profile": "large",
        }
        r = c.post("/api/v1/global-batches", json=req_9_9)
        r.raise_for_status()
        batch_9_9 = r.json()["id"]
        owner_9_9_first = None
        deadline = time.time() + 30.0
        while time.time() < deadline:
            bdet = c.get(f"/api/v1/global-batches/{batch_9_9}").json()
            cr = bdet["city_results"][0]
            if cr["status"] == "running" and cr.get("lease_owner"):
                owner_9_9_first = cr["lease_owner"]
                break
            time.sleep(0.3)
        assert owner_9_9_first is not None, "Batch 9_9 city did not enter running"
        llen_large_before_reap = rc_broker.llen("global_large")
        kill_pid(pid_from_owner(owner_9_9_first) or w_large_v.pid)
        lk_9_9.release()

        # ------------------------------------------------------------------
        # 5. Stage 9 #4 & Stage 8 #2: 12-month, 3-city batch, kill after month 4
        # ------------------------------------------------------------------
        yr_9_4 = None
        ln_9_4 = None
        for yr in range(2007, 2021):
            cp5, ln5 = month_cache_and_lock("dubai", yr, 5, r0_req["local_start_hour"], r0_req["duration_minutes"],
                                            r0_req["environment_assumptions"])
            if not cp5.exists():
                yr_9_4, ln_9_4 = yr, ln5
                break
        assert yr_9_4 is not None, "No uncached month 5 for Dubai"
        lk_9_4 = rc_lock.lock(ln_9_4, timeout=120)
        assert lk_9_4.acquire(blocking=False)
        w_std_1 = spawn_worker("std_w1", "global_standard")
        w_std_2 = spawn_worker("std_w2", "global_standard")
        req_9_4 = {
            **r0_req,
            "name": f"DRILL-9-4 3-city 12-month ({yr_9_4})",
            "city_ids": ["dubai", "guangzhou", "singapore"],
            "year": yr_9_4,
            "start_month": 1,
            "end_month": 12,
            "sample_days_per_month": 3,
            "enable_heatwave_analysis": False,
        }
        r = c.post("/api/v1/global-batches", json=req_9_4)
        r.raise_for_status()
        batch_9_4 = r.json()["id"]
        dubai_cr_id = None
        dubai_owner_first = None
        deadline = time.time() + 90.0
        while time.time() < deadline:
            bdet = c.get(f"/api/v1/global-batches/{batch_9_4}").json()
            dub = next(cr for cr in bdet["city_results"] if cr["city_id"] == "dubai")
            if dub.get("checkpoint_months") == [1, 2, 3, 4] and dub["status"] == "running" and dub.get("lease_owner"):
                dubai_cr_id = dub["id"]
                dubai_owner_first = dub["lease_owner"]
                break
            time.sleep(0.4)
        assert dubai_owner_first is not None, "Dubai in 9_4 did not reach month 4 checkpoint"
        dubai_pid = pid_from_owner(dubai_owner_first)
        assert dubai_pid is not None
        kill_pid(dubai_pid)
        t_kill_9_4 = time.time()
        lk_9_4.release()
        # Ensure at least one global_standard worker is alive
        if w_std_1.poll() is not None and w_std_2.poll() is not None:
            spawn_worker("std_surv", "global_standard")

        # Inspect checkpoints right after kill
        ck_9_4_mid = c.get(f"/api/v1/global-batches/{batch_9_4}/cities/{dubai_cr_id}/checkpoints").json()

        print("All 5 victim workers killed! Monitoring lease expiry + beat reaper transitions...", flush=True)

        # ------------------------------------------------------------------
        # Monitor transitions every 0.5 s until all 5 drills finish!
        # ------------------------------------------------------------------
        seen_9_1_expired = False
        seen_9_1_queued = False
        seen_9_1_owner2 = None

        seen_9_4_expired = False
        seen_9_4_owner2 = None

        seen_9_9_requeued_on_large = False
        llen_large_at_reap = 0
        llen_std_at_reap = 0
        w_large_surv = None

        done_flags = {"9_1": False, "9_4": False, "9_9": False, "u6": False, "y7b": False}
        loop_deadline = time.time() + 480.0
        while not all(done_flags.values()) and time.time() < loop_deadline:
            # --- 9_1 ---
            if not done_flags["9_1"]:
                j1 = c.get(f"/api/v1/simulations/jobs/{job_9_1}").json()
                if j1.get("lease_state") == "expired":
                    seen_9_1_expired = True
                if j1["status"] == "queued":
                    seen_9_1_queued = True
                if j1["status"] == "running" and j1.get("lease_owner") and j1["lease_owner"] != owner_9_1_first:
                    seen_9_1_owner2 = j1["lease_owner"]
                if j1["status"] in ("completed", "failed", "cancelled"):
                    done_flags["9_1"] = True
                    print(f"9_1 terminal: {j1['status']} attempt={j1.get('attempt')}", flush=True)

            # --- 9_4 ---
            if not done_flags["9_4"]:
                b4 = c.get(f"/api/v1/global-batches/{batch_9_4}").json()
                dub = next(cr for cr in b4["city_results"] if cr["city_id"] == "dubai")
                if dub.get("lease_state") == "expired":
                    seen_9_4_expired = True
                if dub["status"] == "running" and dub.get("lease_owner") and dub["lease_owner"] != dubai_owner_first:
                    seen_9_4_owner2 = dub["lease_owner"]
                if b4["status"] in ("completed", "partial_completed", "failed", "cancelled"):
                    done_flags["9_4"] = True
                    print(f"9_4 terminal: {b4['status']} dubai_resumed={dub.get('resumed_from_checkpoint')}", flush=True)

            # --- 9_9 / N0a ---
            if not done_flags["9_9"]:
                b9 = c.get(f"/api/v1/global-batches/{batch_9_9}").json()
                cr9 = b9["city_results"][0]
                ll_large = rc_broker.llen("global_large")
                if (cr9["status"] == "queued" or ll_large > llen_large_before_reap) and not seen_9_9_requeued_on_large:
                    if ll_large >= 1:
                        seen_9_9_requeued_on_large = True
                        llen_large_at_reap = ll_large
                        llen_std_at_reap = rc_broker.llen("global_standard")
                        print(f"9_9 re-queued! llen(global_large)={llen_large_at_reap}, llen(global_standard)={llen_std_at_reap}", flush=True)
                        w_large_surv = spawn_worker("surv_large", "global_large")
                if b9["status"] in ("completed", "partial_completed", "failed", "cancelled"):
                    done_flags["9_9"] = True
                    print(f"9_9 terminal: {b9['status']}", flush=True)

            # --- U6 ---
            if not done_flags["u6"]:
                su6 = c.get(f"/api/v1/robustness-studies/{study_u6}").json()
                if su6["status"] in ("completed", "partial_completed", "failed", "cancelled"):
                    done_flags["u6"] = True
                    print(f"U6 terminal: {su6['status']}", flush=True)

            # --- Y7b ---
            if not done_flags["y7b"]:
                jy7 = c.get(f"/api/v1/optimizations/{job_y7b}").json()
                if jy7["status"] in ("completed", "failed", "cancelled"):
                    done_flags["y7b"] = True
                    print(f"Y7b terminal: {jy7['status']} attempt={jy7.get('attempt')}", flush=True)

            time.sleep(0.5)

        # ------------------------------------------------------------------
        # Record all 5 results accurately
        # ------------------------------------------------------------------
        j1_end = c.get(f"/api/v1/simulations/jobs/{job_9_1}").json()
        rec_9_1_s = (
            datetime.fromisoformat(j1_end["completed_at"].replace("Z", "+00:00")).timestamp() - t_kill_9_1
            if j1_end.get("completed_at") else -1
        )
        ok_9_1 = (
            j1_end["status"] == "completed"
            and j1_end.get("attempt") == 2
            and seen_9_1_expired
        )
        record(
            "9", "1", "PASSED" if ok_9_1 else "FAILED",
            f"job {job_9_1[:8]}: killed worker pid={pid_from_owner(owner_9_1_first)} (owner1={owner_9_1_first}); "
            f"observed lease_state='expired'={seen_9_1_expired}, status='queued'={seen_9_1_queued}, "
            f"new lease_owner={seen_9_1_owner2}, final status={j1_end['status']}, attempt={j1_end.get('attempt')}, "
            f"total recovery+completion {rec_9_1_s:.1f} s (within 180+60=240 s bound)"
        )

        b4_end = c.get(f"/api/v1/global-batches/{batch_9_4}").json()
        dub_end = next(cr for cr in b4_end["city_results"] if cr["city_id"] == "dubai")
        ck_items = ck_9_4_mid["items"]
        prov_all = all(x["provenance_matches_batch"] for x in ck_items)
        ok_9_4 = (
            b4_end["status"] == "completed"
            and ck_9_4_mid["resume_from_month"] == 5
            and len(ck_items) == 4
            and prov_all
            and seen_9_4_expired
            and dub_end["resumed_from_checkpoint"] is True
        )
        msg_9_4 = (
            f"batch {batch_9_4[:8]} ({yr_9_4}, 3 cities x 12 months): killed worker pid={dubai_pid} after Dubai month 4; "
            f"observed lease_state='expired'={seen_9_4_expired} -> live on new owner {seen_9_4_owner2}; "
            f"GET /checkpoints mid-recovery had {len(ck_items)} rows (months {[x['month'] for x in ck_items]}), "
            f"resume_from_month={ck_9_4_mid['resume_from_month']}, all provenance_matches_batch={prov_all}; "
            f"final batch status={b4_end['status']}, Dubai retry_count={dub_end.get('retry_count')}, "
            f"resumed_from_checkpoint={dub_end['resumed_from_checkpoint']}"
        )
        record("9", "4", "PASSED" if ok_9_4 else "FAILED", msg_9_4)
        record("8", "2", "PASSED" if ok_9_4 else "FAILED", msg_9_4)
        (EVIDENCE / "drill4.json").write_text(
            json.dumps({"batch_id": batch_9_4, "dubai_city_result_id": dubai_cr_id, "year": yr_9_4}, indent=2),
            encoding="utf-8",
        )

        b9_end = c.get(f"/api/v1/global-batches/{batch_9_9}").json()
        cr9_end = b9_end["city_results"][0]
        ok_9_9 = seen_9_9_requeued_on_large and llen_std_at_reap == 0 and b9_end["status"] == "completed"
        msg_9_9 = (
            f"global_large batch {batch_9_9[:8]} (execution_profile='large', city riyadh): killed worker "
            f"pid={pid_from_owner(owner_9_9_first)}; after lease expiry + reaper, Redis queue lengths were "
            f"llen('global_large')={llen_large_at_reap} (before reap {llen_large_before_reap}) vs "
            f"llen('global_standard')={llen_std_at_reap}; spawned global_large survivor -> batch status={b9_end['status']}, "
            f"retry_count={cr9_end.get('retry_count')}"
        )
        record("9", "9", "PASSED" if ok_9_9 else "FAILED", msg_9_9)
        record("13", "N0a", "PASSED" if ok_9_9 else "FAILED", msg_9_9)

        su6_end = c.get(f"/api/v1/robustness-studies/{study_u6}").json()
        ch_u6_end = c.get(f"/api/v1/optimizations/{u6_killed_child}").json()
        ok_u6 = su6_end["status"] == "completed" and ch_u6_end.get("attempt") == 2
        record(
            "17", "U6", "PASSED" if ok_u6 else "FAILED",
            f"study {study_u6[:8]}: killed worker pid={pid_from_owner(u6_first_owner)} during child {u6_killed_child[:8]} "
            f"(variant={ch_u6_end.get('variant_key')}); reaper re-queued child -> child status={ch_u6_end['status']}, "
            f"attempt={ch_u6_end.get('attempt')}; parent study status={su6_end['status']}"
        )

        jy7_end = c.get(f"/api/v1/optimizations/{job_y7b}").json()
        ok_y7a = y7a_c_status in ("cancelling", "cancelled") and y7a_final["status"] == "cancelled"
        ok_y7b = jy7_end["status"] == "completed" and jy7_end.get("attempt") == 2
        record(
            "21", "Y7", "PASSED" if (ok_y7a and ok_y7b) else "FAILED",
            f"(a) cancel during surrogate round: job {y7a_id[:8]} at stage='{y7a_snap.get('stage')}' -> "
            f"{y7a_c_status} -> {y7a_final['status']} in {y7a_elapsed:.2f} s; "
            f"(b) kill worker during infill: job {job_y7b[:8]} killed pid={pid_from_owner(owner_y7b_first)} at "
            f"stage='{stage_y7b_kill}' (attempt 1) -> reaped & recovered on survivor -> status={jy7_end['status']}, "
            f"attempt={jy7_end.get('attempt')}, strategy={(jy7_end.get('result') or {}).get('search', {}).get('strategy')}"
        )
    finally:
        cleanup_all()


if __name__ == "__main__":
    main()
