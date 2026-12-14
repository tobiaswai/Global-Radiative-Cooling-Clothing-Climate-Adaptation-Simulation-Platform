import csv
import io
import json
from typing import Any

from app.schemas.simulation import WeatherSimulationResponse


CSV_HEADERS = [
    "minute",
    "control_core_temperature_c",
    "control_skin_temperature_c",
    "rc_core_temperature_c",
    "rc_skin_temperature_c",
    "control_convection_w_m2",
    "rc_convection_w_m2",
    "control_longwave_w_m2",
    "rc_longwave_w_m2",
    "control_evaporation_w_m2",
    "rc_evaporation_w_m2",
    "control_absorbed_solar_w_m2",
    "rc_absorbed_solar_w_m2",
    # Stage 2 / 3 diagnostics; blank for results stored before they existed.
    "control_maximum_evaporation_w_m2",
    "rc_maximum_evaporation_w_m2",
    "control_skin_wettedness",
    "rc_skin_wettedness",
    "control_clothing_surface_temperature_c",
    "rc_clothing_surface_temperature_c",
    # Stage 5
    "control_solar_incident_w_m2",
    "rc_solar_incident_w_m2",
    # Stage 10
    "control_longwave_window_w_m2",
    "rc_longwave_window_w_m2",
    # Stage 11 (boundary conditions; identical for both garments)
    "sky_temperature_c",
    "surround_temperature_c",
    # Stage 24 (ADR 0024): transient thermal comfort and cumulative exceedance
    "control_set_temperature_c",
    "rc_set_temperature_c",
    "control_thermal_sensation",
    "rc_thermal_sensation",
    "control_thermal_discomfort",
    "rc_thermal_discomfort",
    "control_cumulative_skin_excess_degree_hours",
    "rc_cumulative_skin_excess_degree_hours",
    "control_cumulative_core_excess_degree_hours",
    "rc_cumulative_core_excess_degree_hours",
]


def _optional(point: Any, name: str) -> Any:
    value = getattr(point, name, None)
    return "" if value is None else value


def export_result_csv(result: WeatherSimulationResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(CSV_HEADERS)

    for control, rc in zip(
        result.control.time_series,
        result.radiative_cooling.time_series,
        strict=True,
    ):
        writer.writerow(
            [
                control.minute,
                control.core_temperature_c,
                control.skin_temperature_c,
                rc.core_temperature_c,
                rc.skin_temperature_c,
                control.convection_w_m2,
                rc.convection_w_m2,
                control.longwave_radiation_w_m2,
                rc.longwave_radiation_w_m2,
                control.evaporation_w_m2,
                rc.evaporation_w_m2,
                control.absorbed_solar_w_m2,
                rc.absorbed_solar_w_m2,
                _optional(control, "maximum_evaporation_w_m2"),
                _optional(rc, "maximum_evaporation_w_m2"),
                _optional(control, "skin_wettedness"),
                _optional(rc, "skin_wettedness"),
                _optional(control, "clothing_surface_temperature_c"),
                _optional(rc, "clothing_surface_temperature_c"),
                _optional(control, "solar_incident_w_m2"),
                _optional(rc, "solar_incident_w_m2"),
                _optional(control, "longwave_window_w_m2"),
                _optional(rc, "longwave_window_w_m2"),
                _optional(rc, "sky_temperature_c"),
                _optional(rc, "surround_temperature_c"),
                _optional(control, "set_temperature_c"),
                _optional(rc, "set_temperature_c"),
                _optional(control, "thermal_sensation"),
                _optional(rc, "thermal_sensation"),
                _optional(control, "thermal_discomfort"),
                _optional(rc, "thermal_discomfort"),
                _optional(control, "cumulative_skin_excess_degree_hours"),
                _optional(rc, "cumulative_skin_excess_degree_hours"),
                _optional(control, "cumulative_core_excess_degree_hours"),
                _optional(rc, "cumulative_core_excess_degree_hours"),
            ]
        )

    return output.getvalue()


def export_result_json(result: WeatherSimulationResponse) -> str:
    return json.dumps(result.model_dump(mode="json"), ensure_ascii=False, indent=2)
