"""Stage 21 API checks and P0 verdict/atlas behavior."""

from types import SimpleNamespace

import pytest

from app.models.surrogate import SurrogateModel
from app.schemas.atlas import AtlasMaterialResult
from app.schemas.surrogate import CURRENT_BUNDLE_FORMAT
from app.services.surrogate.atlas import compare_with_batch
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.two_node import MODEL_VERSION
from tests.test_optimization import make_request
from tests.test_surrogate_core import make_spec
from tests.test_stage18_atlas import city


TARGETS = ["mean_skin_cooling_c", "skin_excess_degree_hours"]


def seed_model(session, spec, *, uses) -> SurrogateModel:
    model = SurrogateModel(
        name="m",
        status="completed",
        accepted=bool(uses),
        accepted_uses=list(uses),
        training_spec_json={"target_mode": "anchored_residual"},
        spec_json=spec.model_dump(mode="json"),
        targets_json=TARGETS,
        context_sha256=context_sha256(spec),
        model_version=MODEL_VERSION,
        parameter_fingerprint=current_fingerprint(spec),
        bundle_format=CURRENT_BUNDLE_FORMAT,
    )
    session.add(model)
    session.commit()
    return model


def assisted_body(person, control_material, rc_material, model_id, **overrides):
    payload = dict(
        search_mode="surrogate_assisted",
        surrogate_model_id=model_id,
        population_multiplier=10,
        max_generations=30,
    )
    payload.update(overrides)
    return make_request(
        person, control_material, rc_material, **payload,
    ).model_dump(mode="json")


@pytest.mark.integration
def test_assisted_search_unknown_model_is_404(client, person, control_material, rc_material):
    body = assisted_body(person, control_material, rc_material, "does-not-exist")
    response = client.post("/api/v1/optimizations/estimate", json=body)
    assert response.status_code == 404


@pytest.mark.integration
def test_assisted_search_requires_ranking_acceptance(client, db_session, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    model = seed_model(db_session, spec, uses=[])
    response = client.post(
        "/api/v1/optimizations/estimate",
        json=assisted_body(person, control_material, rc_material, model.id),
    )
    assert response.status_code == 409
    assert "surrogate-assisted search" in response.json()["detail"]


@pytest.mark.integration
def test_assisted_search_context_mismatch_is_422(client, db_session, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    model = seed_model(db_session, spec, uses=["ranking"])
    response = client.post(
        "/api/v1/optimizations",
        json=assisted_body(
            person, control_material, rc_material, model.id,
            duration_minutes=60,
        ),
    )
    assert response.status_code == 422
    detail = response.json()["detail"]
    assert detail["code"] == "SURROGATE_CONTEXT_MISMATCH"
    assert any("duration_minutes" in issue for issue in detail["issues"])


@pytest.mark.integration
def test_assisted_estimate_reports_both_budgets(client, db_session, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    model = seed_model(db_session, spec, uses=["ranking"])
    response = client.post(
        "/api/v1/optimizations/estimate",
        json=assisted_body(person, control_material, rc_material, model.id),
    )
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["search_mode"] == "surrogate_assisted"
    assert body["optimizer_evaluation_budget"] <= 0.3 * body["physics_de_evaluation_budget"]
    assert body["surrogate_context_simulations"] == body["sample_count"]


@pytest.mark.unit
@pytest.mark.parametrize(
    ("batch_status", "expected"),
    [
        ("running", None),
        ("queued", None),
        ("completed", True),
        ("partial_completed", True),
    ],
)
def test_verdict_is_provisional_until_the_batch_finishes(batch_status, expected):
    material = AtlasMaterialResult(
        label="m",
        parameters={},
        valid=True,
        cities=[
            city("a", 1.0),
            city("b", 1.5),
            city("c", 2.0),
            city("d", 0.5),
        ],
    )
    physics = [
        SimpleNamespace(
            city_id=c,
            status="completed",
            annual_average_skin_improvement_c=v,
            climate_adaptation_rate_percent=82.0,
            analytics_json={},
        )
        for c, v in (("a", 1.02), ("b", 1.48), ("c", 2.03), ("d", 0.49))
    ]
    result = compare_with_batch(
        material,
        physics,
        atlas_id="x",
        batch_id="b",
        batch_status=batch_status,
        minimum_share=0.8,
        cooling_threshold=0.05,
    )
    assert result.passed is expected
