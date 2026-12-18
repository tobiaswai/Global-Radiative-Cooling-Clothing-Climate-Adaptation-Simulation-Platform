"""Surrogate climate atlas (Stage 18, ADR 0018)."""

from __future__ import annotations

import calendar
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_serializer, model_validator

from app.schemas.global_batch import ExposureMatchMode
from app.schemas.surrogate import TargetPrediction, TemporalStatus

AtlasStatus = Literal["queued", "running", "completed", "failed", "cancelled"]
CitySource = Literal["surrogate", "physics_required"]

REQUIRED_TARGET = "mean_skin_cooling_c"
MAX_ATLAS_MATERIALS = 8
MAX_ATLAS_CITIES = 100
MAX_GRID_POINTS = 600
ALLOWED_GRID_RESOLUTIONS: tuple[float, ...] = (2.5, 5.0, 10.0)


class AtlasGridSpec(BaseModel):
    """Regular latitude-longitude land grid specification (Stage 34, ADR 0034)."""

    min_latitude: float = Field(default=-55.0, ge=-65.0, le=75.0)
    max_latitude: float = Field(default=65.0, ge=-65.0, le=75.0)
    min_longitude: float = Field(default=-180.0, ge=-180.0, le=180.0)
    max_longitude: float = Field(default=180.0, ge=-180.0, le=180.0)
    resolution_deg: float = Field(default=10.0)

    @model_validator(mode="after")
    def validate_grid(self) -> "AtlasGridSpec":
        if float(self.resolution_deg) not in ALLOWED_GRID_RESOLUTIONS:
            allowed = ", ".join(f"{r:g}" for r in ALLOWED_GRID_RESOLUTIONS)
            raise ValueError(f"resolution_deg must be one of: {allowed}")
        self.resolution_deg = float(self.resolution_deg)
        if self.min_latitude >= self.max_latitude:
            raise ValueError("min_latitude must be smaller than max_latitude")
        if self.min_longitude >= self.max_longitude:
            raise ValueError("min_longitude must be smaller than max_longitude")
        return self


class AtlasCreate(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    name: str = Field(default="Climate atlas", min_length=1, max_length=200)
    model_id: str
    city_ids: list[str] | None = None  # None -> every configured city
    year: int = Field(default=2023, ge=1940, le=2100)
    start_month: int = Field(default=1, ge=1, le=12)
    end_month: int = Field(default=12, ge=1, le=12)
    sample_days_per_month: int = Field(default=3, ge=1, le=7)  # same limit as global batches
    minimum_skin_improvement_c: float = Field(default=0.2, ge=-5.0, le=10.0)
    minimum_air_temperature_c: float | None = Field(default=30.0, ge=-50.0, le=70.0)
    minimum_solar_radiation_w_m2: float | None = Field(default=300.0, ge=0.0, le=1500.0)
    exposure_match_mode: ExposureMatchMode = "all"
    minimum_in_domain_share: float = Field(default=0.8, gt=0.0, le=1.0)
    include_custom_sites: bool = False
    grid: AtlasGridSpec | None = None

    @model_serializer(mode="wrap")
    def _omit_default_include_custom_sites(self, handler):
        data = handler(self)
        if isinstance(data, dict):
            if data.get("include_custom_sites") is False:
                data.pop("include_custom_sites", None)
            if data.get("grid") is None:
                data.pop("grid", None)
        return data

    @model_validator(mode="after")
    def validate_atlas(self) -> "AtlasCreate":
        # Stage 29 (ADR 0029): start_month > end_month denotes a contiguous cross-year
        # seasonal window [year-start_month .. (year+1)-end_month], matching GlobalBatchCreate.
        if self.start_month > self.end_month and self.year >= 2100:
            raise ValueError("cross-year seasonal span requires year < 2100")
        if self.city_ids is not None:
            ids = [c.strip().lower() for c in self.city_ids]
            max_allowed = MAX_GRID_POINTS if self.grid is not None else MAX_ATLAS_CITIES
            if not ids or len(ids) > max_allowed:
                raise ValueError(f"city_ids must contain 1-{max_allowed} cities")
            if any(not c for c in ids) or len(set(ids)) != len(ids):
                raise ValueError("city_ids must be unique and non-empty")
            self.city_ids = ids
        return self

    @property
    def months(self) -> tuple[int, ...]:
        if self.start_month <= self.end_month:
            return tuple(range(self.start_month, self.end_month + 1))
        return (*range(self.start_month, 13), *range(1, self.end_month + 1))

    @property
    def ordered_year_months(self) -> tuple[tuple[int, int], ...]:
        if self.start_month <= self.end_month:
            return tuple((self.year, m) for m in range(self.start_month, self.end_month + 1))
        return (
            *((self.year, m) for m in range(self.start_month, 13)),
            *((self.year + 1, m) for m in range(1, self.end_month + 1)),
        )

    @property
    def spanned_years(self) -> tuple[int, ...]:
        return (self.year, self.year + 1) if self.start_month > self.end_month else (self.year,)

    def samples_per_city(self) -> int:
        return sum(
            min(self.sample_days_per_month, calendar.monthrange(y, m)[1])
            for y, m in self.ordered_year_months
        )


class AtlasEstimate(BaseModel):
    city_count: int
    sample_count: int
    anchored: bool
    context_simulations: int
    untrained_city_ids: list[str]
    temporal_status: TemporalStatus = "in_training"
    training_years: list[int] = Field(default_factory=list)


class AtlasCityContext(BaseModel):
    city_id: str
    city_name: str
    country: str
    latitude: float
    longitude: float
    in_training: bool
    sample_count: int
    skipped_sample_count: int
    weighted_days: int
    in_domain_weighted_days: int
    eligible_weighted_days: int  # in-domain and exposure-eligible
    in_domain_share: float


class AtlasContextSummary(BaseModel):
    target_mode: str
    sample_count: int
    in_domain_sample_count: int
    skipped_sample_count: int
    context_simulations: int
    cities: list[AtlasCityContext]
    untrained_city_ids: list[str]
    skipped_samples: list[dict] = Field(default_factory=list)
    weather_payload_sha256: dict[str, str | None] = Field(default_factory=dict)
    elapsed_seconds: float


class AtlasVerificationRecord(BaseModel):
    batch_id: str
    label: str
    parameters: dict[str, float]
    created_at: datetime


class AtlasResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    id: str
    name: str
    model_id: str | None
    status: AtlasStatus
    stage: str
    progress: int
    model_version: str
    error_message: str | None
    created_at: datetime
    updated_at: datetime
    started_at: datetime | None
    completed_at: datetime | None
    cancel_requested_at: datetime | None


class AtlasDetail(AtlasResponse):
    request: AtlasCreate
    summary: AtlasContextSummary | None
    verifications: list[AtlasVerificationRecord]


class AtlasListResponse(BaseModel):
    items: list[AtlasResponse]
    total: int
    limit: int
    offset: int


class AtlasMaterial(BaseModel):
    label: str = Field(min_length=1, max_length=100)
    parameters: dict[str, float] = Field(default_factory=dict)  # missing variables = base garment


class AtlasQueryRequest(BaseModel):
    materials: list[AtlasMaterial] = Field(min_length=1, max_length=MAX_ATLAS_MATERIALS)


class AtlasCityPrediction(BaseModel):
    city_id: str
    city_name: str
    country: str
    latitude: float
    longitude: float
    source: CitySource
    in_domain_share: float
    weighted_days: int
    eligible_weighted_days: int
    annual_mean_skin_cooling_c: TargetPrediction | None = None
    annual_mean_core_cooling_c: TargetPrediction | None = None
    annual_mean_set_cooling_c: TargetPrediction | None = None
    adaptation_rate_percent: float | None = None
    adaptation_rate_lower_percent: float | None = None  # from the lower cooling bound
    adaptation_rate_upper_percent: float | None = None
    skin_excess_degree_hours_avoided: TargetPrediction | None = None
    degree_hours_extrapolated: bool = False
    rank: int | None = None  # rank of this material among the queried ones in this city (1 = coolest)
    # Stage 35 (ADR 0035): Stage-32 heat-load, two-sided comfort/overcooling, and sweat/dehydration layers.
    annual_mean_heat_load_reduction_w_m2: TargetPrediction | None = None
    net_comfort_benefit_degree_hours: TargetPrediction | None = None
    overcooling_degree_hours: TargetPrediction | None = None
    rc_mean_sweat_loss_g: TargetPrediction | None = None
    peak_dehydration_percent: TargetPrediction | None = None


class AtlasMaterialSummary(BaseModel):
    surrogate_city_count: int
    physics_required_city_count: int
    mean_annual_skin_cooling_c: float | None
    mean_annual_set_cooling_c: float | None = None
    mean_annual_heat_load_reduction_w_m2: float | None = None
    best_city_id: str | None
    worst_city_id: str | None


class AtlasMaterialResult(BaseModel):
    label: str
    parameters: dict[str, float]
    valid: bool
    message: str | None = None
    out_of_range_variables: list[str] = Field(default_factory=list)
    cities: list[AtlasCityPrediction] = Field(default_factory=list)
    summary: AtlasMaterialSummary | None = None


class AtlasQueryResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    atlas_id: str
    model_id: str
    target_mode: str
    values_trusted: bool
    accepted_uses: list[str]
    minimum_in_domain_share: float
    materials: list[AtlasMaterialResult]
    prediction_rows: int
    elapsed_ms: float
    warnings: list[str]
    temporal_status: TemporalStatus = "in_training"
    training_years: list[int] = Field(default_factory=list)
    interval_calibrated: bool = False
    grid: AtlasGridSpec | None = None


class AtlasVerificationCreate(BaseModel):
    material: AtlasMaterial
    city_ids: list[str] | None = None  # subset of the atlas cities; None = all


class AtlasComparisonRow(BaseModel):
    city_id: str
    city_name: str
    metric: str
    atlas: float | None
    atlas_lower: float | None
    atlas_upper: float | None
    physics: float | None
    error: float | None
    inside_interval: bool | None
    compared: bool
    reason: str | None = None


class AtlasMetricSummary(BaseModel):
    metric: str
    count: int
    mae: float | None
    bias: float | None
    max_abs_error: float | None
    interval_coverage: float | None
    spearman: float | None
    limit: float | None
    passed: bool | None
    physics_spread: float | None = None
    rank_gated: bool | None = None


class AtlasVerificationComparison(BaseModel):
    atlas_id: str
    batch_id: str
    batch_status: str
    label: str
    parameters: dict[str, float]
    rows: list[AtlasComparisonRow]
    metrics: list[AtlasMetricSummary]
    passed: bool | None
    warnings: list[str]