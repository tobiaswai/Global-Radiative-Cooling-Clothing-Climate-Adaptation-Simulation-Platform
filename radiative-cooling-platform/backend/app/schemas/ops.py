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
