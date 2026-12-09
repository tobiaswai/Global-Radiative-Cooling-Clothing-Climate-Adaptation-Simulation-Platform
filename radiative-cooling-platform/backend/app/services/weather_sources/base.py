"""Weather source abstraction (Stage 22, ADR 0022).

A provider turns (site, local time window, logical extra variables) into a
cacheable request, downloads it, and parses it into ``WeatherPoint`` objects
whose timestamps are aware datetimes and whose hourly radiation values mean
"average over the preceding hour" (the Open-Meteo convention the engine was
built on). Normalisation, gap checks and window coverage stay in
``weather_quality`` and are shared by every provider.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import date, datetime
from typing import Protocol

from app.core.cities import CityConfig
from app.schemas.weather import WeatherPoint, WeatherQualityReport, WeatherSourceMetadata


@dataclass(frozen=True)
class WeatherSourceDescriptor:
    id: str
    label: str
    short_label: str
    provider: str
    dataset: str
    model: str
    attribution: str
    first_date: date | None
    latency_days: int
    native_resolution: str
    time_convention: str
    provides_longwave: bool
    notes: tuple[str, ...] = field(default_factory=tuple)

    def to_dict(self) -> dict:
        payload = asdict(self)
        payload["first_date"] = None if self.first_date is None else self.first_date.isoformat()
        payload["notes"] = list(self.notes)
        return payload


class WeatherProvider(Protocol):
    descriptor: WeatherSourceDescriptor

    def validate_window(self, start_local: datetime, end_local: datetime) -> None:
        """Raise ValueError when the source cannot serve the window."""

    def build_params(
        self, city: CityConfig, query_start: datetime, query_end: datetime,
        extra_variables: tuple[str, ...],
    ) -> dict[str, str | float]:
        """Cache key material. Must be JSON-serialisable and deterministic."""

    async def download(self, params: dict[str, str | float]) -> dict:
        """Fetch the raw payload. Raise RuntimeError on upstream failures."""

    def parse(self, payload: dict, city: CityConfig) -> list[WeatherPoint]:
        """Raw payload -> aware, provider-normalised points (may contain gaps)."""

    def source_metadata(
        self, payload: dict, city: CityConfig, *, from_cache: bool,
        payload_sha256: str, quality: WeatherQualityReport,
        extra_variables: tuple[str, ...],
    ) -> WeatherSourceMetadata:
        """Provenance block written into every WeatherTimeSeries."""
