"""Stage 22 (ADR 0022): cross-source comparison and sky-longwave diagnostic."""

import math
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import pytest
from pydantic import ValidationError

from app.core.cities import get_city
from app.schemas.weather import WeatherPoint, WeatherSourceMetadata, WeatherTimeSeries
from app.schemas.weather_comparison import WeatherComparisonCreate
from app.services import weather_comparison as comparison_module
from app.services.weather import city_to_response
from app.services.weather_comparison import (
    SKY_METHODS, best_lag, build_comparison, model_longwave_w_m2, pearson,
)
from app.schemas.environment import EnvironmentAssumptions

DUBAI = get_city("dubai")
TZ = ZoneInfo(DUBAI.timezone)


def ghi(hour_utc: float) -> float:
    local = (hour_utc + 4) % 24
    return max(0.0, 900.0 * math.sin(math.pi * (local - 6) / 12)) if 6 <= local <= 18 else 0.0


def series(source_id: str, *, temperature_offset=0.0, ghi_shift_hours=0, longwave=False,
           days=3, substitutions=()) -> WeatherTimeSeries:
    start = datetime(2023, 7, 1, tzinfo=TZ).astimezone(timezone.utc)
    points = []
    for h in range(days * 24 + 1):
        t = start + timedelta(hours=h)
        g = ghi(t.hour - ghi_shift_hours)
        points.append(WeatherPoint(
            timestamp=t.astimezone(TZ),
            air_temperature_c=32.0 + 6 * math.sin(2 * math.pi * (t.hour - 6) / 24) + temperature_offset,
            relative_humidity_percent=45.0 - 10 * math.sin(2 * math.pi * (t.hour - 6) / 24),
            wind_speed_m_s=3.0 + (h % 5) * 0.2,
            ghi_w_m2=g, direct_radiation_w_m2=0.8 * g, diffuse_radiation_w_m2=0.2 * g, dni_w_m2=0.9 * g,
            cloud_cover_percent=10.0 + (h % 7), soil_temperature_c=40.0,
            longwave_down_w_m2=(400.0 + (h % 3)) if longwave else None,
        ))
    return WeatherTimeSeries(
        city=city_to_response(DUBAI), requested_start_time=points[0].timestamp,
        requested_end_time=points[-1].timestamp, points=points,
        source=WeatherSourceMetadata(
            provider=source_id, dataset="test", model="test", latitude=25.2, longitude=55.3,
            elevation_m=16.0, timezone=DUBAI.timezone, downloaded_at=datetime(2024, 1, 1, tzinfo=timezone.utc),
            from_cache=True, attribution="test", payload_sha256=f"sha-{source_id}",
            source_id=source_id, substitutions=list(substitutions),
        ),
    )


def request(**overrides) -> WeatherComparisonCreate:
    payload = dict(city_id="dubai", start_date=date(2023, 7, 1), end_date=date(2023, 7, 2))
    payload.update(overrides)
    return WeatherComparisonCreate(**payload)


@pytest.mark.unit
def test_request_validation():
    with pytest.raises(ValidationError, match="366 days"):
        request(start_date=date(2023, 1, 1), end_date=date(2024, 1, 10))
    with pytest.raises(ValidationError, match="two different"):
        request(sources=["nasa_power", "nasa_power"])
    with pytest.raises(ValidationError, match="before"):
        request(end_date=date(2023, 6, 1))


@pytest.mark.unit
def test_pearson_and_best_lag_helpers():
    assert pearson([1, 2, 3, 4], [2, 4, 6, 8]) == pytest.approx(1.0)
    assert pearson([1, 1, 1], [1, 2, 3]) is None
    assert pearson([1, 2], [1, 2]) is None


@pytest.mark.unit
def test_known_bias_and_aligned_lag():
    result = build_comparison(request(), DUBAI, {
        "open_meteo_era5": series("open_meteo_era5"),
        "nasa_power": series("nasa_power", temperature_offset=1.5, longwave=True,
                             substitutions=["soil proxy"]),
    })
    rows = {row.variable: row for row in result.variables}
    temperature = rows["air_temperature_c"]
    assert temperature.bias_b_minus_a == pytest.approx(1.5)
    assert temperature.rmse == pytest.approx(1.5)
    assert temperature.pearson_r == pytest.approx(1.0)
    assert rows["ghi_w_m2"].bias_b_minus_a == pytest.approx(0.0)
    assert "not like-for-like" in rows["soil_temperature_c"].note
    assert result.aligned_hours == 49  # two local days, both ends inclusive
    assert result.ghi_best_lag_hours == 0
    assert result.warnings == []
    assert result.payload_sha256 == {"open_meteo_era5": "sha-open_meteo_era5", "nasa_power": "sha-nasa_power"}


@pytest.mark.unit
def test_misaligned_time_convention_is_flagged():
    result = build_comparison(request(), DUBAI, {
        "open_meteo_era5": series("open_meteo_era5"),
        "nasa_power": series("nasa_power", ghi_shift_hours=1, longwave=True),
    })
    assert result.ghi_best_lag_hours == 1
    assert any("lag" in w for w in result.warnings)


@pytest.mark.unit
def test_sky_longwave_rows_for_every_method_and_source():
    result = build_comparison(request(), DUBAI, {
        "open_meteo_era5": series("open_meteo_era5"),
        "nasa_power": series("nasa_power", longwave=True),
    })
    assert result.reference_longwave_source == "nasa_power"
    assert {(c.source, c.sky_method) for c in result.sky_longwave} == {
        (s, m) for s in ("open_meteo_era5", "nasa_power") for m in SKY_METHODS
    }
    assert all(c.n == 49 for c in result.sky_longwave)
    point = series("nasa_power").points[0]
    swinbank = EnvironmentAssumptions(sky_temperature_method="swinbank")
    expected = 5.67037e-08 * (0.0552 * (point.air_temperature_c + 273.15) ** 1.5) ** 4
    assert model_longwave_w_m2(point, swinbank) == pytest.approx(expected, rel=1e-6)


@pytest.mark.unit
def test_no_longwave_reference_skips_the_diagnostic():
    result = build_comparison(request(), DUBAI, {
        "open_meteo_era5": series("open_meteo_era5"), "nasa_power": series("nasa_power"),
    })
    assert result.reference_longwave_source is None
    assert result.sky_longwave == []
    assert any("longwave" in w for w in result.warnings)


@pytest.mark.unit
def test_best_lag_prefers_the_smallest_shift_on_ties():
    from app.schemas.weather_comparison import LagCorrelation
    rows = [LagCorrelation(lag_hours=-1, n=10, pearson_r=0.9), LagCorrelation(lag_hours=0, n=10, pearson_r=0.9),
            LagCorrelation(lag_hours=1, n=10, pearson_r=None)]
    assert best_lag(rows) == 0
    assert best_lag([LagCorrelation(lag_hours=0, n=0)]) is None


@pytest.mark.unit
def test_compare_api_fetches_both_sources(client, monkeypatch):
    calls = []

    async def fake_range(**kwargs):
        calls.append(kwargs)
        source = kwargs.get("source", "open_meteo_era5")
        return series(source, longwave=source == "nasa_power")

    monkeypatch.setattr(comparison_module, "get_historical_weather_range", fake_range)
    response = client.post("/api/v1/weather/compare", json={
        "city_id": "dubai", "start_date": "2023-07-01", "end_date": "2023-07-02",
    })
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["aligned_hours"] == 49
    assert {c.get("source", "open_meteo_era5") for c in calls} == {"open_meteo_era5", "nasa_power"}
    assert "source" not in calls[0]
    assert client.post("/api/v1/weather/compare", json={
        "city_id": "atlantis", "start_date": "2023-07-01", "end_date": "2023-07-02",
    }).status_code == 422
