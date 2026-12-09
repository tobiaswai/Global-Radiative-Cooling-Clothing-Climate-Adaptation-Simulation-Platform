"""Open-Meteo historical archive (ERA5): the Stage 1-21 source (ADR 0022).

Every method delegates to ``app.services.weather`` at call time, so request
parameters, cache keys and payload hashes are exactly those of Stage 21 and
existing monkeypatches of that module keep working.
"""

from __future__ import annotations

from datetime import datetime, timezone

from app.core.cities import CityConfig
from app.schemas.weather import WeatherPoint, WeatherQualityReport, WeatherSourceMetadata
from app.services.weather_sources.base import WeatherSourceDescriptor

OPEN_METEO_TIME_CONVENTION = (
    "local time stamps; temperature, humidity and wind instantaneous at the stamp, "
    "radiation = mean over the preceding hour"
)


class OpenMeteoEra5Provider:
    descriptor = WeatherSourceDescriptor(
        id="open_meteo_era5",
        label="ERA5 reanalysis via Open-Meteo (default)",
        short_label="Open-Meteo",
        provider="Open-Meteo",
        dataset="Historical Weather API",
        model="ERA5",
        attribution="Weather data by Open-Meteo.com; underlying reanalysis: ERA5.",
        first_date=None,
        latency_days=5,
        native_resolution="0.25 deg (ERA5), elevation-adjusted by Open-Meteo",
        time_convention=OPEN_METEO_TIME_CONVENTION,
        provides_longwave=False,
        notes=("Cloud cover and 0-7 cm soil temperature are native ERA5 variables.",),
    )

    def validate_window(self, start_local: datetime, end_local: datetime) -> None:
        from app.services import weather
        weather.validate_archive_date(end_local)

    def build_params(self, city: CityConfig, query_start: datetime, query_end: datetime,
                     extra_variables: tuple[str, ...]) -> dict[str, str | float]:
        from app.services import weather
        return weather.build_request_params(
            city=city, start_date=query_start.date(), end_date=query_end.date(),
            extra_variables=extra_variables,
        )

    async def download(self, params: dict[str, str | float]) -> dict:
        from app.services import weather
        return await weather.download_open_meteo_payload(params)

    def parse(self, payload: dict, city: CityConfig) -> list[WeatherPoint]:
        from app.services import weather
        return weather.parse_weather_points(payload, city)

    def source_metadata(self, payload: dict, city: CityConfig, *, from_cache: bool,
                        payload_sha256: str, quality: WeatherQualityReport,
                        extra_variables: tuple[str, ...]) -> WeatherSourceMetadata:
        d = self.descriptor
        return WeatherSourceMetadata(
            provider=d.provider,
            dataset=d.dataset,
            model=d.model,
            latitude=float(payload.get("latitude", city.latitude)),
            longitude=float(payload.get("longitude", city.longitude)),
            elevation_m=float(payload.get("elevation", city.elevation_m)),
            timezone=payload.get("timezone", city.timezone),
            downloaded_at=datetime.now(timezone.utc),
            from_cache=from_cache,
            attribution=d.attribution,
            payload_sha256=payload_sha256,
            quality=quality,
            source_id=d.id,
            time_convention=d.time_convention,
        )
