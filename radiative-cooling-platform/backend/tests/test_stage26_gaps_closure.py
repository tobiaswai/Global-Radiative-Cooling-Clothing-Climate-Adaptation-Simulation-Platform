"""Stage 26 (ADR 0026): unit and API tests for reanalysis downwelling longwave sky
physics, 42-point sweep mandatory physics fallback (PHYSICS_LIMIT_PER_REQUEST = 64),
runtime scheduled weather refresh persistence, hourly weather CSV export, and
simulation weather_csv export.
"""

from __future__ import annotations

import csv
import io
from datetime import date, datetime, timedelta, timezone

import numpy as np
import pandas as pd
import pytest
from fastapi.testclient import TestClient

from app.core.cities import get_city
from app.main import app
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.optimization import DecisionVariable
from app.schemas.simulation import EnvironmentInput, MaterialInput, PersonInput, WeatherSimulationRequest
from app.schemas.surrogate import (
    SurrogateDatasetCreate,
    SurrogatePredictRequest,
    SurrogateTrainingCreate,
)
from app.schemas.weather import (
    CityResponse,
    WeatherPoint,
    WeatherQualityReport,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)
from app.schemas.weather_pipeline import WeatherPrefetchItem, WeatherRefreshConfigUpdate
from app.services import weather_prefetch as prefetch_module
from app.services.environment_model import (
    STEFAN_BOLTZMANN,
    derive_environment,
    reanalysis_longwave_sky_temperature_c,
)
from app.services.optimization.metrics import compute_metrics
from app.services.result_export import (
    CSV_HEADERS,
    WEATHER_RESULT_CSV_HEADERS,
    export_result_csv,
    export_weather_result_csv,
)
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.inference import (
    PHYSICS_LIMIT_PER_REQUEST,
    clear_context_cache,
    predict_from_weather,
)
from app.services.surrogate.sampling import sample_materials
from app.services.surrogate.training import build_bundle, train_and_validate
from app.services.two_node import simulate_material, simulate_material_with_weather
from app.services.weather import city_to_response
from app.services.weather_interpolation import WeatherInterpolator
from app.services.weather_quality import WeatherMissingVariableError
from app.services.weather_simulation import execute_weather_simulation_with_weather
from app.worker import weather_tasks


def _make_series(*, with_longwave: bool = True) -> WeatherTimeSeries:
    dubai = get_city("dubai")
    base = datetime(2023, 7, 15, 11, 0, tzinfo=timezone(timedelta(hours=4)))
    points = []
    for hour in range(5):
        stamp = base + timedelta(hours=hour)
        points.append(
            WeatherPoint(
                timestamp=stamp,
                air_temperature_c=40.0 + 0.5 * hour,
                relative_humidity_percent=28.0,
                wind_speed_m_s=2.0,
                ghi_w_m2=920.0,
                direct_radiation_w_m2=760.0,
                diffuse_radiation_w_m2=160.0,
                dni_w_m2=830.0,
                cloud_cover_percent=10.0,
                soil_temperature_c=44.0,
                longwave_down_w_m2=385.0 + 5.0 * hour if with_longwave else None,
            )
        )
    return WeatherTimeSeries(
        city=CityResponse(**city_to_response(dubai).model_dump()),
        requested_start_time=base + timedelta(hours=1),
        requested_end_time=base + timedelta(hours=3),
        points=points,
        source=WeatherSourceMetadata(
            provider="NASA POWER",
            dataset="POWER Hourly API",
            model="MERRA-2 / CERES",
            latitude=dubai.latitude,
            longitude=dubai.longitude,
            elevation_m=dubai.elevation_m,
            timezone=dubai.timezone,
            downloaded_at=datetime.now(timezone.utc),
            from_cache=True,
            attribution="NASA POWER test fixture",
            payload_sha256="stage26-test-sha256",
            quality=WeatherQualityReport(
                expected_step_seconds=3600,
                point_count=len(points),
                first_timestamp=points[0].timestamp,
                last_timestamp=points[-1].timestamp,
                was_sorted=True,
                duplicates_removed=0,
                gaps=[],
                notes=[],
            ),
            source_id="nasa_power",
        ),
    )


@pytest.mark.unit
def test_default_environment_assumptions_serialization_is_unchanged():
    """Stage 26 must not alter default EnvironmentAssumptions dump or context hashes."""
    default = EnvironmentAssumptions()
    dumped = default.model_dump()
    assert dumped["sky_temperature_method"] == "brutsaert_cloud"
    assert "weather_source" not in dumped
    assert "account_for_elevation_pressure" not in dumped

    spec = SurrogateDatasetCreate(
        name="hash check",
        city_ids=["dubai"],
        year=2023,
        months=[7],
        person=PersonInput(met=2.2, walking_speed_m_s=1.0),
        control_material=MaterialInput(
            name="Ctrl",
            clothing_insulation_clo=0.5,
            solar_reflectance=0.35,
            infrared_emissivity=0.9,
        ),
        base_material=MaterialInput(
            name="Base",
            clothing_insulation_clo=0.4,
            solar_reflectance=0.9,
            infrared_emissivity=0.95,
        ),
        variables=[DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.95)],
        material_count=16,
    )
    assert len(current_fingerprint(spec)) == 64
    assert len(context_sha256(spec)) == 64


@pytest.mark.unit
def test_reanalysis_longwave_sky_method_solves_and_validates_missing_longwave():
    flux = 400.0
    t_sky = reanalysis_longwave_sky_temperature_c(flux)
    recovered_flux = STEFAN_BOLTZMANN * ((t_sky + 273.15) ** 4)
    assert recovered_flux == pytest.approx(flux, rel=1e-9)

    assumptions = EnvironmentAssumptions(
        weather_source="nasa_power",
        sky_temperature_method="reanalysis_longwave",
        mean_radiant_temperature_method="ground_energy_balance",
    )
    assert any("L_down / sigma" in line for line in assumptions.describe())

    env = derive_environment(
        air_temperature_c=40.0,
        relative_humidity_percent=30.0,
        wind_speed_m_s=2.0,
        ghi_w_m2=900.0,
        direct_normal_irradiance_w_m2=750.0,
        diffuse_horizontal_irradiance_w_m2=150.0,
        soil_temperature_c=45.0,
        longwave_down_w_m2=400.0,
        assumptions=assumptions,
    )
    assert env.sky_temperature_c == pytest.approx(t_sky, abs=1e-6)

    with_lw = _make_series(with_longwave=True)
    res = simulate_material_with_weather(
        duration_minutes=120,
        output_interval_minutes=10,
        weather=with_lw,
        person=PersonInput(met=2.4, walking_speed_m_s=1.0),
        material=MaterialInput(
            name="RC",
            clothing_insulation_clo=0.4,
            solar_reflectance=0.92,
            infrared_emissivity=0.95,
        ),
        assumptions=assumptions,
    )
    assert res.diagnostics.normalized_residual_percent < 0.05

    without_lw = _make_series(with_longwave=False)
    with pytest.raises(WeatherMissingVariableError) as exc_info:
        WeatherInterpolator.from_series(without_lw, assumptions=assumptions)
    assert exc_info.value.context == {"variable": "longwave_down_w_m2"}


@pytest.mark.unit
def test_42_point_sweep_enforces_full_physics_fallback_when_unaccepted():
    assert PHYSICS_LIMIT_PER_REQUEST >= 64
    clear_context_cache()

    spec = SurrogateDatasetCreate(
        name="Stage 26 sweep fallback test",
        city_ids=["dubai", "guangzhou", "singapore", "lhasa"],
        year=2023,
        months=[6, 7],
        sample_days_per_month=1,
        duration_minutes=60,
        output_interval_minutes=15,
        person=PersonInput(met=2.2, walking_speed_m_s=1.0),
        control_material=MaterialInput(
            name="Ctrl",
            clothing_insulation_clo=0.5,
            solar_reflectance=0.35,
            infrared_emissivity=0.9,
        ),
        base_material=MaterialInput(
            name="Base",
            clothing_insulation_clo=0.4,
            solar_reflectance=0.9,
            infrared_emissivity=0.95,
        ),
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.96),
            DecisionVariable(name="infrared_emissivity", lower=0.4, upper=0.98),
        ],
        material_count=16,
        seed=26,
    )
    sampled, _ = sample_materials(spec)
    rows = []
    for city_id, lat, month, air in [
        ("dubai", 25.2, 6, 40.0),
        ("dubai", 25.2, 7, 42.0),
        ("guangzhou", 23.1, 6, 34.0),
        ("guangzhou", 23.1, 7, 35.5),
        ("singapore", 1.35, 6, 32.0),
        ("lhasa", 29.65, 7, 24.0),
    ]:
        env = EnvironmentInput(
            air_temperature_c=air,
            mean_radiant_temperature_c=air + 12.0,
            sky_temperature_c=air - 14.0,
            relative_humidity_percent=40.0,
            wind_speed_m_s=1.8,
            solar_radiation_w_m2=900.0,
            direct_normal_irradiance_w_m2=740.0,
            diffuse_horizontal_irradiance_w_m2=160.0,
        )
        ctrl = simulate_material(60, 15, env, spec.person, spec.control_material)
        for item in sampled:
            cand = simulate_material(60, 15, env, spec.person, item.material)
            m = compute_metrics([(1, ctrl, cand)], skin_threshold_c=35.0, core_threshold_c=38.0)
            rows.append({
                "city_id": city_id,
                "latitude": lat,
                "month": month,
                "sample_date": f"2023-{month:02d}-15",
                "weight_days": 30.0,
                "material_index": item.index,
                "air_temperature_mean_c": air,
                "air_temperature_max_c": air,
                "relative_humidity_mean_percent": 40.0,
                "vapor_pressure_mean_kpa": 2.2,
                "wind_speed_mean_m_s": 1.8,
                "ghi_mean_w_m2": 900.0,
                "ghi_max_w_m2": 900.0,
                "dni_mean_w_m2": 740.0,
                "dhi_mean_w_m2": 160.0,
                "sky_temperature_mean_c": air - 14.0,
                "surround_temperature_mean_c": air + 12.0,
                "surround_temperature_max_c": air + 12.0,
                **item.parameters,
                "mean_skin_cooling_c": m.mean_skin_cooling_c,
                "skin_excess_degree_hours": m.skin_excess_degree_hours,
            })

    train_spec = SurrogateTrainingCreate(
        name="Stage 26 test GBDT",
        dataset_id="d26",
        targets=["mean_skin_cooling_c", "skin_excess_degree_hours"],
        feature_set="base",
        target_mode="absolute",
        validation_splits=["grouped_kfold"],
        min_samples_leaf=4,
        max_iter=60,
    )
    frame = pd.DataFrame(rows)
    outcome = train_and_validate(frame, spec, train_spec)
    bundle = build_bundle(
        outcome,
        model_id="m26",
        dataset_id="d26",
        spec=spec,
        training=train_spec,
    )

    sweep_materials = [
        {"solar_reflectance": float(rho), "infrared_emissivity": 0.92}
        for rho in np.linspace(0.2, 0.96, 42)
    ]
    weather = _make_series(with_longwave=True)
    req = SurrogatePredictRequest(
        city_id="dubai",
        sample_date=date(2023, 7, 15),
        materials=sweep_materials,
        mode="surrogate",
        physics_fallback=True,
    )
    resp = predict_from_weather(
        bundle=bundle,
        model_id="m26",
        model_name="Stage 26 unaccepted model",
        accepted=False,
        request=req,
        weather=weather,
    )
    assert resp.physics_evaluations == 42
    assert all(p.source == "physics" and p.physics is not None for p in resp.predictions)


@pytest.mark.unit
def test_runtime_schedule_override_and_weather_csv_exports(monkeypatch, tmp_path):
    override_file = tmp_path / "weather_refresh_config.json"
    monkeypatch.setattr(prefetch_module, "REFRESH_CONFIG_PATH", override_file)

    client = TestClient(app)
    initial = client.get("/api/v1/weather/refresh-config")
    assert initial.status_code == 200
    assert initial.json()["override_active"] is False

    updated = client.put(
        "/api/v1/weather/refresh-config",
        json=WeatherRefreshConfigUpdate(
            scheduled_enabled=True,
            interval_seconds=21600,
            configured_city_ids=["dubai", "lhasa"],
            configured_sources=["open_meteo_era5", "nasa_power"],
        ).model_dump(mode="json"),
    )
    assert updated.status_code == 200
    body = updated.json()
    assert body["override_active"] is True
    assert body["scheduled_enabled"] is True
    assert body["interval_seconds"] == 21600
    assert body["configured_city_ids"] == ["dubai", "lhasa"]

    calls: list[tuple[str, str]] = []

    async def fake_prefetch_month(*, city_id: str, source: str, year: int, month: int, **kwargs):
        calls.append((city_id, source))
        return WeatherPrefetchItem(
            city_id=city_id,
            source=source,
            year=year,
            month=month,
            status="cached",
            point_count=24,
            gap_count=0,
            payload_sha256="abc",
        )

    monkeypatch.setattr(weather_tasks, "prefetch_month", fake_prefetch_month)
    beat_res = weather_tasks.refresh_recent_weather.run()
    assert beat_res["enabled"] is True
    assert len(calls) == 4

    series = _make_series(with_longwave=True)
    sim_req = WeatherSimulationRequest(
        city_id="dubai",
        start_time_local=series.requested_start_time,
        duration_minutes=120,
        output_interval_minutes=15,
        person=PersonInput(met=2.4, walking_speed_m_s=1.0),
        control_material=MaterialInput(name="Control", clothing_insulation_clo=0.5),
        rc_material=MaterialInput(
            name="NanoPE",
            clothing_insulation_clo=0.35,
            solar_reflectance=0.85,
            solar_transmittance=0.05,
            infrared_emissivity=0.12,
            infrared_transmittance=0.80,
        ),
        environment_assumptions=EnvironmentAssumptions(
            weather_source="nasa_power",
            sky_temperature_method="reanalysis_longwave",
        ),
    )
    sim_res = execute_weather_simulation_with_weather(
        request=sim_req,
        weather=series,
        city_name="Dubai",
    )
    traj_rows = list(csv.reader(io.StringIO(export_result_csv(sim_res))))
    assert traj_rows[0] == CSV_HEADERS

    wx_rows = list(csv.reader(io.StringIO(export_weather_result_csv(sim_res))))
    assert wx_rows[0] == WEATHER_RESULT_CSV_HEADERS
    assert len(wx_rows) == 1 + len(series.points)
    assert float(wx_rows[1][-1]) == pytest.approx(385.0)
