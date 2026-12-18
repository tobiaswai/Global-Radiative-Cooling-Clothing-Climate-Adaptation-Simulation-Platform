# Backend – 05_core_config

## Directory Structure
```text
backend/app/core/__init__.py
backend/app/core/auth.py
backend/app/core/cities.py
backend/app/core/config.py
backend/app/core/cors.py
backend/app/core/grid_sites.py
backend/app/core/runtime.py
backend/app/core/sites.py
backend/app/core/time.py
```

---

## Source Code

### File: `backend/app/core/__init__.py`
```python

```

### File: `backend/app/core/auth.py`
```python
"""Optional shared API access token middleware (Stage 37 / ADR 0037).

Pure ASGI middleware (streaming-safe for SSE endpoints) that enforces a single
shared access token ONLY when ``settings.api_access_token`` is configured to a
non-empty value. When unset or empty, all requests pass through with zero
overhead.
"""

from __future__ import annotations

import secrets
from urllib.parse import parse_qs

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send

from app.core.config import get_settings


EXEMPT_PATHS: frozenset[str] = frozenset({"/api/v1/health"})


def _extract_request_token(scope: Scope) -> str | None:
    """Extract an access token from Authorization Bearer, X-API-Token, or ?access_token=."""
    raw_headers: list[tuple[bytes, bytes]] = scope.get("headers") or []
    auth_header: str | None = None
    api_token_header: str | None = None

    for raw_key, raw_val in raw_headers:
        key_lower = raw_key.decode("latin-1").lower()
        if key_lower == "authorization" and auth_header is None:
            auth_header = raw_val.decode("latin-1").strip()
        elif key_lower == "x-api-token" and api_token_header is None:
            api_token_header = raw_val.decode("latin-1").strip()

    if auth_header:
        parts = auth_header.split(None, 1)
        if len(parts) == 2 and parts[0].lower() == "bearer" and parts[1].strip():
            return parts[1].strip()

    if api_token_header:
        return api_token_header

    raw_qs: bytes = scope.get("query_string") or b""
    if raw_qs:
        parsed = parse_qs(raw_qs.decode("latin-1"), keep_blank_values=False)
        values = parsed.get("access_token")
        if values and values[0].strip():
            return values[0].strip()

    return None


class ApiTokenMiddleware:
    """Enforce ``API_ACCESS_TOKEN`` across HTTP routes when configured."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope.get("type") != "http":
            await self.app(scope, receive, send)
            return

        expected = (get_settings().api_access_token or "").strip()
        if not expected:
            await self.app(scope, receive, send)
            return

        method = (scope.get("method") or "").upper()
        path = scope.get("path") or ""
        if method == "OPTIONS" or path in EXEMPT_PATHS:
            await self.app(scope, receive, send)
            return

        candidate = _extract_request_token(scope)
        if candidate is not None and secrets.compare_digest(
            candidate.encode("utf-8"),
            expected.encode("utf-8"),
        ):
            await self.app(scope, receive, send)
            return

        response = JSONResponse(
            status_code=401,
            headers={"WWW-Authenticate": "Bearer"},
            content={
                "detail": {
                    "code": "API_TOKEN_REQUIRED",
                    "message": "Valid API access token required.",
                }
            },
        )
        await response(scope, receive, send)


def add_api_token_middleware(app: FastAPI) -> None:
    """Register the optional API access token middleware on a FastAPI app."""
    app.add_middleware(ApiTokenMiddleware)

```

### File: `backend/app/core/cities.py`
```python
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class CityConfig:
    id: str
    name: str
    country: str
    latitude: float
    longitude: float
    elevation_m: float
    timezone: str
    climate_type: str


CITIES: dict[str, CityConfig] = {
    "dubai": CityConfig(
        id="dubai",
        name="Dubai",
        country="United Arab Emirates",
        latitude=25.2048,
        longitude=55.2708,
        elevation_m=16.0,
        timezone="Asia/Dubai",
        climate_type="hot_dry",
    ),
    "guangzhou": CityConfig(
        id="guangzhou",
        name="Guangzhou",
        country="China",
        latitude=23.1291,
        longitude=113.2644,
        elevation_m=21.0,
        timezone="Asia/Shanghai",
        climate_type="hot_humid",
    ),
    "lhasa": CityConfig(
        id="lhasa",
        name="Lhasa",
        country="China",
        latitude=29.6520,
        longitude=91.1721,
        elevation_m=3650.0,
        timezone="Asia/Shanghai",
        climate_type="high_altitude_solar",
    ),
    "singapore": CityConfig(
        id="singapore",
        name="Singapore",
        country="Singapore",
        latitude=1.3521,
        longitude=103.8198,
        elevation_m=15.0,
        timezone="Asia/Singapore",
        climate_type="equatorial_humid",
    ),
    "delhi": CityConfig(
        id="delhi",
        name="Delhi",
        country="India",
        latitude=28.6139,
        longitude=77.2090,
        elevation_m=216.0,
        timezone="Asia/Kolkata",
        climate_type="hot_semi_arid",
    ),
    "riyadh": CityConfig(
        id="riyadh",
        name="Riyadh",
        country="Saudi Arabia",
        latitude=24.7136,
        longitude=46.6753,
        elevation_m=612.0,
        timezone="Asia/Riyadh",
        climate_type="hot_desert",
    ),
    "cairo": CityConfig(
        id="cairo",
        name="Cairo",
        country="Egypt",
        latitude=30.0444,
        longitude=31.2357,
        elevation_m=23.0,
        timezone="Africa/Cairo",
        climate_type="hot_desert",
    ),
    "lagos": CityConfig(
        id="lagos",
        name="Lagos",
        country="Nigeria",
        latitude=6.5244,
        longitude=3.3792,
        elevation_m=41.0,
        timezone="Africa/Lagos",
        climate_type="tropical_humid",
    ),
    "nairobi": CityConfig(
        id="nairobi",
        name="Nairobi",
        country="Kenya",
        latitude=-1.2921,
        longitude=36.8219,
        elevation_m=1795.0,
        timezone="Africa/Nairobi",
        climate_type="tropical_highland",
    ),
    "phoenix": CityConfig(
        id="phoenix",
        name="Phoenix",
        country="United States",
        latitude=33.4484,
        longitude=-112.0740,
        elevation_m=331.0,
        timezone="America/Phoenix",
        climate_type="hot_desert",
    ),
    "houston": CityConfig(
        id="houston",
        name="Houston",
        country="United States",
        latitude=29.7604,
        longitude=-95.3698,
        elevation_m=13.0,
        timezone="America/Chicago",
        climate_type="humid_subtropical",
    ),
    "mexico-city": CityConfig(
        id="mexico-city",
        name="Mexico City",
        country="Mexico",
        latitude=19.4326,
        longitude=-99.1332,
        elevation_m=2240.0,
        timezone="America/Mexico_City",
        climate_type="subtropical_highland",
    ),
    "manaus": CityConfig(
        id="manaus",
        name="Manaus",
        country="Brazil",
        latitude=-3.1190,
        longitude=-60.0217,
        elevation_m=92.0,
        timezone="America/Manaus",
        climate_type="equatorial_humid",
    ),
    "sao-paulo": CityConfig(
        id="sao-paulo",
        name="São Paulo",
        country="Brazil",
        latitude=-23.5505,
        longitude=-46.6333,
        elevation_m=760.0,
        timezone="America/Sao_Paulo",
        climate_type="humid_subtropical",
    ),
    "darwin": CityConfig(
        id="darwin",
        name="Darwin",
        country="Australia",
        latitude=-12.4634,
        longitude=130.8456,
        elevation_m=31.0,
        timezone="Australia/Darwin",
        climate_type="tropical_savanna",
    ),
    "sydney": CityConfig(
        id="sydney",
        name="Sydney",
        country="Australia",
        latitude=-33.8688,
        longitude=151.2093,
        elevation_m=58.0,
        timezone="Australia/Sydney",
        climate_type="humid_subtropical",
    ),
    # Stage 32 (ADR 0032): four temperate / continental / Mediterranean cities for all-season & winter evaluation.
    "beijing": CityConfig(
        id="beijing",
        name="Beijing",
        country="China",
        latitude=39.9042,
        longitude=116.4074,
        elevation_m=44.0,
        timezone="Asia/Shanghai",
        climate_type="temperate_continental",
    ),
    "london": CityConfig(
        id="london",
        name="London",
        country="United Kingdom",
        latitude=51.5072,
        longitude=-0.1276,
        elevation_m=11.0,
        timezone="Europe/London",
        climate_type="temperate_oceanic",
    ),
    "melbourne": CityConfig(
        id="melbourne",
        name="Melbourne",
        country="Australia",
        latitude=-37.8136,
        longitude=144.9631,
        elevation_m=31.0,
        timezone="Australia/Melbourne",
        climate_type="temperate_oceanic",
    ),
    "madrid": CityConfig(
        id="madrid",
        name="Madrid",
        country="Spain",
        latitude=40.4168,
        longitude=-3.7038,
        elevation_m=657.0,
        timezone="Europe/Madrid",
        climate_type="mediterranean",
    ),
}


def get_city(city_id: str) -> CityConfig:
    """Built-in city or registered custom site (Stage 22, ADR 0022).

    Archived custom sites still resolve so stored jobs remain loadable.
    """
    normalized_id = city_id.strip().lower()

    if normalized_id in CITIES:
        return CITIES[normalized_id]

    from app.core.sites import find_custom_city  # lazy: sites imports this module

    custom = find_custom_city(normalized_id)
    if custom is not None:
        return custom

    if normalized_id.startswith("grid_"):
        from app.core.grid_sites import parse_grid_city

        return parse_grid_city(normalized_id)

    supported = ", ".join(sorted(CITIES))

    raise ValueError(
        f"City not supported '{city_id}'. "
        f"Currently supported: {supported}"
    )


def list_cities(
    *,
    include_custom: bool = True,
    include_archived: bool = False,
) -> list[CityConfig]:
    cities = list(CITIES.values())
    if include_custom:
        from app.core.sites import list_custom_cities

        cities += list_custom_cities(include_archived=include_archived)
    return sorted(
        cities,
        key=lambda city: (
            city.country,
            city.name,
        ),
    )


def city_to_dict(
    city: CityConfig,
) -> dict[str, str | float]:
    return asdict(city)
```

### File: `backend/app/core/config.py`
```python
"""Application settings."""

from functools import lru_cache
from pathlib import Path
from pydantic import Field


from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


BACKEND_DIRECTORY = Path(__file__).resolve().parents[2]


def split_csv_setting(value: str) -> list[str]:
    """Split a comma-separated application setting."""
    return [
        item.strip()
        for item in value.split(",")
        if item.strip()
    ]


class Settings(BaseSettings):
    app_name: str = "Radiative Cooling Simulation API"
    app_env: str = "development"

    database_url: str = (
        "postgresql+psycopg://"
        "rc_user:rc_password@localhost:5432/"
        "radiative_cooling"
    )

    celery_broker_url: str = "redis://localhost:6379/0"
    celery_result_backend: str = "redis://localhost:6379/1"

    frontend_origin: str = "http://localhost:3000"

    result_directory: Path = (
        BACKEND_DIRECTORY / "data" / "results"
    )

    # Leave this empty to use the operating system temporary directory.
    numba_cache_dir: str | None = Field(
        default=None,
        validation_alias="NUMBA_CACHE_DIR",
    )

    # Stage 37 (ADR 0037): Optional single shared API access token.
    # Leave unset/empty in local development to keep authentication disabled.
    api_access_token: str | None = Field(
        default=None,
        validation_alias="API_ACCESS_TOKEN",
    )

    cors_origins: str = "http://localhost:3000"
    cors_methods: str = (
        "GET,POST,PUT,PATCH,DELETE,OPTIONS"
    )
    cors_headers: str = (
        "Accept,Authorization,Content-Type,Origin,"
        "X-Requested-With,Last-Event-ID,X-API-Token"
    )
    cors_expose_headers: str = "Content-Disposition"
    cors_allow_credentials: bool = True

    model_config = SettingsConfigDict(
        env_file=BACKEND_DIRECTORY / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    weather_lock_redis_url: str = (
        "redis://localhost:6379/2"
    )

    weather_lock_timeout_seconds: int = 180
    weather_lock_blocking_timeout_seconds: int = 190

    @property
    def cors_origin_list(self) -> list[str]:
        return split_csv_setting(self.cors_origins)

    @property
    def cors_method_list(self) -> list[str]:
        return [
            method.upper()
            for method in split_csv_setting(
                self.cors_methods
            )
        ]

    @property
    def cors_header_list(self) -> list[str]:
        headers = split_csv_setting(self.cors_headers)
        existing_lower = {item.lower() for item in headers}
        for auth_header in ("Authorization", "X-API-Token"):
            if auth_header.lower() not in existing_lower:
                headers.append(auth_header)
        return headers

    @property
    def cors_exposed_header_list(self) -> list[str]:
        return split_csv_setting(
            self.cors_expose_headers
        )

    @property
    def auth_enabled(self) -> bool:
        return bool(self.api_access_token and self.api_access_token.strip())
    
    # Stage 7 reliability
    CITY_LEASE_TTL_SECONDS: int = 180        # lease validity window
    CITY_HEARTBEAT_SECONDS: int = 30         # heartbeat interval; must be << TTL
    CITY_MAX_RETRIES: int = 3                # retry_count ceiling
    LEASE_REAPER_INTERVAL_SECONDS: int = 60  # beat reaper period
    CHECKPOINT_EVERY_MONTHS: int = 1         # one checkpoint per month
    # Stage 13 surrogate datasets and model artifacts
    surrogate_directory: Path = BACKEND_DIRECTORY / "data" / "surrogate"
    # Stage 14: recovery of surrogate work whose worker died
    SURROGATE_CHUNK_TIMEOUT_SECONDS: int = 3 * 3600
    SURROGATE_CHUNK_MAX_ATTEMPTS: int = 4
    SURROGATE_TRAINING_TIMEOUT_SECONDS: int = 6 * 3600
    SURROGATE_REAPER_INTERVAL_SECONDS: int = 600
    # Stage 17: a study stuck in "finalizing" longer than this is retried by the beat task
    ROBUSTNESS_FINALIZE_TIMEOUT_SECONDS: int = 1800
    # Stage 22 (ADR 0022): multi-source weather, custom sites, catalog and refresh
    NASA_POWER_LATENCY_DAYS: int = 7
    NASA_POWER_COMMUNITY: str = "RE"
    custom_sites_path: Path = BACKEND_DIRECTORY / "data" / "sites" / "custom_sites.json"
    WEATHER_REFRESH_ENABLED: bool = False
    WEATHER_REFRESH_CITY_IDS: str = ""
    WEATHER_REFRESH_SOURCES: str = "open_meteo_era5"
    WEATHER_REFRESH_INTERVAL_SECONDS: int = 86400
    WEATHER_PREFETCH_MAX_ITEMS: int = 240

    @property
    def weather_refresh_city_list(self) -> list[str]:
        return [c.lower() for c in split_csv_setting(self.WEATHER_REFRESH_CITY_IDS)]

    @property
    def weather_refresh_source_list(self) -> list[str]:
        return split_csv_setting(self.WEATHER_REFRESH_SOURCES)

@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the cached application settings."""
    application_settings = Settings()
    application_settings.surrogate_directory.mkdir(parents=True, exist_ok=True)
    application_settings.result_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    return application_settings


# Keep this alias for modules that still import `settings` directly.
settings = get_settings()
```

### File: `backend/app/core/cors.py`
```python
"""Central CORS middleware configuration."""

from __future__ import annotations

from collections.abc import Sequence

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


def normalize_values(values: Sequence[str]) -> list[str]:
    """Remove blank and duplicate configuration values."""
    normalized: list[str] = []
    seen: set[str] = set()

    for value in values:
        item = value.strip()

        if not item or item in seen:
            continue

        normalized.append(item)
        seen.add(item)

    return normalized


def add_cors_middleware(
    application: FastAPI,
    *,
    origins: Sequence[str],
    methods: Sequence[str],
    headers: Sequence[str],
    expose_headers: Sequence[str],
    allow_credentials: bool,
) -> None:
    """Register CORS middleware exactly once."""
    already_registered = any(
        getattr(middleware, "cls", None) is CORSMiddleware
        for middleware in application.user_middleware
    )

    if already_registered:
        raise RuntimeError(
            "CORS middleware has already been registered."
        )

    normalized_origins = normalize_values(origins)
    normalized_methods = [
        method.upper()
        for method in normalize_values(methods)
    ]
    normalized_headers = normalize_values(headers)
    normalized_exposed_headers = normalize_values(expose_headers)

    if not normalized_origins:
        raise ValueError(
            "At least one CORS origin must be configured."
        )

    if not normalized_methods:
        raise ValueError(
            "At least one CORS method must be configured."
        )

    if allow_credentials:
        wildcard_fields = {
            "origins": normalized_origins,
            "methods": normalized_methods,
            "headers": normalized_headers,
        }

        for field_name, values in wildcard_fields.items():
            if "*" in values:
                raise ValueError(
                    "CORS wildcard values cannot be used for "
                    f"{field_name} when credentials are enabled."
                )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=normalized_origins,
        allow_credentials=allow_credentials,
        allow_methods=normalized_methods,
        allow_headers=normalized_headers,
        expose_headers=normalized_exposed_headers,
    )
```

### File: `backend/app/core/grid_sites.py`
```python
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

```

### File: `backend/app/core/runtime.py`
```python
"""Process-level runtime configuration."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path
from typing import Final


APPLICATION_CACHE_DIRECTORY_NAME: Final = (
    "radiative-cooling-platform"
)
NUMBA_CACHE_DIRECTORY_NAME: Final = "numba"
NUMBA_CACHE_ENVIRONMENT_VARIABLE: Final = "NUMBA_CACHE_DIR"

PathValue = str | os.PathLike[str]


def _read_path_value(
    value: PathValue | None,
) -> str | None:
    """Convert a path-like value into non-empty text."""
    if value is None:
        return None

    raw_value = os.fspath(value)

    if not isinstance(raw_value, str):
        raise TypeError("Path values must resolve to text.")

    normalized_value = raw_value.strip()

    return normalized_value or None


def normalize_path(path_value: PathValue) -> Path:
    """Expand and convert a path into an absolute path."""
    normalized_value = _read_path_value(path_value)

    if normalized_value is None:
        raise ValueError("A non-empty path is required.")

    expanded_value = os.path.expandvars(
        os.path.expanduser(normalized_value)
    )

    path = Path(expanded_value)

    if not path.is_absolute():
        path = Path.cwd() / path

    return path.resolve(strict=False)


def _prepare_cache_directory(
    cache_directory: Path,
) -> None:
    """Create the cache directory and verify write access."""
    try:
        cache_directory.mkdir(
            mode=0o700,
            parents=True,
            exist_ok=True,
        )

        if not cache_directory.is_dir():
            raise NotADirectoryError(
                f"{cache_directory} is not a directory."
            )

        with tempfile.NamedTemporaryFile(
            mode="w+b",
            prefix=".numba-cache-write-test-",
            dir=cache_directory,
        ) as probe_file:
            probe_file.write(b"ok")
            probe_file.flush()

    except OSError as error:
        raise RuntimeError(
            "Unable to create or write to the Numba cache "
            f"directory at {cache_directory}."
        ) from error


def configure_numba_cache(
    configured_directory: PathValue | None = None,
    *,
    temporary_root: PathValue | None = None,
) -> Path:
    """Configure a writable cross-platform Numba cache.

    Directory precedence:

    1. The process NUMBA_CACHE_DIR environment variable.
    2. The configured_directory argument.
    3. An application-specific system temporary directory.
    """
    environment_directory = _read_path_value(
        os.environ.get(NUMBA_CACHE_ENVIRONMENT_VARIABLE)
    )
    settings_directory = _read_path_value(
        configured_directory
    )

    if environment_directory is not None:
        cache_directory = normalize_path(
            environment_directory
        )
    elif settings_directory is not None:
        cache_directory = normalize_path(
            settings_directory
        )
    else:
        temporary_root_value = _read_path_value(
            temporary_root
        )

        if temporary_root_value is not None:
            root_directory = normalize_path(
                temporary_root_value
            )
        else:
            root_directory = normalize_path(
                tempfile.gettempdir()
            )

        cache_directory = (
            root_directory
            / APPLICATION_CACHE_DIRECTORY_NAME
            / NUMBA_CACHE_DIRECTORY_NAME
        ).resolve(strict=False)

    _prepare_cache_directory(cache_directory)

    os.environ[NUMBA_CACHE_ENVIRONMENT_VARIABLE] = str(
        cache_directory
    )

    return cache_directory


def configure_runtime(
    numba_cache_dir: PathValue | None = None,
) -> Path:
    """Configure process-level runtime directories."""
    return configure_numba_cache(
        configured_directory=numba_cache_dir,
    )
```

### File: `backend/app/core/sites.py`
```python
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

```

### File: `backend/app/core/time.py`
```python
from datetime import datetime, timezone


def utc_now() -> datetime:
    """Timezone-aware UTC now. Shared by API layer and Celery tasks."""
    return datetime.now(timezone.utc)
```

