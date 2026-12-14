from datetime import datetime

from celery.result import AsyncResult
from fastapi import APIRouter, HTTPException, Query, status

from app.core.cities import get_city, list_cities as registry_list_cities
from app.core.sites import (
    SiteConflictError,
    archive_custom_site,
    create_custom_site,
    load_custom_sites,
)
from app.core.config import settings
from app.schemas.environment import DEFAULT_WEATHER_SOURCE, WeatherSourceId
from app.schemas.site import CustomSiteCreate, CustomSiteList, CustomSiteResponse, CustomSite
from app.schemas.weather import (
    CityResponse,
    WeatherTimeSeries,
)
from app.schemas.weather_comparison import WeatherComparisonCreate, WeatherComparisonResponse
from app.schemas.weather_pipeline import (
    WeatherCatalogEntry,
    WeatherCatalogResponse,
    WeatherPrefetchCreate,
    WeatherPrefetchItem,
    WeatherPrefetchStatus,
    WeatherPrefetchSubmitted,
    WeatherRefreshConfigResponse,
    WeatherRefreshCreate,
    WeatherRefreshResponse,
    WeatherSourceInfo,
)
from app.services import weather as weather_service
from app.services.weather import (
    city_to_response,
    get_historical_weather,
)
from app.services.weather_catalog import list_catalog
from app.services.weather_comparison import compare_weather_sources
from app.services.weather_prefetch import (
    build_refresh_config,
    prefetch_plan,
    run_on_demand_refresh,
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
        le=1440,
    ),
    source: WeatherSourceId = Query(default=DEFAULT_WEATHER_SOURCE),
) -> WeatherTimeSeries:
    try:
        city = get_city(city_id)
        source_kwargs = {} if source == DEFAULT_WEATHER_SOURCE else {"source": source}

        return await get_historical_weather(
            city=city,
            start_time_local=start_time_local,
            duration_minutes=duration_minutes,
            **source_kwargs,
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


# --- Stage 24: scheduled & on-demand weather refresh --------------------------

@router.get("/refresh-config", response_model=WeatherRefreshConfigResponse)
def get_weather_refresh_config() -> WeatherRefreshConfigResponse:
    return build_refresh_config()


@router.post("/refresh", response_model=WeatherRefreshResponse)
async def refresh_weather_now(request: WeatherRefreshCreate) -> WeatherRefreshResponse:
    try:
        return await run_on_demand_refresh(request)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error
