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