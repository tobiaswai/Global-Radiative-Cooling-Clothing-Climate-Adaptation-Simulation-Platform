"""Global land-mask grid generator and batch elevation resolver (Stage 34, ADR 0034)."""

from __future__ import annotations

from collections.abc import Callable, Sequence
import hashlib
import json
import math
import os
from pathlib import Path
import time
from uuid import uuid4

from global_land_mask import globe
import httpx
import numpy as np

from app.core.cities import CityConfig
from app.core.config import BACKEND_DIRECTORY
from app.core.grid_sites import format_grid_city_id, parse_grid_city
from app.schemas.atlas import MAX_GRID_POINTS, AtlasGridSpec

OPEN_METEO_ELEVATION_URL = "https://api.open-meteo.com/v1/elevation"
ELEVATION_BATCH_SIZE = 100
ELEVATION_CACHE_DIRECTORY = BACKEND_DIRECTORY / "data" / "cache" / "elevation"


def _axis_centers(low: float, high: float, resolution: float) -> list[float]:
    span = high - low
    if span < resolution - 1e-9:
        return [round(0.5 * (low + high), 2)]
    count = max(1, int(math.floor((span + 1e-9) / resolution)))
    centers = [round(low + (idx + 0.5) * resolution, 2) for idx in range(count)]
    return [c for c in centers if low - 1e-9 <= c <= high + 1e-9]


def land_grid_coordinates(spec: AtlasGridSpec) -> list[tuple[float, float]]:
    """Generate (latitude, longitude) cell centers filtered to continental/island land."""
    lats = _axis_centers(spec.min_latitude, spec.max_latitude, spec.resolution_deg)
    lons = _axis_centers(spec.min_longitude, spec.max_longitude, spec.resolution_deg)
    if not lats or not lons:
        raise ValueError("Grid bounding box produced zero candidate cells")

    lat_grid, lon_grid = np.meshgrid(
        np.asarray(lats, dtype=float),
        np.asarray(lons, dtype=float),
        indexing="ij",
    )
    flat_lats = lat_grid.ravel()
    flat_lons = lon_grid.ravel()
    # global_land_mask expects lon in [-180, 180)
    safe_lons = np.clip(flat_lons, -180.0, 179.9999)
    land_mask = np.asarray(globe.is_land(flat_lats, safe_lons), dtype=bool)

    coords = [
        (round(float(lat), 2), round(float(lon), 2))
        for lat, lon, is_land in zip(flat_lats, flat_lons, land_mask, strict=True)
        if is_land
    ]
    if not coords:
        raise ValueError(
            "Selected bounding box contains 0 land grid cells after ocean masking; "
            "expand the bounding box or choose finer resolution_deg"
        )
    if len(coords) > MAX_GRID_POINTS:
        raise ValueError(
            f"Grid contains {len(coords)} land cells, exceeding the {MAX_GRID_POINTS}-cell limit; "
            "increase resolution_deg (e.g. 5.0 or 10.0) or narrow the bounding box"
        )
    return coords


def _elevation_cache_path(coords: Sequence[tuple[float, float]]) -> Path:
    serialized = json.dumps([[round(lat, 2), round(lon, 2)] for lat, lon in coords], separators=(",", ":"))
    digest = hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:24]
    return ELEVATION_CACHE_DIRECTORY / f"elev-{digest}.json"


def fetch_elevations_m(coords: Sequence[tuple[float, float]]) -> list[float]:
    """Batch-resolve DEM elevations [m] from Open-Meteo Elevation API with local disk caching."""
    if not coords:
        return []
    cache_file = _elevation_cache_path(coords)
    if cache_file.exists():
        try:
            cached = json.loads(cache_file.read_text(encoding="utf-8"))
            if isinstance(cached, list) and len(cached) == len(coords):
                return [float(v) for v in cached]
        except (OSError, ValueError):
            pass

    elevations: list[float] = []
    with httpx.Client(timeout=httpx.Timeout(30.0)) as client:
        for start in range(0, len(coords), ELEVATION_BATCH_SIZE):
            chunk = coords[start : start + ELEVATION_BATCH_SIZE]
            params = {
                "latitude": ",".join(f"{lat:.2f}" for lat, _ in chunk),
                "longitude": ",".join(f"{lon:.2f}" for _, lon in chunk),
            }
            last_error: Exception | None = None
            for attempt in range(3):
                try:
                    response = client.get(OPEN_METEO_ELEVATION_URL, params=params)
                    if response.status_code == 200:
                        body = response.json()
                        raw_list = body.get("elevation") or []
                        if len(raw_list) != len(chunk):
                            raise RuntimeError(
                                f"Open-Meteo Elevation returned {len(raw_list)} values for {len(chunk)} points"
                            )
                        elevations.extend(
                            0.0 if v is None or not math.isfinite(float(v)) else float(v)
                            for v in raw_list
                        )
                        last_error = None
                        break
                    last_error = RuntimeError(
                        f"Open-Meteo Elevation HTTP {response.status_code}: {response.text[:200]}"
                    )
                except Exception as exc:  # noqa: BLE001
                    last_error = exc
                time.sleep(0.6 * (attempt + 1))
            if last_error is not None:
                raise RuntimeError(f"Unable to resolve grid elevations: {last_error}") from last_error

    try:
        ELEVATION_CACHE_DIRECTORY.mkdir(parents=True, exist_ok=True)
        tmp = cache_file.with_name(f"{cache_file.name}.{uuid4().hex}.tmp")
        tmp.write_text(json.dumps(elevations), encoding="utf-8")
        os.replace(tmp, cache_file)
    except OSError:
        pass
    return elevations


def resolve_grid_cities(
    spec: AtlasGridSpec,
    *,
    elevation_fetcher: Callable[[Sequence[tuple[float, float]]], list[float]] | None = None,
) -> list[CityConfig]:
    coords = land_grid_coordinates(spec)
    fetcher = elevation_fetcher or fetch_elevations_m
    elevations = fetcher(coords)
    if len(elevations) != len(coords):
        raise ValueError("elevation_fetcher returned mismatched length")
    return [
        parse_grid_city(format_grid_city_id(lat, lon, elev))
        for (lat, lon), elev in zip(coords, elevations, strict=True)
    ]
