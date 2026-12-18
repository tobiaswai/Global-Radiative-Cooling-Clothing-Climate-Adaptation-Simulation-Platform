"""Inverse design: target performance -> material parameter requirements (Stage 3, 10)."""

from __future__ import annotations

import calendar
from collections.abc import Sequence
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field, model_serializer, model_validator

from app.schemas.assumption_variant import (
    RESERVED_KEYS,
    AssumptionVariant,
    resolve_variant_context,
)
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import MaterialInput, PersonInput, validate_schedule_duration


DecisionVariableName = Literal[
    "solar_reflectance",
    "solar_transmittance",
    "infrared_emissivity",
    "infrared_emissivity_window",
    "infrared_emissivity_outside_window",
    "infrared_emissivity_ground_facing",
    "infrared_transmittance",
    "clothing_insulation_clo",
    "evaporative_resistance_m2pa_w",
]

VARIABLE_LIMITS: dict[str, tuple[float, float]] = {
    "solar_reflectance": (0.0, 1.0),
    "solar_transmittance": (0.0, 1.0),
    "infrared_emissivity": (0.0, 1.0),
    "infrared_emissivity_window": (0.0, 1.0),
    "infrared_emissivity_outside_window": (0.0, 1.0),
    "infrared_emissivity_ground_facing": (0.0, 1.0),
    "infrared_transmittance": (0.0, 1.0),
    "clothing_insulation_clo": (0.0, 2.0),
    "evaporative_resistance_m2pa_w": (0.0, 200.0),
}

DemandDirection = Literal["increasing", "decreasing"]

# Which end of each range is harder to make ("increasing": larger = more
# demanding). Conventions only; override per variable.
DEFAULT_DEMAND_DIRECTION: dict[str, DemandDirection] = {
    "solar_reflectance": "increasing",
    "solar_transmittance": "decreasing",
    "infrared_emissivity": "increasing",
    "infrared_emissivity_window": "increasing",
    "infrared_emissivity_outside_window": "decreasing",
    "infrared_emissivity_ground_facing": "decreasing",
    "infrared_transmittance": "increasing",
    "clothing_insulation_clo": "decreasing",
    "evaporative_resistance_m2pa_w": "decreasing",
}

EMISSIVITY_BAND_VARIABLES = frozenset(
    {"infrared_emissivity_window", "infrared_emissivity_outside_window"}
)

DEFAULT_COMFORT_BAND_LOWER_SET_C = 22.2
DEFAULT_COMFORT_BAND_UPPER_SET_C = 25.6

MetricName = Literal[
    "mean_skin_temperature_c",
    "peak_skin_temperature_c",
    "peak_core_temperature_c",
    "skin_exceedance_fraction",
    "core_exceedance_fraction",
    "skin_excess_degree_hours",
    "core_excess_degree_hours",
    "mean_skin_cooling_c",
    "mean_core_cooling_c",
    "mean_set_temperature_c",
    "peak_set_temperature_c",
    "mean_set_cooling_c",
    "set_discomfort_degree_hours",
    "set_cold_degree_hours",
    "mean_comfort_benefit_degree_hours",
    "mean_environmental_heat_load_w_m2",
    "mean_heat_load_reduction_w_m2",
    "mean_sweat_loss_g",
    "peak_dehydration_percent",
]

ObjectiveName = Literal[
    "mean_skin_temperature_c",
    "peak_skin_temperature_c",
    "peak_core_temperature_c",
    "skin_exceedance_fraction",
    "core_exceedance_fraction",
    "skin_excess_degree_hours",
    "core_excess_degree_hours",
    "mean_skin_cooling_c",
    "mean_core_cooling_c",
    "mean_set_temperature_c",
    "peak_set_temperature_c",
    "mean_set_cooling_c",
    "set_discomfort_degree_hours",
    "set_cold_degree_hours",
    "mean_comfort_benefit_degree_hours",
    "mean_environmental_heat_load_w_m2",
    "mean_heat_load_reduction_w_m2",
    "mean_sweat_loss_g",
    "peak_dehydration_percent",
    "material_demand",
]

MetricSense = Literal["minimize", "maximize"]

# Stage 32 (ADR 0032): single source of truth for natural desirability direction and peak aggregation.
METRIC_DIRECTIONS: dict[str, MetricSense] = {
    "mean_skin_temperature_c": "minimize",
    "peak_skin_temperature_c": "minimize",
    "peak_core_temperature_c": "minimize",
    "skin_exceedance_fraction": "minimize",
    "core_exceedance_fraction": "minimize",
    "skin_excess_degree_hours": "minimize",
    "core_excess_degree_hours": "minimize",
    "mean_skin_cooling_c": "maximize",
    "mean_core_cooling_c": "maximize",
    "mean_set_temperature_c": "minimize",
    "peak_set_temperature_c": "minimize",
    "mean_set_cooling_c": "maximize",
    "set_discomfort_degree_hours": "minimize",
    "set_cold_degree_hours": "minimize",
    "mean_comfort_benefit_degree_hours": "maximize",
    "mean_environmental_heat_load_w_m2": "minimize",
    "mean_heat_load_reduction_w_m2": "maximize",
    "mean_sweat_loss_g": "minimize",
    "peak_dehydration_percent": "minimize",
}

MAX_AGGREGATED_METRICS: frozenset[str] = frozenset(
    {
        "peak_skin_temperature_c",
        "peak_core_temperature_c",
        "peak_set_temperature_c",
        "peak_dehydration_percent",
    }
)

CityAggregation = Literal["mean", "worst_case"]
MAX_OPTIMIZATION_VARIABLES = 8


def resolve_season_year_months(
    year: int,
    months: Sequence[int],
    cross_year: bool = False,
) -> tuple[tuple[int, int], ...]:
    """Map selected calendar months onto chronological (year, month) pairs.

    When ``cross_year`` is False, all months are evaluated within ``year`` in
    ascending calendar order. When ``cross_year`` is True, ``months`` must form
    a single contiguous wrap-around span across December (12) and January (1),
    evaluating the late-year tail in ``year`` and the early-year head in ``year + 1``.
    """
    unique_sorted = sorted(set(int(m) for m in months))
    if not cross_year:
        return tuple((year, m) for m in unique_sorted)
    if 12 not in unique_sorted or 1 not in unique_sorted or len(unique_sorted) >= 12:
        raise ValueError(
            "cross_year requires a partial-year month selection containing both December (12) and January (1)"
        )
    if year >= 2100:
        raise ValueError("cross_year requires year < 2100 so year + 1 stays within bounds")
    unselected = [m for m in range(1, 13) if m not in unique_sorted]
    if len(unselected) != (unselected[-1] - unselected[0] + 1):
        raise ValueError(
            "cross_year months must form a single contiguous wrap-around span across December and January"
        )
    split_start = unselected[-1] + 1
    first_year_months = [m for m in unique_sorted if m >= split_start]
    next_year_months = [m for m in unique_sorted if m < split_start]
    return tuple([(year, m) for m in first_year_months] + [(year + 1, m) for m in next_year_months])

OptimizationStatus = Literal["queued", "running", "cancelling", "cancelled", "completed", "failed"]
LeaseState = Literal["none", "live", "expired"]
ObjectiveTrend = Literal["improves", "worsens", "flat", "mixed"]
InitializationStrategy = Literal["latinhypercube", "surrogate"]
SearchMode = Literal["physics", "surrogate_assisted"]
SurrogateRule = Literal["point", "pessimistic"]
SearchStrategy = Literal["surrogate_assisted", "physics_fallback"]


class SurrogateAssistSpec(BaseModel):
    """Trust-region model management around a fixed surrogate (Stage 21, ADR 0021)."""

    max_rounds: int = Field(default=8, ge=1, le=30)
    infill_per_round: int = Field(default=4, ge=1, le=20)
    physics_budget: int = Field(
        default=48, ge=2, le=2000,
        description="Maximum new physics evaluations in the assisted rounds (polish excluded)",
    )
    initial_radius: float = Field(default=0.5, gt=0.0, le=1.0)
    minimum_radius: float = Field(default=0.05, gt=0.0, le=0.5)
    surrogate_population_multiplier: int = Field(default=15, ge=4, le=50)
    surrogate_generations: int = Field(default=60, ge=5, le=500)
    ranking: SurrogateRule = "pessimistic"
    residual_correction: bool = True
    minimum_in_domain_share: float = Field(default=0.5, gt=0.0, le=1.0)
    max_infill_error_factor: float = Field(default=3.0, gt=0.0, le=50.0)
    stall_rounds: int = Field(default=2, ge=1, le=10)
    polish_population_multiplier: int = Field(default=5, ge=2, le=30)
    polish_generations: int = Field(default=6, ge=0, le=100)

    @model_validator(mode="after")
    def check_radius(self) -> "SurrogateAssistSpec":
        if self.minimum_radius >= self.initial_radius:
            raise ValueError("minimum_radius must be smaller than initial_radius")
        return self


class DecisionVariable(BaseModel):
    name: DecisionVariableName
    lower: float
    upper: float
    demand_direction: DemandDirection | None = None
    demand_weight: float = Field(default=1.0, gt=0, le=10)

    @model_validator(mode="after")
    def check_bounds(self) -> "DecisionVariable":
        low, high = VARIABLE_LIMITS[self.name]
        if not (low <= self.lower < self.upper <= high):
            raise ValueError(
                f"{self.name}: bounds must satisfy {low} <= lower < upper <= {high}"
            )
        return self


class MetricConstraint(BaseModel):
    metric: MetricName
    operator: Literal["<=", ">="] = "<="
    threshold: float
    # Violation is divided by this before constraints are summed. None -> metric default.
    scale: float | None = Field(default=None, gt=0)


class OptimizationObjective(BaseModel):
    metric: ObjectiveName = "skin_excess_degree_hours"
    sense: Literal["minimize", "maximize"] = "minimize"


class RequirementMapSpec(BaseModel):
    x_variable: DecisionVariableName = "solar_reflectance"
    y_variable: DecisionVariableName = "infrared_emissivity"
    resolution: int = Field(default=11, ge=3, le=21)


class OptimizationCreate(BaseModel):
    name: str = Field(default="Material requirement search", min_length=1, max_length=200)
    city_id: str = Field(default="guangzhou", min_length=1)
    # Stage 28 (ADR 0028): optional multi-city joint inverse design across 2..16 climate cities.
    city_ids: list[str] | None = Field(default=None, min_length=1, max_length=16)
    city_aggregation: CityAggregation = "mean"
    year: int = Field(default=2023, ge=1940, le=2100)
    months: list[int] = Field(default_factory=lambda: [8], min_length=1, max_length=12)
    # Stage 30 (ADR 0030): optional contiguous cross-year wrap (e.g. Dec 2023 - Feb 2024).
    cross_year: bool = False
    sample_days_per_month: int = Field(default=3, ge=1, le=31)
    local_start_hour: int = Field(default=12, ge=0, le=23)
    duration_minutes: int = Field(default=120, ge=30, le=480)
    output_interval_minutes: int = Field(default=5, ge=1, le=30)

    skin_threshold_c: float = Field(default=35.0, ge=30.0, le=42.0)
    core_threshold_c: float = Field(default=38.0, ge=36.5, le=41.0)
    # Stage 32 (ADR 0032): two-sided ASHRAE SET* comfort band [lower, upper] in °C.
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

    variables: list[DecisionVariable] = Field(min_length=1, max_length=MAX_OPTIMIZATION_VARIABLES)
    objective: OptimizationObjective = Field(default_factory=OptimizationObjective)
    constraints: list[MetricConstraint] = Field(default_factory=list, max_length=6)

    algorithm: Literal["differential_evolution"] = "differential_evolution"
    population_multiplier: int = Field(default=10, ge=4, le=30)
    max_generations: int = Field(default=30, ge=1, le=200)
    seed: int | None = 42
    # Stage 10
    secondary_demand_weight: float = Field(
        default=1e-3, ge=0, le=1,
        description="Weight of material_demand added to feasible objectives so ties "
                    "resolve to the least demanding design",
    )
    convergence_tolerance: float = Field(
        default=1e-4, gt=0, le=1,
        description="Absolute DE tolerance on the normalised objective",
    )

    requirement_map: RequirementMapSpec | None = Field(default_factory=RequirementMapSpec)
    # Stage 15 (ADR 0015): where DE starts. Physics still evaluates every member.
    initialization: InitializationStrategy = "latinhypercube"
    surrogate_model_id: str | None = None
    surrogate_candidate_count: int = Field(default=1024, ge=64, le=8192)
    surrogate_init_fraction: float = Field(default=0.5, gt=0.0, le=1.0)
    search_mode: SearchMode = "physics"
    surrogate_assist: SurrogateAssistSpec = Field(default_factory=SurrogateAssistSpec)
    # Stage 33 (ADR 0033): optional min-max / mean robust optimization across environmental/activity assumption variants.
    assumption_variants: list[AssumptionVariant] | None = Field(
        default=None,
        min_length=2,
        max_length=6,
    )
    assumption_aggregation: CityAggregation = "worst_case"
    # Stage 35 (ADR 0035): optional per-variant surrogate model IDs for assumption_variants warm-start.
    variant_surrogate_model_ids: dict[str, str] | None = None
    
    @model_validator(mode="after")
    def validate_request(self) -> "OptimizationCreate":
        self.city_id = self.city_id.strip().lower()
        if self.city_ids is not None:
            norm_cities = [c.strip().lower() for c in self.city_ids]
            if any(not c for c in norm_cities) or len(set(norm_cities)) != len(norm_cities):
                raise ValueError("city_ids must be unique and non-empty")
            self.city_id = norm_cities[0]
            self.city_ids = norm_cities if len(norm_cities) > 1 else None

        if any(m < 1 or m > 12 for m in self.months) or len(set(self.months)) != len(self.months):
            raise ValueError("months must be unique values between 1 and 12")
        self.months = sorted(self.months)
        if self.cross_year:
            resolve_season_year_months(self.year, self.months, True)

        names = [v.name for v in self.variables]
        if len(set(names)) != len(names):
            raise ValueError("variables cannot contain duplicate names")

        if "infrared_emissivity" in names and EMISSIVITY_BAND_VARIABLES & set(names):
            raise ValueError(
                "infrared_emissivity (gray study) cannot be combined with "
                "infrared_emissivity_window / infrared_emissivity_outside_window"
            )
        if "infrared_emissivity" in names and self.base_material.infrared_emissivity_window is not None:
            raise ValueError(
                "base_material is a selective emitter; optimise "
                "infrared_emissivity_window / infrared_emissivity_outside_window instead"
            )

        if self.comfort_band_lower_set_c >= self.comfort_band_upper_set_c:
            raise ValueError("comfort_band_lower_set_c must be smaller than comfort_band_upper_set_c")
        validate_schedule_duration(self.person, self.duration_minutes)

        if self.assumption_variants:
            keys = [v.key for v in self.assumption_variants]
            if len(set(keys)) != len(keys):
                raise ValueError("assumption_variants keys must be unique")
            reserved = sorted(set(keys) & RESERVED_KEYS)
            if reserved:
                raise ValueError(f"assumption_variants keys {reserved} are reserved")
            for variant in self.assumption_variants:
                _, v_person = resolve_variant_context(
                    self.environment_assumptions,
                    self.person,
                    variant,
                )
                validate_schedule_duration(v_person, self.duration_minutes)

        spec = self.requirement_map
        if spec is not None:
            if spec.x_variable == spec.y_variable:
                raise ValueError("requirement_map axes must differ")
            missing = {spec.x_variable, spec.y_variable} - set(names)
            if missing:
                raise ValueError(
                    "requirement_map axes must be decision variables: " + ", ".join(sorted(missing))
                )
        return self

    @property
    def effective_city_ids(self) -> tuple[str, ...]:
        if self.city_ids and len(self.city_ids) > 1:
            return tuple(self.city_ids)
        return (self.city_id,)

    @property
    def year_months(self) -> tuple[tuple[int, int], ...]:
        return resolve_season_year_months(self.year, self.months, self.cross_year)

    @property
    def spanned_years(self) -> tuple[int, ...]:
        return (self.year, self.year + 1) if self.cross_year else (self.year,)

    @model_serializer(mode="wrap")
    def _omit_single_city_multi_fields(self, handler):
        data = handler(self)
        if isinstance(data, dict):
            if not data.get("city_ids"):
                data.pop("city_ids", None)
                if data.get("city_aggregation") == "mean":
                    data.pop("city_aggregation", None)
            if not data.get("cross_year"):
                data.pop("cross_year", None)
            if data.get("comfort_band_lower_set_c") == DEFAULT_COMFORT_BAND_LOWER_SET_C:
                data.pop("comfort_band_lower_set_c", None)
            if data.get("comfort_band_upper_set_c") == DEFAULT_COMFORT_BAND_UPPER_SET_C:
                data.pop("comfort_band_upper_set_c", None)
            if not data.get("assumption_variants"):
                data.pop("assumption_variants", None)
                data.pop("assumption_aggregation", None)
            if not data.get("variant_surrogate_model_ids"):
                data.pop("variant_surrogate_model_ids", None)
        return data

    def samples_per_month(self, month: int, year: int | None = None) -> int:
        target_year = self.year if year is None else year
        return min(self.sample_days_per_month, calendar.monthrange(target_year, month)[1])

    @model_validator(mode="after")
    def check_initialization(self):
        if not self.assumption_variants and self.variant_surrogate_model_ids is not None:
            raise ValueError("variant_surrogate_model_ids requires assumption_variants")
        if self.search_mode == "surrogate_assisted":
            if self.assumption_variants:
                raise ValueError(
                    "assumption_variants robust optimization requires search_mode='physics'"
                )
            if not self.surrogate_model_id:
                raise ValueError("surrogate_model_id is required when the surrogate is used")
            if self.initialization != "latinhypercube":
                raise ValueError(
                    "search_mode 'surrogate_assisted' already uses the surrogate; "
                    "keep initialization 'latinhypercube'"
                )
        if self.initialization == "surrogate":
            n = self.surrogate_candidate_count
            if n < 64 or n > 8192 or n & (n - 1):
                raise ValueError("surrogate_candidate_count must be a power of two between 64 and 8192")
            if self.assumption_variants:
                expected_keys = {v.key for v in self.assumption_variants}
                if not self.variant_surrogate_model_ids:
                    raise ValueError(
                        "variant_surrogate_model_ids is required when initialization='surrogate' is combined with assumption_variants"
                    )
                provided = {
                    k: str(mid).strip()
                    for k, mid in self.variant_surrogate_model_ids.items()
                }
                if set(provided.keys()) != expected_keys or any(not mid for mid in provided.values()):
                    raise ValueError(
                        "variant_surrogate_model_ids keys must match assumption_variants keys with non-empty model IDs"
                    )
                self.variant_surrogate_model_ids = provided
            elif not self.surrogate_model_id:
                raise ValueError("surrogate_model_id is required when the surrogate is used")
        return self


class OptimizationEstimate(BaseModel):
    variable_count: int
    population_size: int
    optimizer_evaluation_budget: int
    requirement_map_evaluations: int
    sample_count: int
    thermal_simulation_budget: int
    weather_requests: int
    corner_evaluations: int = 0
    sensitivity_evaluations: int = 0
    search_mode: SearchMode = "physics"
    physics_de_evaluation_budget: int | None = None
    surrogate_context_simulations: int = 0


class EvaluationMetrics(BaseModel):
    sample_count: int
    mean_skin_temperature_c: float
    peak_skin_temperature_c: float
    peak_core_temperature_c: float
    skin_exceedance_fraction: float
    core_exceedance_fraction: float
    mean_skin_cooling_c: float
    mean_core_cooling_c: float
    # Stage 10. Optional so results stored before Stage 10 still load.
    skin_excess_degree_hours: float | None = None
    core_excess_degree_hours: float | None = None
    # Stage 28 (ADR 0028): dynamic SET* thermal comfort optimization metrics.
    mean_set_temperature_c: float | None = None
    peak_set_temperature_c: float | None = None
    mean_set_cooling_c: float | None = None
    # Stage 32 (ADR 0032): two-sided comfort, overcooling, heat-load, sweat, and dehydration metrics.
    set_discomfort_degree_hours: float | None = None
    set_cold_degree_hours: float | None = None
    mean_comfort_benefit_degree_hours: float | None = None
    mean_environmental_heat_load_w_m2: float | None = None
    mean_heat_load_reduction_w_m2: float | None = None
    mean_sweat_loss_g: float | None = None
    peak_dehydration_percent: float | None = None


class CandidateEvaluation(BaseModel):
    parameters: dict[str, float]
    metrics: EvaluationMetrics | None
    objective_value: float | None
    constraint_violation: float | None   # normalised, summed
    feasible: bool
    # Stage 10
    constraint_excess: dict[str, float] = Field(default_factory=dict)  # native units, > 0 = violated
    material_demand: float | None = None
    # Stage 28 (ADR 0028): per-city EvaluationMetrics breakdown for multi-city optimizations.
    per_city_metrics: dict[str, EvaluationMetrics] | None = None
    # Stage 33 (ADR 0033): per-variant EvaluationMetrics breakdown for assumption-robust optimizations.
    per_variant_metrics: dict[str, EvaluationMetrics] | None = None


class GenerationRecord(BaseModel):
    generation: int
    penalised_objective: float
    best_parameters: dict[str, float]
    best_metric_value: float | None
    best_feasible: bool
    evaluation_count: int


class RequirementCell(BaseModel):
    x: float
    y: float
    metric_value: float
    constraint_violation: float
    feasible: bool


class FrontierPoint(BaseModel):
    y: float
    minimum_x: float | None  # deprecated alias of required_x
    required_x: float | None = None


class RequirementMapResult(BaseModel):
    x_variable: DecisionVariableName
    y_variable: DecisionVariableName
    x_values: list[float]
    y_values: list[float]
    cells: list[list[RequirementCell | None]]
    frontier: list[FrontierPoint]
    minimum_x_at_max_y: float | None
    minimum_y_at_max_x: float | None
    fixed_parameters: dict[str, float]
    # Stage 10
    x_demand_direction: DemandDirection = "increasing"
    y_demand_direction: DemandDirection = "increasing"
    required_x_at_best_y: float | None = None
    required_y_at_best_x: float | None = None
    objective_trend_x: ObjectiveTrend | None = None
    objective_trend_y: ObjectiveTrend | None = None
    plateau_fraction: float | None = None
    metric_min: float | None = None
    metric_max: float | None = None


class ParameterSensitivity(BaseModel):
    """Central difference at the reported optimum, scaled to the whole range."""

    name: DecisionVariableName
    probe_low: float
    probe_high: float
    full_range_effects: dict[str, float]


class SkippedOptimizationSample(BaseModel):
    sample_date_local: datetime
    reason_code: str
    message: str


class SurrogateRoundRecord(BaseModel):
    round: int
    radius: float
    surrogate_candidates: int
    infill_count: int
    predicted_best_score: float | None
    physics_best_score: float | None
    incumbent_score: float
    improvement_ratio: float | None
    improved: bool
    monitored_metric: str | None = None
    monitored_mae: float | None = None


class SurrogateSearchReport(BaseModel):
    requested: SearchMode = "surrogate_assisted"
    strategy: SearchStrategy
    model_id: str | None = None
    target_mode: str | None = None
    ranking: SurrogateRule | None = None
    in_domain_weight_share: float | None = None
    in_domain_samples: int = 0
    out_of_domain_samples: int = 0
    anchor_simulations: int = 0
    rounds: list[SurrogateRoundRecord] = Field(default_factory=list)
    assisted_physics_evaluations: int = 0
    polish_physics_evaluations: int = 0
    surrogate_predictions: int = 0
    final_radius: float | None = None
    stop_reason: str = ""
    physics_de_equivalent_evaluations: int = 0
    warnings: list[str] = Field(default_factory=list)


class OptimizationResult(BaseModel):
    verdict: Literal["feasible", "infeasible", "unconstrained"]
    message: str
    objective: OptimizationObjective
    constraints: list[MetricConstraint]
    best: CandidateEvaluation
    baseline: CandidateEvaluation
    optical_upper_bound: CandidateEvaluation | None  # most demanding design
    best_corner: CandidateEvaluation | None = None
    requirement_map: RequirementMapResult | None
    sample_count: int
    skipped_samples: list[SkippedOptimizationSample]
    weather_payload_sha256: dict[str, str | None]
    evaluation_count: int
    simulation_count: int
    generations: int
    algorithm: str
    algorithm_message: str
    elapsed_seconds: float
    model_version: str
    parameter_fingerprint: str
    # Stage 10
    warnings: list[str] = Field(default_factory=list)
    sensitivities: list[ParameterSensitivity] = Field(default_factory=list)
    objective_reference: float | None = None
    objective_scale: float | None = None
    # Stage 16 fix: execute_optimization passed this but the field did not exist,
    # so Pydantic silently dropped it (ADR 0015 report never reached clients).
    initialization: dict | None = None
    search: SurrogateSearchReport | None = None
    # Stage 33 (ADR 0033): per-variant breakdown at the best candidate when assumption_variants is used.
    variant_breakdown: dict[str, EvaluationMetrics] | None = None

class OptimizationJobResponse(BaseModel):
    id: str
    celery_task_id: str | None
    name: str
    city_id: str
    city_ids: list[str] | None = None
    city_aggregation: CityAggregation = "mean"
    status: OptimizationStatus
    stage: str
    progress: int
    evaluation_count: int
    error_message: str | None
    created_at: datetime
    updated_at: datetime
    started_at: datetime | None
    completed_at: datetime | None
    attempt: int = 0
    lease_owner: str | None = None
    lease_expires_at: datetime | None = None
    last_heartbeat_at: datetime | None = None
    lease_state: LeaseState = "none"
    cancel_requested_at: datetime | None = None
    control_material_version_id: str | None = None
    base_material_version_id: str | None = None
    robustness_study_id: str | None = None
    variant_key: str | None = None


class OptimizationJobDetail(OptimizationJobResponse):
    request: OptimizationCreate
    history: list[GenerationRecord]
    result: OptimizationResult | None

class OptimizationJobListResponse(BaseModel):
    items: list[OptimizationJobResponse]
    total: int
    limit: int
    offset: int