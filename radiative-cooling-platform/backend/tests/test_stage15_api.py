from types import SimpleNamespace

import pytest

from app.api import surrogates as surrogates_api
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.two_node import MODEL_VERSION
from tests.test_optimization import make_request
from tests.test_surrogate_core import make_spec


def seed_dataset(session, spec, *, status="completed", anchored=False) -> SurrogateDataset:
    dataset = SurrogateDataset(
        name="d", status=status, spec_json=spec.model_dump(mode="json"), context_sha256=context_sha256(spec),
        model_version=MODEL_VERSION, parameter_fingerprint=current_fingerprint(spec),
        total_chunks=1, completed_chunks=1, valid_material_count=16,
    )
    session.add(dataset)
    session.flush()
    session.add(SurrogateDatasetChunk(
        dataset_id=dataset.id, city_id="dubai", year=spec.year, month=7, status="completed", file_path="/tmp/part.parquet",
        anchor_file_path="/tmp/anchors.parquet" if anchored else None,
    ))
    session.commit()
    return dataset


@pytest.mark.integration
def test_anchored_training_requires_anchors(client, db_session, person, control_material, rc_material):
    dataset = seed_dataset(db_session, make_spec(person, control_material, rc_material))
    response = client.post("/api/v1/surrogate/models",
                           json={"name": "m", "dataset_id": dataset.id, "target_mode": "anchored_residual"})
    assert response.status_code == 409
    assert "backfill" in response.json()["detail"]


@pytest.mark.integration
def test_backfill_submits_missing_chunks_only(client, db_session, monkeypatch, person, control_material, rc_material):
    dataset = seed_dataset(db_session, make_spec(person, control_material, rc_material))
    calls: list[list] = []
    monkeypatch.setattr(surrogates_api, "group",
                        lambda tasks: SimpleNamespace(apply_async=lambda: calls.append(list(tasks))))

    response = client.post(f"/api/v1/surrogate/datasets/{dataset.id}/backfill-anchors")

    assert response.status_code == 202, response.text
    assert len(calls) == 1 and len(calls[0]) == 1


@pytest.mark.integration
def test_backfill_refuses_running_dataset(client, db_session, person, control_material, rc_material):
    dataset = seed_dataset(db_session, make_spec(person, control_material, rc_material), status="running")
    assert client.post(f"/api/v1/surrogate/datasets/{dataset.id}/backfill-anchors").status_code == 409


@pytest.mark.integration
def test_screening_requires_an_accepted_model(client, db_session, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    model = SurrogateModel(
        name="m", status="completed", accepted=False, training_spec_json={"target_mode": "anchored_residual"},
        spec_json=spec.model_dump(mode="json"), targets_json=["mean_skin_cooling_c"],
        context_sha256=context_sha256(spec), model_version=MODEL_VERSION,
        parameter_fingerprint=current_fingerprint(spec), bundle_format=3,
    )
    db_session.add(model)
    db_session.commit()

    response = client.post("/api/v1/surrogate/screenings", json={
        "model_id": model.id, "city_ids": ["dubai"], "material_count": 64,
        "objective": {"metric": "mean_skin_cooling_c", "sense": "maximize"},
    })
    assert response.status_code == 409

    context = client.get(f"/api/v1/surrogate/models/{model.id}/context")
    assert context.status_code == 200
    assert context.json()["duration_minutes"] == spec.duration_minutes


@pytest.mark.integration
def test_optimization_with_unknown_surrogate_is_rejected(client, person, control_material, rc_material):
    body = make_request(person, control_material, rc_material, initialization="surrogate",
                        surrogate_model_id="does-not-exist").model_dump(mode="json")
    assert client.post("/api/v1/optimizations/estimate", json=body).status_code == 404