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
