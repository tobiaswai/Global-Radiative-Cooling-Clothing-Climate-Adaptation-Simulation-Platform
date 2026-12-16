"""Feature extraction for surrogate models (ADR 0011).

Weather features describe the environment the physics engine actually used
(derived T_sky and T_surround included), averaged over the exposure window.
"""

from __future__ import annotations

import math

import numpy as np

from app.schemas.environment import EnvironmentAssumptions
from app.services.clothing import SEA_LEVEL_PRESSURE_PA
from app.services.exposure_statistics import time_weighted_mean
from app.services.psychrometrics import vapor_pressure_kpa
from app.services.weather_interpolation import WeatherInterpolator

PRESSURE_FEATURE = "atmospheric_pressure_mean_pa"
SOLAR_ALTITUDE_FEATURE = "solar_altitude_mean_deg"

WEATHER_FEATURES: tuple[str, ...] = (
    "air_temperature_mean_c",
    "air_temperature_max_c",
    "relative_humidity_mean_percent",
    "vapor_pressure_mean_kpa",
    "wind_speed_mean_m_s",
    "ghi_mean_w_m2",
    "ghi_max_w_m2",
    "dni_mean_w_m2",
    "dhi_mean_w_m2",
    "sky_temperature_mean_c",
    "surround_temperature_mean_c",
    "surround_temperature_max_c",
)


def weather_feature_names(
    assumptions: EnvironmentAssumptions | None = None,
) -> tuple[str, ...]:
    """Return weather feature columns; includes optional physics features only when active."""
    cols = list(WEATHER_FEATURES)
    if assumptions is not None:
        if assumptions.account_for_elevation_pressure:
            cols.append(PRESSURE_FEATURE)
        if assumptions.account_for_solar_altitude:
            cols.append(SOLAR_ALTITUDE_FEATURE)
    return tuple(cols)

FEATURE_STEP_SECONDS = 300.0


def window_times(duration_minutes: int) -> np.ndarray:
    end = duration_minutes * 60.0
    times = np.arange(0.0, end + 0.1, FEATURE_STEP_SECONDS)
    if times[-1] < end:
        times = np.append(times, end)
    return times


def weather_features(interpolator: WeatherInterpolator, duration_minutes: int) -> dict[str, float]:
    times = window_times(duration_minutes)
    environments = [interpolator.environment_at(float(t)) for t in times]

    def series(getter) -> list[float]:
        return [float(getter(e)) for e in environments]

    def mean(values: list[float]) -> float:
        if any(math.isnan(v) for v in values):
            return math.nan
        return time_weighted_mean(times, values)

    air = series(lambda e: e.air_temperature_c)
    rh = series(lambda e: e.relative_humidity_percent)
    ghi = series(lambda e: e.solar_radiation_w_m2)
    surround = series(lambda e: e.mean_radiant_temperature_c)
    nan = math.nan

    out = {
        "air_temperature_mean_c": mean(air),
        "air_temperature_max_c": max(air),
        "relative_humidity_mean_percent": mean(rh),
        "vapor_pressure_mean_kpa": mean([vapor_pressure_kpa(a, r) for a, r in zip(air, rh)]),
        "wind_speed_mean_m_s": mean(series(lambda e: e.wind_speed_m_s)),
        "ghi_mean_w_m2": mean(ghi),
        "ghi_max_w_m2": max(ghi),
        "dni_mean_w_m2": mean(series(lambda e: nan if e.direct_normal_irradiance_w_m2 is None
                                     else e.direct_normal_irradiance_w_m2)),
        "dhi_mean_w_m2": mean(series(lambda e: nan if e.diffuse_horizontal_irradiance_w_m2 is None
                                     else e.diffuse_horizontal_irradiance_w_m2)),
        "sky_temperature_mean_c": mean(series(lambda e: nan if e.sky_temperature_c is None
                                              else e.sky_temperature_c)),
        "surround_temperature_mean_c": mean(surround),
        "surround_temperature_max_c": max(surround),
    }
    if interpolator.assumptions.account_for_elevation_pressure:
        out[PRESSURE_FEATURE] = mean(
            series(
                lambda e: SEA_LEVEL_PRESSURE_PA
                if e.atmospheric_pressure_pa is None
                else e.atmospheric_pressure_pa
            )
        )
    if interpolator.assumptions.account_for_solar_altitude:
        out[SOLAR_ALTITUDE_FEATURE] = mean(
            series(lambda e: 0.0 if e.solar_altitude_deg is None else e.solar_altitude_deg)
        )
    return out

# --------------------------------------------------------------------------
# Stage 14: physics-informed features (ADR 0011 amendment)
# --------------------------------------------------------------------------
import pandas as pd  # noqa: E402

from app.schemas.environment import EnvironmentAssumptions  # noqa: E402
from app.schemas.simulation import MaterialInput, PersonInput  # noqa: E402
from app.services.model_parameters import get_parameter_value  # noqa: E402
from app.services.solar import HEMISPHERE_FRACTION, solar_absorptance  # noqa: E402
from app.services.two_node import effective_radiation_area_ratio  # noqa: E402

SIGMA = get_parameter_value("stefan_boltzmann_constant")
FALLBACK_SKY_OFFSET = get_parameter_value("fallback_sky_temperature_offset")
KELVIN_OFFSET = 273.15

# Per-material quantities (not features themselves; inputs of the derived features).
MATERIAL_QUANTITIES: tuple[str, ...] = (
    "q_solar_absorptance",
    "q_projected_area_factor",
    "q_emissivity_sky",
    "q_emissivity_ground",
)

DERIVED_FEATURES: tuple[str, ...] = (
    "incident_solar_mean_w_m2",
    "absorbed_solar_proxy_w_m2",
    "sky_exchange_proxy_w_m2",
    "ground_exchange_proxy_w_m2",
)


def material_quantities(material: MaterialInput) -> dict[str, float]:
    ground = material.infrared_emissivity_ground_facing
    return {
        "q_solar_absorptance": solar_absorptance(material),
        "q_projected_area_factor": float(material.projected_solar_area_factor),
        "q_emissivity_sky": float(material.infrared_emissivity),
        "q_emissivity_ground": float(material.infrared_emissivity if ground is None else ground),
    }


def derived_features(
    table: pd.DataFrame, *, person: PersonInput, assumptions: EnvironmentAssumptions
) -> pd.DataFrame:
    """First-order energy terms the trees would otherwise have to rebuild from products.

    `table` holds WEATHER_FEATURES and MATERIAL_QUANTITIES. Proxies use window means
    and the air temperature as the reference surface temperature; they are monotone
    transforms of the physics, not part of it.
    """

    def column(name: str) -> np.ndarray:
        return table[name].to_numpy(dtype=float)

    area = effective_radiation_area_ratio(person.position)
    f_sky = assumptions.sky_view_factor
    ghi, dni, dhi = column("ghi_mean_w_m2"), column("dni_mean_w_m2"), column("dhi_mean_w_m2")
    projected = column("q_projected_area_factor")

    split = np.isfinite(dni) & np.isfinite(dhi)
    diffuse = HEMISPHERE_FRACTION * area * (f_sky * np.nan_to_num(dhi) + assumptions.ground_albedo * ghi)
    incident = np.where(split, projected * np.nan_to_num(dni) + diffuse, projected * ghi)

    air_c = column("air_temperature_mean_c")
    sky_c = column("sky_temperature_mean_c")
    air_k = air_c + KELVIN_OFFSET
    sky_k = np.where(np.isfinite(sky_c), sky_c, air_c - FALLBACK_SKY_OFFSET) + KELVIN_OFFSET
    surround_k = column("surround_temperature_mean_c") + KELVIN_OFFSET

    return pd.DataFrame(
        {
            "incident_solar_mean_w_m2": incident,
            "absorbed_solar_proxy_w_m2": column("q_solar_absorptance") * incident,
            "sky_exchange_proxy_w_m2": column("q_emissivity_sky") * f_sky * SIGMA * (air_k**4 - sky_k**4),
            "ground_exchange_proxy_w_m2": (
                column("q_emissivity_ground") * (1.0 - f_sky) * SIGMA * (surround_k**4 - air_k**4)
            ),
        },
        index=table.index,
    )