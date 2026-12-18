# Backend – 02_schemas

## Directory Structure
```text
backend/app/schemas/__init__.py
backend/app/schemas/activity.py
backend/app/schemas/assumption_variant.py
backend/app/schemas/atlas.py
backend/app/schemas/environment.py
backend/app/schemas/global_batch.py
backend/app/schemas/global_batch_diurnal.py
backend/app/schemas/global_batch_series.py
backend/app/schemas/job.py
backend/app/schemas/material.py
backend/app/schemas/ops.py
backend/app/schemas/optimization.py
backend/app/schemas/provenance.py
backend/app/schemas/robustness.py
backend/app/schemas/simulation.py
backend/app/schemas/simulation_comparison.py
backend/app/schemas/site.py
backend/app/schemas/surrogate.py
backend/app/schemas/weather.py
backend/app/schemas/weather_comparison.py
backend/app/schemas/weather_pipeline.py
```

---

## Source Code

### File: `backend/app/schemas/__init__.py`
```python

```

### File: `backend/app/schemas/activity.py`
```python
"""Activity presets and piecewise activity schedules (Stage 13, ADR 0012; Stage 32, ADR 0032)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

BodyPosition = Literal["standing", "sitting"]

ActivityName = Literal[
    "seated_rest",
    "standing",
    "slow_walk",
    "moderate_walk",
    "brisk_walk",
    "outdoor_labor",
    "jogging",
]

PhaseExposure = Literal["sun", "shade", "indoor"]
ScheduleTemplateName = Literal["commute_120", "outdoor_work_120"]

ISO_8996_WALKING = (
    "ISO 8996:2004, Annex B, walking on level even path (110/165/200 W/m^2 at "
    "2/4/5 km/h); 1 met = 58.15 W/m^2. Verify against the standard before publication."
)


class ActivityPreset(BaseModel):
    name: ActivityName
    label: str
    met: float
    walking_speed_m_s: float
    position: BodyPosition = "standing"
    reference: str


class ActivityPhase(BaseModel):
    """One contiguous segment of a piecewise activity & micro-environment schedule (Stage 32, ADR 0032)."""

    model_config = ConfigDict(extra="forbid")

    label: str | None = Field(default=None, max_length=60)
    duration_minutes: int = Field(ge=1, le=1440)
    met: float = Field(ge=0.7, le=10.0)
    walking_speed_m_s: float = Field(default=0.0, ge=0.0, le=2.5)
    position: BodyPosition = "standing"
    exposure: PhaseExposure = "sun"
    indoor_air_temperature_c: float = Field(default=26.0, ge=10.0, le=40.0)
    indoor_relative_humidity_percent: float = Field(default=50.0, ge=5.0, le=95.0)


class ScheduleTemplate(BaseModel):
    name: ScheduleTemplateName
    label: str
    description: str
    duration_minutes: int
    phases: list[ActivityPhase]


ACTIVITY_PRESETS: dict[str, ActivityPreset] = {
    preset.name: preset
    for preset in (
        ActivityPreset(
            name="seated_rest",
            label="Seated rest",
            met=1.0,
            walking_speed_m_s=0.0,
            position="sitting",
            reference="ISO 8996:2004, Annex B (seated, at rest, 58 W/m^2)",
        ),
        ActivityPreset(
            name="standing",
            label="Standing, light activity",
            met=1.4,
            walking_speed_m_s=0.0,
            position="standing",
            reference="ISO 8996:2004, Annex B (standing, light activity)",
        ),
        ActivityPreset(
            name="slow_walk",
            label="Slow walk, 2 km/h",
            met=1.9,
            walking_speed_m_s=0.56,
            position="standing",
            reference=ISO_8996_WALKING,
        ),
        ActivityPreset(
            name="moderate_walk",
            label="Moderate walk, 4 km/h",
            met=2.8,
            walking_speed_m_s=1.11,
            position="standing",
            reference=ISO_8996_WALKING,
        ),
        ActivityPreset(
            name="brisk_walk",
            label="Brisk walk, 5 km/h",
            met=3.4,
            walking_speed_m_s=1.39,
            position="standing",
            reference=ISO_8996_WALKING,
        ),
        ActivityPreset(
            name="outdoor_labor",
            label="Outdoor manual labor",
            met=4.0,
            walking_speed_m_s=0.5,
            position="standing",
            reference="ISO 8996:2004, Annex B (heavy occupational activity, ~235 W/m^2)",
        ),
        ActivityPreset(
            name="jogging",
            label="Jogging, 8 km/h",
            met=7.0,
            walking_speed_m_s=2.22,
            position="standing",
            reference="Ainsworth et al. 2011 Compendium of Physical Activities (running, 8 km/h)",
        ),
    )
}


SCHEDULE_TEMPLATES: dict[str, ScheduleTemplate] = {
    template.name: template
    for template in (
        ScheduleTemplate(
            name="commute_120",
            label="Urban Commute (120 min)",
            description="20 min sun walk -> 10 min shaded transit wait -> 30 min indoor transit -> 20 min sun walk -> 40 min indoor office",
            duration_minutes=120,
            phases=[
                ActivityPhase(
                    label="Walk to transit",
                    duration_minutes=20,
                    met=2.8,
                    walking_speed_m_s=1.11,
                    position="standing",
                    exposure="sun",
                ),
                ActivityPhase(
                    label="Wait in shade",
                    duration_minutes=10,
                    met=1.4,
                    walking_speed_m_s=0.0,
                    position="standing",
                    exposure="shade",
                ),
                ActivityPhase(
                    label="Indoor transit",
                    duration_minutes=30,
                    met=1.0,
                    walking_speed_m_s=0.0,
                    position="sitting",
                    exposure="indoor",
                    indoor_air_temperature_c=26.0,
                    indoor_relative_humidity_percent=50.0,
                ),
                ActivityPhase(
                    label="Walk outdoors",
                    duration_minutes=20,
                    met=2.8,
                    walking_speed_m_s=1.11,
                    position="standing",
                    exposure="sun",
                ),
                ActivityPhase(
                    label="Indoor office",
                    duration_minutes=40,
                    met=1.0,
                    walking_speed_m_s=0.0,
                    position="sitting",
                    exposure="indoor",
                    indoor_air_temperature_c=26.0,
                    indoor_relative_humidity_percent=50.0,
                ),
            ],
        ),
        ScheduleTemplate(
            name="outdoor_work_120",
            label="Outdoor Work-Rest Cycles (120 min)",
            description="Two 60-min occupational cycles: 50 min manual labor in sun + 10 min seated recovery in shade",
            duration_minutes=120,
            phases=[
                ActivityPhase(
                    label="Manual labor (Cycle 1)",
                    duration_minutes=50,
                    met=4.0,
                    walking_speed_m_s=0.5,
                    position="standing",
                    exposure="sun",
                ),
                ActivityPhase(
                    label="Shaded rest (Cycle 1)",
                    duration_minutes=10,
                    met=1.0,
                    walking_speed_m_s=0.0,
                    position="sitting",
                    exposure="shade",
                ),
                ActivityPhase(
                    label="Manual labor (Cycle 2)",
                    duration_minutes=50,
                    met=4.0,
                    walking_speed_m_s=0.5,
                    position="standing",
                    exposure="sun",
                ),
                ActivityPhase(
                    label="Shaded rest (Cycle 2)",
                    duration_minutes=10,
                    met=1.0,
                    walking_speed_m_s=0.0,
                    position="sitting",
                    exposure="shade",
                ),
            ],
        ),
    )
}

```

### File: `backend/app/schemas/assumption_variant.py`
```python
"""Shared assumption-variant override model for robustness studies and min-max robust optimization (Stage 17/33, ADR 0017/0033)."""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field, ValidationError

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import PersonInput

VARIANT_KEY_PATTERN = r"^[a-z0-9]+(?:[-_][a-z0-9]+)*$"
RESERVED_KEYS = frozenset({"baseline"})


class AssumptionVariant(BaseModel):
    key: str = Field(min_length=1, max_length=40, pattern=VARIANT_KEY_PATTERN)
    label: str = Field(min_length=1, max_length=120)
    environment_overrides: dict[str, Any] = Field(default_factory=dict)
    person_overrides: dict[str, Any] = Field(default_factory=dict)

    @property
    def is_reference(self) -> bool:
        return not self.environment_overrides and not self.person_overrides


def resolve_variant_context(
    base_environment: EnvironmentAssumptions,
    base_person: PersonInput,
    variant: AssumptionVariant,
) -> tuple[EnvironmentAssumptions, PersonInput]:
    """Return validated (EnvironmentAssumptions, PersonInput) with variant overrides applied."""
    unknown_person = sorted(set(variant.person_overrides) - set(PersonInput.model_fields))
    if unknown_person:
        raise ValueError(f"variant {variant.key}: unknown person fields {unknown_person}")
    try:
        environment = EnvironmentAssumptions(
            **{**base_environment.model_dump(), **variant.environment_overrides}
        )
        person = PersonInput(**{**base_person.model_dump(), **variant.person_overrides})
        return environment, person
    except ValidationError as error:
        first = error.errors()[0]
        location = ".".join(str(part) for part in first["loc"])
        raise ValueError(f"variant {variant.key}: {location}: {first['msg']}") from error

```

### File: `backend/app/schemas/atlas.py`
```python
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
```

### File: `backend/app/schemas/environment.py`
```python
"""Explicit rules for deriving boundary conditions that ERA5 does not provide
(Stage 2; Stage 5 ground albedo; Stage 11 physical sky and ground, ADR 0008).

Defaults reproduce the Stage 1 estimates exactly.

``mean_radiant_temperature`` in EnvironmentInput is used by the model only as
the longwave temperature of the NON-SKY part of the view. The legacy rule
``air_plus_solar_linear`` raises it with GHI although body shortwave is
computed explicitly since Stage 5, i.e. it counts the sun twice (ADR 0008).
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_serializer


MeanRadiantTemperatureMethod = Literal[
    "air_plus_solar_linear",   # legacy: T_air + min(cap, gain * GHI)
    "equal_to_air",            # shaded / indoor-like
    "ground_energy_balance",   # Stage 11: steady ground surface balance
]

SkyTemperatureMethod = Literal[
    "humidity_offset",       # T_sky = T_air - (base + range * (1 - RH))
    "fixed_offset",          # T_sky = T_air - fixed_offset
    "swinbank",              # T_sky[K] = 0.0552 * T_air[K]^1.5 (clear sky)
    "brutsaert_cloud",       # Stage 11: Brutsaert + cloud fraction
    "reanalysis_longwave",   # Stage 26: T_sky[K] = (L_down / sigma)^0.25 from reanalysis LW
]

RadiationTimeConvention = Literal[
    "instantaneous_linear",
    "preceding_hour_mean_step",
]

# Stage 34 (ADR 0034): steady algebraic ground balance vs Deardorff (1978) diurnal force-restore thermal inertia.
GroundModel = Literal["steady", "force_restore"]

# Stage 22 & 24 (ADR 0022, ADR 0024): public weather data source of the hourly boundary conditions.
WeatherSourceId = Literal["open_meteo_era5", "nasa_power", "open_meteo_forecast"]
DEFAULT_WEATHER_SOURCE: WeatherSourceId = "open_meteo_era5"
WEATHER_SOURCE_IDS: tuple[str, ...] = ("open_meteo_era5", "nasa_power", "open_meteo_forecast")
_SOURCE_LABEL = {
    "open_meteo_era5": "ERA5",
    "nasa_power": "NASA POWER",
    "open_meteo_forecast": "Open-Meteo Forecast NWP",
}
_SOURCE_SENTENCE = {
    "open_meteo_era5": (
        "Air temperature, relative humidity, 10 m wind speed and GHI are "
        "taken from ERA5 via Open-Meteo."
    ),
    "nasa_power": (
        "Air temperature, relative humidity, 10 m wind speed and GHI are "
        "taken from the NASA POWER hourly API (MERRA-2 meteorology, CERES radiation)."
    ),
    "open_meteo_forecast": (
        "Air temperature, relative humidity, 10 m wind speed and GHI are "
        "taken from the near-real-time Open-Meteo Forecast & Recent-Past NWP API."
    ),
}

_STAGE1 = {"source_type": "assumed", "reference": "Stage 1 prototype"}


class EnvironmentAssumptions(BaseModel):
    model_config = ConfigDict(extra="forbid")

    mean_radiant_temperature_method: MeanRadiantTemperatureMethod = Field(
        default="ground_energy_balance",
        json_schema_extra={"source_type": "assumed", "reference": "ADR 0008, ADR 0009"},
    )
    solar_mrt_gain_k_per_w_m2: float = Field(
        default=0.012, ge=0.0, le=0.05,
        description="MRT rise per W/m^2 of GHI (air_plus_solar_linear only)",
        json_schema_extra=_STAGE1,
    )
    solar_mrt_gain_cap_k: float = Field(
        default=15.0, ge=0.0, le=40.0,
        description="Upper bound of the solar MRT rise",
        json_schema_extra=_STAGE1,
    )

    sky_temperature_method: SkyTemperatureMethod = Field(
        default="brutsaert_cloud",
        json_schema_extra={"source_type": "assumed", "reference": "ADR 0008, ADR 0009"},
    )
    sky_offset_base_k: float = Field(
        default=5.0, ge=0.0, le=40.0,
        description="humidity_offset: depression at 100 % RH", json_schema_extra=_STAGE1,
    )
    sky_offset_humidity_range_k: float = Field(
        default=10.0, ge=0.0, le=40.0,
        description="humidity_offset: additional depression at 0 % RH", json_schema_extra=_STAGE1,
    )
    fixed_sky_offset_k: float = Field(
        default=15.0, ge=0.0, le=50.0,
        description="fixed_offset: T_air - T_sky", json_schema_extra=_STAGE1,
    )

    sky_view_factor: float = Field(
        default=0.5, ge=0.0, le=1.0,
        description="Fraction of the body's radiative view occupied by sky",
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Standing person on an open, unobstructed site",
        },
    )

    wind_speed_scaling_factor: float = Field(
        default=1.0, gt=0.0, le=1.5,
        description=(
            "Multiplier from ERA5 10 m wind to body-height wind. 1.0 keeps "
            "Stage 1 behaviour; ~0.67 approximates 1.1 m height via a "
            "logarithmic profile over open terrain."
        ),
        json_schema_extra=_STAGE1,
    )

    ground_albedo: float = Field(
        default=0.2, ge=0.0, le=1.0,
        description="Shortwave reflectance of the ground surface",
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Typical dry soil / urban pavement (0.15-0.25)",
        },
    )

    radiation_time_convention: RadiationTimeConvention = Field(
        default="instantaneous_linear",
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Open-Meteo hourly parameter definition (preceding hour mean)",
        },
    )

    # Stage 11 (ADR 0008), ground_energy_balance only.
    ground_emissivity: float = Field(
        default=0.95, ge=0.8, le=1.0,
        description="Longwave emissivity of the ground surface",
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Typical soil, asphalt and concrete (0.92-0.97)",
        },
    )
    ground_soil_conductance_w_m2k: float = Field(
        default=15.0, ge=2.0, le=200.0,
        description=(
            "Effective conductance between the ground surface and the ERA5 "
            "0-7 cm soil layer (k/d)"
        ),
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Order of magnitude for dry soil to pavement; not measured",
        },
    )

    # Stage 12 (ADR 0010). Used only by garments with a ground-facing emissivity.
    zone_view_separation: float = Field(
        default=0.5, ge=0.0, le=1.0,
        description=(
            "How strongly the sky-facing and ground-facing garment zones see different "
            "hemispheres: 0 = both see the body-average mix, 1 = perfect partition"
        ),
        json_schema_extra={
            "source_type": "assumed",
            "reference": "ADR 0010; idealised two-zone garment, not measured",
        },
    )

    # Stage 22 (ADR 0022). Omitted from serialisation when it equals the default, so
    # surrogate context hashes, parameter fingerprints and stored request hashes of
    # every ERA5 request stay byte-identical to Stage 21.
    weather_source: WeatherSourceId = Field(
        default=DEFAULT_WEATHER_SOURCE,
        description="Public weather data source of the hourly boundary conditions",
        json_schema_extra={"source_type": "assumed", "reference": "ADR 0022"},
    )

    # Stage 25 (ADR 0025). Optional hypobaric / high-altitude barometric correction
    # derived from city elevation via the ISA troposphere formula. Omitted when False
    # so default context hashes and parameter fingerprints remain byte-identical.
    account_for_elevation_pressure: bool = Field(
        default=False,
        description=(
            "Derive barometric pressure P(z) from site elevation and scale convective "
            "and evaporative heat transfer for high-altitude cities (Nishi & Gagge 1977)"
        ),
        json_schema_extra={"source_type": "literature", "reference": "Nishi & Gagge 1977; ADR 0025"},
    )

    # Stage 28 (ADR 0028). Opt-in dynamic solar-altitude projected area factor f_p(beta)
    # and ISO 9920 walking/wind clothing pumping reduction. Omitted when False so default
    # request hashes, parameter fingerprints, and stored surrogate hashes stay byte-identical.
    account_for_solar_altitude: bool = Field(
        default=False,
        description=(
            "Derive instantaneous solar altitude from site latitude, longitude and time to "
            "evaluate posture-dependent ASHRAE 55 Table C-1 projected area factor f_p(beta)"
        ),
        json_schema_extra={"source_type": "literature", "reference": "ASHRAE 55-2020 Appendix C; ADR 0028"},
    )
    account_for_clothing_pumping: bool = Field(
        default=False,
        description=(
            "Apply ISO 9920:2007 dynamic walking and wind pumping reduction to intrinsic "
            "clothing thermal insulation (I_cl) and evaporative resistance (Re,cl)"
        ),
        json_schema_extra={"source_type": "literature", "reference": "ISO 9920:2007 Annex C; ADR 0028"},
    )
    # Stage 34 (ADR 0034): optional diurnal force-restore ground thermal inertia and 2-D urban street-canyon H/W geometry.
    # Both are omitted when equal to their defaults ("steady" / None) so default hashes and trajectories stay byte-identical.
    ground_model: GroundModel = Field(
        default="steady",
        description=(
            "Ground surface temperature formulation when mean_radiant_temperature_method='ground_energy_balance': "
            "'steady' solves instantaneous flux equilibrium; 'force_restore' integrates Deardorff (1978) diurnal thermal inertia"
        ),
        json_schema_extra={"source_type": "literature", "reference": "Deardorff 1978; ADR 0034"},
    )
    urban_canyon_aspect_ratio: float | None = Field(
        default=None,
        ge=0.2,
        le=3.0,
        description=(
            "Optional symmetric street-canyon height-to-width ratio H/W (0.2-3.0, Oke 1987): "
            "reduces sky view factor, attenuates direct solar beam by canyon wall shading, and mixes wall radiant emission"
        ),
        json_schema_extra={"source_type": "literature", "reference": "Oke 1987; Masson 2000; ADR 0034"},
    )
    # Stage 36 (ADR 0036): optional short-gap linear interpolation threshold (0..3 missing hourly steps).
    # Omitted when 0 so default schema dumps, parameter fingerprints, and stored context hashes stay byte-identical.
    weather_gap_fill_hours: int = Field(
        default=0,
        ge=0,
        le=3,
        description=(
            "Maximum interior missing hourly steps (0-3) linearly interpolated before exposure-window validation; "
            "0 preserves strict no-interpolation gap rejection"
        ),
        json_schema_extra={"source_type": "assumed", "reference": "ADR 0036"},
    )

    @model_serializer(mode="wrap")
    def _omit_default_optional_assumptions(self, handler):
        data = handler(self)
        if isinstance(data, dict):
            if data.get("weather_source") == DEFAULT_WEATHER_SOURCE:
                data.pop("weather_source", None)
            if data.get("account_for_elevation_pressure") is False:
                data.pop("account_for_elevation_pressure", None)
            if data.get("account_for_solar_altitude") is False:
                data.pop("account_for_solar_altitude", None)
            if data.get("account_for_clothing_pumping") is False:
                data.pop("account_for_clothing_pumping", None)
            if data.get("ground_model") == "steady":
                data.pop("ground_model", None)
            if data.get("urban_canyon_aspect_ratio") is None:
                data.pop("urban_canyon_aspect_ratio", None)
            if data.get("weather_gap_fill_hours") == 0:
                data.pop("weather_gap_fill_hours", None)
        return data

    def describe(self) -> list[str]:
        """Human-readable summary written into ``environment_model_note``."""
        if self.mean_radiant_temperature_method == "air_plus_solar_linear":
            mrt = (
                f"T_mrt = T_air + min({self.solar_mrt_gain_cap_k} K, "
                f"{self.solar_mrt_gain_k_per_w_m2} K/(W/m^2) * GHI)"
            )
        elif self.mean_radiant_temperature_method == "ground_energy_balance":
            mrt = (
                "Non-sky surroundings = ground surface temperature from "
                "(1 - rho_g) GHI + eps_g sigma T_sky^4 = eps_g sigma T_g^4 "
                "+ h_g (T_g - T_air) + K (T_g - T_soil,0-7cm), "
                f"eps_g = {self.ground_emissivity}, "
                f"K = {self.ground_soil_conductance_w_m2k} W/(m^2 K)"
            )
        else:
            mrt = "T_mrt = T_air"

        if self.sky_temperature_method == "humidity_offset":
            sky = (
                f"T_sky = T_air - ({self.sky_offset_base_k} K + "
                f"{self.sky_offset_humidity_range_k} K * (1 - RH))"
            )
        elif self.sky_temperature_method == "fixed_offset":
            sky = f"T_sky = T_air - {self.fixed_sky_offset_k} K"
        elif self.sky_temperature_method == "brutsaert_cloud":
            sky = (
                "T_sky = eps_sky^0.25 T_air, eps_sky = c + (1 - c) * 1.24 "
                f"(e_a/T_air)^(1/7), c = {_SOURCE_LABEL[self.weather_source]} total cloud cover "
                "(Brutsaert 1975; Crawford & Duchon 1999 form)"
            )
        elif self.sky_temperature_method == "reanalysis_longwave":
            sky = (
                f"T_sky[K] = (L_down / sigma)^0.25 from {_SOURCE_LABEL[self.weather_source]} "
                "all-sky downwelling longwave irradiance (ADR 0026)"
            )
        else:
            sky = "T_sky[K] = 0.0552 * T_air[K]^1.5 (Swinbank 1963, clear sky)"

        if self.radiation_time_convention == "preceding_hour_mean_step":
            radiation = (
                "GHI/DNI/DHI are treated as preceding-hour means held constant "
                "over (t-1h, t] (energy-conserving)."
            )
        else:
            radiation = (
                "GHI/DNI/DHI hourly means are treated as instantaneous values at "
                "the stamped hour and interpolated linearly (approximation; "
                "shifts the solar profile by up to 30 min)."
            )

        label = _SOURCE_LABEL[self.weather_source]
        notes = [
            _SOURCE_SENTENCE[self.weather_source],
            mrt,
            sky,
            f"Sky view factor = {self.sky_view_factor}",
            f"Body-height wind = {self.wind_speed_scaling_factor} * {label} 10 m wind",
            "Direct normal and diffuse horizontal irradiance are taken from "
            f"{label}; the body-incident shortwave follows ASHRAE 55 Appendix C "
            "geometry (ADR 0006).",
            f"Ground albedo = {self.ground_albedo}",
            radiation,
            f"Zone view separation = {self.zone_view_separation} "
            "(two-zone garments only, ADR 0010)",
        ]
        if (self.weather_source == "nasa_power"
                and self.mean_radiant_temperature_method == "ground_energy_balance"):
            notes.append(
                "NASA POWER has no 0-7 cm soil layer: T_soil is the POWER earth skin "
                "temperature (TS), a proxy recorded in the weather source substitutions (ADR 0022)."
            )
        if (self.weather_source == "open_meteo_forecast"
                and self.mean_radiant_temperature_method == "ground_energy_balance"):
            notes.append(
                "Open-Meteo Forecast provides 0 cm surface soil temperature (soil_temperature_0cm) "
                "in place of ERA5 0-7 cm soil temperature, recorded in source substitutions (ADR 0024)."
            )
        if self.account_for_elevation_pressure:
            notes.append(
                "Elevation barometric pressure correction enabled: P(z) from the ISA troposphere "
                "formula scales convective heat transfer by (P/P0)^0.55 and evaporative mass "
                "transfer via LR(P) = LR0 * (P0/P) (Nishi & Gagge 1977, ADR 0025)."
            )
        if self.account_for_solar_altitude:
            notes.append(
                "Dynamic solar-altitude geometry enabled: direct-beam projected area factor f_p(beta) "
                "follows ASHRAE Standard 55-2020 Table C-1 from instantaneous site solar elevation (ADR 0028)."
            )
        if self.account_for_clothing_pumping:
            notes.append(
                "Clothing pumping enabled: walking speed and relative air motion dynamically reduce "
                "effective dry thermal insulation and evaporative resistance per ISO 9920:2007 (ADR 0028)."
            )
        if (
            self.ground_model == "force_restore"
            and self.mean_radiant_temperature_method == "ground_energy_balance"
        ):
            notes.append(
                "Force-restore ground thermal inertia enabled: dT_g/dt integrates net ground radiative-convective "
                "flux with diurnal restore rate omega = 2*pi/86400 s^-1 and pavement/soil thermal inertia "
                "P_g = 1500 J/(m^2 K s^0.5) (Deardorff 1978, ADR 0034)."
            )
        if self.urban_canyon_aspect_ratio is not None:
            notes.append(
                f"Urban street-canyon geometry enabled (H/W = {self.urban_canyon_aspect_ratio:g}): "
                "sky view factor scales by sqrt(1 + (H/W)^2) - H/W, direct solar beam is shaded by canyon walls, "
                "and non-sky longwave surroundings mix street floor and canyon wall temperatures (Oke 1987, ADR 0034)."
            )
        if self.weather_gap_fill_hours > 0:
            notes.append(
                f"Short-gap weather interpolation enabled: interior missing gaps up to {self.weather_gap_fill_hours} "
                "hourly step(s) are linearly interpolated and audited in quality notes (ADR 0036)."
            )
        return notes

EnvironmentPresetName = Literal["open_ground_physical", "legacy_stage1"]

# Overrides on top of the schema defaults. open_ground_physical IS the default.
ENVIRONMENT_PRESETS: dict[str, dict[str, object]] = {
    "open_ground_physical": {},
    "legacy_stage1": {
        "mean_radiant_temperature_method": "air_plus_solar_linear",
        "sky_temperature_method": "humidity_offset",
    },
}

LEGACY_PRESET: EnvironmentPresetName = "legacy_stage1"


def preset_assumptions(name: str) -> EnvironmentAssumptions:
    try:
        overrides = ENVIRONMENT_PRESETS[name]
    except KeyError as error:
        raise ValueError(
            f"Unknown environment preset '{name}'. Known: {sorted(ENVIRONMENT_PRESETS)}"
        ) from error
    return EnvironmentAssumptions(**overrides)
```

### File: `backend/app/schemas/global_batch.py`
```python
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
```

### File: `backend/app/schemas/global_batch_diurnal.py`
```python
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

```

### File: `backend/app/schemas/global_batch_series.py`
```python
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

```

### File: `backend/app/schemas/job.py`
```python
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.environment import DEFAULT_WEATHER_SOURCE
from app.schemas.simulation import (
    WeatherSimulationRequest,
)
from app.schemas.simulation_comparison import (
    MAX_COMPARED_SIMULATIONS,
    MIN_COMPARED_SIMULATIONS,
)


JobStatus = Literal[
    "queued",
    "running",
    "cancelling",
    "cancelled",
    "completed",
    "failed",
]

LeaseState = Literal["none", "live", "expired"]


class SimulationJobResponse(BaseModel):
    id: str
    celery_task_id: str | None
    status: JobStatus
    stage: str
    progress: int
    city_id: str

    summary: dict | None
    error_message: str | None

    created_at: datetime
    updated_at: datetime
    started_at: datetime | None
    completed_at: datetime | None
    # Stage 4. Set when the request referenced material library versions.
    control_material_version_id: str | None = None
    rc_material_version_id: str | None = None
    # Stage 9
    attempt: int = 0
    lease_owner: str | None = None
    lease_expires_at: datetime | None = None
    last_heartbeat_at: datetime | None = None
    lease_state: LeaseState = "none"
    # Stage 23 (ADR 0023): compact metadata hydrated from request_json for list & comparison views.
    start_time_local: datetime | None = None
    duration_minutes: int | None = None
    control_material_name: str | None = None
    rc_material_name: str | None = None
    weather_source: str = DEFAULT_WEATHER_SOURCE


class SimulationJobDetail(
    SimulationJobResponse
):
    request: WeatherSimulationRequest


class SimulationJobListResponse(BaseModel):
    items: list[SimulationJobResponse]
    total: int
    limit: int
    offset: int


class BatchSimulationCreate(BaseModel):
    """Coordinated multi-city, multi-season, or multi-material transient run submission (Stage 24)."""

    requests: list[WeatherSimulationRequest] = Field(
        min_length=MIN_COMPARED_SIMULATIONS,
        max_length=MAX_COMPARED_SIMULATIONS,
    )


class BatchSimulationSubmitted(BaseModel):
    jobs: list[SimulationJobResponse]
    compare_ids: list[str]

```

### File: `backend/app/schemas/material.py`
```python
from datetime import datetime
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
    model_validator,
)

from app.schemas.provenance import (
    ParameterSource,
    validate_parameter_source_keys,
)

_NON_NULLABLE_UPDATE_FIELDS = frozenset({"name", "is_archived"})

MaterialMode = Literal[
    "ordinary",
    "opaque_emitter",
    "infrared_transparent",
    "hybrid",
]

SpectrumType = Literal[
    "solar_reflectance",
    "solar_transmittance",
    "mir_emissivity",
    "mir_transmittance",
]

SolarSpectrumType = Literal[
    "solar_reflectance",
    "solar_transmittance",
]


class MaterialVersionCreate(BaseModel):
    mode: MaterialMode = "opaque_emitter"

    clothing_insulation_clo: float = Field(
        default=0.5,
        ge=0,
        le=5,
    )

    evaporative_resistance_m2pa_w: float | None = Field(
        default=None,
        ge=0,
        le=1000,
    )

    clothing_area_factor: float | None = Field(default=None, ge=1.0, le=2.0)

    solar_reflectance: float = Field(
        default=0.5,
        ge=0,
        le=1,
    )

    solar_transmittance: float = Field(
        default=0,
        ge=0,
        le=1,
    )

    infrared_emissivity: float = Field(
        default=0.9,
        ge=0,
        le=1,
    )

    infrared_emissivity_window: float | None = Field(default=None, ge=0, le=1)

    infrared_emissivity_ground_facing: float | None = Field(default=None, ge=0, le=1)

    infrared_transmittance: float = Field(
        default=0,
        ge=0,
        le=1,
    )

    projected_solar_area_factor: float = Field(
        default=0.25,
        ge=0,
        le=1,
    )

    absorbed_solar_to_body_fraction: float = Field(
        default=0.35,
        ge=0,
        le=1,
        description=(
            "DEPRECATED since Stage 5 (ADR 0005): ignored by the physics. "
            "Kept so stored requests and library versions keep loading."
        ),
    )

    areal_density_g_m2: float | None = Field(
        default=None,
        ge=0,
    )

    specific_heat_j_kgk: float | None = Field(
        default=None,
        ge=0,
    )

    source_type: str = Field(
        default="manual",
        max_length=50,
    )

    source_reference: str | None = None
    notes: str | None = None
    parameter_sources: dict[str, ParameterSource] | None = None
    copy_spectra_from_version_id: str | None = Field(
        default=None,
        description="Optional source MaterialVersion id on the same material whose spectra should be copied onto the new version.",
    )

    @model_validator(mode="after")
    def validate_version(self):
        if self.solar_reflectance + self.solar_transmittance > 1.0 + 1e-6:
            raise ValueError(
                "solar_reflectance + solar_transmittance cannot be greater than 1"
            )
        if self.infrared_emissivity + self.infrared_transmittance > 1.0 + 1e-6:
            raise ValueError(
                "infrared_emissivity + infrared_transmittance cannot be greater than 1"
            )
        if self.infrared_emissivity_window is not None:
            from app.schemas.simulation import _check_spectral_emissivity

            _check_spectral_emissivity(
                self.infrared_emissivity,
                self.infrared_emissivity_window,
                self.infrared_transmittance,
            )
        ground = self.infrared_emissivity_ground_facing
        if ground is not None and ground + self.infrared_transmittance > 1.0 + 1e-6:
            raise ValueError(
                "infrared_emissivity_ground_facing + infrared_transmittance cannot be greater than 1"
            )
        validate_parameter_source_keys(self.parameter_sources)
        return self


class InitialSpectrumPayload(BaseModel):
    """Pre-parsed spectrum curve attached directly when creating Version 1 (Stage 28, ADR 0028)."""

    spectrum_type: SpectrumType
    points: list["SpectrumPoint"] = Field(min_length=2)
    minimum_wavelength_um: float
    maximum_wavelength_um: float
    original_filename: str = Field(min_length=1, max_length=255)
    file_checksum_sha256: str = Field(min_length=64, max_length=64)


class MaterialCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=200,
    )

    slug: str = Field(
        min_length=1,
        max_length=200,
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$",
    )

    description: str | None = None
    institution: str | None = None

    initial_version: MaterialVersionCreate
    initial_spectra: list[InitialSpectrumPayload] | None = None


class MaterialUpdate(BaseModel):
    """PATCH /materials/{id}: metadata only.

    * Omitted keys are left unchanged; ``description``/``institution`` may be
      cleared with null or "".
    * ``slug`` is immutable (it is the stable identifier); physical values live
      in immutable versions -> POST /materials/{id}/versions.
    """

    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    institution: str | None = Field(default=None, max_length=255)
    is_archived: bool | None = None

    @field_validator("name", mode="before")
    @classmethod
    def _strip_name(cls, value):
        return value.strip() if isinstance(value, str) else value

    @field_validator("description", "institution", mode="before")
    @classmethod
    def _blank_to_none(cls, value):
        if isinstance(value, str):
            return value.strip() or None
        return value

    @model_validator(mode="after")
    def _reject_null_for_required(self) -> "MaterialUpdate":
        for field in self.model_fields_set & _NON_NULLABLE_UPDATE_FIELDS:
            if getattr(self, field) is None:
                raise ValueError(f"'{field}' cannot be null")
        return self


class SpectrumSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    spectrum_type: str
    wavelength_unit: str
    point_count: int
    minimum_wavelength_um: float
    maximum_wavelength_um: float
    original_filename: str
    file_checksum_sha256: str
    created_at: datetime


class MaterialVersionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: str
    material_id: str
    version_number: int
    mode: str

    clothing_insulation_clo: float
    evaporative_resistance_m2pa_w: float | None

    solar_reflectance: float
    solar_transmittance: float
    infrared_emissivity: float
    infrared_transmittance: float
    infrared_emissivity_ground_facing: float | None = None

    projected_solar_area_factor: float
    absorbed_solar_to_body_fraction: float

    areal_density_g_m2: float | None
    specific_heat_j_kgk: float | None

    source_type: str
    source_reference: str | None
    notes: str | None

    clothing_area_factor: float | None = None

    created_at: datetime
    spectra: list[SpectrumSummary] = []
    parameter_sources: dict[str, ParameterSource] | None = Field(
        default=None,
        validation_alias="parameter_sources_json",
    )
    infrared_emissivity_window: float | None = None


class MaterialResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    slug: str
    description: str | None
    institution: str | None
    is_archived: bool
    created_at: datetime
    updated_at: datetime

    versions: list[MaterialVersionResponse]


class MaterialListItem(BaseModel):
    id: str
    name: str
    slug: str
    institution: str | None
    is_archived: bool
    latest_version_number: int | None
    created_at: datetime
    # Stage 24 (ADR 0024): optical summary of the latest version for tabular browsing.
    latest_mode: str | None = None
    clothing_insulation_clo: float | None = None
    solar_reflectance: float | None = None
    infrared_emissivity: float | None = None
    infrared_emissivity_window: float | None = None
    infrared_transmittance: float | None = None


class MaterialListResponse(BaseModel):
    items: list[MaterialListItem]
    total: int
    limit: int
    offset: int


class SpectrumPoint(BaseModel):
    wavelength_um: float
    value: float


class SpectrumResponse(BaseModel):
    summary: SpectrumSummary
    points: list[SpectrumPoint]


class MaterialVersionListItem(BaseModel):
    """Flat row for version pickers: one line per material version."""

    id: str
    material_id: str
    material_name: str
    material_slug: str
    version_number: int
    mode: str

    clothing_insulation_clo: float
    evaporative_resistance_m2pa_w: float | None
    clothing_area_factor: float | None
    solar_reflectance: float
    solar_transmittance: float
    infrared_emissivity: float
    infrared_transmittance: float
    infrared_emissivity_ground_facing: float | None = None

    source_type: str
    is_archived: bool
    created_at: datetime
    infrared_emissivity_window: float | None = None


class MaterialVersionListResponse(BaseModel):
    items: list[MaterialVersionListItem]
    total: int
    limit: int
    offset: int


class SpectrumBandSummary(BaseModel):
    """Planck-weighted band averages of one IR spectrum (Stage 10)."""

    spectrum_type: str
    temperature_k: float
    window_lower_um: float
    window_upper_um: float
    measured_lower_um: float
    measured_upper_um: float
    window_average: float | None
    window_coverage: float            # share of the window's blackbody emission covered
    broadband_average: float | None   # over the measured range
    broadband_coverage: float         # share of total blackbody emission covered
    outside_window_average: float | None


class SolarSpectrumBandSummary(BaseModel):
    """ASTM G173-03 AM1.5 Global Tilt weighted averages of a solar spectrum (Stage 23, ADR 0023)."""

    spectrum_type: SolarSpectrumType
    reference_spectrum: str
    solar_lower_um: float
    solar_upper_um: float
    measured_lower_um: float
    measured_upper_um: float
    solar_weighted_average: float | None
    solar_coverage: float
    uv_average: float | None
    uv_coverage: float
    visible_average: float | None
    visible_coverage: float
    nir_average: float | None
    nir_coverage: float
    usable_for_version: bool


class SpectralOpticalDerivation(BaseModel):
    """Combined Solar (ASTM G173-03) and MIR (Planck) optical derivation for a version (Stage 23)."""

    material_version_id: str
    version_number: int
    temperature_k: float
    minimum_solar_coverage: float
    minimum_ir_window_coverage: float
    solar_reflectance_summary: SolarSpectrumBandSummary | None = None
    solar_transmittance_summary: SolarSpectrumBandSummary | None = None
    mir_emissivity_summary: SpectrumBandSummary | None = None
    mir_transmittance_summary: SpectrumBandSummary | None = None
    derived_fields: dict[str, float] = Field(default_factory=dict)
    derived_provenance: dict[str, ParameterSource] = Field(default_factory=dict)
    usable: bool = False
    warnings: list[str] = Field(default_factory=list)


class StandaloneSpectralDerivationResponse(BaseModel):
    """Stateless preview derivation from uploaded CSV spectra before saving Version 1 (Stage 28, ADR 0028)."""

    derivation: SpectralOpticalDerivation
    spectra: list[InitialSpectrumPayload] = Field(default_factory=list)


MaterialPresetCategory = Literal["baseline", "radiative_cooling"]


class MaterialPresetItem(BaseModel):
    """Curated literature textile preset (Stage 24, ADR 0024)."""

    slug: str
    name: str
    category: MaterialPresetCategory
    institution: str
    citation: str
    description: str
    initial_version: MaterialVersionCreate


class MaterialPresetSeedResponse(BaseModel):
    """Outcome of POST /api/v1/materials/seed-presets."""

    created_count: int
    existing_count: int
    created_slugs: list[str]
    existing_slugs: list[str]
    items: list[MaterialListItem]

```

### File: `backend/app/schemas/ops.py`
```python
"""Operational health and maintenance schemas (Stages 8 & 37)."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class WorkerStatus(BaseModel):
    name: str
    active_task_count: int
    reserved_task_count: int


class LeaseSummary(BaseModel):
    running_cities: int
    queued_cities: int
    live_leases: int
    expired_leases: int
    running_batches: int
    cancelling_batches: int


class OpsStatusResponse(BaseModel):
    checked_at: datetime
    broker_reachable: bool
    worker_count: int
    workers: list[WorkerStatus] = Field(default_factory=list)
    leases: LeaseSummary
    lease_ttl_seconds: int
    heartbeat_interval_seconds: int
    reaper_interval_seconds: int
    # Upper bound on time-to-recovery after a hard worker kill.
    worst_case_recovery_seconds: int
    # Stage 37 (ADR 0037): Whether optional API_ACCESS_TOKEN enforcement is active.
    auth_enabled: bool = False


class StaleCancellationRecoveryItem(BaseModel):
    kind: Literal["global_batch", "simulation_job"]
    id: str
    previous_status: str
    target_status: str
    age_minutes: float
    transitioned_city_count: int = 0


class StaleCancellationRecoveryResponse(BaseModel):
    checked_at: datetime
    older_than_minutes: int
    dry_run: bool
    recovered_batch_ids: list[str] = Field(default_factory=list)
    recovered_job_ids: list[str] = Field(default_factory=list)
    transitioned_city_count: int = 0
    skipped_live_lease_batch_ids: list[str] = Field(default_factory=list)
    skipped_live_lease_job_ids: list[str] = Field(default_factory=list)
    items: list[StaleCancellationRecoveryItem] = Field(default_factory=list)

```

### File: `backend/app/schemas/optimization.py`
```python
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
```

### File: `backend/app/schemas/provenance.py`
```python
"""Provenance types shared by material inputs, the model parameter registry
and simulation responses (Stage 2), plus the material field manifest (Stage 4).
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


SourceType = Literal[
    "measured",      # measured on the actual sample
    "manufacturer",  # datasheet value
    "literature",    # published value, reference required
    "standard",      # ISO / ASHRAE / CODATA
    "derived",       # computed from other inputs by this platform
    "assumed",       # engineering assumption without measurement
    "manual",        # legacy default of the materials API
]

# Every MaterialInput field that enters the physics. Order is the display
# order used by the field manifest and by conflict reports.
MATERIAL_PHYSICAL_FIELD_ORDER: tuple[str, ...] = (
    "clothing_insulation_clo",
    "evaporative_resistance_m2pa_w",
    "clothing_area_factor",
    "solar_reflectance",
    "solar_transmittance",
    "infrared_emissivity",
    "infrared_emissivity_window",   # Stage 10
    "infrared_emissivity_ground_facing",   # Stage 12
    "infrared_transmittance",
    "projected_solar_area_factor",
)

MATERIAL_PHYSICAL_FIELDS = frozenset(MATERIAL_PHYSICAL_FIELD_ORDER)

# Kept in the schema and the database for backward compatibility, but no longer
# read by the physics (Stage 5, ADR 0005). Accepted in parameter_sources so
# stored versions keep loading; never verified against a library version and
# never listed in the field manifest.
MATERIAL_DEPRECATED_FIELDS = frozenset({"absorbed_solar_to_body_fraction"})
# Stage 36 (ADR 0036): optional simulation/diagnostic extensions excluded from
# MATERIAL_PHYSICAL_FIELD_ORDER so existing library versions and surrogate hashes stay invariant.
MATERIAL_OPTIONAL_EXTENSION_FIELDS = frozenset(
    {"clothing_heat_capacity_j_m2k", "ultraviolet_transmittance"}
)


def validate_parameter_source_keys(
    sources: Mapping[str, object] | None,
) -> None:
    if not sources:
        return

    unknown = (
        set(sources)
        - MATERIAL_PHYSICAL_FIELDS
        - MATERIAL_DEPRECATED_FIELDS
        - MATERIAL_OPTIONAL_EXTENSION_FIELDS
    )

    if unknown:
        raise ValueError(
            "parameter_sources refers to unknown material fields: "
            + ", ".join(sorted(unknown))
        )


class ParameterSource(BaseModel):
    """Provenance of one numeric input."""

    model_config = ConfigDict(extra="forbid")

    source_type: SourceType = "assumed"
    reference: str | None = Field(default=None, max_length=500)
    note: str | None = Field(default=None, max_length=1000)


class ModelParameter(BaseModel):
    """A physical constant used by the thermal model."""

    model_config = ConfigDict(frozen=True)

    name: str
    value: float
    unit: str
    description: str
    source_type: SourceType
    reference: str
    note: str | None = None


class ModelMetadata(BaseModel):
    """Written into every simulation response for traceability."""

    parameter_set_version: str
    parameter_set_sha256: str


class ModelParameterManifest(ModelMetadata):
    parameters: list[ModelParameter]


class MaterialFieldDescriptor(BaseModel):
    """Machine-readable description of one physical material field (Stage 4).

    Generated from ``MaterialInput`` so that the frontend can render forms and
    provenance editors without duplicating bounds, units or defaults.
    """

    model_config = ConfigDict(frozen=True)

    name: str
    unit: str
    description: str
    minimum: float | None
    maximum: float | None
    default: float | None
    nullable: bool
    derived_when_null: str | None = None


class MaterialFieldManifest(ModelMetadata):
    source_types: list[SourceType]
    fields: list[MaterialFieldDescriptor]
```

### File: `backend/app/schemas/robustness.py`
```python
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
from app.schemas.assumption_variant import (
    RESERVED_KEYS,
    VARIANT_KEY_PATTERN,
    AssumptionVariant,
    resolve_variant_context,
)
from app.schemas.environment import ENVIRONMENT_PRESETS, LEGACY_PRESET
from app.schemas.optimization import DemandDirection, EvaluationMetrics, OptimizationCreate

RobustnessStatus = Literal[
    "running", "cancelling", "finalizing", "completed", "partial_completed", "failed", "cancelled",
]
EffectDirection = Literal["consistent", "mixed", "flat"]
RobustBasis = Literal["feasible_everywhere", "least_violation"]

MIN_VARIANTS = 2
MAX_VARIANTS = 8


def apply_variant(base: OptimizationCreate, variant: AssumptionVariant) -> OptimizationCreate:
    """Validated child request. Raises ValueError for unknown or invalid overrides."""
    environment, person = resolve_variant_context(
        base.environment_assumptions,
        base.person,
        variant,
    )
    try:
        payload = base.model_dump(mode="json")
        payload.pop("assumption_variants", None)
        payload.pop("assumption_aggregation", None)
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
        # Stage 34 (ADR 0034): Deardorff force-restore ground thermal inertia & Oke 2-D urban street canyons.
        AssumptionVariant(
            key="force-restore-ground",
            label="Deardorff force-restore diurnal ground thermal inertia (afternoon lag)",
            environment_overrides={"ground_model": "force_restore"},
        ),
        AssumptionVariant(
            key="urban-canyon-hw1",
            label="Urban street canyon H/W = 1.0 (Oke sky view & direct-beam wall shading)",
            environment_overrides={"urban_canyon_aspect_ratio": 1.0},
        ),
        AssumptionVariant(
            key="urban-canyon-hw2",
            label="Deep urban street canyon H/W = 2.0 (strong sky obstruction & wall shading)",
            environment_overrides={"urban_canyon_aspect_ratio": 2.0},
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
```

### File: `backend/app/schemas/simulation.py`
```python
from pydantic import BaseModel, Field, model_serializer, model_validator

from datetime import datetime

from app.schemas.activity import ActivityPhase, BodyPosition
from app.schemas.weather import WeatherTimeSeries

from app.schemas.environment import EnvironmentAssumptions

from app.schemas.provenance import (  # replace the existing provenance import
    MATERIAL_PHYSICAL_FIELD_ORDER,
    MATERIAL_PHYSICAL_FIELDS,
    ModelMetadata,
    ParameterSource,
    validate_parameter_source_keys,
)

__all__ = [
    "MATERIAL_PHYSICAL_FIELDS",
    "MATERIAL_PHYSICAL_FIELD_ORDER",
    "BodyPosition",
    "validate_schedule_duration",
]  # re-export

from typing import Literal

class EnvironmentInput(BaseModel):
    air_temperature_c: float = Field(default=38.0, ge=-90, le=70)
    mean_radiant_temperature_c: float = Field(default=45.0, ge=-100, le=150)
    sky_temperature_c: float | None = Field(default=None, ge=-140, le=70)
    relative_humidity_percent: float = Field(default=40.0, ge=0, le=100)
    wind_speed_m_s: float = Field(default=1.5, ge=0, le=60)
    solar_radiation_w_m2: float = Field(
        default=800.0, ge=0, le=1500,
        description="Global horizontal irradiance (GHI)",
    )
    sky_view_factor: float = Field(default=0.5, ge=0, le=1)
    
    # Stage 5 (ADR 0006). Optional beam/diffuse split; supply both or neither.
    direct_normal_irradiance_w_m2: float | None = Field(
        default=None, ge=0, le=1500,
        description="Direct normal irradiance (DNI) on a plane facing the sun",
    )
    diffuse_horizontal_irradiance_w_m2: float | None = Field(
        default=None, ge=0, le=1500,
        description="Diffuse horizontal irradiance (DHI) from the sky vault",
    )
    ground_albedo: float = Field(
        default=0.2, ge=0, le=1,
        description="Shortwave reflectance of the ground (reflected-diffuse term)",
    )
    # Stage 12 (ADR 0010).
    zone_view_separation: float = Field(
        default=0.5, ge=0, le=1,
        description="Hemisphere separation of the two garment zones (two-zone garments only)",
    )
    # Stage 25 (ADR 0025). Optional barometric pressure in Pa for high-altitude sites.
    # None preserves sea-level standard pressure (101325 Pa) with bit-identical trajectories.
    atmospheric_pressure_pa: float | None = Field(
        default=None, ge=30000.0, le=110000.0,
        description="Barometric pressure in Pa (None = 101325 Pa sea-level standard atmosphere)",
    )
    # Stage 28 (ADR 0028). Optional solar elevation angle [deg] and ISO 9920 clothing pumping flag.
    solar_altitude_deg: float | None = Field(
        default=None, ge=-90.0, le=90.0,
        description="Instantaneous solar altitude angle [deg] for ASHRAE 55 Table C-1 f_p(beta)",
    )
    account_for_clothing_pumping: bool = Field(
        default=False,
        description="Apply ISO 9920:2007 dynamic walking/wind pumping reduction to I_cl and Re,cl",
    )
    
    @model_validator(mode="after")
    def validate_solar_split(self):
        has_dni = self.direct_normal_irradiance_w_m2 is not None
        has_dhi = self.diffuse_horizontal_irradiance_w_m2 is not None

        if has_dni != has_dhi:
            raise ValueError(
                "direct_normal_irradiance_w_m2 and "
                "diffuse_horizontal_irradiance_w_m2 must be supplied together"
            )

        return self

    @property
    def has_solar_split(self) -> bool:
        return self.direct_normal_irradiance_w_m2 is not None

class PersonInput(BaseModel):
    met: float = Field(default=2.6, ge=0.7, le=10)
    body_surface_area_m2: float = Field(default=1.8, ge=1.0, le=3.0)
    body_mass_kg: float = Field(default=70.0, ge=30.0, le=200.0)
    initial_core_temperature_c: float = Field(default=36.8, ge=34, le=40)
    initial_skin_temperature_c: float = Field(default=33.7, ge=20, le=40)

    # Stage 5 (ADR 0006). Selects A_r/A_D for longwave and diffuse shortwave.
    position: BodyPosition = Field(
        default="standing",
        description="Posture; selects the effective radiation area ratio",
    )
    # Stage 13 (ADR 0012). Combined with ambient wind into the relative air speed.
    walking_speed_m_s: float = Field(
        default=0.0, ge=0.0, le=2.5,
        description="Walking speed over the ground; 0 = stationary",
    )
    # Stage 32 (ADR 0032). Optional piecewise activity & micro-environment schedule.
    # Omitted from JSON serialisation when None so stored request/context hashes stay byte-identical.
    activity_schedule: list[ActivityPhase] | None = Field(
        default=None,
        min_length=1,
        max_length=12,
        description="Optional piecewise activity and exposure phases whose total duration equals duration_minutes",
    )

    @model_serializer(mode="wrap")
    def _omit_default_optional_person_fields(self, handler):
        data = handler(self)
        if isinstance(data, dict) and data.get("activity_schedule") is None:
            data.pop("activity_schedule", None)
        return data


def validate_schedule_duration(person: PersonInput, duration_minutes: int) -> None:
    """Ensure person.activity_schedule sums exactly to duration_minutes when provided."""
    if not person.activity_schedule:
        return
    total = sum(int(phase.duration_minutes) for phase in person.activity_schedule)
    if total != int(duration_minutes):
        raise ValueError(
            f"activity_schedule total duration ({total} min) must equal duration_minutes ({duration_minutes} min)"
        )

def _check_spectral_emissivity(broadband: float, window: float, transmittance: float) -> None:
    from app.services.planck import outside_window_emissivity  # lazy: avoid layering cycle

    if window + transmittance > 1.0 + 1e-6:
        raise ValueError(
            "infrared_emissivity_window + infrared_transmittance cannot be greater than 1"
        )
    outside = outside_window_emissivity(broadband, window)
    if outside < -1e-6 or outside + transmittance > 1.0 + 1e-6:
        raise ValueError(
            "infrared_emissivity and infrared_emissivity_window imply an "
            f"out-of-window emissivity of {outside:.3f}, outside "
            "[0, 1 - infrared_transmittance]"
        )
class MaterialInput(BaseModel):
    """Garment parameters for one scenario.

    ``material_version_id`` links the input to an immutable material library
    version. When it is set, the API resolves it (Stage 4, PR-4):
    * physical fields that are omitted are filled from the stored version;
    * physical fields that are supplied must equal the stored version,
      otherwise the request is rejected with MATERIAL_PARAMETER_CONFLICT;
    * provenance fields are filled from the stored version when omitted.
    """

    name: str = Field(min_length=1, max_length=100)

    clothing_insulation_clo: float = Field(
        default=0.5, ge=0, le=5,
        description="Intrinsic dry thermal insulation of the garment",
        json_schema_extra={"unit": "clo"},
    )

    # Stage 2. Intrinsic clothing evaporative resistance Re,cl.
    evaporative_resistance_m2pa_w: float | None = Field(
        default=None, ge=0, le=1000,
        description="Intrinsic evaporative resistance Re,cl of the garment",
        json_schema_extra={
            "unit": "m^2 Pa/W",
            "derived_when_null": "R_cl / (LR * i_cl)",
        },
    )

    # Stage 3. Measured clothing area factor f_cl.
    clothing_area_factor: float | None = Field(
        default=None, ge=1.0, le=2.0,
        description="Clothing area factor f_cl = A_cl / A_D",
        json_schema_extra={
            "unit": "-",
            "derived_when_null": "1 + clothing_area_factor_slope * clo",
        },
    )

    solar_reflectance: float = Field(
        default=0.5, ge=0, le=1,
        description="Hemispherical solar reflectance (0.3-2.5 um)",
        json_schema_extra={"unit": "-"},
    )
    solar_transmittance: float = Field(
        default=0, ge=0, le=1,
        description="Hemispherical solar transmittance (0.3-2.5 um)",
        json_schema_extra={"unit": "-"},
    )
    infrared_emissivity: float = Field(
        default=0.9, ge=0, le=1,
        description=(
            "Broadband longwave emissivity of the outer surface "
            "(Planck-weighted at emissivity_reference_temperature)"
        ),
        json_schema_extra={"unit": "-"},
    )

    # Stage 10 (ADR 0007). Emissivity inside the atmospheric window.
    infrared_emissivity_window: float | None = Field(
        default=None, ge=0, le=1,
        description="Longwave emissivity averaged over the atmospheric window (8-13 um)",
        json_schema_extra={
            "unit": "-",
            "derived_when_null": "gray emitter: equals infrared_emissivity",
        },
    )

    # Stage 12 (ADR 0010). Gray emissivity of the ground-facing garment zone.
    infrared_emissivity_ground_facing: float | None = Field(
        default=None, ge=0, le=1,
        description="Longwave emissivity of the garment zone facing the ground and surroundings",
        json_schema_extra={
            "unit": "-",
            "derived_when_null": "uniform garment: same longwave optics on every zone",
        },
    )
    
    # Stage 2. Longwave transmittance of the textile (IR-transparent designs).
    infrared_transmittance: float = Field(
        default=0.0, ge=0, le=1,
        description="Longwave transmittance of the textile (8-13 um)",
        json_schema_extra={"unit": "-"},
    )

    projected_solar_area_factor: float = Field(
        default=0.25, ge=0, le=1,
        description="Projected area factor A_p / A_D for direct solar radiation",
        json_schema_extra={"unit": "-"},
    )
    absorbed_solar_to_body_fraction: float = Field(
        default=0.35, ge=0, le=1,
        description=(
            "DEPRECATED since Stage 5 (ADR 0005): ignored by the physics. "
            "Kept so stored requests and library versions keep loading."
        ),
        json_schema_extra={"unit": "-", "deprecated": True},
    )

    # Provenance (no effect on the physics).
    material_version_id: str | None = Field(
        default=None,
        description="Material library version this input was taken from",
    )
    source_type: str | None = Field(default=None, max_length=50)
    source_reference: str | None = None
    # Stage 2. Per-parameter provenance keyed by field name.
    parameter_sources: dict[str, ParameterSource] | None = None
    # Stage 36 (ADR 0036). Optional lumped clothing heat capacity C_cl [J/(m^2 K) of DuBois area]
    # and UV-band transmittance tau_uv. Omitted when None so stored request/context hashes stay byte-identical.
    clothing_heat_capacity_j_m2k: float | None = Field(
        default=None,
        ge=0.0,
        le=20000.0,
        description=(
            "Optional lumped clothing heat capacity C_cl per unit DuBois body area [J/(m^2 K)]. "
            "When > 0 on clothed scenarios, integrates transient clothing surface temperature as a 3rd ODE state."
        ),
        json_schema_extra={"unit": "J/(m^2 K)"},
    )
    ultraviolet_transmittance: float | None = Field(
        default=None,
        ge=0.0,
        le=1.0,
        description=(
            "Optional ultraviolet (290-400 nm) transmittance tau_uv for erythemally weighted UV/UPF diagnostics. "
            "Defaults to solar_transmittance when None."
        ),
        json_schema_extra={"unit": "-"},
    )

    @model_serializer(mode="wrap")
    def _omit_default_optional_material_fields(self, handler):
        data = handler(self)
        if isinstance(data, dict):
            if data.get("clothing_heat_capacity_j_m2k") is None:
                data.pop("clothing_heat_capacity_j_m2k", None)
            if data.get("ultraviolet_transmittance") is None:
                data.pop("ultraviolet_transmittance", None)
        return data

    @model_validator(mode="after")
    def validate_optical_properties(self):
        if self.solar_reflectance + self.solar_transmittance > 1.0 + 1e-6:
            raise ValueError(
                "solar_reflectance + solar_transmittance cannot be greater than 1"
            )

        if self.infrared_emissivity + self.infrared_transmittance > 1.0 + 1e-6:
            raise ValueError(
                "infrared_emissivity + infrared_transmittance cannot be greater than 1"
            )
        if self.infrared_emissivity_window is not None:
            _check_spectral_emissivity(
                self.infrared_emissivity,
                self.infrared_emissivity_window,
                self.infrared_transmittance,
            )
            
        ground = self.infrared_emissivity_ground_facing
        if ground is not None and ground + self.infrared_transmittance > 1.0 + 1e-6:
            raise ValueError(
                "infrared_emissivity_ground_facing + infrared_transmittance cannot be greater than 1"
            )
            
        validate_parameter_source_keys(self.parameter_sources)

        return self


class SimulationRequest(BaseModel):
    city: str = Field(default="Dubai", min_length=1)
    duration_minutes: int = Field(
        default=120,
        ge=1,
        le=1440,
    )
    output_interval_minutes: int = Field(
        default=1,
        ge=1,
        le=60,
    )
    environment: EnvironmentInput
    person: PersonInput
    control_material: MaterialInput
    rc_material: MaterialInput

    @model_validator(mode="after")
    def _validate_request_schedule(self) -> "SimulationRequest":
        validate_schedule_duration(self.person, self.duration_minutes)
        return self

class EnergyDiagnostics(BaseModel):
    stored_energy_change_j_m2: float
    integrated_net_heat_j_m2: float
    energy_residual_j_m2: float
    normalized_residual_percent: float
    maximum_core_step_c: float = Field(
        description="Largest core temperature change between two consecutive "
        "audit-grid samples (NOT the solver's internal step)."
    )
    maximum_skin_step_c: float = Field(
        description="Largest skin temperature change between two consecutive "
        "audit-grid samples (NOT the solver's internal step)."
    )
    solver_function_evaluations: int
    # Stage 6. None on results stored before the audit grid existed.
    diagnostic_interval_seconds: float | None = None
    
class TimeSeriesPoint(BaseModel):
    minute: float
    core_temperature_c: float
    skin_temperature_c: float
    convection_w_m2: float
    longwave_radiation_w_m2: float
    evaporation_w_m2: float
    absorbed_solar_w_m2: float
    core_to_skin_w_m2: float
    # Stage 2 diagnostics. Optional so stored results still load.
    maximum_evaporation_w_m2: float | None = None
    skin_wettedness: float | None = None
    # Stage 3 diagnostics.
    clothing_surface_temperature_c: float | None = None
    skin_blood_flow_kg_h_m2: float | None = None
    # Stage 5 diagnostics.
    solar_incident_w_m2: float | None = None
    solar_absorbed_by_textile_w_m2: float | None = None
    solar_transmitted_w_m2: float | None = None
    # Stage 10: net window-band longwave loss (selective emitters only).
    longwave_window_w_m2: float | None = None
    # Stage 11: boundary conditions actually used (same for both garments).
    sky_temperature_c: float | None = None
    surround_temperature_c: float | None = None
    # Stage 24 (ADR 0024): post-processed transient thermal comfort and cumulative exceedance.
    set_temperature_c: float | None = None
    thermal_sensation: float | None = None
    thermal_discomfort: float | None = None
    cumulative_skin_excess_degree_hours: float | None = None
    cumulative_core_excess_degree_hours: float | None = None
    # Stage 32 (ADR 0032): piecewise schedule index, regulatory sweat rate, and net env heat load.
    phase_index: int | None = None
    sweat_rate_g_h_m2: float | None = None
    net_environmental_heat_load_w_m2: float | None = None

class ClothingSummary(BaseModel):
    """Resolved clothing quantities actually used by the solver."""

    dry_resistance_m2k_w: float
    evaporative_resistance_m2pa_w: float
    evaporative_resistance_source: Literal["material_input", "derived_from_clo"]
    infrared_transmittance: float
    # Stage 3
    clothing_area_factor: float | None = None
    clothing_area_factor_source: (
        Literal["material_input", "derived_from_clo"] | None
    ) = None
    # Stage 10
    infrared_emissivity_window: float | None = None
    infrared_emissivity_outside_window: float | None = None
    # Stage 12
    infrared_emissivity_ground_facing: float | None = None
    # Stage 36 (ADR 0036)
    clothing_heat_capacity_j_m2k: float | None = None

class BodyThermalSummary(BaseModel):
    """Heat capacities derived from PersonInput (Stage 3, ADR 0001)."""

    body_mass_kg: float
    body_surface_area_m2: float
    core_heat_capacity_j_m2k: float
    skin_heat_capacity_j_m2k: float
    # Stage 5
    position: BodyPosition | None = None
    effective_radiation_area_ratio: float | None = None
    # Stage 13
    walking_speed_m_s: float | None = None

class WaterBalanceSummary(BaseModel):
    """Cumulative regulatory sweat secretion, respiratory water loss, and body-mass dehydration (ADR 0032 / ADR 0036)."""

    total_sweat_loss_g: float
    dehydration_percent_body_mass: float
    respiratory_water_loss_g: float | None = None
    total_water_loss_g: float | None = None
    total_dehydration_percent_body_mass: float | None = None


class ActivityPhaseSummary(BaseModel):
    """Resolved phase boundary metadata attached when activity_schedule is used (Stage 32, ADR 0032)."""

    phase_index: int
    label: str
    start_minute: int
    end_minute: int
    met: float
    walking_speed_m_s: float
    position: BodyPosition
    exposure: str


class ScenarioResult(BaseModel):
    material_name: str
    time_series: list[TimeSeriesPoint]
    final_core_temperature_c: float
    final_skin_temperature_c: float
    peak_core_temperature_c: float
    peak_skin_temperature_c: float
    diagnostics: EnergyDiagnostics
    # Stage 2
    clothing: ClothingSummary | None = None
    assumptions_applied: list[str] = Field(default_factory=list)
    # Stage 3
    body: BodyThermalSummary | None = None
    # Stage 32 (ADR 0032)
    water_balance: WaterBalanceSummary | None = None
    activity_phases: list[ActivityPhaseSummary] | None = None


class SimulationSummary(BaseModel):
    final_skin_temperature_improvement_c: float
    final_core_temperature_improvement_c: float
    average_skin_temperature_improvement_c: float
    # Stage 6. Optional so results stored before PR-1a still load.
    averaging_method: str | None = Field(
        default=None,
        description=(
            "How the average improvement was computed. "
            "'time_weighted_trapezoid' = trapezoidal mean over the exposure "
            "window; None = legacy arithmetic mean over output points."
        ),
    )
    # Stage 32 (ADR 0032): heat-load reduction, sweat/dehydration, and two-sided SET* comfort summaries.
    average_set_temperature_improvement_c: float | None = None
    average_heat_load_reduction_w_m2: float | None = None
    control_sweat_loss_g: float | None = None
    rc_sweat_loss_g: float | None = None
    sweat_loss_reduction_g: float | None = None
    control_dehydration_percent: float | None = None
    rc_dehydration_percent: float | None = None
    control_set_cold_degree_hours: float | None = None
    rc_set_cold_degree_hours: float | None = None
    net_comfort_benefit_degree_hours: float | None = None



UvProtectionCategory = Literal["excellent", "very_good", "good", "low"]


class GarmentUvSummary(BaseModel):
    """Per-garment ultraviolet attenuation and UPF protection summary (Stage 36, ADR 0036)."""

    ultraviolet_transmittance: float
    transmittance_source: Literal["material_input", "solar_transmittance_fallback"]
    skin_uv_dose_sed: float
    effective_upf: float
    protection_category: UvProtectionCategory


class UvExposureSummary(BaseModel):
    """Ambient and beneath-garment erythemal UV exposure diagnostics over an exposure window (Stage 36, ADR 0036)."""

    peak_uv_index: float
    mean_uv_index: float
    ambient_erythemal_dose_j_m2: float
    ambient_uv_dose_sed: float
    elevation_m: float
    control: GarmentUvSummary
    radiative_cooling: GarmentUvSummary
    skin_uv_dose_reduction_sed: float


class SimulationResponse(BaseModel):
    model_name: str
    model_version: str
    city: str
    duration_minutes: int
    control: ScenarioResult
    radiative_cooling: ScenarioResult
    summary: SimulationSummary
    warning: str
    # Stage 2. Optional so previously stored results still load.
    model_metadata: ModelMetadata | None = None
    # Stage 36 (ADR 0036). Populated on weather-driven simulations with solar geometry.
    uv_exposure: UvExposureSummary | None = None

class BenchmarkTolerances(BaseModel):
    """Acceptance thresholds on the maximum absolute trajectory difference."""

    core_temperature_c: float = Field(default=0.3, gt=0, le=5)
    skin_temperature_c: float = Field(default=1.0, gt=0, le=10)
    
class GaggeBenchmarkRequest(BaseModel):
    duration_minutes: int = Field(default=60, ge=1, le=240)
    environment: EnvironmentInput
    person: PersonInput
    material: MaterialInput
    tolerances: BenchmarkTolerances = Field(default_factory=BenchmarkTolerances)

    @model_validator(mode="after")
    def _reject_activity_schedule(self) -> "GaggeBenchmarkRequest":
        if self.person.activity_schedule is not None:
            raise ValueError(
                "Gagge reference benchmark requires constant conditions and does not support activity_schedule"
            )
        if (
            self.material.clothing_heat_capacity_j_m2k is not None
            and self.material.clothing_heat_capacity_j_m2k > 0.0
        ):
            raise ValueError(
                "Gagge reference benchmark assumes massless quasi-steady clothing and does not support clothing_heat_capacity_j_m2k > 0"
            )
        return self

class GaggeModelOutput(BaseModel):
    core_temperature_c: float
    skin_temperature_c: float
    skin_evaporation_w_m2: float
    skin_heat_loss_w_m2: float
    respiratory_heat_loss_w_m2: float
    skin_blood_flow_kg_h_m2: float
    skin_wettedness: float
    standard_effective_temperature_c: float


class PrototypeBenchmarkOutput(BaseModel):
    core_temperature_c: float
    skin_temperature_c: float
    evaporation_w_m2: float
    skin_wettedness: float
    skin_blood_flow_kg_h_m2: float
    energy_residual_percent: float

class BenchmarkSeriesPoint(BaseModel):
    minute: int
    prototype_core_temperature_c: float
    prototype_skin_temperature_c: float
    prototype_evaporation_w_m2: float
    reference_core_temperature_c: float
    reference_skin_temperature_c: float
    reference_evaporation_w_m2: float
    
class BenchmarkMetric(BaseModel):
    final_difference_c: float
    maximum_absolute_difference_c: float
    root_mean_square_difference_c: float
    tolerance_c: float
    passed: bool
    
class ReferencePortParity(BaseModel):
    """Port vs. library after 60 minutes (the only duration the library runs)."""

    library_core_temperature_c: float
    port_core_temperature_c: float
    library_skin_temperature_c: float
    port_skin_temperature_c: float
    maximum_absolute_difference_c: float
    
class GaggeBenchmarkResponse(BaseModel):
    reference_model: str
    reference_library: str
    reference_library_version: str
    environment_note: str
    alignment_applied: list[str]
    prototype: PrototypeBenchmarkOutput
    gagge: GaggeModelOutput
    # Kept for backward compatibility with Stage 2 clients.
    difference_core_temperature_c: float
    difference_skin_temperature_c: float
    # Stage 3
    core_temperature: BenchmarkMetric
    skin_temperature: BenchmarkMetric
    passed: bool
    time_series: list[BenchmarkSeriesPoint]
    reference_port_parity: ReferencePortParity
    warning: str
class WeatherSimulationRequest(BaseModel):
    city_id: str = Field(
        default="dubai",
        min_length=1,
    )
    start_time_local: datetime
    duration_minutes: int = Field(
        default=120,
        ge=1,
        le=1440,
    )
    output_interval_minutes: int = Field(
        default=1,
        ge=1,
        le=60,
    )
    person: PersonInput
    control_material: MaterialInput
    rc_material: MaterialInput
    environment_assumptions: EnvironmentAssumptions = Field(
        default_factory=EnvironmentAssumptions
    )

    @model_validator(mode="after")
    def _validate_weather_schedule(self) -> "WeatherSimulationRequest":
        validate_schedule_duration(self.person, self.duration_minutes)
        return self

class WeatherSimulationResponse(
    SimulationResponse
):
    weather: WeatherTimeSeries
    environment_model_note: str
    environment_assumptions: EnvironmentAssumptions | None = None
```

### File: `backend/app/schemas/simulation_comparison.py`
```python
"""Schemas for multi-material and multi-city transient simulation comparison (Stage 23–24, ADR 0023/0024)."""

from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field

DEFAULT_SKIN_THRESHOLD_C = 35.0
DEFAULT_CORE_THRESHOLD_C = 38.0
MIN_COMPARED_SIMULATIONS = 2
MAX_COMPARED_SIMULATIONS = 16

SIMULATION_COMPARISON_METRICS: tuple[str, ...] = (
    "average_skin_temperature_improvement_c",
    "final_skin_temperature_improvement_c",
    "final_core_temperature_improvement_c",
    "rc_peak_skin_temperature_c",
    "rc_peak_core_temperature_c",
    "rc_skin_excess_degree_hours",
    "skin_excess_degree_hours_avoided",
    "rc_core_excess_degree_hours",
    "core_excess_degree_hours_avoided",
    "rc_final_set_temperature_c",
    "final_set_temperature_improvement_c",
)


class SimulationComparisonMember(BaseModel):
    id: str
    city_id: str
    city_name: str
    start_time_local: datetime
    duration_minutes: int
    output_interval_minutes: int
    weather_source: str
    environment_label: str
    model_version: str | None = None
    control_material_name: str
    rc_material_name: str
    rc_solar_reflectance: float
    rc_infrared_emissivity: float
    rc_infrared_emissivity_window: float | None = None
    rc_infrared_emissivity_ground_facing: float | None = None
    rc_clothing_insulation_clo: float
    met: float
    walking_speed_m_s: float
    created_at: datetime


class SimulationMetricComparisonRow(BaseModel):
    metric: str
    values: list[float | None]
    deltas: list[float | None]


class SimulationSeriesPointComparison(BaseModel):
    minute: float
    rc_skin_temperature_c: list[float | None]
    rc_core_temperature_c: list[float | None]
    control_skin_temperature_c: list[float | None]
    skin_cooling_c: list[float | None]
    core_cooling_c: list[float | None]
    rc_clothing_surface_temperature_c: list[float | None]
    rc_longwave_radiation_w_m2: list[float | None]
    rc_evaporation_w_m2: list[float | None]
    rc_absorbed_solar_w_m2: list[float | None]
    # Stage 24 (ADR 0024): thermal comfort & cumulative exceedance channels.
    rc_set_temperature_c: list[float | None] = Field(default_factory=list)
    rc_thermal_sensation: list[float | None] = Field(default_factory=list)
    rc_cumulative_skin_excess_degree_hours: list[float | None] = Field(default_factory=list)
    # Stage 28 (ADR 0028): Gagge DISC discomfort & control core temperature channels.
    control_core_temperature_c: list[float | None] = Field(default_factory=list)
    rc_thermal_discomfort: list[float | None] = Field(default_factory=list)


class SimulationRequestDifference(BaseModel):
    field: str
    values: list[Any]


class SimulationComparisonResponse(BaseModel):
    baseline_job_id: str
    skin_threshold_c: float = Field(default=DEFAULT_SKIN_THRESHOLD_C)
    core_threshold_c: float = Field(default=DEFAULT_CORE_THRESHOLD_C)
    members: list[SimulationComparisonMember]
    metrics: list[str] = Field(default_factory=lambda: list(SIMULATION_COMPARISON_METRICS))
    metric_rows: list[SimulationMetricComparisonRow]
    aligned_minutes: list[float]
    time_series: list[SimulationSeriesPointComparison]
    request_differences: list[SimulationRequestDifference]
    warnings: list[str] = Field(default_factory=list)

```

### File: `backend/app/schemas/site.py`
```python
"""User-registered sites (Stage 22, ADR 0022)."""

from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import BaseModel, ConfigDict, Field, field_validator

SITE_ID_PATTERN = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
CLIMATE_TYPE_PATTERN = r"^[a-z0-9_]{1,40}$"


class CustomSiteCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(min_length=2, max_length=40, pattern=SITE_ID_PATTERN,
                    description="Lower-case slug, e.g. kuwait-city; immutable")
    name: str = Field(min_length=1, max_length=80)
    country: str = Field(min_length=1, max_length=80)
    latitude: float = Field(ge=-90.0, le=90.0)
    longitude: float = Field(ge=-180.0, le=180.0)
    elevation_m: float = Field(ge=-430.0, le=8850.0,
                               description="Site elevation; Open-Meteo uses it for downscaling")
    timezone: str = Field(min_length=1, max_length=64, description="IANA time zone, e.g. Asia/Kuwait")
    climate_type: str = Field(default="unspecified", pattern=CLIMATE_TYPE_PATTERN)
    note: str | None = Field(default=None, max_length=500)

    @field_validator("id", mode="before")
    @classmethod
    def _normalise_id(cls, value: object) -> object:
        return value.strip().lower() if isinstance(value, str) else value

    @field_validator("timezone")
    @classmethod
    def _valid_timezone(cls, value: str) -> str:
        try:
            ZoneInfo(value)
        except (ZoneInfoNotFoundError, ValueError) as error:
            raise ValueError(f"unknown IANA time zone '{value}'") from error
        return value


class CustomSite(CustomSiteCreate):
    model_config = ConfigDict(extra="ignore")

    created_at: datetime
    archived_at: datetime | None = None


class CustomSiteResponse(CustomSite):
    warnings: list[str] = Field(default_factory=list)


class CustomSiteList(BaseModel):
    sites: list[CustomSite]

```

### File: `backend/app/schemas/surrogate.py`
```python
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
```

### File: `backend/app/schemas/weather.py`
```python
from datetime import datetime

from pydantic import BaseModel, Field, model_validator


class CityResponse(BaseModel):
    id: str
    name: str
    country: str
    latitude: float
    longitude: float
    elevation_m: float
    timezone: str
    climate_type: str
    # Stage 22 (ADR 0022): True for user-registered sites (data/sites/custom_sites.json).
    custom: bool = False


class WeatherPoint(BaseModel):
    timestamp: datetime

    air_temperature_c: float
    relative_humidity_percent: float
    wind_speed_m_s: float

    ghi_w_m2: float
    direct_radiation_w_m2: float
    diffuse_radiation_w_m2: float
    dni_w_m2: float
    # Stage 11. Only present when requested (see environment_model.required_weather_variables).
    cloud_cover_percent: float | None = None
    soil_temperature_c: float | None = None
    # Stage 22 (ADR 0022). Downwelling longwave reported by the source (NASA POWER
    # ALLSKY_SFC_LW_DWN). Diagnostic only: the physics never reads it.
    longwave_down_w_m2: float | None = None


class WeatherGap(BaseModel):
    """A break in the hourly timeline between two consecutive points."""

    start: datetime
    end: datetime
    missing_steps: int = Field(ge=1)


class WeatherQualityReport(BaseModel):
    """Result of normalising a raw weather timeline (Stage 1, PR-1)."""

    expected_step_seconds: int = Field(gt=0)
    point_count: int = Field(ge=0)
    first_timestamp: datetime | None = None
    last_timestamp: datetime | None = None
    was_sorted: bool = True
    duplicates_removed: int = 0
    gaps: list[WeatherGap] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)


class WeatherSourceMetadata(BaseModel):
    provider: str
    dataset: str
    model: str
    latitude: float
    longitude: float
    elevation_m: float
    timezone: str
    downloaded_at: datetime
    from_cache: bool
    attribution: str

    # Stage 1 additions. Optional so previously stored results still load.
    payload_sha256: str | None = None
    quality: WeatherQualityReport | None = None

    # Stage 22 additions (ADR 0022). Optional so stored results still load.
    source_id: str | None = None
    time_convention: str | None = None
    substitutions: list[str] = Field(default_factory=list)


class WeatherTimeSeries(BaseModel):
    city: CityResponse
    requested_start_time: datetime
    requested_end_time: datetime
    points: list[WeatherPoint]
    source: WeatherSourceMetadata

    @model_validator(mode="after")
    def validate_points(self):
        if len(self.points) < 2:
            raise ValueError(
                "Dynamic simulation requires at least two weather data points"
            )

        timestamps = [point.timestamp for point in self.points]

        for previous, current in zip(timestamps, timestamps[1:]):
            if current <= previous:
                raise ValueError(
                    "Weather time series must be strictly increasing in time "
                    "(sorted, no duplicate timestamps)"
                )

        return self


class WeatherHistoryQuery(BaseModel):
    city_id: str
    start_time_local: datetime
    duration_minutes: int = Field(
        default=120,
        ge=1,
        le=1440,
    )
```

### File: `backend/app/schemas/weather_comparison.py`
```python
"""Cross-source weather comparison schemas (Stage 22, ADR 0022)."""

from __future__ import annotations

from datetime import date

from pydantic import BaseModel, Field, model_validator

from app.schemas.environment import EnvironmentAssumptions, WeatherSourceId
from app.schemas.weather import CityResponse

# Stage 28 (ADR 0028): raised from 62 to 366 days so full-year (8,760-hour) seasonal
# cross-source meteorology and sky-longwave checks run directly on /weather/compare.
MAX_COMPARISON_DAYS = 366


class WeatherComparisonCreate(BaseModel):
    city_id: str = Field(min_length=1, max_length=40)
    start_date: date
    end_date: date
    sources: list[WeatherSourceId] = Field(
        default_factory=lambda: ["open_meteo_era5", "nasa_power"], min_length=2, max_length=2,
    )
    # Supplies the offsets of the sky-temperature rules evaluated by the longwave diagnostic.
    environment_assumptions: EnvironmentAssumptions = Field(default_factory=EnvironmentAssumptions)

    @model_validator(mode="after")
    def _check(self) -> "WeatherComparisonCreate":
        if self.end_date < self.start_date:
            raise ValueError("end_date must not be before start_date")
        if (self.end_date - self.start_date).days + 1 > MAX_COMPARISON_DAYS:
            raise ValueError(f"a comparison covers at most {MAX_COMPARISON_DAYS} days")
        if len(set(self.sources)) != 2:
            raise ValueError("sources must be two different weather sources")
        return self


class VariableAgreement(BaseModel):
    variable: str
    unit: str
    n: int
    mean_a: float | None = None
    mean_b: float | None = None
    bias_b_minus_a: float | None = None
    mae: float | None = None
    rmse: float | None = None
    pearson_r: float | None = None
    note: str | None = None


class LagCorrelation(BaseModel):
    lag_hours: int
    n: int
    pearson_r: float | None = None


class SkyLongwaveCheck(BaseModel):
    source: str
    sky_method: str
    n: int
    mean_model_w_m2: float | None = None
    mean_reference_w_m2: float | None = None
    bias_w_m2: float | None = None
    rmse_w_m2: float | None = None
    pearson_r: float | None = None


class WeatherComparisonResponse(BaseModel):
    city: CityResponse
    start_date: date
    end_date: date
    sources: list[str]
    aligned_hours: int
    variables: list[VariableAgreement]
    ghi_lag: list[LagCorrelation]
    ghi_best_lag_hours: int | None = None
    reference_longwave_source: str | None = None
    sky_longwave: list[SkyLongwaveCheck] = Field(default_factory=list)
    payload_sha256: dict[str, str | None] = Field(default_factory=dict)
    substitutions: dict[str, list[str]] = Field(default_factory=dict)
    warnings: list[str] = Field(default_factory=list)

```

### File: `backend/app/schemas/weather_pipeline.py`
```python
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

```

