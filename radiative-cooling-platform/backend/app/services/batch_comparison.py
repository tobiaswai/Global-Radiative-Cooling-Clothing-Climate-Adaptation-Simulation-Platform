"""Side-by-side comparison of global batches (Stage 14, ADR 0013)."""

from __future__ import annotations

import csv
import io
import math
from collections.abc import Callable, Sequence
from typing import Any

import numpy as np
from scipy.stats import spearmanr

from app.schemas.global_batch import (
    BatchComparisonMember,
    BatchComparisonResponse,
    ComparisonRow,
    ComparisonSummary,
    GlobalBatchCreate,
    RankAgreement,
    RequestDifference,
)
from app.services.global_batch_export import (
    analytics_metric_of,
    heat_stress_of,
    stored_environment,
    two_sided_comfort_of,
)
from app.services.reproducibility import flatten_snapshot
from app.services.stored_requests import load_stored_request

MIN_BATCHES = 2
MAX_BATCHES = 6
MIN_RANK_CITIES = 3
REQUEST_DIFF_EXCLUDED = frozenset(
    {"name", "city_ids", "execution_profile", "resume_from_checkpoint", "series_id", "diurnal_group_id"}
)


def _stress(field: str) -> Callable[[Any], float | None]:
    return lambda result: heat_stress_of(result).get(field)


def _two_sided(field: str) -> Callable[[Any], float | None]:
    return lambda result: two_sided_comfort_of(result).get(field)


COMPARISON_METRICS: dict[str, Callable[[Any], float | None]] = {
    "climate_adaptation_rate_percent": lambda r: r.climate_adaptation_rate_percent,
    "exposure_coverage_percent": lambda r: r.exposure_coverage_percent,
    "annual_average_skin_improvement_c": lambda r: r.annual_average_skin_improvement_c,
    "annual_average_core_improvement_c": lambda r: r.annual_average_core_improvement_c,
    "annual_average_set_improvement_c": lambda r: analytics_metric_of(r, "annual_average_set_improvement_c"),
    "skin_improvement_p90_c": lambda r: r.skin_improvement_p90_c,
    "skin_excess_degree_hours_avoided": _stress("skin_excess_degree_hours_avoided"),
    "core_excess_degree_hours_avoided": _stress("core_excess_degree_hours_avoided"),
    "rc_core_exceedance_days": _stress("rc_core_exceedance_days"),
    "net_comfort_benefit_degree_hours": _two_sided("net_comfort_benefit_degree_hours"),
    "overcooling_degree_hours": _two_sided("overcooling_degree_hours"),
}


class ComparisonError(ValueError):
    pass


def _finite(value: Any) -> float | None:
    if value is None:
        return None
    value = float(value)
    return value if math.isfinite(value) else None


def _model_version(batch: Any) -> str | None:
    for result in batch.city_results:
        provenance = ((result.analytics_json or {}).get("data_quality") or {}).get("checkpoint_provenance") or {}
        if provenance.get("model_version"):
            return provenance["model_version"]
    return None


def _member(batch: Any) -> BatchComparisonMember:
    request = load_stored_request(GlobalBatchCreate, batch.request_json)
    environment = stored_environment(batch.request_json or {})
    return BatchComparisonMember(
        id=batch.id, name=request.name, status=batch.status, created_at=batch.created_at,
        completed_city_count=sum(r.status == "completed" for r in batch.city_results),
        environment_label=(f"{environment['mean_radiant_temperature_method']} / "
                           f"{environment['sky_temperature_method']}"),
        model_version=_model_version(batch),
        rc_material_name=request.rc_material.name,
        met=request.person.met,
        walking_speed_m_s=request.person.walking_speed_m_s,
    )


def request_differences(batches: Sequence[Any]) -> list[RequestDifference]:
    flats = [
        flatten_snapshot(load_stored_request(GlobalBatchCreate, b.request_json)
                         .model_dump(mode="json", exclude=set(REQUEST_DIFF_EXCLUDED)))
        for b in batches
    ]
    keys = sorted(set().union(*flats))
    return [
        RequestDifference(field=key, values=[flat.get(key) for flat in flats])
        for key in keys
        if len({repr(flat.get(key)) for flat in flats}) > 1
    ]


def _spearman(a: list[float], b: list[float]) -> float | None:
    """Rank agreement of cities; None when undefined (too few cities or a constant metric)."""
    if len(a) < MIN_RANK_CITIES:
        return None
    x, y = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if np.ptp(x) == 0.0 or np.ptp(y) == 0.0:
        return None  # every city has the same value: ranks carry no information
    value = float(spearmanr(x, y).statistic)
    return None if math.isnan(value) else round(value, 4)


def compare_batches(batches: Sequence[Any], baseline_id: str | None = None) -> BatchComparisonResponse:
    ids = [b.id for b in batches]
    if not MIN_BATCHES <= len(ids) <= MAX_BATCHES:
        raise ComparisonError(f"compare between {MIN_BATCHES} and {MAX_BATCHES} batches")
    if len(set(ids)) != len(ids):
        raise ComparisonError("batch ids must be unique")
    baseline_id = baseline_id or ids[0]
    if baseline_id not in ids:
        raise ComparisonError("baseline must be one of the compared batches")
    base = ids.index(baseline_id)

    completed = [{r.city_id: r for r in b.city_results if r.status == "completed"} for b in batches]
    requested = set().union(*({r.city_id for r in b.city_results} for b in batches))
    common = sorted(set.intersection(*(set(c) for c in completed)))
    missing = {b.id: sorted(requested - set(c)) for b, c in zip(batches, completed)}

    rows: list[ComparisonRow] = []
    summary: list[ComparisonSummary] = []
    ranks: list[RankAgreement] = []
    for metric, getter in COMPARISON_METRICS.items():
        matrix = [[_finite(getter(c[city])) for c in completed] for city in common]
        for city, values in zip(common, matrix):
            reference = completed[base][city]
            rows.append(ComparisonRow(
                city_id=city, city_name=reference.city_name, country=reference.country, metric=metric,
                values=[None if v is None else round(v, 6) for v in values],
                deltas=[None if v is None or values[base] is None else round(v - values[base], 6) for v in values],
            ))
        for j, batch in enumerate(batches):
            present = [row[j] for row in matrix if row[j] is not None]
            pairs = [(row[base], row[j]) for row in matrix if row[base] is not None and row[j] is not None]
            summary.append(ComparisonSummary(
                metric=metric, batch_id=batch.id, city_count=len(present),
                mean=round(float(np.mean(present)), 6) if present else None,
                mean_delta=round(float(np.mean([b - a for a, b in pairs])), 6) if pairs else None,
            ))
            if j != base:
                ranks.append(RankAgreement(
                    metric=metric, batch_id=batch.id, city_count=len(pairs),
                    spearman=_spearman([a for a, _ in pairs], [b for _, b in pairs]),
                ))

    members = [_member(b) for b in batches]
    warnings: list[str] = []
    if not common:
        warnings.append("the batches have no completed city in common")
    if len({m.model_version for m in members if m.model_version}) > 1:
        warnings.append("batches were computed with different model versions; differences mix physics and setup")
    unfinished = [m.name for m in members if m.status not in ("completed", "partial_completed")]
    if unfinished:
        warnings.append("not finished: " + ", ".join(unfinished))
    if len(common) < MIN_RANK_CITIES:
        warnings.append(f"rank agreement needs at least {MIN_RANK_CITIES} common cities")
    constant = sorted({
        r.metric for r in ranks if r.spearman is None and r.city_count >= MIN_RANK_CITIES
    })
    if constant:
        warnings.append(
            "rank agreement undefined (same value in every common city) for: " + ", ".join(constant)
        )

    return BatchComparisonResponse(
        baseline_batch_id=baseline_id, members=members, metrics=list(COMPARISON_METRICS),
        common_city_ids=common, missing_city_ids=missing, rows=rows, summary=summary,
        rank_agreement=ranks, request_differences=request_differences(batches), warnings=warnings,
    )


def comparison_csv(comparison: BatchComparisonResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    labels = [f"{chr(65 + i)} {m.name}" for i, m in enumerate(comparison.members)]
    writer.writerow(["city_id", "city_name", "country", "metric",
                     *[f"value [{label}]" for label in labels],
                     *[f"delta vs baseline [{label}]" for label in labels]])
    for row in comparison.rows:
        writer.writerow([row.city_id, row.city_name, row.country, row.metric, *row.values, *row.deltas])
    return output.getvalue()