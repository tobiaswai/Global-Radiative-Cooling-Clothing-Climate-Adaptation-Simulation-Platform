"""Robustness study coordination (Stage 17, ADR 0017).

Children are ordinary optimization jobs with the usual lease contract. This
module only advances the parent: it waits until every child is terminal, then
claims the study (running -> finalizing) and aggregates. A child that finishes
triggers robustness.advance; the beat task robustness.advance_all is the safety
net (queued children cancelled by the API, reaped children, lost messages).
"""

from __future__ import annotations

import asyncio
import logging
from datetime import timedelta
from time import perf_counter

from sqlalchemy import func, select, update

from app.core.config import settings
from app.core.time import utc_now
from app.db.session import SessionLocal
from app.models.optimization_job import OptimizationJob
from app.models.robustness import RobustnessStudy
from app.schemas.optimization import OptimizationCreate, OptimizationResult
from app.schemas.robustness import MIN_VARIANTS, RobustnessStudyCreate
from app.services.optimization.robustness import VariantRun, build_robustness_result, run_cross_evaluation
from app.services.stored_requests import load_stored_request
from app.worker.celery_app import celery_app

logger = logging.getLogger(__name__)

ROBUSTNESS_QUEUE = "default"
TERMINAL_CHILD = frozenset({"completed", "failed", "cancelled"})
ACTIVE_STUDY = ("running", "cancelling")
PROGRESS_SHARE_OF_CHILDREN = 0.9


def build_runs(request: RobustnessStudyCreate, children: list[OptimizationJob]) -> list[VariantRun]:
    variants = {v.key: v for v in request.variants}
    order = {v.key: i for i, v in enumerate(request.variants)}
    runs: list[VariantRun] = []
    for job in children:
        variant = variants.get(job.variant_key or "")
        if variant is None:
            continue
        result = (OptimizationResult.model_validate(job.result_json)
                  if job.status == "completed" and job.result_json else None)
        runs.append(VariantRun(variant, load_stored_request(OptimizationCreate, job.request_json),
                               job.id, job.status, result))
    return sorted(runs, key=lambda r: order[r.key])


def _finish(study_id: str, **values) -> None:
    with SessionLocal() as session:
        session.execute(
            update(RobustnessStudy)
            .where(RobustnessStudy.id == study_id, RobustnessStudy.status == "finalizing")
            .values(completed_at=func.now(), **values)
        )
        session.commit()


def advance_study(study_id: str) -> dict:
    with SessionLocal() as session:
        study = session.get(RobustnessStudy, study_id, with_for_update=True)
        if study is None:
            return {"study_id": study_id, "status": "missing"}
        if study.status not in ACTIVE_STUDY:
            session.commit()
            return {"study_id": study_id, "status": study.status}

        children = list(session.scalars(
            select(OptimizationJob).where(OptimizationJob.robustness_study_id == study_id)
        ).all())
        if not children:
            study.status, study.stage, study.completed_at = "failed", "failed", utc_now()
            study.error_message = "study has no child optimization jobs"
            session.commit()
            return {"study_id": study_id, "status": "failed"}

        finished = [c for c in children if c.status in TERMINAL_CHILD]
        study.progress = min(90, round(
            sum(100 if c.status in TERMINAL_CHILD else c.progress for c in children)
            / len(children) * PROGRESS_SHARE_OF_CHILDREN
        ))
        if len(finished) < len(children):
            study.stage = f"optimizing ({len(finished)}/{len(children)} variants finished)"
            session.commit()
            return {"study_id": study_id, "status": "waiting"}

        if study.cancel_requested_at is not None:
            study.status, study.stage, study.completed_at = "cancelled", "cancelled", utc_now()
            session.commit()
            return {"study_id": study_id, "status": "cancelled"}

        request = RobustnessStudyCreate.model_validate(study.request_json)
        runs = build_runs(request, children)
        study.status = "finalizing"
        study.stage = "cross_evaluating" if request.cross_evaluate else "aggregating"
        study.finalize_started_at = utc_now()
        session.commit()

    started = perf_counter()
    completed = [r for r in runs if r.result is not None]
    if len(completed) < MIN_VARIANTS:
        _finish(study_id, status="failed", stage="failed",
                error_message=f"only {len(completed)} variant(s) completed; at least {MIN_VARIANTS} are needed")
        return {"study_id": study_id, "status": "failed"}

    try:
        cross = asyncio.run(run_cross_evaluation(request.base, runs)) if request.cross_evaluate else None
        result = build_robustness_result(request, runs, cross, started)
    except Exception as error:  # noqa: BLE001
        logger.exception("robustness study %s failed during finalization", study_id)
        _finish(study_id, status="failed", stage="failed", error_message=str(error)[:4000])
        return {"study_id": study_id, "status": "failed"}

    status = "completed" if len(completed) == len(runs) else "partial_completed"
    _finish(study_id, status=status, stage=status, progress=100,
            result_json=result.model_dump(mode="json"), error_message=None)
    return {"study_id": study_id, "status": status}


@celery_app.task(name="robustness.advance", acks_late=True, reject_on_worker_lost=True)
def advance_robustness_study_task(study_id: str) -> dict:
    return advance_study(study_id)


@celery_app.task(name="robustness.advance_all")
def advance_all_robustness_studies() -> dict:
    cutoff = utc_now() - timedelta(seconds=settings.ROBUSTNESS_FINALIZE_TIMEOUT_SECONDS)
    with SessionLocal() as session:
        retried = session.scalars(
            update(RobustnessStudy)
            .where(RobustnessStudy.status == "finalizing", RobustnessStudy.finalize_started_at < cutoff)
            .values(status="running", stage="finalize_retry")
            .returning(RobustnessStudy.id)
        ).all()
        active = session.scalars(select(RobustnessStudy.id).where(RobustnessStudy.status.in_(ACTIVE_STUDY))).all()
        session.commit()
    for study_id in active:
        advance_robustness_study_task.apply_async(args=[study_id], queue=ROBUSTNESS_QUEUE)
    return {"advanced": list(active), "finalize_retried": list(retried)}