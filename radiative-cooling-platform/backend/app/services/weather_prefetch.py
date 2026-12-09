"""On-demand and scheduled weather prefetch (Stage 22, ADR 0022).

A prefetch warms exactly the cache entries that global batches, optimizations
and surrogate datasets request: one call per (site, month) with the monthly
window ``[month start, next month start + start hour + duration]`` and the
optional variables of the chosen environment preset.
"""

from __future__ import annotations

from collections import Counter
from datetime import date, datetime, timedelta

from app.core.cities import get_city
from app.schemas.environment import DEFAULT_WEATHER_SOURCE, preset_assumptions
from app.schemas.weather_pipeline import WeatherPrefetchCreate, WeatherPrefetchItem
from app.services.climate_adaptation import get_next_month_start
from app.services.environment_model import required_weather_variables
from app.services.weather import get_historical_weather_range
from app.services.weather_quality import WeatherDataError


def monthly_prefetch_window(year: int, month: int, local_start_hour: int,
                            duration_minutes: int) -> tuple[datetime, datetime]:
    """Same window as optimization.evaluator and climate_adaptation (cache-key parity)."""
    start = datetime(year, month, 1)
    end = get_next_month_start(year=year, month=month) + timedelta(
        hours=local_start_hour, minutes=duration_minutes,
    )
    return start, end


def prefetch_plan(request: WeatherPrefetchCreate) -> list[tuple[str, int, int]]:
    for city_id in request.city_ids:
        get_city(city_id)  # fail fast on unknown sites
    return [(city_id, year, month) for city_id in request.city_ids for year, month in request.months]


async def prefetch_month(*, city_id: str, source: str, year: int, month: int,
                         extra_variables: tuple[str, ...], local_start_hour: int = 12,
                         duration_minutes: int = 120) -> WeatherPrefetchItem:
    start, end = monthly_prefetch_window(year, month, local_start_hour, duration_minutes)
    source_kwargs = {} if source == DEFAULT_WEATHER_SOURCE else {"source": source}
    try:
        series = await get_historical_weather_range(
            city=get_city(city_id), start_time_local=start, end_time_local=end, padding_hours=1,
            require_window_coverage=False, extra_variables=extra_variables, **source_kwargs,
        )
    except (WeatherDataError, ValueError, RuntimeError) as error:
        return WeatherPrefetchItem(city_id=city_id, source=source, year=year, month=month,
                                   status="failed", error=str(error)[:500])
    quality = series.source.quality
    return WeatherPrefetchItem(
        city_id=city_id, source=source, year=year, month=month,
        status="cached" if series.source.from_cache else "downloaded",
        point_count=len(series.points),
        gap_count=0 if quality is None else len(quality.gaps),
        payload_sha256=series.source.payload_sha256,
    )


def preset_extra_variables(request: WeatherPrefetchCreate) -> tuple[str, ...]:
    return required_weather_variables(preset_assumptions(request.environment_preset))


def summarize(items: list[WeatherPrefetchItem]) -> dict:
    counts = Counter(item.status for item in items)
    return {"total": len(items), **{k: counts.get(k, 0) for k in ("downloaded", "cached", "failed")}}


def latest_complete_month(today: date, latency_days: int) -> tuple[int, int]:
    """Latest month whose prefetch window (which ends on the 1st of the next month)
    is older than the source latency."""
    cutoff = today - timedelta(days=latency_days + 1)
    first_of_cutoff_month = cutoff.replace(day=1)
    previous = first_of_cutoff_month - timedelta(days=1)
    return previous.year, previous.month
