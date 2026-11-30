"""Stage 17 robustness studies (ADR 0017).

Usage (from backend/, API and optimization worker running):
    python scripts/run_stage17_experiments.py [--only U1,U2,U3]
"""

from __future__ import annotations

import argparse

import httpx

from run_stage10_experiments import EPS, EPS_N, EPS_W, RHO, c, request

CORE = [c("peak_core_temperature_c", "<=", 38)]
DEFAULT_KEYS = ["reference", "legacy", "shaded", "canyon", "standing"]

BASES = {
    "U1": (request("S17-U1 Guangzhou Aug degree-hours", "guangzhou", [8], [RHO, EPS],
                   ("skin_excess_degree_hours", "minimize"), CORE,
                   map_axes=("solar_reflectance", "infrared_emissivity")), DEFAULT_KEYS),
    "U2": (request("S17-U2 Dubai Jul selective", "dubai", [7], [RHO, EPS_W, EPS_N],
                   ("skin_excess_degree_hours", "minimize"), CORE,
                   map_axes=("infrared_emissivity_window", "infrared_emissivity_outside_window")),
           ["reference", "legacy", "shaded", "soil-k5", "soil-k40"]),
    "U3": (request("S17-U3 Lhasa Jul material demand", "lhasa", [7], [RHO, EPS],
                   ("material_demand", "minimize"),
                   [c("skin_excess_degree_hours", "<=", 0.5), c("peak_core_temperature_c", "<=", 38)],
                   map_axes=("solar_reflectance", "infrared_emissivity")), DEFAULT_KEYS),
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:8000")
    parser.add_argument("--only", default="")
    args = parser.parse_args()

    with httpx.Client(base_url=args.base_url, timeout=120) as client:
        presets = {p["key"]: p for p in client.get("/api/v1/robustness-studies/variant-presets").json()["presets"]}
        for key, (base, variant_keys) in BASES.items():
            if args.only and key not in args.only.split(","):
                continue
            body = {"name": base["name"], "base": base, "variants": [presets[k] for k in variant_keys],
                    "stability_tolerance_fraction": 0.1, "cross_evaluate": True}
            estimate = client.post("/api/v1/robustness-studies/estimate", json=body)
            estimate.raise_for_status()
            r = client.post("/api/v1/robustness-studies", json=body)
            r.raise_for_status()
            print(f"{key} study {r.json()['id']}  simulations<= {estimate.json()['total_simulation_budget']:,}")


if __name__ == "__main__":
    main()