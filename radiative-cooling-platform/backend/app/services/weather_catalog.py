"""Weather cache catalog (Stage 22, ADR 0022).

Every cached payload ``<digest>.json`` may have a sidecar ``<digest>.meta.json``
describing what it contains (source, site, dates, variables, quality). The
sidecar is written by the process that holds the payload, never shared between
writers, and replaced atomically, so no database table or lock is needed.
"""

from __future__ import annotations

import json
import os
from collections.abc import Iterable, Sequence
from datetime import date, datetime, timezone
from pathlib import Path
from uuid import uuid4

from app.schemas.weather import WeatherPoint, WeatherQualityReport

CATALOG_FORMAT = 1
SIDECAR_SUFFIX = ".meta.json"
DEFAULT_SOURCE_ID = "open_meteo_era5"


def sidecar_path(cache_path: Path) -> Path:
    return cache_path.with_name(f"{cache_path.stem}{SIDECAR_SUFFIX}")


def _iso_date(value: object) -> str | None:
    if value is None:
        return None
    text = str(value)
    if len(text) == 8 and text.isdigit():  # NASA POWER YYYYMMDD
        return date(int(text[:4]), int(text[4:6]), int(text[6:])).isoformat()
    return text


def params_dates(params: dict) -> tuple[str | None, str | None]:
    """(start, end) ISO dates of the request, for either provider's parameter names."""
    return (_iso_date(params.get("start_date", params.get("start"))),
            _iso_date(params.get("end_date", params.get("end"))))


def _write_atomic(path: Path, payload: dict) -> None:
    temporary = path.with_name(f"{path.name}.{uuid4().hex}.tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    os.replace(temporary, path)


def record_catalog_entry(
    cache_path: Path,
    *,
    source_id: str,
    city_id: str,
    params: dict,
    points: Sequence[WeatherPoint],
    quality: WeatherQualityReport,
    payload_digest: str,
    from_cache: bool,
    extra_variables: Iterable[str],
    latitude: float | None = None,
    longitude: float | None = None,
    elevation_m: float | None = None,
) -> dict | None:
    """Write the sidecar after a download. Cache hits never write (older files are
    indexed by scripts/backfill_weather_catalog.py), so reading a cache has no side effects."""
    if not cache_path.exists():
        return None
    side = sidecar_path(cache_path)
    if from_cache:
        return None
    start, end = params_dates(params)
    entry = {
        "catalog_format": CATALOG_FORMAT,
        "cache_file": cache_path.name,
        "source": source_id,
        "city_id": city_id,
        "start_date": start,
        "end_date": end,
        "variables": sorted(set(extra_variables)),
        "payload_sha256": payload_digest,
        "point_count": len(points),
        "gap_count": len(quality.gaps),
        "missing_steps": sum(gap.missing_steps for gap in quality.gaps),
        "first_timestamp": None if quality.first_timestamp is None else quality.first_timestamp.isoformat(),
        "last_timestamp": None if quality.last_timestamp is None else quality.last_timestamp.isoformat(),
        "byte_size": cache_path.stat().st_size,
        "recorded_at": datetime.now(timezone.utc).isoformat(),
    }
    if latitude is not None:
        entry["latitude"] = float(latitude)
    if longitude is not None:
        entry["longitude"] = float(longitude)
    if elevation_m is not None:
        entry["elevation_m"] = float(elevation_m)
    _write_atomic(side, entry)
    return entry


def _is_payload(path: Path) -> bool:
    return path.suffix == ".json" and not path.name.endswith(SIDECAR_SUFFIX)


def list_catalog(
    directory: Path,
    *,
    city_id: str | None = None,
    source: str | None = None,
) -> tuple[list[dict], int]:
    """Entries matching the filters and the number of payloads without a sidecar."""
    if not directory.exists():
        return [], 0
    entries: list[dict] = []
    indexed: set[str] = set()
    for side in directory.glob(f"*{SIDECAR_SUFFIX}"):
        try:
            entry = json.loads(side.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        indexed.add(str(entry.get("cache_file")))
        if not (directory / str(entry.get("cache_file"))).exists():
            continue  # payload removed by hand; ignore the stale sidecar
        if city_id and entry.get("city_id") != city_id:
            continue
        if source and entry.get("source", DEFAULT_SOURCE_ID) != source:
            continue
        entries.append(entry)
    unindexed = sum(1 for path in directory.glob("*.json") if _is_payload(path) and path.name not in indexed)
    entries.sort(key=lambda e: (str(e.get("city_id")), str(e.get("source")), str(e.get("start_date"))))
    return entries, unindexed


def find_covering_cached_payloads(
    directory: Path,
    *,
    city_id: str,
    source_id: str,
    start_date: date,
    end_date: date,
    extra_variables: Iterable[str],
    latitude: float | None = None,
    longitude: float | None = None,
) -> list[Path]:
    """Return cached payload paths whose date span and variable set cover the requested window.

    Ordered newest-first by ``recorded_at`` so freshly prefetched monthly or ``recent_7d``
    payloads satisfy single-day or sub-window queries with zero upstream HTTP downloads (Stage 28).
    """
    if not directory.exists():
        return []
    needed_vars = set(extra_variables)
    start_iso = start_date.isoformat()
    end_iso = end_date.isoformat()
    matches: list[tuple[str, int, Path]] = []

    for side in directory.glob(f"*{SIDECAR_SUFFIX}"):
        try:
            entry = json.loads(side.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if entry.get("city_id") != city_id:
            continue
        if entry.get("source", DEFAULT_SOURCE_ID) != source_id:
            continue
        if latitude is not None and entry.get("latitude") is not None:
            if abs(float(entry["latitude"]) - float(latitude)) > 1e-4:
                continue
        if longitude is not None and entry.get("longitude") is not None:
            if abs(float(entry["longitude"]) - float(longitude)) > 1e-4:
                continue
        entry_vars = set(entry.get("variables") or ())
        if not needed_vars.issubset(entry_vars):
            continue
        entry_start = entry.get("start_date")
        entry_end = entry.get("end_date")
        if not isinstance(entry_start, str) or not isinstance(entry_end, str):
            continue
        if not (entry_start <= start_iso and entry_end >= end_iso):
            continue
        payload_path = directory / str(entry.get("cache_file") or "")
        if not payload_path.is_file():
            continue
        matches.append(
            (
                str(entry.get("recorded_at") or ""),
                int(entry.get("point_count") or 0),
                payload_path,
            )
        )

    matches.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [item[2] for item in matches]


def evict_overlapping_subwindow_caches(
    directory: Path,
    *,
    city_id: str,
    source_id: str,
    refreshed_cache_path: Path,
    start_date: date,
    end_date: date,
) -> int:
    """Remove stale narrower cached sub-windows superseded by a ``force_refresh=True`` download."""
    if not directory.exists():
        return 0
    start_iso = start_date.isoformat()
    end_iso = end_date.isoformat()
    evicted = 0

    for side in list(directory.glob(f"*{SIDECAR_SUFFIX}")):
        try:
            entry = json.loads(side.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        cache_file = str(entry.get("cache_file") or "")
        if not cache_file or cache_file == refreshed_cache_path.name:
            continue
        if entry.get("city_id") != city_id or entry.get("source", DEFAULT_SOURCE_ID) != source_id:
            continue
        entry_start = entry.get("start_date")
        entry_end = entry.get("end_date")
        if not isinstance(entry_start, str) or not isinstance(entry_end, str):
            continue
        # Evict any narrower or equal sub-window enclosed by the newly refreshed range.
        if entry_start >= start_iso and entry_end <= end_iso:
            payload_path = directory / cache_file
            try:
                payload_path.unlink(missing_ok=True)
                side.unlink(missing_ok=True)
                evicted += 1
            except OSError:
                continue
    return evicted
