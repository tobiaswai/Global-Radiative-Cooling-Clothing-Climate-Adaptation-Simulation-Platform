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
