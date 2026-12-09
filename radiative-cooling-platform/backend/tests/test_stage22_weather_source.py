"""Stage 22 (ADR 0022): weather_source in EnvironmentAssumptions and hash invariance."""

import pytest
from pydantic import ValidationError

from app.schemas.environment import (
    DEFAULT_WEATHER_SOURCE, EnvironmentAssumptions, preset_assumptions,
)
from app.schemas.robustness import VARIANT_PRESETS, apply_variant
from app.services.environment_model import required_weather_variables, weather_request_options
from app.services.optimization.warm_start import compatibility_issues
from app.services.reproducibility import parameter_fingerprint
from app.services.surrogate.context import context_sha256
from tests.test_optimization import make_request
from tests.test_surrogate_core import make_spec

NASA = {"weather_source": "nasa_power"}


@pytest.mark.unit
def test_default_source_is_omitted_from_every_dump():
    default = EnvironmentAssumptions()
    assert default.weather_source == DEFAULT_WEATHER_SOURCE
    assert "weather_source" not in default.model_dump()
    assert "weather_source" not in default.model_dump(mode="json")
    explicit = EnvironmentAssumptions(weather_source="open_meteo_era5")
    assert explicit.model_dump(mode="json") == default.model_dump(mode="json")


@pytest.mark.unit
def test_non_default_source_is_serialised_and_round_trips():
    nasa = EnvironmentAssumptions(**NASA)
    dumped = nasa.model_dump(mode="json")
    assert dumped["weather_source"] == "nasa_power"
    assert EnvironmentAssumptions(**dumped) == nasa
    with pytest.raises(ValidationError):
        EnvironmentAssumptions(weather_source="era6")


@pytest.mark.unit
def test_parameter_fingerprint_unchanged_for_default_source():
    legacy = preset_assumptions("legacy_stage1")
    assert parameter_fingerprint(legacy) == parameter_fingerprint(
        legacy.model_copy(update={"weather_source": "open_meteo_era5"}))
    assert parameter_fingerprint(EnvironmentAssumptions()) != parameter_fingerprint(
        EnvironmentAssumptions(**NASA))


@pytest.mark.unit
def test_context_hash_unchanged_for_default_source(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    explicit = make_spec(person, control_material, rc_material,
                         environment_assumptions=spec.environment_assumptions.model_copy(
                             update={"weather_source": "open_meteo_era5"}))
    nasa = make_spec(person, control_material, rc_material,
                     environment_assumptions=spec.environment_assumptions.model_copy(update=NASA))
    assert context_sha256(spec) == context_sha256(explicit)
    assert context_sha256(spec) != context_sha256(nasa)


@pytest.mark.unit
def test_weather_request_options_keep_the_stage21_signature_for_default():
    default = EnvironmentAssumptions()
    assert weather_request_options(default) == {"extra_variables": required_weather_variables(default)}
    nasa = EnvironmentAssumptions(**NASA)
    assert weather_request_options(nasa) == {
        "extra_variables": required_weather_variables(nasa), "source": "nasa_power",
    }


@pytest.mark.unit
def test_describe_names_the_source_and_the_soil_proxy():
    default_notes = EnvironmentAssumptions().describe()
    assert default_notes[0] == ("Air temperature, relative humidity, 10 m wind speed and GHI are "
                                "taken from ERA5 via Open-Meteo.")
    assert not any("TS" in note for note in default_notes)
    nasa_notes = EnvironmentAssumptions(**NASA).describe()
    assert "NASA POWER" in nasa_notes[0]
    assert any("earth skin temperature" in note for note in nasa_notes)
    shaded = EnvironmentAssumptions(mean_radiant_temperature_method="equal_to_air", **NASA).describe()
    assert not any("earth skin temperature" in note for note in shaded)


@pytest.mark.unit
def test_surrogate_compatibility_names_the_weather_source(person, control_material, rc_material):
    spec = make_spec(person, control_material, rc_material)
    request = make_request(person, control_material, rc_material,
                           environment_assumptions=spec.environment_assumptions.model_copy(update=NASA))
    issues = compatibility_issues(spec, ["mean_skin_cooling_c"], request)
    assert "weather_source: model open_meteo_era5 vs request nasa_power" in issues
    assert "environment_assumptions differ from the model context" not in issues


@pytest.mark.unit
def test_nasa_power_robustness_preset(person, control_material, rc_material):
    base = make_request(person, control_material, rc_material)
    child = apply_variant(base, VARIANT_PRESETS["nasa-power"])
    assert child.environment_assumptions.weather_source == "nasa_power"
    assert (child.environment_assumptions.model_dump(exclude={"weather_source"})
            == base.environment_assumptions.model_dump())


@pytest.mark.unit
def test_openapi_is_generated(client):
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/api/v1/weather/compare" in response.json()["paths"]
