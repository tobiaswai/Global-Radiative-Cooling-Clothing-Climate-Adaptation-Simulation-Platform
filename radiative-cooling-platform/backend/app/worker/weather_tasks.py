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
    execute_scheduled_refresh,
    prefetch_month,
    prefetch_plan,
    preset_extra_variables,
    refresh_recent_window,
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
    """Beat task (Stage 22 & 27): dynamically honors runtime interval_seconds and refreshes
    rolling recent_7d on zero-latency forecast sources plus latest complete months on archives."""
    return asyncio.run(
        execute_scheduled_refresh(
            prefetch_month_fn=prefetch_month,
            refresh_recent_window_fn=refresh_recent_window,
        )
    )
