"""Erythemal ultraviolet (UV) exposure, Standard Erythema Dose (SED), and UPF diagnostics (Stage 36, ADR 0036).

Model summary
-------------
* Solar elevation ``beta(t)`` is evaluated on a 300 s grid over the exposure window using
  ``solar_position.solar_altitude_deg``.
* Clear-sky UV Index follows the Madronich (2007) / WHO power-law parameterization with
  altitude enhancement (+7 % per km above sea level; Blumthaler et al. 1997):
      ``UVI_clear(t) = 12.5 * (sin beta)^2.42 * (1 + 0.07 * max(0, elev_m / 1000))``  for ``beta > 0``.
* Cloud / aerosol attenuation uses an empirical shortwave Cloud Modification Factor (CMF)
  referenced to Haurwitz (1945) clear-sky global horizontal irradiance:
      ``GHI_clear(t) = 1098 * mu0 * exp(-0.057 / mu0)``  [W/m^2],
      ``CMF(t) = clip(GHI(t) / GHI_clear(t), 0.0, 1.2)``  when ``GHI_clear(t) > 5 W/m^2`` else ``0``.
* CIE erythemal irradiance ``E_ery(t) = UVI(t) / 40`` [W/m^2] (1 UVI = 25 mW/m^2);
  1 Standard Erythema Dose (SED) = 100 J/m^2 (ISO/CIE 17166).
* Garment UV transmittance uses ``MaterialInput.ultraviolet_transmittance`` when supplied,
  otherwise falls back to ``MaterialInput.solar_transmittance``. Effective UPF is capped at
  50.0 (``50+`` rating under AS/NZS 4399 and EN 13758-1).
"""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime, timedelta, timezone
from math import exp, radians, sin
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import numpy as np

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import (
    GarmentUvSummary,
    MaterialInput,
    UvExposureSummary,
    UvProtectionCategory,
)
from app.schemas.weather import WeatherTimeSeries
from app.services.solar_position import solar_altitude_deg

UV_GRID_STEP_SECONDS = 300.0
CLEAR_SKY_NOON_UVI_SEA_LEVEL = 12.5
CLEAR_SKY_ZENITH_EXPONENT = 2.42
ELEVATION_UV_GAIN_PER_KM = 0.07
HAURWITZ_A_W_M2 = 1098.0
HAURWITZ_B = 0.057
MIN_CLEAR_SKY_GHI_W_M2 = 5.0
MAX_CMF = 1.2
UVI_PER_W_M2_ERYTHEMAL = 40.0
JOULES_PER_M2_PER_SED = 100.0
MAX_RATED_UPF = 50.0


def classify_upf(effective_upf: float) -> UvProtectionCategory:
    """AS/NZS 4399 / EN 13758-1 UPF protection category."""
    if effective_upf >= 40.0:
        return "excellent"
    if effective_upf >= 25.0:
        return "very_good"
    if effective_upf >= 15.0:
        return "good"
    return "low"


def resolve_garment_uv(
    material: MaterialInput,
    ambient_uv_dose_sed: float,
) -> GarmentUvSummary:
    if material.ultraviolet_transmittance is not None:
        tau_uv = float(material.ultraviolet_transmittance)
        source = "material_input"
    else:
        tau_uv = float(material.solar_transmittance)
        source = "solar_transmittance_fallback"

    tau_uv = min(1.0, max(0.0, tau_uv))
    skin_sed = float(ambient_uv_dose_sed) * tau_uv
    effective_upf = round(min(MAX_RATED_UPF, 1.0 / max(tau_uv, 1e-6)), 2)
    return GarmentUvSummary(
        ultraviolet_transmittance=round(tau_uv, 6),
        transmittance_source=source,  # type: ignore[arg-type]
        skin_uv_dose_sed=round(skin_sed, 4),
        effective_upf=effective_upf,
        protection_category=classify_upf(effective_upf),
    )


def instantaneous_uv_index(
    *,
    solar_altitude_deg_value: float,
    ghi_w_m2: float,
    elevation_m: float = 0.0,
) -> float:
    """Estimate instantaneous UV Index from solar altitude, GHI, and site elevation."""
    if solar_altitude_deg_value <= 0.0:
        return 0.0
    mu0 = sin(radians(min(90.0, float(solar_altitude_deg_value))))
    if mu0 <= 1e-6:
        return 0.0

    elev_factor = 1.0 + ELEVATION_UV_GAIN_PER_KM * max(0.0, float(elevation_m) / 1000.0)
    uvi_clear = CLEAR_SKY_NOON_UVI_SEA_LEVEL * (mu0 ** CLEAR_SKY_ZENITH_EXPONENT) * elev_factor
    ghi_clear = HAURWITZ_A_W_M2 * mu0 * exp(-HAURWITZ_B / mu0)
    if ghi_clear <= MIN_CLEAR_SKY_GHI_W_M2:
        return 0.0
    cmf = min(MAX_CMF, max(0.0, max(0.0, float(ghi_w_m2)) / ghi_clear))
    return uvi_clear * cmf


def _ensure_aware_in_city_tz(dt: datetime, tz_name: str) -> datetime:
    if dt.tzinfo is not None:
        return dt
    try:
        return dt.replace(tzinfo=ZoneInfo(tz_name))
    except (ZoneInfoNotFoundError, ValueError):
        return dt.replace(tzinfo=timezone.utc)


def compute_uv_exposure(
    *,
    weather: WeatherTimeSeries,
    duration_minutes: int,
    control_material: MaterialInput,
    rc_material: MaterialInput,
    assumptions: EnvironmentAssumptions | None = None,
) -> UvExposureSummary:
    """Compute window-integrated erythemal UV exposure and UPF attenuation for control & RC garments."""
    assumptions = assumptions or EnvironmentAssumptions()
    duration_s = max(0.0, float(duration_minutes) * 60.0)

    t_grid = np.arange(0.0, duration_s + 0.1, UV_GRID_STEP_SECONDS, dtype=float)
    if len(t_grid) == 0:
        t_grid = np.asarray([0.0], dtype=float)
    if t_grid[-1] < duration_s:
        t_grid = np.append(t_grid, duration_s)

    tz_name = weather.city.timezone
    start_aware = _ensure_aware_in_city_tz(weather.requested_start_time, tz_name)
    start_utc = start_aware.astimezone(timezone.utc)

    rel_seconds = np.asarray(
        [
            _ensure_aware_in_city_tz(p.timestamp, tz_name).timestamp() - start_aware.timestamp()
            for p in weather.points
        ],
        dtype=float,
    )
    ghi_points = np.asarray([max(0.0, float(p.ghi_w_m2)) for p in weather.points], dtype=float)

    if len(rel_seconds) == 0:
        ghi_grid = np.zeros_like(t_grid)
    elif assumptions.radiation_time_convention == "preceding_hour_mean_step":
        indices = np.searchsorted(rel_seconds, t_grid, side="left")
        indices = np.clip(indices, 0, len(ghi_points) - 1)
        ghi_grid = ghi_points[indices]
    else:
        ghi_grid = np.interp(t_grid, rel_seconds, ghi_points)

    lat = float(weather.city.latitude)
    lon = float(weather.city.longitude)
    elev_m = float(weather.city.elevation_m)

    uvi_values = np.asarray(
        [
            instantaneous_uv_index(
                solar_altitude_deg_value=solar_altitude_deg(
                    lat,
                    lon,
                    start_utc + timedelta(seconds=float(t_sec)),
                ),
                ghi_w_m2=float(ghi_val),
                elevation_m=elev_m,
            )
            for t_sec, ghi_val in zip(t_grid, ghi_grid, strict=True)
        ],
        dtype=float,
    )

    erythemal_w_m2 = uvi_values / UVI_PER_W_M2_ERYTHEMAL
    ambient_j_m2 = float(np.trapezoid(erythemal_w_m2, t_grid)) if len(t_grid) > 1 else 0.0
    ambient_sed = ambient_j_m2 / JOULES_PER_M2_PER_SED
    peak_uvi = float(np.max(uvi_values)) if len(uvi_values) > 0 else 0.0
    mean_uvi = (
        float(np.trapezoid(uvi_values, t_grid) / duration_s)
        if duration_s > 0.0 and len(t_grid) > 1
        else peak_uvi
    )

    ctrl_uv = resolve_garment_uv(control_material, ambient_sed)
    rc_uv = resolve_garment_uv(rc_material, ambient_sed)

    return UvExposureSummary(
        peak_uv_index=round(peak_uvi, 3),
        mean_uv_index=round(mean_uvi, 3),
        ambient_erythemal_dose_j_m2=round(ambient_j_m2, 2),
        ambient_uv_dose_sed=round(ambient_sed, 4),
        elevation_m=round(elev_m, 1),
        control=ctrl_uv,
        radiative_cooling=rc_uv,
        skin_uv_dose_reduction_sed=round(
            ctrl_uv.skin_uv_dose_sed - rc_uv.skin_uv_dose_sed,
            4,
        ),
    )


def summarize_city_uv_exposure(
    samples: Sequence[Any],
    *,
    control_material: MaterialInput,
    rc_material: MaterialInput,
) -> dict[str, Any] | None:
    """Aggregate day-weighted UV dose and peak UV index across sampled exposure windows."""
    valid = [
        s
        for s in samples
        if getattr(s, "ambient_uv_dose_sed", None) is not None
    ]
    if not valid:
        return None

    total_weight = sum(int(getattr(s, "weight_days", 1)) for s in valid)
    if total_weight <= 0:
        return None

    annual_ambient_sed = sum(
        float(getattr(s, "ambient_uv_dose_sed", 0.0) or 0.0) * int(getattr(s, "weight_days", 1))
        for s in valid
    )
    mean_ambient_sed = annual_ambient_sed / total_weight

    annual_rc_skin_sed = sum(
        float(getattr(s, "rc_skin_uv_dose_sed", 0.0) or 0.0) * int(getattr(s, "weight_days", 1))
        for s in valid
    )
    mean_rc_skin_sed = annual_rc_skin_sed / total_weight

    peaks = [
        float(getattr(s, "peak_uv_index"))
        for s in valid
        if getattr(s, "peak_uv_index", None) is not None
    ]
    max_peak_uvi = max(peaks) if peaks else 0.0

    ctrl_ref = resolve_garment_uv(control_material, mean_ambient_sed)
    rc_ref = resolve_garment_uv(rc_material, mean_ambient_sed)

    return {
        "total_weighted_days": total_weight,
        "mean_uv_dose_sed": round(mean_ambient_sed, 4),
        "mean_rc_skin_uv_dose_sed": round(mean_rc_skin_sed, 4),
        "annual_ambient_uv_dose_sed": round(annual_ambient_sed, 2),
        "annual_rc_skin_uv_dose_sed": round(annual_rc_skin_sed, 2),
        "max_peak_uv_index": round(max_peak_uvi, 3),
        "control_effective_upf": ctrl_ref.effective_upf,
        "rc_effective_upf": rc_ref.effective_upf,
        "rc_protection_category": rc_ref.protection_category,
    }
