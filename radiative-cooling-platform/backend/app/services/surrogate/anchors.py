"""Physics anchors for residual surrogates (Stage 15/20).

Anchor runs contain the base-garment metric vector and, for format 2, time-weighted
thermoregulatory state features.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from typing import Any, get_args

from app.schemas.optimization import MetricName
from app.schemas.simulation import MaterialInput, ScenarioResult
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.exposure_statistics import time_weighted_mean
from app.services.model_parameters import get_parameter_value
from app.services.optimization.metrics import fraction_above
from app.services.optimization.variables import candidate_material, variable_value

ANCHOR_PREFIX = "anchor_"
ANCHOR_KEYS: tuple[str, ...] = ("city_id", "sample_date")
CLASSIC_ANCHOR_METRICS: tuple[str, ...] = (
    "mean_skin_temperature_c",
    "peak_skin_temperature_c",
    "peak_core_temperature_c",
    "skin_exceedance_fraction",
    "core_exceedance_fraction",
    "skin_excess_degree_hours",
    "core_excess_degree_hours",
    "mean_skin_cooling_c",
    "mean_core_cooling_c",
)
OPTIONAL_SET_ANCHOR_METRICS: tuple[str, ...] = (
    "mean_set_temperature_c",
    "peak_set_temperature_c",
    "mean_set_cooling_c",
    "set_discomfort_degree_hours",
    "set_cold_degree_hours",
    "mean_comfort_benefit_degree_hours",
    "mean_environmental_heat_load_w_m2",
    "mean_heat_load_reduction_w_m2",
    "mean_sweat_loss_g",
    "peak_dehydration_percent",
)
METRICS: tuple[str, ...] = get_args(MetricName)

REGIME_FEATURE_SET = "regime_informed"
ANCHOR_FORMAT_METRICS = 1
ANCHOR_FORMAT_STATE = 2
SKIN_SETPOINT_C = get_parameter_value("skin_setpoint_temperature")


def anchor_column(metric: str) -> str:
    return f"{ANCHOR_PREFIX}{metric}"


# Preserves exact 9-column compatibility with all pre-Stage-28 Parquet datasets & bundles.
ANCHOR_COLUMNS: tuple[str, ...] = tuple(anchor_column(m) for m in CLASSIC_ANCHOR_METRICS)
ALL_ANCHOR_COLUMNS: tuple[str, ...] = tuple(anchor_column(m) for m in METRICS)
ANCHOR_STATE_COLUMNS: tuple[str, ...] = (
    "anchor_state_skin_wettedness_mean",
    "anchor_state_evaporative_reserve_mean",
    "anchor_state_skin_blood_flow_mean",
    "anchor_state_skin_below_setpoint_fraction",
    "anchor_state_convection_mean_w_m2",
    "anchor_state_longwave_mean_w_m2",
    "anchor_state_absorbed_solar_mean_w_m2",
    "anchor_state_core_to_skin_mean_w_m2",
)


def uses_anchor_state(source: Mapping[str, Any] | str | None) -> bool:
    feature_set = source if isinstance(source, str) or source is None else source.get("feature_set")
    return feature_set == REGIME_FEATURE_SET


def base_parameters(spec: SurrogateDatasetCreate) -> dict[str, float]:
    return {name: variable_value(spec.base_material, name) for name in spec.variable_names}


def anchor_material(spec: SurrogateDatasetCreate) -> MaterialInput:
    return candidate_material(spec.base_material, base_parameters(spec))


def anchor_values(metrics) -> dict[str, float]:
    out: dict[str, float] = {}
    for m in CLASSIC_ANCHOR_METRICS:
        out[anchor_column(m)] = float(getattr(metrics, m))
    for m in OPTIONAL_SET_ANCHOR_METRICS:
        val = getattr(metrics, m, None)
        if val is not None:
            out[anchor_column(m)] = float(val)
    return out


def _mean(minutes, values) -> float:
    pairs = [(float(m), float(v)) for m, v in zip(minutes, values)
             if v is not None and math.isfinite(float(v))]
    if not pairs:
        return math.nan
    return float(time_weighted_mean([m for m, _ in pairs], [v for _, v in pairs]))


def _evaporative_reserve(point) -> float | None:
    maximum = point.maximum_evaporation_w_m2
    if maximum is None:
        return None
    if maximum <= 0.0:
        return 0.0
    return min(1.0, max(0.0, 1.0 - point.evaporation_w_m2 / maximum))


def anchor_state_values(result: ScenarioResult) -> dict[str, float]:
    points = result.time_series
    minutes = [p.minute for p in points]
    skin = [p.skin_temperature_c for p in points]
    below = 1.0 - fraction_above(minutes, skin, SKIN_SETPOINT_C) if points else math.nan
    return {
        "anchor_state_skin_wettedness_mean": _mean(minutes, [p.skin_wettedness for p in points]),
        "anchor_state_evaporative_reserve_mean": _mean(minutes, [_evaporative_reserve(p) for p in points]),
        "anchor_state_skin_blood_flow_mean": _mean(minutes, [p.skin_blood_flow_kg_h_m2 for p in points]),
        "anchor_state_skin_below_setpoint_fraction": float(below),
        "anchor_state_convection_mean_w_m2": _mean(minutes, [p.convection_w_m2 for p in points]),
        "anchor_state_longwave_mean_w_m2": _mean(minutes, [p.longwave_radiation_w_m2 for p in points]),
        "anchor_state_absorbed_solar_mean_w_m2": _mean(minutes, [p.absorbed_solar_w_m2 for p in points]),
        "anchor_state_core_to_skin_mean_w_m2": _mean(minutes, [p.core_to_skin_w_m2 for p in points]),
    }
