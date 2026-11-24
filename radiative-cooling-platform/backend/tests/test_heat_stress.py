from types import SimpleNamespace

import pytest

from app.services import climate_adaptation
from app.services.checkpoints import CheckpointProvenance
from app.services.climate_adaptation import analyze_city_climate_adaptation
from app.services.heat_stress import sample_heat_stress, summarize_heat_stress, summarize_month_heat_stress
from tests.test_stage_8_resume_benchmark import SyntheticWeatherProvider, make_request


def scenario(skins, cores, peak_core):
    return SimpleNamespace(
        time_series=[SimpleNamespace(minute=m, skin_temperature_c=s, core_temperature_c=c)
                     for m, s, c in zip((0, 60, 120), skins, cores)],
        peak_core_temperature_c=peak_core,
    )


@pytest.mark.unit
def test_sample_heat_stress_is_an_exact_integral():
    control = scenario((34, 36, 36), (37, 38, 39), 39.0)
    rc = scenario((34, 35, 35), (37, 37.5, 38), 38.0)
    out = sample_heat_stress(control, rc, skin_threshold_c=35, core_threshold_c=38)
    assert out["control_skin_excess_degree_hours"] == pytest.approx(1.25)  # (15 + 60) K·min
    assert out["rc_skin_excess_degree_hours"] == pytest.approx(0.0)
    assert out["control_core_excess_degree_hours"] == pytest.approx(0.5)
    assert out["rc_peak_core_temperature_c"] == 38.0


def sample(weight, skin_c, skin_rc, peak_c, peak_rc):
    return SimpleNamespace(weight_days=weight, control_skin_excess_degree_hours=skin_c,
                           rc_skin_excess_degree_hours=skin_rc, control_core_excess_degree_hours=0.2,
                           rc_core_excess_degree_hours=0.0, control_peak_core_temperature_c=peak_c,
                           rc_peak_core_temperature_c=peak_rc)


@pytest.mark.unit
def test_month_and_annual_sums():
    month = summarize_month_heat_stress([sample(10, 1.0, 0.5, 38.5, 37.9), sample(21, 2.0, 1.0, 38.1, 38.2)],
                                        core_threshold_c=38.0)
    assert month["control_skin_excess_degree_hours"] == pytest.approx(52.0)
    assert month["control_core_exceedance_days"] == 31
    assert month["rc_core_exceedance_days"] == 21
    assert summarize_month_heat_stress([], 38.0)["control_skin_excess_degree_hours"] == 0

    months = [SimpleNamespace(total_weighted_days=31, **month), SimpleNamespace(total_weighted_days=31, **month)]
    annual = summarize_heat_stress(months, skin_threshold_c=35, core_threshold_c=38)
    assert annual["skin_excess_degree_hours_avoided"] == pytest.approx(2 * (52.0 - 26.0))
    assert annual["skin_excess_reduction_percent"] == pytest.approx(50.0)


@pytest.mark.unit
def test_legacy_months_give_no_summary():
    legacy = SimpleNamespace(control_skin_excess_degree_hours=None)
    assert summarize_heat_stress([legacy], skin_threshold_c=35, core_threshold_c=38) is None


@pytest.mark.unit
def test_thresholds_change_the_checkpoint_request_hash(person, control_material, rc_material):
    base = make_request(person, control_material, rc_material)
    assert CheckpointProvenance.for_request(base) != CheckpointProvenance.for_request(
        base.model_copy(update={"skin_threshold_c": 36.0}))


@pytest.mark.integration
@pytest.mark.asyncio
async def test_city_analysis_reports_heat_stress(monkeypatch, person, control_material, rc_material):
    monkeypatch.setattr(climate_adaptation, "get_historical_weather_range", SyntheticWeatherProvider())
    request = make_request(person, control_material, rc_material).model_copy(update={"start_month": 7, "end_month": 8})
    result = await analyze_city_climate_adaptation(city_id="dubai", request=request)

    stress = result["heat_stress"]
    assert stress["skin_excess_degree_hours_avoided"] == pytest.approx(
        stress["control_skin_excess_degree_hours"] - stress["rc_skin_excess_degree_hours"], abs=1e-3)
    assert stress["control_skin_excess_degree_hours"] == pytest.approx(
        sum(m["control_skin_excess_degree_hours"] for m in result["monthly_results"]), abs=1e-3)
    assert result["monthly_results"][0]["samples"][0]["rc_peak_core_temperature_c"] is not None