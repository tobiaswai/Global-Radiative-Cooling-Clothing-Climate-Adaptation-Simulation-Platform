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
