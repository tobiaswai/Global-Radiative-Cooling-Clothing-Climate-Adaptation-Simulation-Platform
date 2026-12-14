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
