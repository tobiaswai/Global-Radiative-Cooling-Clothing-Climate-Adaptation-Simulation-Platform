# Backend – 06_workers

## Directory Structure
```text
backend/app/worker/__init__.py
backend/app/worker/atlas_tasks.py
backend/app/worker/celery_app.py
backend/app/worker/optimization_tasks.py
backend/app/worker/robustness_tasks.py
backend/app/worker/surrogate_tasks.py
backend/app/worker/tasks.py
backend/app/worker/weather_tasks.py
```

---

## Source Code

### File: `backend/app/worker/__init__.py`
```python

```

### File: `backend/app/worker/atlas_tasks.py`
```python
"""Build the day context of a surrogate climate atlas (Stage 18, ADR 0018)."""

from __future__ import annotations

import asyncio
import logging
import time

from sqlalchemy import func, select, update

from app.db.session import SessionLocal
from app.models.surrogate import SurrogateAtlas, SurrogateModel
from app.schemas.atlas import AtlasCreate
from app.services.surrogate.atlas import build_atlas_context
from app.services.surrogate.dataset_io import atlas_path, write_frame
from app.services.surrogate.generation import SurrogateCancelled
from app.services.surrogate.registry import load_bundle
from app.worker.celery_app import celery_app

logger = logging.getLogger(__name__)

ATLAS_HEARTBEAT_SECONDS = 5.0


class _AtlasReporter:
    """Throttled progress writes; raises SurrogateCancelled when a cancel was requested."""

    def __init__(self, atlas_id: str) -> None:
        self.atlas_id = atlas_id
        self.last = 0.0

    def __call__(self, progress: int, stage: str) -> None:
        if time.monotonic() - self.last < ATLAS_HEARTBEAT_SECONDS:
            return
        self.last = time.monotonic()
        with SessionLocal() as session:
            row = session.execute(
                select(SurrogateAtlas.status, SurrogateAtlas.cancel_requested_at)
                .where(SurrogateAtlas.id == self.atlas_id)
            ).one_or_none()
            if row is None or row.cancel_requested_at is not None or row.status != "running":
                raise SurrogateCancelled()
            session.execute(update(SurrogateAtlas).where(SurrogateAtlas.id == self.atlas_id)
                            .values(progress=max(0, min(99, int(progress))), stage=stage[:100]))
            session.commit()


def _finish(atlas_id: str, **values) -> None:
    with SessionLocal() as session:
        session.execute(update(SurrogateAtlas).where(SurrogateAtlas.id == atlas_id)
                        .values(completed_at=func.now(), **values))
        session.commit()


@celery_app.task(bind=True, name="surrogate.build_atlas", acks_late=True, reject_on_worker_lost=True)
def build_atlas_task(self, atlas_id: str) -> dict:
    with SessionLocal() as session:
        claimed = session.execute(
            update(SurrogateAtlas)
            .where(SurrogateAtlas.id == atlas_id, SurrogateAtlas.status == "queued")
            .values(status="running", stage="starting", started_at=func.now())
            .returning(SurrogateAtlas.id)
        ).scalar_one_or_none()
        session.commit()
        if claimed is None:
            return {"atlas_id": atlas_id, "status": "skipped"}
        atlas = session.get(SurrogateAtlas, atlas_id)
        request = AtlasCreate.model_validate(atlas.request_json)
        model = session.get(SurrogateModel, atlas.model_id) if atlas.model_id else None
        artifact = None if model is None or not model.artifact_path else (model.artifact_path, model.artifact_sha256)

    if artifact is None:
        _finish(atlas_id, status="failed", stage="failed", error_message="surrogate model unavailable")
        return {"atlas_id": atlas_id, "status": "failed"}

    try:
        bundle = load_bundle(*artifact)
        output = asyncio.run(build_atlas_context(request, bundle, progress=_AtlasReporter(atlas_id)))
        path = atlas_path(atlas_id)
        sha = write_frame(output.frame, path)
    except SurrogateCancelled:
        _finish(atlas_id, status="cancelled", stage="cancelled")
        return {"atlas_id": atlas_id, "status": "cancelled"}
    except Exception as error:  # noqa: BLE001
        logger.exception("atlas %s failed", atlas_id)
        _finish(atlas_id, status="failed", stage="failed", error_message=str(error)[:4000])
        return {"atlas_id": atlas_id, "status": "failed"}

    _finish(atlas_id, status="completed", stage="completed", progress=100, context_path=str(path),
            context_sha256=sha, summary_json=output.summary.model_dump(mode="json"), error_message=None)
    return {"atlas_id": atlas_id, "status": "completed", "days": len(output.frame)}
```

### File: `backend/app/worker/celery_app.py`
```python
from celery import Celery
from kombu import Queue

from app.core.config import settings
from app.schemas.weather_pipeline import WEATHER_BEAT_POLL_SECONDS


celery_app = Celery(
    "radiative_cooling_worker",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
    include=["app.worker.tasks", "app.worker.optimization_tasks", "app.worker.surrogate_tasks",
             "app.worker.robustness_tasks", "app.worker.atlas_tasks", "app.worker.weather_tasks"],
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
    task_reject_on_worker_lost=True,
    worker_prefetch_multiplier=1,
    broker_connection_retry_on_startup=True,
    result_expires=3600,
    task_queues=(
        Queue("default"), Queue("global_standard"), Queue("global_large"),
        Queue("optimization"), Queue("surrogate"),
    ),
    task_default_queue="default",
    task_routes={
        "simulation.run_weather": {"queue": "default"},
        "global_batch.run_city": {"queue": "global_standard"},
        "optimization.run": {"queue": "optimization"},
        "surrogate.*": {"queue": "surrogate"},
        "robustness.*": {"queue": "default"},
        "weather.*": {"queue": "default"},
    },
)

# One entry per reaper task. Two entries pointing at the same task run it twice.
celery_app.conf.beat_schedule = {
    "reap-expired-city-leases": {
        "task": "global_batch.reap_expired_leases",
        "schedule": settings.LEASE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
    "reap-expired-job-leases": {
        "task": "simulation.reap_expired_leases",
        "schedule": settings.LEASE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
    "reap-expired-optimization-leases": {
        "task": "optimization.reap_expired_leases",
        "schedule": settings.LEASE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
        "reap-stuck-surrogate-work": {
        "task": "surrogate.reap_stuck",
        "schedule": settings.SURROGATE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
    "advance-robustness-studies": {
        "task": "robustness.advance_all",
        "schedule": settings.LEASE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
    # Stage 22 & 27 (ADR 0022, ADR 0027): polls every <=300 s and honors runtime
    # interval_seconds / enabled overrides from data/sites/weather_refresh_config.json.
    "refresh-recent-weather": {
        "task": "weather.refresh_recent",
        "schedule": min(settings.WEATHER_REFRESH_INTERVAL_SECONDS, WEATHER_BEAT_POLL_SECONDS),
        "options": {"queue": "default"},
    },
}
```

### File: `backend/app/worker/optimization_tasks.py`
```python
"""Inverse optimization task. Same lease/cancel contract as the other tasks.

Heartbeats are emitted from inside evaluate() (throttled), so a single long
generation can never outlive the lease TTL. Cancellation latency is bounded
by CITY_HEARTBEAT_SECONDS. No checkpoints: a reaped job restarts from scratch.
"""

from __future__ import annotations

import asyncio
import logging
import time

from celery import Task
from sqlalchemy import func, select

from app.core.config import settings
from app.core.time import utc_now
from app.db.session import SessionLocal
from app.models.optimization_job import OptimizationJob
from app.schemas.optimization import GenerationRecord, OptimizationCreate
from app.services.job_state import JobStatus, assert_job_transition
from app.services.leases import (
    acquire_optimization_lease,
    heartbeat_optimization_lease,
    release_optimization_lease,
)
from app.services.optimization.evaluator import MaterialEvaluator, prepare_samples
from app.services.optimization.runner import OptimizationCancelled
from app.services.optimization.service import execute_optimization
from app.worker.celery_app import celery_app
from app.worker.tasks import LeaseLostError, _owner_id
from app.services.stored_requests import load_stored_request

from app.models.surrogate import SurrogateModel
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.surrogate.jobs import model_is_usable
from app.services.optimization.warm_start import (
    build_variant_warm_start,
    build_warm_start,
    compatibility_issues,
    variant_optimization_request,
)
from app.services.surrogate.inference import bundle_is_stale
from app.services.surrogate.registry import SurrogateArtifactError, load_bundle
from app.services.surrogate.temporal import model_temporal, span_temporal_status, temporal_warning
from app.services.optimization.surrogate_assist import build_assisted_search, physics_fallback_report

logger = logging.getLogger(__name__)

OPTIMIZATION_QUEUE = "optimization"


class OptimizationReporter:
    """Throttled, owner-guarded writes of progress, history and cancel checks."""

    def __init__(self, job_id: str, owner: str) -> None:
        self.job_id = job_id
        self.owner = owner
        self.interval = settings.CITY_HEARTBEAT_SECONDS
        self.last = 0.0
        self.progress = 0
        self.stage = "initializing"
        self.history: list[dict] = []
        self.evaluations = 0

    def __call__(
        self,
        *,
        progress: int | None = None,
        stage: str | None = None,
        history_record: GenerationRecord | None = None,
        evaluations: int | None = None,
        force: bool = False,
    ) -> None:
        if progress is not None:
            self.progress = max(self.progress, min(99, int(progress)))
        if stage is not None:
            self.stage = stage
        if history_record is not None:
            self.history.append(history_record.model_dump(mode="json"))
            self.evaluations = history_record.evaluation_count
        if evaluations is not None:
            self.evaluations = evaluations

        if not force and time.monotonic() - self.last < self.interval:
            return
        self.flush()

    def flush(self) -> None:
        with SessionLocal() as session:
            row = session.execute(
                select(OptimizationJob.status, OptimizationJob.cancel_requested_at)
                .where(OptimizationJob.id == self.job_id)
            ).one_or_none()
            if row is None:
                raise RuntimeError(f"Optimization job not found: {self.job_id}")
            if row.cancel_requested_at is not None or row.status in {JobStatus.CANCELLING, JobStatus.CANCELLED}:
                raise OptimizationCancelled()

            ok = heartbeat_optimization_lease(
                session, self.job_id, self.owner,
                stage=self.stage[:100], progress=self.progress,
                history_json=list(self.history), evaluation_count=self.evaluations,
            )
        if not ok:
            raise LeaseLostError()
        self.last = time.monotonic()


def _finish(session, job_id: str, owner: str, target: JobStatus, **values) -> bool:
    current = session.scalar(
        select(OptimizationJob.status).where(
            OptimizationJob.id == job_id, OptimizationJob.lease_owner == owner
        )
    )
    if current is None:
        return False
    assert_job_transition(current, target)
    return heartbeat_optimization_lease(
        session, job_id, owner, status=target, stage=target, completed_at=func.now(), **values
    )


@celery_app.task(bind=True, name="optimization.run", acks_late=True, reject_on_worker_lost=True)
def run_optimization_task(self: Task, job_id: str) -> dict:
    owner = _owner_id(self)
    lease_lost = False

    with SessionLocal() as session:
        if not acquire_optimization_lease(session, job_id, owner):
            return {"job_id": job_id, "status": "skipped", "reason": "lease_not_acquired"}

    try:
        with SessionLocal() as session:
            job = session.get(OptimizationJob, job_id)
            if job is None:
                raise RuntimeError(f"Optimization job not found: {job_id}")
            request = load_stored_request(OptimizationCreate, job.request_json)
            ok = heartbeat_optimization_lease(
                session, job_id, owner,
                stage="preparing_samples", progress=1, error_message=None,
                history_json=[], evaluation_count=0, result_json=None,
                attempt=OptimizationJob.attempt + 1,
            )
        if not ok:
            raise LeaseLostError()

        reporter = OptimizationReporter(job_id, owner)

        preparation = asyncio.run(
            prepare_samples(request, progress=lambda p, s: reporter(progress=p, stage=s))
        )
        evaluator = MaterialEvaluator(
            request, preparation.samples,
            on_evaluation=lambda count: reporter(evaluations=count),
        )
        initial_population, initialization = None, None
        if request.initialization == "surrogate":
            reporter(stage="building_surrogate_initialization", force=True)
            initial_population, initialization = _surrogate_initialization(request, evaluator, preparation)
        search, search_report = None, None
        if request.search_mode == "surrogate_assisted":
            reporter(stage="building_surrogate_search", force=True)
            search, search_report = _surrogate_search(request, evaluator, preparation, reporter)
        result = execute_optimization(
            request, evaluator, preparation, report=reporter,
            initial_population=initial_population, initialization=initialization,
            search=search, search_report=search_report,
        )
        reporter(force=True)  # last cancel check, flush history

        with SessionLocal() as session:
            ok = _finish(
                session, job_id, owner, JobStatus.COMPLETED,
                progress=100, error_message=None,
                evaluation_count=result.evaluation_count,
                history_json=reporter.history,
                result_json=result.model_dump(mode="json"),
            )
        if not ok:
            raise LeaseLostError()
        return {"job_id": job_id, "status": "completed", "verdict": result.verdict}

    except LeaseLostError:
        lease_lost = True
        return {"job_id": job_id, "status": "lease_lost"}

    except OptimizationCancelled:
        with SessionLocal() as session:
            _finish(session, job_id, owner, JobStatus.CANCELLED)
        return {"job_id": job_id, "status": "cancelled"}

    except Exception as error:
        logger.exception("optimization job %s failed", job_id)
        with SessionLocal() as session:
            _finish(session, job_id, owner, JobStatus.FAILED, error_message=str(error)[:4000])
        raise

    finally:
        if not lease_lost:
            with SessionLocal() as session:
                release_optimization_lease(session, job_id, owner)
        _notify_robustness_study(job_id)


@celery_app.task(name="optimization.reap_expired_leases")
def reap_expired_optimization_leases() -> dict:
    requeued: list[str] = []
    failed: list[str] = []

    with SessionLocal() as session:
        stale = session.scalars(
            select(OptimizationJob)
            .where(
                OptimizationJob.status.in_([JobStatus.RUNNING, JobStatus.CANCELLING]),
                OptimizationJob.lease_expires_at < func.now(),
            )
            .with_for_update(skip_locked=True)
        ).all()

        for job in stale:
            if job.status == JobStatus.CANCELLING:
                assert_job_transition(job.status, JobStatus.CANCELLED)
                job.status, job.stage, job.completed_at = JobStatus.CANCELLED, "cancelled", utc_now()
            elif job.attempt < settings.CITY_MAX_RETRIES:
                assert_job_transition(job.status, JobStatus.QUEUED)
                job.status, job.stage = JobStatus.QUEUED, "retry_scheduled"
                requeued.append(job.id)
            else:
                assert_job_transition(job.status, JobStatus.FAILED)
                job.status, job.stage = JobStatus.FAILED, "failed"
                job.error_message = f"lease expired after {job.attempt} attempt(s)"
                job.completed_at = utc_now()
                failed.append(job.id)
            job.lease_owner = None
            job.lease_expires_at = None

        session.commit()

    for job_id in requeued:
        run_optimization_task.apply_async(args=[job_id], queue=OPTIMIZATION_QUEUE)

    return {"requeued": requeued, "failed": failed}

def _surrogate_initialization(request: OptimizationCreate, evaluator, preparation):
    """(population | None, report). Any problem falls back to Latin hypercube with a warning."""
    if request.assumption_variants:
        mapping = dict(request.variant_surrogate_model_ids or {})
        try:
            meta_by_variant: dict[str, tuple[str, str, str, list[int], bool]] = {}
            with SessionLocal() as session:
                for variant in request.assumption_variants:
                    mid = mapping.get(variant.key)
                    model = session.get(SurrogateModel, mid) if mid else None
                    if model is None or not model.artifact_path or not model_is_usable(model, "ranking"):
                        raise ValueError(
                            f"variant '{variant.key}' surrogate model is missing, stale or not accepted for ranking"
                        )
                    years, validated = model_temporal(model, "ranking")
                    meta_by_variant[variant.key] = (
                        model.id,
                        model.artifact_path,
                        model.artifact_sha256,
                        years,
                        validated,
                    )
            bundles_by_variant: dict[str, tuple[str, dict]] = {}
            all_issues: list[str] = []
            year_label = f"{request.year}–{request.year + 1}" if request.cross_year else request.year
            temporal_notes: list[str] = []
            for variant in request.assumption_variants:
                mid, path, sha, years, validated = meta_by_variant[variant.key]
                bundle = load_bundle(path, sha)
                spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
                v_issues = compatibility_issues(
                    spec, bundle["targets"], variant_optimization_request(request, variant)
                )
                if bundle_is_stale(bundle, spec):
                    v_issues.append("model is stale")
                all_issues.extend(f"[{variant.key}] {msg}" for msg in v_issues)
                bundles_by_variant[variant.key] = (mid, bundle)
                note = temporal_warning(span_temporal_status(request.spanned_years, years, validated), year_label, years)
                if note:
                    temporal_notes.append(f"[{variant.key}] {note}")
            if all_issues:
                raise ValueError("; ".join(all_issues))
            warm = build_variant_warm_start(request, evaluator, preparation.samples, bundles_by_variant)
            warm.report["warnings"].extend(temporal_notes)
            return warm.population, warm.report
        except (ValueError, KeyError, SurrogateArtifactError) as error:
            return None, {
                "strategy": "latinhypercube",
                "requested": "surrogate",
                "model_id": next(iter(mapping.values()), None),
                "variant_model_ids": mapping,
                "warnings": [f"surrogate initialization unavailable, fell back to Latin hypercube: {error}"],
            }

    try:
        with SessionLocal() as session:
            model = session.get(SurrogateModel, request.surrogate_model_id)
            if model is None or not model.artifact_path or not model_is_usable(model, "ranking"):
                raise ValueError("surrogate model is missing, stale or not accepted for ranking")
            path, sha, model_id = model.artifact_path, model.artifact_sha256, model.id
            years, validated = model_temporal(model, "ranking")
        bundle = load_bundle(path, sha)
        spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
        issues = compatibility_issues(spec, bundle["targets"], request)
        if bundle_is_stale(bundle, spec):
            issues.append("model is stale")
        if issues:
            raise ValueError("; ".join(issues))
        warm = build_warm_start(request, evaluator, preparation.samples, bundle, model_id)
        year_label = f"{request.year}–{request.year + 1}" if request.cross_year else request.year
        note = temporal_warning(span_temporal_status(request.spanned_years, years, validated), year_label, years)
        if note:
            warm.report["warnings"].append(note)
        return warm.population, warm.report
    except (ValueError, SurrogateArtifactError) as error:
        return None, {
            "strategy": "latinhypercube", "requested": "surrogate",
            "model_id": request.surrogate_model_id,
            "warnings": [f"surrogate initialization unavailable, fell back to Latin hypercube: {error}"],
        }


def _surrogate_search(request: OptimizationCreate, evaluator, preparation, reporter):
    """(AssistedSearch | None, report). Any problem falls back to physics DE with a warning."""
    try:
        with SessionLocal() as session:
            model = session.get(SurrogateModel, request.surrogate_model_id)
            if model is None or not model.artifact_path or not model_is_usable(model, "ranking"):
                raise ValueError("surrogate model is missing, stale or not accepted for ranking")
            path, sha, model_id = model.artifact_path, model.artifact_sha256, model.id
            years, validated = model_temporal(model, "ranking")
        bundle = load_bundle(path, sha)
        spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
        issues = compatibility_issues(spec, bundle["targets"], request)
        if bundle_is_stale(bundle, spec):
            issues.append("model is stale")
        if issues:
            raise ValueError("; ".join(issues))
        build = build_assisted_search(
            request, evaluator, preparation.samples, bundle, model_id,
            tick=lambda: reporter(),
        )
        year_label = f"{request.year}–{request.year + 1}" if request.cross_year else request.year
        note = temporal_warning(span_temporal_status(request.spanned_years, years, validated), year_label, years)
        if note:
            build.report.warnings.append(note)
        return build.search, build.report
    except (ValueError, SurrogateArtifactError) as error:
        return None, physics_fallback_report(
            request, str(error), model_id=request.surrogate_model_id,
        )
        
def _notify_robustness_study(job_id: str) -> None:
    """Advance the parent study, if any. Never fails the optimization task."""
    try:
        with SessionLocal() as session:
            study_id = session.scalar(
                select(OptimizationJob.robustness_study_id).where(OptimizationJob.id == job_id)
            )
        if study_id:
            celery_app.send_task("robustness.advance", args=[study_id], queue="default")
    except Exception as error:  # noqa: BLE001
        logger.warning("could not notify robustness study for %s: %s", job_id, error)
```

### File: `backend/app/worker/robustness_tasks.py`
```python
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
```

### File: `backend/app/worker/surrogate_tasks.py`
```python
"""Surrogate dataset generation, anchors, training and screening (Stage 13-15).

Chunks and anchor files are idempotent: their content is a deterministic
function of the spec and the cached weather, written atomically.
"""

from __future__ import annotations

import asyncio
import logging
import time
from dataclasses import dataclass
from datetime import timedelta
from time import perf_counter

from sqlalchemy import func, select, update

from app.core.config import settings
from app.core.time import utc_now
from app.db.session import SessionLocal
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel, SurrogateScreening, SurrogateAtlas
from app.schemas.surrogate import (
    CURRENT_BUNDLE_FORMAT,
    ScreeningCreate,
    SurrogateDatasetCreate,
    SurrogateTrainingCreate,
)
from app.services.surrogate.context import current_fingerprint
from app.services.surrogate.dataset_io import (
    anchor_path, chunk_path, dataset_directory, load_frame, load_optional_frame,
    model_artifact_path, write_frame, write_json,
)
from app.services.surrogate.generation import (
    ANCHOR_FRAME_COLUMNS, SurrogateCancelled, generate_anchor_chunk, generate_chunk, materials_frame,
)
from app.services.surrogate.registry import load_bundle, save_bundle
from app.services.surrogate.screening import ScreeningInputs, run_screening
from app.services.surrogate.training import ANCHORED, build_bundle, train_and_validate
from app.services.surrogate.temporal import model_temporal, span_temporal_status, temporal_warning
from app.services.surrogate.anchors import ANCHOR_FORMAT_STATE, REGIME_FEATURE_SET
from app.services.surrogate.benchmark import (
    calibrate_single_core_physics_seconds,
    valid_chunk_physics_rate,
)
from app.services.two_node import MODEL_VERSION
from app.worker.celery_app import celery_app

logger = logging.getLogger(__name__)

SURROGATE_QUEUE = "surrogate"
CHUNK_RETRY_COUNTDOWN_SECONDS = 30
TERMINAL_CHUNK = {"completed", "failed", "cancelled"}
SCREENING_HEARTBEAT_SECONDS = 5.0


@dataclass
class _Claim:
    dataset_id: str
    city_id: str
    year: int
    month: int
    spec: SurrogateDatasetCreate | None
    outcome: str  # "run" | "cancelled" | "failed" | "skipped"


def _update_chunk(chunk_id: str, **values) -> None:
    with SessionLocal() as session:
        session.execute(update(SurrogateDatasetChunk).where(SurrogateDatasetChunk.id == chunk_id).values(**values))
        session.commit()


def _dataset_status(dataset_id: str) -> str | None:
    with SessionLocal() as session:
        return session.scalar(select(SurrogateDataset.status).where(SurrogateDataset.id == dataset_id))


def _count_anchored(session, dataset_id: str) -> int:
    return session.scalar(
        select(func.count()).select_from(SurrogateDatasetChunk).where(
            SurrogateDatasetChunk.dataset_id == dataset_id,
            SurrogateDatasetChunk.status == "completed",
            SurrogateDatasetChunk.anchor_file_path.is_not(None),
        )
    ) or 0


def _recount_anchors(dataset_id: str) -> None:
    with SessionLocal() as session:
        session.execute(update(SurrogateDataset).where(SurrogateDataset.id == dataset_id)
                        .values(anchored_chunks=_count_anchored(session, dataset_id)))
        session.commit()


def _claim_chunk(chunk_id: str) -> _Claim | None:
    with SessionLocal() as session:
        chunk = session.get(SurrogateDatasetChunk, chunk_id)
        if chunk is None:
            return None
        dataset = session.get(SurrogateDataset, chunk.dataset_id)
        claim = _Claim(chunk.dataset_id, chunk.city_id, chunk.year, chunk.month, None, "run")
        if chunk.status in TERMINAL_CHUNK:
            claim.outcome = "skipped"
        elif dataset.status == "cancelled":
            chunk.status, chunk.completed_at = "cancelled", utc_now()
            claim.outcome = "cancelled"
        elif dataset.model_version != MODEL_VERSION:
            chunk.status, chunk.completed_at = "failed", utc_now()
            chunk.error_message = f"physics changed since dataset creation ({dataset.model_version} -> {MODEL_VERSION})"
            claim.outcome = "failed"
        else:
            claim.spec = SurrogateDatasetCreate.model_validate(dataset.spec_json)
            chunk.status, chunk.started_at, chunk.error_message = "running", utc_now(), None
            chunk.attempt += 1
        session.commit()
        return claim


def finalize_dataset(dataset_id: str) -> None:
    with SessionLocal() as session:
        counts = dict(session.execute(
            select(SurrogateDatasetChunk.status, func.count())
            .where(SurrogateDatasetChunk.dataset_id == dataset_id)
            .group_by(SurrogateDatasetChunk.status)
        ).all())
        session.execute(update(SurrogateDataset).where(SurrogateDataset.id == dataset_id).values(
            completed_chunks=counts.get("completed", 0), failed_chunks=counts.get("failed", 0),
            anchored_chunks=_count_anchored(session, dataset_id),
        ))
        session.commit()
        if counts.get("queued", 0) + counts.get("running", 0):
            return

        claimed = session.execute(
            update(SurrogateDataset)
            .where(SurrogateDataset.id == dataset_id, SurrogateDataset.status == "running")
            .values(status="finalizing")
            .returning(SurrogateDataset.id)
        ).scalar_one_or_none()
        session.commit()
        if claimed is None:
            return

        dataset = session.get(SurrogateDataset, dataset_id)
        spec = SurrogateDatasetCreate.model_validate(dataset.spec_json)
        chunks = session.scalars(select(SurrogateDatasetChunk).where(
            SurrogateDatasetChunk.dataset_id == dataset_id, SurrogateDatasetChunk.status == "completed",
        )).all()
        rows = sum(c.row_count for c in chunks)

        directory = dataset_directory(dataset_id)
        write_frame(materials_frame(spec), directory / "materials.parquet")
        manifest_path = directory / "manifest.json"
        write_json(manifest_path, {
            "dataset_id": dataset_id, "spec": dataset.spec_json,
            "context_sha256": dataset.context_sha256, "model_version": dataset.model_version,
            "parameter_fingerprint": dataset.parameter_fingerprint, "row_count": rows,
            "materials_file": "materials.parquet",
            "chunks": [{"city_id": c.city_id, "year": c.year, "month": c.month, "rows": c.row_count,
                        "file": c.file_path, "sha256": c.file_sha256,
                        "anchor_file": c.anchor_file_path, "anchor_sha256": c.anchor_file_sha256,
                        "weather_payload_sha256": c.weather_payload_sha256,
                        "skipped_samples": len(c.skipped_json or [])} for c in chunks],
        })

        failed = counts.get("failed", 0)
        dataset.row_count = rows
        dataset.manifest_path = str(manifest_path)
        dataset.completed_at = utc_now()
        dataset.status = "failed" if rows == 0 else ("partial_completed" if failed else "completed")
        if rows == 0:
            dataset.error_message = "no rows were generated"
        session.commit()


@celery_app.task(bind=True, name="surrogate.generate_chunk", acks_late=True,
                 reject_on_worker_lost=True, max_retries=3)
def generate_dataset_chunk_task(self, chunk_id: str) -> dict:
    claim = _claim_chunk(chunk_id)
    if claim is None:
        return {"chunk_id": chunk_id, "status": "missing"}
    if claim.outcome != "run":
        finalize_dataset(claim.dataset_id)
        return {"chunk_id": chunk_id, "status": claim.outcome}

    started = perf_counter()
    try:
        output = asyncio.run(generate_chunk(
            claim.spec, claim.city_id, claim.month, year=claim.year,
            should_cancel=lambda: _dataset_status(claim.dataset_id) == "cancelled",
        ))
        file_path = file_sha = anchor_file = anchor_sha = None
        if not output.frame.empty:
            path = chunk_path(claim.dataset_id, claim.city_id, claim.month, year=claim.year)
            file_sha, file_path = write_frame(output.frame, path), str(path)
        if not output.anchors.empty:
            apath = anchor_path(claim.dataset_id, claim.city_id, claim.month, year=claim.year)
            anchor_sha, anchor_file = write_frame(output.anchors, apath), str(apath)
    except SurrogateCancelled:
        _update_chunk(chunk_id, status="cancelled", completed_at=utc_now())
        finalize_dataset(claim.dataset_id)
        return {"chunk_id": chunk_id, "status": "cancelled"}
    except Exception as error:  # noqa: BLE001
        logger.exception("surrogate chunk %s failed", chunk_id)
        if self.request.retries < self.max_retries:
            _update_chunk(chunk_id, status="queued", error_message=str(error)[:4000])
            raise self.retry(exc=error, countdown=CHUNK_RETRY_COUNTDOWN_SECONDS, queue=SURROGATE_QUEUE)
        _update_chunk(chunk_id, status="failed", error_message=str(error)[:4000], completed_at=utc_now())
        finalize_dataset(claim.dataset_id)
        return {"chunk_id": chunk_id, "status": "failed"}

    _update_chunk(
        chunk_id, status="completed", row_count=len(output.frame),
        simulation_count=output.simulation_count, file_path=file_path, file_sha256=file_sha,
        anchor_file_path=anchor_file, anchor_file_sha256=anchor_sha,
        weather_payload_sha256=output.weather_payload_sha256, skipped_json=output.skipped,
        anchor_format=ANCHOR_FORMAT_STATE if anchor_file else None,
        elapsed_seconds=round(perf_counter() - started, 3), completed_at=utc_now(),
    )
    finalize_dataset(claim.dataset_id)
    return {"chunk_id": chunk_id, "status": "completed", "rows": len(output.frame)}


@celery_app.task(bind=True, name="surrogate.backfill_anchors", acks_late=True,
                 reject_on_worker_lost=True, max_retries=2)
def backfill_chunk_anchors_task(self, chunk_id: str, include_state: bool = False) -> dict:
    """Add physics anchors and optional Stage 20 state features."""
    with SessionLocal() as session:
        chunk = session.get(SurrogateDatasetChunk, chunk_id)
        if chunk is None or chunk.status != "completed" or chunk.file_path is None:
            return {"chunk_id": chunk_id, "status": "skipped"}
        has_state = (chunk.anchor_format or 0) >= ANCHOR_FORMAT_STATE
        if chunk.anchor_file_path and (has_state or not include_state):
            return {"chunk_id": chunk_id, "status": "skipped"}
        dataset = session.get(SurrogateDataset, chunk.dataset_id)
        if dataset.model_version != MODEL_VERSION:
            chunk.error_message = "anchor backfill refused: dataset is stale"
            session.commit()
            return {"chunk_id": chunk_id, "status": "stale"}
        spec = SurrogateDatasetCreate.model_validate(dataset.spec_json)
        dataset_id, city_id, year, month = dataset.id, chunk.city_id, chunk.year, chunk.month
        expected_sha = chunk.weather_payload_sha256

    try:
        output = asyncio.run(generate_anchor_chunk(spec, city_id, month, year=year))
    except Exception as error:  # noqa: BLE001
        logger.exception("anchor backfill %s failed", chunk_id)
        if self.request.retries < self.max_retries:
            raise self.retry(exc=error, countdown=CHUNK_RETRY_COUNTDOWN_SECONDS, queue=SURROGATE_QUEUE)
        _update_chunk(chunk_id, error_message=f"anchor backfill failed: {error}"[:4000])
        return {"chunk_id": chunk_id, "status": "failed"}

    if expected_sha and output.weather_payload_sha256 != expected_sha:
        _update_chunk(chunk_id, error_message="anchor backfill refused: weather payload changed since generation")
        return {"chunk_id": chunk_id, "status": "weather_changed"}

    path = anchor_path(dataset_id, city_id, month, year=year)
    sha = write_frame(output.anchors, path)
    _update_chunk(chunk_id, anchor_file_path=str(path), anchor_file_sha256=sha,
                  anchor_format=ANCHOR_FORMAT_STATE)
    _recount_anchors(dataset_id)
    return {"chunk_id": chunk_id, "status": "completed", "anchors": len(output.anchors)}


@celery_app.task(bind=True, name="surrogate.train", acks_late=True, reject_on_worker_lost=True)
def train_surrogate_task(self, model_id: str) -> dict:
    with SessionLocal() as session:
        claimed = session.execute(
            update(SurrogateModel)
            .where(SurrogateModel.id == model_id, SurrogateModel.status == "queued")
            .values(status="training", started_at=func.now())
            .returning(SurrogateModel.id)
        ).scalar_one_or_none()
        session.commit()
        if claimed is None:
            return {"model_id": model_id, "status": "skipped"}

        model = session.get(SurrogateModel, model_id)
        training = SurrogateTrainingCreate.model_validate(model.training_spec_json)
        spec = SurrogateDatasetCreate.model_validate(model.spec_json)
        chunks = session.scalars(select(SurrogateDatasetChunk).where(
            SurrogateDatasetChunk.dataset_id == model.dataset_id,
            SurrogateDatasetChunk.status == "completed",
            SurrogateDatasetChunk.file_path.is_not(None),
        )).all()
        files = [c.file_path for c in chunks]
        anchor_files = [c.anchor_file_path for c in chunks if c.anchor_file_path]
        state_missing = sum(1 for c in chunks if (c.anchor_format or 0) < ANCHOR_FORMAT_STATE)
        phys_rate = valid_chunk_physics_rate(chunks)
        dataset_id, fingerprint = model.dataset_id, model.parameter_fingerprint
        dataset_version = session.scalar(
            select(SurrogateDataset.model_version).where(SurrogateDataset.id == model.dataset_id)
        )

    def fail(message: str) -> dict:
        with SessionLocal() as session:
            session.execute(update(SurrogateModel).where(SurrogateModel.id == model_id).values(
                status="failed", error_message=message[:4000], completed_at=func.now()))
            session.commit()
        return {"model_id": model_id, "status": "failed"}

    if dataset_version != MODEL_VERSION or fingerprint != current_fingerprint(spec):
        return fail("dataset is stale: physics or parameters changed since generation")
    if training.target_mode == ANCHORED and len(anchor_files) < len(files):
        return fail(f"{len(files) - len(anchor_files)} chunk(s) have no anchors; run backfill-anchors first")
    if training.feature_set == REGIME_FEATURE_SET and state_missing:
        return fail(f"{state_missing} chunk(s) have no anchor state features; "
                    "run backfill-anchors?include_state=true first")

    try:
        frame = load_frame(files)
        anchors = load_optional_frame(anchor_files, ANCHOR_FRAME_COLUMNS) if training.target_mode == ANCHORED else None
        if phys_rate is None:
            phys_rate = calibrate_single_core_physics_seconds(spec)
        outcome = train_and_validate(
            frame, spec, training, anchors=anchors,
            physics_seconds_per_simulation=phys_rate,
        )
        bundle = build_bundle(outcome, spec=spec, training=training, model_id=model_id, dataset_id=dataset_id)
        path = model_artifact_path(model_id)
        sha = save_bundle(bundle, path)
    except Exception as error:  # noqa: BLE001
        logger.exception("surrogate training %s failed", model_id)
        return fail(str(error))

    with SessionLocal() as session:
        session.execute(update(SurrogateModel).where(SurrogateModel.id == model_id).values(
            status="completed", accepted=outcome.report.passed,
            accepted_uses=list(outcome.report.accepted_uses),
            bundle_format=CURRENT_BUNDLE_FORMAT,
            report_json=outcome.report.model_dump(mode="json"),
            artifact_path=str(path), artifact_sha256=sha, completed_at=func.now(), error_message=None,
        ))
        session.commit()
    return {"model_id": model_id, "status": "completed", "accepted": outcome.report.passed}


class _ScreeningReporter:
    """Throttled progress writes; raises SurrogateCancelled when a cancel was requested."""

    def __init__(self, screening_id: str) -> None:
        self.screening_id = screening_id
        self.last = 0.0

    def __call__(self, progress: int, stage: str) -> None:
        if time.monotonic() - self.last < SCREENING_HEARTBEAT_SECONDS:
            return
        self.last = time.monotonic()
        with SessionLocal() as session:
            row = session.execute(
                select(SurrogateScreening.status, SurrogateScreening.cancel_requested_at)
                .where(SurrogateScreening.id == self.screening_id)
            ).one_or_none()
            if row is None or row.cancel_requested_at is not None or row.status != "running":
                raise SurrogateCancelled()
            session.execute(update(SurrogateScreening).where(SurrogateScreening.id == self.screening_id)
                            .values(progress=max(0, min(99, int(progress))), stage=stage[:100]))
            session.commit()


def _finish_screening(screening_id: str, **values) -> None:
    with SessionLocal() as session:
        session.execute(update(SurrogateScreening).where(SurrogateScreening.id == screening_id)
                        .values(completed_at=func.now(), **values))
        session.commit()


@celery_app.task(bind=True, name="surrogate.screen", acks_late=True, reject_on_worker_lost=True)
def run_screening_task(self, screening_id: str) -> dict:
    with SessionLocal() as session:
        claimed = session.execute(
            update(SurrogateScreening)
            .where(SurrogateScreening.id == screening_id, SurrogateScreening.status == "queued")
            .values(status="running", stage="starting", started_at=func.now())
            .returning(SurrogateScreening.id)
        ).scalar_one_or_none()
        session.commit()
        if claimed is None:
            return {"screening_id": screening_id, "status": "skipped"}
        screening = session.get(SurrogateScreening, screening_id)
        request = ScreeningCreate.model_validate(screening.request_json)
        model = session.get(SurrogateModel, request.model_id)
        artifact = None if model is None else (model.artifact_path, model.artifact_sha256, model.id)
        temporal = model_temporal(model, "ranking") if model is not None else ([], False)

    if artifact is None or artifact[0] is None:
        _finish_screening(screening_id, status="failed", stage="failed", error_message="surrogate model unavailable")
        return {"screening_id": screening_id, "status": "failed"}

    try:
        bundle = load_bundle(artifact[0], artifact[1])
        result = asyncio.run(run_screening(
            ScreeningInputs(request=request, bundle=bundle, model_id=artifact[2]),
            progress=_ScreeningReporter(screening_id),
        ))
        status = span_temporal_status(request.spanned_years, *temporal)
        year_label = f"{request.year}–{request.year + 1}" if request.cross_year else request.year
        note = temporal_warning(status, year_label, temporal[0])
        result = result.model_copy(update={
            "temporal_status": status,
            "warnings": [*result.warnings, *([note] if note else [])],
        })
    except SurrogateCancelled:
        _finish_screening(screening_id, status="cancelled", stage="cancelled")
        return {"screening_id": screening_id, "status": "cancelled"}
    except Exception as error:  # noqa: BLE001
        logger.exception("screening %s failed", screening_id)
        _finish_screening(screening_id, status="failed", stage="failed", error_message=str(error)[:4000])
        return {"screening_id": screening_id, "status": "failed"}

    _finish_screening(screening_id, status="completed", stage="completed", progress=100,
                      result_json=result.model_dump(mode="json"), error_message=None)
    return {"screening_id": screening_id, "status": "completed"}


@celery_app.task(name="surrogate.reap_stuck")
def reap_stuck_surrogate_work() -> dict:
    """Recover chunks, training runs and screenings whose worker died (Stage 14/15)."""
    now = utc_now()
    chunk_cutoff = now - timedelta(seconds=settings.SURROGATE_CHUNK_TIMEOUT_SECONDS)
    long_cutoff = now - timedelta(seconds=settings.SURROGATE_TRAINING_TIMEOUT_SECONDS)
    requeued: list[str] = []
    exhausted: set[str] = set()

    with SessionLocal() as session:
        stuck = session.scalars(
            select(SurrogateDatasetChunk)
            .where(SurrogateDatasetChunk.status == "running",
                   SurrogateDatasetChunk.started_at < chunk_cutoff)
            .with_for_update(skip_locked=True)
        ).all()
        for chunk in stuck:
            if chunk.attempt < settings.SURROGATE_CHUNK_MAX_ATTEMPTS:
                chunk.status = "queued"
                chunk.error_message = f"re-queued by reaper after attempt {chunk.attempt}"
                requeued.append(chunk.id)
            else:
                chunk.status, chunk.completed_at = "failed", now
                chunk.error_message = f"gave up after {chunk.attempt} attempt(s) without completion"
                exhausted.add(chunk.dataset_id)

        failed_models = session.scalars(
            update(SurrogateModel)
            .where(SurrogateModel.status == "training", SurrogateModel.started_at < long_cutoff)
            .values(status="failed", completed_at=func.now(),
                    error_message="training exceeded SURROGATE_TRAINING_TIMEOUT_SECONDS "
                                  "or its worker died; resubmit")
            .returning(SurrogateModel.id)
        ).all()
        failed_atlases = session.scalars(
            update(SurrogateAtlas)
            .where(SurrogateAtlas.status == "running", SurrogateAtlas.started_at < long_cutoff)
            .values(status="failed", stage="failed", completed_at=func.now(),
                    error_message="atlas build exceeded SURROGATE_TRAINING_TIMEOUT_SECONDS "
                                  "or its worker died; resubmit")
            .returning(SurrogateAtlas.id)
        ).all()
        failed_screenings = session.scalars(
            update(SurrogateScreening)
            .where(SurrogateScreening.status == "running", SurrogateScreening.started_at < long_cutoff)
            .values(status="failed", stage="failed", completed_at=func.now(),
                    error_message="screening exceeded SURROGATE_TRAINING_TIMEOUT_SECONDS "
                                  "or its worker died; resubmit")
            .returning(SurrogateScreening.id)
        ).all()
        session.commit()

    for chunk_id in requeued:
        generate_dataset_chunk_task.apply_async(args=[chunk_id], queue=SURROGATE_QUEUE)
    for dataset_id in exhausted:
        finalize_dataset(dataset_id)
    return {"requeued_chunks": requeued, "failed_models": list(failed_models),
            "failed_atlases": list(failed_atlases), "failed_screenings": list(failed_screenings), "finalized_datasets": sorted(exhausted)}
```

### File: `backend/app/worker/tasks.py`
```python
"""Celery tasks (Stage 9).

Both task families share one reliability contract:

* a row-level lease is acquired atomically before any work; a redelivered
  message that cannot acquire it exits silently (idempotent);
* every write is guarded by ``lease_owner == owner`` and rolled back when the
  guard fails; after ``LeaseLostError`` nothing is written;
* cancellation is cooperative and checked at every heartbeat;
* status changes go through ``job_state``;
* re-queued work keeps its original Celery queue.
"""

from __future__ import annotations

import asyncio
import logging
import os
import socket
import time

from celery import Task
from sqlalchemy import func, select, update

from app.core.config import settings
from app.core.time import utc_now
from app.db.session import SessionLocal
from app.models.global_batch import GlobalBatchJob, GlobalCityResult
from app.models.simulation_job import SimulationJob
from app.schemas.global_batch import GlobalBatchCreate, MonthlyAdaptationResult
from app.schemas.simulation import WeatherSimulationRequest
from app.services.annual_sampling import estimate_sample_count
from app.services.checkpoints import (
    CheckpointProvenance,
    load_resume_state,
    upsert_month_checkpoint,
)
from app.services.climate_adaptation import analyze_city_climate_adaptation
from app.services.execution_profile import resolve_queue_name
from app.services.global_batch_service import refresh_batch_status
from app.services.job_state import (
    BatchStatus,
    CityStatus,
    JobStatus,
    assert_batch_transition,
    assert_city_transition,
    assert_job_transition,
)
from app.services.leases import (
    acquire_city_lease,
    acquire_job_lease,
    heartbeat_city_lease,
    heartbeat_job_lease,
    release_city_lease,
    release_job_lease,
)
from app.services.result_storage import save_simulation_result
from app.services.weather_simulation import execute_weather_simulation
from app.worker.celery_app import celery_app
from app.services.stored_requests import load_stored_request

logger = logging.getLogger(__name__)

SINGLE_JOB_QUEUE = "default"


class JobCancelledError(Exception):
    pass


class GlobalBatchCancelledError(Exception):
    pass


class LeaseLostError(Exception):
    """The lease was reaped or taken by another worker. Do not write anything."""


def _owner_id(task: Task) -> str:
    return f"{socket.gethostname()}:{os.getpid()}:{task.request.id}"


# ---------------------------------------------------------------------------
# Single simulation job helpers (kept for tests and ad-hoc tooling)
# ---------------------------------------------------------------------------

def update_job(job_id: str, **values: object) -> None:
    """Unconditional update. Not used by the task itself any more; the task
    writes through ``heartbeat_job_lease`` so writes are owner-guarded."""
    with SessionLocal() as session:
        job = session.get(SimulationJob, job_id)
        if job is None:
            raise RuntimeError(f"Simulation task not found:{job_id}")
        for field, value in values.items():
            setattr(job, field, value)
        session.commit()


def ensure_not_cancelled(job_id: str) -> None:
    with SessionLocal() as session:
        job = session.get(SimulationJob, job_id)
        if job is None:
            raise RuntimeError(f"Simulation task not found:{job_id}")
        if job.status in {JobStatus.CANCELLING, JobStatus.CANCELLED}:
            raise JobCancelledError()


def _finish_job_as_owner(session, job_id: str, owner: str, target: JobStatus, **values: object) -> bool:
    current = session.scalar(
        select(SimulationJob.status).where(
            SimulationJob.id == job_id, SimulationJob.lease_owner == owner
        )
    )
    if current is None:
        return False
    assert_job_transition(current, target)
    return heartbeat_job_lease(
        session, job_id, owner,
        status=target, stage=target, completed_at=func.now(), **values,
    )


@celery_app.task(
    bind=True,
    name="simulation.run_weather",
    acks_late=True,
    reject_on_worker_lost=True,
)
def run_weather_simulation_task(self: Task, job_id: str) -> dict:
    owner = _owner_id(self)
    lease_lost = False

    with SessionLocal() as session:
        if not acquire_job_lease(session, job_id, owner):
            return {"job_id": job_id, "status": "skipped", "reason": "lease_not_acquired"}

    try:
        with SessionLocal() as session:
            job = session.get(SimulationJob, job_id)
            if job is None:
                raise RuntimeError(f"Simulation task not found:{job_id}")
            request = load_stored_request(WeatherSimulationRequest, job.request_json)

            ok = heartbeat_job_lease(
                session, job_id, owner,
                stage="initializing", progress=2, error_message=None,
                attempt=SimulationJob.attempt + 1,
            )
        if not ok:
            lease_lost = True
            raise LeaseLostError()

        def report(progress: int, stage: str) -> None:
            nonlocal lease_lost
            ensure_not_cancelled(job_id)

            self.update_state(
                state="PROGRESS",
                meta={"job_id": job_id, "progress": progress, "stage": stage},
            )
            with SessionLocal() as session:
                beat_ok = heartbeat_job_lease(session, job_id, owner, stage=stage, progress=progress)
            if not beat_ok:
                lease_lost = True
                raise LeaseLostError()

        result = asyncio.run(execute_weather_simulation(request=request, progress_callback=report))

        report(95, "saving_result")
        result_path = save_simulation_result(job_id=job_id, result=result)

        with SessionLocal() as session:
            ensure_not_cancelled(job_id)
            ok = _finish_job_as_owner(
                session, job_id, owner, JobStatus.COMPLETED,
                progress=100,
                summary_json=result.summary.model_dump(mode="json"),
                result_path=str(result_path),
                error_message=None,
            )
        if not ok:
            lease_lost = True
            raise LeaseLostError()

        return {"job_id": job_id, "status": "completed"}

    except LeaseLostError:
        return {"job_id": job_id, "status": "lease_lost"}

    except JobCancelledError:
        with SessionLocal() as session:
            _finish_job_as_owner(session, job_id, owner, JobStatus.CANCELLED)
        return {"job_id": job_id, "status": "cancelled"}

    except Exception as error:
        logger.exception("simulation job %s failed", job_id)
        with SessionLocal() as session:
            _finish_job_as_owner(
                session, job_id, owner, JobStatus.FAILED,
                error_message=str(error)[:4000],
            )
        raise

    finally:
        if not lease_lost:
            with SessionLocal() as session:
                release_job_lease(session, job_id, owner)


@celery_app.task(name="simulation.reap_expired_leases")
def reap_expired_job_leases() -> dict:
    """Re-queue (or fail) single jobs whose worker died without releasing."""
    requeued: list[str] = []
    failed: list[str] = []

    with SessionLocal() as session:
        stale = session.scalars(
            select(SimulationJob)
            .where(
                SimulationJob.status.in_([JobStatus.RUNNING, JobStatus.CANCELLING]),
                SimulationJob.lease_expires_at < func.now(),
            )
            .with_for_update(skip_locked=True)
        ).all()

        for job in stale:
            if job.status == JobStatus.CANCELLING:
                assert_job_transition(job.status, JobStatus.CANCELLED)
                job.status = JobStatus.CANCELLED
                job.stage = "cancelled"
                job.completed_at = utc_now()
            elif job.attempt < settings.CITY_MAX_RETRIES:
                assert_job_transition(job.status, JobStatus.QUEUED)
                job.status = JobStatus.QUEUED
                job.stage = "retry_scheduled"
                requeued.append(job.id)
            else:
                assert_job_transition(job.status, JobStatus.FAILED)
                job.status = JobStatus.FAILED
                job.stage = "failed"
                job.error_message = f"lease expired after {job.attempt} attempt(s)"
                job.completed_at = utc_now()
                failed.append(job.id)
            job.lease_owner = None
            job.lease_expires_at = None

        session.commit()

    for job_id in requeued:
        run_weather_simulation_task.apply_async(args=[job_id], queue=SINGLE_JOB_QUEUE)

    return {"requeued": requeued, "failed": failed}


# ---------------------------------------------------------------------------
# Global batch city task
# ---------------------------------------------------------------------------

def _batch_cancel_requested(session, batch_id: str) -> bool:
    row = session.execute(
        select(GlobalBatchJob.status, GlobalBatchJob.cancel_requested_at)
        .where(GlobalBatchJob.id == batch_id)
    ).one_or_none()
    if row is None:
        raise RuntimeError(f"Global batch not found: {batch_id}")
    status, cancel_requested_at = row
    return cancel_requested_at is not None or status in {BatchStatus.CANCELLING, BatchStatus.CANCELLED}


def _finish_city_as_owner(session, city_result_id: str, owner: str, target: CityStatus, **values: object) -> bool:
    assert_city_transition(CityStatus.RUNNING, target)
    return heartbeat_city_lease(
        session, city_result_id, owner,
        status=target, stage=target, completed_at=func.now(), **values,
    )


def _fail_or_requeue_city(session, city_result_id: str, owner: str, error: Exception) -> bool:
    """True -> set back to queued and must be re-submitted; False -> terminal failed."""
    retry_count = session.scalar(
        select(GlobalCityResult.retry_count).where(
            GlobalCityResult.id == city_result_id, GlobalCityResult.lease_owner == owner
        )
    )
    if retry_count is None:
        return False  # not ours any more

    message = str(error)[:4000]

    if retry_count < settings.CITY_MAX_RETRIES:
        assert_city_transition(CityStatus.RUNNING, CityStatus.QUEUED)
        return heartbeat_city_lease(
            session, city_result_id, owner,
            status=CityStatus.QUEUED,
            stage="retry_scheduled",
            error_message=message,
            retry_count=GlobalCityResult.retry_count + 1,
        )

    _finish_city_as_owner(session, city_result_id, owner, CityStatus.FAILED, error_message=message)
    return False


@celery_app.task(
    bind=True,
    name="global_batch.run_city",
    acks_late=True,
    reject_on_worker_lost=True,
)
def run_global_city_analysis_task(self: Task, city_result_id: str) -> dict:
    owner = _owner_id(self)
    batch_id: str | None = None
    queue_name = "global_standard"
    lease_lost = False

    with SessionLocal() as session:
        if not acquire_city_lease(session, city_result_id, owner):
            return {"city_result_id": city_result_id, "status": "skipped", "reason": "lease_not_acquired"}

    try:
        with SessionLocal() as session:
            city_result = session.get(GlobalCityResult, city_result_id)
            if city_result is None:
                raise RuntimeError(f"Global city result not found: {city_result_id}")
            batch = session.get(GlobalBatchJob, city_result.batch_id)
            if batch is None:
                raise RuntimeError(f"Global batch not found: {city_result.batch_id}")

            batch_id = batch.id
            request = load_stored_request(GlobalBatchCreate, batch.request_json)
            queue_name = resolve_queue_name(request)
            city_id = city_result.city_id
            provenance = CheckpointProvenance.for_request(request)

            if _batch_cancel_requested(session, batch_id):
                raise GlobalBatchCancelledError()

            # The API decides whether checkpoints exist (it deletes them when
            # the user opts out of resuming); the worker always trusts the
            # provenance-checked contiguous prefix that remains.
            resume = load_resume_state(
                session, city_result_id,
                start_month=request.start_month,
                end_month=request.end_month,
                provenance=provenance,
            )
            initial_monthly_results = [
                MonthlyAdaptationResult.model_validate(item) for item in resume.payloads
            ]
            checkpoints_discarded = list(resume.discarded)

            city_result.stage = "initializing"
            city_result.progress = 1
            city_result.completed_at = None
            city_result.error_message = None
            city_result.resumed_from_checkpoint = bool(initial_monthly_results)

            if batch.status != BatchStatus.RUNNING:
                assert_batch_transition(batch.status, BatchStatus.RUNNING)
                batch.status = BatchStatus.RUNNING
                batch.stage = "analyzing_cities"
                batch.started_at = batch.started_at or utc_now()
                batch.completed_at = None

            session.commit()

        total_sample_count = max(1, estimate_sample_count(request))
        heartbeat_interval = settings.CITY_HEARTBEAT_SECONDS
        last_beat = time.monotonic()
        last_stage: str | None = None

        def report(progress: int, stage: str) -> None:
            nonlocal last_beat, last_stage, lease_lost
            progress = max(0, min(progress, 100))
            self.update_state(
                state="PROGRESS",
                meta={
                    "batch_id": batch_id, "city_result_id": city_result_id,
                    "city_id": city_id, "progress": progress, "stage": stage,
                },
            )
            if time.monotonic() - last_beat < heartbeat_interval and stage == last_stage:
                return

            with SessionLocal() as session:
                if _batch_cancel_requested(session, batch_id):
                    raise GlobalBatchCancelledError()
                ok = heartbeat_city_lease(session, city_result_id, owner, stage=stage, progress=progress)
            if not ok:
                lease_lost = True
                raise LeaseLostError()

            last_beat = time.monotonic()
            last_stage = stage

        def save_checkpoint(
            monthly_results: list[MonthlyAdaptationResult],
            completed_month: int,
            completed_sample_count: int,
        ) -> None:
            nonlocal last_beat, lease_lost

            checkpoint_progress = max(1, min(92, round(completed_sample_count / total_sample_count * 92)))
            stage = f"checkpoint_saved_{request.year}-{completed_month:02d}"

            month_payload = next(
                (m.model_dump(mode="json") for m in monthly_results if m.month == completed_month),
                monthly_results[-1].model_dump(mode="json"),
            )
            all_payloads = [m.model_dump(mode="json") for m in monthly_results]

            with SessionLocal() as session:
                if _batch_cancel_requested(session, batch_id):
                    raise GlobalBatchCancelledError()

                retry_count = session.scalar(
                    select(GlobalCityResult.retry_count).where(GlobalCityResult.id == city_result_id)
                )

                # (a) checkpoint row staged, owner-guarded ...
                staged = upsert_month_checkpoint(
                    session,
                    city_result_id=city_result_id, owner=owner,
                    month=completed_month, attempt=retry_count or 0,
                    payload=month_payload, provenance=provenance,
                )
                if not staged:
                    session.rollback()
                    ok = False
                else:
                    # (b) ... and committed together with the heartbeat; a lost
                    # lease rolls (a) back as well.
                    ok = heartbeat_city_lease(
                        session, city_result_id, owner,
                        monthly_json=all_payloads,
                        completed_month_count=len(monthly_results),
                        last_checkpoint_month=completed_month,
                        stage=stage,
                        progress=func.greatest(GlobalCityResult.progress, checkpoint_progress),
                    )

            if not ok:
                lease_lost = True
                raise LeaseLostError()

            last_beat = time.monotonic()
            self.update_state(
                state="PROGRESS",
                meta={
                    "batch_id": batch_id, "city_result_id": city_result_id, "city_id": city_id,
                    "progress": checkpoint_progress, "stage": stage, "completed_month": completed_month,
                },
            )

        analysis = asyncio.run(
            analyze_city_climate_adaptation(
                city_id=city_id,
                request=request,
                progress_callback=report,
                checkpoint_callback=save_checkpoint,
                initial_monthly_results=initial_monthly_results,
            )
        )

        monthly_json = analysis["monthly_results"]
        last_month = monthly_json[-1]["month"] if monthly_json else None

        data_quality = dict(analysis.get("data_quality", {}))
        data_quality["checkpoints_discarded"] = checkpoints_discarded
        data_quality["checkpoint_provenance"] = {
            "model_version": provenance.model_version,
            "parameter_fingerprint": provenance.parameter_fingerprint,
            "request_sha256": provenance.request_sha256,
        }

        with SessionLocal() as session:
            if _batch_cancel_requested(session, batch_id):
                raise GlobalBatchCancelledError()

            ok = _finish_city_as_owner(
                session, city_result_id, owner, CityStatus.COMPLETED,
                progress=100,
                error_message=None,
                climate_adaptation_rate_percent=analysis["climate_adaptation_rate_percent"],
                exposure_coverage_percent=analysis["exposure_coverage_percent"],
                annual_average_skin_improvement_c=analysis["annual_average_skin_improvement_c"],
                annual_average_core_improvement_c=analysis["annual_average_core_improvement_c"],
                maximum_skin_improvement_c=analysis["maximum_skin_improvement_c"],
                effective_cooling_hours=analysis["effective_cooling_hours"],
                sampled_day_count=analysis["sampled_day_count"],
                eligible_sample_count=analysis["eligible_sample_count"],
                evaluated_weighted_days=analysis["evaluated_weighted_days"],
                beneficial_weighted_days=analysis["beneficial_weighted_days"],
                skin_improvement_p50_c=analysis["skin_improvement_p50_c"],
                skin_improvement_p90_c=analysis["skin_improvement_p90_c"],
                skin_improvement_p95_c=analysis["skin_improvement_p95_c"],
                core_improvement_p50_c=analysis["core_improvement_p50_c"],
                core_improvement_p90_c=analysis["core_improvement_p90_c"],
                core_improvement_p95_c=analysis["core_improvement_p95_c"],
                heatwave_event_count=analysis["heatwave_event_count"],
                longest_heatwave_days=analysis["longest_heatwave_days"],
                analytics_json={
                    "annual_average_set_improvement_c": analysis.get("annual_average_set_improvement_c"),
                    "set_improvement_p50_c": analysis.get("set_improvement_p50_c"),
                    "set_improvement_p90_c": analysis.get("set_improvement_p90_c"),
                    "set_improvement_p95_c": analysis.get("set_improvement_p95_c"),
                    "heatwave_analysis_available": analysis.get("heatwave_analysis_available", False),
                    "heatwave_unavailable_reason": analysis.get("heatwave_unavailable_reason"),
                    "heatwave_temperature_basis": analysis.get("heatwave_temperature_basis"),
                    "heatwave_events": analysis.get("heatwave_events", []),
                    "data_quality": data_quality,
                    "metric_definitions": analysis.get("metric_definitions", {}),
                    "heat_stress": analysis.get("heat_stress"),
                    "two_sided_comfort": analysis.get("two_sided_comfort"),
                    "uv_exposure": analysis.get("uv_exposure"),
                },
                monthly_json=monthly_json,
                completed_month_count=analysis["completed_month_count"],
                last_checkpoint_month=last_month,
            )
            if not ok:
                lease_lost = True
                raise LeaseLostError()

            refresh_batch_status(session, batch_id)

        return {"batch_id": batch_id, "city_result_id": city_result_id, "status": "completed"}

    except LeaseLostError:
        return {"batch_id": batch_id, "city_result_id": city_result_id, "status": "lease_lost"}

    except GlobalBatchCancelledError:
        if batch_id is not None:
            with SessionLocal() as session:
                _finish_city_as_owner(session, city_result_id, owner, CityStatus.CANCELLED, progress=100)
                refresh_batch_status(session, batch_id)
        return {"batch_id": batch_id, "city_result_id": city_result_id, "status": "cancelled"}

    except Exception as error:
        logger.exception("city %s failed", city_result_id)
        requeue = False
        if batch_id is not None:
            with SessionLocal() as session:
                requeue = _fail_or_requeue_city(session, city_result_id, owner, error)
                refresh_batch_status(session, batch_id)

        if requeue:
            run_global_city_analysis_task.apply_async(
                args=[city_result_id],
                countdown=settings.CITY_HEARTBEAT_SECONDS,
                queue=queue_name,  # keep the original queue
            )
            return {
                "batch_id": batch_id, "city_result_id": city_result_id,
                "status": "requeued", "error": str(error)[:500],
            }
        raise

    finally:
        if not lease_lost:
            with SessionLocal() as session:
                release_city_lease(session, city_result_id, owner)


@celery_app.task(name="global_batch.reap_expired_leases")
def reap_expired_leases() -> dict:
    requeued: list[tuple[str, str]] = []  # (city_result_id, queue)
    touched_batches: set[str] = set()

    with SessionLocal() as db:
        stale = db.scalars(
            select(GlobalCityResult)
            .where(
                GlobalCityResult.status == CityStatus.RUNNING,
                GlobalCityResult.lease_expires_at < func.now(),
            )
            .with_for_update(skip_locked=True)
        ).all()

        queue_by_batch: dict[str, str] = {}

        for city in stale:
            if city.batch_id not in queue_by_batch:
                batch = db.get(GlobalBatchJob, city.batch_id)
                # Stage 13 fix: the queue NAME, not the request object.
                queue_by_batch[city.batch_id] = resolve_queue_name(
                    load_stored_request(GlobalBatchCreate, batch.request_json)
                )
            if city.retry_count < settings.CITY_MAX_RETRIES:
                assert_city_transition(city.status, CityStatus.QUEUED)
                city.status = CityStatus.QUEUED
                city.stage = "lease_expired_requeued"
                city.retry_count += 1
                requeued.append((city.id, queue_by_batch[city.batch_id]))
            else:
                assert_city_transition(city.status, CityStatus.FAILED)
                city.status = CityStatus.FAILED
                city.stage = "failed"
                city.error_message = f"lease expired after {city.retry_count} retries"
                city.completed_at = utc_now()

            city.lease_owner = None
            city.lease_expires_at = None
            touched_batches.add(city.batch_id)

        db.commit()

        for batch_id in touched_batches:
            refresh_batch_status(db, batch_id)

    for city_result_id, queue in requeued:
        run_global_city_analysis_task.apply_async(args=[city_result_id], queue=queue)

    return {"requeued": [c for c, _ in requeued], "batches": sorted(touched_batches)}
```

### File: `backend/app/worker/weather_tasks.py`
```python
"""Weather prefetch and scheduled refresh tasks (Stage 22 & 26, ADR 0022/0026)."""

from __future__ import annotations

import asyncio
import logging
from datetime import datetime, timezone

from app.core.cities import get_city
from app.schemas.environment import WEATHER_SOURCE_IDS, preset_assumptions
from app.schemas.weather_pipeline import WeatherPrefetchCreate, WeatherPrefetchItem
from app.services.environment_model import required_weather_variables
from app.services.weather_prefetch import (
    execute_scheduled_refresh,
    prefetch_month,
    prefetch_plan,
    preset_extra_variables,
    refresh_recent_window,
    summarize,
)
from app.services.weather_sources import get_provider
from app.worker.celery_app import celery_app

logger = logging.getLogger(__name__)


@celery_app.task(bind=True, name="weather.prefetch")
def prefetch_weather(self, request_json: dict) -> dict:
    """Warm the weather cache month by month. Idempotent: cached months are not downloaded."""
    request = WeatherPrefetchCreate.model_validate(request_json)
    plan = prefetch_plan(request)
    extra_variables = preset_extra_variables(request)
    items = []
    for index, (city_id, year, month) in enumerate(plan, start=1):
        item = asyncio.run(prefetch_month(
            city_id=city_id, source=request.source, year=year, month=month,
            extra_variables=extra_variables, local_start_hour=request.local_start_hour,
            duration_minutes=request.duration_minutes,
        ))
        items.append(item.model_dump(mode="json"))
        if self.request.id:
            self.update_state(state="PROGRESS", meta={"done": index, "total": len(plan), "items": items})
    return {"done": len(plan), "total": len(plan), "items": items,
            "summary": summarize([WeatherPrefetchItem.model_validate(i) for i in items])}


@celery_app.task(name="weather.refresh_recent")
def refresh_recent_weather() -> dict:
    """Beat task (Stage 22 & 27): dynamically honors runtime interval_seconds and refreshes
    rolling recent_7d on zero-latency forecast sources plus latest complete months on archives."""
    return asyncio.run(
        execute_scheduled_refresh(
            prefetch_month_fn=prefetch_month,
            refresh_recent_window_fn=refresh_recent_window,
        )
    )

```

