"""Submit Gap 1 (Stage 20 regime_informed bundle-format-5 models on D1 and D4) and Gap 2 (selective 3-var dataset)."""

from __future__ import annotations

import json

from common import ACCEPTANCE, D1, EVIDENCE, M5_BASE, client

D4 = "11ded729-9c53-43b5-8297-f40c4f1e35ef"
c = client(120)

SELECTIVE_VARS = [
    {"name": "solar_reflectance", "lower": 0.3, "upper": 0.98},
    {"name": "infrared_emissivity_window", "lower": 0.5, "upper": 0.99},
    {"name": "infrared_emissivity_outside_window", "lower": 0.05, "upper": 0.99},
]


def main() -> None:
    # 1. Submit Stage 20 regime_informed model on D1 (single-year 2023, 192/192 state anchors ready)
    r_m6_d1 = c.post(
        "/api/v1/surrogate/models",
        json={
            "name": "S20-M6-D1-regime_informed",
            "dataset_id": D1,
            "target_mode": "anchored_residual",
            "feature_set": "regime_informed",
            "acceptance_basis": "in_domain",
            "max_rows": 200_000,
        },
    )
    r_m6_d1.raise_for_status()
    m6_d1_id = r_m6_d1.json()["id"]

    # 2. Submit Stage 20 regime_informed model on D4 (multi-year 2019+2021+2023, 576/576 state anchors ready)
    r_m6_d4 = c.post(
        "/api/v1/surrogate/models",
        json={
            "name": "S20-M6-D4-regime_informed",
            "dataset_id": D4,
            "target_mode": "anchored_residual",
            "feature_set": "regime_informed",
            "acceptance_basis": "in_domain",
            "max_rows": 250_000,
        },
    )
    r_m6_d4.raise_for_status()
    m6_d4_id = r_m6_d4.json()["id"]

    # 3. Build selective 3-variable dataset spec from M5_BASE context (matching Stage 21 Y5 Dubai Jul 3-var)
    ctx = c.get(f"/api/v1/surrogate/models/{M5_BASE}/context").json()
    base_mat = dict(ctx["base_material"])
    # Ensure base_material is valid when band emissivities are decision variables
    sel_ds_body = {
        "name": "S21-D6-selective-3var (8 cities x 4 seasons, 2023)",
        "city_ids": ["dubai", "riyadh", "phoenix", "delhi", "guangzhou", "cairo", "singapore", "sydney"],
        "year": 2023,
        "months": [1, 4, 7, 10],
        "sample_days_per_month": 3,
        "local_start_hour": ctx["local_start_hour"],
        "duration_minutes": ctx["duration_minutes"],
        "output_interval_minutes": ctx["output_interval_minutes"],
        "skin_threshold_c": ctx["skin_threshold_c"],
        "core_threshold_c": ctx["core_threshold_c"],
        "person": ctx["person"],
        "control_material": ctx["control_material"],
        "base_material": base_mat,
        "environment_assumptions": ctx["environment_assumptions"],
        "variables": SELECTIVE_VARS,
        "material_count": 64,
        "seed": 0,
    }
    r_est = c.post("/api/v1/surrogate/datasets/estimate", json=sel_ds_body)
    if r_est.status_code >= 400:
        raise SystemExit(f"Selective dataset estimate failed: {r_est.status_code} {r_est.text}")
    est = r_est.json()
    r_ds = c.post("/api/v1/surrogate/datasets", json=sel_ds_body)
    r_ds.raise_for_status()
    sel_ds_id = r_ds.json()["id"]

    # Also write docs/acceptance/stage-21/Y5-dubai-3var.json for run_stage21_experiments.py
    y5_json = {
        "name": "S21-Y5-Dubai-Jul-selective-3var",
        "city_id": "dubai",
        "year": 2023,
        "months": [7],
        "variables": SELECTIVE_VARS,
        "objective": {"metric": "skin_excess_degree_hours", "sense": "minimize"},
        "constraints": [{"metric": "peak_core_temperature_c", "operator": "<=", "threshold": 38.0}],
        "requirement_map": None,
        "population_multiplier": 10,
        "max_generations": 30,
        "initialization": "latinhypercube",
    }
    (ACCEPTANCE / "stage-21" / "Y5-dubai-3var.json").write_text(
        json.dumps(y5_json, indent=2), encoding="utf-8"
    )

    state = {
        "m6_d1_id": m6_d1_id,
        "m6_d4_id": m6_d4_id,
        "selective_dataset_id": sel_ds_id,
        "selective_estimate": est,
    }
    (EVIDENCE / "gap1_gap2_jobs.json").write_text(json.dumps(state, indent=2), encoding="utf-8")
    print(json.dumps(state, indent=2))


if __name__ == "__main__":
    main()
