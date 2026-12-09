"""Agreement between two weather sources; sky-longwave diagnostic (Stage 22, ADR 0022).

The comparison is descriptive: it quantifies how much the boundary conditions
depend on the chosen reanalysis, and how far each configured sky-temperature
rule is from the downwelling longwave reported by NASA POWER (CERES). Neither
result changes the physics.
"""

from __future__ import annotations

import asyncio
import math
from collections.abc import Sequence
from datetime import datetime, time, timedelta, timezone

from app.core.cities import CityConfig
from app.schemas.environment import DEFAULT_WEATHER_SOURCE
from app.schemas.weather import WeatherPoint, WeatherTimeSeries
from app.schemas.weather_comparison import (
    LagCorrelation, SkyLongwaveCheck, VariableAgreement, WeatherComparisonCreate,
    WeatherComparisonResponse,
)
from app.services.environment_model import sky_temperature_c
from app.services.model_parameters import get_parameter_value
from app.services.weather import city_to_response, get_historical_weather_range
from app.services.weather_quality import WeatherDataError

KELVIN_OFFSET = 273.15
STEFAN_BOLTZMANN = get_parameter_value("stefan_boltzmann_constant")
COMPARED_VARIABLES: tuple[tuple[str, str], ...] = (
    ("air_temperature_c", "C"),
    ("relative_humidity_percent", "%"),
    ("wind_speed_m_s", "m/s"),
    ("ghi_w_m2", "W/m2"),
    ("dni_w_m2", "W/m2"),
    ("diffuse_radiation_w_m2", "W/m2"),
    ("cloud_cover_percent", "%"),
    ("soil_temperature_c", "C"),
)
EXTRA_VARIABLES = ("cloud_cover", "soil_temperature_0_to_7cm")
SKY_METHODS = ("humidity_offset", "fixed_offset", "swinbank", "brutsaert_cloud")
MAX_LAG_HOURS = 3
ROUND = 4


def _round(value: float | None) -> float | None:
    return None if value is None else round(float(value), ROUND)


def pearson(a: Sequence[float], b: Sequence[float]) -> float | None:
    n = len(a)
    if n < 3:
        return None
    mean_a, mean_b = sum(a) / n, sum(b) / n
    cov = sum((x - mean_a) * (y - mean_b) for x, y in zip(a, b))
    var_a = sum((x - mean_a) ** 2 for x in a)
    var_b = sum((y - mean_b) ** 2 for y in b)
    if var_a <= 0.0 or var_b <= 0.0:
        return None
    return cov / math.sqrt(var_a * var_b)


def agreement(name: str, unit: str, a: Sequence[float], b: Sequence[float],
              note: str | None = None) -> VariableAgreement:
    n = len(a)
    if n == 0:
        return VariableAgreement(variable=name, unit=unit, n=0, note=note or "no common values")
    diffs = [y - x for x, y in zip(a, b)]
    return VariableAgreement(
        variable=name, unit=unit, n=n,
        mean_a=_round(sum(a) / n), mean_b=_round(sum(b) / n),
        bias_b_minus_a=_round(sum(diffs) / n),
        mae=_round(sum(abs(d) for d in diffs) / n),
        rmse=_round(math.sqrt(sum(d * d for d in diffs) / n)),
        pearson_r=_round(pearson(a, b)),
        note=note,
    )


def _index(series: WeatherTimeSeries, start: datetime, end: datetime) -> dict[datetime, WeatherPoint]:
    return {p.timestamp.astimezone(timezone.utc): p for p in series.points
            if start <= p.timestamp.astimezone(timezone.utc) <= end}


def ghi_lag_correlations(a: dict[datetime, WeatherPoint], b: dict[datetime, WeatherPoint],
                         max_lag: int = MAX_LAG_HOURS) -> list[LagCorrelation]:
    """r(GHI_a(t), GHI_b(t + lag)). The best lag is 0 h when both sources use the
    same time convention (acceptance Z3)."""
    rows = []
    for lag in range(-max_lag, max_lag + 1):
        shift = timedelta(hours=lag)
        pairs = [(pa.ghi_w_m2, b[t + shift].ghi_w_m2) for t, pa in a.items() if t + shift in b]
        xs, ys = [x for x, _ in pairs], [y for _, y in pairs]
        rows.append(LagCorrelation(lag_hours=lag, n=len(pairs), pearson_r=_round(pearson(xs, ys))))
    return rows


def best_lag(rows: Sequence[LagCorrelation]) -> int | None:
    scored = [r for r in rows if r.pearson_r is not None]
    if not scored:
        return None
    return max(scored, key=lambda r: (r.pearson_r, -abs(r.lag_hours))).lag_hours


def model_longwave_w_m2(point: WeatherPoint, assumptions) -> float:
    sky = sky_temperature_c(point.air_temperature_c, point.relative_humidity_percent,
                            point.cloud_cover_percent, assumptions)
    return STEFAN_BOLTZMANN * (sky + KELVIN_OFFSET) ** 4


def sky_longwave_checks(source_id: str, points: dict[datetime, WeatherPoint],
                        reference: dict[datetime, float], base_assumptions) -> list[SkyLongwaveCheck]:
    checks = []
    for method in SKY_METHODS:
        assumptions = base_assumptions.model_copy(update={"sky_temperature_method": method})
        model, observed = [], []
        for t, point in points.items():
            if t not in reference:
                continue
            try:
                model.append(model_longwave_w_m2(point, assumptions))
            except WeatherDataError:
                continue  # e.g. brutsaert_cloud without cloud cover at this hour
            observed.append(reference[t])
        n = len(model)
        if n == 0:
            checks.append(SkyLongwaveCheck(source=source_id, sky_method=method, n=0))
            continue
        diffs = [m - o for m, o in zip(model, observed)]
        checks.append(SkyLongwaveCheck(
            source=source_id, sky_method=method, n=n,
            mean_model_w_m2=_round(sum(model) / n), mean_reference_w_m2=_round(sum(observed) / n),
            bias_w_m2=_round(sum(diffs) / n),
            rmse_w_m2=_round(math.sqrt(sum(d * d for d in diffs) / n)),
            pearson_r=_round(pearson(model, observed)),
        ))
    return checks


def window_bounds(request: WeatherComparisonCreate, city: CityConfig) -> tuple[datetime, datetime]:
    from zoneinfo import ZoneInfo
    tz = ZoneInfo(city.timezone)
    start = datetime.combine(request.start_date, time(0), tzinfo=tz)
    end = datetime.combine(request.end_date + timedelta(days=1), time(0), tzinfo=tz)
    return start, end


def build_comparison(request: WeatherComparisonCreate, city: CityConfig,
                     series: dict[str, WeatherTimeSeries]) -> WeatherComparisonResponse:
    source_a, source_b = request.sources
    start, end = window_bounds(request, city)
    start_utc, end_utc = start.astimezone(timezone.utc), end.astimezone(timezone.utc)
    a = _index(series[source_a], start_utc, end_utc)
    b = _index(series[source_b], start_utc, end_utc)
    common = sorted(set(a) & set(b))
    warnings: list[str] = []
    substitutions = {s: list(series[s].source.substitutions) for s in request.sources}

    variables = []
    for name, unit in COMPARED_VARIABLES:
        pairs = [(getattr(a[t], name), getattr(b[t], name)) for t in common]
        pairs = [(x, y) for x, y in pairs if x is not None and y is not None]
        note = None
        if name == "soil_temperature_c" and any(substitutions.values()):
            note = "not like-for-like: " + "; ".join(s for subs in substitutions.values() for s in subs)
        variables.append(agreement(name, unit, [x for x, _ in pairs], [y for _, y in pairs], note))

    lags = ghi_lag_correlations(a, b)
    lag = best_lag(lags)
    if lag not in (0, None):
        warnings.append(
            f"GHI agrees best at a {lag:+d} h lag: the time conventions of the two sources "
            "are not aligned (check PERIOD_STAMP_SHIFT, ADR 0022)"
        )

    reference_source = next(
        (s for s in request.sources
         if any(p.longwave_down_w_m2 is not None for p in series[s].points)), None,
    )
    checks: list[SkyLongwaveCheck] = []
    if reference_source is None:
        warnings.append("neither source reports downwelling longwave; sky diagnostic skipped")
    else:
        indexed = a if reference_source == source_a else b
        reference = {t: p.longwave_down_w_m2 for t, p in indexed.items()
                     if p.longwave_down_w_m2 is not None}
        for source_id, points in ((source_a, a), (source_b, b)):
            checks.extend(sky_longwave_checks(source_id, points, reference,
                                              request.environment_assumptions))
    if len(common) < 24:
        warnings.append(f"only {len(common)} common hours; statistics are not meaningful")

    return WeatherComparisonResponse(
        city=city_to_response(city),
        start_date=request.start_date,
        end_date=request.end_date,
        sources=list(request.sources),
        aligned_hours=len(common),
        variables=variables,
        ghi_lag=lags,
        ghi_best_lag_hours=lag,
        reference_longwave_source=reference_source,
        sky_longwave=checks,
        payload_sha256={s: series[s].source.payload_sha256 for s in request.sources},
        substitutions=substitutions,
        warnings=warnings,
    )


async def compare_weather_sources(request: WeatherComparisonCreate,
                                  city: CityConfig) -> WeatherComparisonResponse:
    start, end = window_bounds(request, city)

    async def fetch(source_id: str) -> WeatherTimeSeries:
        source_kwargs = {} if source_id == DEFAULT_WEATHER_SOURCE else {"source": source_id}
        return await get_historical_weather_range(
            city=city, start_time_local=start, end_time_local=end, padding_hours=0,
            require_window_coverage=False, extra_variables=EXTRA_VARIABLES, **source_kwargs,
        )

    results = await asyncio.gather(*(fetch(s) for s in request.sources))
    return build_comparison(request, city, dict(zip(request.sources, results)))
