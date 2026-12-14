"""Registry of public weather sources (Stage 22 & 24, ADR 0022/0024)."""

from __future__ import annotations

from app.schemas.environment import DEFAULT_WEATHER_SOURCE, WEATHER_SOURCE_IDS
from app.services.weather_sources.base import WeatherProvider, WeatherSourceDescriptor
from app.services.weather_sources.nasa_power import NasaPowerProvider
from app.services.weather_sources.open_meteo import OpenMeteoEra5Provider
from app.services.weather_sources.open_meteo_forecast import OpenMeteoForecastProvider

_PROVIDERS: dict[str, WeatherProvider] = {
    "open_meteo_era5": OpenMeteoEra5Provider(),
    "nasa_power": NasaPowerProvider(),
    "open_meteo_forecast": OpenMeteoForecastProvider(),
}
assert tuple(_PROVIDERS) == WEATHER_SOURCE_IDS, "registry and WeatherSourceId must agree"


def get_provider(source_id: str | None) -> WeatherProvider:
    key = source_id or DEFAULT_WEATHER_SOURCE
    try:
        return _PROVIDERS[key]
    except KeyError as error:
        raise ValueError(
            f"Unknown weather source '{source_id}'. Known: {sorted(_PROVIDERS)}"
        ) from error


def list_descriptors() -> list[WeatherSourceDescriptor]:
    return [provider.descriptor for provider in _PROVIDERS.values()]


__all__ = ["DEFAULT_WEATHER_SOURCE", "get_provider", "list_descriptors"]
