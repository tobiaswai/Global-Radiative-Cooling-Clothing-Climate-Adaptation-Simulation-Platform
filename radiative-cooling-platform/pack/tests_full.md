# Backend Tests

來源：`backend/tests/`

## Directory Structure
```text
backend/tests/__init__.py
backend/tests/conftest.py
backend/tests/core/test_numba_cache_integration.py
backend/tests/core/test_runtime.py
backend/tests/fixtures/dubai_2h/expected_results.json
backend/tests/fixtures/dubai_2h/open_meteo_payload.json
backend/tests/fixtures/dubai_2h/request.json
backend/tests/fixtures/dubai_2h/request_params.json
backend/tests/fixtures/weather/nasa_power_dubai_2023-07-15.json
backend/tests/helpers/__init__.py
backend/tests/helpers/environment.py
backend/tests/test_activity.py
backend/tests/test_api.py
backend/tests/test_batch_comparison.py
backend/tests/test_batch_single_consistency.py
backend/tests/test_body.py
backend/tests/test_cities.py
backend/tests/test_climate_adaptation.py
backend/tests/test_climate_scenarios.py
backend/tests/test_clothing.py
backend/tests/test_cors.py
backend/tests/test_daily_maximum.py
backend/tests/test_environment_model.py
backend/tests/test_exposure_statistics.py
backend/tests/test_frontend_mirrors.py
backend/tests/test_gagge_benchmark.py
backend/tests/test_gagge_reference.py
backend/tests/test_global_batch_geojson.py
backend/tests/test_global_batches_api.py
backend/tests/test_golden_dubai_2h.py
backend/tests/test_heat_stress.py
backend/tests/test_job_service.py
backend/tests/test_longwave.py
backend/tests/test_material_fields.py
backend/tests/test_material_resolution.py
backend/tests/test_materials_api.py
backend/tests/test_materials_update_delete.py
backend/tests/test_model_parameters.py
backend/tests/test_optimization.py
backend/tests/test_optimization_export.py
backend/tests/test_optimization_stage10.py
backend/tests/test_parameter_participation.py
backend/tests/test_physics.py
backend/tests/test_planck.py
backend/tests/test_radiant_environment.py
backend/tests/test_radiation_convention.py
backend/tests/test_result_export.py
backend/tests/test_result_storage.py
backend/tests/test_robustness.py
backend/tests/test_route_registration.py
backend/tests/test_scenario_summary.py
backend/tests/test_solar.py
backend/tests/test_spectral_summary.py
backend/tests/test_spectrum_parser.py
backend/tests/test_stage12_defaults.py
backend/tests/test_stage13_fixes.py
backend/tests/test_stage15_anchors.py
backend/tests/test_stage15_api.py
backend/tests/test_stage15_screening.py
backend/tests/test_stage15_warm_start.py
backend/tests/test_stage16_acceptance.py
backend/tests/test_stage16_domain.py
backend/tests/test_stage16_fixes.py
backend/tests/test_stage18_atlas.py
backend/tests/test_stage19_multi_year.py
backend/tests/test_stage21_api.py
backend/tests/test_stage22_catalog_prefetch.py
backend/tests/test_stage22_comparison.py
backend/tests/test_stage22_custom_sites.py
backend/tests/test_stage22_nasa_power.py
backend/tests/test_stage22_weather_source.py
backend/tests/test_stage23_simulation_comparison.py
backend/tests/test_stage23_solar_spectrum.py
backend/tests/test_stage24_batch_exports_and_weather.py
backend/tests/test_stage24_thermal_comfort_and_presets.py
backend/tests/test_stage25_mlp_and_altitude.py
backend/tests/test_stage26_gaps_closure.py
backend/tests/test_stage27_closure.py
backend/tests/test_stage28_closure.py
backend/tests/test_stage29_closure.py
backend/tests/test_stage30_closure.py
backend/tests/test_stage31_closure.py
backend/tests/test_stage32_closure.py
backend/tests/test_stage33_closure.py
backend/tests/test_stage34_closure.py
backend/tests/test_stage35_closure.py
backend/tests/test_stage36_closure.py
backend/tests/test_stage37_closure.py
backend/tests/test_stage38_surrogate_acceleration.py
backend/tests/test_stage_20_surrogate.py
backend/tests/test_stage_4_2_export.py
backend/tests/test_stage_4_2_exposure.py
backend/tests/test_stage_4_2_sampling.py
backend/tests/test_stage_4_3_estimate.py
backend/tests/test_stage_4_3_sampling.py
backend/tests/test_stage_4_3_weather_slice.py
backend/tests/test_stage_4_4_analytics.py
backend/tests/test_stage_4_4_checkpoint.py
backend/tests/test_stage_8_observability.py
backend/tests/test_stage_8_resume_benchmark.py
backend/tests/test_stage_9_leases_and_provenance.py
backend/tests/test_surrogate_assist.py
backend/tests/test_surrogate_assist_search.py
backend/tests/test_surrogate_core.py
backend/tests/test_surrogate_stage14.py
backend/tests/test_two_node.py
backend/tests/test_weather_api.py
backend/tests/test_weather_extras.py
backend/tests/test_weather_interpolation.py
backend/tests/test_weather_quality.py
backend/tests/test_weather_service.py
backend/tests/test_weather_simulation.py
backend/tests/test_weather_timeline_stage6.py
backend/tests/test_worker_tasks.py
backend/tests/test_zoned_longwave.py
```

---

## Source Code

### File: `backend/tests/__init__.py`
```python

```

### File: `backend/tests/conftest.py`
```python
import os
import tempfile
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session

from app.core.config import get_settings, settings
from app.core.runtime import configure_runtime

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from app.schemas.weather import (
    CityResponse, WeatherPoint, WeatherSourceMetadata, WeatherTimeSeries,
)


_test_settings = get_settings()

configure_runtime(
    numba_cache_dir=_test_settings.numba_cache_dir,
)

NUMBA_CACHE_DIR = Path(
    os.environ.get(
        "NUMBA_CACHE_DIR",
        Path(tempfile.gettempdir())
        / "radiative-cooling-numba-cache",
    )
)

NUMBA_CACHE_DIR.mkdir(
    parents=True,
    exist_ok=True,
)

os.environ["NUMBA_CACHE_DIR"] = str(
    NUMBA_CACHE_DIR
)


from app.core.config import settings
from app.db.session import get_db
from app.main import app
from app.schemas.simulation import (
    EnvironmentInput,
    MaterialInput,
    PersonInput,
    SimulationRequest,
)

@pytest.fixture(scope="session")
def engine():
    """One engine for the whole run; disposed so no psycopg connection is
    left for the garbage collector (that is the ResourceWarning pytest was
    reporting as an unraisable exception at shutdown)."""
    engine = create_engine(settings.database_url, pool_pre_ping=True)
    try:
        yield engine
    finally:
        engine.dispose()

@pytest.fixture
def db_session(engine):
    """Each test runs inside one outer transaction that is always rolled back.

    ``join_transaction_mode="create_savepoint"`` is essential: service code
    (leases._heartbeat) calls ``session.rollback()`` when a lease is lost.
    With the SQLAlchemy 2.0 default (``conservative_savepoint``) that would
    roll back the *outer* transaction and wipe every row the test seeded;
    with savepoints it only undoes the work staged since the last commit.
    """
    connection = engine.connect()
    transaction = connection.begin()
    session = Session(
        bind=connection,
        autoflush=False,
        expire_on_commit=False,
        join_transaction_mode="create_savepoint",
    )
    try:
        yield session
    finally:
        session.close()
        if transaction.is_active:
            transaction.rollback()
        connection.close()

@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = (
        override_get_db
    )

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(
            get_db,
            None,
        )


@pytest.fixture
def environment() -> EnvironmentInput:
    return EnvironmentInput(
        air_temperature_c=38.0,
        mean_radiant_temperature_c=45.0,
        sky_temperature_c=23.0,
        relative_humidity_percent=40.0,
        wind_speed_m_s=1.5,
        solar_radiation_w_m2=800.0,
        sky_view_factor=0.5,
    )


@pytest.fixture
def person() -> PersonInput:
    return PersonInput(
        met=2.6,
        body_surface_area_m2=1.8,
        initial_core_temperature_c=36.8,
        initial_skin_temperature_c=33.7,
    )


@pytest.fixture
def control_material() -> MaterialInput:
    return MaterialInput(
        name="Control",
        clothing_insulation_clo=0.5,
        solar_reflectance=0.4,
        solar_transmittance=0.0,
        infrared_emissivity=0.8,
        projected_solar_area_factor=0.25,
        absorbed_solar_to_body_fraction=0.35,
    )


@pytest.fixture
def rc_material() -> MaterialInput:
    return MaterialInput(
        name="Radiative Cooling",
        clothing_insulation_clo=0.4,
        solar_reflectance=0.92,
        solar_transmittance=0.0,
        infrared_emissivity=0.95,
        projected_solar_area_factor=0.25,
        absorbed_solar_to_body_fraction=0.35,
    )


@pytest.fixture
def simulation_request(
    environment: EnvironmentInput,
    person: PersonInput,
    control_material: MaterialInput,
    rc_material: MaterialInput,
) -> SimulationRequest:
    return SimulationRequest(
        city="Dubai",
        duration_minutes=120,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        control_material=control_material,
        rc_material=rc_material,
    )

@pytest.fixture
def hourly_weather() -> WeatherTimeSeries:
    """Five hourly points 11:00-15:00 Asia/Dubai; exposure 12:00-14:00."""
    tz = ZoneInfo("Asia/Dubai")
    start = datetime(2023, 7, 15, 12, tzinfo=tz)

    temperatures = [41.8, 43.4, 44.2, 44.9, 44.7]
    humidities = [29.0, 26.0, 25.0, 24.0, 24.0]
    winds = [6.17, 5.11, 4.32, 3.69, 3.62]
    ghis = [807.0, 901.0, 929.0, 892.0, 789.0]

    points = [
        WeatherPoint(
            timestamp=start + timedelta(hours=i - 1),
            air_temperature_c=temperatures[i],
            relative_humidity_percent=humidities[i],
            wind_speed_m_s=winds[i],
            ghi_w_m2=ghis[i],
            direct_radiation_w_m2=ghis[i] * 0.75,
            diffuse_radiation_w_m2=ghis[i] * 0.25,
            dni_w_m2=ghis[i] * 0.8,
        )
        for i in range(5)
    ]

    return WeatherTimeSeries(
        city=CityResponse(
            id="dubai", name="Dubai", country="United Arab Emirates",
            latitude=25.2048, longitude=55.2708, elevation_m=16.0,
            timezone="Asia/Dubai", climate_type="hot_dry",
        ),
        requested_start_time=start,
        requested_end_time=start + timedelta(hours=2),
        points=points,
        source=WeatherSourceMetadata(
            provider="test", dataset="test", model="test",
            latitude=25.2, longitude=55.3, elevation_m=16.0,
            timezone="Asia/Dubai", downloaded_at=start,
            from_cache=True, attribution="test",
        ),
    )
    
@pytest.fixture(autouse=True)
def _clear_surrogate_context_cache():
    from app.services.surrogate.inference import clear_context_cache
    clear_context_cache()
    yield
    clear_context_cache()


@pytest.fixture(autouse=True)
def _isolate_weather_files(monkeypatch, tmp_path):
    """Keep tests from touching committed cache files or the live site registry."""
    from app.core import sites as sites_module
    from app.services import weather as weather_module

    monkeypatch.setattr(weather_module, "CACHE_DIRECTORY", tmp_path / "weather_cache")
    monkeypatch.setattr(settings, "custom_sites_path", tmp_path / "sites" / "custom_sites.json")
    monkeypatch.setattr(sites_module, "_cache", None)
    yield
    monkeypatch.setattr(sites_module, "_cache", None)

```

### File: `backend/tests/core/test_numba_cache_integration.py`
```python
"""Integration test for the Numba compilation cache."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


BACKEND_ROOT = Path(__file__).resolve().parents[2]


def test_numba_writes_cache_files_to_configured_directory(
    tmp_path: Path,
) -> None:
    module_directory = tmp_path / "module"
    module_directory.mkdir()

    target_module = (
        module_directory
        / "cached_kernel.py"
    )

    target_module.write_text(
        "\n".join(
            [
                '"""Temporary Numba integration target."""',
                "",
                "from numba import njit",
                "",
                "",
                "@njit(cache=True)",
                "def add(left: int, right: int) -> int:",
                "    return left + right",
                "",
            ]
        ),
        encoding="utf-8",
    )

    cache_directory = tmp_path / "numba-cache"

    environment = os.environ.copy()
    environment["NUMBA_CACHE_DIR"] = str(
        cache_directory
    )
    environment["NUMBA_DISABLE_JIT"] = "0"

    python_path_entries = [
        str(module_directory),
        str(BACKEND_ROOT),
    ]

    existing_python_path = environment.get(
        "PYTHONPATH"
    )

    if existing_python_path:
        python_path_entries.append(
            existing_python_path
        )

    environment["PYTHONPATH"] = os.pathsep.join(
        python_path_entries
    )

    command = "\n".join(
        [
            "from app.core.runtime import configure_numba_cache",
            "configure_numba_cache()",
            "from cached_kernel import add",
            "assert add(2, 3) == 5",
        ]
    )

    completed = subprocess.run(
        [
            sys.executable,
            "-c",
            command,
        ],
        cwd=BACKEND_ROOT,
        env=environment,
        capture_output=True,
        text=True,
        timeout=180,
        check=False,
    )

    assert completed.returncode == 0, (
        "The Numba subprocess failed.\n"
        f"stdout:\n{completed.stdout}\n"
        f"stderr:\n{completed.stderr}"
    )

    index_files = list(
        cache_directory.rglob("*.nbi")
    )
    object_files = list(
        cache_directory.rglob("*.nbc")
    )

    assert index_files, (
        "Numba did not create an .nbi cache index."
    )
    assert object_files, (
        "Numba did not create an .nbc cache object."
    )
```

### File: `backend/tests/core/test_runtime.py`
```python
"""Tests for process-level runtime configuration."""

from pathlib import Path

from app.core.runtime import configure_numba_cache


def test_uses_configured_cache_directory(
    monkeypatch,
    tmp_path: Path,
) -> None:
    monkeypatch.delenv("NUMBA_CACHE_DIR", raising=False)

    configured_directory = tmp_path / "configured-cache"

    result = configure_numba_cache(configured_directory)

    assert result == configured_directory.resolve()
    assert result.is_dir()
    assert result.exists()
    assert result.as_posix() in (
        Path(result).as_posix(),
    )


def test_environment_variable_takes_precedence(
    monkeypatch,
    tmp_path: Path,
) -> None:
    environment_directory = tmp_path / "environment-cache"
    configured_directory = tmp_path / "configured-cache"

    monkeypatch.setenv(
        "NUMBA_CACHE_DIR",
        str(environment_directory),
    )

    result = configure_numba_cache(configured_directory)

    assert result == environment_directory.resolve()
    assert result.is_dir()


def test_uses_cross_platform_temporary_default(
    monkeypatch,
    tmp_path: Path,
) -> None:
    monkeypatch.delenv("NUMBA_CACHE_DIR", raising=False)

    result = configure_numba_cache(
        temporary_root=tmp_path,
    )

    expected = (
        tmp_path
        / "radiative-cooling-platform"
        / "numba"
    ).resolve()

    assert result == expected
    assert result.is_dir()


def test_creates_missing_parent_directories(
    monkeypatch,
    tmp_path: Path,
) -> None:
    monkeypatch.delenv("NUMBA_CACHE_DIR", raising=False)

    configured_directory = (
        tmp_path
        / "first"
        / "second"
        / "numba"
    )

    assert not configured_directory.exists()

    result = configure_numba_cache(configured_directory)

    assert result.exists()
    assert result.is_dir()
```

### File: `backend/tests/fixtures/dubai_2h/expected_results.json`
```json
{
  "city": "Dubai",
  "control": [
    {
      "core_temperature_c": 36.8,
      "minute": 0.0,
      "skin_temperature_c": 33.7
    },
    {
      "core_temperature_c": 37.3371,
      "minute": 10.0,
      "skin_temperature_c": 36.9878
    },
    {
      "core_temperature_c": 37.8104,
      "minute": 20.0,
      "skin_temperature_c": 37.3227
    },
    {
      "core_temperature_c": 38.2399,
      "minute": 30.0,
      "skin_temperature_c": 37.6983
    },
    {
      "core_temperature_c": 38.6416,
      "minute": 40.0,
      "skin_temperature_c": 38.05
    },
    {
      "core_temperature_c": 39.0174,
      "minute": 50.0,
      "skin_temperature_c": 38.3797
    },
    {
      "core_temperature_c": 39.3695,
      "minute": 60.0,
      "skin_temperature_c": 38.6892
    },
    {
      "core_temperature_c": 39.6985,
      "minute": 70.0,
      "skin_temperature_c": 38.9743
    },
    {
      "core_temperature_c": 40.0044,
      "minute": 80.0,
      "skin_temperature_c": 39.239
    },
    {
      "core_temperature_c": 40.2891,
      "minute": 90.0,
      "skin_temperature_c": 39.4856
    },
    {
      "core_temperature_c": 40.5541,
      "minute": 100.0,
      "skin_temperature_c": 39.7156
    },
    {
      "core_temperature_c": 40.8011,
      "minute": 110.0,
      "skin_temperature_c": 39.9305
    },
    {
      "core_temperature_c": 41.0316,
      "minute": 120.0,
      "skin_temperature_c": 40.1314
    }
  ],
  "duration_minutes": 120,
  "model_version": "0.11.0",
  "parameter_fingerprint": "11af93da5f589d89b6bb51fe23d7ecdae3caf3c8bba0c262b92089ade126795b",
  "parameter_snapshot": {
    "environment_assumptions": {
      "fixed_sky_offset_k": 15.0,
      "ground_albedo": 0.2,
      "ground_emissivity": 0.95,
      "ground_soil_conductance_w_m2k": 15.0,
      "mean_radiant_temperature_method": "air_plus_solar_linear",
      "radiation_time_convention": "instantaneous_linear",
      "sky_offset_base_k": 5.0,
      "sky_offset_humidity_range_k": 10.0,
      "sky_temperature_method": "humidity_offset",
      "sky_view_factor": 0.5,
      "solar_mrt_gain_cap_k": 15.0,
      "solar_mrt_gain_k_per_w_m2": 0.012,
      "wind_speed_scaling_factor": 1.0,
      "zone_view_separation": 0.5
    },
    "model_parameter_set_sha256": "4e08b169ffe11abb73de5a6b130c0cca4a5880cd848c2f6f9f3e42c189ab524c",
    "model_parameter_set_version": "6.0.0",
    "model_parameters": {
      "atmospheric_window_lower_um": 8.0,
      "atmospheric_window_upper_um": 13.0,
      "blood_heat_capacity_per_flow": 1.163,
      "body_specific_heat": 3490.0,
      "brutsaert_coefficient": 1.24,
      "brutsaert_exponent": 0.14285714285714285,
      "clo_to_si": 0.155,
      "clothing_area_factor_slope": 0.15,
      "clothing_vapor_permeation_efficiency": 0.45,
      "core_setpoint_temperature": 36.8,
      "core_skin_conductance_basal": 5.28,
      "diffuse_hemisphere_fraction": 0.5,
      "effective_radiation_area_ratio_sitting": 0.7,
      "effective_radiation_area_ratio_standing": 0.73,
      "emissivity_reference_temperature": 305.0,
      "exhaled_air_temperature": 34.0,
      "fallback_sky_temperature_offset": 15.0,
      "forced_convection_coefficient": 8.3,
      "ground_convection_still_air_coefficient": 2.8,
      "ground_convection_wind_coefficient": 3.0,
      "latent_heat_of_sweat": 0.68,
      "lewis_relation": 16.5,
      "magnus_a": 0.61078,
      "magnus_b": 17.2694,
      "magnus_c": 237.3,
      "maximum_sweat_rate": 500.0,
      "maximum_wettedness_clothed_coefficient": 0.59,
      "maximum_wettedness_clothed_exponent": -0.08,
      "maximum_wettedness_nude_coefficient": 0.38,
      "maximum_wettedness_nude_exponent": -0.29,
      "metabolic_rate_per_met": 58.15,
      "natural_convection_minimum_coefficient": 3.1,
      "respiratory_latent_coefficient": 1.7e-05,
      "respiratory_reference_vapor_pressure": 5867.0,
      "respiratory_sensible_coefficient": 0.0014,
      "second_radiation_constant": 14387.768775,
      "shivering_coefficient": 19.4,
      "skin_blood_flow_basal": 6.3,
      "skin_blood_flow_maximum": 90.0,
      "skin_blood_flow_minimum": 0.5,
      "skin_diffusion_fraction": 0.06,
      "skin_emissivity": 0.95,
      "skin_mass_fraction": 0.1,
      "skin_setpoint_temperature": 33.7,
      "stefan_boltzmann_constant": 5.670374419e-08,
      "sweating_gain_body": 170.0,
      "sweating_skin_signal_scale": 10.7,
      "swinbank_coefficient": 0.0552,
      "vasoconstriction_gain": 0.5,
      "vasodilation_gain": 120.0
    },
    "schema_version": 1
  },
  "radiative_cooling": [
    {
      "core_temperature_c": 36.8,
      "minute": 0.0,
      "skin_temperature_c": 33.7
    },
    {
      "core_temperature_c": 37.2571,
      "minute": 10.0,
      "skin_temperature_c": 36.5487
    },
    {
      "core_temperature_c": 37.5956,
      "minute": 20.0,
      "skin_temperature_c": 36.7592
    },
    {
      "core_temperature_c": 37.8057,
      "minute": 30.0,
      "skin_temperature_c": 36.8502
    },
    {
      "core_temperature_c": 37.9913,
      "minute": 40.0,
      "skin_temperature_c": 37.0136
    },
    {
      "core_temperature_c": 38.1657,
      "minute": 50.0,
      "skin_temperature_c": 37.1679
    },
    {
      "core_temperature_c": 38.3299,
      "minute": 60.0,
      "skin_temperature_c": 37.3138
    },
    {
      "core_temperature_c": 38.4842,
      "minute": 70.0,
      "skin_temperature_c": 37.4487
    },
    {
      "core_temperature_c": 38.6283,
      "minute": 80.0,
      "skin_temperature_c": 37.5746
    },
    {
      "core_temperature_c": 38.7631,
      "minute": 90.0,
      "skin_temperature_c": 37.6928
    },
    {
      "core_temperature_c": 38.8895,
      "minute": 100.0,
      "skin_temperature_c": 37.8041
    },
    {
      "core_temperature_c": 39.0082,
      "minute": 110.0,
      "skin_temperature_c": 37.909
    },
    {
      "core_temperature_c": 39.1199,
      "minute": 120.0,
      "skin_temperature_c": 38.0082
    }
  ],
  "summary": {
    "average_skin_temperature_improvement_c": 1.2876,
    "averaging_method": "time_weighted_trapezoid",
    "final_core_temperature_improvement_c": 1.9117,
    "final_skin_temperature_improvement_c": 2.1232
  },
  "weather": {
    "payload_sha256": "b568200999e8bc079896b86d451e3c82213682d90698ef1f846100fcc863f9d3",
    "point_count": 5,
    "quality": {
      "duplicates_removed": 0,
      "expected_step_seconds": 3600,
      "first_timestamp": "2023-07-15T00:00:00+04:00",
      "gaps": [],
      "last_timestamp": "2023-07-15T23:00:00+04:00",
      "notes": [],
      "point_count": 24,
      "was_sorted": true
    }
  }
}
```

### File: `backend/tests/fixtures/dubai_2h/open_meteo_payload.json`
```json
{"elevation":16.0,"generationtime_ms":0.1323223114013672,"hourly":{"diffuse_radiation":[0.0,0.0,0.0,0.0,0.0,0.0,3.0,55.0,111.0,151.0,175.0,195.0,205.0,208.0,203.0,192.0,196.0,150.0,106.0,42.0,1.0,0.0,0.0,0.0],"direct_normal_irradiance":[0.0,0.0,0.0,0.0,0.0,0.0,0.0,184.1,396.8,539.4,638.7,686.0,716.3,724.2,716.1,683.2,569.0,459.4,318.5,130.9,0.0,0.0,0.0,0.0],"direct_radiation":[0.0,0.0,0.0,0.0,0.0,0.0,0.0,32.0,155.0,319.0,487.0,612.0,696.0,721.0,689.0,597.0,419.0,257.0,113.0,19.0,0.0,0.0,0.0,0.0],"relative_humidity_2m":[42,39,36,33,28,26,25,30,34,32,30,29,26,25,24,24,25,28,36,39,41,42,42,42],"shortwave_radiation":[0.0,0.0,0.0,0.0,0.0,0.0,3.0,87.0,266.0,470.0,662.0,807.0,901.0,929.0,892.0,789.0,615.0,407.0,219.0,61.0,1.0,0.0,0.0,0.0],"temperature_2m":[38.4,38.0,37.5,37.3,37.4,37.6,37.7,37.5,37.9,39.8,41.0,41.8,43.4,44.2,44.9,44.7,44.3,43.1,40.5,39.3,38.4,37.8,37.6,37.3],"time":["2023-07-15T00:00","2023-07-15T01:00","2023-07-15T02:00","2023-07-15T03:00","2023-07-15T04:00","2023-07-15T05:00","2023-07-15T06:00","2023-07-15T07:00","2023-07-15T08:00","2023-07-15T09:00","2023-07-15T10:00","2023-07-15T11:00","2023-07-15T12:00","2023-07-15T13:00","2023-07-15T14:00","2023-07-15T15:00","2023-07-15T16:00","2023-07-15T17:00","2023-07-15T18:00","2023-07-15T19:00","2023-07-15T20:00","2023-07-15T21:00","2023-07-15T22:00","2023-07-15T23:00"],"wind_speed_10m":[3.96,3.97,4.16,4.38,4.92,5.85,6.45,6.38,7.33,7.48,7.01,6.17,5.11,4.32,3.69,3.62,4.02,4.7,4.9,4.02,2.8,2.58,2.5,2.06]},"hourly_units":{"diffuse_radiation":"W/m\u00b2","direct_normal_irradiance":"W/m\u00b2","direct_radiation":"W/m\u00b2","relative_humidity_2m":"%","shortwave_radiation":"W/m\u00b2","temperature_2m":"\u00b0C","time":"iso8601","wind_speed_10m":"m/s"},"latitude":25.0,"longitude":55.25,"timezone":"Asia/Dubai","timezone_abbreviation":"GMT+4","utc_offset_seconds":14400}
```

### File: `backend/tests/fixtures/dubai_2h/request.json`
```json
{
  "city_id": "dubai",
  "start_time_local": "2023-07-15T12:00:00",
  "duration_minutes": 120,
  "output_interval_minutes": 10,
  "person": {
    "met": 2.6,
    "body_surface_area_m2": 1.8,
    "initial_core_temperature_c": 36.8,
    "initial_skin_temperature_c": 33.7
  },
  "control_material": {
    "name": "Control",
    "clothing_insulation_clo": 0.5,
    "solar_reflectance": 0.4,
    "solar_transmittance": 0.0,
    "infrared_emissivity": 0.8,
    "projected_solar_area_factor": 0.25,
    "absorbed_solar_to_body_fraction": 0.35
  },
  "rc_material": {
    "name": "Radiative Cooling",
    "clothing_insulation_clo": 0.4,
    "solar_reflectance": 0.92,
    "solar_transmittance": 0.0,
    "infrared_emissivity": 0.95,
    "projected_solar_area_factor": 0.25,
    "absorbed_solar_to_body_fraction": 0.35
  }
}
```

### File: `backend/tests/fixtures/dubai_2h/request_params.json`
```json
{
  "cell_selection": "land",
  "elevation": 16.0,
  "end_date": "2023-07-15",
  "hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m,shortwave_radiation,direct_radiation,diffuse_radiation,direct_normal_irradiance",
  "latitude": 25.2048,
  "longitude": 55.2708,
  "models": "era5",
  "start_date": "2023-07-15",
  "temperature_unit": "celsius",
  "timezone": "Asia/Dubai",
  "wind_speed_unit": "ms"
}
```

### File: `backend/tests/fixtures/weather/nasa_power_dubai_2023-07-15.json`
```json
{
 "type": "Feature",
 "geometry": {
  "type": "Point",
  "coordinates": [
   55.271,
   25.205,
   20.89
  ]
 },
 "properties": {
  "parameter": {
   "ALLSKY_SFC_LW_DWN": {
    "2023071400": 471.2,
    "2023071401": 478.38,
    "2023071402": 476.3,
    "2023071403": 468.65,
    "2023071404": 474.42,
    "2023071405": 474.67,
    "2023071406": 480.27,
    "2023071407": 472.17,
    "2023071408": 475.52,
    "2023071409": 470.92,
    "2023071410": 471.33,
    "2023071411": 478.9,
    "2023071412": 492.3,
    "2023071413": 475.95,
    "2023071414": 478.25,
    "2023071415": 466.65,
    "2023071416": 464.77,
    "2023071417": 480.83,
    "2023071418": 485.48,
    "2023071419": 482.3,
    "2023071420": 481.55,
    "2023071421": 480.38,
    "2023071422": 465.73,
    "2023071423": 478.12,
    "2023071500": 473.58,
    "2023071501": 482.45,
    "2023071502": 488.05,
    "2023071503": 485.45,
    "2023071504": 482.98,
    "2023071505": 490.08,
    "2023071506": 499.2,
    "2023071507": 491.75,
    "2023071508": 490.2,
    "2023071509": 476.55,
    "2023071510": 484.02,
    "2023071511": 484.9,
    "2023071512": 498.77,
    "2023071513": 484.88,
    "2023071514": 482.2,
    "2023071515": 474.7,
    "2023071516": 474.75,
    "2023071517": 477.33,
    "2023071518": 464.4,
    "2023071519": 463.7,
    "2023071520": 466.27,
    "2023071521": 457.88,
    "2023071522": 473.8,
    "2023071523": 466.25
   },
   "ALLSKY_SFC_SW_DIFF": {
    "2023071400": 0.0,
    "2023071401": 3.26,
    "2023071402": 59.93,
    "2023071403": 171.99,
    "2023071404": 277.23,
    "2023071405": 325.01,
    "2023071406": 376.49,
    "2023071407": 434.37,
    "2023071408": 381.8,
    "2023071409": 380.68,
    "2023071410": 353.46,
    "2023071411": 354.63,
    "2023071412": 270.14,
    "2023071413": 149.77,
    "2023071414": 38.47,
    "2023071415": 0.0,
    "2023071416": 0.0,
    "2023071417": 0.0,
    "2023071418": 0.0,
    "2023071419": 0.0,
    "2023071420": 0.0,
    "2023071421": 0.0,
    "2023071422": 0.0,
    "2023071423": 0.0,
    "2023071500": 0.0,
    "2023071501": 3.69,
    "2023071502": 47.6,
    "2023071503": 143.61,
    "2023071504": 249.38,
    "2023071505": 346.25,
    "2023071506": 473.26,
    "2023071507": 445.02,
    "2023071508": 404.44,
    "2023071509": 344.41,
    "2023071510": 398.45,
    "2023071511": 302.32,
    "2023071512": 215.87,
    "2023071513": 131.68,
    "2023071514": 35.38,
    "2023071515": 0.0,
    "2023071516": 0.0,
    "2023071517": 0.0,
    "2023071518": 0.0,
    "2023071519": 0.0,
    "2023071520": 0.0,
    "2023071521": 0.0,
    "2023071522": 0.0,
    "2023071523": 0.0
   },
   "ALLSKY_SFC_SW_DNI": {
    "2023071400": 0.0,
    "2023071401": 0.0,
    "2023071402": 3.16,
    "2023071403": 34.92,
    "2023071404": 107.48,
    "2023071405": 235.17,
    "2023071406": 316.15,
    "2023071407": 338.3,
    "2023071408": 324.44,
    "2023071409": 332.88,
    "2023071410": 293.85,
    "2023071411": 147.46,
    "2023071412": 48.53,
    "2023071413": 8.37,
    "2023071414": 0.0,
    "2023071415": 0.0,
    "2023071416": 0.0,
    "2023071417": 0.0,
    "2023071418": 0.0,
    "2023071419": 0.0,
    "2023071420": 0.0,
    "2023071421": 0.0,
    "2023071422": 0.0,
    "2023071423": 0.0,
    "2023071500": 0.0,
    "2023071501": 0.0,
    "2023071502": 0.91,
    "2023071503": 14.27,
    "2023071504": 51.61,
    "2023071505": 90.91,
    "2023071506": 159.67,
    "2023071507": 280.24,
    "2023071508": 225.18,
    "2023071509": 311.54,
    "2023071510": 301.13,
    "2023071511": 184.33,
    "2023071512": 66.45,
    "2023071513": 14.98,
    "2023071514": 0.26,
    "2023071515": 0.0,
    "2023071516": 0.0,
    "2023071517": 0.0,
    "2023071518": 0.0,
    "2023071519": 0.0,
    "2023071520": 0.0,
    "2023071521": 0.0,
    "2023071522": 0.0,
    "2023071523": 0.0
   },
   "ALLSKY_SFC_SW_DWN": {
    "2023071400": 0.0,
    "2023071401": 2.85,
    "2023071402": 66.03,
    "2023071403": 202.4,
    "2023071404": 367.55,
    "2023071405": 590.75,
    "2023071406": 746.58,
    "2023071407": 828.03,
    "2023071408": 820.55,
    "2023071409": 770.3,
    "2023071410": 683.03,
    "2023071411": 520.95,
    "2023071412": 331.5,
    "2023071413": 167.52,
    "2023071414": 44.3,
    "2023071415": 0.0,
    "2023071416": 0.0,
    "2023071417": 0.0,
    "2023071418": 0.0,
    "2023071419": 0.0,
    "2023071420": 0.0,
    "2023071421": 0.0,
    "2023071422": 0.0,
    "2023071423": 0.0,
    "2023071500": 0.0,
    "2023071501": 2.6,
    "2023071502": 53.83,
    "2023071503": 164.88,
    "2023071504": 313.05,
    "2023071505": 483.38,
    "2023071506": 673.08,
    "2023071507": 767.88,
    "2023071508": 780.75,
    "2023071509": 708.0,
    "2023071510": 648.3,
    "2023071511": 473.2,
    "2023071512": 298.42,
    "2023071513": 146.35,
    "2023071514": 40.5,
    "2023071515": 0.0,
    "2023071516": 0.0,
    "2023071517": 0.0,
    "2023071518": 0.0,
    "2023071519": 0.0,
    "2023071520": 0.0,
    "2023071521": 0.0,
    "2023071522": 0.0,
    "2023071523": 0.0
   },
   "CLOUD_AMT": {
    "2023071400": 99.59,
    "2023071401": 99.25,
    "2023071402": 98.72,
    "2023071403": 98.65,
    "2023071404": 96.58,
    "2023071405": 54.67,
    "2023071406": 38.78,
    "2023071407": 32.51,
    "2023071408": 33.87,
    "2023071409": 39.36,
    "2023071410": 38.84,
    "2023071411": 69.72,
    "2023071412": 96.2,
    "2023071413": 96.98,
    "2023071414": 97.32,
    "2023071415": 99.36,
    "2023071416": 99.5,
    "2023071417": 99.79,
    "2023071418": 99.76,
    "2023071419": 99.7,
    "2023071420": 99.84,
    "2023071421": 99.84,
    "2023071422": 99.82,
    "2023071423": 98.22,
    "2023071500": 95.69,
    "2023071501": 96.33,
    "2023071502": 97.68,
    "2023071503": 97.62,
    "2023071504": 97.97,
    "2023071505": 97.25,
    "2023071506": 97.64,
    "2023071507": 89.33,
    "2023071508": 59.08,
    "2023071509": 75.16,
    "2023071510": 95.13,
    "2023071511": 92.18,
    "2023071512": 90.94,
    "2023071513": 89.18,
    "2023071514": 87.48,
    "2023071515": 85.79,
    "2023071516": 94.34,
    "2023071517": 91.71,
    "2023071518": 80.75,
    "2023071519": 73.11,
    "2023071520": 71.11,
    "2023071521": 39.18,
    "2023071522": 91.82,
    "2023071523": 70.95
   },
   "RH2M": {
    "2023071400": 73.02,
    "2023071401": 71.4,
    "2023071402": 66.08,
    "2023071403": 56.04,
    "2023071404": 44.71,
    "2023071405": 37.75,
    "2023071406": 36.18,
    "2023071407": 33.95,
    "2023071408": 31.7,
    "2023071409": 28.67,
    "2023071410": 27.44,
    "2023071411": 30.38,
    "2023071412": 32.73,
    "2023071413": 33.03,
    "2023071414": 39.14,
    "2023071415": 48.28,
    "2023071416": 52.56,
    "2023071417": 52.42,
    "2023071418": 51.2,
    "2023071419": 47.85,
    "2023071420": 44.47,
    "2023071421": 41.59,
    "2023071422": 41.34,
    "2023071423": 42.37,
    "2023071500": 44.2,
    "2023071501": 46.64,
    "2023071502": 47.4,
    "2023071503": 47.11,
    "2023071504": 44.38,
    "2023071505": 40.47,
    "2023071506": 38.19,
    "2023071507": 38.21,
    "2023071508": 37.23,
    "2023071509": 36.33,
    "2023071510": 35.54,
    "2023071511": 34.52,
    "2023071512": 35.46,
    "2023071513": 39.2,
    "2023071514": 45.02,
    "2023071515": 49.74,
    "2023071516": 49.55,
    "2023071517": 46.91,
    "2023071518": 44.87,
    "2023071519": 43.74,
    "2023071520": 43.17,
    "2023071521": 44.89,
    "2023071522": 48.49,
    "2023071523": 50.36
   },
   "T2M": {
    "2023071400": 33.56,
    "2023071401": 33.54,
    "2023071402": 34.25,
    "2023071403": 35.66,
    "2023071404": 37.62,
    "2023071405": 39.27,
    "2023071406": 40.39,
    "2023071407": 41.35,
    "2023071408": 42.12,
    "2023071409": 42.81,
    "2023071410": 43.05,
    "2023071411": 42.56,
    "2023071412": 41.95,
    "2023071413": 41.23,
    "2023071414": 39.25,
    "2023071415": 37.49,
    "2023071416": 37.01,
    "2023071417": 37.09,
    "2023071418": 37.06,
    "2023071419": 37.0,
    "2023071420": 36.93,
    "2023071421": 36.73,
    "2023071422": 36.31,
    "2023071423": 35.81,
    "2023071500": 35.21,
    "2023071501": 34.74,
    "2023071502": 34.98,
    "2023071503": 35.71,
    "2023071504": 36.97,
    "2023071505": 38.48,
    "2023071506": 39.87,
    "2023071507": 40.44,
    "2023071508": 40.83,
    "2023071509": 41.0,
    "2023071510": 41.17,
    "2023071511": 40.98,
    "2023071512": 40.3,
    "2023071513": 39.37,
    "2023071514": 38.05,
    "2023071515": 37.01,
    "2023071516": 36.85,
    "2023071517": 36.78,
    "2023071518": 36.58,
    "2023071519": 36.4,
    "2023071520": 36.17,
    "2023071521": 35.85,
    "2023071522": 35.34,
    "2023071523": 34.9
   },
   "TS": {
    "2023071400": 33.2,
    "2023071401": 33.19,
    "2023071402": 34.46,
    "2023071403": 36.62,
    "2023071404": 38.94,
    "2023071405": 40.98,
    "2023071406": 42.84,
    "2023071407": 44.23,
    "2023071408": 45.17,
    "2023071409": 45.65,
    "2023071410": 45.45,
    "2023071411": 44.52,
    "2023071412": 42.91,
    "2023071413": 40.72,
    "2023071414": 38.13,
    "2023071415": 36.68,
    "2023071416": 36.11,
    "2023071417": 35.7,
    "2023071418": 35.42,
    "2023071419": 35.18,
    "2023071420": 35.0,
    "2023071421": 34.81,
    "2023071422": 34.62,
    "2023071423": 34.47,
    "2023071500": 34.15,
    "2023071501": 33.97,
    "2023071502": 34.76,
    "2023071503": 36.23,
    "2023071504": 38.17,
    "2023071505": 40.27,
    "2023071506": 42.27,
    "2023071507": 42.21,
    "2023071508": 42.57,
    "2023071509": 42.35,
    "2023071510": 43.11,
    "2023071511": 41.87,
    "2023071512": 40.78,
    "2023071513": 39.28,
    "2023071514": 37.28,
    "2023071515": 35.96,
    "2023071516": 35.5,
    "2023071517": 35.15,
    "2023071518": 34.82,
    "2023071519": 34.52,
    "2023071520": 34.24,
    "2023071521": 33.94,
    "2023071522": 33.67,
    "2023071523": 33.45
   },
   "WS10M": {
    "2023071400": 3.14,
    "2023071401": 3.59,
    "2023071402": 4.68,
    "2023071403": 5.17,
    "2023071404": 5.69,
    "2023071405": 5.52,
    "2023071406": 4.76,
    "2023071407": 4.2,
    "2023071408": 3.58,
    "2023071409": 2.66,
    "2023071410": 1.64,
    "2023071411": 1.16,
    "2023071412": 1.48,
    "2023071413": 2.56,
    "2023071414": 3.32,
    "2023071415": 3.45,
    "2023071416": 3.19,
    "2023071417": 3.04,
    "2023071418": 3.05,
    "2023071419": 3.3,
    "2023071420": 3.58,
    "2023071421": 3.86,
    "2023071422": 4.31,
    "2023071423": 4.93,
    "2023071500": 5.21,
    "2023071501": 5.38,
    "2023071502": 6.29,
    "2023071503": 7.33,
    "2023071504": 7.25,
    "2023071505": 6.6,
    "2023071506": 5.51,
    "2023071507": 4.3,
    "2023071508": 3.51,
    "2023071509": 3.05,
    "2023071510": 3.09,
    "2023071511": 3.69,
    "2023071512": 4.37,
    "2023071513": 4.61,
    "2023071514": 4.8,
    "2023071515": 4.53,
    "2023071516": 4.26,
    "2023071517": 3.97,
    "2023071518": 3.63,
    "2023071519": 2.87,
    "2023071520": 1.77,
    "2023071521": 1.21,
    "2023071522": 2.11,
    "2023071523": 2.89
   }
  }
 },
 "header": {
  "title": "NASA/POWER Source Native Resolution Hourly Data",
  "api": {
   "version": "v2.10.5",
   "name": "POWER Hourly API"
  },
  "sources": [
   "MERRA2",
   "SYN1DEG",
   "POWER"
  ],
  "fill_value": -999.0,
  "time_standard": "UTC",
  "start": "20230714",
  "end": "20230715"
 },
 "messages": [],
 "parameters": {
  "ALLSKY_SFC_LW_DWN": {
   "units": "Wh/m^2",
   "longname": "All Sky Surface Longwave Downward Irradiance"
  },
  "ALLSKY_SFC_SW_DIFF": {
   "units": "Wh/m^2",
   "longname": "All Sky Surface Shortwave Diffuse Irradiance"
  },
  "ALLSKY_SFC_SW_DNI": {
   "units": "Wh/m^2",
   "longname": "All Sky Surface Shortwave Downward Direct Normal Irradiance"
  },
  "ALLSKY_SFC_SW_DWN": {
   "units": "Wh/m^2",
   "longname": "All Sky Surface Shortwave Downward Irradiance"
  },
  "CLOUD_AMT": {
   "units": "%",
   "longname": "Cloud Amount"
  },
  "RH2M": {
   "units": "%",
   "longname": "Relative Humidity at 2 Meters"
  },
  "T2M": {
   "units": "C",
   "longname": "Temperature at 2 Meters"
  },
  "TS": {
   "units": "C",
   "longname": "Earth Skin Temperature"
  },
  "WS10M": {
   "units": "m/s",
   "longname": "Wind Speed at 10 Meters"
  }
 },
 "times": {
  "data": 0.66,
  "process": 0.03
 }
}
```

### File: `backend/tests/helpers/__init__.py`
```python

```

### File: `backend/tests/helpers/environment.py`
```python
"""Test helpers for environment assumptions (Stage 12, ADR 0009).

* LEGACY / legacy(...): pin the Stage 1 proxy rules on synthetic weather that
  carries no cloud cover or soil temperature.
* with_physical_series(...): add constant cloud cover and soil temperature to a
  synthetic series so the physical default (open_ground_physical) can run.
* make_fake_fetch(...): replacement for get_historical_weather(_range) that
  asserts the right extra variables were requested.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from app.schemas.environment import LEGACY_PRESET, EnvironmentAssumptions, preset_assumptions
from app.schemas.weather import WeatherPoint, WeatherTimeSeries
from app.services.environment_model import required_weather_variables

LEGACY = preset_assumptions(LEGACY_PRESET)
PHYSICAL = EnvironmentAssumptions()
PHYSICAL_EXTRAS = required_weather_variables(PHYSICAL)

SYNTHETIC_CLOUD_COVER_PERCENT = 20.0
SYNTHETIC_SOIL_TEMPERATURE_C = 38.0


def legacy(**overrides: Any) -> EnvironmentAssumptions:
    """LEGACY with overrides, validated (model_copy(update=) would not validate)."""
    return EnvironmentAssumptions(**{**LEGACY.model_dump(), **overrides})


def physical(**overrides: Any) -> EnvironmentAssumptions:
    return EnvironmentAssumptions(**{**PHYSICAL.model_dump(), **overrides})


def with_physical_variables(
    points: Sequence[WeatherPoint],
    *,
    cloud_cover_percent: float = SYNTHETIC_CLOUD_COVER_PERCENT,
    soil_temperature_c: float = SYNTHETIC_SOIL_TEMPERATURE_C,
) -> list[WeatherPoint]:
    return [
        p.model_copy(update={
            "cloud_cover_percent": cloud_cover_percent,
            "soil_temperature_c": soil_temperature_c,
        })
        for p in points
    ]


def with_physical_series(weather: WeatherTimeSeries, **kwargs: Any) -> WeatherTimeSeries:
    return weather.model_copy(update={"points": with_physical_variables(weather.points, **kwargs)})


def make_fake_fetch(weather: WeatherTimeSeries, assumptions: EnvironmentAssumptions):
    """Async stand-in for get_historical_weather / get_historical_weather_range."""
    expected = tuple(required_weather_variables(assumptions))

    async def fake(*args: Any, extra_variables: Sequence[str] = (), **kwargs: Any) -> WeatherTimeSeries:
        assert tuple(extra_variables) == expected, (tuple(extra_variables), expected)
        return with_physical_series(weather) if extra_variables else weather

    return fake
```

### File: `backend/tests/test_activity.py`
```python
import numpy as np
import pytest

from app.schemas.activity import ACTIVITY_PRESETS
from app.schemas.simulation import PersonInput
from app.services.two_node import calculate_fluxes, relative_air_speed_m_s, simulate_material


@pytest.mark.unit
@pytest.mark.parametrize("wind", [0.0, 0.37, 1.5, 6.17])
def test_zero_walking_returns_wind_exactly(wind):
    assert relative_air_speed_m_s(wind, 0.0) == wind


@pytest.mark.unit
def test_relative_speed_is_rms_over_walking_direction():
    wind, walk = 2.0, 1.2
    angle = np.linspace(0.0, 2.0 * np.pi, 200_000, endpoint=False)
    rms = np.sqrt(np.mean((wind - walk * np.cos(angle)) ** 2 + (walk * np.sin(angle)) ** 2))
    assert relative_air_speed_m_s(wind, walk) == pytest.approx(rms, rel=1e-6)


@pytest.mark.unit
def test_walking_in_still_air_raises_evaporative_capacity(environment, person, control_material):
    still = environment.model_copy(update={"wind_speed_m_s": 0.0})
    standing = calculate_fluxes(36.8, 33.7, still, person, control_material)
    walking = calculate_fluxes(36.8, 33.7, still, person.model_copy(update={"walking_speed_m_s": 1.11}), control_material)
    assert walking.maximum_evaporation > standing.maximum_evaporation


@pytest.mark.unit
def test_walking_is_recorded(environment, person, control_material):
    result = simulate_material(30, 5, environment, person.model_copy(update={"walking_speed_m_s": 1.0}), control_material)
    assert result.body.walking_speed_m_s == 1.0
    assert any("walking" in note for note in result.assumptions_applied)


@pytest.mark.unit
def test_presets_are_valid_person_inputs():
    for preset in ACTIVITY_PRESETS.values():
        PersonInput(met=preset.met, walking_speed_m_s=preset.walking_speed_m_s)
```

### File: `backend/tests/test_api.py`
```python
import pytest


@pytest.mark.integration
def test_health_endpoint(client):
    response = client.get("/api/v1/health")

    assert response.status_code == 200

    body = response.json()

    assert body["status"] == "healthy"
    assert body["service"] == (
        "radiative-cooling-api"
    )


@pytest.mark.integration
def test_simulation_endpoint(
    client,
    simulation_request,
):
    response = client.post(
        "/api/v1/simulations/run",
        json=simulation_request.model_dump(),
    )

    assert response.status_code == 200

    body = response.json()

    assert body["city"] == "Dubai"
    assert "control" in body
    assert "radiative_cooling" in body
    assert "summary" in body

    assert len(
        body["control"]["time_series"]
    ) == 121

    assert (
        body["control"]["diagnostics"]
        ["normalized_residual_percent"]
        < 1.0
    )


@pytest.mark.integration
def test_invalid_material_is_rejected(
    client,
    simulation_request,
):
    payload = simulation_request.model_dump()

    payload["rc_material"][
        "solar_reflectance"
    ] = 0.8

    payload["rc_material"][
        "solar_transmittance"
    ] = 0.4

    response = client.post(
        "/api/v1/simulations/run",
        json=payload,
    )

    assert response.status_code == 422


@pytest.mark.integration
def test_identical_material_api_improvement_is_zero(
    client,
    simulation_request,
):
    payload = simulation_request.model_dump()

    payload["rc_material"] = payload[
        "control_material"
    ].copy()

    response = client.post(
        "/api/v1/simulations/run",
        json=payload,
    )

    assert response.status_code == 200

    summary = response.json()["summary"]

    assert abs(
        summary[
            "final_skin_temperature_improvement_c"
        ]
    ) < 1e-6

    assert abs(
        summary[
            "final_core_temperature_improvement_c"
        ]
    ) < 1e-6
```

### File: `backend/tests/test_batch_comparison.py`
```python
from types import SimpleNamespace

import pytest

from app.core.time import utc_now
from app.services.batch_comparison import ComparisonError, compare_batches, comparison_csv
from tests.test_stage_8_observability import make_request_json


def city(city_id, skin, status="completed"):
    return SimpleNamespace(
        city_id=city_id, city_name=city_id.title(), country="X", status=status,
        climate_adaptation_rate_percent=50.0, exposure_coverage_percent=80.0,
        annual_average_skin_improvement_c=skin, annual_average_core_improvement_c=0.3,
        skin_improvement_p90_c=skin + 0.5,
        analytics_json={"heat_stress": {"skin_excess_degree_hours_avoided": skin * 10,
                                        "core_excess_degree_hours_avoided": 0.1, "rc_core_exceedance_days": 3},
                        "data_quality": {"checkpoint_provenance": {"model_version": "0.11.0"}}},
    )


def batch(batch_id, cities, environment=None):
    request = make_request_json("dubai")
    if environment:
        request["environment_assumptions"] = {**request["environment_assumptions"], **environment}
    return SimpleNamespace(id=batch_id, status="completed", created_at=utc_now(),
                           request_json=request, city_results=cities)


NAMES = ("a", "b", "c", "d")


@pytest.mark.unit
def test_deltas_rank_agreement_and_request_differences():
    a = batch("A", [city(n, 1.0 + i) for i, n in enumerate(NAMES)])
    b = batch("B", [city(n, 1.1 * (1.0 + i)) for i, n in enumerate(NAMES)],
              environment={"mean_radiant_temperature_method": "air_plus_solar_linear"})
    result = compare_batches([a, b])

    row = next(r for r in result.rows if r.city_id == "d" and r.metric == "annual_average_skin_improvement_c")
    assert row.values == [4.0, pytest.approx(4.4)]
    assert row.deltas[1] == pytest.approx(0.4)
    rank = next(r for r in result.rank_agreement if r.metric == "annual_average_skin_improvement_c")
    assert rank.spearman == pytest.approx(1.0)
    assert any(d.field == "environment_assumptions.mean_radiant_temperature_method"
               for d in result.request_differences)
    assert "a,A,X,climate_adaptation_rate_percent" in comparison_csv(result).replace("\r", "")


@pytest.mark.unit
def test_failed_city_is_excluded_and_reported():
    a = batch("A", [city(n, 1.0) for n in NAMES])
    b = batch("B", [city(n, 1.0, status="failed" if n == "d" else "completed") for n in NAMES])
    result = compare_batches([a, b], baseline_id="B")
    assert result.common_city_ids == ["a", "b", "c"]
    assert result.missing_city_ids == {"A": [], "B": ["d"]}
    assert result.baseline_batch_id == "B"


@pytest.mark.unit
def test_invalid_comparisons_are_rejected():
    a = batch("A", [city("a", 1.0)])
    with pytest.raises(ComparisonError):
        compare_batches([a])
    with pytest.raises(ComparisonError):
        compare_batches([a, batch("B", [])], baseline_id="Z")
```

### File: `backend/tests/test_batch_single_consistency.py`
```python
"""Stage 0: the annual pipeline and a single weather run must agree on the
same exposure window (same weather slice, same materials, same summary)."""

from datetime import datetime, timedelta

import pytest

from app.core.cities import get_city
from app.schemas.simulation import WeatherSimulationRequest
from app.services import climate_adaptation
from app.services.climate_adaptation import analyze_city_climate_adaptation
from app.services.weather import slice_weather_time_series
from app.services.weather_simulation import execute_weather_simulation_with_weather
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider, make_request
from app.services.environment_model import required_weather_variables
from tests.helpers.environment import PHYSICAL

@pytest.mark.integration
@pytest.mark.asyncio
async def test_batch_sample_matches_single_run(monkeypatch, person, control_material, rc_material):
    provider = SyntheticWeatherProvider()
    monkeypatch.setattr(climate_adaptation, "get_historical_weather_range", provider)

    request = make_request(
        person, control_material, rc_material, environment_assumptions=PHYSICAL
    ).model_copy(update={"start_month": 7, "end_month": 7})
    annual = await analyze_city_climate_adaptation(city_id="dubai", request=request)
    sample = annual["monthly_results"][0]["samples"][0]
    assert provider.extra_variables_seen == [required_weather_variables(PHYSICAL)]
    assert sample["mean_sky_temperature_c"] is not None
    start = datetime.fromisoformat(sample["sample_date_local"]).replace(tzinfo=None)

    city = get_city("dubai")
    month_weather = await provider(
        city=city,
        start_time_local=datetime(2023, 7, 1),
        end_time_local=datetime(2023, 8, 1) + timedelta(
            hours=request.local_start_hour, minutes=request.duration_minutes
        ),
        padding_hours=1,
        require_window_coverage=False,
        extra_variables=required_weather_variables(request.environment_assumptions),
    )
    sliced = slice_weather_time_series(
        weather=month_weather, start_time_local=start,
        duration_minutes=request.duration_minutes, padding_hours=1,
    )
    single = execute_weather_simulation_with_weather(
        request=WeatherSimulationRequest(
            city_id="dubai", start_time_local=start,
            duration_minutes=request.duration_minutes,
            output_interval_minutes=request.output_interval_minutes,
            person=person, control_material=control_material, rc_material=rc_material,
            environment_assumptions=request.environment_assumptions,
        ),
        weather=sliced, city_name="Dubai",
    )

    assert sample["average_skin_improvement_c"] == pytest.approx(
        single.summary.average_skin_temperature_improvement_c, abs=1e-4
    )
    assert sample["final_skin_improvement_c"] == pytest.approx(
        single.summary.final_skin_temperature_improvement_c, abs=1e-4
    )
```

### File: `backend/tests/test_body.py`
```python
import pytest

from app.schemas.simulation import PersonInput
from app.services.body import body_heat_capacities


@pytest.mark.unit
def test_default_person_reproduces_gagge_lumped_value():
    capacities = body_heat_capacities(PersonInput())

    # 3490 * 70 / 1.8 = 135 722 J/(m^2 K); alpha = 0.1
    assert capacities.total_j_m2k == pytest.approx(135_722.2, abs=0.5)
    assert capacities.skin_j_m2k == pytest.approx(13_572.2, abs=0.5)
    assert capacities.core_j_m2k == pytest.approx(122_150.0, abs=0.5)


@pytest.mark.unit
def test_heavier_person_has_larger_capacity_per_area():
    light = body_heat_capacities(PersonInput(body_mass_kg=55.0))
    heavy = body_heat_capacities(PersonInput(body_mass_kg=95.0))

    assert heavy.total_j_m2k > light.total_j_m2k


@pytest.mark.unit
def test_larger_surface_area_lowers_capacity_per_area():
    small = body_heat_capacities(PersonInput(body_surface_area_m2=1.6))
    large = body_heat_capacities(PersonInput(body_surface_area_m2=2.2))

    assert large.total_j_m2k < small.total_j_m2k
```

### File: `backend/tests/test_cities.py`
```python
import pytest

from app.core.cities import (
    CITIES,
    get_city,
)


@pytest.mark.unit
def test_get_city_returns_supported_city():
    city = get_city("dubai")

    assert city.id == "dubai"
    assert city.name == "Dubai"
    assert city.country == (
        "United Arab Emirates"
    )
    assert city.timezone == "Asia/Dubai"


@pytest.mark.unit
def test_get_city_normalizes_case_and_spaces():
    city = get_city("  DuBaI  ")

    assert city is CITIES["dubai"]


@pytest.mark.unit
@pytest.mark.parametrize(
    "city_id",
    [
        "dubai",
        "guangzhou",
        "lhasa",
    ],
)
def test_all_configured_cities_can_be_loaded(
    city_id,
):
    city = get_city(city_id)

    assert city.id == city_id
    assert city.latitude != 0
    assert city.longitude != 0
    assert city.timezone


@pytest.mark.unit
def test_get_city_rejects_unknown_city():
    with pytest.raises(
        ValueError,
        match="City not supported",
    ):
        get_city("hong-kong")


@pytest.mark.unit
def test_unknown_city_error_lists_supported_cities():
    with pytest.raises(ValueError) as error:
        get_city("unknown")

    message = str(error.value)

    assert "dubai" in message
    assert "guangzhou" in message
    assert "lhasa" in message
```

### File: `backend/tests/test_climate_adaptation.py`
```python
from app.schemas.global_batch import (
    GlobalBatchCreate,
)
from app.schemas.simulation import (
    MaterialInput,
    PersonInput,
)


def make_batch_request():
    return GlobalBatchCreate(
        city_ids=[
            "dubai",
            "guangzhou",
        ],
        year=2023,
        start_month=1,
        end_month=3,
        representative_day=15,
        local_start_hour=12,
        duration_minutes=120,
        output_interval_minutes=10,
        minimum_skin_improvement_c=0.2,
        person=PersonInput(
            met=2.0,
            body_surface_area_m2=1.8,
            initial_core_temperature_c=36.8,
            initial_skin_temperature_c=33.7,
        ),
        control_material=MaterialInput(
            name="Control",
            clothing_insulation_clo=0.5,
            solar_reflectance=0.3,
            solar_transmittance=0,
            infrared_emissivity=0.9,
            projected_solar_area_factor=0.25,
            absorbed_solar_to_body_fraction=0.35,
        ),
        rc_material=MaterialInput(
            name="RC",
            clothing_insulation_clo=0.4,
            solar_reflectance=0.92,
            solar_transmittance=0,
            infrared_emissivity=0.95,
            projected_solar_area_factor=0.25,
            absorbed_solar_to_body_fraction=0.35,
        ),
    )


def test_global_batch_month_range():
    request = make_batch_request()

    assert request.start_month == 1
    assert request.end_month == 3
    assert len(request.city_ids) == 2


def test_global_batch_rejects_duplicate_cities():
    request = make_batch_request().model_dump()
    request["city_ids"] = [
        "dubai",
        "dubai",
    ]

    try:
        GlobalBatchCreate.model_validate(
            request
        )
        assert False
    except ValueError as error:
        assert "duplicate" in str(error)
```

### File: `backend/tests/test_climate_scenarios.py`
```python
import pytest

from app.schemas.simulation import EnvironmentInput
from app.services.two_node import simulate_material


@pytest.mark.unit
@pytest.mark.parametrize(
    (
        "name",
        "air_temperature",
        "humidity",
        "wind_speed",
        "solar_radiation",
    ),
    [
        (
            "hot_dry",
            42.0,
            20.0,
            2.0,
            900.0,
        ),
        (
            "hot_humid",
            34.0,
            85.0,
            1.0,
            700.0,
        ),
        (
            "high_altitude_solar",
            24.0,
            25.0,
            2.5,
            1000.0,
        ),
        (
            "night",
            30.0,
            60.0,
            0.5,
            0.0,
        ),
    ],
)
def test_typical_climate_scenarios_run_successfully(
    name,
    air_temperature,
    humidity,
    wind_speed,
    solar_radiation,
    person,
    rc_material,
):
    environment = EnvironmentInput(
        air_temperature_c=air_temperature,
        mean_radiant_temperature_c=(
            air_temperature + 5.0
        ),
        sky_temperature_c=(
            air_temperature - 12.0
        ),
        relative_humidity_percent=humidity,
        wind_speed_m_s=wind_speed,
        solar_radiation_w_m2=solar_radiation,
        sky_view_factor=0.5,
    )

    result = simulate_material(
        duration_minutes=120,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=rc_material,
    )

    assert len(result.time_series) == 121

    assert (
        result.diagnostics
        .normalized_residual_percent
        < 1.0
    ), f"{name} Excessive energy residual"
```

### File: `backend/tests/test_clothing.py`
```python
import pytest
from pydantic import ValidationError

from app.schemas.simulation import MaterialInput
from app.services.clothing import (
    derive_evaporative_resistance_m2pa_w,
    maximum_evaporation_w_m2,
    resolve_clothing,
)
from app.services.two_node import calculate_fluxes, simulate_material


@pytest.mark.unit
def test_derived_evaporative_resistance_matches_formula():
    # 0.155 * 0.5 / (16.5 * 0.45) * 1000
    assert derive_evaporative_resistance_m2pa_w(0.5) == pytest.approx(10.4377, abs=1e-3)


@pytest.mark.unit
def test_none_resistance_is_derived_and_flagged(control_material):
    clothing = resolve_clothing(control_material)

    assert clothing.evaporative_resistance_source == "derived_from_clo"
    assert clothing.evaporative_resistance_m2pa_w == pytest.approx(
        derive_evaporative_resistance_m2pa_w(control_material.clothing_insulation_clo)
    )


@pytest.mark.unit
def test_explicit_resistance_overrides_derivation(control_material):
    material = control_material.model_copy(update={"evaporative_resistance_m2pa_w": 30.0})
    clothing = resolve_clothing(material)

    assert clothing.evaporative_resistance_source == "material_input"
    assert clothing.evaporative_resistance_m2pa_w == pytest.approx(30.0)


@pytest.mark.unit
def test_higher_resistance_lowers_maximum_evaporation(control_material):
    low = resolve_clothing(control_material.model_copy(update={"evaporative_resistance_m2pa_w": 5.0}))
    high = resolve_clothing(control_material.model_copy(update={"evaporative_resistance_m2pa_w": 50.0}))

    e_low = maximum_evaporation_w_m2(low, 10.0, 5.6, 2.0)
    e_high = maximum_evaporation_w_m2(high, 10.0, 5.6, 2.0)

    assert e_high < e_low
    assert e_high > 0.0


@pytest.mark.unit
def test_explicit_derived_value_reproduces_none_result(environment, person, control_material):
    derived = derive_evaporative_resistance_m2pa_w(control_material.clothing_insulation_clo)
    explicit = control_material.model_copy(update={"evaporative_resistance_m2pa_w": derived})

    a = simulate_material(60, 1, environment, person, control_material)
    b = simulate_material(60, 1, environment, person, explicit)

    assert a.final_skin_temperature_c == pytest.approx(b.final_skin_temperature_c, abs=1e-8)
    assert a.clothing.evaporative_resistance_source == "derived_from_clo"
    assert b.clothing.evaporative_resistance_source == "material_input"

    # Stage 3: f_cl and the ADR 0003 solar note are always reported; only the
    # Re,cl derivation note must disappear when the value is supplied.
    assert any("evaporative_resistance" in note for note in a.assumptions_applied)
    assert not any("evaporative_resistance" in note for note in b.assumptions_applied)




@pytest.mark.unit
def test_impermeable_garment_ends_warmer(environment, person, control_material):
    permeable = control_material.model_copy(update={"evaporative_resistance_m2pa_w": 5.0})
    impermeable = control_material.model_copy(update={"evaporative_resistance_m2pa_w": 200.0})

    warm = simulate_material(120, 1, environment, person, impermeable)
    cool = simulate_material(120, 1, environment, person, permeable)

    assert warm.final_skin_temperature_c > cool.final_skin_temperature_c
    assert warm.time_series[-1].skin_wettedness >= cool.time_series[-1].skin_wettedness


@pytest.mark.unit
def test_infrared_transmittance_amplifies_longwave_exchange(
    environment, person, control_material
):
    opaque = control_material.model_copy(update={"infrared_emissivity": 0.5})
    transparent = opaque.model_copy(update={"infrared_transmittance": 0.4})

    # Cold radiant surroundings: the body loses heat; transmittance increases
    # the loss (more positive under the "positive = loss" convention).
    cold = environment.model_copy(
        update={"mean_radiant_temperature_c": 15.0, "sky_temperature_c": 0.0}
    )
    opaque_cold = calculate_fluxes(36.8, 33.7, cold, person, opaque)
    transparent_cold = calculate_fluxes(36.8, 33.7, cold, person, transparent)
    assert opaque_cold.longwave_radiation > 0
    assert transparent_cold.longwave_radiation > opaque_cold.longwave_radiation

    # Hot radiant surroundings well above any clothing surface temperature:
    # the body gains heat; transmittance increases the gain (more negative).
    hot = environment.model_copy(
        update={"mean_radiant_temperature_c": 60.0, "sky_temperature_c": 60.0}
    )
    opaque_hot = calculate_fluxes(36.8, 33.7, hot, person, opaque)
    transparent_hot = calculate_fluxes(36.8, 33.7, hot, person, transparent)
    assert opaque_hot.longwave_radiation < 0
    assert transparent_hot.longwave_radiation < opaque_hot.longwave_radiation

@pytest.mark.unit
def test_area_factor_is_derived_and_flagged(control_material):
    clothing = resolve_clothing(control_material)

    assert clothing.area_factor_source == "derived_from_clo"
    assert clothing.area_factor == pytest.approx(1.0 + 0.15 * 0.5)

@pytest.mark.unit
def test_explicit_area_factor_overrides_derivation(control_material):
    material = control_material.model_copy(update={"clothing_area_factor": 1.4})
    clothing = resolve_clothing(material)

    assert clothing.area_factor_source == "material_input"
    assert clothing.area_factor == pytest.approx(1.4)

@pytest.mark.unit
def test_clothing_surface_balance_is_consistent(environment, person, control_material):
    """Conduction through the textile plus absorbed solar equals what leaves
    the outer surface (ADR 0003 + ADR 0005)."""
    clothing = resolve_clothing(control_material)
    fluxes = calculate_fluxes(36.8, 33.7, environment, person, control_material, clothing)

    conduction = (33.7 - fluxes.clothing_surface_temperature_c) / clothing.dry_resistance_m2k_w
    surface_losses = fluxes.convection + fluxes.longwave_radiation - fluxes.longwave_transmitted

    assert conduction + fluxes.solar_absorbed_by_textile == pytest.approx(
        surface_losses, abs=1e-3
    )

@pytest.mark.unit
def test_nude_surface_temperature_equals_skin(environment, person, control_material):
    nude = control_material.model_copy(update={"clothing_insulation_clo": 0.0})
    fluxes = calculate_fluxes(36.8, 33.7, environment, person, nude)

    assert fluxes.clothing_surface_temperature_c == pytest.approx(33.7)
    
    
@pytest.mark.unit
def test_emissivity_plus_transmittance_above_one_is_rejected():
    with pytest.raises(ValidationError, match="infrared_emissivity"):
        MaterialInput(name="bad", infrared_emissivity=0.8, infrared_transmittance=0.3)


@pytest.mark.unit
def test_unknown_parameter_source_key_is_rejected():
    with pytest.raises(ValidationError, match="unknown material fields"):
        MaterialInput(name="bad", parameter_sources={"not_a_field": {"source_type": "measured"}})
```

### File: `backend/tests/test_cors.py`
```python
"""Tests for centralized CORS configuration."""

import pytest
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.testclient import TestClient

from app.core.cors import add_cors_middleware


ALLOWED_ORIGIN = "http://localhost:3000"
DISALLOWED_ORIGIN = "https://untrusted.example.com"


def create_test_application() -> FastAPI:
    application = FastAPI()

    @application.get("/health")
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    add_cors_middleware(
        application,
        origins=[ALLOWED_ORIGIN],
        methods=["GET", "POST", "OPTIONS"],
        headers=["Authorization", "Content-Type"],
        expose_headers=["Content-Disposition"],
        allow_credentials=True,
    )

    return application


def test_allows_configured_origin() -> None:
    client = TestClient(create_test_application())

    response = client.get(
        "/health",
        headers={"Origin": ALLOWED_ORIGIN},
    )

    assert response.status_code == 200
    assert (
        response.headers["access-control-allow-origin"]
        == ALLOWED_ORIGIN
    )
    assert (
        response.headers["access-control-allow-credentials"]
        == "true"
    )


def test_allows_configured_preflight_request() -> None:
    client = TestClient(create_test_application())

    response = client.options(
        "/health",
        headers={
            "Origin": ALLOWED_ORIGIN,
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "Authorization",
        },
    )

    assert response.status_code == 200
    assert (
        response.headers["access-control-allow-origin"]
        == ALLOWED_ORIGIN
    )


def test_rejects_unknown_preflight_origin() -> None:
    client = TestClient(create_test_application())

    response = client.options(
        "/health",
        headers={
            "Origin": DISALLOWED_ORIGIN,
            "Access-Control-Request-Method": "GET",
        },
    )

    assert response.status_code == 400
    assert "access-control-allow-origin" not in response.headers


def test_rejects_duplicate_cors_registration() -> None:
    application = create_test_application()

    with pytest.raises(
        RuntimeError,
        match="CORS middleware has already been registered",
    ):
        add_cors_middleware(
            application,
            origins=[ALLOWED_ORIGIN],
            methods=["GET"],
            headers=["Authorization"],
            expose_headers=[],
            allow_credentials=True,
        )


def test_main_application_registers_cors_once() -> None:
    from app.main import app

    cors_middleware = [
        middleware
        for middleware in app.user_middleware
        if getattr(middleware, "cls", None) is CORSMiddleware
    ]

    assert len(cors_middleware) == 1
```

### File: `backend/tests/test_daily_maximum.py`
```python
from datetime import datetime, timedelta, timezone

import pytest

from app.schemas.global_batch import DailyAdaptationResult
from app.services.climate_analytics import detect_heatwave_events
from app.services.exposure_statistics import (
    compute_daily_maximum_air_temperature,
    compute_exposure_window_statistics,
)
from app.services.weather import slice_weather_time_series
from tests.test_exposure_statistics import make_day_weather


@pytest.mark.unit
def test_daily_maximum_differs_from_exposure_window_maximum():
    weather = make_day_weather()  # T = 20 + 0.1 i^2 rises all day, exposure 12:00-14:00

    sliced = slice_weather_time_series(
        weather=weather, start_time_local=datetime(2023, 7, 1, 12), duration_minutes=120
    )
    window_max = compute_exposure_window_statistics(sliced).maximum_air_temperature_c
    daily_max = compute_daily_maximum_air_temperature(
        weather, local_date=datetime(2023, 7, 1).date(), timezone_name="UTC"
    )

    assert window_max == pytest.approx(39.6)
    assert daily_max is None  # series ends 23:00, does not bracket 24:00 -> refuse partial day


@pytest.mark.unit
def test_daily_maximum_requires_full_day_coverage():
    weather = make_day_weather()
    extended = weather.model_copy(update={"points": weather.points + [
        weather.points[-1].model_copy(update={
            "timestamp": weather.points[-1].timestamp + timedelta(hours=1),
            "air_temperature_c": 10.0,
        })
    ]})
    daily_max = compute_daily_maximum_air_temperature(
        extended, local_date=datetime(2023, 7, 1).date(), timezone_name="UTC"
    )
    assert daily_max == pytest.approx(20.0 + 0.1 * 23 * 23)


def make_sample(day, exposure_max, daily_max):
    return DailyAdaptationResult(
        sample_date_local=datetime(2025, 7, day, 12), weight_days=1,
        mean_air_temperature_c=exposure_max - 3, maximum_air_temperature_c=exposure_max,
        daily_maximum_air_temperature_c=daily_max,
        mean_solar_radiation_w_m2=500, maximum_solar_radiation_w_m2=800,
        exposure_eligible=True, beneficial=True,
        average_skin_improvement_c=0.5, final_skin_improvement_c=0.5,
        average_core_improvement_c=0.1, maximum_skin_improvement_c=0.6,
        weather_from_cache=True,
    )


@pytest.mark.unit
def test_heatwave_uses_daily_maximum_not_exposure_window():
    # Cool noon window every day, but afternoons above 35 C for three days.
    samples = [make_sample(d, exposure_max=33.0, daily_max=37.0) for d in (1, 2, 3)]
    events = detect_heatwave_events(samples=samples, temperature_threshold_c=35, minimum_consecutive_days=3)
    assert len(events) == 1
    assert events[0].peak_air_temperature_c == 37.0


@pytest.mark.unit
def test_heatwave_refuses_samples_without_daily_maximum():
    samples = [make_sample(d, exposure_max=38.0, daily_max=None) for d in (1, 2, 3)]
    with pytest.raises(ValueError, match="daily_maximum_air_temperature_c"):
        detect_heatwave_events(samples=samples, temperature_threshold_c=35, minimum_consecutive_days=3)
```

### File: `backend/tests/test_environment_model.py`
```python
import pytest

from app.schemas.environment import EnvironmentAssumptions
from app.services.environment_model import derive_environment
from tests.helpers.environment import LEGACY, legacy


@pytest.mark.unit
def test_legacy_preset_reproduces_stage_1_formulas():
    env = derive_environment(
        air_temperature_c=40.0, relative_humidity_percent=30.0,
        wind_speed_m_s=3.0, ghi_w_m2=800.0, assumptions=LEGACY,
    )

    assert env.mean_radiant_temperature_c == pytest.approx(40.0 + 0.012 * 800.0)
    assert env.sky_temperature_c == pytest.approx(40.0 - (5.0 + 10.0 * 0.7))
    assert env.sky_view_factor == 0.5
    assert env.wind_speed_m_s == pytest.approx(3.0)


@pytest.mark.unit
def test_swinbank_clear_sky():
    env = derive_environment(
        air_temperature_c=30.0, relative_humidity_percent=50.0, wind_speed_m_s=1.0,
        ghi_w_m2=0.0, assumptions=legacy(sky_temperature_method="swinbank"),
    )
    # 0.0552 * 303.15^1.5 - 273.15
    assert env.sky_temperature_c == pytest.approx(18.2, abs=0.1)


@pytest.mark.unit
def test_wind_scaling_and_negative_inputs_are_clamped():
    env = derive_environment(
        air_temperature_c=30.0, relative_humidity_percent=120.0, wind_speed_m_s=-1.0,
        ghi_w_m2=-50.0, assumptions=legacy(wind_speed_scaling_factor=0.67),
    )
    assert env.wind_speed_m_s == 0.0
    assert env.solar_radiation_w_m2 == 0.0
    assert env.relative_humidity_percent == 100.0


@pytest.mark.unit
def test_describe_mentions_every_active_rule():
    lines = EnvironmentAssumptions(sky_temperature_method="fixed_offset").describe()
    text = " ".join(lines)
    assert "T_sky = T_air - 15.0 K" in text
    assert "Sky view factor = 0.5" in text
```

### File: `backend/tests/test_exposure_statistics.py`
```python
from datetime import datetime, timedelta, timezone

import pytest

from app.schemas.weather import (
    CityResponse,
    WeatherPoint,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)
from app.services.exposure_statistics import (
    compute_exposure_window_statistics,
    time_weighted_mean,
)
from app.services.weather import slice_weather_time_series


def make_day_weather() -> WeatherTimeSeries:
    """24 hourly points with a non-linear temperature profile so that padded
    and un-padded averages differ."""
    start = datetime(2023, 7, 1, 0, tzinfo=timezone.utc)

    points = [
        WeatherPoint(
            timestamp=start + timedelta(hours=i),
            air_temperature_c=20.0 + 0.1 * i * i,
            relative_humidity_percent=50.0,
            wind_speed_m_s=2.0,
            ghi_w_m2=float(50 * i),
            direct_radiation_w_m2=0.0,
            diffuse_radiation_w_m2=0.0,
            dni_w_m2=0.0,
        )
        for i in range(24)
    ]

    city = CityResponse(
        id="test", name="Test", country="Test",
        latitude=0, longitude=0, elevation_m=0,
        timezone="UTC", climate_type="test",
    )

    return WeatherTimeSeries(
        city=city,
        requested_start_time=start,
        requested_end_time=start + timedelta(hours=23),
        points=points,
        source=WeatherSourceMetadata(
            provider="test", dataset="test", model="test",
            latitude=0, longitude=0, elevation_m=0, timezone="UTC",
            downloaded_at=start, from_cache=True, attribution="test",
        ),
    )


@pytest.mark.unit
def test_time_weighted_mean_matches_trapezoid():
    assert time_weighted_mean([0, 1, 2], [0, 2, 4]) == pytest.approx(2.0)
    assert time_weighted_mean([0, 1, 3], [0, 0, 6]) == pytest.approx(2.0)
    assert time_weighted_mean([5], [7]) == pytest.approx(7.0)


@pytest.mark.unit
def test_statistics_use_exposure_window_not_padded_points():
    weather = make_day_weather()

    sliced = slice_weather_time_series(
        weather=weather,
        start_time_local=datetime(2023, 7, 1, 12),
        duration_minutes=120,
        padding_hours=1,
    )

    stats = compute_exposure_window_statistics(sliced)

    # Knots 12:00 (34.4), 13:00 (36.9), 14:00 (39.6) -> trapezoid = 36.95
    assert stats.mean_air_temperature_c == pytest.approx(36.95)
    assert stats.maximum_air_temperature_c == pytest.approx(39.6)

    padded_arithmetic_mean = sum(
        p.air_temperature_c for p in sliced.points
    ) / len(sliced.points)  # 11:00..15:00 -> 37.5 (the old, wrong number)

    assert stats.mean_air_temperature_c != pytest.approx(padded_arithmetic_mean)


@pytest.mark.unit
@pytest.mark.parametrize("padding_hours", [1, 3, 6])
def test_statistics_are_invariant_to_padding(padding_hours):
    weather = make_day_weather()

    reference = compute_exposure_window_statistics(
        slice_weather_time_series(
            weather=weather,
            start_time_local=datetime(2023, 7, 1, 12),
            duration_minutes=120,
            padding_hours=1,
        )
    )

    candidate = compute_exposure_window_statistics(
        slice_weather_time_series(
            weather=weather,
            start_time_local=datetime(2023, 7, 1, 12),
            duration_minutes=120,
            padding_hours=padding_hours,
        )
    )

    assert candidate.mean_air_temperature_c == pytest.approx(
        reference.mean_air_temperature_c, abs=1e-9
    )
    assert candidate.maximum_air_temperature_c == pytest.approx(
        reference.maximum_air_temperature_c, abs=1e-9
    )
    assert candidate.mean_solar_radiation_w_m2 == pytest.approx(
        reference.mean_solar_radiation_w_m2, abs=1e-9
    )


@pytest.mark.unit
def test_half_hour_start_uses_interpolated_boundary():
    weather = make_day_weather()

    sliced = slice_weather_time_series(
        weather=weather,
        start_time_local=datetime(2023, 7, 1, 12, 30),
        duration_minutes=60,
        padding_hours=1,
    )

    stats = compute_exposure_window_statistics(sliced)

    # Linear between 12:00 (34.4) and 13:00 (36.9) and 13:00..14:00 (39.6)
    t_1230 = 35.65
    t_1330 = 38.25
    expected = ((t_1230 + 36.9) / 2 * 0.5 + (36.9 + t_1330) / 2 * 0.5) / 1.0

    assert stats.mean_air_temperature_c == pytest.approx(expected)
```

### File: `backend/tests/test_frontend_mirrors.py`
```python
"""Constants duplicated in the frontend must equal the backend values."""

import re
from pathlib import Path

import pytest

from app.schemas.environment import EnvironmentAssumptions
from app.services.model_parameters import get_parameter_value

FRONTEND = Path(__file__).resolve().parents[2] / "frontend" / "src" / "lib"


def _read(name: str) -> str:
    path = FRONTEND / name
    if not path.exists():
        pytest.skip("frontend sources not available")
    return path.read_text(encoding="utf-8")


@pytest.mark.unit
def test_planck_constants_match_registry():
    text = _read("planck.ts")
    expected = {
        "SECOND_RADIATION_CONSTANT": get_parameter_value("second_radiation_constant"),
        "WINDOW_LOWER_UM": get_parameter_value("atmospheric_window_lower_um"),
        "WINDOW_UPPER_UM": get_parameter_value("atmospheric_window_upper_um"),
        "EMISSIVITY_REFERENCE_K": get_parameter_value("emissivity_reference_temperature"),
    }
    for name, value in expected.items():
        match = re.search(rf"export const {name} = ([0-9.]+)", text)
        assert match, name
        assert float(match.group(1)) == pytest.approx(value), name


@pytest.mark.unit
def test_environment_defaults_match_schema():
    text = _read("environment-assumptions.ts")
    block = re.search(r"DEFAULT_ENVIRONMENT_ASSUMPTIONS[^=]*=\s*\{(.*?)\};", text, flags=re.S)
    assert block, "DEFAULT_ENVIRONMENT_ASSUMPTIONS block not found"
    pairs = dict(re.findall(r"^\s*(\w+):\s*\"?([\w.]+)\"?,?\s*$", block.group(1), flags=re.M))
    for key, value in EnvironmentAssumptions().model_dump().items():
        assert key in pairs, f"{key} missing in DEFAULT_ENVIRONMENT_ASSUMPTIONS"
        if isinstance(value, (int, float)):
            assert float(pairs[key]) == pytest.approx(value), key
        else:
            assert pairs[key] == value, key


@pytest.mark.unit
def test_environment_presets_are_mirrored():
    from app.schemas.environment import ENVIRONMENT_PRESETS
    text = _read("environment-assumptions.ts")
    for name in ENVIRONMENT_PRESETS:
        assert re.search(rf"\b{name}\b", text), f"preset {name} missing in frontend"
        
@pytest.mark.unit
def test_activity_presets_are_mirrored():
    from app.schemas.activity import ACTIVITY_PRESETS
    text = _read("activity-presets.ts")
    for name, preset in ACTIVITY_PRESETS.items():
        match = re.search(rf"{name}:\s*\{{[^}}]*met:\s*([0-9.]+),\s*walking_speed_m_s:\s*([0-9.]+)", text)
        assert match, name
        assert float(match.group(1)) == pytest.approx(preset.met)
        assert float(match.group(2)) == pytest.approx(preset.walking_speed_m_s)


@pytest.mark.unit
def test_temporal_statuses_are_mirrored():
    from typing import get_args

    from app.schemas.surrogate import TemporalStatus

    text = _read("temporal.ts")
    for status in get_args(TemporalStatus):
        assert re.search(rf"\b{status}:", text), f"temporal status {status} missing in frontend"


@pytest.mark.unit
def test_aggregate_training_defaults_are_mirrored():
    from app.schemas.surrogate import SurrogateTrainingCreate

    text = _read("surrogate-training.ts")
    block = re.search(r"AGGREGATE_DEFAULTS[^=]*=\s*\{(.*?)\};", text, flags=re.S)
    assert block, "AGGREGATE_DEFAULTS block not found"
    pairs = dict(re.findall(r"^\s*(\w+):\s*\"?([\w.\-]+)\"?,?\s*$", block.group(1), flags=re.M))
    defaults = SurrogateTrainingCreate(dataset_id="d").model_dump()
    for key in (
        "aggregate_mae_factor",
        "aggregate_minimum_air_temperature_c",
        "aggregate_minimum_solar_radiation_w_m2",
        "aggregate_exposure_match_mode",
    ):
        assert key in pairs, key
        value = defaults[key]
        if value is None:
            assert pairs[key] == "null", key
        elif isinstance(value, str):
            assert pairs[key] == value, key
        else:
            assert float(pairs[key]) == pytest.approx(value), key


@pytest.mark.unit
def test_model_uses_are_mirrored():
    from app.schemas.surrogate import MODEL_USES

    text = _read("screening.ts")
    block = re.search(r"export const MODEL_USES[^=]*=\s*\[(.*?)\]", text, flags=re.S)
    assert block, "MODEL_USES not found"
    assert tuple(re.findall(r'"(\w+)"', block.group(1))) == MODEL_USES


@pytest.mark.unit
def test_regime_feature_set_and_anchor_format_are_mirrored():
    from app.services.surrogate.anchors import ANCHOR_FORMAT_STATE, REGIME_FEATURE_SET

    text = _read("surrogate-training.ts")
    assert f'"{REGIME_FEATURE_SET}"' in text
    match = re.search(r"export const ANCHOR_FORMAT_STATE = (\d+)", text)
    assert match and int(match.group(1)) == ANCHOR_FORMAT_STATE


@pytest.mark.unit
def test_surrogate_assist_defaults_are_mirrored():
    from app.schemas.optimization import SurrogateAssistSpec

    text = _read("surrogate-assist.ts")
    defaults = SurrogateAssistSpec()
    for key, value in defaults.model_dump().items():
        match = re.search(rf"\b{key}:\s*(true|false|[0-9.]+|\"[^\"]+\")", text)
        assert match, f"{key} missing in DEFAULT_SURROGATE_ASSIST"
        rendered = match.group(1)
        if isinstance(value, bool):
            assert rendered == str(value).lower()
        elif isinstance(value, str):
            assert rendered == f'"{value}"'
        else:
            assert float(rendered) == pytest.approx(value)


@pytest.mark.unit
def test_search_modes_strategies_and_stop_reasons_are_mirrored():
    from typing import get_args

    from app.schemas.optimization import SearchMode, SearchStrategy
    from app.services.optimization.surrogate_assist import STOP_REASONS

    text = _read("surrogate-assist.ts")
    for value in (*get_args(SearchMode), *get_args(SearchStrategy)):
        assert re.search(rf"\b{value}:", text), f"{value} missing in frontend labels"
    block = re.search(r"export const STOP_REASONS = \[(.*?)\]", text, flags=re.S)
    assert block, "STOP_REASONS not found"
    assert tuple(re.findall(r'"(\w+)"', block.group(1))) == STOP_REASONS

@pytest.mark.unit
def test_weather_sources_are_mirrored():
    """Stage 22 (ADR 0022): source ids and default in lib/weather-sources.ts."""
    from app.schemas.environment import DEFAULT_WEATHER_SOURCE, WEATHER_SOURCE_IDS

    text = _read("weather-sources.ts")
    ids = re.search(r"WEATHER_SOURCE_IDS[^=]*=\s*\[(.*?)\]", text, flags=re.S)
    assert ids, "WEATHER_SOURCE_IDS not found"
    assert re.findall(r'"([a-z0-9_]+)"', ids.group(1)) == list(WEATHER_SOURCE_IDS)
    default = re.search(r'DEFAULT_WEATHER_SOURCE[^=]*=\s*"([a-z0-9_]+)"', text)
    assert default and default.group(1) == DEFAULT_WEATHER_SOURCE


@pytest.mark.unit
def test_simulation_comparison_and_solar_spectrum_constants_are_mirrored():
    """Stage 23 (ADR 0023): simulation comparison metrics, bounds, and solar spectrum gates."""
    from app.schemas.simulation_comparison import (
        DEFAULT_CORE_THRESHOLD_C,
        DEFAULT_SKIN_THRESHOLD_C,
        MAX_COMPARED_SIMULATIONS,
        MIN_COMPARED_SIMULATIONS,
        SIMULATION_COMPARISON_METRICS,
    )
    from app.services.solar_spectrum import (
        MINIMUM_SOLAR_COVERAGE,
        SOLAR_LOWER_UM,
        SOLAR_UPPER_UM,
    )

    text = _read("simulation-comparison.ts")
    block = re.search(r"export const SIMULATION_COMPARISON_METRICS\s*=\s*\[(.*?)\]", text, flags=re.S)
    assert block, "SIMULATION_COMPARISON_METRICS not found"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', block.group(1))) == SIMULATION_COMPARISON_METRICS

    expected_numbers = {
        "DEFAULT_SKIN_THRESHOLD_C": DEFAULT_SKIN_THRESHOLD_C,
        "DEFAULT_CORE_THRESHOLD_C": DEFAULT_CORE_THRESHOLD_C,
        "MIN_COMPARED_SIMULATIONS": MIN_COMPARED_SIMULATIONS,
        "MAX_COMPARED_SIMULATIONS": MAX_COMPARED_SIMULATIONS,
        "SOLAR_LOWER_UM": SOLAR_LOWER_UM,
        "SOLAR_UPPER_UM": SOLAR_UPPER_UM,
        "MINIMUM_SOLAR_COVERAGE": MINIMUM_SOLAR_COVERAGE,
    }
    for name, expected in expected_numbers.items():
        match = re.search(rf"export const {name} = ([0-9.]+)", text)
        assert match, f"{name} missing in simulation-comparison.ts"
        assert float(match.group(1)) == pytest.approx(expected), name


@pytest.mark.unit
def test_stage24_optional_timeseries_keys_and_channels_are_mirrored():
    """Stage 24 (ADR 0024): comfort & exceedance fields mirrored in time-series.ts and simulation-comparison.ts."""
    ts_text = _read("time-series.ts")
    for key in (
        "set_temperature_c",
        "thermal_sensation",
        "thermal_discomfort",
        "cumulative_skin_excess_degree_hours",
        "cumulative_core_excess_degree_hours",
    ):
        assert f'"{key}"' in ts_text, f"{key} missing in time-series.ts"

    comp_text = _read("simulation-comparison.ts")
    for channel in (
        "rc_set_temperature_c",
        "rc_thermal_sensation",
        "rc_cumulative_skin_excess_degree_hours",
    ):
        assert f'"{channel}"' in comp_text, f"{channel} missing in simulation-comparison.ts"


@pytest.mark.unit
def test_stage25_regressor_types_and_canonical_cities_are_mirrored():
    """Stage 25 (ADR 0025): regressor types and four canonical climate cities."""
    from app.core.cities import CITIES
    from app.schemas.surrogate import DEFAULT_REGRESSOR_TYPE, REGRESSOR_TYPES
    from app.services.environment_model import barometric_pressure_pa

    train_text = _read("surrogate-training.ts")
    block = re.search(r"REGRESSOR_TYPES[^=]*=\s*\[(.*?)\]", train_text, flags=re.S)
    assert block, "REGRESSOR_TYPES not found"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', block.group(1))) == REGRESSOR_TYPES
    default = re.search(r'DEFAULT_REGRESSOR_TYPE[^=]*=\s*"([a-z0-9_]+)"', train_text)
    assert default and default.group(1) == DEFAULT_REGRESSOR_TYPE

    cases_text = _read("canonical-cases.ts")
    cities_block = re.search(r"FOUR_TYPICAL_CLIMATE_CITIES\s*=\s*\[(.*?)\]", cases_text, flags=re.S)
    assert cities_block, "FOUR_TYPICAL_CLIMATE_CITIES not found"
    mirrored_cities = re.findall(r'"([a-z0-9\-]+)"', cities_block.group(1))
    assert mirrored_cities == ["guangzhou", "singapore", "dubai", "lhasa"]
    for cid in mirrored_cities:
        assert cid in CITIES

    lhasa_p = round(barometric_pressure_pa(CITIES["lhasa"].elevation_m), 2)
    assert str(lhasa_p) in cases_text


@pytest.mark.unit
def test_stage26_sky_methods_and_altitude_threshold_are_mirrored():
    """Stage 26 (ADR 0026): reanalysis_longwave sky method and high-altitude assist threshold."""
    from typing import get_args

    from app.schemas.environment import SkyTemperatureMethod
    from app.services.surrogate.inference import PHYSICS_LIMIT_PER_REQUEST

    assert PHYSICS_LIMIT_PER_REQUEST >= 64

    types_path = FRONTEND.parent / "types" / "simulation.ts"
    fields_path = FRONTEND.parent / "components" / "simulation" / "environment-assumptions-fields.tsx"
    if not types_path.exists() or not fields_path.exists():
        pytest.skip("frontend sources not available")

    types_text = types_path.read_text(encoding="utf-8")
    fields_text = fields_path.read_text(encoding="utf-8")
    for method in get_args(SkyTemperatureMethod):
        assert f'"{method}"' in types_text, f"{method} missing in types/simulation.ts"
        assert f'"{method}"' in fields_text, f"{method} missing in environment-assumptions-fields.tsx"

    cases_text = _read("canonical-cases.ts")
    match = re.search(r"export const HIGH_ALTITUDE_PRESSURE_THRESHOLD_M = ([0-9.]+)", cases_text)
    assert match and float(match.group(1)) == pytest.approx(1000.0)


@pytest.mark.unit
def test_stage27_point_loss_weather_limits_and_robustness_presets_are_mirrored():
    """Stage 27 (ADR 0027): point_loss, atlas core targets, 1-year weather limit, and robustness presets."""
    from app.schemas.robustness import VARIANT_PRESETS
    from app.schemas.surrogate import ATLAS_CORE_TARGETS, DEFAULT_POINT_LOSS, POINT_LOSSES
    from app.schemas.weather_pipeline import MAX_WEATHER_HISTORY_MINUTES, WEATHER_BEAT_POLL_SECONDS

    assert "ceres-longwave" in VARIANT_PRESETS
    assert "elevation-pressure" in VARIANT_PRESETS

    train_text = _read("surrogate-training.ts")
    losses_block = re.search(r"POINT_LOSSES[^=]*=\s*\[(.*?)\]", train_text, flags=re.S)
    assert losses_block, "POINT_LOSSES not found in surrogate-training.ts"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', losses_block.group(1))) == POINT_LOSSES

    default_loss = re.search(r'DEFAULT_POINT_LOSS[^=]*=\s*"([a-z0-9_]+)"', train_text)
    assert default_loss and default_loss.group(1) == DEFAULT_POINT_LOSS

    atlas_targets_block = re.search(r"ATLAS_CORE_TARGETS[^=]*=\s*\[(.*?)\]", train_text, flags=re.S)
    assert atlas_targets_block, "ATLAS_CORE_TARGETS not found"
    assert re.findall(r'"([a-z0-9_]+)"', atlas_targets_block.group(1)) == list(ATLAS_CORE_TARGETS)

    weather_types_path = FRONTEND.parent / "types" / "weather.ts"
    weather_types_text = weather_types_path.read_text(encoding="utf-8")
    max_hist = re.search(r"export const MAX_WEATHER_HISTORY_MINUTES = (\d+)", weather_types_text)
    assert max_hist and int(max_hist.group(1)) == MAX_WEATHER_HISTORY_MINUTES
    poll_sec = re.search(r"export const WEATHER_BEAT_POLL_SECONDS = (\d+)", weather_types_text)
    assert poll_sec and int(poll_sec.group(1)) == WEATHER_BEAT_POLL_SECONDS


@pytest.mark.unit
def test_stage28_multicity_set_metrics_comparison_and_physics_switches_are_mirrored():
    """Stage 28 (ADR 0028): 16-run comparison, 366-day weather compare, SET* metrics, and opt-in physics."""
    from app.schemas.robustness import VARIANT_PRESETS
    from app.schemas.simulation_comparison import MAX_COMPARED_SIMULATIONS
    from app.schemas.weather_comparison import MAX_COMPARISON_DAYS

    assert MAX_COMPARED_SIMULATIONS == 16
    assert MAX_COMPARISON_DAYS == 366
    assert "solar-altitude" in VARIANT_PRESETS
    assert "clothing-pumping" in VARIANT_PRESETS

    comp_text = _read("simulation-comparison.ts")
    for ch in ("control_core_temperature_c", "rc_thermal_discomfort"):
        assert f'"{ch}"' in comp_text, f"{ch} missing in simulation-comparison.ts"

    ws_text = _read("weather-sources.ts")
    match = re.search(r"export const COMPARISON_MAX_DAYS = (\d+)", ws_text)
    assert match and int(match.group(1)) == MAX_COMPARISON_DAYS

    opt_text = _read("optimization-labels.ts")
    train_text = _read("surrogate-training.ts")
    for metric in ("mean_set_temperature_c", "peak_set_temperature_c", "mean_set_cooling_c"):
        assert metric in opt_text, f"{metric} missing in optimization-labels.ts"
        assert f'"{metric}"' in train_text, f"{metric} missing in surrogate-training.ts"


@pytest.mark.unit
def test_stage29_peak_set_batch_comparison_and_2d_sweep_limits_are_mirrored():
    """Stage 29 (ADR 0029): peak_set max aggregation, batch comparison SET* label, and 2D sweep bounds."""
    from app.schemas.surrogate import MAX_PREDICTION_MATERIALS
    from app.services.batch_comparison import COMPARISON_METRICS
    from app.services.surrogate.inference import PHYSICS_LIMIT_PER_REQUEST
    from app.services.surrogate.screening import MAX_AGGREGATED

    assert "peak_set_temperature_c" in MAX_AGGREGATED
    assert "annual_average_set_improvement_c" in COMPARISON_METRICS

    labels_text = _read("comparison-labels.ts")
    assert "annual_average_set_improvement_c" in labels_text

    sweep2d_text = _read("sweep-2d.ts")
    fast_res = re.search(r"export const SWEEP_2D_FAST_RESOLUTION = (\d+)", sweep2d_text)
    fallback_res = re.search(r"export const SWEEP_2D_FALLBACK_RESOLUTION = (\d+)", sweep2d_text)
    assert fast_res and (1 + int(fast_res.group(1)) ** 2) <= MAX_PREDICTION_MATERIALS
    assert fallback_res and (1 + int(fallback_res.group(1)) ** 2) <= PHYSICS_LIMIT_PER_REQUEST


@pytest.mark.unit
def test_stage30_sampling_strategies_max_variables_and_paired_overlay_are_mirrored():
    """Stage 30 (ADR 0030): sampling_strategy constants, 8-variable optimization limit, and paired delta overlay."""
    from app.schemas.optimization import MAX_OPTIMIZATION_VARIABLES
    from app.schemas.surrogate import DEFAULT_SAMPLING_STRATEGY, SAMPLING_STRATEGIES

    assert MAX_OPTIMIZATION_VARIABLES == 8
    train_text = _read("surrogate-training.ts")
    strat_block = re.search(r"SAMPLING_STRATEGIES[^=]*=\s*\[(.*?)\]", train_text, flags=re.S)
    assert strat_block, "SAMPLING_STRATEGIES not found in surrogate-training.ts"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', strat_block.group(1))) == SAMPLING_STRATEGIES

    default_strat = re.search(r'DEFAULT_SAMPLING_STRATEGY[^=]*=\s*"([a-z0-9_]+)"', train_text)
    assert default_strat and default_strat.group(1) == DEFAULT_SAMPLING_STRATEGY

    opt_types_path = FRONTEND.parent / "types" / "optimization.ts"
    opt_types_text = opt_types_path.read_text(encoding="utf-8")
    max_vars = re.search(r"export const MAX_OPTIMIZATION_VARIABLES = (\d+)", opt_types_text)
    assert max_vars and int(max_vars.group(1)) == MAX_OPTIMIZATION_VARIABLES

    overlay_text = _read("experimental-overlay.ts")
    assert '"paired_delta"' in overlay_text
    assert "buildPairedCoolingSeries" in overlay_text


@pytest.mark.unit
def test_stage32_activity_schedule_and_metrics_are_mirrored():
    """Stage 32 (ADR 0032): schedule templates, comfort band defaults, and 19-metric directions/scales."""
    from typing import get_args

    from app.schemas.activity import SCHEDULE_TEMPLATES
    from app.schemas.optimization import (
        DEFAULT_COMFORT_BAND_LOWER_SET_C,
        DEFAULT_COMFORT_BAND_UPPER_SET_C,
        MAX_AGGREGATED_METRICS,
        METRIC_DIRECTIONS,
        MetricName,
    )
    from app.services.optimization.objective import METRIC_SCALES

    sched_text = _read("activity-schedule.ts")
    for tpl_name, tpl in SCHEDULE_TEMPLATES.items():
        assert re.search(rf"\b{tpl_name}:\s*\{{", sched_text), f"template {tpl_name} missing in frontend"
        assert f"duration_minutes: {tpl.duration_minutes}" in sched_text

    labels_text = _read("optimization-labels.ts")
    low_m = re.search(r"DEFAULT_COMFORT_BAND_LOWER_SET_C\s*=\s*([0-9.]+)", labels_text)
    high_m = re.search(r"DEFAULT_COMFORT_BAND_UPPER_SET_C\s*=\s*([0-9.]+)", labels_text)
    assert low_m and float(low_m.group(1)) == pytest.approx(DEFAULT_COMFORT_BAND_LOWER_SET_C)
    assert high_m and float(high_m.group(1)) == pytest.approx(DEFAULT_COMFORT_BAND_UPPER_SET_C)

    dir_block = re.search(r"METRIC_DIRECTIONS[^=]*=\s*\{(.*?)\};", labels_text, flags=re.S)
    assert dir_block, "METRIC_DIRECTIONS block missing in optimization-labels.ts"
    fe_dirs = dict(re.findall(r'^\s*(\w+):\s*"(minimize|maximize)"', dir_block.group(1), flags=re.M))
    assert fe_dirs == METRIC_DIRECTIONS

    scale_block = re.search(r"METRIC_SCALES[^=]*=\s*\{(.*?)\};", labels_text, flags=re.S)
    assert scale_block, "METRIC_SCALES block missing in optimization-labels.ts"
    fe_scales = {k: float(v) for k, v in re.findall(r"^\s*(\w+):\s*([0-9.]+)", scale_block.group(1), flags=re.M)}
    for m in get_args(MetricName):
        assert fe_scales.get(m) == pytest.approx(METRIC_SCALES[m]), f"scale mismatch for {m}"

    max_block = re.search(r"MAX_AGGREGATED_METRICS[^=]*=\s*new Set[^(]*\(\[(.*?)\]\)", labels_text, flags=re.S)
    assert max_block, "MAX_AGGREGATED_METRICS missing in optimization-labels.ts"
    fe_max = set(re.findall(r'"([a-z0-9_]+)"', max_block.group(1)))
    assert fe_max == set(MAX_AGGREGATED_METRICS)


@pytest.mark.unit
def test_stage33_series_metrics_bounds_and_calibration_fields_are_mirrored():
    """Stage 33 (ADR 0033): multi-year series metrics/bounds, assumption_variants, and aggregate calibration types."""
    from app.schemas.global_batch_series import (
        MAX_SERIES_YEARS,
        MIN_SERIES_YEARS,
        SERIES_METRIC_KEYS,
    )

    gb_types_path = FRONTEND.parent / "types" / "global-batch.ts"
    opt_types_path = FRONTEND.parent / "types" / "optimization.ts"
    surr_types_path = FRONTEND.parent / "types" / "surrogate.ts"
    atlas_types_path = FRONTEND.parent / "types" / "atlas.ts"
    if not gb_types_path.exists():
        pytest.skip("frontend sources not available")

    gb_text = gb_types_path.read_text(encoding="utf-8")
    min_yr = re.search(r"export const MIN_SERIES_YEARS = (\d+)", gb_text)
    max_yr = re.search(r"export const MAX_SERIES_YEARS = (\d+)", gb_text)
    assert min_yr and int(min_yr.group(1)) == MIN_SERIES_YEARS
    assert max_yr and int(max_yr.group(1)) == MAX_SERIES_YEARS

    keys_block = re.search(r"export const SERIES_METRIC_KEYS\s*=\s*\[(.*?)\]", gb_text, flags=re.S)
    assert keys_block, "SERIES_METRIC_KEYS missing in types/global-batch.ts"
    assert tuple(re.findall(r'"([a-z0-9_]+)"', keys_block.group(1))) == SERIES_METRIC_KEYS

    opt_text = opt_types_path.read_text(encoding="utf-8")
    assert "assumption_variants" in opt_text
    assert "per_variant_metrics" in opt_text
    assert "variant_breakdown" in opt_text

    surr_text = surr_types_path.read_text(encoding="utf-8")
    assert "AggregateIntervalCalibration" in surr_text
    assert "aggregate_interval_calibrations" in surr_text
    assert "interval_calibrated" in surr_text

    atlas_text = atlas_types_path.read_text(encoding="utf-8")
    assert "interval_calibrated" in atlas_text


@pytest.mark.unit
def test_stage34_grid_constants_and_environment_refinements_are_mirrored():
    """Stage 34 (ADR 0034): Atlas grid resolutions/bounds, ground_model, and urban_canyon_aspect_ratio."""
    from app.schemas.atlas import ALLOWED_GRID_RESOLUTIONS, MAX_GRID_POINTS
    from app.schemas.robustness import VARIANT_PRESETS

    for preset_key in ("force-restore-ground", "urban-canyon-hw1", "urban-canyon-hw2"):
        assert preset_key in VARIANT_PRESETS

    atlas_types_path = FRONTEND.parent / "types" / "atlas.ts"
    sim_types_path = FRONTEND.parent / "types" / "simulation.ts"
    if not atlas_types_path.exists():
        pytest.skip("frontend sources not available")

    atlas_text = atlas_types_path.read_text(encoding="utf-8")
    max_pts = re.search(r"export const MAX_GRID_POINTS = (\d+)", atlas_text)
    assert max_pts and int(max_pts.group(1)) == MAX_GRID_POINTS

    res_block = re.search(r"export const ALLOWED_GRID_RESOLUTIONS\s*=\s*\[(.*?)\]", atlas_text, flags=re.S)
    assert res_block, "ALLOWED_GRID_RESOLUTIONS missing in types/atlas.ts"
    fe_res = tuple(float(x) for x in re.findall(r"([0-9.]+)", res_block.group(1)))
    assert fe_res == ALLOWED_GRID_RESOLUTIONS

    sim_text = sim_types_path.read_text(encoding="utf-8")
    assert "ground_model" in sim_text
    assert "urban_canyon_aspect_ratio" in sim_text

    env_lib_text = _read("environment-assumptions.ts")
    assert "withGroundModel" in env_lib_text
    assert "withUrbanCanyonAspectRatio" in env_lib_text





```

### File: `backend/tests/test_gagge_benchmark.py`
```python
import math

import pytest

from app.schemas.simulation import (
    GaggeBenchmarkRequest,
)
from app.services.gagge_benchmark import (
    run_gagge_benchmark,
)


@pytest.mark.benchmark
def test_gagge_benchmark_returns_finite_values(
    environment,
    person,
    control_material,
):
    request = GaggeBenchmarkRequest(
        duration_minutes=60,
        environment=environment,
        person=person,
        material=control_material,
    )

    result = run_gagge_benchmark(request)

    assert math.isfinite(
        result.gagge.core_temperature_c
    )

    assert math.isfinite(
        result.gagge.skin_temperature_c
    )

    assert math.isfinite(
        result.prototype.core_temperature_c
    )

    assert math.isfinite(
        result.prototype.skin_temperature_c
    )


@pytest.mark.benchmark
def test_gagge_output_is_in_broad_range(
    environment,
    person,
    control_material,
):
    request = GaggeBenchmarkRequest(
        duration_minutes=60,
        environment=environment,
        person=person,
        material=control_material,
    )

    result = run_gagge_benchmark(request)

    assert (
        34.0
        < result.gagge.core_temperature_c
        < 42.0
    )

    assert (
        15.0
        < result.gagge.skin_temperature_c
        < 45.0
    )

    assert result.gagge.skin_evaporation_w_m2 >= 0


@pytest.mark.integration
def test_gagge_benchmark_api(
    client,
    environment,
    person,
    control_material,
):
    response = client.post(
        "/api/v1/benchmarks/gagge",
        json={
            "duration_minutes": 60,
            "environment": (
                environment.model_dump()
            ),
            "person": person.model_dump(),
            "material": (
                control_material.model_dump()
            ),
        },
    )

    assert response.status_code == 200

    body = response.json()

    assert body["reference_model"] == (
        "Gagge Two-Node"
    )

    assert "prototype" in body
    assert "gagge" in body

import pytest
from fastapi import HTTPException

from app.api import benchmarks


@pytest.mark.unit
def test_gagge_api_converts_service_error_to_500(
    monkeypatch,
):
    def fake_run_gagge_benchmark(request):
        raise ValueError(
            "invalid benchmark input"
        )

    monkeypatch.setattr(
        benchmarks,
        "run_gagge_benchmark",
        fake_run_gagge_benchmark,
    )

    with pytest.raises(
        HTTPException,
    ) as error:
        benchmarks.compare_with_gagge(
            object()
        )

    assert error.value.status_code == 500
    assert (
        "invalid benchmark input"
        in error.value.detail
    )
    
@pytest.mark.benchmark
def test_benchmark_returns_aligned_transient_series(environment, person, control_material):
    request = GaggeBenchmarkRequest(
        duration_minutes=90, environment=environment, person=person, material=control_material
    )

    result = run_gagge_benchmark(request)

    assert len(result.time_series) == 91
    assert result.time_series[0].minute == 0
    assert result.time_series[-1].minute == 90
    assert result.core_temperature.maximum_absolute_difference_c >= abs(
        result.core_temperature.final_difference_c
    )
    assert result.reference_port_parity.maximum_absolute_difference_c < 0.05
    assert any("solar_radiation" in note for note in result.alignment_applied)


@pytest.mark.benchmark
def test_default_case_is_within_stage_3_tolerances(environment, person, control_material):
    """Acceptance criterion of Stage 3 for the reference scenario."""
    result = run_gagge_benchmark(
        GaggeBenchmarkRequest(environment=environment, person=person, material=control_material)
    )

    assert result.core_temperature.passed, result.core_temperature
    assert result.skin_temperature.passed, result.skin_temperature
    assert result.passed
    
@pytest.mark.benchmark
def test_sitting_posture_runs_and_reports_seated_area_ratio(
    environment, person, control_material
):
    result = run_gagge_benchmark(
        GaggeBenchmarkRequest(
            environment=environment,
            person=person.model_copy(update={"position": "sitting"}),
            material=control_material,
        )
    )
    assert result.reference_port_parity.maximum_absolute_difference_c < 0.05
```

### File: `backend/tests/test_gagge_reference.py`
```python
import math

import pytest
from pythermalcomfort.models import two_nodes_gagge

from app.services.gagge_reference import run_gagge_reference


PARITY_TOLERANCE_C = 0.05

CASES = [
    # tdb, tr, v, rh, met, clo
    (38.0, 45.0, 1.5, 40.0, 2.6, 0.5),
    (30.0, 30.0, 0.3, 60.0, 1.2, 0.6),
    (42.0, 42.0, 2.0, 20.0, 2.0, 0.4),
    (34.0, 36.0, 1.0, 85.0, 1.8, 0.5),
    (25.0, 25.0, 0.1, 50.0, 1.0, 1.0),
]


@pytest.mark.benchmark
@pytest.mark.parametrize(("tdb", "tr", "v", "rh", "met", "clo"), CASES)
def test_port_matches_library_after_sixty_minutes(tdb, tr, v, rh, met, clo):
    library = two_nodes_gagge(
        tdb=tdb, tr=tr, v=v, rh=rh, met=met, clo=clo, wme=0,
        body_surface_area=1.8, p_atm=101325, position="standing",
        max_skin_blood_flow=90, max_sweating=500, round_output=False,
    )

    port = run_gagge_reference(
        tdb=tdb, tr=tr, v=v, rh=rh, met=met, clo=clo,
        body_surface_area=1.8, body_mass_kg=70.0, duration_minutes=60,
    ).final

    assert port.core_temperature_c == pytest.approx(
        float(library.t_core), abs=PARITY_TOLERANCE_C
    )
    assert port.skin_temperature_c == pytest.approx(
        float(library.t_skin), abs=PARITY_TOLERANCE_C
    )
    assert port.skin_wettedness == pytest.approx(float(library.w), abs=0.02)


@pytest.mark.unit
def test_port_returns_one_point_per_minute_plus_initial_state():
    result = run_gagge_reference(
        tdb=38.0, tr=45.0, v=1.5, rh=40.0, met=2.6, clo=0.5, duration_minutes=90
    )

    assert len(result.points) == 91
    assert result.points[0].minute == 0
    assert result.points[0].skin_temperature_c == 33.7
    assert result.points[-1].minute == 90
    assert all(math.isfinite(p.core_temperature_c) for p in result.points)


@pytest.mark.unit
def test_heavier_body_warms_more_slowly():
    light = run_gagge_reference(
        tdb=40.0, tr=40.0, v=0.5, rh=40.0, met=2.0, clo=0.5, body_mass_kg=55.0
    ).final
    heavy = run_gagge_reference(
        tdb=40.0, tr=40.0, v=0.5, rh=40.0, met=2.0, clo=0.5, body_mass_kg=95.0
    ).final

    assert heavy.core_temperature_c < light.core_temperature_c
```

### File: `backend/tests/test_global_batch_geojson.py`
```python
def test_geojson_structure():
    geojson = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [
                        55.2708,
                        25.2048,
                    ],
                },
                "properties": {
                    "city_id": "dubai",
                    "climate_adaptation_rate_percent": 75,
                },
            }
        ],
    }

    assert geojson["type"] == (
        "FeatureCollection"
    )

    assert (
        geojson["features"][0]
        ["geometry"]["type"]
        == "Point"
    )
```

### File: `backend/tests/test_global_batches_api.py`
```python
"""Regression: material library links must be persisted for global batches."""

from types import SimpleNamespace

import pytest

from app.api import global_batches as global_batches_api


def fake_submit_city_tasks(*, city_results, queue_name):
    return SimpleNamespace(
        id="group-test",
        results=[
            SimpleNamespace(id=f"task-{result.city_id}") for result in city_results
        ],
    )


@pytest.mark.integration
def test_global_batch_records_material_version_links(
    client, monkeypatch, person, control_material
):
    monkeypatch.setattr(
        global_batches_api, "submit_city_tasks", fake_submit_city_tasks
    )

    created = client.post(
        "/api/v1/materials",
        json={
            "name": "Batch Link Fabric",
            "slug": "batch-link-fabric",
            "initial_version": {
                "clothing_insulation_clo": 0.4,
                "solar_reflectance": 0.92,
                "infrared_emissivity": 0.95,
            },
        },
    )
    assert created.status_code == 201, created.text
    version_id = created.json()["versions"][0]["id"]

    response = client.post(
        "/api/v1/global-batches",
        json={
            "city_ids": ["dubai"],
            "year": 2023,
            "start_month": 7,
            "end_month": 7,
            "person": person.model_dump(mode="json"),
            "control_material": control_material.model_dump(mode="json"),
            "rc_material": {"name": "RC", "material_version_id": version_id},
        },
    )
    assert response.status_code == 202, response.text

    body = response.json()
    assert body["rc_material_version_id"] == version_id
    assert body["control_material_version_id"] is None
    assert body["celery_group_id"] == "group-test"

    detail = client.get(f"/api/v1/global-batches/{body['id']}").json()
    assert detail["request"]["rc_material"]["solar_reflectance"] == pytest.approx(0.92)
    assert detail["city_results"][0]["celery_task_id"] == "task-dubai"
```

### File: `backend/tests/test_golden_dubai_2h.py`
```python
"""Golden regression case: Dubai, 2023-07-15 12:00 local, two hours.

Offline: the Open-Meteo payload is a frozen fixture. First run (or
UPDATE_GOLDEN=1) writes expected_results.json; subsequent runs compare.
"""

import json
import os
from pathlib import Path

import pytest

from app.schemas.simulation import WeatherSimulationRequest
from app.services.reproducibility import (
    compare_regression_payloads,
    summarize_result_for_regression,
)
from app.services.weather_simulation import execute_weather_simulation
from tests.helpers.environment import LEGACY


FIXTURE_DIR = Path(__file__).parent / "fixtures" / "dubai_2h"
PAYLOAD_PATH = FIXTURE_DIR / "open_meteo_payload.json"
REQUEST_PATH = FIXTURE_DIR / "request.json"
EXPECTED_PATH = FIXTURE_DIR / "expected_results.json"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_dubai_two_hour_golden_case(monkeypatch):
    if not PAYLOAD_PATH.exists():
        pytest.skip(
            "Fixture missing. Run: python scripts/capture_weather_fixture.py "
            "tests/fixtures/dubai_2h"
        )

    payload = json.loads(PAYLOAD_PATH.read_text(encoding="utf-8"))

    async def fake_request_open_meteo(params):
        return payload, True

    monkeypatch.setattr(
        "app.services.weather.request_open_meteo",
        fake_request_open_meteo,
    )

    request = WeatherSimulationRequest.model_validate(
        json.loads(REQUEST_PATH.read_text(encoding="utf-8"))
    )
    request = request.model_copy(
        update={"environment_assumptions": LEGACY}
    )

    result = await execute_weather_simulation(request)
    actual = summarize_result_for_regression(result)

    if os.environ.get("UPDATE_GOLDEN") == "1" or not EXPECTED_PATH.exists():
        EXPECTED_PATH.write_text(
            json.dumps(actual, indent=2, sort_keys=True), encoding="utf-8"
        )
        pytest.fail(
            f"Wrote new golden file {EXPECTED_PATH}. Review, commit, and re-run."
        )

    expected = json.loads(EXPECTED_PATH.read_text(encoding="utf-8"))

    differences = compare_regression_payloads(expected, actual)

    assert not differences, "\n".join(differences)

    # Sanity: the fixture must be clean data, otherwise the case is not golden.
    quality = actual["weather"]["quality"]
    assert quality["gaps"] == []
    assert quality["duplicates_removed"] == 0
```

### File: `backend/tests/test_heat_stress.py`
```python
from types import SimpleNamespace

import pytest

from app.services import climate_adaptation
from app.services.checkpoints import CheckpointProvenance
from app.services.climate_adaptation import analyze_city_climate_adaptation
from app.services.heat_stress import sample_heat_stress, summarize_heat_stress, summarize_month_heat_stress
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider, make_request


def scenario(skins, cores, peak_core):
    return SimpleNamespace(
        time_series=[SimpleNamespace(minute=m, skin_temperature_c=s, core_temperature_c=c)
                     for m, s, c in zip((0, 60, 120), skins, cores)],
        peak_core_temperature_c=peak_core,
    )


@pytest.mark.unit
def test_sample_heat_stress_is_an_exact_integral():
    control = scenario((34, 36, 36), (37, 38, 39), 39.0)
    rc = scenario((34, 35, 35), (37, 37.5, 38), 38.0)
    out = sample_heat_stress(control, rc, skin_threshold_c=35, core_threshold_c=38)
    assert out["control_skin_excess_degree_hours"] == pytest.approx(1.25)  # (15 + 60) K·min
    assert out["rc_skin_excess_degree_hours"] == pytest.approx(0.0)
    assert out["control_core_excess_degree_hours"] == pytest.approx(0.5)
    assert out["rc_peak_core_temperature_c"] == 38.0


def sample(weight, skin_c, skin_rc, peak_c, peak_rc):
    return SimpleNamespace(weight_days=weight, control_skin_excess_degree_hours=skin_c,
                           rc_skin_excess_degree_hours=skin_rc, control_core_excess_degree_hours=0.2,
                           rc_core_excess_degree_hours=0.0, control_peak_core_temperature_c=peak_c,
                           rc_peak_core_temperature_c=peak_rc)


@pytest.mark.unit
def test_month_and_annual_sums():
    month = summarize_month_heat_stress([sample(10, 1.0, 0.5, 38.5, 37.9), sample(21, 2.0, 1.0, 38.1, 38.2)],
                                        core_threshold_c=38.0)
    assert month["control_skin_excess_degree_hours"] == pytest.approx(52.0)
    assert month["control_core_exceedance_days"] == 31
    assert month["rc_core_exceedance_days"] == 21
    assert summarize_month_heat_stress([], 38.0)["control_skin_excess_degree_hours"] == 0

    months = [SimpleNamespace(total_weighted_days=31, **month), SimpleNamespace(total_weighted_days=31, **month)]
    annual = summarize_heat_stress(months, skin_threshold_c=35, core_threshold_c=38)
    assert annual["skin_excess_degree_hours_avoided"] == pytest.approx(2 * (52.0 - 26.0))
    assert annual["skin_excess_reduction_percent"] == pytest.approx(50.0)


@pytest.mark.unit
def test_legacy_months_give_no_summary():
    legacy = SimpleNamespace(control_skin_excess_degree_hours=None)
    assert summarize_heat_stress([legacy], skin_threshold_c=35, core_threshold_c=38) is None


@pytest.mark.unit
def test_thresholds_change_the_checkpoint_request_hash(person, control_material, rc_material):
    base = make_request(person, control_material, rc_material)
    assert CheckpointProvenance.for_request(base) != CheckpointProvenance.for_request(
        base.model_copy(update={"skin_threshold_c": 36.0}))


@pytest.mark.integration
@pytest.mark.asyncio
async def test_city_analysis_reports_heat_stress(monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(climate_adaptation, "get_historical_weather_range", SyntheticWeatherProvider())
    request = make_request(person, control_material, rc_material).model_copy(update={"start_month": 7, "end_month": 8})
    result = await analyze_city_climate_adaptation(city_id="dubai", request=request)

    stress = result["heat_stress"]
    assert stress["skin_excess_degree_hours_avoided"] == pytest.approx(
        stress["control_skin_excess_degree_hours"] - stress["rc_skin_excess_degree_hours"], abs=1e-3)
    assert stress["control_skin_excess_degree_hours"] == pytest.approx(
        sum(m["control_skin_excess_degree_hours"] for m in result["monthly_results"]), abs=1e-3)
    assert result["monthly_results"][0]["samples"][0]["rc_peak_core_temperature_c"] is not None
```

### File: `backend/tests/test_job_service.py`
```python
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from app.models.simulation_job import (
    SimulationJob,
)
from app.services.job_service import (
    get_job_or_none,
    job_to_detail,
    job_to_response,
)


def make_job(
    *,
    simulation_request,
):
    now = datetime.now(timezone.utc)

    return SimpleNamespace(
        id="job-123",
        celery_task_id="task-456",
        status="completed",
        stage="completed",
        progress=100,
        city_id="dubai",
        summary_json={
            "final_skin_temperature_improvement_c": 1.2,
        },
        error_message=None,
        request_json={
            "city_id": "dubai",
            "start_time_local": (
                "2025-07-15T10:00:00"
            ),
            "duration_minutes": 120,
            "output_interval_minutes": 1,
            "person": (
                simulation_request
                .person.model_dump(
                    mode="json"
                )
            ),
            "control_material": (
                simulation_request
                .control_material.model_dump(
                    mode="json"
                )
            ),
            "rc_material": (
                simulation_request
                .rc_material.model_dump(
                    mode="json"
                )
            ),
        },
        created_at=now,
        updated_at=now,
        started_at=now,
        completed_at=now,
    )


@pytest.mark.unit
def test_job_to_response_maps_job_fields(
    simulation_request,
):
    job = make_job(
        simulation_request=simulation_request,
    )

    response = job_to_response(job)

    assert response.id == "job-123"
    assert response.celery_task_id == "task-456"
    assert response.status == "completed"
    assert response.stage == "completed"
    assert response.progress == 100
    assert response.city_id == "dubai"
    assert response.error_message is None
    assert response.summary == {
        "final_skin_temperature_improvement_c": 1.2,
    }


@pytest.mark.unit
def test_job_to_detail_validates_saved_request(
    simulation_request,
):
    job = make_job(
        simulation_request=simulation_request,
    )

    detail = job_to_detail(job)

    assert detail.id == "job-123"
    assert detail.request.city_id == "dubai"
    assert (
        detail.request.duration_minutes
        == 120
    )
    assert (
        detail.request.person.met
        == simulation_request.person.met
    )
    assert (
        detail.request.control_material.name
        == simulation_request
        .control_material.name
    )


@pytest.mark.unit
def test_get_job_or_none_uses_session_get():
    expected_job = object()
    session = Mock()
    session.get.return_value = expected_job

    result = get_job_or_none(
        session=session,
        job_id="job-123",
    )

    assert result is expected_job
    session.get.assert_called_once_with(
        SimulationJob,
        "job-123",
    )


@pytest.mark.unit
def test_get_job_or_none_returns_none():
    session = Mock()
    session.get.return_value = None

    result = get_job_or_none(
        session=session,
        job_id="missing-job",
    )

    assert result is None
```

### File: `backend/tests/test_longwave.py`
```python
import pytest
from pydantic import ValidationError

from app.schemas.simulation import MaterialInput
from app.services.clothing import resolve_clothing
from app.services.longwave import radiant_field, resolve_longwave_optics
from app.services.two_node import calculate_fluxes, simulate_material


KELVIN = 273.15


@pytest.mark.unit
def test_field_total_equals_gray_environment(environment):
    field = radiant_field(environment)
    f = environment.sky_view_factor
    expected = (
        f * (environment.sky_temperature_c + KELVIN) ** 4
        + (1 - f) * (environment.mean_radiant_temperature_c + KELVIN) ** 4
    )
    assert field.total_k4 == pytest.approx(expected, rel=1e-9)
    assert 0.0 < field.sky_window_emissivity < 1.0


@pytest.mark.unit
def test_equal_band_emissivities_reproduce_the_gray_path(environment, person, control_material):
    selective = control_material.model_copy(
        update={"infrared_emissivity_window": control_material.infrared_emissivity}
    )
    assert resolve_longwave_optics(selective).selective

    gray = calculate_fluxes(36.8, 33.7, environment, person, control_material)
    split = calculate_fluxes(36.8, 33.7, environment, person, selective)

    assert split.longwave_radiation == pytest.approx(gray.longwave_radiation, abs=1e-6)
    assert split.clothing_surface_temperature_c == pytest.approx(
        gray.clothing_surface_temperature_c, abs=1e-6
    )
    assert gray.longwave_window is None and split.longwave_window is not None


@pytest.mark.unit
def test_selective_emitter_loses_more_heat_in_hot_surroundings(environment, person, control_material):
    hot = environment.model_copy(update={"mean_radiant_temperature_c": 55.0, "sky_temperature_c": 18.0})
    gray = control_material.model_copy(update={"infrared_emissivity": 0.5})
    selective = MaterialInput.model_validate(
        {**gray.model_dump(), "infrared_emissivity_window": 0.95}
    )

    gray_flux = calculate_fluxes(36.8, 33.7, hot, person, gray)
    selective_flux = calculate_fluxes(36.8, 33.7, hot, person, selective)

    assert selective_flux.longwave_radiation > gray_flux.longwave_radiation


@pytest.mark.unit
def test_inconsistent_band_split_is_rejected():
    with pytest.raises(ValidationError, match="out-of-window emissivity"):
        MaterialInput(name="bad", infrared_emissivity=0.9, infrared_emissivity_window=0.0)


@pytest.mark.unit
def test_selective_surface_balance_and_energy(environment, person, rc_material):
    selective = MaterialInput.model_validate(
        {**rc_material.model_dump(), "infrared_emissivity": 0.6, "infrared_emissivity_window": 0.95}
    )
    clothing = resolve_clothing(selective)
    fluxes = calculate_fluxes(36.8, 33.7, environment, person, selective, clothing)

    conduction = (33.7 - fluxes.clothing_surface_temperature_c) / clothing.dry_resistance_m2k_w
    losses = fluxes.convection + fluxes.longwave_radiation - fluxes.longwave_transmitted
    assert conduction + fluxes.solar_absorbed_by_textile == pytest.approx(losses, abs=1e-3)

    result = simulate_material(120, 1, environment, person, selective)
    assert result.diagnostics.normalized_residual_percent < 1.0
    assert result.clothing.infrared_emissivity_window == pytest.approx(0.95)
    assert any("selective longwave emitter" in note for note in result.assumptions_applied)
```

### File: `backend/tests/test_material_fields.py`
```python
import pytest
from pydantic import ValidationError

from app.schemas.provenance import MATERIAL_PHYSICAL_FIELD_ORDER
from app.schemas.simulation import MaterialInput
from app.services.material_fields import build_material_field_manifest
from app.services.planck import broadband_emissivity
from app.services import model_parameters as mp


@pytest.mark.unit
def test_manifest_covers_every_physical_field_in_order():
    manifest = build_material_field_manifest()
    assert [f.name for f in manifest.fields] == list(MATERIAL_PHYSICAL_FIELD_ORDER)
    assert manifest.parameter_set_version == mp.MODEL_PARAMETER_SET_VERSION
    assert "absorbed_solar_to_body_fraction" not in [f.name for f in manifest.fields]

@pytest.mark.unit
def test_deprecated_field_is_still_accepted_in_provenance():
    MaterialInput(
        name="legacy",
        parameter_sources={"absorbed_solar_to_body_fraction": {"source_type": "assumed"}},
    )

@pytest.mark.unit
@pytest.mark.parametrize("name", MATERIAL_PHYSICAL_FIELD_ORDER)
def test_manifest_bounds_match_validation(name):
    descriptor = next(f for f in build_material_field_manifest().fields if f.name == name)

    assert descriptor.unit
    assert descriptor.description
    assert descriptor.minimum is not None and descriptor.maximum is not None

    base = {"name": "x", "solar_reflectance": 0.0, "infrared_emissivity": 0.0}

    def with_value(value):
        payload = {**base, name: value}
        if name == "infrared_emissivity_window":
            # keep the implied eps_N at 0.5 so only the field's own bound is tested
            payload["infrared_emissivity"] = broadband_emissivity(min(max(value, 0.0), 1.0), 0.5)
        return payload

    MaterialInput(**with_value(descriptor.minimum))
    MaterialInput(**with_value(descriptor.maximum))
    with pytest.raises(ValidationError):
        MaterialInput(**with_value(descriptor.minimum - 1e-6))
    with pytest.raises(ValidationError):
        MaterialInput(**with_value(descriptor.maximum + 1e-6))


@pytest.mark.unit
def test_nullable_fields_declare_their_derivation():
    for field in build_material_field_manifest().fields:
        assert field.nullable == (field.derived_when_null is not None), field.name
```

### File: `backend/tests/test_material_resolution.py`
```python
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from app.schemas.simulation import MaterialInput, WeatherSimulationRequest
from app.services.material_resolution import (
    MaterialParameterConflictError,
    MaterialVersionInvalidError,
    MaterialVersionNotFoundError,
    material_input_from_version,
    resolve_material_input,
    resolve_request_materials,
)


def make_version(**overrides) -> SimpleNamespace:
    values = dict(
        id="ver-1",
        version_number=2,
        material=SimpleNamespace(name="Cool Fabric"),
        clothing_insulation_clo=0.4,
        evaporative_resistance_m2pa_w=18.0,
        clothing_area_factor=None,
        solar_reflectance=0.92,
        solar_transmittance=0.0,
        infrared_emissivity=0.95,
        infrared_transmittance=0.0,
        projected_solar_area_factor=0.25,
        absorbed_solar_to_body_fraction=0.35,
        source_type="measured",
        source_reference="Lab report 12",
        parameter_sources_json={"solar_reflectance": {"source_type": "measured"}},
    )
    values.update(overrides)
    return SimpleNamespace(**values)


def make_session(version) -> Mock:
    session = Mock()
    session.scalar.return_value = version
    return session


@pytest.mark.unit
def test_input_without_version_id_is_returned_untouched():
    material = MaterialInput(name="Control")
    session = Mock()

    assert resolve_material_input(session, material) is material
    session.scalar.assert_not_called()


@pytest.mark.unit
def test_omitted_fields_are_hydrated_from_the_version():
    resolved = resolve_material_input(
        make_session(make_version()),
        MaterialInput(name="RC", material_version_id="ver-1"),
    )

    assert resolved.name == "RC"
    assert resolved.clothing_insulation_clo == 0.4
    assert resolved.evaporative_resistance_m2pa_w == 18.0
    assert resolved.solar_reflectance == 0.92
    assert resolved.source_type == "measured"
    assert resolved.source_reference == "Lab report 12"
    assert resolved.parameter_sources["solar_reflectance"].source_type == "measured"


@pytest.mark.unit
def test_matching_explicit_values_are_accepted():
    resolved = resolve_material_input(
        make_session(make_version()),
        MaterialInput(
            name="RC", material_version_id="ver-1",
            clothing_insulation_clo=0.4, solar_reflectance=0.92,
        ),
    )
    assert resolved.material_version_id == "ver-1"


@pytest.mark.unit
def test_conflicting_explicit_value_is_rejected():
    with pytest.raises(MaterialParameterConflictError) as error:
        resolve_material_input(
            make_session(make_version()),
            MaterialInput(name="RC", material_version_id="ver-1", solar_reflectance=0.5),
        )

    detail = error.value.to_detail()
    assert detail["code"] == "MATERIAL_PARAMETER_CONFLICT"
    assert detail["conflicts"][0]["field"] == "solar_reflectance"


@pytest.mark.unit
def test_explicit_null_against_stored_value_is_a_conflict():
    with pytest.raises(MaterialParameterConflictError):
        resolve_material_input(
            make_session(make_version()),
            MaterialInput(name="RC", material_version_id="ver-1", evaporative_resistance_m2pa_w=None),
        )


@pytest.mark.unit
def test_unknown_version_raises():
    with pytest.raises(MaterialVersionNotFoundError):
        resolve_material_input(make_session(None), MaterialInput(name="RC", material_version_id="ghost"))


@pytest.mark.unit
def test_legacy_version_outside_bounds_is_reported():
    with pytest.raises(MaterialVersionInvalidError, match="cannot be used"):
        material_input_from_version(make_version(evaporative_resistance_m2pa_w=5000.0))


@pytest.mark.unit
def test_display_name_is_truncated_to_input_limit():
    version = make_version(material=SimpleNamespace(name="x" * 150))
    assert len(material_input_from_version(version).name) == 100


@pytest.mark.unit
def test_request_level_resolution_only_replaces_linked_materials(person, control_material):
    request = WeatherSimulationRequest(
        start_time_local="2023-07-15T12:00:00",
        person=person,
        control_material=control_material,
        rc_material=MaterialInput(name="RC", material_version_id="ver-1"),
    )

    resolved = resolve_request_materials(make_session(make_version()), request)

    assert resolved is not request
    assert resolved.control_material is control_material
    assert resolved.rc_material.solar_reflectance == 0.92
```

### File: `backend/tests/test_materials_api.py`
```python
from types import SimpleNamespace

import pytest

from app.api import simulations as simulations_api


@pytest.mark.integration
def test_material_library_round_trip(client, monkeypatch, simulation_request):
    created = client.post(
        "/api/v1/materials",
        json={
            "name": "PR-4 Test Fabric",
            "slug": "pr-4-test-fabric",
            "institution": "Test Lab",
            "initial_version": {
                "clothing_insulation_clo": 0.4,
                "evaporative_resistance_m2pa_w": 18.0,
                "solar_reflectance": 0.92,
                "infrared_emissivity": 0.95,
                "infrared_emissivity_window": 0.97,
                "source_type": "measured",
                "parameter_sources": {
                    "solar_reflectance": {
                        "source_type": "measured",
                        "reference": "UV-Vis-NIR, 2024-03",
                    }
                },
            },
        },
    )
    assert created.status_code == 201, created.text
    version_id = created.json()["versions"][0]["id"]

    listing = client.get("/api/v1/materials/versions").json()
    assert any(item["id"] == version_id for item in listing["items"])

    simulation_input = client.get(
        f"/api/v1/materials/versions/{version_id}/simulation-input"
    ).json()
    assert simulation_input["name"] == "PR-4 Test Fabric v1"
    assert simulation_input["material_version_id"] == version_id
    assert simulation_input["infrared_emissivity_window"] == pytest.approx(0.97)

    # Hydration: only the id is sent.
    body = simulation_request.model_dump(mode="json")
    body["rc_material"] = {"name": "RC from library", "material_version_id": version_id}
    response = client.post("/api/v1/simulations/run", json=body)
    assert response.status_code == 200, response.text
    rc = response.json()["radiative_cooling"]
    assert rc["material_name"] == "RC from library"
    assert rc["clothing"]["evaporative_resistance_source"] == "material_input"
    assert rc["clothing"]["evaporative_resistance_m2pa_w"] == pytest.approx(18.0)

    # Conflict: id plus a different value.
    body["rc_material"] = {"name": "Edited", "material_version_id": version_id, "solar_reflectance": 0.5}
    response = client.post("/api/v1/simulations/run", json=body)
    assert response.status_code == 422
    assert response.json()["detail"]["code"] == "MATERIAL_PARAMETER_CONFLICT"

    # Unknown id.
    body["rc_material"] = {"name": "Ghost", "material_version_id": "does-not-exist"}
    response = client.post("/api/v1/simulations/run", json=body)
    assert response.status_code == 422
    assert response.json()["detail"]["code"] == "MATERIAL_VERSION_NOT_FOUND"

    # Job link is recorded and queryable.
    monkeypatch.setattr(
        simulations_api,
        "run_weather_simulation_task",
        SimpleNamespace(delay=lambda job_id: SimpleNamespace(id="celery-test-task")),
    )
    job = client.post(
        "/api/v1/simulations/jobs",
        json={
            "city_id": "dubai",
            "start_time_local": "2023-07-15T12:00:00",
            "duration_minutes": 120,
            "output_interval_minutes": 10,
            "person": body["person"],
            "control_material": body["control_material"],
            "rc_material": {"name": "RC", "material_version_id": version_id},
        },
    )
    assert job.status_code == 202, job.text
    assert job.json()["rc_material_version_id"] == version_id
    assert job.json()["control_material_version_id"] is None

    detail = client.get(f"/api/v1/simulations/jobs/{job.json()['id']}").json()
    assert detail["request"]["rc_material"]["solar_reflectance"] == pytest.approx(0.92)

    listed = client.get("/api/v1/simulations/jobs", params={"material_version_id": version_id}).json()
    assert any(item["id"] == job.json()["id"] for item in listed["items"])


@pytest.mark.integration
def test_version_with_unknown_provenance_key_is_rejected_on_write(client):
    response = client.post(
        "/api/v1/materials",
        json={
            "name": "Bad provenance",
            "slug": "bad-provenance",
            "initial_version": {"parameter_sources": {"not_a_field": {"source_type": "measured"}}},
        },
    )
    assert response.status_code == 422
```

### File: `backend/tests/test_materials_update_delete.py`
```python
"""Material metadata update (PATCH) and delete (DELETE)."""

from types import SimpleNamespace
from uuid import uuid4

import pytest

from app.api import simulations as simulations_api


def create_material(client) -> dict:
    suffix = uuid4().hex[:8]
    response = client.post(
        "/api/v1/materials",
        json={
            "name": f"Edit Fabric {suffix}",
            "slug": f"edit-fabric-{suffix}",
            "description": "original",
            "institution": "Test Lab",
            "initial_version": {
                "clothing_insulation_clo": 0.4,
                "solar_reflectance": 0.92,
                "infrared_emissivity": 0.95,
            },
        },
    )
    assert response.status_code == 201, response.text
    return response.json()


@pytest.mark.integration
def test_patch_changes_only_given_fields(client):
    material = create_material(client)

    response = client.patch(
        f"/api/v1/materials/{material['id']}", json={"description": "  updated  "}
    )

    assert response.status_code == 200, response.text
    body = response.json()
    assert body["description"] == "updated"
    assert body["name"] == material["name"]
    assert body["institution"] == "Test Lab"
    assert len(body["versions"]) == 1


@pytest.mark.integration
def test_patch_clears_optional_text_with_blank(client):
    material = create_material(client)
    body = client.patch(
        f"/api/v1/materials/{material['id']}", json={"institution": "   "}
    ).json()
    assert body["institution"] is None


@pytest.mark.integration
@pytest.mark.parametrize(
    "payload",
    [{"name": None}, {"name": "   "}, {"is_archived": None}, {"slug": "renamed"}],
)
def test_patch_rejects_invalid_payload(client, payload):
    material = create_material(client)
    response = client.patch(f"/api/v1/materials/{material['id']}", json=payload)
    assert response.status_code == 422


@pytest.mark.integration
def test_patch_and_delete_missing_material_return_404(client):
    assert client.patch("/api/v1/materials/nope", json={"name": "x"}).status_code == 404
    assert client.delete("/api/v1/materials/nope").status_code == 404


@pytest.mark.integration
def test_unreferenced_material_is_deleted_with_its_versions(client):
    material = create_material(client)
    version_id = material["versions"][0]["id"]

    response = client.delete(f"/api/v1/materials/{material['id']}")

    assert response.status_code == 204
    assert client.get(f"/api/v1/materials/{material['id']}").status_code == 404
    assert client.get(
        f"/api/v1/materials/versions/{version_id}/simulation-input"
    ).status_code == 404


@pytest.mark.integration
def test_referenced_material_cannot_be_deleted_but_can_be_archived(
    client, monkeypatch, simulation_request
):
    material = create_material(client)
    version_id = material["versions"][0]["id"]

    monkeypatch.setattr(
        simulations_api,
        "run_weather_simulation_task",
        SimpleNamespace(delay=lambda job_id: SimpleNamespace(id="celery-test-task")),
    )
    base = simulation_request.model_dump(mode="json")
    job = client.post(
        "/api/v1/simulations/jobs",
        json={
            "city_id": "dubai",
            "start_time_local": "2023-07-15T12:00:00",
            "duration_minutes": 120,
            "output_interval_minutes": 10,
            "person": base["person"],
            "control_material": base["control_material"],
            "rc_material": {"name": "RC", "material_version_id": version_id},
        },
    )
    assert job.status_code == 202, job.text

    blocked = client.delete(f"/api/v1/materials/{material['id']}")
    assert blocked.status_code == 409
    detail = blocked.json()["detail"]
    assert detail["code"] == "MATERIAL_IN_USE"
    assert detail["simulation_job_count"] == 1
    assert detail["global_batch_count"] == 0
    assert client.get(f"/api/v1/materials/{material['id']}").status_code == 200

    archived = client.patch(
        f"/api/v1/materials/{material['id']}", json={"is_archived": True}
    )
    assert archived.status_code == 200
    assert archived.json()["is_archived"] is True

    hidden = client.get("/api/v1/materials", params={"search": material["name"]}).json()
    assert all(item["id"] != material["id"] for item in hidden["items"])

    shown = client.get(
        "/api/v1/materials",
        params={"search": material["name"], "include_archived": "true"},
    ).json()
    assert any(item["id"] == material["id"] for item in shown["items"])

    picker = client.get(
        "/api/v1/materials/versions", params={"material_id": material["id"]}
    ).json()
    assert picker["items"] == []
```

### File: `backend/tests/test_model_parameters.py`
```python
import re

import pytest

from app.services import model_parameters as mp


@pytest.mark.unit
def test_every_parameter_has_unit_and_reference():
    for parameter in mp.list_model_parameters():
        assert parameter.unit, parameter.name
        assert parameter.reference, parameter.name


@pytest.mark.unit
def test_manifest_sha_is_stable_and_hex():
    first = mp.model_parameter_set_sha256()
    assert re.fullmatch(r"[0-9a-f]{64}", first)
    assert first == mp.model_parameter_set_sha256()


@pytest.mark.unit
def test_unknown_parameter_raises():
    with pytest.raises(KeyError, match="Unknown model parameter"):
        mp.get_parameter_value("does_not_exist")


@pytest.mark.api
def test_model_parameter_endpoint(client):
    response = client.get("/api/v1/model/parameters")
    assert response.status_code == 200
    body = response.json()
    assert body["parameter_set_version"] == mp.MODEL_PARAMETER_SET_VERSION
    assert len(body["parameters"]) == len(mp.MODEL_PARAMETERS)


@pytest.mark.api
def test_default_assumptions_endpoint(client):
    response = client.get("/api/v1/model/environment-assumptions/defaults")
    assert response.status_code == 200
    assert response.json()["sky_view_factor"] == 0.5
    
@pytest.mark.api
def test_model_metadata_endpoint(client):
    body = client.get("/api/v1/model/metadata").json()
    assert body["parameter_set_version"] == mp.MODEL_PARAMETER_SET_VERSION
    assert body["parameter_set_sha256"] == mp.model_parameter_set_sha256()


@pytest.mark.api
def test_single_parameter_endpoint(client):
    assert client.get("/api/v1/model/parameters/clo_to_si").json()["value"] == 0.155
    assert client.get("/api/v1/model/parameters/nope").status_code == 404


@pytest.mark.api
def test_material_fields_endpoint(client):
    body = client.get("/api/v1/model/material-fields").json()
    names = [f["name"] for f in body["fields"]]
    assert "evaporative_resistance_m2pa_w" in names
    assert body["fields"][0]["unit"] == "clo"
```

### File: `backend/tests/test_optimization.py`
```python
from types import SimpleNamespace

import numpy as np
import pytest
from pydantic import ValidationError

from app.api import optimizations as optimizations_api
from app.schemas.optimization import (
    DecisionVariable,
    EvaluationMetrics,
    MetricConstraint,
    OptimizationCreate,
    RequirementMapSpec,
)
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.metrics import fraction_above
from app.services.optimization.requirement_map import build_requirement_map
from app.services.optimization.runner import OptimizationCancelled, run_differential_evolution
from app.services.optimization.search_space import build_search_space
from app.services.optimization.service import estimate_optimization
from app.services.two_node import simulate_material_with_interpolator
from app.services.weather_interpolation import WeatherInterpolator
from tests.helpers.environment import LEGACY


RHO_EPS = [
    DecisionVariable(name="solar_reflectance", lower=0.3, upper=0.98),
    DecisionVariable(name="infrared_emissivity", lower=0.5, upper=0.99),
]


def make_request(person, control_material, rc_material, **overrides) -> OptimizationCreate:
    payload = dict(
        city_id="dubai", months=[7], duration_minutes=120, output_interval_minutes=10,
        person=person, control_material=control_material, base_material=rc_material,
        variables=RHO_EPS, requirement_map=RequirementMapSpec(resolution=3),
        population_multiplier=4, max_generations=2,
        environment_assumptions=LEGACY,
    )
    payload.update(overrides)
    return OptimizationCreate(**payload)


# --- metrics -----------------------------------------------------------------

@pytest.mark.unit
def test_fraction_above_is_exact_for_linear_segments():
    assert fraction_above([0, 10], [30, 40], 35) == pytest.approx(0.5)
    assert fraction_above([0, 10, 20], [36, 36, 34], 35) == pytest.approx(0.75)
    assert fraction_above([0, 10], [30, 31], 35) == 0.0


# --- schema / search space -------------------------------------------------

@pytest.mark.unit
def test_map_axes_must_be_decision_variables(person, control_material, rc_material):
    with pytest.raises(ValidationError, match="requirement_map axes"):
        make_request(person, control_material, rc_material,
                     variables=[RHO_EPS[0]], requirement_map=RequirementMapSpec())


@pytest.mark.unit
def test_single_optical_variable_is_tightened_by_fixed_partner(person, control_material, rc_material):
    base = rc_material.model_copy(
        update={"solar_reflectance": 0.8, "solar_transmittance": 0.1}
    )
    request = make_request(
        person, control_material, base,
        variables=[DecisionVariable(name="solar_reflectance", lower=0.3, upper=1.0)],
        requirement_map=None,
    )
    space = build_search_space(request)
    assert space.upper[0] == pytest.approx(0.9)
    assert space.linear_pairs == ()


@pytest.mark.unit
def test_paired_optical_variables_become_linear_constraint(person, control_material, rc_material):
    request = make_request(
        person, control_material, rc_material,
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.3, upper=1.0),
            DecisionVariable(name="solar_transmittance", lower=0.0, upper=0.5),
        ],
        requirement_map=None,
    )
    assert build_search_space(request).linear_pairs == ((0, 1),)


@pytest.mark.unit
def test_estimate_counts(person, control_material, rc_material):
    request = make_request(person, control_material, rc_material, sample_days_per_month=3)
    estimate = estimate_optimization(request)
    assert estimate.population_size == 8
    assert estimate.optimizer_evaluation_budget == 24
    assert estimate.requirement_map_evaluations == 9
    assert estimate.corner_evaluations == 4
    assert estimate.sensitivity_evaluations == 4
    assert estimate.thermal_simulation_budget == (24 + 9 + 4 + 4 + 2) * 3 + 3   # = 132


# --- evaluator (real physics on the fixture window) ------------------------

@pytest.fixture
def prepared(hourly_weather, person, control_material):
    interpolator = WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY)
    control = simulate_material_with_interpolator(120, 10, interpolator, person, control_material)
    return PreparedSample(hourly_weather.requested_start_time, 1, interpolator, control)


@pytest.mark.unit
def test_higher_reflectance_lowers_skin_temperature(prepared, person, control_material, rc_material):
    evaluator = MaterialEvaluator(make_request(person, control_material, rc_material), [prepared])

    low = evaluator.evaluate([0.3, 0.9])
    high = evaluator.evaluate([0.95, 0.9])

    assert high.mean_skin_temperature_c < low.mean_skin_temperature_c
    assert high.mean_skin_cooling_c > low.mean_skin_cooling_c
    assert 0.0 <= high.skin_exceedance_fraction <= 1.0

    count = evaluator.evaluation_count
    evaluator.evaluate([0.95, 0.9])
    assert evaluator.evaluation_count == count  # memoised


@pytest.mark.unit
def test_optically_impossible_candidate_returns_none(prepared, person, control_material, rc_material):
    request = make_request(
        person, control_material, rc_material, requirement_map=None,
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.3, upper=1.0),
            DecisionVariable(name="solar_transmittance", lower=0.0, upper=0.5),
        ],
    )
    evaluator = MaterialEvaluator(request, [prepared])
    assert evaluator.evaluate([0.8, 0.5]) is None
    assert evaluator.evaluation_count == 0


# --- runner / map with an analytic evaluator -------------------------------

class AnalyticEvaluator:
    """skin_exceedance_fraction = distance^2 to (0.8, 0.9); feasibility via
    mean_skin_cooling_c = rho + eps."""

    def __init__(self, names=("solar_reflectance", "infrared_emissivity")):
        self.names = names
        self.evaluation_count = 0

    def parameters(self, x):
        return {n: float(v) for n, v in zip(self.names, x)}

    def evaluate(self, x):
        self.evaluation_count += 1
        rho, eps = float(x[0]), float(x[1])
        distance = (rho - 0.8) ** 2 + (eps - 0.9) ** 2
        return EvaluationMetrics(
            sample_count=1, mean_skin_temperature_c=35.0, peak_skin_temperature_c=36.0,
            peak_core_temperature_c=37.5,
            skin_exceedance_fraction=distance, core_exceedance_fraction=0.0,
            skin_excess_degree_hours=distance, core_excess_degree_hours=0.0,
            mean_skin_cooling_c=rho + eps, mean_core_cooling_c=0.0,
        )


@pytest.mark.unit
def test_differential_evolution_finds_known_minimum(person, control_material, rc_material):
    request = make_request(person, control_material, rc_material,
                           population_multiplier=10, max_generations=60)
    outcome = run_differential_evolution(AnalyticEvaluator(), request)

    assert outcome.x == pytest.approx([0.8, 0.9], abs=0.02)
    assert outcome.generations == len(outcome.history) >= 1
    assert outcome.history[-1].best_feasible  # no constraints


@pytest.mark.unit
def test_cancel_from_generation_callback_stops_the_search(person, control_material, rc_material):
    request = make_request(person, control_material, rc_material, max_generations=50)

    def cancel(_record):
        raise OptimizationCancelled()

    with pytest.raises(OptimizationCancelled):
        run_differential_evolution(AnalyticEvaluator(), request, on_generation=cancel)


@pytest.mark.unit
def test_requirement_frontier(person, control_material, rc_material):
    request = make_request(
        person, control_material, rc_material,
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.5, upper=1.0),
            DecisionVariable(name="infrared_emissivity", lower=0.5, upper=1.0),
        ],
        constraints=[MetricConstraint(metric="mean_skin_cooling_c", operator=">=", threshold=1.6)],
        requirement_map=RequirementMapSpec(resolution=6),  # steps of 0.1
    )
    space = build_search_space(request)
    result = build_requirement_map(
        AnalyticEvaluator(), request, {"solar_reflectance": 0.8, "infrared_emissivity": 0.9}, space=space
    )

    frontier = {round(p.y, 2): p.minimum_x for p in result.frontier}
    assert frontier[1.0] == pytest.approx(0.6)
    assert frontier[0.6] == pytest.approx(1.0)
    assert frontier[0.5] is None
    assert result.minimum_x_at_max_y == pytest.approx(0.6)
    assert result.minimum_y_at_max_x == pytest.approx(0.6)
    assert result.required_x_at_best_y == pytest.approx(0.6)
    assert result.x_demand_direction == "increasing"
    assert result.frontier[-1].required_x == pytest.approx(0.6)

# --- API -------------------------------------------------------------------

@pytest.mark.integration
def test_optimization_api_round_trip(client, monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(
        optimizations_api, "run_optimization_task",
        SimpleNamespace(delay=lambda job_id: SimpleNamespace(id="celery-opt")),
    )
    monkeypatch.setattr(optimizations_api.celery_app.control, "revoke", lambda *a, **k: None)

    body = make_request(person, control_material, rc_material).model_dump(mode="json")

    estimate = client.post("/api/v1/optimizations/estimate", json=body)
    assert estimate.status_code == 200, estimate.text

    created = client.post("/api/v1/optimizations", json=body)
    assert created.status_code == 202, created.text
    job_id = created.json()["id"]
    assert created.json()["celery_task_id"] == "celery-opt"

    detail = client.get(f"/api/v1/optimizations/{job_id}").json()
    assert detail["status"] == "queued"
    assert detail["history"] == [] and detail["result"] is None

    cancelled = client.post(f"/api/v1/optimizations/{job_id}/cancel").json()
    assert cancelled["status"] == "cancelled"
    assert client.post(f"/api/v1/optimizations/{job_id}/cancel").status_code == 409

    bad = {**body, "city_id": "atlantis"}
    assert client.post("/api/v1/optimizations", json=bad).status_code == 422
```

### File: `backend/tests/test_optimization_export.py`
```python
import csv
import io
import zipfile

import pytest

from app.core.time import utc_now
from app.schemas.optimization import (
    CandidateEvaluation, OptimizationJobDetail, OptimizationResult, ParameterSensitivity,
    SurrogateSearchReport,
)
from app.services.optimization.export import build_optimization_export_zip, candidates_csv
from app.services.two_node import MODEL_VERSION
from tests.test_optimization import make_request
from tests.test_optimization_stage10 import metrics


def candidate(rho, eps):
    return CandidateEvaluation(parameters={"solar_reflectance": rho, "infrared_emissivity": eps},
                               metrics=metrics(), objective_value=0.1, constraint_violation=0.0, feasible=True,
                               constraint_excess={"skin_excess_degree_hours <= 0.5": -0.5}, material_demand=0.5)


@pytest.fixture
def detail(person, control_material, rc_material):
    request = make_request(person, control_material, rc_material)
    now = utc_now()
    result = OptimizationResult(
        verdict="feasible", message="ok", objective=request.objective, constraints=request.constraints,
        best=candidate(0.9, 0.95), baseline=candidate(0.9, 0.95), optical_upper_bound=candidate(0.98, 0.99),
        requirement_map=None, sample_count=3, skipped_samples=[], weather_payload_sha256={"07": "abc"},
        evaluation_count=10, simulation_count=33, generations=2, algorithm="differential_evolution",
        algorithm_message="done", elapsed_seconds=1.0, model_version=MODEL_VERSION,
        parameter_fingerprint="f" * 64,
        sensitivities=[ParameterSensitivity(name="solar_reflectance", probe_low=0.8, probe_high=0.9,
                                            full_range_effects={"mean_skin_temperature_c": -1.0})],
    )
    return OptimizationJobDetail(
        id="job", celery_task_id=None, name="export test", city_id="dubai", status="completed",
        stage="completed", progress=100, evaluation_count=10, error_message=None, created_at=now,
        updated_at=now, started_at=now, completed_at=now, request=request, history=[], result=result,
    )


@pytest.mark.unit
def test_export_zip_contains_all_tables(detail):
    with zipfile.ZipFile(io.BytesIO(build_optimization_export_zip(detail))) as archive:
        names = set(archive.namelist())
        readme = archive.read("README.md").decode()
    assert {"README.md", "candidates.csv", "history.csv", "sensitivities.csv", "result.json"} <= names
    assert "requirement-map.csv" not in names
    assert "**feasible**" in readme and "f" * 64 in readme


@pytest.mark.unit
def test_candidates_csv_has_one_row_per_role(detail):
    rows = list(csv.DictReader(io.StringIO(candidates_csv(detail))))
    assert [r["role"] for r in rows] == ["baseline", "best", "most_demanding"]
    assert float(rows[2]["solar_reflectance"]) == pytest.approx(0.98)
    assert "excess: skin_excess_degree_hours <= 0.5" in rows[0]


@pytest.mark.unit
def test_export_readme_has_search_section(detail):
    report = SurrogateSearchReport(
        strategy="surrogate_assisted",
        model_id="model-xyz",
        target_mode="anchored_residual",
        ranking="pessimistic",
        in_domain_weight_share=1.0,
        stop_reason="stalled",
        assisted_physics_evaluations=20,
        polish_physics_evaluations=70,
        physics_de_equivalent_evaluations=620,
    )
    assisted = detail.model_copy(update={"result": detail.result.model_copy(update={"search": report})})
    with zipfile.ZipFile(io.BytesIO(build_optimization_export_zip(assisted))) as archive:
        readme = archive.read("README.md").decode()
    assert "## Search" in readme
    assert "20 assisted + 70 polish" in readme
    assert "620" in readme
    assert "model-xyz" in readme

    with zipfile.ZipFile(io.BytesIO(build_optimization_export_zip(detail))) as archive:
        assert "## Search" not in archive.read("README.md").decode()
```

### File: `backend/tests/test_optimization_stage10.py`
```python
import pytest

from app.schemas.optimization import (
    DecisionVariable,
    EvaluationMetrics,
    MetricConstraint,
    RequirementMapSpec,
)
from app.services.longwave import resolve_longwave_optics
from app.services.optimization.metrics import excess_integral
from app.services.optimization.objective import (
    INFEASIBLE_OFFSET,
    ObjectiveFunction,
    constraint_violation,
)
from app.services.optimization.requirement_map import build_requirement_map
from app.services.optimization.search_space import build_search_space
from app.services.optimization.service import rank_points
from app.services.optimization.variables import candidate_material, variable_value
from tests.test_optimization import RHO_EPS, AnalyticEvaluator, make_request


def metrics(**overrides) -> EvaluationMetrics:
    values = dict(
        sample_count=1, mean_skin_temperature_c=35.0, peak_skin_temperature_c=36.0,
        peak_core_temperature_c=37.5, skin_exceedance_fraction=0.5, core_exceedance_fraction=0.0,
        skin_excess_degree_hours=0.0, core_excess_degree_hours=0.0,
        mean_skin_cooling_c=1.0, mean_core_cooling_c=0.5,
    )
    values.update(overrides)
    return EvaluationMetrics(**values)


@pytest.mark.unit
def test_excess_integral_is_exact():
    assert excess_integral([0, 10], [34, 36], 35) == pytest.approx(2.5)
    assert excess_integral([0, 10], [36, 36], 35) == pytest.approx(10.0)
    assert excess_integral([0, 10], [30, 34], 35) == 0.0


@pytest.mark.unit
def test_violation_is_normalised_and_infeasible_ranks_last(person, control_material, rc_material):
    request = make_request(
        person, control_material, rc_material,
        constraints=[MetricConstraint(metric="skin_excess_degree_hours", operator="<=", threshold=0.5)],
    )
    bad = metrics(skin_excess_degree_hours=1.0)
    good = metrics(skin_excess_degree_hours=0.2)
    assert constraint_violation(bad, request.constraints) == pytest.approx(1.0)  # 0.5 / 0.5

    objective = ObjectiveFunction(request, reference=0.2)
    params = {"solar_reflectance": 0.9, "infrared_emissivity": 0.9}
    assert objective(good, params) < INFEASIBLE_OFFSET <= objective(bad, params)


@pytest.mark.unit
def test_plateau_ties_resolve_to_least_demanding(person, control_material, rc_material):
    request = make_request(
        person, control_material, rc_material,
        constraints=[MetricConstraint(metric="skin_excess_degree_hours", operator="<=", threshold=0.1)],
    )
    points = [
        ({"solar_reflectance": 0.98, "infrared_emissivity": 0.99}, metrics()),
        ({"solar_reflectance": 0.6, "infrared_emissivity": 0.7}, metrics()),
        ({"solar_reflectance": 0.3, "infrared_emissivity": 0.5}, metrics(skin_excess_degree_hours=0.4)),
    ]
    best = rank_points(points, request)
    assert best.parameters == {"solar_reflectance": 0.6, "infrared_emissivity": 0.7}
    assert best.feasible


@pytest.mark.unit
def test_band_variables_use_band_pairs(person, control_material, rc_material):
    request = make_request(
        person, control_material, rc_material, requirement_map=None,
        variables=[
            DecisionVariable(name="infrared_emissivity_window", lower=0.5, upper=1.0),
            DecisionVariable(name="infrared_transmittance", lower=0.0, upper=0.3),
        ],
    )
    space = build_search_space(request)
    assert space.linear_pairs == ((0, 1),)          # eps_W + tau_IR <= 1
    assert space.upper[1] == pytest.approx(0.05)    # eps_N fixed at 0.95


@pytest.mark.unit
def test_gray_and_band_variables_cannot_be_combined(person, control_material, rc_material):
    with pytest.raises(ValueError, match="cannot be combined"):
        make_request(
            person, control_material, rc_material, requirement_map=None,
            variables=[
                DecisionVariable(name="infrared_emissivity", lower=0.5, upper=0.99),
                DecisionVariable(name="infrared_emissivity_window", lower=0.5, upper=0.99),
            ],
        )


@pytest.mark.unit
def test_outside_window_variable_round_trips(rc_material):
    candidate = candidate_material(
        rc_material,
        {"infrared_emissivity_window": 0.95, "infrared_emissivity_outside_window": 0.2},
    )
    optics = resolve_longwave_optics(candidate)
    assert optics.window == pytest.approx(0.95)
    assert optics.outside == pytest.approx(0.2, abs=1e-9)
    assert candidate.material_version_id is None


@pytest.mark.unit
def test_variable_value_derives_missing_evaporative_resistance(rc_material):
    assert rc_material.evaporative_resistance_m2pa_w is None
    assert variable_value(rc_material, "evaporative_resistance_m2pa_w") > 0


@pytest.mark.unit
def test_decreasing_direction_reads_largest_feasible_x(person, control_material, rc_material):
    request = make_request(
        person, control_material, rc_material,
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.5, upper=1.0, demand_direction="decreasing"),
            DecisionVariable(name="infrared_emissivity", lower=0.5, upper=1.0),
        ],
        constraints=[MetricConstraint(metric="mean_skin_cooling_c", operator=">=", threshold=1.6)],
        requirement_map=RequirementMapSpec(resolution=6),
    )
    space = build_search_space(request)
    result = build_requirement_map(
        AnalyticEvaluator(), request, {"solar_reflectance": 0.8, "infrared_emissivity": 0.9}, space=space
    )
    frontier = {round(p.y, 2): p.required_x for p in result.frontier}
    assert result.x_demand_direction == "decreasing"
    assert frontier[1.0] == pytest.approx(1.0)
    assert result.required_x_at_best_y == pytest.approx(1.0)
```

### File: `backend/tests/test_parameter_participation.py`
```python
"""Stage 2 definition of done: every input participates in the computation.

Each case perturbs exactly one input and requires the final skin temperature
to change. A parameter that is stored but never used fails here.
"""

import pytest

from app.schemas.environment import EnvironmentAssumptions
from tests.helpers.environment import legacy, physical, with_physical_series
from app.services.two_node import (
    simulate_material,
    simulate_material_with_weather,
)


THRESHOLD_C = 1e-4


def final_skin(result) -> float:
    return result.final_skin_temperature_c


MATERIAL_PERTURBATIONS = {
    "clothing_insulation_clo": 0.9,
    "evaporative_resistance_m2pa_w": 40.0,
    "clothing_area_factor": 1.4,           # Stage 3
    "solar_reflectance": 0.7,
    "solar_transmittance": 0.2,
    "infrared_emissivity": 0.5,
    "infrared_transmittance": 0.15,
    "projected_solar_area_factor": 0.4,
    "infrared_emissivity_window": 0.95,
}


@pytest.mark.unit
@pytest.mark.parametrize(("field", "value"), sorted(MATERIAL_PERTURBATIONS.items()))
def test_every_material_field_participates(
    environment, person, control_material, field, value
):
    baseline = simulate_material(60, 1, environment, person, control_material)
    perturbed = simulate_material(
        60, 1, environment, person, control_material.model_copy(update={field: value})
    )

    assert abs(final_skin(perturbed) - final_skin(baseline)) > THRESHOLD_C, (
        f"MaterialInput.{field} does not influence the result"
    )


PERSON_PERTURBATIONS = {
    "met": 1.2,
    "body_surface_area_m2": 2.4,           # Stage 3: was xfail (ADR 0001)
    "body_mass_kg": 95.0,                  # Stage 3
    "initial_core_temperature_c": 37.4,
    "initial_skin_temperature_c": 31.0,
    "position": "sitting",  # Stage 5
    "walking_speed_m_s": 1.11,
}


@pytest.mark.unit
@pytest.mark.parametrize(("field", "value"), sorted(PERSON_PERTURBATIONS.items()))
def test_every_person_field_participates(
    environment, person, control_material, field, value
):
    baseline = simulate_material(60, 1, environment, person, control_material)
    perturbed = simulate_material(
        60, 1, environment, person.model_copy(update={field: value}), control_material
    )

    assert abs(final_skin(perturbed) - final_skin(baseline)) > THRESHOLD_C

# (baseline update, perturbed update). Method-dependent parameters are tested
# with the method that uses them switched on in both runs.
ASSUMPTION_PERTURBATIONS = [
    ({}, {"mean_radiant_temperature_method": "equal_to_air"}),
    ({}, {"solar_mrt_gain_k_per_w_m2": 0.02}),
    ({}, {"solar_mrt_gain_cap_k": 5.0}),
    ({}, {"sky_temperature_method": "swinbank"}),
    ({}, {"sky_temperature_method": "fixed_offset"}),
    ({}, {"sky_offset_base_k": 8.0}),
    ({}, {"sky_offset_humidity_range_k": 2.0}),
    (
        {"sky_temperature_method": "fixed_offset"},
        {"sky_temperature_method": "fixed_offset", "fixed_sky_offset_k": 25.0},
    ),
    ({}, {"sky_view_factor": 0.2}),
    ({}, {"wind_speed_scaling_factor": 0.67}),
]

SOLAR_SPLIT = {
    "direct_normal_irradiance_w_m2": 700.0,
    "diffuse_horizontal_irradiance_w_m2": 150.0,
}

# (baseline update, perturbed update) on the fixed EnvironmentInput.
ENVIRONMENT_PERTURBATIONS = [
    ({}, SOLAR_SPLIT),
    (SOLAR_SPLIT, {**SOLAR_SPLIT, "direct_normal_irradiance_w_m2": 400.0}),
    (SOLAR_SPLIT, {**SOLAR_SPLIT, "diffuse_horizontal_irradiance_w_m2": 350.0}),
    (SOLAR_SPLIT, {**SOLAR_SPLIT, "ground_albedo": 0.6}),
]

# Stage 11/12: parameters of the physical default (ADR 0008, 0009).
PHYSICAL_PERTURBATIONS = [
    {"ground_emissivity": 0.85},
    {"ground_soil_conductance_w_m2k": 60.0},
    {"ground_albedo": 0.5},
]


@pytest.mark.unit
@pytest.mark.parametrize("perturbed_update", PHYSICAL_PERTURBATIONS)
def test_every_physical_assumption_participates(hourly_weather, person, rc_material, perturbed_update):
    weather = with_physical_series(hourly_weather)
    baseline = simulate_material_with_weather(120, 10, weather, person, rc_material, assumptions=physical())
    perturbed = simulate_material_with_weather(
        120, 10, weather, person, rc_material, assumptions=physical(**perturbed_update)
    )
    assert abs(final_skin(perturbed) - final_skin(baseline)) > THRESHOLD_C, perturbed_update


@pytest.mark.unit
@pytest.mark.parametrize("weather_update", [{"cloud_cover_percent": 80.0}, {"soil_temperature_c": 30.0}])
def test_physical_weather_variables_participate(hourly_weather, person, rc_material, weather_update):
    baseline = simulate_material_with_weather(
        120, 10, with_physical_series(hourly_weather), person, rc_material, assumptions=physical()
    )
    perturbed = simulate_material_with_weather(
        120, 10, with_physical_series(hourly_weather, **weather_update), person, rc_material,
        assumptions=physical(),
    )
    assert abs(final_skin(perturbed) - final_skin(baseline)) > THRESHOLD_C, weather_update
    
@pytest.mark.unit
@pytest.mark.parametrize(("baseline_update", "perturbed_update"), ENVIRONMENT_PERTURBATIONS)
def test_every_solar_environment_field_participates(
    environment, person, control_material, baseline_update, perturbed_update
):
    baseline = simulate_material(
        60, 1, environment.model_copy(update=baseline_update), person, control_material
    )
    perturbed = simulate_material(
        60, 1, environment.model_copy(update=perturbed_update), person, control_material
    )

    assert abs(final_skin(perturbed) - final_skin(baseline)) > THRESHOLD_C, (
        f"EnvironmentInput {perturbed_update} does not influence the result"
    )
```

### File: `backend/tests/test_physics.py`
```python
import pytest
from pydantic import ValidationError

from app.schemas.simulation import MaterialInput
from app.services.two_node import (
    calculate_fluxes,
    saturation_vapor_pressure_kpa,
)


@pytest.mark.unit
def test_saturation_pressure_increases_with_temperature():
    pressure_20 = saturation_vapor_pressure_kpa(20.0)
    pressure_30 = saturation_vapor_pressure_kpa(30.0)
    pressure_40 = saturation_vapor_pressure_kpa(40.0)

    assert pressure_20 < pressure_30 < pressure_40


@pytest.mark.unit
def test_saturation_pressure_near_reference_value():
    pressure = saturation_vapor_pressure_kpa(30.0)

    assert pressure == pytest.approx(
        4.24,
        abs=0.08,
    )


@pytest.mark.unit
def test_invalid_optical_sum_is_rejected():
    with pytest.raises(ValidationError):
        MaterialInput(
            name="Invalid material",
            clothing_insulation_clo=0.5,
            solar_reflectance=0.8,
            solar_transmittance=0.4,
            infrared_emissivity=0.9,
            projected_solar_area_factor=0.25,
            absorbed_solar_to_body_fraction=0.35,
        )


@pytest.mark.unit
def test_higher_reflectance_reduces_solar_absorption(
    environment,
    person,
    control_material,
    rc_material,
):
    control_fluxes = calculate_fluxes(
        core_temperature_c=36.8,
        skin_temperature_c=33.7,
        environment=environment,
        person=person,
        material=control_material,
    )

    rc_fluxes = calculate_fluxes(
        core_temperature_c=36.8,
        skin_temperature_c=33.7,
        environment=environment,
        person=person,
        material=rc_material,
    )

    assert (
        rc_fluxes.absorbed_solar
        < control_fluxes.absorbed_solar
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "wind_speed",
    [0.0, 0.1, 1.0, 3.0, 8.0],
)
def test_flux_calculation_is_finite(
    wind_speed,
    environment,
    person,
    control_material,
):
    modified_environment = environment.model_copy(
        update={
            "wind_speed_m_s": wind_speed,
        }
    )

    fluxes = calculate_fluxes(
        core_temperature_c=36.8,
        skin_temperature_c=33.7,
        environment=modified_environment,
        person=person,
        material=control_material,
    )

    assert fluxes.metabolism > 0
    assert fluxes.evaporation >= 0
    assert fluxes.absorbed_solar >= 0
```

### File: `backend/tests/test_planck.py`
```python
import pytest

from app.services.planck import (
    SECOND_RADIATION_CONSTANT,
    band_fraction,
    band_power_k4,
    blackbody_fraction,
    blackbody_fraction_slope,
    broadband_emissivity,
    outside_window_emissivity,
)


@pytest.mark.unit
@pytest.mark.parametrize(
    ("lambda_t", "expected"),
    [(1000.0, 0.00032), (2898.0, 0.2501), (5000.0, 0.6337), (10000.0, 0.9142)],
)
def test_blackbody_fraction_matches_tables(lambda_t, expected):
    assert blackbody_fraction(lambda_t) == pytest.approx(expected, abs=5e-4)


@pytest.mark.unit
def test_series_are_continuous_at_the_switch():
    below = blackbody_fraction(SECOND_RADIATION_CONSTANT * (1 + 1e-9))
    above = blackbody_fraction(SECOND_RADIATION_CONSTANT * (1 - 1e-9))
    assert below == pytest.approx(above, abs=1e-9)


@pytest.mark.unit
def test_fraction_limits_and_monotonicity():
    values = [blackbody_fraction(x) for x in (100, 1000, 3000, 10000, 1e5, 1e7)]
    assert values == sorted(values)
    assert values[0] == pytest.approx(0.0, abs=1e-12)
    assert values[-1] == pytest.approx(1.0, abs=1e-9)


@pytest.mark.unit
def test_slope_matches_finite_difference():
    x, h = 4000.0, 1e-3
    numeric = (blackbody_fraction(x + h) - blackbody_fraction(x - h)) / (2 * h)
    assert blackbody_fraction_slope(x) == pytest.approx(numeric, rel=1e-6)


@pytest.mark.unit
def test_window_band_fraction_near_300_k():
    assert band_fraction(300.0) == pytest.approx(0.32, abs=0.01)


@pytest.mark.unit
def test_band_power_derivative():
    t, h = 305.0, 1e-3
    numeric = (band_power_k4(t + h)[0] - band_power_k4(t - h)[0]) / (2 * h)
    assert band_power_k4(t)[1] == pytest.approx(numeric, rel=1e-6)


@pytest.mark.unit
def test_band_split_round_trip():
    broadband = broadband_emissivity(0.9, 0.3)
    assert outside_window_emissivity(broadband, 0.9) == pytest.approx(0.3, abs=1e-12)
    assert outside_window_emissivity(0.7, 0.7) == pytest.approx(0.7, abs=1e-12)
```

### File: `backend/tests/test_radiant_environment.py`
```python
import pytest

from app.schemas.environment import EnvironmentAssumptions
from app.services.environment_model import derive_environment, required_weather_variables
from app.services.ground_surface import (
    brutsaert_cloud_sky_emissivity,
    brutsaert_cloud_sky_temperature_c,
    ground_energy_residual,
    solve_ground_surface_temperature_c,
)
from app.services.weather_quality import WeatherMissingVariableError
from tests.helpers.environment import LEGACY


PHYSICAL = EnvironmentAssumptions(
    mean_radiant_temperature_method="ground_energy_balance",
    sky_temperature_method="brutsaert_cloud",
)

GROUND = dict(air_c=40.0, sky_c=25.0, ghi_w_m2=900.0, albedo=0.2,
              wind_speed_m_s=2.0, soil_c=38.0, emissivity=0.95, conductance_w_m2k=15.0)


@pytest.mark.unit
def test_defaults_need_physical_variables_and_legacy_needs_none():
    assert required_weather_variables(EnvironmentAssumptions()) == (
        "cloud_cover", "soil_temperature_0_to_7cm",
    )
    assert required_weather_variables(LEGACY) == ()


@pytest.mark.unit
def test_legacy_path_is_unchanged():
    env = derive_environment(air_temperature_c=35.0, relative_humidity_percent=40.0,
                             wind_speed_m_s=2.0, ghi_w_m2=800.0, assumptions=LEGACY)
    assert env.mean_radiant_temperature_c == pytest.approx(35.0 + 9.6)
    assert env.sky_temperature_c == pytest.approx(35.0 - (5.0 + 10.0 * 0.6))


@pytest.mark.unit
def test_brutsaert_clear_sky_value():
    # e_a = 15.8 hPa at 25 C / 50 % RH -> 1.24 (15.8 / 298.15)^(1/7) = 0.815
    assert brutsaert_cloud_sky_emissivity(25.0, 50.0, 0.0) == pytest.approx(0.815, abs=0.005)


@pytest.mark.unit
def test_overcast_sky_radiates_at_air_temperature():
    assert brutsaert_cloud_sky_temperature_c(30.0, 60.0, 100.0) == pytest.approx(30.0, abs=1e-9)


@pytest.mark.unit
def test_clouds_warm_the_sky():
    clear = brutsaert_cloud_sky_temperature_c(30.0, 40.0, 0.0)
    half = brutsaert_cloud_sky_temperature_c(30.0, 40.0, 50.0)
    assert clear < half < 30.0


@pytest.mark.unit
def test_ground_balance_closes():
    t = solve_ground_surface_temperature_c(**GROUND)
    assert ground_energy_residual(t, **GROUND) == pytest.approx(0.0, abs=1e-6)
    assert 45.0 < t < 75.0


@pytest.mark.unit
def test_ground_warms_with_sun_and_follows_soil_for_large_conductance():
    noon = solve_ground_surface_temperature_c(**GROUND)
    night = solve_ground_surface_temperature_c(**{**GROUND, "ghi_w_m2": 0.0})
    assert night < noon
    stiff = solve_ground_surface_temperature_c(**{**GROUND, "conductance_w_m2k": 200.0})
    assert abs(stiff - GROUND["soil_c"]) < abs(noon - GROUND["soil_c"])


@pytest.mark.unit
def test_physical_methods_require_their_variables():
    with pytest.raises(WeatherMissingVariableError):
        derive_environment(air_temperature_c=30.0, relative_humidity_percent=50.0,
                           wind_speed_m_s=1.0, ghi_w_m2=500.0, assumptions=PHYSICAL)


@pytest.mark.unit
def test_physical_environment_is_valid_input():
    env = derive_environment(air_temperature_c=40.0, relative_humidity_percent=20.0,
                             wind_speed_m_s=2.0, ghi_w_m2=900.0, assumptions=PHYSICAL,
                             cloud_cover_percent=0.0, soil_temperature_c=38.0)
    assert env.sky_temperature_c < 40.0 < env.mean_radiant_temperature_c
```

### File: `backend/tests/test_radiation_convention.py`
```python
import numpy as np
import pytest

from app.schemas.environment import EnvironmentAssumptions
from app.services.weather_interpolation import WeatherInterpolator
from tests.helpers.environment import legacy

def make_interpolator(convention):
    return WeatherInterpolator(
        relative_seconds=np.array([-3600.0, 0.0, 3600.0, 7200.0]),
        temperatures=np.array([30.0, 32.0, 34.0, 36.0]),
        humidities=np.array([40.0] * 4),
        wind_speeds=np.array([1.0] * 4),
        ghi_values=np.array([200.0, 600.0, 800.0, 700.0]),
        assumptions=legacy(radiation_time_convention=convention),
    )


@pytest.mark.unit
def test_step_convention_conserves_hourly_irradiation():
    interp = make_interpolator("preceding_hour_mean_step")
    # Hour ending at t=3600 s has mean 800 W/m^2 -> 800 * 3600 J/m^2.
    ts = np.linspace(1.0, 3600.0, 3600)
    energy = np.trapezoid([interp.environment_at(t).solar_radiation_w_m2 for t in ts], ts)
    assert energy == pytest.approx(800.0 * 3599.0, rel=1e-6)


@pytest.mark.unit
def test_step_convention_leaves_instantaneous_variables_linear():
    interp = make_interpolator("preceding_hour_mean_step")
    env = interp.environment_at(1800.0)
    assert env.air_temperature_c == pytest.approx(33.0)   # still linear
    assert env.solar_radiation_w_m2 == pytest.approx(800.0)  # step


@pytest.mark.unit
def test_default_convention_is_unchanged_legacy_behaviour():
    interp = make_interpolator("instantaneous_linear")
    assert interp.environment_at(1800.0).solar_radiation_w_m2 == pytest.approx(700.0)
    assert "approximation" in " ".join(EnvironmentAssumptions().describe())
    assert EnvironmentAssumptions().radiation_time_convention == "instantaneous_linear"
```

### File: `backend/tests/test_result_export.py`
```python
import csv
import io
import json
from types import SimpleNamespace

import pytest

from app.services.result_export import (
    CSV_HEADERS,
    export_result_csv,
    export_result_json,
)


EXPECTED_HEADERS = CSV_HEADERS  # single source of truth


def make_point(
    *,
    minute, core_temperature_c, skin_temperature_c, convection_w_m2,
    longwave_radiation_w_m2, evaporation_w_m2, absorbed_solar_w_m2,
    maximum_evaporation_w_m2=None, skin_wettedness=None,
    clothing_surface_temperature_c=None,
):
    return SimpleNamespace(
        minute=minute,
        core_temperature_c=core_temperature_c,
        skin_temperature_c=skin_temperature_c,
        convection_w_m2=convection_w_m2,
        longwave_radiation_w_m2=longwave_radiation_w_m2,
        evaporation_w_m2=evaporation_w_m2,
        absorbed_solar_w_m2=absorbed_solar_w_m2,
        maximum_evaporation_w_m2=maximum_evaporation_w_m2,
        skin_wettedness=skin_wettedness,
        clothing_surface_temperature_c=clothing_surface_temperature_c,
    )

@pytest.mark.unit
def test_missing_stage_3_diagnostics_export_as_blank_cells():
    rows = list(csv.reader(io.StringIO(export_result_csv(make_export_result()))))
    assert rows[1][13:] == [""] * 22

@pytest.mark.unit
def test_stage_3_diagnostics_are_exported_when_present():
    point = make_point(
        minute=0, core_temperature_c=36.8, skin_temperature_c=33.7,
        convection_w_m2=1.0, longwave_radiation_w_m2=1.0, evaporation_w_m2=1.0,
        absorbed_solar_w_m2=1.0, maximum_evaporation_w_m2=120.0,
        skin_wettedness=0.25, clothing_surface_temperature_c=35.1,
    )
    rows = list(csv.reader(io.StringIO(export_result_csv(
        make_export_result(control_points=[point], rc_points=[point])
    ))))
    assert float(rows[1][13]) == pytest.approx(120.0)
    assert float(rows[1][15]) == pytest.approx(0.25)
    assert float(rows[1][17]) == pytest.approx(35.1)

def make_export_result(
    *,
    control_points=None,
    rc_points=None,
):
    """Create the minimal result object needed for CSV export."""
    if control_points is None:
        control_points = [
            make_point(
                minute=0,
                core_temperature_c=36.8,
                skin_temperature_c=33.7,
                convection_w_m2=12.5,
                longwave_radiation_w_m2=8.1,
                evaporation_w_m2=20.0,
                absorbed_solar_w_m2=100.0,
            )
        ]

    if rc_points is None:
        rc_points = [
            make_point(
                minute=0,
                core_temperature_c=36.7,
                skin_temperature_c=32.9,
                convection_w_m2=13.5,
                longwave_radiation_w_m2=10.2,
                evaporation_w_m2=18.0,
                absorbed_solar_w_m2=25.0,
            )
        ]

    return SimpleNamespace(
        control=SimpleNamespace(time_series=control_points),
        radiative_cooling=SimpleNamespace(time_series=rc_points),
    )


@pytest.mark.unit
def test_result_csv_contains_expected_headers():
    result = make_export_result()

    csv_text = export_result_csv(result)
    rows = list(csv.reader(io.StringIO(csv_text)))

    assert rows[0] == EXPECTED_HEADERS
    assert "control_clothing_surface_temperature_c" in rows[0]
    assert "rc_set_temperature_c" in rows[0]
    assert "rc_cumulative_skin_excess_degree_hours" in rows[0]
    assert len(rows[0]) == 1 + 2 * 17



@pytest.mark.unit
def test_result_csv_contains_control_and_rc_values():
    result = make_export_result()

    csv_text = export_result_csv(result)
    rows = list(csv.reader(io.StringIO(csv_text)))

    assert len(rows) == 2

    data_row = rows[1]

    assert float(data_row[0]) == pytest.approx(0.0)

    assert float(data_row[1]) == pytest.approx(36.8)
    assert float(data_row[2]) == pytest.approx(33.7)

    assert float(data_row[3]) == pytest.approx(36.7)
    assert float(data_row[4]) == pytest.approx(32.9)

    assert float(data_row[5]) == pytest.approx(12.5)
    assert float(data_row[6]) == pytest.approx(13.5)

    assert float(data_row[7]) == pytest.approx(8.1)
    assert float(data_row[8]) == pytest.approx(10.2)

    assert float(data_row[9]) == pytest.approx(20.0)
    assert float(data_row[10]) == pytest.approx(18.0)

    assert float(data_row[11]) == pytest.approx(100.0)
    assert float(data_row[12]) == pytest.approx(25.0)


@pytest.mark.unit
def test_result_csv_with_empty_time_series_contains_only_headers():
    result = make_export_result(
        control_points=[],
        rc_points=[],
    )

    csv_text = export_result_csv(result)
    rows = list(csv.reader(io.StringIO(csv_text)))

    assert rows == [EXPECTED_HEADERS]


@pytest.mark.unit
def test_result_csv_rejects_different_time_series_lengths():
    result = make_export_result(
        control_points=[
            make_point(
                minute=0,
                core_temperature_c=36.8,
                skin_temperature_c=33.7,
                convection_w_m2=12.5,
                longwave_radiation_w_m2=8.1,
                evaporation_w_m2=20.0,
                absorbed_solar_w_m2=100.0,
            )
        ],
        rc_points=[],
    )

    with pytest.raises(ValueError):
        export_result_csv(result)


@pytest.mark.unit
def test_result_json_serializes_model_dump_as_unicode():
    payload = {
        "city": "dubai",
        "duration_minutes": 120,
        "warning": "warning",
    }

    result = SimpleNamespace(
        model_dump=lambda *, mode: payload,
    )

    json_text = export_result_json(result)
    decoded = json.loads(json_text)

    assert decoded == payload
    assert "dubai" in json_text
    assert "warning" in json_text
    assert "\\u" not in json_text
    assert "\n" in json_text
```

### File: `backend/tests/test_result_storage.py`
```python
import gzip
import json
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from app.services import result_storage


class FakeSimulationResult:
    """Provides the minimum interface required for save_simulation_result."""

    def __init__(self, payload):
        self.payload = payload
        self.requested_mode = None

    def model_dump(self, *, mode):
        self.requested_mode = mode
        return self.payload


@pytest.mark.unit
def test_save_simulation_result_creates_gzip_json_file(
    tmp_path,
    monkeypatch,
):
    result_directory = tmp_path / "results"

    monkeypatch.setattr(
        result_storage.settings,
        "result_directory",
        result_directory,
    )

    payload = {
        "city": "Dubai",
        "duration_minutes": 120,
        "warning": "warning",
    }
    result = FakeSimulationResult(payload)

    saved_path = result_storage.save_simulation_result(
        job_id="job-123",
        result=result,
    )

    assert saved_path == result_directory / "job-123.json.gz"
    assert saved_path.exists()
    assert saved_path.is_file()

    with gzip.open(
        saved_path,
        mode="rt",
        encoding="utf-8",
    ) as file:
        saved_payload = json.load(file)

    assert saved_payload == payload
    assert result.requested_mode == "json"


@pytest.mark.unit
def test_save_simulation_result_creates_missing_directory(
    tmp_path,
    monkeypatch,
):
    result_directory = (
        tmp_path
        / "nested"
        / "simulation"
        / "results"
    )

    assert not result_directory.exists()

    monkeypatch.setattr(
        result_storage.settings,
        "result_directory",
        result_directory,
    )

    result = FakeSimulationResult(
        {
            "city": "Dubai",
            "duration_minutes": 60,
        }
    )

    saved_path = result_storage.save_simulation_result(
        job_id="directory-test",
        result=result,
    )

    assert result_directory.exists()
    assert saved_path.exists()


@pytest.mark.unit
def test_save_simulation_result_removes_temporary_file(
    tmp_path,
    monkeypatch,
):
    monkeypatch.setattr(
        result_storage.settings,
        "result_directory",
        tmp_path,
    )

    result = FakeSimulationResult(
        {
            "city": "Tokyo",
            "warning": "",
        }
    )

    saved_path = result_storage.save_simulation_result(
        job_id="atomic-test",
        result=result,
    )

    temporary_path = tmp_path / "atomic-test.tmp.json.gz"

    assert saved_path.exists()
    assert not temporary_path.exists()


@pytest.mark.unit
def test_save_simulation_result_preserves_unicode(
    tmp_path,
    monkeypatch,
):
    monkeypatch.setattr(
        result_storage.settings,
        "result_directory",
        tmp_path,
    )

    payload = {
        "city": "taipei",
        "environment_model_note": "Simulation results test",
        "warning": "high temperature warning",
    }
    result = FakeSimulationResult(payload)

    saved_path = result_storage.save_simulation_result(
        job_id="unicode-test",
        result=result,
    )

    with gzip.open(
        saved_path,
        mode="rt",
        encoding="utf-8",
    ) as file:
        raw_json = file.read()

    assert "taipei" in raw_json
    assert "Simulation results test" in raw_json
    assert "high temperature warning" in raw_json
    assert "\\u81fa" not in raw_json

    assert json.loads(raw_json) == payload


@pytest.mark.unit
def test_save_simulation_result_replaces_existing_file(
    tmp_path,
    monkeypatch,
):
    monkeypatch.setattr(
        result_storage.settings,
        "result_directory",
        tmp_path,
    )

    old_result = FakeSimulationResult(
        {
            "city": "Old city",
            "duration_minutes": 30,
        }
    )
    new_result = FakeSimulationResult(
        {
            "city": "New city",
            "duration_minutes": 120,
        }
    )

    first_path = result_storage.save_simulation_result(
        job_id="same-job",
        result=old_result,
    )
    second_path = result_storage.save_simulation_result(
        job_id="same-job",
        result=new_result,
    )

    assert first_path == second_path

    with gzip.open(
        second_path,
        mode="rt",
        encoding="utf-8",
    ) as file:
        saved_payload = json.load(file)

    assert saved_payload == {
        "city": "New city",
        "duration_minutes": 120,
    }


@pytest.mark.unit
def test_load_simulation_result_reads_and_validates_payload(
    tmp_path,
    monkeypatch,
):
    result_path = tmp_path / "load-test.json.gz"

    payload = {
        "city": "Dubai",
        "duration_minutes": 120,
        "warning": "",
    }

    with gzip.open(
        result_path,
        mode="wt",
        encoding="utf-8",
    ) as file:
        json.dump(
            payload,
            file,
            ensure_ascii=False,
        )

    expected_result = object()
    model_validate = Mock(
        return_value=expected_result
    )

    fake_response_model = SimpleNamespace(
        model_validate=model_validate
    )

    monkeypatch.setattr(
        result_storage,
        "WeatherSimulationResponse",
        fake_response_model,
    )

    loaded_result = (
        result_storage.load_simulation_result(
            str(result_path)
        )
    )

    assert loaded_result is expected_result
    model_validate.assert_called_once_with(payload)


@pytest.mark.unit
def test_load_simulation_result_raises_for_missing_file(
    tmp_path,
):
    missing_path = (
        tmp_path / "does-not-exist.json.gz"
    )

    with pytest.raises(
        FileNotFoundError,
        match="The result file does not exist",
    ):
        result_storage.load_simulation_result(
            str(missing_path)
        )
```

### File: `backend/tests/test_robustness.py`
```python
from contextlib import nullcontext
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from app.api import robustness as robustness_api
from app.models.optimization_job import OptimizationJob
from app.models.robustness import RobustnessStudy
from app.schemas.optimization import (
    CandidateEvaluation, OptimizationResult, ParameterSensitivity, RequirementMapResult,
)
from app.schemas.robustness import AssumptionVariant, RobustnessStudyCreate, apply_variant
from app.services.optimization.robustness import (
    VariantRun, build_cross_evaluation, build_robustness_result, parameter_stability, requirement_envelopes,
)
from app.services.two_node import MODEL_VERSION
from app.worker import robustness_tasks
from tests.test_optimization import make_request
from tests.test_optimization_stage10 import metrics

REFERENCE = AssumptionVariant(key="reference", label="Reference")
SHADED = AssumptionVariant(key="shaded", label="Shaded",
                           environment_overrides={"mean_radiant_temperature_method": "equal_to_air"})


def candidate(rho, eps, *, objective=0.1, feasible=True, violation=0.0):
    return CandidateEvaluation(parameters={"solar_reflectance": rho, "infrared_emissivity": eps},
                               metrics=metrics(), objective_value=objective, constraint_violation=violation,
                               feasible=feasible, material_demand=0.5)


def optimization_result(base, rho, eps, *, effect=-1.0, required_x=0.8, verdict="feasible"):
    grid = RequirementMapResult(
        x_variable="solar_reflectance", y_variable="infrared_emissivity", x_values=[0.3, 0.98],
        y_values=[0.5, 0.99], cells=[[None, None], [None, None]], frontier=[], minimum_x_at_max_y=required_x,
        minimum_y_at_max_x=None, fixed_parameters={}, required_x_at_best_y=required_x,
    )
    return OptimizationResult(
        verdict=verdict, message="", objective=base.objective, constraints=base.constraints,
        best=candidate(rho, eps), baseline=candidate(0.9, 0.95), optical_upper_bound=None,
        requirement_map=grid, sample_count=1, skipped_samples=[], weather_payload_sha256={},
        evaluation_count=1, simulation_count=1, generations=1, algorithm="differential_evolution",
        algorithm_message="", elapsed_seconds=0.0, model_version=MODEL_VERSION, parameter_fingerprint="f" * 64,
        sensitivities=[ParameterSensitivity(name="solar_reflectance", probe_low=0.8, probe_high=0.9,
                                            full_range_effects={"skin_excess_degree_hours": effect})],
    )


@pytest.fixture
def base(person, control_material, rc_material):
    return make_request(person, control_material, rc_material)


def run(base, variant, result):
    return VariantRun(variant, apply_variant(base, variant), f"job-{variant.key}", "completed", result)


# --- schema -------------------------------------------------------------------

@pytest.mark.unit
def test_variant_changes_only_assumptions(base):
    child = apply_variant(base, SHADED)
    assert child.environment_assumptions.mean_radiant_temperature_method == "equal_to_air"
    assert child.variables == base.variables and child.objective == base.objective
    assert child.name.endswith("[shaded]")


@pytest.mark.unit
@pytest.mark.parametrize("variants, message", [
    ([REFERENCE, AssumptionVariant(key="x", label="x", environment_overrides={"made_up": 1})], "variant x"),
    ([REFERENCE, AssumptionVariant(key="x", label="x", person_overrides={"height": 1.8})], "unknown person"),
    ([REFERENCE, AssumptionVariant(key="x", label="x", environment_overrides={"sky_view_factor": 2})], "variant x"),
    ([REFERENCE, REFERENCE], "unique"),
    ([REFERENCE, AssumptionVariant(key="baseline", label="b")], "reserved"),
])
def test_invalid_studies_are_rejected(base, variants, message):
    with pytest.raises(ValidationError, match=message):
        RobustnessStudyCreate(base=base, variants=variants)


@pytest.mark.unit
def test_surrogate_initialization_is_rejected(person, control_material, rc_material):
    base = make_request(person, control_material, rc_material, initialization="surrogate", surrogate_model_id="m")
    with pytest.raises(ValidationError, match="Latin hypercube"):
        RobustnessStudyCreate(base=base, variants=[REFERENCE, SHADED])


@pytest.mark.unit
def test_surrogate_assisted_search_is_rejected(person, control_material, rc_material):
    base = make_request(
        person, control_material, rc_material,
        search_mode="surrogate_assisted", surrogate_model_id="m",
    )
    with pytest.raises(ValidationError, match="physics search"):
        RobustnessStudyCreate(base=base, variants=[REFERENCE, SHADED])


# --- aggregation ------------------------------------------------------------------

@pytest.mark.unit
def test_parameter_stability_and_effect_direction(base):
    runs = [run(base, REFERENCE, optimization_result(base, 0.90, 0.95, effect=-1.0)),
            run(base, SHADED, optimization_result(base, 0.92, 0.60, effect=+1.0))]
    by_name = {p.name: p for p in parameter_stability(base, runs, 0.1)}

    rho, eps = by_name["solar_reflectance"], by_name["infrared_emissivity"]
    assert rho.stable and rho.relative_spread == pytest.approx(0.02 / 0.68, abs=1e-6)
    assert rho.direction == "mixed" and rho.effect_signs == {"reference": -1, "shaded": 1}
    assert not eps.stable and eps.direction == "flat"


@pytest.mark.unit
def test_requirement_envelope_takes_most_demanding_reading(base):
    runs = [run(base, REFERENCE, optimization_result(base, 0.9, 0.95, required_x=0.8)),
            run(base, SHADED, optimization_result(base, 0.9, 0.95, required_x=0.9))]
    x = next(e for e in requirement_envelopes(base, runs) if e.axis == "x")
    assert x.envelope == pytest.approx(0.9) and x.unreachable_in == []

    runs[1] = run(base, SHADED, optimization_result(base, 0.9, 0.95, required_x=None))
    x = next(e for e in requirement_envelopes(base, runs) if e.axis == "x")
    assert x.envelope == pytest.approx(0.8) and x.unreachable_in == ["shaded"]


@pytest.mark.unit
def test_cross_evaluation_prefers_design_feasible_everywhere(base):
    designs = {"baseline": {"solar_reflectance": 0.9, "infrared_emissivity": 0.95},
               "a": {"solar_reflectance": 0.95, "infrared_emissivity": 0.6},
               "b": {"solar_reflectance": 0.97, "infrared_emissivity": 0.9}}
    table = {("baseline", "a"): (1.0, True), ("baseline", "b"): (1.2, True),
             ("a", "a"): (0.5, True), ("a", "b"): (0.4, False),
             ("b", "a"): (0.6, True), ("b", "b"): (0.7, True)}

    def evaluate(design, variant):
        objective, feasible = table[design, variant]
        p = designs[design]
        return candidate(p["solar_reflectance"], p["infrared_emissivity"], objective=objective,
                         feasible=feasible, violation=0.0 if feasible else 0.3)

    cross = build_cross_evaluation(base, designs, ["a", "b"], evaluate)
    assert cross.robust_design == "b" and cross.robust_basis == "feasible_everywhere"
    assert cross.max_regret["b"] == pytest.approx(0.2)        # (0.6 - 0.5) / 0.5
    assert cross.max_regret["baseline"] == pytest.approx(1.0)
    assert cross.feasible_everywhere == {"baseline": True, "a": False, "b": True}


@pytest.mark.unit
def test_result_reports_identical_variants(base):
    duplicate = AssumptionVariant(key="copy", label="Copy")
    study = RobustnessStudyCreate(base=base, variants=[REFERENCE, duplicate], cross_evaluate=False)
    runs = [run(base, REFERENCE, optimization_result(base, 0.9, 0.95)),
            run(base, duplicate, optimization_result(base, 0.9, 0.95))]
    result = build_robustness_result(study, runs, None)
    assert result.verdict_consistent
    assert any("identical environment" in w for w in result.warnings)


# --- API and coordination -------------------------------------------------------------

@pytest.fixture
def no_broker(monkeypatch):
    counter = iter(range(1000))
    monkeypatch.setattr(robustness_api, "run_optimization_task",
                        SimpleNamespace(delay=lambda job_id: SimpleNamespace(id=f"celery-{next(counter)}")))
    monkeypatch.setattr(robustness_api, "advance_robustness_study_task", SimpleNamespace(delay=lambda *a: None))
    monkeypatch.setattr(robustness_api.celery_app.control, "revoke", lambda *a, **k: None)


def create(client, base, **extra):
    body = {"base": base.model_dump(mode="json"), "variants": [REFERENCE.model_dump(), SHADED.model_dump()],
            "cross_evaluate": False, **extra}
    response = client.post("/api/v1/robustness-studies", json=body)
    assert response.status_code == 202, response.text
    return response.json()


@pytest.mark.integration
def test_presets_and_estimate(client, base):
    catalog = client.get("/api/v1/robustness-studies/variant-presets").json()
    assert {"reference", "legacy", "shaded"} <= {p["key"] for p in catalog["presets"]}
    body = {"base": base.model_dump(mode="json"), "variants": [REFERENCE.model_dump(), SHADED.model_dump()]}
    estimate = client.post("/api/v1/robustness-studies/estimate", json=body).json()
    assert estimate["variant_count"] == 2 and estimate["cross_evaluation_simulations"] > 0


@pytest.mark.integration
def test_create_cancel_and_advance(client, db_session, monkeypatch, base, no_broker):
    study = create(client, base)
    detail = client.get(f"/api/v1/robustness-studies/{study['id']}").json()
    assert [c["variant_key"] for c in detail["children"]] == ["reference", "shaded"]
    assert all(c["status"] == "queued" for c in detail["children"])

    assert client.post(f"/api/v1/robustness-studies/{study['id']}/cancel").json()["status"] == "cancelling"
    monkeypatch.setattr(robustness_tasks, "SessionLocal", lambda: nullcontext(db_session))
    assert robustness_tasks.advance_study(study["id"])["status"] == "cancelled"


@pytest.mark.integration
def test_completed_children_produce_a_result(client, db_session, monkeypatch, base, no_broker):
    study = create(client, base)
    children = db_session.query(OptimizationJob).filter_by(robustness_study_id=study["id"]).all()
    for job, (rho, eps) in zip(sorted(children, key=lambda j: j.variant_key), [(0.9, 0.95), (0.92, 0.6)]):
        job.status, job.progress = "completed", 100
        job.result_json = optimization_result(base, rho, eps).model_dump(mode="json")
    db_session.commit()

    monkeypatch.setattr(robustness_tasks, "SessionLocal", lambda: nullcontext(db_session))
    assert robustness_tasks.advance_study(study["id"])["status"] == "completed"

    db_session.expire_all()
    row = db_session.get(RobustnessStudy, study["id"])
    assert row.progress == 100 and len(row.result_json["outcomes"]) == 2
    assert row.result_json["conclusions"]

    export = client.get(f"/api/v1/robustness-studies/{study['id']}/export")
    assert export.status_code == 200 and export.headers["content-type"] == "application/zip"
    
@pytest.mark.unit
def test_children_follow_request_order_not_insertion_order(base):
    from datetime import datetime, timezone
    from app.services.optimization.robustness_jobs import study_to_detail

    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    request = RobustnessStudyCreate(base=base, variants=[REFERENCE, SHADED], cross_evaluate=False)
    study = RobustnessStudy(id="s", name="s", status="running", stage="optimizing", progress=0,
                            request_json=request.model_dump(mode="json"), created_at=now, updated_at=now)
    children = [
        OptimizationJob(id=f"{key}-id", name=key, city_id="dubai", status="queued", stage="queued",
                        progress=0, evaluation_count=0, request_json={}, robustness_study_id="s",
                        variant_key=key, created_at=now)
        for key in ("shaded", "reference")  # reversed on purpose; "reference-id" < "shaded-id" would also pass by id
    ]
    children[0].id, children[1].id = "a", "b"  # make the id tie-break contradict the request order
    assert [c.variant_key for c in study_to_detail(study, children).children] == ["reference", "shaded"]
```

### File: `backend/tests/test_route_registration.py`
```python
"""Tests for duplicate API route registration."""

from collections import Counter

from fastapi import routing as fastapi_routing
from fastapi.routing import APIRoute

from app.main import app


def test_method_and_path_pairs_are_unique() -> None:
    route_pairs: list[tuple[str, str]] = []

    if hasattr(fastapi_routing, "iter_route_contexts"):
        for ctx in fastapi_routing.iter_route_contexts(app.routes):
            if not isinstance(ctx.original_route, APIRoute):
                continue

            for method in ctx.methods or set():
                if method in {"HEAD", "OPTIONS"}:
                    continue

                route_pairs.append((method, ctx.path))
    else:
        for route in app.routes:
            if not isinstance(route, APIRoute):
                continue

            for method in route.methods or set():
                if method in {"HEAD", "OPTIONS"}:
                    continue

                route_pairs.append((method, route.path))

    assert len(route_pairs) >= 100, (
        f"Expected included API routers to be enumerated, got only {len(route_pairs)} route(s)"
    )

    counts = Counter(route_pairs)

    duplicates = sorted(
        route_pair
        for route_pair, count in counts.items()
        if count > 1
    )

    assert not duplicates, (
        f"Duplicate route registrations were found: {duplicates}"
    )
```

### File: `backend/tests/test_scenario_summary.py`
```python
import pytest

from app.schemas.simulation import WeatherSimulationRequest
from app.services.scenario_summary import (
    ScenarioPairingError,
    build_simulation_summary,
    pair_scenarios,
)
from app.services.two_node import simulate_material
from app.services.weather_simulation import execute_weather_simulation_with_weather
from tests.helpers.environment import with_physical_series

@pytest.mark.unit
def test_average_is_time_weighted_not_arithmetic(environment, person, control_material, rc_material):
    control = simulate_material(120, 10, environment, person, control_material)
    rc = simulate_material(120, 10, environment, person, rc_material)

    summary = build_simulation_summary(control, rc)
    paired = pair_scenarios(control, rc)

    arithmetic = sum(paired.skin_c) / len(paired.skin_c)
    trapezoid = (sum(paired.skin_c) - 0.5 * (paired.skin_c[0] + paired.skin_c[-1])) / (
        len(paired.skin_c) - 1
    )

    assert summary.average_skin_temperature_improvement_c == pytest.approx(trapezoid, abs=1e-4)
    assert summary.average_skin_temperature_improvement_c != pytest.approx(arithmetic, abs=1e-4)
    assert summary.averaging_method == "time_weighted_trapezoid"


@pytest.mark.unit
def test_single_run_and_annual_sample_agree(hourly_weather, person, control_material, rc_material):
    """The same weather window must give the same average in both pipelines."""
    from app.services.scenario_summary import pair_scenarios

    request = WeatherSimulationRequest(
        city_id="dubai",
        start_time_local=hourly_weather.requested_start_time,
        duration_minutes=120,
        output_interval_minutes=10,
        person=person,
        control_material=control_material,
        rc_material=rc_material,
    )
    single = execute_weather_simulation_with_weather(
        request=request, weather=with_physical_series(hourly_weather), city_name="Dubai"
    )
    paired = pair_scenarios(single.control, single.radiative_cooling)  # what climate_adaptation uses

    assert single.summary.average_skin_temperature_improvement_c == pytest.approx(
        round(paired.average_skin_c, 4)
    )


@pytest.mark.unit
def test_mismatched_time_axis_is_rejected(environment, person, control_material):
    a = simulate_material(60, 1, environment, person, control_material)
    b = simulate_material(60, 2, environment, person, control_material)
    with pytest.raises(ScenarioPairingError):
        pair_scenarios(a, b)
```

### File: `backend/tests/test_solar.py`
```python
import pytest
from pydantic import ValidationError

from app.schemas.simulation import EnvironmentInput, MaterialInput
from app.services.solar import solar_load
from app.services.two_node import effective_radiation_area_ratio


@pytest.mark.unit
def test_without_split_ghi_is_beam_on_projected_area(control_material):
    load = solar_load(
        EnvironmentInput(solar_radiation_w_m2=800.0),
        control_material,
        effective_radiation_area_ratio("standing"),
    )

    assert load.split_available is False
    assert load.incident_w_m2 == pytest.approx(0.25 * 800.0)
    assert load.sky_diffuse_w_m2 == 0.0
    assert load.ground_reflected_w_m2 == 0.0
    # rho = 0.4, tau = 0 -> alpha = 0.6
    assert load.absorbed_by_textile_w_m2 == pytest.approx(0.6 * 200.0)
    assert load.transmitted_to_skin_w_m2 == 0.0


@pytest.mark.unit
def test_split_components_follow_ashrae_55_geometry(control_material):
    environment = EnvironmentInput(
        solar_radiation_w_m2=900.0,
        direct_normal_irradiance_w_m2=700.0,
        diffuse_horizontal_irradiance_w_m2=200.0,
        sky_view_factor=0.5,
        ground_albedo=0.2,
    )

    load = solar_load(environment, control_material, 0.73)

    assert load.split_available is True
    assert load.direct_w_m2 == pytest.approx(0.25 * 700.0)
    assert load.sky_diffuse_w_m2 == pytest.approx(0.5 * 0.73 * 0.5 * 200.0)
    assert load.ground_reflected_w_m2 == pytest.approx(0.5 * 0.73 * 0.2 * 900.0)
    assert load.incident_w_m2 == pytest.approx(
        load.direct_w_m2 + load.sky_diffuse_w_m2 + load.ground_reflected_w_m2
    )


@pytest.mark.unit
def test_partial_split_is_rejected():
    with pytest.raises(ValidationError, match="supplied together"):
        EnvironmentInput(direct_normal_irradiance_w_m2=500.0)


@pytest.mark.unit
def test_transmittance_routes_solar_to_skin():
    material = MaterialInput(name="sheer", solar_reflectance=0.5, solar_transmittance=0.3)

    load = solar_load(EnvironmentInput(solar_radiation_w_m2=800.0), material, 0.73)

    assert load.transmitted_to_skin_w_m2 == pytest.approx(0.3 * 200.0)
    assert load.absorbed_by_textile_w_m2 == pytest.approx(0.2 * 200.0)
    assert load.entering_system_w_m2 == pytest.approx(0.5 * 200.0)


@pytest.mark.unit
def test_posture_selects_radiation_area_ratio():
    assert effective_radiation_area_ratio("standing") == pytest.approx(0.73)
    assert effective_radiation_area_ratio("sitting") == pytest.approx(0.70)
```

### File: `backend/tests/test_spectral_summary.py`
```python
import pytest

from app.services.spectral_summary import summarize_ir_spectrum


def spectrum(fn, start=2.0, stop=25.0, step=0.01):
    count = int(round((stop - start) / step)) + 1
    return [
        {"wavelength_um": round(start + i * step, 4), "value": fn(start + i * step)}
        for i in range(count)
    ]


@pytest.mark.unit
def test_constant_spectrum():
    summary = summarize_ir_spectrum(spectrum(lambda _: 0.9), spectrum_type="mir_emissivity", temperature_k=305)
    assert summary.window_average == pytest.approx(0.9, abs=1e-4)
    assert summary.outside_window_average == pytest.approx(0.9, abs=1e-4)
    assert summary.window_coverage == pytest.approx(1.0)
    assert summary.broadband_coverage < 1.0


@pytest.mark.unit
def test_selective_step_spectrum():
    summary = summarize_ir_spectrum(
        spectrum(lambda w: 0.95 if 8.0 <= w <= 13.0 else 0.1),
        spectrum_type="mir_emissivity", temperature_k=305,
    )
    assert summary.window_average == pytest.approx(0.95, abs=0.01)
    assert summary.outside_window_average == pytest.approx(0.1, abs=0.01)


@pytest.mark.integration
def test_band_summary_endpoint_rejects_solar_spectra(client):
    response = client.get("/api/v1/materials/versions/x/spectra/solar_reflectance/band-summary")
    assert response.status_code == 422
```

### File: `backend/tests/test_spectrum_parser.py`
```python
import pytest

from app.services.spectrum_parser import (
    parse_spectrum_csv,
)


@pytest.mark.unit
def test_parse_valid_spectrum_csv():
    content = (
        "wavelength_um,value\n"
        "0.3,0.91\n"
        "0.5,0.92\n"
        "1.0,0.93\n"
    ).encode("utf-8")

    result = parse_spectrum_csv(content)

    assert len(result.points) == 3
    assert (
        result.minimum_wavelength_um
        == pytest.approx(0.3)
    )
    assert (
        result.maximum_wavelength_um
        == pytest.approx(1.0)
    )


@pytest.mark.unit
def test_reject_value_above_one():
    content = (
        "wavelength_um,value\n"
        "0.3,0.9\n"
        "0.5,1.2\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="0 and 1",
    ):
        parse_spectrum_csv(content)


@pytest.mark.unit
def test_reject_unsorted_wavelengths():
    content = (
        "wavelength_um,value\n"
        "1.0,0.9\n"
        "0.5,0.8\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="strictly increasing",
    ):
        parse_spectrum_csv(content)

import hashlib

from app.services import spectrum_parser


@pytest.mark.unit
def test_parse_spectrum_returns_checksum():
    content = (
        "wavelength_um,value\n"
        "0.3,0.9\n"
        "0.5,0.8\n"
    ).encode("utf-8")

    result = parse_spectrum_csv(content)

    assert result.checksum_sha256 == (
        hashlib.sha256(content).hexdigest()
    )


@pytest.mark.unit
def test_parse_normalizes_header_names():
    content = (
        " Wavelength µm , Reflectance \n"
        "0.3,0.9\n"
        "0.5,0.8\n"
    ).encode("utf-8")

    result = parse_spectrum_csv(content)

    assert len(result.points) == 2


@pytest.mark.unit
def test_reject_empty_spectrum():
    with pytest.raises(
        ValueError,
        match="empty",
    ):
        parse_spectrum_csv(b"")


@pytest.mark.unit
def test_reject_non_utf8_spectrum():
    with pytest.raises(
        ValueError,
        match="UTF-8",
    ):
        parse_spectrum_csv(b"\xff\xfe\xfa")


@pytest.mark.unit
def test_reject_missing_wavelength_column():
    content = (
        "frequency,value\n"
        "1.0,0.9\n"
        "2.0,0.8\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="wavelength_um",
    ):
        parse_spectrum_csv(content)


@pytest.mark.unit
def test_reject_missing_value_column():
    content = (
        "wavelength_um,measurement\n"
        "0.3,0.9\n"
        "0.5,0.8\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="'value'",
    ):
        parse_spectrum_csv(content)


@pytest.mark.unit
@pytest.mark.parametrize(
    "row",
    [
        "not-a-number,0.8",
        "0.3,not-a-number",
    ],
)
def test_reject_invalid_numeric_values(row):
    content = (
        "wavelength_um,value\n"
        f"{row}\n"
        "0.5,0.7\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="invalid values",
    ):
        parse_spectrum_csv(content)


@pytest.mark.unit
@pytest.mark.parametrize(
    ("row", "message"),
    [
        ("nan,0.8", "wavelength"),
        ("0.3,nan", "spectrum value"),
        ("-0.3,0.8", "positive"),
        ("0.3,-0.1", "between 0 and 1"),
    ],
)
def test_reject_invalid_spectrum_ranges(
    row,
    message,
):
    content = (
        "wavelength_um,value\n"
        f"{row}\n"
        "0.5,0.7\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match=message,
    ):
        parse_spectrum_csv(content)


@pytest.mark.unit
def test_reject_single_data_point():
    content = (
        "wavelength_um,value\n"
        "0.3,0.9\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="at least two",
    ):
        parse_spectrum_csv(content)


@pytest.mark.unit
def test_reject_file_above_size_limit(
    monkeypatch,
):
    monkeypatch.setattr(
        spectrum_parser,
        "MAX_SPECTRUM_FILE_SIZE",
        10,
    )

    with pytest.raises(
        ValueError,
        match="2 MB",
    ):
        spectrum_parser.parse_spectrum_csv(
            b"x" * 11
        )


@pytest.mark.unit
def test_reject_too_many_points(
    monkeypatch,
):
    monkeypatch.setattr(
        spectrum_parser,
        "MAX_SPECTRUM_POINTS",
        2,
    )

    content = (
        "wavelength_um,value\n"
        "0.1,0.9\n"
        "0.2,0.8\n"
        "0.3,0.7\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="cannot exceed",
    ):
        spectrum_parser.parse_spectrum_csv(
            content
        )

@pytest.mark.unit
def test_header_only_file_reports_too_few_points():
    with pytest.raises(ValueError, match="at least two"):
        parse_spectrum_csv(b"wavelength_um,value\n")
```

### File: `backend/tests/test_stage12_defaults.py`
```python
from datetime import datetime

import pytest

from app.schemas.environment import EnvironmentAssumptions, preset_assumptions
from app.schemas.simulation import MaterialInput, PersonInput, WeatherSimulationRequest
from app.services.stored_requests import load_stored_request
from tests.helpers.environment import LEGACY


@pytest.mark.unit
def test_default_is_open_ground_physical():
    assert EnvironmentAssumptions() == preset_assumptions("open_ground_physical")
    assert EnvironmentAssumptions().mean_radiant_temperature_method == "ground_energy_balance"


@pytest.mark.unit
def test_unknown_preset_is_rejected():
    with pytest.raises(ValueError):
        preset_assumptions("tropical_canyon")


@pytest.mark.unit
def test_pre_stage2_request_loads_as_legacy():
    material = MaterialInput(name="m")
    payload = WeatherSimulationRequest(
        start_time_local=datetime(2023, 7, 15, 12), person=PersonInput(),
        control_material=material, rc_material=material,
    ).model_dump(mode="json")
    payload.pop("environment_assumptions")
    assert load_stored_request(WeatherSimulationRequest, payload).environment_assumptions == LEGACY


@pytest.mark.unit
def test_explicit_stored_assumptions_are_kept():
    material = MaterialInput(name="m")
    payload = WeatherSimulationRequest(
        start_time_local=datetime(2023, 7, 15, 12), person=PersonInput(),
        control_material=material, rc_material=material,
        environment_assumptions=EnvironmentAssumptions(),
    ).model_dump(mode="json")
    loaded = load_stored_request(WeatherSimulationRequest, payload)
    assert loaded.environment_assumptions.mean_radiant_temperature_method == "ground_energy_balance"
```

### File: `backend/tests/test_stage13_fixes.py`
```python
from contextlib import nullcontext
from datetime import timedelta
from importlib.util import find_spec
from types import SimpleNamespace
from uuid import uuid4

import pytest

from app.core.time import utc_now
from app.models.global_batch import GlobalBatchJob, GlobalCityResult
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.global_batch import GlobalBatchCreate
from app.services import model_parameters as mp
from app.services.global_batch_export import build_readme_text
from app.worker import tasks


@pytest.mark.integration
def test_reaper_requeues_city_on_its_batch_queue(db_session, monkeypatch, person, control_material, rc_material):
    request = GlobalBatchCreate(city_ids=["dubai"], execution_profile="large", person=person,
                                control_material=control_material, rc_material=rc_material)
    batch = GlobalBatchJob(id=str(uuid4()), status="running", stage="analyzing_cities", progress=0,
                           total_city_count=1, request_json=request.model_dump(mode="json"))
    db_session.add(batch)
    db_session.flush()
    city = GlobalCityResult(id=str(uuid4()), batch_id=batch.id, city_id="dubai", city_name="Dubai",
                            country="UAE", latitude=25.2, longitude=55.3, status="running", stage="x",
                            progress=10, retry_count=0, lease_owner="dead",
                            lease_expires_at=utc_now() - timedelta(minutes=10))
    db_session.add(city)
    db_session.commit()

    calls: list[dict] = []
    monkeypatch.setattr(tasks, "SessionLocal", lambda: nullcontext(db_session))
    monkeypatch.setattr(tasks.run_global_city_analysis_task, "apply_async", lambda **kw: calls.append(kw))

    tasks.reap_expired_leases()

    assert calls == [{"args": [city.id], "queue": "global_large"}]


@pytest.mark.unit
def test_readme_reports_stored_environment():
    physical = SimpleNamespace(id="b", status="completed",
                               request_json={"environment_assumptions": EnvironmentAssumptions().model_dump(mode="json")})
    legacy = SimpleNamespace(id="b", status="completed", request_json={})
    assert "ground_energy_balance / brutsaert_cloud" in build_readme_text(physical)
    assert "air_plus_solar_linear / humidity_offset" in build_readme_text(legacy)


@pytest.mark.unit
def test_parameter_set_version_matches_adr_0008():
    assert mp.MODEL_PARAMETER_SET_VERSION == "6.0.0"
    assert "brutsaert_coefficient" in mp.MODEL_PARAMETERS


@pytest.mark.unit
def test_stale_environment_module_is_removed():
    assert find_spec("app.services.environment") is None
```

### File: `backend/tests/test_stage15_anchors.py`
```python
from datetime import date

import numpy as np
import pandas as pd
import pytest

from app.schemas.surrogate import SurrogatePredictRequest
from app.services.optimization import evaluator as evaluator_module
from app.services.surrogate.anchors import ANCHOR_COLUMNS
from app.services.surrogate.features import WEATHER_FEATURES
from app.services.surrogate.generation import (
    ANCHOR_FRAME_COLUMNS, LABEL_COLUMNS, generate_anchor_chunk, generate_chunk,
)
from app.services.surrogate.inference import predict_from_weather
from app.services.surrogate.predictor import predict_table
from app.services.surrogate.registry import load_bundle, save_bundle
from app.services.surrogate.training import ANCHORED, attach_anchors, build_bundle, train_and_validate
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider
from tests.test_surrogate_core import fast_training, make_spec

BASE_RHO, BASE_EPS = 0.92, 0.95  # rc_material fixture


def day_offset_frames(seed: int = 0) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Labels carry a per-day offset that the weather features cannot see.

    This is the failure mode of Stage 14 (absolute level of a 2 h transient not
    explained by window means). The anchor of each day reveals the offset.
    """
    rng = np.random.default_rng(seed)
    rows, anchors = [], []
    for city, latitude in (("a", 25.0), ("b", 10.0), ("c", -20.0), ("d", 40.0)):
        for month in range(1, 13):
            for day in (5, 20):
                sample_date = f"2023-{month:02d}-{day:02d}"
                offset = float(rng.normal(0.0, 1.0))
                weather = {name: float(rng.normal()) for name in WEATHER_FEATURES}
                anchor_y = offset + 2 * BASE_RHO + 0.4 * BASE_EPS
                anchors.append({"city_id": city, "sample_date": sample_date,
                                **{column: anchor_y for column in ANCHOR_COLUMNS}})
                for index in range(16):
                    rho, eps = rng.uniform(0.3, 0.98), rng.uniform(0.05, 0.99)
                    y = offset + 2 * rho + 0.4 * eps + rng.normal(0.0, 0.01)
                    rows.append({"city_id": city, "latitude": latitude, "month": month,
                                 "sample_date": sample_date, "weight_days": 15, "material_index": index,
                                 **weather, "solar_reflectance": rho, "infrared_emissivity": eps,
                                 **{t: y for t in LABEL_COLUMNS}})
    return pd.DataFrame(rows), pd.DataFrame(anchors)


def anchored_bundle(person, control_material, rc_material, targets=("mean_skin_cooling_c",), **spec_overrides):
    spec = make_spec(person, control_material, rc_material, **spec_overrides)
    frame, anchors = day_offset_frames()
    training = fast_training(feature_set="base", target_mode=ANCHORED, validation_splits=[],
                             targets=list(targets))
    outcome = train_and_validate(frame, spec, training, anchors=anchors)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="anchored", dataset_id="d")
    bundle["feature_ranges"] = {name: (-1e9, 1e9) for name in bundle["feature_ranges"]}
    bundle["context_domain"] = None
    return bundle


@pytest.mark.unit
def test_anchored_residual_removes_unobserved_day_effect(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    frame, anchors = day_offset_frames()

    absolute = train_and_validate(frame, spec, fast_training(feature_set="base", validation_splits=["leave_one_city"]))
    anchored = train_and_validate(
        frame, spec,
        fast_training(feature_set="base", target_mode=ANCHORED, validation_splits=["leave_one_city"]),
        anchors=anchors,
    )

    def mae(outcome):
        return outcome.report.splits[0].metrics[0].mae

    assert mae(anchored) < 0.25 * mae(absolute)
    assert anchored.report.target_mode == ANCHORED
    assert set(ANCHOR_COLUMNS) <= set(anchored.feature_columns)
    assert set(ANCHOR_COLUMNS) <= set(anchored.feature_ranges)


@pytest.mark.unit
def test_attach_anchors_requires_every_day():
    frame, anchors = day_offset_frames()
    with pytest.raises(ValueError, match="backfill"):
        attach_anchors(frame, None)
    with pytest.raises(ValueError, match="no anchor"):
        attach_anchors(frame, anchors.iloc[1:])


@pytest.mark.unit
def test_predictor_returns_native_units(person, control_material, rc_material):
    bundle = anchored_bundle(person, control_material, rc_material)
    frame, anchors = day_offset_frames(seed=3)  # unseen offsets
    table = attach_anchors(frame.head(64), anchors)
    point, lower, upper = predict_table(bundle, table)["mean_skin_cooling_c"]
    assert np.all(lower <= point) and np.all(point <= upper)
    assert np.mean(np.abs(point - table["mean_skin_cooling_c"].to_numpy())) < 0.15


@pytest.mark.integration
@pytest.mark.asyncio
async def test_chunk_anchors_match_backfill(monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", SyntheticWeatherProvider())
    spec = make_spec(person, control_material, rc_material, duration_minutes=60)

    chunk = await generate_chunk(spec, "dubai", 7)
    backfill = await generate_anchor_chunk(spec, "dubai", 7)

    assert chunk.simulation_count == 18
    assert list(chunk.anchors.columns) == list(ANCHOR_FRAME_COLUMNS)
    assert len(chunk.anchors) == 1
    assert backfill.simulation_count == 2
    pd.testing.assert_frame_equal(chunk.anchors, backfill.anchors)


@pytest.mark.unit
def test_format_two_bundles_still_load(tmp_path):
    path = tmp_path / "format2.joblib"
    sha = save_bundle({"format": 2}, path)
    assert load_bundle(str(path), sha)["format"] == 2


@pytest.mark.unit
def test_anchored_prediction_simulates_context_once_then_caches(hourly_weather, person, control_material, rc_material):
    bundle = anchored_bundle(person, control_material, rc_material)
    request = SurrogatePredictRequest(city_id="dubai", sample_date=date(2023, 7, 15),
                                      materials=[{"solar_reflectance": 0.9, "infrared_emissivity": 0.9}])

    first = predict_from_weather(bundle=bundle, model_id="anchored", model_name="t", accepted=True,
                                 request=request, weather=hourly_weather)
    second = predict_from_weather(bundle=bundle, model_id="anchored", model_name="t", accepted=True,
                                  request=request, weather=hourly_weather)

    assert first.target_mode == ANCHORED
    assert first.context_simulations == 2 and second.context_simulations == 0
    prediction = first.predictions[0]
    assert prediction.source == "surrogate"
    value = prediction.surrogate["mean_skin_cooling_c"]
    assert value.lower <= value.value <= value.upper
```

### File: `backend/tests/test_stage15_api.py`
```python
from types import SimpleNamespace

import pytest

from app.api import surrogates as surrogates_api
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.two_node import MODEL_VERSION
from tests.test_optimization import make_request
from tests.test_surrogate_core import make_spec


def seed_dataset(session, spec, *, status="completed", anchored=False) -> SurrogateDataset:
    dataset = SurrogateDataset(
        name="d", status=status, spec_json=spec.model_dump(mode="json"), context_sha256=context_sha256(spec),
        model_version=MODEL_VERSION, parameter_fingerprint=current_fingerprint(spec),
        total_chunks=1, completed_chunks=1, valid_material_count=16,
    )
    session.add(dataset)
    session.flush()
    session.add(SurrogateDatasetChunk(
        dataset_id=dataset.id, city_id="dubai", year=spec.year, month=7, status="completed", file_path="/tmp/part.parquet",
        anchor_file_path="/tmp/anchors.parquet" if anchored else None,
    ))
    session.commit()
    return dataset


@pytest.mark.integration
def test_anchored_training_requires_anchors(client, db_session, person, control_material, rc_material):
    dataset = seed_dataset(db_session, make_spec(person, control_material, rc_material))
    response = client.post("/api/v1/surrogate/models",
                           json={"name": "m", "dataset_id": dataset.id, "target_mode": "anchored_residual"})
    assert response.status_code == 409
    assert "backfill" in response.json()["detail"]


@pytest.mark.integration
def test_backfill_submits_missing_chunks_only(client, db_session, monkeypatch, person, control_material, rc_material):
    dataset = seed_dataset(db_session, make_spec(person, control_material, rc_material))
    calls: list[list] = []
    monkeypatch.setattr(surrogates_api, "group",
                        lambda tasks: SimpleNamespace(apply_async=lambda: calls.append(list(tasks))))

    response = client.post(f"/api/v1/surrogate/datasets/{dataset.id}/backfill-anchors")

    assert response.status_code == 202, response.text
    assert len(calls) == 1 and len(calls[0]) == 1


@pytest.mark.integration
def test_backfill_refuses_running_dataset(client, db_session, person, control_material, rc_material):
    dataset = seed_dataset(db_session, make_spec(person, control_material, rc_material), status="running")
    assert client.post(f"/api/v1/surrogate/datasets/{dataset.id}/backfill-anchors").status_code == 409


@pytest.mark.integration
def test_screening_requires_an_accepted_model(client, db_session, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    model = SurrogateModel(
        name="m", status="completed", accepted=False, training_spec_json={"target_mode": "anchored_residual"},
        spec_json=spec.model_dump(mode="json"), targets_json=["mean_skin_cooling_c"],
        context_sha256=context_sha256(spec), model_version=MODEL_VERSION,
        parameter_fingerprint=current_fingerprint(spec), bundle_format=3,
    )
    db_session.add(model)
    db_session.commit()

    response = client.post("/api/v1/surrogate/screenings", json={
        "model_id": model.id, "city_ids": ["dubai"], "material_count": 64,
        "objective": {"metric": "mean_skin_cooling_c", "sense": "maximize"},
    })
    assert response.status_code == 409

    context = client.get(f"/api/v1/surrogate/models/{model.id}/context")
    assert context.status_code == 200
    assert context.json()["duration_minutes"] == spec.duration_minutes


@pytest.mark.integration
def test_optimization_with_unknown_surrogate_is_rejected(client, person, control_material, rc_material):
    body = make_request(person, control_material, rc_material, initialization="surrogate",
                        surrogate_model_id="does-not-exist").model_dump(mode="json")
    assert client.post("/api/v1/optimizations/estimate", json=body).status_code == 404
```

### File: `backend/tests/test_stage15_screening.py`
```python
from types import SimpleNamespace

import numpy as np
import pytest
from pydantic import ValidationError

from app.schemas.optimization import DecisionVariable, MetricConstraint, OptimizationObjective
from app.schemas.surrogate import ScreeningCreate
from app.services.optimization import evaluator as evaluator_module
from app.services.surrogate.screening import (
    Accumulator, ScreeningInputs, estimate_screening, run_screening, score, screening_variables, validate_metrics,
)
from tests.test_stage15_anchors import anchored_bundle
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider
from tests.test_surrogate_core import make_spec


def screening_request(**overrides) -> ScreeningCreate:
    payload = dict(model_id="m", city_ids=["dubai"], year=2023, months=[7], sample_days_per_month=1,
                   material_count=64, top_k=3, audit_count=2,
                   objective=OptimizationObjective(metric="mean_skin_cooling_c", sense="maximize"))
    payload.update(overrides)
    return ScreeningCreate(**payload)


@pytest.mark.unit
def test_accumulator_weighted_mean_and_max():
    accumulator = Accumulator(["mean_skin_cooling_c", "peak_core_temperature_c"], 2)
    one, two = np.array([1.0, 2.0]), np.array([3.0, 0.0])
    accumulator.add(1, {m: (one, one, one) for m in accumulator.metrics})
    accumulator.add(3, {m: (two, two, two) for m in accumulator.metrics})
    result = accumulator.result()
    np.testing.assert_allclose(result["mean_skin_cooling_c"][0], [2.5, 0.5])
    np.testing.assert_allclose(result["peak_core_temperature_c"][0], [3.0, 2.0])


@pytest.mark.unit
def test_feasibility_first_ranking_and_pessimistic_bounds():
    request = SimpleNamespace(
        objective=OptimizationObjective(metric="mean_skin_cooling_c", sense="maximize"),
        constraints=[MetricConstraint(metric="peak_core_temperature_c", operator="<=", threshold=38.0)],
    )
    variables = [DecisionVariable(name="solar_reflectance", lower=0.3, upper=0.98)]
    parameters = [{"solar_reflectance": v} for v in (0.5, 0.7, 0.9)]
    values = {
        "mean_skin_cooling_c": (np.array([3.0, 2.0, 1.0]), np.array([2.5, 1.9, 0.9]), np.array([3.5, 2.1, 1.1])),
        "peak_core_temperature_c": (np.array([38.5, 37.8, 37.0]), np.array([38.4, 37.5, 36.9]),
                                    np.array([38.6, 38.2, 37.1])),
    }
    assert score(values, request, parameters, variables, "point").order().tolist() == [1, 2, 0]
    assert score(values, request, parameters, variables, "pessimistic").order().tolist() == [2, 1, 0]


@pytest.mark.unit
def test_screening_ranges_must_lie_inside_the_model(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    narrowed = screening_variables(spec, [DecisionVariable(name="solar_reflectance", lower=0.8, upper=0.98)])
    assert [v.name for v in narrowed] == ["solar_reflectance", "infrared_emissivity"]
    assert narrowed[0].lower == 0.8
    with pytest.raises(ValueError, match="inside the model range"):
        screening_variables(spec, [DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.98)])
    with pytest.raises(ValueError, match="not variables"):
        screening_variables(spec, [DecisionVariable(name="clothing_insulation_clo", lower=0.2, upper=0.8)])


@pytest.mark.unit
def test_metrics_must_be_surrogate_targets():
    with pytest.raises(ValueError, match="not surrogate targets"):
        validate_metrics(SimpleNamespace(objective=OptimizationObjective(metric="skin_excess_degree_hours"),
                                         constraints=[]), ["mean_skin_cooling_c"])
    validate_metrics(SimpleNamespace(objective=OptimizationObjective(metric="material_demand"), constraints=[]),
                     ["mean_skin_cooling_c"])


@pytest.mark.unit
def test_screening_material_count_is_validated():
    with pytest.raises(ValidationError, match="power of two"):
        screening_request(material_count=100)
    with pytest.raises(ValidationError, match="power of two"):
        screening_request(material_count=32)


@pytest.mark.unit
def test_screening_estimate(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    estimate = estimate_screening(screening_request(), spec, anchored=True)
    assert estimate.sample_count == 1
    assert estimate.context_simulations == 2
    assert estimate.verification_simulations == 3 + 2 + 1
    assert estimate.full_physics_equivalent_simulations == estimate.valid_material_count + 2


@pytest.mark.integration
@pytest.mark.asyncio
async def test_screening_verifies_top_audit_and_base(monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", SyntheticWeatherProvider())
    bundle = anchored_bundle(person, control_material, rc_material, duration_minutes=60)

    result = await run_screening(ScreeningInputs(request=screening_request(), bundle=bundle, model_id="m"))

    roles = [c.role for c in result.candidates]
    assert roles.count("top") == 3 and roles.count("audit") == 2 and roles[-1] == "base"
    assert all(c.physics is not None for c in result.candidates)
    assert [c.surrogate_rank for c in result.candidates if c.role == "top"] == [1, 2, 3]
    assert result.context_simulations == 2
    assert result.verification_simulations == 6
    assert result.valid_material_count + result.rejected_material_count == 64
    assert result.recommended is not None
    assert result.recommended.physics_rank == 1 and result.recommended.role != "base"
    assert result.target_mode == "anchored_residual"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_screening_refuses_when_every_day_is_out_of_domain(monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", SyntheticWeatherProvider())
    bundle = anchored_bundle(person, control_material, rc_material, duration_minutes=60)
    bundle = {**bundle, "feature_ranges": {**bundle["feature_ranges"], "air_temperature_mean_c": (-100.0, -99.0)}}

    with pytest.raises(RuntimeError, match="outside the surrogate training domain"):
        await run_screening(ScreeningInputs(request=screening_request(), bundle=bundle, model_id="m"))
```

### File: `backend/tests/test_stage15_warm_start.py`
```python
import numpy as np
import pytest
from pydantic import ValidationError

from app.schemas.optimization import DecisionVariable
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.runner import run_differential_evolution
from app.services.optimization.search_space import build_search_space
from app.services.optimization.warm_start import (
    build_warm_start, compatibility_issues, mix_population, population_size,
)
from app.services.surrogate.training import build_bundle, train_and_validate
from app.services.two_node import simulate_material_with_interpolator
from app.services.weather_interpolation import WeatherInterpolator
from tests.helpers.environment import LEGACY
from tests.test_optimization import AnalyticEvaluator, make_request
from tests.test_stage15_anchors import day_offset_frames
from tests.test_surrogate_core import fast_training, make_spec

TARGETS = ["mean_skin_cooling_c", "skin_excess_degree_hours"]


@pytest.fixture
def prepared_sample(hourly_weather, person, control_material):
    interpolator = WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY)
    control = simulate_material_with_interpolator(120, 10, interpolator, person, control_material)
    return PreparedSample(hourly_weather.requested_start_time, 1, interpolator, control)


@pytest.fixture
def absolute_bundle(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    frame, _ = day_offset_frames()
    training = fast_training(feature_set="base", validation_splits=[], targets=TARGETS)
    outcome = train_and_validate(frame, spec, training)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="m", dataset_id="d")
    bundle["feature_ranges"] = {name: (-1e9, 1e9) for name in bundle["feature_ranges"]}
    bundle["context_domain"] = None
    return bundle


@pytest.mark.unit
def test_matching_context_has_no_issues(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    request = make_request(person, control_material, rc_material)
    assert compatibility_issues(spec, TARGETS, request) == []


@pytest.mark.unit
def test_incompatible_context_is_reported(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    request = make_request(
        person, control_material, rc_material, duration_minutes=60, requirement_map=None,
        variables=[DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.98)],
    )
    joined = " ".join(compatibility_issues(spec, ["mean_skin_cooling_c"], request))
    assert "duration_minutes" in joined
    assert "exceeds the model range" in joined
    assert "not surrogate targets" in joined


@pytest.mark.unit
def test_surrogate_initialization_is_validated(person, control_material, rc_material):
    with pytest.raises(ValidationError, match="surrogate_model_id"):
        make_request(person, control_material, rc_material, initialization="surrogate")
    with pytest.raises(ValidationError, match="power of two"):
        make_request(person, control_material, rc_material, initialization="surrogate",
                     surrogate_model_id="m", surrogate_candidate_count=1000)


@pytest.mark.unit
def test_mix_population_puts_ranked_points_first():
    ranked = np.array([[0.5, 0.6], [0.7, 0.8], [0.9, 0.9]])
    lower, upper = np.array([0.3, 0.5]), np.array([0.98, 0.99])
    population = mix_population(ranked, lower, upper, size=8, fraction=0.25, seed=1)
    assert population.shape == (8, 2)
    np.testing.assert_allclose(population[:2], ranked[:2])
    assert (population >= lower).all() and (population <= upper).all()


@pytest.mark.unit
def test_differential_evolution_accepts_initial_population(person, control_material, rc_material):
    request = make_request(person, control_material, rc_material, population_multiplier=4,
                           max_generations=3, secondary_demand_weight=0.0)
    init = mix_population(np.array([[0.8, 0.9]]), np.array([0.3, 0.5]), np.array([0.98, 0.99]), 8, 0.5, 0)
    outcome = run_differential_evolution(AnalyticEvaluator(), request, init=init)
    best = outcome.history[0].best_parameters
    assert best["solar_reflectance"] == pytest.approx(0.8, abs=1e-9)
    assert best["infrared_emissivity"] == pytest.approx(0.9, abs=1e-9)


@pytest.mark.unit
def test_warm_start_population_is_inside_the_search_space(prepared_sample, absolute_bundle, person,
                                                          control_material, rc_material):
    request = make_request(person, control_material, rc_material, initialization="surrogate",
                           surrogate_model_id="m", surrogate_candidate_count=64)
    evaluator = MaterialEvaluator(request, [prepared_sample])

    warm = build_warm_start(request, evaluator, [prepared_sample], absolute_bundle, "m")

    space = build_search_space(request)
    assert warm.population.shape == (population_size(request), 2)
    assert (warm.population >= space.lower - 1e-12).all() and (warm.population <= space.upper + 1e-12).all()
    assert warm.report["strategy"] == "surrogate"
    assert warm.report["surrogate_members"] == 4 and warm.report["lhs_members"] == 4
    assert warm.report["in_domain_samples"] == 1
    assert evaluator.evaluation_count == 0  # ranking uses no physics evaluation of candidates


@pytest.mark.unit
def test_warm_start_falls_back_when_out_of_domain(prepared_sample, absolute_bundle, person,
                                                  control_material, rc_material):
    bundle = {**absolute_bundle,
              "feature_ranges": {**absolute_bundle["feature_ranges"], "air_temperature_mean_c": (-100.0, -99.0)}}
    request = make_request(person, control_material, rc_material, initialization="surrogate",
                           surrogate_model_id="m", surrogate_candidate_count=64)
    warm = build_warm_start(request, MaterialEvaluator(request, [prepared_sample]), [prepared_sample], bundle, "m")
    assert warm.population is None
    assert warm.report["strategy"] == "latinhypercube"
    assert "fell back" in warm.report["warnings"][0]
```

### File: `backend/tests/test_stage16_acceptance.py`
```python
from types import SimpleNamespace

import numpy as np
import pytest

from app.schemas.surrogate import RankingMetrics, SplitReport, SurrogateTrainingCreate, TargetMetrics
from app.services.surrogate.context import current_fingerprint
from app.services.surrogate.jobs import model_accepted_uses, model_is_usable
from app.services.surrogate.training import acceptance_checks, accepted_uses, ranking_metrics, train_and_validate
from app.services.two_node import MODEL_VERSION
from tests.test_surrogate_core import fast_training, make_spec, synthetic_frame

TARGET = "mean_skin_cooling_c"


def metric(mae: float, coverage: float = 0.85) -> TargetMetrics:
    return TargetMetrics(target=TARGET, count=10, mae=mae, rmse=mae, r2=None,
                         interval_coverage=coverage, mean_interval_width=0.1)


def split(**overrides) -> SplitReport:
    values = dict(split="leave_one_city", fold_count=4, metrics=[metric(0.3)], group_mae={},
                  in_domain_share=0.8, in_domain_metrics=[metric(0.04)],
                  ranking=[RankingMetrics(target=TARGET, day_count=10, median_spearman=0.95,
                                          mean_top1_regret=0.02, p90_top1_regret=0.04)])
    values.update(overrides)
    return SplitReport(**values)


TRAINING = SurrogateTrainingCreate(dataset_id="d", targets=[TARGET])


@pytest.mark.unit
def test_ranking_metrics_perfect_and_reversed():
    days = np.array(["d1"] * 10 + ["d2"] * 10 + ["flat"] * 10)
    y = np.concatenate([np.arange(10.0), np.arange(10.0), np.zeros(10)])
    perfect = ranking_metrics(TARGET, days, y, y)
    reversed_ = ranking_metrics(TARGET, days, y, -y)
    assert perfect.day_count == 2  # the constant day is skipped
    assert perfect.median_spearman == pytest.approx(1.0) and perfect.mean_top1_regret == 0.0
    assert reversed_.median_spearman == pytest.approx(-1.0) and reversed_.mean_top1_regret == pytest.approx(9.0)
    assert ranking_metrics("peak_core_temperature_c", days, y, -y).mean_top1_regret == pytest.approx(9.0)


@pytest.mark.unit
def test_in_domain_basis_accepts_what_all_rows_reject():
    assert accepted_uses(acceptance_checks([split()], TRAINING)) == ["prediction", "ranking"]
    all_rows = TRAINING.model_copy(update={"acceptance_basis": "all"})
    assert accepted_uses(acceptance_checks([split()], all_rows)) == ["ranking"]


@pytest.mark.unit
def test_low_in_domain_share_rejects_every_use():
    assert accepted_uses(acceptance_checks([split(in_domain_share=0.3)], TRAINING)) == []


@pytest.mark.unit
def test_ranking_needs_small_regret_and_coverage():
    bad_regret = split(ranking=[RankingMetrics(target=TARGET, day_count=10, median_spearman=0.95,
                                               mean_top1_regret=0.2, p90_top1_regret=0.3)])
    assert "ranking" not in accepted_uses(acceptance_checks([bad_regret], TRAINING))
    low_coverage = split(in_domain_metrics=[metric(0.04, coverage=0.5)])
    assert accepted_uses(acceptance_checks([low_coverage], TRAINING)) == []


@pytest.mark.unit
def test_training_reports_domain_and_ranking(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    outcome = train_and_validate(synthetic_frame(), spec, fast_training(validation_splits=["leave_one_city"]))
    report = outcome.report.splits[0]
    assert report.in_domain_share is not None and 0.0 < report.in_domain_share <= 1.0
    assert set(report.group_in_domain_share) == {"a", "b", "c", "d"}
    assert report.ranking and report.ranking[0].median_spearman > 0.9
    assert "ranking" in outcome.report.accepted_uses
    assert outcome.context_domain is not None


@pytest.mark.unit
def test_model_uses(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)

    def model(**overrides):
        values = dict(status="completed", accepted=False, accepted_uses=None, bundle_format=4,
                      model_version=MODEL_VERSION, parameter_fingerprint=current_fingerprint(spec),
                      spec_json=spec.model_dump(mode="json"))
        values.update(overrides)
        return SimpleNamespace(**values)

    assert model_accepted_uses(model(accepted=True)) == ["prediction"]
    ranking_only = model(accepted_uses=["ranking"])
    assert model_is_usable(ranking_only, "ranking") and not model_is_usable(ranking_only, "prediction")
    assert model_is_usable(model(accepted=True), "ranking")
    assert not model_is_usable(model(accepted_uses=["ranking"], model_version="0.0.0"))
```

### File: `backend/tests/test_stage16_domain.py`
```python
from datetime import date

import numpy as np
import pandas as pd
import pytest

from app.schemas.surrogate import CURRENT_BUNDLE_FORMAT, SurrogatePredictRequest
from app.services.surrogate.domain import (
    ContextDomain, box_mask, bundle_context_domain, day_table, fit_context_domain,
)
from app.services.surrogate.features import WEATHER_FEATURES
from app.services.surrogate.inference import CONTEXT_DISTANCE, predict_from_weather, sample_domain_violations
from app.services.surrogate.training import build_bundle, train_and_validate
from tests.test_surrogate_core import fast_training, make_spec, synthetic_frame


def diagonal_days(count: int = 80) -> pd.DataFrame:
    t = np.linspace(0.0, 1.0, count)
    return pd.DataFrame({"city_id": [f"c{i % 4}" for i in range(count)],
                         "sample_date": [f"d{i}" for i in range(count)], "a": t, "b": t})


@pytest.mark.unit
def test_joint_check_rejects_combination_that_the_box_accepts():
    days = diagonal_days()
    domain = fit_context_domain(days, ["a", "b"])
    query = pd.DataFrame({"a": [1.0], "b": [0.0]})
    assert box_mask(query, {"a": (0.0, 1.0), "b": (0.0, 1.0)}).all()
    assert domain.distance_of({"a": 1.0, "b": 0.0}) > domain.threshold
    assert domain.distance_of({"a": 0.5, "b": 0.5}) <= domain.threshold


@pytest.mark.unit
def test_threshold_is_calibrated_across_groups():
    rng = np.random.default_rng(0)
    rows = [{"city_id": f"c{g}", "sample_date": f"d{i}", "a": cx + rng.normal(0, 0.05), "b": cy + rng.normal(0, 0.05)}
            for g, (cx, cy) in enumerate([(0, 0), (1, 0), (0, 1)]) for i in range(20)]
    domain = fit_context_domain(pd.DataFrame(rows), ["a", "b"])
    assert domain.distance_of({"a": 0.0, "b": 0.0}) <= domain.threshold
    assert domain.distance_of({"a": 5.0, "b": 5.0}) > domain.threshold


@pytest.mark.unit
def test_single_group_and_too_few_days():
    days = diagonal_days().assign(city_id="only")
    assert fit_context_domain(days, ["a", "b"]).threshold > 0
    assert fit_context_domain(days.head(3), ["a", "b"]) is None
    assert fit_context_domain(days, ["missing"]) is None


@pytest.mark.unit
def test_round_trip_and_row_mask():
    days = diagonal_days()
    domain = fit_context_domain(days, ["a", "b"])
    restored = ContextDomain.from_dict(domain.to_dict())
    rows = pd.concat([days, days]).reset_index(drop=True)  # repeated days, as in a crossed dataset
    assert restored.row_mask(rows).all()
    assert restored.distance_of({"a": 0.3, "b": None}) >= 0.0  # missing -> median, no crash


@pytest.mark.unit
def test_bundle_domain_is_memoised():
    bundle = {"context_domain": fit_context_domain(diagonal_days(), ["a", "b"]).to_dict()}
    assert bundle_context_domain(bundle) is bundle_context_domain(bundle)
    assert bundle_context_domain({"context_domain": None}) is None


@pytest.fixture
def domain_bundle(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    training = fast_training(validation_splits=[])
    outcome = train_and_validate(synthetic_frame(), spec, training)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="m", dataset_id="d")
    bundle["feature_ranges"].update({name: (-1e9, 1e9) for name in WEATHER_FEATURES})
    return bundle


@pytest.mark.unit
def test_bundle_carries_context_domain(domain_bundle):
    assert domain_bundle["format"] == CURRENT_BUNDLE_FORMAT
    assert set(domain_bundle["context_domain"]["columns"]) <= set(WEATHER_FEATURES)


@pytest.mark.unit
def test_far_weather_window_falls_back_to_physics(domain_bundle, hourly_weather):
    request = SurrogatePredictRequest(city_id="dubai", sample_date=date(2023, 7, 15),
                                      materials=[{"solar_reflectance": 0.9, "infrared_emissivity": 0.9}])
    response = predict_from_weather(bundle=domain_bundle, model_id="m", model_name="t", accepted=True,
                                    request=request, weather=hourly_weather)
    prediction = response.predictions[0]
    assert CONTEXT_DISTANCE in prediction.out_of_domain_features
    assert prediction.source == "physics"
    assert response.context_distance > response.context_distance_threshold


@pytest.mark.unit
def test_sample_domain_violations_combines_box_and_distance(domain_bundle):
    domain = bundle_context_domain(domain_bundle)
    inside = dict(zip(domain.columns, domain.center))
    assert sample_domain_violations(domain_bundle, inside) == []
    far = {**inside, "ghi_mean_w_m2": 900.0}
    assert CONTEXT_DISTANCE in sample_domain_violations(domain_bundle, far)
```

### File: `backend/tests/test_stage16_fixes.py`
```python
import pytest

from app.schemas.optimization import OptimizationResult
from app.services.two_node import simulate_material_with_weather
from tests.helpers.environment import legacy
from tests.test_optimization_export import detail  # noqa: F401  (fixture)
from tests.test_parameter_participation import ASSUMPTION_PERTURBATIONS, THRESHOLD_C


@pytest.mark.unit
def test_initialization_report_survives_validation(detail):  # noqa: F811
    payload = detail.result.model_dump(mode="json")
    payload["initialization"] = {"strategy": "surrogate", "requested": "surrogate",
                                 "model_id": "m", "warnings": [], "surrogate_members": 4}
    restored = OptimizationResult.model_validate(payload)
    assert restored.initialization["strategy"] == "surrogate"
    assert restored.model_dump()["initialization"]["surrogate_members"] == 4


@pytest.mark.unit
@pytest.mark.parametrize(("baseline_update", "perturbed_update"), ASSUMPTION_PERTURBATIONS)
def test_every_legacy_assumption_participates(hourly_weather, person, rc_material,
                                              baseline_update, perturbed_update):
    baseline = simulate_material_with_weather(120, 10, hourly_weather, person, rc_material,
                                              assumptions=legacy(**baseline_update))
    perturbed = simulate_material_with_weather(120, 10, hourly_weather, person, rc_material,
                                               assumptions=legacy(**perturbed_update))
    assert abs(perturbed.final_skin_temperature_c - baseline.final_skin_temperature_c) > THRESHOLD_C, perturbed_update
```

### File: `backend/tests/test_stage18_atlas.py`
```python
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from app.api import atlases as atlases_api
from app.models.surrogate import SurrogateModel
from app.schemas.atlas import AtlasCityPrediction, AtlasCreate, AtlasMaterial, AtlasMaterialResult
from app.schemas.surrogate import SurrogateDatasetCreate, TargetPrediction
from app.services import climate_adaptation
from app.services.climate_adaptation import analyze_city_climate_adaptation
from app.services.exposure_statistics import compute_exposure_window_statistics
from app.services.optimization import evaluator as evaluator_module
from app.services.optimization.evaluator import prepare_samples
from app.services.optimization.variables import candidate_material
from app.services.surrogate.atlas import (
    atlas_query_csv, atlas_window, build_atlas_context, compare_with_batch, query_atlas,
    resolve_atlas_material, summarize_cities, verification_batch_request, window_exposure,
)
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.generation import evaluate_material
from app.services.two_node import MODEL_VERSION
from app.services.weather_interpolation import WeatherInterpolator
from tests.helpers.environment import LEGACY
from tests.test_stage15_anchors import anchored_bundle
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider
from tests.test_surrogate_core import make_spec

TARGETS = ("mean_skin_cooling_c", "skin_excess_degree_hours", "mean_core_cooling_c")


@pytest.mark.unit
def test_window_exposure_equals_batch_statistics(hourly_weather):
    air, ghi = window_exposure(WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY), 120)
    stats = compute_exposure_window_statistics(hourly_weather)
    assert air == pytest.approx(stats.mean_air_temperature_c, abs=1e-9)
    assert ghi == pytest.approx(stats.mean_solar_radiation_w_m2, abs=1e-9)


def context_frame() -> pd.DataFrame:
    return pd.DataFrame({
        "city_id": ["dubai", "dubai", "dubai", "lhasa"],
        "weight_days": [10, 11, 10, 31],
        "in_domain": [True, True, False, True],
        "exposure_eligible": [True, False, True, True],
        "control_skin_excess_degree_hours": [2.0, 1.0, 3.0, 0.5],
    })


def predictions() -> dict:
    cooling = np.array([1.0, 0.1, 0.3])
    dose = np.array([1.5, 0.8, 0.5])
    return {"mean_skin_cooling_c": (cooling, cooling - np.array([0.2, 0.1, 0.2]), cooling + 0.2),
            "skin_excess_degree_hours": (dose, dose - 0.1, dose + 0.1)}


@pytest.mark.unit
def test_city_aggregation_follows_global_batch_rules():
    request = AtlasCreate(model_id="m", city_ids=["dubai", "lhasa"])
    dubai, lhasa = summarize_cities(context_frame(), predictions(), request=request, values_trusted=True)

    assert dubai.in_domain_share == pytest.approx(21 / 31, abs=1e-4)
    assert dubai.source == "physics_required"                  # 0.68 < 0.8
    assert dubai.annual_mean_skin_cooling_c.value == pytest.approx(1.0)  # only the eligible in-domain day
    assert dubai.adaptation_rate_percent == 100.0
    assert dubai.skin_excess_degree_hours_avoided.value == pytest.approx((10 * 0.5 + 11 * 0.2) * 31 / 21, abs=1e-3)
    assert dubai.degree_hours_extrapolated

    assert lhasa.source == "surrogate"
    assert lhasa.adaptation_rate_percent == 100.0 and lhasa.adaptation_rate_lower_percent == 0.0
    assert lhasa.skin_excess_degree_hours_avoided.value == pytest.approx(0.0)

    untrusted = summarize_cities(context_frame(), predictions(), request=request, values_trusted=False)
    assert {c.source for c in untrusted} == {"physics_required"}


@pytest.mark.unit
def test_material_resolution(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    assert resolve_atlas_material(spec, AtlasMaterial(label="x", parameters={"made_up": 1})).material is None
    out = resolve_atlas_material(spec, AtlasMaterial(label="x", parameters={"solar_reflectance": 0.995}))
    assert out.material is not None and out.out_of_range == ["solar_reflectance"]
    base = resolve_atlas_material(spec, AtlasMaterial(label="base"))
    assert base.parameters["solar_reflectance"] == pytest.approx(rc_material.solar_reflectance)


@pytest.fixture
def synthetic_weather(monkeypatch):
    provider = SyntheticWeatherProvider()
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", provider)
    monkeypatch.setattr(climate_adaptation, "get_historical_weather_range", provider)
    return provider


@pytest.mark.integration
@pytest.mark.asyncio
async def test_atlas_aggregation_reproduces_global_batch_physics(synthetic_weather, person, control_material,
                                                                  rc_material):
    """Feeding physics labels into the atlas aggregator must reproduce the global batch exactly."""
    bundle = anchored_bundle(person, control_material, rc_material, targets=TARGETS, duration_minutes=60)
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    request = AtlasCreate(model_id="m", city_ids=["dubai"], start_month=7, end_month=7, sample_days_per_month=3)
    output = await build_atlas_context(request, bundle)
    assert output.frame["in_domain"].all()
    assert output.summary.context_simulations == 2 * len(output.frame)

    material = candidate_material(spec.base_material, {"solar_reflectance": 0.6, "infrared_emissivity": 0.7})
    samples = (await prepare_samples(atlas_window(spec, request, "dubai"))).samples
    physics = [evaluate_material(s, material, spec) for s in samples]
    labels = {}
    for target in TARGETS:
        values = np.array([getattr(m, target) for m in physics])
        labels[target] = (values, values, values)
    city = summarize_cities(output.frame, labels, request=request, values_trusted=True)[0]

    batch = verification_batch_request(request, spec, material, label="check", city_ids=["dubai"])
    analysis = await analyze_city_climate_adaptation(city_id="dubai", request=batch)

    assert analysis["annual_average_skin_improvement_c"] is not None
    assert city.annual_mean_skin_cooling_c.value == pytest.approx(analysis["annual_average_skin_improvement_c"], abs=1e-3)
    assert city.adaptation_rate_percent == pytest.approx(analysis["climate_adaptation_rate_percent"], abs=1e-3)
    assert city.skin_excess_degree_hours_avoided.value == pytest.approx(
        analysis["heat_stress"]["skin_excess_degree_hours_avoided"], abs=1e-3)


@pytest.mark.integration
@pytest.mark.asyncio
async def test_query_ranks_materials_and_exports(synthetic_weather, person, control_material, rc_material):
    bundle = anchored_bundle(person, control_material, rc_material, duration_minutes=60)
    request = AtlasCreate(model_id="m", city_ids=["dubai", "sydney"], start_month=7, end_month=7,
                          sample_days_per_month=1)
    context = (await build_atlas_context(request, bundle)).frame
    response = query_atlas(
        bundle, context, request,
        [AtlasMaterial(label="hi", parameters={"solar_reflectance": 0.97}),
         AtlasMaterial(label="lo", parameters={"solar_reflectance": 0.4}),
         AtlasMaterial(label="bad", parameters={"made_up": 1.0})],
        atlas_id="a", model_id="m", values_trusted=True, accepted_uses=["prediction"])

    hi, lo, bad = response.materials
    assert not bad.valid and bad.cities == []
    assert response.prediction_rows == 2 * len(context)
    assert {c.rank for c in hi.cities} <= {1, 2} and len(hi.cities) == 2
    assert "material,city_id" in atlas_query_csv(response).replace("\ufeff", "")


def city(city_id: str, cooling: float) -> AtlasCityPrediction:
    return AtlasCityPrediction(
        city_id=city_id, city_name=city_id, country="X", latitude=0, longitude=0, source="surrogate",
        in_domain_share=1.0, weighted_days=31, eligible_weighted_days=31,
        annual_mean_skin_cooling_c=TargetPrediction(value=cooling, lower=cooling - 0.1, upper=cooling + 0.1),
        adaptation_rate_percent=80.0, adaptation_rate_lower_percent=60.0, adaptation_rate_upper_percent=90.0)


@pytest.mark.unit
def test_verification_comparison_gates():
    material = AtlasMaterialResult(label="m", parameters={}, valid=True,
                                   cities=[city("a", 1.0), city("b", 1.5), city("c", 2.0), city("d", 0.5)])
    physics = [SimpleNamespace(city_id=c, status="completed", annual_average_skin_improvement_c=v,
                               climate_adaptation_rate_percent=82.0, analytics_json={})
               for c, v in (("a", 1.02), ("b", 1.48), ("c", 2.03), ("d", 0.49))]
    result = compare_with_batch(material, physics, atlas_id="x", batch_id="b", batch_status="completed",
                                minimum_share=0.8, cooling_threshold=0.05)
    cooling = next(m for m in result.metrics if m.metric == "annual_mean_skin_cooling_c")
    assert cooling.count == 4 and cooling.spearman == pytest.approx(1.0) and cooling.passed
    assert result.passed is True

    physics[0].status = "failed"
    partial = compare_with_batch(material, physics, atlas_id="x", batch_id="b", batch_status="partial_completed",
                                 minimum_share=0.8, cooling_threshold=0.05)
    assert any(r.reason == "physics city is failed" for r in partial.rows)


@pytest.mark.integration
def test_atlas_api_validation(client, db_session, monkeypatch, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    common = dict(name="m", status="completed", training_spec_json={"target_mode": "anchored_residual"},
                  spec_json=spec.model_dump(mode="json"), targets_json=["mean_skin_cooling_c"],
                  context_sha256=context_sha256(spec), model_version=MODEL_VERSION,
                  parameter_fingerprint=current_fingerprint(spec), bundle_format=4)
    rejected = SurrogateModel(accepted=False, accepted_uses=[], **common)
    ranking = SurrogateModel(accepted=False, accepted_uses=["ranking"], **common)
    db_session.add_all([rejected, ranking])
    db_session.commit()
    monkeypatch.setattr(atlases_api, "build_atlas_task", SimpleNamespace(apply_async=lambda **kw: None))

    assert client.post("/api/v1/surrogate/atlases", json={"model_id": rejected.id}).status_code == 409
    estimate = client.post("/api/v1/surrogate/atlases/estimate",
                           json={"model_id": ranking.id, "city_ids": ["dubai"], "start_month": 7, "end_month": 8})
    assert estimate.status_code == 200 and estimate.json()["context_simulations"] == 2 * 6

    created = client.post("/api/v1/surrogate/atlases", json={"model_id": ranking.id, "city_ids": ["dubai"]})
    assert created.status_code == 202, created.text
    atlas_id = created.json()["id"]
    assert client.get(f"/api/v1/surrogate/atlases/{atlas_id}").json()["request"]["city_ids"] == ["dubai"]
    query = client.post(f"/api/v1/surrogate/atlases/{atlas_id}/query", json={"materials": [{"label": "x"}]})
    assert query.status_code == 409  # not built yet
    assert client.post(f"/api/v1/surrogate/atlases/{atlas_id}/cancel").json()["status"] == "cancelled"
```

### File: `backend/tests/test_stage19_multi_year.py`
```python
"""Stage 19: multi-year datasets, temporal status and atlas rank gate (ADR 0019)."""

from types import SimpleNamespace

import pandas as pd
import pytest

from app.schemas.atlas import AtlasCityPrediction, AtlasMaterialResult
from app.schemas.surrogate import SplitReport, SurrogateDatasetCreate, SurrogateTrainingCreate, TargetMetrics, TargetPrediction
from app.services.surrogate.atlas import METRIC_COOLING, compare_with_batch
from app.services.surrogate.generation import window_spec
from app.services.surrogate.temporal import (
    IN_TRAINING, UNVALIDATED, VALIDATED, model_temporal, report_training_years,
    temporal_status, temporal_validation_passed, temporal_warning,
)
from app.services.surrogate.training import (
    _groups, acceptance_checks, effective_validation_splits, training_years_of,
)


def spec(**overrides) -> SurrogateDatasetCreate:
    body = dict(
        city_ids=["dubai", "sydney"], months=[1, 7], person={},
        control_material={"name": "control"}, base_material={"name": "base"},
        variables=[{"name": "solar_reflectance", "lower": 0.3, "upper": 0.98}],
        material_count=16,
    )
    body.update(overrides)
    return SurrogateDatasetCreate.model_validate(body)


def test_multi_year_spec_round_trip_and_chunks():
    single = spec(year=2022)
    assert single.years == [2022] and single.weather_sample_count() == 2 * 2 * 3
    multi = spec(years=[2023, 2019, 2021])
    assert multi.years == [2019, 2021, 2023] and multi.year == 2023
    assert len(multi.chunk_keys()) == 2 * 3 * 2
    with pytest.raises(ValueError, match="unique"):
        spec(years=[2021, 2021])
    assert window_spec(multi, "dubai", 7, year=2019).year == 2019


def test_leave_one_year_groups_come_from_sample_date():
    frame = pd.DataFrame({
        "sample_date": ["2021-01-15", "2023-07-15", "2023-07-16"],
        "city_id": ["dubai"] * 3, "month": [1, 7, 7], "latitude": [25.0] * 3,
    })
    assert list(_groups(frame, "leave_one_year")) == ["2021", "2023", "2023"]
    assert training_years_of(frame) == [2021, 2023]


def test_leave_one_year_is_skipped_for_single_year_data():
    frame = pd.DataFrame({"sample_date": ["2023-01-15", "2023-07-15"]})
    assert effective_validation_splits(frame, ["grouped_kfold", "leave_one_year"]) == ["grouped_kfold"]
    multi = pd.DataFrame({"sample_date": ["2022-01-15", "2023-07-15"]})
    assert effective_validation_splits(multi, ["grouped_kfold", "leave_one_year"]) == [
        "grouped_kfold", "leave_one_year",
    ]


def _metrics(mae: float) -> TargetMetrics:
    return TargetMetrics(target="mean_skin_cooling_c", count=10, mae=mae, rmse=mae * 1.5,
                         r2=0.9, interval_coverage=0.9, mean_interval_width=0.2)


def test_leave_one_year_is_an_acceptance_split():
    report = SplitReport(split="leave_one_year", fold_count=3, metrics=[_metrics(0.01)],
                         group_mae={"2021": {"mean_skin_cooling_c": 0.01}},
                         in_domain_share=1.0, in_domain_metrics=[_metrics(0.01)])
    checks = acceptance_checks([report], SurrogateTrainingCreate(dataset_id="d", targets=["mean_skin_cooling_c"]))
    assert {(c.split, c.use) for c in checks} == {
        ("leave_one_year", "prediction"),
        ("leave_one_year", "ranking"),
        ("leave_one_year", "aggregate"),
    }


def _report(passed_prediction: bool, passed_ranking: bool = True) -> dict:
    return {"training_years": [2019, 2021, 2023], "temporal_validation": True, "acceptance": [
        {"split": "leave_one_year", "use": "prediction", "passed": passed_prediction},
        {"split": "leave_one_year", "use": "ranking", "passed": passed_ranking},
    ]}


def test_temporal_status_and_warnings():
    assert temporal_status(2023, [2023], False) == IN_TRAINING
    assert temporal_status(2022, [2023], False) == UNVALIDATED
    assert temporal_status(2022, [2021, 2023], True) == VALIDATED
    assert temporal_validation_passed(_report(True), "prediction")
    assert not temporal_validation_passed(_report(False), "prediction")
    assert temporal_validation_passed(_report(False, True), "ranking")
    assert "unvalidated" in temporal_warning(UNVALIDATED, 2022, [2023])
    assert report_training_years({}, {"year": 2023}) == [2023]
    model = SimpleNamespace(report_json={}, spec_json={"year": 2023})
    assert model_temporal(model) == ([2023], False)


def _city(city_id: str, value: float) -> AtlasCityPrediction:
    return AtlasCityPrediction(
        city_id=city_id, city_name=city_id, country="X", latitude=0.0, longitude=0.0, source="surrogate",
        in_domain_share=1.0, weighted_days=365, eligible_weighted_days=200,
        annual_mean_skin_cooling_c=TargetPrediction(value=value, lower=value - 0.1, upper=value + 0.1),
        adaptation_rate_percent=100.0, adaptation_rate_lower_percent=100.0, adaptation_rate_upper_percent=100.0,
    )


def _physics(city_id: str, value: float):
    return SimpleNamespace(city_id=city_id, status="completed", annual_average_skin_improvement_c=value,
                           climate_adaptation_rate_percent=100.0,
                           analytics_json={"heat_stress": {"skin_excess_degree_hours_avoided": 1.0}})


def _compare(atlas: list[float], physics: list[float], threshold: float):
    ids = [f"c{i}" for i in range(len(atlas))]
    material = AtlasMaterialResult(label="m", parameters={}, valid=True,
                                   cities=[_city(c, v) for c, v in zip(ids, atlas)])
    comparison = compare_with_batch(material, [_physics(c, v) for c, v in zip(ids, physics)],
                                    atlas_id="a", batch_id="b", batch_status="completed",
                                    minimum_share=0.8, cooling_threshold=threshold)
    return comparison, next(m for m in comparison.metrics if m.metric == METRIC_COOLING)


def test_rank_gate_skipped_when_cities_are_indistinguishable():
    comparison, cooling = _compare([0.30, 0.31, 0.32, 0.33], [0.31, 0.30, 0.33, 0.32], 0.05)
    assert cooling.rank_gated is False
    assert cooling.passed is True and comparison.passed is True


def test_rank_gate_applies_when_cities_differ():
    comparison, cooling = _compare([0.31, 0.30, 0.41, 0.40], [0.30, 0.31, 0.40, 0.41], 0.01)
    assert cooling.rank_gated is True
    assert cooling.passed is False and comparison.passed is False


def test_rank_gate_off_below_minimum_city_count():
    comparison, cooling = _compare([0.30, 0.50], [0.50, 0.30], threshold=0.5)
    assert cooling.rank_gated is False
    assert cooling.passed is True and comparison.passed is True

```

### File: `backend/tests/test_stage21_api.py`
```python
"""Stage 21 API checks and P0 verdict/atlas behavior."""

from types import SimpleNamespace

import pytest

from app.models.surrogate import SurrogateModel
from app.schemas.atlas import AtlasMaterialResult
from app.schemas.surrogate import CURRENT_BUNDLE_FORMAT
from app.services.surrogate.atlas import compare_with_batch
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.two_node import MODEL_VERSION
from tests.test_optimization import make_request
from tests.test_surrogate_core import make_spec
from tests.test_stage18_atlas import city


TARGETS = ["mean_skin_cooling_c", "skin_excess_degree_hours"]


def seed_model(session, spec, *, uses) -> SurrogateModel:
    model = SurrogateModel(
        name="m",
        status="completed",
        accepted=bool(uses),
        accepted_uses=list(uses),
        training_spec_json={"target_mode": "anchored_residual"},
        spec_json=spec.model_dump(mode="json"),
        targets_json=TARGETS,
        context_sha256=context_sha256(spec),
        model_version=MODEL_VERSION,
        parameter_fingerprint=current_fingerprint(spec),
        bundle_format=CURRENT_BUNDLE_FORMAT,
    )
    session.add(model)
    session.commit()
    return model


def assisted_body(person, control_material, rc_material, model_id, **overrides):
    payload = dict(
        search_mode="surrogate_assisted",
        surrogate_model_id=model_id,
        population_multiplier=10,
        max_generations=30,
    )
    payload.update(overrides)
    return make_request(
        person, control_material, rc_material, **payload,
    ).model_dump(mode="json")


@pytest.mark.integration
def test_assisted_search_unknown_model_is_404(client, person, control_material, rc_material):
    body = assisted_body(person, control_material, rc_material, "does-not-exist")
    response = client.post("/api/v1/optimizations/estimate", json=body)
    assert response.status_code == 404


@pytest.mark.integration
def test_assisted_search_requires_ranking_acceptance(client, db_session, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    model = seed_model(db_session, spec, uses=[])
    response = client.post(
        "/api/v1/optimizations/estimate",
        json=assisted_body(person, control_material, rc_material, model.id),
    )
    assert response.status_code == 409
    assert "surrogate-assisted search" in response.json()["detail"]


@pytest.mark.integration
def test_assisted_search_context_mismatch_is_422(client, db_session, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    model = seed_model(db_session, spec, uses=["ranking"])
    response = client.post(
        "/api/v1/optimizations",
        json=assisted_body(
            person, control_material, rc_material, model.id,
            duration_minutes=60,
        ),
    )
    assert response.status_code == 422
    detail = response.json()["detail"]
    assert detail["code"] == "SURROGATE_CONTEXT_MISMATCH"
    assert any("duration_minutes" in issue for issue in detail["issues"])


@pytest.mark.integration
def test_assisted_estimate_reports_both_budgets(client, db_session, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    model = seed_model(db_session, spec, uses=["ranking"])
    response = client.post(
        "/api/v1/optimizations/estimate",
        json=assisted_body(person, control_material, rc_material, model.id),
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["search_mode"] == "surrogate_assisted"
    assert body["optimizer_evaluation_budget"] <= 0.3 * body["physics_de_evaluation_budget"]
    assert body["surrogate_context_simulations"] == body["sample_count"]


@pytest.mark.unit
@pytest.mark.parametrize(
    ("batch_status", "expected"),
    [
        ("running", None),
        ("queued", None),
        ("completed", True),
        ("partial_completed", True),
    ],
)
def test_verdict_is_provisional_until_the_batch_finishes(batch_status, expected):
    material = AtlasMaterialResult(
        label="m",
        parameters={},
        valid=True,
        cities=[
            city("a", 1.0),
            city("b", 1.5),
            city("c", 2.0),
            city("d", 0.5),
        ],
    )
    physics = [
        SimpleNamespace(
            city_id=c,
            status="completed",
            annual_average_skin_improvement_c=v,
            climate_adaptation_rate_percent=82.0,
            analytics_json={},
        )
        for c, v in (("a", 1.02), ("b", 1.48), ("c", 2.03), ("d", 0.49))
    ]
    result = compare_with_batch(
        material,
        physics,
        atlas_id="x",
        batch_id="b",
        batch_status=batch_status,
        minimum_share=0.8,
        cooling_threshold=0.05,
    )
    assert result.passed is expected

```

### File: `backend/tests/test_stage22_catalog_prefetch.py`
```python
"""Stage 22 (ADR 0022): weather catalog, prefetch and scheduled refresh."""

from datetime import date, datetime
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from app.core.config import settings
from app.schemas.weather import WeatherQualityReport
from app.schemas.weather_pipeline import WeatherPrefetchCreate
from app.services import weather as weather_module
from app.services import weather_prefetch as prefetch_module
from app.services.weather_catalog import list_catalog, params_dates, record_catalog_entry, sidecar_path
from app.services.weather_prefetch import latest_complete_month, monthly_prefetch_window
from app.worker import weather_tasks


def quality() -> WeatherQualityReport:
    return WeatherQualityReport(expected_step_seconds=3600, point_count=3)


def write_payload(directory, name="abc123.json"):
    path = directory / name
    path.write_text("{}", encoding="utf-8")
    return path


@pytest.mark.unit
def test_record_and_list_catalog(tmp_path):
    era5 = write_payload(tmp_path, "era5.json")
    power = write_payload(tmp_path, "power.json")
    write_payload(tmp_path, "old.json")  # pre-Stage-22 cache file without sidecar
    record_catalog_entry(era5, source_id="open_meteo_era5", city_id="dubai",
                         params={"start_date": "2023-06-30", "end_date": "2023-08-01"},
                         points=[], quality=quality(), payload_digest="a", from_cache=False,
                         extra_variables=("soil_temperature_0_to_7cm", "cloud_cover"))
    record_catalog_entry(power, source_id="nasa_power", city_id="dubai",
                         params={"start": "20230630", "end": "20230801"},
                         points=[], quality=quality(), payload_digest="b", from_cache=False,
                         extra_variables=())
    entries, unindexed = list_catalog(tmp_path)
    assert unindexed == 1
    assert [e["source"] for e in entries] == ["nasa_power", "open_meteo_era5"]
    assert entries[1]["variables"] == ["cloud_cover", "soil_temperature_0_to_7cm"]
    assert entries[0]["start_date"] == "2023-06-30"
    only_power, _ = list_catalog(tmp_path, source="nasa_power")
    assert len(only_power) == 1
    assert list_catalog(tmp_path, city_id="lhasa")[0] == []


@pytest.mark.unit
def test_cache_hits_never_write_sidecars(tmp_path):
    payload = write_payload(tmp_path)
    kwargs = dict(source_id="open_meteo_era5", city_id="dubai", params={}, points=[],
                  quality=quality(), payload_digest="x", extra_variables=())
    assert record_catalog_entry(payload, from_cache=True, **kwargs) is None
    assert not sidecar_path(payload).exists()
    assert record_catalog_entry(payload, from_cache=False, **kwargs) is not None
    assert record_catalog_entry(tmp_path / "missing.json", from_cache=False, **kwargs) is None
    assert sidecar_path(payload).name == "abc123.meta.json"


@pytest.mark.unit
def test_params_dates_for_both_providers():
    assert params_dates({"start_date": "2023-07-01", "end_date": "2023-07-31"}) == ("2023-07-01", "2023-07-31")
    assert params_dates({"start": "20230701", "end": "20230731"}) == ("2023-07-01", "2023-07-31")


@pytest.mark.unit
def test_monthly_window_matches_the_batch_and_optimizer_window():
    start, end = monthly_prefetch_window(2023, 12, 12, 120)
    assert start == datetime(2023, 12, 1)
    assert end == datetime(2024, 1, 1, 14, 0)


@pytest.mark.unit
def test_latest_complete_month():
    assert latest_complete_month(date(2026, 12, 9), 5) == (2026, 11)
    assert latest_complete_month(date(2026, 12, 3), 7) == (2026, 10)
    assert latest_complete_month(date(2026, 1, 20), 7) == (2025, 12)


@pytest.mark.unit
def test_prefetch_request_validation():
    ok = WeatherPrefetchCreate(city_ids=["Dubai"], start_month="2023-11", end_month="2024-02")
    assert ok.city_ids == ["dubai"]
    assert ok.months == [(2023, 11), (2023, 12), (2024, 1), (2024, 2)]
    with pytest.raises(ValidationError, match="duplicates"):
        WeatherPrefetchCreate(city_ids=["dubai", "DUBAI"], start_month="2023-01", end_month="2023-01")
    with pytest.raises(ValidationError, match="before"):
        WeatherPrefetchCreate(city_ids=["dubai"], start_month="2023-05", end_month="2023-01")
    with pytest.raises(ValidationError, match="24 months"):
        WeatherPrefetchCreate(city_ids=["dubai"], start_month="2020-01", end_month="2022-12")


class RecordingRange:
    def __init__(self, series, fail_city=None):
        self.series, self.fail_city, self.calls = series, fail_city, []

    async def __call__(self, **kwargs):
        self.calls.append(kwargs)
        if kwargs["city"].id == self.fail_city:
            raise RuntimeError("upstream down")
        return self.series


@pytest.mark.unit
def test_prefetch_task_summarises_and_uses_the_preset_variables(monkeypatch, hourly_weather):
    recorder = RecordingRange(hourly_weather, fail_city="lhasa")
    monkeypatch.setattr(prefetch_module, "get_historical_weather_range", recorder)
    payload = WeatherPrefetchCreate(city_ids=["dubai", "lhasa"], source="nasa_power",
                                    start_month="2023-06", end_month="2023-07").model_dump(mode="json")
    result = weather_tasks.prefetch_weather.run(payload)
    assert result["summary"] == {"total": 4, "downloaded": 0, "cached": 2, "failed": 2}
    first = recorder.calls[0]
    assert first["source"] == "nasa_power"
    assert first["extra_variables"] == ("cloud_cover", "soil_temperature_0_to_7cm")
    assert first["require_window_coverage"] is False
    assert first["end_time_local"] == datetime(2023, 7, 1, 14, 0)


@pytest.mark.unit
def test_default_source_prefetch_keeps_the_stage21_signature(monkeypatch, hourly_weather):
    recorder = RecordingRange(hourly_weather)
    monkeypatch.setattr(prefetch_module, "get_historical_weather_range", recorder)
    payload = WeatherPrefetchCreate(city_ids=["dubai"], start_month="2023-07", end_month="2023-07",
                                    environment_preset="legacy_stage1").model_dump(mode="json")
    weather_tasks.prefetch_weather.run(payload)
    assert "source" not in recorder.calls[0]
    assert recorder.calls[0]["extra_variables"] == ()


@pytest.mark.unit
def test_refresh_is_disabled_by_default_and_fetches_latest_month(monkeypatch, hourly_weather, tmp_path):
    monkeypatch.setattr(prefetch_module, "REFRESH_CONFIG_PATH", tmp_path / "weather_refresh_config.json")
    assert weather_tasks.refresh_recent_weather.run() == {"enabled": False}
    recorder = RecordingRange(hourly_weather)
    monkeypatch.setattr(prefetch_module, "get_historical_weather_range", recorder)
    monkeypatch.setattr(settings, "WEATHER_REFRESH_ENABLED", True)
    monkeypatch.setattr(settings, "WEATHER_REFRESH_CITY_IDS", "dubai, atlantis")
    monkeypatch.setattr(settings, "WEATHER_REFRESH_SOURCES", "open_meteo_era5,era6")
    result = weather_tasks.refresh_recent_weather.run()
    assert result["enabled"] is True
    assert [item["city_id"] for item in result["items"]] == ["dubai"]
    assert len(recorder.calls) == 1


@pytest.mark.unit
def test_catalog_sources_and_prefetch_api(client, monkeypatch, tmp_path):
    monkeypatch.setattr(weather_module, "CACHE_DIRECTORY", tmp_path)
    payload = write_payload(tmp_path)
    record_catalog_entry(payload, source_id="nasa_power", city_id="dubai", params={}, points=[],
                         quality=quality(), payload_digest="x", from_cache=False, extra_variables=())
    catalog = client.get("/api/v1/weather/catalog?source=nasa_power").json()
    assert len(catalog["entries"]) == 1 and catalog["total_bytes"] == 2

    sources = client.get("/api/v1/weather/sources").json()
    assert [(s["id"], s["default"]) for s in sources] == [
        ("open_meteo_era5", True),
        ("nasa_power", False),
        ("open_meteo_forecast", False),
    ]

    body = {"city_ids": ["atlantis"], "start_month": "2023-07", "end_month": "2023-07"}
    assert client.post("/api/v1/weather/prefetch", json=body).status_code == 422

    submitted = []
    monkeypatch.setattr(weather_tasks.prefetch_weather, "apply_async",
                        lambda args, queue: submitted.append(args) or SimpleNamespace(id="task-1"))
    response = client.post("/api/v1/weather/prefetch", json={**body, "city_ids": ["dubai", "lhasa"]})
    assert response.status_code == 202
    assert response.json() == {"task_id": "task-1", "total_items": 2}
    assert submitted[0][0]["source"] == "open_meteo_era5"

```

### File: `backend/tests/test_stage22_comparison.py`
```python
"""Stage 22 (ADR 0022): cross-source comparison and sky-longwave diagnostic."""

import math
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import pytest
from pydantic import ValidationError

from app.core.cities import get_city
from app.schemas.weather import WeatherPoint, WeatherSourceMetadata, WeatherTimeSeries
from app.schemas.weather_comparison import WeatherComparisonCreate
from app.services import weather_comparison as comparison_module
from app.services.weather import city_to_response
from app.services.weather_comparison import (
    SKY_METHODS, best_lag, build_comparison, model_longwave_w_m2, pearson,
)
from app.schemas.environment import EnvironmentAssumptions

DUBAI = get_city("dubai")
TZ = ZoneInfo(DUBAI.timezone)


def ghi(hour_utc: float) -> float:
    local = (hour_utc + 4) % 24
    return max(0.0, 900.0 * math.sin(math.pi * (local - 6) / 12)) if 6 <= local <= 18 else 0.0


def series(source_id: str, *, temperature_offset=0.0, ghi_shift_hours=0, longwave=False,
           days=3, substitutions=()) -> WeatherTimeSeries:
    start = datetime(2023, 7, 1, tzinfo=TZ).astimezone(timezone.utc)
    points = []
    for h in range(days * 24 + 1):
        t = start + timedelta(hours=h)
        g = ghi(t.hour - ghi_shift_hours)
        points.append(WeatherPoint(
            timestamp=t.astimezone(TZ),
            air_temperature_c=32.0 + 6 * math.sin(2 * math.pi * (t.hour - 6) / 24) + temperature_offset,
            relative_humidity_percent=45.0 - 10 * math.sin(2 * math.pi * (t.hour - 6) / 24),
            wind_speed_m_s=3.0 + (h % 5) * 0.2,
            ghi_w_m2=g, direct_radiation_w_m2=0.8 * g, diffuse_radiation_w_m2=0.2 * g, dni_w_m2=0.9 * g,
            cloud_cover_percent=10.0 + (h % 7), soil_temperature_c=40.0,
            longwave_down_w_m2=(400.0 + (h % 3)) if longwave else None,
        ))
    return WeatherTimeSeries(
        city=city_to_response(DUBAI), requested_start_time=points[0].timestamp,
        requested_end_time=points[-1].timestamp, points=points,
        source=WeatherSourceMetadata(
            provider=source_id, dataset="test", model="test", latitude=25.2, longitude=55.3,
            elevation_m=16.0, timezone=DUBAI.timezone, downloaded_at=datetime(2024, 1, 1, tzinfo=timezone.utc),
            from_cache=True, attribution="test", payload_sha256=f"sha-{source_id}",
            source_id=source_id, substitutions=list(substitutions),
        ),
    )


def request(**overrides) -> WeatherComparisonCreate:
    payload = dict(city_id="dubai", start_date=date(2023, 7, 1), end_date=date(2023, 7, 2))
    payload.update(overrides)
    return WeatherComparisonCreate(**payload)


@pytest.mark.unit
def test_request_validation():
    with pytest.raises(ValidationError, match="366 days"):
        request(start_date=date(2023, 1, 1), end_date=date(2024, 1, 10))
    with pytest.raises(ValidationError, match="two different"):
        request(sources=["nasa_power", "nasa_power"])
    with pytest.raises(ValidationError, match="before"):
        request(end_date=date(2023, 6, 1))


@pytest.mark.unit
def test_pearson_and_best_lag_helpers():
    assert pearson([1, 2, 3, 4], [2, 4, 6, 8]) == pytest.approx(1.0)
    assert pearson([1, 1, 1], [1, 2, 3]) is None
    assert pearson([1, 2], [1, 2]) is None


@pytest.mark.unit
def test_known_bias_and_aligned_lag():
    result = build_comparison(request(), DUBAI, {
        "open_meteo_era5": series("open_meteo_era5"),
        "nasa_power": series("nasa_power", temperature_offset=1.5, longwave=True,
                             substitutions=["soil proxy"]),
    })
    rows = {row.variable: row for row in result.variables}
    temperature = rows["air_temperature_c"]
    assert temperature.bias_b_minus_a == pytest.approx(1.5)
    assert temperature.rmse == pytest.approx(1.5)
    assert temperature.pearson_r == pytest.approx(1.0)
    assert rows["ghi_w_m2"].bias_b_minus_a == pytest.approx(0.0)
    assert "not like-for-like" in rows["soil_temperature_c"].note
    assert result.aligned_hours == 49  # two local days, both ends inclusive
    assert result.ghi_best_lag_hours == 0
    assert result.warnings == []
    assert result.payload_sha256 == {"open_meteo_era5": "sha-open_meteo_era5", "nasa_power": "sha-nasa_power"}


@pytest.mark.unit
def test_misaligned_time_convention_is_flagged():
    result = build_comparison(request(), DUBAI, {
        "open_meteo_era5": series("open_meteo_era5"),
        "nasa_power": series("nasa_power", ghi_shift_hours=1, longwave=True),
    })
    assert result.ghi_best_lag_hours == 1
    assert any("lag" in w for w in result.warnings)


@pytest.mark.unit
def test_sky_longwave_rows_for_every_method_and_source():
    result = build_comparison(request(), DUBAI, {
        "open_meteo_era5": series("open_meteo_era5"),
        "nasa_power": series("nasa_power", longwave=True),
    })
    assert result.reference_longwave_source == "nasa_power"
    assert {(c.source, c.sky_method) for c in result.sky_longwave} == {
        (s, m) for s in ("open_meteo_era5", "nasa_power") for m in SKY_METHODS
    }
    assert all(c.n == 49 for c in result.sky_longwave)
    point = series("nasa_power").points[0]
    swinbank = EnvironmentAssumptions(sky_temperature_method="swinbank")
    expected = 5.67037e-08 * (0.0552 * (point.air_temperature_c + 273.15) ** 1.5) ** 4
    assert model_longwave_w_m2(point, swinbank) == pytest.approx(expected, rel=1e-6)


@pytest.mark.unit
def test_no_longwave_reference_skips_the_diagnostic():
    result = build_comparison(request(), DUBAI, {
        "open_meteo_era5": series("open_meteo_era5"), "nasa_power": series("nasa_power"),
    })
    assert result.reference_longwave_source is None
    assert result.sky_longwave == []
    assert any("longwave" in w for w in result.warnings)


@pytest.mark.unit
def test_best_lag_prefers_the_smallest_shift_on_ties():
    from app.schemas.weather_comparison import LagCorrelation
    rows = [LagCorrelation(lag_hours=-1, n=10, pearson_r=0.9), LagCorrelation(lag_hours=0, n=10, pearson_r=0.9),
            LagCorrelation(lag_hours=1, n=10, pearson_r=None)]
    assert best_lag(rows) == 0
    assert best_lag([LagCorrelation(lag_hours=0, n=0)]) is None


@pytest.mark.unit
def test_compare_api_fetches_both_sources(client, monkeypatch):
    calls = []

    async def fake_range(**kwargs):
        calls.append(kwargs)
        source = kwargs.get("source", "open_meteo_era5")
        return series(source, longwave=source == "nasa_power")

    monkeypatch.setattr(comparison_module, "get_historical_weather_range", fake_range)
    response = client.post("/api/v1/weather/compare", json={
        "city_id": "dubai", "start_date": "2023-07-01", "end_date": "2023-07-02",
    })
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["aligned_hours"] == 49
    assert {c.get("source", "open_meteo_era5") for c in calls} == {"open_meteo_era5", "nasa_power"}
    assert "source" not in calls[0]
    assert client.post("/api/v1/weather/compare", json={
        "city_id": "atlantis", "start_date": "2023-07-01", "end_date": "2023-07-02",
    }).status_code == 422

```

### File: `backend/tests/test_stage22_custom_sites.py`
```python
"""Stage 22 (ADR 0022): file-backed custom site registry."""

import pytest
from pydantic import ValidationError

from app.core import sites as sites_module
from app.core.cities import CITIES, get_city, list_cities
from app.core.config import settings
from app.core.sites import SiteConflictError, archive_custom_site, create_custom_site
from app.schemas.site import CustomSiteCreate
from app.services.weather import city_to_response

KUWAIT = dict(id="kuwait-city", name="Kuwait City", country="Kuwait", latitude=29.3759,
              longitude=47.9774, elevation_m=15.0, timezone="Asia/Kuwait", climate_type="hot_desert")


@pytest.fixture
def registry(monkeypatch, tmp_path):
    path = tmp_path / "sites" / "custom_sites.json"
    monkeypatch.setattr(settings, "custom_sites_path", path)
    monkeypatch.setattr(sites_module, "_cache", None)
    return path


@pytest.mark.unit
def test_create_resolve_and_list(registry):
    site, warnings = create_custom_site(CustomSiteCreate(**KUWAIT))
    assert warnings == []
    assert registry.exists()
    city = get_city("Kuwait-City ")
    assert city.latitude == pytest.approx(29.3759)
    assert city.timezone == "Asia/Kuwait"
    assert "kuwait-city" in {c.id for c in list_cities()}
    assert "kuwait-city" not in {c.id for c in list_cities(include_custom=False)}
    assert city_to_response(city).custom is True
    assert city_to_response(get_city("dubai")).custom is False


@pytest.mark.unit
def test_ids_are_unique_and_builtin_ids_are_reserved(registry):
    create_custom_site(CustomSiteCreate(**KUWAIT))
    with pytest.raises(SiteConflictError, match="already exists"):
        create_custom_site(CustomSiteCreate(**KUWAIT))
    with pytest.raises(SiteConflictError, match="built-in"):
        create_custom_site(CustomSiteCreate(**{**KUWAIT, "id": "dubai"}))


@pytest.mark.unit
def test_validation_rejects_bad_sites():
    with pytest.raises(ValidationError, match="time zone"):
        CustomSiteCreate(**{**KUWAIT, "timezone": "Mars/Olympus"})
    with pytest.raises(ValidationError):
        CustomSiteCreate(**{**KUWAIT, "id": "Kuwait City"})
    with pytest.raises(ValidationError):
        CustomSiteCreate(**{**KUWAIT, "latitude": 91})


@pytest.mark.unit
def test_nearby_and_high_altitude_warnings(registry):
    dubai = CITIES["dubai"]
    _, warnings = create_custom_site(CustomSiteCreate(**{
        **KUWAIT, "id": "dubai-marina", "latitude": dubai.latitude + 0.01,
        "longitude": dubai.longitude - 0.01, "timezone": "Asia/Dubai",
    }))
    assert any("'dubai'" in w for w in warnings)
    _, warnings = create_custom_site(CustomSiteCreate(**{**KUWAIT, "id": "la-paz", "latitude": -16.5,
                                                         "longitude": -68.15, "elevation_m": 3640,
                                                         "timezone": "America/La_Paz"}))
    assert any("high-altitude" in w for w in warnings)


@pytest.mark.unit
def test_archive_hides_but_keeps_resolving(registry):
    create_custom_site(CustomSiteCreate(**KUWAIT))
    archived = archive_custom_site("kuwait-city")
    assert archived.archived_at is not None
    assert "kuwait-city" not in {c.id for c in list_cities()}
    assert "kuwait-city" in {c.id for c in list_cities(include_archived=True)}
    assert get_city("kuwait-city").name == "Kuwait City"
    assert archive_custom_site("kuwait-city").archived_at == archived.archived_at  # idempotent
    with pytest.raises(SiteConflictError):
        archive_custom_site("dubai")
    with pytest.raises(KeyError):
        archive_custom_site("atlantis")


@pytest.mark.unit
def test_unknown_city_message_is_unchanged(registry):
    with pytest.raises(ValueError, match="City not supported 'atlantis'"):
        get_city("atlantis")


@pytest.mark.unit
def test_sites_api(client, registry):
    created = client.post("/api/v1/weather/sites", json=KUWAIT)
    assert created.status_code == 201, created.text
    assert created.json()["warnings"] == []
    assert client.post("/api/v1/weather/sites", json=KUWAIT).status_code == 409
    assert client.post("/api/v1/weather/sites", json={**KUWAIT, "id": "x y"}).status_code == 422

    listed = client.get("/api/v1/weather/sites").json()["sites"]
    assert [s["id"] for s in listed] == ["kuwait-city"]
    cities = client.get("/api/v1/weather/cities").json()
    assert any(c["id"] == "kuwait-city" and c["custom"] for c in cities)

    assert client.delete("/api/v1/weather/sites/kuwait-city").status_code == 200
    assert client.get("/api/v1/weather/sites").json()["sites"] == []
    assert len(client.get("/api/v1/weather/sites?include_archived=true").json()["sites"]) == 1
    assert client.delete("/api/v1/weather/sites/atlantis").status_code == 404
    assert client.delete("/api/v1/weather/sites/dubai").status_code == 409

```

### File: `backend/tests/test_stage22_nasa_power.py`
```python
"""Stage 22 (ADR 0022): NASA POWER provider and source dispatch."""

from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import httpx
import pytest

from app.core.cities import get_city
from app.services import weather as weather_module
from app.services.weather_catalog import sidecar_path
from app.services.weather_sources import get_provider, list_descriptors
from app.services.weather_sources import nasa_power as power_module
from app.services.weather_sources.nasa_power import (
    PERIOD_STAMP_SHIFT, SOIL_SUBSTITUTION, NasaPowerProvider,
)

DUBAI = get_city("dubai")
FILL = -999.0


def power_payload(start_utc: datetime, hours: int, *, fill_at: int | None = None,
                  units: dict[str, str] | None = None, cloud: float = 20.0,
                  include_optional: bool = True) -> dict:
    keys = [(start_utc + timedelta(hours=h)).strftime("%Y%m%d%H") for h in range(hours)]

    def series(fn):
        return {k: (FILL if fill_at == i else fn(i)) for i, k in enumerate(keys)}

    parameters = {
        "T2M": series(lambda i: 35.0 + i * 0.5),
        "RH2M": series(lambda i: 40.0),
        "WS10M": series(lambda i: 3.0),
        "ALLSKY_SFC_SW_DWN": series(lambda i: 600.0),
        "ALLSKY_SFC_SW_DNI": series(lambda i: 700.0),
        "ALLSKY_SFC_SW_DIFF": series(lambda i: 150.0),
        "ALLSKY_SFC_LW_DWN": series(lambda i: 420.0),
    }
    if include_optional:
        parameters["CLOUD_AMT"] = series(lambda i: cloud)
        parameters["TS"] = series(lambda i: 45.0)
    meta = {name: {"units": u} for name, u in (units or {}).items()}
    return {
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [55.27, 25.2, 9.5]},
        "properties": {"parameter": parameters},
        "header": {"fill_value": FILL, "time_standard": "UTC"},
        "parameters": meta,
    }


@pytest.mark.unit
def test_registry_lists_both_sources():
    ids = [d.id for d in list_descriptors()]
    assert ids == ["open_meteo_era5", "nasa_power", "open_meteo_forecast"]
    assert get_provider(None).descriptor.id == "open_meteo_era5"
    with pytest.raises(ValueError, match="Unknown weather source"):
        get_provider("era6")


@pytest.mark.unit
def test_parse_restamps_to_period_end_and_converts_to_local_time():
    start = datetime(2023, 7, 15, 6, tzinfo=timezone.utc)
    points = NasaPowerProvider().parse(power_payload(start, 4), DUBAI)
    assert len(points) == 4
    first = points[0]
    assert first.timestamp == (start + PERIOD_STAMP_SHIFT)
    assert first.timestamp.utcoffset() == timedelta(hours=4)
    assert first.direct_radiation_w_m2 == pytest.approx(450.0)  # GHI - DHI
    assert first.dni_w_m2 == 700.0
    assert first.cloud_cover_percent == 20.0
    assert first.soil_temperature_c == 45.0
    assert first.longwave_down_w_m2 == 420.0


@pytest.mark.unit
def test_fill_values_drop_core_points_and_null_optional_values():
    start = datetime(2023, 7, 15, 6, tzinfo=timezone.utc)
    points = NasaPowerProvider().parse(power_payload(start, 4, fill_at=1), DUBAI)
    assert len(points) == 3  # the gap is reported later by normalize_timeline
    payload = power_payload(start, 2)
    first_key = next(iter(payload["properties"]["parameter"]["CLOUD_AMT"]))
    payload["properties"]["parameter"]["CLOUD_AMT"][first_key] = FILL
    assert NasaPowerProvider().parse(payload, DUBAI)[0].cloud_cover_percent is None


@pytest.mark.unit
def test_units_are_converted_or_rejected():
    start = datetime(2023, 7, 15, 6, tzinfo=timezone.utc)
    payload = power_payload(start, 2, units={"ALLSKY_SFC_SW_DWN": "MJ/hr", "CLOUD_AMT": "1", "T2M": "K"},
                            cloud=0.25)
    point = NasaPowerProvider().parse(payload, DUBAI)[0]
    assert point.ghi_w_m2 == pytest.approx(600.0 * 1e6 / 3600.0)
    assert point.cloud_cover_percent == pytest.approx(25.0)
    assert point.air_temperature_c == pytest.approx(35.0 - 273.15)
    with pytest.raises(RuntimeError, match="unsupported unit"):
        NasaPowerProvider().parse(power_payload(start, 2, units={"ALLSKY_SFC_SW_DIFF": "kW/m^2"}), DUBAI)


@pytest.mark.unit
def test_missing_core_parameter_is_an_upstream_error():
    payload = power_payload(datetime(2023, 7, 15, tzinfo=timezone.utc), 2)
    del payload["properties"]["parameter"]["RH2M"]
    with pytest.raises(RuntimeError, match="RH2M"):
        NasaPowerProvider().parse(payload, DUBAI)


@pytest.mark.unit
def test_build_params_namespace_dates_and_optional_parameters():
    tz = ZoneInfo(DUBAI.timezone)
    provider = NasaPowerProvider()
    params = provider.build_params(DUBAI, datetime(2023, 7, 1, 0, tzinfo=tz),
                                   datetime(2023, 8, 1, 13, tzinfo=tz),
                                   ("cloud_cover", "soil_temperature_0_to_7cm"))
    assert params["provider"] == "nasa_power"
    assert params["time-standard"] == "UTC"
    assert params["start"] == "20230630"  # local midnight = 20:00 UTC minus the re-stamp hour
    assert params["end"] == "20230801"
    assert {"CLOUD_AMT", "TS", "ALLSKY_SFC_LW_DWN"} <= set(params["parameters"].split(","))
    plain = provider.build_params(DUBAI, datetime(2023, 7, 1, tzinfo=tz), datetime(2023, 7, 2, tzinfo=tz), ())
    assert "CLOUD_AMT" not in plain["parameters"]
    with pytest.raises(ValueError, match="Unsupported weather variables"):
        provider.build_params(DUBAI, datetime(2023, 7, 1, tzinfo=tz), datetime(2023, 7, 2, tzinfo=tz),
                              ("snow_depth",))


@pytest.mark.unit
def test_date_guards():
    tz = ZoneInfo(DUBAI.timezone)
    provider = NasaPowerProvider()
    with pytest.raises(ValueError, match="2001-01-01"):
        provider.validate_window(datetime(2000, 6, 1, tzinfo=tz), datetime(2000, 6, 2, tzinfo=tz))
    recent = datetime.now(timezone.utc).astimezone(tz)
    with pytest.raises(ValueError, match="delayed"):
        provider.validate_window(recent - timedelta(days=2), recent)
    provider.validate_window(datetime(2023, 7, 1, tzinfo=tz), datetime(2023, 7, 31, tzinfo=tz))


@pytest.mark.unit
def test_open_meteo_params_are_unchanged():
    tz = ZoneInfo(DUBAI.timezone)
    start, end = datetime(2023, 7, 1, tzinfo=tz), datetime(2023, 8, 1, 13, tzinfo=tz)
    via_provider = get_provider("open_meteo_era5").build_params(DUBAI, start, end, ("cloud_cover",))
    direct = weather_module.build_request_params(
        city=DUBAI, start_date=start.date(), end_date=end.date(), extra_variables=("cloud_cover",))
    assert via_provider == direct
    assert "provider" not in direct


@pytest.mark.asyncio
@pytest.mark.unit
async def test_download_retries_then_reports_errors(monkeypatch):
    calls = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        assert "provider" not in request.url.params
        if calls["n"] == 1:
            return httpx.Response(503, json={"messages": ["busy"]})
        return httpx.Response(200, json={"ok": True})

    real_client = httpx.AsyncClient

    async def no_sleep(_seconds):
        return None

    monkeypatch.setattr(power_module, "_sleep", no_sleep)
    monkeypatch.setattr(power_module.httpx, "AsyncClient",
                        lambda **kw: real_client(transport=httpx.MockTransport(handler), **kw))
    assert await NasaPowerProvider().download({"provider": "nasa_power", "start": "20230701"}) == {"ok": True}
    assert calls["n"] == 2

    monkeypatch.setattr(power_module.httpx, "AsyncClient", lambda **kw: real_client(
        transport=httpx.MockTransport(lambda r: httpx.Response(422, json={"messages": ["bad dates"]})), **kw))
    with pytest.raises(RuntimeError, match="HTTP 422: bad dates"):
        await NasaPowerProvider().download({"start": "20230701"})


@pytest.mark.asyncio
@pytest.mark.unit
async def test_range_dispatch_caches_records_catalog_and_metadata(monkeypatch, tmp_path):
    tz = ZoneInfo(DUBAI.timezone)
    start_local = datetime(2023, 7, 15, 10, tzinfo=tz)
    downloads = {"n": 0}

    async def fake_download(self, params):
        downloads["n"] += 1
        begin = datetime.strptime(params["start"], "%Y%m%d").replace(tzinfo=timezone.utc)
        return power_payload(begin, 72)

    monkeypatch.setattr(weather_module, "CACHE_DIRECTORY", tmp_path)
    monkeypatch.setattr(NasaPowerProvider, "download", fake_download)

    kwargs = dict(city=DUBAI, start_time_local=start_local, end_time_local=start_local + timedelta(hours=2),
                  extra_variables=("cloud_cover", "soil_temperature_0_to_7cm"), source="nasa_power")
    series = await weather_module.get_historical_weather_range(**kwargs)
    assert series.source.provider == "NASA POWER"
    assert series.source.source_id == "nasa_power"
    assert series.source.substitutions == [SOIL_SUBSTITUTION]
    assert series.source.from_cache is False
    assert series.points[0].timestamp <= start_local - timedelta(hours=1)
    assert all(p.longwave_down_w_m2 == 420.0 for p in series.points)

    payloads = [p for p in tmp_path.glob("*.json") if not p.name.endswith(".meta.json")]
    assert len(payloads) == 1
    assert sidecar_path(payloads[0]).exists()

    again = await weather_module.get_historical_weather_range(**kwargs)
    assert again.source.from_cache is True
    assert downloads["n"] == 1
    assert date(2023, 7, 15) == again.requested_start_time.date()


@pytest.mark.unit
def test_captured_dubai_power_fixture():
    """Real NASA POWER v2.10.5 response captured by scripts/capture_power_fixture.py (Z1)."""
    import json
    from pathlib import Path

    fixture = Path(__file__).parent / "fixtures" / "weather" / "nasa_power_dubai_2023-07-15.json"
    payload = json.loads(fixture.read_text(encoding="utf-8"))
    points = NasaPowerProvider().parse(payload, DUBAI)
    assert len(points) == 48
    day_points = [p for p in points if p.timestamp.date() == date(2023, 7, 15)]
    peak = max(day_points, key=lambda p: p.ghi_w_m2)
    assert 12 <= peak.timestamp.hour <= 13
    assert peak.ghi_w_m2 > 750.0
    assert all(p.longwave_down_w_m2 is not None and p.longwave_down_w_m2 > 350.0 for p in day_points)
    assert all(p.soil_temperature_c is not None and p.cloud_cover_percent is not None for p in day_points)


```

### File: `backend/tests/test_stage22_weather_source.py`
```python
"""Stage 22 (ADR 0022): weather_source in EnvironmentAssumptions and hash invariance."""

import pytest
from pydantic import ValidationError

from app.schemas.environment import (
    DEFAULT_WEATHER_SOURCE, EnvironmentAssumptions, preset_assumptions,
)
from app.schemas.robustness import VARIANT_PRESETS, apply_variant
from app.services.environment_model import required_weather_variables, weather_request_options
from app.services.optimization.warm_start import compatibility_issues
from app.services.reproducibility import parameter_fingerprint
from app.services.surrogate.context import context_sha256
from tests.test_optimization import make_request
from tests.test_surrogate_core import make_spec

NASA = {"weather_source": "nasa_power"}


@pytest.mark.unit
def test_default_source_is_omitted_from_every_dump():
    default = EnvironmentAssumptions()
    assert default.weather_source == DEFAULT_WEATHER_SOURCE
    assert "weather_source" not in default.model_dump()
    assert "weather_source" not in default.model_dump(mode="json")
    explicit = EnvironmentAssumptions(weather_source="open_meteo_era5")
    assert explicit.model_dump(mode="json") == default.model_dump(mode="json")


@pytest.mark.unit
def test_non_default_source_is_serialised_and_round_trips():
    nasa = EnvironmentAssumptions(**NASA)
    dumped = nasa.model_dump(mode="json")
    assert dumped["weather_source"] == "nasa_power"
    assert EnvironmentAssumptions(**dumped) == nasa
    with pytest.raises(ValidationError):
        EnvironmentAssumptions(weather_source="era6")


@pytest.mark.unit
def test_parameter_fingerprint_unchanged_for_default_source():
    legacy = preset_assumptions("legacy_stage1")
    assert parameter_fingerprint(legacy) == parameter_fingerprint(
        legacy.model_copy(update={"weather_source": "open_meteo_era5"}))
    assert parameter_fingerprint(EnvironmentAssumptions()) != parameter_fingerprint(
        EnvironmentAssumptions(**NASA))


@pytest.mark.unit
def test_context_hash_unchanged_for_default_source(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    explicit = make_spec(person, control_material, rc_material,
                         environment_assumptions=spec.environment_assumptions.model_copy(
                             update={"weather_source": "open_meteo_era5"}))
    nasa = make_spec(person, control_material, rc_material,
                     environment_assumptions=spec.environment_assumptions.model_copy(update=NASA))
    assert context_sha256(spec) == context_sha256(explicit)
    assert context_sha256(spec) != context_sha256(nasa)


@pytest.mark.unit
def test_weather_request_options_keep_the_stage21_signature_for_default():
    default = EnvironmentAssumptions()
    assert weather_request_options(default) == {"extra_variables": required_weather_variables(default)}
    nasa = EnvironmentAssumptions(**NASA)
    assert weather_request_options(nasa) == {
        "extra_variables": required_weather_variables(nasa), "source": "nasa_power",
    }


@pytest.mark.unit
def test_describe_names_the_source_and_the_soil_proxy():
    default_notes = EnvironmentAssumptions().describe()
    assert default_notes[0] == ("Air temperature, relative humidity, 10 m wind speed and GHI are "
                                "taken from ERA5 via Open-Meteo.")
    assert not any("TS" in note for note in default_notes)
    nasa_notes = EnvironmentAssumptions(**NASA).describe()
    assert "NASA POWER" in nasa_notes[0]
    assert any("earth skin temperature" in note for note in nasa_notes)
    shaded = EnvironmentAssumptions(mean_radiant_temperature_method="equal_to_air", **NASA).describe()
    assert not any("earth skin temperature" in note for note in shaded)


@pytest.mark.unit
def test_surrogate_compatibility_names_the_weather_source(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    request = make_request(person, control_material, rc_material,
                           environment_assumptions=spec.environment_assumptions.model_copy(update=NASA))
    issues = compatibility_issues(spec, ["mean_skin_cooling_c"], request)
    assert "weather_source: model open_meteo_era5 vs request nasa_power" in issues
    assert "environment_assumptions differ from the model context" not in issues


@pytest.mark.unit
def test_nasa_power_robustness_preset(person, control_material, rc_material):
    base = make_request(person, control_material, rc_material)
    child = apply_variant(base, VARIANT_PRESETS["nasa-power"])
    assert child.environment_assumptions.weather_source == "nasa_power"
    assert (child.environment_assumptions.model_dump(exclude={"weather_source"})
            == base.environment_assumptions.model_dump())


@pytest.mark.unit
def test_openapi_is_generated(client):
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/api/v1/weather/compare" in response.json()["paths"]

```

### File: `backend/tests/test_stage23_simulation_comparison.py`
```python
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

```

### File: `backend/tests/test_stage23_solar_spectrum.py`
```python
import io

import pytest

from app.services.solar_spectrum import (
    MINIMUM_SOLAR_COVERAGE,
    SOLAR_LOWER_UM,
    SOLAR_UPPER_UM,
    derive_version_optical_parameters,
    summarize_solar_spectrum,
)


def make_spectrum(fn, start: float = 0.28, stop: float = 2.50, step: float = 0.01) -> list[dict]:
    count = int(round((stop - start) / step)) + 1
    return [
        {"wavelength_um": round(start + i * step, 4), "value": float(fn(start + i * step))}
        for i in range(count)
    ]


def to_csv_bytes(points: list[dict]) -> bytes:
    lines = ["wavelength_um,value"]
    lines.extend(f"{p['wavelength_um']},{p['value']}" for p in points)
    return ("\n".join(lines) + "\n").encode("utf-8")


@pytest.mark.unit
def test_constant_solar_spectrum_preserves_constant_value():
    summary = summarize_solar_spectrum(
        make_spectrum(lambda _: 0.92),
        spectrum_type="solar_reflectance",
    )
    assert summary.solar_lower_um == pytest.approx(SOLAR_LOWER_UM)
    assert summary.solar_upper_um == pytest.approx(SOLAR_UPPER_UM)
    assert summary.solar_weighted_average == pytest.approx(0.92, abs=1e-4)
    assert summary.uv_average == pytest.approx(0.92, abs=1e-4)
    assert summary.visible_average == pytest.approx(0.92, abs=1e-4)
    assert summary.nir_average == pytest.approx(0.92, abs=1e-4)
    assert summary.solar_coverage == pytest.approx(1.0, abs=1e-4)
    assert summary.usable_for_version is True


@pytest.mark.unit
def test_subband_step_reflectance_separates_uv_visible_and_nir():
    points = make_spectrum(
        lambda w: 0.20 if w <= 0.40 else (0.95 if w <= 0.70 else 0.75),
        step=0.005,
    )
    summary = summarize_solar_spectrum(points, spectrum_type="solar_reflectance")
    assert summary.uv_average == pytest.approx(0.20, abs=0.01)
    assert summary.visible_average == pytest.approx(0.95, abs=0.02)
    assert summary.nir_average == pytest.approx(0.75, abs=0.02)
    assert 0.75 < (summary.solar_weighted_average or 0.0) < 0.95


@pytest.mark.unit
def test_narrow_solar_spectrum_is_rejected_for_version_derivation():
    # Visible-only 0.45-0.65 um covers less than 90% of total AM1.5G energy.
    points = make_spectrum(lambda _: 0.90, start=0.45, stop=0.65, step=0.01)
    summary = summarize_solar_spectrum(points, spectrum_type="solar_reflectance")
    assert summary.solar_coverage < MINIMUM_SOLAR_COVERAGE
    assert summary.usable_for_version is False


@pytest.mark.unit
def test_combined_derivation_flags_optical_conservation_conflict():
    derivation = derive_version_optical_parameters(
        {
            "solar_reflectance": make_spectrum(lambda _: 0.85),
            "solar_transmittance": make_spectrum(lambda _: 0.30),
        },
        material_version_id="ver-1",
        version_number=1,
    )
    assert derivation.usable is False
    assert "solar_reflectance" not in derivation.derived_fields
    assert any("Optical conservation violated" in w for w in derivation.warnings)


@pytest.mark.integration
def test_solar_summary_and_combined_derivation_endpoints(client):
    created = client.post(
        "/api/v1/materials",
        json={
            "name": "Stage 23 Spectral RC Polymer",
            "slug": "stage-23-spectral-rc-polymer",
            "description": "Test material for ASTM G173-03 + Planck derivation",
            "institution": "Test Lab",
            "initial_version": {
                "mode": "opaque_emitter",
                "clothing_insulation_clo": 0.4,
                "solar_reflectance": 0.80,
                "solar_transmittance": 0.0,
                "infrared_emissivity": 0.90,
                "infrared_transmittance": 0.0,
                "projected_solar_area_factor": 0.25,
                "source_type": "measured",
            },
        },
    )
    assert created.status_code == 201
    version_id = created.json()["versions"][0]["id"]

    solar_csv = to_csv_bytes(make_spectrum(lambda w: 0.94 if w >= 0.40 else 0.82))
    mir_csv = to_csv_bytes(
        make_spectrum(lambda w: 0.96 if 8.0 <= w <= 13.0 else 0.25, start=2.5, stop=25.0, step=0.05)
    )

    r1 = client.post(
        f"/api/v1/materials/versions/{version_id}/spectra",
        data={"spectrum_type": "solar_reflectance"},
        files={"file": ("solar_refl.csv", io.BytesIO(solar_csv), "text/csv")},
    )
    assert r1.status_code == 200

    r2 = client.post(
        f"/api/v1/materials/versions/{version_id}/spectra",
        data={"spectrum_type": "mir_emissivity"},
        files={"file": ("mir_emis.csv", io.BytesIO(mir_csv), "text/csv")},
    )
    assert r2.status_code == 200

    # Reject solar-summary on an IR spectrum type.
    bad = client.get(f"/api/v1/materials/versions/{version_id}/spectra/mir_emissivity/solar-summary")
    assert bad.status_code == 422

    solar_res = client.get(
        f"/api/v1/materials/versions/{version_id}/spectra/solar_reflectance/solar-summary"
    )
    assert solar_res.status_code == 200
    solar_body = solar_res.json()
    assert solar_body["usable_for_version"] is True
    assert 0.90 < solar_body["solar_weighted_average"] < 0.95

    deriv_res = client.get(f"/api/v1/materials/versions/{version_id}/spectral-derivation")
    assert deriv_res.status_code == 200
    deriv = deriv_res.json()
    assert deriv["usable"] is True
    assert "solar_reflectance" in deriv["derived_fields"]
    assert "infrared_emissivity" in deriv["derived_fields"]
    assert "infrared_emissivity_window" in deriv["derived_fields"]
    assert deriv["derived_fields"]["infrared_emissivity_window"] == pytest.approx(0.96, abs=0.02)

```

### File: `backend/tests/test_stage24_batch_exports_and_weather.py`
```python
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

```

### File: `backend/tests/test_stage24_thermal_comfort_and_presets.py`
```python
"""Stage 24 (ADR 0024): dynamic thermal comfort, cumulative exceedance, and literature presets."""

import pytest

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import EnvironmentInput, MaterialInput, PersonInput
from app.services.heat_stress import excess_degree_hours
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS
from app.services.reproducibility import parameter_fingerprint
from app.services.thermal_comfort import compute_instantaneous_set_c, compute_tsens_and_disc
from app.services.two_node import MODEL_VERSION, simulate_material


@pytest.mark.unit
def test_model_version_and_parameter_fingerprint_remain_stage21_invariant():
    assert MODEL_VERSION == "0.11.0"
    default_assumptions = EnvironmentAssumptions()
    explicit_era5 = EnvironmentAssumptions(weather_source="open_meteo_era5")
    assert parameter_fingerprint(default_assumptions) == parameter_fingerprint(explicit_era5)


@pytest.mark.unit
def test_instantaneous_set_and_sensation_monotonic_with_cooling():
    set_warm = compute_instantaneous_set_c(
        skin_temperature_c=35.2,
        skin_wettedness=0.45,
        total_skin_heat_loss_w_m2=65.0,
        met=2.2,
    )
    set_cool = compute_instantaneous_set_c(
        skin_temperature_c=35.2,
        skin_wettedness=0.45,
        total_skin_heat_loss_w_m2=135.0,
        met=2.2,
    )
    assert set_cool < set_warm

    tsens_hot, disc_hot = compute_tsens_and_disc(
        core_temperature_c=37.9,
        skin_temperature_c=35.8,
        skin_wettedness=0.75,
        skin_blood_flow_kg_h_m2=45.0,
        met=2.4,
    )
    tsens_mild, disc_mild = compute_tsens_and_disc(
        core_temperature_c=37.1,
        skin_temperature_c=33.8,
        skin_wettedness=0.15,
        skin_blood_flow_kg_h_m2=10.0,
        met=2.4,
    )
    assert tsens_hot > tsens_mild
    assert disc_hot > disc_mild
    assert -5.0 <= tsens_hot <= 5.0
    assert -5.0 <= disc_hot <= 5.0


@pytest.mark.unit
def test_simulate_material_attaches_comfort_and_matches_heat_stress_integral():
    env = EnvironmentInput(
        air_temperature_c=39.0,
        mean_radiant_temperature_c=48.0,
        sky_temperature_c=22.0,
        relative_humidity_percent=35.0,
        wind_speed_m_s=1.2,
        solar_radiation_w_m2=850.0,
        sky_view_factor=0.5,
    )
    person = PersonInput(met=2.6, body_mass_kg=70.0, body_surface_area_m2=1.8)
    control = MaterialInput(
        name="Dark cotton",
        clothing_insulation_clo=0.55,
        solar_reflectance=0.20,
        solar_transmittance=0.0,
        infrared_emissivity=0.90,
    )
    rc = MaterialInput(
        name="Metafabric RC",
        clothing_insulation_clo=0.42,
        solar_reflectance=0.93,
        solar_transmittance=0.0,
        infrared_emissivity=0.95,
    )

    ctrl_res = simulate_material(120, 5, env, person, control)
    rc_res = simulate_material(120, 5, env, person, rc)

    assert all(p.set_temperature_c is not None for p in rc_res.time_series)
    assert all(p.thermal_sensation is not None for p in rc_res.time_series)
    assert all(p.thermal_discomfort is not None for p in rc_res.time_series)

    assert rc_res.time_series[-1].set_temperature_c < ctrl_res.time_series[-1].set_temperature_c

    expected_skin_dh = excess_degree_hours(ctrl_res, "skin_temperature_c", 35.0)
    expected_core_dh = excess_degree_hours(ctrl_res, "core_temperature_c", 38.0)
    assert ctrl_res.time_series[-1].cumulative_skin_excess_degree_hours == pytest.approx(
        expected_skin_dh, abs=1e-6
    )
    assert ctrl_res.time_series[-1].cumulative_core_excess_degree_hours == pytest.approx(
        expected_core_dh, abs=1e-6
    )


@pytest.mark.integration
def test_literature_material_presets_list_and_idempotent_seed(client, db_session):
    from sqlalchemy import delete
    from app.models.material import Material

    presets_resp = client.get("/api/v1/materials/presets")
    assert presets_resp.status_code == 200
    presets = presets_resp.json()
    assert len(presets) == len(LITERATURE_MATERIAL_PRESETS) == 8
    slugs = {p["slug"] for p in presets}
    assert "tio2-pla-ptfe-metafabric" in slugs
    assert "nanope-ir-transparent" in slugs
    assert "selective-mir-window-emitter" in slugs
    assert "asymmetric-two-zone-metafabric" in slugs

    # Ensure deterministic initial state inside the rolled-back test savepoint.
    db_session.execute(delete(Material).where(Material.slug.in_(slugs)))
    db_session.commit()

    first_seed = client.post("/api/v1/materials/seed-presets")
    assert first_seed.status_code == 200
    body_1 = first_seed.json()
    assert body_1["created_count"] == 8
    assert body_1["existing_count"] == 0
    assert len(body_1["items"]) == 8

    second_seed = client.post("/api/v1/materials/seed-presets")
    assert second_seed.status_code == 200
    body_2 = second_seed.json()
    assert body_2["created_count"] == 0
    assert body_2["existing_count"] == 8

    listed = client.get("/api/v1/materials?limit=50").json()
    metafabric = next(m for m in listed["items"] if m["slug"] == "tio2-pla-ptfe-metafabric")
    assert metafabric["solar_reflectance"] == pytest.approx(0.924)
    assert metafabric["infrared_emissivity"] == pytest.approx(0.945)
    assert metafabric["latest_mode"] == "opaque_emitter"

```

### File: `backend/tests/test_stage25_mlp_and_altitude.py`
```python
"""Stage 25 (ADR 0025): tests for ISA elevation barometric pressure physics,
default EnvironmentAssumptions hash invariance, MlpEnsembleEstimator surrogate
training/bundle round-trip, and structured surrogate model validation export.
"""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from app.models.surrogate import SurrogateModel
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.optimization import DecisionVariable
from app.schemas.simulation import EnvironmentInput, MaterialInput, PersonInput
from app.schemas.surrogate import SurrogateDatasetCreate, SurrogateTrainingCreate
from app.schemas.weather import (
    CityResponse,
    WeatherPoint,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)
from app.services.clothing import SEA_LEVEL_PRESSURE_PA, maximum_evaporation_w_m2, resolve_clothing
from app.services.environment_model import barometric_pressure_pa, derive_environment
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.features import WEATHER_FEATURES
from app.services.surrogate.model_export import (
    export_model_validation_csv,
    export_model_validation_json,
)
from app.services.surrogate.predictor import predict_table, with_features
from app.services.surrogate.registry import load_bundle, save_bundle
from app.services.surrogate.training import (
    MlpEnsembleEstimator,
    build_bundle,
    train_and_validate,
)
from app.services.two_node import (
    MODEL_VERSION,
    convection_coefficient_w_m2k,
    simulate_material,
    simulate_material_with_weather,
)


def _sample_spec() -> SurrogateDatasetCreate:
    return SurrogateDatasetCreate(
        name="Stage 25 synthetic dataset",
        city_ids=["dubai", "guangzhou", "lhasa"],
        years=[2022, 2023],
        months=[6, 7, 8],
        sample_days_per_month=1,
        local_start_hour=12,
        duration_minutes=120,
        output_interval_minutes=5,
        person=PersonInput(met=2.2, walking_speed_m_s=1.0),
        control_material=MaterialInput(
            name="Control",
            clothing_insulation_clo=0.5,
            solar_reflectance=0.35,
            infrared_emissivity=0.9,
        ),
        base_material=MaterialInput(
            name="Base RC",
            clothing_insulation_clo=0.4,
            solar_reflectance=0.9,
            infrared_emissivity=0.95,
        ),
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.3, upper=0.96),
            DecisionVariable(name="infrared_emissivity", lower=0.5, upper=0.98),
        ],
        material_count=16,
        seed=7,
    )


def _synthetic_frame(spec: SurrogateDatasetCreate) -> pd.DataFrame:
    rng = np.random.default_rng(25)
    rows: list[dict] = []
    cities = [("dubai", 25.2), ("guangzhou", 23.1), ("lhasa", 29.65)]
    for city_id, lat in cities:
        for year in (2022, 2023):
            for month in (6, 7, 8):
                air = 34.0 + (2.0 if city_id == "dubai" else -4.0 if city_id == "lhasa" else 0.5)
                ghi = 880.0 + (120.0 if city_id == "lhasa" else 0.0)
                weather = {
                    "air_temperature_mean_c": air,
                    "air_temperature_max_c": air + 1.5,
                    "relative_humidity_mean_percent": 45.0,
                    "vapor_pressure_mean_kpa": 2.2,
                    "wind_speed_mean_m_s": 1.8,
                    "ghi_mean_w_m2": ghi,
                    "ghi_max_w_m2": ghi + 60.0,
                    "dni_mean_w_m2": ghi * 0.78,
                    "dhi_mean_w_m2": ghi * 0.22,
                    "sky_temperature_mean_c": air - 16.0,
                    "surround_temperature_mean_c": air + 9.0,
                    "surround_temperature_max_c": air + 11.0,
                }
                assert tuple(weather.keys()) == WEATHER_FEATURES
                for mat_idx in range(16):
                    rho = 0.32 + 0.04 * mat_idx
                    eps = 0.52 + 0.028 * mat_idx
                    skin_cooling = (
                        1.8 * (rho - 0.35) * (ghi / 900.0)
                        + 0.45 * (eps - 0.85)
                        + float(rng.normal(0.0, 0.004))
                    )
                    core_cooling = 0.22 * skin_cooling + float(rng.normal(0.0, 0.001))
                    rows.append({
                        "city_id": city_id,
                        "latitude": lat,
                        "month": month,
                        "sample_date": f"{year}-{month:02d}-15",
                        "weight_days": 30.0,
                        "material_index": mat_idx,
                        "solar_reflectance": rho,
                        "infrared_emissivity": eps,
                        **weather,
                        "mean_skin_cooling_c": skin_cooling,
                        "mean_core_cooling_c": core_cooling,
                        "skin_excess_degree_hours": max(0.0, 1.4 - 0.9 * skin_cooling),
                        "peak_core_temperature_c": 37.55 - core_cooling,
                    })
    return pd.DataFrame(rows)


@pytest.mark.unit
def test_default_environment_assumptions_omit_elevation_pressure_and_preserve_hashes():
    default_dump = EnvironmentAssumptions().model_dump()
    assert "account_for_elevation_pressure" not in default_dump
    assert "weather_source" not in default_dump

    explicit_false = EnvironmentAssumptions(account_for_elevation_pressure=False)
    assert "account_for_elevation_pressure" not in explicit_false.model_dump()

    spec_default = _sample_spec()
    spec_false = spec_default.model_copy(
        update={"environment_assumptions": explicit_false}
    )
    assert context_sha256(spec_default) == context_sha256(spec_false)
    assert current_fingerprint(spec_default) == current_fingerprint(spec_false)

    enabled = EnvironmentAssumptions(account_for_elevation_pressure=True)
    assert enabled.model_dump()["account_for_elevation_pressure"] is True
    assert any("ISA troposphere" in line for line in enabled.describe())


@pytest.mark.unit
def test_isa_barometric_pressure_and_lhasa_hypobaric_thermoregulation():
    assert barometric_pressure_pa(0.0) == pytest.approx(SEA_LEVEL_PRESSURE_PA, rel=1e-6)
    lhasa_p = barometric_pressure_pa(3650.0)
    assert 64000.0 < lhasa_p < 65000.0

    hc_sea = convection_coefficient_w_m2k(2.0, None)
    hc_lhasa = convection_coefficient_w_m2k(2.0, lhasa_p)
    assert hc_lhasa == pytest.approx(hc_sea * ((lhasa_p / SEA_LEVEL_PRESSURE_PA) ** 0.55))
    assert hc_lhasa < hc_sea

    garment = MaterialInput(
        name="RC Metafabric",
        clothing_insulation_clo=0.45,
        solar_reflectance=0.92,
        infrared_emissivity=0.95,
    )
    clothing = resolve_clothing(garment)
    emax_sea = maximum_evaporation_w_m2(clothing, hc_sea, 5.6, 1.4, atmospheric_pressure_pa=None)
    emax_lhasa = maximum_evaporation_w_m2(
        clothing, hc_lhasa, 5.6, 1.4, atmospheric_pressure_pa=lhasa_p
    )
    assert emax_lhasa > emax_sea

    person = PersonInput(met=2.6, walking_speed_m_s=1.1)
    env_sea = EnvironmentInput(
        air_temperature_c=25.0,
        mean_radiant_temperature_c=42.0,
        sky_temperature_c=-2.0,
        relative_humidity_percent=30.0,
        wind_speed_m_s=2.0,
        solar_radiation_w_m2=1050.0,
        direct_normal_irradiance_w_m2=920.0,
        diffuse_horizontal_irradiance_w_m2=130.0,
        atmospheric_pressure_pa=None,
    )
    env_lhasa = env_sea.model_copy(update={"atmospheric_pressure_pa": lhasa_p})

    res_sea = simulate_material(120, 5, env_sea, person, garment)
    res_lhasa = simulate_material(120, 5, env_lhasa, person, garment)

    assert res_lhasa.diagnostics.normalized_residual_percent < 0.05
    assert any("hypobaric / altitude pressure correction enabled" in n for n in res_lhasa.assumptions_applied)
    assert not any("hypobaric" in n for n in res_sea.assumptions_applied)
    assert res_lhasa.time_series[-1].maximum_evaporation_w_m2 > res_sea.time_series[-1].maximum_evaporation_w_m2


@pytest.mark.unit
def test_weather_interpolator_passes_city_elevation_only_when_enabled():
    t0 = datetime(2023, 7, 15, 12, 0, tzinfo=timezone.utc)
    t1 = datetime(2023, 7, 15, 13, 0, tzinfo=timezone.utc)
    t2 = datetime(2023, 7, 15, 14, 0, tzinfo=timezone.utc)
    series = WeatherTimeSeries(
        city=CityResponse(
            id="lhasa",
            name="Lhasa",
            country="China",
            latitude=29.652,
            longitude=91.1721,
            elevation_m=3650.0,
            timezone="Asia/Shanghai",
            climate_type="high_altitude_solar",
        ),
        requested_start_time=t0,
        requested_end_time=t2,
        points=[
            WeatherPoint(
                timestamp=ts,
                air_temperature_c=24.0,
                relative_humidity_percent=32.0,
                wind_speed_m_s=2.0,
                ghi_w_m2=1020.0,
                direct_radiation_w_m2=880.0,
                diffuse_radiation_w_m2=140.0,
                dni_w_m2=940.0,
                cloud_cover_percent=15.0,
                soil_temperature_c=26.0,
            )
            for ts in (t0, t1, t2)
        ],
        source=WeatherSourceMetadata(
            provider="Open-Meteo",
            dataset="ERA5",
            model="ERA5",
            latitude=29.652,
            longitude=91.1721,
            elevation_m=3650.0,
            timezone="Asia/Shanghai",
            downloaded_at=t0,
            from_cache=True,
            attribution="ERA5",
        ),
    )

    env_default = derive_environment(
        air_temperature_c=24.0,
        relative_humidity_percent=32.0,
        wind_speed_m_s=2.0,
        ghi_w_m2=1020.0,
        cloud_cover_percent=15.0,
        soil_temperature_c=26.0,
        assumptions=EnvironmentAssumptions(),
        elevation_m=3650.0,
    )
    assert env_default.atmospheric_pressure_pa is None

    person = PersonInput(met=2.4, walking_speed_m_s=1.0)
    garment = MaterialInput(name="RC", clothing_insulation_clo=0.4, solar_reflectance=0.9, infrared_emissivity=0.95)
    run_off = simulate_material_with_weather(120, 10, series, person, garment, EnvironmentAssumptions())
    run_on = simulate_material_with_weather(
        120,
        10,
        series,
        person,
        garment,
        EnvironmentAssumptions(account_for_elevation_pressure=True),
    )
    assert run_on.final_skin_temperature_c != run_off.final_skin_temperature_c
    assert any("hypobaric" in note for note in run_on.assumptions_applied)


@pytest.mark.unit
def test_mlp_ensemble_surrogate_training_bundle_roundtrip_and_export(tmp_path: Path):
    spec = _sample_spec()
    frame = _synthetic_frame(spec)
    training = SurrogateTrainingCreate(
        name="Stage 25 MLP Ensemble",
        dataset_id="ds-stage25",
        targets=["mean_skin_cooling_c", "skin_excess_degree_hours"],
        feature_set="physics_informed",
        target_mode="absolute",
        regressor_type="mlp_ensemble",
        mlp_hidden_layers=[32, 16],
        mlp_ensemble_size=4,
        max_iter=120,
        random_seed=11,
    )

    outcome = train_and_validate(frame, spec, training)
    assert outcome.report.regressor_type == "mlp_ensemble"
    assert set(outcome.estimators.keys()) == {"mean_skin_cooling_c", "skin_excess_degree_hours"}
    for est in outcome.estimators.values():
        assert isinstance(est, MlpEnsembleEstimator)
        assert len(est.members) == 4

    bundle = build_bundle(
        outcome,
        spec=spec,
        training=training,
        model_id="mdl-stage25",
        dataset_id="ds-stage25",
    )
    bundle_path = tmp_path / "mlp_bundle.joblib"
    sha = save_bundle(bundle, bundle_path)
    loaded = load_bundle(str(bundle_path), sha)

    eval_table = with_features(loaded, spec, frame.iloc[:12].copy())
    preds = predict_table(loaded, eval_table)
    point, lower, upper = preds["mean_skin_cooling_c"]
    assert point.shape == (12,)
    assert np.all(lower <= point + 1e-9)
    assert np.all(upper >= point - 1e-9)
    assert np.mean(upper - lower) > 0.0


def test_surrogate_model_export_endpoint_csv_and_json(client, db_session):
    spec = _sample_spec()
    frame = _synthetic_frame(spec)
    training = SurrogateTrainingCreate(
        name="Exportable MLP Surrogate",
        dataset_id="ds-export",
        targets=["mean_skin_cooling_c"],
        feature_set="base",
        target_mode="absolute",
        regressor_type="mlp_ensemble",
        mlp_hidden_layers=[24, 12],
        mlp_ensemble_size=3,
        max_iter=80,
        validation_splits=["grouped_kfold", "leave_one_city"],
    )
    outcome = train_and_validate(frame, spec, training)

    now = datetime.now(timezone.utc)
    orm_model = SurrogateModel(
        name=training.name,
        dataset_id=None,
        status="completed",
        accepted=outcome.report.passed,
        accepted_uses=list(outcome.report.accepted_uses),
        training_spec_json=training.model_dump(mode="json"),
        spec_json=spec.model_dump(mode="json"),
        targets_json=list(training.targets),
        report_json=outcome.report.model_dump(mode="json"),
        context_sha256=context_sha256(spec),
        model_version=MODEL_VERSION,
        parameter_fingerprint=current_fingerprint(spec),
        bundle_format=5,
        created_at=now,
        updated_at=now,
        completed_at=now,
    )
    db_session.add(orm_model)
    db_session.flush()

    from app.services.surrogate.jobs import model_to_detail

    detail = model_to_detail(orm_model)
    assert detail.regressor_type == "mlp_ensemble"
    csv_body = export_model_validation_csv(detail)
    assert "mlp_ensemble" in csv_body
    assert "acceptance_check" in csv_body
    assert "split_metrics" in csv_body

    json_body = export_model_validation_json(detail)
    assert '"regressor_type": "mlp_ensemble"' in json_body

    resp_csv = client.get(f"/api/v1/surrogate/models/{orm_model.id}/export?format=csv")
    assert resp_csv.status_code == 200
    assert "mlp_ensemble" in resp_csv.text

    resp_md = client.get(f"/api/v1/surrogate/models/{orm_model.id}/report.md")
    assert resp_md.status_code == 200
    assert "mlp_ensemble" in resp_md.text

```

### File: `backend/tests/test_stage26_gaps_closure.py`
```python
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

```

### File: `backend/tests/test_stage27_closure.py`
```python
"""Unit tests for Stage 27 (ADR 0027) requirement-closure features:
1. L1 absolute_error point_loss in HistGradientBoosting surrogate training.
2. Conditional hypobaric pressure feature (`atmospheric_pressure_mean_pa`) & domain checks.
3. Enforced physics fallback under `unvalidated_extrapolation` temporal status.
4. `force_refresh=True` weather cache overwrite & dynamic Beat cadence state tracking.
5. Multi-day / 1-year hourly weather history & export API bounds (`MAX_WEATHER_HISTORY_MINUTES`).
6. Stage 27 robustness presets (`ceres-longwave` and `elevation-pressure`).
"""

from __future__ import annotations

import asyncio
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd
import pytest

from app.core.cities import get_city
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.optimization import DecisionVariable, OptimizationCreate
from app.schemas.robustness import VARIANT_PRESETS, apply_variant
from app.schemas.simulation import EnvironmentInput, MaterialInput, PersonInput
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
from app.schemas.weather_pipeline import MAX_WEATHER_HISTORY_MINUTES, WeatherRefreshConfigUpdate
from app.services.optimization.metrics import compute_metrics
from app.services.surrogate.features import (
    PRESSURE_FEATURE,
    WEATHER_FEATURES,
    weather_feature_names,
    weather_features,
)
from app.services.surrogate.generation import frame_columns
from app.services.surrogate.inference import clear_context_cache, predict_from_weather
from app.services.surrogate.sampling import sample_materials
from app.services.surrogate.training import (
    build_bundle,
    context_columns,
    feature_columns_for,
    train_and_validate,
)
from app.services.two_node import simulate_material
from app.services.weather import city_to_response, request_cached_payload
from app.services.weather_interpolation import WeatherInterpolator
from app.services.weather_prefetch import (
    build_refresh_config,
    execute_scheduled_refresh,
    is_scheduled_refresh_due,
    save_refresh_schedule_override,
)


def _make_series(city_id: str, hours: int = 5, base_air_c: float = 28.0) -> WeatherTimeSeries:
    city = get_city(city_id)
    base = datetime(2023, 7, 15, 11, 0, tzinfo=timezone(timedelta(hours=8)))
    points = [
        WeatherPoint(
            timestamp=base + timedelta(hours=h),
            air_temperature_c=base_air_c + 0.3 * h,
            relative_humidity_percent=38.0,
            wind_speed_m_s=2.0,
            ghi_w_m2=950.0,
            direct_radiation_w_m2=800.0,
            diffuse_radiation_w_m2=150.0,
            dni_w_m2=880.0,
            cloud_cover_percent=12.0,
            soil_temperature_c=base_air_c + 4.0,
            longwave_down_w_m2=340.0,
        )
        for h in range(hours)
    ]
    return WeatherTimeSeries(
        city=CityResponse(**city_to_response(city).model_dump()),
        requested_start_time=base + timedelta(hours=1),
        requested_end_time=base + timedelta(hours=min(3, hours - 1)),
        points=points,
        source=WeatherSourceMetadata(
            provider="Open-Meteo",
            dataset="ERA5",
            model="ERA5",
            latitude=city.latitude,
            longitude=city.longitude,
            elevation_m=city.elevation_m,
            timezone=city.timezone,
            downloaded_at=datetime.now(timezone.utc),
            from_cache=True,
            attribution="test",
            payload_sha256=f"s27-{city_id}-{hours}",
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
            source_id="open_meteo_era5",
        ),
    )


def _mini_dataset_and_bundle(
    *,
    point_loss: str = "absolute_error",
    hypobaric: bool = False,
) -> tuple[SurrogateDatasetCreate, dict]:
    assumptions = EnvironmentAssumptions(account_for_elevation_pressure=hypobaric)
    spec = SurrogateDatasetCreate(
        name="Stage 27 unit test set",
        city_ids=["dubai", "guangzhou", "singapore", "lhasa"],
        year=2023,
        months=[6, 7],
        sample_days_per_month=1,
        duration_minutes=60,
        output_interval_minutes=15,
        person=PersonInput(met=2.4, walking_speed_m_s=1.0),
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
        environment_assumptions=assumptions,
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.96),
            DecisionVariable(name="infrared_emissivity", lower=0.4, upper=0.98),
        ],
        material_count=16,
        seed=27,
    )
    from app.services.two_node import simulate_material_with_interpolator

    sampled, _ = sample_materials(spec)
    rows = []
    for city_id, month, air in [
        ("dubai", 6, 40.0),
        ("dubai", 7, 42.0),
        ("guangzhou", 6, 33.5),
        ("guangzhou", 7, 35.0),
        ("singapore", 7, 31.5),
        ("lhasa", 7, 24.5),
    ]:
        city = get_city(city_id)
        wx = _make_series(city_id, base_air_c=air)
        interp = WeatherInterpolator.from_series(wx, assumptions=assumptions)
        wx_feats = weather_features(interp, 60)
        ctrl = simulate_material_with_interpolator(60, 15, interp, spec.person, spec.control_material)
        for item in sampled:
            cand = simulate_material_with_interpolator(60, 15, interp, spec.person, item.material)
            m = compute_metrics([(1, ctrl, cand)], skin_threshold_c=35.0, core_threshold_c=38.0)
            rows.append({
                "city_id": city_id,
                "latitude": city.latitude,
                "month": month,
                "sample_date": f"2023-{month:02d}-15",
                "weight_days": 30.0,
                "material_index": item.index,
                **wx_feats,
                **item.parameters,
                "mean_skin_cooling_c": m.mean_skin_cooling_c,
                "skin_excess_degree_hours": m.skin_excess_degree_hours,
            })

    train_spec = SurrogateTrainingCreate(
        name="Stage 27 L1 GBDT",
        dataset_id="s27-ds",
        targets=["mean_skin_cooling_c", "skin_excess_degree_hours"],
        feature_set="physics_informed",
        target_mode="absolute",
        point_loss=point_loss,  # type: ignore[arg-type]
        validation_splits=["grouped_kfold"],
        min_samples_leaf=3,
        max_iter=80,
    )
    outcome = train_and_validate(pd.DataFrame(rows), spec, train_spec)
    bundle = build_bundle(
        outcome,
        spec=spec,
        training=train_spec,
        model_id="s27-model",
        dataset_id="s27-ds",
    )
    return spec, bundle


@pytest.mark.unit
def test_conditional_hypobaric_pressure_feature_preserves_default_schema():
    default_assumptions = EnvironmentAssumptions()
    hypo_assumptions = EnvironmentAssumptions(account_for_elevation_pressure=True)

    assert weather_feature_names(default_assumptions) == WEATHER_FEATURES
    assert PRESSURE_FEATURE not in weather_feature_names(default_assumptions)
    assert weather_feature_names(hypo_assumptions) == (*WEATHER_FEATURES, PRESSURE_FEATURE)

    lhasa_series = _make_series("lhasa")
    interp_default = WeatherInterpolator.from_series(lhasa_series, assumptions=default_assumptions)
    interp_hypo = WeatherInterpolator.from_series(lhasa_series, assumptions=hypo_assumptions)

    feats_default = weather_features(interp_default, 120)
    feats_hypo = weather_features(interp_hypo, 120)

    assert PRESSURE_FEATURE not in feats_default
    assert PRESSURE_FEATURE in feats_hypo
    assert 64000.0 < feats_hypo[PRESSURE_FEATURE] < 65000.0

    spec_hypo, bundle_hypo = _mini_dataset_and_bundle(hypobaric=True)
    assert PRESSURE_FEATURE in frame_columns(spec_hypo)
    assert PRESSURE_FEATURE in context_columns("absolute", "base", hypo_assumptions)
    assert PRESSURE_FEATURE in feature_columns_for(spec_hypo, "physics_informed", "absolute")
    assert PRESSURE_FEATURE in bundle_hypo["feature_columns"]
    assert PRESSURE_FEATURE in bundle_hypo["feature_ranges"]


@pytest.mark.unit
def test_l1_point_loss_and_unvalidated_temporal_extrapolation_enforces_physics_fallback():
    clear_context_cache()
    _, bundle = _mini_dataset_and_bundle(point_loss="absolute_error", hypobaric=False)
    assert bundle["training"]["point_loss"] == "absolute_error"
    assert bundle["estimators"]["mean_skin_cooling_c"].point.loss == "absolute_error"

    series = _make_series("guangzhou", base_air_c=34.0)
    grid = [{"solar_reflectance": float(r), "infrared_emissivity": 0.94} for r in np.linspace(0.3, 0.9, 5)]

    # In-training year with accepted=True -> serves trusted surrogate predictions (0 physics fallback runs)
    in_year = predict_from_weather(
        bundle=bundle,
        model_id="s27-model",
        model_name="Accepted L1 GBDT",
        accepted=True,
        request=SurrogatePredictRequest(
            city_id="guangzhou",
            sample_date=date(2023, 7, 15),
            materials=grid,
            mode="surrogate",
            physics_fallback=True,
        ),
        weather=series,
        temporal_status_value="in_training",
        training_years=[2023],
    )
    assert in_year.temporal_status == "in_training"
    assert in_year.physics_evaluations == 0
    assert all(p.source == "surrogate" for p in in_year.predictions)

    # Unvalidated temporal extrapolation (single-year model queried on 2025) -> enforces physics fallback!
    unval_year = predict_from_weather(
        bundle=bundle,
        model_id="s27-model",
        model_name="Accepted L1 GBDT",
        accepted=True,
        request=SurrogatePredictRequest(
            city_id="guangzhou",
            sample_date=date(2025, 7, 15),
            materials=grid,
            mode="surrogate",
            physics_fallback=True,
        ),
        weather=series,
        temporal_status_value="unvalidated_extrapolation",
        training_years=[2023],
    )
    assert unval_year.temporal_status == "unvalidated_extrapolation"
    assert unval_year.physics_evaluations == len(grid)
    assert all(p.source == "physics" and p.physics is not None for p in unval_year.predictions)
    assert any("2025" in w for w in unval_year.warnings)


@pytest.mark.unit
def test_force_refresh_overwrites_cached_weather_payload(tmp_path: Path):
    calls: list[int] = []

    async def fake_downloader(params: dict) -> dict:
        calls.append(len(calls) + 1)
        return {"version": len(calls), "params": params}

    params = {"provider": "open_meteo_forecast", "latitude": 25.2, "start_date": "2026-12-15"}
    with patch("app.services.weather.CACHE_DIRECTORY", tmp_path):
        first, from_cache_1 = asyncio.run(request_cached_payload(params, fake_downloader))
        assert from_cache_1 is False
        assert first["version"] == 1

        second, from_cache_2 = asyncio.run(request_cached_payload(params, fake_downloader))
        assert from_cache_2 is True
        assert second["version"] == 1
        assert len(calls) == 1

        refreshed, from_cache_3 = asyncio.run(
            request_cached_payload(params, fake_downloader, force_refresh=True)
        )
        assert from_cache_3 is False
        assert refreshed["version"] == 2
        assert len(calls) == 2

        after, from_cache_4 = asyncio.run(request_cached_payload(params, fake_downloader))
        assert from_cache_4 is True
        assert after["version"] == 2


@pytest.mark.unit
def test_dynamic_scheduled_refresh_cadence_and_forecast_recent_window(tmp_path: Path):
    cfg_path = tmp_path / "weather_refresh_config.json"
    state_path = tmp_path / "weather_refresh_state.json"

    save_refresh_schedule_override(
        WeatherRefreshConfigUpdate(
            scheduled_enabled=True,
            interval_seconds=3600,
            configured_city_ids=["dubai"],
            configured_sources=["open_meteo_forecast", "open_meteo_era5"],
        ),
        path=cfg_path,
    )

    t0 = datetime(2026, 12, 15, 10, 0, tzinfo=timezone.utc)
    assert is_scheduled_refresh_due(t0, 3600, None) is True

    fake_series = _make_series("dubai", hours=12)
    recorded_calls: list[dict] = []

    async def fake_range(**kwargs):
        recorded_calls.append(kwargs)
        return fake_series

    with patch("app.services.weather_prefetch.get_historical_weather_range", side_effect=fake_range):
        first_run = asyncio.run(
            execute_scheduled_refresh(now=t0, config_path=cfg_path, state_path=state_path)
        )
        assert first_run["enabled"] is True
        assert first_run["due"] is True
        assert len(first_run["items"]) == 2
        # Forecast source (latency_days=0) uses force_refresh=True on recent_7d; archive does not.
        forecast_call = next(c for c in recorded_calls if c.get("source") == "open_meteo_forecast")
        archive_call = next(c for c in recorded_calls if "source" not in c)
        assert forecast_call.get("force_refresh") is True
        assert "force_refresh" not in archive_call

        # 10 minutes later (< 3600 s): Beat poll skips cleanly
        not_due = asyncio.run(
            execute_scheduled_refresh(
                now=t0 + timedelta(minutes=10),
                config_path=cfg_path,
                state_path=state_path,
            )
        )
        assert not_due["due"] is False
        assert len(recorded_calls) == 2

        # Shorten interval_seconds dynamically in UI to 900 s (15 min) -> at t0 + 20 min it IS due!
        save_refresh_schedule_override(
            WeatherRefreshConfigUpdate(
                scheduled_enabled=True,
                interval_seconds=900,
                configured_city_ids=["dubai"],
                configured_sources=["open_meteo_forecast"],
            ),
            path=cfg_path,
        )
        second_run = asyncio.run(
            execute_scheduled_refresh(
                now=t0 + timedelta(minutes=20),
                config_path=cfg_path,
                state_path=state_path,
            )
        )
        assert second_run["due"] is True
        assert len(second_run["items"]) == 1

    cfg = build_refresh_config(path=cfg_path, state_path=state_path)
    assert cfg.last_scheduled_refresh_at is not None
    assert cfg.interval_seconds == 900


@pytest.mark.unit
def test_stage27_robustness_presets_and_year_history_limit():
    assert MAX_WEATHER_HISTORY_MINUTES == 366 * 1440
    assert "ceres-longwave" in VARIANT_PRESETS
    assert "elevation-pressure" in VARIANT_PRESETS

    base = OptimizationCreate(
        city_id="lhasa",
        year=2023,
        months=[7],
        person=PersonInput(met=2.4, walking_speed_m_s=1.0),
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
            DecisionVariable(name="solar_reflectance", lower=0.3, upper=0.96),
            DecisionVariable(name="infrared_emissivity", lower=0.4, upper=0.98),
        ],
    )
    ceres_req = apply_variant(base, VARIANT_PRESETS["ceres-longwave"])
    assert ceres_req.environment_assumptions.weather_source == "nasa_power"
    assert ceres_req.environment_assumptions.sky_temperature_method == "reanalysis_longwave"

    elev_req = apply_variant(base, VARIANT_PRESETS["elevation-pressure"])
    assert elev_req.environment_assumptions.account_for_elevation_pressure is True

```

### File: `backend/tests/test_stage28_closure.py`
```python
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

```

### File: `backend/tests/test_stage29_closure.py`
```python
"""Stage 29 (ADR 0029): System Requirement Full Closure unit and integration tests.

Covers:
1. Surrogate Accumulator max-aggregation for peak_set_temperature_c.
2. Multi-city equal-city-weight (mean) and worst_case surrogate triple aggregation in surrogate_assist.
3. Global Batch daily/monthly/city SET* comfort improvement metrics, backward compatibility with
   legacy rows/checkpoints, GeoJSON/CSV/JSON exports, and batch_comparison SET* comparison.
4. Climate Atlas annual_mean_set_cooling_c aggregation, cross-year (start_month > end_month)
   seasonal sampling + verification batch parity, span_temporal_status governance, and JSON export.
"""

from __future__ import annotations

import csv
import io
import json
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from app.api import atlases as atlases_api
from app.models.surrogate import SurrogateAtlas, SurrogateModel
from app.schemas.atlas import AtlasCreate, AtlasMaterial
from app.schemas.global_batch import DailyAdaptationResult, MonthlyAdaptationResult
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services import climate_adaptation
from app.services.batch_comparison import COMPARISON_METRICS, compare_batches
from app.services.checkpoints import request_sha256
from app.services.climate_adaptation import analyze_city_climate_adaptation, summarize_month
from app.services.global_batch_export import (
    build_batch_geojson,
    build_city_result_json,
    build_city_summary_csv,
    build_monthly_results_csv,
    build_sample_results_csv,
)
from app.services.optimization import evaluator as evaluator_module
from app.services.optimization.evaluator import prepare_samples
from app.services.optimization.surrogate_assist import aggregate_city_triples
from app.services.optimization.variables import candidate_material
from app.services.surrogate.atlas import (
    atlas_query_csv,
    atlas_query_json,
    atlas_window,
    build_atlas_context,
    material_summary,
    query_atlas,
    summarize_cities,
    verification_batch_request,
)
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.generation import evaluate_material
from app.services.surrogate.screening import MAX_AGGREGATED, Accumulator
from app.services.surrogate.temporal import IN_TRAINING, UNVALIDATED, VALIDATED, span_temporal_status
from app.services.surrogate.training import ANCHORED, build_bundle, train_and_validate
from app.services.two_node import MODEL_VERSION
from tests.test_stage15_anchors import day_offset_frames
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider
from tests.test_surrogate_core import fast_training, make_spec


@pytest.mark.unit
def test_accumulator_uses_max_for_peak_set_temperature():
    assert "peak_set_temperature_c" in MAX_AGGREGATED
    acc = Accumulator(["mean_set_temperature_c", "peak_set_temperature_c"], size=2)
    acc.add(
        10.0,
        {
            "mean_set_temperature_c": (
                np.array([30.0, 32.0]),
                np.array([29.5, 31.5]),
                np.array([30.5, 32.5]),
            ),
            "peak_set_temperature_c": (
                np.array([33.0, 34.0]),
                np.array([32.5, 33.5]),
                np.array([33.5, 34.5]),
            ),
        },
    )
    acc.add(
        20.0,
        {
            "mean_set_temperature_c": (
                np.array([33.0, 29.0]),
                np.array([32.5, 28.5]),
                np.array([33.5, 29.5]),
            ),
            "peak_set_temperature_c": (
                np.array([36.2, 31.0]),
                np.array([35.8, 30.6]),
                np.array([36.6, 31.4]),
            ),
        },
    )
    res = acc.result()
    # Weighted mean: (10*30 + 20*33)/30 = 32.0; (10*32 + 20*29)/30 = 30.0
    assert res["mean_set_temperature_c"][0] == pytest.approx([32.0, 30.0])
    # Max across days (NOT day-weighted mean): max(33.0, 36.2)=36.2; max(34.0, 31.0)=34.0
    assert res["peak_set_temperature_c"][0] == pytest.approx([36.2, 34.0])
    assert res["peak_set_temperature_c"][2] == pytest.approx([36.6, 34.5])


@pytest.mark.unit
def test_aggregate_city_triples_equal_city_weight_and_worst_case():
    targets = ["mean_skin_cooling_c", "peak_set_temperature_c", "skin_excess_degree_hours"]
    # City A had weight 31, City B had weight 10 (e.g. skipped days); per-city means must receive equal 50/50 weight!
    city_a = {
        "mean_skin_cooling_c": (np.array([1.2]), np.array([1.0]), np.array([1.4])),
        "peak_set_temperature_c": (np.array([35.0]), np.array([34.5]), np.array([35.5])),
        "skin_excess_degree_hours": (np.array([0.8]), np.array([0.6]), np.array([1.0])),
    }
    city_b = {
        "mean_skin_cooling_c": (np.array([0.4]), np.array([0.2]), np.array([0.6])),
        "peak_set_temperature_c": (np.array([37.4]), np.array([37.0]), np.array([37.8])),
        "skin_excess_degree_hours": (np.array([1.6]), np.array([1.4]), np.array([1.8])),
    }
    mean_res = aggregate_city_triples([city_a, city_b], targets, mode="mean")
    assert mean_res["mean_skin_cooling_c"][0] == pytest.approx([0.8])
    assert mean_res["skin_excess_degree_hours"][0] == pytest.approx([1.2])
    assert mean_res["peak_set_temperature_c"][0] == pytest.approx([37.4])

    worst_res = aggregate_city_triples([city_a, city_b], targets, mode="worst_case")
    assert worst_res["mean_skin_cooling_c"][0] == pytest.approx([0.4])  # min for cooling
    assert worst_res["skin_excess_degree_hours"][0] == pytest.approx([1.6])  # max for dose
    assert worst_res["peak_set_temperature_c"][0] == pytest.approx([37.4])


@pytest.mark.unit
def test_global_batch_set_metrics_backward_compat_exports_and_comparison(person, control_material, rc_material):
    from datetime import datetime
    from app.schemas.global_batch import GlobalBatchCreate

    req = GlobalBatchCreate(
        name="S29 check",
        city_ids=["dubai", "singapore"],
        year=2023,
        start_month=7,
        end_month=7,
        person=person,
        control_material=control_material,
        rc_material=rc_material,
    )
    # Request hash invariance check: deterministic SHA-256 on GlobalBatchCreate
    assert len(request_sha256(req)) == 64

    # Legacy sample without average_set_improvement_c loads with None default
    legacy_sample = DailyAdaptationResult(
        sample_date_local=datetime(2023, 7, 15, 12, 0),
        weight_days=15,
        mean_air_temperature_c=38.0,
        maximum_air_temperature_c=40.0,
        mean_solar_radiation_w_m2=800.0,
        maximum_solar_radiation_w_m2=900.0,
        exposure_eligible=True,
        beneficial=True,
        average_skin_improvement_c=0.8,
        final_skin_improvement_c=0.9,
        average_core_improvement_c=0.1,
        maximum_skin_improvement_c=1.0,
        weather_from_cache=True,
    )
    assert legacy_sample.average_set_improvement_c is None
    legacy_month = summarize_month(month=7, samples=[legacy_sample])
    assert legacy_month.average_set_improvement_c is None

    # New sample with SET* improvement aggregates weighted monthly SET*
    s1 = legacy_sample.model_copy(update={"weight_days": 10, "average_set_improvement_c": 1.2})
    s2 = legacy_sample.model_copy(update={"weight_days": 20, "average_set_improvement_c": 1.8})
    m_res = summarize_month(month=7, samples=[s1, s2])
    assert m_res.average_set_improvement_c == pytest.approx(1.6)

    # Export & comparison via analytics_json (ORM shape, zero DDL migration)
    city_a1 = SimpleNamespace(
        id="c1",
        batch_id="b1",
        city_id="dubai",
        city_name="Dubai",
        country="UAE",
        latitude=25.2,
        longitude=55.27,
        status="completed",
        climate_adaptation_rate_percent=95.0,
        exposure_coverage_percent=100.0,
        annual_average_skin_improvement_c=0.85,
        annual_average_core_improvement_c=0.12,
        maximum_skin_improvement_c=1.1,
        effective_cooling_hours=600.0,
        sampled_day_count=3,
        eligible_sample_count=3,
        evaluated_weighted_days=31,
        beneficial_weighted_days=31,
        skin_improvement_p50_c=0.8,
        skin_improvement_p90_c=0.95,
        skin_improvement_p95_c=1.0,
        core_improvement_p50_c=0.1,
        core_improvement_p90_c=0.14,
        core_improvement_p95_c=0.15,
        heatwave_event_count=0,
        longest_heatwave_days=0,
        retry_count=0,
        error_message=None,
        monthly_json=[m_res.model_dump(mode="json")],
        analytics_json={
            "annual_average_set_improvement_c": 1.6,
            "set_improvement_p50_c": 1.5,
            "set_improvement_p90_c": 1.8,
            "set_improvement_p95_c": 1.8,
        },
    )
    city_b1 = SimpleNamespace(
        **{
            **city_a1.__dict__,
            "id": "c2",
            "batch_id": "b2",
            "analytics_json": {"annual_average_set_improvement_c": 2.1},
        }
    )
    batch1 = SimpleNamespace(id="b1", status="completed", request_json=req.model_dump(mode="json"), summary_json={}, city_results=[city_a1], created_at=datetime(2026, 1, 1))
    batch2 = SimpleNamespace(id="b2", status="completed", request_json=req.model_dump(mode="json"), summary_json={}, city_results=[city_b1], created_at=datetime(2026, 1, 2))

    geojson = build_batch_geojson(batch1)
    assert geojson["features"][0]["properties"]["annual_average_set_improvement_c"] == pytest.approx(1.6)

    city_csv_rows = list(csv.DictReader(io.StringIO(build_city_summary_csv(batch1))))
    assert float(city_csv_rows[0]["annual_average_set_improvement_c"]) == pytest.approx(1.6)

    monthly_csv_rows = list(csv.DictReader(io.StringIO(build_monthly_results_csv(batch1))))
    assert float(monthly_csv_rows[0]["average_set_improvement_c"]) == pytest.approx(1.6)

    sample_csv_rows = list(csv.DictReader(io.StringIO(build_sample_results_csv(batch1))))
    assert float(sample_csv_rows[0]["average_set_improvement_c"]) == pytest.approx(1.2)

    city_json = build_city_result_json(city_a1)
    assert city_json["annual_average_set_improvement_c"] == pytest.approx(1.6)
    assert city_json["set_improvement_percentiles_c"]["p90"] == pytest.approx(1.8)

    assert "annual_average_set_improvement_c" in COMPARISON_METRICS
    comp = compare_batches([batch1, batch2], baseline_id="b1")
    set_row = next(r for r in comp.rows if r.metric == "annual_average_set_improvement_c")
    assert set_row.values == [1.6, 2.1]
    assert set_row.deltas == [0.0, 0.5]


@pytest.mark.unit
def test_atlas_set_cooling_cross_year_months_and_temporal_governance():
    # Cross-year leap-year span: Dec 2023 (31d) + Jan 2024 (31d) + Feb 2024 (29d)
    req = AtlasCreate(model_id="m", city_ids=["sydney"], year=2023, start_month=12, end_month=2, sample_days_per_month=3)
    assert req.months == (12, 1, 2)
    assert req.ordered_year_months == ((2023, 12), (2024, 1), (2024, 2))
    assert req.spanned_years == (2023, 2024)
    assert req.samples_per_city() == 9

    with pytest.raises(ValueError, match="2100"):
        AtlasCreate(model_id="m", city_ids=["sydney"], year=2100, start_month=12, end_month=2)

    # Temporal span status: 2023 in [2019, 2021, 2023] but 2024 is extrapolated!
    assert span_temporal_status((2021, 2023), [2019, 2021, 2023], validated=True) == IN_TRAINING
    assert span_temporal_status((2023, 2024), [2019, 2021, 2023], validated=True) == VALIDATED
    assert span_temporal_status((2023, 2024), [2019, 2021, 2023], validated=False) == UNVALIDATED

    frame = pd.DataFrame(
        {
            "city_id": ["sydney", "sydney"],
            "weight_days": [15, 16],
            "in_domain": [True, True],
            "exposure_eligible": [True, True],
            "control_skin_excess_degree_hours": [1.2, 1.4],
        }
    )
    preds = {
        "mean_skin_cooling_c": (np.array([0.6, 0.9]), np.array([0.5, 0.8]), np.array([0.7, 1.0])),
        "mean_set_cooling_c": (np.array([1.4, 2.0]), np.array([1.2, 1.8]), np.array([1.6, 2.2])),
    }
    cities = summarize_cities(frame, preds, request=req, values_trusted=True)
    assert len(cities) == 1
    expected_set = (15 * 1.4 + 16 * 2.0) / 31.0
    assert cities[0].annual_mean_set_cooling_c is not None
    assert cities[0].annual_mean_set_cooling_c.value == pytest.approx(expected_set, abs=1e-5)
    summary = material_summary(cities)
    assert summary.mean_annual_set_cooling_c == pytest.approx(expected_set, abs=1e-5)


@pytest.mark.integration
@pytest.mark.asyncio
async def test_cross_year_atlas_reproduces_cross_year_global_batch_with_set(
    monkeypatch, person, control_material, rc_material
):
    provider = SyntheticWeatherProvider()
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", provider)
    monkeypatch.setattr(climate_adaptation, "get_historical_weather_range", provider)

    targets = ("mean_skin_cooling_c", "mean_set_cooling_c", "skin_excess_degree_hours")
    spec = make_spec(person, control_material, rc_material, duration_minutes=60)
    frame, anchors = day_offset_frames()
    anchors = anchors.assign(
        anchor_mean_set_cooling_c=anchors["anchor_mean_skin_cooling_c"],
        anchor_mean_set_temperature_c=anchors["anchor_mean_skin_temperature_c"],
        anchor_peak_set_temperature_c=anchors["anchor_peak_skin_temperature_c"],
    )
    training = fast_training(
        feature_set="base",
        target_mode=ANCHORED,
        validation_splits=[],
        targets=list(targets),
    )
    outcome = train_and_validate(frame, spec, training, anchors=anchors)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="anchored", dataset_id="d")
    bundle["feature_ranges"] = {name: (-1e9, 1e9) for name in bundle["feature_ranges"]}
    bundle["context_domain"] = None

    request = AtlasCreate(
        model_id="m",
        city_ids=["sydney"],
        year=2022,
        start_month=12,
        end_month=2,
        sample_days_per_month=2,
        minimum_air_temperature_c=None,
        minimum_solar_radiation_w_m2=None,
    )
    output = await build_atlas_context(request, bundle)
    sample_dates = list(output.frame["sample_date"])
    assert any(d.startswith("2022-12-") for d in sample_dates)
    assert any(d.startswith("2023-01-") for d in sample_dates)
    assert any(d.startswith("2023-02-") for d in sample_dates)

    material = candidate_material(spec.base_material, {"solar_reflectance": 0.88, "infrared_emissivity": 0.94})
    samples = (await prepare_samples(atlas_window(spec, request, "sydney"))).samples
    physics = [evaluate_material(s, material, spec) for s in samples]
    labels = {}
    for target in targets:
        vals = np.array([getattr(m, target) for m in physics], dtype=float)
        labels[target] = (vals, vals, vals)

    city_pred = summarize_cities(output.frame, labels, request=request, values_trusted=True)[0]
    batch_req = verification_batch_request(request, spec, material, label="DJF check", city_ids=["sydney"])
    analysis = await analyze_city_climate_adaptation(city_id="sydney", request=batch_req)

    assert city_pred.annual_mean_skin_cooling_c.value == pytest.approx(
        analysis["annual_average_skin_improvement_c"], abs=1e-3
    )
    assert city_pred.annual_mean_set_cooling_c is not None
    assert analysis["annual_average_set_improvement_c"] is not None
    assert city_pred.annual_mean_set_cooling_c.value == pytest.approx(
        analysis["annual_average_set_improvement_c"], abs=1e-3
    )

    query_res = query_atlas(
        bundle,
        output.frame,
        request,
        [AtlasMaterial(label="DJF candidate", parameters={"solar_reflectance": 0.88, "infrared_emissivity": 0.94})],
        atlas_id="a-djf",
        model_id="m",
        values_trusted=True,
        accepted_uses=["prediction", "aggregate"],
    )
    csv_rows = list(csv.DictReader(io.StringIO(atlas_query_csv(query_res))))
    assert "annual_mean_set_cooling_c" in csv_rows[0]
    parsed_json = json.loads(atlas_query_json(query_res))
    assert parsed_json["atlas_id"] == "a-djf"
    assert parsed_json["materials"][0]["cities"][0]["annual_mean_set_cooling_c"] is not None

```

### File: `backend/tests/test_stage30_closure.py`
```python
"""Stage 30 (ADR 0030): Precision Closure unit and integration tests.

Covers:
1. Hash & canonical serialization invariance:
   - SurrogateDatasetCreate.sampling_strategy leaves context_sha256 invariant; "sobol" is bit-identical.
   - OptimizationCreate.cross_year=False is omitted from canonical JSON serialization.
2. 8D optical-simplex sampling ("sobol_simplex") vs hypercube rejection ("sobol"):
   - Zero rejections on 8D coupled selective + two-zone + IR-transparent space.
   - Guaranteed opaque face (tau_IR == 0) and high-IR-transmittance NanoPE (tau_IR >= 0.70) coverage.
3. Material-space joint kNN domain check ("material_distance"):
   - Flags starved NanoPE corner on hypercube-sampled 8D dataset and falls back to authoritative physics.
   - Accepts NanoPE corner as in-domain when trained on "sobol_simplex" 8D dataset.
4. 8-variable inverse optimization ceiling (MAX_OPTIMIZATION_VARIABLES == 8) & cross-year season resolution.
5. Multi-city surrogate screening equal-weight "mean" vs "worst_case" aggregation, per-city metrics,
   cross-year screening window, and multi-city CSV export columns.
6. Climate Atlas physics-verification SET* comparison row (annual_mean_set_cooling_c vs
   annual_average_set_improvement_c) and sparse material-simplex warning propagation.
"""

from __future__ import annotations

from datetime import date
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from app.schemas.atlas import AtlasCityPrediction, AtlasCreate, AtlasMaterial, AtlasMaterialResult
from app.schemas.optimization import (
    MAX_OPTIMIZATION_VARIABLES,
    DecisionVariable,
    OptimizationCreate,
    OptimizationObjective,
    RequirementMapSpec,
    resolve_season_year_months,
)
from app.schemas.surrogate import (
    ScreeningCreate,
    ScreeningDetail,
    SurrogateDatasetCreate,
    SurrogatePredictRequest,
    TargetPrediction,
)
from app.services.optimization import evaluator as evaluator_module
from app.services.optimization.evaluator import prepare_samples
from app.services.optimization.service import estimate_optimization
from app.services.surrogate.atlas import (
    METRIC_SET_COOLING,
    build_atlas_context,
    compare_with_batch,
    query_atlas,
)
from app.services.surrogate.context import context_sha256
from app.services.surrogate.domain import bundle_material_domain, fit_material_domain
from app.services.surrogate.features import WEATHER_FEATURES
from app.services.surrogate.generation import LABEL_COLUMNS
from app.services.surrogate.inference import MATERIAL_DISTANCE, predict_from_weather
from app.services.surrogate.sampling import sample_materials
from app.services.surrogate.screening import ScreeningInputs, estimate_screening, run_screening
from app.services.surrogate.screening_export import export_screening_csv
from app.services.surrogate.training import build_bundle, train_and_validate
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider
from tests.test_surrogate_core import fast_training, make_spec


EIGHT_DIM_VARIABLES = [
    DecisionVariable(name="clothing_insulation_clo", lower=0.15, upper=1.0),
    DecisionVariable(name="evaporative_resistance_m2pa_w", lower=5.0, upper=45.0),
    DecisionVariable(name="solar_reflectance", lower=0.10, upper=0.98),
    DecisionVariable(name="solar_transmittance", lower=0.0, upper=0.45),
    DecisionVariable(name="infrared_emissivity_window", lower=0.10, upper=0.98),
    DecisionVariable(name="infrared_emissivity_outside_window", lower=0.10, upper=0.98),
    DecisionVariable(name="infrared_emissivity_ground_facing", lower=0.10, upper=0.98),
    DecisionVariable(name="infrared_transmittance", lower=0.0, upper=0.85),
]


def _make_8d_synthetic_frame(spec: SurrogateDatasetCreate, seed: int = 0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    materials, _ = sample_materials(spec)
    rows: list[dict] = []
    for city, lat in (("dubai", 25.2), ("singapore", 1.3), ("guangzhou", 23.1), ("sydney", -33.9)):
        for month in (1, 7, 12):
            for day in (5, 20):
                weather = {name: float(rng.normal(0.0, 0.2)) for name in WEATHER_FEATURES}
                weather["air_temperature_mean_c"] = 33.0 + float(rng.normal(0.0, 1.0))
                for m in materials:
                    p = m.parameters
                    cooling = (
                        1.4 * p["solar_reflectance"]
                        + 0.35 * p["infrared_emissivity_window"]
                        + 0.45 * p["infrared_transmittance"]
                        - 0.25 * p["clothing_insulation_clo"]
                    )
                    rows.append(
                        {
                            "city_id": city,
                            "latitude": lat,
                            "month": month,
                            "sample_date": f"2023-{month:02d}-{day:02d}",
                            "weight_days": 15,
                            "material_index": m.index,
                            **weather,
                            **p,
                            **{t: cooling for t in LABEL_COLUMNS},
                        }
                    )
    return pd.DataFrame(rows)


@pytest.mark.unit
def test_sampling_strategy_preserves_context_sha256_and_simplex_eliminates_8d_starvation(
    person, control_material, rc_material
):
    selective_base = rc_material.model_copy(update={"infrared_emissivity_window": 0.95})
    sobol_spec = make_spec(
        person,
        control_material,
        selective_base,
        variables=EIGHT_DIM_VARIABLES,
        material_count=128,
        seed=7,
        sampling_strategy="sobol",
    )
    simplex_spec = sobol_spec.model_copy(update={"sampling_strategy": "sobol_simplex"})

    # Context hash must remain strictly identical across sampling strategies
    assert context_sha256(sobol_spec) == context_sha256(simplex_spec)

    sobol_valid, sobol_rejected = sample_materials(sobol_spec)
    simplex_valid, simplex_rejected = sample_materials(simplex_spec)

    # Hypercube Sobol rejects a large share of 8D draws and starves high-tau_IR NanoPE regime
    assert sobol_rejected > 40
    sobol_nanope = [m for m in sobol_valid if m.parameters["infrared_transmittance"] >= 0.70]
    assert len(sobol_nanope) <= 2

    # Optical-simplex Sobol achieves 0 rejections and covers both opaque (tau_IR==0) and NanoPE (tau_IR>=0.70)
    assert simplex_rejected == 0
    assert len(simplex_valid) == 128
    opaque_count = sum(1 for m in simplex_valid if m.parameters["infrared_transmittance"] == 0.0)
    nanope_count = sum(1 for m in simplex_valid if m.parameters["infrared_transmittance"] >= 0.70)
    assert opaque_count >= 18
    assert nanope_count >= 12


@pytest.mark.unit
def test_material_domain_flags_starved_nanope_on_hypercube_and_accepts_on_simplex(
    person, control_material, rc_material, hourly_weather
):
    selective_base = rc_material.model_copy(update={"infrared_emissivity_window": 0.95})
    nanope_query = {
        "clothing_insulation_clo": 0.30,
        "evaporative_resistance_m2pa_w": 12.0,
        "solar_reflectance": 0.15,
        "solar_transmittance": 0.15,
        "infrared_emissivity_window": 0.10,
        "infrared_emissivity_outside_window": 0.10,
        "infrared_emissivity_ground_facing": 0.10,
        "infrared_transmittance": 0.82,
    }

    # 1. Hypercube-sampled 8D bundle starves the NanoPE corner -> material_domain flags MATERIAL_DISTANCE
    sobol_spec = make_spec(
        person,
        control_material,
        selective_base,
        variables=EIGHT_DIM_VARIABLES,
        material_count=128,
        seed=0,
        sampling_strategy="sobol",
    )
    sobol_frame = _make_8d_synthetic_frame(sobol_spec)
    training = fast_training(validation_splits=[])
    sobol_outcome = train_and_validate(sobol_frame, sobol_spec, training)
    sobol_bundle = build_bundle(sobol_outcome, spec=sobol_spec, training=training, model_id="m_sobol", dataset_id="d1")
    sobol_bundle["feature_ranges"].update({name: (-1e9, 1e9) for name in WEATHER_FEATURES})
    sobol_bundle["context_domain"] = None

    mat_dom = bundle_material_domain(sobol_bundle)
    assert mat_dom is not None
    assert mat_dom.distance_of(nanope_query) > mat_dom.threshold

    req = SurrogatePredictRequest(
        city_id="dubai",
        sample_date=date(2023, 7, 15),
        materials=[nanope_query],
        physics_fallback=True,
    )
    resp_sobol = predict_from_weather(
        bundle=sobol_bundle, model_id="m_sobol", model_name="sobol", accepted=True,
        request=req, weather=hourly_weather,
    )
    pred_sobol = resp_sobol.predictions[0]
    assert MATERIAL_DISTANCE in pred_sobol.out_of_domain_features
    assert pred_sobol.within_domain is False
    assert pred_sobol.source == "physics"
    assert pred_sobol.physics is not None

    # 2. Simplex-sampled 8D bundle populates the NanoPE corner -> NanoPE is in-domain and served by surrogate
    simplex_spec = sobol_spec.model_copy(update={"sampling_strategy": "sobol_simplex"})
    simplex_frame = _make_8d_synthetic_frame(simplex_spec)
    simplex_outcome = train_and_validate(simplex_frame, simplex_spec, training)
    simplex_bundle = build_bundle(
        simplex_outcome, spec=simplex_spec, training=training, model_id="m_simplex", dataset_id="d2"
    )
    simplex_bundle["feature_ranges"].update({name: (-1e9, 1e9) for name in WEATHER_FEATURES})
    simplex_bundle["context_domain"] = None

    resp_simplex = predict_from_weather(
        bundle=simplex_bundle, model_id="m_simplex", model_name="simplex", accepted=True,
        request=req, weather=hourly_weather,
    )
    pred_simplex = resp_simplex.predictions[0]
    assert pred_simplex.within_domain is True
    assert pred_simplex.source == "surrogate"


@pytest.mark.unit
def test_eight_variable_optimization_and_cross_year_season_resolution(
    person, control_material, rc_material
):
    assert MAX_OPTIMIZATION_VARIABLES == 8
    selective_base = rc_material.model_copy(update={"infrared_emissivity_window": 0.95})

    single_year_opt = OptimizationCreate(
        city_id="sydney",
        year=2023,
        months=[12, 1, 2],
        person=person,
        control_material=control_material,
        base_material=selective_base,
        variables=EIGHT_DIM_VARIABLES,
        requirement_map=RequirementMapSpec(
            x_variable="solar_reflectance",
            y_variable="infrared_emissivity_window",
        ),
    )
    # Default cross_year=False omitted from canonical dump for strict backward compatibility
    dumped = single_year_opt.model_dump(mode="json")
    assert "cross_year" not in dumped
    assert single_year_opt.year_months == ((2023, 1), (2023, 2), (2023, 12))

    cross_year_opt = single_year_opt.model_copy(update={"cross_year": True})
    assert cross_year_opt.model_dump(mode="json")["cross_year"] is True
    assert cross_year_opt.year_months == ((2023, 12), (2024, 1), (2024, 2))
    assert cross_year_opt.spanned_years == (2023, 2024)

    # Leap-year February check: 2023-02 has 28 days, 2024-02 has 29 days
    leap_opt = cross_year_opt.model_copy(update={"sample_days_per_month": 30})
    est = estimate_optimization(leap_opt)
    assert est.variable_count == 8
    assert est.sample_count == 30 + 30 + 29  # Dec(30) + Jan(30) + Feb 2024(29)

    with pytest.raises(ValueError, match="contiguous wrap-around"):
        resolve_season_year_months(2023, [1, 7, 12], cross_year=True)


@pytest.mark.integration
@pytest.mark.asyncio
async def test_multicity_and_cross_year_screening_mean_vs_worst_case_and_csv_export(
    monkeypatch, person, control_material, rc_material
):
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", SyntheticWeatherProvider())

    spec = make_spec(person, control_material, rc_material, duration_minutes=60)
    training = fast_training(
        targets=["mean_skin_cooling_c", "mean_set_cooling_c"],
        mae_thresholds={"mean_skin_cooling_c": 0.2, "mean_set_cooling_c": 0.3},
        validation_splits=[],
    )
    from tests.test_surrogate_core import synthetic_frame

    outcome = train_and_validate(synthetic_frame(), spec, training)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="m_scr", dataset_id="d_scr")
    bundle["feature_ranges"].update({name: (-1e9, 1e9) for name in WEATHER_FEATURES})
    bundle["context_domain"] = None

    req_mean = ScreeningCreate(
        name="Austral summer multi-city",
        model_id="m_scr",
        city_ids=["sydney", "dubai"],
        city_aggregation="mean",
        year=2023,
        months=[12, 1],
        cross_year=True,
        sample_days_per_month=1,
        material_count=64,
        sampling_strategy="sobol_simplex",
        objective=OptimizationObjective(metric="mean_set_cooling_c", sense="maximize"),
        top_k=3,
        audit_count=2,
        physics_verify=True,
    )
    assert req_mean.year_months == ((2023, 12), (2024, 1))
    est = estimate_screening(req_mean, spec, anchored=False)
    assert est.sample_count == 4  # 2 cities * 2 months * 1 day
    assert est.rejected_material_count == 0

    res_mean = await run_screening(ScreeningInputs(request=req_mean, bundle=bundle, model_id="m_scr"))
    assert res_mean.city_aggregation == "mean"
    assert res_mean.sampling_strategy == "sobol_simplex"
    rec_mean = res_mean.recommended
    assert rec_mean is not None
    assert rec_mean.per_city_surrogate is not None
    assert set(rec_mean.per_city_surrogate.keys()) == {"sydney", "dubai"}
    assert rec_mean.per_city_physics is not None

    # Equal-city-weight mean check on physics verification
    syd_val = rec_mean.per_city_physics["sydney"]["mean_set_cooling_c"]
    dxb_val = rec_mean.per_city_physics["dubai"]["mean_set_cooling_c"]
    assert rec_mean.physics["mean_set_cooling_c"] == pytest.approx(0.5 * (syd_val + dxb_val), abs=1e-5)

    # Worst-case aggregation uses min(sydney, dubai) for cooling metric
    req_worst = req_mean.model_copy(update={"city_aggregation": "worst_case"})
    res_worst = await run_screening(ScreeningInputs(request=req_worst, bundle=bundle, model_id="m_scr"))
    rec_worst = res_worst.recommended
    assert rec_worst is not None and rec_worst.per_city_physics is not None
    assert rec_worst.physics["mean_set_cooling_c"] == pytest.approx(
        min(
            rec_worst.per_city_physics["sydney"]["mean_set_cooling_c"],
            rec_worst.per_city_physics["dubai"]["mean_set_cooling_c"],
        ),
        abs=1e-5,
    )

    # Export CSV includes per-city columns
    from datetime import datetime, timezone

    now = datetime.now(timezone.utc)
    detail = ScreeningDetail(
        id="scr-1",
        name=req_mean.name,
        model_id="m_scr",
        status="completed",
        stage="completed",
        progress=100,
        error_message=None,
        created_at=now,
        updated_at=now,
        started_at=now,
        completed_at=now,
        cancel_requested_at=None,
        request=req_mean,
        result=res_mean,
    )
    csv_text = export_screening_csv(detail)
    assert "sydney_mean_set_cooling_c_physics" in csv_text
    assert "dubai_mean_set_cooling_c_physics" in csv_text


@pytest.mark.integration
@pytest.mark.asyncio
async def test_atlas_verification_includes_set_cooling_and_sparse_simplex_marks_physics_required(
    monkeypatch, person, control_material, rc_material
):
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", SyntheticWeatherProvider())

    # 1. Verify compare_with_batch includes annual_mean_set_cooling_c when SET* is modelled
    def _city(cid: str, skin: float, set_c: float) -> AtlasCityPrediction:
        return AtlasCityPrediction(
            city_id=cid,
            city_name=cid,
            country="X",
            latitude=0.0,
            longitude=0.0,
            source="surrogate",
            in_domain_share=1.0,
            weighted_days=30,
            eligible_weighted_days=30,
            annual_mean_skin_cooling_c=TargetPrediction(value=skin, lower=skin - 0.1, upper=skin + 0.1),
            annual_mean_set_cooling_c=TargetPrediction(value=set_c, lower=set_c - 0.2, upper=set_c + 0.2),
            adaptation_rate_percent=85.0,
            adaptation_rate_lower_percent=75.0,
            adaptation_rate_upper_percent=95.0,
        )

    material_res = AtlasMaterialResult(
        label="RC",
        parameters={},
        valid=True,
        cities=[_city("dubai", 0.80, 1.50), _city("sydney", 0.60, 1.10), _city("singapore", 0.50, 0.90)],
    )
    physics_rows = [
        SimpleNamespace(
            city_id="dubai",
            status="completed",
            annual_average_skin_improvement_c=0.82,
            climate_adaptation_rate_percent=84.0,
            analytics_json={"annual_average_set_improvement_c": 1.46},
        ),
        SimpleNamespace(
            city_id="sydney",
            status="completed",
            annual_average_skin_improvement_c=0.59,
            climate_adaptation_rate_percent=86.0,
            analytics_json={"annual_average_set_improvement_c": 1.12},
        ),
        SimpleNamespace(
            city_id="singapore",
            status="completed",
            annual_average_skin_improvement_c=0.51,
            climate_adaptation_rate_percent=83.0,
            analytics_json={"annual_average_set_improvement_c": 0.88},
        ),
    ]
    comp = compare_with_batch(
        material_res,
        physics_rows,
        atlas_id="a1",
        batch_id="b1",
        batch_status="completed",
        minimum_share=0.8,
        cooling_threshold=0.05,
    )
    set_summary = next((m for m in comp.metrics if m.metric == METRIC_SET_COOLING), None)
    assert set_summary is not None
    assert set_summary.count == 3
    assert set_summary.mae == pytest.approx((0.04 + 0.02 + 0.02) / 3, abs=1e-5)
    assert set_summary.interval_coverage == pytest.approx(1.0)
    assert set_summary.spearman == pytest.approx(1.0)
    assert comp.passed is True

    # 2. Sparse simplex query on hypercube-sampled 8D Atlas marks cities as physics_required
    selective_base = rc_material.model_copy(update={"infrared_emissivity_window": 0.95})
    sobol_spec = make_spec(
        person,
        control_material,
        selective_base,
        variables=EIGHT_DIM_VARIABLES,
        material_count=128,
        seed=0,
        sampling_strategy="sobol",
        duration_minutes=60,
    )
    training = fast_training(validation_splits=[])
    outcome = train_and_validate(_make_8d_synthetic_frame(sobol_spec), sobol_spec, training)
    bundle = build_bundle(outcome, spec=sobol_spec, training=training, model_id="m_atl", dataset_id="d_atl")
    bundle["feature_ranges"].update({name: (-1e9, 1e9) for name in WEATHER_FEATURES})
    bundle["context_domain"] = None

    atlas_req = AtlasCreate(model_id="m_atl", city_ids=["dubai"], start_month=7, end_month=7, sample_days_per_month=1)
    ctx_frame = (await build_atlas_context(atlas_req, bundle)).frame
    q_resp = query_atlas(
        bundle,
        ctx_frame,
        atlas_req,
        [
            AtlasMaterial(
                label="NanoPE-corner",
                parameters={
                    "clothing_insulation_clo": 0.30,
                    "evaporative_resistance_m2pa_w": 12.0,
                    "solar_reflectance": 0.15,
                    "solar_transmittance": 0.15,
                    "infrared_emissivity_window": 0.10,
                    "infrared_emissivity_outside_window": 0.10,
                    "infrared_emissivity_ground_facing": 0.10,
                    "infrared_transmittance": 0.82,
                },
            )
        ],
        atlas_id="a1",
        model_id="m_atl",
        values_trusted=True,
        accepted_uses=["prediction", "aggregate", "ranking"],
    )
    m_res = q_resp.materials[0]
    assert MATERIAL_DISTANCE in m_res.out_of_range_variables
    assert m_res.cities[0].source == "physics_required"
    assert m_res.summary is not None and m_res.summary.physics_required_city_count == 1

```

### File: `backend/tests/test_stage31_closure.py`
```python
"""Stage 31 (ADR 0031): Warm-start simplex/worst_case parity & model domain reporting tests."""

from __future__ import annotations

from datetime import datetime, timezone

import numpy as np
import pandas as pd
import pytest

from app.models.surrogate import SurrogateModel
from app.schemas.optimization import (
    DecisionVariable,
    MetricConstraint,
    OptimizationCreate,
    OptimizationObjective,
    RequirementMapSpec,
)
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.warm_start import build_warm_start, compatibility_issues
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.features import WEATHER_FEATURES
from app.services.surrogate.jobs import model_to_detail
from app.services.surrogate.model_export import export_model_validation_csv
from app.services.surrogate.report import render_validation_report
from app.services.surrogate.training import build_bundle, train_and_validate
from app.services.two_node import MODEL_VERSION, simulate_material_with_interpolator
from app.services.weather_interpolation import WeatherInterpolator
from tests.helpers.environment import LEGACY
from tests.test_stage30_closure import EIGHT_DIM_VARIABLES, _make_8d_synthetic_frame
from tests.test_surrogate_core import fast_training, make_spec


@pytest.mark.unit
def test_eight_dim_warm_start_uses_optical_simplex_and_supports_multicity_worst_case(
    hourly_weather, person, control_material, rc_material
):
    selective_base = rc_material.model_copy(
        update={
            "infrared_emissivity": 0.945,
            "infrared_emissivity_window": 0.945,
            "infrared_emissivity_ground_facing": 0.945,
        }
    )
    spec = make_spec(
        person,
        control_material,
        selective_base,
        variables=EIGHT_DIM_VARIABLES,
        material_count=64,
        sampling_strategy="sobol_simplex",
    )
    targets = ["mean_skin_cooling_c", "mean_set_cooling_c", "peak_set_temperature_c"]
    training = fast_training(
        targets=targets,
        mae_thresholds={
            "mean_skin_cooling_c": 0.2,
            "mean_set_cooling_c": 0.3,
            "peak_set_temperature_c": 0.5,
        },
        validation_splits=[],
    )
    frame = _make_8d_synthetic_frame(spec)
    outcome = train_and_validate(frame, spec, training)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="m_s31", dataset_id="d_s31")
    bundle["feature_ranges"].update({name: (-1e9, 1e9) for name in WEATHER_FEATURES})
    bundle["context_domain"] = None

    request = OptimizationCreate(
        name="8D multi-city worst-case warm start",
        city_id="dubai",
        city_ids=["dubai", "guangzhou"],
        city_aggregation="worst_case",
        year=2023,
        months=[7],
        local_start_hour=spec.local_start_hour,
        duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes,
        skin_threshold_c=spec.skin_threshold_c,
        core_threshold_c=spec.core_threshold_c,
        person=person,
        control_material=control_material,
        base_material=selective_base,
        environment_assumptions=LEGACY,
        variables=EIGHT_DIM_VARIABLES,
        objective=OptimizationObjective(metric="mean_set_cooling_c", sense="maximize"),
        constraints=[MetricConstraint(metric="peak_set_temperature_c", operator="<=", threshold=44.0)],
        requirement_map=RequirementMapSpec(
            x_variable="solar_reflectance",
            y_variable="infrared_emissivity_window",
        ),
        initialization="surrogate",
        surrogate_model_id="m_s31",
        surrogate_candidate_count=64,
    )

    # Multi-city worst_case is now compatible with surrogate warm-start and surrogate-assisted search
    assert compatibility_issues(spec, targets, request) == []

    interp = WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY)
    ctrl = simulate_material_with_interpolator(
        spec.duration_minutes, spec.output_interval_minutes, interp, person, control_material
    )
    s_dubai = PreparedSample(hourly_weather.requested_start_time, 10, interp, ctrl, city_id="dubai")
    s_gz = PreparedSample(hourly_weather.requested_start_time, 20, interp, ctrl, city_id="guangzhou")

    evaluator = MaterialEvaluator(request, [s_dubai, s_gz])
    warm = build_warm_start(request, evaluator, [s_dubai, s_gz], bundle, "m_s31")

    assert warm.population is not None
    assert warm.report["strategy"] == "surrogate"
    # Optical-simplex scaling yields 64/64 valid 8D candidates (vs ~15/64 in hypercube)
    assert warm.report["candidates_scored"] == 64
    assert warm.report["valid_candidates"] == 64
    assert warm.report["in_domain_samples"] == 2


@pytest.mark.unit
def test_model_detail_report_and_csv_export_expose_sampling_strategy_and_material_domain(
    client, db_session, person, control_material, rc_material
):
    selective_base = rc_material.model_copy(update={"infrared_emissivity_window": 0.95})
    spec = make_spec(
        person,
        control_material,
        selective_base,
        variables=EIGHT_DIM_VARIABLES,
        material_count=64,
        sampling_strategy="sobol_simplex",
    )
    training = fast_training(validation_splits=["grouped_kfold"])
    outcome = train_and_validate(_make_8d_synthetic_frame(spec), spec, training)
    assert outcome.report.material_domain_threshold is not None
    assert len(outcome.report.material_domain_columns) == 8

    now = datetime.now(timezone.utc)
    orm_model = SurrogateModel(
        name="S31 Report Check",
        dataset_id=None,
        status="completed",
        accepted=outcome.report.passed,
        accepted_uses=list(outcome.report.accepted_uses),
        training_spec_json=training.model_dump(mode="json"),
        spec_json=spec.model_dump(mode="json"),
        targets_json=list(training.targets),
        report_json=outcome.report.model_dump(mode="json"),
        context_sha256=context_sha256(spec),
        model_version=MODEL_VERSION,
        parameter_fingerprint=current_fingerprint(spec),
        bundle_format=5,
        created_at=now,
        updated_at=now,
        completed_at=now,
    )
    db_session.add(orm_model)
    db_session.flush()

    detail = model_to_detail(orm_model)
    assert detail.sampling_strategy == "sobol_simplex"

    md = render_validation_report(
        name=detail.name,
        model_id=detail.id,
        dataset_id=detail.dataset_id,
        report=outcome.report,
        training=training,
        sampling_strategy=detail.sampling_strategy,
    )
    assert "Dataset sampling strategy: `sobol_simplex`" in md
    assert "material simplex radius" in md

    csv_text = export_model_validation_csv(detail)
    assert "domain_metadata" in csv_text
    assert "sampling=sobol_simplex" in csv_text
    assert "material_domain" in csv_text

    resp_md = client.get(f"/api/v1/surrogate/models/{orm_model.id}/report.md")
    assert resp_md.status_code == 200
    assert "sobol_simplex" in resp_md.text
    assert "material simplex radius" in resp_md.text

```

### File: `backend/tests/test_stage32_closure.py`
```python
"""Stage 32 (ADR 0032) unit & closure tests:
1. Default request/context SHA-256 invariance and bit-identical constant-activity trajectories.
2. Piecewise activity schedules (1-phase equivalence, multi-phase energy residual < 0.1%, sun/shade/indoor overrides, Gagge benchmark rejection).
3. Analytical deficit_integral / two-sided SET* discomfort & cold degree-hours.
4. Heat-load reduction, regulatory sweat loss, and dehydration metrics + METRIC_DIRECTIONS completeness.
5. Temperate cities (Beijing, London, Melbourne, Madrid -> 20 built-in cities).
6. Legacy Parquet missing-target 422 protection on POST /api/v1/surrogate/models.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest

from app.core.cities import CITIES, get_city
from app.schemas.activity import ACTIVITY_PRESETS, SCHEDULE_TEMPLATES, ActivityPhase
from app.schemas.global_batch import GlobalBatchCreate
from app.schemas.optimization import (
    DEFAULT_COMFORT_BAND_LOWER_SET_C,
    DEFAULT_COMFORT_BAND_UPPER_SET_C,
    MAX_AGGREGATED_METRICS,
    METRIC_DIRECTIONS,
    DecisionVariable,
    EvaluationMetrics,
    MetricName,
    OptimizationCreate,
)
from app.schemas.simulation import (
    EnvironmentInput,
    GaggeBenchmarkRequest,
    MaterialInput,
    PersonInput,
    SimulationRequest,
)
from app.schemas.surrogate import DEFAULT_MAE_THRESHOLDS, SurrogateDatasetCreate, SurrogateTrainingCreate
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS
from app.services.optimization.metrics import (
    aggregate_city_metrics,
    compute_metrics,
    deficit_integral,
    set_discomfort_and_cold_dh,
)
from app.services.optimization.objective import METRIC_SCALES
from app.services.reproducibility import canonical_json
from app.services.scenario_summary import build_simulation_summary
from app.services.surrogate.screening import COOLING_TARGETS, MAX_AGGREGATED
from app.services.surrogate.training import target_maximized
from app.services.two_node import apply_phase_environment, simulate_material

BASELINE_PATH = (
    Path(__file__).resolve().parent.parent
    / "docs"
    / "acceptance"
    / "stage-32"
    / "baseline-trajectories.json"
)


def _preset_material(index: int = 0) -> MaterialInput:
    p = LITERATURE_MATERIAL_PRESETS[index]
    v = p.initial_version
    return MaterialInput(
        name=p.name,
        clothing_insulation_clo=v.clothing_insulation_clo,
        evaporative_resistance_m2pa_w=v.evaporative_resistance_m2pa_w,
        clothing_area_factor=v.clothing_area_factor,
        solar_reflectance=v.solar_reflectance,
        solar_transmittance=v.solar_transmittance,
        infrared_emissivity=v.infrared_emissivity,
        infrared_emissivity_window=v.infrared_emissivity_window,
        infrared_emissivity_ground_facing=v.infrared_emissivity_ground_facing,
        infrared_transmittance=v.infrared_transmittance,
        projected_solar_area_factor=v.projected_solar_area_factor,
    )


@pytest.mark.unit
def test_default_schema_dumps_and_baseline_trajectories_are_bit_identical():
    baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    mat = _preset_material(0)
    variables = [
        DecisionVariable(name="solar_reflectance", lower=0.1, upper=0.95),
        DecisionVariable(name="infrared_emissivity", lower=0.1, upper=0.98),
    ]

    person_dump = PersonInput().model_dump(mode="json")
    assert sorted(person_dump.keys()) == baseline["default_person_keys"]
    assert "activity_schedule" not in person_dump

    dumps = {
        "PersonInput": person_dump,
        "GlobalBatchCreate": GlobalBatchCreate(
            city_ids=["dubai"], person=PersonInput(), control_material=mat, rc_material=mat
        ).model_dump(mode="json"),
        "OptimizationCreate": OptimizationCreate(
            person=PersonInput(), control_material=mat, base_material=mat, variables=variables
        ).model_dump(mode="json"),
        "SurrogateDatasetCreate": SurrogateDatasetCreate(
            city_ids=["dubai"], person=PersonInput(), control_material=mat, base_material=mat, variables=variables
        ).model_dump(mode="json"),
    }
    for key, payload in dumps.items():
        sha = hashlib.sha256(canonical_json(payload).encode("utf-8")).hexdigest()
        assert sha == baseline["default_schema_sha256"][key], f"{key} canonical SHA-256 changed"

    env = EnvironmentInput.model_validate(baseline["environment"])
    person = PersonInput.model_validate(baseline["person"])
    for slug, expected in baseline["presets"].items():
        material = MaterialInput.model_validate(expected["material_input"])
        result = simulate_material(120, 5, env, person, material)
        points = [
            {
                "minute": pt.minute,
                "core_temperature_c": pt.core_temperature_c,
                "skin_temperature_c": pt.skin_temperature_c,
                "clothing_surface_temperature_c": pt.clothing_surface_temperature_c,
                "convection_w_m2": pt.convection_w_m2,
                "longwave_radiation_w_m2": pt.longwave_radiation_w_m2,
                "evaporation_w_m2": pt.evaporation_w_m2,
                "absorbed_solar_w_m2": pt.absorbed_solar_w_m2,
                "set_temperature_c": pt.set_temperature_c,
            }
            for pt in result.time_series
        ]
        sha = hashlib.sha256(canonical_json(points).encode("utf-8")).hexdigest()
        assert sha == expected["points_sha256"], f"Trajectory changed for {slug}"
        assert result.diagnostics.model_dump(mode="json") == expected["diagnostics"]


@pytest.mark.unit
def test_single_phase_schedule_matches_constant_person_and_multiphase_conserves_energy():
    env = EnvironmentInput(
        air_temperature_c=37.0,
        mean_radiant_temperature_c=45.0,
        sky_temperature_c=19.0,
        relative_humidity_percent=45.0,
        wind_speed_m_s=1.5,
        solar_radiation_w_m2=800.0,
        direct_normal_irradiance_w_m2=650.0,
        diffuse_horizontal_irradiance_w_m2=150.0,
    )
    mat = _preset_material(0)
    const_person = PersonInput(met=2.8, walking_speed_m_s=1.11, position="standing")
    one_phase_person = PersonInput(
        met=1.0,
        activity_schedule=[
            ActivityPhase(
                label="Single sun walk",
                duration_minutes=60,
                met=2.8,
                walking_speed_m_s=1.11,
                position="standing",
                exposure="sun",
            )
        ],
    )
    res_const = simulate_material(60, 5, env, const_person, mat)
    res_one = simulate_material(60, 5, env, one_phase_person, mat)
    for p_c, p_s in zip(res_const.time_series, res_one.time_series, strict=True):
        assert abs(p_c.core_temperature_c - p_s.core_temperature_c) <= 1e-6
        assert abs(p_c.skin_temperature_c - p_s.skin_temperature_c) <= 1e-6
        assert p_s.phase_index == 0

    commute = SCHEDULE_TEMPLATES["commute_120"]
    assert sum(p.duration_minutes for p in commute.phases) == 120
    commute_person = PersonInput(activity_schedule=commute.phases)
    res_commute = simulate_material(120, 5, env, commute_person, mat)
    assert res_commute.diagnostics.normalized_residual_percent < 0.1
    assert len(res_commute.activity_phases or []) == 5
    # Skin cools during the indoor transit phase [30..60 min] relative to t=30 min entry.
    by_min = {int(round(p.minute)): p for p in res_commute.time_series}
    assert by_min[60].skin_temperature_c < by_min[30].skin_temperature_c


@pytest.mark.unit
def test_phase_environment_overrides_and_schedule_validation():
    env_split = EnvironmentInput(
        air_temperature_c=36.0,
        mean_radiant_temperature_c=48.0,
        sky_temperature_c=18.0,
        relative_humidity_percent=40.0,
        wind_speed_m_s=2.0,
        solar_radiation_w_m2=800.0,
        sky_view_factor=0.5,
        direct_normal_irradiance_w_m2=650.0,
        diffuse_horizontal_irradiance_w_m2=150.0,
    )
    shade_phase = ActivityPhase(duration_minutes=15, met=1.4, exposure="shade")
    shaded = apply_phase_environment(env_split, shade_phase)
    assert shaded.direct_normal_irradiance_w_m2 == 0.0
    assert shaded.solar_radiation_w_m2 == pytest.approx(150.0)
    assert shaded.mean_radiant_temperature_c == pytest.approx(36.0)
    assert shaded.sky_view_factor == pytest.approx(0.2)

    env_no_split = EnvironmentInput(
        air_temperature_c=36.0,
        mean_radiant_temperature_c=48.0,
        solar_radiation_w_m2=800.0,
        sky_view_factor=0.5,
    )
    shaded_no_split = apply_phase_environment(env_no_split, shade_phase)
    assert shaded_no_split.solar_radiation_w_m2 == pytest.approx(160.0)

    indoor_phase = ActivityPhase(
        duration_minutes=30,
        met=1.0,
        position="sitting",
        exposure="indoor",
        indoor_air_temperature_c=25.0,
        indoor_relative_humidity_percent=48.0,
    )
    indoor = apply_phase_environment(env_split, indoor_phase)
    assert indoor.air_temperature_c == pytest.approx(25.0)
    assert indoor.mean_radiant_temperature_c == pytest.approx(25.0)
    assert indoor.sky_temperature_c == pytest.approx(25.0)
    assert indoor.relative_humidity_percent == pytest.approx(48.0)
    assert indoor.solar_radiation_w_m2 == 0.0
    assert indoor.direct_normal_irradiance_w_m2 == 0.0
    assert indoor.diffuse_horizontal_irradiance_w_m2 == 0.0
    assert indoor.sky_view_factor == 0.0

    mat = _preset_material(0)
    bad_person = PersonInput(activity_schedule=[shade_phase])
    with pytest.raises(ValueError, match="activity_schedule total duration"):
        SimulationRequest(
            duration_minutes=120,
            environment=env_split,
            person=bad_person,
            control_material=mat,
            rc_material=mat,
        )

    with pytest.raises(ValueError, match="does not support activity_schedule"):
        GaggeBenchmarkRequest(
            duration_minutes=15,
            environment=env_split,
            person=bad_person,
            material=mat,
        )


@pytest.mark.unit
def test_deficit_integral_analytical_and_metric_registry_completeness():
    from typing import get_args

    # Constant 2.0 K below threshold 22.0 over 60 minutes -> 120.0 K*min = 2.0 K*h
    assert deficit_integral([0.0, 60.0], [20.0, 20.0], 22.0) == pytest.approx(120.0)
    # Linear crossing from 20.0 (2 K below) to 24.0 (2 K above) over 60 min -> triangle base 30 * height 2 / 2 = 30 K*min
    assert deficit_integral([0.0, 60.0], [20.0, 24.0], 22.0) == pytest.approx(30.0)

    # Discomfort outside [22.0, 26.0] when SET* ramps linearly from 20.0 to 28.0 over 120 min:
    # Cold [0..30 min]: base 30 * height 2 / 2 = 30 K*min = 0.5 K*h
    # Warm [90..120 min]: base 30 * height 2 / 2 = 30 K*min = 0.5 K*h
    ddh, cdh = set_discomfort_and_cold_dh([0.0, 120.0], [20.0, 28.0], 22.0, 26.0)
    assert cdh == pytest.approx(0.5)
    assert ddh == pytest.approx(1.0)

    all_metrics = set(get_args(MetricName))
    assert set(METRIC_DIRECTIONS.keys()) == all_metrics
    assert set(DEFAULT_MAE_THRESHOLDS.keys()) == all_metrics
    assert all_metrics.issubset(set(METRIC_SCALES.keys()))
    assert MAX_AGGREGATED == MAX_AGGREGATED_METRICS
    assert "peak_dehydration_percent" in MAX_AGGREGATED_METRICS
    assert "mean_heat_load_reduction_w_m2" in COOLING_TARGETS
    assert "mean_comfort_benefit_degree_hours" in COOLING_TARGETS
    assert target_maximized("mean_heat_load_reduction_w_m2") is True
    assert target_maximized("set_cold_degree_hours") is False


@pytest.mark.unit
def test_heat_load_sweat_and_two_sided_comfort_metrics_and_multicity_aggregation():
    hot_env = EnvironmentInput(
        air_temperature_c=38.0,
        mean_radiant_temperature_c=48.0,
        sky_temperature_c=18.0,
        relative_humidity_percent=40.0,
        wind_speed_m_s=1.2,
        solar_radiation_w_m2=900.0,
        direct_normal_irradiance_w_m2=750.0,
        diffuse_horizontal_irradiance_w_m2=150.0,
    )
    person = PersonInput(met=2.8, walking_speed_m_s=1.11)
    ctrl = _preset_material(0)  # dark cotton (rho=0.18)
    rc = _preset_material(6)    # selective MIR emitter (high rho)

    ctrl_res = simulate_material(120, 5, hot_env, person, ctrl)
    rc_res = simulate_material(120, 5, hot_env, person, rc)
    summary = build_simulation_summary(ctrl_res, rc_res)
    assert (summary.average_heat_load_reduction_w_m2 or 0.0) > 0.0
    assert (summary.sweat_loss_reduction_g or 0.0) > 0.0
    assert (summary.net_comfort_benefit_degree_hours or 0.0) > 0.0

    m_hot = compute_metrics(
        [(10, ctrl_res, rc_res)],
        skin_threshold_c=35.0,
        core_threshold_c=38.0,
        comfort_band_lower_set_c=DEFAULT_COMFORT_BAND_LOWER_SET_C,
        comfort_band_upper_set_c=DEFAULT_COMFORT_BAND_UPPER_SET_C,
    )
    assert (m_hot.mean_heat_load_reduction_w_m2 or 0.0) > 0.0
    assert (m_hot.mean_sweat_loss_g or 0.0) > 0.0
    assert (m_hot.peak_dehydration_percent or 0.0) > 0.0

    # Cool winter exposure -> cold discomfort > 0
    cold_env = EnvironmentInput(
        air_temperature_c=8.0,
        mean_radiant_temperature_c=8.0,
        sky_temperature_c=-8.0,
        relative_humidity_percent=75.0,
        wind_speed_m_s=2.5,
        solar_radiation_w_m2=120.0,
    )
    ctrl_cold = simulate_material(120, 5, cold_env, ACTIVITY_PRESETS["standing"] and PersonInput(met=1.4), ctrl)
    nanope = _preset_material(2)  # Check NanoPE or high-IR garment
    for p in LITERATURE_MATERIAL_PRESETS:
        if p.initial_version.infrared_transmittance and p.initial_version.infrared_transmittance >= 0.7:
            nanope = MaterialInput(
                name=p.name,
                clothing_insulation_clo=p.initial_version.clothing_insulation_clo,
                solar_reflectance=p.initial_version.solar_reflectance,
                solar_transmittance=p.initial_version.solar_transmittance,
                infrared_emissivity=p.initial_version.infrared_emissivity,
                infrared_transmittance=p.initial_version.infrared_transmittance,
            )
            break
    rc_cold = simulate_material(120, 5, cold_env, PersonInput(met=1.4), nanope)
    m_cold = compute_metrics(
        [(10, ctrl_cold, rc_cold)],
        skin_threshold_c=35.0,
        core_threshold_c=38.0,
    )
    assert (m_cold.set_cold_degree_hours or 0.0) > 0.0

    # Multi-city worst_case chooses minimum heat_load_reduction and maximum peak_dehydration_percent
    agg_worst = aggregate_city_metrics({"dubai": m_hot, "london": m_cold}, mode="worst_case")
    assert agg_worst.mean_heat_load_reduction_w_m2 == pytest.approx(
        min(m_hot.mean_heat_load_reduction_w_m2 or 0.0, m_cold.mean_heat_load_reduction_w_m2 or 0.0)
    )
    assert agg_worst.peak_dehydration_percent == pytest.approx(
        max(m_hot.peak_dehydration_percent or 0.0, m_cold.peak_dehydration_percent or 0.0)
    )


@pytest.mark.unit
def test_temperate_cities_registered_and_legacy_parquet_missing_target_returns_422(tmp_path):
    from fastapi import HTTPException
    from app.api.surrogates import train_model
    from app.services.surrogate.context import context_sha256, current_fingerprint
    from app.services.two_node import MODEL_VERSION

    assert len(CITIES) == 20
    for cid in ("beijing", "london", "melbourne", "madrid"):
        city = get_city(cid)
        assert city.id == cid

    # Legacy Parquet chunk lacking Stage 32 target columns -> HTTP 422
    legacy_parquet = tmp_path / "part-dubai-2023-07.parquet"
    pd.DataFrame({"mean_skin_cooling_c": [0.5], "solar_reflectance": [0.8]}).to_parquet(
        legacy_parquet, index=False
    )
    mat = _preset_material(0)
    spec = SurrogateDatasetCreate(
        city_ids=["dubai"],
        person=PersonInput(),
        control_material=mat,
        base_material=mat,
        variables=[DecisionVariable(name="solar_reflectance", lower=0.1, upper=0.95)],
    )
    fake_dataset = SimpleNamespace(
        id="ds-legacy",
        name="Legacy Dataset",
        status="completed",
        spec_json=spec.model_dump(mode="json"),
        context_sha256=context_sha256(spec),
        model_version=MODEL_VERSION,
        parameter_fingerprint=current_fingerprint(spec),
    )
    fake_chunk = SimpleNamespace(file_path=str(legacy_parquet))

    class FakeSession:
        def get(self, _cls, _id):
            return fake_dataset

        def scalar(self, _stmt):
            return fake_chunk

    training = SurrogateTrainingCreate(
        dataset_id="ds-legacy",
        target_mode="absolute",
        targets=["mean_skin_cooling_c", "mean_heat_load_reduction_w_m2"],
    )
    with pytest.raises(HTTPException) as exc_info:
        train_model(training, session=FakeSession())
    assert exc_info.value.status_code == 422
    assert "mean_heat_load_reduction_w_m2" in str(exc_info.value.detail)

```

### File: `backend/tests/test_stage33_closure.py`
```python
"""Stage 33 (ADR 0033) unit & closure tests:
1. Default request/training SHA-256 invariance (`series_id`, `assumption_variants`, `calibrate_aggregate_intervals`).
2. Multi-year global batch series climatology (`ols_slope_per_year`, `ddof=1` std, GeoJSON, CSV/JSON export, validation, route ordering).
3. Min-max / mean robust optimization across environmental & activity assumption variants (`MaterialEvaluator`, `estimate_optimization`, validation).
4. Aggregate split-conformal interval calibration (`calibrate_aggregate_intervals_oof`, Atlas `DOSE` scaling & legacy byte-identity, Screening `apply_aggregate_margins`, report & CSV export).
"""

from __future__ import annotations

from datetime import datetime
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from app.main import app
from app.schemas.atlas import AtlasCreate, AtlasMaterial
from app.schemas.assumption_variant import AssumptionVariant
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.global_batch import GlobalBatchCreate
from app.schemas.global_batch_series import (
    SERIES_METRIC_KEYS,
    GlobalBatchSeriesCreate,
)
from app.schemas.optimization import (
    DecisionVariable,
    MetricConstraint,
    OptimizationCreate,
    OptimizationObjective,
)
from app.schemas.robustness import apply_variant
from app.schemas.simulation import MaterialInput, PersonInput
from app.schemas.surrogate import (
    SurrogateDatasetCreate,
    SurrogateModelDetail,
    SurrogateTrainingCreate,
    ValidationReport,
)
from app.services.batch_comparison import request_differences
from app.services.checkpoints import request_sha256
from app.services.global_batch_series import (
    build_series_detail,
    build_series_geojson,
    compute_metric_climatology,
    export_series_csv,
    export_series_json,
    ols_slope_per_year,
)
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.service import estimate_optimization, execute_optimization
from app.services.surrogate.aggregate import calibrate_aggregate_intervals_oof
from app.services.surrogate.atlas import query_atlas, summarize_cities
from app.services.surrogate.model_export import export_model_validation_csv
from app.services.surrogate.report import render_validation_report
from app.services.surrogate.screening import apply_aggregate_margins
from app.services.two_node import simulate_material_with_interpolator
from app.services.weather_interpolation import WeatherInterpolator


def _sample_material(solar_reflectance: float = 0.35, infrared_emissivity: float = 0.90) -> MaterialInput:
    p = LITERATURE_MATERIAL_PRESETS[0]
    v = p.initial_version
    return MaterialInput(
        name=p.name,
        clothing_insulation_clo=v.clothing_insulation_clo,
        solar_reflectance=solar_reflectance,
        solar_transmittance=0.0,
        infrared_emissivity=infrared_emissivity,
        projected_solar_area_factor=0.25,
    )


def _synthetic_interpolator(
    assumptions: EnvironmentAssumptions,
    air_c: float = 36.0,
    ghi: float = 820.0,
) -> WeatherInterpolator:
    rel = np.array([0.0, 1800.0, 3600.0], dtype=float)
    n = len(rel)
    return WeatherInterpolator(
        relative_seconds=rel,
        temperatures=np.full(n, air_c, dtype=float),
        humidities=np.full(n, 42.0, dtype=float),
        wind_speeds=np.full(n, 1.8, dtype=float),
        ghi_values=np.full(n, ghi, dtype=float),
        assumptions=assumptions,
        dni_values=np.full(n, ghi * 0.85, dtype=float),
        dhi_values=np.full(n, ghi * 0.20, dtype=float),
        cloud_values=np.full(n, 10.0, dtype=float),
        soil_values=np.full(n, air_c + 2.0, dtype=float),
    )


@pytest.mark.unit
def test_stage33_default_omission_and_series_hash_invariance():
    mat = _sample_material()
    b_no_series = GlobalBatchCreate(
        city_ids=["dubai"],
        person=PersonInput(),
        control_material=mat,
        rc_material=mat,
    )
    b_with_series = b_no_series.model_copy(update={"series_id": "series-abc-123"})

    assert "series_id" not in b_no_series.model_dump(mode="json")
    assert b_with_series.model_dump(mode="json")["series_id"] == "series-abc-123"
    assert request_sha256(b_no_series) == request_sha256(b_with_series)
    assert request_differences(
        [
            SimpleNamespace(request_json=b_no_series.model_dump(mode="json")),
            SimpleNamespace(request_json=b_with_series.model_dump(mode="json")),
        ]
    ) == []

    vars_2d = [
        DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.95),
        DecisionVariable(name="infrared_emissivity", lower=0.4, upper=0.98),
    ]
    opt_default = OptimizationCreate(
        person=PersonInput(),
        control_material=mat,
        base_material=mat,
        variables=vars_2d,
    )
    opt_dump = opt_default.model_dump(mode="json")
    assert "assumption_variants" not in opt_dump
    assert "assumption_aggregation" not in opt_dump

    train_default = SurrogateTrainingCreate(dataset_id="ds-1")
    assert "calibrate_aggregate_intervals" not in train_default.model_dump(mode="json")
    train_disabled = SurrogateTrainingCreate(dataset_id="ds-1", calibrate_aggregate_intervals=False)
    assert train_disabled.model_dump(mode="json")["calibrate_aggregate_intervals"] is False


@pytest.mark.unit
def test_multi_year_series_climatology_ols_and_exports():
    years = [2019, 2021, 2023]
    vals = [1.10, 1.35, 1.48]
    expected_slope = float(np.polyfit(np.asarray(years, dtype=float), np.asarray(vals, dtype=float), 1)[0])
    assert ols_slope_per_year(years, vals) == pytest.approx(expected_slope, abs=1e-12)
    assert ols_slope_per_year([2023], [1.2]) is None

    clim = compute_metric_climatology(
        "annual_average_skin_improvement_c",
        {2019: 1.10, 2021: 1.35, 2023: 1.48},
        years,
    )
    assert clim.n_years == 3
    assert clim.mean == pytest.approx(float(np.mean(vals)), abs=1e-6)
    assert clim.std == pytest.approx(float(np.std(vals, ddof=1)), abs=1e-6)
    assert clim.minimum == pytest.approx(1.10)
    assert clim.maximum == pytest.approx(1.48)
    assert clim.trend_per_year == pytest.approx(expected_slope, abs=1e-6)

    single_yr = compute_metric_climatology(
        "annual_average_skin_improvement_c",
        {2023: 0.9, 2024: None},
        [2023, 2024],
    )
    assert single_yr.n_years == 1
    assert single_yr.std is None
    assert single_yr.trend_per_year is None

    # Validate series schema bounds & route ordering
    mat = _sample_material()
    base_req = GlobalBatchCreate(
        city_ids=["dubai", "london"],
        person=PersonInput(),
        control_material=mat,
        rc_material=mat,
    )
    with pytest.raises(ValueError, match="duplicate"):
        GlobalBatchSeriesCreate(base=base_req, years=[2022, 2022])
    with pytest.raises(ValueError):
        GlobalBatchSeriesCreate(base=base_req, years=[2023])
    cross_base = base_req.model_copy(update={"start_month": 12, "end_month": 2})
    with pytest.raises(ValueError, match="cross-year"):
        GlobalBatchSeriesCreate(base=cross_base, years=[2099, 2100])

    # Build synthetic ORM-like batches for build_series_detail, GeoJSON, CSV & JSON exports
    now = datetime(2026, 12, 16, 8, 0, 0)
    fake_batches = []
    for yr, skin_val in zip(years, vals, strict=True):
        city_res = SimpleNamespace(
            city_id="dubai",
            city_name="Dubai",
            country="United Arab Emirates",
            latitude=25.2048,
            longitude=55.2708,
            status="completed",
            annual_average_skin_improvement_c=skin_val,
            climate_adaptation_rate_percent=80.0 + (yr - 2019),
            analytics_json={
                "annual_average_set_improvement_c": skin_val * 1.1,
                "heat_stress": {"skin_excess_degree_hours_avoided": 12.0 + (yr - 2019)},
                "two_sided_comfort": {
                    "net_comfort_benefit_degree_hours": 15.0 + (yr - 2019),
                    "overcooling_degree_hours": 0.0,
                },
            },
        )
        fake_batches.append(
            SimpleNamespace(
                id=f"batch-{yr}",
                status="completed",
                progress=100,
                completed_city_count=1,
                total_city_count=1,
                created_at=now,
                completed_at=now,
                request_json={
                    **base_req.model_dump(mode="json"),
                    "year": yr,
                    "series_id": "series-001",
                    "name": f"Test Series ({yr})",
                },
                city_results=[city_res],
            )
        )

    detail = build_series_detail("series-001", fake_batches)
    assert detail.status == "completed"
    assert detail.completed_years == [2019, 2021, 2023]
    assert len(detail.cities) == 1
    assert set(detail.cities[0].metrics.keys()) == set(SERIES_METRIC_KEYS)

    geo = build_series_geojson(detail)
    assert geo["type"] == "FeatureCollection"
    assert len(geo["features"]) == 1
    assert geo["features"][0]["properties"]["annual_average_skin_improvement_c"] == pytest.approx(
        float(np.mean(vals)), abs=1e-6
    )

    csv_text = export_series_csv(detail)
    assert "trend_per_year" in csv_text
    assert "value_2019" in csv_text and "value_2023" in csv_text
    assert '"series_id": "series-001"' in export_series_json(detail)

    # Route ordering check: /api/v1/global-batches/series must appear before /api/v1/global-batches/{batch_id}
    from app.api import global_batches

    paths = [getattr(r, "path", "") for r in global_batches.router.routes]
    assert paths.index("/api/v1/global-batches/series") < paths.index("/api/v1/global-batches/{batch_id}")


@pytest.mark.unit
def test_minmax_robust_optimization_across_assumption_variants():
    ctrl = _sample_material(0.25, 0.90)
    base = _sample_material(0.85, 0.92)
    vars_2d = [
        DecisionVariable(name="solar_reflectance", lower=0.20, upper=0.95),
        DecisionVariable(name="infrared_emissivity", lower=0.50, upper=0.98),
    ]
    v_ref = AssumptionVariant(key="reference", label="Reference")
    v_shaded = AssumptionVariant(
        key="shaded",
        label="Shaded SVF 0.4",
        environment_overrides={"sky_view_factor": 0.4},
    )

    with pytest.raises(ValueError, match="reserved"):
        OptimizationCreate(
            person=PersonInput(),
            control_material=ctrl,
            base_material=base,
            variables=vars_2d,
            assumption_variants=[AssumptionVariant(key="baseline", label="Bad"), v_shaded],
        )

    with pytest.raises(ValueError, match="search_mode='physics'"):
        OptimizationCreate(
            person=PersonInput(),
            control_material=ctrl,
            base_material=base,
            variables=vars_2d,
            search_mode="surrogate_assisted",
            surrogate_model_id="mdl-1",
            assumption_variants=[v_ref, v_shaded],
        )

    req_single = OptimizationCreate(
        city_id="guangzhou",
        year=2023,
        months=[8],
        sample_days_per_month=2,
        duration_minutes=60,
        output_interval_minutes=10,
        person=PersonInput(met=2.2),
        control_material=ctrl,
        base_material=base,
        variables=vars_2d,
        objective=OptimizationObjective(metric="mean_skin_temperature_c", sense="minimize"),
        constraints=[MetricConstraint(metric="peak_core_temperature_c", operator="<=", threshold=38.5)],
        population_multiplier=4,
        max_generations=2,
        requirement_map=None,
    )
    req_robust = req_single.model_copy(
        update={
            "assumption_variants": [v_ref, v_shaded],
            "assumption_aggregation": "worst_case",
        }
    )
    req_robust = OptimizationCreate.model_validate(req_robust.model_dump(mode="json"))

    est_single = estimate_optimization(req_single)
    est_robust = estimate_optimization(req_robust)
    assert est_robust.sample_count == 2 * est_single.sample_count
    assert est_robust.weather_requests == 2 * est_single.weather_requests

    # apply_variant strips nested assumption_variants cleanly
    child_req = apply_variant(req_robust, v_shaded)
    assert child_req.assumption_variants is None

    # Synthetic prepared samples for reference (full sun) vs shaded (lower solar)
    t0 = datetime(2023, 8, 15, 12, 0, 0)
    env_ref = EnvironmentAssumptions()
    env_shade = EnvironmentAssumptions(sky_view_factor=0.4)
    interp_sun = _synthetic_interpolator(env_ref, air_c=36.0, ghi=880.0)
    interp_shade = _synthetic_interpolator(env_shade, air_c=36.0, ghi=220.0)

    ctrl_sun = simulate_material_with_interpolator(
        duration_minutes=60,
        output_interval_minutes=10,
        interpolator=interp_sun,
        person=req_robust.person,
        material=ctrl,
    )
    ctrl_shade = simulate_material_with_interpolator(
        duration_minutes=60,
        output_interval_minutes=10,
        interpolator=interp_shade,
        person=req_robust.person,
        material=ctrl,
    )
    samples = [
        PreparedSample(
            start_time_local=t0,
            weight_days=15,
            interpolator=interp_sun,
            control=ctrl_sun,
            city_id="guangzhou",
            person=req_robust.person,
            variant_key="reference",
        ),
        PreparedSample(
            start_time_local=t0,
            weight_days=15,
            interpolator=interp_shade,
            control=ctrl_shade,
            city_id="guangzhou",
            person=req_robust.person,
            variant_key="shaded",
        ),
    ]

    evaluator = MaterialEvaluator(req_robust, samples)
    probe_params = {"solar_reflectance": 0.90, "infrared_emissivity": 0.95}
    metrics_worst = evaluator.evaluate(evaluator.vector(probe_params))
    per_var = evaluator.per_variant_metrics(probe_params)
    assert metrics_worst is not None and per_var is not None
    assert set(per_var.keys()) == {"reference", "shaded"}
    assert metrics_worst.mean_skin_temperature_c == pytest.approx(
        max(per_var["reference"].mean_skin_temperature_c, per_var["shaded"].mean_skin_temperature_c)
    )

    prep_stub = SimpleNamespace(samples=samples, skipped=[], weather_payload_sha256={"guangzhou-8": "sha"})
    opt_res = execute_optimization(req_robust, evaluator, prep_stub)
    assert opt_res.variant_breakdown is not None
    assert set(opt_res.variant_breakdown.keys()) == {"reference", "shaded"}
    assert opt_res.best.per_variant_metrics is not None


@pytest.mark.unit
def test_aggregate_split_conformal_calibration_atlas_and_screening():
    rng = np.random.default_rng(33)
    rows = []
    y_over_list, p_over_list, lo_over_list, hi_over_list = [], [], [], []
    y_under_list, p_under_list, lo_under_list, hi_under_list = [], [], [], []

    cities = ["dubai", "guangzhou", "riyadh", "phoenix"]
    for c_idx, cid in enumerate(cities):
        for m_idx in range(6):
            true_cool = 0.6 + 0.05 * c_idx + 0.03 * m_idx
            true_peak = 37.3 + 0.04 * c_idx - 0.02 * m_idx
            unit_noise = float(rng.normal(0.0, 0.03))
            peak_noise = float(rng.normal(0.0, 0.08))
            for d_idx in range(1, 5):
                rows.append(
                    {
                        "city_id": cid,
                        "sample_date": f"2023-07-0{d_idx}",
                        "material_index": m_idx,
                        "weight_days": 7,
                        "air_temperature_mean_c": 36.0,
                        "ghi_mean_w_m2": 700.0,
                    }
                )
                # Over-covering raw interval (width 0.60 around small 0.03 error)
                y_over_list.append(true_cool + unit_noise)
                p_over_list.append(true_cool)
                lo_over_list.append(true_cool - 0.30)
                hi_over_list.append(true_cool + 0.30)
                # Under-covering raw interval (width 0.02 around larger 0.08 error)
                y_under_list.append(true_peak + peak_noise)
                p_under_list.append(true_peak)
                lo_under_list.append(true_peak - 0.01)
                hi_under_list.append(true_peak + 0.01)

    frame = pd.DataFrame(rows)
    observed = {
        "mean_skin_cooling_c": np.asarray(y_over_list),
        "peak_core_temperature_c": np.asarray(y_under_list),
    }
    oof = {
        "mean_skin_cooling_c": np.vstack([p_over_list, lo_over_list, hi_over_list]),
        "peak_core_temperature_c": np.vstack([p_under_list, lo_under_list, hi_under_list]),
    }
    mask = np.ones(len(frame), dtype=bool)
    train_opts = SurrogateTrainingCreate(
        dataset_id="ds-1",
        targets=["mean_skin_cooling_c", "peak_core_temperature_c"],
        lower_quantile=0.10,
        upper_quantile=0.90,
    )
    cals, margins = calibrate_aggregate_intervals_oof(
        frame,
        train_opts.targets,
        observed,
        oof,
        mask,
        train_opts,
        calibration_split="leave_one_city",
        nominal_coverage=0.80,
    )
    by_target = {c.target: c for c in cals}
    assert margins["mean_skin_cooling_c"] < 0.0
    assert by_target["mean_skin_cooling_c"].calibrated_mean_width < by_target["mean_skin_cooling_c"].raw_mean_width
    assert by_target["mean_skin_cooling_c"].calibrated_coverage >= 0.75

    assert margins["peak_core_temperature_c"] > 0.0
    assert by_target["peak_core_temperature_c"].calibrated_coverage > by_target["peak_core_temperature_c"].raw_coverage
    assert by_target["peak_core_temperature_c"].calibrated_mean_width > by_target["peak_core_temperature_c"].raw_mean_width

    # Screening margin application preserves point and clamps around point
    scr_triples = {
        "mean_skin_cooling_c": (np.array([0.8]), np.array([0.5]), np.array([1.1])),
    }
    assert apply_aggregate_margins(scr_triples, {})["mean_skin_cooling_c"][1][0] == pytest.approx(0.5)
    cal_scr = apply_aggregate_margins(scr_triples, {"mean_skin_cooling_c": -0.1})
    assert cal_scr["mean_skin_cooling_c"][1][0] == pytest.approx(0.6)
    assert cal_scr["mean_skin_cooling_c"][2][0] == pytest.approx(1.0)

    # Atlas DOSE unit scaling (total * m_dose) & legacy empty-margins byte identity
    atlas_req = AtlasCreate(model_id="mdl-1", city_ids=["dubai"], year=2023)
    ctx = pd.DataFrame(
        [
            {
                "city_id": "dubai",
                "in_domain": True,
                "weight_days": 15,
                "exposure_eligible": True,
                "control_skin_excess_degree_hours": 2.0,
            },
            {
                "city_id": "dubai",
                "in_domain": True,
                "weight_days": 15,
                "exposure_eligible": True,
                "control_skin_excess_degree_hours": 2.0,
            },
        ]
    )
    preds = {
        "mean_skin_cooling_c": (np.array([0.8, 0.8]), np.array([0.6, 0.6]), np.array([1.0, 1.0])),
        "skin_excess_degree_hours": (np.array([0.5, 0.5]), np.array([0.3, 0.3]), np.array([0.7, 0.7])),
    }
    uncal = summarize_cities(ctx, preds, request=atlas_req, values_trusted=True)
    uncal_empty = summarize_cities(ctx, preds, request=atlas_req, values_trusted=True, aggregate_margins={})
    assert uncal == uncal_empty

    # total = 30 days; uncalibrated dose avoided: value = 30*(2-0.5)=45, lower = 30*(2-0.7)=39, upper = 30*(2-0.3)=51
    # With m_dose = +0.05 °C*h/day -> scaled_m = 30 * 0.05 = 1.5 -> lower = 37.5, upper = 52.5
    cal_cities = summarize_cities(
        ctx,
        preds,
        request=atlas_req,
        values_trusted=True,
        aggregate_margins={"mean_skin_cooling_c": -0.05, "skin_excess_degree_hours": 0.05},
    )
    assert cal_cities[0].annual_mean_skin_cooling_c.lower == pytest.approx(0.65)
    assert cal_cities[0].annual_mean_skin_cooling_c.upper == pytest.approx(0.95)
    assert cal_cities[0].skin_excess_degree_hours_avoided.value == pytest.approx(45.0)
    assert cal_cities[0].skin_excess_degree_hours_avoided.lower == pytest.approx(37.5)
    assert cal_cities[0].skin_excess_degree_hours_avoided.upper == pytest.approx(52.5)

    # Report & CSV export render aggregate_interval_calibrations
    rep = ValidationReport(
        row_count=len(frame),
        feature_columns=["solar_reflectance"],
        targets=["mean_skin_cooling_c", "peak_core_temperature_c"],
        training_cities=cities,
        splits=[],
        acceptance=[],
        passed=True,
        nominal_interval_coverage=0.80,
        training_seconds=1.2,
        prediction_microseconds_per_row=5.0,
        sklearn_version="1.5.0",
        aggregate_interval_calibrations=cals,
    )
    md = render_validation_report(
        name="Test Model",
        model_id="mdl-1",
        dataset_id="ds-1",
        report=rep,
        training=train_opts,
    )
    assert "## Aggregate interval calibration" in md

    now = datetime(2026, 12, 16, 8, 0, 0)
    detail = SurrogateModelDetail(
        id="mdl-1",
        name="Test Model",
        dataset_id="ds-1",
        status="completed",
        accepted=True,
        targets=["mean_skin_cooling_c", "peak_core_temperature_c"],
        model_version="0.11.0",
        parameter_fingerprint="fp",
        stale=False,
        headline_mae={},
        error_message=None,
        created_at=now,
        updated_at=now,
        completed_at=now,
        training=train_opts,
        report=rep,
        variables=[DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.95)],
        base_parameters={"solar_reflectance": 0.8},
        training_cities=cities,
        year=2023,
        years=[2023],
        months=[7],
        local_start_hour=12,
        duration_minutes=120,
    )
    csv_out = export_model_validation_csv(detail)
    assert "aggregate_calibration" in csv_out

```

### File: `backend/tests/test_stage34_closure.py`
```python
"""Stage 34 (ADR 0034) unit & closure tests:
1. Default EnvironmentAssumptions & AtlasCreate omission and SHA-256 invariance.
2. Virtual land-grid site IDs (`grid_*`), `get_city` resolution, IANA `Etc/GMT*` solar timezones, and `global-land-mask` ocean filtering.
3. Deardorff (1978) diurnal force-restore ground thermal inertia (afternoon phase lag, amplitude damping, 24 h padding).
4. Oke (1987) / Masson (2000) 2-D urban street-canyon geometry (monotonic SVF reduction, direct-beam shading, longwave sky obstruction, robustness presets).
"""

from __future__ import annotations

import math

from global_land_mask import globe
import numpy as np
import pytest

from app.core.cities import CITIES, get_city, list_cities
from app.core.grid_sites import (
    format_grid_city_id,
    is_grid_city_id,
    parse_grid_city,
    solar_offset_timezone,
)
from app.schemas.atlas import MAX_GRID_POINTS, AtlasCreate, AtlasGridSpec
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.robustness import VARIANT_PRESETS
from app.schemas.simulation import MaterialInput, PersonInput
from app.services.environment_model import (
    canyon_direct_shade_fraction,
    canyon_sky_view_factor,
    derive_environment,
    padding_hours_for,
)
from app.services.ground_surface import (
    integrate_force_restore_ground_series,
    solve_ground_surface_temperature_c,
)
from app.services.surrogate.grid import land_grid_coordinates, resolve_grid_cities
from app.services.two_node import simulate_material


@pytest.mark.unit
def test_stage34_default_serialization_omission_and_presets():
    env_default = EnvironmentAssumptions()
    dumped_env = env_default.model_dump(mode="json")
    assert "ground_model" not in dumped_env
    assert "urban_canyon_aspect_ratio" not in dumped_env
    assert padding_hours_for(env_default) == 1

    env_fr = EnvironmentAssumptions(ground_model="force_restore", urban_canyon_aspect_ratio=1.5)
    dumped_fr = env_fr.model_dump(mode="json")
    assert dumped_fr["ground_model"] == "force_restore"
    assert dumped_fr["urban_canyon_aspect_ratio"] == pytest.approx(1.5)
    assert padding_hours_for(env_fr) == 24
    notes = " ".join(env_fr.describe())
    assert "Deardorff 1978" in notes
    assert "Oke 1987" in notes

    atlas_default = AtlasCreate(model_id="mdl-1")
    assert "grid" not in atlas_default.model_dump(mode="json")

    atlas_grid = AtlasCreate(
        model_id="mdl-1",
        grid=AtlasGridSpec(
            min_latitude=15.0,
            max_latitude=35.0,
            min_longitude=70.0,
            max_longitude=120.0,
            resolution_deg=10.0,
        ),
    )
    assert atlas_grid.model_dump(mode="json")["grid"]["resolution_deg"] == 10.0

    for key in ("force-restore-ground", "urban-canyon-hw1", "urban-canyon-hw2"):
        assert key in VARIANT_PRESETS


@pytest.mark.unit
def test_virtual_grid_sites_and_global_land_mask_filtering():
    gid = format_grid_city_id(29.65, 91.17, 3650.4)
    assert gid == "grid_n029p65_e091p17_z3650"
    assert is_grid_city_id(gid)

    city = get_city(gid)
    assert city.id == gid
    assert city.latitude == pytest.approx(29.65)
    assert city.longitude == pytest.approx(91.17)
    assert city.elevation_m == pytest.approx(3650.0)
    assert city.timezone == "Etc/GMT-6"
    assert city.climate_type == "grid_cell"

    # West of Greenwich uses positive POSIX Etc/GMT offset; prime meridian uses Etc/GMT
    assert solar_offset_timezone(-75.0) == "Etc/GMT+5"
    assert solar_offset_timezone(0.0) == "Etc/GMT"
    assert solar_offset_timezone(120.0) == "Etc/GMT-8"

    # Built-in city catalog remains untouched (20 cities)
    assert len(CITIES) == 20
    assert all(not c.id.startswith("grid_") for c in list_cities(include_custom=False))

    with pytest.raises(ValueError):
        parse_grid_city("grid_invalid_id")

    # Central Pacific all-ocean box -> rejected because 0 land cells
    ocean_box = AtlasGridSpec(
        min_latitude=-10.0,
        max_latitude=0.0,
        min_longitude=-145.0,
        max_longitude=-135.0,
        resolution_deg=5.0,
    )
    with pytest.raises(ValueError, match="0 land grid cells"):
        land_grid_coordinates(ocean_box)

    # Full global inhabited belt [-55, 65] x [-180, 180] at 10 deg fits within MAX_GRID_POINTS (400)
    global_spec = AtlasGridSpec(
        min_latitude=-55.0,
        max_latitude=65.0,
        min_longitude=-180.0,
        max_longitude=180.0,
        resolution_deg=10.0,
    )
    global_coords = land_grid_coordinates(global_spec)
    assert 100 <= len(global_coords) <= MAX_GRID_POINTS
    for lat, lon in global_coords:
        assert bool(globe.is_land(lat, min(179.9999, lon)))

    # Too-dense global 2.5 deg grid exceeds MAX_GRID_POINTS -> rejected cleanly
    dense_global = AtlasGridSpec(
        min_latitude=-55.0,
        max_latitude=65.0,
        min_longitude=-180.0,
        max_longitude=180.0,
        resolution_deg=2.5,
    )
    with pytest.raises(ValueError, match="exceeding"):
        land_grid_coordinates(dense_global)

    # Custom elevation_fetcher resolves CityConfig list deterministically
    reg_spec = AtlasGridSpec(
        min_latitude=20.0,
        max_latitude=30.0,
        min_longitude=100.0,
        max_longitude=120.0,
        resolution_deg=5.0,
    )
    resolved_cities = resolve_grid_cities(
        reg_spec,
        elevation_fetcher=lambda pts: [250.0 + 10.0 * i for i in range(len(pts))],
    )
    assert len(resolved_cities) >= 2
    assert all(c.climate_type == "grid_cell" for c in resolved_cities)


@pytest.mark.unit
def test_deardorff_force_restore_ground_afternoon_phase_lag_and_damping():
    # Two consecutive 24-hour diurnal cycles (48 hours, solar peak at 12 h and 36 h)
    hours = np.linspace(0.0, 48.0, 97)
    t_sec = hours * 3600.0
    # Solar noon at h = 12 and h = 36 (GHI = 900 W/m^2 during daytime [6..18] and [30..42])
    phase_hours = hours % 24.0
    ghi = np.where(
        (phase_hours >= 6.0) & (phase_hours <= 18.0),
        900.0 * np.sin(math.pi * (phase_hours - 6.0) / 12.0),
        0.0,
    )
    air_c = 30.0 + 5.0 * np.sin(2.0 * math.pi * (phase_hours - 9.0) / 24.0)
    sky_c = air_c - 14.0
    wind = np.full_like(hours, 1.5)
    soil_c = np.full_like(hours, 31.0)

    steady_tg = np.asarray(
        [
            solve_ground_surface_temperature_c(
                air_c=float(air_c[i]),
                sky_c=float(sky_c[i]),
                ghi_w_m2=float(ghi[i]),
                albedo=0.2,
                wind_speed_m_s=float(wind[i]),
                soil_c=float(soil_c[i]),
                emissivity=0.95,
                conductance_w_m2k=15.0,
            )
            for i in range(len(hours))
        ]
    )
    grid_t, fr_tg = integrate_force_restore_ground_series(
        time_seconds=t_sec,
        air_c=air_c,
        sky_c=sky_c,
        ghi_w_m2=ghi,
        wind_speed_m_s=wind,
        soil_c=soil_c,
        albedo=0.2,
        emissivity=0.95,
        conductance_w_m2k=15.0,
    )

    # Evaluate second day [24 h .. 48 h]
    day2_mask_steady = hours >= 24.0
    peak_hour_steady = float(hours[day2_mask_steady][np.argmax(steady_tg[day2_mask_steady])])
    peak_val_steady = float(np.max(steady_tg[day2_mask_steady]))

    day2_mask_fr = grid_t >= 24.0 * 3600.0
    peak_hour_fr = float(grid_t[day2_mask_fr][np.argmax(fr_tg[day2_mask_fr])] / 3600.0)
    peak_val_fr = float(np.max(fr_tg[day2_mask_fr]))

    # Force-restore peak lags steady peak into the afternoon and damps peak amplitude
    assert peak_hour_fr > peak_hour_steady + 0.5
    assert peak_val_fr < peak_val_steady
    # At 18:00 (h = 42.0, sunset), force-restore ground retains stored afternoon heat
    tg_steady_sunset = float(np.interp(42.0 * 3600.0, t_sec, steady_tg))
    tg_fr_sunset = float(np.interp(42.0 * 3600.0, grid_t, fr_tg))
    assert tg_fr_sunset > tg_steady_sunset + 1.0


@pytest.mark.unit
def test_oke_urban_canyon_geometry_svf_shading_and_longwave_obstruction():
    assert canyon_sky_view_factor(0.5, 1.0) == pytest.approx(0.5 * (math.sqrt(2.0) - 1.0))
    assert canyon_sky_view_factor(0.5, 2.0) < canyon_sky_view_factor(0.5, 1.0) < 0.5

    # Low sun (20 deg) is shaded more strongly than high sun (70 deg), and deeper canyon shades more
    assert canyon_direct_shade_fraction(1.0, 20.0) > canyon_direct_shade_fraction(1.0, 70.0)
    assert canyon_direct_shade_fraction(2.0, 60.0) > canyon_direct_shade_fraction(1.0, 60.0)

    common = dict(
        air_temperature_c=35.0,
        relative_humidity_percent=40.0,
        wind_speed_m_s=1.5,
        ghi_w_m2=850.0,
        direct_normal_irradiance_w_m2=700.0,
        diffuse_horizontal_irradiance_w_m2=150.0,
        cloud_cover_percent=10.0,
        soil_temperature_c=33.0,
        canyon_solar_altitude_deg=55.0,
    )
    env_open = derive_environment(**common, assumptions=EnvironmentAssumptions())
    env_hw1 = derive_environment(
        **common,
        assumptions=EnvironmentAssumptions(urban_canyon_aspect_ratio=1.0),
    )
    env_hw2 = derive_environment(
        **common,
        assumptions=EnvironmentAssumptions(urban_canyon_aspect_ratio=2.0),
    )

    assert env_open.sky_view_factor > env_hw1.sky_view_factor > env_hw2.sky_view_factor
    assert (
        env_open.direct_normal_irradiance_w_m2
        > env_hw1.direct_normal_irradiance_w_m2
        > env_hw2.direct_normal_irradiance_w_m2
    )
    assert env_open.solar_radiation_w_m2 > env_hw1.solar_radiation_w_m2 > env_hw2.solar_radiation_w_m2

    # Nighttime radiative cooling check (GHI = 0): obstructed canyon sky reduces net longwave heat loss
    night_common = {
        **common,
        "ghi_w_m2": 0.0,
        "direct_normal_irradiance_w_m2": 0.0,
        "diffuse_horizontal_irradiance_w_m2": 0.0,
        "canyon_solar_altitude_deg": -20.0,
    }
    night_open = derive_environment(**night_common, assumptions=EnvironmentAssumptions())
    night_hw2 = derive_environment(
        **night_common,
        assumptions=EnvironmentAssumptions(urban_canyon_aspect_ratio=2.0),
    )
    rc_mat = MaterialInput(
        name="Selective emitter",
        clothing_insulation_clo=0.4,
        solar_reflectance=0.92,
        solar_transmittance=0.0,
        infrared_emissivity=0.94,
        infrared_emissivity_window=0.95,
    )
    res_night_open = simulate_material(60, 5, night_open, PersonInput(met=1.4), rc_mat)
    res_night_hw2 = simulate_material(60, 5, night_hw2, PersonInput(met=1.4), rc_mat)
    assert res_night_open.time_series[-1].longwave_radiation_w_m2 > res_night_hw2.time_series[-1].longwave_radiation_w_m2
    assert res_night_open.final_skin_temperature_c < res_night_hw2.final_skin_temperature_c

```

### File: `backend/tests/test_stage35_closure.py`
```python
"""Stage 35 (ADR 0035) unit & closure tests:
1. Default omission of `city_holdout_folds`, `variant_surrogate_model_ids`, and `scenario_override` (SHA-256 invariance).
2. Parallel OOF training bit-identity (`SURROGATE_TRAINING_N_JOBS=1` vs `2`) and `city_holdout_folds` grouped city K-fold + report heading.
3. Atlas Stage-32 metrics (`annual_mean_heat_load_reduction_w_m2`, `net_comfort_benefit_degree_hours`, `overcooling_degree_hours`, `rc_mean_sweat_loss_g`, `peak_dehydration_percent`), legacy `None` fallback, and `compare_with_batch` heat-load gate.
4. `model_context` (`is_canonical_context`, `context_label`) and `resolve_model` canonical-context preference.
5. Physics-only `scenario_override` (`422` when `mode != 'physics'`, exact `evaluate_material` parity when `mode == 'physics'`).
6. `POST /api/v1/surrogate/models/compatible` and multi-variant `build_variant_warm_start`.
"""

from __future__ import annotations

from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace

from fastapi.testclient import TestClient
import numpy as np
import pandas as pd
import pytest

from app.core.cities import get_city
from app.db.session import get_db
from app.main import app
from app.schemas.activity import SCHEDULE_TEMPLATES
from app.schemas.assumption_variant import AssumptionVariant
from app.schemas.atlas import AtlasCreate
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.optimization import (
    DecisionVariable,
    OptimizationCreate,
    OptimizationObjective,
)
from app.schemas.simulation import MaterialInput, PersonInput
from app.schemas.surrogate import (
    CURRENT_BUNDLE_FORMAT,
    SurrogateDatasetCreate,
    SurrogatePredictRequest,
    SurrogateScenarioOverride,
    SurrogateTrainingCreate,
)
from app.schemas.weather import WeatherPoint, WeatherSourceMetadata, WeatherTimeSeries
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.warm_start import build_variant_warm_start
from app.services.surrogate.atlas import (
    ATLAS_CSV_HEADER,
    METRIC_HEAT_LOAD,
    METRIC_NET_COMFORT,
    METRIC_OVERCOOLING,
    atlas_query_csv,
    compare_with_batch,
    summarize_cities,
)
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.features import weather_feature_names, weather_features
from app.services.surrogate.generation import evaluate_material
from app.services.surrogate.inference import (
    apply_scenario_override,
    clear_context_cache,
    predict_from_weather,
    resolve_model,
)
from app.services.surrogate.model_context import context_label, is_canonical_context
from app.services.surrogate.report import render_validation_report
from app.services.surrogate.training import (
    _cross_validate_with_oof,
    build_bundle,
    train_and_validate,
)
from app.services.two_node import MODEL_VERSION, simulate_material_with_interpolator
from app.services.weather import city_to_response
from app.services.weather_interpolation import WeatherInterpolator


def _sample_material(solar_reflectance: float = 0.35, infrared_emissivity: float = 0.90) -> MaterialInput:
    p = LITERATURE_MATERIAL_PRESETS[0]
    v = p.initial_version
    return MaterialInput(
        name=p.name,
        clothing_insulation_clo=v.clothing_insulation_clo,
        solar_reflectance=solar_reflectance,
        solar_transmittance=0.0,
        infrared_emissivity=infrared_emissivity,
        projected_solar_area_factor=0.25,
    )


def _base_spec(
    *,
    person: PersonInput | None = None,
    local_start_hour: int = 12,
    duration_minutes: int = 120,
    env: EnvironmentAssumptions | None = None,
) -> SurrogateDatasetCreate:
    mat = _sample_material()
    return SurrogateDatasetCreate(
        name="S35 unit spec",
        city_ids=["dubai", "guangzhou", "singapore", "lhasa"],
        year=2023,
        years=[2021, 2023],
        months=[1, 7],
        sample_days_per_month=3,
        local_start_hour=local_start_hour,
        duration_minutes=duration_minutes,
        output_interval_minutes=10,
        person=person or PersonInput(met=2.4, walking_speed_m_s=1.1),
        control_material=mat,
        base_material=_sample_material(0.88, 0.94),
        environment_assumptions=env or EnvironmentAssumptions(account_for_elevation_pressure=True),
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.96),
            DecisionVariable(name="infrared_emissivity", lower=0.3, upper=0.98),
        ],
        material_count=16,
        sampling_strategy="sobol",
    )


def _synthetic_training_frame(spec: SurrogateDatasetCreate) -> pd.DataFrame:
    rng = np.random.default_rng(35)
    rows: list[dict] = []
    rel = np.array([0.0, 3600.0, 7200.0], dtype=float)
    cities = ["dubai", "guangzhou", "singapore", "lhasa", "london", "madrid"]
    for c_idx, cid in enumerate(cities):
        elev = 3650.0 if cid == "lhasa" else 50.0
        for yr in (2021, 2023):
            for mo in (1, 7):
                s_date = f"{yr}-{mo:02d}-15"
                air_t = (31.0 if mo == 7 else 16.0) + 1.5 * c_idx + (0.4 if yr == 2023 else 0.0)
                ghi_v = (550.0 if mo == 7 else 240.0) + 25.0 * c_idx
                interp = WeatherInterpolator(
                    relative_seconds=rel,
                    temperatures=np.full(3, air_t),
                    humidities=np.full(3, 40.0 + 2.0 * c_idx),
                    wind_speeds=np.full(3, 1.5 + 0.1 * c_idx),
                    ghi_values=np.full(3, ghi_v),
                    assumptions=spec.environment_assumptions,
                    dni_values=np.full(3, 0.8 * ghi_v),
                    dhi_values=np.full(3, 0.2 * ghi_v),
                    cloud_values=np.full(3, 10.0 + 3.0 * c_idx),
                    soil_values=np.full(3, air_t + 2.0),
                    elevation_m=elev,
                )
                base_w = weather_features(interp, spec.duration_minutes)
                for m_idx in range(16):
                    r_sol = 0.2 + 0.75 * (m_idx / 15.0)
                    eps_ir = 0.3 + 0.65 * ((15 - m_idx) / 15.0)
                    noise = float(rng.normal(0.0, 0.002))
                    cooling = 0.45 * r_sol + 0.15 * eps_ir - 0.1 + noise
                    rows.append(
                        {
                            "city_id": cid,
                            "latitude": 25.0 if c_idx % 2 == 0 else -23.0,
                            "month": mo,
                            "sample_date": s_date,
                            "weight_days": 10,
                            "material_index": m_idx,
                            **base_w,
                            "solar_reflectance": r_sol,
                            "infrared_emissivity": eps_ir,
                            "mean_skin_cooling_c": cooling,
                            "mean_heat_load_reduction_w_m2": 80.0 * r_sol + 10.0 * eps_ir,
                        }
                    )
    return pd.DataFrame(rows)


@pytest.mark.unit
def test_stage35_default_omission_and_predict_validation():
    tr_default = SurrogateTrainingCreate(dataset_id="ds-1")
    dumped_tr = tr_default.model_dump(mode="json")
    assert "city_holdout_folds" not in dumped_tr
    assert "calibrate_aggregate_intervals" not in dumped_tr

    tr_grouped = SurrogateTrainingCreate(dataset_id="ds-1", city_holdout_folds=8)
    assert tr_grouped.model_dump(mode="json")["city_holdout_folds"] == 8

    mat = _sample_material()
    opt_default = OptimizationCreate(
        person=PersonInput(),
        control_material=mat,
        base_material=mat,
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.95),
            DecisionVariable(name="infrared_emissivity", lower=0.3, upper=0.98),
        ],
    )
    assert "variant_surrogate_model_ids" not in opt_default.model_dump(mode="json")

    pred_default = SurrogatePredictRequest(
        city_id="dubai",
        sample_date=date(2023, 7, 15),
        materials=[{"solar_reflectance": 0.85}],
    )
    assert "scenario_override" not in pred_default.model_dump(mode="json")

    with pytest.raises(ValueError, match="mode='physics'"):
        SurrogatePredictRequest(
            city_id="dubai",
            sample_date=date(2023, 7, 15),
            materials=[{"solar_reflectance": 0.85}],
            mode="surrogate",
            scenario_override=SurrogateScenarioOverride(local_start_hour=8),
        )


@pytest.mark.unit
def test_stage35_parallel_oof_bit_identity_and_city_holdout_folds(monkeypatch):
    spec = _base_spec()
    frame = _synthetic_training_frame(spec)
    cols = [*weather_feature_names(spec.environment_assumptions), *spec.variable_names]
    features = frame[cols].to_numpy(dtype=float)
    targets = ["mean_skin_cooling_c", "mean_heat_load_reduction_w_m2"]
    training = SurrogateTrainingCreate(
        dataset_id="ds-1",
        targets=targets,
        feature_set="base",
        target_mode="absolute",
        regressor_type="gradient_boosting",
        max_iter=35,
        city_holdout_folds=3,
        random_seed=35,
    )

    monkeypatch.setenv("SURROGATE_TRAINING_N_JOBS", "1")
    res_1 = _cross_validate_with_oof(frame, features, targets, training, "leave_one_city")
    monkeypatch.setenv("SURROGATE_TRAINING_N_JOBS", "2")
    res_2 = _cross_validate_with_oof(frame, features, targets, training, "leave_one_city")

    assert res_1 is not None and res_2 is not None
    rep_1, oof_1, _ = res_1
    rep_2, oof_2, _ = res_2
    assert rep_1.fold_count == 3
    assert rep_2.fold_count == 3
    for t in targets:
        assert np.array_equal(oof_1[t], oof_2[t])

    monkeypatch.setenv("SURROGATE_TRAINING_N_JOBS", "1")
    outcome = train_and_validate(frame, spec, training)
    loco_split = next(s for s in outcome.report.splits if s.split == "leave_one_city")
    assert loco_split.fold_count == 3
    md = render_validation_report(
        name="S35-unit",
        model_id="m-1",
        dataset_id="ds-1",
        report=outcome.report,
        training=training,
    )
    assert "## leave_one_city (3 grouped city folds)" in md


@pytest.mark.unit
def test_stage35_atlas_stage32_metrics_legacy_fallback_and_verification():
    context = pd.DataFrame(
        [
            {
                "city_id": "london",
                "latitude": 51.5,
                "month": 7,
                "sample_date": "2023-07-15",
                "weight_days": 10,
                "exposure_mean_air_temperature_c": 32.0,
                "exposure_mean_ghi_w_m2": 600.0,
                "exposure_eligible": True,
                "control_skin_excess_degree_hours": 1.2,
                "control_set_discomfort_degree_hours": 3.0,
                "control_set_cold_degree_hours": 0.0,
                "control_sweat_loss_g": 400.0,
                "in_domain": True,
                "domain_violations": "",
            },
            {
                "city_id": "london",
                "latitude": 51.5,
                "month": 1,
                "sample_date": "2023-01-15",
                "weight_days": 20,
                "exposure_mean_air_temperature_c": 8.0,
                "exposure_mean_ghi_w_m2": 120.0,
                "exposure_eligible": False,
                "control_skin_excess_degree_hours": 0.0,
                "control_set_discomfort_degree_hours": 2.0,
                "control_set_cold_degree_hours": 2.0,
                "control_sweat_loss_g": 10.0,
                "in_domain": True,
                "domain_violations": "",
            },
        ]
    )
    predictions = {
        "mean_skin_cooling_c": (np.array([0.8, 0.3]), np.array([0.7, 0.2]), np.array([0.9, 0.4])),
        "mean_heat_load_reduction_w_m2": (np.array([45.0, 12.0]), np.array([40.0, 10.0]), np.array([50.0, 14.0])),
        "mean_comfort_benefit_degree_hours": (np.array([1.1, -0.4]), np.array([0.9, -0.6]), np.array([1.3, -0.2])),
        "set_cold_degree_hours": (np.array([0.0, 2.5]), np.array([0.0, 2.3]), np.array([0.1, 2.8])),
        "mean_sweat_loss_g": (np.array([310.0, 10.0]), np.array([290.0, 8.0]), np.array([330.0, 12.0])),
        "peak_dehydration_percent": (np.array([0.44, 0.02]), np.array([0.41, 0.01]), np.array([0.47, 0.03])),
    }
    req = AtlasCreate(model_id="m-1", city_ids=["london"])
    cities = summarize_cities(context, predictions, request=req, values_trusted=True)
    assert len(cities) == 1
    c = cities[0]
    assert c.annual_mean_heat_load_reduction_w_m2 is not None
    # Eligible day only (weight 10, value 45.0)
    assert c.annual_mean_heat_load_reduction_w_m2.value == pytest.approx(45.0)
    # Net comfort benefit: 10 * 1.1 + 20 * (-0.4) = 11 - 8 = +3.0 °C·h
    assert c.net_comfort_benefit_degree_hours is not None
    assert c.net_comfort_benefit_degree_hours.value == pytest.approx(3.0)
    # Overcooling: 10 * max(0, 0 - 0) + 20 * max(0, 2.5 - 2.0) = 10.0 °C·h
    assert c.overcooling_degree_hours is not None
    assert c.overcooling_degree_hours.value == pytest.approx(10.0)
    # Sweat weighted mean across all days: (10*310 + 20*10)/30 = 110.0 g
    assert c.rc_mean_sweat_loss_g is not None
    assert c.rc_mean_sweat_loss_g.value == pytest.approx(110.0)
    # Peak dehydration max across days: 0.44 %
    assert c.peak_dehydration_percent is not None
    assert c.peak_dehydration_percent.value == pytest.approx(0.44)

    # Legacy context lacking control_set_cold_degree_hours returns None for overcooling_degree_hours
    legacy_ctx = context.drop(columns=["control_set_cold_degree_hours"])
    legacy_city = summarize_cities(legacy_ctx, predictions, request=req, values_trusted=True)[0]
    assert legacy_city.overcooling_degree_hours is None

    # CSV header preserves original 21 columns first and appends Stage 35 columns at end
    assert ATLAS_CSV_HEADER[:21] == [
        "material", "city_id", "city_name", "country", "latitude", "longitude", "source", "in_domain_share",
        "eligible_weighted_days", "annual_mean_skin_cooling_c", "skin_cooling_lower", "skin_cooling_upper",
        "adaptation_rate_percent", "adaptation_rate_lower_percent", "adaptation_rate_upper_percent",
        "skin_excess_degree_hours_avoided", "degree_hours_extrapolated", "rank",
        "annual_mean_set_cooling_c", "set_cooling_lower", "set_cooling_upper",
    ]
    assert "overcooling_degree_hours" in ATLAS_CSV_HEADER[21:]

    # compare_with_batch gates heat_load at 1.5 * 2.0 = 3.0 W/m² and reports net_comfort / overcooling
    from app.schemas.atlas import AtlasMaterialResult, AtlasQueryResponse

    mat_res = AtlasMaterialResult(label="RC", parameters={}, valid=True, cities=cities)
    q_resp = AtlasQueryResponse(
        atlas_id="a-1",
        model_id="m-1",
        target_mode="anchored_residual",
        values_trusted=True,
        accepted_uses=["prediction", "ranking", "aggregate"],
        minimum_in_domain_share=0.8,
        materials=[mat_res],
        prediction_rows=2,
        elapsed_ms=1.0,
        warnings=[],
        temporal_status="in_training",
        training_years=[2023],
    )
    assert "45.0" in atlas_query_csv(q_resp)

    phys_row = SimpleNamespace(
        city_id="london",
        status="completed",
        annual_average_skin_improvement_c=0.79,
        climate_adaptation_rate_percent=100.0,
        analytics_json={
            "heat_stress": {"skin_excess_degree_hours_avoided": 12.0},
            "two_sided_comfort": {
                "annual_mean_heat_load_reduction_w_m2": 43.5,
                "net_comfort_benefit_degree_hours": 2.8,
                "overcooling_degree_hours": 9.7,
            },
        },
    )
    cmp_res = compare_with_batch(
        mat_res,
        [phys_row],
        atlas_id="a-1",
        batch_id="b-1",
        batch_status="completed",
        minimum_share=0.8,
        cooling_threshold=0.05,
        heat_load_threshold=2.0,
    )
    by_metric = {m.metric: m for m in cmp_res.metrics}
    assert by_metric[METRIC_HEAT_LOAD].limit == pytest.approx(3.0)
    assert by_metric[METRIC_HEAT_LOAD].passed is True
    assert by_metric[METRIC_NET_COMFORT].limit is None
    assert by_metric[METRIC_OVERCOOLING].limit is None
    assert cmp_res.passed is True


@pytest.mark.unit
def test_stage35_canonical_context_resolver_and_scenario_override():
    canonical_spec = _base_spec()
    commute_person = PersonInput(activity_schedule=SCHEDULE_TEMPLATES["commute_120"].phases)
    commute_spec = _base_spec(person=commute_person, local_start_hour=8)
    canyon_spec = _base_spec(
        env=EnvironmentAssumptions(account_for_elevation_pressure=True, urban_canyon_aspect_ratio=1.0)
    )

    assert is_canonical_context(canonical_spec) is True
    assert is_canonical_context(commute_spec) is False
    assert is_canonical_context(canyon_spec) is False
    assert "Commute 120" in context_label(commute_spec)
    assert "08:00" in context_label(commute_spec)
    assert "canyon H/W=1" in context_label(canyon_spec)

    # Fake DB session where specialized models are newer than canonical model
    t0 = datetime(2026, 12, 17, 1, 0, tzinfo=timezone.utc)
    m_canon = SimpleNamespace(
        id="m-canon",
        status="completed",
        accepted=True,
        bundle_format=CURRENT_BUNDLE_FORMAT,
        model_version=MODEL_VERSION,
        spec_json=canonical_spec.model_dump(mode="json"),
        completed_at=t0,
        created_at=t0,
    )
    m_commute = SimpleNamespace(
        id="m-commute",
        status="completed",
        accepted=True,
        bundle_format=CURRENT_BUNDLE_FORMAT,
        model_version=MODEL_VERSION,
        spec_json=commute_spec.model_dump(mode="json"),
        completed_at=t0 + timedelta(hours=1),
        created_at=t0 + timedelta(hours=1),
    )

    class _FakeSession:
        def scalars(self, _stmt):
            class _Res:
                def all(self_inner):
                    return [m_commute, m_canon]

            return _Res()

    picked = resolve_model(_FakeSession(), None)  # type: ignore[arg-type]
    assert picked.id == "m-canon"

    # Physics scenario override exact parity with evaluate_material
    clear_context_cache()
    frame = _synthetic_training_frame(canonical_spec)
    tr = SurrogateTrainingCreate(
        dataset_id="ds-1",
        targets=["mean_skin_cooling_c", "mean_heat_load_reduction_w_m2"],
        feature_set="base",
        target_mode="absolute",
        regressor_type="gradient_boosting",
        max_iter=20,
    )
    outcome = train_and_validate(frame, canonical_spec, tr)
    bundle = build_bundle(
        outcome,
        spec=canonical_spec,
        training=tr,
        model_id="m-canon",
        dataset_id="ds-1",
    )

    city = get_city("dubai")
    start_dt = datetime(2023, 7, 15, 8, 0, tzinfo=timezone(timedelta(hours=4)))
    pts = [
        WeatherPoint(
            timestamp=start_dt + timedelta(hours=h),
            air_temperature_c=34.0 + 0.5 * h,
            relative_humidity_percent=45.0,
            wind_speed_m_s=1.6,
            ghi_w_m2=500.0 + 60.0 * h,
            direct_radiation_w_m2=380.0 + 40.0 * h,
            diffuse_radiation_w_m2=120.0,
            dni_w_m2=450.0,
            cloud_cover_percent=15.0,
            soil_temperature_c=37.0,
        )
        for h in range(-1, 4)
    ]
    weather = WeatherTimeSeries(
        city=city_to_response(city),
        requested_start_time=start_dt,
        requested_end_time=start_dt + timedelta(minutes=120),
        points=pts,
        source=WeatherSourceMetadata(
            provider="Open-Meteo",
            dataset="ERA5",
            model="ERA5",
            source_id="open_meteo_era5",
            label="ERA5",
            latitude=city.latitude,
            longitude=city.longitude,
            elevation_m=city.elevation_m,
            timezone=city.timezone,
            downloaded_at=start_dt,
            attribution="ERA5 reanalysis via Open-Meteo",
            from_cache=True,
            payload_sha256="sha-unit-s35",
        ),
    )
    override = SurrogateScenarioOverride(
        person=commute_person,
        local_start_hour=8,
        duration_minutes=120,
        environment_assumptions=EnvironmentAssumptions(
            account_for_elevation_pressure=True,
            urban_canyon_aspect_ratio=1.0,
        ),
    )
    req = SurrogatePredictRequest(
        model_id="m-canon",
        city_id="dubai",
        sample_date=date(2023, 7, 15),
        materials=[{"solar_reflectance": 0.90, "infrared_emissivity": 0.95}],
        mode="physics",
        scenario_override=override,
    )
    resp = predict_from_weather(
        bundle=bundle,
        model_id="m-canon",
        model_name="Canonical",
        accepted=True,
        request=req,
        weather=weather,
    )
    assert resp.scenario_overridden is True
    assert resp.predictions[0].source == "physics"

    eff_spec, _ = apply_scenario_override(canonical_spec, override)
    interp = WeatherInterpolator.from_series(weather, assumptions=eff_spec.environment_assumptions)
    ctrl = simulate_material_with_interpolator(
        eff_spec.duration_minutes,
        eff_spec.output_interval_minutes,
        interp,
        eff_spec.person,
        eff_spec.control_material,
    )
    cand_mat = eff_spec.base_material.model_copy(
        update={"solar_reflectance": 0.90, "infrared_emissivity": 0.95}
    )
    direct_metrics = evaluate_material(PreparedSample(start_dt, 1, interp, ctrl), cand_mat, eff_spec)
    for target_key in ("mean_skin_cooling_c", "mean_heat_load_reduction_w_m2"):
        assert abs(resp.predictions[0].physics[target_key] - getattr(direct_metrics, target_key)) <= 1e-9


@pytest.mark.unit
def test_stage35_compatible_endpoint_and_multi_variant_warm_start():
    open_spec = _base_spec()
    commute_person = PersonInput(activity_schedule=SCHEDULE_TEMPLATES["commute_120"].phases)
    commute_spec = _base_spec(person=commute_person, local_start_hour=8)
    canyon_spec = _base_spec(
        env=EnvironmentAssumptions(account_for_elevation_pressure=True, urban_canyon_aspect_ratio=1.0)
    )

    tr = SurrogateTrainingCreate(
        dataset_id="ds-1",
        targets=["mean_skin_cooling_c", "mean_heat_load_reduction_w_m2"],
        feature_set="base",
        target_mode="absolute",
        regressor_type="gradient_boosting",
        max_iter=20,
    )
    open_bundle = build_bundle(
        train_and_validate(_synthetic_training_frame(open_spec), open_spec, tr),
        spec=open_spec,
        training=tr,
        model_id="m-open",
        dataset_id="ds-open",
    )
    canyon_bundle = build_bundle(
        train_and_validate(_synthetic_training_frame(canyon_spec), canyon_spec, tr),
        spec=canyon_spec,
        training=tr,
        model_id="m-canyon",
        dataset_id="ds-canyon",
    )

    now = datetime(2026, 12, 17, 2, 0, tzinfo=timezone.utc)

    def _fake_model(mid: str, name: str, sp: SurrogateDatasetCreate):
        return SimpleNamespace(
            id=mid,
            name=name,
            dataset_id="ds",
            status="completed",
            accepted=True,
            accepted_uses=["prediction", "ranking", "aggregate"],
            targets_json=["mean_skin_cooling_c", "mean_heat_load_reduction_w_m2"],
            model_version=MODEL_VERSION,
            parameter_fingerprint=current_fingerprint(sp),
            context_sha256=context_sha256(sp),
            bundle_format=CURRENT_BUNDLE_FORMAT,
            training_spec_json=tr.model_dump(mode="json"),
            spec_json=sp.model_dump(mode="json"),
            report_json=None,
            error_message=None,
            created_at=now,
            updated_at=now,
            completed_at=now,
        )

    fake_rows = [
        _fake_model("m-open", "Open Model", open_spec),
        _fake_model("m-commute", "Commute Model", commute_spec),
        _fake_model("m-canyon", "Canyon Model", canyon_spec),
    ]

    class _CompatSession:
        def scalars(self, _stmt):
            class _R:
                def all(self_inner):
                    return fake_rows

            return _R()

    app.dependency_overrides[get_db] = lambda: _CompatSession()
    try:
        client = TestClient(app)
        commute_opt = OptimizationCreate(
            city_id="guangzhou",
            year=2023,
            months=[8],
            local_start_hour=8,
            duration_minutes=120,
            output_interval_minutes=10,
            person=commute_person,
            control_material=open_spec.control_material,
            base_material=open_spec.base_material,
            environment_assumptions=open_spec.environment_assumptions,
            variables=open_spec.variables,
            objective=OptimizationObjective(metric="mean_skin_cooling_c", sense="maximize"),
        )
        res = client.post("/api/v1/surrogate/models/compatible", json=commute_opt.model_dump(mode="json"))
        assert res.status_code == 200
        items = res.json()
        compat_ids = [item["model_id"] for item in items if item["compatible"]]
        assert compat_ids == ["m-commute"]

        # Predict endpoint rejects scenario_override with mode != physics via HTTP 422
        bad_pred = client.post(
            "/api/v1/surrogate/predict",
            json={
                "city_id": "dubai",
                "sample_date": "2023-07-15",
                "materials": [{"solar_reflectance": 0.8}],
                "mode": "surrogate",
                "scenario_override": {"local_start_hour": 8},
            },
        )
        assert bad_pred.status_code == 422
    finally:
        app.dependency_overrides.pop(get_db, None)

    # Validation rules for variant_surrogate_model_ids
    v_open = AssumptionVariant(key="open", label="Open site")
    v_canyon = AssumptionVariant(
        key="canyon-hw1",
        label="Urban canyon H/W=1",
        environment_overrides={"urban_canyon_aspect_ratio": 1.0},
    )
    with pytest.raises(ValueError, match="requires assumption_variants"):
        OptimizationCreate(
            person=open_spec.person,
            control_material=open_spec.control_material,
            base_material=open_spec.base_material,
            variables=open_spec.variables,
            variant_surrogate_model_ids={"open": "m-open"},
        )
    with pytest.raises(ValueError, match="variant_surrogate_model_ids"):
        OptimizationCreate(
            person=open_spec.person,
            control_material=open_spec.control_material,
            base_material=open_spec.base_material,
            variables=open_spec.variables,
            assumption_variants=[v_open, v_canyon],
            initialization="surrogate",
            variant_surrogate_model_ids={"open": "m-open"},
        )

    robust_opt = OptimizationCreate(
        city_id="guangzhou",
        year=2023,
        months=[8],
        local_start_hour=12,
        duration_minutes=120,
        output_interval_minutes=10,
        person=open_spec.person,
        control_material=open_spec.control_material,
        base_material=open_spec.base_material,
        environment_assumptions=open_spec.environment_assumptions,
        variables=open_spec.variables,
        objective=OptimizationObjective(metric="mean_skin_cooling_c", sense="maximize"),
        assumption_variants=[v_open, v_canyon],
        assumption_aggregation="worst_case",
        initialization="surrogate",
        surrogate_candidate_count=64,
        variant_surrogate_model_ids={"open": "m-open", "canyon-hw1": "m-canyon"},
    )

    rel = np.array([0.0, 3600.0, 7200.0], dtype=float)
    interp_open = WeatherInterpolator(
        relative_seconds=rel,
        temperatures=np.full(3, 34.0),
        humidities=np.full(3, 45.0),
        wind_speeds=np.full(3, 1.8),
        ghi_values=np.full(3, 620.0),
        assumptions=open_spec.environment_assumptions,
        dni_values=np.full(3, 500.0),
        dhi_values=np.full(3, 120.0),
        cloud_values=np.full(3, 15.0),
        soil_values=np.full(3, 36.0),
        elevation_m=50.0,
    )
    interp_canyon = WeatherInterpolator(
        relative_seconds=rel,
        temperatures=np.full(3, 34.0),
        humidities=np.full(3, 45.0),
        wind_speeds=np.full(3, 1.8),
        ghi_values=np.full(3, 620.0),
        assumptions=canyon_spec.environment_assumptions,
        dni_values=np.full(3, 500.0),
        dhi_values=np.full(3, 120.0),
        cloud_values=np.full(3, 15.0),
        soil_values=np.full(3, 36.0),
        elevation_m=50.0,
    )
    ctrl_open = simulate_material_with_interpolator(
        120, 10, interp_open, open_spec.person, open_spec.control_material
    )
    ctrl_canyon = simulate_material_with_interpolator(
        120, 10, interp_canyon, canyon_spec.person, canyon_spec.control_material
    )
    samples = [
        PreparedSample(datetime(2023, 8, 15, 12), 10, interp_open, ctrl_open, city_id="guangzhou", variant_key="open"),
        PreparedSample(
            datetime(2023, 8, 15, 12),
            10,
            interp_canyon,
            ctrl_canyon,
            city_id="guangzhou",
            variant_key="canyon-hw1",
        ),
    ]
    evaluator = MaterialEvaluator(robust_opt, samples)
    warm = build_variant_warm_start(
        robust_opt,
        evaluator,
        samples,
        {"open": ("m-open", open_bundle), "canyon-hw1": ("m-canyon", canyon_bundle)},
    )
    assert warm.report["strategy"] == "surrogate"
    assert warm.population is not None
    assert warm.report["per_variant"]["open"]["in_domain_samples"] == 1
    assert warm.report["per_variant"]["canyon-hw1"]["in_domain_samples"] == 1


@pytest.mark.unit
def test_stage35_dataset_io_short_atomic_temp_path_for_grid_sites(tmp_path):
    from app.services.surrogate.dataset_io import _temporary, write_frame

    long_target = tmp_path / "anchors-grid_s035p00_w065p00_z4512-2023-12.parquet"
    temp = _temporary(long_target)
    assert len(temp.name) <= 20
    assert temp.parent == long_target.parent
    sha = write_frame(pd.DataFrame({"a": [1.0, 2.0]}), long_target)
    assert len(sha) == 64
    assert long_target.exists()
    assert not list(tmp_path.glob(".t-*.tmp"))


@pytest.mark.unit
def test_stage35_subarctic_era5_environment_bounds_and_ode():
    from app.services.environment_model import derive_environment
    from app.services.two_node import simulate_material

    assumptions = EnvironmentAssumptions(account_for_elevation_pressure=True)
    env = derive_environment(
        air_temperature_c=-57.7,
        relative_humidity_percent=65.0,
        wind_speed_m_s=1.2,
        ghi_w_m2=0.0,
        assumptions=assumptions,
        direct_normal_irradiance_w_m2=0.0,
        diffuse_horizontal_irradiance_w_m2=0.0,
        cloud_cover_percent=0.0,
        soil_temperature_c=-32.0,
        elevation_m=320.0,
    )
    assert env.air_temperature_c == pytest.approx(-57.7)
    assert env.sky_temperature_c is not None and env.sky_temperature_c < -100.0
    res = simulate_material(
        60,
        10,
        env,
        PersonInput(met=2.4),
        MaterialInput(name="Subarctic test shirt", clothing_insulation_clo=0.9),
    )
    assert len(res.time_series) == 7
    assert np.isfinite(res.final_core_temperature_c)
    assert np.isfinite(res.final_skin_temperature_c)


@pytest.mark.unit
def test_stage35_anchor_boundary_projector_exact_zero_residual_and_joblib(tmp_path):
    import joblib
    from app.services.surrogate.anchors import anchor_material, base_parameters
    from app.services.surrogate.features import DERIVED_FEATURES, derived_features, material_quantities
    from app.services.surrogate.training import (
        ANCHORED,
        MlpEnsembleEstimator,
        build_anchor_projector,
        feature_columns_for,
    )
    from sklearn.neural_network import MLPRegressor
    from sklearn.preprocessing import StandardScaler

    spec = _base_spec()
    cols = feature_columns_for(spec, "regime_informed", ANCHORED, ["mean_skin_cooling_c"])
    proj = build_anchor_projector(spec, cols, "regime_informed", ANCHORED, sigma=0.52)
    assert proj is not None and proj.has_derived is True

    rng = np.random.default_rng(35)
    raw = rng.uniform(0.2, 0.8, size=(12, len(cols)))
    col_idx = {c: i for i, c in enumerate(cols)}
    raw[:, col_idx["air_temperature_mean_c"]] = 32.0
    raw[:, col_idx["sky_temperature_mean_c"]] = 18.0
    raw[:, col_idx["surround_temperature_mean_c"]] = 40.0
    raw[:, col_idx["ghi_mean_w_m2"]] = 700.0
    raw[:, col_idx["dni_mean_w_m2"]] = 550.0
    raw[:, col_idx["dhi_mean_w_m2"]] = 150.0

    xa, weights = proj.project(raw)
    anc_p = base_parameters(spec)
    anc_q = material_quantities(anchor_material(spec))
    df_expected = pd.DataFrame({c: xa[:, col_idx[c]] for c in cols if c not in DERIVED_FEATURES})
    for k, val in anc_q.items():
        df_expected[k] = float(val)
    der_expected = derived_features(
        df_expected, person=spec.person, assumptions=spec.environment_assumptions
    )
    for c in DERIVED_FEATURES:
        np.testing.assert_allclose(xa[:, col_idx[c]], der_expected[c].to_numpy(dtype=float), rtol=1e-12)

    # At m == m_anchor, weight == 1.0 and MlpEnsembleEstimator.raw_bounds returns identically 0.0
    from app.services.surrogate.training import _fit_mlp_ensemble_core

    y_dummy = rng.normal(0.5, 0.2, size=12)
    est = _fit_mlp_ensemble_core(
        raw,
        y_dummy,
        SurrogateTrainingCreate(
            dataset_id="ds",
            regressor_type="mlp_ensemble",
            mlp_hidden_layers=[8],
            mlp_ensemble_size=3,
            max_iter=50,
        ),
        anchor_projector=proj,
    )
    pkl_path = tmp_path / "est.joblib"
    joblib.dump(est, pkl_path)
    loaded = joblib.load(pkl_path)
    pt_anc, lo_anc, hi_anc = loaded.raw_bounds(xa)
    np.testing.assert_allclose(pt_anc, 0.0, atol=1e-12)
    np.testing.assert_allclose(lo_anc, 0.0, atol=1e-12)
    np.testing.assert_allclose(hi_anc, 0.0, atol=1e-12)
    assert np.all((weights > 0.0) & (weights <= 1.0))

```

### File: `backend/tests/test_stage36_closure.py`
```python
"""Stage 36 (ADR 0036) unit and closure tests covering G4, G5, G6, and G7."""

from __future__ import annotations

from datetime import datetime, timedelta, timezone
import hashlib
import io
import json
from pathlib import Path
from types import SimpleNamespace
from zoneinfo import ZoneInfo

import pandas as pd
import pytest

from app.core.cities import get_city
from app.schemas.activity import ActivityPhase
from app.schemas.atlas import MAX_GRID_POINTS, AtlasCreate, AtlasGridSpec
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.global_batch import GlobalBatchCreate
from app.schemas.global_batch_diurnal import (
    DIURNAL_METRIC_KEYS,
    GlobalBatchDiurnalCreate,
)
from app.schemas.optimization import DecisionVariable, OptimizationCreate
from app.schemas.provenance import MATERIAL_PHYSICAL_FIELD_ORDER
from app.schemas.simulation import (
    EnvironmentInput,
    GaggeBenchmarkRequest,
    MaterialInput,
    PersonInput,
)
from app.schemas.surrogate import SurrogateDatasetCreate
from app.schemas.weather import WeatherPoint, WeatherSourceMetadata, WeatherTimeSeries
from app.services.batch_comparison import request_differences
from app.services.checkpoints import request_sha256
from app.services.environment_model import weather_request_options
from app.services.global_batch_diurnal import (
    build_diurnal_detail,
    build_diurnal_geojson,
    compute_diurnal_metric_profile,
    export_diurnal_csv,
    export_diurnal_json,
    summarize_diurnal_item,
)
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS
from app.services.reproducibility import canonical_json, parameter_fingerprint
from app.services.two_node import (
    MODEL_VERSION,
    clothing_heat_capacity_from_fabric,
    simulate_material,
)
from app.services.uv_exposure import (
    classify_upf,
    compute_uv_exposure,
    instantaneous_uv_index,
)
from app.services.weather import city_to_response, slice_weather_time_series
from app.services.weather_prefetch import export_weather_history_parquet
from app.services.weather_quality import (
    WeatherGapInWindowError,
    ensure_window_covered,
    fill_short_gaps,
    normalize_timeline,
)

BASELINE_PATH = (
    Path(__file__).resolve().parent.parent
    / "docs"
    / "acceptance"
    / "stage-32"
    / "baseline-trajectories.json"
)


def _preset_material(index: int = 0) -> MaterialInput:
    p = LITERATURE_MATERIAL_PRESETS[index]
    v = p.initial_version
    return MaterialInput(
        name=p.name,
        clothing_insulation_clo=v.clothing_insulation_clo,
        evaporative_resistance_m2pa_w=v.evaporative_resistance_m2pa_w,
        clothing_area_factor=v.clothing_area_factor,
        solar_reflectance=v.solar_reflectance,
        solar_transmittance=v.solar_transmittance,
        infrared_emissivity=v.infrared_emissivity,
        infrared_emissivity_window=v.infrared_emissivity_window,
        infrared_emissivity_ground_facing=v.infrared_emissivity_ground_facing,
        infrared_transmittance=v.infrared_transmittance,
        projected_solar_area_factor=v.projected_solar_area_factor,
    )


@pytest.mark.unit
def test_stage36_default_schema_hashes_and_provenance_invariance():
    assert MODEL_VERSION == "0.11.0"
    assert "clothing_heat_capacity_j_m2k" not in MATERIAL_PHYSICAL_FIELD_ORDER
    assert "ultraviolet_transmittance" not in MATERIAL_PHYSICAL_FIELD_ORDER

    baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    mat = _preset_material(0)
    mat_dump = mat.model_dump(mode="json")
    assert "clothing_heat_capacity_j_m2k" not in mat_dump
    assert "ultraviolet_transmittance" not in mat_dump

    env_default = EnvironmentAssumptions()
    env_dump = env_default.model_dump(mode="json")
    assert "weather_gap_fill_hours" not in env_dump
    assert weather_request_options(env_default) == {
        "extra_variables": ("cloud_cover", "soil_temperature_0_to_7cm")
    }

    batch_req = GlobalBatchCreate(
        city_ids=["dubai"],
        person=PersonInput(),
        control_material=mat,
        rc_material=mat,
    )
    batch_dump = batch_req.model_dump(mode="json")
    assert "diurnal_group_id" not in batch_dump
    assert (
        hashlib.sha256(canonical_json(batch_dump).encode("utf-8")).hexdigest()
        == baseline["default_schema_sha256"]["GlobalBatchCreate"]
    )

    vars_2d = [
        DecisionVariable(name="solar_reflectance", lower=0.1, upper=0.95),
        DecisionVariable(name="infrared_emissivity", lower=0.1, upper=0.98),
    ]
    opt_dump = OptimizationCreate(
        person=PersonInput(),
        control_material=mat,
        base_material=mat,
        variables=vars_2d,
    ).model_dump(mode="json")
    ds_dump = SurrogateDatasetCreate(
        city_ids=["dubai"],
        person=PersonInput(),
        control_material=mat,
        base_material=mat,
        variables=vars_2d,
    ).model_dump(mode="json")
    assert (
        hashlib.sha256(canonical_json(opt_dump).encode("utf-8")).hexdigest()
        == baseline["default_schema_sha256"]["OptimizationCreate"]
    )
    assert (
        hashlib.sha256(canonical_json(ds_dump).encode("utf-8")).hexdigest()
        == baseline["default_schema_sha256"]["SurrogateDatasetCreate"]
    )

    # diurnal_group_id must not change request_sha256 or batch comparison diffs
    with_diurnal = batch_req.model_copy(update={"diurnal_group_id": "dg-123"})
    assert request_sha256(batch_req) == request_sha256(with_diurnal)
    b1 = SimpleNamespace(request_json=batch_req.model_dump(mode="json"))
    b2 = SimpleNamespace(request_json=with_diurnal.model_dump(mode="json"))
    assert request_differences([b1, b2]) == []


@pytest.mark.unit
def test_diurnal_schema_validation_profile_aggregation_and_exports():
    mat = _preset_material(0)
    base = GlobalBatchCreate(
        name="Summer diurnal test",
        city_ids=["dubai", "guangzhou"],
        year=2023,
        start_month=7,
        end_month=8,
        person=PersonInput(),
        control_material=mat,
        rc_material=mat,
    )
    req = GlobalBatchDiurnalCreate(
        name="Summer diurnal test",
        base=base,
        start_hours=[16, 8, 20, 12],
    )
    assert req.start_hours == [8, 12, 16, 20]

    with pytest.raises(ValueError, match="duplicate"):
        GlobalBatchDiurnalCreate(base=base, start_hours=[8, 12, 8])
    with pytest.raises(ValueError, match="between 0 and 23"):
        GlobalBatchDiurnalCreate(base=base, start_hours=[8, 24])

    # Maximize metric vs minimize metric (overcooling_degree_hours)
    prof_benefit = compute_diurnal_metric_profile(
        "net_comfort_benefit_degree_hours",
        {8: 10.0, 12: 24.0, 16: 18.0, 20: 4.0},
        [8, 12, 16, 20],
    )
    assert prof_benefit.window_mean == pytest.approx(14.0)
    assert prof_benefit.spread == pytest.approx(20.0)
    assert prof_benefit.best_hour == 12
    assert prof_benefit.worst_hour == 20

    prof_overcool = compute_diurnal_metric_profile(
        "overcooling_degree_hours",
        {8: 1.5, 12: 0.0, 16: 0.2, 20: 6.3},
        [8, 12, 16, 20],
    )
    assert prof_overcool.best_hour == 12
    assert prof_overcool.worst_hour == 20
    assert prof_overcool.spread == pytest.approx(6.3)

    now = datetime(2026, 12, 18, 8, 0, tzinfo=timezone.utc)
    fake_batches = []
    for hr, skin_val, benefit_val, overcool_val, hlr_val in [
        (8, 0.45, 12.0, 1.0, 42.0),
        (12, 0.92, 28.0, 0.0, 95.0),
        (16, 0.68, 19.0, 0.2, 68.0),
        (20, 0.18, 5.0, 3.5, 12.0),
    ]:
        cr = SimpleNamespace(
            city_id="guangzhou",
            city_name="Guangzhou",
            country="China",
            latitude=23.13,
            longitude=113.26,
            status="completed",
            annual_average_skin_improvement_c=skin_val,
            climate_adaptation_rate_percent=100.0,
            analytics_json={
                "annual_average_set_improvement_c": skin_val * 2.0,
                "heat_stress": {"skin_excess_degree_hours_avoided": skin_val * 10.0},
                "two_sided_comfort": {
                    "net_comfort_benefit_degree_hours": benefit_val,
                    "overcooling_degree_hours": overcool_val,
                    "annual_mean_heat_load_reduction_w_m2": hlr_val,
                },
            },
        )
        fake_batches.append(
            SimpleNamespace(
                id=f"batch-{hr}",
                status="completed",
                progress=100,
                completed_city_count=1,
                total_city_count=1,
                created_at=now,
                completed_at=now,
                request_json={
                    "name": f"Summer diurnal test [{hr:02d}:00]",
                    "year": 2023,
                    "duration_minutes": 120,
                    "local_start_hour": hr,
                    "diurnal_group_id": "dg-test",
                },
                city_results=[cr],
            )
        )

    summary_item = summarize_diurnal_item("dg-test", fake_batches)
    assert summary_item.name == "Summer diurnal test"
    assert summary_item.start_hours == [8, 12, 16, 20]
    assert summary_item.completed_batch_count == 4

    detail = build_diurnal_detail("dg-test", fake_batches)
    assert detail.status == "completed"
    assert len(detail.cities) == 1
    gz = detail.cities[0]
    assert set(gz.metrics.keys()) == set(DIURNAL_METRIC_KEYS)
    assert gz.metrics["annual_average_skin_improvement_c"].best_hour == 12
    assert gz.metrics["annual_mean_heat_load_reduction_w_m2"].maximum == pytest.approx(95.0)

    geo = build_diurnal_geojson(detail)
    assert geo["type"] == "FeatureCollection"
    assert geo["features"][0]["properties"]["net_comfort_benefit_degree_hours"] == pytest.approx(16.0)
    csv_text = export_diurnal_csv(detail)
    assert "value_0800" in csv_text and "value_2000" in csv_text
    parsed_json = json.loads(export_diurnal_json(detail))
    assert parsed_json["diurnal_group_id"] == "dg-test"


@pytest.mark.unit
def test_respiratory_water_loss_and_clothing_heat_capacity_3rd_ode_node():
    c_cl = clothing_heat_capacity_from_fabric(200.0, 1350.0, area_factor=1.15)
    assert c_cl == pytest.approx(310.5)

    dry_env = EnvironmentInput(
        air_temperature_c=28.0,
        mean_radiant_temperature_c=30.0,
        sky_temperature_c=12.0,
        relative_humidity_percent=20.0,
        wind_speed_m_s=1.2,
        solar_radiation_w_m2=400.0,
    )
    humid_env = dry_env.model_copy(update={"relative_humidity_percent": 85.0})
    mat_base = _preset_material(0)

    res_low_met = simulate_material(120, 5, dry_env, PersonInput(met=1.2), mat_base)
    res_high_met = simulate_material(120, 5, dry_env, PersonInput(met=3.2), mat_base)
    res_humid = simulate_material(120, 5, humid_env, PersonInput(met=3.2), mat_base)

    assert res_low_met.water_balance is not None
    assert res_high_met.water_balance is not None
    assert res_humid.water_balance is not None
    resp_low = res_low_met.water_balance.respiratory_water_loss_g or 0.0
    resp_high = res_high_met.water_balance.respiratory_water_loss_g or 0.0
    resp_humid = res_humid.water_balance.respiratory_water_loss_g or 0.0
    assert resp_low > 0.0
    assert resp_high > resp_low
    assert resp_high > resp_humid
    assert res_high_met.water_balance.total_water_loss_g == pytest.approx(
        res_high_met.water_balance.total_sweat_loss_g + resp_high, abs=1e-3
    )

    # C_cl = 0.0 produces bit-identical trajectory to C_cl = None
    mat_zero = mat_base.model_copy(update={"clothing_heat_capacity_j_m2k": 0.0})
    res_zero = simulate_material(120, 5, dry_env, PersonInput(met=2.0), mat_zero)
    res_none = simulate_material(120, 5, dry_env, PersonInput(met=2.0), mat_base)
    assert [p.skin_temperature_c for p in res_zero.time_series] == [
        p.skin_temperature_c for p in res_none.time_series
    ]
    assert res_none.clothing is not None and res_none.clothing.clothing_heat_capacity_j_m2k is None

    # Step-change schedule (indoor -> intense sun): C_cl > 0 damps T_cl jump and conserves energy (< 0.1%)
    sunny_env = EnvironmentInput(
        air_temperature_c=36.0,
        mean_radiant_temperature_c=48.0,
        sky_temperature_c=18.0,
        relative_humidity_percent=35.0,
        wind_speed_m_s=1.0,
        solar_radiation_w_m2=950.0,
        direct_normal_irradiance_w_m2=800.0,
        diffuse_horizontal_irradiance_w_m2=150.0,
    )
    step_person = PersonInput(
        activity_schedule=[
            ActivityPhase(
                label="Indoor pre-conditioning",
                duration_minutes=10,
                met=1.2,
                exposure="indoor",
                indoor_air_temperature_c=24.0,
                indoor_relative_humidity_percent=50.0,
            ),
            ActivityPhase(
                label="Sudden outdoor sun",
                duration_minutes=20,
                met=2.4,
                exposure="sun",
            ),
        ]
    )
    mat_heavy = mat_base.model_copy(update={"clothing_heat_capacity_j_m2k": 2500.0})
    r_massless = simulate_material(30, 1, sunny_env, step_person, mat_base)
    r_heavy = simulate_material(30, 1, sunny_env, step_person, mat_heavy)

    # At minute 11 (1 min after stepping into 950 W/m2 sun), thermal mass damps the surface spike
    tcl_11_massless = r_massless.time_series[11].clothing_surface_temperature_c or 0.0
    tcl_11_heavy = r_heavy.time_series[11].clothing_surface_temperature_c or 0.0
    assert tcl_11_heavy < tcl_11_massless - 1.0
    assert r_heavy.diagnostics.normalized_residual_percent < 0.1
    assert r_heavy.clothing is not None
    assert r_heavy.clothing.clothing_heat_capacity_j_m2k == pytest.approx(2500.0)

    # Constant-activity 3-state run also conserves energy (< 0.1%)
    r_const_heavy = simulate_material(60, 2, sunny_env, PersonInput(met=2.4), mat_heavy)
    assert r_const_heavy.diagnostics.normalized_residual_percent < 0.1

    # Gagge benchmark rejects clothing_heat_capacity_j_m2k > 0
    with pytest.raises(ValueError, match="clothing_heat_capacity_j_m2k"):
        GaggeBenchmarkRequest(
            duration_minutes=60,
            environment=dry_env,
            person=PersonInput(met=1.2),
            material=mat_heavy,
        )


@pytest.mark.unit
def test_uv_exposure_altitude_upf_and_nighttime_zero():
    uvi_sea = instantaneous_uv_index(solar_altitude_deg_value=75.0, ghi_w_m2=950.0, elevation_m=0.0)
    uvi_lhasa = instantaneous_uv_index(solar_altitude_deg_value=75.0, ghi_w_m2=950.0, elevation_m=3650.0)
    assert uvi_lhasa > uvi_sea * 1.20
    assert instantaneous_uv_index(solar_altitude_deg_value=-5.0, ghi_w_m2=0.0, elevation_m=3650.0) == 0.0
    assert classify_upf(50.0) == "excellent"
    assert classify_upf(30.0) == "very_good"
    assert classify_upf(18.0) == "good"
    assert classify_upf(8.0) == "low"

    lhasa = get_city("lhasa")
    tz = ZoneInfo(lhasa.timezone)
    t0 = datetime(2023, 7, 15, 13, 0, tzinfo=tz)
    pts = [
        WeatherPoint(
            timestamp=t0 + timedelta(hours=h),
            air_temperature_c=22.0,
            relative_humidity_percent=40.0,
            wind_speed_m_s=2.0,
            ghi_w_m2=1020.0,
            direct_radiation_w_m2=860.0,
            diffuse_radiation_w_m2=160.0,
            dni_w_m2=940.0,
            cloud_cover_percent=10.0,
            soil_temperature_c=24.0,
        )
        for h in (-1, 0, 1, 2, 3)
    ]
    series = WeatherTimeSeries(
        city=city_to_response(lhasa),
        requested_start_time=t0,
        requested_end_time=t0 + timedelta(hours=2),
        points=pts,
        source=WeatherSourceMetadata(
            provider="Open-Meteo",
            dataset="ERA5",
            model="era5",
            latitude=lhasa.latitude,
            longitude=lhasa.longitude,
            elevation_m=lhasa.elevation_m,
            timezone=lhasa.timezone,
            downloaded_at=datetime.now(timezone.utc),
            from_cache=True,
            attribution="ERA5",
        ),
    )
    porous_ctrl = MaterialInput(
        name="High-UV-transmittance mesh",
        solar_reflectance=0.50,
        solar_transmittance=0.12,
        ultraviolet_transmittance=0.10,
        infrared_emissivity=0.90,
    )
    tio2_rc = MaterialInput(
        name="TiO2 UV-blocking metafabric",
        solar_reflectance=0.92,
        solar_transmittance=0.02,
        ultraviolet_transmittance=0.005,
        infrared_emissivity=0.95,
    )
    uv = compute_uv_exposure(
        weather=series,
        duration_minutes=120,
        control_material=porous_ctrl,
        rc_material=tio2_rc,
    )
    assert uv.peak_uv_index > 10.0
    assert uv.ambient_uv_dose_sed > 5.0
    assert uv.control.effective_upf == pytest.approx(10.0)
    assert uv.control.protection_category == "low"
    assert uv.radiative_cooling.effective_upf == pytest.approx(50.0)
    assert uv.radiative_cooling.protection_category == "excellent"
    assert uv.skin_uv_dose_reduction_sed > 0.0


@pytest.mark.unit
def test_short_gap_weather_interpolation_parquet_export_and_600_grid_limit(tmp_path):
    assert MAX_GRID_POINTS == 600
    # 510 grid cells (> 400 old limit, <= 600 new limit) accepted when grid is present
    grid_spec = AtlasGridSpec(
        min_latitude=-50.0,
        max_latitude=60.0,
        min_longitude=-30.0,
        max_longitude=150.0,
        resolution_deg=5.0,
    )
    ids_510 = [f"grid_cell_{i}" for i in range(510)]
    atlas_req = AtlasCreate(model_id="m-1", grid=grid_spec, city_ids=ids_510)
    assert len(atlas_req.city_ids or []) == 510
    with pytest.raises(ValueError, match="1-600"):
        AtlasCreate(model_id="m-1", grid=grid_spec, city_ids=[f"grid_cell_{i}" for i in range(601)])

    dubai = get_city("dubai")
    tz = ZoneInfo(dubai.timezone)
    base_t = datetime(2023, 7, 15, 10, 0, tzinfo=tz)

    def _pt(hour_offset: int, temp: float) -> WeatherPoint:
        return WeatherPoint(
            timestamp=base_t + timedelta(hours=hour_offset),
            air_temperature_c=temp,
            relative_humidity_percent=35.0,
            wind_speed_m_s=2.0,
            ghi_w_m2=700.0,
            direct_radiation_w_m2=550.0,
            diffuse_radiation_w_m2=150.0,
            dni_w_m2=800.0,
            cloud_cover_percent=5.0,
            soil_temperature_c=temp + 4.0,
        )

    # 2-hour missing gap (hours 1 and 2 omitted between 0 and 3)
    pts_2h_gap = [_pt(0, 36.0), _pt(3, 42.0), _pt(4, 43.0), _pt(5, 42.5)]
    cleaned, rep = normalize_timeline(pts_2h_gap, expected_step_seconds=3600)
    assert len(rep.gaps) == 1 and rep.gaps[0].missing_steps == 2

    # Strict default rejects the 2-hour gap
    with pytest.raises(WeatherGapInWindowError):
        ensure_window_covered(
            cleaned,
            window_start=base_t + timedelta(hours=1),
            window_end=base_t + timedelta(hours=3),
        )

    # Opt-in max_missing_steps=3 fills hours 1 (38.0 C) and 2 (40.0 C) and records audit note
    filled, rep_filled = fill_short_gaps(cleaned, rep, max_missing_steps=3)
    assert len(filled) == 6
    assert len(rep_filled.gaps) == 0
    assert any("linearly interpolated 2 missing point(s)" in n for n in rep_filled.notes)
    assert filled[1].air_temperature_c == pytest.approx(38.0)
    assert filled[2].air_temperature_c == pytest.approx(40.0)
    assert filled[1].soil_temperature_c == pytest.approx(42.0)
    ensure_window_covered(
        filled,
        window_start=base_t + timedelta(hours=1),
        window_end=base_t + timedelta(hours=3),
    )

    # 4-hour missing gap (hours 1, 2, 3, 4 omitted between 0 and 5) is NOT filled even at max_missing_steps=3
    pts_4h_gap = [_pt(0, 36.0), _pt(5, 41.0), _pt(6, 40.0)]
    cleaned_4h, rep_4h = normalize_timeline(pts_4h_gap, expected_step_seconds=3600)
    filled_4h, rep_4h_after = fill_short_gaps(cleaned_4h, rep_4h, max_missing_steps=3)
    assert len(filled_4h) == len(cleaned_4h)
    assert len(rep_4h_after.gaps) == 1 and rep_4h_after.gaps[0].missing_steps == 4
    with pytest.raises(WeatherGapInWindowError):
        ensure_window_covered(
            filled_4h,
            window_start=base_t + timedelta(hours=1),
            window_end=base_t + timedelta(hours=3),
        )

    # slice_weather_time_series honors max_gap_fill_steps
    raw_series = WeatherTimeSeries(
        city=city_to_response(dubai),
        requested_start_time=base_t,
        requested_end_time=base_t + timedelta(hours=5),
        points=cleaned,
        source=WeatherSourceMetadata(
            provider="Open-Meteo",
            dataset="ERA5",
            model="era5",
            latitude=dubai.latitude,
            longitude=dubai.longitude,
            elevation_m=dubai.elevation_m,
            timezone=dubai.timezone,
            downloaded_at=datetime.now(timezone.utc),
            from_cache=True,
            attribution="ERA5",
            payload_sha256="abc123sha",
            quality=rep,
        ),
    )
    sliced_ok = slice_weather_time_series(
        weather=raw_series,
        start_time_local=base_t + timedelta(hours=1),
        duration_minutes=120,
        padding_hours=1,
        max_gap_fill_steps=3,
    )
    assert len(sliced_ok.points) == 5

    # Parquet export round-trip parity
    parquet_bytes = export_weather_history_parquet(sliced_ok)
    df = pd.read_parquet(io.BytesIO(parquet_bytes))
    assert len(df) == len(sliced_ok.points)
    assert list(df["city_id"].unique()) == ["dubai"]
    assert list(df["payload_sha256"].unique()) == ["abc123sha"]
    assert df["air_temperature_c"].iloc[1] == pytest.approx(38.0)

    # parameter_fingerprint changes only when weather_gap_fill_hours > 0
    fp_default = parameter_fingerprint(EnvironmentAssumptions())
    fp_zero = parameter_fingerprint(EnvironmentAssumptions(weather_gap_fill_hours=0))
    fp_two = parameter_fingerprint(EnvironmentAssumptions(weather_gap_fill_hours=2))
    assert fp_default == fp_zero
    assert fp_two != fp_default

```

### File: `backend/tests/test_stage37_closure.py`
```python
"""Stage 37 (ADR 0037) unit and integration closure tests:
- Optional shared API_ACCESS_TOKEN middleware (REST, SSE/export query param, health/OPTIONS exemptions, CORS header preservation)
- Non-destructive stale cancellation recovery (dry_run, live-lease skip, legal state transitions, zero deletions)
- Consolidated English final report, figures, link integrity, Docker compose files, and v0.5.0 release version
"""

from __future__ import annotations

from datetime import timedelta
from pathlib import Path
import re
from uuid import uuid4

from fastapi.testclient import TestClient
import pytest
import yaml

from app.api.ops import recover_stale_cancellations
from app.core.config import get_settings
from app.core.time import utc_now
from app.db.session import SessionLocal
from app.main import app
from app.models.global_batch import GlobalBatchJob, GlobalCityResult
from app.services.two_node import MODEL_VERSION


BACKEND_ROOT = Path(__file__).resolve().parents[1]
PLATFORM_ROOT = BACKEND_ROOT.parent
REPO_ROOT = PLATFORM_ROOT.parent


@pytest.mark.unit
def test_release_version_and_physics_invariance() -> None:
    assert app.version == "0.5.0"
    assert MODEL_VERSION == "0.11.0"


@pytest.mark.unit
def test_optional_api_access_token_matrix(monkeypatch: pytest.MonkeyPatch) -> None:
    settings = get_settings()
    client = TestClient(app)

    # 1. Default (unset) -> all endpoints accessible without credentials
    monkeypatch.setattr(settings, "api_access_token", None)
    r_open = client.get("/api/v1/model/metadata")
    assert r_open.status_code == 200

    # 2. Configured secret -> protected endpoints reject unauthenticated or wrong token
    secret = "stage37-test-secret-token"
    monkeypatch.setattr(settings, "api_access_token", secret)

    # Health check and OPTIONS preflight remain open
    r_health = client.get("/api/v1/health")
    assert r_health.status_code == 200
    assert r_health.json()["version"] == "0.5.0"

    r_preflight = client.options(
        "/api/v1/model/metadata",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "GET",
            "Access-Control-Request-Headers": "Authorization,X-API-Token",
        },
    )
    assert r_preflight.status_code == 200

    # Unauthenticated REST call -> 401 with CORS header still attached
    r_unauth = client.get(
        "/api/v1/model/metadata",
        headers={"Origin": "http://localhost:3000"},
    )
    assert r_unauth.status_code == 401
    assert r_unauth.json()["detail"]["code"] == "API_TOKEN_REQUIRED"
    assert r_unauth.headers.get("access-control-allow-origin") == "http://localhost:3000"

    # Wrong token -> 401
    r_wrong = client.get(
        "/api/v1/model/metadata",
        headers={"Authorization": "Bearer wrong-token"},
    )
    assert r_wrong.status_code == 401

    # Valid Authorization: Bearer <token> -> 200
    r_bearer = client.get(
        "/api/v1/model/metadata",
        headers={"Authorization": f"Bearer {secret}"},
    )
    assert r_bearer.status_code == 200

    # Valid X-API-Token header -> 200
    r_header = client.get(
        "/api/v1/model/metadata",
        headers={"X-API-Token": secret},
    )
    assert r_header.status_code == 200

    # Valid ?access_token= query param (used by SSE EventSource & file exports) -> 200
    r_query = client.get(f"/api/v1/model/metadata?access_token={secret}")
    assert r_query.status_code == 200


@pytest.mark.integration
def test_stale_cancellation_recovery_non_destructive() -> None:
    now = utc_now()
    stale_time = now - timedelta(minutes=90)
    stale_batch_id = str(uuid4())
    leased_batch_id = str(uuid4())

    with SessionLocal() as session:
        try:
            stale_batch = GlobalBatchJob(
                id=stale_batch_id,
                status="cancelling",
                stage="cancelling",
                progress=50,
                total_city_count=2,
                completed_city_count=1,
                failed_city_count=0,
                cancelled_city_count=0,
                request_json={"city_ids": ["dubai", "guangzhou"], "year": 2023},
                created_at=stale_time,
                updated_at=stale_time,
                cancel_requested_at=stale_time,
            )
            city_done = GlobalCityResult(
                id=str(uuid4()),
                batch_id=stale_batch_id,
                city_id="dubai",
                city_name="Dubai",
                country="UAE",
                latitude=25.2,
                longitude=55.3,
                status="completed",
                stage="completed",
                progress=100,
                climate_adaptation_rate_percent=75.0,
                annual_average_skin_improvement_c=0.42,
            )
            city_stuck = GlobalCityResult(
                id=str(uuid4()),
                batch_id=stale_batch_id,
                city_id="guangzhou",
                city_name="Guangzhou",
                country="China",
                latitude=23.1,
                longitude=113.3,
                status="running",
                stage="analyzing",
                progress=30,
                lease_owner="dead-worker",
                lease_expires_at=stale_time,
            )

            leased_batch = GlobalBatchJob(
                id=leased_batch_id,
                status="cancelling",
                stage="cancelling",
                progress=10,
                total_city_count=1,
                request_json={"city_ids": ["lhasa"], "year": 2023},
                created_at=stale_time,
                updated_at=stale_time,
                cancel_requested_at=stale_time,
            )
            city_live = GlobalCityResult(
                id=str(uuid4()),
                batch_id=leased_batch_id,
                city_id="lhasa",
                city_name="Lhasa",
                country="China",
                latitude=29.65,
                longitude=91.1,
                status="running",
                stage="analyzing",
                progress=20,
                lease_owner="active-worker",
                lease_expires_at=now + timedelta(minutes=5),
            )
            session.add_all([stale_batch, city_done, city_stuck, leased_batch, city_live])
            session.commit()

            # Dry-run preview must not mutate status
            preview = recover_stale_cancellations(
                session, older_than_minutes=30, dry_run=True
            )
            assert stale_batch_id in preview.recovered_batch_ids
            assert leased_batch_id in preview.skipped_live_lease_batch_ids
            session.refresh(stale_batch)
            assert stale_batch.status == "cancelling"

            # Actual recovery transitions stale_batch to partial_completed (since 1 city completed)
            # and leaves leased_batch untouched
            executed = recover_stale_cancellations(
                session, older_than_minutes=30, dry_run=False
            )
            assert stale_batch_id in executed.recovered_batch_ids
            assert leased_batch_id in executed.skipped_live_lease_batch_ids

            session.refresh(stale_batch)
            session.refresh(city_stuck)
            session.refresh(leased_batch)
            assert stale_batch.status == "partial_completed"
            assert stale_batch.cancelled_city_count == 1
            assert stale_batch.completed_city_count == 1
            assert city_stuck.status == "cancelled"
            assert city_stuck.lease_owner is None
            assert leased_batch.status == "cancelling"
        finally:
            # Clean up ONLY the temporary synthetic rows created inside this test
            for bid in (stale_batch_id, leased_batch_id):
                row = session.get(GlobalBatchJob, bid)
                if row is not None:
                    session.delete(row)
            session.commit()


@pytest.mark.unit
def test_final_report_figures_and_fullstack_compose_integrity() -> None:
    report_path = REPO_ROOT / "docs" / "final-report" / "final-report.md"
    figures_dir = REPO_ROOT / "docs" / "final-report" / "figures"
    assert report_path.exists(), "Consolidated English final report is missing"
    content = report_path.read_text(encoding="utf-8")
    assert "## 9. Complete Requirements Traceability Matrix" in content

    pngs = sorted(figures_dir.glob("*.png"))
    assert len(pngs) >= 6
    for png in pngs:
        assert png.stat().st_size > 20_000, f"Figure {png.name} is unexpectedly small"

    # Verify every relative markdown link in final-report.md resolves on disk
    link_pattern = re.compile(r"\]\((?!https?://|mailto:|#)([^)]+)\)")
    for match in link_pattern.finditer(content):
        rel_target = match.group(1).split("#", 1)[0]
        resolved = (report_path.parent / rel_target).resolve()
        assert resolved.exists(), f"Broken local link in final-report.md: {rel_target} -> {resolved}"

    # Verify compose.full.yaml defines all 6 services and all 5 Celery queues on isolated ports
    compose_full = yaml.safe_load(
        (PLATFORM_ROOT / "compose.full.yaml").read_text(encoding="utf-8")
    )
    services = compose_full["services"]
    assert set(services.keys()) == {
        "postgres",
        "redis",
        "api",
        "worker",
        "beat",
        "frontend",
    }
    worker_cmd = " ".join(str(part) for part in services["worker"]["command"])
    for queue_name in (
        "default",
        "global_standard",
        "global_large",
        "optimization",
        "surrogate",
    ):
        assert queue_name in worker_cmd

```

### File: `backend/tests/test_stage38_surrogate_acceleration.py`
```python
"""Unit tests for Stage 38 (ADR 0038) surrogate timing guards and bit-identical vectorization."""

from __future__ import annotations

from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

from app.schemas.atlas import AtlasCreate, AtlasMaterial
from app.schemas.optimization import DecisionVariable
from app.schemas.simulation import MaterialInput, PersonInput
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.surrogate.atlas import query_atlas, summarize_cities
from app.services.surrogate.benchmark import (
    measure_surrogate_microseconds_per_row,
    valid_chunk_physics_rate,
)
from app.services.surrogate.features import (
    DERIVED_FEATURES,
    MATERIAL_QUANTITIES,
    WEATHER_FEATURES,
    material_quantities,
)
from app.services.surrogate.predictor import predict_table
from app.services.surrogate.training import (
    ANCHORED,
    AnchorBoundaryProjector,
    MlpEnsembleEstimator,
    add_feature_set,
    build_anchor_projector,
    feature_columns_for,
)

pytestmark = pytest.mark.unit


def _sample_spec() -> SurrogateDatasetCreate:
    base = MaterialInput(
        name="base",
        clothing_insulation_clo=0.55,
        evaporative_resistance_m2pa_w=18.0,
        solar_reflectance=0.50,
        solar_transmittance=0.05,
        infrared_emissivity=0.88,
        infrared_transmittance=0.02,
    )
    return SurrogateDatasetCreate(
        name="s38-unit-spec",
        city_ids=["guangzhou", "dubai"],
        year=2023,
        months=[7],
        sample_days_per_month=2,
        material_count=16,
        person=PersonInput(),
        control_material=base,
        base_material=base,
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.10, upper=0.95),
            DecisionVariable(name="infrared_emissivity", lower=0.20, upper=0.98),
            DecisionVariable(name="clothing_insulation_clo", lower=0.30, upper=0.90),
        ],
    )


def _reference_sklearn_raw_bounds(
    est: MlpEnsembleEstimator,
    features: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    scaled_x = est.feature_scaler.transform(features)
    proj = est.anchor_projector
    if proj is not None:
        anchor_x, weights = proj.project(features)
        scaled_ax = est.feature_scaler.transform(anchor_x)
        member_predictions = np.vstack([
            est.target_scaler.inverse_transform(m.predict(scaled_x).reshape(-1, 1)).ravel()
            - weights * est.target_scaler.inverse_transform(m.predict(scaled_ax).reshape(-1, 1)).ravel()
            for m in est.members
        ])
    else:
        member_predictions = np.vstack([
            est.target_scaler.inverse_transform(m.predict(scaled_x).reshape(-1, 1)).ravel()
            for m in est.members
        ])
    point = np.mean(member_predictions, axis=0)
    spread = np.std(member_predictions, axis=0, ddof=1) if len(est.members) > 1 else np.zeros_like(point)
    return point, point + est.lower_z * spread, point + est.upper_z * spread


def test_valid_chunk_physics_rate_filters_disk_cache_hits() -> None:
    chunks = [
        SimpleNamespace(elapsed_seconds=0.015, simulation_count=66),  # Parquet disk-cache hit
        SimpleNamespace(elapsed_seconds=0.042, simulation_count=66),  # Parquet disk-cache hit
        SimpleNamespace(elapsed_seconds=None, simulation_count=66),   # Explicit cached resume
        SimpleNamespace(elapsed_seconds=12.0, simulation_count=60),   # Genuine ODE chunk
        SimpleNamespace(elapsed_seconds=18.0, simulation_count=90),   # Genuine ODE chunk
    ]
    rate = valid_chunk_physics_rate(chunks)
    assert rate == pytest.approx(30.0 / 150.0, rel=1e-6)

    cached_only = [
        SimpleNamespace(elapsed_seconds=0.021, simulation_count=66),
        SimpleNamespace(elapsed_seconds=None, simulation_count=66),
    ]
    assert valid_chunk_physics_rate(cached_only) is None


def test_mlp_ensemble_numpy_fast_path_and_anchor_dedup_bit_identical() -> None:
    rng = np.random.default_rng(38)
    spec = _sample_spec()
    targets = ["mean_skin_cooling_c", "mean_heat_load_reduction_w_m2"]
    cols = feature_columns_for(spec, "physics_informed", ANCHORED, targets)
    proj = build_anchor_projector(spec, cols, "physics_informed", ANCHORED)
    assert proj is not None and proj.has_derived

    d = len(cols)
    x_train = rng.normal(loc=15.0, scale=4.0, size=(96, d))
    x_train[:, cols.index("solar_reflectance")] = rng.uniform(0.1, 0.95, size=96)
    x_train[:, cols.index("infrared_emissivity")] = rng.uniform(0.2, 0.98, size=96)
    x_train[:, cols.index("clothing_insulation_clo")] = rng.uniform(0.3, 0.90, size=96)

    estimators: dict[str, MlpEnsembleEstimator] = {}
    for seed_offset, target in enumerate(targets):
        y_train = 0.8 * x_train[:, cols.index("solar_reflectance")] - 0.3 * x_train[:, 0] + seed_offset
        f_scaler = StandardScaler().fit(x_train)
        t_scaler = StandardScaler().fit(y_train.reshape(-1, 1))
        sx = f_scaler.transform(x_train)
        sy = t_scaler.transform(y_train.reshape(-1, 1)).ravel()
        members = []
        for m_idx in range(3):
            mlp = MLPRegressor(
                hidden_layer_sizes=(24, 12),
                activation="relu",
                solver="lbfgs",
                max_iter=60,
                random_state=100 + seed_offset * 10 + m_idx,
            ).fit(sx, sy)
            members.append(mlp)
        estimators[target] = MlpEnsembleEstimator(
            feature_scaler=f_scaler,
            target_scaler=t_scaler,
            members=members,
            lower_z=-1.64485,
            upper_z=1.64485,
            margin=0.015,
            anchor_projector=proj,
        )

    # 1) Single-day sweep/screening matrix: 64 materials sharing 1 identical day context
    day0 = x_train[0].copy()
    single_day = np.repeat(day0[None, :], 64, axis=0)
    single_day[:, cols.index("solar_reflectance")] = np.linspace(0.12, 0.94, 64)
    single_day[:, cols.index("infrared_emissivity")] = np.linspace(0.22, 0.96, 64)

    # 2) Multi-day atlas/screening matrix: 3 days x 20 materials = 60 rows
    days3 = np.vstack([np.repeat(x_train[i : i + 1], 20, axis=0) for i in range(3)])
    days3[:, cols.index("solar_reflectance")] = rng.uniform(0.12, 0.94, size=60)

    for matrix in (single_day[:1], single_day, days3):
        for target, est in estimators.items():
            p_fast, lo_fast, hi_fast = est.predict(matrix)
            p_ref, raw_lo, raw_hi = _reference_sklearn_raw_bounds(est, matrix)
            lo_ref = np.minimum(raw_lo - est.margin, p_ref)
            hi_ref = np.maximum(raw_hi + est.margin, p_ref)
            assert np.max(np.abs(p_fast - p_ref)) <= 1e-11, target
            assert np.max(np.abs(lo_fast - lo_ref)) <= 1e-11, target
            assert np.max(np.abs(hi_fast - hi_ref)) <= 1e-11, target

    # 3) Shared preprojection inside predict_table & timing helper
    df = pd.DataFrame(days3, columns=cols)
    df["anchor_mean_skin_cooling_c"] = 0.25
    df["anchor_mean_heat_load_reduction_w_m2"] = 12.0
    df_matrix = df[cols].to_numpy(dtype=float)
    bundle = {
        "feature_columns": cols,
        "target_mode": ANCHORED,
        "targets": targets,
        "estimators": estimators,
    }
    pred_out = predict_table(bundle, df)
    for target, est in estimators.items():
        p_direct, _, _ = est.predict(df_matrix)
        assert np.max(np.abs(pred_out[target][0] - (p_direct + df[f"anchor_{target}"].to_numpy()))) <= 1e-12

    us = measure_surrogate_microseconds_per_row(estimators, single_day, warmup=1, repeats=2)
    assert us > 0.0


def test_add_feature_set_preattached_quantities_matches_merge() -> None:
    spec = _sample_spec()
    m0 = spec.base_material
    m1 = m0.model_copy(update={"solar_reflectance": 0.88, "infrared_emissivity": 0.94})
    base_rows = [
        {
            "material_index": 0,
            "air_temperature_mean_c": 33.0,
            "relative_humidity_mean": 65.0,
            "ghi_mean_w_m2": 720.0,
            "dni_mean_w_m2": 540.0,
            "dhi_mean_w_m2": 210.0,
            "wind_speed_mean_m_s": 1.4,
            "cloud_cover_mean": 25.0,
            "sky_temperature_mean_c": 19.0,
            "surround_temperature_mean_c": 39.0,
            "solar_reflectance": 0.50,
            "infrared_emissivity": 0.88,
            "clothing_insulation_clo": 0.55,
        },
        {
            "material_index": 1,
            "air_temperature_mean_c": 33.0,
            "relative_humidity_mean": 65.0,
            "ghi_mean_w_m2": 720.0,
            "dni_mean_w_m2": 540.0,
            "dhi_mean_w_m2": 210.0,
            "wind_speed_mean_m_s": 1.4,
            "cloud_cover_mean": 25.0,
            "sky_temperature_mean_c": 19.0,
            "surround_temperature_mean_c": 39.0,
            "solar_reflectance": 0.88,
            "infrared_emissivity": 0.94,
            "clothing_insulation_clo": 0.55,
        },
    ]
    q_df = pd.DataFrame([
        {"material_index": 0, **material_quantities(m0)},
        {"material_index": 1, **material_quantities(m1)},
    ])
    via_merge = add_feature_set(pd.DataFrame(base_rows), spec, "physics_informed", quantities=q_df)
    preattached_rows = [
        {**base_rows[0], **material_quantities(m0)},
        {**base_rows[1], **material_quantities(m1)},
    ]
    via_preattached = add_feature_set(pd.DataFrame(preattached_rows), spec, "physics_informed")
    for col in DERIVED_FEATURES:
        assert np.allclose(via_merge[col].to_numpy(), via_preattached[col].to_numpy(), rtol=0, atol=1e-12)
    assert all(q in MATERIAL_QUANTITIES for q in material_quantities(m0))


def test_vectorized_atlas_summarize_and_batched_query_parity() -> None:
    spec = _sample_spec()
    targets = [
        "mean_skin_cooling_c",
        "mean_core_cooling_c",
        "mean_set_cooling_c",
        "skin_excess_degree_hours",
        "mean_heat_load_reduction_w_m2",
        "mean_comfort_benefit_degree_hours",
        "set_cold_degree_hours",
        "mean_sweat_loss_g",
        "peak_dehydration_percent",
    ]
    cols = feature_columns_for(spec, "base", "absolute", targets)

    class _LinearStubEstimator:
        def __init__(self, scale: float) -> None:
            self.scale = scale

        def predict(self, x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
            p = self.scale * x[:, cols.index("solar_reflectance")] + 0.05 * x[:, cols.index("infrared_emissivity")]
            return p, p - 0.04, p + 0.04

    bundle = {
        "spec": spec.model_dump(mode="json"),
        "feature_set": "base",
        "target_mode": "absolute",
        "targets": targets,
        "feature_columns": cols,
        "estimators": {t: _LinearStubEstimator(0.6 + 0.1 * idx) for idx, t in enumerate(targets)},
        "training_cities": ["guangzhou", "dubai"],
        "aggregate_margins": {"mean_skin_cooling_c": 0.01, "skin_excess_degree_hours": 0.02},
    }
    default_weather = {w_col: 25.0 for w_col in WEATHER_FEATURES}
    context = pd.DataFrame([
        {
            **default_weather,
            "city_id": "guangzhou",
            "latitude": 23.13,
            "month": 7,
            "sample_date": "2023-07-10",
            "weight_days": 15,
            "exposure_eligible": True,
            "control_skin_excess_degree_hours": 1.2,
            "control_set_cold_degree_hours": 0.0,
            "in_domain": True,
            "domain_violations": "",
            "air_temperature_mean_c": 34.0,
            "ghi_mean_w_m2": 750.0,
        },
        {
            **default_weather,
            "city_id": "guangzhou",
            "latitude": 23.13,
            "month": 7,
            "sample_date": "2023-07-25",
            "weight_days": 16,
            "exposure_eligible": False,
            "control_skin_excess_degree_hours": 0.8,
            "control_set_cold_degree_hours": 0.05,
            "in_domain": False,  # triggers partial coverage extrapolation
            "domain_violations": "context_distance",
            "air_temperature_mean_c": 31.0,
            "ghi_mean_w_m2": 400.0,
        },
        {
            **default_weather,
            "city_id": "lhasa",
            "latitude": 29.65,
            "month": 7,
            "sample_date": "2023-07-15",
            "weight_days": 31,
            "exposure_eligible": True,
            "control_skin_excess_degree_hours": 0.4,
            "control_set_cold_degree_hours": 0.2,
            "in_domain": False,  # 0% in-domain -> physics_required
            "domain_violations": "context_distance",
            "air_temperature_mean_c": 21.0,
            "ghi_mean_w_m2": 920.0,
        },
    ])
    req = AtlasCreate(
        name="s38-test-atlas",
        model_id="m-test",
        city_ids=["guangzhou", "lhasa"],
        year=2023,
        start_month=7,
        end_month=7,
        sample_days_per_month=2,
        minimum_in_domain_share=0.4,
    )
    m1 = AtlasMaterial(label="high-rc", parameters={"solar_reflectance": 0.90, "infrared_emissivity": 0.95})
    m2 = AtlasMaterial(label="low-rc", parameters={"solar_reflectance": 0.35, "infrared_emissivity": 0.85})
    m_bad = AtlasMaterial(label="out-of-bounds", parameters={"solar_reflectance": 0.05})

    batched = query_atlas(
        bundle,
        context,
        req,
        [m1, m2, m_bad],
        atlas_id="a1",
        model_id="m1",
        values_trusted=True,
        accepted_uses=["prediction", "ranking", "aggregate"],
    )
    single_1 = query_atlas(
        bundle,
        context,
        req,
        [m1],
        atlas_id="a1",
        model_id="m1",
        values_trusted=True,
        accepted_uses=["prediction", "ranking", "aggregate"],
    )
    single_2 = query_atlas(
        bundle,
        context,
        req,
        [m2],
        atlas_id="a1",
        model_id="m1",
        values_trusted=True,
        accepted_uses=["prediction", "ranking", "aggregate"],
    )

    assert batched.prediction_rows == 2  # 2 valid materials x 1 in-domain row
    assert batched.materials[2].valid is True and batched.materials[2].out_of_range_variables == ["solar_reflectance"]

    for idx, single in ((0, single_1), (1, single_2)):
        b_cities = [c.model_copy(update={"rank": None}) for c in batched.materials[idx].cities]
        s_cities = [c.model_copy(update={"rank": None}) for c in single.materials[0].cities]
        assert b_cities == s_cities
        assert batched.materials[idx].summary == single.materials[0].summary

    assert batched.materials[0].cities[0].rank == 1
    assert batched.materials[1].cities[0].rank == 2
    assert batched.materials[0].cities[1].source == "physics_required"

    direct = summarize_cities(
        context,
        {t: (np.array([0.5]), np.array([0.4]), np.array([0.6])) for t in targets},
        request=req,
        values_trusted=True,
    )
    assert len(direct) == 2 and direct[0].degree_hours_extrapolated is True

```

### File: `backend/tests/test_stage_20_surrogate.py`
```python
"""Stage 20 surrogate state, aggregate acceptance and P0 cancellation tests."""

from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest
from pydantic import ValidationError

from app.schemas.simulation import EnvironmentInput, MaterialInput, PersonInput
from app.schemas.surrogate import AggregateMetrics, SplitReport, SurrogateTrainingCreate, TargetMetrics
from app.services.job_state import BatchStatus, derive_batch_status
from app.services.surrogate import jobs
from app.services.surrogate.aggregate import (
    MIN_AGGREGATE_UNITS, aggregate_metrics, error_breakdown, exposure_mask,
)
from app.services.surrogate.anchors import ANCHOR_STATE_COLUMNS, anchor_state_values, uses_anchor_state
from app.services.surrogate.temporal import temporal_validation_passed
from app.services.surrogate.training import (
    ANCHORED, acceptance_checks, accepted_uses, context_columns, feature_columns_for,
)
from app.services.two_node import simulate_material

OPTIONS = SimpleNamespace(
    aggregate_minimum_air_temperature_c=30.0,
    aggregate_minimum_solar_radiation_w_m2=300.0,
    aggregate_exposure_match_mode="all",
)
TARGETS = ["mean_skin_cooling_c", "skin_excess_degree_hours"]


def _frame(cities: int = 10, days: int = 4, materials: int = 2) -> pd.DataFrame:
    rows = []
    for c in range(cities):
        for d in range(days):
            for m in range(materials):
                rows.append({
                    "city_id": f"c{c}",
                    "sample_date": f"2023-07-{d + 1:02d}",
                    "material_index": m,
                    "weight_days": 10,
                    "air_temperature_mean_c": 35.0 if c % 2 == 0 else 5.0,
                    "ghi_mean_w_m2": 700.0,
                    "mean_skin_cooling_c": 1.0 + 0.1 * m + 0.01 * d,
                    "skin_excess_degree_hours": 2.0 + 0.1 * d,
                })
    return pd.DataFrame(rows)


def test_anchor_state_values_are_finite_and_bounded():
    result = simulate_material(30, 5, EnvironmentInput(), PersonInput(), MaterialInput(name="base"))
    values = anchor_state_values(result)
    assert set(values) == set(ANCHOR_STATE_COLUMNS)
    assert all(np.isfinite(v) for v in values.values())
    assert 0.0 <= values["anchor_state_skin_below_setpoint_fraction"] <= 1.0
    assert 0.0 <= values["anchor_state_evaporative_reserve_mean"] <= 1.0
    assert 0.0 <= values["anchor_state_skin_wettedness_mean"] <= 1.0


def test_regime_feature_set_requires_anchored_targets():
    with pytest.raises(ValidationError):
        SurrogateTrainingCreate(dataset_id="d", feature_set="regime_informed")
    SurrogateTrainingCreate(dataset_id="d", feature_set="regime_informed", target_mode=ANCHORED)


def test_state_columns_enter_features_and_context_only_for_regime():
    spec = SimpleNamespace(variable_names=("solar_reflectance",))
    regime = feature_columns_for(spec, "regime_informed", ANCHORED)
    physics = feature_columns_for(spec, "physics_informed", ANCHORED)
    assert set(ANCHOR_STATE_COLUMNS) <= set(regime)
    assert not set(ANCHOR_STATE_COLUMNS) & set(physics)
    assert set(ANCHOR_STATE_COLUMNS) <= set(context_columns(ANCHORED, "regime_informed"))
    assert uses_anchor_state({"feature_set": "regime_informed"})
    assert not uses_anchor_state({})


def test_perfect_aggregate_and_eligibility():
    frame = _frame()
    observed = {t: frame[t].to_numpy(dtype=float) for t in TARGETS}
    result = {a.target: a for a in aggregate_metrics(
        frame, TARGETS, observed, observed, np.ones(len(frame), bool), OPTIONS,
    )}
    assert result["mean_skin_cooling_c"].mae == 0.0
    assert result["mean_skin_cooling_c"].unit_count == 5 * 2
    assert result["skin_excess_degree_hours"].unit_count == 10 * 2


def test_day_errors_average_out_but_bias_does_not():
    frame = _frame()
    observed = {t: frame[t].to_numpy(dtype=float) for t in TARGETS}
    day = frame["sample_date"].str.slice(-2).astype(int).to_numpy()
    alternating = {t: observed[t] + np.where(day % 2 == 0, 0.1, -0.1) for t in TARGETS}
    biased = {t: observed[t] + 0.05 for t in TARGETS}
    mask = np.ones(len(frame), bool)
    a = {m.target: m for m in aggregate_metrics(frame, TARGETS, observed, alternating, mask, OPTIONS)}
    b = {m.target: m for m in aggregate_metrics(frame, TARGETS, observed, biased, mask, OPTIONS)}
    assert a["mean_skin_cooling_c"].mae == pytest.approx(0.0, abs=1e-9)
    assert b["mean_skin_cooling_c"].mae == pytest.approx(0.05)
    assert b["mean_skin_cooling_c"].bias > 0


def test_exposure_mask_any_vs_all():
    frame = pd.DataFrame({
        "air_temperature_mean_c": [35.0, 5.0],
        "ghi_mean_w_m2": [100.0, 700.0],
    })
    assert exposure_mask(frame, 30.0, 300.0, "all").tolist() == [False, False]
    assert exposure_mask(frame, 30.0, 300.0, "any").tolist() == [True, True]


def test_error_breakdown_bins_cover_rows():
    frame = _frame()
    observed = {t: frame[t].to_numpy(dtype=float) for t in TARGETS}
    point = {t: observed[t] + 0.02 for t in TARGETS}
    rows = error_breakdown(frame, TARGETS, observed, point, np.ones(len(frame), bool))
    air = [r for r in rows if r.feature == "air_temperature_mean_c" and r.target == TARGETS[0]]
    assert sum(r.count for r in air) == len(frame)
    assert all(r.mae == pytest.approx(0.02) for r in air)


def _metrics(mae: float) -> TargetMetrics:
    return TargetMetrics(
        target="mean_skin_cooling_c", count=100, mae=mae, rmse=mae, r2=0.9,
        interval_coverage=0.85, mean_interval_width=0.2,
    )


def test_aggregate_use_is_independent_of_per_day_acceptance():
    training = SurrogateTrainingCreate(
        dataset_id="d", targets=["mean_skin_cooling_c"], acceptance_basis="all",
    )
    split = SplitReport(
        split="leave_one_city", fold_count=10, metrics=[_metrics(0.08)], group_mae={},
        aggregate=[AggregateMetrics(
            target="mean_skin_cooling_c", basis="eligible",
            unit_count=MIN_AGGREGATE_UNITS + 2, mae=0.02,
            bias=0.01, max_abs_error=0.05,
        )],
    )
    uses = accepted_uses(acceptance_checks([split], training))
    assert "prediction" not in uses
    assert "aggregate" in uses


def test_prediction_implies_aggregate_usability(monkeypatch):
    monkeypatch.setattr(jobs, "model_is_stale", lambda m: False)
    model = SimpleNamespace(
        status="completed", accepted=True, accepted_uses=["prediction"], bundle_format=5,
    )
    assert jobs.model_is_usable(model, "aggregate")
    ranking_only = SimpleNamespace(
        status="completed", accepted=False, accepted_uses=["ranking"], bundle_format=5,
    )
    assert not jobs.model_is_usable(ranking_only, "aggregate")


def test_temporal_aggregate_falls_back_to_prediction_checks():
    report = {"temporal_validation": True, "acceptance": [
        {"split": "leave_one_year", "use": "prediction", "passed": True},
    ]}
    assert temporal_validation_passed(report, "aggregate")


def test_cancel_requested_batch_without_completed_cities_is_cancelled():
    assert derive_batch_status(
        {"failed": 1, "cancelled": 2}, 3, cancel_requested=True,
    ) == BatchStatus.CANCELLED
    assert derive_batch_status(
        {"failed": 1, "cancelled": 2}, 3, cancel_requested=False,
    ) == BatchStatus.FAILED

```

### File: `backend/tests/test_stage_4_2_export.py`
```python
import zipfile
from io import BytesIO
from types import SimpleNamespace

import pytest

from app.services.global_batch_export import (
    build_batch_export_zip,
)


@pytest.mark.unit
def test_export_contains_required_files():
    city_result = SimpleNamespace(
        city_id="dubai",
        city_name="Dubai",
        country="United Arab Emirates",
        status="completed",
        latitude=25.2048,
        longitude=55.2708,
        climate_adaptation_rate_percent=80.0,
        exposure_coverage_percent=75.0,
        annual_average_skin_improvement_c=0.5,
        annual_average_core_improvement_c=0.1,
        maximum_skin_improvement_c=1.2,
        effective_cooling_hours=400,
        sampled_day_count=36,
        eligible_sample_count=27,
        evaluated_weighted_days=274,
        beneficial_weighted_days=219,
        retry_count=0,
        error_message=None,
        monthly_json=[],
    )

    batch = SimpleNamespace(
        id="test-batch",
        status="completed",
        request_json={
            "year": 2023,
            "sample_days_per_month": 3,
        },
        summary_json={},
        city_results=[city_result],
    )

    archive_bytes = build_batch_export_zip(
        batch
    )

    with zipfile.ZipFile(
        BytesIO(archive_bytes)
    ) as archive:
        names = set(
            archive.namelist()
        )

    assert "city-summary.csv" in names
    assert "sample-results.csv" in names
    assert "results.geojson" in names
    assert "results.json" in names

@pytest.mark.unit
def test_sample_csv_header_and_rows_have_same_width():
    import csv, io
    from app.services.global_batch_export import build_sample_results_csv

    sample = {
        "sample_date_local": "2023-07-16T12:00:00", "weight_days": 31,
        "mean_air_temperature_c": 40.0, "maximum_air_temperature_c": 42.0,
        "daily_maximum_air_temperature_c": 44.0,
        "mean_solar_radiation_w_m2": 800.0, "maximum_solar_radiation_w_m2": 900.0,
        "exposure_eligible": True, "beneficial": True,
        "average_skin_improvement_c": 1.0, "final_skin_improvement_c": 1.2,
        "average_core_improvement_c": 0.5, "maximum_skin_improvement_c": 1.5,
        "weather_from_cache": True,
    }
    city = SimpleNamespace(city_id="dubai", city_name="Dubai", country="UAE",
                           monthly_json=[{"month": 7, "samples": [sample]}])
    batch = SimpleNamespace(id="b", city_results=[city])

    rows = list(csv.reader(io.StringIO(build_sample_results_csv(batch))))
    assert len(rows[0]) == len(rows[1])
    header = rows[0]
    assert rows[1][header.index("daily_maximum_air_temperature_c")] == "44.0"
    assert rows[1][header.index("mean_solar_radiation_w_m2")] == "800.0"
```

### File: `backend/tests/test_stage_4_2_exposure.py`
```python
import pytest

from app.schemas.global_batch import (
    GlobalBatchCreate,
)
from app.schemas.simulation import (
    MaterialInput,
    PersonInput,
)
from app.services.climate_adaptation import (
    is_exposure_eligible,
)


def make_request(
    *,
    match_mode: str = "all",
) -> GlobalBatchCreate:
    person = PersonInput(
        met=2.0,
        body_surface_area_m2=1.8,
        initial_core_temperature_c=36.8,
        initial_skin_temperature_c=33.7,
    )

    control = MaterialInput(
        name="Control",
        clothing_insulation_clo=0.5,
        solar_reflectance=0.3,
        solar_transmittance=0,
        infrared_emissivity=0.9,
        projected_solar_area_factor=0.25,
        absorbed_solar_to_body_fraction=0.35,
    )

    radiative = MaterialInput(
        name="Radiative",
        clothing_insulation_clo=0.4,
        solar_reflectance=0.92,
        solar_transmittance=0,
        infrared_emissivity=0.95,
        projected_solar_area_factor=0.25,
        absorbed_solar_to_body_fraction=0.35,
    )

    return GlobalBatchCreate(
        city_ids=["dubai"],
        sample_days_per_month=3,
        minimum_air_temperature_c=30,
        minimum_solar_radiation_w_m2=300,
        exposure_match_mode=match_mode,
        person=person,
        control_material=control,
        rc_material=radiative,
    )


@pytest.mark.unit
def test_all_mode_requires_all_thresholds():
    request = make_request(
        match_mode="all",
    )

    assert is_exposure_eligible(
        mean_air_temperature_c=35,
        mean_solar_radiation_w_m2=200,
        request=request,
    ) is False


@pytest.mark.unit
def test_any_mode_requires_one_threshold():
    request = make_request(
        match_mode="any",
    )

    assert is_exposure_eligible(
        mean_air_temperature_c=35,
        mean_solar_radiation_w_m2=200,
        request=request,
    ) is True


@pytest.mark.unit
def test_no_threshold_means_all_samples_eligible():
    request = make_request()

    request.minimum_air_temperature_c = None
    request.minimum_solar_radiation_w_m2 = None

    assert is_exposure_eligible(
        mean_air_temperature_c=5,
        mean_solar_radiation_w_m2=0,
        request=request,
    ) is True
```

### File: `backend/tests/test_stage_4_2_sampling.py`
```python
import pytest

from app.services.climate_adaptation import (
    build_weighted_sample_days,
)


@pytest.mark.unit
def test_three_samples_cover_entire_month():
    samples = build_weighted_sample_days(
        days_in_month=31,
        sample_count=3,
    )

    assert len(samples) == 3

    assert sum(
        weight
        for _, weight in samples
    ) == 31

    assert samples == sorted(
        samples,
        key=lambda item: item[0],
    )


@pytest.mark.unit
def test_one_legacy_sample_uses_requested_day():
    samples = build_weighted_sample_days(
        days_in_month=30,
        sample_count=1,
        legacy_representative_day=15,
    )

    assert samples == [
        (15, 30),
    ]


@pytest.mark.unit
def test_sample_count_cannot_exceed_month_days():
    samples = build_weighted_sample_days(
        days_in_month=3,
        sample_count=7,
    )

    assert len(samples) == 3

    assert sum(
        weight
        for _, weight in samples
    ) == 3
```

### File: `backend/tests/test_stage_4_3_estimate.py`
```python
import pytest


@pytest.mark.api
def test_daily_batch_estimate(
    client,
    person,
    control_material,
    rc_material,
):
    response = client.post(
        "/api/v1/global-batches/estimate",
        json={
            "name": "Daily estimate",
            "city_ids": [
                "dubai",
                "singapore",
            ],
            "year": 2024,
            "start_month": 1,
            "end_month": 12,
            "analysis_resolution": "daily",
            "daily_stride_days": 1,
            "sample_days_per_month": 3,
            "local_start_hour": 12,
            "duration_minutes": 120,
            "output_interval_minutes": 10,
            "minimum_skin_improvement_c": 0.2,
            "minimum_air_temperature_c": 30,
            "minimum_solar_radiation_w_m2": 300,
            "exposure_match_mode": "all",
            "person": person.model_dump(mode="json"),
            "control_material": control_material.model_dump(mode="json"),
            "rc_material": rc_material.model_dump(mode="json"),
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["samples_per_city"] == 366
    assert data["total_samples"] == 732
    assert (
        data["thermal_simulation_count"]
        == 1464
    )
    assert (
        data["estimated_weather_requests"]
        == 24
    )
```

### File: `backend/tests/test_stage_4_3_sampling.py`
```python
import calendar

import pytest

from app.schemas.global_batch import (
    GlobalBatchCreate,
)
from app.schemas.simulation import (
    MaterialInput,
    PersonInput,
)
from app.services.annual_sampling import (
    build_daily_stride_sample_days,
    build_month_sampling_plan,
    estimate_sample_count,
)


def make_request(
    *,
    resolution: str,
    stride: int = 1,
) -> GlobalBatchCreate:
    person = PersonInput(
        met=2.0,
        body_surface_area_m2=1.8,
        initial_core_temperature_c=36.8,
        initial_skin_temperature_c=33.7,
    )

    control = MaterialInput(
        name="Control",
        clothing_insulation_clo=0.5,
        solar_reflectance=0.3,
        solar_transmittance=0,
        infrared_emissivity=0.9,
        projected_solar_area_factor=0.25,
        absorbed_solar_to_body_fraction=0.35,
    )

    radiative = MaterialInput(
        name="Radiative cooling",
        clothing_insulation_clo=0.4,
        solar_reflectance=0.92,
        solar_transmittance=0,
        infrared_emissivity=0.95,
        projected_solar_area_factor=0.25,
        absorbed_solar_to_body_fraction=0.35,
    )

    return GlobalBatchCreate(
        city_ids=["dubai"],
        year=2024,
        start_month=1,
        end_month=12,
        analysis_resolution=resolution,
        daily_stride_days=stride,
        person=person,
        control_material=control,
        rc_material=radiative,
    )


@pytest.mark.unit
def test_daily_stride_one_has_one_sample_per_day():
    samples = build_daily_stride_sample_days(
        days_in_month=31,
        stride_days=1,
    )

    assert len(samples) == 31

    assert all(
        weight == 1
        for _, weight in samples
    )

    assert sum(
        weight
        for _, weight in samples
    ) == 31


@pytest.mark.unit
def test_daily_stride_seven_covers_month():
    samples = build_daily_stride_sample_days(
        days_in_month=31,
        stride_days=7,
    )

    assert len(samples) == 5

    assert sum(
        weight
        for _, weight in samples
    ) == 31


@pytest.mark.unit
def test_leap_year_daily_plan_has_366_samples():
    request = make_request(
        resolution="daily",
        stride=1,
    )

    assert calendar.isleap(
        request.year
    )

    assert estimate_sample_count(
        request
    ) == 366


@pytest.mark.unit
def test_month_plan_returns_actual_dates():
    request = make_request(
        resolution="daily",
        stride=1,
    )

    plan = build_month_sampling_plan(
        request=request,
        month=2,
    )

    assert len(plan) == 29
    assert plan[0].date_local.day == 1
    assert plan[-1].date_local.day == 29
```

### File: `backend/tests/test_stage_4_3_weather_slice.py`
```python
from datetime import (
    datetime,
    timedelta,
    timezone,
)

import pytest

from app.schemas.weather import (
    CityResponse,
    WeatherPoint,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)
from app.services.weather import (
    slice_weather_time_series,
)

from app.services.weather_quality import WeatherInsufficientCoverageError


def make_weather() -> WeatherTimeSeries:
    start = datetime(
        2023,
        7,
        1,
        0,
        tzinfo=timezone.utc,
    )

    points = [
        WeatherPoint(
            timestamp=start
            + timedelta(hours=index),
            air_temperature_c=30,
            relative_humidity_percent=60,
            wind_speed_m_s=2,
            ghi_w_m2=500,
            direct_radiation_w_m2=300,
            diffuse_radiation_w_m2=200,
            dni_w_m2=600,
        )
        for index in range(72)
    ]

    city = CityResponse(
        id="test",
        name="Test City",
        country="Test",
        latitude=0,
        longitude=0,
        elevation_m=0,
        timezone="UTC",
        climate_type="test",
    )

    return WeatherTimeSeries(
        city=city,
        requested_start_time=start,
        requested_end_time=(
            start + timedelta(hours=71)
        ),
        points=points,
        source=WeatherSourceMetadata(
            provider="test",
            dataset="test",
            model="test",
            latitude=0,
            longitude=0,
            elevation_m=0,
            timezone="UTC",
            downloaded_at=start,
            from_cache=True,
            attribution="test",
        ),
    )


@pytest.mark.unit
def test_slice_weather_includes_padding():
    weather = make_weather()

    sliced = slice_weather_time_series(
        weather=weather,
        start_time_local=datetime(
            2023,
            7,
            2,
            12,
        ),
        duration_minutes=120,
        padding_hours=1,
    )

    timestamps = [
        point.timestamp
        for point in sliced.points
    ]

    assert datetime(
        2023,
        7,
        2,
        11,
        tzinfo=timezone.utc,
    ) in timestamps

    assert datetime(
        2023,
        7,
        2,
        15,
        tzinfo=timezone.utc,
    ) in timestamps


@pytest.mark.unit
def test_slice_fails_when_range_not_covered():
    weather = make_weather()

    with pytest.raises(
        WeatherInsufficientCoverageError,
        match="does not cover",
    ):
        slice_weather_time_series(
            weather=weather,
            start_time_local=datetime(2023, 8, 1, 12),
            duration_minutes=120,
        )

```

### File: `backend/tests/test_stage_4_4_analytics.py`
```python
from datetime import (
    datetime,
    timedelta,
)

import pytest

from app.schemas.global_batch import (
    DailyAdaptationResult,
)
from app.services.climate_analytics import (
    detect_heatwave_events,
    weighted_percentile,
)


def make_sample(
    *,
    day: int,
    maximum_temperature_c: float,
    skin_improvement_c: float = 0.5,
) -> DailyAdaptationResult:
    return DailyAdaptationResult(
        sample_date_local=datetime(
            2025,
            7,
            day,
            12,
        ),
        weight_days=1,
        mean_air_temperature_c=(
            maximum_temperature_c - 3
        ),
        maximum_air_temperature_c=(
            maximum_temperature_c
        ),
        daily_maximum_air_temperature_c=(
            maximum_temperature_c
        ),
        mean_solar_radiation_w_m2=500,
        maximum_solar_radiation_w_m2=800,
        exposure_eligible=True,
        beneficial=True,
        average_skin_improvement_c=(
            skin_improvement_c
        ),
        final_skin_improvement_c=(
            skin_improvement_c
        ),
        average_core_improvement_c=0.1,
        maximum_skin_improvement_c=(
            skin_improvement_c + 0.1
        ),
        weather_from_cache=True,
    )


@pytest.mark.unit
def test_weighted_percentile():
    values = [
        (0.1, 1),
        (0.2, 1),
        (0.3, 1),
        (0.4, 1),
        (0.5, 1),
    ]

    assert weighted_percentile(
        values,
        50,
    ) == 0.3

    assert weighted_percentile(
        values,
        90,
    ) == 0.5


@pytest.mark.unit
def test_weighted_percentile_uses_weights():
    values = [
        (0.1, 10),
        (1.0, 1),
    ]

    assert weighted_percentile(
        values,
        50,
    ) == 0.1


@pytest.mark.unit
def test_detects_consecutive_heatwave():
    samples = [
        make_sample(
            day=1,
            maximum_temperature_c=34,
        ),
        make_sample(
            day=2,
            maximum_temperature_c=36,
        ),
        make_sample(
            day=3,
            maximum_temperature_c=37,
        ),
        make_sample(
            day=4,
            maximum_temperature_c=38,
        ),
        make_sample(
            day=5,
            maximum_temperature_c=33,
        ),
    ]

    events = detect_heatwave_events(
        samples=samples,
        temperature_threshold_c=35,
        minimum_consecutive_days=3,
    )

    assert len(events) == 1
    assert events[0].duration_days == 3
    assert (
        events[0].peak_air_temperature_c
        == 38
    )


@pytest.mark.unit
def test_non_consecutive_hot_days_are_not_heatwave():
    samples = [
        make_sample(
            day=1,
            maximum_temperature_c=36,
        ),
        make_sample(
            day=3,
            maximum_temperature_c=37,
        ),
        make_sample(
            day=4,
            maximum_temperature_c=38,
        ),
    ]

    events = detect_heatwave_events(
        samples=samples,
        temperature_threshold_c=35,
        minimum_consecutive_days=3,
    )

    assert events == []
```

### File: `backend/tests/test_stage_4_4_checkpoint.py`
```python
from datetime import datetime
from types import SimpleNamespace
from uuid import uuid4

import pytest

from app.models.global_batch import (
    GlobalBatchJob,
    GlobalCityResult,
)
from app.schemas.global_batch import (
    DailyAdaptationResult,
    GlobalBatchCreate,
    MonthlyAdaptationResult,
)

@pytest.fixture
def completed_partial_batch(
    db_session,
    person,
    control_material,
    rc_material,
):
    request = GlobalBatchCreate(
        city_ids=["dubai"],
        year=2025,
        sample_days_per_month=1,
        resume_from_checkpoint=True,
        person=person,
        control_material=control_material,
        rc_material=rc_material,
    )
    
    batch = GlobalBatchJob(
        id=str(uuid4()),
        status="failed",
        request_json=request.model_dump(
            mode="json",
        ),
        summary_json={},
    )

    db_session.add(batch)
    db_session.flush()

    city_result = GlobalCityResult(
        id=str(uuid4()),
        batch_id=batch.id,
        city_id="dubai",
        city_name="Dubai",
        country="United Arab Emirates",
        latitude=25.2048,
        longitude=55.2708,
        status="failed",
        stage="failed",
        progress=25,
        monthly_json=[
            {
                "month": 1,
                "sampled_day_count": 1,
                "eligible_sample_count": 1,
                "total_weighted_days": 31,
                "evaluated_weighted_days": 31,
                "beneficial_weighted_days": 31,
                "exposure_coverage_percent": 100,
                "climate_adaptation_rate_percent": 100,
                "average_skin_improvement_c": 0.5,
                "average_core_improvement_c": 0.1,
                "maximum_skin_improvement_c": 0.8,
                "samples": [],
            }
        ],
        completed_month_count=1,
        last_checkpoint_month=1,
        resumed_from_checkpoint=False,
        retry_count=0,
        error_message="Simulated interruption",
    )

    db_session.add(city_result)
    db_session.commit()

    db_session.refresh(batch)
    db_session.refresh(city_result)

    return SimpleNamespace(
        id=batch.id,
        batch=batch,
        city_result=city_result,
        session=db_session,
    )


@pytest.mark.integration
def test_retry_preserves_checkpoint_when_enabled(
    client,
    completed_partial_batch,
):
    session = completed_partial_batch.session
    batch = completed_partial_batch.batch
    city_result = completed_partial_batch.city_result

    # Verify that the fixture satisfies the retry endpoint preconditions.
    assert batch.status == "failed"
    assert city_result.status == "failed"
    assert city_result.monthly_json is not None
    assert len(city_result.monthly_json) == 1
    assert city_result.completed_month_count == 1
    assert city_result.last_checkpoint_month == 1

    original_monthly_json = (
        city_result.monthly_json.copy()
    )

    response = client.post(
        (
            "/api/v1/global-batches/"
            f"{batch.id}"
            "/retry-failed"
        )
    )

    assert response.status_code == 202, (
        response.text
    )

    session.expire_all()

    refreshed_result = session.get(
        GlobalCityResult,
        city_result.id,
    )

    assert refreshed_result is not None

    # Checkpoints must be preserved across a retry.
    assert refreshed_result.monthly_json is not None
    assert (
        refreshed_result.monthly_json
        == original_monthly_json
    )
    assert (
        refreshed_result.completed_month_count
        == 1
    )
    assert (
        refreshed_result.last_checkpoint_month
        == 1
    )
    assert (
        refreshed_result.resumed_from_checkpoint
        is True
    )


@pytest.mark.unit
def test_monthly_checkpoint_round_trip():
    sample = DailyAdaptationResult(
        sample_date_local=datetime(
            2025,
            1,
            15,
            12,
        ),
        weight_days=31,
        mean_air_temperature_c=32,
        maximum_air_temperature_c=36,
        mean_solar_radiation_w_m2=500,
        maximum_solar_radiation_w_m2=800,
        exposure_eligible=True,
        beneficial=True,
        average_skin_improvement_c=0.5,
        final_skin_improvement_c=0.6,
        average_core_improvement_c=0.1,
        maximum_skin_improvement_c=0.8,
        weather_from_cache=True,
    )

    result = MonthlyAdaptationResult(
        month=1,
        sampled_day_count=1,
        eligible_sample_count=1,
        total_weighted_days=31,
        evaluated_weighted_days=31,
        beneficial_weighted_days=31,
        exposure_coverage_percent=100,
        climate_adaptation_rate_percent=100,
        average_skin_improvement_c=0.5,
        average_core_improvement_c=0.1,
        maximum_skin_improvement_c=0.8,
        samples=[sample],
    )

    payload = result.model_dump(
        mode="json"
    )

    restored = (
        MonthlyAdaptationResult
        .model_validate(payload)
    )

    assert restored.month == 1
    assert restored.sampled_day_count == 1
    assert len(restored.samples) == 1
```

### File: `backend/tests/test_stage_8_observability.py`
```python
from datetime import timedelta
from types import SimpleNamespace
from uuid import uuid4

import pytest

from app.api import ops as ops_api
from app.core.time import utc_now
from app.models.global_batch import GlobalBatchJob, GlobalCityCheckpoint, GlobalCityResult
from app.schemas.global_batch import GlobalBatchCreate, MaterialInput, PersonInput
from app.schemas.ops import WorkerStatus
from app.services.checkpoints import CheckpointProvenance, load_resume_state
from app.services.global_batch_service import batch_progress_event, derive_lease_state
from app.services.job_state import BatchStatus, derive_batch_status


# --------------------------------------------------------------------------
# unit
# --------------------------------------------------------------------------
def make_request_json(city_id: str, *, start_month: int = 7, end_month: int = 12) -> dict:
    """Complete, schema-valid request so GlobalBatchDetail can re-validate it."""
    request = GlobalBatchCreate(
        city_ids=[city_id],
        year=2023,
        start_month=start_month,
        end_month=end_month,
        local_start_hour=12,  # belongs on the request, not PersonInput
        duration_minutes=120,
        output_interval_minutes=10,
        minimum_skin_improvement_c=0.2,
        person=PersonInput(
            met=2.0,
            body_surface_area_m2=1.8,
            initial_core_temperature_c=36.8,
            initial_skin_temperature_c=33.7,
        ),
        control_material=MaterialInput(
            name="Control",
            clothing_insulation_clo=0.5,
            solar_reflectance=0.3,
            solar_transmittance=0,
            infrared_emissivity=0.9,
            projected_solar_area_factor=0.25,
        ),
        rc_material=MaterialInput(
            name="RC",
            clothing_insulation_clo=0.4,
            solar_reflectance=0.92,
            solar_transmittance=0,
            infrared_emissivity=0.95,
            projected_solar_area_factor=0.25,
        ),
    )
    return request.model_dump(mode="json")


@pytest.mark.unit
def test_lease_state_is_derived_server_side():
    now = utc_now()
    assert derive_lease_state(None, None, now) == "none"
    assert derive_lease_state("w", None, now) == "none"
    assert derive_lease_state("w", now + timedelta(seconds=30), now) == "live"
    assert derive_lease_state("w", now - timedelta(seconds=1), now) == "expired"


@pytest.mark.unit
def test_progress_event_is_lightweight_and_carries_checkpoint_months():
    now = utc_now()
    city = SimpleNamespace(
        id="c1", city_id="dubai", status="running", stage="analyzing", progress=40,
        retry_count=1, completed_month_count=4, last_checkpoint_month=4,
        last_heartbeat_at=now, lease_owner="host:1:task", lease_expires_at=now + timedelta(minutes=2),
        error_message=None,
    )
    batch = SimpleNamespace(
        id="b1", celery_group_id=None, status="running", stage="analyzing_cities", progress=40,
        total_city_count=1, completed_city_count=0, failed_city_count=0, cancelled_city_count=0,
        summary_json=None, error_message=None, created_at=now, updated_at=now,
        started_at=now, completed_at=None, attempt=1, lease_owner=None, lease_expires_at=None,
        last_heartbeat_at=None, cancel_requested_at=None, city_results=[city],
    )

    event = batch_progress_event(batch, {"c1": [1, 2, 3, 4]})

    assert event.batch.attempt == 1
    assert event.cities[0].lease_state == "live"
    assert event.cities[0].checkpoint_months == [1, 2, 3, 4]
    assert "monthly_results" not in event.cities[0].model_dump()


@pytest.mark.unit
def test_derive_batch_status_matches_refresh_rules():
    assert derive_batch_status({"completed": 1}, 2, False) is None
    assert derive_batch_status({"completed": 2}, 2, False) == BatchStatus.COMPLETED
    assert derive_batch_status({"completed": 1, "failed": 1}, 2, False) == BatchStatus.PARTIAL_COMPLETED
    assert derive_batch_status({"failed": 2}, 2, False) == BatchStatus.FAILED
    assert derive_batch_status({"cancelled": 2}, 2, True) == BatchStatus.CANCELLED
    assert derive_batch_status({"completed": 1, "cancelled": 1}, 2, True) == BatchStatus.PARTIAL_COMPLETED


# --------------------------------------------------------------------------
# integration (PostgreSQL via the db_session / client fixtures)
# --------------------------------------------------------------------------

def seed_batch(session, *, start_month=7, end_month=12, checkpoint_months=(7, 8, 10)):
    request_json = make_request_json("dubai", start_month=start_month, end_month=end_month)
    provenance = CheckpointProvenance.for_request(GlobalBatchCreate.model_validate(request_json))

    batch = GlobalBatchJob(
        id=str(uuid4()), status="running", stage="analyzing_cities", progress=10,
        total_city_count=1, attempt=1, request_json=request_json,
    )
    session.add(batch)
    session.flush()

    city = GlobalCityResult(
        id=str(uuid4()), batch_id=batch.id, city_id="dubai", city_name="Dubai",
        country="United Arab Emirates", latitude=25.2, longitude=55.27,
        status="running", stage="analyzing", progress=30,
        lease_owner="host:1:task", lease_expires_at=utc_now() + timedelta(minutes=2),
        last_heartbeat_at=utc_now(),
    )
    session.add(city)
    session.flush()

    for month in checkpoint_months:
        session.add(GlobalCityCheckpoint(
            city_result_id=city.id, month=month, attempt=0,
            payload_json={"month": month, "sampled_day_count": 3, "skipped_samples": [], "samples": []},
            model_version=provenance.model_version,
            parameter_fingerprint=provenance.parameter_fingerprint,
            request_sha256=provenance.request_sha256,
        ))
    session.commit()
    return batch, city, provenance


@pytest.mark.integration
def test_resume_prefix_respects_start_month(db_session):
    _, city, provenance = seed_batch(db_session, start_month=7, checkpoint_months=(7, 8, 10))

    state = load_resume_state(db_session, city.id, start_month=7, provenance=provenance)

    assert state.next_month == 9  # hole at 9 -> resume there, discard 10
    assert [p["month"] for p in state.payloads] == [7, 8]


@pytest.mark.integration
def test_detail_and_checkpoint_endpoints_expose_stage_7_state(client, db_session):
    batch, city, _ = seed_batch(db_session)

    detail = client.get(f"/api/v1/global-batches/{batch.id}").json()
    row = detail["city_results"][0]
    assert detail["attempt"] == 1
    assert row["lease_state"] == "live"
    assert row["lease_owner"] == "host:1:task"
    assert row["checkpoint_months"] == [7, 8, 10]

    checkpoints = client.get(
        f"/api/v1/global-batches/{batch.id}/cities/{city.id}/checkpoints"
    ).json()
    assert checkpoints["start_month"] == 7
    assert checkpoints["resume_from_month"] == 9
    assert [item["month"] for item in checkpoints["items"]] == [7, 8, 10]
    assert len(checkpoints["items"][0]["payload_sha256"]) == 64

    assert client.get(
        f"/api/v1/global-batches/{batch.id}/cities/does-not-exist/checkpoints"
    ).status_code == 404


@pytest.mark.integration
def test_ops_status_reports_workers_and_leases(client, db_session, monkeypatch):
    seed_batch(db_session)
    monkeypatch.setattr(
        ops_api, "inspect_workers",
        lambda timeout=1.0: (True, [WorkerStatus(name="w1@host", active_task_count=1, reserved_task_count=0)]),
    )

    body = client.get("/api/v1/ops/status").json()

    assert body["broker_reachable"] is True
    assert body["worker_count"] == 1
    assert body["leases"]["running_cities"] >= 1
    assert body["leases"]["live_leases"] >= 1
    assert body["worst_case_recovery_seconds"] == body["lease_ttl_seconds"] + body["reaper_interval_seconds"]


@pytest.mark.integration
def test_ops_status_survives_broker_outage(client, monkeypatch):
    def broken_inspect(timeout=1.0):
        raise ConnectionError("redis down")

    # inspect_workers wraps exceptions itself; emulate by patching the Celery call.
    monkeypatch.setattr(ops_api.celery_app.control, "inspect", broken_inspect)

    body = client.get("/api/v1/ops/status").json()
    assert body["broker_reachable"] is False
    assert body["workers"] == []
```

### File: `backend/tests/test_stage_8_resume_benchmark.py`
```python
"""Stage 8 acceptance: resuming from monthly checkpoints is exact and cheap.

Fully offline. ``get_historical_weather_range`` is replaced by a deterministic
synthetic provider so the only cost measured is the thermal model.

Assertions
1. The uninterrupted run fetches one weather range per month.
2. A run that crashes after month N leaves exactly N checkpoints.
3. The resumed run fetches only the missing 12 - N months and reproduces the
   uninterrupted result exactly (monthly results and every annual metric).

Set RECORD_BENCHMARK=1 to write timings to docs/acceptance/stage-8-observability/.
"""

from __future__ import annotations

import gc
import hashlib
import json
import math
import os
from datetime import datetime, timedelta
from pathlib import Path
from time import perf_counter, process_time
from zoneinfo import ZoneInfo

import pytest

from app.core.cities import CityConfig
from app.schemas.global_batch import GlobalBatchCreate, MonthlyAdaptationResult
from app.schemas.weather import (
    WeatherPoint,
    WeatherQualityReport,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)
from app.services import climate_adaptation
from app.services.climate_adaptation import analyze_city_climate_adaptation
from app.services.weather import city_to_response, normalize_local_datetime, to_utc
from app.schemas.environment import EnvironmentAssumptions
from tests.helpers.environment import LEGACY, with_physical_variables

RECORD_PATH = (
    Path(__file__).resolve().parents[1]
    / "docs" / "acceptance" / "stage-8-observability" / "resume-benchmark.json"
)

CRASH_AFTER_MONTH = 4

ANNUAL_METRIC_KEYS = (
    "climate_adaptation_rate_percent",
    "exposure_coverage_percent",
    "annual_average_skin_improvement_c",
    "annual_average_core_improvement_c",
    "maximum_skin_improvement_c",
    "effective_cooling_hours",
    "sampled_day_count",
    "eligible_sample_count",
    "evaluated_weighted_days",
    "beneficial_weighted_days",
    "completed_month_count",
    "skin_improvement_p50_c",
    "skin_improvement_p90_c",
    "skin_improvement_p95_c",
    "core_improvement_p50_c",
    "core_improvement_p90_c",
    "core_improvement_p95_c",
    "heatwave_event_count",
    "longest_heatwave_days",
    "heatwave_events",
    "heat_stress",
    "two_sided_comfort",
)


class SyntheticWeatherProvider:
    """Deterministic hourly weather with a clear diurnal cycle. Counts calls."""

    def __init__(self) -> None:
        self.calls = 0
        self.extra_variables_seen: list[tuple[str, ...]] = []

    async def __call__(
        self, *, city, start_time_local, end_time_local, padding_hours=1,
        require_window_coverage=True, extra_variables: tuple[str, ...] = (),
    ) -> WeatherTimeSeries:
        self.calls += 1
        self.extra_variables_seen.append(tuple(extra_variables))

        tz = ZoneInfo(city.timezone)
        start = normalize_local_datetime(start_time_local, city.timezone)
        end = normalize_local_datetime(end_time_local, city.timezone)

        cursor = to_utc(start - timedelta(hours=padding_hours)).replace(minute=0, second=0, microsecond=0)
        stop = to_utc(end + timedelta(hours=padding_hours + 1))

        points: list[WeatherPoint] = []
        while cursor <= stop:
            local = cursor.astimezone(tz)
            hour = local.hour + local.minute / 60.0
            day_of_year = local.timetuple().tm_yday

            seasonal = 6.0 * math.sin(2.0 * math.pi * (day_of_year - 110) / 365.0)
            diurnal = 5.0 * math.sin(2.0 * math.pi * (hour - 9.0) / 24.0)
            temperature = 31.0 + seasonal + diurnal

            daylight = 6.0 <= hour <= 18.0
            ghi = 950.0 * math.sin(math.pi * (hour - 6.0) / 12.0) if daylight else 0.0

            points.append(
                WeatherPoint(
                    timestamp=local,
                    air_temperature_c=round(temperature, 3),
                    relative_humidity_percent=40.0,
                    wind_speed_m_s=2.5,
                    ghi_w_m2=round(ghi, 2),
                    direct_radiation_w_m2=round(ghi * 0.75, 2),
                    diffuse_radiation_w_m2=round(ghi * 0.25, 2),
                    dni_w_m2=round(ghi * 0.8, 2),
                )
            )
            cursor += timedelta(hours=1)

        if extra_variables:
            points = with_physical_variables(points)

        digest = hashlib.sha256(f"{city.id}|{start.isoformat()}|{end.isoformat()}".encode()).hexdigest()
        # delete the old line:  assert extra_variables == (), extra_variables

        return WeatherTimeSeries(
            city=city_to_response(city),
            requested_start_time=start,
            requested_end_time=end,
            points=points,
            source=WeatherSourceMetadata(
                provider="synthetic",
                dataset="stage-8-benchmark",
                model="synthetic",
                latitude=city.latitude,
                longitude=city.longitude,
                elevation_m=city.elevation_m,
                timezone=city.timezone,
                downloaded_at=start,
                from_cache=True,
                attribution="synthetic",
                payload_sha256=digest,
                quality=WeatherQualityReport(expected_step_seconds=3600, point_count=len(points)),
            ),
        )


def make_request(
    person, control_material, rc_material,
    environment_assumptions: EnvironmentAssumptions = LEGACY,
) -> GlobalBatchCreate:
    return GlobalBatchCreate(
        name="Stage 8 resume benchmark",
        city_ids=["dubai"],
        year=2023,
        start_month=1,
        end_month=12,
        analysis_resolution="representative",
        sample_days_per_month=1,
        local_start_hour=12,
        duration_minutes=60,
        output_interval_minutes=10,
        person=person,
        control_material=control_material,
        rc_material=rc_material,
        environment_assumptions=environment_assumptions,
    )


@pytest.mark.benchmark
@pytest.mark.asyncio
async def test_resume_recomputes_only_missing_months_and_matches_uninterrupted(
    monkeypatch, person, control_material, rc_material
):
    provider = SyntheticWeatherProvider()
    monkeypatch.setattr(climate_adaptation, "get_historical_weather_range", provider)

    request = make_request(person, control_material, rc_material)

    # --- 1. uninterrupted reference run -------------------------------------
    gc.collect()
    started = perf_counter()
    cpu_started = process_time()
    full = await analyze_city_climate_adaptation(city_id="dubai", request=request)
    full_cpu_seconds = process_time() - cpu_started
    full_seconds = perf_counter() - started

    assert provider.calls == 12
    assert set(provider.extra_variables_seen) == {()}
    assert full["completed_month_count"] == 12

    # --- 2. crash after CRASH_AFTER_MONTH -----------------------------------
    saved: list[MonthlyAdaptationResult] = []

    def checkpoint_then_crash(monthly, completed_month, _completed_sample_count):
        saved[:] = [m.model_copy(deep=True) for m in monthly]
        if completed_month == CRASH_AFTER_MONTH:
            raise RuntimeError("simulated worker crash")

    provider.calls = 0
    with pytest.raises(RuntimeError, match="simulated worker crash"):
        await analyze_city_climate_adaptation(
            city_id="dubai", request=request, checkpoint_callback=checkpoint_then_crash
        )

    assert provider.calls == CRASH_AFTER_MONTH
    assert [m.month for m in saved] == list(range(1, CRASH_AFTER_MONTH + 1))

    # --- 3. resume from the saved checkpoints -------------------------------
    provider.calls = 0
    stages: list[str] = []
    gc.collect()
    started = perf_counter()
    cpu_started = process_time()
    resumed = await analyze_city_climate_adaptation(
        city_id="dubai",
        request=request,
        initial_monthly_results=saved,
        progress_callback=lambda _progress, stage: stages.append(stage),
    )
    resumed_cpu_seconds = process_time() - cpu_started
    resumed_seconds = perf_counter() - started

    assert provider.calls == 12 - CRASH_AFTER_MONTH, "resume must not refetch checkpointed months"
    assert sum(s.startswith("restored_checkpoint_") for s in stages) == CRASH_AFTER_MONTH

    # Exactness: resumed == uninterrupted, month by month and metric by metric.
    assert resumed["monthly_results"] == full["monthly_results"]
    for key in ANNUAL_METRIC_KEYS:
        assert resumed[key] == full[key], key

    # Known Stage 7 limitation, documented: restored months carry no weather
    # payload hash because no weather was fetched for them.
    restored_hashes = resumed["data_quality"]["monthly_weather_payload_sha256"]
    assert set(restored_hashes) == {f"{m:02d}" for m in range(CRASH_AFTER_MONTH + 1, 13)}

    # Cost: the resumed run should scale with the missing months, not the year.
    # Measure process CPU time after gc.collect() so shared CI VM hypervisor pauses
    # or accumulated gen-2 garbage from earlier tests do not skew sub-second runs.
    expected_fraction = (12 - CRASH_AFTER_MONTH) / 12
    assert resumed_cpu_seconds < full_cpu_seconds * (expected_fraction + 0.35), (
        f"resume CPU took {resumed_cpu_seconds:.3f}s vs full CPU {full_cpu_seconds:.3f}s "
        f"(wall: {resumed_seconds:.2f}s vs {full_seconds:.2f}s)"
    )

    if os.environ.get("RECORD_BENCHMARK") == "1":
        RECORD_PATH.parent.mkdir(parents=True, exist_ok=True)
        RECORD_PATH.write_text(
            json.dumps(
                {
                    "recorded_at": datetime.now().astimezone().isoformat(),
                    "crash_after_month": CRASH_AFTER_MONTH,
                    "full_run_seconds": round(full_seconds, 3),
                    "resumed_run_seconds": round(resumed_seconds, 3),
                    "months_restored": CRASH_AFTER_MONTH,
                    "months_computed": 12 - CRASH_AFTER_MONTH,
                    "weather_fetches_full": 12,
                    "weather_fetches_resumed": 12 - CRASH_AFTER_MONTH,
                    "resumed_equals_full": True,
                },
                indent=2,
            ),
            encoding="utf-8",
        )
```

### File: `backend/tests/test_stage_9_leases_and_provenance.py`
```python
"""Stage 9: single-job leases, owner-guarded checkpoint writes, provenance."""

from datetime import datetime, timedelta
from uuid import uuid4

import pytest
from sqlalchemy import select

from app.models.global_batch import GlobalBatchJob, GlobalCityCheckpoint, GlobalCityResult
from app.models.simulation_job import SimulationJob
from app.schemas.global_batch import GlobalBatchCreate
from app.services.checkpoints import CheckpointProvenance, load_resume_state, upsert_month_checkpoint
from app.services.job_state import IllegalTransition, assert_city_transition, assert_job_transition
from app.services.leases import (
    acquire_city_lease,
    acquire_job_lease,
    heartbeat_city_lease,
    heartbeat_job_lease,
)
from tests.test_stage_8_observability import make_request_json


# --- unit ---------------------------------------------------------------

@pytest.mark.unit
def test_job_transitions():
    assert_job_transition("queued", "running")
    assert_job_transition("running", "queued")      # reaper
    assert_job_transition("cancelling", "completed")
    for current in ("completed", "failed", "cancelled"):
        with pytest.raises(IllegalTransition):
            assert_job_transition(current, "running")


@pytest.mark.unit
def test_failed_city_may_be_retried():
    assert_city_transition("failed", "queued")
    with pytest.raises(IllegalTransition):
        assert_city_transition("completed", "queued")


@pytest.mark.unit
def test_request_hash_ignores_non_physics_fields():
    base = GlobalBatchCreate.model_validate(make_request_json("dubai"))
    renamed = base.model_copy(update={"name": "other", "resume_from_checkpoint": False, "execution_profile": "large"})
    changed = base.model_copy(update={"duration_minutes": 60})

    assert CheckpointProvenance.for_request(base) == CheckpointProvenance.for_request(renamed)
    assert CheckpointProvenance.for_request(base) != CheckpointProvenance.for_request(changed)


# --- integration ----------------------------------------------------------

def seed_job(session, **overrides) -> SimulationJob:
    values = {
        "id": str(uuid4()), "city_id": "dubai", "status": "queued",
        "stage": "queued", "progress": 0, "request_json": {},
    }
    values.update(overrides)
    job = SimulationJob(**values)
    session.add(job)
    session.commit()
    return job


@pytest.mark.integration
def test_job_lease_is_exclusive_and_terminal_rows_cannot_be_acquired(db_session):
    job = seed_job(db_session)

    assert acquire_job_lease(db_session, job.id, "worker-a") is True
    assert acquire_job_lease(db_session, job.id, "worker-b") is False   # live lease
    assert acquire_job_lease(db_session, job.id, "worker-a") is True    # re-entrant

    db_session.refresh(job)
    assert job.status == "running"

    done = seed_job(db_session, status="completed")
    assert acquire_job_lease(db_session, done.id, "worker-a") is False  # never resurrect


@pytest.mark.integration
def test_job_heartbeat_by_non_owner_is_rejected_and_rolled_back(db_session):
    job = seed_job(db_session)
    acquire_job_lease(db_session, job.id, "worker-a")

    assert heartbeat_job_lease(db_session, job.id, "worker-b", progress=50) is False
    db_session.refresh(job)
    assert job.progress == 0
    assert job.lease_owner == "worker-a"


def seed_city(session, *, start_month=7, end_month=12):
    batch = GlobalBatchJob(
        id=str(uuid4()), status="running", stage="analyzing_cities", progress=0,
        total_city_count=1, request_json=make_request_json("dubai", start_month=start_month, end_month=end_month),
    )
    session.add(batch)
    session.flush()
    city = GlobalCityResult(
        id=str(uuid4()), batch_id=batch.id, city_id="dubai", city_name="Dubai",
        country="United Arab Emirates", latitude=25.2, longitude=55.27,
        status="queued", stage="queued", progress=0,
    )
    session.add(city)
    session.commit()
    return batch, city


@pytest.mark.integration
def test_checkpoint_write_requires_lease_and_rolls_back_with_lost_heartbeat(db_session):
    batch, city = seed_city(db_session)
    city_id = city.id
    request = GlobalBatchCreate.model_validate(batch.request_json)
    provenance = CheckpointProvenance.for_request(request)
    payload = {"month": 7, "sampled_day_count": 1, "skipped_samples": [], "samples": []}

    # No lease at all: nothing staged.
    assert upsert_month_checkpoint(
        db_session, city_result_id=city_id, owner="ghost", month=7, attempt=0,
        payload=payload, provenance=provenance,
    ) is False

    acquire_city_lease(db_session, city_id, "worker-a")

    # Staged by the owner but the heartbeat is attempted by someone else:
    # the rollback must discard the staged row.
    assert upsert_month_checkpoint(
        db_session, city_result_id=city_id, owner="worker-a", month=7, attempt=0,
        payload=payload, provenance=provenance,
    ) is True
    assert heartbeat_city_lease(db_session, city_id, "worker-b", last_checkpoint_month=7) is False
    assert db_session.scalar(select(GlobalCityCheckpoint).where(GlobalCityCheckpoint.city_result_id == city_id)) is None

    # Owner path: row and heartbeat land together.
    assert upsert_month_checkpoint(
        db_session, city_result_id=city_id, owner="worker-a", month=7, attempt=0,
        payload=payload, provenance=provenance,
    ) is True
    assert heartbeat_city_lease(db_session, city_id, "worker-a", last_checkpoint_month=7) is True
    row = db_session.scalar(select(GlobalCityCheckpoint).where(GlobalCityCheckpoint.city_result_id == city_id))
    assert row.model_version == provenance.model_version
    assert row.parameter_fingerprint == provenance.parameter_fingerprint


@pytest.mark.integration
def test_resume_discards_rows_with_foreign_provenance(db_session):
    batch, city = seed_city(db_session)
    request = GlobalBatchCreate.model_validate(batch.request_json)
    good = CheckpointProvenance.for_request(request)

    def add(month, **override):
        db_session.add(GlobalCityCheckpoint(
            city_result_id=city.id, month=month, attempt=0,
            payload_json={"month": month, "sampled_day_count": 1, "skipped_samples": [], "samples": []},
            model_version=override.get("model_version", good.model_version),
            parameter_fingerprint=override.get("parameter_fingerprint", good.parameter_fingerprint),
            request_sha256=override.get("request_sha256", good.request_sha256),
        ))

    add(7)
    add(8)
    add(9, model_version="0.0.1")   # written by an older model
    add(10)                          # valid, but behind the mismatch
    add(11, model_version=None, parameter_fingerprint=None, request_sha256=None)  # legacy
    db_session.commit()

    state = load_resume_state(db_session, city.id, start_month=7, provenance=good)

    assert state.next_month == 9
    assert [p["month"] for p in state.payloads] == [7, 8]
    assert [d["month"] for d in state.discarded] == [9, 10, 11]
    assert "model_version" in state.discarded[0]["reason"]
    assert "not contiguous" in state.discarded[1]["reason"]
    assert "legacy" in state.discarded[2]["reason"]


@pytest.mark.integration
def test_retry_without_resume_deletes_checkpoint_rows(client, db_session):
    batch, city = seed_city(db_session)
    request = GlobalBatchCreate.model_validate(batch.request_json)
    provenance = CheckpointProvenance.for_request(request)
    db_session.add(GlobalCityCheckpoint(
        city_result_id=city.id, month=7, attempt=0,
        payload_json={"month": 7, "sampled_day_count": 1, "skipped_samples": [], "samples": []},
        model_version=provenance.model_version,
        parameter_fingerprint=provenance.parameter_fingerprint,
        request_sha256=provenance.request_sha256,
    ))
    batch.status = "failed"
    batch.request_json = {**batch.request_json, "resume_from_checkpoint": False}
    city.status = "failed"
    db_session.commit()

    from app.api import global_batches as api
    from types import SimpleNamespace
    api_submit = lambda *, city_results, queue_name: SimpleNamespace(  # noqa: E731
        id="g", results=[SimpleNamespace(id=f"t-{r.city_id}") for r in city_results]
    )
    original = api.submit_city_tasks
    api.submit_city_tasks = api_submit
    try:
        response = client.post(f"/api/v1/global-batches/{batch.id}/retry-failed")
    finally:
        api.submit_city_tasks = original

    assert response.status_code == 202, response.text
    db_session.expire_all()
    assert db_session.scalar(select(GlobalCityCheckpoint).where(GlobalCityCheckpoint.city_result_id == city.id)) is None
    assert db_session.get(GlobalCityResult, city.id).status == "queued"
```

### File: `backend/tests/test_surrogate_assist.py`
```python
import numpy as np
import pytest
from pydantic import ValidationError

from app.schemas.optimization import DecisionVariable, MetricConstraint, OptimizationCreate
from app.schemas.simulation import MaterialInput, PersonInput
from app.services.optimization.objective import INFEASIBLE_OFFSET, ObjectiveFunction
from app.services.optimization.service import assisted_budgets, estimate_optimization, physics_de_budget
from app.services.optimization.surrogate_assist import (
    kernel_correction,
    select_infill,
    surrogate_scores,
    trust_box,
    update_radius,
)


def _request(**overrides) -> OptimizationCreate:
    payload = dict(
        city_id="guangzhou",
        person=PersonInput(),
        control_material=MaterialInput(name="c"),
        base_material=MaterialInput(name="b"),
        requirement_map=None,
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.3, upper=0.98),
            DecisionVariable(name="infrared_emissivity", lower=0.5, upper=0.99),
        ],
        constraints=[MetricConstraint(metric="peak_core_temperature_c", threshold=38.0)],
    )
    payload.update(overrides)
    return OptimizationCreate(**payload)


def test_trust_box_is_clipped_to_unit_cube():
    low, high = trust_box([0.9, 0.1], 0.3)
    assert np.allclose(low, [0.6, 0.0])
    assert np.allclose(high, [1.0, 0.4])


@pytest.mark.parametrize(
    "ratio,edge,expected",
    [(None, False, 0.25), (0.1, True, 0.25), (0.5, True, 0.5),
     (0.9, False, 0.5), (0.9, True, 1.0)],
)
def test_update_radius(ratio, edge, expected):
    assert update_radius(0.5, ratio, edge) == pytest.approx(expected)


def test_select_infill_respects_order_separation_and_exclusion():
    points = np.array([[0.5, 0.5], [0.51, 0.5], [0.9, 0.9], [0.1, 0.1]])
    scores = np.array([1.0, 0.5, 2.0, 3.0])
    assert select_infill(points, scores, 3, min_distance=0.05) == [1, 2, 3]
    assert select_infill(
        points, scores, 1, min_distance=0.05,
        exclude=np.array([[0.5, 0.5], [0.51, 0.5]])
    ) == [2]


def test_kernel_correction_shrinks_with_distance():
    archive = np.array([[0.0, 0.0]])
    residuals = np.array([[1.5]])
    near_far = kernel_correction(
        np.array([[0.0, 0.0], [1.0, 1.0]]),
        archive,
        residuals,
        length=0.1,
    )
    assert near_far[0, 0] == pytest.approx(1.0)
    assert abs(near_far[1, 0]) < 1e-12


def test_surrogate_scores_pessimistic_constraint_bound():
    request = _request()
    objective = ObjectiveFunction(request, reference=2.0)
    predicted = {
        "skin_excess_degree_hours": (np.array([1.5]), np.array([1.4]), np.array([1.6])),
        "peak_core_temperature_c": (np.array([37.9]), np.array([37.8]), np.array([38.1]),
        ),
    }
    parameters = [{"solar_reflectance": 0.98, "infrared_emissivity": 0.99}]
    point = surrogate_scores(predicted, request, objective, parameters, "point")
    pessimistic = surrogate_scores(predicted, request, objective, parameters, "pessimistic")
    assert point[0] < INFEASIBLE_OFFSET
    assert pessimistic[0] == pytest.approx(INFEASIBLE_OFFSET + 0.1, abs=1e-9)


def test_assisted_requires_model_and_lhs():
    with pytest.raises(ValidationError):
        _request(search_mode="surrogate_assisted")
    with pytest.raises(ValidationError):
        _request(
            search_mode="surrogate_assisted",
            surrogate_model_id="m",
            initialization="surrogate",
        )


def test_assisted_budget_is_a_fraction_of_physics_de():
    request = _request(search_mode="surrogate_assisted", surrogate_model_id="m")
    estimate = estimate_optimization(request)
    assert estimate.optimizer_evaluation_budget == sum(assisted_budgets(request))
    assert estimate.optimizer_evaluation_budget <= 0.3 * physics_de_budget(request)


def test_stop_reasons_used_by_the_search_are_declared():
    import inspect
    import re

    from app.services.optimization import surrogate_assist as module

    source = inspect.getsource(module.AssistedSearch.run)
    used = set(re.findall(r'stop(?:, fallback)? = "(\w+)"', source))
    assert used and used <= set(module.STOP_REASONS)

```

### File: `backend/tests/test_surrogate_assist_search.py`
```python
"""Stage 21: AssistedSearch.run integration checks with an analytic surrogate."""

from types import SimpleNamespace

import numpy as np
import pytest

from app.schemas.optimization import OptimizationObjective, SurrogateSearchReport
from app.services.optimization.evaluator import MaterialEvaluator
from app.services.optimization.objective import ObjectiveFunction
from app.services.optimization.runner import DifferentialEvolutionOutcome
from app.services.optimization.search_space import build_search_space
from app.services.optimization.service import execute_optimization, physics_de_budget
from app.services.optimization.surrogate_assist import (
    STOP_REASONS,
    AssistedSearch,
    physics_fallback_report,
)
from tests.test_optimization import AnalyticEvaluator, make_request


class CachingAnalyticEvaluator(AnalyticEvaluator):
    def __init__(self):
        super().__init__()
        self._cache = {}

    def vector(self, parameters):
        return [float(parameters[name]) for name in self.names]

    def evaluate(self, x):
        key = tuple(round(float(v), 12) for v in x)
        if key not in self._cache:
            self._cache[key] = (self.parameters(x), super().evaluate(x))
        return self._cache[key][1]

    def cached_points(self):
        return list(self._cache.values())


class FakeSurrogate:
    targets = ["skin_excess_degree_hours", "mean_skin_cooling_c"]

    def __init__(self, bias=None):
        self.bias = bias or (lambda rho, eps: np.full_like(rho, 0.02))
        self.prediction_rows = 0

    def predict(self, points):
        points = np.atleast_2d(np.asarray(points, dtype=float))
        rho, eps = points[:, 0], points[:, 1]
        dose = (rho - 0.8) ** 2 + (eps - 0.9) ** 2 + self.bias(rho, eps)
        cooling = rho + eps
        self.prediction_rows += len(points)
        return np.ones(len(points), dtype=bool), {
            "skin_excess_degree_hours": (dose, dose - 0.05, dose + 0.05),
            "mean_skin_cooling_c": (cooling, cooling - 0.05, cooling + 0.05),
        }


def assisted_request(person, control_material, rc_material, **overrides):
    payload = dict(
        objective=OptimizationObjective(metric="skin_excess_degree_hours", sense="minimize"),
        constraints=[],
        requirement_map=None,
        population_multiplier=10,
        max_generations=30,
        secondary_demand_weight=0.0,
        search_mode="surrogate_assisted",
        surrogate_model_id="fake",
    )
    payload.update(overrides)
    return make_request(person, control_material, rc_material, **payload)


def run(request, evaluator, surrogate, *, monitor_threshold, with_baseline=True):
    space = build_search_space(request)
    reference = 0.0
    if with_baseline:
        baseline = evaluator.evaluate(evaluator.vector({
            "solar_reflectance": 0.92,
            "infrared_emissivity": 0.95,
        }))
        reference = baseline.skin_excess_degree_hours
    objective = ObjectiveFunction(request, reference=reference)
    report = SurrogateSearchReport(strategy="surrogate_assisted", model_id="fake")
    records = []
    search = AssistedSearch(surrogate, request.surrogate_assist, report, monitor_threshold=monitor_threshold)
    outcome, report = search.run(
        evaluator, request, space=space, objective=objective, on_generation=records.append,
    )
    return outcome, report, records


@pytest.mark.unit
def test_assisted_search_finds_the_physics_optimum(person, control_material, rc_material):
    request = assisted_request(person, control_material, rc_material)
    evaluator = CachingAnalyticEvaluator()
    outcome, report, records = run(request, evaluator, FakeSurrogate(), monitor_threshold=0.2)

    assert report.strategy == "surrogate_assisted"
    assert report.rounds and report.stop_reason in STOP_REASONS
    assert np.allclose(outcome.x, [0.8, 0.9], atol=0.03)
    assert report.assisted_physics_evaluations <= request.surrogate_assist.physics_budget
    total = report.assisted_physics_evaluations + report.polish_physics_evaluations
    assert total < 0.3 * physics_de_budget(request)
    assert [r.generation for r in records] == list(range(1, len(records) + 1))


@pytest.mark.unit
def test_persistent_surrogate_error_switches_to_physics_de(person, control_material, rc_material):
    request = assisted_request(
        person, control_material, rc_material,
        population_multiplier=4, max_generations=2,
    )
    noisy = FakeSurrogate(
        bias=lambda rho, eps: 3.0 * np.sin(40.0 * rho) * np.cos(40.0 * eps),
    )
    _, report, _ = run(
        request, CachingAnalyticEvaluator(), noisy, monitor_threshold=0.01,
    )
    assert report.stop_reason in {"surrogate_unreliable", "stalled", "trust_region_converged"}
    assert report.strategy in {"surrogate_assisted", "physics_fallback"}


@pytest.mark.unit
def test_physics_fallback_report(person, control_material, rc_material):
    request = assisted_request(person, control_material, rc_material)
    report = physics_fallback_report(request, "in-domain weight share 0.10 is below 0.5", model_id="m")
    assert report.strategy == "physics_fallback"
    assert report.model_id == "m"
    assert report.stop_reason.startswith("fallback:")
    assert report.physics_de_equivalent_evaluations == physics_de_budget(request)

```

### File: `backend/tests/test_surrogate_core.py`
```python
from datetime import date

import numpy as np
import pandas as pd
import pytest
from pydantic import ValidationError

from app.schemas.optimization import DecisionVariable
from app.schemas.surrogate import SurrogateDatasetCreate, SurrogatePredictRequest, SurrogateTrainingCreate
from app.services.optimization import evaluator as evaluator_module
from app.services.surrogate.features import WEATHER_FEATURES, weather_features
from app.services.surrogate.generation import LABEL_COLUMNS, frame_columns, generate_chunk
from app.services.surrogate.inference import domain_violations, predict_from_weather
from app.services.surrogate.sampling import sample_materials
from app.services.surrogate.training import build_bundle, season_label, train_and_validate
from app.services.weather_interpolation import WeatherInterpolator
from tests.helpers.environment import LEGACY
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider

RHO = DecisionVariable(name="solar_reflectance", lower=0.3, upper=0.98)
EPS = DecisionVariable(name="infrared_emissivity", lower=0.05, upper=0.99)


def make_spec(person, control_material, rc_material, **overrides) -> SurrogateDatasetCreate:
    payload = dict(city_ids=["dubai", "guangzhou", "lhasa", "sydney"], year=2023, months=[7],
                   sample_days_per_month=1, local_start_hour=12, duration_minutes=120,
                   output_interval_minutes=10, person=person, control_material=control_material,
                   base_material=rc_material, environment_assumptions=LEGACY,
                   variables=[RHO, EPS], material_count=16)
    payload.update(overrides)
    return SurrogateDatasetCreate(**payload)


# --- spec, sampling, features ---------------------------------------------

@pytest.mark.unit
def test_material_count_must_be_power_of_two(person, control_material, rc_material):
    with pytest.raises(ValidationError, match="power of two"):
        make_spec(person, control_material, rc_material, material_count=100)


@pytest.mark.unit
def test_sampling_is_deterministic_and_rejects_impossible_garments(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material, material_count=64, variables=[
        DecisionVariable(name="solar_reflectance", lower=0.5, upper=1.0),
        DecisionVariable(name="solar_transmittance", lower=0.0, upper=0.5),
    ])
    first, rejected = sample_materials(spec)
    second, _ = sample_materials(spec)
    assert [m.parameters for m in first] == [m.parameters for m in second]
    assert rejected > 0 and len(first) + rejected == 64
    assert all(m.parameters["solar_reflectance"] + m.parameters["solar_transmittance"] <= 1 + 1e-6 for m in first)


@pytest.mark.unit
def test_weather_features_are_complete(hourly_weather):
    features = weather_features(WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY), 120)
    assert set(features) == set(WEATHER_FEATURES)
    assert features["air_temperature_max_c"] >= features["air_temperature_mean_c"]
    assert features["sky_temperature_mean_c"] < features["air_temperature_mean_c"]


@pytest.mark.unit
@pytest.mark.parametrize(("month", "latitude", "season"),
                         [(1, 25.0, "DJF"), (1, -33.0, "JJA"), (7, -12.0, "DJF"), (10, 1.0, "SON")])
def test_season_is_hemisphere_adjusted(month, latitude, season):
    assert season_label(month, latitude) == season


# --- generation (offline physics) -------------------------------------------

@pytest.mark.integration
@pytest.mark.asyncio
async def test_chunk_generation_is_deterministic(monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", SyntheticWeatherProvider())
    spec = make_spec(person, control_material, rc_material, duration_minutes=60)

    first = await generate_chunk(spec, "dubai", 7)
    second = await generate_chunk(spec, "dubai", 7)

    assert list(first.frame.columns) == frame_columns(spec)
    assert len(first.frame) == 16
    assert np.isfinite(first.frame[list(LABEL_COLUMNS)].to_numpy(dtype=float)).all()
    assert first.simulation_count == 18  # control + anchor + 16 materials (Stage 15)
    pd.testing.assert_frame_equal(first.frame, second.frame)


# --- training and inference on a synthetic response surface ------------------

def synthetic_frame(seed: int = 0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []
    for city, latitude in (("a", 25.0), ("b", 10.0), ("c", -20.0), ("d", 40.0)):
        for month in range(1, 13):
            for day in (5, 20):
                weather = {name: float(rng.normal()) for name in WEATHER_FEATURES}
                weather["air_temperature_mean_c"] = 30 + 5 * np.sin(month / 12 * 2 * np.pi) * np.sign(latitude) + rng.normal()
                for index in range(16):
                    rho, eps = rng.uniform(0.3, 0.98), rng.uniform(0.05, 0.99)
                    y = 2 * rho + 0.4 * eps + 0.05 * (weather["air_temperature_mean_c"] - 30) + rng.normal(0, 0.02)
                    rows.append({"city_id": city, "latitude": latitude, "month": month,
                                 "sample_date": f"2023-{month:02d}-{day:02d}", "weight_days": 15,
                                 "material_index": index, **weather, "solar_reflectance": rho,
                                 "infrared_emissivity": eps, **{t: y for t in LABEL_COLUMNS}})
    return pd.DataFrame(rows)


def fast_training(**overrides) -> SurrogateTrainingCreate:
    payload = dict(dataset_id="d", targets=["mean_skin_cooling_c"], max_iter=60, min_samples_leaf=10,
                   mae_thresholds={"mean_skin_cooling_c": 0.2}, minimum_in_domain_share=0.0)
    payload.update(overrides)
    return SurrogateTrainingCreate(**payload)


@pytest.mark.unit
def test_training_reports_all_splits_and_accepts_learnable_surface(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    outcome = train_and_validate(synthetic_frame(), spec, fast_training())

    splits = {s.split: s for s in outcome.report.splits}
    assert set(splits) == {"grouped_kfold", "leave_one_city", "leave_one_season"}
    assert splits["leave_one_city"].fold_count == 4
    assert splits["leave_one_city"].metrics[0].mae < 0.15
    assert 0.5 < splits["leave_one_city"].metrics[0].interval_coverage <= 1.0
    assert outcome.report.passed
    assert outcome.feature_ranges["solar_reflectance"] == (0.3, 0.98)


@pytest.fixture
def bundle(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    outcome = train_and_validate(synthetic_frame(), spec, fast_training(validation_splits=[]))
    result = build_bundle(outcome, spec=spec, training=fast_training(), model_id="m", dataset_id="d")
    result["feature_ranges"].update({name: (-1e9, 1e9) for name in WEATHER_FEATURES})
    result["context_domain"] = None
    return result


@pytest.mark.unit
def test_domain_violations_ignore_missing_features():
    assert domain_violations({"a": 0.5, "b": float("nan")}, {"a": (0, 1), "b": (0, 1)}) == []
    assert domain_violations({"a": 1.5}, {"a": (0, 1)}) == ["a"]


@pytest.mark.unit
def test_out_of_domain_point_falls_back_to_physics(bundle, hourly_weather):
    request = SurrogatePredictRequest(city_id="dubai", sample_date=date(2023, 7, 15), materials=[
        {"solar_reflectance": 0.9, "infrared_emissivity": 0.9},
        {"solar_reflectance": 0.995, "infrared_emissivity": 0.9},
        {"solar_reflectance": 0.9, "made_up": 1.0},
    ])
    response = predict_from_weather(bundle=bundle, model_id="m", model_name="t", accepted=True,
                                    request=request, weather=hourly_weather)
    inside, outside, invalid = response.predictions

    assert inside.source == "surrogate" and inside.physics is None
    surrogate = inside.surrogate["mean_skin_cooling_c"]
    assert surrogate.lower <= surrogate.value <= surrogate.upper
    assert not outside.within_domain and outside.source == "physics"
    assert outside.surrogate is None and outside.physics is not None
    assert outside.out_of_domain_features == ["solar_reflectance"]
    assert not invalid.valid and invalid.source == "none" and invalid.surrogate is None
    assert response.physics_evaluations == 1


@pytest.mark.unit
def test_rejected_model_never_reports_surrogate_source(bundle, hourly_weather):
    request = SurrogatePredictRequest(city_id="dubai", sample_date=date(2023, 7, 15),
                                      materials=[{"solar_reflectance": 0.9, "infrared_emissivity": 0.9}])
    response = predict_from_weather(bundle=bundle, model_id="m", model_name="t", accepted=False,
                                    request=request, weather=hourly_weather)
    assert response.predictions[0].source == "physics"
    assert response.predictions[0].surrogate is None
    assert response.predictions[0].physics is not None
    assert any("validation thresholds" in w for w in response.warnings)

    # Diagnostic mode="both" keeps surrogate alongside physics while preserving authoritative source="physics"
    both_request = request.model_copy(update={"mode": "both"})
    both_response = predict_from_weather(bundle=bundle, model_id="m", model_name="t", accepted=False,
                                         request=both_request, weather=hourly_weather)
    assert both_response.predictions[0].source == "physics"
    assert both_response.predictions[0].surrogate is not None
    assert both_response.predictions[0].physics is not None


@pytest.mark.unit
def test_stale_model_is_flagged(bundle, hourly_weather):
    stale_bundle = {**bundle, "model_version": "0.0.0"}
    request = SurrogatePredictRequest(city_id="dubai", sample_date=date(2023, 7, 15),
                                      materials=[{"solar_reflectance": 0.9, "infrared_emissivity": 0.9}],
                                      physics_fallback=False)
    response = predict_from_weather(bundle=stale_bundle, model_id="m", model_name="t", accepted=True,
                                    request=request, weather=hourly_weather)
    assert response.stale and response.predictions[0].source == "none"
    assert response.predictions[0].surrogate is None
    
from app.services.surrogate.training import conformal_margin


@pytest.mark.unit
def test_conformal_margin_widens_undercovering_interval():
    y = np.linspace(-1.0, 1.0, 101)
    lower, upper = np.full(101, -0.5), np.full(101, 0.5)
    margin = conformal_margin(y, lower, upper, alpha=0.2)
    covered = np.mean((y >= lower - margin) & (y <= upper + margin))
    assert margin > 0 and covered >= 0.8
```

### File: `backend/tests/test_surrogate_stage14.py`
```python
from contextlib import nullcontext
from datetime import timedelta

import numpy as np
import pandas as pd
import pytest

from app.core.time import utc_now
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel
from app.services.surrogate.features import DERIVED_FEATURES, derived_features, material_quantities, weather_features
from app.services.surrogate.inference import in_domain_mask
from app.services.surrogate.registry import SurrogateArtifactOutdatedError, load_bundle, save_bundle
from app.services.surrogate.sampling import sample_materials
from app.services.surrogate.training import add_feature_set, feature_columns_for, train_and_validate
from app.services.two_node import MODEL_VERSION
from app.services.weather_interpolation import WeatherInterpolator
from app.worker import surrogate_tasks
from tests.helpers.environment import LEGACY
from tests.test_surrogate_core import fast_training, make_spec, synthetic_frame


@pytest.mark.unit
def test_deployed_estimators_are_conformally_calibrated(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    outcome = train_and_validate(synthetic_frame(), spec,
                                 fast_training(feature_set="base", validation_splits=["leave_one_city"]))
    margin = outcome.estimators["mean_skin_cooling_c"].margin
    assert margin != 0.0  # Stage 13 bug: always 0 in the bundle
    assert outcome.report.conformal_margins["mean_skin_cooling_c"] == pytest.approx(margin, abs=1e-6)


@pytest.mark.unit
def test_physics_informed_feature_set_adds_derived_columns(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    outcome = train_and_validate(synthetic_frame(), spec, fast_training(validation_splits=[]))
    assert outcome.feature_columns == feature_columns_for(spec, "physics_informed")
    assert set(DERIVED_FEATURES) <= set(outcome.feature_columns)
    assert not set(DERIVED_FEATURES) & set(outcome.feature_ranges)  # domain box excludes derived features


@pytest.mark.unit
def test_training_and_inference_derive_identical_features(person, control_material, rc_material, hourly_weather):
    spec = make_spec(person, control_material, rc_material)
    materials, _ = sample_materials(spec)
    weather = weather_features(WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY), 120)

    frame = pd.DataFrame([{"material_index": m.index, **weather, **m.parameters} for m in materials])
    trained = add_feature_set(frame, spec, "physics_informed")

    table = pd.DataFrame([{**weather, **m.parameters} for m in materials])
    quantities = pd.DataFrame([material_quantities(m.material) for m in materials])
    served = derived_features(pd.concat([table, quantities], axis=1),
                              person=spec.person, assumptions=spec.environment_assumptions)

    np.testing.assert_allclose(trained[list(DERIVED_FEATURES)].to_numpy(), served.to_numpy(), rtol=1e-12)
    assert (trained["absorbed_solar_proxy_w_m2"] >= 0).all()
    assert trained["sky_exchange_proxy_w_m2"].gt(0).all()  # sky colder than air


@pytest.mark.unit
def test_frame_rows_from_another_spec_are_rejected(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    frame = synthetic_frame().assign(material_index=999)
    with pytest.raises(ValueError, match="does not produce"):
        add_feature_set(frame, spec, "physics_informed")


@pytest.mark.unit
def test_in_domain_mask_matches_scalar_check():
    frame = pd.DataFrame({"a": [0.5, 1.5, np.nan], "b": [0.0, 0.0, 2.0]})
    mask = in_domain_mask(frame, {"a": (0.0, 1.0), "b": (0.0, 1.0), "c": (0.0, 1.0)})
    assert mask.tolist() == [True, False, False]


@pytest.mark.unit
def test_format_one_bundle_is_reported_as_outdated(tmp_path):
    path = tmp_path / "old.joblib"
    sha = save_bundle({"format": 1}, path)
    with pytest.raises(SurrogateArtifactOutdatedError, match="retrain"):
        load_bundle(str(path), sha)


@pytest.mark.integration
def test_reaper_requeues_stuck_chunk_and_fails_stuck_training(db_session, monkeypatch, person,
                                                             control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    dataset = SurrogateDataset(name="d", status="running", spec_json=spec.model_dump(mode="json"),
                               context_sha256="x" * 64, model_version=MODEL_VERSION,
                               parameter_fingerprint="y" * 64, total_chunks=1, valid_material_count=16)
    db_session.add(dataset)
    db_session.flush()
    old = utc_now() - timedelta(days=1)
    chunk = SurrogateDatasetChunk(dataset_id=dataset.id, city_id="dubai", year=2023, month=7,
                                  status="running", attempt=1, started_at=old)
    model = SurrogateModel(name="m", dataset_id=dataset.id, status="training", training_spec_json={},
                           spec_json={}, targets_json=[], context_sha256="x" * 64,
                           model_version=MODEL_VERSION, parameter_fingerprint="y" * 64, started_at=old)
    db_session.add_all([chunk, model])
    db_session.commit()

    calls: list[dict] = []
    monkeypatch.setattr(surrogate_tasks, "SessionLocal", lambda: nullcontext(db_session))
    monkeypatch.setattr(surrogate_tasks.generate_dataset_chunk_task, "apply_async", lambda **kw: calls.append(kw))

    surrogate_tasks.reap_stuck_surrogate_work()

    db_session.refresh(chunk)
    db_session.refresh(model)
    assert chunk.status == "queued"
    assert calls == [{"args": [chunk.id], "queue": "surrogate"}]
    assert model.status == "failed" and "resubmit" in model.error_message
```

### File: `backend/tests/test_two_node.py`
```python
import math

import pytest

from app.services.two_node import simulate_material, calculate_fluxes


@pytest.mark.unit
def test_simulation_returns_expected_number_of_points(
    environment,
    person,
    control_material,
):
    result = simulate_material(
        duration_minutes=120,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=control_material,
    )

    assert len(result.time_series) == 121
    assert result.time_series[0].minute == 0
    assert result.time_series[-1].minute == 120


@pytest.mark.unit
def test_initial_temperatures_are_preserved(
    environment,
    person,
    control_material,
):
    result = simulate_material(
        duration_minutes=60,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=control_material,
    )

    initial = result.time_series[0]

    assert initial.core_temperature_c == pytest.approx(
        person.initial_core_temperature_c,
        abs=1e-4,
    )

    assert initial.skin_temperature_c == pytest.approx(
        person.initial_skin_temperature_c,
        abs=1e-4,
    )


@pytest.mark.unit
def test_all_temperatures_are_finite(
    environment,
    person,
    control_material,
):
    result = simulate_material(
        duration_minutes=120,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=control_material,
    )

    for point in result.time_series:
        assert math.isfinite(
            point.core_temperature_c
        )
        assert math.isfinite(
            point.skin_temperature_c
        )


@pytest.mark.unit
def test_temperature_stays_in_broad_physiological_range(
    environment,
    person,
    control_material,
):
    result = simulate_material(
        duration_minutes=120,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=control_material,
    )

    for point in result.time_series:
        assert 30.0 < point.core_temperature_c < 43.0
        assert 15.0 < point.skin_temperature_c < 45.0


@pytest.mark.unit
def test_energy_balance_residual_is_small(
    environment,
    person,
    control_material,
):
    result = simulate_material(
        duration_minutes=120,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=control_material,
    )

    assert (
        result.diagnostics
        .normalized_residual_percent
        < 1.0
    )


@pytest.mark.unit
def test_rc_material_reduces_skin_temperature(
    environment,
    person,
    control_material,
    rc_material,
):
    control = simulate_material(
        duration_minutes=120,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=control_material,
    )

    rc = simulate_material(
        duration_minutes=120,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=rc_material,
    )

    assert (
        rc.final_skin_temperature_c
        < control.final_skin_temperature_c
    )


@pytest.mark.unit
def test_identical_materials_produce_identical_results(
    environment,
    person,
    control_material,
):
    first = simulate_material(
        duration_minutes=60,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=control_material,
    )

    second = simulate_material(
        duration_minutes=60,
        output_interval_minutes=1,
        environment=environment,
        person=person,
        material=control_material,
    )

    assert (
        first.final_core_temperature_c
        == pytest.approx(
            second.final_core_temperature_c,
            abs=1e-8,
        )
    )

    assert (
        first.final_skin_temperature_c
        == pytest.approx(
            second.final_skin_temperature_c,
            abs=1e-8,
        )
    )
    
@pytest.mark.unit
def test_absorbed_solar_raises_clothing_surface_temperature(
    environment, person, control_material
):
    sunlit = calculate_fluxes(36.8, 33.7, environment, person, control_material)
    shaded = calculate_fluxes(
        36.8, 33.7,
        environment.model_copy(update={"solar_radiation_w_m2": 0.0}),
        person, control_material,
    )

    assert sunlit.clothing_surface_temperature_c > shaded.clothing_surface_temperature_c


@pytest.mark.unit
def test_surface_re_emits_part_of_the_absorbed_solar(
    environment, person, control_material
):
    """ADR 0005: the extra surface losses caused by S_abs lie strictly between
    0 and S_abs, so only a fraction of the absorbed solar reaches the skin."""
    sunlit = calculate_fluxes(36.8, 33.7, environment, person, control_material)
    shaded = calculate_fluxes(
        36.8, 33.7,
        environment.model_copy(update={"solar_radiation_w_m2": 0.0}),
        person, control_material,
    )

    extra_surface_losses = (
        sunlit.convection + sunlit.longwave_radiation
    ) - (shaded.convection + shaded.longwave_radiation)

    assert 0.0 < extra_surface_losses < sunlit.solar_absorbed_by_textile
    assert sunlit.evaporation == pytest.approx(shaded.evaporation)


@pytest.mark.unit
def test_deprecated_absorbed_fraction_is_ignored(environment, person, control_material):
    baseline = simulate_material(30, 1, environment, person, control_material)
    altered = simulate_material(
        30, 1, environment, person,
        control_material.model_copy(update={"absorbed_solar_to_body_fraction": 0.9}),
    )

    assert altered.final_skin_temperature_c == pytest.approx(
        baseline.final_skin_temperature_c, abs=1e-9
    )
    
@pytest.mark.unit
def test_energy_diagnostics_do_not_depend_on_output_interval(environment, person, control_material):
    fine = simulate_material(120, 1, environment, person, control_material)
    coarse = simulate_material(120, 30, environment, person, control_material)

    assert coarse.diagnostics.integrated_net_heat_j_m2 == pytest.approx(
        fine.diagnostics.integrated_net_heat_j_m2, abs=1e-3
    )
    assert coarse.diagnostics.normalized_residual_percent == pytest.approx(
        fine.diagnostics.normalized_residual_percent, abs=1e-6
    )
    assert coarse.peak_skin_temperature_c == pytest.approx(fine.peak_skin_temperature_c, abs=1e-4)
    assert coarse.diagnostics.diagnostic_interval_seconds == 60.0


@pytest.mark.unit
def test_output_interval_does_not_change_trajectory(environment, person, control_material):
    fine = simulate_material(120, 1, environment, person, control_material)
    coarse = simulate_material(120, 10, environment, person, control_material)
    by_minute = {p.minute: p for p in fine.time_series}
    for p in coarse.time_series:
        assert p.skin_temperature_c == pytest.approx(by_minute[p.minute].skin_temperature_c, abs=1e-6)
```

### File: `backend/tests/test_weather_api.py`
```python
from datetime import datetime

import pytest

from app.api import weather as weather_api
from app.schemas.weather_pipeline import MAX_WEATHER_HISTORY_MINUTES
from app.schemas.weather import (
    CityResponse,
    WeatherPoint,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)

@pytest.fixture
def weather_series() -> WeatherTimeSeries:
    return WeatherTimeSeries(
        city=CityResponse(
            id="dubai",
            name="Dubai",
            country="United Arab Emirates",
            latitude=25.25,
            longitude=55.25,
            elevation_m=12.0,
            timezone="Asia/Dubai",
            climate_type="hot_arid",
        ),
        requested_start_time=datetime(
            2025,
            7,
            15,
            10,
            0,
        ),
        requested_end_time=datetime(
            2025,
            7,
            15,
            12,
            0,
        ),
        points=[
            WeatherPoint(
                timestamp=datetime(
                    2025,
                    7,
                    15,
                    10,
                    0,
                ),
                air_temperature_c=38.0,
                relative_humidity_percent=40.0,
                wind_speed_m_s=1.5,
                ghi_w_m2=700.0,
                direct_radiation_w_m2=520.0,
                diffuse_radiation_w_m2=180.0,
                dni_w_m2=750.0,
            ),
            WeatherPoint(
                timestamp=datetime(
                    2025,
                    7,
                    15,
                    11,
                    0,
                ),
                air_temperature_c=39.0,
                relative_humidity_percent=38.0,
                wind_speed_m_s=2.0,
                ghi_w_m2=800.0,
                direct_radiation_w_m2=620.0,
                diffuse_radiation_w_m2=180.0,
                dni_w_m2=820.0,
            ),
        ],
        source=WeatherSourceMetadata(
            provider="Open-Meteo",
            dataset="Historical Weather API",
            model="ERA5",
            latitude=25.25,
            longitude=55.25,
            elevation_m=12.0,
            timezone="Asia/Dubai",
            downloaded_at=datetime(
                2025,
                7,
                15,
                13,
                0,
            ),
            from_cache=False,
            attribution="Weather data by Open-Meteo",
        ),
    )

@pytest.mark.unit
def test_weather_cities_endpoint(client):
    response = client.get(
        "/api/v1/weather/cities"
    )

    assert response.status_code == 200

    payload = response.json()

    assert len(payload) >= 3

    city_ids = {
        city["id"]
        for city in payload
    }

    assert {
        "dubai",
        "guangzhou",
        "lhasa",
    }.issubset(city_ids)

@pytest.mark.unit
def test_weather_history_endpoint(
    client,
    monkeypatch,
    weather_series,
):
    async def fake_get_historical_weather(
        **kwargs,
    ):
        return weather_series

    monkeypatch.setattr(
        weather_api,
        "get_historical_weather",
        fake_get_historical_weather,
    )

    response = client.get(
        "/api/v1/weather/history",
        params={
            "city_id": "dubai",
            "start_time_local": (
                "2025-07-15T10:00:00"
            ),
            "duration_minutes": 120,
        },
    )

    assert response.status_code == 200

    payload = response.json()

    assert payload["city"]["id"] == "dubai"
    assert len(payload["points"]) == 2

    assert (
        payload["points"][0]["air_temperature_c"]
        == pytest.approx(38.0)
    )

    assert payload["source"]["from_cache"] is False

@pytest.mark.unit
def test_weather_history_rejects_unknown_city(
    client,
    monkeypatch,
):
    def fake_get_city(city_id):
        raise ValueError(
            f"City not supported: {city_id}"
        )

    monkeypatch.setattr(
        weather_api,
        "get_city",
        fake_get_city,
    )

    response = client.get(
        "/api/v1/weather/history",
        params={
            "city_id": "unknown",
            "start_time_local": (
                "2025-07-15T10:00:00"
            ),
            "duration_minutes": 120,
        },
    )

    assert response.status_code == 422

    assert (
        "City not supported"
        in response.json()["detail"]
    )


@pytest.mark.unit
def test_weather_history_converts_service_error_to_502(
    client,
    monkeypatch,
):
    async def fake_get_historical_weather(
        **kwargs,
    ):
        raise RuntimeError(
            "Open-Meteo unavailable"
        )

    monkeypatch.setattr(
        weather_api,
        "get_historical_weather",
        fake_get_historical_weather,
    )

    response = client.get(
        "/api/v1/weather/history",
        params={
            "city_id": "dubai",
            "start_time_local": (
                "2025-07-15T10:00:00"
            ),
            "duration_minutes": 120,
        },
    )

    assert response.status_code == 502
    assert response.json()["detail"] == (
        "Open-Meteo unavailable"
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "duration",
    [
        0,
        MAX_WEATHER_HISTORY_MINUTES + 1,
    ],
)
def test_weather_history_validates_duration(
    client,
    duration,
):
    response = client.get(
        "/api/v1/weather/history",
        params={
            "city_id": "dubai",
            "start_time_local": (
                "2025-07-15T10:00:00"
            ),
            "duration_minutes": duration,
        },
    )

    assert response.status_code == 422
```

### File: `backend/tests/test_weather_extras.py`
```python
from datetime import date

import pytest

from app.core.cities import get_city
from app.services.weather import build_request_params, parse_weather_points

STAGE10_HOURLY = (
    "temperature_2m,relative_humidity_2m,wind_speed_10m,shortwave_radiation,"
    "direct_radiation,diffuse_radiation,direct_normal_irradiance"
)


@pytest.mark.unit
def test_default_request_is_byte_identical_to_stage10():
    params = build_request_params(get_city("dubai"), date(2023, 7, 1), date(2023, 7, 2))
    assert params["hourly"] == STAGE10_HOURLY  # cache key and golden payload hash depend on it


@pytest.mark.unit
def test_extra_variables_are_appended_sorted():
    params = build_request_params(get_city("dubai"), date(2023, 7, 1), date(2023, 7, 2),
                                  extra_variables=("soil_temperature_0_to_7cm", "cloud_cover"))
    assert params["hourly"].endswith(",cloud_cover,soil_temperature_0_to_7cm")
    with pytest.raises(ValueError):
        build_request_params(get_city("dubai"), date(2023, 7, 1), date(2023, 7, 2),
                             extra_variables=("snowfall",))


@pytest.mark.unit
def test_parse_optional_variables_with_nulls():
    base = {name: [1.0, 2.0] for name in STAGE10_HOURLY.split(",")}
    payload = {
        "utc_offset_seconds": 14400,
        "hourly": {"time": ["2023-07-01T00:00", "2023-07-01T01:00"], **base,
                   "cloud_cover": [10.0, None], "soil_temperature_0_to_7cm": [35.0, 34.5]},
    }
    points = parse_weather_points(payload, get_city("dubai"))
    assert points[0].cloud_cover_percent == 10.0
    assert points[1].cloud_cover_percent is None
    assert points[1].soil_temperature_c == 34.5
```

### File: `backend/tests/test_weather_interpolation.py`
```python
from datetime import datetime
from zoneinfo import ZoneInfo
from tests.helpers.environment import LEGACY


import pytest

from app.schemas.weather import (
    CityResponse,
    WeatherPoint,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)
from app.services.weather_interpolation import (
    WeatherInterpolator,
)


@pytest.fixture
def weather_series():
    timezone = ZoneInfo("Asia/Dubai")

    start = datetime(
        2025,
        7,
        15,
        10,
        0,
        tzinfo=timezone,
    )

    return WeatherTimeSeries(
        city=CityResponse(
            id="dubai",
            name="Dubai",
            country="United Arab Emirates",
            latitude=25.2048,
            longitude=55.2708,
            elevation_m=16,
            timezone="Asia/Dubai",
            climate_type="hot_dry",
        ),
        requested_start_time=start,
        requested_end_time=start.replace(
            hour=12
        ),
        points=[
            WeatherPoint(
                timestamp=start.replace(hour=9),
                air_temperature_c=36,
                relative_humidity_percent=45,
                wind_speed_m_s=1,
                ghi_w_m2=500,
                direct_radiation_w_m2=400,
                diffuse_radiation_w_m2=100,
                dni_w_m2=700,
            ),
            WeatherPoint(
                timestamp=start.replace(hour=10),
                air_temperature_c=38,
                relative_humidity_percent=40,
                wind_speed_m_s=2,
                ghi_w_m2=700,
                direct_radiation_w_m2=550,
                diffuse_radiation_w_m2=150,
                dni_w_m2=800,
            ),
            WeatherPoint(
                timestamp=start.replace(hour=11),
                air_temperature_c=40,
                relative_humidity_percent=35,
                wind_speed_m_s=3,
                ghi_w_m2=900,
                direct_radiation_w_m2=700,
                diffuse_radiation_w_m2=200,
                dni_w_m2=900,
            ),
            WeatherPoint(
                timestamp=start.replace(hour=12),
                air_temperature_c=42,
                relative_humidity_percent=30,
                wind_speed_m_s=4,
                ghi_w_m2=1000,
                direct_radiation_w_m2=800,
                diffuse_radiation_w_m2=200,
                dni_w_m2=950,
            ),
        ],
        source=WeatherSourceMetadata(
            provider="test",
            dataset="test",
            model="test",
            latitude=25.2,
            longitude=55.2,
            elevation_m=16,
            timezone="Asia/Dubai",
            downloaded_at=start,
            from_cache=False,
            attribution="test",
        ),
    )


@pytest.mark.unit
def test_weather_interpolation_at_start(
    weather_series,
):
    interpolator = (
        WeatherInterpolator.from_series(
            weather_series, assumptions=LEGACY
        )
    )

    environment = interpolator.environment_at(
        0
    )

    assert (
        environment.air_temperature_c
        == pytest.approx(38)
    )

    assert (
        environment.solar_radiation_w_m2
        == pytest.approx(700)
    )


@pytest.mark.unit
def test_weather_interpolation_at_half_hour(
    weather_series,
):
    interpolator = (
        WeatherInterpolator.from_series(
            weather_series, assumptions=LEGACY
        )
    )

    environment = interpolator.environment_at(
        1800
    )

    assert (
        environment.air_temperature_c
        == pytest.approx(39)
    )

    assert (
        environment.wind_speed_m_s
        == pytest.approx(2.5)
    )

    assert (
        environment.solar_radiation_w_m2
        == pytest.approx(800)
    )

import numpy as np


@pytest.mark.unit
def test_environment_clamps_negative_wind_and_solar():
    interpolator = WeatherInterpolator(
        relative_seconds=np.array(
            [0.0, 3600.0]
        ),
        temperatures=np.array(
            [30.0, 30.0]
        ),
        humidities=np.array(
            [50.0, 50.0]
        ),
        wind_speeds=np.array(
            [-2.0, -1.0]
        ),
        ghi_values=np.array(
            [-100.0, -50.0]
        ),
        assumptions=LEGACY
    )

    environment = interpolator.environment_at(
        1800
    )

    assert environment.wind_speed_m_s == 0
    assert (
        environment.solar_radiation_w_m2
        == 0
    )
    assert (
        environment.mean_radiant_temperature_c
        == pytest.approx(30.0)
    )


@pytest.mark.unit
def test_mean_radiant_temperature_increase_is_capped():
    interpolator = WeatherInterpolator(
        relative_seconds=np.array(
            [0.0, 3600.0]
        ),
        temperatures=np.array(
            [30.0, 30.0]
        ),
        humidities=np.array(
            [50.0, 50.0]
        ),
        wind_speeds=np.array(
            [1.0, 1.0]
        ),
        ghi_values=np.array(
            [1500.0, 1500.0]
        ),
        assumptions=LEGACY
    )

    environment = interpolator.environment_at(
        0
    )
    
    assert (
        environment.solar_radiation_w_m2
        == pytest.approx(1500.0)
    )
    
    assert (
        environment.mean_radiant_temperature_c
        == pytest.approx(45.0)
    )

from app.services.weather_interpolation import (
    InterpolationOutOfRangeError,
    WeatherInterpolator,
)
from app.services.weather_quality import WeatherInsufficientCoverageError


@pytest.mark.unit
def test_interpolation_outside_range_raises(weather_series):
    interpolator = WeatherInterpolator.from_series(weather_series, assumptions=LEGACY)

    with pytest.raises(InterpolationOutOfRangeError):
        interpolator.environment_at(24 * 60 * 60)

    with pytest.raises(InterpolationOutOfRangeError):
        interpolator.environment_at(-2 * 60 * 60)


@pytest.mark.unit
def test_interpolation_at_exact_boundaries_is_allowed(weather_series):
    interpolator = WeatherInterpolator.from_series(weather_series, assumptions=LEGACY)

    first = interpolator.environment_at(-3600)   # 09:00 point
    last = interpolator.environment_at(7200)     # 12:00 point

    assert first.air_temperature_c == pytest.approx(36.0)
    assert last.air_temperature_c == pytest.approx(42.0)


@pytest.mark.unit
def test_from_series_rejects_series_not_covering_requested_window(
    weather_series,
):
    truncated = weather_series.model_copy(
        update={"points": weather_series.points[:-1]}  # ends 11:00, needs 12:00
    )

    with pytest.raises(WeatherInsufficientCoverageError):
        WeatherInterpolator.from_series(truncated, assumptions=LEGACY)
```

### File: `backend/tests/test_weather_quality.py`
```python
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pytest

from app.schemas.weather import WeatherPoint
from app.services.weather_quality import (
    WeatherDuplicateConflictError,
    WeatherGapInWindowError,
    WeatherInsufficientCoverageError,
    WeatherNaiveTimestampError,
    ensure_window_covered,
    normalize_timeline,
)


TZ = ZoneInfo("Asia/Dubai")
BASE = datetime(2023, 7, 15, 9, tzinfo=TZ)


def make_point(timestamp: datetime, temperature: float = 30.0) -> WeatherPoint:
    return WeatherPoint(
        timestamp=timestamp,
        air_temperature_c=temperature,
        relative_humidity_percent=40.0,
        wind_speed_m_s=2.0,
        ghi_w_m2=600.0,
        direct_radiation_w_m2=450.0,
        diffuse_radiation_w_m2=150.0,
        dni_w_m2=700.0,
    )


def hourly(count: int, *, skip: set[int] = frozenset()) -> list[WeatherPoint]:
    return [
        make_point(BASE + timedelta(hours=index), 30.0 + index)
        for index in range(count)
        if index not in skip
    ]


@pytest.mark.unit
def test_unsorted_input_is_sorted_and_noted():
    points = list(reversed(hourly(4)))

    cleaned, report = normalize_timeline(points)

    assert [p.timestamp for p in cleaned] == sorted(p.timestamp for p in points)
    assert report.was_sorted is False
    assert any("not sorted" in note for note in report.notes)


@pytest.mark.unit
def test_identical_duplicate_is_removed():
    points = hourly(3) + [make_point(BASE + timedelta(hours=1), 31.0)]

    cleaned, report = normalize_timeline(points)

    assert len(cleaned) == 3
    assert report.duplicates_removed == 1


@pytest.mark.unit
def test_conflicting_duplicate_is_rejected():
    points = hourly(3) + [make_point(BASE + timedelta(hours=1), 99.0)]

    with pytest.raises(WeatherDuplicateConflictError):
        normalize_timeline(points)


@pytest.mark.unit
def test_naive_timestamp_is_rejected():
    naive = make_point(datetime(2023, 7, 15, 9))

    with pytest.raises(WeatherNaiveTimestampError):
        normalize_timeline([naive])


@pytest.mark.unit
def test_gap_is_reported_but_not_raised_by_normalize():
    cleaned, report = normalize_timeline(hourly(6, skip={3}))

    assert len(cleaned) == 5
    assert len(report.gaps) == 1
    assert report.gaps[0].missing_steps == 1
    assert report.expected_step_seconds == 3600


@pytest.mark.unit
def test_window_with_gap_inside_is_rejected():
    cleaned, report = normalize_timeline(hourly(6, skip={3}))

    with pytest.raises(WeatherGapInWindowError):
        ensure_window_covered(
            cleaned,
            window_start=BASE + timedelta(hours=1),
            window_end=BASE + timedelta(hours=4),
            step_seconds=report.expected_step_seconds,
        )


@pytest.mark.unit
def test_window_outside_gap_is_accepted():
    cleaned, report = normalize_timeline(hourly(6, skip={5}))

    ensure_window_covered(
        cleaned,
        window_start=BASE + timedelta(hours=1),
        window_end=BASE + timedelta(hours=3),
        step_seconds=report.expected_step_seconds,
    )


@pytest.mark.unit
def test_missing_tail_is_rejected():
    cleaned, report = normalize_timeline(hourly(4))  # 09:00 .. 12:00

    with pytest.raises(WeatherInsufficientCoverageError, match="does not cover"):
        ensure_window_covered(
            cleaned,
            window_start=BASE + timedelta(hours=1),
            window_end=BASE + timedelta(hours=3, minutes=1),
            step_seconds=report.expected_step_seconds,
        )


@pytest.mark.unit
def test_exact_boundaries_are_accepted():
    cleaned, report = normalize_timeline(hourly(4))

    ensure_window_covered(
        cleaned,
        window_start=BASE,
        window_end=BASE + timedelta(hours=3),
        step_seconds=report.expected_step_seconds,
    )
```

### File: `backend/tests/test_weather_service.py`
```python
from datetime import datetime

import pytest

from app.core.cities import get_city
from app.services.weather import (
    get_historical_weather,
)


OPEN_METEO_RESPONSE = {
    "latitude": 25.25,
    "longitude": 55.25,
    "elevation": 12.0,
    "timezone": "Asia/Dubai",
    "utc_offset_seconds": 14400,
    "hourly": {
        "time": [
            "2025-07-15T09:00",
            "2025-07-15T10:00",
            "2025-07-15T11:00",
            "2025-07-15T12:00",
            "2025-07-15T13:00",
        ],
        "temperature_2m": [
            36.0,
            38.0,
            39.0,
            40.0,
            40.5,
        ],
        "relative_humidity_2m": [
            45.0,
            40.0,
            38.0,
            35.0,
            34.0,
        ],
        "wind_speed_10m": [
            1.0,
            1.5,
            2.0,
            2.5,
            2.0,
        ],
        "shortwave_radiation": [
            500.0,
            700.0,
            800.0,
            900.0,
            850.0,
        ],
        "direct_radiation": [
            350.0,
            520.0,
            620.0,
            700.0,
            650.0,
        ],
        "diffuse_radiation": [
            150.0,
            180.0,
            180.0,
            200.0,
            200.0,
        ],
        "direct_normal_irradiance": [
            600.0,
            750.0,
            820.0,
            880.0,
            830.0,
        ],
    },
}


@pytest.mark.integration
@pytest.mark.asyncio
async def test_historical_weather_with_mock(
    monkeypatch,
):
    async def mock_request_open_meteo(
        params,
    ):
        return OPEN_METEO_RESPONSE, False

    monkeypatch.setattr(
        "app.services.weather.request_open_meteo",
        mock_request_open_meteo,
    )

    city = get_city("dubai")

    result = await get_historical_weather(
        city=city,
        start_time_local=datetime(
            2025,
            7,
            15,
            10,
            0,
        ),
        duration_minutes=120,
    )

    assert result.city.id == "dubai"
    assert len(result.points) >= 2
    assert result.source.from_cache is False
    assert (
        result.points[1]
        .air_temperature_c
        == pytest.approx(38.0)
    )
```

### File: `backend/tests/test_weather_simulation.py`
```python
from datetime import datetime
from types import SimpleNamespace

import pytest

from app.schemas.simulation import (
    WeatherSimulationRequest,
)
from app.services import weather_simulation
from app.services.environment_model import required_weather_variables


class FakeWeatherSimulationResponse(
    SimpleNamespace
):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)


@pytest.mark.unit
@pytest.mark.asyncio
async def test_execute_weather_simulation(
    monkeypatch,
    person,
    control_material,
    rc_material,
):
    request = WeatherSimulationRequest(
        city_id="dubai",
        start_time_local=datetime(
            2025,
            7,
            15,
            10,
            0,
        ),
        duration_minutes=120,
        output_interval_minutes=1,
        person=person,
        control_material=control_material,
        rc_material=rc_material,
    )

    city = SimpleNamespace(
        id="dubai",
        name="Dubai",
    )
    weather = object()

    control_result = SimpleNamespace(
        time_series=[
            SimpleNamespace(
            minute=0,
            skin_temperature_c=35.0,
            core_temperature_c=37.5,
            ),
            SimpleNamespace(
            minute=60,
            skin_temperature_c=36.0,
            core_temperature_c=38.0,
            ),
        ],
        final_skin_temperature_c=36.0,
        final_core_temperature_c=38.0,
    )

    rc_result = SimpleNamespace(
        time_series=[
            SimpleNamespace(
            minute=0,
            skin_temperature_c=33.0,
            core_temperature_c=37.0,
            ),
            SimpleNamespace(
            minute=60,
            skin_temperature_c=34.0,
            core_temperature_c=37.5,
            ),
        ],
        final_skin_temperature_c=34.0,
        final_core_temperature_c=37.5,
    )

    get_city_calls = []
    weather_calls = []
    simulation_calls = []
    assumption_calls = []
    
    def fake_get_city(city_id):
        get_city_calls.append(city_id)
        return city

    async def fake_get_historical_weather(
        *,
        city,
        start_time_local,
        duration_minutes,
        extra_variables: tuple[str, ...] = (),
    ):
        # The request's assumptions decide which extra variables are fetched.
        assert tuple(extra_variables) == required_weather_variables(
            request.environment_assumptions
        ), extra_variables
        weather_calls.append(
            {
                "city": city,
                "start_time_local": start_time_local,
                "duration_minutes": duration_minutes,
            }
        )
        return weather

    def fake_simulate_material_with_weather(
        *,
        duration_minutes,
        output_interval_minutes,
        weather,
        person,
        material,
        assumptions=None,
    ):
        simulation_calls.append(material.name)
        assumption_calls.append(assumptions)
        
        if material.name == control_material.name:
            return control_result

        return rc_result

    monkeypatch.setattr(
        weather_simulation,
        "get_city",
        fake_get_city,
    )
    monkeypatch.setattr(
        weather_simulation,
        "get_historical_weather",
        fake_get_historical_weather,
    )
    monkeypatch.setattr(
        weather_simulation,
        "simulate_material_with_weather",
        fake_simulate_material_with_weather,
    )
    monkeypatch.setattr(
        weather_simulation,
        "WeatherSimulationResponse",
        FakeWeatherSimulationResponse,
    )

    progress_events = []

    result = await (
        weather_simulation
        .execute_weather_simulation(
            request,
            progress_callback=lambda progress, stage: (
                progress_events.append(
                    (progress, stage)
                )
            ),
        )
    )

    assert get_city_calls == ["dubai"]

    assert len(weather_calls) == 1
    assert (
        weather_calls[0]["duration_minutes"]
        == 120
    )

    assert simulation_calls == [
        control_material.name,
        rc_material.name,
    ]

    assert assumption_calls == [
        request.environment_assumptions,
        request.environment_assumptions,
    ]
    
    assert progress_events == [
        (10, "downloading_weather"),
        (
            30,
            "running_control_simulation",
        ),
        (
            65,
            "running_radiative_cooling_simulation",
        ),
        (90, "generating_summary"),
    ]

    assert result.city == "Dubai"
    assert result.control is control_result
    assert (
        result.radiative_cooling
        is rc_result
    )

    assert (
        result.summary
        .final_skin_temperature_improvement_c
        == pytest.approx(2.0)
    )
    assert (
        result.summary
        .final_core_temperature_improvement_c
        == pytest.approx(0.5)
    )
    assert (
        result.summary
        .average_skin_temperature_improvement_c
        == pytest.approx(2.0)
    )


@pytest.mark.unit
@pytest.mark.asyncio
async def test_execute_weather_simulation_without_callback(
    monkeypatch,
    person,
    control_material,
    rc_material,
):
    request = WeatherSimulationRequest(
        city_id="dubai",
        start_time_local=datetime(
            2025,
            7,
            15,
            10,
            0,
        ),
        duration_minutes=1,
        output_interval_minutes=1,
        person=person,
        control_material=control_material,
        rc_material=rc_material,
    )

    city = SimpleNamespace(
        id="dubai",
        name="Dubai",
    )
    weather = object()

    scenario = SimpleNamespace(
        time_series=[
            SimpleNamespace(
            minute=0,
            skin_temperature_c=34.0,
            core_temperature_c=37.0,
            )
        ],
        final_skin_temperature_c=34.0,
        final_core_temperature_c=37.0,
    )

    monkeypatch.setattr(
        weather_simulation,
        "get_city",
        lambda city_id: city,
    )

    async def fake_weather(**kwargs):
        return weather

    monkeypatch.setattr(
        weather_simulation,
        "get_historical_weather",
        fake_weather,
    )
    monkeypatch.setattr(
        weather_simulation,
        "simulate_material_with_weather",
        lambda **kwargs: scenario,
    )
    monkeypatch.setattr(
        weather_simulation,
        "WeatherSimulationResponse",
        FakeWeatherSimulationResponse,
    )

    result = await (
        weather_simulation
        .execute_weather_simulation(
            request,
            progress_callback=None,
        )
    )

    assert result.city == "Dubai"
    assert (
        result.summary
        .final_skin_temperature_improvement_c
        == 0
    )
```

### File: `backend/tests/test_weather_timeline_stage6.py`
```python
from datetime import datetime, timedelta, timezone

import pytest

from app.core.cities import CityConfig
from app.services.weather import parse_weather_points, get_historical_weather
from app.services.weather_quality import WeatherGapInWindowError, normalize_timeline


BERLIN = CityConfig(
    id="berlin", name="Berlin", country="Germany", latitude=52.52, longitude=13.41,
    elevation_m=34.0, timezone="Europe/Berlin", climate_type="test",
)


def hourly_payload(times, offset_seconds, **overrides):
    n = len(times)
    hourly = {
        "time": times,
        "temperature_2m": [20.0 + i for i in range(n)],
        "relative_humidity_2m": [50.0] * n,
        "wind_speed_10m": [2.0] * n,
        "shortwave_radiation": [100.0] * n,
        "direct_radiation": [60.0] * n,
        "diffuse_radiation": [40.0] * n,
        "direct_normal_irradiance": [70.0] * n,
    }
    hourly.update(overrides)
    return {"utc_offset_seconds": offset_seconds, "hourly": hourly}


@pytest.mark.unit
def test_dst_fall_back_day_parses_without_duplicate_conflict():
    # 2023-10-29 Europe/Berlin: 02:00 occurs twice in wall-clock time.
    # Open-Meteo renders the day with one fixed offset (+7200 s here), so the
    # 24 strings are 24 distinct instants when parsed with that offset.
    times = [f"2023-10-29T{h:02d}:00" for h in range(24)]
    points = parse_weather_points(hourly_payload(times, 7200), BERLIN)

    instants = [p.timestamp.timestamp() for p in points]
    assert len(set(instants)) == 24
    assert all(b - a == 3600 for a, b in zip(instants, instants[1:]))

    cleaned, report = normalize_timeline(points, expected_step_seconds=3600)
    assert report.duplicates_removed == 0
    assert report.gaps == []


@pytest.mark.unit
@pytest.mark.asyncio
async def test_two_hourly_data_is_reported_as_gaps_not_as_normal_step(monkeypatch):
    # Every other hour missing: inference would call this a clean 2 h series.
    times = [f"2023-07-15T{h:02d}:00" for h in range(0, 24, 2)]

    async def fake_request(params):
        return hourly_payload(times, 14400), True

    monkeypatch.setattr("app.services.weather.request_open_meteo", fake_request)

    from app.core.cities import get_city
    with pytest.raises(WeatherGapInWindowError):
        await get_historical_weather(
            city=get_city("dubai"),
            start_time_local=datetime(2023, 7, 15, 12),
            duration_minutes=120,
        )


@pytest.mark.unit
def test_requested_window_is_two_elapsed_hours_across_dst(monkeypatch):
    from app.services.weather import normalize_local_datetime, to_utc
    start = normalize_local_datetime(datetime(2023, 10, 29, 1, 30), "Europe/Berlin")
    end = (to_utc(start) + timedelta(minutes=120)).astimezone(start.tzinfo)
    assert end.timestamp() - start.timestamp() == 7200
```

### File: `backend/tests/test_worker_tasks.py`
```python
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from app.models.simulation_job import (
    SimulationJob,
)
from app.worker import tasks


def make_session_context(session):
    context = MagicMock()
    context.__enter__.return_value = session
    context.__exit__.return_value = False

    return context


@pytest.mark.unit
def test_update_job_updates_fields_and_commits(
    monkeypatch,
):
    job = SimpleNamespace(
        status="queued",
        stage="queued",
        progress=0,
    )

    session = MagicMock()
    session.get.return_value = job

    session_context = make_session_context(
        session
    )

    monkeypatch.setattr(
        tasks,
        "SessionLocal",
        lambda: session_context,
    )

    tasks.update_job(
        "job-123",
        status="running",
        stage="initializing",
        progress=10,
    )

    session.get.assert_called_once_with(
        SimulationJob,
        "job-123",
    )

    assert job.status == "running"
    assert job.stage == "initializing"
    assert job.progress == 10

    session.commit.assert_called_once_with()


@pytest.mark.unit
def test_update_job_rejects_missing_job(
    monkeypatch,
):
    session = MagicMock()
    session.get.return_value = None

    session_context = make_session_context(
        session
    )

    monkeypatch.setattr(
        tasks,
        "SessionLocal",
        lambda: session_context,
    )

    with pytest.raises(
        RuntimeError,
        match="Simulation task not found:job-404",
    ):
        tasks.update_job(
            "job-404",
            status="running",
        )

    session.commit.assert_not_called()


@pytest.mark.unit
@pytest.mark.parametrize(
    "status",
    [
        "queued",
        "running",
        "completed",
        "failed",
    ],
)
def test_ensure_not_cancelled_accepts_active_status(
    monkeypatch,
    status,
):
    job = SimpleNamespace(
        status=status,
    )

    session = MagicMock()
    session.get.return_value = job

    session_context = make_session_context(
        session
    )

    monkeypatch.setattr(
        tasks,
        "SessionLocal",
        lambda: session_context,
    )

    tasks.ensure_not_cancelled("job-123")

    session.get.assert_called_once_with(
        SimulationJob,
        "job-123",
    )


@pytest.mark.unit
@pytest.mark.parametrize(
    "status",
    [
        "cancelling",
        "cancelled",
    ],
)
def test_ensure_not_cancelled_raises_for_cancelled_job(
    monkeypatch,
    status,
):
    job = SimpleNamespace(
        status=status,
    )

    session = MagicMock()
    session.get.return_value = job

    session_context = make_session_context(
        session
    )

    monkeypatch.setattr(
        tasks,
        "SessionLocal",
        lambda: session_context,
    )

    with pytest.raises(
        tasks.JobCancelledError,
    ):
        tasks.ensure_not_cancelled(
            "job-123"
        )


@pytest.mark.unit
def test_ensure_not_cancelled_rejects_missing_job(
    monkeypatch,
):
    session = MagicMock()
    session.get.return_value = None

    session_context = make_session_context(
        session
    )

    monkeypatch.setattr(
        tasks,
        "SessionLocal",
        lambda: session_context,
    )

    with pytest.raises(
        RuntimeError,
        match="Simulation task not found:job-404",
    ):
        tasks.ensure_not_cancelled(
            "job-404"
        )
```

### File: `backend/tests/test_zoned_longwave.py`
```python
import pytest

from app.schemas.simulation import EnvironmentInput, MaterialInput, PersonInput
from app.services.longwave import zone_sky_views
from app.services.two_node import simulate_material
from app.services.environment_model import derive_environment
from tests.helpers.environment import legacy

HOT_GROUND = EnvironmentInput(
    air_temperature_c=40.0, mean_radiant_temperature_c=60.0, sky_temperature_c=20.0,
    relative_humidity_percent=25.0, wind_speed_m_s=1.5, solar_radiation_w_m2=800.0,
    sky_view_factor=0.5, zone_view_separation=0.5,
)
PERSON = PersonInput()


def garment(**overrides) -> MaterialInput:
    values = dict(name="t", clothing_insulation_clo=0.4, solar_reflectance=0.9,
                  infrared_emissivity=0.95)
    values.update(overrides)
    return MaterialInput(**values)


def run(material: MaterialInput, environment: EnvironmentInput = HOT_GROUND):
    return simulate_material(60, 5, environment, PERSON, material)


def skins(result):
    return [p.skin_temperature_c for p in result.time_series]


@pytest.mark.unit
@pytest.mark.parametrize("f", [0.0, 0.3, 0.5, 1.0])
@pytest.mark.parametrize("s", [0.0, 0.5, 1.0])
def test_zone_views_are_area_consistent(f, s):
    up, down = zone_sky_views(f, s)
    assert f * up + (1 - f) * down == pytest.approx(f)
    assert 0.0 <= down <= up <= 1.0


@pytest.mark.unit
def test_equal_gray_zones_reproduce_uniform_garment():
    uniform = run(garment())
    zoned = run(garment(infrared_emissivity_ground_facing=0.95))
    assert skins(zoned) == pytest.approx(skins(uniform), abs=1e-3)


@pytest.mark.unit
def test_zero_separation_reduces_to_area_weighted_emissivity():
    env = HOT_GROUND.model_copy(update={"zone_view_separation": 0.0})
    zoned = run(garment(infrared_emissivity_ground_facing=0.35), env)
    uniform = run(garment(infrared_emissivity=0.5 * 0.95 + 0.5 * 0.35), env)
    assert skins(zoned) == pytest.approx(skins(uniform), abs=1e-3)


@pytest.mark.unit
def test_low_ground_facing_emissivity_rejects_hot_ground():
    uniform = run(garment())
    zoned = run(garment(infrared_emissivity_ground_facing=0.1))
    assert zoned.final_skin_temperature_c < uniform.final_skin_temperature_c
    assert zoned.clothing.infrared_emissivity_ground_facing == 0.1
    assert any("two-zone garment" in note for note in zoned.assumptions_applied)


@pytest.mark.unit
def test_selective_sky_zone_with_gray_ground_zone_runs():
    result = run(garment(infrared_emissivity=0.9, infrared_emissivity_window=0.95,
                         infrared_emissivity_ground_facing=0.2))
    assert result.time_series[0].longwave_window_w_m2 is not None
    assert result.diagnostics.normalized_residual_percent < 0.5


@pytest.mark.unit
def test_ground_facing_energy_sum_is_validated():
    with pytest.raises(ValueError):
        garment(infrared_emissivity=0.7, infrared_transmittance=0.2,
                infrared_emissivity_ground_facing=0.9)
        
@pytest.mark.unit
def test_zone_view_separation_reaches_environment_input():
    env = derive_environment(air_temperature_c=35.0, relative_humidity_percent=40.0,
                             wind_speed_m_s=2.0, ghi_w_m2=800.0,
                             assumptions=legacy(zone_view_separation=0.8))
    assert env.zone_view_separation == 0.8
```

