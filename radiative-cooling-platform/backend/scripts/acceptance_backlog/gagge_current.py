"""Current-model Gagge benchmark for the Stage 3 golden-refresh record (acceptance backlog, Phase 1).

    python scripts/acceptance_backlog/gagge_current.py

Uses the same default scenario as tests/test_gagge_benchmark.py (60 min default fixture).
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from app.schemas.simulation import (  # noqa: E402
    EnvironmentInput, GaggeBenchmarkRequest, MaterialInput, PersonInput,
)
from app.services.gagge_benchmark import run_gagge_benchmark  # noqa: E402
from app.services.two_node import MODEL_VERSION  # noqa: E402

environment = EnvironmentInput(
    air_temperature_c=38.0, mean_radiant_temperature_c=45.0, sky_temperature_c=23.0,
    relative_humidity_percent=40.0, wind_speed_m_s=1.5, solar_radiation_w_m2=800.0, sky_view_factor=0.5,
)
person = PersonInput(met=2.6, body_surface_area_m2=1.8, initial_core_temperature_c=36.8,
                     initial_skin_temperature_c=33.7)
material = MaterialInput(
    name="Control", clothing_insulation_clo=0.5, solar_reflectance=0.4, solar_transmittance=0.0,
    infrared_emissivity=0.8, projected_solar_area_factor=0.25, absorbed_solar_to_body_fraction=0.35,
)
request = GaggeBenchmarkRequest(environment=environment, person=person, material=material)
result = run_gagge_benchmark(request)
print(f"MODEL_VERSION {MODEL_VERSION} duration_minutes {request.duration_minutes}")
print(f"core max|dT| {result.core_temperature.maximum_absolute_difference_c:.4f} C passed={result.core_temperature.passed}")
print(f"skin max|dT| {result.skin_temperature.maximum_absolute_difference_c:.4f} C passed={result.skin_temperature.passed}")
print(f"port parity max|dT| {result.reference_port_parity.maximum_absolute_difference_c:.6f} C")
print(f"overall passed={result.passed}")
