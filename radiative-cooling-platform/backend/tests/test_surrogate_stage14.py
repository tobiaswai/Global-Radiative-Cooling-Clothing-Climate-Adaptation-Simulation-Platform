from contextlib import nullcontext
from datetime import timedelta

import numpy as np
import pandas as pd
import pytest

from app.core.time import utc_now
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel
from app.services.surrogate.features import DERIVED_FEATURES, derived_features, material_quantities, weather_features
from app.services.surrogate.inference import in_domain_mask
from app.services.surrogate.registry import SurrogateArtifactOutdatedError, load_bundle, save_bundle
from app.services.surrogate.sampling import sample_materials
from app.services.surrogate.training import add_feature_set, feature_columns_for, train_and_validate
from app.services.two_node import MODEL_VERSION
from app.services.weather_interpolation import WeatherInterpolator
from app.worker import surrogate_tasks
from tests.helpers.environment import LEGACY
from tests.test_surrogate_core import fast_training, make_spec, synthetic_frame


@pytest.mark.unit
def test_deployed_estimators_are_conformally_calibrated(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    outcome = train_and_validate(synthetic_frame(), spec,
                                 fast_training(feature_set="base", validation_splits=["leave_one_city"]))
    margin = outcome.estimators["mean_skin_cooling_c"].margin
    assert margin != 0.0  # Stage 13 bug: always 0 in the bundle
    assert outcome.report.conformal_margins["mean_skin_cooling_c"] == pytest.approx(margin, abs=1e-6)


@pytest.mark.unit
def test_physics_informed_feature_set_adds_derived_columns(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    outcome = train_and_validate(synthetic_frame(), spec, fast_training(validation_splits=[]))
    assert outcome.feature_columns == feature_columns_for(spec, "physics_informed")
    assert set(DERIVED_FEATURES) <= set(outcome.feature_columns)
    assert not set(DERIVED_FEATURES) & set(outcome.feature_ranges)  # domain box excludes derived features


@pytest.mark.unit
def test_training_and_inference_derive_identical_features(person, control_material, rc_material, hourly_weather):
    spec = make_spec(person, control_material, rc_material)
    materials, _ = sample_materials(spec)
    weather = weather_features(WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY), 120)

    frame = pd.DataFrame([{"material_index": m.index, **weather, **m.parameters} for m in materials])
    trained = add_feature_set(frame, spec, "physics_informed")

    table = pd.DataFrame([{**weather, **m.parameters} for m in materials])
    quantities = pd.DataFrame([material_quantities(m.material) for m in materials])
    served = derived_features(pd.concat([table, quantities], axis=1),
                              person=spec.person, assumptions=spec.environment_assumptions)

    np.testing.assert_allclose(trained[list(DERIVED_FEATURES)].to_numpy(), served.to_numpy(), rtol=1e-12)
    assert (trained["absorbed_solar_proxy_w_m2"] >= 0).all()
    assert trained["sky_exchange_proxy_w_m2"].gt(0).all()  # sky colder than air


@pytest.mark.unit
def test_frame_rows_from_another_spec_are_rejected(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    frame = synthetic_frame().assign(material_index=999)
    with pytest.raises(ValueError, match="does not produce"):
        add_feature_set(frame, spec, "physics_informed")


@pytest.mark.unit
def test_in_domain_mask_matches_scalar_check():
    frame = pd.DataFrame({"a": [0.5, 1.5, np.nan], "b": [0.0, 0.0, 2.0]})
    mask = in_domain_mask(frame, {"a": (0.0, 1.0), "b": (0.0, 1.0), "c": (0.0, 1.0)})
    assert mask.tolist() == [True, False, False]


@pytest.mark.unit
def test_format_one_bundle_is_reported_as_outdated(tmp_path):
    path = tmp_path / "old.joblib"
    sha = save_bundle({"format": 1}, path)
    with pytest.raises(SurrogateArtifactOutdatedError, match="retrain"):
        load_bundle(str(path), sha)


@pytest.mark.integration
def test_reaper_requeues_stuck_chunk_and_fails_stuck_training(db_session, monkeypatch, person,
                                                             control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    dataset = SurrogateDataset(name="d", status="running", spec_json=spec.model_dump(mode="json"),
                               context_sha256="x" * 64, model_version=MODEL_VERSION,
                               parameter_fingerprint="y" * 64, total_chunks=1, valid_material_count=16)
    db_session.add(dataset)
    db_session.flush()
    old = utc_now() - timedelta(days=1)
    chunk = SurrogateDatasetChunk(dataset_id=dataset.id, city_id="dubai", year=2023, month=7,
                                  status="running", attempt=1, started_at=old)
    model = SurrogateModel(name="m", dataset_id=dataset.id, status="training", training_spec_json={},
                           spec_json={}, targets_json=[], context_sha256="x" * 64,
                           model_version=MODEL_VERSION, parameter_fingerprint="y" * 64, started_at=old)
    db_session.add_all([chunk, model])
    db_session.commit()

    calls: list[dict] = []
    monkeypatch.setattr(surrogate_tasks, "SessionLocal", lambda: nullcontext(db_session))
    monkeypatch.setattr(surrogate_tasks.generate_dataset_chunk_task, "apply_async", lambda **kw: calls.append(kw))

    surrogate_tasks.reap_stuck_surrogate_work()

    db_session.refresh(chunk)
    db_session.refresh(model)
    assert chunk.status == "queued"
    assert calls == [{"args": [chunk.id], "queue": "surrogate"}]
    assert model.status == "failed" and "resubmit" in model.error_message