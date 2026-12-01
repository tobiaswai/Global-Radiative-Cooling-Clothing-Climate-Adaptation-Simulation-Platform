from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from app.api import atlases as atlases_api
from app.models.surrogate import SurrogateModel
from app.schemas.atlas import AtlasCityPrediction, AtlasCreate, AtlasMaterial, AtlasMaterialResult
from app.schemas.surrogate import SurrogateDatasetCreate, TargetPrediction
from app.services import climate_adaptation
from app.services.climate_adaptation import analyze_city_climate_adaptation
from app.services.exposure_statistics import compute_exposure_window_statistics
from app.services.optimization import evaluator as evaluator_module
from app.services.optimization.evaluator import prepare_samples
from app.services.optimization.variables import candidate_material
from app.services.surrogate.atlas import (
    atlas_query_csv, atlas_window, build_atlas_context, compare_with_batch, query_atlas,
    resolve_atlas_material, summarize_cities, verification_batch_request, window_exposure,
)
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.generation import evaluate_material
from app.services.two_node import MODEL_VERSION
from app.services.weather_interpolation import WeatherInterpolator
from tests.helpers.environment import LEGACY
from tests.test_stage15_anchors import anchored_bundle
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider
from tests.test_surrogate_core import make_spec

TARGETS = ("mean_skin_cooling_c", "skin_excess_degree_hours", "mean_core_cooling_c")


@pytest.mark.unit
def test_window_exposure_equals_batch_statistics(hourly_weather):
    air, ghi = window_exposure(WeatherInterpolator.from_series(hourly_weather, assumptions=LEGACY), 120)
    stats = compute_exposure_window_statistics(hourly_weather)
    assert air == pytest.approx(stats.mean_air_temperature_c, abs=1e-9)
    assert ghi == pytest.approx(stats.mean_solar_radiation_w_m2, abs=1e-9)


def context_frame() -> pd.DataFrame:
    return pd.DataFrame({
        "city_id": ["dubai", "dubai", "dubai", "lhasa"],
        "weight_days": [10, 11, 10, 31],
        "in_domain": [True, True, False, True],
        "exposure_eligible": [True, False, True, True],
        "control_skin_excess_degree_hours": [2.0, 1.0, 3.0, 0.5],
    })


def predictions() -> dict:
    cooling = np.array([1.0, 0.1, 0.3])
    dose = np.array([1.5, 0.8, 0.5])
    return {"mean_skin_cooling_c": (cooling, cooling - np.array([0.2, 0.1, 0.2]), cooling + 0.2),
            "skin_excess_degree_hours": (dose, dose - 0.1, dose + 0.1)}


@pytest.mark.unit
def test_city_aggregation_follows_global_batch_rules():
    request = AtlasCreate(model_id="m", city_ids=["dubai", "lhasa"])
    dubai, lhasa = summarize_cities(context_frame(), predictions(), request=request, values_trusted=True)

    assert dubai.in_domain_share == pytest.approx(21 / 31, abs=1e-4)
    assert dubai.source == "physics_required"                  # 0.68 < 0.8
    assert dubai.annual_mean_skin_cooling_c.value == pytest.approx(1.0)  # only the eligible in-domain day
    assert dubai.adaptation_rate_percent == 100.0
    assert dubai.skin_excess_degree_hours_avoided.value == pytest.approx((10 * 0.5 + 11 * 0.2) * 31 / 21, abs=1e-3)
    assert dubai.degree_hours_extrapolated

    assert lhasa.source == "surrogate"
    assert lhasa.adaptation_rate_percent == 100.0 and lhasa.adaptation_rate_lower_percent == 0.0
    assert lhasa.skin_excess_degree_hours_avoided.value == pytest.approx(0.0)

    untrusted = summarize_cities(context_frame(), predictions(), request=request, values_trusted=False)
    assert {c.source for c in untrusted} == {"physics_required"}


@pytest.mark.unit
def test_material_resolution(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    assert resolve_atlas_material(spec, AtlasMaterial(label="x", parameters={"made_up": 1})).material is None
    out = resolve_atlas_material(spec, AtlasMaterial(label="x", parameters={"solar_reflectance": 0.995}))
    assert out.material is not None and out.out_of_range == ["solar_reflectance"]
    base = resolve_atlas_material(spec, AtlasMaterial(label="base"))
    assert base.parameters["solar_reflectance"] == pytest.approx(rc_material.solar_reflectance)


@pytest.fixture
def synthetic_weather(monkeypatch):
    provider = SyntheticWeatherProvider()
    monkeypatch.setattr(evaluator_module, "get_historical_weather_range", provider)
    monkeypatch.setattr(climate_adaptation, "get_historical_weather_range", provider)
    return provider


@pytest.mark.integration
@pytest.mark.asyncio
async def test_atlas_aggregation_reproduces_global_batch_physics(synthetic_weather, person, control_material,
                                                                  rc_material):
    """Feeding physics labels into the atlas aggregator must reproduce the global batch exactly."""
    bundle = anchored_bundle(person, control_material, rc_material, targets=TARGETS, duration_minutes=60)
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    request = AtlasCreate(model_id="m", city_ids=["dubai"], start_month=7, end_month=7, sample_days_per_month=3)
    output = await build_atlas_context(request, bundle)
    assert output.frame["in_domain"].all()
    assert output.summary.context_simulations == 2 * len(output.frame)

    material = candidate_material(spec.base_material, {"solar_reflectance": 0.6, "infrared_emissivity": 0.7})
    samples = (await prepare_samples(atlas_window(spec, request, "dubai"))).samples
    physics = [evaluate_material(s, material, spec) for s in samples]
    labels = {}
    for target in TARGETS:
        values = np.array([getattr(m, target) for m in physics])
        labels[target] = (values, values, values)
    city = summarize_cities(output.frame, labels, request=request, values_trusted=True)[0]

    batch = verification_batch_request(request, spec, material, label="check", city_ids=["dubai"])
    analysis = await analyze_city_climate_adaptation(city_id="dubai", request=batch)

    assert analysis["annual_average_skin_improvement_c"] is not None
    assert city.annual_mean_skin_cooling_c.value == pytest.approx(analysis["annual_average_skin_improvement_c"], abs=1e-3)
    assert city.adaptation_rate_percent == pytest.approx(analysis["climate_adaptation_rate_percent"], abs=1e-3)
    assert city.skin_excess_degree_hours_avoided.value == pytest.approx(
        analysis["heat_stress"]["skin_excess_degree_hours_avoided"], abs=1e-3)


@pytest.mark.integration
@pytest.mark.asyncio
async def test_query_ranks_materials_and_exports(synthetic_weather, person, control_material, rc_material):
    bundle = anchored_bundle(person, control_material, rc_material, duration_minutes=60)
    request = AtlasCreate(model_id="m", city_ids=["dubai", "sydney"], start_month=7, end_month=7,
                          sample_days_per_month=1)
    context = (await build_atlas_context(request, bundle)).frame
    response = query_atlas(
        bundle, context, request,
        [AtlasMaterial(label="hi", parameters={"solar_reflectance": 0.97}),
         AtlasMaterial(label="lo", parameters={"solar_reflectance": 0.4}),
         AtlasMaterial(label="bad", parameters={"made_up": 1.0})],
        atlas_id="a", model_id="m", values_trusted=True, accepted_uses=["prediction"])

    hi, lo, bad = response.materials
    assert not bad.valid and bad.cities == []
    assert response.prediction_rows == 2 * len(context)
    assert {c.rank for c in hi.cities} <= {1, 2} and len(hi.cities) == 2
    assert "material,city_id" in atlas_query_csv(response).replace("\ufeff", "")


def city(city_id: str, cooling: float) -> AtlasCityPrediction:
    return AtlasCityPrediction(
        city_id=city_id, city_name=city_id, country="X", latitude=0, longitude=0, source="surrogate",
        in_domain_share=1.0, weighted_days=31, eligible_weighted_days=31,
        annual_mean_skin_cooling_c=TargetPrediction(value=cooling, lower=cooling - 0.1, upper=cooling + 0.1),
        adaptation_rate_percent=80.0, adaptation_rate_lower_percent=60.0, adaptation_rate_upper_percent=90.0)


@pytest.mark.unit
def test_verification_comparison_gates():
    material = AtlasMaterialResult(label="m", parameters={}, valid=True,
                                   cities=[city("a", 1.0), city("b", 1.5), city("c", 2.0), city("d", 0.5)])
    physics = [SimpleNamespace(city_id=c, status="completed", annual_average_skin_improvement_c=v,
                               climate_adaptation_rate_percent=82.0, analytics_json={})
               for c, v in (("a", 1.02), ("b", 1.48), ("c", 2.03), ("d", 0.49))]
    result = compare_with_batch(material, physics, atlas_id="x", batch_id="b", batch_status="completed",
                                minimum_share=0.8, cooling_threshold=0.05)
    cooling = next(m for m in result.metrics if m.metric == "annual_mean_skin_cooling_c")
    assert cooling.count == 4 and cooling.spearman == pytest.approx(1.0) and cooling.passed
    assert result.passed is True

    physics[0].status = "failed"
    partial = compare_with_batch(material, physics, atlas_id="x", batch_id="b", batch_status="partial_completed",
                                 minimum_share=0.8, cooling_threshold=0.05)
    assert any(r.reason == "physics city is failed" for r in partial.rows)


@pytest.mark.integration
def test_atlas_api_validation(client, db_session, monkeypatch, person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    common = dict(name="m", status="completed", training_spec_json={"target_mode": "anchored_residual"},
                  spec_json=spec.model_dump(mode="json"), targets_json=["mean_skin_cooling_c"],
                  context_sha256=context_sha256(spec), model_version=MODEL_VERSION,
                  parameter_fingerprint=current_fingerprint(spec), bundle_format=4)
    rejected = SurrogateModel(accepted=False, accepted_uses=[], **common)
    ranking = SurrogateModel(accepted=False, accepted_uses=["ranking"], **common)
    db_session.add_all([rejected, ranking])
    db_session.commit()
    monkeypatch.setattr(atlases_api, "build_atlas_task", SimpleNamespace(apply_async=lambda **kw: None))

    assert client.post("/api/v1/surrogate/atlases", json={"model_id": rejected.id}).status_code == 409
    estimate = client.post("/api/v1/surrogate/atlases/estimate",
                           json={"model_id": ranking.id, "city_ids": ["dubai"], "start_month": 7, "end_month": 8})
    assert estimate.status_code == 200 and estimate.json()["context_simulations"] == 2 * 6

    created = client.post("/api/v1/surrogate/atlases", json={"model_id": ranking.id, "city_ids": ["dubai"]})
    assert created.status_code == 202, created.text
    atlas_id = created.json()["id"]
    assert client.get(f"/api/v1/surrogate/atlases/{atlas_id}").json()["request"]["city_ids"] == ["dubai"]
    query = client.post(f"/api/v1/surrogate/atlases/{atlas_id}/query", json={"materials": [{"label": "x"}]})
    assert query.status_code == 409  # not built yet
    assert client.post(f"/api/v1/surrogate/atlases/{atlas_id}/cancel").json()["status"] == "cancelled"