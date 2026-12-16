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
