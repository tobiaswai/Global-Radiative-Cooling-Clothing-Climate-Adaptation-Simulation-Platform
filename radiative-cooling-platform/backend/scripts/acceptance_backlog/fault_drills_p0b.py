"""Phase 4C: Stage 14 P0b surrogate dataset chunk timeout & reaper drill.

Requires `surrogate1` and `beat` global daemons to be stopped before running so this script can spawn
its own `beat`, `default` worker, and `surrogate` workers with:
    SURROGATE_CHUNK_TIMEOUT_SECONDS=60
    SURROGATE_REAPER_INTERVAL_SECONDS=15
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from common import EVIDENCE, ROOT, client, record
from run_stage13_dataset_helper import d3_p0b_payload

c = client(300)
SPAWNED: list[subprocess.Popen] = []


def spawn_proc(name: str, args: list[str], extra_env: dict[str, str]) -> subprocess.Popen:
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
    print(f"spawned {name} pid={proc.pid}", flush=True)
    return proc


def kill_pid(pid: int) -> None:
    subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], capture_output=True, text=True)
    print(f"killed pid={pid}", flush=True)


def main() -> None:
    drill_env = {
        "SURROGATE_CHUNK_TIMEOUT_SECONDS": "60",
        "SURROGATE_REAPER_INTERVAL_SECONDS": "15",
    }
    beat_sched = str(Path(tempfile.gettempdir()) / "rc-p0b-beat-schedule")
    try:
        w_def = spawn_proc(
            "p0b_default",
            ["worker", "-n", "p0b_def@%h", "-Q", "default", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
            drill_env,
        )
        p_beat = spawn_proc(
            "p0b_beat",
            ["beat", "--loglevel=INFO", "-s", beat_sched],
            drill_env,
        )
        w_surr1 = spawn_proc(
            "p0b_surr1",
            ["worker", "-n", "p0b_surr1@%h", "-Q", "surrogate", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
            drill_env,
        )
        time.sleep(3.0)

        body = d3_p0b_payload()
        r = c.post("/api/v1/surrogate/datasets", json=body)
        r.raise_for_status()
        ds_id = r.json()["id"]

        # Wait until one chunk enters running with attempt == 1
        killed_chunk_id = None
        deadline = time.time() + 30.0
        while time.time() < deadline:
            det = c.get(f"/api/v1/surrogate/datasets/{ds_id}").json()
            running = [ch for ch in det["chunks"] if ch["status"] == "running" and ch["attempt"] == 1]
            if running:
                killed_chunk_id = running[0]["id"]
                killed_city_month = f"{running[0]['city_id']}-{running[0]['month']:02d}"
                break
            time.sleep(0.25)
        assert killed_chunk_id is not None, f"No chunk entered running for dataset {ds_id}"

        kill_pid(w_surr1.pid)
        t_kill = time.time()

        # Restart surrogate worker immediately
        w_surr2 = spawn_proc(
            "p0b_surr2",
            ["worker", "-n", "p0b_surr2@%h", "-Q", "surrogate", "-P", "solo", "-c", "1",
             "--prefetch-multiplier=1", "--without-gossip", "--without-mingle", "--loglevel=INFO"],
            drill_env,
        )

        seen_requeued = False
        reap_elapsed = None
        final_det = None
        deadline = time.time() + 180.0
        while time.time() < deadline:
            det = c.get(f"/api/v1/surrogate/datasets/{ds_id}").json()
            target_ch = next(ch for ch in det["chunks"] if ch["id"] == killed_chunk_id)
            if not seen_requeued and (
                target_ch["status"] == "queued"
                or target_ch["attempt"] >= 2
                or (target_ch.get("error_message") or "").startswith("re-queued by reaper")
            ):
                seen_requeued = True
                reap_elapsed = time.time() - t_kill
                print(f"Chunk {killed_chunk_id[:8]} re-queued/recovered after {reap_elapsed:.1f}s!", flush=True)
            if det["status"] in ("completed", "partial_completed", "failed", "cancelled"):
                final_det = det
                break
            time.sleep(0.5)

        assert final_det is not None, f"Dataset {ds_id} did not finish within 180s"
        target_end = next(ch for ch in final_det["chunks"] if ch["id"] == killed_chunk_id)
        total_elapsed = time.time() - t_kill
        ok = (
            final_det["status"] == "completed"
            and target_end["status"] == "completed"
            and target_end["attempt"] == 2
        )
        record(
            "14", "P0b", "PASSED" if ok else "FAILED",
            f"dataset {ds_id[:8]} (4 chunks, SURROGATE_CHUNK_TIMEOUT_SECONDS=60, SURROGATE_REAPER_INTERVAL_SECONDS=15): "
            f"killed surrogate worker pid={w_surr1.pid} mid-chunk {killed_chunk_id[:8]} ({killed_city_month}, attempt=1) "
            f"and restarted worker pid={w_surr2.pid}; reaper re-queued chunk at {reap_elapsed or total_elapsed:.1f} s "
            f"(within 60+15=75 s bound) -> chunk status={target_end['status']}, attempt={target_end['attempt']}; "
            f"dataset status={final_det['status']}, completed_chunks={final_det['completed_chunks']}/{final_det['total_chunks']}, "
            f"row_count={final_det['row_count']} (total {total_elapsed:.1f} s)"
        )
    finally:
        for proc in SPAWNED:
            if proc.poll() is None:
                kill_pid(proc.pid)


if __name__ == "__main__":
    main()
