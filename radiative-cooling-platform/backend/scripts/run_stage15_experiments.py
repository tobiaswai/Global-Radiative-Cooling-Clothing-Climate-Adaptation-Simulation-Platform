"""Stage 15 experiments (ADR 0014, 0015).

Usage (from backend/, API and a surrogate worker running):
    python scripts/run_stage15_experiments.py --backfill <D1>,<D2>
    python scripts/run_stage15_experiments.py --train <D1> [--max-rows 400000]
    python scripts/run_stage15_experiments.py --screen <model_id>
    python scripts/run_stage15_experiments.py --warm-start <model_id> [--seeds 1,2,3,4,5]
"""

from __future__ import annotations

import argparse

import httpx

HOT_CITIES = ["dubai", "riyadh", "phoenix", "delhi", "cairo"]
CORE_LIMIT = {"metric": "peak_core_temperature_c", "operator": "<=", "threshold": 38.5}


def train_bodies(dataset_id: str, max_rows: int | None) -> list[dict]:
    return [
        {"name": f"S15-M3-anchored-{feature_set}", "dataset_id": dataset_id, "feature_set": feature_set,
         "target_mode": "anchored_residual", "max_rows": max_rows}
        for feature_set in ("physics_informed", "base")
    ]


def screening_bodies(model_id: str) -> dict[str, dict]:
    base = {"model_id": model_id, "year": 2023, "sample_days_per_month": 3, "material_count": 1024,
            "seed": 0, "top_k": 10, "audit_count": 10, "physics_verify": True}
    s1 = {**base, "name": "S15-S1 hot cities Jun-Aug, min skin excess (pessimistic)", "city_ids": HOT_CITIES,
          "months": [6, 7, 8], "objective": {"metric": "skin_excess_degree_hours", "sense": "minimize"},
          "constraints": [CORE_LIMIT], "ranking": "pessimistic"}
    return {
        "S1": s1,
        "S2": {**base, "name": "S15-S2 Guangzhou Aug, least demanding garment", "city_ids": ["guangzhou"],
               "months": [8], "objective": {"metric": "material_demand", "sense": "minimize"},
               "constraints": [{"metric": "mean_skin_cooling_c", "operator": ">=", "threshold": 1.0}],
               "ranking": "pessimistic"},
        "S3": {**s1, "name": "S15-S3 = S1 with point ranking", "ranking": "point"},
        "S4": {**s1, "name": "S15-S4 = S1 on 2022 weather", "year": 2022},
    }


def optimization_body(context: dict, strategy: str, seed: int, model_id: str) -> dict:
    ranges = {v["name"]: v for v in context["variables"]}
    variables = [{"name": n, "lower": ranges[n]["lower"], "upper": ranges[n]["upper"]}
                 for n in ("solar_reflectance", "infrared_emissivity") if n in ranges]
    fixed = ("local_start_hour", "duration_minutes", "output_interval_minutes", "skin_threshold_c",
             "core_threshold_c", "person", "control_material", "base_material", "environment_assumptions")
    return {
        "name": f"S15-W1 {strategy} seed {seed}", "city_id": "guangzhou", "year": context["year"],
        "months": [8], "sample_days_per_month": 3, **{k: context[k] for k in fixed},
        "variables": variables,
        "objective": {"metric": "skin_excess_degree_hours", "sense": "minimize"},
        "constraints": [CORE_LIMIT],
        "population_multiplier": 10, "max_generations": 30, "seed": seed, "requirement_map": None,
        "initialization": strategy, "surrogate_model_id": model_id if strategy == "surrogate" else None,
        "surrogate_candidate_count": 1024, "surrogate_init_fraction": 0.5,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--backfill", default="")
    parser.add_argument("--train", default="")
    parser.add_argument("--max-rows", type=int, default=400_000)
    parser.add_argument("--screen", default="")
    parser.add_argument("--only", default="")
    parser.add_argument("--warm-start", default="")
    parser.add_argument("--seeds", default="1,2,3,4,5")
    args = parser.parse_args()

    with httpx.Client(base_url=args.base_url, timeout=120) as client:
        for dataset_id in filter(None, args.backfill.split(",")):
            r = client.post(f"/api/v1/surrogate/datasets/{dataset_id}/backfill-anchors")
            r.raise_for_status()
            body = r.json()
            print(f"backfill {dataset_id}: anchored {body['anchored_chunks']} / {body['completed_chunks']} (re-poll)")

        if args.train:
            for body in train_bodies(args.train, args.max_rows):
                r = client.post("/api/v1/surrogate/models", json=body)
                r.raise_for_status()
                print(f"model {body['name']:36s} {r.json()['id']}")

        if args.screen:
            for key, body in screening_bodies(args.screen).items():
                if args.only and key not in args.only.split(","):
                    continue
                estimate = client.post("/api/v1/surrogate/screenings/estimate", json=body)
                estimate.raise_for_status()
                r = client.post("/api/v1/surrogate/screenings", json=body)
                r.raise_for_status()
                e = estimate.json()
                print(f"{key} screening {r.json()['id']}  physics={e['context_simulations'] + e['verification_simulations']:,} "
                      f"full={e['full_physics_equivalent_simulations']:,}")

        if args.warm_start:
            context = client.get(f"/api/v1/surrogate/models/{args.warm_start}/context")
            context.raise_for_status()
            for seed in (int(s) for s in args.seeds.split(",")):
                for strategy in ("latinhypercube", "surrogate"):
                    r = client.post("/api/v1/optimizations",
                                    json=optimization_body(context.json(), strategy, seed, args.warm_start))
                    r.raise_for_status()
                    print(f"W1 {strategy:15s} seed {seed}: {r.json()['id']}")


if __name__ == "__main__":
    main()