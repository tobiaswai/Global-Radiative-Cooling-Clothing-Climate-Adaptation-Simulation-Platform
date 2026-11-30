"""ORM -> response conversion for robustness studies."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.optimization_job import OptimizationJob
from app.models.robustness import RobustnessStudy
from app.schemas.robustness import (
    RobustnessChild,
    RobustnessResult,
    RobustnessStudyCreate,
    RobustnessStudyDetail,
    RobustnessStudyResponse,
)

TERMINAL_STUDY = frozenset({"completed", "partial_completed", "failed", "cancelled"})


def study_children(session: Session, study_id: str) -> list[OptimizationJob]:
    return list(session.scalars(
        select(OptimizationJob)
        .where(OptimizationJob.robustness_study_id == study_id)
        .order_by(OptimizationJob.created_at, OptimizationJob.id)
    ).all())


def study_to_response(study: RobustnessStudy) -> RobustnessStudyResponse:
    return RobustnessStudyResponse(
        id=study.id, name=study.name, status=study.status, stage=study.stage, progress=study.progress,
        variant_count=len((study.request_json or {}).get("variants", [])),
        error_message=study.error_message, created_at=study.created_at, updated_at=study.updated_at,
        started_at=study.started_at, completed_at=study.completed_at,
        cancel_requested_at=study.cancel_requested_at,
    )


def study_to_detail(study: RobustnessStudy, children: list[OptimizationJob]) -> RobustnessStudyDetail:
    request = RobustnessStudyCreate.model_validate(study.request_json)
    labels = {v.key: v.label for v in request.variants}
    # Children are inserted in one transaction, so created_at is identical (PostgreSQL now() is the
    # transaction start) and the uuid tie-break is random. Order by the request instead.
    order = {v.key: i for i, v in enumerate(request.variants)}
    ordered = sorted(children, key=lambda job: (order.get(job.variant_key or "", len(order)), job.id))
    return RobustnessStudyDetail(
        **study_to_response(study).model_dump(),
        request=request,
        children=[
            RobustnessChild(
                optimization_id=job.id, variant_key=job.variant_key,
                label=labels.get(job.variant_key or "", job.variant_key or "?"),
                status=job.status, stage=job.stage, progress=job.progress,
                evaluation_count=job.evaluation_count or 0,
                verdict=(job.result_json or {}).get("verdict"),
            )
            for job in ordered
        ],
        result=None if study.result_json is None else RobustnessResult.model_validate(study.result_json),
    )