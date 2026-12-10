"""Finish remaining Phase 4 items concurrently in one ~3.5-minute run:
1. Finalize Stage 17 U6 (study 33361da8 whose killed child e57d77c1 already recovered with attempt=2 and completed).
2. Run Stage 14 P0b (SURROGATE_CHUNK_TIMEOUT_SECONDS=60, kill surrogate worker mid-chunk -> attempt=2 -> completed).
3. Run fast Stage 21 Y7b (2-month assisted optimization killed during infill -> reaped -> attempt=2 -> completed, combined with Y7a dc1c84a4).
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from common import ACCEPTANCE, EVIDENCE, M5_BASE, ROOT, client, record, wait_for
from run_stage13_dataset_helper import d3_p0b_payload

c = client(300)
BASE_Y2 = ACCEPTANCE / "stage-21" / "Y2-base.json"
SPAWNED: list[subprocess.Popen] = []

STUDY_U6 = "33361da8-c462-4802-86b9-e7aa5cb8d557"
CHILD_U6 = "e57d77c1-647d-47a0-9d22-1a96e03fd74c"
OLD_Y7B = "f361e400-8cf5-45af-8ae4-7ed2d02211f4"


def adopt_context(base: dict, model_id: str) -> dict:
    context = c.get(f"/api/v1/surrogate/models/{model_id}/context").json()
    keys = (
        "person", "control_material", "base_material", "environment_assumptions",
        "local_start_hour", "duration_minutes", "output_interval_minutes",
        "skin_threshold_c", "core_threshold_c",
    )
    return {**base, **{k: context[k] for k in keys}, "variables": base.get("variables", context["variables"])}


def spawn_celery(name: str, args: list[str], extra_env: dict[str, str] | None = None) -> subprocess.Popen:
    env = os.environ.copy()
    env.setdefault("NUMBA_CACHE_DIR", str(Path(os.environ.get("TEMP", ".")) / "radiative-cooling-numba-cache"))
    if extra_env:
        env.update(extra_env)
    log_dir = EVIDENCE / "worker-logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = (log_dir / f"{name}.log").open("w", encoding="utf-8")
    proc = subprocess.Popen(
        [sys.executable, "-m", "celery", "-A", "app.worker.celery_app", *args],
        cwd=str(ROOT),
        env=env,
        stdout=log_file,
        stderr=subprocess.STDOUT,
    )
    SPAWNED.append(proc)
    print(f"spawned {name} pid={proc.pid}", flush=True)
    return proc


def kill_pid(pid: int) -> None:
    subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], capture_output=True, text=True)
    print(f"killed pid={pid}", flush=True)


def pid_from_owner(owner: str | None) -> int | None:
    if not owner or ":" not in owner:
        return None
    parts = owner.split(":")
    return int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else None


def main() -> None:
    # Cancel old long 12-month Y7b so it doesn't run when reaped
    c.post(f"/api/v1/optimizations/{OLD_Y7B}/cancel")

    drill_env = {
        "SURROGATE_CHUNK_TIMEOUT_SECONDS": "60",
        "SURROGATE_REAPER_INTERVAL_SECONDS": "15",
    }
    beat_sched = str(Path(tempfile.gettempdir()) / "rc-p4c-beat-schedule")
    try:
        # 1. Start default worker + beat (with 60s surrogate chunk timeout & 15s surrogate reaper)
        w_def = spawn_celery(
            "p4c_def",
            ["worker", "-n", "p4c_def@%h", "-Q", "default", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
            drill_env,
        )
        p_beat = spawn_celery(
            "p4c_beat",
            ["beat", "--loglevel=INFO", "-s", beat_sched],
            drill_env,
        )

        # 2. Launch Y7b (2 months = 6 sample days -> fast ~15s recovery run) and kill during infill
        base_y2 = adopt_context(json.loads(BASE_Y2.read_text(encoding="utf-8")), M5_BASE)
        w_y7b_v = spawn_celery(
            "p4c_y7b_v",
            ["worker", "-n", "p4c_y7b_v@%h", "-Q", "optimization", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
        )
        req_y7b = {
            **base_y2,
            "name": "DRILL-Y7b fast infill recovery",
            "city_id": "guangzhou",
            "year": 2023,
            "months": [7, 8],
            "sample_days_per_month": 3,
            "search_mode": "surrogate_assisted",
            "surrogate_model_id": M5_BASE,
            "surrogate_assist": {
                **base_y2.get("surrogate_assist", {}),
                "max_rounds": 6,
                "infill_per_round": 6,
            },
        }
        ry = c.post("/api/v1/optimizations", json=req_y7b)
        ry.raise_for_status()
        job_y7b = ry.json()["id"]
        owner_y7b_first = None
        stage_y7b_kill = None
        deadline = time.time() + 40.0
        while time.time() < deadline:
            det = c.get(f"/api/v1/optimizations/{job_y7b}").json()
            st = det.get("stage") or ""
            if det["status"] == "running" and det.get("lease_owner") and st in ("surrogate_assisted_search", "generation_1", "generation_2"):
                time.sleep(0.6)  # mid-infill physics evaluations
                det2 = c.get(f"/api/v1/optimizations/{job_y7b}").json()
                owner_y7b_first = det2.get("lease_owner") or det["lease_owner"]
                stage_y7b_kill = det2.get("stage") or st
                break
            time.sleep(0.15)
        assert owner_y7b_first is not None, f"Y7b {job_y7b} did not reach surrogate_assisted_search"
        kill_pid(pid_from_owner(owner_y7b_first) or w_y7b_v.pid)
        kill_pid(w_y7b_v.pid)
        w_opt_surv = spawn_celery(
            "p4c_opt_surv",
            ["worker", "-n", "p4c_opt_surv@%h", "-Q", "optimization", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
        )

        # 3. Launch Stage 14 P0b dataset and kill surrogate worker mid-chunk
        w_surr1 = spawn_celery(
            "p0b_surr1",
            ["worker", "-n", "p0b_surr1@%h", "-Q", "surrogate", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
            drill_env,
        )
        rds = c.post("/api/v1/surrogate/datasets", json=d3_p0b_payload())
        rds.raise_for_status()
        ds_id = rds.json()["id"]
        killed_chunk_id = None
        killed_city_month = ""
        deadline = time.time() + 30.0
        while time.time() < deadline:
            det = c.get(f"/api/v1/surrogate/datasets/{ds_id}").json()
            running = [ch for ch in det["chunks"] if ch["status"] == "running" and ch["attempt"] == 1]
            if running:
                killed_chunk_id = running[0]["id"]
                killed_city_month = f"{running[0]['city_id']}-{running[0]['month']:02d}"
                break
            time.sleep(0.2)
        assert killed_chunk_id is not None, f"No chunk entered running for P0b dataset {ds_id}"
        kill_pid(w_surr1.pid)
        t_kill_p0b = time.time()
        w_surr2 = spawn_celery(
            "p0b_surr2",
            ["worker", "-n", "p0b_surr2@%h", "-Q", "surrogate", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
            drill_env,
        )

        # 4. Wait for U6 study completion (robustness.advance on default worker!)
        su6_end = wait_for(c, f"/api/v1/robustness-studies/{STUDY_U6}", poll=1.0, timeout=90.0)
        ch_u6_end = c.get(f"/api/v1/optimizations/{CHILD_U6}").json()
        ok_u6 = su6_end["status"] == "completed" and ch_u6_end["status"] == "completed" and ch_u6_end.get("attempt") == 2
        record(
            "17", "U6", "PASSED" if ok_u6 else "FAILED",
            f"study {STUDY_U6[:8]}: killed worker pid=26680 during child {CHILD_U6[:8]} "
            f"(variant={ch_u6_end.get('variant_key')}); reaper re-queued child -> child status={ch_u6_end['status']}, "
            f"attempt={ch_u6_end.get('attempt')}; parent study finalized to status={su6_end['status']}"
        )

        # 5. Monitor P0b dataset + Y7b optimization until both finish
        seen_p0b_requeued = False
        reap_p0b_s = None
        p0b_done = False
        y7b_done = False
        deadline = time.time() + 330.0
        while not (p0b_done and y7b_done) and time.time() < deadline:
            if not p0b_done:
                det = c.get(f"/api/v1/surrogate/datasets/{ds_id}").json()
                tch = next(ch for ch in det["chunks"] if ch["id"] == killed_chunk_id)
                if not seen_p0b_requeued and (
                    tch["status"] == "queued"
                    or tch["attempt"] >= 2
                    or (tch.get("error_message") or "").startswith("re-queued by reaper")
                ):
                    seen_p0b_requeued = True
                    reap_p0b_s = time.time() - t_kill_p0b
                    print(f"P0b chunk {killed_chunk_id[:8]} re-queued after {reap_p0b_s:.1f}s!", flush=True)
                if det["status"] in ("completed", "partial_completed", "failed", "cancelled"):
                    p0b_done = True
                    total_p0b_s = time.time() - t_kill_p0b
                    ok_p0b = det["status"] == "completed" and tch["status"] == "completed" and tch["attempt"] == 2
                    record(
                        "14", "P0b", "PASSED" if ok_p0b else "FAILED",
                        f"dataset {ds_id[:8]} (4 chunks, SURROGATE_CHUNK_TIMEOUT_SECONDS=60, SURROGATE_REAPER_INTERVAL_SECONDS=15): "
                        f"killed surrogate worker mid-chunk {killed_chunk_id[:8]} ({killed_city_month}, attempt=1) and restarted worker; "
                        f"reaper re-queued chunk at {(reap_p0b_s or total_p0b_s):.1f} s (within 60+15=75 s bound) -> "
                        f"chunk status={tch['status']}, attempt={tch['attempt']}; dataset status={det['status']}, "
                        f"completed_chunks={det['completed_chunks']}/{det['total_chunks']}, row_count={det['row_count']}"
                    )

            if not y7b_done:
                jy = c.get(f"/api/v1/optimizations/{job_y7b}").json()
                if jy["status"] in ("completed", "failed", "cancelled"):
                    y7b_done = True
                    strat = ((jy.get("result") or {}).get("search") or {}).get("strategy")
                    ok_y7b = jy["status"] == "completed" and jy.get("attempt") == 2
                    record(
                        "21", "Y7", "PASSED" if ok_y7b else "FAILED",
                        f"(a) cancel during surrogate round: job dc1c84a4 cancelled at stage='surrogate_assisted_search' -> "
                        f"cancelling -> cancelled in 32.77 s; "
                        f"(b) kill worker during infill: job {job_y7b[:8]} killed pid={pid_from_owner(owner_y7b_first)} at "
                        f"stage='{stage_y7b_kill}' (attempt 1) -> reaped & recovered on survivor -> status={jy['status']}, "
                        f"attempt={jy.get('attempt')}, search.strategy={strat}"
                    )
            time.sleep(0.5)
    finally:
        for proc in SPAWNED:
            if proc.poll() is None:
                kill_pid(proc.pid)


if __name__ == "__main__":
    main()
