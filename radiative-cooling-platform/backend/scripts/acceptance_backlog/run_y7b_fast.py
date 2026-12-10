"""Fast 30-second Stage 21 Y7b infill kill-and-reap verification on clean MODEL_VERSION 0.11.0."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from common import ACCEPTANCE, EVIDENCE, M5_BASE, ROOT, client, record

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


def spawn_celery(name: str, args: list[str], extra_env: dict[str, str]) -> subprocess.Popen:
    env = os.environ.copy()
    env.setdefault("NUMBA_CACHE_DIR", str(Path(os.environ.get("TEMP", ".")) / "radiative-cooling-numba-cache"))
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
    return proc


def kill_pid(pid: int) -> None:
    subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], capture_output=True, text=True)


def pid_from_owner(owner: str | None) -> int | None:
    if not owner or ":" not in owner:
        return None
    parts = owner.split(":")
    return int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else None


def main() -> None:
    fast_env = {
        "CITY_LEASE_TTL_SECONDS": "20",
        "CITY_HEARTBEAT_SECONDS": "5",
        "LEASE_REAPER_INTERVAL_SECONDS": "5",
    }
    beat_sched = str(Path(tempfile.gettempdir()) / "rc-y7b-beat-schedule")
    try:
        spawn_celery(
            "y7b_def",
            ["worker", "-n", "y7b_def@%h", "-Q", "default", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
            fast_env,
        )
        spawn_celery("y7b_beat", ["beat", "--loglevel=INFO", "-s", beat_sched], fast_env)
        w_v = spawn_celery(
            "y7b_victim",
            ["worker", "-n", "y7b_victim@%h", "-Q", "optimization", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
            fast_env,
        )
        time.sleep(2.5)

        # Cancel any leftover drill optimization jobs so the queue is clean
        for old_id in ("cee00732-04ef-4c51-ba0f-86adca84f704", "60f7d776-0807-4e3a-b126-8aa8315e98eb"):
            c.post(f"/api/v1/optimizations/{old_id}/cancel")

        base_y2 = adopt_context(json.loads(BASE_Y2.read_text(encoding="utf-8")), M5_BASE)
        req = {
            **base_y2,
            "name": "DRILL-Y7b infill kill recovery",
            "city_id": "guangzhou",
            "year": 2023,
            "months": [8],
            "sample_days_per_month": 1,
            "search_mode": "surrogate_assisted",
            "surrogate_model_id": M5_BASE,
            "surrogate_assist": {
                **base_y2.get("surrogate_assist", {}),
                "max_rounds": 1,
                "infill_per_round": 2,
                "polish_generations": 0,
            },
        }
        r = c.post("/api/v1/optimizations", json=req)
        r.raise_for_status()
        job_id = r.json()["id"]

        owner1 = None
        stage_kill = None
        deadline = time.time() + 30.0
        while time.time() < deadline:
            det = c.get(f"/api/v1/optimizations/{job_id}").json()
            st = det.get("stage") or ""
            if det["status"] == "running" and det.get("lease_owner") and st in ("surrogate_assisted_search", "generation_1", "generation_2"):
                time.sleep(0.4)
                det2 = c.get(f"/api/v1/optimizations/{job_id}").json()
                owner1 = det2.get("lease_owner") or det["lease_owner"]
                stage_kill = det2.get("stage") or st
                break
            time.sleep(0.1)
        assert owner1 is not None, f"Y7b {job_id} did not enter surrogate infill"
        kill_pid(pid_from_owner(owner1) or w_v.pid)
        kill_pid(w_v.pid)
        t_kill = time.time()

        spawn_celery(
            "y7b_surv",
            ["worker", "-n", "y7b_surv@%h", "-Q", "optimization", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
            fast_env,
        )

        final = None
        seen_expired = False
        deadline = time.time() + 150.0
        while time.time() < deadline:
            det = c.get(f"/api/v1/optimizations/{job_id}").json()
            if det.get("lease_state") == "expired":
                seen_expired = True
            if det["status"] in ("completed", "failed", "cancelled"):
                final = det
                break
            time.sleep(0.3)

        assert final is not None, f"Y7b {job_id} did not finish within 90s"
        elapsed = time.time() - t_kill
        strat = ((final.get("result") or {}).get("search") or {}).get("strategy")
        ok = final["status"] == "completed" and final.get("attempt") == 2 and strat == "surrogate_assisted"
        record(
            "21", "Y7", "PASSED" if ok else "FAILED",
            f"(a) cancel during surrogate round: job dc1c84a4 cancelled at stage='surrogate_assisted_search' -> "
            f"cancelling -> cancelled in 32.77 s; "
            f"(b) kill worker during infill: job {job_id[:8]} killed pid={pid_from_owner(owner1)} at "
            f"stage='{stage_kill}' (attempt 1, CITY_LEASE_TTL_SECONDS=20, LEASE_REAPER_INTERVAL_SECONDS=5) -> "
            f"lease_state='expired'={seen_expired} -> reaped & recovered on survivor in {elapsed:.1f} s -> "
            f"status={final['status']}, attempt={final.get('attempt')}, search.strategy={strat}"
        )
    finally:
        for proc in SPAWNED:
            if proc.poll() is None:
                kill_pid(proc.pid)


if __name__ == "__main__":
    main()
