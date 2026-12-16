"""Multi-year global climate adaptation series schemas (Stage 33, ADR 0033)."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field, model_validator

from app.schemas.global_batch import GlobalBatchCreate, GlobalBatchStatus

MIN_SERIES_YEARS = 2
MAX_SERIES_YEARS = 10

SERIES_METRIC_KEYS: tuple[str, ...] = (
    "annual_average_skin_improvement_c",
    "annual_average_set_improvement_c",
    "climate_adaptation_rate_percent",
    "skin_excess_degree_hours_avoided",
    "net_comfort_benefit_degree_hours",
    "overcooling_degree_hours",
)


class GlobalBatchSeriesCreate(BaseModel):
    name: str = Field(
        default="Multi-year climate adaptation series",
        min_length=1,
        max_length=200,
    )
    base: GlobalBatchCreate
    years: list[int] = Field(min_length=MIN_SERIES_YEARS, max_length=MAX_SERIES_YEARS)

    @model_validator(mode="after")
    def validate_series(self) -> "GlobalBatchSeriesCreate":
        cleaned = [int(y) for y in self.years]
        if len(set(cleaned)) != len(cleaned):
            raise ValueError("years cannot contain duplicate calendar years")
        for y in cleaned:
            if y < 1940 or y > 2100:
                raise ValueError(f"year {y} must be between 1940 and 2100")
        cleaned.sort()
        if self.base.start_month > self.base.end_month and cleaned[-1] >= 2100:
            raise ValueError("cross-year seasonal span requires all years < 2100")
        self.years = cleaned
        return self


class MetricClimatology(BaseModel):
    metric: str
    n_years: int
    mean: float | None = None
    std: float | None = None
    minimum: float | None = None
    maximum: float | None = None
    trend_per_year: float | None = None
    values_by_year: dict[str, float | None] = Field(default_factory=dict)


class SeriesCityClimatology(BaseModel):
    city_id: str
    city_name: str
    country: str
    latitude: float
    longitude: float
    completed_years: list[int]
    missing_years: list[int]
    metrics: dict[str, MetricClimatology]


class GlobalBatchSeriesMember(BaseModel):
    batch_id: str
    year: int
    name: str
    status: GlobalBatchStatus
    progress: int
    completed_city_count: int
    total_city_count: int
    created_at: datetime
    completed_at: datetime | None = None


class GlobalBatchSeriesSummaryItem(BaseModel):
    series_id: str
    name: str
    years: list[int]
    batch_count: int
    completed_batch_count: int
    status: GlobalBatchStatus
    created_at: datetime


class GlobalBatchSeriesListResponse(BaseModel):
    items: list[GlobalBatchSeriesSummaryItem]
    total: int


class GlobalBatchSeriesDetail(BaseModel):
    series_id: str
    name: str
    years: list[int]
    status: GlobalBatchStatus
    progress: int
    completed_years: list[int]
    missing_years: list[int]
    batches: list[GlobalBatchSeriesMember]
    cities: list[SeriesCityClimatology]
    warnings: list[str] = Field(default_factory=list)
