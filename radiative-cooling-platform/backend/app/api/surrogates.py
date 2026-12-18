from celery import group
from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.responses import PlainTextResponse, Response
from sqlalchemy import func, or_, select, update
from sqlalchemy.orm import Session

from app.core.cities import get_city
from app.core.time import utc_now
from app.db.session import get_db
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel, SurrogateScreening
from app.schemas.optimization import OptimizationCreate
from app.schemas.surrogate import (
    ModelCompatibility,
    ScreeningCreate, ScreeningDetail, ScreeningEstimate, ScreeningListResponse, ScreeningResponse,
    SurrogateDatasetCreate, SurrogateDatasetDetail, SurrogateDatasetEstimate,
    SurrogateDatasetListResponse, SurrogateDatasetResponse, SurrogateModelDetail,
    SurrogateModelListResponse, SurrogateModelResponse, SurrogatePredictRequest,
    SurrogatePredictResponse, SurrogateTrainingCreate, ValidationReport,
)
from app.services.material_resolution import resolve_request_materials
from app.services.optimization.warm_start import compatibility_issues, variant_optimization_request
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.generation import estimate_dataset_cost
from app.services.surrogate.inference import SurrogateModelNotFoundError, run_prediction
from app.services.surrogate.anchors import ANCHOR_FORMAT_STATE, REGIME_FEATURE_SET
from app.services.surrogate.jobs import (
    dataset_to_detail, dataset_to_response, model_accepted_uses, model_is_usable,
    model_target_mode, model_to_detail, model_to_response, screening_to_detail, screening_to_response,
)
from app.services.surrogate.model_context import context_label, is_canonical_context
from app.services.surrogate.model_export import (
    export_model_validation_csv,
    export_model_validation_json,
)
from app.services.surrogate.registry import SurrogateArtifactError, SurrogateArtifactOutdatedError
from app.services.surrogate.report import render_validation_report
from app.services.surrogate.sampling import sample_materials
from app.services.surrogate.screening import estimate_screening, screening_variables, validate_metrics
from app.services.surrogate.screening_export import export_screening_csv, export_screening_json
from app.services.surrogate.training import ANCHORED
from app.services.two_node import MODEL_VERSION
from app.services.weather_quality import WeatherDataError
from app.worker.surrogate_tasks import (
    SURROGATE_QUEUE, backfill_chunk_anchors_task, generate_dataset_chunk_task,
    run_screening_task, train_surrogate_task,
)

router = APIRouter(prefix="/api/v1/surrogate", tags=["surrogate"])
MATERIAL_FIELDS = ("control_material", "base_material")
TERMINAL_SCREENING = {"completed", "failed", "cancelled"}


def _resolved(session: Session, spec: SurrogateDatasetCreate) -> SurrogateDatasetCreate:
    spec = resolve_request_materials(session, spec, fields=MATERIAL_FIELDS)
    try:
        for city_id in spec.city_ids:
            get_city(city_id)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    return spec


def _chunks_missing_anchors(session: Session, dataset_id: str, *, include_state: bool = False
                            ) -> list[SurrogateDatasetChunk]:
    missing = SurrogateDatasetChunk.anchor_file_path.is_(None)
    if include_state:
        missing = or_(missing, func.coalesce(SurrogateDatasetChunk.anchor_format, 0) < ANCHOR_FORMAT_STATE)
    return list(session.scalars(select(SurrogateDatasetChunk).where(
        SurrogateDatasetChunk.dataset_id == dataset_id,
        SurrogateDatasetChunk.status == "completed",
        SurrogateDatasetChunk.file_path.is_not(None),
        missing,
    )).all())


# --- datasets ---------------------------------------------------------------

@router.post("/datasets/estimate", response_model=SurrogateDatasetEstimate)
def estimate_dataset(spec: SurrogateDatasetCreate, session: Session = Depends(get_db)):
    return estimate_dataset_cost(_resolved(session, spec))


@router.post("/datasets", response_model=SurrogateDatasetResponse, status_code=status.HTTP_202_ACCEPTED)
def create_dataset(spec: SurrogateDatasetCreate, session: Session = Depends(get_db)):
    spec = _resolved(session, spec)
    materials, _ = sample_materials(spec)
    if not materials:
        raise HTTPException(status_code=422, detail="every sampled material is physically impossible")

    dataset = SurrogateDataset(
        name=spec.name, status="running", spec_json=spec.model_dump(mode="json"),
        context_sha256=context_sha256(spec), model_version=MODEL_VERSION,
        parameter_fingerprint=current_fingerprint(spec), total_chunks=len(spec.chunk_keys()),
        valid_material_count=len(materials),
    )
    session.add(dataset)
    session.flush()
    chunks = [SurrogateDatasetChunk(dataset_id=dataset.id, city_id=c, year=y, month=m, status="queued")
              for c, y, m in spec.chunk_keys()]
    session.add_all(chunks)
    session.commit()

    try:
        group(generate_dataset_chunk_task.s(c.id).set(queue=SURROGATE_QUEUE) for c in chunks).apply_async()
    except Exception as error:  # noqa: BLE001
        dataset.status, dataset.error_message = "failed", str(error)[:4000]
        session.commit()
        raise HTTPException(status_code=503, detail=f"Unable to submit chunks: {error}") from error

    session.refresh(dataset)
    return dataset_to_response(dataset)


@router.get("/datasets", response_model=SurrogateDatasetListResponse)
def list_datasets(limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0),
                  session: Session = Depends(get_db)):
    total = session.scalar(select(func.count()).select_from(SurrogateDataset)) or 0
    items = session.scalars(select(SurrogateDataset).order_by(SurrogateDataset.created_at.desc())
                            .offset(offset).limit(limit)).all()
    return SurrogateDatasetListResponse(items=[dataset_to_response(d) for d in items],
                                        total=total, limit=limit, offset=offset)


@router.get("/datasets/{dataset_id}", response_model=SurrogateDatasetDetail)
def get_dataset(dataset_id: str, session: Session = Depends(get_db)):
    dataset = session.get(SurrogateDataset, dataset_id)
    if dataset is None:
        raise HTTPException(status_code=404, detail="Surrogate dataset not found")
    chunks = session.scalars(select(SurrogateDatasetChunk)
                             .where(SurrogateDatasetChunk.dataset_id == dataset_id)).all()
    return dataset_to_detail(dataset, list(chunks))


@router.post("/datasets/{dataset_id}/cancel", response_model=SurrogateDatasetResponse)
def cancel_dataset(dataset_id: str, session: Session = Depends(get_db)):
    dataset = session.get(SurrogateDataset, dataset_id)
    if dataset is None:
        raise HTTPException(status_code=404, detail="Surrogate dataset not found")
    if dataset.status != "running":
        raise HTTPException(status_code=409, detail=f"dataset is {dataset.status}")
    now = utc_now()
    dataset.status, dataset.cancel_requested_at, dataset.completed_at = "cancelled", now, now
    session.execute(update(SurrogateDatasetChunk)
                    .where(SurrogateDatasetChunk.dataset_id == dataset_id,
                           SurrogateDatasetChunk.status == "queued")
                    .values(status="cancelled", completed_at=now))
    session.commit()
    session.refresh(dataset)
    return dataset_to_response(dataset)


@router.post("/datasets/{dataset_id}/backfill-anchors", response_model=SurrogateDatasetResponse,
             status_code=status.HTTP_202_ACCEPTED)
def backfill_anchors(dataset_id: str, include_state: bool = Query(False),
                     session: Session = Depends(get_db)):
    """Physics anchors and optional Stage 20 state features."""
    dataset = session.get(SurrogateDataset, dataset_id)
    if dataset is None:
        raise HTTPException(status_code=404, detail="Surrogate dataset not found")
    if dataset.status not in ("completed", "partial_completed"):
        raise HTTPException(status_code=409, detail=f"dataset is {dataset.status}")
    if dataset.model_version != MODEL_VERSION:
        raise HTTPException(status_code=409, detail="dataset is stale (physics changed); regenerate it")
    chunks = _chunks_missing_anchors(session, dataset_id, include_state=include_state)
    if chunks:
        try:
            group(backfill_chunk_anchors_task.s(c.id, include_state).set(queue=SURROGATE_QUEUE)
                  for c in chunks).apply_async()
        except Exception as error:  # noqa: BLE001
            raise HTTPException(status_code=503, detail=f"Unable to submit backfill: {error}") from error
    return dataset_to_response(dataset)


# --- models -----------------------------------------------------------------

@router.post("/models", response_model=SurrogateModelResponse, status_code=status.HTTP_202_ACCEPTED)
def train_model(training: SurrogateTrainingCreate, session: Session = Depends(get_db)):
    dataset = session.get(SurrogateDataset, training.dataset_id)
    if dataset is None:
        raise HTTPException(status_code=404, detail="Surrogate dataset not found")
    if dataset.status not in ("completed", "partial_completed"):
        raise HTTPException(status_code=409, detail=f"dataset is {dataset.status}")
    spec = SurrogateDatasetCreate.model_validate(dataset.spec_json)
    if dataset.model_version != MODEL_VERSION or dataset.parameter_fingerprint != current_fingerprint(spec):
        raise HTTPException(status_code=409, detail="dataset is stale (physics changed); regenerate it")

    first_chunk = session.scalar(
        select(SurrogateDatasetChunk)
        .where(
            SurrogateDatasetChunk.dataset_id == dataset.id,
            SurrogateDatasetChunk.status == "completed",
            SurrogateDatasetChunk.file_path.is_not(None),
        )
        .limit(1)
    )
    if first_chunk is not None and first_chunk.file_path:
        from pathlib import Path
        import pyarrow.parquet as pq

        chunk_file = Path(first_chunk.file_path)
        if chunk_file.exists():
            schema_cols = set(pq.read_schema(chunk_file).names)
            missing_targets = sorted(set(training.targets) - schema_cols)
            if missing_targets:
                raise HTTPException(
                    status_code=422,
                    detail=(
                        f"Dataset '{dataset.name}' does not contain target column(s) {missing_targets} "
                        "(generated with an earlier metric set); build a new dataset to train these targets."
                    ),
                )

    if training.target_mode == ANCHORED:
        include_state = training.feature_set == REGIME_FEATURE_SET
        missing = len(_chunks_missing_anchors(session, dataset.id, include_state=include_state))
        if missing:
            hint = "?include_state=true" if include_state else ""
            kind = "state anchors" if include_state else "physics anchors"
            raise HTTPException(status_code=409, detail=(
                f"{missing} chunk(s) have no {kind}; POST /datasets/{dataset.id}/backfill-anchors{hint} first"))

    model = SurrogateModel(
        name=training.name, dataset_id=dataset.id, status="queued",
        training_spec_json=training.model_dump(mode="json"), spec_json=dataset.spec_json,
        targets_json=list(training.targets), context_sha256=dataset.context_sha256,
        model_version=MODEL_VERSION, parameter_fingerprint=dataset.parameter_fingerprint,
    )
    session.add(model)
    session.commit()
    try:
        train_surrogate_task.apply_async(args=[model.id], queue=SURROGATE_QUEUE)
    except Exception as error:  # noqa: BLE001
        model.status, model.error_message = "failed", str(error)[:4000]
        session.commit()
        raise HTTPException(status_code=503, detail=f"Unable to submit training: {error}") from error
    session.refresh(model)
    return model_to_response(model)


@router.get("/models", response_model=SurrogateModelListResponse)
def list_models(limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0),
                session: Session = Depends(get_db)):
    total = session.scalar(select(func.count()).select_from(SurrogateModel)) or 0
    items = session.scalars(select(SurrogateModel).order_by(SurrogateModel.created_at.desc())
                            .offset(offset).limit(limit)).all()
    return SurrogateModelListResponse(items=[model_to_response(m) for m in items],
                                      total=total, limit=limit, offset=offset)


@router.post("/models/compatible", response_model=list[ModelCompatibility])
def list_compatible_models(
    request: OptimizationCreate,
    session: Session = Depends(get_db),
) -> list[ModelCompatibility]:
    """Evaluate every current ranking-capable surrogate model against an optimization specification."""
    resolved_req = resolve_request_materials(session, request, fields=MATERIAL_FIELDS)
    rows = session.scalars(
        select(SurrogateModel)
        .where(SurrogateModel.status == "completed")
        .order_by(SurrogateModel.completed_at.desc(), SurrogateModel.created_at.desc())
    ).all()
    out: list[ModelCompatibility] = []
    for m in rows:
        if not model_is_usable(m, "ranking"):
            continue
        spec = SurrogateDatasetCreate.model_validate(m.spec_json)
        targets = list(m.targets_json)
        c_label = context_label(spec)
        is_canon = is_canonical_context(spec)
        uses = model_accepted_uses(m)
        if resolved_req.assumption_variants:
            v_issues = {
                v.key: compatibility_issues(
                    spec,
                    targets,
                    variant_optimization_request(resolved_req, v),
                )
                for v in resolved_req.assumption_variants
            }
            flat_issues = [f"[{k}] {msg}" for k, msgs in v_issues.items() for msg in msgs]
            compat = all(len(msgs) == 0 for msgs in v_issues.values())
            out.append(
                ModelCompatibility(
                    model_id=m.id,
                    name=m.name,
                    accepted_uses=uses,
                    context_label=c_label,
                    canonical_context=is_canon,
                    compatible=compat,
                    issues=flat_issues,
                    variant_issues=v_issues,
                )
            )
        else:
            single_req = resolved_req.model_copy(
                update={
                    "initialization": "latinhypercube",
                    "search_mode": "physics",
                    "surrogate_model_id": None,
                }
            )
            issues = compatibility_issues(spec, targets, single_req)
            out.append(
                ModelCompatibility(
                    model_id=m.id,
                    name=m.name,
                    accepted_uses=uses,
                    context_label=c_label,
                    canonical_context=is_canon,
                    compatible=len(issues) == 0,
                    issues=issues,
                    variant_issues=None,
                )
            )
    return out


def _model_or_404(session: Session, model_id: str) -> SurrogateModel:
    model = session.get(SurrogateModel, model_id)
    if model is None:
        raise HTTPException(status_code=404, detail="Surrogate model not found")
    return model


@router.get("/models/{model_id}", response_model=SurrogateModelDetail)
def get_model(model_id: str, session: Session = Depends(get_db)):
    return model_to_detail(_model_or_404(session, model_id))


@router.get("/models/{model_id}/report.md", response_class=PlainTextResponse)
def get_model_report(model_id: str, session: Session = Depends(get_db)):
    model = _model_or_404(session, model_id)
    if model.report_json is None:
        raise HTTPException(status_code=409, detail=f"model is {model.status}")
    return render_validation_report(
        name=model.name, model_id=model.id, dataset_id=model.dataset_id,
        report=ValidationReport.model_validate(model.report_json),
        training=SurrogateTrainingCreate.model_validate(model.training_spec_json),
        sampling_strategy=(model.spec_json or {}).get("sampling_strategy", "sobol"),
    )


@router.get("/models/{model_id}/export")
def export_model_validation(
    model_id: str,
    format: str = Query(default="csv", pattern="^(csv|json)$"),
    session: Session = Depends(get_db),
) -> Response:
    model = _model_or_404(session, model_id)
    if model.report_json is None:
        raise HTTPException(status_code=409, detail=f"model is {model.status}")

    detail = model_to_detail(model)
    if format == "json":
        content = export_model_validation_json(detail)
        media_type = "application/json"
        filename = f"surrogate-model-{model_id}.json"
    else:
        content = export_model_validation_csv(detail)
        media_type = "text/csv"
        filename = f"surrogate-model-{model_id}.csv"

    return Response(
        content=content.encode("utf-8-sig"),
        media_type=media_type,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.post("/predict", response_model=SurrogatePredictResponse)
async def predict(request: SurrogatePredictRequest, session: Session = Depends(get_db)):
    try:
        return await run_prediction(session, request)
    except SurrogateModelNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    except SurrogateArtifactOutdatedError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    except WeatherDataError as error:
        raise HTTPException(status_code=422, detail=error.to_detail()) from error
    except SurrogateArtifactError as error:
        raise HTTPException(status_code=500, detail=str(error)) from error
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error


# --- screenings (Stage 15, ADR 0015) ------------------------------------------

def _screening_model(session: Session, request: ScreeningCreate) -> tuple[SurrogateModel, SurrogateDatasetCreate]:
    model = _model_or_404(session, request.model_id)
    if not model_is_usable(model):
        raise HTTPException(status_code=409, detail="screening requires a current model accepted for ranking")
    spec = SurrogateDatasetCreate.model_validate(model.spec_json)
    try:
        for city_id in request.city_ids:
            get_city(city_id)
        screening_variables(spec, request.variables)
        validate_metrics(request, model.targets_json)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    return model, spec


@router.post("/screenings/estimate", response_model=ScreeningEstimate)
def estimate_screening_cost(request: ScreeningCreate, session: Session = Depends(get_db)):
    model, spec = _screening_model(session, request)
    return estimate_screening(request, spec, anchored=model_target_mode(model) == ANCHORED)


@router.post("/screenings", response_model=ScreeningResponse, status_code=status.HTTP_202_ACCEPTED)
def create_screening(request: ScreeningCreate, session: Session = Depends(get_db)):
    model, _ = _screening_model(session, request)
    screening = SurrogateScreening(name=request.name, model_id=model.id, status="queued", stage="queued",
                                   progress=0, request_json=request.model_dump(mode="json"))
    session.add(screening)
    session.commit()
    try:
        run_screening_task.apply_async(args=[screening.id], queue=SURROGATE_QUEUE)
    except Exception as error:  # noqa: BLE001
        screening.status, screening.stage, screening.error_message = "failed", "queue_submission_failed", str(error)[:4000]
        session.commit()
        raise HTTPException(status_code=503, detail=f"Unable to submit screening: {error}") from error
    session.refresh(screening)
    return screening_to_response(screening)


@router.get("/screenings", response_model=ScreeningListResponse)
def list_screenings(limit: int = Query(20, ge=1, le=100), offset: int = Query(0, ge=0),
                    session: Session = Depends(get_db)):
    total = session.scalar(select(func.count()).select_from(SurrogateScreening)) or 0
    items = session.scalars(select(SurrogateScreening).order_by(SurrogateScreening.created_at.desc())
                            .offset(offset).limit(limit)).all()
    return ScreeningListResponse(items=[screening_to_response(s) for s in items],
                                 total=total, limit=limit, offset=offset)


@router.get("/screenings/{screening_id}", response_model=ScreeningDetail)
def get_screening(screening_id: str, session: Session = Depends(get_db)):
    screening = session.get(SurrogateScreening, screening_id)
    if screening is None:
        raise HTTPException(status_code=404, detail="Screening not found")
    return screening_to_detail(screening)


@router.get("/screenings/{screening_id}/export")
def export_screening(
    screening_id: str,
    format: str = Query(default="csv", pattern="^(csv|json)$"),
    session: Session = Depends(get_db),
) -> Response:
    screening = session.get(SurrogateScreening, screening_id)
    if screening is None:
        raise HTTPException(status_code=404, detail="Screening not found")
    if screening.status != "completed" or screening.result_json is None:
        raise HTTPException(status_code=409, detail=f"screening is {screening.status}")

    detail = screening_to_detail(screening)
    if format == "json":
        content = export_screening_json(detail)
        media_type = "application/json"
        filename = f"screening-{screening_id}.json"
    else:
        content = export_screening_csv(detail)
        media_type = "text/csv"
        filename = f"screening-{screening_id}.csv"

    return Response(
        content=content.encode("utf-8-sig"),
        media_type=media_type,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.post("/screenings/{screening_id}/cancel", response_model=ScreeningResponse)
def cancel_screening(screening_id: str, session: Session = Depends(get_db)):
    screening = session.get(SurrogateScreening, screening_id)
    if screening is None:
        raise HTTPException(status_code=404, detail="Screening not found")
    if screening.status in TERMINAL_SCREENING:
        raise HTTPException(status_code=409, detail=f"screening is {screening.status}")
    now = utc_now()
    screening.cancel_requested_at = screening.cancel_requested_at or now
    if screening.status == "queued":
        screening.status, screening.stage, screening.completed_at = "cancelled", "cancelled", now
    session.commit()
    session.refresh(screening)
    return screening_to_response(screening)

@router.get("/models/{model_id}/context", response_model=SurrogateDatasetCreate)
def get_model_context(model_id: str, session: Session = Depends(get_db)):
    """The fixed context of a surrogate model (person, garments, window, environment, ranges)."""
    return SurrogateDatasetCreate.model_validate(_model_or_404(session, model_id).spec_json)