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
