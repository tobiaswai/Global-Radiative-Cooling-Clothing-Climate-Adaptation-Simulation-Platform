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
