"""Stateless virtual land-grid sites for Gridded Global Surrogate Atlases (Stage 34, ADR 0034).

Encodes (latitude, longitude, elevation_m) into a deterministic Windows-safe identifier:
    grid_{n|s}{lat_deg:03d}p{lat_cent:02d}_{e|w}{lon_deg:03d}p{lon_cent:02d}_z{elev_m}
Example:
    (25.0, 110.0, 144) -> "grid_n025p00_e110p00_z144"
"""

from __future__ import annotations

import re

from app.core.cities import CityConfig

GRID_SITE_PREFIX = "grid_"
GRID_SITE_ID_PATTERN = re.compile(
    r"^grid_([ns])(\d{3})p(\d{2})_([ew])(\d{3})p(\d{2})_z(\d{1,4})$"
)


def is_grid_city_id(city_id: str) -> bool:
    return bool(GRID_SITE_ID_PATTERN.match(city_id.strip().lower()))


def solar_offset_timezone(longitude: float) -> str:
    """IANA Etc/GMT fixed solar-time zone (POSIX sign convention: East of Greenwich is negative)."""
    offset_hours = max(-12, min(12, int(round(float(longitude) / 15.0))))
    if offset_hours == 0:
        return "Etc/GMT"
    return f"Etc/GMT{-offset_hours:+d}"


def format_grid_city_id(latitude: float, longitude: float, elevation_m: float = 0.0) -> str:
    lat = float(latitude)
    lon = float(longitude)
    if not (-90.0 <= lat <= 90.0):
        raise ValueError(f"grid latitude {lat} must lie in [-90, 90]")
    if not (-180.0 <= lon <= 180.0):
        raise ValueError(f"grid longitude {lon} must lie in [-180, 180]")

    lat_hemi = "n" if lat >= 0.0 else "s"
    lon_hemi = "e" if lon >= 0.0 else "w"
    lat_deg, lat_rem = divmod(int(round(abs(lat) * 100.0)), 100)
    lon_deg, lon_rem = divmod(int(round(abs(lon) * 100.0)), 100)
    elev_int = max(0, min(9000, int(round(float(elevation_m)))))
    return (
        f"grid_{lat_hemi}{lat_deg:03d}p{lat_rem:02d}_"
        f"{lon_hemi}{lon_deg:03d}p{lon_rem:02d}_z{elev_int}"
    )


def parse_grid_city(city_id: str) -> CityConfig:
    normalized = city_id.strip().lower()
    match = GRID_SITE_ID_PATTERN.match(normalized)
    if match is None:
        raise ValueError(f"Invalid virtual grid city identifier '{city_id}'")

    lat_hemi, lat_deg_s, lat_rem_s, lon_hemi, lon_deg_s, lon_rem_s, elev_s = match.groups()
    lat_abs = int(lat_deg_s) + int(lat_rem_s) / 100.0
    lon_abs = int(lon_deg_s) + int(lon_rem_s) / 100.0
    if lat_abs > 90.0 or lon_abs > 180.0:
        raise ValueError(f"Grid coordinates out of geographic range in '{city_id}'")

    latitude = round(lat_abs if lat_hemi == "n" else -lat_abs, 4)
    longitude = round(lon_abs if lon_hemi == "e" else -lon_abs, 4)
    elevation_m = float(int(elev_s))

    lat_label = f"{lat_abs:.2f}°{'N' if lat_hemi == 'n' else 'S'}"
    lon_label = f"{lon_abs:.2f}°{'E' if lon_hemi == 'e' else 'W'}"
    return CityConfig(
        id=normalized,
        name=f"Grid {lat_label} {lon_label}",
        country="Global Land Grid",
        latitude=latitude,
        longitude=longitude,
        elevation_m=elevation_m,
        timezone=solar_offset_timezone(longitude),
        climate_type="grid_cell",
    )
