import pytest

from app.schemas.optimization import OptimizationResult
from app.services.two_node import simulate_material_with_weather
from tests.helpers.environment import legacy
from tests.test_optimization_export import detail  # noqa: F401  (fixture)
from tests.test_parameter_participation import ASSUMPTION_PERTURBATIONS, THRESHOLD_C


@pytest.mark.unit
def test_initialization_report_survives_validation(detail):  # noqa: F811
    payload = detail.result.model_dump(mode="json")
    payload["initialization"] = {"strategy": "surrogate", "requested": "surrogate",
                                 "model_id": "m", "warnings": [], "surrogate_members": 4}
    restored = OptimizationResult.model_validate(payload)
    assert restored.initialization["strategy"] == "surrogate"
    assert restored.model_dump()["initialization"]["surrogate_members"] == 4


@pytest.mark.unit
@pytest.mark.parametrize(("baseline_update", "perturbed_update"), ASSUMPTION_PERTURBATIONS)
def test_every_legacy_assumption_participates(hourly_weather, person, rc_material,
                                              baseline_update, perturbed_update):
    baseline = simulate_material_with_weather(120, 10, hourly_weather, person, rc_material,
                                              assumptions=legacy(**baseline_update))
    perturbed = simulate_material_with_weather(120, 10, hourly_weather, person, rc_material,
                                               assumptions=legacy(**perturbed_update))
    assert abs(perturbed.final_skin_temperature_c - baseline.final_skin_temperature_c) > THRESHOLD_C, perturbed_update