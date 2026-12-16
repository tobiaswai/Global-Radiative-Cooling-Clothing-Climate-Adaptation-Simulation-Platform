"""Solar geometry and ASHRAE 55-2020 Appendix C human projected area factor (Stage 28, ADR 0028).

Implements:
1. ``solar_altitude_deg``: deterministic solar elevation angle [deg] from site latitude,
   longitude, and UTC timestamp using the Spencer (1971) / NOAA equation-of-time and
   solar-declination Fourier series.
2. ``projected_area_factor_from_altitude``: azimuth-averaged human projected area factor
   ``f_p(beta)`` as a function of solar altitude ``beta`` and posture (``standing`` or
   ``sitting``) interpolated from ASHRAE Standard 55-2020 Normative Appendix C (Table C-1,
   Arens et al. 2015).
"""

from __future__ import annotations

import calendar
from datetime import datetime, timezone
from math import asin, cos, degrees, pi, radians, sin

import numpy as np

from app.schemas.simulation import BodyPosition

# ASHRAE Standard 55-2020 Appendix C / Table C-1 azimuth-averaged projected area factors.
ASHRAE55_ALTITUDE_KNOTS_DEG: tuple[float, ...] = (0.0, 15.0, 30.0, 45.0, 60.0, 75.0, 90.0)
ASHRAE55_FP_STANDING: tuple[float, ...] = (0.308, 0.298, 0.276, 0.241, 0.193, 0.136, 0.082)
ASHRAE55_FP_SITTING: tuple[float, ...] = (0.290, 0.294, 0.280, 0.254, 0.214, 0.164, 0.116)

_ALT_GRID = np.asarray(ASHRAE55_ALTITUDE_KNOTS_DEG, dtype=float)
_FP_STANDING_GRID = np.asarray(ASHRAE55_FP_STANDING, dtype=float)
_FP_SITTING_GRID = np.asarray(ASHRAE55_FP_SITTING, dtype=float)


def solar_altitude_deg(
    latitude_deg: float,
    longitude_deg: float,
    timestamp_utc: datetime,
) -> float:
    """Return solar elevation angle [deg] in [-90, 90] for a UTC instant and site coordinates."""
    utc_dt = (
        timestamp_utc.astimezone(timezone.utc)
        if timestamp_utc.tzinfo is not None
        else timestamp_utc.replace(tzinfo=timezone.utc)
    )
    days_in_year = 366.0 if calendar.isleap(utc_dt.year) else 365.0
    day_of_year = float(utc_dt.timetuple().tm_yday)
    utc_hours = (
        utc_dt.hour
        + utc_dt.minute / 60.0
        + (utc_dt.second + utc_dt.microsecond / 1e6) / 3600.0
    )

    gamma = (2.0 * pi / days_in_year) * (day_of_year - 1.0 + (utc_hours - 12.0) / 24.0)

    # Spencer (1971) equation of time [minutes] and solar declination [radians].
    eqtime_min = 229.18 * (
        0.000075
        + 0.001868 * cos(gamma)
        - 0.032077 * sin(gamma)
        - 0.014615 * cos(2.0 * gamma)
        - 0.040849 * sin(2.0 * gamma)
    )
    decl_rad = (
        0.006918
        - 0.399912 * cos(gamma)
        + 0.070257 * sin(gamma)
        - 0.006758 * cos(2.0 * gamma)
        + 0.000907 * sin(2.0 * gamma)
        - 0.002697 * cos(3.0 * gamma)
        + 0.001480 * sin(3.0 * gamma)
    )

    utc_minutes = utc_hours * 60.0
    true_solar_minutes = (utc_minutes + eqtime_min + 4.0 * float(longitude_deg)) % 1440.0
    hour_angle_deg = true_solar_minutes / 4.0 - 180.0
    hour_angle_rad = radians(hour_angle_deg)
    lat_rad = radians(float(latitude_deg))

    sin_alt = (
        sin(lat_rad) * sin(decl_rad)
        + cos(lat_rad) * cos(decl_rad) * cos(hour_angle_rad)
    )
    sin_alt = max(-1.0, min(1.0, sin_alt))
    return degrees(asin(sin_alt))


def projected_area_factor_from_altitude(
    solar_altitude_deg_value: float,
    position: BodyPosition = "standing",
) -> float:
    """ASHRAE 55-2020 Table C-1 azimuth-averaged human projected area factor ``f_p``.

    Returns ``0.0`` when the sun is at or below the horizon (``solar_altitude_deg <= 0``).
    """
    alt = float(solar_altitude_deg_value)
    if alt <= 0.0:
        return 0.0
    clamped = min(90.0, alt)
    table = _FP_SITTING_GRID if position == "sitting" else _FP_STANDING_GRID
    return float(np.interp(clamped, _ALT_GRID, table))
