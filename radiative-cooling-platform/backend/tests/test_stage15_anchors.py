from datetime import date

import numpy as np
import pandas as pd
import pytest

from app.schemas.surrogate import SurrogatePredictRequest
from app.services.optimization import evaluator as evaluator_module
from app.services.surrogate.anchors import ANCHOR_COLUMNS
from app.services.surrogate.features import WEATHER_FEATURES
from app.services.surrogate.generation import (
    ANCHOR_FRAME_COLUMNS, LABEL_COLUMNS, generate_anchor_chunk, generate_chunk,
)
from app.services.surrogate.inference import predict_from_weather
from app.services.surrogate.predictor import predict_table
from app.services.surrogate.registry import load_bundle, save_bundle
from app.services.surrogate.training import ANCHORED, attach_anchors, build_bundle, train_and_validate
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider
from tests.test_surrogate_core import fast_training, make_spec

BASE_RHO, BASE_EPS = 0.92, 0.95  # rc_material fixture


def day_offset_frames(seed: int = 0) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Labels carry a per-day offset that the weather features cannot see.

    This is the failure mode of Stage 14 (absolute level of a 2 h transient not
    explained by window means). The anchor of each day reveals the offset.
    """
    rng = np.random.default_rng(seed)
    rows, anchors = [], []
    for city, latitude in (("a", 25.0), ("b", 10.0), ("c", -20.0), ("d", 40.0)):
        for month in range(1, 13):
            for day in (5, 20):
                sample_date = f"2023-{month:02d}-{day:02d}"
                offset = float(rng.normal(0.0, 1.0))
                weather = {name: float(rng.normal()) for name in WEATHER_FEATURES}
                anchor_y = offset + 2 * BASE_RHO + 0.4 * BASE_EPS
                anchors.append({"city_id": city, "sample_date": sample_date,
                                **{column: anchor_y for column in ANCHOR_COLUMNS}})
                for index in range(16):
                    rho, eps = rng.uniform(0.3, 0.98), rng.uniform(0.05, 0.99)
                    y = offset + 2 * rho + 0.4 * eps + rng.normal(0.0, 0.01)
                    rows.append({"city_id": city, "latitude": latitude, "month": month,
                                 "sample_date": sample_date, "weight_days": 15, "material_index": index,
                                 **weather, "solar_reflectance": rho, "infrared_emissivity": eps,
                                 **{t: y for t in LABEL_COLUMNS}})
    return pd.DataFrame(rows), pd.DataFrame(anchors)


def anchored_bundle(person, control_material, rc_material, targets=("mean_skin_cooling_c",), **spec_overrides):
    spec = make_spec(person, control_material, rc_material, **spec_overrides)
    frame, anchors = day_offset_frames()
    training = fast_training(feature_set="base", target_mode=ANCHORED, validation_splits=[],
                             targets=list(targets))
    outcome = train_and_validate(frame, spec, training, anchors=anchors)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="anchored", dataset_id="d")
    bundle["feature_ranges"] = {name: (-1e9, 1e9) for name in bundle["feature_ranges"]}
    bundle["context_domain"] = None
    return bundle


@pytest.mark.unit
def test_anchored_residual_removes_unobserved_day_effect(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    frame, anchors = day_offset_frames()

    absolute = train_and_validate(frame, spec, fast_training(feature_set="base", validation_splits=["leave_one_city"]))
    anchored = train_and_validate(
        frame, spec,
        fast_training(feature_set="base", target_mode=ANCHORED, validation_splits=["leave_one_city"]),
        anchors=anchors,
    )

    def mae(outcome):
        return outcome.report.splits[0].metrics[0].mae

    assert mae(anchored) < 0.25 * mae(absolute)
    assert anchored.report.target_mode == ANCHORED
    assert set(ANCHOR_COLUMNS) <= set(anchored.feature_columns)
    assert set(ANCHOR_COLUMNS) <= set(anchored.feature_ranges)


@pytest.mark.unit
def test_attach_anchors_requires_every_day():
    frame, anchors = day_offset_frames()
    with pytest.raises(ValueError, match="backfill"):
        attach_anchors(frame, None)
    with pytest.raises(ValueError, match="no anchor"):
        attach_anchors(frame, anchors.iloc[1:])


@pytest.mark.unit
def test_predictor_returns_native_units(person, control_material, rc_material):
    bundle = anchored_bundle(person, control_material, rc_material)
    frame, anchors = day_offset_frames(seed=3)  # unseen offsets
    table = attach_anchors(frame.head(64), anchors)
    point, lower, upper = predict_table(bundle, table)["mean_skin_cooling_c"]
    assert np.all(lower <= point) and np.all(point <= upper)
    assert np.mean(np.abs(point - table["mean_skin_cooling_c"].to_numpy())) < 0.15


@pytest.mark.integration
@pytest.mark.asyncio
async def test_chunk_anchors_match_backfill(monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", SyntheticWeatherProvider())
    spec = make_spec(person, control_material, rc_material, duration_minutes=60)

    chunk = await generate_chunk(spec, "dubai", 7)
    backfill = await generate_anchor_chunk(spec, "dubai", 7)

    assert chunk.simulation_count == 18
    assert list(chunk.anchors.columns) == list(ANCHOR_FRAME_COLUMNS)
    assert len(chunk.anchors) == 1
    assert backfill.simulation_count == 2
    pd.testing.assert_frame_equal(chunk.anchors, backfill.anchors)


@pytest.mark.unit
def test_format_two_bundles_still_load(tmp_path):
    path = tmp_path / "format2.joblib"
    sha = save_bundle({"format": 2}, path)
    assert load_bundle(str(path), sha)["format"] == 2


@pytest.mark.unit
def test_anchored_prediction_simulates_context_once_then_caches(hourly_weather, person, control_material, rc_material):
    bundle = anchored_bundle(person, control_material, rc_material)
    request = SurrogatePredictRequest(city_id="dubai", sample_date=date(2023, 7, 15),
                                      materials=[{"solar_reflectance": 0.9, "infrared_emissivity": 0.9}])

    first = predict_from_weather(bundle=bundle, model_id="anchored", model_name="t", accepted=True,
                                 request=request, weather=hourly_weather)
    second = predict_from_weather(bundle=bundle, model_id="anchored", model_name="t", accepted=True,
                                  request=request, weather=hourly_weather)

    assert first.target_mode == ANCHORED
    assert first.context_simulations == 2 and second.context_simulations == 0
    prediction = first.predictions[0]
    assert prediction.source == "surrogate"
    value = prediction.surrogate["mean_skin_cooling_c"]
    assert value.lower <= value.value <= value.upper