"""Stage 16 experiments (ADR 0016).

Usage (from backend/, API and a surrogate worker running):
    python scripts/run_stage16_experiments.py --train <D1> [--max-rows 400000]
    python scripts/run_stage16_experiments.py --quantile-sweep <D1>     # optional R7
Then: evaluate_surrogate.py <M4> <D2> --out docs/acceptance/stage-16
      run_stage15_experiments.py --screen <M4>   and   --warm-start <M4>
"""

from __future__ import annotations

import argparse

import httpx


def body(dataset_id: str, feature_set: str, max_rows: int | None, **extra) -> dict:
    suffix = "".join(f"-{k[:1]}{v}" for k, v in extra.items())
    return {"name": f"S16-M4-anchored-{feature_set}{suffix}", "dataset_id": dataset_id,
            "feature_set": feature_set, "target_mode": "anchored_residual",
            "acceptance_basis": "in_domain", "max_rows": max_rows, **extra}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--train", default="")
    parser.add_argument("--quantile-sweep", default="")
    parser.add_argument("--max-rows", type=int, default=400_000)
    args = parser.parse_args()

    requests: list[dict] = []
    if args.train:
        requests += [body(args.train, fs, args.max_rows) for fs in ("physics_informed", "base")]
    if args.quantile_sweep:
        requests += [body(args.quantile_sweep, "physics_informed", args.max_rows, domain_quantile=q)
                     for q in (0.9, 0.99)]

    with httpx.Client(base_url=args.base_url, timeout=120) as client:
        for payload in requests:
            r = client.post("/api/v1/surrogate/models", json=payload)
            r.raise_for_status()
            print(f"model {payload['name']:48s} {r.json()['id']}")


if __name__ == "__main__":
    main()