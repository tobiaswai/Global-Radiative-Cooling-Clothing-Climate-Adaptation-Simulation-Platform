from datetime import datetime
from app.core.time import utc_now
from app.models.optimization_job import OptimizationJob
from app.schemas.optimization import (
    GenerationRecord,
    OptimizationCreate,
    OptimizationJobDetail,
    OptimizationJobResponse,
    OptimizationResult,
)
from app.services.leases import derive_lease_state
from app.services.stored_requests import load_stored_request

TERMINAL_OPTIMIZATION = frozenset({"completed", "failed", "cancelled"})

def optimization_to_response(job: OptimizationJob, *, now: datetime | None = None) -> OptimizationJobResponse:
    req = job.request_json if isinstance(job.request_json, dict) else {}
    raw_cities = req.get("city_ids")
    city_ids = [str(c) for c in raw_cities] if isinstance(raw_cities, list) and len(raw_cities) > 1 else None
    raw_agg = req.get("city_aggregation")
    city_agg = raw_agg if raw_agg in ("mean", "worst_case") else "mean"
    return OptimizationJobResponse(
        id=job.id, celery_task_id=job.celery_task_id, name=job.name, city_id=job.city_id,
        city_ids=city_ids, city_aggregation=city_agg,
        status=job.status, stage=job.stage, progress=job.progress,
        evaluation_count=job.evaluation_count or 0, error_message=job.error_message,
        created_at=job.created_at, updated_at=job.updated_at,
        started_at=job.started_at, completed_at=job.completed_at,
        attempt=job.attempt or 0, lease_owner=job.lease_owner,
        lease_expires_at=job.lease_expires_at, last_heartbeat_at=job.last_heartbeat_at,
        lease_state=derive_lease_state(job.lease_owner, job.lease_expires_at, now),
        cancel_requested_at=job.cancel_requested_at,
        control_material_version_id=job.control_material_version_id,
        base_material_version_id=job.base_material_version_id,
        robustness_study_id=job.robustness_study_id, variant_key=job.variant_key,
    )


def optimization_to_detail(job: OptimizationJob, *, now: datetime | None = None) -> OptimizationJobDetail:
    return OptimizationJobDetail(
        **optimization_to_response(job, now=now).model_dump(),
        request=load_stored_request(OptimizationCreate, job.request_json),
        history=[GenerationRecord.model_validate(r) for r in (job.history_json or [])],
        result=None if job.result_json is None else OptimizationResult.model_validate(job.result_json),
    )
    
def request_optimization_cancel(job: OptimizationJob, now: datetime | None = None) -> bool:
    """Shared by the optimization and robustness cancel endpoints. False = already terminal."""
    if job.status in TERMINAL_OPTIMIZATION:
        return False
    now = now or utc_now()
    job.cancel_requested_at = job.cancel_requested_at or now
    if job.status == "queued":
        job.status, job.stage, job.completed_at = "cancelled", "cancelled", now
    else:
        job.status, job.stage = "cancelling", "waiting_for_cooperative_cancel"
    return True