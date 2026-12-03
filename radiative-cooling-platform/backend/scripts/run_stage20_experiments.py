#!/usr/bin/env python
"""Stage 20 API experiment driver (ADR 0020)."""

from __future__ import annotations

import argparse
import os
import time
from pathlib import Path

import httpx

API_BASE = os.environ.get("API_BASE", "http://localhost:8000/api/v1")
OUT = Path(__file__).resolve().parents[1] / "docs" / "acceptance" / "stage-20"


def client() -> httpx.Client:
    return httpx.Client(base_url=API_BASE, timeout=120.0)


def wait(fetch, done, timeout_s: float, label: str):
    started = time.monotonic()
    while True:
        payload = fetch()
        if done(payload):
            return payload
        if time.monotonic() - started > timeout_s:
            raise SystemExit(f"timeout waiting for {label}")
        time.sleep(30)


def cmd_backfill(args) -> None:
    started = time.monotonic()
    with client() as api:
        api.post(
            f"/surrogate/datasets/{args.dataset_id}/backfill-anchors",
            params={"include_state": "true"},
        ).raise_for_status()

        def fetch():
            response = api.get(f"/surrogate/datasets/{args.dataset_id}")
            response.raise_for_status()
            return response.json()

        def done(detail):
            chunks = [
                c for c in detail["chunks"]
                if c["status"] == "completed" and c["row_count"] > 0
            ]
            ready = sum((c.get("anchor_format") or 0) >= 2 for c in chunks)
            print(f"  state anchors {ready}/{len(chunks)}", flush=True)
            return ready == len(chunks)

        wait(fetch, done, 6 * 3600, "state backfill")
    print(f"backfill complete in {time.monotonic() - started:.0f} s")


def cmd_train(args) -> None:
    body = {
        "name": args.name,
        "dataset_id": args.dataset_id,
        "target_mode": "anchored_residual",
        "feature_set": args.feature_set,
        "max_rows": args.max_rows,
    }
    with client() as api:
        response = api.post("/surrogate/models", json=body)
        if response.status_code >= 400:
            raise SystemExit(f"{response.status_code}: {response.text}")
        model_id = response.json()["id"]
        print(f"training {args.name}: {model_id}")

        def fetch():
            result = api.get(f"/surrogate/models/{model_id}")
            result.raise_for_status()
            return result.json()

        detail = wait(
            fetch,
            lambda d: d["status"] in ("completed", "failed"),
            18 * 3600,
            "training",
        )
        if detail["status"] == "failed":
            raise SystemExit(f"training failed: {detail['error_message']}")
        OUT.mkdir(parents=True, exist_ok=True)
        report = api.get(f"/surrogate/models/{model_id}/report.md").text
        (OUT / f"validation-report-{args.name}.md").write_text(report, encoding="utf-8")
        print(f"accepted uses: {detail['accepted_uses']}; report saved")


def main() -> None:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="command", required=True)

    backfill = sub.add_parser("backfill-state")
    backfill.add_argument("dataset_id")
    backfill.set_defaults(func=cmd_backfill)

    train = sub.add_parser("train")
    train.add_argument("dataset_id")
    train.add_argument("--name", required=True)
    train.add_argument(
        "--feature-set", default="regime_informed",
        choices=["base", "physics_informed", "regime_informed"],
    )
    train.add_argument("--max-rows", type=int, default=None)
    train.set_defaults(func=cmd_train)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
