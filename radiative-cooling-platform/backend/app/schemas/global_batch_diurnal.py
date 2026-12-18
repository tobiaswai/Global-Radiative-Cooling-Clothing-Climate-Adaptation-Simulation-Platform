"""Multi-window diurnal global climate adaptation schemas (Stage 36, ADR 0036)."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, model_validator

from app.schemas.global_batch import GlobalBatchCreate, GlobalBatchStatus
from app.schemas.global_batch_series import SERIES_METRIC_KEYS

MIN_DIURNAL_WINDOWS = 2
MAX_DIURNAL_WINDOWS = 6

DIURNAL_METRIC_KEYS: tuple[str, ...] = (
    *SERIES_METRIC_KEYS,
    "annual_mean_heat_load_reduction_w_m2",
)

LOWER_IS_BETTER_DIURNAL_METRICS: frozenset[str] = frozenset(
    {
        "overcooling_degree_hours",
    }
)


class GlobalBatchDiurnalCreate(BaseModel):
    name: str = Field(
        default="Multi-window diurnal climate adaptation profile",
        min_length=1,
        max_length=200,
    )
    base: GlobalBatchCreate
    start_hours: list[int] = Field(
        min_length=MIN_DIURNAL_WINDOWS,
        max_length=MAX_DIURNAL_WINDOWS,
    )

    @model_validator(mode="after")
    def validate_diurnal(self) -> "GlobalBatchDiurnalCreate":
        cleaned = [int(h) for h in self.start_hours]
        if len(set(cleaned)) != len(cleaned):
            raise ValueError("start_hours cannot contain duplicate local start hours")
        for h in cleaned:
            if h < 0 or h > 23:
                raise ValueError(f"local start hour {h} must be between 0 and 23")
        cleaned.sort()
        self.start_hours = cleaned
        return self


class DiurnalMetricProfile(BaseModel):
    metric: str
    n_windows: int
    window_mean: float | None = None
    minimum: float | None = None
    maximum: float | None = None
    spread: float | None = None
    best_hour: int | None = None
    worst_hour: int | None = None
    values_by_hour: dict[str, float | None] = Field(default_factory=dict)


class DiurnalCityProfile(BaseModel):
    city_id: str
    city_name: str
    country: str
    latitude: float
    longitude: float
    completed_hours: list[int]
    missing_hours: list[int]
    metrics: dict[str, DiurnalMetricProfile]


class GlobalBatchDiurnalMember(BaseModel):
    batch_id: str
    local_start_hour: int
    duration_minutes: int
    name: str
    status: GlobalBatchStatus
    progress: int
    completed_city_count: int
    total_city_count: int
    created_at: datetime
    completed_at: datetime | None = None


class GlobalBatchDiurnalSummaryItem(BaseModel):
    diurnal_group_id: str
    name: str
    year: int
    duration_minutes: int
    start_hours: list[int]
    batch_count: int
    completed_batch_count: int
    status: GlobalBatchStatus
    created_at: datetime


class GlobalBatchDiurnalListResponse(BaseModel):
    items: list[GlobalBatchDiurnalSummaryItem]
    total: int


class GlobalBatchDiurnalDetail(BaseModel):
    diurnal_group_id: str
    name: str
    year: int
    duration_minutes: int
    start_hours: list[int]
    status: GlobalBatchStatus
    progress: int
    completed_hours: list[int]
    missing_hours: list[int]
    batches: list[GlobalBatchDiurnalMember]
    cities: list[DiurnalCityProfile]
    warnings: list[str] = Field(default_factory=list)
