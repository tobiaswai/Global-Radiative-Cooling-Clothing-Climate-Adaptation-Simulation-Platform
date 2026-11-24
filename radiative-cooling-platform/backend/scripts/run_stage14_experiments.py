"""Stage 14 experiments.

Usage (from backend/):
    python scripts/run_stage14_experiments.py --surrogate <D1_dataset_id> [--max-rows 400000]
    python scripts/run_stage14_experiments.py --robustness
"""

from __future__ import annotations

import argparse

import httpx

from run_stage13_experiments import ALL_CITIES, BASE, CONTROL, PERSON


def batch(name, *, person=PERSON, environment=None, months=(6, 8)):
    body = {"name": name, "city_ids": ALL_CITIES, "year": 2023, "start_month": months[0],
            "end_month": months[1], "analysis_resolution": "representative", "sample_days_per_month": 3,
            "local_start_hour": 12, "duration_minutes": 120, "output_interval_minutes": 10,
            "skin_threshold_c": 35, "core_threshold_c": 38, "person": person,
            "control_material": CONTROL, "rc_material": BASE}
    if environment is not None:
        body["environment_assumptions"] = environment
    return body


ROBUSTNESS = {
    "R0": batch("S14-R0 physical default, moderate walk"),
    "R1": batch("S14-R1 legacy_stage1", environment={
        "mean_radiant_temperature_method": "air_plus_solar_linear", "sky_temperature_method": "humidity_offset"}),
    "R2": batch("S14-R2 shaded surroundings (T_surround = T_air)",
                environment={"mean_radiant_temperature_method": "equal_to_air"}),
    "R3": batch("S14-R3 street-canyon proxy (sky view 0.3)", environment={"sky_view_factor": 0.3}),
    "R4": batch("S14-R4 standing still", person={**PERSON, "met": 1.4, "walking_speed_m_s": 0.0}),
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--frontend-url", default="http://localhost:3000")
    parser.add_argument("--surrogate", default="")
    parser.add_argument("--max-rows", type=int, default=400_000)
    parser.add_argument("--robustness", action="store_true")
    args = parser.parse_args()

    with httpx.Client(base_url=args.base_url, timeout=120) as client:
        if args.surrogate:
            for feature_set in ("base", "physics_informed"):
                r = client.post("/api/v1/surrogate/models", json={
                    "name": f"S14-M2-{feature_set}", "dataset_id": args.surrogate,
                    "feature_set": feature_set, "max_rows": args.max_rows})
                r.raise_for_status()
                print(f"model {feature_set:17s} {r.json()['id']}")
        if args.robustness:
            ids = []
            for key, body in ROBUSTNESS.items():
                r = client.post("/api/v1/global-batches", json=body)
                r.raise_for_status()
                ids.append(r.json()["id"])
                print(f"{key} batch {ids[-1]}  {body['name']}")
            print(f"compare: {args.frontend_url}/global-analysis/compare?ids={','.join(ids)}")


if __name__ == "__main__":
    main()