"""Stage 20 surrogate state, aggregate acceptance and P0 cancellation tests."""

from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest
from pydantic import ValidationError

from app.schemas.simulation import EnvironmentInput, MaterialInput, PersonInput
from app.schemas.surrogate import AggregateMetrics, SplitReport, SurrogateTrainingCreate, TargetMetrics
from app.services.job_state import BatchStatus, derive_batch_status
from app.services.surrogate import jobs
from app.services.surrogate.aggregate import (
    MIN_AGGREGATE_UNITS, aggregate_metrics, error_breakdown, exposure_mask,
)
from app.services.surrogate.anchors import ANCHOR_STATE_COLUMNS, anchor_state_values, uses_anchor_state
from app.services.surrogate.temporal import temporal_validation_passed
from app.services.surrogate.training import (
    ANCHORED, acceptance_checks, accepted_uses, context_columns, feature_columns_for,
)
from app.services.two_node import simulate_material

OPTIONS = SimpleNamespace(
    aggregate_minimum_air_temperature_c=30.0,
    aggregate_minimum_solar_radiation_w_m2=300.0,
    aggregate_exposure_match_mode="all",
)
TARGETS = ["mean_skin_cooling_c", "skin_excess_degree_hours"]


def _frame(cities: int = 10, days: int = 4, materials: int = 2) -> pd.DataFrame:
    rows = []
    for c in range(cities):
        for d in range(days):
            for m in range(materials):
                rows.append({
                    "city_id": f"c{c}",
                    "sample_date": f"2023-07-{d + 1:02d}",
                    "material_index": m,
                    "weight_days": 10,
                    "air_temperature_mean_c": 35.0 if c % 2 == 0 else 5.0,
                    "ghi_mean_w_m2": 700.0,
                    "mean_skin_cooling_c": 1.0 + 0.1 * m + 0.01 * d,
                    "skin_excess_degree_hours": 2.0 + 0.1 * d,
                })
    return pd.DataFrame(rows)


def test_anchor_state_values_are_finite_and_bounded():
    result = simulate_material(30, 5, EnvironmentInput(), PersonInput(), MaterialInput(name="base"))
    values = anchor_state_values(result)
    assert set(values) == set(ANCHOR_STATE_COLUMNS)
    assert all(np.isfinite(v) for v in values.values())
    assert 0.0 <= values["anchor_state_skin_below_setpoint_fraction"] <= 1.0
    assert 0.0 <= values["anchor_state_evaporative_reserve_mean"] <= 1.0
    assert 0.0 <= values["anchor_state_skin_wettedness_mean"] <= 1.0


def test_regime_feature_set_requires_anchored_targets():
    with pytest.raises(ValidationError):
        SurrogateTrainingCreate(dataset_id="d", feature_set="regime_informed")
    SurrogateTrainingCreate(dataset_id="d", feature_set="regime_informed", target_mode=ANCHORED)


def test_state_columns_enter_features_and_context_only_for_regime():
    spec = SimpleNamespace(variable_names=("solar_reflectance",))
    regime = feature_columns_for(spec, "regime_informed", ANCHORED)
    physics = feature_columns_for(spec, "physics_informed", ANCHORED)
    assert set(ANCHOR_STATE_COLUMNS) <= set(regime)
    assert not set(ANCHOR_STATE_COLUMNS) & set(physics)
    assert set(ANCHOR_STATE_COLUMNS) <= set(context_columns(ANCHORED, "regime_informed"))
    assert uses_anchor_state({"feature_set": "regime_informed"})
    assert not uses_anchor_state({})


def test_perfect_aggregate_and_eligibility():
    frame = _frame()
    observed = {t: frame[t].to_numpy(dtype=float) for t in TARGETS}
    result = {a.target: a for a in aggregate_metrics(
        frame, TARGETS, observed, observed, np.ones(len(frame), bool), OPTIONS,
    )}
    assert result["mean_skin_cooling_c"].mae == 0.0
    assert result["mean_skin_cooling_c"].unit_count == 5 * 2
    assert result["skin_excess_degree_hours"].unit_count == 10 * 2


def test_day_errors_average_out_but_bias_does_not():
    frame = _frame()
    observed = {t: frame[t].to_numpy(dtype=float) for t in TARGETS}
    day = frame["sample_date"].str.slice(-2).astype(int).to_numpy()
    alternating = {t: observed[t] + np.where(day % 2 == 0, 0.1, -0.1) for t in TARGETS}
    biased = {t: observed[t] + 0.05 for t in TARGETS}
    mask = np.ones(len(frame), bool)
    a = {m.target: m for m in aggregate_metrics(frame, TARGETS, observed, alternating, mask, OPTIONS)}
    b = {m.target: m for m in aggregate_metrics(frame, TARGETS, observed, biased, mask, OPTIONS)}
    assert a["mean_skin_cooling_c"].mae == pytest.approx(0.0, abs=1e-9)
    assert b["mean_skin_cooling_c"].mae == pytest.approx(0.05)
    assert b["mean_skin_cooling_c"].bias > 0


def test_exposure_mask_any_vs_all():
    frame = pd.DataFrame({
        "air_temperature_mean_c": [35.0, 5.0],
        "ghi_mean_w_m2": [100.0, 700.0],
    })
    assert exposure_mask(frame, 30.0, 300.0, "all").tolist() == [False, False]
    assert exposure_mask(frame, 30.0, 300.0, "any").tolist() == [True, True]


def test_error_breakdown_bins_cover_rows():
    frame = _frame()
    observed = {t: frame[t].to_numpy(dtype=float) for t in TARGETS}
    point = {t: observed[t] + 0.02 for t in TARGETS}
    rows = error_breakdown(frame, TARGETS, observed, point, np.ones(len(frame), bool))
    air = [r for r in rows if r.feature == "air_temperature_mean_c" and r.target == TARGETS[0]]
    assert sum(r.count for r in air) == len(frame)
    assert all(r.mae == pytest.approx(0.02) for r in air)


def _metrics(mae: float) -> TargetMetrics:
    return TargetMetrics(
        target="mean_skin_cooling_c", count=100, mae=mae, rmse=mae, r2=0.9,
        interval_coverage=0.85, mean_interval_width=0.2,
    )


def test_aggregate_use_is_independent_of_per_day_acceptance():
    training = SurrogateTrainingCreate(
        dataset_id="d", targets=["mean_skin_cooling_c"], acceptance_basis="all",
    )
    split = SplitReport(
        split="leave_one_city", fold_count=10, metrics=[_metrics(0.08)], group_mae={},
        aggregate=[AggregateMetrics(
            target="mean_skin_cooling_c", basis="eligible",
            unit_count=MIN_AGGREGATE_UNITS + 2, mae=0.02,
            bias=0.01, max_abs_error=0.05,
        )],
    )
    uses = accepted_uses(acceptance_checks([split], training))
    assert "prediction" not in uses
    assert "aggregate" in uses


def test_prediction_implies_aggregate_usability(monkeypatch):
    monkeypatch.setattr(jobs, "model_is_stale", lambda m: False)
    model = SimpleNamespace(
        status="completed", accepted=True, accepted_uses=["prediction"], bundle_format=5,
    )
    assert jobs.model_is_usable(model, "aggregate")
    ranking_only = SimpleNamespace(
        status="completed", accepted=False, accepted_uses=["ranking"], bundle_format=5,
    )
    assert not jobs.model_is_usable(ranking_only, "aggregate")


def test_temporal_aggregate_falls_back_to_prediction_checks():
    report = {"temporal_validation": True, "acceptance": [
        {"split": "leave_one_year", "use": "prediction", "passed": True},
    ]}
    assert temporal_validation_passed(report, "aggregate")


def test_cancel_requested_batch_without_completed_cities_is_cancelled():
    assert derive_batch_status(
        {"failed": 1, "cancelled": 2}, 3, cancel_requested=True,
    ) == BatchStatus.CANCELLED
    assert derive_batch_status(
        {"failed": 1, "cancelled": 2}, 3, cancel_requested=False,
    ) == BatchStatus.FAILED
