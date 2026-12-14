"""Weather prefetch and scheduled refresh tasks (Stage 22 & 26, ADR 0022/0026)."""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime, timezone

from app.core.cities import get_city
from app.schemas.environment import WEATHER_SOURCE_IDS, preset_assumptions
from app.schemas.weather_pipeline import WeatherPrefetchCreate, WeatherPrefetchItem
from app.services.environment_model import required_weather_variables
from app.services.weather_prefetch import (
    effective_refresh_schedule,
    latest_complete_month,
    prefetch_month,
    prefetch_plan,
    preset_extra_variables,
    summarize,
)
from app.services.weather_sources import get_provider
from app.worker.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, name="weather.prefetch")
def prefetch_weather(self, request_json: dict) -> dict:
    """Warm the weather cache month by month. Idempotent: cached months are not downloaded."""
    request = WeatherPrefetchCreate.model_validate(request_json)
    plan = prefetch_plan(request)
    extra_variables = preset_extra_variables(request)
    items = []
    for index, (city_id, year, month) in enumerate(plan, start=1):
        item = asyncio.run(prefetch_month(
            city_id=city_id, source=request.source, year=year, month=month,
            extra_variables=extra_variables, local_start_hour=request.local_start_hour,
            duration_minutes=request.duration_minutes,
        ))
        items.append(item.model_dump(mode="json"))
        if self.request.id:
            self.update_state(state="PROGRESS", meta={"done": index, "total": len(plan), "items": items})
    return {"done": len(plan), "total": len(plan), "items": items,
            "summary": summarize([WeatherPrefetchItem.model_validate(i) for i in items])}


@celery_app.task(name="weather.refresh_recent")
def refresh_recent_weather() -> dict:
    """Beat task: fetch the latest complete month for the configured sites and sources."""
    schedule = effective_refresh_schedule()
    if not schedule.enabled:
        return {"enabled": False}
    extra_variables = required_weather_variables(preset_assumptions("open_ground_physical"))
    today = datetime.now(timezone.utc).date()
    results = []
    for source in schedule.sources:
        if source not in WEATHER_SOURCE_IDS:
            logger.warning("WEATHER_REFRESH_SOURCES contains unknown source %r; skipped", source)
            continue
        year, month = latest_complete_month(today, get_provider(source).descriptor.latency_days)
        for city_id in schedule.city_ids:
            try:
                get_city(city_id)
            except ValueError as error:
                logger.warning("weather refresh skipped %s: %s", city_id, error)
                continue
            item = asyncio.run(prefetch_month(
                city_id=city_id, source=source, year=year, month=month,
                extra_variables=extra_variables,
            ))
            results.append(item.model_dump(mode="json"))
    return {"enabled": True, "items": results}
