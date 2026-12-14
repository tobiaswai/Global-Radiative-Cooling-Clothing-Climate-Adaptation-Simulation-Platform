"""Near-real-time / recent-past weather source via Open-Meteo Forecast API (Stage 24, ADR 0024).

Serves 0-day-latency hourly recent-past observations/analyses (up to 90 days back)
and short-range NWP forecasts (up to 15 days ahead) while isolating disk cache
keys from ERA5 historical archive payloads via ``provider = "open_meteo_forecast"``.
"""

from __future__ import annotations

from datetime import datetime, timedelta, timezone

import httpx

from app.core.cities import CityConfig
from app.schemas.weather import WeatherPoint, WeatherQualityReport, WeatherSourceMetadata
from app.services.weather_sources.base import WeatherSourceDescriptor
from app.services.weather_sources.open_meteo import OPEN_METEO_TIME_CONVENTION

OPEN_METEO_FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
FORECAST_MAX_PAST_DAYS = 90
FORECAST_MAX_FUTURE_DAYS = 15

FORECAST_OPTIONAL_MAP: dict[str, str] = {
    "cloud_cover": "cloud_cover",
    "soil_temperature_0_to_7cm": "soil_temperature_0cm",
}

FORECAST_SOIL_SUBSTITUTION = (
    "soil_temperature_c <- Open-Meteo Forecast soil_temperature_0cm (0 cm surface NWP layer); "
    "ERA5 provides the 0-7 cm soil layer"
)


class OpenMeteoForecastProvider:
    descriptor = WeatherSourceDescriptor(
        id="open_meteo_forecast",
        label="Near-real-time & recent NWP via Open-Meteo Forecast",
        short_label="Open-Meteo NWP",
        provider="Open-Meteo",
        dataset="Forecast & Recent-Past API",
        model="Best-Match NWP (ECMWF IFS / NOAA GFS)",
        attribution="Near-real-time weather data by Open-Meteo.com (IFS / GFS NWP).",
        first_date=None,
        latency_days=0,
        native_resolution="0.10-0.25 deg global NWP, elevation-adjusted by Open-Meteo",
        time_convention=OPEN_METEO_TIME_CONVENTION,
        provides_longwave=False,
        notes=(
            "Zero-day latency rolling window (~90 days past to 15 days ahead).",
            "Soil temperature uses the 0 cm NWP layer (soil_temperature_0cm).",
        ),
    )

    def validate_window(self, start_local: datetime, end_local: datetime) -> None:
        today = datetime.now(timezone.utc).date()
        earliest = today - timedelta(days=FORECAST_MAX_PAST_DAYS)
        latest = today + timedelta(days=FORECAST_MAX_FUTURE_DAYS)
        if start_local.date() < earliest:
            raise ValueError(
                f"Open-Meteo Forecast serves recent dates from {earliest.isoformat()} onward "
                "(~90-day rolling window). Use open_meteo_era5 or nasa_power for older archives."
            )
        if end_local.date() > latest:
            raise ValueError(
                f"Open-Meteo Forecast extends at most {FORECAST_MAX_FUTURE_DAYS} days ahead "
                f"(through {latest.isoformat()})."
            )

    def build_params(
        self,
        city: CityConfig,
        query_start: datetime,
        query_end: datetime,
        extra_variables: tuple[str, ...],
    ) -> dict[str, str | float]:
        from app.services import weather

        unknown = set(extra_variables) - set(FORECAST_OPTIONAL_MAP)
        if unknown:
            raise ValueError(f"Unsupported weather variables: {sorted(unknown)}")

        mapped_extras = sorted({FORECAST_OPTIONAL_MAP[name] for name in extra_variables})
        hourly = list(weather.HOURLY_VARIABLES) + mapped_extras
        return {
            "provider": self.descriptor.id,
            "latitude": city.latitude,
            "longitude": city.longitude,
            "elevation": city.elevation_m,
            "start_date": query_start.date().isoformat(),
            "end_date": query_end.date().isoformat(),
            "hourly": ",".join(hourly),
            "timezone": city.timezone,
            "wind_speed_unit": "ms",
            "temperature_unit": "celsius",
            "cell_selection": "land",
        }

    async def download(self, params: dict[str, str | float]) -> dict:
        upstream_params = {k: v for k, v in params.items() if k != "provider"}
        async with httpx.AsyncClient(timeout=httpx.Timeout(60.0)) as client:
            response = await client.get(OPEN_METEO_FORECAST_URL, params=upstream_params)

        if response.status_code != 200:
            try:
                body = response.json()
                reason = body.get("reason", response.text)
            except ValueError:
                reason = response.text
            raise RuntimeError(
                f"Open-Meteo Forecast request failed: HTTP {response.status_code}: {reason}"
            )
        return response.json()

    def parse(self, payload: dict, city: CityConfig) -> list[WeatherPoint]:
        from app.services import weather

        hourly = payload.get("hourly")
        if isinstance(hourly, dict) and "soil_temperature_0cm" in hourly:
            patched_hourly = dict(hourly)
            if "soil_temperature_0_to_7cm" not in patched_hourly:
                patched_hourly["soil_temperature_0_to_7cm"] = patched_hourly["soil_temperature_0cm"]
            payload = {**payload, "hourly": patched_hourly}

        return weather.parse_weather_points(payload, city)

    def source_metadata(
        self,
        payload: dict,
        city: CityConfig,
        *,
        from_cache: bool,
        payload_sha256: str,
        quality: WeatherQualityReport,
        extra_variables: tuple[str, ...],
    ) -> WeatherSourceMetadata:
        d = self.descriptor
        substitutions = (
            [FORECAST_SOIL_SUBSTITUTION]
            if "soil_temperature_0_to_7cm" in extra_variables
            else []
        )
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
            substitutions=substitutions,
        )
