"""Stage 19: multi-year surrogate training and temporal validation (ADR 0019)."""

from __future__ import annotations

import argparse
import sys

import httpx

TRAINING_YEARS = [2019, 2021, 2023]
ALL_MONTHS = list(range(1, 13))
ALL_CITIES = [
    "cairo", "darwin", "delhi", "dubai", "guangzhou", "houston", "lagos", "lhasa",
    "manaus", "mexico-city", "nairobi", "phoenix", "riyadh", "sao-paulo", "singapore", "sydney",
]


def from_context(context: dict, *, name: str, cities: list[str], years: list[int],
                 days: int, materials: int, seed: int | None) -> dict:
    body = dict(context)
    body.update(name=name, city_ids=cities, year=years[-1], years=years, months=ALL_MONTHS,
                sample_days_per_month=days, material_count=materials)
    if seed is not None:
        body["seed"] = seed
    return body


def submit_dataset(client: httpx.Client, key: str, body: dict) -> None:
    estimate = client.post("/api/v1/surrogate/datasets/estimate", json=body)
    if estimate.status_code >= 400:
        sys.exit(f"{key} estimate failed: {estimate.status_code} {estimate.text}")
    print(f"{key} estimate: " + ", ".join(
        f"{name}={value}" for name, value in estimate.json().items()
        if isinstance(value, (int, float))
    ))
    created = client.post("/api/v1/surrogate/datasets", json=body)
    if created.status_code >= 400:
        sys.exit(f"{key} create failed: {created.status_code} {created.text}")
    print(f"{key} dataset {created.json()['id']}  years={body['years']}  cities={len(body['city_ids'])}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--base-url", default="http://localhost:8000")
    p.add_argument("--datasets", action="store_true")
    p.add_argument("--context-model", default="")
    p.add_argument("--days", type=int, default=2)
    p.add_argument("--materials", type=int, default=512)
    p.add_argument("--holdout-year", type=int, default=2024)
    p.add_argument("--holdout-cities", default="dubai,guangzhou,lhasa,sydney")
    p.add_argument("--train", default="")
    p.add_argument("--max-rows", type=int, default=400_000)
    p.add_argument("--atlases", default="")
    p.add_argument("--years", default="2022,2023,2024")
    args = p.parse_args()

    with httpx.Client(base_url=args.base_url, timeout=300) as client:
        if args.datasets:
            if not args.context_model:
                sys.exit("--datasets needs --context-model <M4>")
            r = client.get(f"/api/v1/surrogate/models/{args.context_model}/context")
            r.raise_for_status()
            context = r.json()
            submit_dataset(client, "D4", from_context(
                context, name="S19-D4 training, 16 cities, 2019+2021+2023", cities=ALL_CITIES,
                years=TRAINING_YEARS, days=args.days, materials=args.materials, seed=None,
            ))
            submit_dataset(client, "D5", from_context(
                context, name=f"S19-D5 temporal hold-out, {args.holdout_year}",
                cities=args.holdout_cities.split(","), years=[args.holdout_year],
                days=1, materials=64, seed=7,
            ))

        if args.train:
            for feature_set in ("physics_informed", "base"):
                body = {
                    "name": f"S19-M5-anchored-{feature_set}", "dataset_id": args.train,
                    "feature_set": feature_set, "target_mode": "anchored_residual",
                    "acceptance_basis": "in_domain", "max_rows": args.max_rows or None,
                }
                r = client.post("/api/v1/surrogate/models", json=body)
                if r.status_code >= 400:
                    sys.exit(f"training {feature_set} failed: {r.status_code} {r.text}")
                print(f"model {body['name']:36s} {r.json()['id']}")

        if args.atlases:
            for year in (int(value) for value in args.years.split(",")):
                body = {"name": f"S19-A {year} {args.atlases[:8]}", "model_id": args.atlases, "year": year}
                estimate = client.post("/api/v1/surrogate/atlases/estimate", json=body)
                estimate.raise_for_status()
                r = client.post("/api/v1/surrogate/atlases", json=body)
                r.raise_for_status()
                est = estimate.json()
                print(f"atlas {year} {r.json()['id']}  temporal={est['temporal_status']}  "
                      f"training_years={est['training_years']}  context_simulations={est['context_simulations']}")


if __name__ == "__main__":
    main()
