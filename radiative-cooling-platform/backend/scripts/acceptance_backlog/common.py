"""Shared helpers for the acceptance backlog scripts."""

from __future__ import annotations

import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
ACCEPTANCE = ROOT / "docs" / "acceptance"
EVIDENCE = ACCEPTANCE / "backlog-evidence"
RESULTS = EVIDENCE / "results.jsonl"
API = "http://127.0.0.1:8000"

# Full ids (see docs/acceptance/backlog-inventory.md)
D1 = "b9046f14-8789-4fa7-bc4a-b2da3402fb89"
D2 = "e01149e0-c2ca-4b69-b226-d027e1ef6b3b"
M1 = "e9a245a1-e53a-4bc3-bb7e-ee6f9fc8e1ca"
M2_BASE = "074c8bff-42a4-499a-9d40-87335c7e80b0"
M3_BASE = "96363618-e6df-416d-a67e-70d18c471124"
M4_BASE = "a98e5b18-38fe-42bc-a9ac-419870089a91"
M4_PI = "b523cd56-68d9-4bc4-b2ba-94a286d9d942"
M5_BASE = "0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8"
M5_PI = "f4a625e3-8e03-4649-abad-35a89ceda61d"
ATLAS_2023 = "1ea8cb6b-69f9-4302-a167-4911fe7e017a"
ATLAS_2022 = "60d89080-d945-4450-8f6d-26553dabd29f"
ATLAS_S19_2022_M5 = "f88054f8-5241-4cf3-b749-3d426a2ca4a5"
R_BATCHES = {"R0": "52708d2a-892c-4962-bdcb-c3fb7ab9e8f4", "R1": "bdf5bc7c-76c7-4d14-9219-eee3427222ff",
             "R2": "ab3fce81-5ceb-40d7-83c5-a7be33cdf051", "R3": "99fbc007-776e-4820-9351-ba770418bacc",
             "R4": "0cb7f2bb-52a3-49c4-87e5-85f1dc34ce76"}


def client(timeout: float = 120.0) -> httpx.Client:
    return httpx.Client(base_url=API, timeout=timeout)


def record(stage: str, row: str, status: str, observed: str) -> None:
    """Append one measured result; the README cells are written from these lines."""
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    entry = {"stage": stage, "row": row, "status": status, "observed": observed,
             "recorded_at": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    with RESULTS.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print(f"[{stage} {row}] {status}: {observed[:300]}")


def timed(func, *args, **kwargs):
    start = time.perf_counter()
    value = func(*args, **kwargs)
    return value, (time.perf_counter() - start) * 1000.0


TERMINAL = {"completed", "failed", "cancelled", "partial_completed"}


def wait_for(c: httpx.Client, path: str, *, poll: float = 3.0, timeout: float = 3600.0,
             key: str = "status", states: set[str] | None = None) -> dict:
    deadline = time.time() + timeout
    while True:
        detail = c.get(path).json()
        if detail.get(key) in (states or TERMINAL):
            return detail
        if time.time() > deadline:
            raise TimeoutError(f"{path} stayed {detail.get(key)}")
        time.sleep(poll)
