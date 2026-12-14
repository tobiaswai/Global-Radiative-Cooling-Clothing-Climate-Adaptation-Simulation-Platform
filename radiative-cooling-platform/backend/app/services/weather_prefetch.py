"""On-demand and scheduled weather prefetch & refresh (Stage 22 & 24, ADR 0022/0024).

A prefetch warms the cache entries that global batches, optimizations and
surrogate datasets request: one call per (site, month) with the monthly window
``[month start, next month start + start hour + duration]`` and the optional
variables of the chosen environment preset. Stage 24 adds immediate on-demand
refresh for both ``latest_complete_month`` and ``recent_7d`` rolling windows.
"""

from __future__ import annotations

from collections import Counter
from datetime import date, datetime, timedelta, timezone

from app.core.cities import get_city
from app.core.config import settings
from app.schemas.environment import DEFAULT_WEATHER_SOURCE, preset_assumptions
from app.schemas.weather_pipeline import (
    MAX_ON_DEMAND_REFRESH_ITEMS,
    WeatherPrefetchCreate,
    WeatherPrefetchItem,
    WeatherRefreshConfigResponse,
    WeatherRefreshCreate,
    WeatherRefreshResponse,
)
from app.services.climate_adaptation import get_next_month_start
from app.services.environment_model import required_weather_variables
from app.services.weather import get_historical_weather_range
from app.services.weather_quality import WeatherDataError
from app.services.weather_sources import get_provider, list_descriptors

DEFAULT_REFRESH_FALLBACK_CITIES: tuple[str, ...] = (
    "dubai",
    "guangzhou",
    "phoenix",
    "singapore",
)
RECENT_REFRESH_WINDOW_DAYS = 7


def monthly_prefetch_window(
    year: int,
    month: int,
    local_start_hour: int,
    duration_minutes: int,
) -> tuple[datetime, datetime]:
    """Same window as optimization.evaluator and climate_adaptation (cache-key parity)."""
    start = datetime(year, month, 1)
    end = get_next_month_start(year=year, month=month) + timedelta(
        hours=local_start_hour,
        minutes=duration_minutes,
    )
    return start, end


def prefetch_plan(request: WeatherPrefetchCreate) -> list[tuple[str, int, int]]:
    for city_id in request.city_ids:
        get_city(city_id)  # fail fast on unknown sites
    return [(city_id, year, month) for city_id in request.city_ids for year, month in request.months]


async def prefetch_month(
    *,
    city_id: str,
    source: str,
    year: int,
    month: int,
    extra_variables: tuple[str, ...],
    local_start_hour: int = 12,
    duration_minutes: int = 120,
) -> WeatherPrefetchItem:
    start, end = monthly_prefetch_window(year, month, local_start_hour, duration_minutes)
    source_kwargs = {} if source == DEFAULT_WEATHER_SOURCE else {"source": source}
    try:
        series = await get_historical_weather_range(
            city=get_city(city_id),
            start_time_local=start,
            end_time_local=end,
            padding_hours=1,
            require_window_coverage=False,
            extra_variables=extra_variables,
            **source_kwargs,
        )
    except (WeatherDataError, ValueError, RuntimeError) as error:
        return WeatherPrefetchItem(
            city_id=city_id,
            source=source,
            year=year,
            month=month,
            status="failed",
            error=str(error)[:500],
        )
    quality = series.source.quality
    return WeatherPrefetchItem(
        city_id=city_id,
        source=source,
        year=year,
        month=month,
        status="cached" if series.source.from_cache else "downloaded",
        point_count=len(series.points),
        gap_count=0 if quality is None else len(quality.gaps),
        payload_sha256=series.source.payload_sha256,
    )


async def refresh_recent_window(
    *,
    city_id: str,
    source: str,
    today: date,
    extra_variables: tuple[str, ...],
    window_days: int = RECENT_REFRESH_WINDOW_DAYS,
) -> WeatherPrefetchItem:
    """Warm a trailing N-day rolling window ending at ``today - latency_days``."""
    descriptor = get_provider(source).descriptor
    end_day = today - timedelta(days=descriptor.latency_days)
    start_day = end_day - timedelta(days=max(1, window_days - 1))
    start = datetime(start_day.year, start_day.month, start_day.day, 0, 0)
    end = datetime(end_day.year, end_day.month, end_day.day, 14, 0)
    source_kwargs = {} if source == DEFAULT_WEATHER_SOURCE else {"source": source}
    try:
        series = await get_historical_weather_range(
            city=get_city(city_id),
            start_time_local=start,
            end_time_local=end,
            padding_hours=1,
            require_window_coverage=False,
            extra_variables=extra_variables,
            **source_kwargs,
        )
    except (WeatherDataError, ValueError, RuntimeError) as error:
        return WeatherPrefetchItem(
            city_id=city_id,
            source=source,
            year=end_day.year,
            month=end_day.month,
            status="failed",
            error=str(error)[:500],
        )
    quality = series.source.quality
    return WeatherPrefetchItem(
        city_id=city_id,
        source=source,
        year=end_day.year,
        month=end_day.month,
        status="cached" if series.source.from_cache else "downloaded",
        point_count=len(series.points),
        gap_count=0 if quality is None else len(quality.gaps),
        payload_sha256=series.source.payload_sha256,
    )


def preset_extra_variables(request: WeatherPrefetchCreate) -> tuple[str, ...]:
    return required_weather_variables(preset_assumptions(request.environment_preset))


def summarize(items: list[WeatherPrefetchItem]) -> dict:
    counts = Counter(item.status for item in items)
    return {
        "total": len(items),
        **{k: counts.get(k, 0) for k in ("downloaded", "cached", "failed")},
    }


def latest_complete_month(today: date, latency_days: int) -> tuple[int, int]:
    """Latest month whose prefetch window (which ends on the 1st of the next month)
    is older than the source latency."""
    cutoff = today - timedelta(days=latency_days + 1)
    first_of_cutoff_month = cutoff.replace(day=1)
    previous = first_of_cutoff_month - timedelta(days=1)
    return previous.year, previous.month


def build_refresh_config(today: date | None = None) -> WeatherRefreshConfigResponse:
    ref_day = today or datetime.now(timezone.utc).date()
    configured_cities = settings.weather_refresh_city_list
    default_cities = configured_cities if configured_cities else list(DEFAULT_REFRESH_FALLBACK_CITIES)
    latest_by_source: dict[str, str] = {}
    for desc in list_descriptors():
        year, month = latest_complete_month(ref_day, desc.latency_days)
        latest_by_source[desc.id] = f"{year:04d}-{month:02d}"

    return WeatherRefreshConfigResponse(
        scheduled_enabled=settings.WEATHER_REFRESH_ENABLED,
        interval_seconds=settings.WEATHER_REFRESH_INTERVAL_SECONDS,
        configured_city_ids=configured_cities,
        configured_sources=settings.weather_refresh_source_list,
        default_on_demand_city_ids=default_cities,
        latest_complete_month_by_source=latest_by_source,
        recent_window_days=RECENT_REFRESH_WINDOW_DAYS,
    )


async def run_on_demand_refresh(
    request: WeatherRefreshCreate,
    *,
    today: date | None = None,
) -> WeatherRefreshResponse:
    ref_day = today or datetime.now(timezone.utc).date()
    city_ids = (
        request.city_ids
        if request.city_ids is not None
        else (settings.weather_refresh_city_list or list(DEFAULT_REFRESH_FALLBACK_CITIES))
    )
    for city_id in city_ids:
        get_city(city_id)

    total_pairs = len(city_ids) * len(request.sources)
    if total_pairs > MAX_ON_DEMAND_REFRESH_ITEMS:
        raise ValueError(
            f"on-demand refresh covers {total_pairs} site-source pairs; "
            f"the limit is {MAX_ON_DEMAND_REFRESH_ITEMS}"
        )

    extra = required_weather_variables(preset_assumptions(request.environment_preset))
    items: list[WeatherPrefetchItem] = []

    for source in request.sources:
        descriptor = get_provider(source).descriptor
        year, month = latest_complete_month(ref_day, descriptor.latency_days)
        for city_id in city_ids:
            if request.mode == "recent_7d":
                item = await refresh_recent_window(
                    city_id=city_id,
                    source=source,
                    today=ref_day,
                    extra_variables=extra,
                )
            else:
                item = await prefetch_month(
                    city_id=city_id,
                    source=source,
                    year=year,
                    month=month,
                    extra_variables=extra,
                )
            items.append(item)

    return WeatherRefreshResponse(
        mode=request.mode,
        refreshed_at=datetime.now(timezone.utc),
        items=items,
        summary=summarize(items),
    )
