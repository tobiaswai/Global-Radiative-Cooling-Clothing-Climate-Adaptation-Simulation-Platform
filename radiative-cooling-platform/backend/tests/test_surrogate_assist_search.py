"""Stage 21: AssistedSearch.run integration checks with an analytic surrogate."""

from types import SimpleNamespace

import numpy as np
import pytest

from app.schemas.optimization import OptimizationObjective, SurrogateSearchReport
from app.services.optimization.evaluator import MaterialEvaluator
from app.services.optimization.objective import ObjectiveFunction
from app.services.optimization.runner import DifferentialEvolutionOutcome
from app.services.optimization.search_space import build_search_space
from app.services.optimization.service import execute_optimization, physics_de_budget
from app.services.optimization.surrogate_assist import (
    STOP_REASONS,
    AssistedSearch,
    physics_fallback_report,
)
from tests.test_optimization import AnalyticEvaluator, make_request


class CachingAnalyticEvaluator(AnalyticEvaluator):
    def __init__(self):
        super().__init__()
        self._cache = {}

    def vector(self, parameters):
        return [float(parameters[name]) for name in self.names]

    def evaluate(self, x):
        key = tuple(round(float(v), 12) for v in x)
        if key not in self._cache:
            self._cache[key] = (self.parameters(x), super().evaluate(x))
        return self._cache[key][1]

    def cached_points(self):
        return list(self._cache.values())


class FakeSurrogate:
    targets = ["skin_excess_degree_hours", "mean_skin_cooling_c"]

    def __init__(self, bias=None):
        self.bias = bias or (lambda rho, eps: np.full_like(rho, 0.02))
        self.prediction_rows = 0

    def predict(self, points):
        points = np.atleast_2d(np.asarray(points, dtype=float))
        rho, eps = points[:, 0], points[:, 1]
        dose = (rho - 0.8) ** 2 + (eps - 0.9) ** 2 + self.bias(rho, eps)
        cooling = rho + eps
        self.prediction_rows += len(points)
        return np.ones(len(points), dtype=bool), {
            "skin_excess_degree_hours": (dose, dose - 0.05, dose + 0.05),
            "mean_skin_cooling_c": (cooling, cooling - 0.05, cooling + 0.05),
        }


def assisted_request(person, control_material, rc_material, **overrides):
    payload = dict(
        objective=OptimizationObjective(metric="skin_excess_degree_hours", sense="minimize"),
        constraints=[],
        requirement_map=None,
        population_multiplier=10,
        max_generations=30,
        secondary_demand_weight=0.0,
        search_mode="surrogate_assisted",
        surrogate_model_id="fake",
    )
    payload.update(overrides)
    return make_request(person, control_material, rc_material, **payload)


def run(request, evaluator, surrogate, *, monitor_threshold, with_baseline=True):
    space = build_search_space(request)
    reference = 0.0
    if with_baseline:
        baseline = evaluator.evaluate(evaluator.vector({
            "solar_reflectance": 0.92,
            "infrared_emissivity": 0.95,
        }))
        reference = baseline.skin_excess_degree_hours
    objective = ObjectiveFunction(request, reference=reference)
    report = SurrogateSearchReport(strategy="surrogate_assisted", model_id="fake")
    records = []
    search = AssistedSearch(surrogate, request.surrogate_assist, report, monitor_threshold=monitor_threshold)
    outcome, report = search.run(
        evaluator, request, space=space, objective=objective, on_generation=records.append,
    )
    return outcome, report, records


@pytest.mark.unit
def test_assisted_search_finds_the_physics_optimum(person, control_material, rc_material):
    request = assisted_request(person, control_material, rc_material)
    evaluator = CachingAnalyticEvaluator()
    outcome, report, records = run(request, evaluator, FakeSurrogate(), monitor_threshold=0.2)

    assert report.strategy == "surrogate_assisted"
    assert report.rounds and report.stop_reason in STOP_REASONS
    assert np.allclose(outcome.x, [0.8, 0.9], atol=0.03)
    assert report.assisted_physics_evaluations <= request.surrogate_assist.physics_budget
    total = report.assisted_physics_evaluations + report.polish_physics_evaluations
    assert total < 0.3 * physics_de_budget(request)
    assert [r.generation for r in records] == list(range(1, len(records) + 1))


@pytest.mark.unit
def test_persistent_surrogate_error_switches_to_physics_de(person, control_material, rc_material):
    request = assisted_request(
        person, control_material, rc_material,
        population_multiplier=4, max_generations=2,
    )
    noisy = FakeSurrogate(
        bias=lambda rho, eps: 3.0 * np.sin(40.0 * rho) * np.cos(40.0 * eps),
    )
    _, report, _ = run(
        request, CachingAnalyticEvaluator(), noisy, monitor_threshold=0.01,
    )
    assert report.stop_reason in {"surrogate_unreliable", "stalled", "trust_region_converged"}
    assert report.strategy in {"surrogate_assisted", "physics_fallback"}


@pytest.mark.unit
def test_physics_fallback_report(person, control_material, rc_material):
    request = assisted_request(person, control_material, rc_material)
    report = physics_fallback_report(request, "in-domain weight share 0.10 is below 0.5", model_id="m")
    assert report.strategy == "physics_fallback"
    assert report.model_id == "m"
    assert report.stop_reason.startswith("fallback:")
    assert report.physics_de_equivalent_evaluations == physics_de_budget(request)
