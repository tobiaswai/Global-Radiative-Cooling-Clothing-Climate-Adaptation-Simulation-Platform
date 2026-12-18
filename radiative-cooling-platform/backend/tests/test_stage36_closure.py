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
