"""Stage 24 (ADR 0024): batch simulation matrix, screening export, near-real-time forecast, and refresh API."""

from datetime import datetime, timedelta, timezone
from types import SimpleNamespace

import pytest

from app.core.cities import get_city
from app.models.surrogate import SurrogateScreening
from app.services import weather_prefetch as prefetch_module
from app.services.weather_sources import get_provider
from app.services.weather_sources.open_meteo_forecast import (
    FORECAST_SOIL_SUBSTITUTION,
    OpenMeteoForecastProvider,
)
from app.worker import tasks as simulation_tasks


@pytest.mark.unit
def test_open_meteo_forecast_provider_window_params_and_soil_mapping():
    provider = get_provider("open_meteo_forecast")
    assert isinstance(provider, OpenMeteoForecastProvider)
    assert provider.descriptor.latency_days == 0

    dubai = get_city("dubai")
    now = datetime.now(timezone.utc)
    recent_start = now - timedelta(days=3)
    recent_end = now - timedelta(days=2)
    provider.validate_window(recent_start, recent_end)

    with pytest.raises(ValueError, match="90-day"):
        provider.validate_window(now - timedelta(days=120), now - timedelta(days=119))

    params = provider.build_params(
        dubai,
        recent_start,
        recent_end,
        ("cloud_cover", "soil_temperature_0_to_7cm"),
    )
    assert params["provider"] == "open_meteo_forecast"
    assert "soil_temperature_0cm" in str(params["hourly"])
    assert "soil_temperature_0_to_7cm" not in str(params["hourly"])

    raw_payload = {
        "latitude": 25.2,
        "longitude": 55.3,
        "elevation": 16.0,
        "timezone": "Asia/Dubai",
        "utc_offset_seconds": 14400,
        "hourly": {
            "time": ["2026-12-10T12:00", "2026-12-10T13:00"],
            "temperature_2m": [31.5, 32.0],
            "relative_humidity_2m": [42.0, 40.0],
            "wind_speed_10m": [2.4, 2.6],
            "shortwave_radiation": [780.0, 810.0],
            "direct_radiation": [620.0, 650.0],
            "diffuse_radiation": [160.0, 160.0],
            "direct_normal_irradiance": [840.0, 860.0],
            "cloud_cover": [12.0, 15.0],
            "soil_temperature_0cm": [38.5, 39.2],
        },
    }
    points = provider.parse(raw_payload, dubai)
    assert len(points) == 2
    assert points[0].soil_temperature_c == pytest.approx(38.5)
    assert points[1].cloud_cover_percent == pytest.approx(15.0)

    from app.schemas.weather import WeatherQualityReport

    meta = provider.source_metadata(
        raw_payload,
        dubai,
        from_cache=False,
        payload_sha256="sha-forecast",
        quality=WeatherQualityReport(expected_step_seconds=3600, point_count=2),
        extra_variables=("soil_temperature_0_to_7cm",),
    )
    assert meta.source_id == "open_meteo_forecast"
    assert meta.substitutions == [FORECAST_SOIL_SUBSTITUTION]


@pytest.mark.integration
def test_batch_simulation_submission_creates_jobs_and_validates_bounds(client, monkeypatch):
    dispatched: list[str] = []
    monkeypatch.setattr(
        simulation_tasks.run_weather_simulation_task,
        "delay",
        lambda job_id: dispatched.append(job_id) or SimpleNamespace(id=f"celery-{job_id}"),
    )

    def _req(city_id: str) -> dict:
        return {
            "city_id": city_id,
            "start_time_local": "2023-07-15T12:00:00",
            "duration_minutes": 120,
            "output_interval_minutes": 5,
            "person": {"met": 2.6, "body_mass_kg": 70.0, "body_surface_area_m2": 1.8},
            "control_material": {
                "name": "Cotton",
                "clothing_insulation_clo": 0.5,
                "solar_reflectance": 0.4,
                "solar_transmittance": 0.0,
                "infrared_emissivity": 0.9,
            },
            "rc_material": {
                "name": "RC Metafabric",
                "clothing_insulation_clo": 0.4,
                "solar_reflectance": 0.92,
                "solar_transmittance": 0.0,
                "infrared_emissivity": 0.95,
            },
        }

    assert client.post("/api/v1/simulations/jobs/batch", json={"requests": [_req("dubai")]}).status_code == 422

    resp = client.post(
        "/api/v1/simulations/jobs/batch",
        json={"requests": [_req("dubai"), _req("guangzhou"), _req("singapore")]},
    )
    assert resp.status_code == 202, resp.text
    payload = resp.json()
    assert len(payload["jobs"]) == 3
    assert payload["compare_ids"] == [j["id"] for j in payload["jobs"]]
    assert dispatched == payload["compare_ids"]


@pytest.mark.integration
def test_screening_csv_and_json_export_endpoint(client, db_session):
    request_json = {
        "name": "Stage 24 Export Test",
        "model_id": "model-1",
        "city_ids": ["dubai"],
        "year": 2023,
        "months": [7],
        "sample_days_per_month": 2,
        "variables": None,
        "material_count": 64,
        "seed": 0,
        "objective": {"metric": "mean_skin_cooling_c", "sense": "maximize"},
        "constraints": [],
        "ranking": "pessimistic",
        "top_k": 2,
        "audit_count": 0,
        "physics_verify": True,
    }
    candidate = {
        "material_index": 7,
        "role": "top",
        "parameters": {"solar_reflectance": 0.935, "infrared_emissivity": 0.955},
        "surrogate_rank": 1,
        "surrogate": {
            "mean_skin_cooling_c": {"value": 1.12, "lower": 0.98, "upper": 1.25},
        },
        "surrogate_feasible": True,
        "surrogate_objective": 0.98,
        "physics": {"mean_skin_cooling_c": 1.15},
        "physics_feasible": True,
        "physics_rank": 1,
        "inside_interval": {"mean_skin_cooling_c": True},
    }
    result_json = {
        "model_id": "model-1",
        "model_version": "0.11.0",
        "parameter_fingerprint": "fp-stage24",
        "target_mode": "anchored_residual",
        "ranking": "pessimistic",
        "objective": {"metric": "mean_skin_cooling_c", "sense": "maximize"},
        "constraints": [],
        "sample_count": 2,
        "in_domain_sample_count": 2,
        "skipped_samples": [],
        "material_count": 64,
        "valid_material_count": 64,
        "rejected_material_count": 0,
        "surrogate_feasible_count": 64,
        "prediction_seconds": 0.05,
        "physics_seconds": 0.4,
        "context_simulations": 4,
        "verification_simulations": 2,
        "full_physics_equivalent_simulations": 128,
        "candidates": [candidate],
        "top_k_spearman": 1.0,
        "top1_confirmed": True,
        "recommended": candidate,
        "top_errors": [],
        "audit_errors": [],
        "weather_payload_sha256": {"dubai": "sha-dubai"},
        "warnings": [],
        "elapsed_seconds": 0.5,
    }
    row = SurrogateScreening(
        id="scr-stage24-export",
        name="Stage 24 Export Test",
        model_id=None,
        status="completed",
        stage="completed",
        progress=100,
        request_json=request_json,
        result_json=result_json,
    )
    db_session.add(row)
    db_session.commit()

    csv_resp = client.get("/api/v1/surrogate/screenings/scr-stage24-export/export?format=csv")
    assert csv_resp.status_code == 200
    assert "text/csv" in csv_resp.headers["content-type"]
    assert "mean_skin_cooling_c_physics" in csv_resp.text
    assert "0.935" in csv_resp.text

    json_resp = client.get("/api/v1/surrogate/screenings/scr-stage24-export/export?format=json")
    assert json_resp.status_code == 200
    assert json_resp.json()["id"] == "scr-stage24-export"


@pytest.mark.integration
def test_weather_refresh_config_and_on_demand_refresh_endpoints(
    client, monkeypatch, hourly_weather
):
    cfg = client.get("/api/v1/weather/refresh-config")
    assert cfg.status_code == 200
    cfg_body = cfg.json()
    assert "open_meteo_era5" in cfg_body["latest_complete_month_by_source"]
    assert "open_meteo_forecast" in cfg_body["latest_complete_month_by_source"]
    assert cfg_body["recent_window_days"] == 7

    calls: list[dict] = []

    async def fake_range(**kwargs):
        calls.append(kwargs)
        return hourly_weather

    monkeypatch.setattr(prefetch_module, "get_historical_weather_range", fake_range)

    refresh_resp = client.post(
        "/api/v1/weather/refresh",
        json={
            "city_ids": ["dubai", "singapore"],
            "sources": ["open_meteo_forecast"],
            "mode": "recent_7d",
        },
    )
    assert refresh_resp.status_code == 200, refresh_resp.text
    body = refresh_resp.json()
    assert body["mode"] == "recent_7d"
    assert body["summary"]["total"] == 2
    assert len(calls) == 2
    assert all(c.get("source") == "open_meteo_forecast" for c in calls)
