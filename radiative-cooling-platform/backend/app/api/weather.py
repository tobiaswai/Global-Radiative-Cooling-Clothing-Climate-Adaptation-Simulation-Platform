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
