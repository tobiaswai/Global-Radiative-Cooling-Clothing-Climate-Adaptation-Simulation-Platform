"""NASA POWER hourly point API (Stage 22, ADR 0022).

Meteorology comes from MERRA-2 and all-sky radiation from CERES SYN1deg, on a
coarser grid than ERA5 (about 0.5 x 0.625 deg). Conventions applied here:

* Requests use ``time-standard=UTC``; keys are ``YYYYMMDDHH`` UTC strings.
* A value is treated as the mean over the hour that STARTS at its key and is
  re-stamped at the period END (``PERIOD_STAMP_SHIFT``) so that, as with
  Open-Meteo, a point means "mean over the preceding hour". Acceptance Z3
  (GHI cross-correlation lag against ERA5) verifies this choice.
* ``header.fill_value`` (normally -999) marks missing data. A missing core
  variable drops the point, which the shared gap check then reports; a missing
  optional variable becomes None (WEATHER_MISSING_VARIABLE when required).
* POWER has no 0-7 cm soil layer. ``soil_temperature_0_to_7cm`` is served by
  ``TS`` (earth skin temperature) and recorded as a substitution.
* ``ALLSKY_SFC_LW_DWN`` is always requested as a diagnostic of the sky models;
  the physics never reads it.
"""

from __future__ import annotations

import asyncio
import math
from datetime import date, datetime, timedelta
from datetime import timezone as dt_timezone
from zoneinfo import ZoneInfo

import httpx

from app.core.cities import CityConfig
from app.core.config import settings
from app.schemas.weather import WeatherPoint, WeatherQualityReport, WeatherSourceMetadata
from app.services.weather_sources.base import WeatherSourceDescriptor

POWER_HOURLY_URL = "https://power.larc.nasa.gov/api/temporal/hourly/point"
POWER_FIRST_DATE = date(2001, 1, 1)
DEFAULT_FILL_VALUE = -999.0
PERIOD_STAMP_SHIFT = timedelta(hours=1)
MAX_ATTEMPTS = 3
RETRY_STATUS = frozenset({429, 500, 502, 503, 504})
REQUEST_TIMEOUT_SECONDS = 120.0

CORE_PARAMETERS: dict[str, str] = {
    "T2M": "air_temperature_c",
    "RH2M": "relative_humidity_percent",
    "WS10M": "wind_speed_m_s",
    "ALLSKY_SFC_SW_DWN": "ghi_w_m2",
    "ALLSKY_SFC_SW_DNI": "dni_w_m2",
    "ALLSKY_SFC_SW_DIFF": "diffuse_radiation_w_m2",
}
DIAGNOSTIC_PARAMETERS: dict[str, str] = {"ALLSKY_SFC_LW_DWN": "longwave_down_w_m2"}
# Logical (Open-Meteo) optional variable -> POWER parameter -> WeatherPoint field.
OPTIONAL_PARAMETERS: dict[str, str] = {
    "cloud_cover": "CLOUD_AMT",
    "soil_temperature_0_to_7cm": "TS",
}
OPTIONAL_FIELDS: dict[str, str] = {"CLOUD_AMT": "cloud_cover_percent", "TS": "soil_temperature_c"}
FLUX_PARAMETERS = frozenset({
    "ALLSKY_SFC_SW_DWN", "ALLSKY_SFC_SW_DNI", "ALLSKY_SFC_SW_DIFF", "ALLSKY_SFC_LW_DWN",
})
TEMPERATURE_PARAMETERS = frozenset({"T2M", "TS"})
SOIL_SUBSTITUTION = (
    "soil_temperature_c <- NASA POWER TS (earth skin temperature); "
    "ERA5 provides the 0-7 cm soil layer"
)
POWER_TIME_CONVENTION = (
    "UTC hourly means stamped at the period start by POWER, re-stamped at the period end "
    "(mean over the preceding hour) and converted to the site time zone"
)

_FLUX_FACTORS = {
    "w/m2": 1.0, "wm-2": 1.0, "w/m^2": 1.0,
    # An hourly energy sum in Wh/m^2 equals the mean flux in W/m^2.
    "wh/m2": 1.0, "w-hr/m2": 1.0, "whr/m2": 1.0, "wh/m^2": 1.0, "w-hr/m^2": 1.0,
    "mj/hr": 1e6 / 3600.0, "mj/m2/hr": 1e6 / 3600.0, "mj/m^2/hr": 1e6 / 3600.0,
}
_PERCENT_UNITS = {"%", "percent"}
_FRACTION_UNITS = {"1", "-", "fraction", "0-1"}
_CELSIUS_UNITS = {"c", "degc", "°c", "deg c", "celsius"}
_KELVIN_UNITS = {"k", "kelvin"}

# Indirection so tests can skip the back-off.
_sleep = asyncio.sleep


def _to_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        raise ValueError("NASA POWER windows require aware datetimes")
    return value.astimezone(dt_timezone.utc)


def _units(payload: dict, parameter: str) -> str | None:
    info = (payload.get("parameters") or {}).get(parameter) or {}
    units = info.get("units")
    return None if units is None else str(units).strip().lower()


def _flux_factor(payload: dict, parameter: str) -> float:
    units = _units(payload, parameter)
    if units is None:
        return 1.0  # POWER hourly fluxes are W/m^2; Z1 records the actual header
    key = units.replace(" ", "")
    if key not in _FLUX_FACTORS:
        raise RuntimeError(f"NASA POWER {parameter} has unsupported unit {units!r}")
    return _FLUX_FACTORS[key]


def _temperature_offset(payload: dict, parameter: str) -> float:
    units = _units(payload, parameter)
    if units is None or units in _CELSIUS_UNITS:
        return 0.0
    if units in _KELVIN_UNITS:
        return -273.15
    raise RuntimeError(f"NASA POWER {parameter} has unsupported unit {units!r}")


def _cloud_factor(payload: dict) -> float:
    units = _units(payload, "CLOUD_AMT")
    if units is None or units in _PERCENT_UNITS:
        return 1.0
    if units in _FRACTION_UNITS:
        return 100.0
    raise RuntimeError(f"NASA POWER CLOUD_AMT has unsupported unit {units!r}")


def _value(raw: object, fill_value: float) -> float | None:
    if raw is None:
        return None
    try:
        value = float(raw)
    except (TypeError, ValueError):
        return None
    if math.isnan(value) or abs(value - fill_value) < 1e-6 or value <= -998.0:
        return None
    return value


def _error_reason(response: httpx.Response) -> str:
    try:
        body = response.json()
    except ValueError:
        return response.text[:500]
    if isinstance(body, dict):
        for key in ("messages", "message", "detail", "errors"):
            if body.get(key):
                value = body[key]
                return "; ".join(map(str, value)) if isinstance(value, list) else str(value)
    return str(body)[:500]


class NasaPowerProvider:
    descriptor = WeatherSourceDescriptor(
        id="nasa_power",
        label="NASA POWER hourly (MERRA-2 meteorology, CERES radiation)",
        short_label="NASA POWER",
        provider="NASA POWER",
        dataset="POWER Hourly API (point)",
        model="MERRA-2 / CERES SYN1deg",
        attribution=(
            "These data were obtained from the NASA Langley Research Center (LaRC) POWER "
            "Project funded through the NASA Earth Science/Applied Science Program."
        ),
        first_date=POWER_FIRST_DATE,
        latency_days=settings.NASA_POWER_LATENCY_DAYS,
        native_resolution="about 0.5 x 0.625 deg (MERRA-2); 1 deg (CERES SYN1deg)",
        time_convention=POWER_TIME_CONVENTION,
        provides_longwave=True,
        notes=(
            "0-7 cm soil temperature is not available; TS (earth skin temperature) is used.",
            "Downwelling longwave (ALLSKY_SFC_LW_DWN) is recorded for sky-model diagnostics only.",
            "No elevation downscaling: high-altitude sites may differ from ERA5 by several K.",
        ),
    )

    def validate_window(self, start_local: datetime, end_local: datetime) -> None:
        if _to_utc(start_local).date() < POWER_FIRST_DATE:
            raise ValueError(
                "NASA POWER hourly data start on "
                f"{POWER_FIRST_DATE.isoformat()}; choose a later start date."
            )
        latest = datetime.now(dt_timezone.utc).date() - timedelta(days=settings.NASA_POWER_LATENCY_DAYS)
        if end_local.date() > latest:
            raise ValueError(
                f"NASA POWER hourly data are typically delayed by about "
                f"{settings.NASA_POWER_LATENCY_DAYS} days. Please select a date no later than "
                f"{latest.isoformat()}."
            )

    def build_params(self, city: CityConfig, query_start: datetime, query_end: datetime,
                     extra_variables: tuple[str, ...]) -> dict[str, str | float]:
        unknown = set(extra_variables) - set(OPTIONAL_PARAMETERS)
        if unknown:
            raise ValueError(f"Unsupported weather variables: {sorted(unknown)}")
        names = set(CORE_PARAMETERS) | set(DIAGNOSTIC_PARAMETERS)
        names |= {OPTIONAL_PARAMETERS[v] for v in extra_variables}
        # The first re-stamped point comes from the key one hour earlier.
        start_utc = _to_utc(query_start) - PERIOD_STAMP_SHIFT - timedelta(hours=1)
        end_utc = _to_utc(query_end)
        return {
            "provider": "nasa_power",  # cache-key namespace; never sent upstream
            "parameters": ",".join(sorted(names)),
            "community": settings.NASA_POWER_COMMUNITY,
            "latitude": round(float(city.latitude), 4),
            "longitude": round(float(city.longitude), 4),
            "start": start_utc.strftime("%Y%m%d"),
            "end": end_utc.strftime("%Y%m%d"),
            "format": "JSON",
            "time-standard": "UTC",
        }

    async def download(self, params: dict[str, str | float]) -> dict:
        query = {key: value for key, value in params.items() if key != "provider"}
        response: httpx.Response | None = None
        async with httpx.AsyncClient(timeout=httpx.Timeout(REQUEST_TIMEOUT_SECONDS)) as client:
            for attempt in range(1, MAX_ATTEMPTS + 1):
                try:
                    response = await client.get(POWER_HOURLY_URL, params=query)
                except httpx.HTTPError as error:
                    if attempt == MAX_ATTEMPTS:
                        raise RuntimeError(f"NASA POWER request failed: {error}") from error
                    await _sleep(2 ** attempt)
                    continue
                if response.status_code in RETRY_STATUS and attempt < MAX_ATTEMPTS:
                    await _sleep(2 ** attempt)
                    continue
                break
        assert response is not None
        if response.status_code != 200:
            raise RuntimeError(
                f"NASA POWER request failed: HTTP {response.status_code}: {_error_reason(response)}"
            )
        return response.json()

    def parse(self, payload: dict, city: CityConfig) -> list[WeatherPoint]:
        try:
            series: dict[str, dict] = payload["properties"]["parameter"]
        except (KeyError, TypeError) as error:
            raise RuntimeError("NASA POWER response is missing properties.parameter") from error
        for name in CORE_PARAMETERS:
            if name not in series:
                raise RuntimeError(f"NASA POWER response is missing parameter {name}")

        header = payload.get("header") or {}
        fill_value = float(header.get("fill_value", DEFAULT_FILL_VALUE))
        flux = {name: _flux_factor(payload, name) for name in FLUX_PARAMETERS if name in series}
        offsets = {name: _temperature_offset(payload, name)
                   for name in TEMPERATURE_PARAMETERS if name in series}
        cloud_factor = _cloud_factor(payload) if "CLOUD_AMT" in series else 1.0
        tz = ZoneInfo(city.timezone)

        def scaled(name: str, key: str) -> float | None:
            value = _value(series[name].get(key), fill_value)
            if value is None:
                return None
            if name in flux:
                return value * flux[name]
            if name in offsets:
                return value + offsets[name]
            if name == "CLOUD_AMT":
                return min(100.0, max(0.0, value * cloud_factor))
            return value

        points: list[WeatherPoint] = []
        for key in sorted(series["T2M"]):
            try:
                stamp = datetime.strptime(key, "%Y%m%d%H").replace(tzinfo=dt_timezone.utc)
            except ValueError as error:
                raise RuntimeError(f"NASA POWER time key {key!r} is not YYYYMMDDHH") from error
            core = {field: scaled(name, key) for name, field in CORE_PARAMETERS.items()}
            if any(value is None for value in core.values()):
                continue  # reported as a gap by normalize_timeline
            ghi = max(0.0, core["ghi_w_m2"])
            dhi = max(0.0, core["diffuse_radiation_w_m2"])
            optional = {field: scaled(name, key)
                        for name, field in OPTIONAL_FIELDS.items() if name in series}
            longwave = (scaled("ALLSKY_SFC_LW_DWN", key)
                        if "ALLSKY_SFC_LW_DWN" in series else None)
            points.append(WeatherPoint(
                timestamp=(stamp + PERIOD_STAMP_SHIFT).astimezone(tz),
                air_temperature_c=core["air_temperature_c"],
                relative_humidity_percent=core["relative_humidity_percent"],
                wind_speed_m_s=max(0.0, core["wind_speed_m_s"]),
                ghi_w_m2=ghi,
                direct_radiation_w_m2=max(0.0, ghi - dhi),
                diffuse_radiation_w_m2=dhi,
                dni_w_m2=max(0.0, core["dni_w_m2"]),
                longwave_down_w_m2=None if longwave is None else max(0.0, longwave),
                **optional,
            ))
        return points

    def source_metadata(self, payload: dict, city: CityConfig, *, from_cache: bool,
                        payload_sha256: str, quality: WeatherQualityReport,
                        extra_variables: tuple[str, ...]) -> WeatherSourceMetadata:
        d = self.descriptor
        coordinates = ((payload.get("geometry") or {}).get("coordinates")) or []
        longitude = float(coordinates[0]) if len(coordinates) > 0 else city.longitude
        latitude = float(coordinates[1]) if len(coordinates) > 1 else city.latitude
        elevation = (float(coordinates[2]) if len(coordinates) > 2 and coordinates[2] is not None
                     else city.elevation_m)
        substitutions = ([SOIL_SUBSTITUTION] if "soil_temperature_0_to_7cm" in extra_variables else [])
        return WeatherSourceMetadata(
            provider=d.provider,
            dataset=d.dataset,
            model=d.model,
            latitude=latitude,
            longitude=longitude,
            elevation_m=elevation,
            timezone=city.timezone,
            downloaded_at=datetime.now(dt_timezone.utc),
            from_cache=from_cache,
            attribution=d.attribution,
            payload_sha256=payload_sha256,
            quality=quality,
            source_id=d.id,
            time_convention=d.time_convention,
            substitutions=substitutions,
        )
