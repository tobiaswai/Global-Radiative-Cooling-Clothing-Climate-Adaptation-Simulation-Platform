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

WEATHER_RESULT_CSV_HEADERS = [
    "timestamp",
    "elapsed_minutes",
    "city_id",
    "source_id",
    "air_temperature_c",
    "relative_humidity_percent",
    "wind_speed_m_s",
    "ghi_w_m2",
    "direct_radiation_w_m2",
    "diffuse_radiation_w_m2",
    "dni_w_m2",
    "cloud_cover_percent",
    "soil_temperature_c",
    "longwave_down_w_m2",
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


def export_weather_result_csv(result: WeatherSimulationResponse) -> str:
    """Export raw hourly meteorological chart series for <WeatherChart> (Stage 26, ADR 0026)."""
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(WEATHER_RESULT_CSV_HEADERS)

    weather = result.weather
    start_ts = weather.requested_start_time.timestamp()
    source_id = weather.source.source_id or "open_meteo_era5"
    for pt in weather.points:
        elapsed_min = round((pt.timestamp.timestamp() - start_ts) / 60.0, 2)
        writer.writerow([
            pt.timestamp.isoformat(),
            elapsed_min,
            weather.city.id,
            source_id,
            pt.air_temperature_c,
            pt.relative_humidity_percent,
            pt.wind_speed_m_s,
            pt.ghi_w_m2,
            pt.direct_radiation_w_m2,
            pt.diffuse_radiation_w_m2,
            pt.dni_w_m2,
            "" if pt.cloud_cover_percent is None else pt.cloud_cover_percent,
            "" if pt.soil_temperature_c is None else pt.soil_temperature_c,
            "" if pt.longwave_down_w_m2 is None else pt.longwave_down_w_m2,
        ])

    return output.getvalue()


def export_result_json(result: WeatherSimulationResponse) -> str:
    return json.dumps(result.model_dump(mode="json"), ensure_ascii=False, indent=2)
