from datetime import datetime, timezone

import pytest

from app.models.simulation_job import SimulationJob
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import (
    EnergyDiagnostics,
    MaterialInput,
    PersonInput,
    ScenarioResult,
    SimulationSummary,
    TimeSeriesPoint,
    WeatherSimulationRequest,
    WeatherSimulationResponse,
)
from app.schemas.weather import CityResponse, WeatherPoint, WeatherSourceMetadata, WeatherTimeSeries
from app.services.result_storage import save_simulation_result
from app.services.simulation_comparison import SimulationComparisonError, compare_simulations


def _make_series(
    minutes: list[float],
    skin_start: float,
    skin_end: float,
    core_start: float,
    core_end: float,
) -> list[TimeSeriesPoint]:
    n = max(1, len(minutes) - 1)
    pts: list[TimeSeriesPoint] = []
    for idx, minute in enumerate(minutes):
        frac = idx / n
        pts.append(
            TimeSeriesPoint(
                minute=minute,
                core_temperature_c=core_start + frac * (core_end - core_start),
                skin_temperature_c=skin_start + frac * (skin_end - skin_start),
                convection_w_m2=15.0,
                longwave_radiation_w_m2=40.0,
                evaporation_w_m2=85.0,
                absorbed_solar_w_m2=55.0,
                core_to_skin_w_m2=110.0,
                clothing_surface_temperature_c=35.5,
            )
        )
    return pts


def _make_response(
    *,
    city_id: str,
    city_name: str,
    rc_name: str,
    minutes: list[float],
    rc_skin_end: float,
    rc_core_end: float,
    weather_source: str = "open_meteo_era5",
) -> tuple[WeatherSimulationRequest, WeatherSimulationResponse]:
    assumptions = EnvironmentAssumptions(weather_source=weather_source)  # type: ignore[arg-type]
    req = WeatherSimulationRequest(
        city_id=city_id,
        start_time_local=datetime(2023, 7, 15, 12, 0),
        duration_minutes=int(minutes[-1]),
        output_interval_minutes=max(1, int(minutes[1] - minutes[0])),
        person=PersonInput(met=2.8, walking_speed_m_s=1.11),
        control_material=MaterialInput(
            name="Conventional cotton",
            clothing_insulation_clo=0.5,
            solar_reflectance=0.35,
            solar_transmittance=0.0,
            infrared_emissivity=0.90,
        ),
        rc_material=MaterialInput(
            name=rc_name,
            clothing_insulation_clo=0.4,
            solar_reflectance=0.92,
            solar_transmittance=0.0,
            infrared_emissivity=0.95,
        ),
        environment_assumptions=assumptions,
    )
    diag = EnergyDiagnostics(
        stored_energy_change_j_m2=100.0,
        integrated_net_heat_j_m2=100.0,
        energy_residual_j_m2=0.0,
        normalized_residual_percent=0.0,
        maximum_core_step_c=0.02,
        maximum_skin_step_c=0.05,
        solver_function_evaluations=120,
    )
    control_series = _make_series(minutes, 34.5, 36.5, 36.8, 38.2)
    rc_series = _make_series(minutes, 34.5, rc_skin_end, 36.8, rc_core_end)

    control = ScenarioResult(
        material_name="Conventional cotton",
        time_series=control_series,
        final_core_temperature_c=38.2,
        final_skin_temperature_c=36.5,
        peak_core_temperature_c=38.2,
        peak_skin_temperature_c=36.5,
        diagnostics=diag,
    )
    rc = ScenarioResult(
        material_name=rc_name,
        time_series=rc_series,
        final_core_temperature_c=rc_core_end,
        final_skin_temperature_c=rc_skin_end,
        peak_core_temperature_c=max(36.8, rc_core_end),
        peak_skin_temperature_c=max(34.5, rc_skin_end),
        diagnostics=diag,
    )
    weather = WeatherTimeSeries(
        city=CityResponse(
            id=city_id,
            name=city_name,
            country="Test",
            latitude=25.2,
            longitude=55.2,
            elevation_m=16.0,
            timezone="Asia/Dubai",
            climate_type="hot_dry",
        ),
        requested_start_time=datetime(2023, 7, 15, 12, 0),
        requested_end_time=datetime(2023, 7, 15, 14, 0),
        points=[
            WeatherPoint(
                timestamp=datetime(2023, 7, 15, 12, 0),
                air_temperature_c=40.0,
                relative_humidity_percent=30.0,
                wind_speed_m_s=2.0,
                ghi_w_m2=900.0,
                direct_radiation_w_m2=700.0,
                diffuse_radiation_w_m2=200.0,
                dni_w_m2=850.0,
                cloud_cover_percent=10.0,
                soil_temperature_c=46.0,
            ),
            WeatherPoint(
                timestamp=datetime(2023, 7, 15, 14, 0),
                air_temperature_c=41.0,
                relative_humidity_percent=28.0,
                wind_speed_m_s=2.2,
                ghi_w_m2=860.0,
                direct_radiation_w_m2=670.0,
                diffuse_radiation_w_m2=190.0,
                dni_w_m2=820.0,
                cloud_cover_percent=10.0,
                soil_temperature_c=47.0,
            ),
        ],
        source=WeatherSourceMetadata(
            provider="Open-Meteo",
            dataset="ERA5",
            model="ERA5",
            latitude=25.2,
            longitude=55.2,
            elevation_m=16.0,
            timezone="Asia/Dubai",
            downloaded_at=datetime.now(timezone.utc),
            from_cache=True,
            attribution="Test",
            source_id=weather_source,
        ),
    )
    avg_skin_imp = 0.5 * ((36.5 - rc_skin_end) + 0.0)
    resp = WeatherSimulationResponse(
        model_name="Weather-driven transient two-node prototype",
        model_version="0.11.0",
        city=city_name,
        duration_minutes=int(minutes[-1]),
        control=control,
        radiative_cooling=rc,
        summary=SimulationSummary(
            final_skin_temperature_improvement_c=round(36.5 - rc_skin_end, 4),
            final_core_temperature_improvement_c=round(38.2 - rc_core_end, 4),
            average_skin_temperature_improvement_c=round(avg_skin_imp, 4),
            averaging_method="time_weighted_trapezoid",
        ),
        warning="Test warning",
        weather=weather,
        environment_model_note="Test note",
        environment_assumptions=assumptions,
    )
    return req, resp


@pytest.mark.unit
def test_compare_simulations_aligns_mixed_intervals_and_warns_on_source():
    now = datetime.now(timezone.utc)
    req_a, res_a = _make_response(
        city_id="dubai",
        city_name="Dubai",
        rc_name="Gray RC",
        minutes=[0.0, 30.0, 60.0, 90.0, 120.0],
        rc_skin_end=35.4,
        rc_core_end=37.9,
        weather_source="open_meteo_era5",
    )
    req_b, res_b = _make_response(
        city_id="dubai",
        city_name="Dubai",
        rc_name="Selective RC",
        minutes=[0.0, 60.0, 120.0],
        rc_skin_end=34.8,
        rc_core_end=37.7,
        weather_source="nasa_power",
    )
    job_a = SimulationJob(
        id="job-aaaa-1111",
        city_id="dubai",
        status="completed",
        stage="completed",
        progress=100,
        request_json=req_a.model_dump(mode="json"),
        created_at=now,
        updated_at=now,
    )
    job_b = SimulationJob(
        id="job-bbbb-2222",
        city_id="dubai",
        status="completed",
        stage="completed",
        progress=100,
        request_json=req_b.model_dump(mode="json"),
        created_at=now,
        updated_at=now,
    )

    comparison = compare_simulations([(job_a, res_a), (job_b, res_b)])
    assert comparison.baseline_job_id == "job-aaaa-1111"
    assert comparison.aligned_minutes == [0.0, 30.0, 60.0, 90.0, 120.0]
    pt_30 = next(p for p in comparison.time_series if p.minute == 30.0)
    assert pt_30.rc_skin_temperature_c[1] is not None
    assert any("different weather data sources" in w for w in comparison.warnings)
    assert any("different output intervals" in w for w in comparison.warnings)

    final_skin_row = next(
        r for r in comparison.metric_rows if r.metric == "final_skin_temperature_improvement_c"
    )
    assert final_skin_row.values == [pytest.approx(1.1), pytest.approx(1.7)]
    assert final_skin_row.deltas == [pytest.approx(0.0), pytest.approx(0.6)]


@pytest.mark.unit
def test_compare_simulations_rejects_fewer_than_two_or_duplicate_ids():
    now = datetime.now(timezone.utc)
    req, res = _make_response(
        city_id="dubai",
        city_name="Dubai",
        rc_name="Gray RC",
        minutes=[0.0, 60.0, 120.0],
        rc_skin_end=35.2,
        rc_core_end=37.8,
    )
    job = SimulationJob(
        id="job-only-1",
        city_id="dubai",
        status="completed",
        stage="completed",
        progress=100,
        request_json=req.model_dump(mode="json"),
        created_at=now,
        updated_at=now,
    )
    with pytest.raises(SimulationComparisonError):
        compare_simulations([(job, res)])
    with pytest.raises(SimulationComparisonError):
        compare_simulations([(job, res), (job, res)])


@pytest.mark.integration
def test_simulation_comparison_api_and_exports(client, db_session, tmp_path, monkeypatch):
    from app.core.config import settings

    monkeypatch.setattr(settings, "result_directory", tmp_path)

    req_1, res_1 = _make_response(
        city_id="dubai",
        city_name="Dubai",
        rc_name="Candidate A",
        minutes=[0.0, 60.0, 120.0],
        rc_skin_end=35.4,
        rc_core_end=37.9,
    )
    req_2, res_2 = _make_response(
        city_id="guangzhou",
        city_name="Guangzhou",
        rc_name="Candidate A",
        minutes=[0.0, 60.0, 120.0],
        rc_skin_end=35.1,
        rc_core_end=37.8,
    )

    path_1 = save_simulation_result("sim-stage23-1", res_1)
    path_2 = save_simulation_result("sim-stage23-2", res_2)

    job_1 = SimulationJob(
        id="sim-stage23-1",
        city_id="dubai",
        status="completed",
        stage="completed",
        progress=100,
        request_json=req_1.model_dump(mode="json"),
        summary_json=res_1.summary.model_dump(mode="json"),
        result_path=str(path_1),
    )
    job_2 = SimulationJob(
        id="sim-stage23-2",
        city_id="guangzhou",
        status="completed",
        stage="completed",
        progress=100,
        request_json=req_2.model_dump(mode="json"),
        summary_json=res_2.summary.model_dump(mode="json"),
        result_path=str(path_2),
    )
    job_queued = SimulationJob(
        id="sim-stage23-queued",
        city_id="lhasa",
        status="queued",
        stage="queued",
        progress=0,
        request_json=req_1.model_dump(mode="json"),
    )
    db_session.add_all([job_1, job_2, job_queued])
    db_session.commit()

    conflict = client.get("/api/v1/comparisons/simulations?ids=sim-stage23-1,sim-stage23-queued")
    assert conflict.status_code == 409

    missing = client.get("/api/v1/comparisons/simulations?ids=sim-stage23-1,does-not-exist")
    assert missing.status_code == 404

    ok = client.get("/api/v1/comparisons/simulations?ids=sim-stage23-1,sim-stage23-2")
    assert ok.status_code == 200
    payload = ok.json()
    assert payload["baseline_job_id"] == "sim-stage23-1"
    assert [m["city_id"] for m in payload["members"]] == ["dubai", "guangzhou"]
    assert any(d["field"] == "city_id" for d in payload["request_differences"])

    ts_csv = client.get(
        "/api/v1/comparisons/simulations/export?ids=sim-stage23-1,sim-stage23-2&kind=timeseries"
    )
    assert ts_csv.status_code == 200
    assert "text/csv" in ts_csv.headers["content-type"]
    assert "A_dubai_sim-stag_rc_skin_temperature_c" in ts_csv.text

    sum_csv = client.get(
        "/api/v1/comparisons/simulations/export?ids=sim-stage23-1,sim-stage23-2&kind=summary"
    )
    assert sum_csv.status_code == 200
    assert "skin_excess_degree_hours_avoided" in sum_csv.text

    raw_json = client.get(
        "/api/v1/comparisons/simulations/export?ids=sim-stage23-1,sim-stage23-2&kind=json"
    )
    assert raw_json.status_code == 200
    assert raw_json.json()["baseline_job_id"] == "sim-stage23-1"
