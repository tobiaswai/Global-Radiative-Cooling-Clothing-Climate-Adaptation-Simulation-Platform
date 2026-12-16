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
