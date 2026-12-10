"""Helper building the D3 smoke payload with 2 sample days x 64 materials (~9s/chunk) for P0b."""

from __future__ import annotations

PERSON = {
    "met": 2.8, "walking_speed_m_s": 1.11, "body_mass_kg": 70, "body_surface_area_m2": 1.8,
    "initial_core_temperature_c": 36.8, "initial_skin_temperature_c": 33.7, "position": "standing",
}
CONTROL = {
    "name": "Conventional clothing", "clothing_insulation_clo": 0.5, "solar_reflectance": 0.3,
    "solar_transmittance": 0, "infrared_emissivity": 0.9, "projected_solar_area_factor": 0.25,
}
BASE = {
    "name": "RC candidate", "clothing_insulation_clo": 0.4, "solar_reflectance": 0.9,
    "solar_transmittance": 0, "infrared_emissivity": 0.95, "projected_solar_area_factor": 0.25,
}
VARIABLES = [
    {"name": "solar_reflectance", "lower": 0.3, "upper": 0.98},
    {"name": "infrared_emissivity", "lower": 0.05, "upper": 0.99},
    {"name": "infrared_emissivity_ground_facing", "lower": 0.05, "upper": 0.99},
    {"name": "clothing_insulation_clo", "lower": 0.2, "upper": 0.8},
]


def d3_p0b_payload() -> dict:
    return {
        "name": "DRILL-P0b D3 chunk recovery smoke",
        "city_ids": ["dubai", "sydney"],
        "year": 2023,
        "months": [1, 7],
        "sample_days_per_month": 2,
        "local_start_hour": 12,
        "duration_minutes": 120,
        "output_interval_minutes": 5,
        "skin_threshold_c": 35,
        "core_threshold_c": 38,
        "person": PERSON,
        "control_material": CONTROL,
        "base_material": BASE,
        "variables": VARIABLES,
        "material_count": 64,
        "seed": 0,
    }
