"""Stage 21 experiments: surrogate-assisted vs physics differential evolution."""

from __future__ import annotations

import argparse
import json
import statistics
import time
from pathlib import Path

import httpx

CONTEXT_FIELDS = (
    "person", "control_material", "base_material", "environment_assumptions",
    "local_start_hour", "duration_minutes", "output_interval_minutes",
    "skin_threshold_c", "core_threshold_c",
)
TERMINAL = {"completed", "failed", "cancelled"}
OBJECTIVE_TOLERANCE = 0.05
VIOLATION_TOLERANCE = 0.05
MAX_MEDIAN_RATIO = 0.35


def adopt_context(client: httpx.Client, base: dict, model_id: str) -> dict:
    response = client.get(f"/api/v1/surrogate/models/{model_id}/context")
    response.raise_for_status()
    context = response.json()
    return {**base, **{key: context[key] for key in CONTEXT_FIELDS},
            "variables": base.get("variables", context["variables"])}


def submit(client: httpx.Client, request: dict) -> str:
    response = client.post("/api/v1/optimizations", json=request)
    if response.status_code >= 400:
        raise SystemExit(f"submission failed: {response.status_code} {response.text}")
    return response.json()["id"]


def wait(client: httpx.Client, ids: list[str], poll: float) -> dict[str, dict]:
    done: dict[str, dict] = {}
    while len(done) < len(ids):
        for job_id in ids:
            if job_id in done:
                continue
            detail = client.get(f"/api/v1/optimizations/{job_id}").json()
            if detail["status"] in TERMINAL:
                done[job_id] = detail
        if len(done) < len(ids):
            time.sleep(poll)
    return done


def compare(physics: dict, assisted: dict) -> dict:
    p, a = physics["result"], assisted["result"]
    sign = -1.0 if p["objective"]["sense"] == "maximize" else 1.0
    scale = p["objective_scale"] or 1.0
    pb, ab = p["best"], a["best"]
    if pb["feasible"] and ab["feasible"]:
        delta = sign * (ab["objective_value"] - pb["objective_value"]) / scale
        ok = delta <= OBJECTIVE_TOLERANCE
    elif not pb["feasible"] and not ab["feasible"]:
        delta = (ab["constraint_violation"] or 0.0) - (pb["constraint_violation"] or 0.0)
        ok = delta <= VIOLATION_TOLERANCE
    else:
        delta, ok = None, ab["feasible"]
    search = a.get("search") or {}
    return {
        "verdicts": f'{p["verdict"]} / {a["verdict"]}',
        "delta": delta,
        "ok": ok,
        "evals": (p["evaluation_count"], a["evaluation_count"]),
        "ratio": a["evaluation_count"] / max(1, p["evaluation_count"]),
        "strategy": search.get("strategy"),
        "stop": search.get("stop_reason"),
        "rounds": len(search.get("rounds", [])),
        "best": (pb["parameters"], ab["parameters"]),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--api", default="http://localhost:8000")
    parser.add_argument("--model", required=True)
    parser.add_argument("--base", required=True, type=Path)
    parser.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    parser.add_argument("--ranking", choices=["point", "pessimistic"], default="pessimistic")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--poll", type=float, default=15.0)
    args = parser.parse_args()

    with httpx.Client(base_url=args.api, timeout=60.0) as client:
        base = adopt_context(client, json.loads(args.base.read_text(encoding="utf-8")), args.model)
        pairs = []
        for seed in args.seeds:
            physics = {**base, "name": f'{base.get("name", "Y")} physics seed {seed}', "seed": seed}
            assisted = {
                **physics,
                "name": f'{base.get("name", "Y")} assisted seed {seed}',
                "search_mode": "surrogate_assisted",
                "surrogate_model_id": args.model,
                "surrogate_assist": {
                    **base.get("surrogate_assist", {}),
                    "ranking": args.ranking,
                },
            }
            pairs.append((seed, submit(client, physics), submit(client, assisted)))
        details = wait(client, [job_id for _, physics_id, assisted_id in pairs
                                for job_id in (physics_id, assisted_id)], args.poll)

    rows, ratios, passed = [], [], True
    for seed, physics_id, assisted_id in pairs:
        physics, assisted = details[physics_id], details[assisted_id]
        if physics["status"] != "completed" or assisted["status"] != "completed":
            rows.append(f"| {seed} | {physics['status']} / {assisted['status']} | — | — | — | — | — | NO |")
            passed = False
            continue
        comparison = compare(physics, assisted)
        ratios.append(comparison["ratio"])
        passed &= comparison["ok"] and comparison["strategy"] == "surrogate_assisted"
        delta = "—" if comparison["delta"] is None else f'{comparison["delta"]:+.4f}'
        rows.append(
            f'| {seed} | {comparison["verdicts"]} | {delta} | '
            f'{comparison["evals"][0]} / {comparison["evals"][1]} | '
            f'{comparison["ratio"]:.3f} | '
            f'{comparison["strategy"]} ({comparison["stop"]}, {comparison["rounds"]} rounds) | '
            f'{comparison["best"][1]} | {"yes" if comparison["ok"] else "NO"} |'
        )
    median = statistics.median(ratios) if ratios else float("nan")
    passed &= bool(ratios) and median <= MAX_MEDIAN_RATIO

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join([
        f"# {args.base.stem}: surrogate-assisted vs physics DE", "",
        f"Model `{args.model}`, ranking `{args.ranking}`. Gates: objective Delta <= "
        f"{OBJECTIVE_TOLERANCE} scale units (violation Delta <= {VIOLATION_TOLERANCE} "
        f"when both infeasible), median evaluation ratio <= {MAX_MEDIAN_RATIO}.", "",
        "| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | "
        "ratio | search | assisted best | pass |",
        "|---|---|---|---|---|---|---|---|",
        *rows, "",
        f"Median evaluation ratio: {median:.3f}",
        f"**Verdict: {'PASSED' if passed else 'FAILED'}**", "",
    ]), encoding="utf-8")
    print(args.out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
