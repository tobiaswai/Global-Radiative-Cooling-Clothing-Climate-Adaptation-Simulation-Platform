from datetime import datetime
from typing import Literal, Any  
from app.schemas.environment import EnvironmentAssumptions

from pydantic import (
    BaseModel,
    Field,
    model_serializer,
    model_validator,
)

from app.schemas.optimization import (
    DEFAULT_COMFORT_BAND_LOWER_SET_C,
    DEFAULT_COMFORT_BAND_UPPER_SET_C,
)
from app.schemas.simulation import (
    MaterialInput,
    PersonInput,
    validate_schedule_duration,
)


GlobalBatchStatus = Literal[
    "queued",
    "running",
    "cancelling",
    "cancelled",
    "completed",
    "partial_completed",
    "failed",
]

GlobalCityStatus = Literal[
    "queued",
    "running",
    "cancelled",
    "completed",
    "failed",
]

ExposureMatchMode = Literal[
    "all",
    "any",
]

AnalysisResolution = Literal[
    "representative",
    "daily",
]

ExecutionProfile = Literal[
    "auto",
    "standard",
    "large",
]

LeaseState = Literal["none", "live", "expired"]

class GlobalBatchCreate(BaseModel):
    name: str = Field(
        default="Global multi-day climate adaptation analysis",
        min_length=1,
        max_length=200,
    )

    city_ids: list[str] = Field(
        min_length=1,
        max_length=100,
    )

    year: int = Field(
        default=2023,
        ge=1940,
        le=2100,
    )

    start_month: int = Field(
        default=1,
        ge=1,
        le=12,
    )

    end_month: int = Field(
        default=12,
        ge=1,
        le=12,
    )

    analysis_resolution: AnalysisResolution = "representative"

    # Number of representative sample days per month.
    sample_days_per_month: int = Field(
        default=3,
        ge=1,
        le=7,
    )

    # Sampling interval used in daily analysis mode.
    # 1 means every day, 2 means every two days, and so on.
    daily_stride_days: int = Field(
        default=1,
        ge=1,
        le=7,
    )

    execution_profile: ExecutionProfile = "auto"

    resume_from_checkpoint: bool = True

    enable_heatwave_analysis: bool = True

    heatwave_temperature_threshold_c: float = Field(
        default=35.0,
        ge=-20.0,
        le=70.0,
    )

    heatwave_minimum_consecutive_days: int = Field(
        default=3,
        ge=2,
        le=30,
    )

    # Retained for backward compatibility with Stage 4.1 requests.
    representative_day: int | None = Field(
        default=None,
        ge=1,
        le=28,
    )

    local_start_hour: int = Field(
        default=12,
        ge=0,
        le=23,
    )

    duration_minutes: int = Field(
        default=120,
        ge=30,
        le=1440,
    )

    output_interval_minutes: int = Field(
        default=10,
        ge=1,
        le=60,
    )

    minimum_skin_improvement_c: float = Field(
        default=0.2,
        ge=-5.0,
        le=10.0,
    )

    minimum_air_temperature_c: float | None = Field(
        default=30.0,
        ge=-50.0,
        le=70.0,
    )

    minimum_solar_radiation_w_m2: float | None = Field(
        default=300.0,
        ge=0.0,
        le=1500.0,
    )

    exposure_match_mode: ExposureMatchMode = "all"

    # Stage 14 (ADR 0013): thresholds of the heat-stress outcome metrics.
    skin_threshold_c: float = Field(default=35.0, ge=30.0, le=42.0)
    core_threshold_c: float = Field(default=38.0, ge=36.5, le=41.0)

    # Stage 32 (ADR 0032): two-sided SET* comfort band [lower, upper] in °C.
    # Omitted when equal to defaults so stored request_sha256 stays byte-identical.
    comfort_band_lower_set_c: float = Field(
        default=DEFAULT_COMFORT_BAND_LOWER_SET_C,
        ge=-10.0,
        le=45.0,
    )
    comfort_band_upper_set_c: float = Field(
        default=DEFAULT_COMFORT_BAND_UPPER_SET_C,
        ge=-10.0,
        le=45.0,
    )
    # Stage 33 (ADR 0033): optional multi-year series grouping identifier; omitted when None.
    series_id: str | None = Field(
        default=None,
        min_length=1,
        max_length=64,
    )
    # Stage 36 (ADR 0036): optional multi-window diurnal grouping identifier; omitted when None.
    diurnal_group_id: str | None = Field(
        default=None,
        min_length=1,
        max_length=64,
    )
    
    person: PersonInput
    control_material: MaterialInput
    rc_material: MaterialInput
    environment_assumptions: EnvironmentAssumptions = Field(
        default_factory=EnvironmentAssumptions
    )

    @model_serializer(mode="wrap")
    def _omit_default_optional_batch_fields(self, handler):
        data = handler(self)
        if isinstance(data, dict):
            if data.get("comfort_band_lower_set_c") == DEFAULT_COMFORT_BAND_LOWER_SET_C:
                data.pop("comfort_band_lower_set_c", None)
            if data.get("comfort_band_upper_set_c") == DEFAULT_COMFORT_BAND_UPPER_SET_C:
                data.pop("comfort_band_upper_set_c", None)
            if data.get("series_id") is None:
                data.pop("series_id", None)
            if data.get("diurnal_group_id") is None:
                data.pop("diurnal_group_id", None)
        return data

    @model_validator(mode="after")
    def validate_request(self) -> "GlobalBatchCreate":
        if self.comfort_band_lower_set_c >= self.comfort_band_upper_set_c:
            raise ValueError(
                "comfort_band_lower_set_c must be smaller than comfort_band_upper_set_c"
            )
        validate_schedule_duration(self.person, self.duration_minutes)

        normalized_ids = [
            city_id.strip().lower()
            for city_id in self.city_ids
        ]

        if any(not city_id for city_id in normalized_ids):
            raise ValueError(
                "city_ids cannot contain empty city identifiers"
            )

        if len(normalized_ids) != len(set(normalized_ids)):
            raise ValueError(
                "city_ids cannot contain duplicate cities"
            )

        # Stage 28 (ADR 0028): start_month > end_month is valid and denotes a contiguous
        # cross-year seasonal window spanning [year-start_month .. (year+1)-end_month]
        # (e.g., Southern Hemisphere DJF summer: start_month=12, end_month=2).
        if self.start_month > self.end_month and self.year >= 2100:
            raise ValueError("cross-year seasonal span requires year < 2100")

        if (
            "representative_day" in self.model_fields_set
            and "sample_days_per_month" not in self.model_fields_set
        ):
            self.sample_days_per_month = 1

        self.city_ids = normalized_ids
        return self


class DailyAdaptationResult(BaseModel):
    sample_date_local: datetime
    weight_days: int = Field(ge=1)

    mean_air_temperature_c: float
    maximum_air_temperature_c: float = Field(
        description="Maximum over the exposure window only"
    )

    # Stage 6. Maximum over the local calendar day; basis for heatwave
    # detection. None on checkpoints written before Stage 6.
    daily_maximum_air_temperature_c: float | None = None

    mean_solar_radiation_w_m2: float
    maximum_solar_radiation_w_m2: float

    exposure_eligible: bool
    beneficial: bool

    average_skin_improvement_c: float
    final_skin_improvement_c: float
    average_core_improvement_c: float
    maximum_skin_improvement_c: float
    # Stage 29 (ADR 0029): Time-weighted SET* reduction (control - RC, °C); None on older checkpoints.
    average_set_improvement_c: float | None = None

    weather_from_cache: bool
    
    # Stage 14 (ADR 0013). None on checkpoints written before Stage 14.
    control_skin_excess_degree_hours: float | None = None
    rc_skin_excess_degree_hours: float | None = None
    control_core_excess_degree_hours: float | None = None
    rc_core_excess_degree_hours: float | None = None
    control_peak_core_temperature_c: float | None = None
    rc_peak_core_temperature_c: float | None = None

# Stage 12. Exposure-window means of the longwave boundary temperatures.
    mean_sky_temperature_c: float | None = None
    mean_surround_temperature_c: float | None = None

    # Stage 32 (ADR 0032): two-sided SET* discomfort/cold degree-hours, heat-load reduction, and sweat loss.
    control_set_discomfort_degree_hours: float | None = None
    rc_set_discomfort_degree_hours: float | None = None
    control_set_cold_degree_hours: float | None = None
    rc_set_cold_degree_hours: float | None = None
    average_heat_load_reduction_w_m2: float | None = None
    control_sweat_loss_g: float | None = None
    rc_sweat_loss_g: float | None = None
    # Stage 36 (ADR 0036): per-sample erythemal UV exposure diagnostics.
    ambient_uv_dose_sed: float | None = None
    rc_skin_uv_dose_sed: float | None = None
    peak_uv_index: float | None = None

class SkippedSample(BaseModel):
    """A planned sample day that could not be simulated for data reasons."""

    sample_date_local: datetime
    weight_days: int = Field(ge=1)
    reason_code: str
    message: str
    
class MonthlyAdaptationResult(BaseModel):
    month: int = Field(ge=1, le=12)

    sampled_day_count: int = 1
    eligible_sample_count: int = 0

    total_weighted_days: int = 0
    evaluated_weighted_days: int = 0
    beneficial_weighted_days: int = 0

    exposure_coverage_percent: float = 0.0
    climate_adaptation_rate_percent: float | None = None

    average_skin_improvement_c: float | None = None
    average_core_improvement_c: float | None = None
    maximum_skin_improvement_c: float | None = None
    # Stage 29 (ADR 0029): Exposure-eligible day-weighted mean SET* reduction (°C).
    average_set_improvement_c: float | None = None

    samples: list[DailyAdaptationResult] = Field(default_factory=list)

    # Stage 1: samples skipped because of weather data problems.
    # Defaults keep previously stored checkpoints loadable.
    skipped_samples: list[SkippedSample] = Field(default_factory=list)
    skipped_weighted_days: int = 0

    # Stage 4.1 backward compatibility.
    representative_date_local: datetime | None = None
    weight_days: int | None = None
    final_skin_improvement_c: float | None = None
    beneficial: bool | None = None

    # Stage 14: weight-day sums over all samples of the month.
    control_skin_excess_degree_hours: float | None = None
    rc_skin_excess_degree_hours: float | None = None
    control_core_excess_degree_hours: float | None = None
    rc_core_excess_degree_hours: float | None = None
    control_core_exceedance_days: int | None = None
    rc_core_exceedance_days: int | None = None
    # Stage 32 (ADR 0032): monthly two-sided comfort and overcooling sums over all samples of the month.
    control_set_discomfort_degree_hours: float | None = None
    rc_set_discomfort_degree_hours: float | None = None
    net_comfort_benefit_degree_hours: float | None = None
    control_set_cold_degree_hours: float | None = None
    rc_set_cold_degree_hours: float | None = None
    overcooling_degree_hours: float | None = None
    overcooling_weighted_days: int | None = None


class HeatwaveEvent(BaseModel):
    start_date_local: datetime
    end_date_local: datetime

    duration_days: int = Field(ge=1)

    mean_maximum_air_temperature_c: float
    peak_air_temperature_c: float

    mean_skin_improvement_c: float
    p90_skin_improvement_c: float

    beneficial_day_count: int = Field(ge=0)

class HeatStressSummary(BaseModel):
    """Annual heat-stress outcome under the configured daily exposure (ADR 0013)."""

    skin_threshold_c: float
    core_threshold_c: float
    total_weighted_days: int
    control_skin_excess_degree_hours: float
    rc_skin_excess_degree_hours: float
    skin_excess_degree_hours_avoided: float
    skin_excess_reduction_percent: float | None
    control_core_excess_degree_hours: float
    rc_core_excess_degree_hours: float
    core_excess_degree_hours_avoided: float
    control_core_exceedance_days: int
    rc_core_exceedance_days: int


class TwoSidedComfortSummary(BaseModel):
    """All-season two-sided SET* comfort, overcooling penalty, and heat-load/sweat rollup (ADR 0032)."""

    comfort_band_lower_set_c: float
    comfort_band_upper_set_c: float
    total_weighted_days: int
    control_discomfort_degree_hours: float
    rc_discomfort_degree_hours: float
    net_comfort_benefit_degree_hours: float
    control_cold_degree_hours: float
    rc_cold_degree_hours: float
    overcooling_degree_hours: float
    overcooling_weighted_days: int
    annual_mean_heat_load_reduction_w_m2: float | None = None
    control_mean_sweat_loss_g: float | None = None
    rc_mean_sweat_loss_g: float | None = None

class GlobalCityResultResponse(BaseModel):
    id: str
    batch_id: str
    celery_task_id: str | None

    city_id: str
    city_name: str
    country: str
    latitude: float
    longitude: float

    status: GlobalCityStatus
    stage: str
    progress: int

    climate_adaptation_rate_percent: float | None
    exposure_coverage_percent: float | None

    annual_average_skin_improvement_c: float | None
    annual_average_core_improvement_c: float | None
    annual_average_set_improvement_c: float | None = None
    maximum_skin_improvement_c: float | None
    effective_cooling_hours: float | None

    sampled_day_count: int | None
    eligible_sample_count: int | None

    evaluated_weighted_days: int | None
    beneficial_weighted_days: int | None

    completed_month_count: int = 0
    last_checkpoint_month: int | None = None
    resumed_from_checkpoint: bool = False
    last_heartbeat_at: datetime | None = None

    skin_improvement_p50_c: float | None = None
    skin_improvement_p90_c: float | None = None
    skin_improvement_p95_c: float | None = None

    core_improvement_p50_c: float | None = None
    core_improvement_p90_c: float | None = None
    core_improvement_p95_c: float | None = None

    set_improvement_p50_c: float | None = None
    set_improvement_p90_c: float | None = None
    set_improvement_p95_c: float | None = None

    heatwave_event_count: int | None = None
    longest_heatwave_days: int | None = None
    heatwave_events: list[HeatwaveEvent] | None = None

    data_quality: dict | None = None
    metric_definitions: dict | None = None
    
    retry_count: int
    monthly_results: list[MonthlyAdaptationResult] | None

    error_message: str | None
    started_at: datetime | None
    completed_at: datetime | None

    # Stage 8. Lease visibility; derived server-side so clients never compare clocks.
    lease_owner: str | None = None
    lease_expires_at: datetime | None = None
    lease_state: LeaseState = "none"
    # Months with a durable checkpoint row (source of truth for resume).
    checkpoint_months: list[int] = Field(default_factory=list)

    # Stage 9. Why heatwave analysis is or is not available for THIS result
    # (configuration or data), so the UI never guesses from the request alone.
    heatwave_analysis_available: bool | None = None
    heatwave_unavailable_reason: str | None = None
    heatwave_temperature_basis: str | None = None

    heat_stress: HeatStressSummary | None = None
    # Stage 32 (ADR 0032): two-sided comfort & overcooling summary (None on pre-Stage-32 rows).
    two_sided_comfort: TwoSidedComfortSummary | None = None
    net_comfort_benefit_degree_hours: float | None = None
    overcooling_degree_hours: float | None = None
    overcooling_weighted_days: int | None = None
    annual_mean_heat_load_reduction_w_m2: float | None = None
    # Stage 36 (ADR 0036): city-level UV exposure rollup (None on pre-Stage-36 rows).
    uv_exposure: dict | None = None
    mean_uv_dose_sed: float | None = None

class GlobalBatchResponse(BaseModel):
    id: str
    celery_group_id: str | None

    status: GlobalBatchStatus
    stage: str
    progress: int

    total_city_count: int
    completed_city_count: int
    failed_city_count: int
    cancelled_city_count: int

    summary: dict | None
    error_message: str | None

    created_at: datetime
    updated_at: datetime
    started_at: datetime | None
    completed_at: datetime | None
    # Stage 4. Set when the request referenced material library versions.
    control_material_version_id: str | None = None
    rc_material_version_id: str | None = None

    # Stage 8. Batch-level Stage 7 state.
    attempt: int = 0
    lease_owner: str | None = None
    lease_expires_at: datetime | None = None
    last_heartbeat_at: datetime | None = None
    cancel_requested_at: datetime | None = None
    # Stage 33 (ADR 0033): populated when batch belongs to a multi-year climatology series.
    series_id: str | None = None
    # Stage 36 (ADR 0036): populated when batch belongs to a multi-window diurnal profile group.
    diurnal_group_id: str | None = None
class GlobalBatchDetail(GlobalBatchResponse):
    request: GlobalBatchCreate
    city_results: list[GlobalCityResultResponse]


class GlobalBatchListResponse(BaseModel):
    items: list[GlobalBatchResponse]
    total: int
    limit: int
    offset: int


class GlobalBatchEstimateResponse(BaseModel):
    city_count: int
    month_count: int
    samples_per_city: int
    total_samples: int
    thermal_simulation_count: int
    estimated_weather_requests: int

    analysis_resolution: AnalysisResolution

    resolved_execution_profile: ExecutionProfile
    resolved_queue: str

    checkpoint_count_per_city: int
    heatwave_analysis_available: bool
    
class GlobalCityProgress(BaseModel):
    """Lightweight per-city row streamed over SSE; never carries monthly payloads."""

    id: str
    city_id: str
    status: GlobalCityStatus
    stage: str
    progress: int
    retry_count: int
    completed_month_count: int
    last_checkpoint_month: int | None
    last_heartbeat_at: datetime | None
    lease_owner: str | None
    lease_expires_at: datetime | None
    lease_state: LeaseState
    checkpoint_months: list[int]
    error_message: str | None


class GlobalBatchProgressEvent(BaseModel):
    batch: GlobalBatchResponse
    cities: list[GlobalCityProgress]


class CityCheckpointResponse(BaseModel):
    id: str
    month: int
    attempt: int
    created_at: datetime
    payload_sha256: str
    sampled_day_count: int
    skipped_sample_count: int
    # Stage 9
    model_version: str | None = None
    parameter_fingerprint: str | None = None
    provenance_matches_batch: bool = False
    mismatch_reason: str | None = None

class CityCheckpointListResponse(BaseModel):
    batch_id: str
    city_result_id: str
    city_id: str
    start_month: int
    end_month: int
    items: list[CityCheckpointResponse]
    # First month a resumed worker would compute; == end_month + 1 when complete.
    resume_from_month: int

class BatchComparisonMember(BaseModel):
    id: str
    name: str
    status: str
    created_at: datetime
    completed_city_count: int
    environment_label: str
    model_version: str | None
    rc_material_name: str
    met: float
    walking_speed_m_s: float


class ComparisonRow(BaseModel):
    city_id: str
    city_name: str
    country: str
    metric: str
    values: list[float | None]   # aligned with members
    deltas: list[float | None]   # value - baseline value


class ComparisonSummary(BaseModel):
    metric: str
    batch_id: str
    city_count: int
    mean: float | None
    mean_delta: float | None


class RankAgreement(BaseModel):
    metric: str
    batch_id: str
    city_count: int
    spearman: float | None


class RequestDifference(BaseModel):
    field: str
    values: list[Any]


class BatchComparisonResponse(BaseModel):
    baseline_batch_id: str
    members: list[BatchComparisonMember]
    metrics: list[str]
    common_city_ids: list[str]
    missing_city_ids: dict[str, list[str]]
    rows: list[ComparisonRow]
    summary: list[ComparisonSummary]
    rank_agreement: list[RankAgreement]
    request_differences: list[RequestDifference]
    warnings: list[str]