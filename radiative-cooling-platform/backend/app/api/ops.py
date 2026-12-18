"""Operational health and non-destructive stale cancellation recovery (Stages 8 & 37)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import logging

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.time import utc_now
from app.db.session import get_db
from app.models.global_batch import GlobalBatchJob, GlobalCityResult
from app.models.simulation_job import SimulationJob
from app.schemas.ops import (
    LeaseSummary,
    OpsStatusResponse,
    StaleCancellationRecoveryItem,
    StaleCancellationRecoveryResponse,
    WorkerStatus,
)
from app.services.global_batch_service import refresh_batch_status
from app.services.job_state import (
    BatchStatus,
    CityStatus,
    JobStatus,
    assert_batch_transition,
    assert_city_transition,
    assert_job_transition,
    derive_batch_status,
)
from app.services.leases import db_now
from app.worker.celery_app import celery_app


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1/ops", tags=["ops"])

INSPECT_TIMEOUT_SECONDS = 1.0


def _ensure_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def inspect_workers(timeout: float = INSPECT_TIMEOUT_SECONDS) -> tuple[bool, list[WorkerStatus]]:
    """Ping Celery workers. Broker failures are reported, never raised."""
    try:
        inspector = celery_app.control.inspect(timeout=timeout)
        pong = inspector.ping() or {}
        active = inspector.active() or {}
        reserved = inspector.reserved() or {}
    except Exception as error:  # noqa: BLE001 - kombu raises many transport-specific types
        logger.warning("Celery inspect failed: %s", error)
        return False, []

    workers = [
        WorkerStatus(
            name=name,
            active_task_count=len(active.get(name, []) or []),
            reserved_task_count=len(reserved.get(name, []) or []),
        )
        for name in sorted(pong)
    ]
    return True, workers


def summarize_leases(session: Session) -> LeaseSummary:
    now = db_now(session)

    city_counts = dict(
        session.execute(
            select(GlobalCityResult.status, func.count())
            .group_by(GlobalCityResult.status)
        ).all()
    )

    live = session.scalar(
        select(func.count()).select_from(GlobalCityResult).where(
            GlobalCityResult.lease_owner.is_not(None),
            GlobalCityResult.lease_expires_at > now,
        )
    ) or 0

    expired = session.scalar(
        select(func.count()).select_from(GlobalCityResult).where(
            GlobalCityResult.status == "running",
            GlobalCityResult.lease_expires_at.is_not(None),
            GlobalCityResult.lease_expires_at <= now,
        )
    ) or 0

    batch_counts = dict(
        session.execute(
            select(GlobalBatchJob.status, func.count()).group_by(GlobalBatchJob.status)
        ).all()
    )

    return LeaseSummary(
        running_cities=city_counts.get("running", 0),
        queued_cities=city_counts.get("queued", 0),
        live_leases=live,
        expired_leases=expired,
        running_batches=batch_counts.get("running", 0),
        cancelling_batches=batch_counts.get("cancelling", 0),
    )


def recover_stale_cancellations(
    session: Session,
    *,
    older_than_minutes: int = 30,
    dry_run: bool = False,
) -> StaleCancellationRecoveryResponse:
    """Transition orphaned ``cancelling`` batches and jobs to terminal ``cancelled`` / ``partial_completed``.

    Strictly non-destructive: zero database rows or checkpoint payloads are deleted,
    and any batch/job holding an unexpired worker lease is skipped safely.
    """
    now = _ensure_utc(db_now(session))
    cutoff = now - timedelta(minutes=older_than_minutes)

    recovered_batch_ids: list[str] = []
    recovered_job_ids: list[str] = []
    skipped_live_lease_batch_ids: list[str] = []
    skipped_live_lease_job_ids: list[str] = []
    items: list[StaleCancellationRecoveryItem] = []
    total_city_transitions = 0

    cancelling_batches = session.scalars(
        select(GlobalBatchJob)
        .where(GlobalBatchJob.status == BatchStatus.CANCELLING.value)
        .order_by(GlobalBatchJob.created_at.asc())
    ).all()

    for batch in cancelling_batches:
        ref_raw = batch.cancel_requested_at or batch.updated_at or batch.created_at
        ref_ts = _ensure_utc(ref_raw) if ref_raw is not None else cutoff
        if ref_ts > cutoff:
            continue

        cities = session.scalars(
            select(GlobalCityResult)
            .where(GlobalCityResult.batch_id == batch.id)
            .order_by(GlobalCityResult.city_id.asc())
        ).all()

        batch_has_live_lease = (
            batch.lease_owner is not None
            and batch.lease_expires_at is not None
            and _ensure_utc(batch.lease_expires_at) > now
        )
        city_has_live_lease = any(
            c.lease_owner is not None
            and c.lease_expires_at is not None
            and _ensure_utc(c.lease_expires_at) > now
            for c in cities
        )
        if batch_has_live_lease or city_has_live_lease:
            skipped_live_lease_batch_ids.append(batch.id)
            continue

        pending_cities = [
            c
            for c in cities
            if c.status in (CityStatus.QUEUED.value, CityStatus.RUNNING.value)
        ]
        for city in pending_cities:
            assert_city_transition(city.status, CityStatus.CANCELLED.value)

        completed_count = sum(1 for c in cities if c.status == CityStatus.COMPLETED.value)
        failed_count = sum(1 for c in cities if c.status == CityStatus.FAILED.value)
        cancelled_count = (
            sum(1 for c in cities if c.status == CityStatus.CANCELLED.value)
            + len(pending_cities)
        )
        effective_total = max(batch.total_city_count, len(cities))
        derived = derive_batch_status(
            {
                "completed": completed_count,
                "failed": failed_count,
                "cancelled": cancelled_count,
            },
            effective_total,
            cancel_requested=True,
        )
        if derived is None:
            derived = (
                BatchStatus.PARTIAL_COMPLETED
                if completed_count > 0
                else BatchStatus.CANCELLED
            )
        assert_batch_transition(batch.status, derived.value)

        age_minutes = round(max(0.0, (now - ref_ts).total_seconds() / 60.0), 2)
        previous_status = batch.status

        if not dry_run:
            for city in pending_cities:
                city.status = CityStatus.CANCELLED.value
                city.stage = CityStatus.CANCELLED.value
                city.lease_owner = None
                city.lease_expires_at = None
                city.completed_at = city.completed_at or now
                city.updated_at = now

            batch.cancel_requested_at = batch.cancel_requested_at or ref_ts
            batch.lease_owner = None
            batch.lease_expires_at = None
            session.flush()
            refresh_batch_status(session, batch.id)

            refreshed = session.get(GlobalBatchJob, batch.id)
            if refreshed is not None and refreshed.status == BatchStatus.CANCELLING.value:
                assert_batch_transition(refreshed.status, derived.value)
                refreshed.status = derived.value
                refreshed.stage = derived.value
                refreshed.progress = 100
                refreshed.completed_at = refreshed.completed_at or now
                refreshed.updated_at = now
                session.commit()

        recovered_batch_ids.append(batch.id)
        total_city_transitions += len(pending_cities)
        items.append(
            StaleCancellationRecoveryItem(
                kind="global_batch",
                id=batch.id,
                previous_status=previous_status,
                target_status=derived.value,
                age_minutes=age_minutes,
                transitioned_city_count=len(pending_cities),
            )
        )

    cancelling_jobs = session.scalars(
        select(SimulationJob)
        .where(SimulationJob.status == JobStatus.CANCELLING.value)
        .order_by(SimulationJob.created_at.asc())
    ).all()

    for job in cancelling_jobs:
        ref_raw = job.updated_at or job.created_at
        ref_ts = _ensure_utc(ref_raw) if ref_raw is not None else cutoff
        if ref_ts > cutoff:
            continue

        job_has_live_lease = (
            job.lease_owner is not None
            and job.lease_expires_at is not None
            and _ensure_utc(job.lease_expires_at) > now
        )
        if job_has_live_lease:
            skipped_live_lease_job_ids.append(job.id)
            continue

        assert_job_transition(job.status, JobStatus.CANCELLED.value)
        age_minutes = round(max(0.0, (now - ref_ts).total_seconds() / 60.0), 2)
        previous_status = job.status

        if not dry_run:
            job.status = JobStatus.CANCELLED.value
            job.stage = JobStatus.CANCELLED.value
            job.progress = 100
            job.lease_owner = None
            job.lease_expires_at = None
            job.completed_at = job.completed_at or now
            job.updated_at = now
            session.commit()

        recovered_job_ids.append(job.id)
        items.append(
            StaleCancellationRecoveryItem(
                kind="simulation_job",
                id=job.id,
                previous_status=previous_status,
                target_status=JobStatus.CANCELLED.value,
                age_minutes=age_minutes,
                transitioned_city_count=0,
            )
        )

    return StaleCancellationRecoveryResponse(
        checked_at=utc_now(),
        older_than_minutes=older_than_minutes,
        dry_run=dry_run,
        recovered_batch_ids=recovered_batch_ids,
        recovered_job_ids=recovered_job_ids,
        transitioned_city_count=total_city_transitions,
        skipped_live_lease_batch_ids=skipped_live_lease_batch_ids,
        skipped_live_lease_job_ids=skipped_live_lease_job_ids,
        items=items,
    )


@router.get("/status", response_model=OpsStatusResponse)
def ops_status(session: Session = Depends(get_db)) -> OpsStatusResponse:
    current_settings = get_settings()
    broker_reachable, workers = inspect_workers()

    return OpsStatusResponse(
        checked_at=utc_now(),
        broker_reachable=broker_reachable,
        worker_count=len(workers),
        workers=workers,
        leases=summarize_leases(session),
        lease_ttl_seconds=current_settings.CITY_LEASE_TTL_SECONDS,
        heartbeat_interval_seconds=current_settings.CITY_HEARTBEAT_SECONDS,
        reaper_interval_seconds=current_settings.LEASE_REAPER_INTERVAL_SECONDS,
        worst_case_recovery_seconds=(
            current_settings.CITY_LEASE_TTL_SECONDS
            + current_settings.LEASE_REAPER_INTERVAL_SECONDS
        ),
        auth_enabled=current_settings.auth_enabled,
    )


@router.post(
    "/recover-stale-cancellations",
    response_model=StaleCancellationRecoveryResponse,
)
def recover_stale_cancellations_endpoint(
    older_than_minutes: int = Query(default=30, ge=1, le=43200),
    dry_run: bool = Query(default=False),
    session: Session = Depends(get_db),
) -> StaleCancellationRecoveryResponse:
    return recover_stale_cancellations(
        session,
        older_than_minutes=older_than_minutes,
        dry_run=dry_run,
    )
