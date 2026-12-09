"""Stage 22 (ADR 0022): file-backed custom site registry."""

import pytest
from pydantic import ValidationError

from app.core import sites as sites_module
from app.core.cities import CITIES, get_city, list_cities
from app.core.config import settings
from app.core.sites import SiteConflictError, archive_custom_site, create_custom_site
from app.schemas.site import CustomSiteCreate
from app.services.weather import city_to_response

KUWAIT = dict(id="kuwait-city", name="Kuwait City", country="Kuwait", latitude=29.3759,
              longitude=47.9774, elevation_m=15.0, timezone="Asia/Kuwait", climate_type="hot_desert")


@pytest.fixture
def registry(monkeypatch, tmp_path):
    path = tmp_path / "sites" / "custom_sites.json"
    monkeypatch.setattr(settings, "custom_sites_path", path)
    monkeypatch.setattr(sites_module, "_cache", None)
    return path


@pytest.mark.unit
def test_create_resolve_and_list(registry):
    site, warnings = create_custom_site(CustomSiteCreate(**KUWAIT))
    assert warnings == []
    assert registry.exists()
    city = get_city("Kuwait-City ")
    assert city.latitude == pytest.approx(29.3759)
    assert city.timezone == "Asia/Kuwait"
    assert "kuwait-city" in {c.id for c in list_cities()}
    assert "kuwait-city" not in {c.id for c in list_cities(include_custom=False)}
    assert city_to_response(city).custom is True
    assert city_to_response(get_city("dubai")).custom is False


@pytest.mark.unit
def test_ids_are_unique_and_builtin_ids_are_reserved(registry):
    create_custom_site(CustomSiteCreate(**KUWAIT))
    with pytest.raises(SiteConflictError, match="already exists"):
        create_custom_site(CustomSiteCreate(**KUWAIT))
    with pytest.raises(SiteConflictError, match="built-in"):
        create_custom_site(CustomSiteCreate(**{**KUWAIT, "id": "dubai"}))


@pytest.mark.unit
def test_validation_rejects_bad_sites():
    with pytest.raises(ValidationError, match="time zone"):
        CustomSiteCreate(**{**KUWAIT, "timezone": "Mars/Olympus"})
    with pytest.raises(ValidationError):
        CustomSiteCreate(**{**KUWAIT, "id": "Kuwait City"})
    with pytest.raises(ValidationError):
        CustomSiteCreate(**{**KUWAIT, "latitude": 91})


@pytest.mark.unit
def test_nearby_and_high_altitude_warnings(registry):
    dubai = CITIES["dubai"]
    _, warnings = create_custom_site(CustomSiteCreate(**{
        **KUWAIT, "id": "dubai-marina", "latitude": dubai.latitude + 0.01,
        "longitude": dubai.longitude - 0.01, "timezone": "Asia/Dubai",
    }))
    assert any("'dubai'" in w for w in warnings)
    _, warnings = create_custom_site(CustomSiteCreate(**{**KUWAIT, "id": "la-paz", "latitude": -16.5,
                                                         "longitude": -68.15, "elevation_m": 3640,
                                                         "timezone": "America/La_Paz"}))
    assert any("high-altitude" in w for w in warnings)


@pytest.mark.unit
def test_archive_hides_but_keeps_resolving(registry):
    create_custom_site(CustomSiteCreate(**KUWAIT))
    archived = archive_custom_site("kuwait-city")
    assert archived.archived_at is not None
    assert "kuwait-city" not in {c.id for c in list_cities()}
    assert "kuwait-city" in {c.id for c in list_cities(include_archived=True)}
    assert get_city("kuwait-city").name == "Kuwait City"
    assert archive_custom_site("kuwait-city").archived_at == archived.archived_at  # idempotent
    with pytest.raises(SiteConflictError):
        archive_custom_site("dubai")
    with pytest.raises(KeyError):
        archive_custom_site("atlantis")


@pytest.mark.unit
def test_unknown_city_message_is_unchanged(registry):
    with pytest.raises(ValueError, match="City not supported 'atlantis'"):
        get_city("atlantis")


@pytest.mark.unit
def test_sites_api(client, registry):
    created = client.post("/api/v1/weather/sites", json=KUWAIT)
    assert created.status_code == 201, created.text
    assert created.json()["warnings"] == []
    assert client.post("/api/v1/weather/sites", json=KUWAIT).status_code == 409
    assert client.post("/api/v1/weather/sites", json={**KUWAIT, "id": "x y"}).status_code == 422

    listed = client.get("/api/v1/weather/sites").json()["sites"]
    assert [s["id"] for s in listed] == ["kuwait-city"]
    cities = client.get("/api/v1/weather/cities").json()
    assert any(c["id"] == "kuwait-city" and c["custom"] for c in cities)

    assert client.delete("/api/v1/weather/sites/kuwait-city").status_code == 200
    assert client.get("/api/v1/weather/sites").json()["sites"] == []
    assert len(client.get("/api/v1/weather/sites?include_archived=true").json()["sites"]) == 1
    assert client.delete("/api/v1/weather/sites/atlantis").status_code == 404
    assert client.delete("/api/v1/weather/sites/dubai").status_code == 409
