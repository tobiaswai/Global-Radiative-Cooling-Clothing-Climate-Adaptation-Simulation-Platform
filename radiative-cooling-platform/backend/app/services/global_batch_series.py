"""Multi-year global climate adaptation series aggregation and export (Stage 33, ADR 0033)."""

from __future__ import annotations

import csv
import io
import json
import math
import re
from collections.abc import Mapping, Sequence
from typing import Any

import numpy as np

from app.schemas.global_batch import GlobalBatchStatus
from app.schemas.global_batch_series import (
    SERIES_METRIC_KEYS,
    GlobalBatchSeriesDetail,
    GlobalBatchSeriesMember,
    GlobalBatchSeriesSummaryItem,
    MetricClimatology,
    SeriesCityClimatology,
)
from app.services.global_batch_export import (
    analytics_metric_of,
    get_attribute,
    heat_stress_of,
    two_sided_comfort_of,
)

ACTIVE_STATUSES = frozenset({"queued", "running", "cancelling"})
USABLE_BATCH_STATUSES = frozenset({"completed", "partial_completed"})
_YEAR_SUFFIX_RE = re.compile(r"\s*\[\d{4}\]\s*$")


def _extract_city_metric(result: Any, metric: str) -> float | None:
    val: Any = None
    if metric == "annual_average_skin_improvement_c":
        val = get_attribute(result, "annual_average_skin_improvement_c")
    elif metric == "annual_average_set_improvement_c":
        val = analytics_metric_of(result, "annual_average_set_improvement_c")
    elif metric == "climate_adaptation_rate_percent":
        val = get_attribute(result, "climate_adaptation_rate_percent")
    elif metric == "skin_excess_degree_hours_avoided":
        val = heat_stress_of(result).get("skin_excess_degree_hours_avoided")
    elif metric in ("net_comfort_benefit_degree_hours", "overcooling_degree_hours"):
        val = two_sided_comfort_of(result).get(metric)
    else:
        val = analytics_metric_of(result, metric)

    if val is None:
        return None
    f = float(val)
    return f if math.isfinite(f) else None


def ols_slope_per_year(years: Sequence[int], values: Sequence[float]) -> float | None:
    """Ordinary least squares linear trend per calendar year (None when < 2 points or zero year span)."""
    if len(years) < 2 or len(years) != len(values):
        return None
    x = np.asarray(years, dtype=float)
    y = np.asarray(values, dtype=float)
    dx = x - float(np.mean(x))
    denom = float(np.dot(dx, dx))
    if denom <= 0.0:
        return None
    slope = float(np.dot(dx, y - float(np.mean(y))) / denom)
    return round(slope, 6)


def compute_metric_climatology(
    metric: str,
    values_by_year: Mapping[int, float | None],
    all_years: Sequence[int],
) -> MetricClimatology:
    ordered_pairs = [
        (int(y), float(values_by_year[y]))
        for y in all_years
        if values_by_year.get(y) is not None
    ]
    str_map = {
        str(int(y)): (None if values_by_year.get(y) is None else round(float(values_by_year[y]), 6))
        for y in all_years
    }
    n = len(ordered_pairs)
    if n == 0:
        return MetricClimatology(metric=metric, n_years=0, values_by_year=str_map)

    ys = [p[0] for p in ordered_pairs]
    vs = np.asarray([p[1] for p in ordered_pairs], dtype=float)
    mean_val = round(float(np.mean(vs)), 6)
    min_val = round(float(np.min(vs)), 6)
    max_val = round(float(np.max(vs)), 6)
    std_val = round(float(np.std(vs, ddof=1)), 6) if n >= 2 else None
    trend_val = ols_slope_per_year(ys, vs.tolist()) if n >= 2 else None

    return MetricClimatology(
        metric=metric,
        n_years=n,
        mean=mean_val,
        std=std_val,
        minimum=min_val,
        maximum=max_val,
        trend_per_year=trend_val,
        values_by_year=str_map,
    )


def derive_series_status(statuses: Sequence[str]) -> GlobalBatchStatus:
    if not statuses:
        return "failed"
    status_set = set(statuses)
    if "cancelling" in status_set:
        return "cancelling"
    if "running" in status_set:
        return "running"
    if "queued" in status_set:
        return "queued" if status_set == {"queued"} else "running"
    if status_set == {"completed"}:
        return "completed"
    if status_set & USABLE_BATCH_STATUSES:
        return "partial_completed"
    if status_set == {"cancelled"}:
        return "cancelled"
    return "failed"


def infer_series_name(batches: Sequence[Any]) -> str:
    for b in batches:
        raw_name = str((get_attribute(b, "request_json", {}) or {}).get("name") or "")
        if raw_name:
            stripped = _YEAR_SUFFIX_RE.sub("", raw_name).strip()
            if stripped:
                return stripped
    return "Multi-year climate adaptation series"


def summarize_series_item(series_id: str, batches: Sequence[Any]) -> GlobalBatchSeriesSummaryItem:
    sorted_batches = sorted(
        batches,
        key=lambda b: int((get_attribute(b, "request_json", {}) or {}).get("year", 0)),
    )
    years = [int((get_attribute(b, "request_json", {}) or {}).get("year", 0)) for b in sorted_batches]
    statuses = [str(get_attribute(b, "status", "failed")) for b in sorted_batches]
    created_dates = [get_attribute(b, "created_at") for b in sorted_batches if get_attribute(b, "created_at") is not None]
    return GlobalBatchSeriesSummaryItem(
        series_id=series_id,
        name=infer_series_name(sorted_batches),
        years=years,
        batch_count=len(sorted_batches),
        completed_batch_count=sum(s == "completed" for s in statuses),
        status=derive_series_status(statuses),
        created_at=min(created_dates),
    )


def build_series_detail(
    series_id: str,
    batches: Sequence[Any],
    *,
    series_name: str | None = None,
) -> GlobalBatchSeriesDetail:
    if not batches:
        raise ValueError(f"No batches found for series_id '{series_id}'")

    sorted_batches = sorted(
        batches,
        key=lambda b: int((get_attribute(b, "request_json", {}) or {}).get("year", 0)),
    )
    all_years = [int((get_attribute(b, "request_json", {}) or {}).get("year", 0)) for b in sorted_batches]
    statuses = [str(get_attribute(b, "status", "failed")) for b in sorted_batches]
    overall_status = derive_series_status(statuses)
    overall_progress = round(
        sum(int(get_attribute(b, "progress", 0)) for b in sorted_batches) / max(1, len(sorted_batches))
    )

    members: list[GlobalBatchSeriesMember] = []
    usable_years: list[int] = []
    city_meta: dict[str, tuple[str, str, float, float]] = {}
    city_year_results: dict[str, dict[int, Any]] = {}

    for b, yr in zip(sorted_batches, all_years, strict=True):
        req_json = get_attribute(b, "request_json", {}) or {}
        b_status = str(get_attribute(b, "status", "failed"))
        members.append(
            GlobalBatchSeriesMember(
                batch_id=str(get_attribute(b, "id")),
                year=yr,
                name=str(req_json.get("name") or f"Batch [{yr}]"),
                status=b_status,  # type: ignore[arg-type]
                progress=int(get_attribute(b, "progress", 0)),
                completed_city_count=int(get_attribute(b, "completed_city_count", 0)),
                total_city_count=int(get_attribute(b, "total_city_count", 0)),
                created_at=get_attribute(b, "created_at"),
                completed_at=get_attribute(b, "completed_at"),
            )
        )
        if b_status in USABLE_BATCH_STATUSES:
            usable_years.append(yr)

        for cr in get_attribute(b, "city_results", []) or []:
            cid = str(get_attribute(cr, "city_id"))
            if cid not in city_meta:
                city_meta[cid] = (
                    str(get_attribute(cr, "city_name", cid)),
                    str(get_attribute(cr, "country", "")),
                    float(get_attribute(cr, "latitude", 0.0)),
                    float(get_attribute(cr, "longitude", 0.0)),
                )
            if b_status in USABLE_BATCH_STATUSES and get_attribute(cr, "status") == "completed":
                city_year_results.setdefault(cid, {})[yr] = cr

    missing_years = [y for y in all_years if y not in usable_years]
    warnings: list[str] = []
    if overall_status in ACTIVE_STATUSES:
        warnings.append("Series is still running; climatology reflects completed child years so far.")
    if missing_years and overall_status not in ACTIVE_STATUSES:
        warnings.append("Unfinished or failed child years excluded from climatology: " + ", ".join(map(str, missing_years)))

    cities_out: list[SeriesCityClimatology] = []
    for cid in sorted(city_meta.keys()):
        c_name, country, lat, lon = city_meta[cid]
        yr_map = city_year_results.get(cid, {})
        comp_yrs = sorted(yr_map.keys())
        miss_yrs = [y for y in all_years if y not in yr_map]
        metrics_dict: dict[str, MetricClimatology] = {}
        for m_key in SERIES_METRIC_KEYS:
            vals = {y: _extract_city_metric(yr_map[y], m_key) if y in yr_map else None for y in all_years}
            metrics_dict[m_key] = compute_metric_climatology(m_key, vals, all_years)

        cities_out.append(
            SeriesCityClimatology(
                city_id=cid,
                city_name=c_name,
                country=country,
                latitude=lat,
                longitude=lon,
                completed_years=comp_yrs,
                missing_years=miss_yrs,
                metrics=metrics_dict,
            )
        )

    return GlobalBatchSeriesDetail(
        series_id=series_id,
        name=series_name or infer_series_name(sorted_batches),
        years=all_years,
        status=overall_status,
        progress=overall_progress,
        completed_years=usable_years,
        missing_years=missing_years,
        batches=members,
        cities=cities_out,
        warnings=warnings,
    )


def build_series_geojson(detail: GlobalBatchSeriesDetail) -> dict[str, Any]:
    """GeoJSON FeatureCollection of multi-year city climatology means compatible with GlobalAdaptationMap."""
    features = []
    for city in detail.cities:
        m = city.metrics
        features.append(
            {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [city.longitude, city.latitude],
                },
                "properties": {
                    "city_id": city.city_id,
                    "city_name": city.city_name,
                    "country": city.country,
                    "status": "completed" if city.completed_years else "queued",
                    "climate_adaptation_rate_percent": m["climate_adaptation_rate_percent"].mean,
                    "exposure_coverage_percent": None,
                    "annual_average_skin_improvement_c": m["annual_average_skin_improvement_c"].mean,
                    "annual_average_core_improvement_c": None,
                    "annual_average_set_improvement_c": m["annual_average_set_improvement_c"].mean,
                    "maximum_skin_improvement_c": None,
                    "effective_cooling_hours": None,
                    "sampled_day_count": len(city.completed_years),
                    "eligible_sample_count": len(city.completed_years),
                    "skin_excess_degree_hours_avoided": m["skin_excess_degree_hours_avoided"].mean,
                    "net_comfort_benefit_degree_hours": m["net_comfort_benefit_degree_hours"].mean,
                    "overcooling_degree_hours": m["overcooling_degree_hours"].mean,
                },
            }
        )
    return {
        "type": "FeatureCollection",
        "metadata": {
            "series_id": detail.series_id,
            "name": detail.name,
            "status": detail.status,
            "years": detail.years,
            "completed_years": detail.completed_years,
        },
        "features": features,
    }


def export_series_csv(detail: GlobalBatchSeriesDetail) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    year_cols = [f"value_{y}" for y in detail.years]
    writer.writerow(
        [
            "series_id",
            "city_id",
            "city_name",
            "country",
            "latitude",
            "longitude",
            "metric",
            "n_years",
            "mean",
            "std",
            "minimum",
            "maximum",
            "trend_per_year",
            *year_cols,
        ]
    )
    for city in detail.cities:
        for metric_key in SERIES_METRIC_KEYS:
            mc = city.metrics[metric_key]
            writer.writerow(
                [
                    detail.series_id,
                    city.city_id,
                    city.city_name,
                    city.country,
                    city.latitude,
                    city.longitude,
                    mc.metric,
                    mc.n_years,
                    mc.mean,
                    mc.std,
                    mc.minimum,
                    mc.maximum,
                    mc.trend_per_year,
                    *[mc.values_by_year.get(str(y)) for y in detail.years],
                ]
            )
    return output.getvalue()


def export_series_json(detail: GlobalBatchSeriesDetail) -> str:
    return json.dumps(detail.model_dump(mode="json"), indent=2, ensure_ascii=False)
