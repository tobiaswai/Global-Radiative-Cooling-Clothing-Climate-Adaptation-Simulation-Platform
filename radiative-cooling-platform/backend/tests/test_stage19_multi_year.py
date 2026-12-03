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
