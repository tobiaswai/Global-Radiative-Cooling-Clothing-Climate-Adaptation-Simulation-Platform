import numpy as np
import pytest
from pydantic import ValidationError

from app.schemas.optimization import DecisionVariable
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.runner import run_differential_evolution
from app.services.optimization.search_space import build_search_space
from app.services.optimization.warm_start import (
    build_warm_start, compatibility_issues, mix_population, population_size,
)
from app.services.surrogate.training import build_bundle, train_and_validate
from app.services.two_node import simulate_material_with_interpolator
from app.services.weather_interpolation import WeatherInterpolator
from tests.helpers.environment import LEGACY
from tests.test_optimization import AnalyticEvaluator, make_request
from tests.test_stage15_anchors import day_offset_frames
from tests.test_surrogate_core import fast_training, make_spec

TARGETS = ["mean_skin_cooling_c", "skin_excess_degree_hours"]


@pytest.fixture
def prepared_sample(hourly_weather, person, control_material):
    interpolator = WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY)
    control = simulate_material_with_interpolator(120, 10, interpolator, person, control_material)
    return PreparedSample(hourly_weather.requested_start_time, 1, interpolator, control)


@pytest.fixture
def absolute_bundle(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    frame, _ = day_offset_frames()
    training = fast_training(feature_set="base", validation_splits=[], targets=TARGETS)
    outcome = train_and_validate(frame, spec, training)
    bundle = build_bundle(outcome, spec=spec, training=training, model_id="m", dataset_id="d")
    bundle["feature_ranges"] = {name: (-1e9, 1e9) for name in bundle["feature_ranges"]}
    bundle["context_domain"] = None
    return bundle


@pytest.mark.unit
def test_matching_context_has_no_issues(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    request = make_request(person, control_material, rc_material)
    assert compatibility_issues(spec, TARGETS, request) == []


@pytest.mark.unit
def test_incompatible_context_is_reported(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    request = make_request(
        person, control_material, rc_material, duration_minutes=60, requirement_map=None,
        variables=[DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.98)],
    )
    joined = " ".join(compatibility_issues(spec, ["mean_skin_cooling_c"], request))
    assert "duration_minutes" in joined
    assert "exceeds the model range" in joined
    assert "not surrogate targets" in joined


@pytest.mark.unit
def test_surrogate_initialization_is_validated(person, control_material, rc_material):
    with pytest.raises(ValidationError, match="surrogate_model_id"):
        make_request(person, control_material, rc_material, initialization="surrogate")
    with pytest.raises(ValidationError, match="power of two"):
        make_request(person, control_material, rc_material, initialization="surrogate",
                     surrogate_model_id="m", surrogate_candidate_count=1000)


@pytest.mark.unit
def test_mix_population_puts_ranked_points_first():
    ranked = np.array([[0.5, 0.6], [0.7, 0.8], [0.9, 0.9]])
    lower, upper = np.array([0.3, 0.5]), np.array([0.98, 0.99])
    population = mix_population(ranked, lower, upper, size=8, fraction=0.25, seed=1)
    assert population.shape == (8, 2)
    np.testing.assert_allclose(population[:2], ranked[:2])
    assert (population >= lower).all() and (population <= upper).all()


@pytest.mark.unit
def test_differential_evolution_accepts_initial_population(person, control_material, rc_material):
    request = make_request(person, control_material, rc_material, population_multiplier=4,
                           max_generations=3, secondary_demand_weight=0.0)
    init = mix_population(np.array([[0.8, 0.9]]), np.array([0.3, 0.5]), np.array([0.98, 0.99]), 8, 0.5, 0)
    outcome = run_differential_evolution(AnalyticEvaluator(), request, init=init)
    best = outcome.history[0].best_parameters
    assert best["solar_reflectance"] == pytest.approx(0.8, abs=1e-9)
    assert best["infrared_emissivity"] == pytest.approx(0.9, abs=1e-9)


@pytest.mark.unit
def test_warm_start_population_is_inside_the_search_space(prepared_sample, absolute_bundle, person,
                                                          control_material, rc_material):
    request = make_request(person, control_material, rc_material, initialization="surrogate",
                           surrogate_model_id="m", surrogate_candidate_count=64)
    evaluator = MaterialEvaluator(request, [prepared_sample])

    warm = build_warm_start(request, evaluator, [prepared_sample], absolute_bundle, "m")

    space = build_search_space(request)
    assert warm.population.shape == (population_size(request), 2)
    assert (warm.population >= space.lower - 1e-12).all() and (warm.population <= space.upper + 1e-12).all()
    assert warm.report["strategy"] == "surrogate"
    assert warm.report["surrogate_members"] == 4 and warm.report["lhs_members"] == 4
    assert warm.report["in_domain_samples"] == 1
    assert evaluator.evaluation_count == 0  # ranking uses no physics evaluation of candidates


@pytest.mark.unit
def test_warm_start_falls_back_when_out_of_domain(prepared_sample, absolute_bundle, person,
                                                  control_material, rc_material):
    bundle = {**absolute_bundle,
              "feature_ranges": {**absolute_bundle["feature_ranges"], "air_temperature_mean_c": (-100.0, -99.0)}}
    request = make_request(person, control_material, rc_material, initialization="surrogate",
                           surrogate_model_id="m", surrogate_candidate_count=64)
    warm = build_warm_start(request, MaterialEvaluator(request, [prepared_sample]), [prepared_sample], bundle, "m")
    assert warm.population is None
    assert warm.report["strategy"] == "latinhypercube"
    assert "fell back" in warm.report["warnings"][0]