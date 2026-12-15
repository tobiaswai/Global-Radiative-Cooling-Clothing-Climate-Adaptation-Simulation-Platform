"""Stage 22 (ADR 0022): weather catalog, prefetch and scheduled refresh."""

from datetime import date, datetime
from types import SimpleNamespace

import pytest
from pydantic import ValidationError

from app.core.config import settings
from app.schemas.weather import WeatherQualityReport
from app.schemas.weather_pipeline import WeatherPrefetchCreate
from app.services import weather as weather_module
from app.services import weather_prefetch as prefetch_module
from app.services.weather_catalog import list_catalog, params_dates, record_catalog_entry, sidecar_path
from app.services.weather_prefetch import latest_complete_month, monthly_prefetch_window
from app.worker import weather_tasks


def quality() -> WeatherQualityReport:
    return WeatherQualityReport(expected_step_seconds=3600, point_count=3)


def write_payload(directory, name="abc123.json"):
    path = directory / name
    path.write_text("{}", encoding="utf-8")
    return path


@pytest.mark.unit
def test_record_and_list_catalog(tmp_path):
    era5 = write_payload(tmp_path, "era5.json")
    power = write_payload(tmp_path, "power.json")
    write_payload(tmp_path, "old.json")  # pre-Stage-22 cache file without sidecar
    record_catalog_entry(era5, source_id="open_meteo_era5", city_id="dubai",
                         params={"start_date": "2023-06-30", "end_date": "2023-08-01"},
                         points=[], quality=quality(), payload_digest="a", from_cache=False,
                         extra_variables=("soil_temperature_0_to_7cm", "cloud_cover"))
    record_catalog_entry(power, source_id="nasa_power", city_id="dubai",
                         params={"start": "20230630", "end": "20230801"},
                         points=[], quality=quality(), payload_digest="b", from_cache=False,
                         extra_variables=())
    entries, unindexed = list_catalog(tmp_path)
    assert unindexed == 1
    assert [e["source"] for e in entries] == ["nasa_power", "open_meteo_era5"]
    assert entries[1]["variables"] == ["cloud_cover", "soil_temperature_0_to_7cm"]
    assert entries[0]["start_date"] == "2023-06-30"
    only_power, _ = list_catalog(tmp_path, source="nasa_power")
    assert len(only_power) == 1
    assert list_catalog(tmp_path, city_id="lhasa")[0] == []


@pytest.mark.unit
def test_cache_hits_never_write_sidecars(tmp_path):
    payload = write_payload(tmp_path)
    kwargs = dict(source_id="open_meteo_era5", city_id="dubai", params={}, points=[],
                  quality=quality(), payload_digest="x", extra_variables=())
    assert record_catalog_entry(payload, from_cache=True, **kwargs) is None
    assert not sidecar_path(payload).exists()
    assert record_catalog_entry(payload, from_cache=False, **kwargs) is not None
    assert record_catalog_entry(tmp_path / "missing.json", from_cache=False, **kwargs) is None
    assert sidecar_path(payload).name == "abc123.meta.json"


@pytest.mark.unit
def test_params_dates_for_both_providers():
    assert params_dates({"start_date": "2023-07-01", "end_date": "2023-07-31"}) == ("2023-07-01", "2023-07-31")
    assert params_dates({"start": "20230701", "end": "20230731"}) == ("2023-07-01", "2023-07-31")


@pytest.mark.unit
def test_monthly_window_matches_the_batch_and_optimizer_window():
    start, end = monthly_prefetch_window(2023, 12, 12, 120)
    assert start == datetime(2023, 12, 1)
    assert end == datetime(2024, 1, 1, 14, 0)


@pytest.mark.unit
def test_latest_complete_month():
    assert latest_complete_month(date(2026, 12, 9), 5) == (2026, 11)
    assert latest_complete_month(date(2026, 12, 3), 7) == (2026, 10)
    assert latest_complete_month(date(2026, 1, 20), 7) == (2025, 12)


@pytest.mark.unit
def test_prefetch_request_validation():
    ok = WeatherPrefetchCreate(city_ids=["Dubai"], start_month="2023-11", end_month="2024-02")
    assert ok.city_ids == ["dubai"]
    assert ok.months == [(2023, 11), (2023, 12), (2024, 1), (2024, 2)]
    with pytest.raises(ValidationError, match="duplicates"):
        WeatherPrefetchCreate(city_ids=["dubai", "DUBAI"], start_month="2023-01", end_month="2023-01")
    with pytest.raises(ValidationError, match="before"):
        WeatherPrefetchCreate(city_ids=["dubai"], start_month="2023-05", end_month="2023-01")
    with pytest.raises(ValidationError, match="24 months"):
        WeatherPrefetchCreate(city_ids=["dubai"], start_month="2020-01", end_month="2022-12")


class RecordingRange:
    def __init__(self, series, fail_city=None):
        self.series, self.fail_city, self.calls = series, fail_city, []

    async def __call__(self, **kwargs):
        self.calls.append(kwargs)
        if kwargs["city"].id == self.fail_city:
            raise RuntimeError("upstream down")
        return self.series


@pytest.mark.unit
def test_prefetch_task_summarises_and_uses_the_preset_variables(monkeypatch, hourly_weather):
    recorder = RecordingRange(hourly_weather, fail_city="lhasa")
    monkeypatch.setattr(prefetch_module, "get_historical_weather_range", recorder)
    payload = WeatherPrefetchCreate(city_ids=["dubai", "lhasa"], source="nasa_power",
                                    start_month="2023-06", end_month="2023-07").model_dump(mode="json")
    result = weather_tasks.prefetch_weather.run(payload)
    assert result["summary"] == {"total": 4, "downloaded": 0, "cached": 2, "failed": 2}
    first = recorder.calls[0]
    assert first["source"] == "nasa_power"
    assert first["extra_variables"] == ("cloud_cover", "soil_temperature_0_to_7cm")
    assert first["require_window_coverage"] is False
    assert first["end_time_local"] == datetime(2023, 7, 1, 14, 0)


@pytest.mark.unit
def test_default_source_prefetch_keeps_the_stage21_signature(monkeypatch, hourly_weather):
    recorder = RecordingRange(hourly_weather)
    monkeypatch.setattr(prefetch_module, "get_historical_weather_range", recorder)
    payload = WeatherPrefetchCreate(city_ids=["dubai"], start_month="2023-07", end_month="2023-07",
                                    environment_preset="legacy_stage1").model_dump(mode="json")
    weather_tasks.prefetch_weather.run(payload)
    assert "source" not in recorder.calls[0]
    assert recorder.calls[0]["extra_variables"] == ()


@pytest.mark.unit
def test_refresh_is_disabled_by_default_and_fetches_latest_month(monkeypatch, hourly_weather, tmp_path):
    monkeypatch.setattr(prefetch_module, "REFRESH_CONFIG_PATH", tmp_path / "weather_refresh_config.json")
    assert weather_tasks.refresh_recent_weather.run() == {"enabled": False}
    recorder = RecordingRange(hourly_weather)
    monkeypatch.setattr(prefetch_module, "get_historical_weather_range", recorder)
    monkeypatch.setattr(settings, "WEATHER_REFRESH_ENABLED", True)
    monkeypatch.setattr(settings, "WEATHER_REFRESH_CITY_IDS", "dubai, atlantis")
    monkeypatch.setattr(settings, "WEATHER_REFRESH_SOURCES", "open_meteo_era5,era6")
    result = weather_tasks.refresh_recent_weather.run()
    assert result["enabled"] is True
    assert [item["city_id"] for item in result["items"]] == ["dubai"]
    assert len(recorder.calls) == 1


@pytest.mark.unit
def test_catalog_sources_and_prefetch_api(client, monkeypatch, tmp_path):
    monkeypatch.setattr(weather_module, "CACHE_DIRECTORY", tmp_path)
    payload = write_payload(tmp_path)
    record_catalog_entry(payload, source_id="nasa_power", city_id="dubai", params={}, points=[],
                         quality=quality(), payload_digest="x", from_cache=False, extra_variables=())
    catalog = client.get("/api/v1/weather/catalog?source=nasa_power").json()
    assert len(catalog["entries"]) == 1 and catalog["total_bytes"] == 2

    sources = client.get("/api/v1/weather/sources").json()
    assert [(s["id"], s["default"]) for s in sources] == [
        ("open_meteo_era5", True),
        ("nasa_power", False),
        ("open_meteo_forecast", False),
    ]

    body = {"city_ids": ["atlantis"], "start_month": "2023-07", "end_month": "2023-07"}
    assert client.post("/api/v1/weather/prefetch", json=body).status_code == 422

    submitted = []
    monkeypatch.setattr(weather_tasks.prefetch_weather, "apply_async",
                        lambda args, queue: submitted.append(args) or SimpleNamespace(id="task-1"))
    response = client.post("/api/v1/weather/prefetch", json={**body, "city_ids": ["dubai", "lhasa"]})
    assert response.status_code == 202
    assert response.json() == {"task_id": "task-1", "total_items": 2}
    assert submitted[0][0]["source"] == "open_meteo_era5"
