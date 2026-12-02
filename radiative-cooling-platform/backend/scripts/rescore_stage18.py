"""Re-score stored Stage 18 atlas verifications under the ADR 0019 rank rule."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import httpx

COOLING = "annual_mean_skin_cooling_c"
MIN_SPEARMAN = 0.8
MIN_CITIES = 3


def stage18_verdict(metrics: list[dict]) -> bool | None:
    gated = [metric for metric in metrics if metric["limit"] is not None]
    if any(metric["count"] == 0 for metric in gated):
        return None
    verdict = True
    for metric in gated:
        passed = metric["mae"] is not None and metric["mae"] <= metric["limit"]
        if metric["metric"] == COOLING and metric["count"] >= MIN_CITIES:
            passed = passed and metric["spearman"] is not None and metric["spearman"] >= MIN_SPEARMAN
        verdict = verdict and passed
    return verdict


def label(value: bool | None) -> str:
    return {True: "PASSED", False: "FAILED", None: "NOT EVALUATED"}[value]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("atlas_ids", nargs="+")
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--out", default="docs/acceptance/stage-19/rescored")
    args = parser.parse_args()

    rows: list[str] = []
    raw: list[dict] = []
    with httpx.Client(base_url=args.base_url, timeout=120) as client:
        for atlas_id in args.atlas_ids:
            detail = client.get(f"/api/v1/surrogate/atlases/{atlas_id}")
            detail.raise_for_status()
            for record in detail.json()["verifications"]:
                response = client.get(
                    f"/api/v1/surrogate/atlases/{atlas_id}/verifications/{record['batch_id']}"
                )
                response.raise_for_status()
                comparison = response.json()
                raw.append(comparison)
                cooling = next(
                    metric for metric in comparison["metrics"]
                    if metric["metric"] == COOLING
                )
                rows.append(
                    f"| {atlas_id[:8]} | {comparison['label']} | {cooling['count']} | "
                    f"{cooling['mae']} | {cooling['limit']} | {cooling['spearman']} | "
                    f"{cooling.get('physics_spread')} | {cooling.get('rank_gated')} | "
                    f"{label(stage18_verdict(comparison['metrics']))} | {label(comparison['passed'])} |"
                )

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "rescored.json").write_text(json.dumps(raw, indent=2), encoding="utf-8")
    (out / "README.md").write_text("\n".join([
        "# Stage 18 verifications re-scored under ADR 0019",
        "",
        "Same physics batches; only the city rank gate differs.",
        "",
        "| atlas | material | n | MAE | limit | Spearman | physics spread | rank gated | Stage 18 | ADR 0019 |",
        "|---|---|---|---|---|---|---|---|---|---|",
        *rows,
    ]) + "\n", encoding="utf-8")
    print("\n".join(rows))


if __name__ == "__main__":
    main()
