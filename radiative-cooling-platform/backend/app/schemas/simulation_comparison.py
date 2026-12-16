"""Schemas for multi-material and multi-city transient simulation comparison (Stage 23–24, ADR 0023/0024)."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field

DEFAULT_SKIN_THRESHOLD_C = 35.0
DEFAULT_CORE_THRESHOLD_C = 38.0
MIN_COMPARED_SIMULATIONS = 2
MAX_COMPARED_SIMULATIONS = 16

SIMULATION_COMPARISON_METRICS: tuple[str, ...] = (
    "average_skin_temperature_improvement_c",
    "final_skin_temperature_improvement_c",
    "final_core_temperature_improvement_c",
    "rc_peak_skin_temperature_c",
    "rc_peak_core_temperature_c",
    "rc_skin_excess_degree_hours",
    "skin_excess_degree_hours_avoided",
    "rc_core_excess_degree_hours",
    "core_excess_degree_hours_avoided",
    "rc_final_set_temperature_c",
    "final_set_temperature_improvement_c",
)


class SimulationComparisonMember(BaseModel):
    id: str
    city_id: str
    city_name: str
    start_time_local: datetime
    duration_minutes: int
    output_interval_minutes: int
    weather_source: str
    environment_label: str
    model_version: str | None = None
    control_material_name: str
    rc_material_name: str
    rc_solar_reflectance: float
    rc_infrared_emissivity: float
    rc_infrared_emissivity_window: float | None = None
    rc_infrared_emissivity_ground_facing: float | None = None
    rc_clothing_insulation_clo: float
    met: float
    walking_speed_m_s: float
    created_at: datetime


class SimulationMetricComparisonRow(BaseModel):
    metric: str
    values: list[float | None]
    deltas: list[float | None]


class SimulationSeriesPointComparison(BaseModel):
    minute: float
    rc_skin_temperature_c: list[float | None]
    rc_core_temperature_c: list[float | None]
    control_skin_temperature_c: list[float | None]
    skin_cooling_c: list[float | None]
    core_cooling_c: list[float | None]
    rc_clothing_surface_temperature_c: list[float | None]
    rc_longwave_radiation_w_m2: list[float | None]
    rc_evaporation_w_m2: list[float | None]
    rc_absorbed_solar_w_m2: list[float | None]
    # Stage 24 (ADR 0024): thermal comfort & cumulative exceedance channels.
    rc_set_temperature_c: list[float | None] = Field(default_factory=list)
    rc_thermal_sensation: list[float | None] = Field(default_factory=list)
    rc_cumulative_skin_excess_degree_hours: list[float | None] = Field(default_factory=list)
    # Stage 28 (ADR 0028): Gagge DISC discomfort & control core temperature channels.
    control_core_temperature_c: list[float | None] = Field(default_factory=list)
    rc_thermal_discomfort: list[float | None] = Field(default_factory=list)


class SimulationRequestDifference(BaseModel):
    field: str
    values: list[Any]


class SimulationComparisonResponse(BaseModel):
    baseline_job_id: str
    skin_threshold_c: float = Field(default=DEFAULT_SKIN_THRESHOLD_C)
    core_threshold_c: float = Field(default=DEFAULT_CORE_THRESHOLD_C)
    members: list[SimulationComparisonMember]
    metrics: list[str] = Field(default_factory=lambda: list(SIMULATION_COMPARISON_METRICS))
    metric_rows: list[SimulationMetricComparisonRow]
    aligned_minutes: list[float]
    time_series: list[SimulationSeriesPointComparison]
    request_differences: list[SimulationRequestDifference]
    warnings: list[str] = Field(default_factory=list)
