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
