import numpy as np
import pytest
from pydantic import ValidationError

from app.schemas.optimization import DecisionVariable, MetricConstraint, OptimizationCreate
from app.schemas.simulation import MaterialInput, PersonInput
from app.services.optimization.objective import INFEASIBLE_OFFSET, ObjectiveFunction
from app.services.optimization.service import assisted_budgets, estimate_optimization, physics_de_budget
from app.services.optimization.surrogate_assist import (
    kernel_correction,
    select_infill,
    surrogate_scores,
    trust_box,
    update_radius,
)


def _request(**overrides) -> OptimizationCreate:
    payload = dict(
        city_id="guangzhou",
        person=PersonInput(),
        control_material=MaterialInput(name="c"),
        base_material=MaterialInput(name="b"),
        requirement_map=None,
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.3, upper=0.98),
            DecisionVariable(name="infrared_emissivity", lower=0.5, upper=0.99),
        ],
        constraints=[MetricConstraint(metric="peak_core_temperature_c", threshold=38.0)],
    )
    payload.update(overrides)
    return OptimizationCreate(**payload)


def test_trust_box_is_clipped_to_unit_cube():
    low, high = trust_box([0.9, 0.1], 0.3)
    assert np.allclose(low, [0.6, 0.0])
    assert np.allclose(high, [1.0, 0.4])


@pytest.mark.parametrize(
    "ratio,edge,expected",
    [(None, False, 0.25), (0.1, True, 0.25), (0.5, True, 0.5),
     (0.9, False, 0.5), (0.9, True, 1.0)],
)
def test_update_radius(ratio, edge, expected):
    assert update_radius(0.5, ratio, edge) == pytest.approx(expected)


def test_select_infill_respects_order_separation_and_exclusion():
    points = np.array([[0.5, 0.5], [0.51, 0.5], [0.9, 0.9], [0.1, 0.1]])
    scores = np.array([1.0, 0.5, 2.0, 3.0])
    assert select_infill(points, scores, 3, min_distance=0.05) == [1, 2, 3]
    assert select_infill(
        points, scores, 1, min_distance=0.05,
        exclude=np.array([[0.5, 0.5], [0.51, 0.5]])
    ) == [2]


def test_kernel_correction_shrinks_with_distance():
    archive = np.array([[0.0, 0.0]])
    residuals = np.array([[1.5]])
    near_far = kernel_correction(
        np.array([[0.0, 0.0], [1.0, 1.0]]),
        archive,
        residuals,
        length=0.1,
    )
    assert near_far[0, 0] == pytest.approx(1.0)
    assert abs(near_far[1, 0]) < 1e-12


def test_surrogate_scores_pessimistic_constraint_bound():
    request = _request()
    objective = ObjectiveFunction(request, reference=2.0)
    predicted = {
        "skin_excess_degree_hours": (np.array([1.5]), np.array([1.4]), np.array([1.6])),
        "peak_core_temperature_c": (np.array([37.9]), np.array([37.8]), np.array([38.1]),
        ),
    }
    parameters = [{"solar_reflectance": 0.98, "infrared_emissivity": 0.99}]
    point = surrogate_scores(predicted, request, objective, parameters, "point")
    pessimistic = surrogate_scores(predicted, request, objective, parameters, "pessimistic")
    assert point[0] < INFEASIBLE_OFFSET
    assert pessimistic[0] == pytest.approx(INFEASIBLE_OFFSET + 0.1, abs=1e-9)


def test_assisted_requires_model_and_lhs():
    with pytest.raises(ValidationError):
        _request(search_mode="surrogate_assisted")
    with pytest.raises(ValidationError):
        _request(
            search_mode="surrogate_assisted",
            surrogate_model_id="m",
            initialization="surrogate",
        )


def test_assisted_budget_is_a_fraction_of_physics_de():
    request = _request(search_mode="surrogate_assisted", surrogate_model_id="m")
    estimate = estimate_optimization(request)
    assert estimate.optimizer_evaluation_budget == sum(assisted_budgets(request))
    assert estimate.optimizer_evaluation_budget <= 0.3 * physics_de_budget(request)


def test_stop_reasons_used_by_the_search_are_declared():
    import inspect
    import re

    from app.services.optimization import surrogate_assist as module

    source = inspect.getsource(module.AssistedSearch.run)
    used = set(re.findall(r'stop(?:, fallback)? = "(\w+)"', source))
    assert used and used <= set(module.STOP_REASONS)
