"""Paired comparison of Latin hypercube vs surrogate-initialised DE (Stage 15, Q5).

For each seed: physics evaluations needed to reach the LHS run's final best
penalised objective (within --tolerance), and both final values.

Usage: python scripts/summarize_warm_start.py [--prefix "S15-W1"] [--out docs/acceptance/stage-15]
"""

from __future__ import annotations

import argparse
import re
import statistics
from pathlib import Path

import httpx

NAME = re.compile(r"(?P<prefix>.+) (?P<strategy>latinhypercube|surrogate) seed (?P<seed>\d+)$")


def evaluations_to(history: list[dict], target: float) -> int | None:
    for record in history:
        if record["penalised_objective"] <= target:
            return record["evaluation_count"]
    return None


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--prefix", default="S15-W1")
    parser.add_argument("--tolerance", type=float, default=1e-3)
    parser.add_argument("--out", default="docs/acceptance/stage-15")
    args = parser.parse_args()

    runs: dict[int, dict[str, dict]] = {}
    with httpx.Client(base_url=args.base_url, timeout=120) as client:
        items: list[dict] = []
        offset = 0
        while True:  # the list is paged; early runs are beyond the first 100 newest jobs
            page = client.get("/api/v1/optimizations", params={"limit": 100, "offset": offset}).json()
            items.extend(page["items"])
            offset += len(page["items"])
            if not page["items"] or offset >= page.get("total", offset):
                break
        for item in items:
            match = NAME.match(item["name"])
            if not match or match["prefix"] != args.prefix or item["status"] != "completed":
                continue
            detail = client.get(f"/api/v1/optimizations/{item['id']}").json()
            runs.setdefault(int(match["seed"]), {})[match["strategy"]] = detail

    lines = [f"# Warm start – {args.prefix}", "",
             "| seed | LHS final | surrogate final | evals LHS -> target | evals surrogate -> target | init used |",
             "|---|---|---|---|---|---|"]
    ratios = []
    for seed in sorted(runs):
        pair = runs[seed]
        if {"latinhypercube", "surrogate"} - set(pair):
            continue
        lhs, sur = pair["latinhypercube"], pair["surrogate"]
        lhs_final = lhs["history"][-1]["penalised_objective"]
        sur_final = sur["history"][-1]["penalised_objective"]
        target = lhs_final + args.tolerance * max(1.0, abs(lhs_final))
        e_lhs, e_sur = evaluations_to(lhs["history"], target), evaluations_to(sur["history"], target)
        used = ((sur.get("result") or {}).get("initialization") or {}).get("strategy")
        if e_lhs and e_sur:
            ratios.append(e_sur / e_lhs)
        lines.append(f"| {seed} | {lhs_final:.5f} | {sur_final:.5f} | {e_lhs} | {e_sur} | {used} |")

    if ratios:
        lines += ["", f"Median evaluation ratio (surrogate / LHS) to reach the LHS final: "
                      f"**{statistics.median(ratios):.2f}** over {len(ratios)} seed(s).",
                  "Acceptance Q5: median ratio <= 0.7 and surrogate final <= LHS final + tolerance in every seed."]
    out = Path(args.out) / "warm-start-summary.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()