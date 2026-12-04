from contextlib import nullcontext
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from app.api import robustness as robustness_api
from app.models.optimization_job import OptimizationJob
from app.models.robustness import RobustnessStudy
from app.schemas.optimization import (
    CandidateEvaluation, OptimizationResult, ParameterSensitivity, RequirementMapResult,
)
from app.schemas.robustness import AssumptionVariant, RobustnessStudyCreate, apply_variant
from app.services.optimization.robustness import (
    VariantRun, build_cross_evaluation, build_robustness_result, parameter_stability, requirement_envelopes,
)
from app.services.two_node import MODEL_VERSION
from app.worker import robustness_tasks
from tests.test_optimization import make_request
from tests.test_optimization_stage10 import metrics

REFERENCE = AssumptionVariant(key="reference", label="Reference")
SHADED = AssumptionVariant(key="shaded", label="Shaded",
                           environment_overrides={"mean_radiant_temperature_method": "equal_to_air"})


def candidate(rho, eps, *, objective=0.1, feasible=True, violation=0.0):
    return CandidateEvaluation(parameters={"solar_reflectance": rho, "infrared_emissivity": eps},
                               metrics=metrics(), objective_value=objective, constraint_violation=violation,
                               feasible=feasible, material_demand=0.5)


def optimization_result(base, rho, eps, *, effect=-1.0, required_x=0.8, verdict="feasible"):
    grid = RequirementMapResult(
        x_variable="solar_reflectance", y_variable="infrared_emissivity", x_values=[0.3, 0.98],
        y_values=[0.5, 0.99], cells=[[None, None], [None, None]], frontier=[], minimum_x_at_max_y=required_x,
        minimum_y_at_max_x=None, fixed_parameters={}, required_x_at_best_y=required_x,
    )
    return OptimizationResult(
        verdict=verdict, message="", objective=base.objective, constraints=base.constraints,
        best=candidate(rho, eps), baseline=candidate(0.9, 0.95), optical_upper_bound=None,
        requirement_map=grid, sample_count=1, skipped_samples=[], weather_payload_sha256={},
        evaluation_count=1, simulation_count=1, generations=1, algorithm="differential_evolution",
        algorithm_message="", elapsed_seconds=0.0, model_version=MODEL_VERSION, parameter_fingerprint="f" * 64,
        sensitivities=[ParameterSensitivity(name="solar_reflectance", probe_low=0.8, probe_high=0.9,
                                            full_range_effects={"skin_excess_degree_hours": effect})],
    )


@pytest.fixture
def base(person, control_material, rc_material):
    return make_request(person, control_material, rc_material)


def run(base, variant, result):
    return VariantRun(variant, apply_variant(base, variant), f"job-{variant.key}", "completed", result)


# --- schema -------------------------------------------------------------------

@pytest.mark.unit
def test_variant_changes_only_assumptions(base):
    child = apply_variant(base, SHADED)
    assert child.environment_assumptions.mean_radiant_temperature_method == "equal_to_air"
    assert child.variables == base.variables and child.objective == base.objective
    assert child.name.endswith("[shaded]")


@pytest.mark.unit
@pytest.mark.parametrize("variants, message", [
    ([REFERENCE, AssumptionVariant(key="x", label="x", environment_overrides={"made_up": 1})], "variant x"),
    ([REFERENCE, AssumptionVariant(key="x", label="x", person_overrides={"height": 1.8})], "unknown person"),
    ([REFERENCE, AssumptionVariant(key="x", label="x", environment_overrides={"sky_view_factor": 2})], "variant x"),
    ([REFERENCE, REFERENCE], "unique"),
    ([REFERENCE, AssumptionVariant(key="baseline", label="b")], "reserved"),
])
def test_invalid_studies_are_rejected(base, variants, message):
    with pytest.raises(ValidationError, match=message):
        RobustnessStudyCreate(base=base, variants=variants)


@pytest.mark.unit
def test_surrogate_initialization_is_rejected(person, control_material, rc_material):
    base = make_request(person, control_material, rc_material, initialization="surrogate", surrogate_model_id="m")
    with pytest.raises(ValidationError, match="Latin hypercube"):
        RobustnessStudyCreate(base=base, variants=[REFERENCE, SHADED])


@pytest.mark.unit
def test_surrogate_assisted_search_is_rejected(person, control_material, rc_material):
    base = make_request(
        person, control_material, rc_material,
        search_mode="surrogate_assisted", surrogate_model_id="m",
    )
    with pytest.raises(ValidationError, match="physics search"):
        RobustnessStudyCreate(base=base, variants=[REFERENCE, SHADED])


# --- aggregation ------------------------------------------------------------------

@pytest.mark.unit
def test_parameter_stability_and_effect_direction(base):
    runs = [run(base, REFERENCE, optimization_result(base, 0.90, 0.95, effect=-1.0)),
            run(base, SHADED, optimization_result(base, 0.92, 0.60, effect=+1.0))]
    by_name = {p.name: p for p in parameter_stability(base, runs, 0.1)}

    rho, eps = by_name["solar_reflectance"], by_name["infrared_emissivity"]
    assert rho.stable and rho.relative_spread == pytest.approx(0.02 / 0.68, abs=1e-6)
    assert rho.direction == "mixed" and rho.effect_signs == {"reference": -1, "shaded": 1}
    assert not eps.stable and eps.direction == "flat"


@pytest.mark.unit
def test_requirement_envelope_takes_most_demanding_reading(base):
    runs = [run(base, REFERENCE, optimization_result(base, 0.9, 0.95, required_x=0.8)),
            run(base, SHADED, optimization_result(base, 0.9, 0.95, required_x=0.9))]
    x = next(e for e in requirement_envelopes(base, runs) if e.axis == "x")
    assert x.envelope == pytest.approx(0.9) and x.unreachable_in == []

    runs[1] = run(base, SHADED, optimization_result(base, 0.9, 0.95, required_x=None))
    x = next(e for e in requirement_envelopes(base, runs) if e.axis == "x")
    assert x.envelope == pytest.approx(0.8) and x.unreachable_in == ["shaded"]


@pytest.mark.unit
def test_cross_evaluation_prefers_design_feasible_everywhere(base):
    designs = {"baseline": {"solar_reflectance": 0.9, "infrared_emissivity": 0.95},
               "a": {"solar_reflectance": 0.95, "infrared_emissivity": 0.6},
               "b": {"solar_reflectance": 0.97, "infrared_emissivity": 0.9}}
    table = {("baseline", "a"): (1.0, True), ("baseline", "b"): (1.2, True),
             ("a", "a"): (0.5, True), ("a", "b"): (0.4, False),
             ("b", "a"): (0.6, True), ("b", "b"): (0.7, True)}

    def evaluate(design, variant):
        objective, feasible = table[design, variant]
        p = designs[design]
        return candidate(p["solar_reflectance"], p["infrared_emissivity"], objective=objective,
                         feasible=feasible, violation=0.0 if feasible else 0.3)

    cross = build_cross_evaluation(base, designs, ["a", "b"], evaluate)
    assert cross.robust_design == "b" and cross.robust_basis == "feasible_everywhere"
    assert cross.max_regret["b"] == pytest.approx(0.2)        # (0.6 - 0.5) / 0.5
    assert cross.max_regret["baseline"] == pytest.approx(1.0)
    assert cross.feasible_everywhere == {"baseline": True, "a": False, "b": True}


@pytest.mark.unit
def test_result_reports_identical_variants(base):
    duplicate = AssumptionVariant(key="copy", label="Copy")
    study = RobustnessStudyCreate(base=base, variants=[REFERENCE, duplicate], cross_evaluate=False)
    runs = [run(base, REFERENCE, optimization_result(base, 0.9, 0.95)),
            run(base, duplicate, optimization_result(base, 0.9, 0.95))]
    result = build_robustness_result(study, runs, None)
    assert result.verdict_consistent
    assert any("identical environment" in w for w in result.warnings)


# --- API and coordination -------------------------------------------------------------

@pytest.fixture
def no_broker(monkeypatch):
    counter = iter(range(1000))
    monkeypatch.setattr(robustness_api, "run_optimization_task",
                        SimpleNamespace(delay=lambda job_id: SimpleNamespace(id=f"celery-{next(counter)}")))
    monkeypatch.setattr(robustness_api, "advance_robustness_study_task", SimpleNamespace(delay=lambda *a: None))
    monkeypatch.setattr(robustness_api.celery_app.control, "revoke", lambda *a, **k: None)


def create(client, base, **extra):
    body = {"base": base.model_dump(mode="json"), "variants": [REFERENCE.model_dump(), SHADED.model_dump()],
            "cross_evaluate": False, **extra}
    response = client.post("/api/v1/robustness-studies", json=body)
    assert response.status_code == 202, response.text
    return response.json()


@pytest.mark.integration
def test_presets_and_estimate(client, base):
    catalog = client.get("/api/v1/robustness-studies/variant-presets").json()
    assert {"reference", "legacy", "shaded"} <= {p["key"] for p in catalog["presets"]}
    body = {"base": base.model_dump(mode="json"), "variants": [REFERENCE.model_dump(), SHADED.model_dump()]}
    estimate = client.post("/api/v1/robustness-studies/estimate", json=body).json()
    assert estimate["variant_count"] == 2 and estimate["cross_evaluation_simulations"] > 0


@pytest.mark.integration
def test_create_cancel_and_advance(client, db_session, monkeypatch, base, no_broker):
    study = create(client, base)
    detail = client.get(f"/api/v1/robustness-studies/{study['id']}").json()
    assert [c["variant_key"] for c in detail["children"]] == ["reference", "shaded"]
    assert all(c["status"] == "queued" for c in detail["children"])

    assert client.post(f"/api/v1/robustness-studies/{study['id']}/cancel").json()["status"] == "cancelling"
    monkeypatch.setattr(robustness_tasks, "SessionLocal", lambda: nullcontext(db_session))
    assert robustness_tasks.advance_study(study["id"])["status"] == "cancelled"


@pytest.mark.integration
def test_completed_children_produce_a_result(client, db_session, monkeypatch, base, no_broker):
    study = create(client, base)
    children = db_session.query(OptimizationJob).filter_by(robustness_study_id=study["id"]).all()
    for job, (rho, eps) in zip(sorted(children, key=lambda j: j.variant_key), [(0.9, 0.95), (0.92, 0.6)]):
        job.status, job.progress = "completed", 100
        job.result_json = optimization_result(base, rho, eps).model_dump(mode="json")
    db_session.commit()

    monkeypatch.setattr(robustness_tasks, "SessionLocal", lambda: nullcontext(db_session))
    assert robustness_tasks.advance_study(study["id"])["status"] == "completed"

    db_session.expire_all()
    row = db_session.get(RobustnessStudy, study["id"])
    assert row.progress == 100 and len(row.result_json["outcomes"]) == 2
    assert row.result_json["conclusions"]

    export = client.get(f"/api/v1/robustness-studies/{study['id']}/export")
    assert export.status_code == 200 and export.headers["content-type"] == "application/zip"
    
@pytest.mark.unit
def test_children_follow_request_order_not_insertion_order(base):
    from datetime import datetime, timezone
    from app.services.optimization.robustness_jobs import study_to_detail

    now = datetime(2026, 1, 1, tzinfo=timezone.utc)
    request = RobustnessStudyCreate(base=base, variants=[REFERENCE, SHADED], cross_evaluate=False)
    study = RobustnessStudy(id="s", name="s", status="running", stage="optimizing", progress=0,
                            request_json=request.model_dump(mode="json"), created_at=now, updated_at=now)
    children = [
        OptimizationJob(id=f"{key}-id", name=key, city_id="dubai", status="queued", stage="queued",
                        progress=0, evaluation_count=0, request_json={}, robustness_study_id="s",
                        variant_key=key, created_at=now)
        for key in ("shaded", "reference")  # reversed on purpose; "reference-id" < "shaded-id" would also pass by id
    ]
    children[0].id, children[1].id = "a", "b"  # make the id tie-break contradict the request order
    assert [c.variant_key for c in study_to_detail(study, children).children] == ["reference", "shaded"]