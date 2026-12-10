"""Self-contained runner for the temporary MODEL_VERSION='0.11.0-drill' window.

Spawns temporary uvicorn + celery worker with the bumped MODEL_VERSION, waits for HTTP readiness,
invokes version_bump_drills.py --run, and terminates all spawned processes in finally.
"""

from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

import httpx

from common import API, EVIDENCE, ROOT

SPAWNED: list[subprocess.Popen] = []


def spawn(name: str, cmd: list[str]) -> subprocess.Popen:
    env = os.environ.copy()
    env.setdefault("NUMBA_CACHE_DIR", str(Path(os.environ.get("TEMP", ".")) / "radiative-cooling-numba-cache"))
    log_dir = EVIDENCE / "worker-logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = (log_dir / f"{name}.log").open("w", encoding="utf-8")
    proc = subprocess.Popen(cmd, cwd=str(ROOT), env=env, stdout=log_file, stderr=subprocess.STDOUT)
    SPAWNED.append(proc)
    print(f"spawned {name} pid={proc.pid}", flush=True)
    return proc


def kill_pid(pid: int) -> None:
    subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)], capture_output=True, text=True)


def main() -> None:
    try:
        spawn("p5_api", [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000"])
        spawn(
            "p5_worker",
            [
                sys.executable, "-m", "celery", "-A", "app.worker.celery_app", "worker",
                "-n", "p5_worker@%h", "-Q", "default,global_standard,optimization",
                "-P", "solo", "-c", "1", "--prefetch-multiplier=1",
                "--without-gossip", "--without-mingle", "--loglevel=INFO",
            ],
        )

        # Wait for API readiness
        ready = False
        with httpx.Client(base_url=API, timeout=10.0) as c:
            for _ in range(40):
                try:
                    r = c.get("/api/v1/weather/cities")
                    if r.status_code == 200:
                        ready = True
                        break
                except Exception:  # noqa: BLE001
                    pass
                time.sleep(0.5)
        assert ready, "0.11.0-drill API did not become ready"

        subprocess.run(
            [sys.executable, "scripts/acceptance_backlog/version_bump_drills.py", "--run"],
            cwd=str(ROOT),
            check=True,
        )
    finally:
        for proc in SPAWNED:
            if proc.poll() is None:
                kill_pid(proc.pid)


if __name__ == "__main__":
    main()
