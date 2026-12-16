"""Assumption-robustness studies for inverse design (Stage 17, ADR 0017).

A study runs one OptimizationCreate under several variants. A variant changes
only environment assumptions and/or the person (activity); city, months,
garments, variables, objective and constraints are shared, so the variants
answer exactly one question: does the material conclusion depend on how the
environment and the wearer are modelled?
"""

from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, ValidationError, model_validator

from app.schemas.activity import ACTIVITY_PRESETS
from app.schemas.environment import ENVIRONMENT_PRESETS, LEGACY_PRESET, EnvironmentAssumptions
from app.schemas.optimization import DemandDirection, EvaluationMetrics, OptimizationCreate
from app.schemas.simulation import PersonInput

RobustnessStatus = Literal[
    "running", "cancelling", "finalizing", "completed", "partial_completed", "failed", "cancelled",
]
EffectDirection = Literal["consistent", "mixed", "flat"]
RobustBasis = Literal["feasible_everywhere", "least_violation"]

MIN_VARIANTS = 2
MAX_VARIANTS = 8
VARIANT_KEY_PATTERN = r"^[a-z0-9]+(?:[-_][a-z0-9]+)*$"
RESERVED_KEYS = frozenset({"baseline"})  # design key used by the cross-evaluation


class AssumptionVariant(BaseModel):
    key: str = Field(min_length=1, max_length=40, pattern=VARIANT_KEY_PATTERN)
    label: str = Field(min_length=1, max_length=120)
    environment_overrides: dict[str, Any] = Field(default_factory=dict)
    person_overrides: dict[str, Any] = Field(default_factory=dict)

    @property
    def is_reference(self) -> bool:
        return not self.environment_overrides and not self.person_overrides


def apply_variant(base: OptimizationCreate, variant: AssumptionVariant) -> OptimizationCreate:
    """Validated child request. Raises ValueError for unknown or invalid overrides."""
    unknown = sorted(set(variant.person_overrides) - set(PersonInput.model_fields))
    if unknown:
        raise ValueError(f"variant {variant.key}: unknown person fields {unknown}")
    try:
        environment = EnvironmentAssumptions(
            **{**base.environment_assumptions.model_dump(), **variant.environment_overrides}
        )
        person = PersonInput(**{**base.person.model_dump(), **variant.person_overrides})
        payload = base.model_dump(mode="json")
        payload.update(
            name=f"{base.name} [{variant.key}]"[:200],
            environment_assumptions=environment.model_dump(mode="json"),
            person=person.model_dump(mode="json"),
        )
        return OptimizationCreate.model_validate(payload)
    except ValidationError as error:
        first = error.errors()[0]
        location = ".".join(str(part) for part in first["loc"])
        raise ValueError(f"variant {variant.key}: {location}: {first['msg']}") from error


class RobustnessStudyCreate(BaseModel):
    name: str = Field(default="Assumption robustness study", min_length=1, max_length=200)
    base: OptimizationCreate
    variants: list[AssumptionVariant] = Field(min_length=MIN_VARIANTS, max_length=MAX_VARIANTS)
    stability_tolerance_fraction: float = Field(
        default=0.1, gt=0.0, le=1.0,
        description="A best parameter is 'stable' when its spread across variants is at most "
                    "this fraction of its search range",
    )
    cross_evaluate: bool = True

    @model_validator(mode="after")
    def validate_study(self) -> "RobustnessStudyCreate":
        if self.base.search_mode != "physics":
            raise ValueError(
                "robustness studies use physics search: a surrogate model is only valid in its own "
                "environment context (ADR 0015, ADR 0021), which the variants change"
            )
        keys = [v.key for v in self.variants]
        if len(set(keys)) != len(keys):
            raise ValueError("variant keys must be unique")
        reserved = sorted(set(keys) & RESERVED_KEYS)
        if reserved:
            raise ValueError(f"variant keys {reserved} are reserved")
        if self.base.initialization != "latinhypercube":
            raise ValueError(
                "robustness studies use Latin hypercube initialization: a surrogate model is only "
                "valid in its own environment context (ADR 0015), which the variants change"
            )
        for variant in self.variants:
            apply_variant(self.base, variant)
        return self

    def variant_request(self, variant: AssumptionVariant) -> OptimizationCreate:
        return apply_variant(self.base, variant)


def _activity(name: str) -> dict[str, float]:
    preset = ACTIVITY_PRESETS[name]
    return {"met": preset.met, "walking_speed_m_s": preset.walking_speed_m_s}


VARIANT_PRESETS: dict[str, AssumptionVariant] = {
    variant.key: variant
    for variant in (
        AssumptionVariant(key="reference", label="As requested (reference)"),
        AssumptionVariant(key="legacy", label="Legacy Stage 1 proxies (sun counted twice, ADR 0008)",
                          environment_overrides=dict(ENVIRONMENT_PRESETS[LEGACY_PRESET])),
        AssumptionVariant(key="shaded", label="Shaded surroundings (T_surround = T_air)",
                          environment_overrides={"mean_radiant_temperature_method": "equal_to_air"}),
        AssumptionVariant(key="canyon", label="Street-canyon proxy (sky view factor 0.3)",
                          environment_overrides={"sky_view_factor": 0.3}),
        AssumptionVariant(key="clear-sky", label="Clear-sky Swinbank sky temperature",
                          environment_overrides={"sky_temperature_method": "swinbank"}),
        AssumptionVariant(key="soil-k5", label="Weak ground-soil coupling (K = 5 W/(m²K))",
                          environment_overrides={"ground_soil_conductance_w_m2k": 5.0}),
        AssumptionVariant(key="soil-k40", label="Strong ground-soil coupling (K = 40 W/(m²K))",
                          environment_overrides={"ground_soil_conductance_w_m2k": 40.0}),
        AssumptionVariant(key="standing", label="Standing still (ISO 8996 light activity)",
                          person_overrides=_activity("standing")),
        AssumptionVariant(key="brisk-walk", label="Brisk walk, 5 km/h",
                          person_overrides=_activity("brisk_walk")),
        # Stage 22 (ADR 0022): the same study on another public reanalysis.
        AssumptionVariant(key="nasa-power", label="NASA POWER weather (MERRA-2 / CERES) instead of ERA5",
                          environment_overrides={"weather_source": "nasa_power"}),
        # Stage 27 (ADR 0027): CERES downwelling longwave sky boundary & high-altitude ISA pressure.
        AssumptionVariant(
            key="ceres-longwave",
            label="CERES downwelling longwave sky (NASA POWER reanalysis_longwave)",
            environment_overrides={
                "weather_source": "nasa_power",
                "sky_temperature_method": "reanalysis_longwave",
            },
        ),
        AssumptionVariant(
            key="elevation-pressure",
            label="High-altitude ISA barometric pressure scaling (convection & Lewis)",
            environment_overrides={"account_for_elevation_pressure": True},
        ),
        # Stage 28 (ADR 0028): dynamic solar-altitude f_p(beta) & ISO 9920 clothing pumping.
        AssumptionVariant(
            key="solar-altitude",
            label="Dynamic solar-altitude projected area factor f_p(beta) (ASHRAE 55 Table C-1)",
            environment_overrides={"account_for_solar_altitude": True},
        ),
        AssumptionVariant(
            key="clothing-pumping",
            label="ISO 9920 walking & wind clothing pumping reduction (I_cl & Re,cl)",
            environment_overrides={"account_for_clothing_pumping": True},
        ),
    )
}
DEFAULT_PRESET_KEYS: tuple[str, ...] = ("reference", "legacy", "shaded", "canyon", "standing")


class VariantPresetCatalog(BaseModel):
    presets: list[AssumptionVariant]
    default_keys: list[str]


# --- result ------------------------------------------------------------------

class VariantOutcome(BaseModel):
    key: str
    label: str
    optimization_id: str
    status: str
    verdict: str | None = None
    best_parameters: dict[str, float] = Field(default_factory=dict)
    best_objective: float | None = None
    best_feasible: bool | None = None
    best_material_demand: float | None = None
    best_metrics: EvaluationMetrics | None = None
    required_x: float | None = None
    required_y: float | None = None
    warning_count: int = 0
    environment_label: str
    parameter_fingerprint: str | None = None


class ParameterStability(BaseModel):
    name: str
    lower: float
    upper: float
    values: dict[str, float]
    minimum: float
    maximum: float
    relative_spread: float
    stable: bool
    effect_metric: str
    effect_signs: dict[str, int]  # sign of d(metric)/d(x) at each variant's optimum; 0 = flat
    direction: EffectDirection


class RequirementEnvelope(BaseModel):
    axis: Literal["x", "y"]
    variable: str
    demand_direction: DemandDirection
    per_variant: dict[str, float | None]
    envelope: float | None
    unreachable_in: list[str]


class CrossEvaluationCell(BaseModel):
    design: str
    variant: str
    feasible: bool
    objective_value: float | None
    regret: float | None  # (objective - best feasible objective under the variant) / metric scale
    constraint_violation: float | None
    metrics: EvaluationMetrics | None


class CrossEvaluation(BaseModel):
    objective_metric: str
    objective_scale: float
    designs: list[str]
    variants: list[str]
    design_parameters: dict[str, dict[str, float]]
    cells: list[CrossEvaluationCell]
    max_regret: dict[str, float | None]
    feasible_everywhere: dict[str, bool]
    worst_violation: dict[str, float | None]
    robust_design: str | None
    robust_basis: RobustBasis | None
    simulation_count: int = 0


class RobustnessResult(BaseModel):
    objective_metric: str
    objective_sense: str
    outcomes: list[VariantOutcome]
    completed_variant_count: int
    verdicts: dict[str, str]
    verdict_consistent: bool
    parameters: list[ParameterStability]
    requirements: list[RequirementEnvelope]
    cross_evaluation: CrossEvaluation | None
    conclusions: list[str]
    warnings: list[str]
    model_version: str
    elapsed_seconds: float


# --- API ---------------------------------------------------------------------

class RobustnessEstimate(BaseModel):
    variant_count: int
    optimizer_simulation_budget: int
    cross_evaluation_simulations: int
    total_simulation_budget: int
    weather_requests: int


class RobustnessChild(BaseModel):
    optimization_id: str
    variant_key: str | None
    label: str
    status: str
    stage: str
    progress: int
    evaluation_count: int
    verdict: str | None


class RobustnessStudyResponse(BaseModel):
    id: str
    name: str
    status: RobustnessStatus
    stage: str
    progress: int
    variant_count: int
    error_message: str | None
    created_at: datetime
    updated_at: datetime
    started_at: datetime | None
    completed_at: datetime | None
    cancel_requested_at: datetime | None


class RobustnessStudyDetail(RobustnessStudyResponse):
    request: RobustnessStudyCreate
    children: list[RobustnessChild]
    result: RobustnessResult | None


class RobustnessStudyListResponse(BaseModel):
    items: list[RobustnessStudyResponse]
    total: int
    limit: int
    offset: int