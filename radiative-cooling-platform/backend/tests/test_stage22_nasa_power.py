"""Stage 22 (ADR 0022): NASA POWER provider and source dispatch."""

from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import httpx
import pytest

from app.core.cities import get_city
from app.services import weather as weather_module
from app.services.weather_catalog import sidecar_path
from app.services.weather_sources import get_provider, list_descriptors
from app.services.weather_sources import nasa_power as power_module
from app.services.weather_sources.nasa_power import (
    PERIOD_STAMP_SHIFT, SOIL_SUBSTITUTION, NasaPowerProvider,
)

DUBAI = get_city("dubai")
FILL = -999.0


def power_payload(start_utc: datetime, hours: int, *, fill_at: int | None = None,
                  units: dict[str, str] | None = None, cloud: float = 20.0,
                  include_optional: bool = True) -> dict:
    keys = [(start_utc + timedelta(hours=h)).strftime("%Y%m%d%H") for h in range(hours)]

    def series(fn):
        return {k: (FILL if fill_at == i else fn(i)) for i, k in enumerate(keys)}

    parameters = {
        "T2M": series(lambda i: 35.0 + i * 0.5),
        "RH2M": series(lambda i: 40.0),
        "WS10M": series(lambda i: 3.0),
        "ALLSKY_SFC_SW_DWN": series(lambda i: 600.0),
        "ALLSKY_SFC_SW_DNI": series(lambda i: 700.0),
        "ALLSKY_SFC_SW_DIFF": series(lambda i: 150.0),
        "ALLSKY_SFC_LW_DWN": series(lambda i: 420.0),
    }
    if include_optional:
        parameters["CLOUD_AMT"] = series(lambda i: cloud)
        parameters["TS"] = series(lambda i: 45.0)
    meta = {name: {"units": u} for name, u in (units or {}).items()}
    return {
        "type": "Feature",
        "geometry": {"type": "Point", "coordinates": [55.27, 25.2, 9.5]},
        "properties": {"parameter": parameters},
        "header": {"fill_value": FILL, "time_standard": "UTC"},
        "parameters": meta,
    }


@pytest.mark.unit
def test_registry_lists_both_sources():
    ids = [d.id for d in list_descriptors()]
    assert ids == ["open_meteo_era5", "nasa_power", "open_meteo_forecast"]
    assert get_provider(None).descriptor.id == "open_meteo_era5"
    with pytest.raises(ValueError, match="Unknown weather source"):
        get_provider("era6")


@pytest.mark.unit
def test_parse_restamps_to_period_end_and_converts_to_local_time():
    start = datetime(2023, 7, 15, 6, tzinfo=timezone.utc)
    points = NasaPowerProvider().parse(power_payload(start, 4), DUBAI)
    assert len(points) == 4
    first = points[0]
    assert first.timestamp == (start + PERIOD_STAMP_SHIFT)
    assert first.timestamp.utcoffset() == timedelta(hours=4)
    assert first.direct_radiation_w_m2 == pytest.approx(450.0)  # GHI - DHI
    assert first.dni_w_m2 == 700.0
    assert first.cloud_cover_percent == 20.0
    assert first.soil_temperature_c == 45.0
    assert first.longwave_down_w_m2 == 420.0


@pytest.mark.unit
def test_fill_values_drop_core_points_and_null_optional_values():
    start = datetime(2023, 7, 15, 6, tzinfo=timezone.utc)
    points = NasaPowerProvider().parse(power_payload(start, 4, fill_at=1), DUBAI)
    assert len(points) == 3  # the gap is reported later by normalize_timeline
    payload = power_payload(start, 2)
    first_key = next(iter(payload["properties"]["parameter"]["CLOUD_AMT"]))
    payload["properties"]["parameter"]["CLOUD_AMT"][first_key] = FILL
    assert NasaPowerProvider().parse(payload, DUBAI)[0].cloud_cover_percent is None


@pytest.mark.unit
def test_units_are_converted_or_rejected():
    start = datetime(2023, 7, 15, 6, tzinfo=timezone.utc)
    payload = power_payload(start, 2, units={"ALLSKY_SFC_SW_DWN": "MJ/hr", "CLOUD_AMT": "1", "T2M": "K"},
                            cloud=0.25)
    point = NasaPowerProvider().parse(payload, DUBAI)[0]
    assert point.ghi_w_m2 == pytest.approx(600.0 * 1e6 / 3600.0)
    assert point.cloud_cover_percent == pytest.approx(25.0)
    assert point.air_temperature_c == pytest.approx(35.0 - 273.15)
    with pytest.raises(RuntimeError, match="unsupported unit"):
        NasaPowerProvider().parse(power_payload(start, 2, units={"ALLSKY_SFC_SW_DIFF": "kW/m^2"}), DUBAI)


@pytest.mark.unit
def test_missing_core_parameter_is_an_upstream_error():
    payload = power_payload(datetime(2023, 7, 15, tzinfo=timezone.utc), 2)
    del payload["properties"]["parameter"]["RH2M"]
    with pytest.raises(RuntimeError, match="RH2M"):
        NasaPowerProvider().parse(payload, DUBAI)


@pytest.mark.unit
def test_build_params_namespace_dates_and_optional_parameters():
    tz = ZoneInfo(DUBAI.timezone)
    provider = NasaPowerProvider()
    params = provider.build_params(DUBAI, datetime(2023, 7, 1, 0, tzinfo=tz),
                                   datetime(2023, 8, 1, 13, tzinfo=tz),
                                   ("cloud_cover", "soil_temperature_0_to_7cm"))
    assert params["provider"] == "nasa_power"
    assert params["time-standard"] == "UTC"
    assert params["start"] == "20230630"  # local midnight = 20:00 UTC minus the re-stamp hour
    assert params["end"] == "20230801"
    assert {"CLOUD_AMT", "TS", "ALLSKY_SFC_LW_DWN"} <= set(params["parameters"].split(","))
    plain = provider.build_params(DUBAI, datetime(2023, 7, 1, tzinfo=tz), datetime(2023, 7, 2, tzinfo=tz), ())
    assert "CLOUD_AMT" not in plain["parameters"]
    with pytest.raises(ValueError, match="Unsupported weather variables"):
        provider.build_params(DUBAI, datetime(2023, 7, 1, tzinfo=tz), datetime(2023, 7, 2, tzinfo=tz),
                              ("snow_depth",))


@pytest.mark.unit
def test_date_guards():
    tz = ZoneInfo(DUBAI.timezone)
    provider = NasaPowerProvider()
    with pytest.raises(ValueError, match="2001-01-01"):
        provider.validate_window(datetime(2000, 6, 1, tzinfo=tz), datetime(2000, 6, 2, tzinfo=tz))
    recent = datetime.now(timezone.utc).astimezone(tz)
    with pytest.raises(ValueError, match="delayed"):
        provider.validate_window(recent - timedelta(days=2), recent)
    provider.validate_window(datetime(2023, 7, 1, tzinfo=tz), datetime(2023, 7, 31, tzinfo=tz))


@pytest.mark.unit
def test_open_meteo_params_are_unchanged():
    tz = ZoneInfo(DUBAI.timezone)
    start, end = datetime(2023, 7, 1, tzinfo=tz), datetime(2023, 8, 1, 13, tzinfo=tz)
    via_provider = get_provider("open_meteo_era5").build_params(DUBAI, start, end, ("cloud_cover",))
    direct = weather_module.build_request_params(
        city=DUBAI, start_date=start.date(), end_date=end.date(), extra_variables=("cloud_cover",))
    assert via_provider == direct
    assert "provider" not in direct


@pytest.mark.asyncio
@pytest.mark.unit
async def test_download_retries_then_reports_errors(monkeypatch):
    calls = {"n": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["n"] += 1
        assert "provider" not in request.url.params
        if calls["n"] == 1:
            return httpx.Response(503, json={"messages": ["busy"]})
        return httpx.Response(200, json={"ok": True})

    real_client = httpx.AsyncClient

    async def no_sleep(_seconds):
        return None

    monkeypatch.setattr(power_module, "_sleep", no_sleep)
    monkeypatch.setattr(power_module.httpx, "AsyncClient",
                        lambda **kw: real_client(transport=httpx.MockTransport(handler), **kw))
    assert await NasaPowerProvider().download({"provider": "nasa_power", "start": "20230701"}) == {"ok": True}
    assert calls["n"] == 2

    monkeypatch.setattr(power_module.httpx, "AsyncClient", lambda **kw: real_client(
        transport=httpx.MockTransport(lambda r: httpx.Response(422, json={"messages": ["bad dates"]})), **kw))
    with pytest.raises(RuntimeError, match="HTTP 422: bad dates"):
        await NasaPowerProvider().download({"start": "20230701"})


@pytest.mark.asyncio
@pytest.mark.unit
async def test_range_dispatch_caches_records_catalog_and_metadata(monkeypatch, tmp_path):
    tz = ZoneInfo(DUBAI.timezone)
    start_local = datetime(2023, 7, 15, 10, tzinfo=tz)
    downloads = {"n": 0}

    async def fake_download(self, params):
        downloads["n"] += 1
        begin = datetime.strptime(params["start"], "%Y%m%d").replace(tzinfo=timezone.utc)
        return power_payload(begin, 72)

    monkeypatch.setattr(weather_module, "CACHE_DIRECTORY", tmp_path)
    monkeypatch.setattr(NasaPowerProvider, "download", fake_download)

    kwargs = dict(city=DUBAI, start_time_local=start_local, end_time_local=start_local + timedelta(hours=2),
                  extra_variables=("cloud_cover", "soil_temperature_0_to_7cm"), source="nasa_power")
    series = await weather_module.get_historical_weather_range(**kwargs)
    assert series.source.provider == "NASA POWER"
    assert series.source.source_id == "nasa_power"
    assert series.source.substitutions == [SOIL_SUBSTITUTION]
    assert series.source.from_cache is False
    assert series.points[0].timestamp <= start_local - timedelta(hours=1)
    assert all(p.longwave_down_w_m2 == 420.0 for p in series.points)

    payloads = [p for p in tmp_path.glob("*.json") if not p.name.endswith(".meta.json")]
    assert len(payloads) == 1
    assert sidecar_path(payloads[0]).exists()

    again = await weather_module.get_historical_weather_range(**kwargs)
    assert again.source.from_cache is True
    assert downloads["n"] == 1
    assert date(2023, 7, 15) == again.requested_start_time.date()


@pytest.mark.unit
def test_captured_dubai_power_fixture():
    """Real NASA POWER v2.10.5 response captured by scripts/capture_power_fixture.py (Z1)."""
    import json
    from pathlib import Path

    fixture = Path(__file__).parent / "fixtures" / "weather" / "nasa_power_dubai_2023-07-15.json"
    payload = json.loads(fixture.read_text(encoding="utf-8"))
    points = NasaPowerProvider().parse(payload, DUBAI)
    assert len(points) == 48
    day_points = [p for p in points if p.timestamp.date() == date(2023, 7, 15)]
    peak = max(day_points, key=lambda p: p.ghi_w_m2)
    assert 12 <= peak.timestamp.hour <= 13
    assert peak.ghi_w_m2 > 750.0
    assert all(p.longwave_down_w_m2 is not None and p.longwave_down_w_m2 > 350.0 for p in day_points)
    assert all(p.soil_temperature_c is not None and p.cloud_cover_percent is not None for p in day_points)

