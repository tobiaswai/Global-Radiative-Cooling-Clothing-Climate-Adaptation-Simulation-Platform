"""Surrogate climate atlas API (Stage 18, ADR 0018)."""

from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import Response
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.api.global_batches import create_global_batch, load_batch
from app.core.cities import CITIES, get_city, list_cities
from app.core.time import utc_now
from app.db.session import get_db
from app.models.surrogate import SurrogateAtlas, SurrogateModel
from app.schemas.atlas import (
    MAX_ATLAS_CITIES, REQUIRED_TARGET, AtlasCreate, AtlasDetail, AtlasEstimate, AtlasListResponse,
    AtlasMaterial, AtlasQueryRequest, AtlasQueryResponse, AtlasResponse,
    AtlasVerificationComparison, AtlasVerificationCreate, AtlasVerificationRecord,
)
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.surrogate.atlas import (
    atlas_query_csv, atlas_query_json, atlas_to_detail, atlas_to_response, compare_with_batch,
    cooling_threshold_of, heat_load_threshold_of, load_atlas_context, query_atlas,
    resolve_atlas_material, verification_batch_request,
)
from app.services.surrogate.grid import resolve_grid_cities
from app.services.surrogate.jobs import model_accepted_uses, model_is_stale, model_is_usable, model_target_mode
from app.services.surrogate.registry import SurrogateArtifactError, load_bundle
from app.services.surrogate.training import ANCHORED
from app.services.two_node import MODEL_VERSION
from app.worker.atlas_tasks import build_atlas_task
from app.services.surrogate.temporal import UNVALIDATED, model_temporal, span_temporal_status

router = APIRouter(prefix="/api/v1/surrogate/atlases", tags=["surrogate-atlas"])
SURROGATE_QUEUE = "surrogate"


def _temporal(model: SurrogateModel, request: AtlasCreate, use: str = "aggregate") -> tuple[str, list[int]]:
    years, validated = model_temporal(model, use)
    return span_temporal_status(request.spanned_years, years, validated), years


def _prepare(session: Session, request: AtlasCreate) -> tuple[AtlasCreate, SurrogateModel]:
    model = session.get(SurrogateModel, request.model_id)
    if model is None:
        raise HTTPException(status_code=404, detail="Surrogate model not found")
    if not (model_is_usable(model, "aggregate") or model_is_usable(model, "ranking")):
        raise HTTPException(status_code=409, detail="an atlas requires a current model accepted for "
                                                    "aggregate prediction or ranking (ADR 0016, ADR 0020)")
    if REQUIRED_TARGET not in (model.targets_json or []):
        raise HTTPException(status_code=422, detail=f"the model must predict {REQUIRED_TARGET}")
    if request.grid is not None and request.city_ids is not None:
        raise HTTPException(status_code=422, detail="Specify either grid or city_ids, not both")
    try:
        if request.grid is not None:
            ids = [c.id for c in resolve_grid_cities(request.grid)]
        elif request.city_ids is not None:
            ids = [get_city(c).id for c in request.city_ids]
        elif request.include_custom_sites:
            ids = [c.id for c in list_cities(include_custom=True)]
        else:
            ids = [get_city(c).id for c in list(CITIES)]
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    return request.model_copy(update={"city_ids": ids}), model


def _atlas_or_404(session: Session, atlas_id: str) -> SurrogateAtlas:
    atlas = session.get(SurrogateAtlas, atlas_id)
    if atlas is None:
        raise HTTPException(status_code=404, detail="Atlas not found")
    return atlas


def _query_inputs(session: Session, atlas_id: str):
    atlas = _atlas_or_404(session, atlas_id)
    if atlas.status != "completed" or not atlas.context_path:
        raise HTTPException(status_code=409, detail=f"atlas is {atlas.status}")
    model = session.get(SurrogateModel, atlas.model_id) if atlas.model_id else None
    if model is None or not model.artifact_path:
        raise HTTPException(status_code=409, detail="the surrogate model of this atlas no longer exists")
    if atlas.model_version != MODEL_VERSION or model_is_stale(model):
        raise HTTPException(status_code=409, detail="atlas is stale (physics changed); rebuild it")
    try:
        bundle = load_bundle(model.artifact_path, model.artifact_sha256)
        context = load_atlas_context(atlas.context_path, atlas.context_sha256)
    except (SurrogateArtifactError, FileNotFoundError, ValueError) as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    return atlas, model, bundle, context


def _run_query(session: Session, atlas_id: str, items: list[AtlasMaterial]) -> AtlasQueryResponse:
    atlas, model, bundle, context = _query_inputs(session, atlas_id)
    request = AtlasCreate.model_validate(atlas.request_json)
    status, years = _temporal(model, request)
    trusted = model_is_usable(model, "aggregate") and status != UNVALIDATED
    return query_atlas(
        bundle, context, request, items,
        atlas_id=atlas.id, model_id=model.id, values_trusted=trusted,
        accepted_uses=model_accepted_uses(model), temporal_status=status, training_years=years,
    )


@router.post("/estimate", response_model=AtlasEstimate)
def estimate_atlas(request: AtlasCreate, session: Session = Depends(get_db)) -> AtlasEstimate:
    request, model = _prepare(session, request)
    anchored = model_target_mode(model) == ANCHORED
    samples = request.samples_per_city() * len(request.city_ids)
    training = set(((model.report_json or {}).get("training_cities")) or [])
    status, years = _temporal(model, request)
    return AtlasEstimate(
        city_count=len(request.city_ids), sample_count=samples, anchored=anchored,
        context_simulations=samples * (2 if anchored else 1),
        untrained_city_ids=sorted(set(request.city_ids) - training),
        temporal_status=status, training_years=years,
    )


@router.post("", response_model=AtlasResponse, status_code=status.HTTP_202_ACCEPTED)
def create_atlas(request: AtlasCreate, session: Session = Depends(get_db)) -> AtlasResponse:
    request, model = _prepare(session, request)
    atlas = SurrogateAtlas(
        name=request.name, model_id=model.id, status="queued", stage="queued", progress=0,
        request_json=request.model_dump(mode="json"), verifications_json=[],
        model_version=MODEL_VERSION, parameter_fingerprint=model.parameter_fingerprint,
    )
    session.add(atlas)
    session.commit()
    try:
        build_atlas_task.apply_async(args=[atlas.id], queue=SURROGATE_QUEUE)
    except Exception as error:  # noqa: BLE001
        atlas.status, atlas.stage, atlas.error_message = "failed", "queue_submission_failed", str(error)[:4000]
        session.commit()
        raise HTTPException(status_code=503, detail=f"Unable to submit atlas build: {error}") from error
    session.refresh(atlas)
    return atlas_to_response(atlas)


@router.get("", response_model=AtlasListResponse)
def list_atlases(limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0),
                 session: Session = Depends(get_db)) -> AtlasListResponse:
    total = session.scalar(select(func.count()).select_from(SurrogateAtlas)) or 0
    items = session.scalars(select(SurrogateAtlas).order_by(SurrogateAtlas.created_at.desc())
                            .offset(offset).limit(limit)).all()
    return AtlasListResponse(items=[atlas_to_response(a) for a in items], total=total, limit=limit, offset=offset)


@router.get("/{atlas_id}", response_model=AtlasDetail)
def get_atlas(atlas_id: str, session: Session = Depends(get_db)) -> AtlasDetail:
    return atlas_to_detail(_atlas_or_404(session, atlas_id))


@router.post("/{atlas_id}/cancel", response_model=AtlasResponse)
def cancel_atlas(atlas_id: str, session: Session = Depends(get_db)) -> AtlasResponse:
    atlas = _atlas_or_404(session, atlas_id)
    if atlas.status not in ("queued", "running"):
        raise HTTPException(status_code=409, detail=f"atlas is {atlas.status}")
    now = utc_now()
    atlas.cancel_requested_at = atlas.cancel_requested_at or now
    if atlas.status == "queued":
        atlas.status, atlas.stage, atlas.completed_at = "cancelled", "cancelled", now
    session.commit()
    session.refresh(atlas)
    return atlas_to_response(atlas)


@router.post("/{atlas_id}/query", response_model=AtlasQueryResponse)
def query(atlas_id: str, body: AtlasQueryRequest, session: Session = Depends(get_db)) -> AtlasQueryResponse:
    return _run_query(session, atlas_id, body.materials)


@router.post("/{atlas_id}/query/export")
def export_query(
    atlas_id: str,
    body: AtlasQueryRequest,
    format: Literal["csv", "json"] = Query("csv"),
    session: Session = Depends(get_db),
) -> Response:
    result = _run_query(session, atlas_id, body.materials)
    if format == "json":
        content = atlas_query_json(result)
        return Response(
            content=content.encode("utf-8"),
            media_type="application/json",
            headers={"Content-Disposition": f'attachment; filename="atlas-{atlas_id}.json"'},
        )
    content = atlas_query_csv(result)
    return Response(content=content.encode("utf-8-sig"), media_type="text/csv",
                    headers={"Content-Disposition": f'attachment; filename="atlas-{atlas_id}.csv"'})


@router.post("/{atlas_id}/verify", response_model=AtlasVerificationRecord, status_code=status.HTTP_202_ACCEPTED)
def verify(atlas_id: str, body: AtlasVerificationCreate, session: Session = Depends(get_db)) -> AtlasVerificationRecord:
    atlas, _, bundle, _ = _query_inputs(session, atlas_id)
    request = AtlasCreate.model_validate(atlas.request_json)
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    resolved = resolve_atlas_material(spec, body.material)
    if resolved.material is None:
        raise HTTPException(status_code=422, detail=resolved.message)
    cities = [c.strip().lower() for c in (body.city_ids or request.city_ids)]
    unknown = sorted(set(cities) - set(request.city_ids))
    if unknown or not cities:
        raise HTTPException(status_code=422, detail="cities must be a non-empty subset of the atlas cities: "
                                                    + ", ".join(unknown))
    if len(cities) > MAX_ATLAS_CITIES:
        raise HTTPException(
            status_code=422,
            detail=(
                f"physics verification batch supports at most {MAX_ATLAS_CITIES} cities/grid cells; "
                "pass a subset in city_ids"
            ),
        )
    batch = create_global_batch(
        verification_batch_request(request, spec, resolved.material, label=body.material.label, city_ids=cities),
        session,
    )
    record = AtlasVerificationRecord(batch_id=batch.id, label=body.material.label,
                                     parameters={k: round(v, 6) for k, v in resolved.parameters.items()},
                                     created_at=utc_now())
    atlas.verifications_json = [*(atlas.verifications_json or []), record.model_dump(mode="json")]
    session.commit()
    return record


@router.get("/{atlas_id}/verifications/{batch_id}", response_model=AtlasVerificationComparison)
def compare_verification(atlas_id: str, batch_id: str, session: Session = Depends(get_db)) -> AtlasVerificationComparison:
    atlas = _atlas_or_404(session, atlas_id)
    record = next((v for v in (atlas.verifications_json or []) if v["batch_id"] == batch_id), None)
    if record is None:
        raise HTTPException(status_code=404, detail="verification not found for this atlas")
    batch = load_batch(session, batch_id)
    if batch is None:
        raise HTTPException(status_code=404, detail="verification batch not found")
    _, _, bundle, _ = _query_inputs(session, atlas_id)
    result = _run_query(session, atlas_id, [AtlasMaterial(label=record["label"], parameters=record["parameters"])])
    request = AtlasCreate.model_validate(atlas.request_json)
    return compare_with_batch(
        result.materials[0], batch.city_results, atlas_id=atlas.id, batch_id=batch.id, batch_status=batch.status,
        minimum_share=request.minimum_in_domain_share, cooling_threshold=cooling_threshold_of(bundle),
        heat_load_threshold=heat_load_threshold_of(bundle),
    )