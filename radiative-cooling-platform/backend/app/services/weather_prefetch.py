"""On-demand and scheduled weather prefetch & refresh (Stage 22, 24 & 26, ADR 0022/0024/0026).

A prefetch warms the cache entries that global batches, optimizations and
surrogate datasets request: one call per (site, month) with the monthly window
``[month start, next month start + start hour + duration]`` and the optional
variables of the chosen environment preset. Stage 24 adds immediate on-demand
refresh for both ``latest_complete_month`` and ``recent_7d`` rolling windows.
Stage 26 adds atomic file-backed runtime schedule overrides so the Web UI can
toggle and configure scheduled Celery Beat refreshes without editing ``.env``.
"""

from __future__ import annotations

import csv
import io
import json
import os
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from uuid import uuid4

from app.core.cities import get_city
from app.core.config import BACKEND_DIRECTORY, settings
from app.schemas.environment import DEFAULT_WEATHER_SOURCE, WEATHER_SOURCE_IDS, preset_assumptions
from app.schemas.weather import WeatherTimeSeries
from app.schemas.weather_pipeline import (
    MAX_ON_DEMAND_REFRESH_ITEMS,
    WEATHER_BEAT_POLL_SECONDS,
    WeatherPrefetchCreate,
    WeatherPrefetchItem,
    WeatherRefreshConfigResponse,
    WeatherRefreshConfigUpdate,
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
REFRESH_CONFIG_PATH: Path = BACKEND_DIRECTORY / "data" / "sites" / "weather_refresh_config.json"
REFRESH_STATE_PATH: Path = BACKEND_DIRECTORY / "data" / "sites" / "weather_refresh_state.json"

WEATHER_HISTORY_CSV_HEADERS: list[str] = [
    "timestamp",
    "city_id",
    "source_id",
    "air_temperature_c",
    "relative_humidity_percent",
    "wind_speed_m_s",
    "ghi_w_m2",
    "direct_radiation_w_m2",
    "diffuse_radiation_w_m2",
    "dni_w_m2",
    "cloud_cover_percent",
    "soil_temperature_c",
    "longwave_down_w_m2",
]


@dataclass(frozen=True)
class EffectiveRefreshSchedule:
    enabled: bool
    interval_seconds: int
    city_ids: list[str]
    sources: list[str]
    override_active: bool


def load_refresh_schedule_override(path: Path | None = None) -> WeatherRefreshConfigUpdate | None:
    target = path if path is not None else REFRESH_CONFIG_PATH
    if not target.exists():
        return None
    try:
        raw = json.loads(target.read_text(encoding="utf-8"))
        return WeatherRefreshConfigUpdate.model_validate(raw)
    except (OSError, ValueError, KeyError):
        return None


def save_refresh_schedule_override(
    update: WeatherRefreshConfigUpdate,
    *,
    path: Path | None = None,
) -> WeatherRefreshConfigUpdate:
    for city_id in update.configured_city_ids:
        get_city(city_id)
    target = path if path is not None else REFRESH_CONFIG_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = update.model_dump(mode="json")
    temp = target.with_name(f"{target.name}.{uuid4().hex}.tmp")
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temp, target)
    return update


def effective_refresh_schedule(path: Path | None = None) -> EffectiveRefreshSchedule:
    override = load_refresh_schedule_override(path)
    if override is not None:
        return EffectiveRefreshSchedule(
            enabled=override.scheduled_enabled,
            interval_seconds=override.interval_seconds,
            city_ids=list(override.configured_city_ids),
            sources=list(override.configured_sources),
            override_active=True,
        )
    return EffectiveRefreshSchedule(
        enabled=settings.WEATHER_REFRESH_ENABLED,
        interval_seconds=settings.WEATHER_REFRESH_INTERVAL_SECONDS,
        city_ids=settings.weather_refresh_city_list,
        sources=settings.weather_refresh_source_list,
        override_active=False,
    )


def _resolve_state_path(state_path: Path | None, config_path: Path | None = None) -> Path:
    if state_path is not None:
        return state_path
    base = config_path if config_path is not None else REFRESH_CONFIG_PATH
    return base.with_name("weather_refresh_state.json")


def load_last_scheduled_refresh_at(
    state_path: Path | None = None,
    *,
    config_path: Path | None = None,
) -> datetime | None:
    target = _resolve_state_path(state_path, config_path)
    if not target.exists():
        return None
    try:
        raw = json.loads(target.read_text(encoding="utf-8"))
        stamp = raw.get("last_scheduled_refresh_at")
        if not isinstance(stamp, str) or not stamp:
            return None
        parsed = datetime.fromisoformat(stamp)
        return parsed if parsed.tzinfo is not None else parsed.replace(tzinfo=timezone.utc)
    except (OSError, ValueError, TypeError):
        return None


def save_last_scheduled_refresh_at(
    refreshed_at: datetime,
    *,
    state_path: Path | None = None,
    config_path: Path | None = None,
) -> None:
    target = _resolve_state_path(state_path, config_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    utc_value = (
        refreshed_at.astimezone(timezone.utc)
        if refreshed_at.tzinfo is not None
        else refreshed_at.replace(tzinfo=timezone.utc)
    )
    temp = target.with_name(f"{target.name}.{uuid4().hex}.tmp")
    temp.write_text(
        json.dumps({"last_scheduled_refresh_at": utc_value.isoformat()}, indent=2),
        encoding="utf-8",
    )
    os.replace(temp, target)


def is_scheduled_refresh_due(
    now: datetime,
    interval_seconds: int,
    last_refresh_at: datetime | None,
) -> bool:
    if last_refresh_at is None:
        return True
    elapsed = (now.astimezone(timezone.utc) - last_refresh_at.astimezone(timezone.utc)).total_seconds()
    return elapsed >= max(60, int(interval_seconds))


def export_weather_history_csv(series: WeatherTimeSeries) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(WEATHER_HISTORY_CSV_HEADERS)
    source_id = series.source.source_id or DEFAULT_WEATHER_SOURCE
    for pt in series.points:
        writer.writerow([
            pt.timestamp.isoformat(),
            series.city.id,
            source_id,
            pt.air_temperature_c,
            pt.relative_humidity_percent,
            pt.wind_speed_m_s,
            pt.ghi_w_m2,
            pt.direct_radiation_w_m2,
            pt.diffuse_radiation_w_m2,
            pt.dni_w_m2,
            "" if pt.cloud_cover_percent is None else pt.cloud_cover_percent,
            "" if pt.soil_temperature_c is None else pt.soil_temperature_c,
            "" if pt.longwave_down_w_m2 is None else pt.longwave_down_w_m2,
        ])
    return output.getvalue()


def export_weather_history_parquet(series: WeatherTimeSeries) -> bytes:
    """Serialize cleaned hourly weather points to Apache Parquet with Zstandard compression (Stage 36, ADR 0036)."""
    import pandas as pd

    source_id = series.source.source_id or DEFAULT_WEATHER_SOURCE
    digest = series.source.payload_sha256
    rows = [
        {
            "timestamp": pt.timestamp.isoformat(),
            "city_id": series.city.id,
            "source_id": source_id,
            "air_temperature_c": float(pt.air_temperature_c),
            "relative_humidity_percent": float(pt.relative_humidity_percent),
            "wind_speed_m_s": float(pt.wind_speed_m_s),
            "ghi_w_m2": float(pt.ghi_w_m2),
            "direct_radiation_w_m2": float(pt.direct_radiation_w_m2),
            "diffuse_radiation_w_m2": float(pt.diffuse_radiation_w_m2),
            "dni_w_m2": float(pt.dni_w_m2),
            "cloud_cover_percent": (
                None if pt.cloud_cover_percent is None else float(pt.cloud_cover_percent)
            ),
            "soil_temperature_c": (
                None if pt.soil_temperature_c is None else float(pt.soil_temperature_c)
            ),
            "longwave_down_w_m2": (
                None if pt.longwave_down_w_m2 is None else float(pt.longwave_down_w_m2)
            ),
            "payload_sha256": digest,
        }
        for pt in series.points
    ]
    columns = [*WEATHER_HISTORY_CSV_HEADERS, "payload_sha256"]
    df = pd.DataFrame(rows, columns=columns)
    buf = io.BytesIO()
    df.to_parquet(buf, engine="pyarrow", compression="zstd", index=False)
    return buf.getvalue()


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
    force_refresh: bool = False,
) -> WeatherPrefetchItem:
    start, end = monthly_prefetch_window(year, month, local_start_hour, duration_minutes)
    call_kwargs: dict = {} if source == DEFAULT_WEATHER_SOURCE else {"source": source}
    if force_refresh:
        call_kwargs["force_refresh"] = True
    try:
        series = await get_historical_weather_range(
            city=get_city(city_id),
            start_time_local=start,
            end_time_local=end,
            padding_hours=1,
            require_window_coverage=False,
            extra_variables=extra_variables,
            **call_kwargs,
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
    force_refresh: bool = False,
) -> WeatherPrefetchItem:
    """Warm or overwrite a trailing N-day rolling window ending at ``today - latency_days``."""
    descriptor = get_provider(source).descriptor
    end_day = today - timedelta(days=descriptor.latency_days)
    start_day = end_day - timedelta(days=max(1, window_days - 1))
    start = datetime(start_day.year, start_day.month, start_day.day, 0, 0)
    end = datetime(end_day.year, end_day.month, end_day.day, 14, 0)
    call_kwargs: dict = {} if source == DEFAULT_WEATHER_SOURCE else {"source": source}
    if force_refresh:
        call_kwargs["force_refresh"] = True
    try:
        series = await get_historical_weather_range(
            city=get_city(city_id),
            start_time_local=start,
            end_time_local=end,
            padding_hours=1,
            require_window_coverage=False,
            extra_variables=extra_variables,
            **call_kwargs,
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


def build_refresh_config(
    today: date | None = None,
    *,
    path: Path | None = None,
    state_path: Path | None = None,
) -> WeatherRefreshConfigResponse:
    ref_day = today or datetime.now(timezone.utc).date()
    schedule = effective_refresh_schedule(path)
    default_cities = schedule.city_ids if schedule.city_ids else list(DEFAULT_REFRESH_FALLBACK_CITIES)
    latest_by_source: dict[str, str] = {}
    for desc in list_descriptors():
        year, month = latest_complete_month(ref_day, desc.latency_days)
        latest_by_source[desc.id] = f"{year:04d}-{month:02d}"

    return WeatherRefreshConfigResponse(
        scheduled_enabled=schedule.enabled,
        interval_seconds=schedule.interval_seconds,
        configured_city_ids=schedule.city_ids,
        configured_sources=schedule.sources,
        default_on_demand_city_ids=default_cities,
        latest_complete_month_by_source=latest_by_source,
        recent_window_days=RECENT_REFRESH_WINDOW_DAYS,
        override_active=schedule.override_active,
        last_scheduled_refresh_at=load_last_scheduled_refresh_at(state_path, config_path=path),
        beat_poll_seconds=min(settings.WEATHER_REFRESH_INTERVAL_SECONDS, WEATHER_BEAT_POLL_SECONDS),
    )


async def run_on_demand_refresh(
    request: WeatherRefreshCreate,
    *,
    today: date | None = None,
) -> WeatherRefreshResponse:
    ref_day = today or datetime.now(timezone.utc).date()
    schedule = effective_refresh_schedule()
    city_ids = (
        request.city_ids
        if request.city_ids is not None
        else (schedule.city_ids or list(DEFAULT_REFRESH_FALLBACK_CITIES))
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
                    force_refresh=request.force_overwrite,
                )
            else:
                item = await prefetch_month(
                    city_id=city_id,
                    source=source,
                    year=year,
                    month=month,
                    extra_variables=extra,
                    force_refresh=request.force_overwrite,
                )
            items.append(item)

    return WeatherRefreshResponse(
        mode=request.mode,
        refreshed_at=datetime.now(timezone.utc),
        items=items,
        summary=summarize(items),
    )


async def execute_scheduled_refresh(
    *,
    now: datetime | None = None,
    config_path: Path | None = None,
    state_path: Path | None = None,
    prefetch_month_fn=None,
    refresh_recent_window_fn=None,
) -> dict:
    """Dynamic Beat driver (Stage 27, ADR 0027): honors runtime ``interval_seconds`` and refreshes
    ``recent_7d`` with ``force_refresh=True`` on zero-latency forecast sources."""
    ref_now = now or datetime.now(timezone.utc)
    if ref_now.tzinfo is None:
        ref_now = ref_now.replace(tzinfo=timezone.utc)

    schedule = effective_refresh_schedule(config_path)
    if not schedule.enabled:
        return {"enabled": False}

    last_run = load_last_scheduled_refresh_at(state_path, config_path=config_path)
    if not is_scheduled_refresh_due(ref_now, schedule.interval_seconds, last_run):
        return {
            "enabled": True,
            "due": False,
            "interval_seconds": schedule.interval_seconds,
            "last_scheduled_refresh_at": last_run.isoformat() if last_run else None,
            "items": [],
        }

    month_runner = prefetch_month_fn or prefetch_month
    recent_runner = refresh_recent_window_fn or refresh_recent_window
    extra_variables = required_weather_variables(preset_assumptions("open_ground_physical"))
    today = ref_now.astimezone(timezone.utc).date()
    results: list[dict] = []

    for source in schedule.sources:
        if source not in WEATHER_SOURCE_IDS:
            continue
        descriptor = get_provider(source).descriptor
        year, month = latest_complete_month(today, descriptor.latency_days)
        for city_id in schedule.city_ids:
            try:
                get_city(city_id)
            except ValueError:
                continue
            if descriptor.latency_days == 0:
                # Zero-latency NWP forecast/recent-analysis source: refresh rolling recent_7d live!
                item = await recent_runner(
                    city_id=city_id,
                    source=source,
                    today=today,
                    extra_variables=extra_variables,
                    force_refresh=True,
                )
            else:
                item = await month_runner(
                    city_id=city_id,
                    source=source,
                    year=year,
                    month=month,
                    extra_variables=extra_variables,
                )
            results.append(item.model_dump(mode="json"))

    save_last_scheduled_refresh_at(ref_now, state_path=state_path, config_path=config_path)
    return {
        "enabled": True,
        "due": True,
        "interval_seconds": schedule.interval_seconds,
        "last_scheduled_refresh_at": ref_now.isoformat(),
        "items": results,
    }
