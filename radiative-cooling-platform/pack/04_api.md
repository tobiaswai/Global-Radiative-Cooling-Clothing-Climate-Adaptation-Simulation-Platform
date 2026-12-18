# Backend – 04_api

## Directory Structure
```text
backend/app/api/__init__.py
backend/app/api/atlases.py
backend/app/api/benchmarks.py
backend/app/api/comparisons.py
backend/app/api/errors.py
backend/app/api/global_batches.py
backend/app/api/materials.py
backend/app/api/model.py
backend/app/api/ops.py
backend/app/api/optimizations.py
backend/app/api/robustness.py
backend/app/api/router.py
backend/app/api/simulations.py
backend/app/api/surrogates.py
backend/app/api/weather.py
```

---

## Source Code

### File: `backend/app/api/__init__.py`
```python

```

### File: `backend/app/api/atlases.py`
```python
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
```

### File: `backend/app/api/benchmarks.py`
```python
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.simulation import (
    GaggeBenchmarkRequest,
    GaggeBenchmarkResponse,
)
from app.services.gagge_benchmark import run_gagge_benchmark
from app.services.material_resolution import resolve_request_materials


router = APIRouter(
    prefix="/api/v1/benchmarks",
    tags=["benchmarks"],
)


@router.post(
    "/gagge",
    response_model=GaggeBenchmarkResponse,
)
def compare_with_gagge(
    request: GaggeBenchmarkRequest,
    session: Session = Depends(get_db),
) -> GaggeBenchmarkResponse:
    request = resolve_request_materials(
        session, request, fields=("material",)
    )

    try:
        return run_gagge_benchmark(request)
    except (ValueError, RuntimeError) as error:
        raise HTTPException(
            status_code=500,
            detail=f"Gagge benchmark calculation failed：{error}",
        ) from error
```

### File: `backend/app/api/comparisons.py`
```python
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import Response
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.session import get_db
from app.models.global_batch import GlobalBatchJob
from app.models.simulation_job import SimulationJob
from app.schemas.global_batch import BatchComparisonResponse
from app.schemas.simulation import WeatherSimulationResponse
from app.schemas.simulation_comparison import (
    DEFAULT_CORE_THRESHOLD_C,
    DEFAULT_SKIN_THRESHOLD_C,
    SimulationComparisonResponse,
)
from app.services.batch_comparison import ComparisonError, compare_batches, comparison_csv
from app.services.result_storage import load_simulation_result
from app.services.simulation_comparison import (
    SimulationComparisonError,
    compare_simulations,
    simulation_comparison_json,
    simulation_comparison_summary_csv,
    simulation_comparison_timeseries_csv,
)

router = APIRouter(prefix="/api/v1/comparisons", tags=["comparisons"])


def _load(session: Session, ids: str) -> list[GlobalBatchJob]:
    wanted = [item.strip() for item in ids.split(",") if item.strip()]
    batches = session.scalars(
        select(GlobalBatchJob)
        .options(selectinload(GlobalBatchJob.city_results))
        .where(GlobalBatchJob.id.in_(wanted))
    ).all()
    by_id = {b.id: b for b in batches}
    unknown = [i for i in wanted if i not in by_id]
    if unknown:
        raise HTTPException(status_code=404, detail=f"Global batch not found: {', '.join(unknown)}")
    return [by_id[i] for i in wanted]


def _compare(session: Session, ids: str, baseline: str | None) -> BatchComparisonResponse:
    try:
        return compare_batches(_load(session, ids), baseline)
    except ComparisonError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error


@router.get("/global-batches", response_model=BatchComparisonResponse)
def compare_global_batches(
    ids: str = Query(..., description="comma-separated batch ids"),
    baseline: str | None = None,
    session: Session = Depends(get_db),
):
    return _compare(session, ids, baseline)


@router.get("/global-batches/export")
def export_global_batch_comparison(
    ids: str = Query(...),
    baseline: str | None = None,
    session: Session = Depends(get_db),
) -> Response:
    content = comparison_csv(_compare(session, ids, baseline))
    return Response(
        content=content.encode("utf-8-sig"),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="global-batch-comparison.csv"'},
    )


def _load_simulations(
    session: Session,
    ids: str,
) -> list[tuple[SimulationJob, WeatherSimulationResponse]]:
    wanted = [item.strip() for item in ids.split(",") if item.strip()]
    if not wanted:
        raise HTTPException(status_code=422, detail="At least two simulation job ids are required")

    jobs = session.scalars(select(SimulationJob).where(SimulationJob.id.in_(wanted))).all()
    by_id = {j.id: j for j in jobs}
    unknown = [i for i in wanted if i not in by_id]
    if unknown:
        raise HTTPException(status_code=404, detail=f"Simulation job not found: {', '.join(unknown)}")

    loaded: list[tuple[SimulationJob, WeatherSimulationResponse]] = []
    for job_id in wanted:
        job = by_id[job_id]
        if job.status != "completed":
            raise HTTPException(
                status_code=409,
                detail=f"Simulation job {job.id} is not completed (status: {job.status})",
            )
        if not job.result_path:
            raise HTTPException(
                status_code=500,
                detail=f"Simulation job {job.id} is completed but missing result_path",
            )
        try:
            result = load_simulation_result(job.result_path)
        except FileNotFoundError as error:
            raise HTTPException(status_code=500, detail=str(error)) from error
        loaded.append((job, result))
    return loaded


def _compare_simulations(
    session: Session,
    ids: str,
    baseline: str | None,
    skin_threshold_c: float,
    core_threshold_c: float,
) -> SimulationComparisonResponse:
    pairs = _load_simulations(session, ids)
    try:
        return compare_simulations(
            pairs,
            baseline_id=baseline,
            skin_threshold_c=skin_threshold_c,
            core_threshold_c=core_threshold_c,
        )
    except SimulationComparisonError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error


@router.get("/simulations", response_model=SimulationComparisonResponse)
def compare_simulation_jobs(
    ids: str = Query(..., description="comma-separated simulation job ids (2-6)"),
    baseline: str | None = None,
    skin_threshold_c: float = Query(default=DEFAULT_SKIN_THRESHOLD_C, ge=20.0, le=45.0),
    core_threshold_c: float = Query(default=DEFAULT_CORE_THRESHOLD_C, ge=35.0, le=43.0),
    session: Session = Depends(get_db),
) -> SimulationComparisonResponse:
    return _compare_simulations(session, ids, baseline, skin_threshold_c, core_threshold_c)


@router.get("/simulations/export")
def export_simulation_comparison(
    ids: str = Query(..., description="comma-separated simulation job ids (2-6)"),
    baseline: str | None = None,
    skin_threshold_c: float = Query(default=DEFAULT_SKIN_THRESHOLD_C, ge=20.0, le=45.0),
    core_threshold_c: float = Query(default=DEFAULT_CORE_THRESHOLD_C, ge=35.0, le=43.0),
    kind: Literal["timeseries", "summary", "json"] = Query(default="timeseries"),
    session: Session = Depends(get_db),
) -> Response:
    comparison = _compare_simulations(session, ids, baseline, skin_threshold_c, core_threshold_c)
    if kind == "json":
        content = simulation_comparison_json(comparison)
        media_type = "application/json"
        filename = "simulation-comparison.json"
    elif kind == "summary":
        content = simulation_comparison_summary_csv(comparison)
        media_type = "text/csv"
        filename = "simulation-comparison-summary.csv"
    else:
        content = simulation_comparison_timeseries_csv(comparison)
        media_type = "text/csv"
        filename = "simulation-comparison-timeseries.csv"

    return Response(
        content=content.encode("utf-8-sig"),
        media_type=media_type,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )

```

### File: `backend/app/api/errors.py`
```python
# app/api/errors.py
"""Application-wide exception handlers."""

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.services.material_resolution import MaterialResolutionError


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(MaterialResolutionError)
    async def handle_material_resolution_error(
        _: Request,
        error: MaterialResolutionError,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            content={"detail": error.to_detail()},
        )
```

### File: `backend/app/api/global_batches.py`
```python
from datetime import (
    datetime,
    timezone,
)
import asyncio
import json

import anyio
from celery import group
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
    status,
    Request,
)
from fastapi.responses import Response,StreamingResponse
from sqlalchemy import (
    delete,
    func,
    select,
)
from sqlalchemy.orm import (
    Session,
    selectinload,
)

from app.core.cities import (
    get_city,
    list_cities,
)
from app.db.session import get_db, SessionLocal
from app.models.global_batch import (
    GlobalBatchJob,
    GlobalCityCheckpoint,
    GlobalCityResult,
)
from app.services.job_state import (
    CityStatus,
    assert_batch_transition,
    assert_city_transition,
    BatchStatus,
)

from app.services.leases import db_now
from app.services.stored_requests import load_stored_request
from uuid import uuid4

from app.schemas.global_batch import (
    GlobalBatchCreate,
    GlobalBatchDetail,
    GlobalBatchEstimateResponse,
    GlobalBatchListResponse,
    GlobalBatchResponse,
    CityCheckpointListResponse, 
    GlobalBatchProgressEvent
)
from app.schemas.global_batch_series import (
    GlobalBatchSeriesCreate,
    GlobalBatchSeriesDetail,
    GlobalBatchSeriesListResponse,
)
from app.schemas.global_batch_diurnal import (
    GlobalBatchDiurnalCreate,
    GlobalBatchDiurnalDetail,
    GlobalBatchDiurnalListResponse,
)
from app.services.global_batch_series import (
    build_series_detail,
    build_series_geojson,
    export_series_csv,
    export_series_json,
    summarize_series_item,
)
from app.services.global_batch_diurnal import (
    build_diurnal_detail,
    build_diurnal_geojson,
    export_diurnal_csv,
    export_diurnal_json,
    summarize_diurnal_item,
)
from app.services.annual_sampling import (
    estimate_sample_count,
)
from app.services.execution_profile import (
    resolve_execution_profile,
    resolve_queue_name,
)
from app.services.global_batch_export import (
    build_batch_export_zip,
    build_batch_geojson,
)
from app.services.global_batch_service import (
    batch_to_detail,
    batch_to_response,
    refresh_batch_status,
    batch_progress_event,
    city_checkpoints_to_response,
    load_checkpoint_months,
)
from app.services.material_resolution import (
    linked_material_version_ids,
    resolve_request_materials,
)
from app.worker.celery_app import celery_app
from app.worker.tasks import (
    run_global_city_analysis_task,
)

router = APIRouter(
    prefix="/api/v1/global-batches",
    tags=["global-batches"],
)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def load_batch(
    session: Session,
    batch_id: str,
) -> GlobalBatchJob | None:
    return session.scalar(
        select(GlobalBatchJob)
        .options(
            selectinload(
                GlobalBatchJob.city_results
            )
        )
        .where(
            GlobalBatchJob.id == batch_id
        )
    )


def submit_city_tasks(
    *,
    city_results: list[GlobalCityResult],
    queue_name: str,
):
    celery_group = group(
        run_global_city_analysis_task.s(
            result.id
        ).set(
            queue=queue_name
        )
        for result in city_results
    )

    return celery_group.apply_async()


@router.get("/cities")
def get_supported_cities() -> dict:
    return {
        "items": [
            {
                "id": city.id,
                "name": city.name,
                "country": city.country,
                "latitude": city.latitude,
                "longitude": city.longitude,
                "elevation_m": city.elevation_m,
                "timezone": city.timezone,
                "climate_type": city.climate_type,
            }
            for city in list_cities()
        ]
    }


@router.post(
    "/estimate",
    response_model=GlobalBatchEstimateResponse,
)
def estimate_global_batch(
    request: GlobalBatchCreate,
) -> GlobalBatchEstimateResponse:
    samples_per_city = estimate_sample_count(
        request
    )

    city_count = len(request.city_ids)

    month_count = (
        request.end_month
        - request.start_month
        + 1
    )

    total_samples = (
        samples_per_city
        * city_count
    )

    resolved_profile = resolve_execution_profile(
        request
    )

    resolved_queue = resolve_queue_name(
        request
    )

    heatwave_analysis_available = (
        request.enable_heatwave_analysis
        and request.analysis_resolution == "daily"
        and request.daily_stride_days == 1
    )

    return GlobalBatchEstimateResponse(
        city_count=city_count,
        month_count=month_count,
        samples_per_city=samples_per_city,
        total_samples=total_samples,
        thermal_simulation_count=(
            total_samples * 2
        ),
        estimated_weather_requests=(
            city_count * month_count
        ),
        analysis_resolution=(
            request.analysis_resolution
        ),
        resolved_execution_profile=(
            resolved_profile
        ),
        resolved_queue=resolved_queue,
        checkpoint_count_per_city=month_count,
        heatwave_analysis_available=(
            heatwave_analysis_available
        ),
    )


def _create_and_submit_batch(
    session: Session,
    request: GlobalBatchCreate,
    *,
    cities: list | None = None,
    already_resolved: bool = False,
) -> GlobalBatchJob:
    if cities is None:
        cities = []
        for city_id in request.city_ids:
            try:
                cities.append(get_city(city_id))
            except ValueError as error:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                    detail=str(error),
                ) from error

    if not already_resolved:
        request = resolve_request_materials(session, request)
    control_version_id, rc_version_id = linked_material_version_ids(request)
    queue_name = resolve_queue_name(request)

    batch = GlobalBatchJob(
        status="queued",
        stage="creating_city_tasks",
        progress=0,
        total_city_count=len(cities),
        request_json=request.model_dump(mode="json"),
        control_material_version_id=control_version_id,
        rc_material_version_id=rc_version_id,
    )
    session.add(batch)
    session.flush()

    city_results: list[GlobalCityResult] = []
    for city in cities:
        city_result = GlobalCityResult(
            batch_id=batch.id,
            city_id=city.id,
            city_name=city.name,
            country=city.country,
            latitude=city.latitude,
            longitude=city.longitude,
            status="queued",
            stage="queued",
            progress=0,
            completed_month_count=0,
            resumed_from_checkpoint=False,
        )
        session.add(city_result)
        city_results.append(city_result)

    session.commit()

    try:
        group_result = submit_city_tasks(
            city_results=city_results,
            queue_name=queue_name,
        )
        batch.celery_group_id = group_result.id
        batch.stage = "queued"
        for city_result, async_result in zip(
            city_results,
            group_result.results,
            strict=True,
        ):
            city_result.celery_task_id = async_result.id

        session.commit()
        session.refresh(batch)
    except Exception as error:
        now = utc_now()
        batch.status = "failed"
        batch.stage = "queue_submission_failed"
        batch.error_message = str(error)[:4000]
        batch.completed_at = now
        for result in city_results:
            result.status = "failed"
            result.stage = "queue_submission_failed"
            result.error_message = str(error)[:4000]
            result.completed_at = now
        session.commit()
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Unable to submit global batch to Celery: {error}",
        ) from error

    return batch


def _load_series_batches(session: Session, series_id: str) -> list[GlobalBatchJob]:
    return list(
        session.scalars(
            select(GlobalBatchJob)
            .options(selectinload(GlobalBatchJob.city_results))
            .where(GlobalBatchJob.request_json["series_id"].astext == series_id)
            .order_by(GlobalBatchJob.created_at.asc())
        ).all()
    )


def _load_diurnal_batches(session: Session, diurnal_group_id: str) -> list[GlobalBatchJob]:
    return list(
        session.scalars(
            select(GlobalBatchJob)
            .options(selectinload(GlobalBatchJob.city_results))
            .where(GlobalBatchJob.request_json["diurnal_group_id"].astext == diurnal_group_id)
            .order_by(GlobalBatchJob.created_at.asc())
        ).all()
    )


@router.post(
    "",
    response_model=GlobalBatchResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
def create_global_batch(
    request: GlobalBatchCreate,
    session: Session = Depends(get_db),
) -> GlobalBatchResponse:
    batch = _create_and_submit_batch(session, request)
    return batch_to_response(batch)


@router.post(
    "/series",
    response_model=GlobalBatchSeriesDetail,
    status_code=status.HTTP_202_ACCEPTED,
)
def create_global_batch_series(
    series_request: GlobalBatchSeriesCreate,
    session: Session = Depends(get_db),
) -> GlobalBatchSeriesDetail:
    cities = []
    for city_id in series_request.base.city_ids:
        try:
            cities.append(get_city(city_id))
        except ValueError as error:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=str(error),
            ) from error

    resolved_base = resolve_request_materials(session, series_request.base)
    series_id = str(uuid4())
    created_batches: list[GlobalBatchJob] = []

    for year in series_request.years:
        child_req = resolved_base.model_copy(
            update={
                "year": year,
                "series_id": series_id,
                "name": f"{series_request.name} [{year}]"[:200],
            }
        )
        batch = _create_and_submit_batch(
            session,
            child_req,
            cities=cities,
            already_resolved=True,
        )
        created_batches.append(batch)

    reloaded = _load_series_batches(session, series_id) or created_batches
    return build_series_detail(series_id, reloaded, series_name=series_request.name)


@router.get(
    "/series",
    response_model=GlobalBatchSeriesListResponse,
)
def list_global_batch_series(
    limit: int = Query(default=20, ge=1, le=100),
    session: Session = Depends(get_db),
) -> GlobalBatchSeriesListResponse:
    rows = session.scalars(
        select(GlobalBatchJob)
        .where(GlobalBatchJob.request_json["series_id"].astext.is_not(None))
        .order_by(GlobalBatchJob.created_at.desc())
    ).all()
    grouped: dict[str, list[GlobalBatchJob]] = {}
    for row in rows:
        sid = str((row.request_json or {}).get("series_id") or "")
        if sid:
            grouped.setdefault(sid, []).append(row)

    items = [summarize_series_item(sid, grp) for sid, grp in grouped.items()]
    items.sort(key=lambda item: item.created_at, reverse=True)
    return GlobalBatchSeriesListResponse(items=items[:limit], total=len(items))


@router.get(
    "/series/{series_id}",
    response_model=GlobalBatchSeriesDetail,
)
def get_global_batch_series(
    series_id: str,
    session: Session = Depends(get_db),
) -> GlobalBatchSeriesDetail:
    batches = _load_series_batches(session, series_id)
    if not batches:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch series not found",
        )
    return build_series_detail(series_id, batches)


@router.get("/series/{series_id}/geojson")
def get_global_batch_series_geojson(
    series_id: str,
    session: Session = Depends(get_db),
) -> dict:
    batches = _load_series_batches(session, series_id)
    if not batches:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch series not found",
        )
    detail = build_series_detail(series_id, batches)
    return build_series_geojson(detail)


@router.get("/series/{series_id}/export")
def export_global_batch_series(
    series_id: str,
    format: str = Query(default="csv", pattern="^(csv|json)$"),
    session: Session = Depends(get_db),
) -> Response:
    batches = _load_series_batches(session, series_id)
    if not batches:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch series not found",
        )
    detail = build_series_detail(series_id, batches)
    if format == "json":
        content = export_series_json(detail)
        media_type = "application/json"
        filename = f"global-series-{series_id}.json"
    else:
        content = export_series_csv(detail)
        media_type = "text/csv"
        filename = f"global-series-{series_id}.csv"
    return Response(
        content=content.encode("utf-8-sig"),
        media_type=media_type,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.post(
    "/diurnal",
    response_model=GlobalBatchDiurnalDetail,
    status_code=status.HTTP_202_ACCEPTED,
)
def create_global_batch_diurnal(
    diurnal_request: GlobalBatchDiurnalCreate,
    session: Session = Depends(get_db),
) -> GlobalBatchDiurnalDetail:
    cities = []
    for city_id in diurnal_request.base.city_ids:
        try:
            cities.append(get_city(city_id))
        except ValueError as error:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=str(error),
            ) from error

    resolved_base = resolve_request_materials(session, diurnal_request.base)
    diurnal_group_id = str(uuid4())
    created_batches: list[GlobalBatchJob] = []

    for hour in diurnal_request.start_hours:
        child_req = resolved_base.model_copy(
            update={
                "local_start_hour": hour,
                "diurnal_group_id": diurnal_group_id,
                "name": f"{diurnal_request.name} [{hour:02d}:00]"[:200],
            }
        )
        batch = _create_and_submit_batch(
            session,
            child_req,
            cities=cities,
            already_resolved=True,
        )
        created_batches.append(batch)

    reloaded = _load_diurnal_batches(session, diurnal_group_id) or created_batches
    return build_diurnal_detail(diurnal_group_id, reloaded, diurnal_name=diurnal_request.name)


@router.get(
    "/diurnal",
    response_model=GlobalBatchDiurnalListResponse,
)
def list_global_batch_diurnal(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    session: Session = Depends(get_db),
) -> GlobalBatchDiurnalListResponse:
    rows = session.scalars(
        select(GlobalBatchJob)
        .where(GlobalBatchJob.request_json["diurnal_group_id"].astext.is_not(None))
        .order_by(GlobalBatchJob.created_at.desc())
    ).all()
    grouped: dict[str, list[GlobalBatchJob]] = {}
    for row in rows:
        gid = str((row.request_json or {}).get("diurnal_group_id") or "")
        if gid:
            grouped.setdefault(gid, []).append(row)

    items = [summarize_diurnal_item(gid, grp) for gid, grp in grouped.items()]
    items.sort(key=lambda item: item.created_at, reverse=True)
    return GlobalBatchDiurnalListResponse(items=items[offset : offset + limit], total=len(items))


@router.get(
    "/diurnal/{diurnal_group_id}",
    response_model=GlobalBatchDiurnalDetail,
)
def get_global_batch_diurnal(
    diurnal_group_id: str,
    session: Session = Depends(get_db),
) -> GlobalBatchDiurnalDetail:
    batches = _load_diurnal_batches(session, diurnal_group_id)
    if not batches:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch diurnal profile group not found",
        )
    return build_diurnal_detail(diurnal_group_id, batches)


@router.get("/diurnal/{diurnal_group_id}/geojson")
def get_global_batch_diurnal_geojson(
    diurnal_group_id: str,
    session: Session = Depends(get_db),
) -> dict:
    batches = _load_diurnal_batches(session, diurnal_group_id)
    if not batches:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch diurnal profile group not found",
        )
    detail = build_diurnal_detail(diurnal_group_id, batches)
    return build_diurnal_geojson(detail)


@router.get("/diurnal/{diurnal_group_id}/export")
def export_global_batch_diurnal(
    diurnal_group_id: str,
    format: str = Query(default="csv", pattern="^(csv|json)$"),
    session: Session = Depends(get_db),
) -> Response:
    batches = _load_diurnal_batches(session, diurnal_group_id)
    if not batches:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch diurnal profile group not found",
        )
    detail = build_diurnal_detail(diurnal_group_id, batches)
    if format == "json":
        content = export_diurnal_json(detail)
        media_type = "application/json"
        filename = f"global-diurnal-{diurnal_group_id}.json"
    else:
        content = export_diurnal_csv(detail)
        media_type = "text/csv"
        filename = f"global-diurnal-{diurnal_group_id}.csv"
    return Response(
        content=content.encode("utf-8-sig"),
        media_type=media_type,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.get(
    "",
    response_model=GlobalBatchListResponse,
)
def list_global_batches(
    limit: int = Query(
        default=20,
        ge=1,
        le=100,
    ),
    offset: int = Query(
        default=0,
        ge=0,
    ),
    session: Session = Depends(get_db),
) -> GlobalBatchListResponse:
    total = session.scalar(
        select(func.count())
        .select_from(GlobalBatchJob)
    ) or 0

    batches = session.scalars(
        select(GlobalBatchJob)
        .order_by(
            GlobalBatchJob.created_at.desc()
        )
        .offset(offset)
        .limit(limit)
    ).all()

    return GlobalBatchListResponse(
        items=[
            batch_to_response(batch)
            for batch in batches
        ],
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get("/{batch_id}", response_model=GlobalBatchDetail)
def get_global_batch(batch_id: str, session: Session = Depends(get_db)) -> GlobalBatchDetail:
    batch = load_batch(session, batch_id)
    if batch is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Global batch not found")
    return batch_to_detail(
        batch,
        checkpoint_months=load_checkpoint_months(session, batch.id),
        now=db_now(session),
    )

PROGRESS_COLUMNS = (
    GlobalCityResult.id, GlobalCityResult.batch_id, GlobalCityResult.city_id,
    GlobalCityResult.status, GlobalCityResult.stage, GlobalCityResult.progress,
    GlobalCityResult.retry_count, GlobalCityResult.completed_month_count,
    GlobalCityResult.last_checkpoint_month, GlobalCityResult.last_heartbeat_at,
    GlobalCityResult.lease_owner, GlobalCityResult.lease_expires_at,
    GlobalCityResult.error_message,
)

TERMINAL_BATCH_STATUSES = {"completed", "partial_completed", "failed", "cancelled"}


@router.get(
    "/{batch_id}/cities/{city_result_id}/checkpoints",
    response_model=CityCheckpointListResponse,
)
def list_city_checkpoints(
    batch_id: str,
    city_result_id: str,
    session: Session = Depends(get_db),
) -> CityCheckpointListResponse:
    batch = session.get(GlobalBatchJob, batch_id)
    if batch is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Global batch not found")

    city_result = session.scalar(
        select(GlobalCityResult).where(
            GlobalCityResult.id == city_result_id,
            GlobalCityResult.batch_id == batch_id,
        )
    )
    if city_result is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="City result not found")

    return city_checkpoints_to_response(session, batch=batch, city_result=city_result)


def load_batch_progress_snapshot(batch_id: str) -> GlobalBatchProgressEvent | None:
    with SessionLocal() as session:
        batch = session.scalar(
            select(GlobalBatchJob)
            .options(selectinload(GlobalBatchJob.city_results).load_only(*PROGRESS_COLUMNS))
            .where(GlobalBatchJob.id == batch_id)
        )
        if batch is None:
            return None
        return batch_progress_event(batch, load_checkpoint_months(session, batch_id), now=db_now(session))


@router.get("/{batch_id}/events")
async def global_batch_events(batch_id: str, request: Request) -> StreamingResponse:
    """Server-sent progress. Emits ``progress`` when the lightweight snapshot
    changes and a final ``terminal`` event; clients fetch the full detail
    themselves when city counts change."""
    initial = await anyio.to_thread.run_sync(load_batch_progress_snapshot, batch_id)
    if initial is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Global batch not found")

    async def event_generator():
        previous_payload: str | None = None

        while True:
            if await request.is_disconnected():
                break

            snapshot = await anyio.to_thread.run_sync(load_batch_progress_snapshot, batch_id)
            if snapshot is None:
                yield 'event: error\ndata: {"detail":"batch not found"}\n\n'
                break

            payload = json.dumps(snapshot.model_dump(mode="json"), ensure_ascii=False)

            if payload != previous_payload:
                yield f"event: progress\ndata: {payload}\n\n"
                previous_payload = payload

            if snapshot.batch.status in TERMINAL_BATCH_STATUSES:
                yield f"event: terminal\ndata: {payload}\n\n"
                break

            await asyncio.sleep(2)

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )

@router.post(
    "/{batch_id}/cancel",
    response_model=GlobalBatchResponse,
)
def cancel_global_batch(
    batch_id: str,
    session: Session = Depends(get_db),
) -> GlobalBatchResponse:
    batch = load_batch(
        session,
        batch_id,
    )

    if batch is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch not found",
        )

    if batch.status in {
        "completed",
        "partial_completed",
        "failed",
        "cancelled",
    }:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                "Batch in terminal state "
                "cannot be cancelled"
            ),
        )

    now = utc_now()
    assert_batch_transition(batch.status, BatchStatus.CANCELLING)
    batch.status = "cancelling"
    batch.stage = (
        "waiting_for_cooperative_cancel"
    )
    batch.cancel_requested_at = batch.cancel_requested_at or now

    for result in batch.city_results:
        if result.status == "queued":
            result.status = "cancelled"
            result.stage = "cancelled"
            result.progress = 100
            result.last_heartbeat_at = now
            result.completed_at = now

        if (
            result.celery_task_id
            and result.status != "completed"
        ):
            celery_app.control.revoke(
                result.celery_task_id,
                terminate=False,
            )

    session.commit()

    refresh_batch_status(
        session,
        batch.id,
    )

    session.refresh(batch)

    return batch_to_response(batch)


@router.get(
    "/{batch_id}/geojson",
)
def get_global_batch_geojson(
    batch_id: str,
    session: Session = Depends(get_db),
) -> dict:
    batch = load_batch(
        session,
        batch_id,
    )

    if batch is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch not found",
        )

    return build_batch_geojson(batch)


@router.get(
    "/{batch_id}/export",
)
def export_global_batch(
    batch_id: str,
    session: Session = Depends(get_db),
) -> Response:
    batch = load_batch(
        session,
        batch_id,
    )

    if batch is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch not found",
        )

    export_content = build_batch_export_zip(
        batch
    )

    filename = (
        f"global-climate-adaptation-"
        f"{batch.id}.zip"
    )

    return Response(
        content=export_content,
        media_type="application/zip",
        headers={
            "Content-Disposition": (
                f'attachment; filename="{filename}"'
            ),
        },
    )


@router.post(
    "/{batch_id}/retry-failed",
    response_model=GlobalBatchResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
def retry_failed_cities(
    batch_id: str,
    session: Session = Depends(get_db),
) -> GlobalBatchResponse:
    batch = load_batch(
        session,
        batch_id,
    )

    if batch is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Global batch not found",
        )

    if batch.status not in {
        "failed",
        "partial_completed",
    }:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                "Only failed or partially completed "
                "batches can be retried"
            ),
        )

    failed_results = [
        result
        for result in batch.city_results
        if result.status == "failed"
    ]

    if not failed_results:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=(
                "The batch contains no failed cities"
            ),
        )

    request = load_stored_request(GlobalBatchCreate, batch.request_json)

    queue_name = resolve_queue_name(
        request
    )

    now = utc_now()

    for result in failed_results:
        assert_city_transition(result.status, CityStatus.QUEUED)

        has_checkpoints = session.scalar(
            select(func.count()).select_from(GlobalCityCheckpoint)
            .where(GlobalCityCheckpoint.city_result_id == result.id)
        ) or 0

        result.status = CityStatus.QUEUED
        result.stage = "queued_for_retry"
        result.progress = 0
        result.retry_count += 1

        result.error_message = None
        result.completed_at = None
        result.last_heartbeat_at = None
        result.lease_owner = None
        result.lease_expires_at = None

        for column in (
            "climate_adaptation_rate_percent", "exposure_coverage_percent",
            "annual_average_skin_improvement_c", "annual_average_core_improvement_c",
            "maximum_skin_improvement_c", "effective_cooling_hours",
            "sampled_day_count", "eligible_sample_count",
            "evaluated_weighted_days", "beneficial_weighted_days",
            "skin_improvement_p50_c", "skin_improvement_p90_c", "skin_improvement_p95_c",
            "core_improvement_p50_c", "core_improvement_p90_c", "core_improvement_p95_c",
            "heatwave_event_count", "longest_heatwave_days", "analytics_json",
        ):
            setattr(result, column, None)

        if request.resume_from_checkpoint:
            # Hint only; the worker decides after checking provenance.
            result.resumed_from_checkpoint = bool(result.monthly_json) or has_checkpoints > 0
        else:
            # The user asked for a clean recomputation: remove the durable rows
            # so the worker cannot resume from them.
            session.execute(
                delete(GlobalCityCheckpoint).where(GlobalCityCheckpoint.city_result_id == result.id)
            )
            result.monthly_json = None
            result.completed_month_count = 0
            result.last_checkpoint_month = None
            result.resumed_from_checkpoint = False
            result.started_at = None

    assert_batch_transition(batch.status, BatchStatus.RUNNING)
    batch.status = BatchStatus.RUNNING
    batch.stage = "retrying_failed_cities"

    already_processed_count = (
        batch.total_city_count
        - len(failed_results)
    )

    batch.progress = round(
        already_processed_count
        / max(1, batch.total_city_count)
        * 100
    )

    batch.failed_city_count = 0
    batch.completed_at = None
    batch.error_message = None
    batch.started_at = (
        batch.started_at or now
    )

    session.commit()

    try:
        group_result = submit_city_tasks(
            city_results=failed_results,
            queue_name=queue_name,
        )

        batch.celery_group_id = group_result.id

        for result, async_result in zip(
            failed_results,
            group_result.results,
            strict=True,
        ):
            result.celery_task_id = (
                async_result.id
            )

        session.commit()
        session.refresh(batch)

    except Exception as error:
        batch.status = "partial_completed"
        batch.stage = "retry_submission_failed"
        batch.error_message = str(
            error
        )[:4000]

        for result in failed_results:
            result.status = "failed"
            result.stage = (
                "retry_submission_failed"
            )
            result.error_message = str(
                error
            )[:4000]
            result.completed_at = now

        session.commit()

        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=(
                "Unable to submit retry tasks: "
                f"{error}"
            ),
        ) from error

    return batch_to_response(batch)
```

### File: `backend/app/api/materials.py`
```python
from typing import Annotated

from fastapi import (
    APIRouter, Depends, File, Form, HTTPException, Query, Response, UploadFile, status,
)

from sqlalchemy import delete, func, or_, select

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import (
    Session,
    selectinload,
)

from app.models.global_batch import GlobalBatchJob
from app.models.optimization_job import OptimizationJob
from app.models.simulation_job import SimulationJob

from app.db.session import get_db
from app.models.material import (
    Material,
    MaterialSpectrum,
    MaterialVersion,
)
from app.schemas.material import (
    InitialSpectrumPayload,
    MaterialCreate,
    MaterialListItem,
    MaterialListResponse,
    MaterialPresetItem,
    MaterialPresetSeedResponse,
    MaterialResponse,
    MaterialUpdate,
    MaterialVersionCreate,
    MaterialVersionResponse,
    SpectrumPoint,
    SpectrumResponse,
    SpectrumSummary,
    StandaloneSpectralDerivationResponse,
    MaterialVersionListItem,
    MaterialVersionListResponse,
)
from app.services.material_presets import (
    list_material_presets,
    material_to_list_item,
    seed_material_presets,
)
from app.services.material_resolution import (
    MaterialVersionNotFoundError,
    load_material_version,
    material_input_from_version,
)
from app.schemas.simulation import MaterialInput
from app.services.spectrum_parser import (
    parse_spectrum_csv,
)

from app.schemas.material import (
    SpectrumBandSummary,
    SolarSpectrumBandSummary,
    SpectralOpticalDerivation,
)
from app.services.planck import EMISSIVITY_REFERENCE_K
from app.services.solar_spectrum import (
    derive_version_optical_parameters,
    summarize_solar_spectrum,
)
from app.services.spectral_summary import summarize_ir_spectrum

router = APIRouter(
    prefix="/api/v1/materials",
    tags=["materials"],
)


def load_material(
    session: Session,
    material_id: str,
) -> Material | None:
    return session.scalar(
        select(Material)
        .options(
            selectinload(Material.versions)
            .selectinload(MaterialVersion.spectra)
        )
        .where(Material.id == material_id)
    )

def version_column_values(request: MaterialVersionCreate) -> dict:
    """Map the API payload to MaterialVersion column names."""
    values = request.model_dump(mode="json")
    values["parameter_sources_json"] = values.pop("parameter_sources")
    values.pop("copy_spectra_from_version_id", None)
    return values


@router.get(
    "/presets",
    response_model=list[MaterialPresetItem],
)
def get_material_presets() -> list[MaterialPresetItem]:
    """Curated literature radiative-cooling and baseline textile presets (Stage 24, ADR 0024)."""
    return list_material_presets()


@router.post(
    "/seed-presets",
    response_model=MaterialPresetSeedResponse,
)
def seed_presets(
    session: Session = Depends(get_db),
) -> MaterialPresetSeedResponse:
    """Idempotently seed missing literature textile presets into the database (Stage 24)."""
    return seed_material_presets(session)


@router.get(
    "/versions",
    response_model=MaterialVersionListResponse,
)
def list_material_versions(
    include_archived: bool = False,
    material_id: str | None = None,
    limit: int = Query(default=50, ge=1, le=200),
    offset: int = Query(default=0, ge=0),
    session: Session = Depends(get_db),
) -> MaterialVersionListResponse:
    """Flat list of versions for simulation-form pickers (Stage 4)."""
    filters = []

    if not include_archived:
        filters.append(Material.is_archived.is_(False))

    if material_id:
        filters.append(MaterialVersion.material_id == material_id)

    total = session.scalar(
        select(func.count())
        .select_from(MaterialVersion)
        .join(MaterialVersion.material)
        .where(*filters)
    ) or 0

    versions = session.scalars(
        select(MaterialVersion)
        .join(MaterialVersion.material)
        .options(selectinload(MaterialVersion.material))
        .where(*filters)
        .order_by(
            Material.name.asc(),
            MaterialVersion.version_number.desc(),
        )
        .offset(offset)
        .limit(limit)
    ).all()

    return MaterialVersionListResponse(
        items=[
            MaterialVersionListItem(
                id=version.id,
                material_id=version.material_id,
                material_name=version.material.name,
                material_slug=version.material.slug,
                version_number=version.version_number,
                mode=version.mode,
                clothing_insulation_clo=version.clothing_insulation_clo,
                evaporative_resistance_m2pa_w=version.evaporative_resistance_m2pa_w,
                clothing_area_factor=version.clothing_area_factor,
                solar_reflectance=version.solar_reflectance,
                solar_transmittance=version.solar_transmittance,
                infrared_emissivity=version.infrared_emissivity,
                infrared_transmittance=version.infrared_transmittance,
                source_type=version.source_type,
                is_archived=version.material.is_archived,
                created_at=version.created_at,
                infrared_emissivity_window=version.infrared_emissivity_window,
                infrared_emissivity_ground_facing=version.infrared_emissivity_ground_facing,
            )
            for version in versions
        ],
        total=total,
        limit=limit,
        offset=offset,
    )

@router.post(
    "/derive-spectra",
    response_model=StandaloneSpectralDerivationResponse,
)
async def derive_standalone_spectra(
    solar_reflectance: UploadFile | None = File(default=None),
    solar_transmittance: UploadFile | None = File(default=None),
    mir_emissivity: UploadFile | None = File(default=None),
    mir_transmittance: UploadFile | None = File(default=None),
    temperature_k: float = Form(default=EMISSIVITY_REFERENCE_K, ge=200.0, le=400.0),
    elevation_m: float = Form(default=0.0, ge=0.0, le=6000.0),
    existing_solar_reflectance: float = Form(default=0.5, ge=0.0, le=1.0),
    existing_solar_transmittance: float = Form(default=0.0, ge=0.0, le=1.0),
    existing_infrared_emissivity: float = Form(default=0.9, ge=0.0, le=1.0),
    existing_infrared_transmittance: float = Form(default=0.0, ge=0.0, le=1.0),
) -> StandaloneSpectralDerivationResponse:
    """Stateless 1-step spectral CSV parsing and optical parameter derivation prior to v1 creation (Stage 28)."""
    uploads: list[tuple[str, UploadFile | None]] = [
        ("solar_reflectance", solar_reflectance),
        ("solar_transmittance", solar_transmittance),
        ("mir_emissivity", mir_emissivity),
        ("mir_transmittance", mir_transmittance),
    ]
    provided = [(spec_type, upload) for spec_type, upload in uploads if upload is not None]
    if not provided:
        raise HTTPException(status_code=422, detail="Upload at least one CSV spectrum file")

    spectra_map: dict[str, list[dict[str, float]]] = {}
    payloads: list[InitialSpectrumPayload] = []
    for spec_type, upload in provided:
        if not upload.filename or not upload.filename.lower().endswith(".csv"):
            raise HTTPException(
                status_code=422,
                detail=f"Spectrum '{spec_type}' must be a .csv file",
            )
        raw_bytes = await upload.read()
        try:
            parsed = parse_spectrum_csv(raw_bytes)
        except ValueError as error:
            raise HTTPException(status_code=422, detail=f"{spec_type}: {error}") from error
        spectra_map[spec_type] = parsed.points
        payloads.append(
            InitialSpectrumPayload(
                spectrum_type=spec_type,  # type: ignore[arg-type]
                points=[SpectrumPoint(**pt) for pt in parsed.points],
                minimum_wavelength_um=parsed.minimum_wavelength_um,
                maximum_wavelength_um=parsed.maximum_wavelength_um,
                original_filename=upload.filename,
                file_checksum_sha256=parsed.checksum_sha256,
            )
        )

    derivation = derive_version_optical_parameters(
        spectra_map,
        material_version_id="preview",
        version_number=1,
        temperature_k=temperature_k,
        elevation_m=elevation_m,
        existing_solar_reflectance=existing_solar_reflectance,
        existing_solar_transmittance=existing_solar_transmittance,
        existing_infrared_emissivity=existing_infrared_emissivity,
        existing_infrared_transmittance=existing_infrared_transmittance,
    )
    return StandaloneSpectralDerivationResponse(derivation=derivation, spectra=payloads)


@router.post(
    "",
    response_model=MaterialResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_material(
    request: MaterialCreate,
    session: Session = Depends(get_db),
) -> MaterialResponse:
    if request.initial_spectra:
        seen_types = [s.spectrum_type for s in request.initial_spectra]
        if len(seen_types) != len(set(seen_types)):
            raise HTTPException(
                status_code=422,
                detail="Duplicate spectrum_type in initial_spectra",
            )

    material = Material(
        name=request.name,
        slug=request.slug,
        description=request.description,
        institution=request.institution,
    )

    version = MaterialVersion(
        version_number=1,
        **version_column_values(request.initial_version),
    )

    if request.initial_spectra:
        for spec in request.initial_spectra:
            pts = [pt.model_dump(mode="json") for pt in spec.points]
            version.spectra.append(
                MaterialSpectrum(
                    spectrum_type=spec.spectrum_type,
                    wavelength_unit="um",
                    points_json=pts,
                    point_count=len(pts),
                    minimum_wavelength_um=spec.minimum_wavelength_um,
                    maximum_wavelength_um=spec.maximum_wavelength_um,
                    original_filename=spec.original_filename,
                    file_checksum_sha256=spec.file_checksum_sha256,
                )
            )

    material.versions.append(version)
    session.add(material)

    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()

        raise HTTPException(
            status_code=409,
            detail="The material slug already exists",
        ) from error

    created = load_material(
        session,
        material.id,
    )

    if created is None:
        raise HTTPException(
            status_code=500,
            detail="Failed to reload the created material",
        )

    return MaterialResponse.model_validate(
        created
    )


@router.get(
    "",
    response_model=MaterialListResponse,
)
def list_materials(
    include_archived: bool = False,
    search: str | None = None,
    limit: int = Query(
        default=20,
        ge=1,
        le=100,
    ),
    offset: int = Query(
        default=0,
        ge=0,
    ),
    session: Session = Depends(get_db),
) -> MaterialListResponse:
    filters = []

    if not include_archived:
        filters.append(
            Material.is_archived.is_(False)
        )

    if search:
        filters.append(
            Material.name.ilike(
                f"%{search.strip()}%"
            )
        )

    total = session.scalar(
        select(func.count())
        .select_from(Material)
        .where(*filters)
    ) or 0

    materials = session.scalars(
        select(Material)
        .options(
            selectinload(Material.versions)
        )
        .where(*filters)
        .order_by(Material.created_at.desc())
        .offset(offset)
        .limit(limit)
    ).all()

    items = [material_to_list_item(material) for material in materials]

    return MaterialListResponse(
        items=items,
        total=total,
        limit=limit,
        offset=offset,
    )


@router.get(
    "/{material_id}",
    response_model=MaterialResponse,
)
def get_material(
    material_id: str,
    session: Session = Depends(get_db),
) -> MaterialResponse:
    material = load_material(
        session,
        material_id,
    )

    if material is None:
        raise HTTPException(
            status_code=404,
            detail="Material not found",
        )

    return MaterialResponse.model_validate(
        material
    )


@router.patch("/{material_id}", response_model=MaterialResponse)
def update_material(
    material_id: str,
    request: MaterialUpdate,
    session: Session = Depends(get_db),
) -> MaterialResponse:
    material = session.get(Material, material_id)
    if material is None:
        raise HTTPException(status_code=404, detail="Material not found")

    for field, value in request.model_dump(exclude_unset=True).items():
        setattr(material, field, value)

    try:
        session.commit()
    except IntegrityError as error:
        session.rollback()
        raise HTTPException(
            status_code=409, detail="Material update conflicts with existing data"
        ) from error

    return MaterialResponse.model_validate(load_material(session, material_id))

def count_material_references(session: Session, material_id: str) -> dict[str, int]:
    """Jobs whose control, RC, or optimization base garment used any version of this material."""
    version_ids = select(MaterialVersion.id).where(MaterialVersion.material_id == material_id)

    def count(model) -> int:
        return session.scalar(
            select(func.count()).select_from(model).where(
                or_(
                    model.control_material_version_id.in_(version_ids),
                    model.rc_material_version_id.in_(version_ids),
                )
            )
        ) or 0

    optimization_count = session.scalar(
        select(func.count()).select_from(OptimizationJob).where(
            or_(
                OptimizationJob.control_material_version_id.in_(version_ids),
                OptimizationJob.base_material_version_id.in_(version_ids),
            )
        )
    ) or 0

    return {
        "simulation_job_count": count(SimulationJob),
        "global_batch_count": count(GlobalBatchJob),
        "optimization_job_count": optimization_count,
    }


@router.delete(
    "/{material_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def delete_material(material_id: str, session: Session = Depends(get_db)) -> Response:
    """Hard delete, only when no simulation references any of its versions.

    The job FKs are ON DELETE SET NULL, so deleting a referenced material would
    silently detach provenance. Referenced materials must be archived instead.
    """
    if session.get(Material, material_id) is None:
        raise HTTPException(status_code=404, detail="Material not found")

    references = count_material_references(session, material_id)
    if (
        references["simulation_job_count"]
        or references["global_batch_count"]
        or references["optimization_job_count"]
    ):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "code": "MATERIAL_IN_USE",
                "message": (
                    "Versions of this material are referenced by "
                    f"{references['simulation_job_count']} simulation job(s), "
                    f"{references['global_batch_count']} global batch(es), and "
                    f"{references['optimization_job_count']} optimization job(s). "
                    "Archive it instead: archived materials are hidden from lists "
                    "and pickers but keep their provenance."
                ),
                **references,
            },
        )

    # Versions and spectra go with it via ON DELETE CASCADE.
    session.execute(delete(Material).where(Material.id == material_id))
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)

@router.post(
    "/{material_id}/versions",
    response_model=MaterialVersionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_material_version(
    material_id: str,
    request: MaterialVersionCreate,
    session: Session = Depends(get_db),
) -> MaterialVersionResponse:
    material = session.get(
        Material,
        material_id,
    )

    if material is None:
        raise HTTPException(
            status_code=404,
            detail="Material not found",
        )

    latest_version = session.scalar(
        select(
            func.max(
                MaterialVersion.version_number
            )
        )
        .where(
            MaterialVersion.material_id
            == material_id
        )
    ) or 0

    version = MaterialVersion(
        material_id=material_id,
        version_number=latest_version + 1,
        **version_column_values(request),
    )

    if request.copy_spectra_from_version_id:
        source_version = session.get(MaterialVersion, request.copy_spectra_from_version_id)
        if source_version is None or source_version.material_id != material_id:
            raise HTTPException(
                status_code=404,
                detail="Source material version for spectrum copy not found on this material",
            )
        source_spectra = session.scalars(
            select(MaterialSpectrum).where(
                MaterialSpectrum.material_version_id == source_version.id
            )
        ).all()
        for spec in source_spectra:
            version.spectra.append(
                MaterialSpectrum(
                    spectrum_type=spec.spectrum_type,
                    wavelength_unit=spec.wavelength_unit,
                    points_json=list(spec.points_json),
                    point_count=spec.point_count,
                    minimum_wavelength_um=spec.minimum_wavelength_um,
                    maximum_wavelength_um=spec.maximum_wavelength_um,
                    original_filename=spec.original_filename,
                    file_checksum_sha256=spec.file_checksum_sha256,
                )
            )

    session.add(version)
    session.commit()
    reloaded = session.scalar(
        select(MaterialVersion)
        .options(selectinload(MaterialVersion.spectra))
        .where(MaterialVersion.id == version.id)
    )

    return MaterialVersionResponse.model_validate(
        reloaded or version
    )


@router.get(
    "/versions/{version_id}/simulation-input",
    response_model=MaterialInput,
)
def material_version_to_simulation_input(
    version_id: str,
    session: Session = Depends(get_db),
) -> MaterialInput:
    try:
        version = load_material_version(session, version_id)
    except MaterialVersionNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail="Material version not found",
        ) from error

    # MaterialVersionInvalidError propagates to the global 422 handler.
    return material_input_from_version(version)


@router.post(
    "/versions/{version_id}/spectra",
    response_model=SpectrumResponse,
)
async def upload_material_spectrum(
    version_id: str,
    spectrum_type: Annotated[
        str,
        Form(),
    ],
    file: Annotated[
        UploadFile,
        File(),
    ],
    session: Session = Depends(get_db),
) -> SpectrumResponse:
    allowed_types = {
        "solar_reflectance",
        "solar_transmittance",
        "mir_emissivity",
        "mir_transmittance",
    }

    if spectrum_type not in allowed_types:
        raise HTTPException(
            status_code=422,
            detail="Unsupported spectrum type",
        )

    version = session.get(
        MaterialVersion,
        version_id,
    )

    if version is None:
        raise HTTPException(
            status_code=404,
            detail="Material version not found",
        )

    if not file.filename:
        raise HTTPException(
            status_code=422,
            detail="Missing filename",
        )

    if not file.filename.lower().endswith(
        ".csv"
    ):
        raise HTTPException(
            status_code=422,
            detail="Only CSV files are accepted",
        )

    file_bytes = await file.read()

    try:
        parsed = parse_spectrum_csv(
            file_bytes
        )
    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error

    spectrum = session.scalar(
        select(MaterialSpectrum)
        .where(
            MaterialSpectrum.material_version_id
            == version_id,
            MaterialSpectrum.spectrum_type
            == spectrum_type,
        )
    )

    if spectrum is None:
        spectrum = MaterialSpectrum(
            material_version_id=version_id,
            spectrum_type=spectrum_type,
            wavelength_unit="um",
            points_json=parsed.points,
            point_count=len(parsed.points),
            minimum_wavelength_um=(
                parsed.minimum_wavelength_um
            ),
            maximum_wavelength_um=(
                parsed.maximum_wavelength_um
            ),
            original_filename=file.filename,
            file_checksum_sha256=(
                parsed.checksum_sha256
            ),
        )

        session.add(spectrum)
    else:
        spectrum.points_json = parsed.points
        spectrum.point_count = len(
            parsed.points
        )
        spectrum.minimum_wavelength_um = (
            parsed.minimum_wavelength_um
        )
        spectrum.maximum_wavelength_um = (
            parsed.maximum_wavelength_um
        )
        spectrum.original_filename = (
            file.filename
        )
        spectrum.file_checksum_sha256 = (
            parsed.checksum_sha256
        )

    session.commit()
    session.refresh(spectrum)

    return SpectrumResponse(
        summary=SpectrumSummary.model_validate(
            spectrum
        ),
        points=parsed.points,
    )


@router.get(
    "/versions/{version_id}/spectra/{spectrum_type}",
    response_model=SpectrumResponse,
)
def get_material_spectrum(
    version_id: str,
    spectrum_type: str,
    session: Session = Depends(get_db),
) -> SpectrumResponse:
    spectrum = session.scalar(
        select(MaterialSpectrum)
        .where(
            MaterialSpectrum.material_version_id
            == version_id,
            MaterialSpectrum.spectrum_type
            == spectrum_type,
        )
    )

    if spectrum is None:
        raise HTTPException(
            status_code=404,
            detail="Spectrum data not found",
        )

    return SpectrumResponse(
        summary=SpectrumSummary.model_validate(
            spectrum
        ),
        points=spectrum.points_json,
    )

@router.get(
    "/versions/{version_id}/spectra/{spectrum_type}/band-summary",
    response_model=SpectrumBandSummary,
)
def get_spectrum_band_summary(
    version_id: str,
    spectrum_type: str,
    temperature_k: float = Query(default=EMISSIVITY_REFERENCE_K, ge=200.0, le=400.0),
    session: Session = Depends(get_db),
) -> SpectrumBandSummary:
    if spectrum_type not in {"mir_emissivity", "mir_transmittance"}:
        raise HTTPException(status_code=422, detail="Band summary is defined for IR spectra only")

    spectrum = session.scalar(
        select(MaterialSpectrum).where(
            MaterialSpectrum.material_version_id == version_id,
            MaterialSpectrum.spectrum_type == spectrum_type,
        )
    )
    if spectrum is None:
        raise HTTPException(status_code=404, detail="Spectrum data not found")

    return summarize_ir_spectrum(
        spectrum.points_json, spectrum_type=spectrum_type, temperature_k=temperature_k
    )


@router.get(
    "/versions/{version_id}/spectra/{spectrum_type}/solar-summary",
    response_model=SolarSpectrumBandSummary,
)
def get_solar_spectrum_summary(
    version_id: str,
    spectrum_type: str,
    elevation_m: float = Query(default=0.0, ge=0.0, le=6000.0),
    session: Session = Depends(get_db),
) -> SolarSpectrumBandSummary:
    if spectrum_type not in {"solar_reflectance", "solar_transmittance"}:
        raise HTTPException(
            status_code=422,
            detail="Solar summary is defined for solar_reflectance and solar_transmittance only",
        )

    spectrum = session.scalar(
        select(MaterialSpectrum).where(
            MaterialSpectrum.material_version_id == version_id,
            MaterialSpectrum.spectrum_type == spectrum_type,
        )
    )
    if spectrum is None:
        raise HTTPException(status_code=404, detail="Spectrum data not found")

    return summarize_solar_spectrum(
        spectrum.points_json,
        spectrum_type=spectrum_type,  # type: ignore[arg-type]
        elevation_m=elevation_m,
    )


@router.get(
    "/versions/{version_id}/spectral-derivation",
    response_model=SpectralOpticalDerivation,
)
def get_version_spectral_derivation(
    version_id: str,
    temperature_k: float = Query(default=EMISSIVITY_REFERENCE_K, ge=200.0, le=400.0),
    elevation_m: float = Query(default=0.0, ge=0.0, le=6000.0),
    session: Session = Depends(get_db),
) -> SpectralOpticalDerivation:
    version = session.get(MaterialVersion, version_id)
    if version is None:
        raise HTTPException(status_code=404, detail="Material version not found")

    spectra = session.scalars(
        select(MaterialSpectrum).where(MaterialSpectrum.material_version_id == version_id)
    ).all()
    spectra_map = {spec.spectrum_type: spec.points_json for spec in spectra}
    return derive_version_optical_parameters(
        spectra_map,
        material_version_id=version.id,
        version_number=version.version_number,
        temperature_k=temperature_k,
        elevation_m=elevation_m,
        existing_solar_reflectance=version.solar_reflectance,
        existing_solar_transmittance=version.solar_transmittance,
        existing_infrared_emissivity=version.infrared_emissivity,
        existing_infrared_transmittance=version.infrared_transmittance,
    )
```

### File: `backend/app/api/model.py`
```python
"""Read-only endpoints exposing model constants, defaults and input metadata."""

from fastapi import APIRouter, HTTPException

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.provenance import (
    MaterialFieldManifest,
    ModelMetadata,
    ModelParameter,
    ModelParameterManifest,
)
from app.schemas.activity import ACTIVITY_PRESETS, ActivityPreset

from app.services.material_fields import build_material_field_manifest
from app.services.model_parameters import (
    MODEL_PARAMETERS,
    build_model_metadata,
    build_model_parameter_manifest,
)
from app.schemas.environment import ENVIRONMENT_PRESETS, EnvironmentAssumptions, preset_assumptions


router = APIRouter(prefix="/api/v1/model", tags=["model"])


@router.get("/metadata", response_model=ModelMetadata)
def get_model_metadata() -> ModelMetadata:
    """Version and fingerprint of the active parameter set."""
    return build_model_metadata()


@router.get("/parameters", response_model=ModelParameterManifest)
def get_model_parameters() -> ModelParameterManifest:
    return build_model_parameter_manifest()


@router.get("/parameters/{name}", response_model=ModelParameter)
def get_model_parameter(name: str) -> ModelParameter:
    parameter = MODEL_PARAMETERS.get(name)

    if parameter is None:
        raise HTTPException(
            status_code=404,
            detail=f"Unknown model parameter: {name}",
        )

    return parameter


@router.get("/material-fields", response_model=MaterialFieldManifest)
def get_material_fields() -> MaterialFieldManifest:
    """Bounds, units, defaults and derivation rules of MaterialInput."""
    return build_material_field_manifest()


@router.get(
    "/environment-assumptions/defaults",
    response_model=EnvironmentAssumptions,
)
def get_default_environment_assumptions() -> EnvironmentAssumptions:
    return EnvironmentAssumptions()

@router.get(
    "/environment-assumptions/presets",
    response_model=dict[str, EnvironmentAssumptions],
)
def get_environment_presets() -> dict[str, EnvironmentAssumptions]:
    return {name: preset_assumptions(name) for name in ENVIRONMENT_PRESETS}

@router.get("/activity-presets", response_model=dict[str, ActivityPreset])
def get_activity_presets() -> dict[str, ActivityPreset]:
    return ACTIVITY_PRESETS
```

### File: `backend/app/api/ops.py`
```python
"""Operational health and non-destructive stale cancellation recovery (Stages 8 & 37)."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import logging

from fastapi import APIRouter, Depends, Query
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.time import utc_now
from app.db.session import get_db
from app.models.global_batch import GlobalBatchJob, GlobalCityResult
from app.models.simulation_job import SimulationJob
from app.schemas.ops import (
    LeaseSummary,
    OpsStatusResponse,
    StaleCancellationRecoveryItem,
    StaleCancellationRecoveryResponse,
    WorkerStatus,
)
from app.services.global_batch_service import refresh_batch_status
from app.services.job_state import (
    BatchStatus,
    CityStatus,
    JobStatus,
    assert_batch_transition,
    assert_city_transition,
    assert_job_transition,
    derive_batch_status,
)
from app.services.leases import db_now
from app.worker.celery_app import celery_app


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1/ops", tags=["ops"])

INSPECT_TIMEOUT_SECONDS = 1.0


def _ensure_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def inspect_workers(timeout: float = INSPECT_TIMEOUT_SECONDS) -> tuple[bool, list[WorkerStatus]]:
    """Ping Celery workers. Broker failures are reported, never raised."""
    try:
        inspector = celery_app.control.inspect(timeout=timeout)
        pong = inspector.ping() or {}
        active = inspector.active() or {}
        reserved = inspector.reserved() or {}
    except Exception as error:  # noqa: BLE001 - kombu raises many transport-specific types
        logger.warning("Celery inspect failed: %s", error)
        return False, []

    workers = [
        WorkerStatus(
            name=name,
            active_task_count=len(active.get(name, []) or []),
            reserved_task_count=len(reserved.get(name, []) or []),
        )
        for name in sorted(pong)
    ]
    return True, workers


def summarize_leases(session: Session) -> LeaseSummary:
    now = db_now(session)

    city_counts = dict(
        session.execute(
            select(GlobalCityResult.status, func.count())
            .group_by(GlobalCityResult.status)
        ).all()
    )

    live = session.scalar(
        select(func.count()).select_from(GlobalCityResult).where(
            GlobalCityResult.lease_owner.is_not(None),
            GlobalCityResult.lease_expires_at > now,
        )
    ) or 0

    expired = session.scalar(
        select(func.count()).select_from(GlobalCityResult).where(
            GlobalCityResult.status == "running",
            GlobalCityResult.lease_expires_at.is_not(None),
            GlobalCityResult.lease_expires_at <= now,
        )
    ) or 0

    batch_counts = dict(
        session.execute(
            select(GlobalBatchJob.status, func.count()).group_by(GlobalBatchJob.status)
        ).all()
    )

    return LeaseSummary(
        running_cities=city_counts.get("running", 0),
        queued_cities=city_counts.get("queued", 0),
        live_leases=live,
        expired_leases=expired,
        running_batches=batch_counts.get("running", 0),
        cancelling_batches=batch_counts.get("cancelling", 0),
    )


def recover_stale_cancellations(
    session: Session,
    *,
    older_than_minutes: int = 30,
    dry_run: bool = False,
) -> StaleCancellationRecoveryResponse:
    """Transition orphaned ``cancelling`` batches and jobs to terminal ``cancelled`` / ``partial_completed``.

    Strictly non-destructive: zero database rows or checkpoint payloads are deleted,
    and any batch/job holding an unexpired worker lease is skipped safely.
    """
    now = _ensure_utc(db_now(session))
    cutoff = now - timedelta(minutes=older_than_minutes)

    recovered_batch_ids: list[str] = []
    recovered_job_ids: list[str] = []
    skipped_live_lease_batch_ids: list[str] = []
    skipped_live_lease_job_ids: list[str] = []
    items: list[StaleCancellationRecoveryItem] = []
    total_city_transitions = 0

    cancelling_batches = session.scalars(
        select(GlobalBatchJob)
        .where(GlobalBatchJob.status == BatchStatus.CANCELLING.value)
        .order_by(GlobalBatchJob.created_at.asc())
    ).all()

    for batch in cancelling_batches:
        ref_raw = batch.cancel_requested_at or batch.updated_at or batch.created_at
        ref_ts = _ensure_utc(ref_raw) if ref_raw is not None else cutoff
        if ref_ts > cutoff:
            continue

        cities = session.scalars(
            select(GlobalCityResult)
            .where(GlobalCityResult.batch_id == batch.id)
            .order_by(GlobalCityResult.city_id.asc())
        ).all()

        batch_has_live_lease = (
            batch.lease_owner is not None
            and batch.lease_expires_at is not None
            and _ensure_utc(batch.lease_expires_at) > now
        )
        city_has_live_lease = any(
            c.lease_owner is not None
            and c.lease_expires_at is not None
            and _ensure_utc(c.lease_expires_at) > now
            for c in cities
        )
        if batch_has_live_lease or city_has_live_lease:
            skipped_live_lease_batch_ids.append(batch.id)
            continue

        pending_cities = [
            c
            for c in cities
            if c.status in (CityStatus.QUEUED.value, CityStatus.RUNNING.value)
        ]
        for city in pending_cities:
            assert_city_transition(city.status, CityStatus.CANCELLED.value)

        completed_count = sum(1 for c in cities if c.status == CityStatus.COMPLETED.value)
        failed_count = sum(1 for c in cities if c.status == CityStatus.FAILED.value)
        cancelled_count = (
            sum(1 for c in cities if c.status == CityStatus.CANCELLED.value)
            + len(pending_cities)
        )
        effective_total = max(batch.total_city_count, len(cities))
        derived = derive_batch_status(
            {
                "completed": completed_count,
                "failed": failed_count,
                "cancelled": cancelled_count,
            },
            effective_total,
            cancel_requested=True,
        )
        if derived is None:
            derived = (
                BatchStatus.PARTIAL_COMPLETED
                if completed_count > 0
                else BatchStatus.CANCELLED
            )
        assert_batch_transition(batch.status, derived.value)

        age_minutes = round(max(0.0, (now - ref_ts).total_seconds() / 60.0), 2)
        previous_status = batch.status

        if not dry_run:
            for city in pending_cities:
                city.status = CityStatus.CANCELLED.value
                city.stage = CityStatus.CANCELLED.value
                city.lease_owner = None
                city.lease_expires_at = None
                city.completed_at = city.completed_at or now
                city.updated_at = now

            batch.cancel_requested_at = batch.cancel_requested_at or ref_ts
            batch.lease_owner = None
            batch.lease_expires_at = None
            session.flush()
            refresh_batch_status(session, batch.id)

            refreshed = session.get(GlobalBatchJob, batch.id)
            if refreshed is not None and refreshed.status == BatchStatus.CANCELLING.value:
                assert_batch_transition(refreshed.status, derived.value)
                refreshed.status = derived.value
                refreshed.stage = derived.value
                refreshed.progress = 100
                refreshed.completed_at = refreshed.completed_at or now
                refreshed.updated_at = now
                session.commit()

        recovered_batch_ids.append(batch.id)
        total_city_transitions += len(pending_cities)
        items.append(
            StaleCancellationRecoveryItem(
                kind="global_batch",
                id=batch.id,
                previous_status=previous_status,
                target_status=derived.value,
                age_minutes=age_minutes,
                transitioned_city_count=len(pending_cities),
            )
        )

    cancelling_jobs = session.scalars(
        select(SimulationJob)
        .where(SimulationJob.status == JobStatus.CANCELLING.value)
        .order_by(SimulationJob.created_at.asc())
    ).all()

    for job in cancelling_jobs:
        ref_raw = job.updated_at or job.created_at
        ref_ts = _ensure_utc(ref_raw) if ref_raw is not None else cutoff
        if ref_ts > cutoff:
            continue

        job_has_live_lease = (
            job.lease_owner is not None
            and job.lease_expires_at is not None
            and _ensure_utc(job.lease_expires_at) > now
        )
        if job_has_live_lease:
            skipped_live_lease_job_ids.append(job.id)
            continue

        assert_job_transition(job.status, JobStatus.CANCELLED.value)
        age_minutes = round(max(0.0, (now - ref_ts).total_seconds() / 60.0), 2)
        previous_status = job.status

        if not dry_run:
            job.status = JobStatus.CANCELLED.value
            job.stage = JobStatus.CANCELLED.value
            job.progress = 100
            job.lease_owner = None
            job.lease_expires_at = None
            job.completed_at = job.completed_at or now
            job.updated_at = now
            session.commit()

        recovered_job_ids.append(job.id)
        items.append(
            StaleCancellationRecoveryItem(
                kind="simulation_job",
                id=job.id,
                previous_status=previous_status,
                target_status=JobStatus.CANCELLED.value,
                age_minutes=age_minutes,
                transitioned_city_count=0,
            )
        )

    return StaleCancellationRecoveryResponse(
        checked_at=utc_now(),
        older_than_minutes=older_than_minutes,
        dry_run=dry_run,
        recovered_batch_ids=recovered_batch_ids,
        recovered_job_ids=recovered_job_ids,
        transitioned_city_count=total_city_transitions,
        skipped_live_lease_batch_ids=skipped_live_lease_batch_ids,
        skipped_live_lease_job_ids=skipped_live_lease_job_ids,
        items=items,
    )


@router.get("/status", response_model=OpsStatusResponse)
def ops_status(session: Session = Depends(get_db)) -> OpsStatusResponse:
    current_settings = get_settings()
    broker_reachable, workers = inspect_workers()

    return OpsStatusResponse(
        checked_at=utc_now(),
        broker_reachable=broker_reachable,
        worker_count=len(workers),
        workers=workers,
        leases=summarize_leases(session),
        lease_ttl_seconds=current_settings.CITY_LEASE_TTL_SECONDS,
        heartbeat_interval_seconds=current_settings.CITY_HEARTBEAT_SECONDS,
        reaper_interval_seconds=current_settings.LEASE_REAPER_INTERVAL_SECONDS,
        worst_case_recovery_seconds=(
            current_settings.CITY_LEASE_TTL_SECONDS
            + current_settings.LEASE_REAPER_INTERVAL_SECONDS
        ),
        auth_enabled=current_settings.auth_enabled,
    )


@router.post(
    "/recover-stale-cancellations",
    response_model=StaleCancellationRecoveryResponse,
)
def recover_stale_cancellations_endpoint(
    older_than_minutes: int = Query(default=30, ge=1, le=43200),
    dry_run: bool = Query(default=False),
    session: Session = Depends(get_db),
) -> StaleCancellationRecoveryResponse:
    return recover_stale_cancellations(
        session,
        older_than_minutes=older_than_minutes,
        dry_run=dry_run,
    )

```

### File: `backend/app/api/optimizations.py`
```python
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
```

### File: `backend/app/api/robustness.py`
```python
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
```

### File: `backend/app/api/router.py`
```python
# app/api/router.py
"""Top-level API router. The only place routers are aggregated."""

from fastapi import APIRouter

from app.api import (atlases, benchmarks, comparisons, global_batches, materials, model, ops, optimizations,
                     robustness, simulations, surrogates, weather)

api_router = APIRouter()

for router in (
    atlases.router,
    simulations.router,
    benchmarks.router,
    weather.router,
    materials.router,
    global_batches.router,
    model.router,
    ops.router,
    optimizations.router,
    surrogates.router,
    comparisons.router,
    robustness.router,
):
    api_router.include_router(router)
```

### File: `backend/app/api/simulations.py`
```python
import asyncio
import json

import anyio
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query,
    Request,
    status,
)
from fastapi.responses import Response, StreamingResponse
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session
from app.services.scenario_summary import build_simulation_summary
from app.services.leases import db_now

from app.core.cities import get_city
from app.db.session import SessionLocal, get_db
from app.models.simulation_job import SimulationJob
from app.schemas.job import (
    BatchSimulationCreate,
    BatchSimulationSubmitted,
    SimulationJobDetail,
    SimulationJobListResponse,
    SimulationJobResponse,
)
from app.schemas.simulation import (
    SimulationRequest,
    SimulationResponse,
    SimulationSummary,
    WeatherSimulationRequest,
    WeatherSimulationResponse,
)
from app.services.job_service import (
    get_job_or_none,
    job_to_detail,
    job_to_response,
)
from app.services.material_resolution import (
    linked_material_version_ids,
    resolve_request_materials,
)
from app.services.model_parameters import build_model_metadata
from app.services.result_export import (
    export_result_csv,
    export_result_json,
    export_weather_result_csv,
)
from app.services.result_storage import load_simulation_result
from app.services.two_node import MODEL_VERSION, simulate_material
from app.services.weather import get_historical_weather
from app.services.weather_quality import WeatherDataError
from app.services.weather_simulation import (
    execute_weather_simulation_with_weather,
)
from app.worker.celery_app import celery_app
from app.worker.tasks import run_weather_simulation_task

router = APIRouter(
    prefix="/api/v1/simulations",
    tags=["simulations"],
)
from app.services.environment_model import weather_request_options

@router.post("/run", response_model=SimulationResponse)
def run_simulation(
    request: SimulationRequest,
    session: Session = Depends(get_db),
) -> SimulationResponse:
    # Stage 4: resolve material library references before the physics runs.
    # MaterialResolutionError -> 422 via app.api.errors.
    request = resolve_request_materials(session, request)

    try:
        control_result = simulate_material(
            duration_minutes=request.duration_minutes,
            output_interval_minutes=(
                request.output_interval_minutes
            ),
            environment=request.environment,
            person=request.person,
            material=request.control_material,
        )

        rc_result = simulate_material(
            duration_minutes=request.duration_minutes,
            output_interval_minutes=(
                request.output_interval_minutes
            ),
            environment=request.environment,
            person=request.person,
            material=request.rc_material,
        )
    except RuntimeError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        ) from error

    return SimulationResponse(
        model_name="RC transient two-node prototype",
        model_version=MODEL_VERSION,
        city=request.city,
        duration_minutes=request.duration_minutes,
        control=control_result,
        radiative_cooling=rc_result,
        summary=build_simulation_summary(control_result, rc_result),
        warning=(
            "These results are from a simplified transient prototype "
            "and have not yet been validated using thermal manikins, human "
            "trials, or JOS-3 benchmarks. They are not suitable for medical, "
            "occupational safety, or product certification purposes."
        ),
        model_metadata=build_model_metadata(),
    )

@router.post("/run-weather", response_model=WeatherSimulationResponse)
async def run_weather_simulation(
    request: WeatherSimulationRequest,
    session: Session = Depends(get_db),
) -> WeatherSimulationResponse:
    request = await anyio.to_thread.run_sync(
        resolve_request_materials, session, request
    )
    try:
        city = get_city(request.city_id)
        weather = await get_historical_weather(
            city=city,
            start_time_local=request.start_time_local,
            duration_minutes=request.duration_minutes,
            **weather_request_options(request.environment_assumptions),
        )

        # Stage 2: the service owns environment assumptions, model version,
        # model metadata and the environment note, so the synchronous
        # endpoint and the Celery job path produce identical responses.
        return execute_weather_simulation_with_weather(
            request=request,
            weather=weather,
            city_name=city.name,
        )

    except WeatherDataError as error:
        raise HTTPException(
            status_code=422,
            detail=error.to_detail(),
        ) from error
    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error
    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error),
        ) from error

@router.post("/jobs", response_model=SimulationJobResponse, status_code=status.HTTP_202_ACCEPTED)
def create_simulation_job(
    request: WeatherSimulationRequest,
    session: Session = Depends(get_db),
) -> SimulationJobResponse:
    request = resolve_request_materials(session, request)
    control_version_id, rc_version_id = linked_material_version_ids(request)

    job = SimulationJob(
        city_id=request.city_id,
        status="queued",
        stage="queued",
        progress=0,
        request_json=request.model_dump(mode="json"),  # resolved request
        control_material_version_id=control_version_id,
        rc_material_version_id=rc_version_id,
    )

    session.add(job)
    session.commit()
    session.refresh(job)

    try:
        celery_result = (
            run_weather_simulation_task.delay(
                job.id
            )
        )

        job.celery_task_id = celery_result.id
        session.commit()
        session.refresh(job)

    except Exception as error:
        job.status = "failed"
        job.stage = "queue_submission_failed"
        job.error_message = str(error)
        session.commit()

        raise HTTPException(
            status_code=503,
            detail=(
                "Unable to submit task to Celery:"
                f"{error}"
            ),
        ) from error

    return job_to_response(job)


@router.post(
    "/jobs/batch",
    response_model=BatchSimulationSubmitted,
    status_code=status.HTTP_202_ACCEPTED,
)
def create_simulation_job_batch(
    batch: BatchSimulationCreate,
    session: Session = Depends(get_db),
) -> BatchSimulationSubmitted:
    """Create and enqueue 2..6 transient weather-driven simulation jobs for direct comparison (Stage 24)."""
    resolved_requests: list[WeatherSimulationRequest] = []
    for item in batch.requests:
        try:
            get_city(item.city_id)
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from error
        resolved_requests.append(resolve_request_materials(session, item))

    jobs: list[SimulationJob] = []
    for resolved in resolved_requests:
        control_version_id, rc_version_id = linked_material_version_ids(resolved)
        job = SimulationJob(
            city_id=resolved.city_id,
            status="queued",
            stage="queued",
            progress=0,
            request_json=resolved.model_dump(mode="json"),
            control_material_version_id=control_version_id,
            rc_material_version_id=rc_version_id,
        )
        session.add(job)
        jobs.append(job)

    session.commit()
    for job in jobs:
        session.refresh(job)

    try:
        for job in jobs:
            celery_result = run_weather_simulation_task.delay(job.id)
            job.celery_task_id = celery_result.id
        session.commit()
    except Exception as error:
        for job in jobs:
            if not job.celery_task_id:
                job.status = "failed"
                job.stage = "queue_submission_failed"
                job.error_message = str(error)
        session.commit()
        raise HTTPException(
            status_code=503,
            detail=f"Unable to submit batch tasks to Celery: {error}",
        ) from error

    now = db_now(session)
    responses = [job_to_response(job, now=now) for job in jobs]
    return BatchSimulationSubmitted(
        jobs=responses,
        compare_ids=[job.id for job in jobs],
    )


@router.get("/jobs", response_model=SimulationJobListResponse)
def list_simulation_jobs(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    material_version_id: str | None = Query(
        default=None,
        description="Only jobs whose control or RC garment used this version",
    ),
    session: Session = Depends(get_db),
) -> SimulationJobListResponse:
    filters = []

    if material_version_id:
        filters.append(
            or_(
                SimulationJob.control_material_version_id == material_version_id,
                SimulationJob.rc_material_version_id == material_version_id,
            )
        )

    total = session.scalar(
        select(func.count()).select_from(SimulationJob).where(*filters)
    ) or 0

    jobs = session.scalars(
        select(SimulationJob)
        .where(*filters)
        .order_by(SimulationJob.created_at.desc())
        .offset(offset)
        .limit(limit)
    ).all()
    now = db_now(session)

    return SimulationJobListResponse(
        items=[job_to_response(job, now=now) for job in jobs],
        total=total,
        limit=limit,
        offset=offset,
    )
    
@router.get(
    "/jobs/{job_id}",
    response_model=SimulationJobDetail,
)
def get_simulation_job(
    job_id: str,
    session: Session = Depends(get_db),
) -> SimulationJobDetail:
    job = get_job_or_none(
        session,
        job_id,
    )

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Unable to find simulation job",
        )

    return job_to_detail(job, now=db_now(session))

@router.get(
    "/jobs/{job_id}/result",
    response_model=WeatherSimulationResponse,
)
def get_simulation_result(
    job_id: str,
    session: Session = Depends(get_db),
) -> WeatherSimulationResponse:
    job = get_job_or_none(
        session,
        job_id,
    )

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Unable to find simulation job",
        )

    if job.status != "completed":
        raise HTTPException(
            status_code=409,
            detail=(
                "Simulation not yet completed, "
                f"current status: {job.status}"
            ),
        )

    if not job.result_path:
        raise HTTPException(
            status_code=500,
            detail="Simulation completed but missing result path",
        )

    try:
        return load_simulation_result(
            job.result_path
        )
    except FileNotFoundError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        ) from error
        
@router.post(
    "/jobs/{job_id}/cancel",
    response_model=SimulationJobResponse,
)
def cancel_simulation_job(
    job_id: str,
    session: Session = Depends(get_db),
) -> SimulationJobResponse:
    job = get_job_or_none(
        session,
        job_id,
    )

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Unable to find simulation job",
        )

    if job.status in {
        "completed",
        "failed",
        "cancelled",
    }:
        raise HTTPException(
            status_code=409,
            detail=(
                "Simulation job in terminal state cannot be cancelled"
            ),
        )

    if job.celery_task_id:
        celery_app.control.revoke(
            job.celery_task_id,
            terminate=False,
        )

    if job.status == "queued":
        job.status = "cancelled"
        job.stage = "cancelled"
    else:
        job.status = "cancelling"
        job.stage = (
            "waiting_for_cooperative_cancel"
        )

    session.commit()
    session.refresh(job)

    return job_to_response(job)

TERMINAL_JOB_STATUSES = {
    "completed",
    "failed",
    "cancelled",
}


def load_job_snapshot(
    job_id: str,
) -> SimulationJobResponse | None:
    with SessionLocal() as session:
        job = session.get(
            SimulationJob,
            job_id,
        )

        if job is None:
            return None

        return job_to_response(job)


@router.get(
    "/jobs/{job_id}/events",
)
async def simulation_job_events(
    job_id: str,
    request: Request,
) -> StreamingResponse:
    initial = await anyio.to_thread.run_sync(
        load_job_snapshot,
        job_id,
    )

    if initial is None:
        raise HTTPException(
            status_code=404,
            detail="Unable to find simulation job",
        )

    async def event_generator():
        previous_payload: str | None = None

        while True:
            if await request.is_disconnected():
                break

            snapshot = (
                await anyio.to_thread.run_sync(
                    load_job_snapshot,
                    job_id,
                )
            )

            if snapshot is None:
                yield (
                    "event: error\n"
                    'data: {"detail":"job not found"}\n\n'
                )
                break

            payload = json.dumps(
                snapshot.model_dump(
                    mode="json"
                ),
                ensure_ascii=False,
            )

            if payload != previous_payload:
                yield (
                    "event: progress\n"
                    f"data: {payload}\n\n"
                )

                previous_payload = payload

            if snapshot.status in (
                TERMINAL_JOB_STATUSES
            ):
                yield (
                    "event: terminal\n"
                    f"data: {payload}\n\n"
                )
                break

            await asyncio.sleep(1)

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",
        },
    )
    

@router.get(
    "/jobs/{job_id}/export",
)
def export_simulation_result(
    job_id: str,
    format: str = Query(
        default="csv",
        pattern="^(csv|weather_csv|json)$",
    ),
    session: Session = Depends(get_db),
) -> Response:
    job = get_job_or_none(
        session,
        job_id,
    )

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Unable to find simulation job",
        )

    if job.status != "completed":
        raise HTTPException(
            status_code=409,
            detail="Simulation not yet completed",
        )

    if not job.result_path:
        raise HTTPException(
            status_code=500,
            detail="Simulation completed but missing result path",
        )

    try:
        result = load_simulation_result(
            job.result_path
        )
    except FileNotFoundError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        ) from error

    if format == "json":
        content = export_result_json(result)
        media_type = "application/json"
        filename = f"simulation-{job_id}.json"
    elif format == "weather_csv":
        content = export_weather_result_csv(result)
        media_type = "text/csv"
        filename = f"simulation-{job_id}-weather.csv"
    else:
        content = export_result_csv(result)
        media_type = "text/csv"
        filename = f"simulation-{job_id}.csv"

    return Response(
        content=content.encode("utf-8-sig"),
        media_type=media_type,
        headers={
            "Content-Disposition": (
                f'attachment; filename="{filename}"'
            )
        },
    )

```

### File: `backend/app/api/surrogates.py`
```python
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
```

### File: `backend/app/api/weather.py`
```python
from datetime import datetime, timedelta
import json
from zoneinfo import ZoneInfo

from celery.result import AsyncResult
from fastapi import APIRouter, HTTPException, Query, status
from fastapi.responses import Response

from app.core.cities import get_city, list_cities as registry_list_cities
from app.core.sites import (
    SiteConflictError,
    archive_custom_site,
    create_custom_site,
    load_custom_sites,
)
from app.core.config import settings
from app.schemas.environment import DEFAULT_WEATHER_SOURCE, WeatherSourceId, preset_assumptions
from app.schemas.site import CustomSiteCreate, CustomSiteList, CustomSiteResponse, CustomSite
from app.schemas.weather import (
    CityResponse,
    WeatherTimeSeries,
)
from app.schemas.weather_comparison import WeatherComparisonCreate, WeatherComparisonResponse
from app.schemas.weather_pipeline import (
    MAX_WEATHER_HISTORY_MINUTES,
    WeatherCatalogEntry,
    WeatherCatalogResponse,
    WeatherPrefetchCreate,
    WeatherPrefetchItem,
    WeatherPrefetchStatus,
    WeatherPrefetchSubmitted,
    WeatherRefreshConfigResponse,
    WeatherRefreshConfigUpdate,
    WeatherRefreshCreate,
    WeatherRefreshResponse,
    WeatherSourceInfo,
)
from app.services import weather as weather_service
from app.services.environment_model import required_weather_variables
from app.services.weather import (
    city_to_response,
    get_historical_weather,
    get_historical_weather_range,
    normalize_local_datetime,
    to_utc,
)
from app.services.weather_catalog import list_catalog
from app.services.weather_comparison import compare_weather_sources
from app.services.weather_prefetch import (
    build_refresh_config,
    export_weather_history_csv,
    export_weather_history_parquet,
    prefetch_plan,
    run_on_demand_refresh,
    save_refresh_schedule_override,
)
from app.services.weather_quality import WeatherDataError
from app.services.weather_sources import list_descriptors

router = APIRouter(
    prefix="/api/v1/weather",
    tags=["weather"],
)


@router.get(
    "/cities",
    response_model=list[CityResponse],
)
def list_cities(include_archived: bool = Query(default=False)) -> list[CityResponse]:
    """Built-in cities plus active custom sites (Stage 22)."""
    return [
        city_to_response(city)
        for city in registry_list_cities(include_archived=include_archived)
    ]


@router.get(
    "/history",
    response_model=WeatherTimeSeries,
)
async def weather_history(
    city_id: str = Query(...),
    start_time_local: datetime = Query(...),
    duration_minutes: int = Query(
        default=120,
        ge=1,
        le=MAX_WEATHER_HISTORY_MINUTES,
    ),
    source: WeatherSourceId = Query(default=DEFAULT_WEATHER_SOURCE),
    include_physical_extras: bool = Query(
        default=False,
        description="Include cloud_cover and soil_temperature_0_to_7cm when True",
    ),
) -> WeatherTimeSeries:
    try:
        city = get_city(city_id)
        kwargs: dict = {} if source == DEFAULT_WEATHER_SOURCE else {"source": source}
        if include_physical_extras:
            kwargs["extra_variables"] = required_weather_variables(preset_assumptions("open_ground_physical"))

        if duration_minutes <= 1440:
            return await get_historical_weather(
                city=city,
                start_time_local=start_time_local,
                duration_minutes=duration_minutes,
                **kwargs,
            )

        start_norm = normalize_local_datetime(start_time_local, city.timezone)
        end_norm = (to_utc(start_norm) + timedelta(minutes=duration_minutes)).astimezone(
            ZoneInfo(city.timezone)
        )
        return await get_historical_weather_range(
            city=city,
            start_time_local=start_norm,
            end_time_local=end_norm,
            padding_hours=0,
            require_window_coverage=False,
            **kwargs,
        )
    except WeatherDataError as error:
        raise HTTPException(
            status_code=422,
            detail=error.to_detail(),
        ) from error
    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error),
        ) from error
    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error),
        ) from error


@router.get("/history/export")
async def export_weather_history(
    city_id: str = Query(...),
    start_time_local: datetime = Query(...),
    duration_minutes: int = Query(default=1440, ge=1, le=MAX_WEATHER_HISTORY_MINUTES),
    source: WeatherSourceId = Query(default=DEFAULT_WEATHER_SOURCE),
    format: str = Query(default="csv", pattern="^(csv|json|parquet)$"),
) -> Response:
    """Export cleaned hourly meteorological time series (up to 1 full year) as CSV, JSON, or Parquet (Stage 26, 27 & 36)."""
    try:
        city = get_city(city_id)
        kwargs: dict = {
            "extra_variables": required_weather_variables(preset_assumptions("open_ground_physical")),
        }
        if source != DEFAULT_WEATHER_SOURCE:
            kwargs["source"] = source
        if duration_minutes <= 1440:
            series = await get_historical_weather(
                city=city,
                start_time_local=start_time_local,
                duration_minutes=duration_minutes,
                **kwargs,
            )
        else:
            start_norm = normalize_local_datetime(start_time_local, city.timezone)
            end_norm = (to_utc(start_norm) + timedelta(minutes=duration_minutes)).astimezone(
                ZoneInfo(city.timezone)
            )
            series = await get_historical_weather_range(
                city=city,
                start_time_local=start_norm,
                end_time_local=end_norm,
                padding_hours=0,
                require_window_coverage=False,
                **kwargs,
            )
    except WeatherDataError as error:
        raise HTTPException(status_code=422, detail=error.to_detail()) from error
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error

    stamp = start_time_local.strftime("%Y%m%d-%H%M")
    if format == "json":
        content = json.dumps(series.model_dump(mode="json"), ensure_ascii=False, indent=2)
        media_type = "application/json"
        filename = f"weather-{city.id}-{source}-{stamp}.json"
        encoded = content.encode("utf-8")
    elif format == "parquet":
        encoded = export_weather_history_parquet(series)
        media_type = "application/vnd.apache.parquet"
        filename = f"weather-{city.id}-{source}-{stamp}.parquet"
    else:
        content = export_weather_history_csv(series)
        media_type = "text/csv"
        filename = f"weather-{city.id}-{source}-{stamp}.csv"
        encoded = content.encode("utf-8-sig")

    return Response(
        content=encoded,
        media_type=media_type,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


# --- Stage 22: sources --------------------------------------------------------

@router.get("/sources", response_model=list[WeatherSourceInfo])
def list_weather_sources() -> list[WeatherSourceInfo]:
    return [
        WeatherSourceInfo(**d.to_dict(), default=d.id == DEFAULT_WEATHER_SOURCE)
        for d in list_descriptors()
    ]


# --- Stage 22: custom sites ---------------------------------------------------

@router.get("/sites", response_model=CustomSiteList)
def list_sites(include_archived: bool = Query(default=False)) -> CustomSiteList:
    sites = sorted(load_custom_sites().values(), key=lambda s: s.id)
    return CustomSiteList(sites=[s for s in sites if include_archived or s.archived_at is None])


@router.post("/sites", response_model=CustomSiteResponse, status_code=status.HTTP_201_CREATED)
def create_site(request: CustomSiteCreate) -> CustomSiteResponse:
    try:
        site, warnings = create_custom_site(request)
    except SiteConflictError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    except TimeoutError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error
    return CustomSiteResponse(**site.model_dump(), warnings=warnings)


@router.delete("/sites/{site_id}", response_model=CustomSite)
def archive_site(site_id: str) -> CustomSite:
    """Archive (hide) a custom site. Stored jobs that reference it keep resolving."""
    try:
        return archive_custom_site(site_id)
    except KeyError as error:
        raise HTTPException(status_code=404, detail=f"custom site '{site_id}' not found") from error
    except SiteConflictError as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
    except TimeoutError as error:
        raise HTTPException(status_code=503, detail=str(error)) from error


# --- Stage 22: catalog and prefetch -------------------------------------------

@router.get("/catalog", response_model=WeatherCatalogResponse)
def weather_catalog(
    city_id: str | None = Query(default=None),
    source: WeatherSourceId | None = Query(default=None),
) -> WeatherCatalogResponse:
    entries, unindexed = list_catalog(
        weather_service.CACHE_DIRECTORY,
        city_id=None if city_id is None else city_id.strip().lower(),
        source=source,
    )
    models = [WeatherCatalogEntry.model_validate(e) for e in entries]
    return WeatherCatalogResponse(
        entries=models,
        total_bytes=sum(e.byte_size for e in models),
        unindexed_payloads=unindexed,
    )


@router.post("/prefetch", response_model=WeatherPrefetchSubmitted, status_code=status.HTTP_202_ACCEPTED)
def submit_prefetch(request: WeatherPrefetchCreate) -> WeatherPrefetchSubmitted:
    try:
        plan = prefetch_plan(request)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    if len(plan) > settings.WEATHER_PREFETCH_MAX_ITEMS:
        raise HTTPException(
            status_code=422,
            detail=f"prefetch has {len(plan)} site-months; the limit is "
                   f"{settings.WEATHER_PREFETCH_MAX_ITEMS}",
        )
    from app.worker.weather_tasks import prefetch_weather

    result = prefetch_weather.apply_async(args=[request.model_dump(mode="json")], queue="default")
    return WeatherPrefetchSubmitted(task_id=result.id, total_items=len(plan))


@router.get("/prefetch/{task_id}", response_model=WeatherPrefetchStatus)
def prefetch_status(task_id: str) -> WeatherPrefetchStatus:
    from app.worker.celery_app import celery_app

    result = AsyncResult(task_id, app=celery_app)
    state = result.state
    info = result.info if isinstance(result.info, dict) else {}
    error = str(result.info) if state == "FAILURE" else None
    return WeatherPrefetchStatus(
        task_id=task_id,
        state=state,
        done=int(info.get("done", 0)),
        total=int(info.get("total", 0)),
        items=[WeatherPrefetchItem.model_validate(i) for i in info.get("items", [])],
        summary=info.get("summary", {}),
        error=error,
    )


# --- Stage 22: cross-source comparison ----------------------------------------

@router.post("/compare", response_model=WeatherComparisonResponse)
async def compare_sources(request: WeatherComparisonCreate) -> WeatherComparisonResponse:
    try:
        city = get_city(request.city_id)
        return await compare_weather_sources(request, city)
    except WeatherDataError as error:
        raise HTTPException(status_code=422, detail=error.to_detail()) from error
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
    except RuntimeError as error:
        raise HTTPException(status_code=502, detail=str(error)) from error


# --- Stage 24 & 26: scheduled & on-demand weather refresh ---------------------

@router.get("/refresh-config", response_model=WeatherRefreshConfigResponse)
def get_weather_refresh_config() -> WeatherRefreshConfigResponse:
    return build_refresh_config()


@router.put("/refresh-config", response_model=WeatherRefreshConfigResponse)
def update_weather_refresh_config(request: WeatherRefreshConfigUpdate) -> WeatherRefreshConfigResponse:
    """Persist runtime scheduled weather refresh settings from the Web UI (Stage 26, ADR 0026)."""
    try:
        save_refresh_schedule_override(request)
        return build_refresh_config()
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error


@router.post("/refresh", response_model=WeatherRefreshResponse)
async def refresh_weather_now(request: WeatherRefreshCreate) -> WeatherRefreshResponse:
    try:
        return await run_on_demand_refresh(request)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error

```

