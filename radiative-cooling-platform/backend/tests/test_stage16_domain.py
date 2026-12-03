from datetime import date

import numpy as np
import pandas as pd
import pytest

from app.schemas.surrogate import CURRENT_BUNDLE_FORMAT, SurrogatePredictRequest
from app.services.surrogate.domain import (
    ContextDomain, box_mask, bundle_context_domain, day_table, fit_context_domain,
)
from app.services.surrogate.features import WEATHER_FEATURES
from app.services.surrogate.inference import CONTEXT_DISTANCE, predict_from_weather, sample_domain_violations
from app.services.surrogate.training import build_bundle, train_and_validate
from tests.test_surrogate_core import fast_training, make_spec, synthetic_frame


def diagonal_days(count: int = 80) -> pd.DataFrame:
    t = np.linspace(0.0, 1.0, count)
    return pd.DataFrame({"city_id": [f"c{i % 4}" for i in range(count)],
                         "sample_date": [f"d{i}" for i in range(count)], "a": t, "b": t})


@pytest.mark.unit
def test_joint_check_rejects_combination_that_the_box_accepts():
    days = diagonal_days()
    domain = fit_context_domain(days, ["a", "b"])
    query = pd.DataFrame({"a": [1.0], "b": [0.0]})
    assert box_mask(query, {"a": (0.0, 1.0), "b": (0.0, 1.0)}).all()
    assert domain.distance_of({"a": 1.0, "b": 0.0}) > domain.threshold
    assert domain.distance_of({"a": 0.5, "b": 0.5}) <= domain.threshold


@pytest.mark.unit
def test_threshold_is_calibrated_across_groups():
    rng = np.random.default_rng(0)
    rows = [{"city_id": f"c{g}", "sample_date": f"d{i}", "a": cx + rng.normal(0, 0.05), "b": cy + rng.normal(0, 0.05)}
            for g, (cx, cy) in enumerate([(0, 0), (1, 0), (0, 1)]) for i in range(20)]
    domain = fit_context_domain(pd.DataFrame(rows), ["a", "b"])
    assert domain.distance_of({"a": 0.0, "b": 0.0}) <= domain.threshold
    assert domain.distance_of({"a": 5.0, "b": 5.0}) > domain.threshold


@pytest.mark.unit
def test_single_group_and_too_few_days():
    days = diagonal_days().assign(city_id="only")
    assert fit_context_domain(days, ["a", "b"]).threshold > 0
    assert fit_context_domain(days.head(3), ["a", "b"]) is None
    assert fit_context_domain(days, ["missing"]) is None


@pytest.mark.unit
def test_round_trip_and_row_mask():
    days = diagonal_days()
    domain = fit_context_domain(days, ["a", "b"])
    restored = ContextDomain.from_dict(domain.to_dict())
    rows = pd.concat([days, days]).reset_index(drop=True)  # repeated days, as in a crossed dataset
    assert restored.row_mask(rows).all()
    assert restored.distance_of({"a": 0.3, "b": None}) >= 0.0  # missing -> median, no crash


@pytest.mark.unit
def test_bundle_domain_is_memoised():
    bundle = {"context_domain": fit_context_domain(diagonal_days(), ["a", "b"]).to_dict()}
    assert bundle_context_domain(bundle) is bundle_context_domain(bundle)
    assert bundle_context_domain({"context_domain": None}) is None


@pytest.fixture
def domain_bundle(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    training = fast_training(validation_splits=[])
    outcome = train_and_validate(synthetic_frame(), spec, training)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="m", dataset_id="d")
    bundle["feature_ranges"].update({name: (-1e9, 1e9) for name in WEATHER_FEATURES})
    return bundle


@pytest.mark.unit
def test_bundle_carries_context_domain(domain_bundle):
    assert domain_bundle["format"] == CURRENT_BUNDLE_FORMAT
    assert set(domain_bundle["context_domain"]["columns"]) <= set(WEATHER_FEATURES)


@pytest.mark.unit
def test_far_weather_window_falls_back_to_physics(domain_bundle, hourly_weather):
    request = SurrogatePredictRequest(city_id="dubai", sample_date=date(2023, 7, 15),
                                      materials=[{"solar_reflectance": 0.9, "infrared_emissivity": 0.9}])
    response = predict_from_weather(bundle=domain_bundle, model_id="m", model_name="t", accepted=True,
                                    request=request, weather=hourly_weather)
    prediction = response.predictions[0]
    assert CONTEXT_DISTANCE in prediction.out_of_domain_features
    assert prediction.source == "physics"
    assert response.context_distance > response.context_distance_threshold


@pytest.mark.unit
def test_sample_domain_violations_combines_box_and_distance(domain_bundle):
    domain = bundle_context_domain(domain_bundle)
    inside = dict(zip(domain.columns, domain.center))
    assert sample_domain_violations(domain_bundle, inside) == []
    far = {**inside, "ghi_mean_w_m2": 900.0}
    assert CONTEXT_DISTANCE in sample_domain_violations(domain_bundle, far)