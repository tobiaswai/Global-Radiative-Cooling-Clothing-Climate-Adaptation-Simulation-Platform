from datetime import datetime
from typing import Any

from sqlalchemy.orm import Session

from app.models.simulation_job import (
    SimulationJob,
)
from app.schemas.environment import DEFAULT_WEATHER_SOURCE
from app.schemas.job import (
    SimulationJobDetail,
    SimulationJobResponse,
)
from app.schemas.simulation import (
    WeatherSimulationRequest,
)
from app.services.leases import derive_lease_state
from app.services.stored_requests import load_stored_request


def _extract_request_metadata(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        return {
            "start_time_local": None,
            "duration_minutes": None,
            "control_material_name": None,
            "rc_material_name": None,
            "weather_source": DEFAULT_WEATHER_SOURCE,
        }
    try:
        parsed = load_stored_request(WeatherSimulationRequest, payload)
        return {
            "start_time_local": parsed.start_time_local,
            "duration_minutes": parsed.duration_minutes,
            "control_material_name": parsed.control_material.name,
            "rc_material_name": parsed.rc_material.name,
            "weather_source": parsed.environment_assumptions.weather_source,
        }
    except Exception:
        assumptions = payload.get("environment_assumptions")
        source = (
            assumptions.get("weather_source")
            if isinstance(assumptions, dict) and assumptions.get("weather_source")
            else DEFAULT_WEATHER_SOURCE
        )
        control = payload.get("control_material")
        rc = payload.get("rc_material")
        return {
            "start_time_local": None,
            "duration_minutes": payload.get("duration_minutes")
            if isinstance(payload.get("duration_minutes"), int)
            else None,
            "control_material_name": control.get("name") if isinstance(control, dict) else None,
            "rc_material_name": rc.get("name") if isinstance(rc, dict) else None,
            "weather_source": str(source),
        }


def job_to_response(job: SimulationJob, *, now: datetime | None = None) -> SimulationJobResponse:
    metadata = _extract_request_metadata(getattr(job, "request_json", None))
    return SimulationJobResponse(
        id=job.id,
        celery_task_id=job.celery_task_id,
        status=job.status,
        stage=job.stage,
        progress=job.progress,
        city_id=job.city_id,
        summary=job.summary_json,
        error_message=job.error_message,
        created_at=job.created_at,
        updated_at=job.updated_at,
        started_at=job.started_at,
        completed_at=job.completed_at,
        control_material_version_id=getattr(job, "control_material_version_id", None),
        rc_material_version_id=getattr(job, "rc_material_version_id", None),
        attempt=getattr(job, "attempt", 0) or 0,
        lease_owner=getattr(job, "lease_owner", None),
        lease_expires_at=getattr(job, "lease_expires_at", None),
        last_heartbeat_at=getattr(job, "last_heartbeat_at", None),
        lease_state=derive_lease_state(
            getattr(job, "lease_owner", None), getattr(job, "lease_expires_at", None), now
        ),
        **metadata,
    )


def job_to_detail(job: SimulationJob, *, now: datetime | None = None) -> SimulationJobDetail:
    return SimulationJobDetail(
        **job_to_response(job, now=now).model_dump(),
        request=load_stored_request(WeatherSimulationRequest, job.request_json),
    )


def get_job_or_none(
    session: Session,
    job_id: str,
) -> SimulationJob | None:
    return session.get(
        SimulationJob,
        job_id,
    )
