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