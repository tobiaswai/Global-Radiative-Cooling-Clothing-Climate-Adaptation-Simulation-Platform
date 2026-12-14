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
