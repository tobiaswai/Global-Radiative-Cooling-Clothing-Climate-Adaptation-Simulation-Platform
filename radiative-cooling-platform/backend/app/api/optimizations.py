from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import Response
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.cities import get_city
from app.core.time import utc_now
from app.db.session import get_db
from app.models.optimization_job import OptimizationJob
from app.schemas.optimization import (
    OptimizationCreate,
    OptimizationEstimate,
    OptimizationJobDetail,
    OptimizationJobListResponse,
    OptimizationJobResponse,
)
from app.services.leases import db_now
from app.services.material_resolution import resolve_request_materials
from app.services.optimization.jobs import optimization_to_detail, optimization_to_response
from app.services.optimization.search_space import build_search_space
from app.services.optimization.service import estimate_optimization
from app.services.optimization.export import build_optimization_export_zip
from app.worker.celery_app import celery_app
from app.worker.optimization_tasks import run_optimization_task
from app.services.optimization.jobs import request_optimization_cancel
from app.models.surrogate import SurrogateModel
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.optimization.warm_start import compatibility_issues, variant_optimization_request
from app.services.surrogate.jobs import model_is_usable


router = APIRouter(prefix="/api/v1/optimizations", tags=["optimizations"])

TERMINAL = {"completed", "failed", "cancelled"}
MATERIAL_FIELDS = ("control_material", "base_material")


def _validate(request: OptimizationCreate) -> None:
    try:
        for cid in request.effective_city_ids:
            get_city(cid)
        build_search_space(request)
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(error)) from error


@router.post("/estimate", response_model=OptimizationEstimate)
def estimate(request: OptimizationCreate, session: Session = Depends(get_db)) -> OptimizationEstimate:
    request = resolve_request_materials(session, request, fields=MATERIAL_FIELDS)
    _validate(request)
    _validate_initialization(session, request)
    return estimate_optimization(request)


@router.post("", response_model=OptimizationJobResponse, status_code=status.HTTP_202_ACCEPTED)
def create_optimization(request: OptimizationCreate, session: Session = Depends(get_db)) -> OptimizationJobResponse:
    request = resolve_request_materials(session, request, fields=MATERIAL_FIELDS)
    _validate(request)
    _validate_initialization(session, request)

    job = OptimizationJob(
        name=request.name, city_id=request.city_id,
        status="queued", stage="queued", progress=0,
        request_json=request.model_dump(mode="json"),
        control_material_version_id=request.control_material.material_version_id,
        base_material_version_id=request.base_material.material_version_id,
    )
    session.add(job)
    session.commit()
    session.refresh(job)

    try:
        job.celery_task_id = run_optimization_task.delay(job.id).id
        session.commit()
        session.refresh(job)
    except Exception as error:
        job.status, job.stage = "failed", "queue_submission_failed"
        job.error_message = str(error)[:4000]
        session.commit()
        raise HTTPException(status_code=503, detail=f"Unable to submit optimization: {error}") from error

    return optimization_to_response(job, now=db_now(session))


@router.get("", response_model=OptimizationJobListResponse)
def list_optimizations(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    session: Session = Depends(get_db),
) -> OptimizationJobListResponse:
    total = session.scalar(select(func.count()).select_from(OptimizationJob)) or 0
    jobs = session.scalars(
        select(OptimizationJob).order_by(OptimizationJob.created_at.desc()).offset(offset).limit(limit)
    ).all()
    now = db_now(session)
    return OptimizationJobListResponse(
        items=[optimization_to_response(j, now=now) for j in jobs], total=total, limit=limit, offset=offset
    )


@router.get("/{job_id}", response_model=OptimizationJobDetail)
def get_optimization(job_id: str, session: Session = Depends(get_db)) -> OptimizationJobDetail:
    job = session.get(OptimizationJob, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Optimization job not found")
    return optimization_to_detail(job, now=db_now(session))


@router.post("/{job_id}/cancel", response_model=OptimizationJobResponse)
def cancel_optimization(job_id: str, session: Session = Depends(get_db)) -> OptimizationJobResponse:
    job = session.get(OptimizationJob, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Optimization job not found")
    if not request_optimization_cancel(job):
        raise HTTPException(status_code=409, detail="Optimization job in terminal state cannot be cancelled")
    if job.celery_task_id:
        celery_app.control.revoke(job.celery_task_id, terminate=False)
    session.commit()
    session.refresh(job)
    return optimization_to_response(job, now=db_now(session))

@router.get("/{job_id}/export")
def export_optimization(job_id: str, session: Session = Depends(get_db)) -> Response:
    job = session.get(OptimizationJob, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Optimization job not found")
    if job.result_json is None:
        raise HTTPException(status_code=409, detail=f"optimization has no result (status {job.status})")
    content = build_optimization_export_zip(optimization_to_detail(job, now=db_now(session)))
    return Response(content=content, media_type="application/zip",
                    headers={"Content-Disposition": f'attachment; filename="optimization-{job_id}.zip"'})
    
def _validate_initialization(session: Session, request: OptimizationCreate) -> None:
    if request.initialization != "surrogate" and request.search_mode != "surrogate_assisted":
        return
    use = ("surrogate-assisted search" if request.search_mode == "surrogate_assisted"
           else "surrogate warm start")
    if request.assumption_variants and request.initialization == "surrogate":
        all_issues: list[str] = []
        mapping = request.variant_surrogate_model_ids or {}
        for variant in request.assumption_variants:
            mid = mapping.get(variant.key)
            model = session.get(SurrogateModel, mid) if mid else None
            if model is None:
                raise HTTPException(
                    status_code=404,
                    detail=f"Surrogate model '{mid}' for variant '{variant.key}' not found",
                )
            if not model_is_usable(model, "ranking"):
                raise HTTPException(
                    status_code=409,
                    detail=f"{use} requires a current model accepted for ranking (variant '{variant.key}')",
                )
            v_req = variant_optimization_request(request, variant)
            v_issues = compatibility_issues(
                SurrogateDatasetCreate.model_validate(model.spec_json),
                list(model.targets_json),
                v_req,
            )
            all_issues.extend(f"[{variant.key}] {msg}" for msg in v_issues)
        if all_issues:
            raise HTTPException(status_code=422, detail={
                "code": "SURROGATE_CONTEXT_MISMATCH",
                "message": "The surrogate model(s) do not cover all assumption variants: " + "; ".join(all_issues),
                "issues": all_issues,
            })
        return

    model = session.get(SurrogateModel, request.surrogate_model_id)
    if model is None:
        raise HTTPException(status_code=404, detail="Surrogate model not found")
    if not model_is_usable(model, "ranking"):
        raise HTTPException(
            status_code=409,
            detail=f"{use} requires a current model accepted for ranking (ADR 0016)",
        )
    issues = compatibility_issues(SurrogateDatasetCreate.model_validate(model.spec_json),
                                  list(model.targets_json), request)
    if issues:
        raise HTTPException(status_code=422, detail={
            "code": "SURROGATE_CONTEXT_MISMATCH",
            "message": "The surrogate model does not cover this optimization: " + "; ".join(issues),
            "issues": issues,
        })