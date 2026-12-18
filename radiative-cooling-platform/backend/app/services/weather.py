from __future__ import annotations

import hashlib
import json
import logging
from datetime import (
    date,
    datetime,
    timedelta,
    timezone,
)
from datetime import timezone as dt_timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import httpx

from app.core.cities import CITIES, CityConfig
from app.schemas.weather import (
    CityResponse,
    WeatherPoint,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)

import asyncio
import os
from uuid import uuid4

from redis.asyncio import Redis

from redis.exceptions import RedisError

from app.core.config import BACKEND_DIRECTORY, settings

from app.services.weather_quality import (
    DEFAULT_STEP_SECONDS,
    WeatherInsufficientCoverageError,
    ensure_window_covered,
    fill_short_gaps,
    normalize_timeline,
    payload_sha256,
)
from app.services.weather_catalog import (
    evict_overlapping_subwindow_caches,
    find_covering_cached_payloads,
    params_dates,
    record_catalog_entry,
)
from app.services.weather_sources import DEFAULT_WEATHER_SOURCE, get_provider

OPEN_METEO_ARCHIVE_URL = (
    "https://archive-api.open-meteo.com/v1/archive"
)

HOURLY_VARIABLES = [
    "temperature_2m",
    "relative_humidity_2m",
    "wind_speed_10m",
    "shortwave_radiation",
    "direct_radiation",
    "diffuse_radiation",
    "direct_normal_irradiance",
]
# Stage 11: requested only when the environment assumptions need them, so the
# default request (and therefore the cache key and payload hash) is unchanged.
OPTIONAL_HOURLY_VARIABLES: dict[str, str] = {
    "cloud_cover": "cloud_cover_percent",
    "soil_temperature_0_to_7cm": "soil_temperature_c",
}

CACHE_DIRECTORY = BACKEND_DIRECTORY / "data" / "cache" / "weather"


def city_to_response(
    city: CityConfig,
) -> CityResponse:
    return CityResponse(
        id=city.id,
        name=city.name,
        country=city.country,
        latitude=city.latitude,
        longitude=city.longitude,
        elevation_m=city.elevation_m,
        timezone=city.timezone,
        climate_type=city.climate_type,
        custom=city.id not in CITIES,
    )


def normalize_local_datetime(
    value: datetime,
    timezone_name: str,
) -> datetime:
    city_timezone = ZoneInfo(timezone_name)

    if value.tzinfo is None:
        return value.replace(
            tzinfo=city_timezone
        )

    return value.astimezone(city_timezone)


def validate_archive_date(
    end_time: datetime,
) -> None:
    # ERA5 historical archive typically lags by ~5 days.
    latest_safe_date = (
        datetime.now(timezone.utc).date()
        - timedelta(days=5)
    )

    if end_time.date() > latest_safe_date:
        raise ValueError(
            "ERA5 historical data are typically delayed by approximately "
            "five days. Please select a date no later than "
            f"{latest_safe_date.isoformat()}."
        )


def build_request_params(
    city: CityConfig,
    start_date: date,
    end_date: date,
    extra_variables: tuple[str, ...] = (),
) -> dict[str, str | float]:
    unknown = set(extra_variables) - set(OPTIONAL_HOURLY_VARIABLES)
    if unknown:
        raise ValueError(f"Unsupported weather variables: {sorted(unknown)}")

    hourly = HOURLY_VARIABLES + sorted(set(extra_variables))
    return {
        "latitude": city.latitude,
        "longitude": city.longitude,
        "elevation": city.elevation_m,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "hourly": ",".join(hourly),
        "timezone": city.timezone,
        "wind_speed_unit": "ms",
        "temperature_unit": "celsius",
        "models": "era5",
        "cell_selection": "land",
    }


def build_cache_path(
    params: dict[str, str | float],
) -> Path:
    serialized = json.dumps(
        params,
        sort_keys=True,
        ensure_ascii=True,
    )

    digest = hashlib.sha256(
        serialized.encode("utf-8")
    ).hexdigest()[:20]

    return CACHE_DIRECTORY / f"{digest}.json"

def read_cached_payload(
    cache_path: Path,
) -> dict | None:
    if not cache_path.exists():
        return None

    try:
        return json.loads(
            cache_path.read_text(
                encoding="utf-8"
            )
        )
    except (
        OSError,
        json.JSONDecodeError,
    ):
        return None


def write_cached_payload_atomic(
    cache_path: Path,
    payload: dict,
) -> None:
    temporary_path = cache_path.with_name(
        f"{cache_path.name}."
        f"{uuid4().hex}.tmp"
    )

    temporary_path.write_text(
        json.dumps(
            payload,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    os.replace(
        temporary_path,
        cache_path,
    )


def build_weather_lock_name(
    cache_path: Path,
) -> str:
    return (
        "weather-download-lock:"
        f"{cache_path.stem}"
    )

async def request_open_meteo(
    params: dict[str, str | float],
    *,
    force_refresh: bool = False,
) -> tuple[dict, bool]:
    # The global name is resolved at call time so tests can patch the downloader.
    refresh_kwargs = {"force_refresh": True} if force_refresh else {}
    return await request_cached_payload(
        params, lambda p: download_open_meteo_payload(p), **refresh_kwargs
    )


_DEFAULT_REQUEST_OPEN_METEO = request_open_meteo


async def request_cached_payload(
    params: dict[str, str | float],
    downloader,
    *,
    force_refresh: bool = False,
) -> tuple[dict, bool]:
    """Disk cache + Redis lock shared by every weather source (Stage 22, 27).

    ``params`` is the cache key material; non-default providers include a
    ``provider`` entry so their keys never collide with Open-Meteo keys.
    When ``force_refresh=True`` (Stage 27, ADR 0027), bypasses any existing
    cached file and atomically overwrites it with fresh upstream data.
    """
    cache_path = build_cache_path(
        params
    )

    CACHE_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True,
    )

    if not force_refresh:
        cached_payload = read_cached_payload(
            cache_path
        )

        if cached_payload is not None:
            return cached_payload, True

    redis_client = Redis.from_url(
        settings.weather_lock_redis_url,
        decode_responses=True,
    )

    lock = redis_client.lock(
        build_weather_lock_name(
            cache_path
        ),
        timeout=(
            settings
            .weather_lock_timeout_seconds
        ),
        blocking_timeout=(
            settings
            .weather_lock_blocking_timeout_seconds
        ),
    )

    acquired = False

    try:
        acquired = await lock.acquire()

        if not acquired:
            raise RuntimeError(
                "Timed out while waiting for "
                "the weather download lock"
            )

        if not force_refresh:
            cached_payload = read_cached_payload(
                cache_path
            )

            if cached_payload is not None:
                return cached_payload, True

        payload = await downloader(
            params
        )

        write_cached_payload_atomic(
            cache_path,
            payload,
        )

        return payload, False

    except (RedisError, OSError):
        # Redis is unreachable or timed out. redis-py raises RedisError
        # subclasses (NOT the builtin ConnectionError); OSError covers socket
        # level failures. Weather must stay available without the lock.
        if not force_refresh:
            cached_payload = read_cached_payload(cache_path)
            if cached_payload is not None:
                return cached_payload, True
        payload = await downloader(params)
        write_cached_payload_atomic(cache_path, payload)
        return payload, False

    finally:
        if acquired:
            try:
                await lock.release()
            except Exception:
                pass

        await redis_client.aclose()

def require_hourly_array(
    hourly: dict,
    name: str,
    expected_length: int,
) -> list:
    values = hourly.get(name)

    if values is None:
        raise RuntimeError(
            f"Open-Meteo response is missing variable: {name}"
        )

    if len(values) != expected_length:
        raise RuntimeError(
            f"Open-Meteo variable {name} has inconsistent length"
        )

    return values


def safe_float(
    value: object,
    variable_name: str,
    index: int,
) -> float:
    if value is None:
        raise RuntimeError(
            f"{variable_name} is missing at index {index}"
        )

    return float(value)

logger = logging.getLogger(__name__)


def to_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        raise ValueError("to_utc requires an aware datetime")
    return value.astimezone(dt_timezone.utc)


def payload_timezone(payload: dict, city: CityConfig):
    """Fixed offset Open-Meteo applied when rendering local time strings.

    Open-Meteo returns one utc_offset_seconds per response and renders every
    hourly time string with it. Re-applying the same fixed offset is the exact
    inverse; ZoneInfo(city.timezone) is not, because on a DST fall-back day it
    maps two different instants to the same wall-clock string.
    """
    offset = payload.get("utc_offset_seconds")
    if offset is None:
        logger.warning(
            "Open-Meteo payload lacks utc_offset_seconds; falling back to "
            "ZoneInfo(%s). DST days may be mis-parsed.", city.timezone,
        )
        return ZoneInfo(city.timezone)
    return dt_timezone(timedelta(seconds=int(offset)))

def parse_weather_points(
    payload: dict,
    city: CityConfig,
) -> list[WeatherPoint]:
    hourly = payload.get("hourly")

    if not hourly:
        raise RuntimeError(
            "Open-Meteo response is missing hourly data"
        )

    times = hourly.get("time", [])
    expected_length = len(times)

    if expected_length == 0:
        raise RuntimeError(
            "Open-Meteo response is missing weather time points"
        )

    temperature = require_hourly_array(
        hourly,
        "temperature_2m",
        expected_length,
    )
    humidity = require_hourly_array(
        hourly,
        "relative_humidity_2m",
        expected_length,
    )
    wind_speed = require_hourly_array(
        hourly,
        "wind_speed_10m",
        expected_length,
    )
    ghi = require_hourly_array(
        hourly,
        "shortwave_radiation",
        expected_length,
    )
    direct = require_hourly_array(
        hourly,
        "direct_radiation",
        expected_length,
    )
    diffuse = require_hourly_array(
        hourly,
        "diffuse_radiation",
        expected_length,
    )
    dni = require_hourly_array(
        hourly,
        "direct_normal_irradiance",
        expected_length,
    )

    optional_series: dict[str, list] = {}
    for api_name, field_name in OPTIONAL_HOURLY_VARIABLES.items():
        values = hourly.get(api_name)
        if values is None:
            continue
        if len(values) != expected_length:
            raise RuntimeError(f"Open-Meteo variable {api_name} has inconsistent length")
        optional_series[field_name] = values
        
    tz = payload_timezone(payload, city)
    points: list[WeatherPoint] = []

    for index, timestamp_text in enumerate(times):
        # Open-Meteo returns local timestamps without an embedded UTC offset
        # when a timezone parameter is requested.
        timestamp = datetime.fromisoformat(timestamp_text).replace(tzinfo=tz)

        points.append(
            WeatherPoint(
                timestamp=timestamp,
                air_temperature_c=safe_float(
                    temperature[index],
                    "temperature_2m",
                    index,
                ),
                relative_humidity_percent=safe_float(
                    humidity[index],
                    "relative_humidity_2m",
                    index,
                ),
                wind_speed_m_s=safe_float(
                    wind_speed[index],
                    "wind_speed_10m",
                    index,
                ),
                ghi_w_m2=max(
                    0.0,
                    safe_float(
                        ghi[index],
                        "shortwave_radiation",
                        index,
                    ),
                ),
                direct_radiation_w_m2=max(
                    0.0,
                    safe_float(
                        direct[index],
                        "direct_radiation",
                        index,
                    ),
                ),
                diffuse_radiation_w_m2=max(
                    0.0,
                    safe_float(
                        diffuse[index],
                        "diffuse_radiation",
                        index,
                    ),
                ),
                dni_w_m2=max(
                    0.0,
                    safe_float(
                        dni[index],
                        "direct_normal_irradiance",
                        index,
                    ),
                ),
                **{
                    field: (None if values[index] is None else float(values[index]))
                    for field, values in optional_series.items()
                },
            )
        )

    return points


async def get_historical_weather(
    city: CityConfig,
    start_time_local: datetime,
    duration_minutes: int,
    extra_variables: tuple[str, ...] = (),
    source: str | None = None,
    *,
    force_refresh: bool = False,
    padding_hours: int = 1,
    max_gap_fill_steps: int = 0,
) -> WeatherTimeSeries:
    start_time = normalize_local_datetime(start_time_local, city.timezone)
    end_time = (to_utc(start_time) + timedelta(minutes=duration_minutes)).astimezone(
        ZoneInfo(city.timezone)
    )
    # ``source`` and ``force_refresh`` are forwarded only when non-default so patched
    # range functions with the Stage 21 signature keep working.
    extra_kwargs: dict = {}
    if source not in (None, DEFAULT_WEATHER_SOURCE):
        extra_kwargs["source"] = source
    if force_refresh:
        extra_kwargs["force_refresh"] = True
    if max_gap_fill_steps > 0:
        extra_kwargs["max_gap_fill_steps"] = max_gap_fill_steps
    return await get_historical_weather_range(
        city=city,
        start_time_local=start_time,
        end_time_local=end_time,
        padding_hours=padding_hours,
        extra_variables=extra_variables,
        **extra_kwargs,
    )

async def get_historical_weather_range(
    *,
    city: CityConfig,
    start_time_local: datetime,
    end_time_local: datetime,
    padding_hours: int = 1,
    require_window_coverage: bool = True,
    extra_variables: tuple[str, ...] = (),
    source: str | None = None,
    force_refresh: bool = False,
    max_gap_fill_steps: int = 0,
) -> WeatherTimeSeries:
    """Fetch, normalise and validate an hourly series for a local time range.

    ``source`` selects the public data source (ADR 0022); None means ERA5 via
    Open-Meteo, whose request parameters and cache keys are those of Stage 21.
    ``require_window_coverage=True`` (default) rejects any response that does
    not fully bracket ``[start, end]`` or that has a gap inside it. Callers
    that prefetch a long range and slice it later (monthly analysis) pass
    ``False``; each slice then enforces coverage for its own window.
    """
    start_time = normalize_local_datetime(
        start_time_local,
        city.timezone,
    )

    end_time = normalize_local_datetime(
        end_time_local,
        city.timezone,
    )

    if end_time <= start_time:
        raise ValueError(
            "end_time_local must be after start_time_local"
        )

    provider = get_provider(source)
    is_default_source = provider.descriptor.id == DEFAULT_WEATHER_SOURCE
    label = provider.descriptor.short_label
    extra_variables = tuple(extra_variables)

    provider.validate_window(start_time, end_time)

    query_start = start_time - timedelta(hours=padding_hours)
    query_end = end_time + timedelta(hours=padding_hours)

    params = provider.build_params(city, query_start, query_end, extra_variables)
    exact_cache_path = build_cache_path(params)
    req_start_iso, req_end_iso = params_dates(params)

    # Stage 28 (ADR 0028): If exact cache key misses and force_refresh is False, attempt to
    # slice directly from a covering monthly/7-day cached payload recorded in weather_catalog.
    if (
        not force_refresh
        and (not is_default_source or request_open_meteo is _DEFAULT_REQUEST_OPEN_METEO)
        and read_cached_payload(exact_cache_path) is None
        and req_start_iso
        and req_end_iso
    ):
        for candidate_path in find_covering_cached_payloads(
            CACHE_DIRECTORY,
            city_id=city.id,
            source_id=provider.descriptor.id,
            start_date=date.fromisoformat(req_start_iso),
            end_date=date.fromisoformat(req_end_iso),
            extra_variables=extra_variables,
            latitude=city.latitude,
            longitude=city.longitude,
        ):
            superset_payload = read_cached_payload(candidate_path)
            if superset_payload is None:
                continue
            try:
                superset_raw = provider.parse(superset_payload, city)
                superset_cleaned, superset_quality = normalize_timeline(
                    superset_raw,
                    expected_step_seconds=DEFAULT_STEP_SECONDS,
                )
                if max_gap_fill_steps > 0:
                    superset_cleaned, superset_quality = fill_short_gaps(
                        superset_cleaned,
                        superset_quality,
                        max_missing_steps=max_gap_fill_steps,
                    )
                if require_window_coverage:
                    ensure_window_covered(
                        superset_cleaned,
                        window_start=start_time,
                        window_end=end_time,
                        step_seconds=superset_quality.expected_step_seconds,
                        label=f"{label} weather for {city.name}",
                    )
                sliced_pts = [
                    pt for pt in superset_cleaned if query_start <= pt.timestamp <= query_end
                ]
                if len(sliced_pts) < 2:
                    continue
                _, sliced_quality = normalize_timeline(
                    sliced_pts,
                    expected_step_seconds=DEFAULT_STEP_SECONDS,
                )
                if max_gap_fill_steps > 0 and superset_quality.notes:
                    fill_notes = [n for n in superset_quality.notes if "linearly interpolated" in n]
                    if fill_notes:
                        sliced_quality = sliced_quality.model_copy(
                            update={"notes": [*sliced_quality.notes, *fill_notes]}
                        )
                digest = payload_sha256(superset_payload)
                return WeatherTimeSeries(
                    city=city_to_response(city),
                    requested_start_time=start_time,
                    requested_end_time=end_time,
                    points=sliced_pts,
                    source=provider.source_metadata(
                        superset_payload,
                        city,
                        from_cache=True,
                        payload_sha256=digest,
                        quality=sliced_quality,
                        extra_variables=extra_variables,
                    ),
                )
            except Exception:  # noqa: BLE001
                continue

    refresh_kwargs = {"force_refresh": True} if force_refresh else {}
    if is_default_source:
        payload, from_cache = await request_open_meteo(params, **refresh_kwargs)
    else:
        payload, from_cache = await request_cached_payload(
            params, provider.download, **refresh_kwargs
        )

    raw_points = provider.parse(payload, city)

    raw_cleaned_points, raw_quality = normalize_timeline(
        raw_points,
        expected_step_seconds=DEFAULT_STEP_SECONDS,  # hourly data was requested; never infer
    )
    if max_gap_fill_steps > 0:
        cleaned_points, quality = fill_short_gaps(
            raw_cleaned_points,
            raw_quality,
            max_missing_steps=max_gap_fill_steps,
        )
    else:
        cleaned_points, quality = raw_cleaned_points, raw_quality

    if require_window_coverage:
        ensure_window_covered(
            cleaned_points,
            window_start=start_time,
            window_end=end_time,
            step_seconds=quality.expected_step_seconds,
            label=f"{label} weather for {city.name}",
        )

    selected_points = [
        point
        for point in cleaned_points
        if query_start <= point.timestamp <= query_end
    ]

    if not require_window_coverage and len(selected_points) < 2:
        raise WeatherInsufficientCoverageError(
            f"{label} returned fewer than two weather points for "
            f"{city.name} between {query_start.isoformat()} and "
            f"{query_end.isoformat()}"
        )

    digest = payload_sha256(payload)
    _record_catalog(
        params=params, city=city, source_id=provider.descriptor.id,
        points=raw_cleaned_points, quality=raw_quality, digest=digest,
        from_cache=from_cache, extra_variables=extra_variables,
    )
    if force_refresh and not from_cache and req_start_iso and req_end_iso:
        try:
            evict_overlapping_subwindow_caches(
                CACHE_DIRECTORY,
                city_id=city.id,
                source_id=provider.descriptor.id,
                refreshed_cache_path=exact_cache_path,
                start_date=date.fromisoformat(req_start_iso),
                end_date=date.fromisoformat(req_end_iso),
            )
        except Exception:  # noqa: BLE001
            logger.warning("Could not evict overlapping weather sub-window caches", exc_info=True)

    return WeatherTimeSeries(
        city=city_to_response(city),
        requested_start_time=start_time,
        requested_end_time=end_time,
        points=selected_points,
        source=provider.source_metadata(
            payload, city, from_cache=from_cache, payload_sha256=digest,
            quality=quality, extra_variables=extra_variables,
        ),
    )


def _record_catalog(*, params, city, source_id, points, quality, digest, from_cache,
                    extra_variables) -> None:
    """Best effort: the catalog must never fail a weather request (ADR 0022)."""
    try:
        record_catalog_entry(
            build_cache_path(params), source_id=source_id, city_id=city.id, params=params,
            points=points, quality=quality, payload_digest=digest,
            from_cache=from_cache, extra_variables=extra_variables,
            latitude=city.latitude, longitude=city.longitude, elevation_m=city.elevation_m,
        )
    except Exception:  # noqa: BLE001
        logger.warning("Could not record weather catalog entry", exc_info=True)

def slice_weather_time_series(
    *,
    weather: WeatherTimeSeries,
    start_time_local: datetime,
    duration_minutes: int,
    padding_hours: int = 1,
    max_gap_fill_steps: int = 0,
) -> WeatherTimeSeries:
    """Cut a padded sub-series and enforce coverage of the exposure window."""
    start_time = normalize_local_datetime(
        start_time_local,
        weather.city.timezone,
    )

    end_time = (to_utc(start_time) + timedelta(minutes=duration_minutes)).astimezone(
        ZoneInfo(weather.city.timezone)
    )

    points = weather.points
    source_meta = weather.source
    step_seconds = (
        source_meta.quality.expected_step_seconds
        if source_meta.quality is not None
        else DEFAULT_STEP_SECONDS
    )
    if max_gap_fill_steps > 0:
        base_quality = (
            source_meta.quality
            if source_meta.quality is not None
            else normalize_timeline(points, expected_step_seconds=step_seconds)[1]
        )
        filled_pts, filled_quality = fill_short_gaps(
            points,
            base_quality,
            max_missing_steps=max_gap_fill_steps,
        )
        if len(filled_pts) != len(points):
            points = filled_pts
            source_meta = source_meta.model_copy(update={"quality": filled_quality})

    # Validate against the FULL prefetched series first, so that a window
    # outside the data reports "does not cover" rather than "fewer than two".
    ensure_window_covered(
        points,
        window_start=start_time,
        window_end=end_time,
        step_seconds=step_seconds,
        label="Prefetched weather",
    )

    query_start = start_time - timedelta(hours=padding_hours)
    query_end = end_time + timedelta(hours=padding_hours)

    selected_points = [
        point
        for point in points
        if query_start <= point.timestamp <= query_end
    ]

    return WeatherTimeSeries(
        city=weather.city,
        requested_start_time=start_time,
        requested_end_time=end_time,
        points=selected_points,
        source=source_meta,
    )

async def download_open_meteo_payload(
    params: dict[str, str | float],
) -> dict:
    async with httpx.AsyncClient(
        timeout=httpx.Timeout(60.0),
    ) as client:
        response = await client.get(
            OPEN_METEO_ARCHIVE_URL,
            params=params,
        )

    if response.status_code != 200:
        try:
            error_body = response.json()
            reason = error_body.get(
                "reason",
                response.text,
            )
        except ValueError:
            reason = response.text

        raise RuntimeError(
            "Open-Meteo request failed: "
            f"HTTP {response.status_code}: "
            f"{reason}"
        )

    return response.json()