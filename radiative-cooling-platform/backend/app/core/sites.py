"""File-backed registry of user-defined sites (Stage 22, ADR 0022).

``get_city`` is synchronous and called from API handlers, workers and pure
services without a database session, so custom sites live in one JSON file
under ``data/`` (shared by API and workers exactly like the weather cache).

Rules:
* Built-in city ids cannot be reused; ids are immutable.
* Sites are never edited or deleted. Archiving hides a site from lists while
  ``get_city`` keeps resolving it, so stored jobs and results stay loadable.
* Writes take an O_EXCL lock file and replace the registry atomically.
"""

from __future__ import annotations

import json
import logging
import os
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from threading import Lock
from uuid import uuid4

from app.core.cities import CITIES, CityConfig
from app.core.config import settings
from app.schemas.site import CustomSite, CustomSiteCreate

logger = logging.getLogger(__name__)

REGISTRY_FORMAT = 1
NEARBY_DEGREES = 0.05
HIGH_ALTITUDE_M = 2500.0
LOCK_TIMEOUT_SECONDS = 10.0
STALE_LOCK_SECONDS = 60.0

_cache_lock = Lock()
_cache: tuple[str, int, int, dict[str, CustomSite]] | None = None


class SiteConflictError(ValueError):
    """Id collision or an operation that is not allowed on a site."""


def registry_path() -> Path:
    return Path(settings.custom_sites_path)


def _read(path: Path) -> dict[str, CustomSite]:
    if not path.exists():
        return {}
    payload = json.loads(path.read_text(encoding="utf-8"))
    return {item["id"]: CustomSite.model_validate(item) for item in payload.get("sites", [])}


def load_custom_sites() -> dict[str, CustomSite]:
    """All registered sites (archived included), cached on (path, mtime, size)."""
    global _cache
    path = registry_path()
    try:
        stat = path.stat()
    except FileNotFoundError:
        return {}
    key = (str(path), stat.st_mtime_ns, stat.st_size)
    with _cache_lock:
        if _cache is not None and _cache[:3] == key:
            return _cache[3]
    try:
        sites = _read(path)
    except (OSError, ValueError, KeyError) as error:
        logger.error("Custom site registry %s is unreadable: %s", path, error)
        return {}
    with _cache_lock:
        _cache = (*key, sites)
    return sites


def to_city_config(site: CustomSite) -> CityConfig:
    return CityConfig(
        id=site.id, name=site.name, country=site.country, latitude=site.latitude,
        longitude=site.longitude, elevation_m=site.elevation_m, timezone=site.timezone,
        climate_type=site.climate_type,
    )


def find_custom_city(city_id: str) -> CityConfig | None:
    site = load_custom_sites().get(city_id)
    return None if site is None else to_city_config(site)


def list_custom_cities(*, include_archived: bool = False) -> list[CityConfig]:
    return [to_city_config(s) for s in load_custom_sites().values()
            if include_archived or s.archived_at is None]


@contextmanager
def _registry_lock(path: Path):
    lock = path.with_name(f"{path.name}.lock")
    lock.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + LOCK_TIMEOUT_SECONDS
    while True:
        try:
            os.close(os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            break
        except FileExistsError:
            try:
                if time.time() - lock.stat().st_mtime > STALE_LOCK_SECONDS:
                    lock.unlink(missing_ok=True)
                    continue
            except FileNotFoundError:
                continue
            if time.monotonic() > deadline:
                raise TimeoutError("the custom site registry is locked by another writer")
            time.sleep(0.05)
    try:
        yield
    finally:
        lock.unlink(missing_ok=True)


def _write(path: Path, sites: dict[str, CustomSite]) -> None:
    payload = {
        "format": REGISTRY_FORMAT,
        "sites": [s.model_dump(mode="json") for s in sorted(sites.values(), key=lambda s: s.id)],
    }
    temporary = path.with_name(f"{path.name}.{uuid4().hex}.tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporary, path)


def _nearby_warnings(request: CustomSiteCreate, sites: dict[str, CustomSite]) -> list[str]:
    known = [(c.id, c.latitude, c.longitude) for c in CITIES.values()]
    known += [(s.id, s.latitude, s.longitude) for s in sites.values() if s.archived_at is None]
    warnings = []
    for other_id, latitude, longitude in known:
        if (abs(latitude - request.latitude) <= NEARBY_DEGREES
                and abs(longitude - request.longitude) <= NEARBY_DEGREES):
            warnings.append(f"within {NEARBY_DEGREES} deg of '{other_id}': both use the same reanalysis cell")
    if request.elevation_m > HIGH_ALTITUDE_M:
        warnings.append("high-altitude site: NASA POWER has no elevation downscaling (ADR 0022)")
    return warnings


def create_custom_site(request: CustomSiteCreate) -> tuple[CustomSite, list[str]]:
    path = registry_path()
    with _registry_lock(path):
        sites = _read(path)
        if request.id in CITIES:
            raise SiteConflictError(f"'{request.id}' is a built-in city id")
        if request.id in sites:
            raise SiteConflictError(f"custom site '{request.id}' already exists (ids are immutable)")
        warnings = _nearby_warnings(request, sites)
        site = CustomSite(**request.model_dump(), created_at=datetime.now(timezone.utc))
        sites[site.id] = site
        _write(path, sites)
    return site, warnings


def archive_custom_site(site_id: str) -> CustomSite:
    normalized = site_id.strip().lower()
    if normalized in CITIES:
        raise SiteConflictError("built-in cities cannot be archived")
    path = registry_path()
    with _registry_lock(path):
        sites = _read(path)
        if normalized not in sites:
            raise KeyError(normalized)
        site = sites[normalized]
        if site.archived_at is None:
            site = site.model_copy(update={"archived_at": datetime.now(timezone.utc)})
            sites[normalized] = site
            _write(path, sites)
    return site
