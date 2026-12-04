# Backend – 01_models

## Directory Structure
```text
backend/app/models/__init__.py
backend/app/models/global_batch.py
backend/app/models/material.py
backend/app/models/optimization_job.py
backend/app/models/robustness.py
backend/app/models/simulation_job.py
backend/app/models/surrogate.py
```

---

## Source Code

### File: `backend/app/models/__init__.py`
```python
from app.models.material import (
    Material,
    MaterialSpectrum,
    MaterialVersion,
)
from app.models.simulation_job import SimulationJob

from app.models.global_batch import GlobalBatchJob, GlobalCityCheckpoint, GlobalCityResult

from app.models.optimization_job import OptimizationJob

from app.models.surrogate import (
    SurrogateAtlas, SurrogateDataset, SurrogateDatasetChunk, SurrogateModel, SurrogateScreening,
)
from app.models.robustness import RobustnessStudy

__all__ = [
    "GlobalBatchJob",
    "GlobalCityResult",
    "Material",
    "MaterialSpectrum",
    "MaterialVersion",
    "SimulationJob",
    "GlobalCityCheckpoint",
    "OptimizationJob",
    "SurrogateDataset",
    "SurrogateDatasetChunk",
    "SurrogateModel",
    "SurrogateScreening",
    "SurrogateAtlas",
    "RobustnessStudy",
]
```

### File: `backend/app/models/global_batch.py`
```python
from datetime import datetime
from uuid import uuid4

from sqlalchemy import (
    Boolean,
    DateTime,
    Float,
    ForeignKey,
    Index,          # new
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.db.base import Base


class GlobalBatchJob(Base):
    __tablename__ = "global_batch_jobs"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    celery_group_id: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
        index=True,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="queued",
        index=True,
    )

    stage: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        default="queued",
    )

    progress: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    total_city_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    completed_city_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    failed_city_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    cancelled_city_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    request_json: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False,
    )

    summary_json: Mapped[dict | None] = mapped_column(
        JSONB,
        nullable=True,
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    city_results: Mapped[list["GlobalCityResult"]] = relationship(
        back_populates="batch",
        cascade="all, delete-orphan",
        order_by="GlobalCityResult.city_id",
    )

    # Stage 4. Material library versions the request was resolved against.
    control_material_version_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("material_versions.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    rc_material_version_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("material_versions.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    # Stage 7. Job-level state machine + lease.
    attempt: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default="0",
    )

    lease_owner: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    lease_expires_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        index=True,
    )

    last_heartbeat_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    cancel_requested_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

class GlobalCityResult(Base):
    __tablename__ = "global_city_results"

    __table_args__ = (
        UniqueConstraint(
            "batch_id",
            "city_id",
            name="uq_global_batch_city",
        ),
        Index(
            "ix_global_city_results_lease_reap",
            "status",
            "lease_expires_at",
        ),
    )

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    batch_id: Mapped[str] = mapped_column(
        ForeignKey(
            "global_batch_jobs.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    celery_task_id: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
        index=True,
    )

    city_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    city_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    country: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    latitude: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    longitude: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="queued",
        index=True,
    )

    stage: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        default="queued",
    )

    progress: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    climate_adaptation_rate_percent: Mapped[float | None] = (
        mapped_column(
            Float,
            nullable=True,
        )
    )

    exposure_coverage_percent: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    annual_average_skin_improvement_c: Mapped[float | None] = (
        mapped_column(
            Float,
            nullable=True,
        )
    )

    annual_average_core_improvement_c: Mapped[float | None] = (
        mapped_column(
            Float,
            nullable=True,
        )
    )

    maximum_skin_improvement_c: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    effective_cooling_hours: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    sampled_day_count: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    eligible_sample_count: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    retry_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default="0",
    )

    evaluated_weighted_days: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    beneficial_weighted_days: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    completed_month_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default="0",
    )

    last_checkpoint_month: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    resumed_from_checkpoint: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
        server_default="false",
    )

    last_heartbeat_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    lease_owner: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    lease_expires_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    checkpoints: Mapped[list["GlobalCityCheckpoint"]] = relationship(
        back_populates="city_result",
        cascade="all, delete-orphan",
        order_by="GlobalCityCheckpoint.month",
    )

    skin_improvement_p50_c: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    skin_improvement_p90_c: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    skin_improvement_p95_c: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    core_improvement_p50_c: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    core_improvement_p90_c: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    core_improvement_p95_c: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    heatwave_event_count: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    longest_heatwave_days: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    monthly_json: Mapped[list | None] = mapped_column(
        JSONB,
        nullable=True,
    )

    analytics_json: Mapped[dict | None] = mapped_column(
        JSONB,
        nullable=True,
    )

    error_message: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    started_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    completed_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    batch: Mapped["GlobalBatchJob"] = relationship(
        back_populates="city_results",
    )
    
class GlobalCityCheckpoint(Base):
    """Durable per-month checkpoint so a retried city task can resume
    without re-reading a half-written monthly_json."""

    __tablename__ = "global_city_checkpoints"

    __table_args__ = (
        UniqueConstraint(
            "city_result_id",
            "month",
            name="uq_global_city_checkpoint_month",
        ),
    )

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    city_result_id: Mapped[str] = mapped_column(
        ForeignKey(
            "global_city_results.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    month: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    # retry_count of the city at the time this checkpoint was written
    attempt: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
        server_default="0",
    )

    payload_json: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    city_result: Mapped["GlobalCityResult"] = relationship(
        back_populates="checkpoints",
    )
    # Stage 9. Provenance of the computation that produced this row.
    # NULL on rows written before Stage 9; such rows are never resumed from.
    model_version: Mapped[str | None] = mapped_column(String(20), nullable=True)
    parameter_fingerprint: Mapped[str | None] = mapped_column(String(64), nullable=True)
    request_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
```

### File: `backend/app/models/material.py`
```python
from datetime import datetime
from uuid import uuid4

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship,
)

from app.db.base import Base


class Material(Base):
    __tablename__ = "materials"

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
        index=True,
    )

    slug: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
        unique=True,
        index=True,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    institution: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    is_archived: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
        server_default="false",
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    versions: Mapped[list["MaterialVersion"]] = relationship(
        back_populates="material",
        cascade="all, delete-orphan",
        order_by="MaterialVersion.version_number",
    )


class MaterialVersion(Base):
    __tablename__ = "material_versions"

    __table_args__ = (
        UniqueConstraint("material_id", "version_number", name="uq_material_version_number"),
        CheckConstraint("solar_reflectance >= 0 AND solar_reflectance <= 1", name="ck_material_solar_reflectance"),
        CheckConstraint("solar_transmittance >= 0 AND solar_transmittance <= 1", name="ck_material_solar_transmittance"),
        CheckConstraint("infrared_emissivity >= 0 AND infrared_emissivity <= 1", name="ck_material_ir_emissivity"),
        CheckConstraint("infrared_transmittance >= 0 AND infrared_transmittance <= 1", name="ck_material_ir_transmittance"),
        CheckConstraint("solar_reflectance + solar_transmittance <= 1.000001", name="ck_material_solar_energy_sum"),
        # Stage 3 (migration c7d2e9f4a1b8) — mirrored here so autogenerate stays clean.
        CheckConstraint(
            "clothing_area_factor IS NULL OR "
            "(clothing_area_factor >= 1.0 AND clothing_area_factor <= 2.0)",
            name="ck_material_clothing_area_factor",
        ),
        # Stage 4 (migration a1f4c2d9e7b3).
        CheckConstraint(
            "infrared_emissivity + infrared_transmittance <= 1.000001",
            name="ck_material_ir_energy_sum",
        ),
        CheckConstraint(
            "evaporative_resistance_m2pa_w IS NULL OR "
            "(evaporative_resistance_m2pa_w >= 0 AND evaporative_resistance_m2pa_w <= 1000)",
            name="ck_material_evaporative_resistance",
        ),
        # Stage 10 (migration d7e1f3a9b2c4).
        CheckConstraint(
            "infrared_emissivity_window IS NULL OR "
            "(infrared_emissivity_window >= 0 AND infrared_emissivity_window <= 1)",
            name="ck_material_ir_emissivity_window",
        ),
        CheckConstraint(
            "infrared_emissivity_window IS NULL OR "
            "infrared_emissivity_window + infrared_transmittance <= 1.000001",
            name="ck_material_ir_window_energy_sum",
        ),
        # Stage 12 (migration e3b8c1d5f702).
        CheckConstraint(
            "infrared_emissivity_ground_facing IS NULL OR "
            "(infrared_emissivity_ground_facing >= 0 AND infrared_emissivity_ground_facing <= 1)",
            name="ck_material_ir_ground_facing",
        ),
        CheckConstraint(
            "infrared_emissivity_ground_facing IS NULL OR "
            "infrared_emissivity_ground_facing + infrared_transmittance <= 1.000001",
            name="ck_material_ir_ground_facing_energy_sum",
        ),
    )

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    material_id: Mapped[str] = mapped_column(
        ForeignKey(
            "materials.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    version_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    mode: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        default="opaque_emitter",
    )

    clothing_insulation_clo: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    evaporative_resistance_m2pa_w: Mapped[float | None] = (
        mapped_column(
            Float,
            nullable=True,
        )
    )

    # Stage 3. Measured clothing area factor f_cl; None -> derived from clo.
    clothing_area_factor: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )
    
    solar_reflectance: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    solar_transmittance: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0.0,
    )

    infrared_emissivity: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        
    )

    # Stage 10. Atmospheric-window emissivity; None -> gray emitter.
    infrared_emissivity_window: Mapped[float | None] = mapped_column(Float, nullable=True)

    # Stage 12. Gray emissivity of the ground-facing zone; None -> uniform garment.
    infrared_emissivity_ground_facing: Mapped[float | None] = mapped_column(Float, nullable=True)
    
    infrared_transmittance: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0.0,
    )

    projected_solar_area_factor: Mapped[float] = mapped_column(
        Float,
        nullable=False,
        default=0.25,
    )

    absorbed_solar_to_body_fraction: Mapped[float] = (
        mapped_column(
            Float,
            nullable=False,
            default=0.35,
        )
    )

    areal_density_g_m2: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    specific_heat_j_kgk: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    source_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        default="manual",
    )

    source_reference: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    material: Mapped["Material"] = relationship(
        back_populates="versions",
    )

    spectra: Mapped[list["MaterialSpectrum"]] = relationship(
        back_populates="material_version",
        cascade="all, delete-orphan",
    )

    # Stage 2: per-parameter provenance, keyed by MaterialInput field name.
    parameter_sources_json: Mapped[dict | None] = mapped_column(
        JSONB,
        nullable=True,
    )


class MaterialSpectrum(Base):
    __tablename__ = "material_spectra"

    __table_args__ = (
        UniqueConstraint(
            "material_version_id",
            "spectrum_type",
            name="uq_material_version_spectrum_type",
        ),
    )

    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    material_version_id: Mapped[str] = mapped_column(
        ForeignKey(
            "material_versions.id",
            ondelete="CASCADE",
        ),
        nullable=False,
        index=True,
    )

    spectrum_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    wavelength_unit: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="um",
    )

    points_json: Mapped[list[dict]] = mapped_column(
        JSONB,
        nullable=False,
    )

    point_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    minimum_wavelength_um: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    maximum_wavelength_um: Mapped[float] = mapped_column(
        Float,
        nullable=False,
    )

    original_filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    file_checksum_sha256: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    material_version: Mapped["MaterialVersion"] = relationship(
        back_populates="spectra",
    )
```

### File: `backend/app/models/optimization_job.py`
```python
from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, Index, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class OptimizationJob(Base):
    __tablename__ = "optimization_jobs"
    __table_args__ = (
        Index("ix_optimization_jobs_lease_reap", "status", "lease_expires_at"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    celery_task_id: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    city_id: Mapped[str] = mapped_column(String(100), nullable=False, index=True)

    status: Mapped[str] = mapped_column(String(30), nullable=False, default="queued", index=True)
    stage: Mapped[str] = mapped_column(String(100), nullable=False, default="queued")
    progress: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    evaluation_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")

    request_json: Mapped[dict] = mapped_column(JSONB, nullable=False)
    history_json: Mapped[list | None] = mapped_column(JSONB, nullable=True)
    result_json: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    attempt: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    lease_owner: Mapped[str | None] = mapped_column(String(100), nullable=True)
    lease_expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    last_heartbeat_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    cancel_requested_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    control_material_version_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("material_versions.id", ondelete="SET NULL"), nullable=True, index=True
    )
    base_material_version_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("material_versions.id", ondelete="SET NULL"), nullable=True, index=True
    )
# Stage 17 (ADR 0017): child of a robustness study.
    robustness_study_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("robustness_studies.id", ondelete="SET NULL"), nullable=True, index=True
    )
    variant_key: Mapped[str | None] = mapped_column(String(40), nullable=True)
```

### File: `backend/app/models/robustness.py`
```python
"""Parent row of an assumption-robustness study (Stage 17, ADR 0017)."""

from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class RobustnessStudy(Base):
    __tablename__ = "robustness_studies"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="running", index=True)
    stage: Mapped[str] = mapped_column(String(100), nullable=False, default="submitting")
    progress: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    request_json: Mapped[dict] = mapped_column(JSONB, nullable=False)
    result_json: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    cancel_requested_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    finalize_started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
```

### File: `backend/app/models/simulation_job.py`
```python
from datetime import datetime
from uuid import uuid4

from sqlalchemy import (
    DateTime,
    Integer,
    String,
    Text,
    func,
    Index,
    ForeignKey,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import (
    Mapped,
    mapped_column,
)

from app.db.base import Base


class SimulationJob(Base):
    __tablename__ = "simulation_jobs"
    __table_args__ = (
        Index("ix_simulation_jobs_lease_reap", "status", "lease_expires_at"),
    )
    
    id: Mapped[str] = mapped_column(
        String(36),
        primary_key=True,
        default=lambda: str(uuid4()),
    )

    celery_task_id: Mapped[str | None] = (
        mapped_column(
            String(255),
            nullable=True,
            index=True,
        )
    )

    status: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="queued",
        index=True,
    )

    stage: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        default="queued",
    )

    progress: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    city_id: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        index=True,
    )

    request_json: Mapped[dict] = mapped_column(
        JSONB,
        nullable=False,
    )

    summary_json: Mapped[dict | None] = (
        mapped_column(
            JSONB,
            nullable=True,
        )
    )

    result_path: Mapped[str | None] = (
        mapped_column(
            Text,
            nullable=True,
        )
    )

    error_message: Mapped[str | None] = (
        mapped_column(
            Text,
            nullable=True,
        )
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    started_at: Mapped[datetime | None] = (
        mapped_column(
            DateTime(timezone=True),
            nullable=True,
        )
    )

    completed_at: Mapped[datetime | None] = (
        mapped_column(
            DateTime(timezone=True),
            nullable=True,
        )
    )

    # Stage 4. Material library versions the request was resolved against.
    control_material_version_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("material_versions.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )

    rc_material_version_id: Mapped[str | None] = mapped_column(
        String(36),
        ForeignKey("material_versions.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    
    # Stage 9. Same lease contract as GlobalCityResult.
    attempt: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    lease_owner: Mapped[str | None] = mapped_column(String(100), nullable=True)
    lease_expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    last_heartbeat_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
```

### File: `backend/app/models/surrogate.py`
```python
"""Surrogate datasets, chunks, models and screenings (Stage 13-15, ADR 0011, 0014, 0015)."""

from datetime import datetime
from uuid import uuid4

from sqlalchemy import Boolean, DateTime, Float, ForeignKey, Index, Integer, String, Text, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


def _uuid() -> str:
    return str(uuid4())


class SurrogateDataset(Base):
    __tablename__ = "surrogate_datasets"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="running", index=True)
    spec_json: Mapped[dict] = mapped_column(JSONB, nullable=False)
    context_sha256: Mapped[str] = mapped_column(String(64), nullable=False, index=True)
    model_version: Mapped[str] = mapped_column(String(20), nullable=False)
    parameter_fingerprint: Mapped[str] = mapped_column(String(64), nullable=False)
    total_chunks: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    completed_chunks: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    failed_chunks: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    # Stage 15: completed chunks that carry a physics-anchor file.
    anchored_chunks: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    valid_material_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    row_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    manifest_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    cancel_requested_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class SurrogateDatasetChunk(Base):
    __tablename__ = "surrogate_dataset_chunks"
    __table_args__ = (
        UniqueConstraint("dataset_id", "city_id", "year", "month", name="uq_surrogate_chunk"),
        Index("ix_surrogate_dataset_chunks_dataset_status", "dataset_id", "status"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    dataset_id: Mapped[str] = mapped_column(ForeignKey("surrogate_datasets.id", ondelete="CASCADE"), nullable=False)
    city_id: Mapped[str] = mapped_column(String(100), nullable=False)
    year: Mapped[int] = mapped_column(Integer, nullable=False)
    month: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="queued")
    attempt: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    row_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    simulation_count: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    file_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    file_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    # Stage 15 (ADR 0014): one row per sample day, base garment metrics.
    anchor_file_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    anchor_file_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    weather_payload_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    # Stage 20: 1 = metric anchor only; 2 = metrics plus physiology state features.
    anchor_format: Mapped[int | None] = mapped_column(Integer, nullable=True)
    skipped_json: Mapped[list | None] = mapped_column(JSONB, nullable=True)
    elapsed_seconds: Mapped[float | None] = mapped_column(Float, nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)


class SurrogateModel(Base):
    __tablename__ = "surrogate_models"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    dataset_id: Mapped[str | None] = mapped_column(
        ForeignKey("surrogate_datasets.id", ondelete="SET NULL"), nullable=True, index=True
    )
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="queued", index=True)
    accepted: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False, server_default="false")
    training_spec_json: Mapped[dict] = mapped_column(JSONB, nullable=False)
    spec_json: Mapped[dict] = mapped_column(JSONB, nullable=False)
    targets_json: Mapped[list] = mapped_column(JSONB, nullable=False)
    report_json: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    artifact_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    artifact_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    context_sha256: Mapped[str] = mapped_column(String(64), nullable=False)
    model_version: Mapped[str] = mapped_column(String(20), nullable=False)
    parameter_fingerprint: Mapped[str] = mapped_column(String(64), nullable=False)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    bundle_format: Mapped[int | None] = mapped_column(Integer, nullable=True)
    # Stage 16 (ADR 0016): uses the validation accepted, e.g. ["prediction", "ranking"].
    accepted_uses: Mapped[list | None] = mapped_column(JSONB, nullable=True)

class SurrogateScreening(Base):
    """Surrogate ranking of a material space followed by physics verification (Stage 15)."""

    __tablename__ = "surrogate_screenings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    model_id: Mapped[str | None] = mapped_column(
        ForeignKey("surrogate_models.id", ondelete="SET NULL"), nullable=True, index=True
    )
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="queued", index=True)
    stage: Mapped[str] = mapped_column(String(100), nullable=False, default="queued")
    progress: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    request_json: Mapped[dict] = mapped_column(JSONB, nullable=False)
    result_json: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    cancel_requested_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    
class SurrogateAtlas(Base):
    """Precomputed day context for global surrogate queries (Stage 18, ADR 0018)."""

    __tablename__ = "surrogate_atlases"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    name: Mapped[str] = mapped_column(String(200), nullable=False)
    model_id: Mapped[str | None] = mapped_column(
        ForeignKey("surrogate_models.id", ondelete="SET NULL"), nullable=True, index=True
    )
    status: Mapped[str] = mapped_column(String(30), nullable=False, default="queued", index=True)
    stage: Mapped[str] = mapped_column(String(100), nullable=False, default="queued")
    progress: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    request_json: Mapped[dict] = mapped_column(JSONB, nullable=False)
    context_path: Mapped[str | None] = mapped_column(Text, nullable=True)
    context_sha256: Mapped[str | None] = mapped_column(String(64), nullable=True)
    summary_json: Mapped[dict | None] = mapped_column(JSONB, nullable=True)
    verifications_json: Mapped[list | None] = mapped_column(JSONB, nullable=True)
    model_version: Mapped[str] = mapped_column(String(20), nullable=False)
    parameter_fingerprint: Mapped[str] = mapped_column(String(64), nullable=False)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()
    )
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    cancel_requested_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
```

