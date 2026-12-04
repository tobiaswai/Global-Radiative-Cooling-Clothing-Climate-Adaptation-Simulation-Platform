import csv
import io
import zipfile

import pytest

from app.core.time import utc_now
from app.schemas.optimization import (
    CandidateEvaluation, OptimizationJobDetail, OptimizationResult, ParameterSensitivity,
    SurrogateSearchReport,
)
from app.services.optimization.export import build_optimization_export_zip, candidates_csv
from app.services.two_node import MODEL_VERSION
from tests.test_optimization import make_request
from tests.test_optimization_stage10 import metrics


def candidate(rho, eps):
    return CandidateEvaluation(parameters={"solar_reflectance": rho, "infrared_emissivity": eps},
                               metrics=metrics(), objective_value=0.1, constraint_violation=0.0, feasible=True,
                               constraint_excess={"skin_excess_degree_hours <= 0.5": -0.5}, material_demand=0.5)


@pytest.fixture
def detail(person, control_material, rc_material):
    request = make_request(person, control_material, rc_material)
    now = utc_now()
    result = OptimizationResult(
        verdict="feasible", message="ok", objective=request.objective, constraints=request.constraints,
        best=candidate(0.9, 0.95), baseline=candidate(0.9, 0.95), optical_upper_bound=candidate(0.98, 0.99),
        requirement_map=None, sample_count=3, skipped_samples=[], weather_payload_sha256={"07": "abc"},
        evaluation_count=10, simulation_count=33, generations=2, algorithm="differential_evolution",
        algorithm_message="done", elapsed_seconds=1.0, model_version=MODEL_VERSION,
        parameter_fingerprint="f" * 64,
        sensitivities=[ParameterSensitivity(name="solar_reflectance", probe_low=0.8, probe_high=0.9,
                                            full_range_effects={"mean_skin_temperature_c": -1.0})],
    )
    return OptimizationJobDetail(
        id="job", celery_task_id=None, name="export test", city_id="dubai", status="completed",
        stage="completed", progress=100, evaluation_count=10, error_message=None, created_at=now,
        updated_at=now, started_at=now, completed_at=now, request=request, history=[], result=result,
    )


@pytest.mark.unit
def test_export_zip_contains_all_tables(detail):
    with zipfile.ZipFile(io.BytesIO(build_optimization_export_zip(detail))) as archive:
        names = set(archive.namelist())
        readme = archive.read("README.md").decode()
    assert {"README.md", "candidates.csv", "history.csv", "sensitivities.csv", "result.json"} <= names
    assert "requirement-map.csv" not in names
    assert "**feasible**" in readme and "f" * 64 in readme


@pytest.mark.unit
def test_candidates_csv_has_one_row_per_role(detail):
    rows = list(csv.DictReader(io.StringIO(candidates_csv(detail))))
    assert [r["role"] for r in rows] == ["baseline", "best", "most_demanding"]
    assert float(rows[2]["solar_reflectance"]) == pytest.approx(0.98)
    assert "excess: skin_excess_degree_hours <= 0.5" in rows[0]


@pytest.mark.unit
def test_export_readme_has_search_section(detail):
    report = SurrogateSearchReport(
        strategy="surrogate_assisted",
        model_id="model-xyz",
        target_mode="anchored_residual",
        ranking="pessimistic",
        in_domain_weight_share=1.0,
        stop_reason="stalled",
        assisted_physics_evaluations=20,
        polish_physics_evaluations=70,
        physics_de_equivalent_evaluations=620,
    )
    assisted = detail.model_copy(update={"result": detail.result.model_copy(update={"search": report})})
    with zipfile.ZipFile(io.BytesIO(build_optimization_export_zip(assisted))) as archive:
        readme = archive.read("README.md").decode()
    assert "## Search" in readme
    assert "20 assisted + 70 polish" in readme
    assert "620" in readme
    assert "model-xyz" in readme

    with zipfile.ZipFile(io.BytesIO(build_optimization_export_zip(detail))) as archive:
        assert "## Search" not in archive.read("README.md").decode()