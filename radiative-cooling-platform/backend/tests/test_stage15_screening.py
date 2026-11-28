from types import SimpleNamespace

import numpy as np
import pytest
from pydantic import ValidationError

from app.schemas.optimization import DecisionVariable, MetricConstraint, OptimizationObjective
from app.schemas.surrogate import ScreeningCreate
from app.services.optimization import evaluator as evaluator_module
from app.services.surrogate.screening import (
    Accumulator, ScreeningInputs, estimate_screening, run_screening, score, screening_variables, validate_metrics,
)
from tests.test_stage15_anchors import anchored_bundle
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider
from tests.test_surrogate_core import make_spec


def screening_request(**overrides) -> ScreeningCreate:
    payload = dict(model_id="m", city_ids=["dubai"], year=2023, months=[7], sample_days_per_month=1,
                   material_count=64, top_k=3, audit_count=2,
                   objective=OptimizationObjective(metric="mean_skin_cooling_c", sense="maximize"))
    payload.update(overrides)
    return ScreeningCreate(**payload)


@pytest.mark.unit
def test_accumulator_weighted_mean_and_max():
    accumulator = Accumulator(["mean_skin_cooling_c", "peak_core_temperature_c"], 2)
    one, two = np.array([1.0, 2.0]), np.array([3.0, 0.0])
    accumulator.add(1, {m: (one, one, one) for m in accumulator.metrics})
    accumulator.add(3, {m: (two, two, two) for m in accumulator.metrics})
    result = accumulator.result()
    np.testing.assert_allclose(result["mean_skin_cooling_c"][0], [2.5, 0.5])
    np.testing.assert_allclose(result["peak_core_temperature_c"][0], [3.0, 2.0])


@pytest.mark.unit
def test_feasibility_first_ranking_and_pessimistic_bounds():
    request = SimpleNamespace(
        objective=OptimizationObjective(metric="mean_skin_cooling_c", sense="maximize"),
        constraints=[MetricConstraint(metric="peak_core_temperature_c", operator="<=", threshold=38.0)],
    )
    variables = [DecisionVariable(name="solar_reflectance", lower=0.3, upper=0.98)]
    parameters = [{"solar_reflectance": v} for v in (0.5, 0.7, 0.9)]
    values = {
        "mean_skin_cooling_c": (np.array([3.0, 2.0, 1.0]), np.array([2.5, 1.9, 0.9]), np.array([3.5, 2.1, 1.1])),
        "peak_core_temperature_c": (np.array([38.5, 37.8, 37.0]), np.array([38.4, 37.5, 36.9]),
                                    np.array([38.6, 38.2, 37.1])),
    }
    assert score(values, request, parameters, variables, "point").order().tolist() == [1, 2, 0]
    assert score(values, request, parameters, variables, "pessimistic").order().tolist() == [2, 1, 0]


@pytest.mark.unit
def test_screening_ranges_must_lie_inside_the_model(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    narrowed = screening_variables(spec, [DecisionVariable(name="solar_reflectance", lower=0.8, upper=0.98)])
    assert [v.name for v in narrowed] == ["solar_reflectance", "infrared_emissivity"]
    assert narrowed[0].lower == 0.8
    with pytest.raises(ValueError, match="inside the model range"):
        screening_variables(spec, [DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.98)])
    with pytest.raises(ValueError, match="not variables"):
        screening_variables(spec, [DecisionVariable(name="clothing_insulation_clo", lower=0.2, upper=0.8)])


@pytest.mark.unit
def test_metrics_must_be_surrogate_targets():
    with pytest.raises(ValueError, match="not surrogate targets"):
        validate_metrics(SimpleNamespace(objective=OptimizationObjective(metric="skin_excess_degree_hours"),
                                         constraints=[]), ["mean_skin_cooling_c"])
    validate_metrics(SimpleNamespace(objective=OptimizationObjective(metric="material_demand"), constraints=[]),
                     ["mean_skin_cooling_c"])


@pytest.mark.unit
def test_screening_material_count_is_validated():
    with pytest.raises(ValidationError, match="power of two"):
        screening_request(material_count=100)
    with pytest.raises(ValidationError, match="power of two"):
        screening_request(material_count=32)


@pytest.mark.unit
def test_screening_estimate(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    estimate = estimate_screening(screening_request(), spec, anchored=True)
    assert estimate.sample_count == 1
    assert estimate.context_simulations == 2
    assert estimate.verification_simulations == 3 + 2 + 1
    assert estimate.full_physics_equivalent_simulations == estimate.valid_material_count + 2


@pytest.mark.integration
@pytest.mark.asyncio
async def test_screening_verifies_top_audit_and_base(monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", SyntheticWeatherProvider())
    bundle = anchored_bundle(person, control_material, rc_material, duration_minutes=60)

    result = await run_screening(ScreeningInputs(request=screening_request(), bundle=bundle, model_id="m"))

    roles = [c.role for c in result.candidates]
    assert roles.count("top") == 3 and roles.count("audit") == 2 and roles[-1] == "base"
    assert all(c.physics is not None for c in result.candidates)
    assert [c.surrogate_rank for c in result.candidates if c.role == "top"] == [1, 2, 3]
    assert result.context_simulations == 2
    assert result.verification_simulations == 6
    assert result.valid_material_count + result.rejected_material_count == 64
    assert result.recommended is not None
    assert result.recommended.physics_rank == 1 and result.recommended.role != "base"
    assert result.target_mode == "anchored_residual"


@pytest.mark.integration
@pytest.mark.asyncio
async def test_screening_refuses_when_every_day_is_out_of_domain(monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", SyntheticWeatherProvider())
    bundle = anchored_bundle(person, control_material, rc_material, duration_minutes=60)
    bundle = {**bundle, "feature_ranges": {**bundle["feature_ranges"], "air_temperature_mean_c": (-100.0, -99.0)}}

    with pytest.raises(RuntimeError, match="outside the surrogate training domain"):
        await run_screening(ScreeningInputs(request=screening_request(), bundle=bundle, model_id="m"))