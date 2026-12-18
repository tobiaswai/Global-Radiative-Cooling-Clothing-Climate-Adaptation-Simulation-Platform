"""Multi-window diurnal global climate adaptation aggregation and export (Stage 36, ADR 0036)."""

from __future__ import annotations

import csv
import io
import json
import math
import re
from collections.abc import Mapping, Sequence
from typing import Any

import numpy as np

from app.schemas.global_batch_diurnal import (
    DIURNAL_METRIC_KEYS,
    LOWER_IS_BETTER_DIURNAL_METRICS,
    DiurnalCityProfile,
    DiurnalMetricProfile,
    GlobalBatchDiurnalDetail,
    GlobalBatchDiurnalMember,
    GlobalBatchDiurnalSummaryItem,
)
from app.services.global_batch_export import (
    analytics_metric_of,
    get_attribute,
    heat_stress_of,
    two_sided_comfort_of,
)
from app.services.global_batch_series import (
    ACTIVE_STATUSES,
    USABLE_BATCH_STATUSES,
    derive_series_status,
)

_HOUR_SUFFIX_RE = re.compile(r"\s*\[\d{1,2}:00\]\s*$")


def _extract_diurnal_city_metric(result: Any, metric: str) -> float | None:
    val: Any = None
    if metric == "annual_average_skin_improvement_c":
        val = get_attribute(result, "annual_average_skin_improvement_c")
    elif metric == "annual_average_set_improvement_c":
        val = analytics_metric_of(result, "annual_average_set_improvement_c")
    elif metric == "climate_adaptation_rate_percent":
        val = get_attribute(result, "climate_adaptation_rate_percent")
    elif metric == "skin_excess_degree_hours_avoided":
        val = heat_stress_of(result).get("skin_excess_degree_hours_avoided")
    elif metric in (
        "net_comfort_benefit_degree_hours",
        "overcooling_degree_hours",
        "annual_mean_heat_load_reduction_w_m2",
    ):
        val = two_sided_comfort_of(result).get(metric)
    else:
        val = analytics_metric_of(result, metric)

    if val is None:
        return None
    f = float(val)
    return f if math.isfinite(f) else None


def compute_diurnal_metric_profile(
    metric: str,
    values_by_hour: Mapping[int, float | None],
    all_hours: Sequence[int],
) -> DiurnalMetricProfile:
    ordered_pairs = [
        (int(h), float(values_by_hour[h]))
        for h in all_hours
        if values_by_hour.get(h) is not None
    ]
    str_map = {
        str(int(h)): (None if values_by_hour.get(h) is None else round(float(values_by_hour[h]), 6))
        for h in all_hours
    }
    n = len(ordered_pairs)
    if n == 0:
        return DiurnalMetricProfile(metric=metric, n_windows=0, values_by_hour=str_map)

    vs = np.asarray([p[1] for p in ordered_pairs], dtype=float)
    mean_val = round(float(np.mean(vs)), 6)
    min_val = round(float(np.min(vs)), 6)
    max_val = round(float(np.max(vs)), 6)
    spread_val = round(float(np.max(vs) - np.min(vs)), 6)

    lower_is_better = metric in LOWER_IS_BETTER_DIURNAL_METRICS
    if lower_is_better:
        best_hour = min(ordered_pairs, key=lambda p: (p[1], p[0]))[0]
        worst_hour = max(ordered_pairs, key=lambda p: (p[1], -p[0]))[0]
    else:
        best_hour = max(ordered_pairs, key=lambda p: (p[1], -p[0]))[0]
        worst_hour = min(ordered_pairs, key=lambda p: (p[1], p[0]))[0]

    return DiurnalMetricProfile(
        metric=metric,
        n_windows=n,
        window_mean=mean_val,
        minimum=min_val,
        maximum=max_val,
        spread=spread_val,
        best_hour=best_hour,
        worst_hour=worst_hour,
        values_by_hour=str_map,
    )


def infer_diurnal_name(batches: Sequence[Any]) -> str:
    for b in batches:
        raw_name = str((get_attribute(b, "request_json", {}) or {}).get("name") or "")
        if raw_name:
            stripped = _HOUR_SUFFIX_RE.sub("", raw_name).strip()
            if stripped:
                return stripped
    return "Multi-window diurnal climate adaptation profile"


def summarize_diurnal_item(
    diurnal_group_id: str,
    batches: Sequence[Any],
) -> GlobalBatchDiurnalSummaryItem:
    sorted_batches = sorted(
        batches,
        key=lambda b: int((get_attribute(b, "request_json", {}) or {}).get("local_start_hour", 0)),
    )
    first_req = get_attribute(sorted_batches[0], "request_json", {}) or {}
    year = int(first_req.get("year", 2023))
    duration_minutes = int(first_req.get("duration_minutes", 120))
    hours = [
        int((get_attribute(b, "request_json", {}) or {}).get("local_start_hour", 0))
        for b in sorted_batches
    ]
    statuses = [str(get_attribute(b, "status", "failed")) for b in sorted_batches]
    created_dates = [
        get_attribute(b, "created_at")
        for b in sorted_batches
        if get_attribute(b, "created_at") is not None
    ]
    return GlobalBatchDiurnalSummaryItem(
        diurnal_group_id=diurnal_group_id,
        name=infer_diurnal_name(sorted_batches),
        year=year,
        duration_minutes=duration_minutes,
        start_hours=hours,
        batch_count=len(sorted_batches),
        completed_batch_count=sum(s == "completed" for s in statuses),
        status=derive_series_status(statuses),
        created_at=min(created_dates),
    )


def build_diurnal_detail(
    diurnal_group_id: str,
    batches: Sequence[Any],
    *,
    diurnal_name: str | None = None,
) -> GlobalBatchDiurnalDetail:
    if not batches:
        raise ValueError(f"No batches found for diurnal_group_id '{diurnal_group_id}'")

    sorted_batches = sorted(
        batches,
        key=lambda b: int((get_attribute(b, "request_json", {}) or {}).get("local_start_hour", 0)),
    )
    first_req = get_attribute(sorted_batches[0], "request_json", {}) or {}
    year = int(first_req.get("year", 2023))
    duration_minutes = int(first_req.get("duration_minutes", 120))
    all_hours = [
        int((get_attribute(b, "request_json", {}) or {}).get("local_start_hour", 0))
        for b in sorted_batches
    ]
    statuses = [str(get_attribute(b, "status", "failed")) for b in sorted_batches]
    overall_status = derive_series_status(statuses)
    overall_progress = round(
        sum(int(get_attribute(b, "progress", 0)) for b in sorted_batches)
        / max(1, len(sorted_batches))
    )

    members: list[GlobalBatchDiurnalMember] = []
    usable_hours: list[int] = []
    city_meta: dict[str, tuple[str, str, float, float]] = {}
    city_hour_results: dict[str, dict[int, Any]] = {}

    for b, hr in zip(sorted_batches, all_hours, strict=True):
        req_json = get_attribute(b, "request_json", {}) or {}
        b_status = str(get_attribute(b, "status", "failed"))
        members.append(
            GlobalBatchDiurnalMember(
                batch_id=str(get_attribute(b, "id")),
                local_start_hour=hr,
                duration_minutes=int(req_json.get("duration_minutes", duration_minutes)),
                name=str(req_json.get("name") or f"Batch [{hr:02d}:00]"),
                status=b_status,  # type: ignore[arg-type]
                progress=int(get_attribute(b, "progress", 0)),
                completed_city_count=int(get_attribute(b, "completed_city_count", 0)),
                total_city_count=int(get_attribute(b, "total_city_count", 0)),
                created_at=get_attribute(b, "created_at"),
                completed_at=get_attribute(b, "completed_at"),
            )
        )
        if b_status in USABLE_BATCH_STATUSES:
            usable_hours.append(hr)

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
                city_hour_results.setdefault(cid, {})[hr] = cr

    missing_hours = [h for h in all_hours if h not in usable_hours]
    warnings: list[str] = []
    if overall_status in ACTIVE_STATUSES:
        warnings.append(
            "Diurnal profile group is still running; statistics reflect completed local-hour windows so far."
        )
    if missing_hours and overall_status not in ACTIVE_STATUSES:
        warnings.append(
            "Unfinished or failed local-hour windows excluded from diurnal profile: "
            + ", ".join(f"{h:02d}:00" for h in missing_hours)
        )

    cities_out: list[DiurnalCityProfile] = []
    for cid in sorted(city_meta.keys()):
        c_name, country, lat, lon = city_meta[cid]
        hr_map = city_hour_results.get(cid, {})
        comp_hrs = sorted(hr_map.keys())
        miss_hrs = [h for h in all_hours if h not in hr_map]
        metrics_dict: dict[str, DiurnalMetricProfile] = {}
        for m_key in DIURNAL_METRIC_KEYS:
            vals = {
                h: _extract_diurnal_city_metric(hr_map[h], m_key) if h in hr_map else None
                for h in all_hours
            }
            metrics_dict[m_key] = compute_diurnal_metric_profile(m_key, vals, all_hours)

        cities_out.append(
            DiurnalCityProfile(
                city_id=cid,
                city_name=c_name,
                country=country,
                latitude=lat,
                longitude=lon,
                completed_hours=comp_hrs,
                missing_hours=miss_hrs,
                metrics=metrics_dict,
            )
        )

    return GlobalBatchDiurnalDetail(
        diurnal_group_id=diurnal_group_id,
        name=diurnal_name or infer_diurnal_name(sorted_batches),
        year=year,
        duration_minutes=duration_minutes,
        start_hours=all_hours,
        status=overall_status,
        progress=overall_progress,
        completed_hours=usable_hours,
        missing_hours=missing_hours,
        batches=members,
        cities=cities_out,
        warnings=warnings,
    )


def build_diurnal_geojson(detail: GlobalBatchDiurnalDetail) -> dict[str, Any]:
    """GeoJSON FeatureCollection of diurnal window means compatible with GlobalAdaptationMap."""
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
                    "status": "completed" if city.completed_hours else "queued",
                    "climate_adaptation_rate_percent": m["climate_adaptation_rate_percent"].window_mean,
                    "exposure_coverage_percent": None,
                    "annual_average_skin_improvement_c": m["annual_average_skin_improvement_c"].window_mean,
                    "annual_average_core_improvement_c": None,
                    "annual_average_set_improvement_c": m["annual_average_set_improvement_c"].window_mean,
                    "maximum_skin_improvement_c": None,
                    "effective_cooling_hours": None,
                    "sampled_day_count": len(city.completed_hours),
                    "eligible_sample_count": len(city.completed_hours),
                    "skin_excess_degree_hours_avoided": m["skin_excess_degree_hours_avoided"].window_mean,
                    "net_comfort_benefit_degree_hours": m["net_comfort_benefit_degree_hours"].window_mean,
                    "overcooling_degree_hours": m["overcooling_degree_hours"].window_mean,
                    "annual_mean_heat_load_reduction_w_m2": m[
                        "annual_mean_heat_load_reduction_w_m2"
                    ].window_mean,
                },
            }
        )
    return {
        "type": "FeatureCollection",
        "metadata": {
            "diurnal_group_id": detail.diurnal_group_id,
            "name": detail.name,
            "status": detail.status,
            "year": detail.year,
            "duration_minutes": detail.duration_minutes,
            "start_hours": detail.start_hours,
            "completed_hours": detail.completed_hours,
        },
        "features": features,
    }


def export_diurnal_csv(detail: GlobalBatchDiurnalDetail) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    hour_cols = [f"value_{h:02d}00" for h in detail.start_hours]
    writer.writerow(
        [
            "diurnal_group_id",
            "year",
            "duration_minutes",
            "city_id",
            "city_name",
            "country",
            "latitude",
            "longitude",
            "metric",
            "n_windows",
            "window_mean",
            "minimum",
            "maximum",
            "spread",
            "best_hour",
            "worst_hour",
            *hour_cols,
        ]
    )
    for city in detail.cities:
        for metric_key in DIURNAL_METRIC_KEYS:
            mp = city.metrics[metric_key]
            writer.writerow(
                [
                    detail.diurnal_group_id,
                    detail.year,
                    detail.duration_minutes,
                    city.city_id,
                    city.city_name,
                    city.country,
                    city.latitude,
                    city.longitude,
                    mp.metric,
                    mp.n_windows,
                    mp.window_mean,
                    mp.minimum,
                    mp.maximum,
                    mp.spread,
                    mp.best_hour,
                    mp.worst_hour,
                    *[mp.values_by_hour.get(str(h)) for h in detail.start_hours],
                ]
            )
    return output.getvalue()


def export_diurnal_json(detail: GlobalBatchDiurnalDetail) -> str:
    return json.dumps(detail.model_dump(mode="json"), indent=2, ensure_ascii=False)
