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