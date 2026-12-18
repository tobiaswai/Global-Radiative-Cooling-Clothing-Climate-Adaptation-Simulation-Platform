"""Surrogate models trained on physics simulations (Stage 13-15, ADR 0011, 0014, 0015)."""

from __future__ import annotations

import calendar
from datetime import date, datetime
from typing import Annotated, Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_serializer, model_validator

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.optimization import (
    DEFAULT_COMFORT_BAND_LOWER_SET_C,
    DEFAULT_COMFORT_BAND_UPPER_SET_C,
    EMISSIVITY_BAND_VARIABLES,
    CityAggregation,
    DecisionVariable,
    MetricConstraint,
    MetricName,
    OptimizationObjective,
    resolve_season_year_months,
)
from app.schemas.simulation import MaterialInput, PersonInput, validate_schedule_duration

DatasetStatus = Literal["running", "finalizing", "completed", "partial_completed", "failed", "cancelled"]
ChunkStatus = Literal["queued", "running", "completed", "failed", "cancelled"]
SurrogateModelStatus = Literal["queued", "training", "completed", "failed"]
ValidationSplit = Literal["grouped_kfold", "leave_one_city", "leave_one_season", "leave_one_year"]
TemporalStatus = Literal["in_training", "validated_extrapolation", "unvalidated_extrapolation"]
PredictionMode = Literal["surrogate", "physics", "both"]
PredictionSource = Literal["surrogate", "physics", "none"]
FeatureSet = Literal["base", "physics_informed", "regime_informed"]
# Stage 15 (ADR 0014)
TargetMode = Literal["absolute", "anchored_residual"]
# Stage 25 (ADR 0025): selectable tabular regressor family.
RegressorType = Literal["gradient_boosting", "mlp_ensemble"]
REGRESSOR_TYPES: tuple[str, ...] = ("gradient_boosting", "mlp_ensemble")
DEFAULT_REGRESSOR_TYPE: RegressorType = "gradient_boosting"
# Stage 27 (ADR 0027): selectable GBDT point-estimator loss (L2 vs L1 MAE-aligned).
PointLoss = Literal["squared_error", "absolute_error"]
POINT_LOSSES: tuple[str, ...] = ("squared_error", "absolute_error")
DEFAULT_POINT_LOSS: PointLoss = "squared_error"
# Stage 30 (ADR 0030): optical-simplex reparameterized Sobol sampling vs hypercube rejection Sobol.
SamplingStrategy = Literal["sobol", "sobol_simplex"]
SAMPLING_STRATEGIES: tuple[str, ...] = ("sobol", "sobol_simplex")
DEFAULT_SAMPLING_STRATEGY: SamplingStrategy = "sobol"

ScreeningStatus = Literal["queued", "running", "completed", "failed", "cancelled"]
RankingRule = Literal["point", "pessimistic"]
CandidateRole = Literal["top", "audit", "base"]
# Stage 16 (ADR 0016)
ModelUse = Literal["prediction", "aggregate", "ranking"]
MODEL_USES: tuple[str, ...] = ("prediction", "ranking", "aggregate")
AcceptanceBasis = Literal["all", "in_domain"]

# Format 2 = Stage 14 (conformal margins), 3 = Stage 15 (target_mode),
# 4 = Stage 16 (context domain), 5 = Stage 20 (anchor state features).
CURRENT_BUNDLE_FORMAT = 5
SUPPORTED_BUNDLE_FORMATS: frozenset[int] = frozenset({2, 3, 4, 5})

DEFAULT_TARGETS: list[MetricName] = [
    "mean_skin_cooling_c",
    "mean_core_cooling_c",
    "skin_excess_degree_hours",
    "peak_core_temperature_c",
]

ATLAS_CORE_TARGETS: list[MetricName] = [
    "mean_skin_cooling_c",
    "mean_core_cooling_c",
    "skin_excess_degree_hours",
]

DEFAULT_MAE_THRESHOLDS: dict[str, float] = {
    "mean_skin_temperature_c": 0.05,
    "peak_skin_temperature_c": 0.08,
    "peak_core_temperature_c": 0.05,
    "skin_exceedance_fraction": 0.05,
    "core_exceedance_fraction": 0.05,
    "skin_excess_degree_hours": 0.10,
    "core_excess_degree_hours": 0.05,
    "mean_skin_cooling_c": 0.05,
    "mean_core_cooling_c": 0.03,
    "mean_set_temperature_c": 0.15,
    "peak_set_temperature_c": 0.25,
    "mean_set_cooling_c": 0.15,
    "set_discomfort_degree_hours": 0.15,
    "set_cold_degree_hours": 0.10,
    "mean_comfort_benefit_degree_hours": 0.15,
    "mean_environmental_heat_load_w_m2": 2.0,
    "mean_heat_load_reduction_w_m2": 2.0,
    "mean_sweat_loss_g": 10.0,
    "peak_dehydration_percent": 0.05,
}

ACCEPTANCE_SPLITS: tuple[str, ...] = ("leave_one_city", "leave_one_season", "leave_one_year")
MAX_DATASET_YEARS = 6
WeatherYear = Annotated[int, Field(ge=1940, le=2100)]
MIN_MATERIAL_COUNT = 16
MAX_MATERIAL_COUNT = 4096
MAX_PREDICTION_MATERIALS = 500
MIN_SCREENING_MATERIALS = 64
MAX_SCREENING_CITIES = 20


def _is_power_of_two(n: int) -> bool:
    return n > 0 and not n & (n - 1)


class SurrogateDatasetCreate(BaseModel):
    name: str = Field(default="Surrogate training set", min_length=1, max_length=200)
    city_ids: list[str] = Field(min_length=1, max_length=100)
    year: int = Field(default=2023, ge=1940, le=2100)
    years: list[WeatherYear] | None = Field(default=None, min_length=1, max_length=MAX_DATASET_YEARS)
    months: list[int] = Field(default_factory=lambda: list(range(1, 13)), min_length=1, max_length=12)
    sample_days_per_month: int = Field(default=3, ge=1, le=10)
    local_start_hour: int = Field(default=12, ge=0, le=23)
    duration_minutes: int = Field(default=120, ge=30, le=480)
    output_interval_minutes: int = Field(default=5, ge=1, le=30)
    skin_threshold_c: float = Field(default=35.0, ge=30.0, le=42.0)
    core_threshold_c: float = Field(default=38.0, ge=36.5, le=41.0)
    # Stage 32 (ADR 0032): optional two-sided SET* comfort band; omitted when equal to defaults.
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
    person: PersonInput
    control_material: MaterialInput
    base_material: MaterialInput
    environment_assumptions: EnvironmentAssumptions = Field(default_factory=EnvironmentAssumptions)
    variables: list[DecisionVariable] = Field(min_length=1, max_length=8)
    material_count: int = 512
    seed: int = Field(default=0, ge=0)
    sampling_strategy: SamplingStrategy = DEFAULT_SAMPLING_STRATEGY

    @model_validator(mode="before")
    @classmethod
    def normalize_years(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data
        raw = data.get("years")
        if not raw:
            return {**data, "years": [int(data.get("year", 2023))]}
        years = [int(y) for y in raw]
        if len(set(years)) != len(years):
            raise ValueError("years must be unique")
        years.sort()
        return {**data, "years": years, "year": years[-1]}

    @model_validator(mode="after")
    def validate_spec(self) -> "SurrogateDatasetCreate":
        ids = [city.strip().lower() for city in self.city_ids]
        if any(not city for city in ids) or len(set(ids)) != len(ids):
            raise ValueError("city_ids must be unique and non-empty")
        self.city_ids = ids

        if any(m < 1 or m > 12 for m in self.months) or len(set(self.months)) != len(self.months):
            raise ValueError("months must be unique values between 1 and 12")
        self.months = sorted(self.months)

        names = [v.name for v in self.variables]
        if len(set(names)) != len(names):
            raise ValueError("variables cannot contain duplicate names")
        if "infrared_emissivity" in names and EMISSIVITY_BAND_VARIABLES & set(names):
            raise ValueError("infrared_emissivity cannot be combined with band emissivities")
        if "infrared_emissivity" in names and self.base_material.infrared_emissivity_window is not None:
            raise ValueError("base_material is selective; use band emissivity variables")

        if self.comfort_band_lower_set_c >= self.comfort_band_upper_set_c:
            raise ValueError("comfort_band_lower_set_c must be smaller than comfort_band_upper_set_c")
        validate_schedule_duration(self.person, self.duration_minutes)

        n = self.material_count
        if n < MIN_MATERIAL_COUNT or n > MAX_MATERIAL_COUNT or not _is_power_of_two(n):
            raise ValueError(
                f"material_count must be a power of two between {MIN_MATERIAL_COUNT} and "
                f"{MAX_MATERIAL_COUNT} (balanced Sobol sequence)"
            )
        return self

    @model_serializer(mode="wrap")
    def _omit_default_optional_dataset_fields(self, handler):
        data = handler(self)
        if isinstance(data, dict):
            if data.get("comfort_band_lower_set_c") == DEFAULT_COMFORT_BAND_LOWER_SET_C:
                data.pop("comfort_band_lower_set_c", None)
            if data.get("comfort_band_upper_set_c") == DEFAULT_COMFORT_BAND_UPPER_SET_C:
                data.pop("comfort_band_upper_set_c", None)
        return data

    @property
    def variable_names(self) -> tuple[str, ...]:
        return tuple(v.name for v in self.variables)

    def chunk_keys(self) -> list[tuple[str, int, int]]:
        return [(city, year, month) for city in self.city_ids for year in self.all_years for month in self.months]

    @property
    def all_years(self) -> tuple[int, ...]:
        return tuple(self.years or (self.year,))

    def weather_sample_count(self) -> int:
        per_city = sum(
            min(self.sample_days_per_month, calendar.monthrange(year, month)[1])
            for year in self.all_years for month in self.months
        )
        return per_city * len(self.city_ids)


class SurrogateDatasetEstimate(BaseModel):
    chunk_count: int
    weather_sample_count: int
    material_count: int
    valid_material_count: int
    rejected_material_count: int
    thermal_simulation_count: int


class SurrogateDatasetChunkResponse(BaseModel):
    id: str
    city_id: str
    year: int | None = None
    month: int
    status: ChunkStatus
    attempt: int
    row_count: int
    skipped_sample_count: int
    elapsed_seconds: float | None
    error_message: str | None
    has_anchors: bool = False
    anchor_format: int | None = None


class SurrogateDatasetResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    id: str
    name: str
    status: DatasetStatus
    total_chunks: int
    completed_chunks: int
    failed_chunks: int
    anchored_chunks: int = 0
    row_count: int
    valid_material_count: int
    model_version: str
    parameter_fingerprint: str
    context_sha256: str
    error_message: str | None
    created_at: datetime
    updated_at: datetime
    completed_at: datetime | None
    years: list[int] = Field(default_factory=list)


class SurrogateDatasetDetail(SurrogateDatasetResponse):
    spec: SurrogateDatasetCreate
    chunks: list[SurrogateDatasetChunkResponse]


class SurrogateDatasetListResponse(BaseModel):
    items: list[SurrogateDatasetResponse]
    total: int
    limit: int
    offset: int


class SurrogateTrainingCreate(BaseModel):
    name: str = Field(default="Surrogate model", min_length=1, max_length=200)
    dataset_id: str
    targets: list[MetricName] = Field(default_factory=lambda: list(DEFAULT_TARGETS), min_length=1, max_length=19)
    lower_quantile: float = Field(default=0.1, gt=0.0, lt=0.5)
    upper_quantile: float = Field(default=0.9, gt=0.5, lt=1.0)
    max_iter: int = Field(default=300, ge=10, le=2000)
    learning_rate: float = Field(default=0.08, gt=0.0, le=1.0)
    max_leaf_nodes: int = Field(default=31, ge=4, le=255)
    min_samples_leaf: int = Field(default=40, ge=1, le=10000)
    l2_regularization: float = Field(default=0.0, ge=0.0)
    validation_splits: list[ValidationSplit] = Field(
        default_factory=lambda: ["grouped_kfold", "leave_one_city", "leave_one_season", "leave_one_year"]
    )
    mae_thresholds: dict[str, float] = Field(default_factory=lambda: dict(DEFAULT_MAE_THRESHOLDS))
    minimum_interval_coverage: float = Field(default=0.75, gt=0.0, le=1.0)
    max_rows: int | None = Field(default=None, ge=1000)
    random_seed: int = 0
    feature_set: FeatureSet = "physics_informed"
    # Stage 15 (ADR 0014). "absolute" keeps the Stage 13/14 behaviour.
    target_mode: TargetMode = "absolute"
    # Stage 25 (ADR 0025): selectable regressor family ("gradient_boosting" or "mlp_ensemble").
    regressor_type: RegressorType = DEFAULT_REGRESSOR_TYPE
    mlp_hidden_layers: list[int] = Field(default_factory=lambda: [64, 32], min_length=1, max_length=3)
    mlp_ensemble_size: int = Field(default=5, ge=3, le=15)
    # Stage 27 (ADR 0027): L2 ("squared_error") or L1 ("absolute_error") GBDT point loss.
    point_loss: PointLoss = DEFAULT_POINT_LOSS
    # Stage 16 (ADR 0016). Thresholds are unchanged; these define the basis and the ranking use.
    acceptance_basis: AcceptanceBasis = "in_domain"
    minimum_in_domain_share: float = Field(default=0.5, ge=0.0, le=1.0)
    domain_quantile: float = Field(default=0.95, gt=0.5, le=1.0)
    minimum_rank_spearman: float = Field(default=0.8, ge=-1.0, le=1.0)
    regret_factor: float = Field(default=1.0, gt=0.0, le=10.0)
    # Stage 20 (ADR 0020): aggregate acceptance.
    aggregate_mae_factor: float = Field(default=1.0, gt=0.0, le=3.0)
    aggregate_minimum_air_temperature_c: float | None = Field(default=30.0, ge=-50.0, le=70.0)
    aggregate_minimum_solar_radiation_w_m2: float | None = Field(default=300.0, ge=0.0, le=1500.0)
    aggregate_exposure_match_mode: Literal["all", "any"] = "all"
    # Stage 33 (ADR 0033): aggregate-level split-conformal interval calibration; omitted when True.
    calibrate_aggregate_intervals: bool = True
    # Stage 35 (ADR 0035): optional K-fold city grouping for leave_one_city; omitted when None.
    city_holdout_folds: int | None = Field(default=None, ge=3, le=50)

    @model_serializer(mode="wrap")
    def _omit_default_optional_training_fields(self, handler):
        data = handler(self)
        if isinstance(data, dict):
            if data.get("calibrate_aggregate_intervals") is True:
                data.pop("calibrate_aggregate_intervals", None)
            if data.get("city_holdout_folds") is None:
                data.pop("city_holdout_folds", None)
        return data

    @model_validator(mode="after")
    def validate_training(self) -> "SurrogateTrainingCreate":
        if len(set(self.targets)) != len(self.targets):
            raise ValueError("targets must be unique")
        if any(value <= 0 for value in self.mae_thresholds.values()):
            raise ValueError("mae_thresholds must be positive")
        if self.feature_set == "regime_informed" and self.target_mode != "anchored_residual":
            raise ValueError("feature_set regime_informed requires target_mode anchored_residual "
                             "(state features come from the anchor run)")
        if any(width < 8 or width > 256 for width in self.mlp_hidden_layers):
            raise ValueError("mlp_hidden_layers widths must be between 8 and 256")
        return self

    @property
    def nominal_coverage(self) -> float:
        return self.upper_quantile - self.lower_quantile


class TargetMetrics(BaseModel):
    target: str
    count: int
    mae: float
    rmse: float
    r2: float | None
    interval_coverage: float
    mean_interval_width: float

class RankingMetrics(BaseModel):
    """Within-day ordering of materials (the only thing screening and warm start use)."""
    target: str
    day_count: int
    median_spearman: float
    mean_top1_regret: float
    p90_top1_regret: float


class AggregateMetrics(BaseModel):
    target: str
    basis: Literal["eligible", "all"]
    unit_count: int
    mae: float
    bias: float
    max_abs_error: float
    physics_spread: float | None = None


class AggregateIntervalCalibration(BaseModel):
    """Stage 33 (ADR 0033): city-year-material split-conformal interval calibration summary."""

    target: str
    basis: Literal["eligible", "all"]
    calibration_split: str
    unit_count: int
    nominal_coverage: float
    raw_coverage: float
    calibrated_coverage: float
    raw_mean_width: float
    calibrated_mean_width: float
    margin: float


class RegimeError(BaseModel):
    target: str
    feature: str
    bin: str
    count: int
    share: float
    mae: float
    bias: float
    p90_abs_error: float
    
class SplitReport(BaseModel):
    split: str
    fold_count: int
    metrics: list[TargetMetrics]
    group_mae: dict[str, dict[str, float]]
    # Stage 16: rows inside the domain of the fold's training data
    in_domain_share: float | None = None
    group_in_domain_share: dict[str, float] = Field(default_factory=dict)
    in_domain_metrics: list[TargetMetrics] = Field(default_factory=list)
    ranking: list[RankingMetrics] = Field(default_factory=list)
    aggregate: list[AggregateMetrics] = Field(default_factory=list)
    error_breakdown: list[RegimeError] = Field(default_factory=list)


class AcceptanceCheck(BaseModel):
    split: str
    target: str
    use: ModelUse = "prediction"
    basis: AcceptanceBasis = "all"
    mae: float | None = None
    mae_threshold: float | None = None
    interval_coverage: float | None = None
    minimum_coverage: float | None = None
    in_domain_share: float | None = None
    minimum_in_domain_share: float | None = None
    median_spearman: float | None = None
    minimum_spearman: float | None = None
    mean_top1_regret: float | None = None
    regret_threshold: float | None = None
    unit_count: int | None = None
    minimum_unit_count: int | None = None
    passed: bool


class ValidationReport(BaseModel):
    row_count: int
    feature_columns: list[str]
    targets: list[str]
    training_cities: list[str]
    splits: list[SplitReport]
    acceptance: list[AcceptanceCheck]
    passed: bool                     # == "prediction" in accepted_uses (backward compatible)
    nominal_interval_coverage: float
    training_seconds: float
    prediction_microseconds_per_row: float
    physics_seconds_per_simulation: float | None = None
    sklearn_version: str
    feature_set: str = "base"
    conformal_margins: dict[str, float] = Field(default_factory=dict)
    target_mode: str = "absolute"
    regressor_type: str = DEFAULT_REGRESSOR_TYPE
    # Stage 16
    accepted_uses: list[ModelUse] = Field(default_factory=list)
    acceptance_basis: str = "all"
    context_domain_columns: list[str] = Field(default_factory=list)
    context_domain_threshold: float | None = None
    material_domain_columns: list[str] = Field(default_factory=list)
    material_domain_threshold: float | None = None
    training_years: list[int] = Field(default_factory=list)
    temporal_validation: bool = False
    # Stage 33 (ADR 0033): aggregate-level split-conformal interval calibrations.
    aggregate_interval_calibrations: list[AggregateIntervalCalibration] = Field(default_factory=list)


class SurrogateModelResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    id: str
    name: str
    dataset_id: str | None
    status: SurrogateModelStatus
    accepted: bool
    targets: list[str]
    model_version: str
    parameter_fingerprint: str
    stale: bool
    headline_mae: dict[str, float]
    error_message: str | None
    created_at: datetime
    updated_at: datetime
    completed_at: datetime | None
    bundle_format: int | None = None
    outdated: bool = False
    target_mode: str = "absolute"
    regressor_type: str = DEFAULT_REGRESSOR_TYPE
    accepted_uses: list[str] = Field(default_factory=list)
    training_years: list[int] = Field(default_factory=list)
    temporal_validated_uses: list[str] = Field(default_factory=list)
    temporal_mae: dict[str, float] = Field(default_factory=dict)
    # Stage 35 (ADR 0035): computed dynamically from spec_json (zero DDL).
    context_label: str = ""
    canonical_context: bool = True

class SurrogateModelDetail(SurrogateModelResponse):
    training: SurrogateTrainingCreate
    report: ValidationReport | None
    variables: list[DecisionVariable]
    base_parameters: dict[str, float]
    training_cities: list[str]
    year: int
    years: list[int] = Field(default_factory=list)
    months: list[int]
    local_start_hour: int
    duration_minutes: int
    sampling_strategy: SamplingStrategy = DEFAULT_SAMPLING_STRATEGY


class SurrogateModelListResponse(BaseModel):
    items: list[SurrogateModelResponse]
    total: int
    limit: int
    offset: int


class SurrogateScenarioOverride(BaseModel):
    """Optional physics-only scenario override for interactive sweeps (Stage 35, ADR 0035)."""

    person: PersonInput | None = None
    local_start_hour: int | None = Field(default=None, ge=0, le=23)
    duration_minutes: int | None = Field(default=None, ge=30, le=480)
    environment_assumptions: EnvironmentAssumptions | None = None

    @property
    def has_overrides(self) -> bool:
        return (
            self.person is not None
            or self.local_start_hour is not None
            or self.duration_minutes is not None
            or self.environment_assumptions is not None
        )


class ModelCompatibility(BaseModel):
    """Compatibility verdict of one ranking-capable surrogate model against an optimization spec (Stage 35)."""

    model_config = ConfigDict(protected_namespaces=())

    model_id: str
    name: str
    accepted_uses: list[str] = Field(default_factory=list)
    context_label: str = ""
    canonical_context: bool = True
    compatible: bool
    issues: list[str] = Field(default_factory=list)
    variant_issues: dict[str, list[str]] | None = None


class SurrogatePredictRequest(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    model_id: str | None = None
    city_id: str = Field(min_length=1)
    sample_date: date
    materials: list[dict[str, float]] = Field(min_length=1, max_length=MAX_PREDICTION_MATERIALS)
    mode: PredictionMode = "surrogate"
    physics_fallback: bool = True
    scenario_override: SurrogateScenarioOverride | None = None

    @model_serializer(mode="wrap")
    def _omit_default_optional_predict_fields(self, handler):
        data = handler(self)
        if isinstance(data, dict) and data.get("scenario_override") is None:
            data.pop("scenario_override", None)
        return data

    @model_validator(mode="after")
    def validate_predict_request(self) -> "SurrogatePredictRequest":
        if self.scenario_override is not None and self.mode != "physics":
            raise ValueError(
                "scenario_override requires mode='physics' because surrogate models are bound to a fixed training context"
            )
        return self


class TargetPrediction(BaseModel):
    value: float
    lower: float
    upper: float


class MaterialPrediction(BaseModel):
    parameters: dict[str, float]
    valid: bool
    within_domain: bool
    out_of_domain_features: list[str] = Field(default_factory=list)
    source: PredictionSource
    surrogate: dict[str, TargetPrediction] | None = None
    physics: dict[str, float] | None = None
    message: str | None = None
    material_distance: float | None = None


class SurrogatePredictResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    model_id: str
    model_name: str
    accepted: bool
    stale: bool
    city_id: str
    sample_date: date
    city_in_training: bool
    start_time_local: datetime
    duration_minutes: int
    weather_features: dict[str, float | None]
    weather_payload_sha256: str | None
    predictions: list[MaterialPrediction]
    physics_evaluations: int
    physics_limit: int
    elapsed_ms: float
    warnings: list[str]
    # Stage 15
    target_mode: str = "absolute"
    context_simulations: int = 0  # control + anchor simulations run for this request (0 when cached)
    context_distance: float | None = None
    context_distance_threshold: float | None = None
    material_distance_threshold: float | None = None
    temporal_status: TemporalStatus | None = None
    scenario_overridden: bool = False

# --------------------------------------------------------------------------
# Stage 15: screening (ADR 0015)
# --------------------------------------------------------------------------

class ScreeningCreate(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    name: str = Field(default="Surrogate screening", min_length=1, max_length=200)
    model_id: str
    city_ids: list[str] = Field(min_length=1, max_length=MAX_SCREENING_CITIES)
    city_aggregation: CityAggregation = "mean"
    year: int = Field(default=2023, ge=1940, le=2100)
    months: list[int] = Field(default_factory=lambda: [7, 8], min_length=1, max_length=12)
    cross_year: bool = False
    sample_days_per_month: int = Field(default=3, ge=1, le=10)
    # Optional narrower ranges; missing variables use the model's ranges.
    variables: list[DecisionVariable] | None = None
    material_count: int = 1024
    seed: int = Field(default=0, ge=0)
    sampling_strategy: SamplingStrategy | None = None
    objective: OptimizationObjective = Field(default_factory=OptimizationObjective)
    constraints: list[MetricConstraint] = Field(default_factory=list, max_length=6)
    ranking: RankingRule = "pessimistic"
    top_k: int = Field(default=10, ge=1, le=50)
    audit_count: int = Field(default=8, ge=0, le=50)
    physics_verify: bool = True

    @model_validator(mode="after")
    def validate_screening(self) -> "ScreeningCreate":
        ids = [c.strip().lower() for c in self.city_ids]
        if any(not c for c in ids) or len(set(ids)) != len(ids):
            raise ValueError("city_ids must be unique and non-empty")
        self.city_ids = ids
        if any(m < 1 or m > 12 for m in self.months) or len(set(self.months)) != len(self.months):
            raise ValueError("months must be unique values between 1 and 12")
        self.months = sorted(self.months)
        if self.cross_year:
            resolve_season_year_months(self.year, self.months, True)
        n = self.material_count
        if n < MIN_SCREENING_MATERIALS or n > MAX_MATERIAL_COUNT or not _is_power_of_two(n):
            raise ValueError(
                f"material_count must be a power of two between {MIN_SCREENING_MATERIALS} and {MAX_MATERIAL_COUNT}"
            )
        if self.variables is not None:
            names = [v.name for v in self.variables]
            if len(set(names)) != len(names):
                raise ValueError("variables cannot contain duplicate names")
        return self

    @property
    def year_months(self) -> tuple[tuple[int, int], ...]:
        return resolve_season_year_months(self.year, self.months, self.cross_year)

    @property
    def spanned_years(self) -> tuple[int, ...]:
        return (self.year, self.year + 1) if self.cross_year else (self.year,)


class ScreeningEstimate(BaseModel):
    sample_count: int
    valid_material_count: int
    rejected_material_count: int
    prediction_rows: int
    context_simulations: int
    verification_simulations: int
    full_physics_equivalent_simulations: int


class ScreeningCandidate(BaseModel):
    material_index: int
    role: CandidateRole
    parameters: dict[str, float]
    surrogate_rank: int | None
    surrogate: dict[str, TargetPrediction]
    surrogate_feasible: bool
    surrogate_objective: float
    physics: dict[str, float] | None = None
    physics_feasible: bool | None = None
    physics_rank: int | None = None
    inside_interval: dict[str, bool] | None = None
    per_city_surrogate: dict[str, dict[str, float]] | None = None
    per_city_physics: dict[str, dict[str, float]] | None = None


class ScreeningTargetError(BaseModel):
    target: str
    count: int
    mae: float
    max_abs_error: float
    interval_coverage: float


class ScreeningResult(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    model_id: str
    model_version: str
    parameter_fingerprint: str
    target_mode: str
    ranking: RankingRule
    objective: OptimizationObjective
    constraints: list[MetricConstraint]
    sample_count: int
    in_domain_sample_count: int
    skipped_samples: list[dict]
    material_count: int
    valid_material_count: int
    rejected_material_count: int
    surrogate_feasible_count: int
    prediction_seconds: float
    physics_seconds: float
    context_simulations: int
    verification_simulations: int
    full_physics_equivalent_simulations: int
    candidates: list[ScreeningCandidate]
    top_k_spearman: float | None
    top1_confirmed: bool | None
    recommended: ScreeningCandidate | None
    top_errors: list[ScreeningTargetError]
    audit_errors: list[ScreeningTargetError]
    weather_payload_sha256: dict[str, str | None]
    warnings: list[str]
    elapsed_seconds: float
    temporal_status: TemporalStatus | None = None
    city_aggregation: CityAggregation = "mean"
    sampling_strategy: SamplingStrategy = DEFAULT_SAMPLING_STRATEGY
    interval_calibrated: bool = False


class ScreeningResponse(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    id: str
    name: str
    model_id: str | None
    status: ScreeningStatus
    stage: str
    progress: int
    error_message: str | None
    created_at: datetime
    updated_at: datetime
    started_at: datetime | None
    completed_at: datetime | None
    cancel_requested_at: datetime | None


class ScreeningDetail(ScreeningResponse):
    request: ScreeningCreate
    result: ScreeningResult | None


class ScreeningListResponse(BaseModel):
    items: list[ScreeningResponse]
    total: int
    limit: int
    offset: int