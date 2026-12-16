"""Stage 28 (ADR 0028) unit and integration test suite.

Covers:
1. Strict hash/dump invariance when opt-in Stage 28 flags are at their default values.
2. Spencer (1971) solar altitude and ASHRAE 55 Table C-1 projected area factor f_p(beta).
3. ISO 9920:2007 dynamic clothing pumping for walking and wind ventilation.
4. High-altitude plateau Rayleigh UV solar spectrum weighting and spectral derivation.
5. Weather cache superset window slicing (0 network calls) and force_refresh stale eviction.
6. Cross-year Southern Hemisphere seasonal spans (start_month > end_month) and 366-day compare limit.
7. Multi-city joint inverse optimization (mean & worst_case) and SET* comfort metrics.
8. 1-step spectral CSV derivation & v1 persistence + version spectrum copying.
9. 16-simulation comparison ceiling and DISC / control core temperature channels.
"""

from __future__ import annotations

import asyncio
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.core.cities import get_city
from app.main import app
from app.schemas.atlas import AtlasCreate
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.global_batch import GlobalBatchCreate
from app.schemas.optimization import (
    DecisionVariable,
    MetricConstraint,
    OptimizationCreate,
    OptimizationObjective,
)
from app.schemas.robustness import VARIANT_PRESETS
from app.schemas.simulation import (
    EnvironmentInput,
    MaterialInput,
    PersonInput,
    WeatherSimulationRequest,
    WeatherSimulationResponse,
)
from app.schemas.simulation_comparison import MAX_COMPARED_SIMULATIONS
from app.schemas.surrogate import SurrogateDatasetCreate
from app.schemas.weather import (
    CityResponse,
    WeatherPoint,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)
from app.schemas.weather_comparison import MAX_COMPARISON_DAYS, WeatherComparisonCreate
from app.services.annual_sampling import ordered_year_months
from app.services.clothing import ClothingResistances, apply_clothing_pumping
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.metrics import aggregate_city_metrics
from app.services.simulation_comparison import (
    compare_simulations,
    simulation_comparison_timeseries_csv,
)
from app.services.solar_position import (
    projected_area_factor_from_altitude,
    solar_altitude_deg,
)
from app.services.solar_spectrum import (
    am15g_irradiance,
    derive_version_optical_parameters,
)
from app.services.surrogate.context import context_sha256
from app.services.surrogate.features import WEATHER_FEATURES, weather_feature_names
from app.services.two_node import (
    MODEL_VERSION,
    simulate_material,
    simulate_material_with_interpolator,
)
from app.services.weather import city_to_response, get_historical_weather_range
from app.services.weather_interpolation import WeatherInterpolator


def _default_person(walking_speed_m_s: float = 1.1) -> PersonInput:
    return PersonInput(
        met=2.4,
        walking_speed_m_s=walking_speed_m_s,
        body_mass_kg=70.0,
        body_surface_area_m2=1.8,
        initial_core_temperature_c=36.8,
        initial_skin_temperature_c=33.7,
        position="standing",
    )


def _control_material() -> MaterialInput:
    return MaterialInput(
        name="Control shirt",
        clothing_insulation_clo=0.5,
        solar_reflectance=0.30,
        solar_transmittance=0.0,
        infrared_emissivity=0.90,
        infrared_transmittance=0.0,
        projected_solar_area_factor=0.25,
    )


def _rc_material() -> MaterialInput:
    return MaterialInput(
        name="RC metafabric",
        clothing_insulation_clo=0.4,
        solar_reflectance=0.92,
        solar_transmittance=0.0,
        infrared_emissivity=0.95,
        infrared_transmittance=0.0,
        projected_solar_area_factor=0.25,
    )


@pytest.mark.unit
def test_stage28_opt_in_assumptions_preserve_sha256_hashes():
    assert MODEL_VERSION == "0.11.0"
    default_env = EnvironmentAssumptions()
    dumped = default_env.model_dump()
    assert "account_for_solar_altitude" not in dumped
    assert "account_for_clothing_pumping" not in dumped
    assert "account_for_elevation_pressure" not in dumped
    assert weather_feature_names(default_env) == WEATHER_FEATURES
    assert "solar_altitude_mean_deg" in weather_feature_names(
        EnvironmentAssumptions(account_for_solar_altitude=True)
    )

    spec_default = SurrogateDatasetCreate(
        name="invariance",
        city_ids=["dubai"],
        year=2023,
        months=[7],
        person=_default_person(),
        control_material=_control_material(),
        base_material=_rc_material(),
        variables=[DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.95)],
        material_count=16,
    )
    spec_explicit_false = SurrogateDatasetCreate(
        name="invariance",
        city_ids=["dubai"],
        year=2023,
        months=[7],
        person=_default_person(),
        control_material=_control_material(),
        base_material=_rc_material(),
        environment_assumptions=EnvironmentAssumptions(
            account_for_solar_altitude=False,
            account_for_clothing_pumping=False,
        ),
        variables=[DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.95)],
        material_count=16,
    )
    assert context_sha256(spec_default) == context_sha256(spec_explicit_false)

    opt_single = OptimizationCreate(
        name="single",
        city_id="guangzhou",
        year=2023,
        months=[8],
        person=_default_person(),
        control_material=_control_material(),
        base_material=_rc_material(),
        variables=[DecisionVariable(name="solar_reflectance", lower=0.3, upper=0.95)],
        objective=OptimizationObjective(metric="mean_skin_cooling_c", sense="maximize"),
        requirement_map=None,
    )
    opt_dumped = opt_single.model_dump()
    assert "city_ids" not in opt_dumped
    assert "city_aggregation" not in opt_dumped

    atlas_default = AtlasCreate(name="atlas", model_id="m1", year=2023)
    assert "include_custom_sites" not in atlas_default.model_dump()


@pytest.mark.unit
def test_solar_position_and_altitude_projected_area():
    noon_alt = solar_altitude_deg(
        25.2048, 55.2708, datetime(2023, 6, 21, 8, 20, tzinfo=timezone.utc)
    )
    night_alt = solar_altitude_deg(
        25.2048, 55.2708, datetime(2023, 6, 21, 20, 20, tzinfo=timezone.utc)
    )
    assert noon_alt > 80.0
    assert night_alt < 0.0
    assert projected_area_factor_from_altitude(night_alt, "standing") == 0.0
    assert projected_area_factor_from_altitude(0.5, "standing") == pytest.approx(0.308, abs=0.005)

    fp_low = projected_area_factor_from_altitude(5.0, "standing")
    fp_high = projected_area_factor_from_altitude(85.0, "standing")
    assert fp_low > 0.30
    assert fp_high < 0.12
    assert projected_area_factor_from_altitude(85.0, "sitting") > fp_high

    env_fixed = EnvironmentInput(
        air_temperature_c=38.0,
        mean_radiant_temperature_c=46.0,
        sky_temperature_c=22.0,
        relative_humidity_percent=35.0,
        wind_speed_m_s=1.2,
        solar_radiation_w_m2=950.0,
        direct_normal_irradiance_w_m2=880.0,
        diffuse_horizontal_irradiance_w_m2=120.0,
    )
    env_zenith = env_fixed.model_copy(update={"solar_altitude_deg": 84.0})
    res_fixed = simulate_material(60, 10, env_fixed, _default_person(), _control_material())
    res_zenith = simulate_material(60, 10, env_zenith, _default_person(), _control_material())
    assert (
        res_zenith.time_series[-1].solar_incident_w_m2
        < res_fixed.time_series[-1].solar_incident_w_m2
    )


@pytest.mark.unit
def test_iso9920_clothing_pumping_and_two_node_cooling():
    base = ClothingResistances(
        dry_resistance_m2k_w=0.093,
        evaporative_resistance_m2kpa_w=0.020,
        evaporative_resistance_source="material_input",
        area_factor=1.18,
        area_factor_source="derived_from_clo",
        infrared_transmittance=0.0,
    )
    calm_static = apply_clothing_pumping(base, walking_speed_m_s=0.0, wind_speed_m_s=0.1)
    assert calm_static.dry_resistance_m2k_w == pytest.approx(base.dry_resistance_m2k_w)
    assert calm_static.evaporative_resistance_m2pa_w == pytest.approx(
        base.evaporative_resistance_m2pa_w
    )

    active_windy = apply_clothing_pumping(base, walking_speed_m_s=1.3, wind_speed_m_s=2.2)
    assert active_windy.dry_resistance_m2k_w < base.dry_resistance_m2k_w
    assert active_windy.evaporative_resistance_m2pa_w < base.evaporative_resistance_m2pa_w

    env_base = EnvironmentInput(
        air_temperature_c=35.0,
        mean_radiant_temperature_c=39.0,
        sky_temperature_c=20.0,
        relative_humidity_percent=45.0,
        wind_speed_m_s=2.0,
        solar_radiation_w_m2=600.0,
    )
    env_pumped = env_base.model_copy(update={"account_for_clothing_pumping": True})
    res_static = simulate_material(
        90, 15, env_base, _default_person(walking_speed_m_s=1.3), _control_material()
    )
    res_pumped = simulate_material(
        90, 15, env_pumped, _default_person(walking_speed_m_s=1.3), _control_material()
    )
    assert res_pumped.final_core_temperature_c < res_static.final_core_temperature_c
    assert "solar-altitude" in VARIANT_PRESETS
    assert "clothing-pumping" in VARIANT_PRESETS


@pytest.mark.unit
def test_plateau_uv_enhancement_and_spectral_derivation():
    uv_sea = am15g_irradiance(0.32, elevation_m=0.0)
    uv_lhasa = am15g_irradiance(0.32, elevation_m=3650.0)
    nir_sea = am15g_irradiance(1.20, elevation_m=0.0)
    nir_lhasa = am15g_irradiance(1.20, elevation_m=3650.0)
    assert uv_lhasa > uv_sea * 1.10
    assert (uv_lhasa / uv_sea) > (nir_lhasa / nir_sea)

    uv_absorbing_curve = [
        {"wavelength_um": 0.28, "value": 0.15},
        {"wavelength_um": 0.39, "value": 0.15},
        {"wavelength_um": 0.41, "value": 0.85},
        {"wavelength_um": 2.50, "value": 0.85},
    ]
    d_sea = derive_version_optical_parameters(
        {"solar_reflectance": uv_absorbing_curve},
        material_version_id="v1",
        version_number=1,
        elevation_m=0.0,
    )
    d_lhasa = derive_version_optical_parameters(
        {"solar_reflectance": uv_absorbing_curve},
        material_version_id="v1",
        version_number=1,
        elevation_m=3650.0,
    )
    assert d_lhasa.derived_fields["solar_reflectance"] < d_sea.derived_fields["solar_reflectance"]


def _fake_open_meteo_payload(start_day: date, end_day: date, tag: float = 0.0) -> dict:
    days = (end_day - start_day).days + 1
    base = datetime(start_day.year, start_day.month, start_day.day, 0, 0)
    times = [(base + timedelta(hours=h)).strftime("%Y-%m-%dT%H:00") for h in range(days * 24)]
    n = len(times)
    return {
        "latitude": 25.2048,
        "longitude": 55.2708,
        "elevation": 5.0,
        "timezone": "Asia/Dubai",
        "hourly": {
            "time": times,
            "temperature_2m": [35.0 + tag + (h % 24) * 0.2 for h in range(n)],
            "relative_humidity_2m": [40.0] * n,
            "wind_speed_10m": [7.2] * n,
            "shortwave_radiation": [800.0 if 7 <= (h % 24) <= 17 else 0.0 for h in range(n)],
            "direct_radiation": [680.0 if 7 <= (h % 24) <= 17 else 0.0 for h in range(n)],
            "diffuse_radiation": [120.0 if 7 <= (h % 24) <= 17 else 0.0 for h in range(n)],
            "direct_normal_irradiance": [750.0 if 7 <= (h % 24) <= 17 else 0.0 for h in range(n)],
            "cloud_cover": [10.0] * n,
            "soil_temperature_0_to_7cm": [38.0 + tag] * n,
        },
    }


@pytest.mark.unit
def test_weather_cache_superset_slicing_and_stale_subwindow_eviction(tmp_path: Path):
    calls: list[tuple[str, str]] = []

    async def fake_download(params: dict) -> dict:
        s_iso = str(params["start_date"])
        e_iso = str(params["end_date"])
        calls.append((s_iso, e_iso))
        return _fake_open_meteo_payload(
            date.fromisoformat(s_iso), date.fromisoformat(e_iso), tag=float(len(calls))
        )

    dubai_city = get_city("dubai")
    with patch("app.services.weather.CACHE_DIRECTORY", tmp_path), patch(
        "app.services.weather.download_open_meteo_payload", side_effect=fake_download
    ):
        # 1. Seed a single-day sub-window cache first (before monthly cache exists)
        sub_first = asyncio.run(
            get_historical_weather_range(
                city=dubai_city,
                start_time_local=datetime(2023, 7, 15, 12, 0),
                end_time_local=datetime(2023, 7, 15, 14, 0),
                extra_variables=("cloud_cover", "soil_temperature_0_to_7cm"),
            )
        )
        assert sub_first.source.from_cache is False
        assert len(calls) == 1

        # 2. Fetch the full July 2023 month with force_refresh=True -> evicts stale July 15 sub-window!
        monthly = asyncio.run(
            get_historical_weather_range(
                city=dubai_city,
                start_time_local=datetime(2023, 7, 1, 1, 0),
                end_time_local=datetime(2023, 7, 31, 22, 0),
                extra_variables=("cloud_cover", "soil_temperature_0_to_7cm"),
                force_refresh=True,
            )
        )
        assert monthly.source.from_cache is False
        assert len(calls) == 2

        # Only 1 .json payload (excluding .meta.json) should remain after sub-window eviction!
        payload_jsons = [
            p for p in tmp_path.glob("*.json") if not p.name.endswith(".meta.json")
        ]
        assert len(payload_jsons) == 1

        # 3. Now query a brand-new 2-hour sub-window on July 20 -> slices from July monthly cache with 0 HTTP calls!
        sliced = asyncio.run(
            get_historical_weather_range(
                city=dubai_city,
                start_time_local=datetime(2023, 7, 20, 12, 0),
                end_time_local=datetime(2023, 7, 20, 14, 0),
                extra_variables=("cloud_cover", "soil_temperature_0_to_7cm"),
            )
        )
        assert sliced.source.from_cache is True
        assert len(calls) == 2
        assert len(sliced.points) >= 4


@pytest.mark.unit
def test_cross_year_southern_hemisphere_season_months_and_366d_compare():
    batch = GlobalBatchCreate(
        name="Sydney DJF summer",
        city_ids=["sydney"],
        year=2023,
        start_month=12,
        end_month=2,
        person=_default_person(),
        control_material=_control_material(),
        rc_material=_rc_material(),
    )
    assert ordered_year_months(batch) == [(2023, 12), (2024, 1), (2024, 2)]

    assert MAX_COMPARISON_DAYS == 366
    cmp_req = WeatherComparisonCreate(
        city_id="dubai",
        start_date=date(2023, 1, 1),
        end_date=date(2023, 12, 31),
        sources=["open_meteo_era5", "nasa_power"],
    )
    assert (cmp_req.end_date - cmp_req.start_date).days + 1 == 365


def _make_sample(city_id: str, air_temp_c: float, rh: float, solar: float) -> PreparedSample:
    city = get_city(city_id)
    base_dt = datetime(2023, 7, 15, 11, 0, tzinfo=timezone.utc)
    pts = [
        WeatherPoint(
            timestamp=base_dt + timedelta(hours=h),
            air_temperature_c=air_temp_c,
            relative_humidity_percent=rh,
            wind_speed_m_s=1.2,
            ghi_w_m2=solar,
            direct_radiation_w_m2=solar * 0.85,
            diffuse_radiation_w_m2=solar * 0.15,
            dni_w_m2=solar * 0.90,
            cloud_cover_percent=15.0,
            soil_temperature_c=air_temp_c + 3.0,
        )
        for h in range(5)
    ]
    series = WeatherTimeSeries(
        city=CityResponse(**city_to_response(city).model_dump()),
        requested_start_time=base_dt + timedelta(hours=1),
        requested_end_time=base_dt + timedelta(hours=2),
        points=pts,
        source=WeatherSourceMetadata(
            provider="test",
            dataset="test",
            model="test",
            latitude=city.latitude,
            longitude=city.longitude,
            elevation_m=city.elevation_m,
            timezone=city.timezone,
            downloaded_at=base_dt,
            from_cache=True,
            attribution="test",
        ),
    )
    interp = WeatherInterpolator.from_series(series, assumptions=EnvironmentAssumptions())
    ctrl = simulate_material_with_interpolator(
        60, 10, interp, _default_person(), _control_material()
    )
    return PreparedSample(
        start_time_local=datetime(2023, 7, 15, 12, 0),
        weight_days=10,
        interpolator=interp,
        control=ctrl,
        city_id=city_id,
    )


@pytest.mark.unit
def test_multicity_optimization_aggregation_and_set_metrics():
    s_humid = _make_sample("guangzhou", air_temp_c=34.0, rh=78.0, solar=780.0)
    s_arid = _make_sample("dubai", air_temp_c=42.0, rh=24.0, solar=960.0)

    req = OptimizationCreate(
        name="Joint humid + arid worst-case SET* optimization",
        city_id="guangzhou",
        city_ids=["guangzhou", "dubai"],
        city_aggregation="worst_case",
        year=2023,
        months=[7],
        duration_minutes=60,
        output_interval_minutes=10,
        person=_default_person(),
        control_material=_control_material(),
        base_material=_rc_material(),
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.35, upper=0.95),
            DecisionVariable(name="infrared_emissivity", lower=0.70, upper=0.97),
        ],
        objective=OptimizationObjective(metric="mean_set_cooling_c", sense="maximize"),
        constraints=[
            MetricConstraint(metric="peak_set_temperature_c", operator="<=", threshold=46.0)
        ],
    )
    evaluator = MaterialEvaluator(req, [s_humid, s_arid])
    params = {"solar_reflectance": 0.92, "infrared_emissivity": 0.95}
    metrics = evaluator.evaluate([0.92, 0.95])
    per_city = evaluator.per_city_metrics(params)
    assert metrics is not None
    assert metrics.mean_set_cooling_c is not None and metrics.mean_set_cooling_c > 0.0
    assert metrics.mean_set_temperature_c is not None
    assert metrics.peak_set_temperature_c is not None
    assert per_city is not None
    assert set(per_city.keys()) == {"guangzhou", "dubai"}

    gz_m = per_city["guangzhou"]
    dxb_m = per_city["dubai"]
    assert metrics.mean_set_cooling_c == pytest.approx(
        min(gz_m.mean_set_cooling_c, dxb_m.mean_set_cooling_c), abs=1e-4
    )
    assert metrics.peak_set_temperature_c == pytest.approx(
        max(gz_m.peak_set_temperature_c, dxb_m.peak_set_temperature_c), abs=1e-4
    )

    mean_agg = aggregate_city_metrics(per_city, "mean")
    assert mean_agg.mean_set_cooling_c == pytest.approx(
        0.5 * (gz_m.mean_set_cooling_c + dxb_m.mean_set_cooling_c), abs=1e-4
    )


def test_one_step_spectral_material_creation_and_version_copy():
    client = TestClient(app)
    solar_csv = "wavelength_um,value\n0.28,0.91\n0.55,0.95\n1.20,0.93\n2.50,0.90\n"
    mir_csv = "wavelength_um,value\n4.0,0.20\n7.9,0.22\n8.0,0.95\n13.0,0.94\n13.1,0.25\n25.0,0.25\n"

    derive_resp = client.post(
        "/api/v1/materials/derive-spectra",
        files={
            "solar_reflectance": ("solar_r.csv", solar_csv.encode("utf-8"), "text/csv"),
            "mir_emissivity": ("mir_e.csv", mir_csv.encode("utf-8"), "text/csv"),
        },
        data={"temperature_k": "305.0", "elevation_m": "3650.0"},
    )
    assert derive_resp.status_code == 200, derive_resp.text
    derived_body = derive_resp.json()
    assert derived_body["derivation"]["usable"] is True
    assert len(derived_body["spectra"]) == 2
    fields = derived_body["derivation"]["derived_fields"]
    assert "solar_reflectance" in fields
    assert "infrared_emissivity_window" in fields
    assert "infrared_emissivity" in fields

    slug = f"stage28-test-spectral-{uuid4().hex[:8]}"
    create_resp = client.post(
        "/api/v1/materials",
        json={
            "name": f"Stage 28 Spectral Test {slug}",
            "slug": slug,
            "description": "1-step spectral creation test",
            "institution": "Stage 28 Suite",
            "initial_version": {
                "mode": "hybrid",
                "clothing_insulation_clo": 0.42,
                "solar_reflectance": round(fields["solar_reflectance"], 4),
                "solar_transmittance": 0.0,
                "infrared_emissivity": round(fields["infrared_emissivity"], 4),
                "infrared_emissivity_window": round(
                    fields["infrared_emissivity_window"], 4
                ),
                "infrared_transmittance": 0.0,
                "projected_solar_area_factor": 0.25,
                "source_type": "derived",
                "parameter_sources": derived_body["derivation"]["derived_provenance"],
            },
            "initial_spectra": derived_body["spectra"],
        },
    )
    assert create_resp.status_code == 201, create_resp.text
    created_mat = create_resp.json()
    mat_id = created_mat["id"]
    try:
        v1 = created_mat["versions"][0]
        assert len(v1["spectra"]) == 2

        v2_resp = client.post(
            f"/api/v1/materials/{mat_id}/versions",
            json={
                "mode": "hybrid",
                "clothing_insulation_clo": 0.38,
                "solar_reflectance": v1["solar_reflectance"],
                "solar_transmittance": 0.0,
                "infrared_emissivity": v1["infrared_emissivity"],
                "infrared_emissivity_window": v1["infrared_emissivity_window"],
                "infrared_transmittance": 0.0,
                "projected_solar_area_factor": 0.25,
                "source_type": "derived",
                "copy_spectra_from_version_id": v1["id"],
            },
        )
        assert v2_resp.status_code == 201, v2_resp.text
        v2 = v2_resp.json()
        assert v2["version_number"] == 2
        assert len(v2["spectra"]) == 2
    finally:
        del_resp = client.delete(f"/api/v1/materials/{mat_id}")
        assert del_resp.status_code == 204


@pytest.mark.unit
def test_simulation_comparison_supports_16_runs_and_new_channels():
    assert MAX_COMPARED_SIMULATIONS == 16
    sample = _make_sample("dubai", air_temp_c=39.0, rh=30.0, solar=880.0)
    rc_res = simulate_material_with_interpolator(
        60, 10, sample.interpolator, _default_person(), _rc_material()
    )
    req = WeatherSimulationRequest(
        city_id="dubai",
        start_time_local="2023-07-15T12:00:00",
        duration_minutes=60,
        output_interval_minutes=10,
        person=_default_person(),
        control_material=_control_material(),
        rc_material=_rc_material(),
    )
    sim_resp = WeatherSimulationResponse(
        model_name="Two-Node Human-Clothing-Environment Model",
        model_version=MODEL_VERSION,
        city="Dubai",
        duration_minutes=60,
        control=sample.control,
        radiative_cooling=rc_res,
        summary={
            "final_skin_temperature_improvement_c": (
                sample.control.final_skin_temperature_c - rc_res.final_skin_temperature_c
            ),
            "final_core_temperature_improvement_c": (
                sample.control.final_core_temperature_c - rc_res.final_core_temperature_c
            ),
            "average_skin_temperature_improvement_c": 0.85,
        },
        warning="",
        environment_model_note="Open-ground physical environment",
        weather=series_from_sample(sample),
    )

    pairs = [
        (
            SimpleNamespace(
                id=f"job-{i:02d}",
                request_json=req.model_dump(mode="json"),
                created_at=datetime(2023, 7, 15, 12, i, tzinfo=timezone.utc),
            ),
            sim_resp,
        )
        for i in range(16)
    ]
    comparison = compare_simulations(pairs)
    assert len(comparison.members) == 16
    assert len(comparison.time_series[0].control_core_temperature_c) == 16
    assert len(comparison.time_series[0].rc_thermal_discomfort) == 16
    csv_text = simulation_comparison_timeseries_csv(comparison)
    assert "P_dubai_job-15_rc_thermal_discomfort" in csv_text
    assert "A_dubai_job-00_control_core_temperature_c" in csv_text


def series_from_sample(sample: PreparedSample) -> WeatherTimeSeries:
    city = get_city(sample.city_id)
    base_dt = datetime(2023, 7, 15, 11, 0, tzinfo=timezone.utc)
    pts = [
        WeatherPoint(
            timestamp=base_dt + timedelta(hours=h),
            air_temperature_c=39.0,
            relative_humidity_percent=30.0,
            wind_speed_m_s=1.2,
            ghi_w_m2=880.0,
            direct_radiation_w_m2=750.0,
            diffuse_radiation_w_m2=130.0,
            dni_w_m2=810.0,
            cloud_cover_percent=15.0,
            soil_temperature_c=42.0,
        )
        for h in range(5)
    ]
    return WeatherTimeSeries(
        city=CityResponse(**city_to_response(city).model_dump()),
        requested_start_time=base_dt + timedelta(hours=1),
        requested_end_time=base_dt + timedelta(hours=2),
        points=pts,
        source=WeatherSourceMetadata(
            provider="test",
            dataset="test",
            model="test",
            latitude=city.latitude,
            longitude=city.longitude,
            elevation_m=city.elevation_m,
            timezone=city.timezone,
            downloaded_at=base_dt,
            from_cache=True,
            attribution="test",
        ),
    )
