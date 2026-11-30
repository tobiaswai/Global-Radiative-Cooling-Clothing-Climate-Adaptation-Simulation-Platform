from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import Response
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.cities import get_city
from app.core.time import utc_now
from app.db.session import get_db
from app.models.optimization_job import OptimizationJob
from app.models.robustness import RobustnessStudy
from app.schemas.robustness import (
    DEFAULT_PRESET_KEYS,
    VARIANT_PRESETS,
    RobustnessEstimate,
    RobustnessStudyCreate,
    RobustnessStudyDetail,
    RobustnessStudyListResponse,
    RobustnessStudyResponse,
    VariantPresetCatalog,
)
from app.services.material_resolution import resolve_request_materials
from app.services.optimization.jobs import request_optimization_cancel
from app.services.optimization.robustness_export import build_robustness_export_zip
from app.services.optimization.robustness_jobs import study_children, study_to_detail, study_to_response
from app.services.optimization.search_space import build_search_space
from app.services.optimization.service import estimate_optimization
from app.worker.celery_app import celery_app
from app.worker.optimization_tasks import run_optimization_task
from app.worker.robustness_tasks import advance_robustness_study_task

router = APIRouter(prefix="/api/v1/robustness-studies", tags=["robustness"])
MATERIAL_FIELDS = ("control_material", "base_material")


def _prepare(session: Session, request: RobustnessStudyCreate) -> RobustnessStudyCreate:
    base = resolve_request_materials(session, request.base, fields=MATERIAL_FIELDS)
    try:
        get_city(base.city_id)
        build_search_space(base)  # independent of the variants
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail=str(error)) from error
    return request if base is request.base else request.model_copy(update={"base": base})


def _study_or_404(session: Session, study_id: str) -> RobustnessStudy:
    study = session.get(RobustnessStudy, study_id)
    if study is None:
        raise HTTPException(status_code=404, detail="Robustness study not found")
    return study


@router.get("/variant-presets", response_model=VariantPresetCatalog)
def variant_presets() -> VariantPresetCatalog:
    return VariantPresetCatalog(presets=list(VARIANT_PRESETS.values()), default_keys=list(DEFAULT_PRESET_KEYS))


@router.post("/estimate", response_model=RobustnessEstimate)
def estimate(request: RobustnessStudyCreate, session: Session = Depends(get_db)) -> RobustnessEstimate:
    request = _prepare(session, request)
    estimates = [estimate_optimization(request.variant_request(v)) for v in request.variants]
    k, samples = len(estimates), estimates[0].sample_count
    cross = (k * samples + k * (k + 1) * samples) if request.cross_evaluate else 0
    optimizer = sum(e.thermal_simulation_budget for e in estimates)
    return RobustnessEstimate(
        variant_count=k, optimizer_simulation_budget=optimizer, cross_evaluation_simulations=cross,
        total_simulation_budget=optimizer + cross, weather_requests=sum(e.weather_requests for e in estimates),
    )


@router.post("", response_model=RobustnessStudyResponse, status_code=status.HTTP_202_ACCEPTED)
def create_study(request: RobustnessStudyCreate, session: Session = Depends(get_db)) -> RobustnessStudyResponse:
    request = _prepare(session, request)
    study = RobustnessStudy(name=request.name, status="running", stage="submitting", progress=0,
                            request_json=request.model_dump(mode="json"), started_at=utc_now())
    session.add(study)
    session.flush()

    jobs: list[OptimizationJob] = []
    for variant in request.variants:
        child = request.variant_request(variant)
        job = OptimizationJob(
            name=child.name, city_id=child.city_id, status="queued", stage="queued", progress=0,
            request_json=child.model_dump(mode="json"),
            control_material_version_id=child.control_material.material_version_id,
            base_material_version_id=child.base_material.material_version_id,
            robustness_study_id=study.id, variant_key=variant.key,
        )
        session.add(job)
        jobs.append(job)
    session.commit()

    try:
        for job in jobs:
            job.celery_task_id = run_optimization_task.delay(job.id).id
        study.stage = "optimizing"
        session.commit()
    except Exception as error:  # noqa: BLE001
        now = utc_now()
        for job in jobs:
            if job.celery_task_id is None:
                job.status, job.stage, job.completed_at = "failed", "queue_submission_failed", now
                job.error_message = str(error)[:4000]
            else:
                request_optimization_cancel(job, now)
        study.status, study.stage, study.completed_at = "failed", "queue_submission_failed", now
        study.error_message = str(error)[:4000]
        session.commit()
        raise HTTPException(status_code=503, detail=f"Unable to submit variant optimizations: {error}") from error

    session.refresh(study)
    return study_to_response(study)


@router.get("", response_model=RobustnessStudyListResponse)
def list_studies(limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0),
                 session: Session = Depends(get_db)) -> RobustnessStudyListResponse:
    total = session.scalar(select(func.count()).select_from(RobustnessStudy)) or 0
    studies = session.scalars(select(RobustnessStudy).order_by(RobustnessStudy.created_at.desc())
                              .offset(offset).limit(limit)).all()
    return RobustnessStudyListResponse(items=[study_to_response(s) for s in studies],
                                       total=total, limit=limit, offset=offset)


@router.get("/{study_id}", response_model=RobustnessStudyDetail)
def get_study(study_id: str, session: Session = Depends(get_db)) -> RobustnessStudyDetail:
    study = _study_or_404(session, study_id)
    return study_to_detail(study, study_children(session, study_id))


@router.post("/{study_id}/cancel", response_model=RobustnessStudyResponse)
def cancel_study(study_id: str, session: Session = Depends(get_db)) -> RobustnessStudyResponse:
    study = _study_or_404(session, study_id)
    if study.status != "running":
        raise HTTPException(status_code=409, detail=f"study is {study.status}")
    now = utc_now()
    study.cancel_requested_at = now
    study.status, study.stage = "cancelling", "cancelling_variants"
    for job in study_children(session, study_id):
        if request_optimization_cancel(job, now) and job.celery_task_id:
            celery_app.control.revoke(job.celery_task_id, terminate=False)
    session.commit()
    try:
        advance_robustness_study_task.delay(study_id)
    except Exception:  # noqa: BLE001 - the beat task advances it anyway
        pass
    session.refresh(study)
    return study_to_response(study)


@router.get("/{study_id}/export")
def export_study(study_id: str, session: Session = Depends(get_db)) -> Response:
    study = _study_or_404(session, study_id)
    if study.result_json is None:
        raise HTTPException(status_code=409, detail=f"study has no result (status {study.status})")
    content = build_robustness_export_zip(study_to_detail(study, study_children(session, study_id)))
    return Response(content=content, media_type="application/zip",
                    headers={"Content-Disposition": f'attachment; filename="robustness-{study_id}.zip"'})