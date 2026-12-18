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
