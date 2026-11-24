from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import Response
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.db.session import get_db
from app.models.global_batch import GlobalBatchJob
from app.schemas.global_batch import BatchComparisonResponse
from app.services.batch_comparison import ComparisonError, compare_batches, comparison_csv

router = APIRouter(prefix="/api/v1/comparisons", tags=["comparisons"])


def _load(session: Session, ids: str) -> list[GlobalBatchJob]:
    wanted = [item.strip() for item in ids.split(",") if item.strip()]
    batches = session.scalars(
        select(GlobalBatchJob).options(selectinload(GlobalBatchJob.city_results))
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
def compare_global_batches(ids: str = Query(..., description="comma-separated batch ids"),
                           baseline: str | None = None, session: Session = Depends(get_db)):
    return _compare(session, ids, baseline)


@router.get("/global-batches/export")
def export_global_batch_comparison(ids: str = Query(...), baseline: str | None = None,
                                   session: Session = Depends(get_db)) -> Response:
    content = comparison_csv(_compare(session, ids, baseline))
    return Response(content=content.encode("utf-8-sig"), media_type="text/csv",
                    headers={"Content-Disposition": 'attachment; filename="global-batch-comparison.csv"'})