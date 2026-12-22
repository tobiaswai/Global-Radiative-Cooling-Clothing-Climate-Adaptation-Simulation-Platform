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