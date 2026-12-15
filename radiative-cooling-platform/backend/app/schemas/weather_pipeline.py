"""Weather data pipeline schemas: sources, catalog, prefetch, schedule (Stage 22, 24, 26)."""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, model_validator

from app.schemas.environment import DEFAULT_WEATHER_SOURCE, EnvironmentPresetName, WeatherSourceId

MONTH_PATTERN = r"^\d{4}-(0[1-9]|1[0-2])$"
MAX_PREFETCH_CITIES = 30
MAX_PREFETCH_MONTHS = 24


class WeatherSourceInfo(BaseModel):
    id: str
    label: str
    short_label: str
    provider: str
    dataset: str
    model: str
    attribution: str
    first_date: str | None = None
    latency_days: int
    native_resolution: str
    time_convention: str
    provides_longwave: bool
    notes: list[str] = Field(default_factory=list)
    default: bool = False


class WeatherCatalogEntry(BaseModel):
    cache_file: str
    source: str = DEFAULT_WEATHER_SOURCE
    city_id: str
    start_date: str | None = None
    end_date: str | None = None
    variables: list[str] = Field(default_factory=list)
    payload_sha256: str | None = None
    point_count: int = 0
    gap_count: int = 0
    missing_steps: int = 0
    first_timestamp: str | None = None
    last_timestamp: str | None = None
    byte_size: int = 0
    recorded_at: str | None = None


class WeatherCatalogResponse(BaseModel):
    entries: list[WeatherCatalogEntry]
    total_bytes: int
    unindexed_payloads: int = Field(
        description="Cached payloads without a sidecar (written before Stage 22); "
                    "run scripts/backfill_weather_catalog.py or re-request them",
    )


def parse_month(text: str) -> tuple[int, int]:
    year, month = text.split("-")
    return int(year), int(month)


def month_range(start: str, end: str) -> list[tuple[int, int]]:
    year, month = parse_month(start)
    last = parse_month(end)
    months = []
    while (year, month) <= last:
        months.append((year, month))
        year, month = (year + 1, 1) if month == 12 else (year, month + 1)
    return months


class WeatherPrefetchCreate(BaseModel):
    city_ids: list[str] = Field(min_length=1, max_length=MAX_PREFETCH_CITIES)
    source: WeatherSourceId = DEFAULT_WEATHER_SOURCE
    start_month: str = Field(pattern=MONTH_PATTERN)
    end_month: str = Field(pattern=MONTH_PATTERN)
    environment_preset: EnvironmentPresetName = Field(
        default="open_ground_physical",
        description="Decides the optional variables (cloud cover, soil temperature) and thus the cache key",
    )
    # The monthly cache key of batches/optimizations ends on the day the last exposure
    # window ends; use the same values as the jobs that should hit the cache.
    local_start_hour: int = Field(default=12, ge=0, le=23)
    duration_minutes: int = Field(default=120, ge=1, le=1440)

    @model_validator(mode="after")
    def _check(self) -> "WeatherPrefetchCreate":
        self.city_ids = [c.strip().lower() for c in self.city_ids]
        if len(set(self.city_ids)) != len(self.city_ids):
            raise ValueError("city_ids cannot contain duplicates")
        if parse_month(self.end_month) < parse_month(self.start_month):
            raise ValueError("end_month must not be before start_month")
        if len(self.months) > MAX_PREFETCH_MONTHS:
            raise ValueError(f"a prefetch covers at most {MAX_PREFETCH_MONTHS} months")
        return self

    @property
    def months(self) -> list[tuple[int, int]]:
        return month_range(self.start_month, self.end_month)


PrefetchItemStatus = Literal["downloaded", "cached", "failed"]


class WeatherPrefetchItem(BaseModel):
    city_id: str
    source: str
    year: int
    month: int
    status: PrefetchItemStatus
    point_count: int = 0
    gap_count: int = 0
    payload_sha256: str | None = None
    error: str | None = None


class WeatherPrefetchSubmitted(BaseModel):
    task_id: str
    total_items: int


class WeatherPrefetchStatus(BaseModel):
    task_id: str
    state: str
    done: int = 0
    total: int = 0
    items: list[WeatherPrefetchItem] = Field(default_factory=list)
    summary: dict[str, Any] = Field(default_factory=dict)
    error: str | None = None


MAX_ON_DEMAND_REFRESH_ITEMS = 12
MAX_SCHEDULED_REFRESH_CITIES = 30
MAX_WEATHER_HISTORY_MINUTES = 527040  # 366 days * 1440 min/day (full leap-year hourly series, Stage 27)
WEATHER_BEAT_POLL_SECONDS = 300
WeatherRefreshMode = Literal["latest_complete_month", "recent_7d"]


class WeatherRefreshConfigResponse(BaseModel):
    """Scheduled & on-demand weather update configuration (Stage 24, 26, 27, ADR 0024/0026/0027)."""

    scheduled_enabled: bool
    interval_seconds: int
    configured_city_ids: list[str]
    configured_sources: list[str]
    default_on_demand_city_ids: list[str]
    latest_complete_month_by_source: dict[str, str]
    recent_window_days: int = 7
    override_active: bool = False
    last_scheduled_refresh_at: datetime | None = None
    beat_poll_seconds: int = WEATHER_BEAT_POLL_SECONDS


class WeatherRefreshConfigUpdate(BaseModel):
    """Runtime scheduled weather refresh configuration persisted from the Web UI (Stage 26, ADR 0026)."""

    scheduled_enabled: bool
    interval_seconds: int = Field(default=86400, ge=900, le=604800)
    configured_city_ids: list[str] = Field(default_factory=list, max_length=MAX_SCHEDULED_REFRESH_CITIES)
    configured_sources: list[WeatherSourceId] = Field(
        default_factory=lambda: [DEFAULT_WEATHER_SOURCE],
        min_length=1,
        max_length=3,
    )

    @model_validator(mode="after")
    def _validate_schedule(self) -> "WeatherRefreshConfigUpdate":
        cleaned = [c.strip().lower() for c in self.configured_city_ids if c.strip()]
        if len(set(cleaned)) != len(cleaned):
            raise ValueError("configured_city_ids cannot contain duplicates")
        if self.scheduled_enabled and not cleaned:
            raise ValueError("configured_city_ids cannot be empty when scheduled_enabled is true")
        self.configured_city_ids = cleaned
        if len(set(self.configured_sources)) != len(self.configured_sources):
            raise ValueError("configured_sources cannot contain duplicates")
        return self


class WeatherRefreshCreate(BaseModel):
    """On-demand weather update request (Stage 24, ADR 0024)."""

    city_ids: list[str] | None = Field(default=None, max_length=MAX_ON_DEMAND_REFRESH_ITEMS)
    sources: list[WeatherSourceId] = Field(
        default_factory=lambda: [DEFAULT_WEATHER_SOURCE],
        min_length=1,
        max_length=3,
    )
    mode: WeatherRefreshMode = "latest_complete_month"
    environment_preset: EnvironmentPresetName = "open_ground_physical"
    force_overwrite: bool = Field(
        default=True,
        description="When True (Stage 27 default), re-downloads upstream payloads and overwrites existing disk cache files",
    )

    @model_validator(mode="after")
    def _validate_refresh(self) -> "WeatherRefreshCreate":
        if self.city_ids is not None:
            cleaned = [c.strip().lower() for c in self.city_ids if c.strip()]
            if not cleaned:
                raise ValueError("city_ids cannot be empty when supplied")
            if len(set(cleaned)) != len(cleaned):
                raise ValueError("city_ids cannot contain duplicates")
            self.city_ids = cleaned
        if len(set(self.sources)) != len(self.sources):
            raise ValueError("sources cannot contain duplicates")
        return self


class WeatherRefreshResponse(BaseModel):
    mode: WeatherRefreshMode
    refreshed_at: datetime
    items: list[WeatherPrefetchItem]
    summary: dict[str, Any]
