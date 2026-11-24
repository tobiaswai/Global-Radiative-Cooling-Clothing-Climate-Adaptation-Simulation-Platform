from types import SimpleNamespace

import pytest

from app.core.time import utc_now
from app.services.batch_comparison import ComparisonError, compare_batches, comparison_csv
from tests.test_stage_8_observability import make_request_json


def city(city_id, skin, status="completed"):
    return SimpleNamespace(
        city_id=city_id, city_name=city_id.title(), country="X", status=status,
        climate_adaptation_rate_percent=50.0, exposure_coverage_percent=80.0,
        annual_average_skin_improvement_c=skin, annual_average_core_improvement_c=0.3,
        skin_improvement_p90_c=skin + 0.5,
        analytics_json={"heat_stress": {"skin_excess_degree_hours_avoided": skin * 10,
                                        "core_excess_degree_hours_avoided": 0.1, "rc_core_exceedance_days": 3},
                        "data_quality": {"checkpoint_provenance": {"model_version": "0.11.0"}}},
    )


def batch(batch_id, cities, environment=None):
    request = make_request_json("dubai")
    if environment:
        request["environment_assumptions"] = {**request["environment_assumptions"], **environment}
    return SimpleNamespace(id=batch_id, status="completed", created_at=utc_now(),
                           request_json=request, city_results=cities)


NAMES = ("a", "b", "c", "d")


@pytest.mark.unit
def test_deltas_rank_agreement_and_request_differences():
    a = batch("A", [city(n, 1.0 + i) for i, n in enumerate(NAMES)])
    b = batch("B", [city(n, 1.1 * (1.0 + i)) for i, n in enumerate(NAMES)],
              environment={"mean_radiant_temperature_method": "air_plus_solar_linear"})
    result = compare_batches([a, b])

    row = next(r for r in result.rows if r.city_id == "d" and r.metric == "annual_average_skin_improvement_c")
    assert row.values == [4.0, pytest.approx(4.4)]
    assert row.deltas[1] == pytest.approx(0.4)
    rank = next(r for r in result.rank_agreement if r.metric == "annual_average_skin_improvement_c")
    assert rank.spearman == pytest.approx(1.0)
    assert any(d.field == "environment_assumptions.mean_radiant_temperature_method"
               for d in result.request_differences)
    assert "a,A,X,climate_adaptation_rate_percent" in comparison_csv(result).replace("\r", "")


@pytest.mark.unit
def test_failed_city_is_excluded_and_reported():
    a = batch("A", [city(n, 1.0) for n in NAMES])
    b = batch("B", [city(n, 1.0, status="failed" if n == "d" else "completed") for n in NAMES])
    result = compare_batches([a, b], baseline_id="B")
    assert result.common_city_ids == ["a", "b", "c"]
    assert result.missing_city_ids == {"A": [], "B": ["d"]}
    assert result.baseline_batch_id == "B"


@pytest.mark.unit
def test_invalid_comparisons_are_rejected():
    a = batch("A", [city("a", 1.0)])
    with pytest.raises(ComparisonError):
        compare_batches([a])
    with pytest.raises(ComparisonError):
        compare_batches([a, batch("B", [])], baseline_id="Z")