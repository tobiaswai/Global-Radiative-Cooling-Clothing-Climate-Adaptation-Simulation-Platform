"""Derive model boundary conditions from ERA5 / reanalysis variables (Stage 2, 11, 25, 26)."""

from __future__ import annotations

import math

from app.schemas.environment import DEFAULT_WEATHER_SOURCE, EnvironmentAssumptions
from app.schemas.simulation import EnvironmentInput
from app.services.ground_surface import (
    brutsaert_cloud_sky_temperature_c,
    solve_ground_surface_temperature_c,
)
from app.services.model_parameters import get_parameter_value
from app.services.weather_quality import WeatherMissingVariableError


SWINBANK_COEFFICIENT = get_parameter_value("swinbank_coefficient")
STEFAN_BOLTZMANN = get_parameter_value("stefan_boltzmann_constant")
KELVIN_OFFSET = 273.15

SEA_LEVEL_PRESSURE_PA = 101325.0
ISA_LAPSE_FACTOR_PER_M = 2.25577e-5
ISA_PRESSURE_EXPONENT = 5.25588

CLOUD_COVER = "cloud_cover"
SOIL_TEMPERATURE = "soil_temperature_0_to_7cm"
LONGWAVE_DOWN = "longwave_down_w_m2"
FORCE_RESTORE_PADDING_HOURS = 24


def padding_hours_for(assumptions: EnvironmentAssumptions | None) -> int:
    """Weather padding hours required prior to exposure start (24 h spin-up for force_restore, 1 h default)."""
    if (
        assumptions is not None
        and assumptions.ground_model == "force_restore"
        and assumptions.mean_radiant_temperature_method == "ground_energy_balance"
    ):
        return FORCE_RESTORE_PADDING_HOURS
    return 1


def canyon_sky_factor(aspect_ratio: float) -> float:
    """2-D symmetric street-canyon floor sky-opening factor sqrt(1 + (H/W)^2) - H/W (Oke 1987)."""
    r = max(0.0, float(aspect_ratio))
    return math.sqrt(1.0 + r * r) - r


def canyon_sky_view_factor(open_sky_view_factor: float, aspect_ratio: float) -> float:
    return max(0.0, min(1.0, float(open_sky_view_factor) * canyon_sky_factor(aspect_ratio)))


def canyon_direct_shade_fraction(
    aspect_ratio: float,
    solar_altitude_deg: float | None = None,
) -> float:
    """Orientation-averaged street-canyon wall shadow fraction (Masson 2000 TEB)."""
    r = max(0.0, float(aspect_ratio))
    if r <= 0.0:
        return 0.0
    beta = 45.0 if solar_altitude_deg is None else float(solar_altitude_deg)
    if beta <= 0.5:
        return 1.0
    tan_beta = math.tan(math.radians(min(89.9, beta)))
    return min(1.0, max(0.0, (2.0 / math.pi) * r / tan_beta))


def barometric_pressure_pa(elevation_m: float) -> float:
    """International Standard Atmosphere (ISA) barometric pressure P(z) in Pa.

    Clamped to [-500 m, 9000 m] so synthetic or Dead-Sea-like sites remain inside
    the troposphere validity range and within EnvironmentInput bounds [30000, 110000] Pa.
    """
    z = min(9000.0, max(-500.0, float(elevation_m)))
    pressure = SEA_LEVEL_PRESSURE_PA * ((1.0 - ISA_LAPSE_FACTOR_PER_M * z) ** ISA_PRESSURE_EXPONENT)
    return min(110000.0, max(30000.0, pressure))


def reanalysis_longwave_sky_temperature_c(longwave_down_w_m2: float) -> float:
    """Effective blackbody sky temperature T_sky [C] from downwelling longwave L_down [W/m^2].

    Uses Stefan-Boltzmann L_down = sigma * T_sky^4 (Stage 26, ADR 0026). Clamped above
    1.0 W/m^2 (~64.8 K) so zero/corrupt flux inputs never produce non-physical NaNs.
    """
    flux = max(1.0, float(longwave_down_w_m2))
    return (flux / STEFAN_BOLTZMANN) ** 0.25 - KELVIN_OFFSET


def required_weather_variables(assumptions: EnvironmentAssumptions) -> tuple[str, ...]:
    """Open-Meteo hourly variables needed beyond the Stage 10 set.

    Note: ``longwave_down_w_m2`` is an intrinsic diagnostic parameter on providers that
    support downwelling longwave (e.g. NASA POWER ``ALLSKY_SFC_LW_DWN``), not an
    Open-Meteo extra query parameter, so it is validated directly in WeatherInterpolator
    and ``_sky_temperature_c``.
    """
    needed: list[str] = []
    if assumptions.sky_temperature_method == "brutsaert_cloud":
        needed.append(CLOUD_COVER)
    if assumptions.mean_radiant_temperature_method == "ground_energy_balance":
        needed.append(SOIL_TEMPERATURE)
    return tuple(needed)


def weather_request_options(assumptions: EnvironmentAssumptions) -> dict:
    """kwargs for get_historical_weather[_range] (Stage 22, ADR 0022).

    ``source`` is included only for a non-default source, so default calls keep
    the exact Stage 21 signature (and every patched weather function in tests).
    """
    options: dict = {"extra_variables": required_weather_variables(assumptions)}
    if assumptions.weather_source != DEFAULT_WEATHER_SOURCE:
        options["source"] = assumptions.weather_source
    if assumptions.weather_gap_fill_hours > 0:
        options["max_gap_fill_steps"] = assumptions.weather_gap_fill_hours
    return options


def _require(value: float | None, name: str) -> float:
    if value is None:
        raise WeatherMissingVariableError(
            f"Weather variable {name} is required by the selected environment "
            "assumptions but is missing",
            context={"variable": name},
        )
    return float(value)


def _sky_temperature_c(
    air: float,
    relative_humidity: float,
    cloud: float | None,
    a: EnvironmentAssumptions,
    longwave_down_w_m2: float | None = None,
) -> float:
    if a.sky_temperature_method == "humidity_offset":
        return air - (
            a.sky_offset_base_k + a.sky_offset_humidity_range_k * (1.0 - relative_humidity / 100.0)
        )
    if a.sky_temperature_method == "fixed_offset":
        return air - a.fixed_sky_offset_k
    if a.sky_temperature_method == "brutsaert_cloud":
        return brutsaert_cloud_sky_temperature_c(air, relative_humidity, _require(cloud, CLOUD_COVER))
    if a.sky_temperature_method == "reanalysis_longwave":
        return reanalysis_longwave_sky_temperature_c(_require(longwave_down_w_m2, LONGWAVE_DOWN))
    return SWINBANK_COEFFICIENT * (air + KELVIN_OFFSET) ** 1.5 - KELVIN_OFFSET


def sky_temperature_c(
    air_temperature_c: float,
    relative_humidity_percent: float,
    cloud_cover_percent: float | None,
    assumptions: EnvironmentAssumptions,
    longwave_down_w_m2: float | None = None,
) -> float:
    """Public form of the configured sky temperature rule (used by the Stage 22
    longwave diagnostic; identical to what derive_environment uses)."""
    relative_humidity = min(100.0, max(0.0, float(relative_humidity_percent)))
    return _sky_temperature_c(
        float(air_temperature_c),
        relative_humidity,
        cloud_cover_percent,
        assumptions,
        longwave_down_w_m2=longwave_down_w_m2,
    )


def derive_environment(
    *,
    air_temperature_c: float,
    relative_humidity_percent: float,
    wind_speed_m_s: float,
    ghi_w_m2: float,
    assumptions: EnvironmentAssumptions,
    direct_normal_irradiance_w_m2: float | None = None,
    diffuse_horizontal_irradiance_w_m2: float | None = None,
    cloud_cover_percent: float | None = None,
    soil_temperature_c: float | None = None,
    longwave_down_w_m2: float | None = None,
    elevation_m: float | None = None,
    solar_altitude_deg: float | None = None,
    ground_surface_temperature_override_c: float | None = None,
    canyon_solar_altitude_deg: float | None = None,
) -> EnvironmentInput:
    air = float(air_temperature_c)
    ghi = max(0.0, float(ghi_w_m2))
    relative_humidity = min(100.0, max(0.0, float(relative_humidity_percent)))
    wind = max(0.0, float(wind_speed_m_s)) * assumptions.wind_speed_scaling_factor
    zone_view_separation = assumptions.zone_view_separation
    sky = _sky_temperature_c(
        air,
        relative_humidity,
        cloud_cover_percent,
        assumptions,
        longwave_down_w_m2=longwave_down_w_m2,
    )

    method = assumptions.mean_radiant_temperature_method
    if method == "air_plus_solar_linear":
        mean_radiant = air + min(
            assumptions.solar_mrt_gain_cap_k,
            assumptions.solar_mrt_gain_k_per_w_m2 * ghi,
        )
    elif method == "ground_energy_balance":
        if ground_surface_temperature_override_c is not None:
            mean_radiant = float(ground_surface_temperature_override_c)
        else:
            mean_radiant = solve_ground_surface_temperature_c(
                air_c=air,
                sky_c=sky,
                ghi_w_m2=ghi,
                albedo=assumptions.ground_albedo,
                wind_speed_m_s=wind,
                soil_c=_require(soil_temperature_c, SOIL_TEMPERATURE),
                emissivity=assumptions.ground_emissivity,
                conductance_w_m2k=assumptions.ground_soil_conductance_w_m2k,
            )
    else:
        mean_radiant = air

    dni = None if direct_normal_irradiance_w_m2 is None else max(0.0, float(direct_normal_irradiance_w_m2))
    dhi = None if diffuse_horizontal_irradiance_w_m2 is None else max(0.0, float(diffuse_horizontal_irradiance_w_m2))
    if (dni is None) != (dhi is None):
        raise ValueError("DNI and DHI must be supplied together")

    effective_svf = assumptions.sky_view_factor
    if assumptions.urban_canyon_aspect_ratio is not None:
        r = float(assumptions.urban_canyon_aspect_ratio)
        psi = canyon_sky_factor(r)
        effective_svf = round(canyon_sky_view_factor(assumptions.sky_view_factor, r), 6)
        alt_for_canyon = (
            solar_altitude_deg if solar_altitude_deg is not None else canyon_solar_altitude_deg
        )
        f_shade = canyon_direct_shade_fraction(r, alt_for_canyon)
        if dni is not None and dhi is not None:
            beam_h = max(0.0, ghi - dhi)
            wall_sw = (beam_h * f_shade + dhi * (1.0 - psi)) / max(0.2, 2.0 * r)
            dni = dni * (1.0 - f_shade)
            ghi = dhi * psi + beam_h * (1.0 - f_shade)
        else:
            wall_sw = (ghi * f_shade) / max(0.2, 2.0 * r)
            ghi = ghi * (1.0 - f_shade)

        if method == "ground_energy_balance":
            wall_backing_c = (
                air if soil_temperature_c is None else 0.5 * (air + float(soil_temperature_c))
            )
            t_wall_c = solve_ground_surface_temperature_c(
                air_c=air,
                sky_c=sky,
                ghi_w_m2=wall_sw,
                albedo=min(0.8, assumptions.ground_albedo + 0.1),
                wind_speed_m_s=wind,
                soil_c=wall_backing_c,
                emissivity=assumptions.ground_emissivity,
                conductance_w_m2k=assumptions.ground_soil_conductance_w_m2k,
            )
        else:
            t_wall_c = mean_radiant

        f_ground = max(1e-6, 1.0 - assumptions.sky_view_factor)
        f_wall = max(0.0, assumptions.sky_view_factor - effective_svf)
        surr_k4 = (
            f_ground * (mean_radiant + KELVIN_OFFSET) ** 4
            + f_wall * (t_wall_c + KELVIN_OFFSET) ** 4
        ) / (f_ground + f_wall)
        mean_radiant = surr_k4**0.25 - KELVIN_OFFSET

    pressure_pa: float | None = None
    if assumptions.account_for_elevation_pressure and elevation_m is not None:
        pressure_pa = round(barometric_pressure_pa(elevation_m), 2)

    resolved_solar_alt: float | None = None
    if assumptions.account_for_solar_altitude and solar_altitude_deg is not None:
        resolved_solar_alt = round(min(90.0, max(-90.0, float(solar_altitude_deg))), 4)

    return EnvironmentInput(
        air_temperature_c=air,
        mean_radiant_temperature_c=mean_radiant,
        sky_temperature_c=sky,
        relative_humidity_percent=relative_humidity,
        wind_speed_m_s=wind,
        solar_radiation_w_m2=ghi,
        sky_view_factor=effective_svf,
        direct_normal_irradiance_w_m2=dni,
        diffuse_horizontal_irradiance_w_m2=dhi,
        ground_albedo=assumptions.ground_albedo,
        zone_view_separation=zone_view_separation,
        atmospheric_pressure_pa=pressure_pa,
        solar_altitude_deg=resolved_solar_alt,
        account_for_clothing_pumping=assumptions.account_for_clothing_pumping,
    )
