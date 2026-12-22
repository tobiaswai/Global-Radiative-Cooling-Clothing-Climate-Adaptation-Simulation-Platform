# Backend – 03_services

## Directory Structure
```text
backend/app/services/__init__.py
backend/app/services/annual_sampling.py
backend/app/services/batch_comparison.py
backend/app/services/body.py
backend/app/services/checkpoints.py
backend/app/services/climate_adaptation.py
backend/app/services/climate_analytics.py
backend/app/services/clothing.py
backend/app/services/environment_model.py
backend/app/services/execution_profile.py
backend/app/services/exposure_statistics.py
backend/app/services/gagge_benchmark.py
backend/app/services/gagge_reference.py
backend/app/services/global_batch_diurnal.py
backend/app/services/global_batch_export.py
backend/app/services/global_batch_series.py
backend/app/services/global_batch_service.py
backend/app/services/ground_surface.py
backend/app/services/heat_stress.py
backend/app/services/job_service.py
backend/app/services/job_state.py
backend/app/services/leases.py
backend/app/services/longwave.py
backend/app/services/material_fields.py
backend/app/services/material_presets.py
backend/app/services/material_resolution.py
backend/app/services/model_parameters.py
backend/app/services/optimization/__init__.py
backend/app/services/optimization/evaluator.py
backend/app/services/optimization/export.py
backend/app/services/optimization/jobs.py
backend/app/services/optimization/metrics.py
backend/app/services/optimization/objective.py
backend/app/services/optimization/requirement_map.py
backend/app/services/optimization/robustness.py
backend/app/services/optimization/robustness_export.py
backend/app/services/optimization/robustness_jobs.py
backend/app/services/optimization/runner.py
backend/app/services/optimization/search_space.py
backend/app/services/optimization/service.py
backend/app/services/optimization/surrogate_assist.py
backend/app/services/optimization/variables.py
backend/app/services/optimization/warm_start.py
backend/app/services/planck.py
backend/app/services/psychrometrics.py
backend/app/services/reproducibility.py
backend/app/services/result_export.py
backend/app/services/result_storage.py
backend/app/services/scenario_summary.py
backend/app/services/simulation_comparison.py
backend/app/services/solar.py
backend/app/services/solar_position.py
backend/app/services/solar_spectrum.py
backend/app/services/spectral_summary.py
backend/app/services/spectrum_parser.py
backend/app/services/stored_requests.py
backend/app/services/surrogate/__init__.py
backend/app/services/surrogate/aggregate.py
backend/app/services/surrogate/anchors.py
backend/app/services/surrogate/atlas.py
backend/app/services/surrogate/benchmark.py
backend/app/services/surrogate/context.py
backend/app/services/surrogate/dataset_io.py
backend/app/services/surrogate/domain.py
backend/app/services/surrogate/features.py
backend/app/services/surrogate/generation.py
backend/app/services/surrogate/grid.py
backend/app/services/surrogate/inference.py
backend/app/services/surrogate/jobs.py
backend/app/services/surrogate/model_context.py
backend/app/services/surrogate/model_export.py
backend/app/services/surrogate/predictor.py
backend/app/services/surrogate/registry.py
backend/app/services/surrogate/report.py
backend/app/services/surrogate/sampling.py
backend/app/services/surrogate/screening.py
backend/app/services/surrogate/screening_export.py
backend/app/services/surrogate/temporal.py
backend/app/services/surrogate/training.py
backend/app/services/thermal_comfort.py
backend/app/services/two_node.py
backend/app/services/uv_exposure.py
backend/app/services/weather.py
backend/app/services/weather_catalog.py
backend/app/services/weather_comparison.py
backend/app/services/weather_interpolation.py
backend/app/services/weather_prefetch.py
backend/app/services/weather_quality.py
backend/app/services/weather_simulation.py
backend/app/services/weather_sources/__init__.py
backend/app/services/weather_sources/base.py
backend/app/services/weather_sources/nasa_power.py
backend/app/services/weather_sources/open_meteo.py
backend/app/services/weather_sources/open_meteo_forecast.py
```

---

## Source Code

### File: `backend/app/services/__init__.py`
```python

```

### File: `backend/app/services/annual_sampling.py`
```python
import calendar
import math
from dataclasses import dataclass
from datetime import date

from app.schemas.global_batch import (
    GlobalBatchCreate,
)


@dataclass(frozen=True)
class SamplingDay:
    date_local: date
    weight_days: int


def assign_nearest_day_weights(
    *,
    days_in_month: int,
    sample_days: list[int],
) -> list[tuple[int, int]]:
    if days_in_month < 1:
        raise ValueError(
            "days_in_month must be at least 1"
        )

    normalized_days = sorted(
        {
            max(
                1,
                min(days_in_month, day),
            )
            for day in sample_days
        }
    )

    if not normalized_days:
        raise ValueError(
            "sample_days cannot be empty"
        )

    weights = {
        day: 0
        for day in normalized_days
    }

    for calendar_day in range(
        1,
        days_in_month + 1,
    ):
        nearest_sample = min(
            normalized_days,
            key=lambda sample_day: (
                abs(sample_day - calendar_day),
                sample_day,
            ),
        )

        weights[nearest_sample] += 1

    return [
        (
            sample_day,
            weights[sample_day],
        )
        for sample_day in normalized_days
    ]


def build_weighted_sample_days(
    *,
    days_in_month: int,
    sample_count: int,
    legacy_representative_day: int | None = None,
) -> list[tuple[int, int]]:
    sample_count = max(
        1,
        min(sample_count, days_in_month),
    )

    if (
        sample_count == 1
        and legacy_representative_day is not None
    ):
        sample_days = [
            min(
                legacy_representative_day,
                days_in_month,
            )
        ]
    else:
        sample_days: list[int] = []

        for index in range(sample_count):
            sample_day = round(
                (index + 0.5)
                * days_in_month
                / sample_count
            )

            sample_day = max(
                1,
                min(days_in_month, sample_day),
            )

            if sample_day not in sample_days:
                sample_days.append(sample_day)

        candidate = 1

        while len(sample_days) < sample_count:
            if candidate not in sample_days:
                sample_days.append(candidate)

            candidate += 1

        sample_days.sort()

    return assign_nearest_day_weights(
        days_in_month=days_in_month,
        sample_days=sample_days,
    )


def build_daily_stride_sample_days(
    *,
    days_in_month: int,
    stride_days: int,
) -> list[tuple[int, int]]:
    stride_days = max(
        1,
        min(stride_days, 7),
    )

    sample_days = list(
        range(
            1,
            days_in_month + 1,
            stride_days,
        )
    )

    return assign_nearest_day_weights(
        days_in_month=days_in_month,
        sample_days=sample_days,
    )


def ordered_year_months(
    request: GlobalBatchCreate,
) -> list[tuple[int, int]]:
    """Return contiguous (year, month) pairs for single-year or cross-year seasonal windows (Stage 28)."""
    if request.start_month <= request.end_month:
        return [
            (request.year, month)
            for month in range(request.start_month, request.end_month + 1)
        ]
    return [
        *[(request.year, month) for month in range(request.start_month, 13)],
        *[(request.year + 1, month) for month in range(1, request.end_month + 1)],
    ]


def resolve_batch_month_year(
    request: GlobalBatchCreate,
    month: int,
) -> int:
    if request.start_month > request.end_month and month < request.start_month:
        return request.year + 1
    return request.year


def build_month_sampling_plan(
    *,
    request: GlobalBatchCreate,
    month: int,
    year: int | None = None,
) -> list[SamplingDay]:
    target_year = resolve_batch_month_year(request, month) if year is None else year
    days_in_month = calendar.monthrange(
        target_year,
        month,
    )[1]

    if request.analysis_resolution == "daily":
        weighted_days = (
            build_daily_stride_sample_days(
                days_in_month=days_in_month,
                stride_days=request.daily_stride_days,
            )
        )
    else:
        weighted_days = build_weighted_sample_days(
            days_in_month=days_in_month,
            sample_count=(
                request.sample_days_per_month
            ),
            legacy_representative_day=(
                request.representative_day
            ),
        )

    return [
        SamplingDay(
            date_local=date(
                target_year,
                month,
                day,
            ),
            weight_days=weight,
        )
        for day, weight in weighted_days
    ]


def build_annual_sampling_plan(
    request: GlobalBatchCreate,
) -> list[SamplingDay]:
    plan: list[SamplingDay] = []

    for month_year, month in ordered_year_months(request):
        plan.extend(
            build_month_sampling_plan(
                request=request,
                month=month,
                year=month_year,
            )
        )

    return plan


def estimate_sample_count(
    request: GlobalBatchCreate,
) -> int:
    year_months = ordered_year_months(request)
    if request.analysis_resolution == "daily":
        return sum(
            math.ceil(
                calendar.monthrange(
                    month_year,
                    month,
                )[1]
                / request.daily_stride_days
            )
            for month_year, month in year_months
        )

    return len(year_months) * request.sample_days_per_month
```

### File: `backend/app/services/batch_comparison.py`
```python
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
```

### File: `backend/app/services/body.py`
```python
"""Body thermal mass (Stage 3, ADR 0001).

C_core = m * c_p * (1 - alpha) / A_D          [J/(m^2 K)]
C_skin = m * c_p * alpha / A_D

alpha is kept constant (Gagge 1986 initial value 0.1). Gagge lets alpha vary
with skin blood flow; a constant keeps the capacities state-independent so the
energy-balance diagnostics remain exact.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.schemas.simulation import PersonInput
from app.services.model_parameters import get_parameter_value


BODY_SPECIFIC_HEAT = get_parameter_value("body_specific_heat")
SKIN_MASS_FRACTION = get_parameter_value("skin_mass_fraction")


@dataclass(frozen=True)
class BodyHeatCapacities:
    core_j_m2k: float
    skin_j_m2k: float

    @property
    def total_j_m2k(self) -> float:
        return self.core_j_m2k + self.skin_j_m2k


def body_heat_capacities(person: PersonInput) -> BodyHeatCapacities:
    total = BODY_SPECIFIC_HEAT * person.body_mass_kg / person.body_surface_area_m2
    return BodyHeatCapacities(
        core_j_m2k=total * (1.0 - SKIN_MASS_FRACTION),
        skin_j_m2k=total * SKIN_MASS_FRACTION,
    )
```

### File: `backend/app/services/checkpoints.py`
```python
"""Durable monthly checkpoints with provenance (Stage 9).

A checkpoint row is only trusted when it was produced by the same model
version, the same parameter fingerprint and the same physics-relevant request
as the batch being resumed. Anything else is reported in ``discarded`` and
recomputed. Rows written before Stage 9 carry NULL provenance and are never
resumed from.
"""

from __future__ import annotations

import hashlib
from dataclasses import dataclass, field

from sqlalchemy import select
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.orm import Session

from app.models.global_batch import GlobalCityCheckpoint, GlobalCityResult
from app.schemas.global_batch import GlobalBatchCreate
from app.services.reproducibility import canonical_json, parameter_fingerprint
from app.services.two_node import MODEL_VERSION


# Fields that do not change the per-city physics and must not invalidate a
# checkpoint when a batch is retried.
REQUEST_HASH_EXCLUDED_FIELDS = frozenset(
    {
        "name",
        "city_ids",
        "execution_profile",
        "resume_from_checkpoint",
        "comfort_band_lower_set_c",
        "comfort_band_upper_set_c",
        "series_id",
        "diurnal_group_id",
    }
)


def request_sha256(request: GlobalBatchCreate) -> str:
    payload = request.model_dump(mode="json", exclude=set(REQUEST_HASH_EXCLUDED_FIELDS))
    return hashlib.sha256(canonical_json(payload).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class CheckpointProvenance:
    model_version: str
    parameter_fingerprint: str
    request_sha256: str

    @classmethod
    def for_request(cls, request: GlobalBatchCreate) -> "CheckpointProvenance":
        return cls(
            model_version=MODEL_VERSION,
            parameter_fingerprint=parameter_fingerprint(request.environment_assumptions),
            request_sha256=request_sha256(request),
        )

    def mismatch_reason(self, row: GlobalCityCheckpoint) -> str | None:
        if row.model_version is None or row.parameter_fingerprint is None or row.request_sha256 is None:
            return "legacy checkpoint without provenance (written before Stage 9)"
        if row.model_version != self.model_version:
            return f"model_version {row.model_version} != {self.model_version}"
        if row.parameter_fingerprint != self.parameter_fingerprint:
            return "parameter_fingerprint differs"
        if row.request_sha256 != self.request_sha256:
            return "request parameters differ"
        return None


@dataclass
class ResumeState:
    next_month: int
    payloads: list[dict] = field(default_factory=list)
    discarded: list[dict] = field(default_factory=list)  # {"month": int, "reason": str}


def upsert_month_checkpoint(
    session: Session,
    *,
    city_result_id: str,
    owner: str,
    month: int,
    attempt: int,
    payload: dict,
    provenance: CheckpointProvenance,
) -> bool:
    """Stage the checkpoint row in the current transaction.

    Returns False (and stages nothing) when ``owner`` does not hold the city
    lease. The caller must commit via ``heartbeat_city_lease`` in the same
    session so that row and heartbeat land (or roll back) together.
    """
    owns = session.scalar(
        select(GlobalCityResult.id).where(
            GlobalCityResult.id == city_result_id,
            GlobalCityResult.lease_owner == owner,
        )
    )
    if owns is None:
        return False

    values = {
        "city_result_id": city_result_id,
        "month": month,
        "attempt": attempt,
        "payload_json": payload,
        "model_version": provenance.model_version,
        "parameter_fingerprint": provenance.parameter_fingerprint,
        "request_sha256": provenance.request_sha256,
    }
    session.execute(
        pg_insert(GlobalCityCheckpoint)
        .values(**values)
        .on_conflict_do_update(
            constraint="uq_global_city_checkpoint_month",
            set_={k: v for k, v in values.items() if k not in ("city_result_id", "month")},
        )
    )
    return True


def load_resume_state(
    session: Session,
    city_result_id: str,
    *,
    start_month: int,
    provenance: CheckpointProvenance,
    end_month: int | None = None,
) -> ResumeState:
    """Trusted contiguous prefix of checkpoints starting at ``start_month``.

    The prefix ends at the first hole or provenance mismatch. Every row after
    that is discarded; each one reports its *own* reason (provenance first,
    then contiguity) so the operator sees why a month was recomputed instead
    of a cascade of "hole" messages.
    Stage 28 (ADR 0028): supports cross-year seasonal windows when ``end_month < start_month``.
    """
    rows = session.scalars(
        select(GlobalCityCheckpoint)
        .where(GlobalCityCheckpoint.city_result_id == city_result_id)
        .order_by(GlobalCityCheckpoint.month)
    ).all()

    if end_month is not None and start_month > end_month:
        ordered = [*range(start_month, 13), *range(1, end_month + 1)]
        order_index = {m: idx for idx, m in enumerate(ordered)}
        state = ResumeState(next_month=start_month)
        prefix_open = True
        cursor = 0

        outside_rows = [r for r in rows if r.month not in order_index]
        for row in outside_rows:
            state.discarded.append({"month": row.month, "reason": "outside requested range"})

        inside_rows = sorted(
            (r for r in rows if r.month in order_index),
            key=lambda r: order_index[r.month],
        )
        for row in inside_rows:
            reason = provenance.mismatch_reason(row)
            if reason is not None:
                state.discarded.append({"month": row.month, "reason": reason})
                prefix_open = False
                continue

            expected_month = ordered[cursor] if cursor < len(ordered) else None
            if not prefix_open or row.month != expected_month:
                state.discarded.append({
                    "month": row.month,
                    "reason": f"not contiguous with the resumable prefix (resume restarts at month {state.next_month})",
                })
                prefix_open = False
                continue

            state.payloads.append(row.payload_json)
            cursor += 1
            state.next_month = ordered[cursor] if cursor < len(ordered) else (end_month + 1)

        return state

    state = ResumeState(next_month=start_month)
    prefix_open = True

    for row in rows:
        if row.month < start_month or (end_month is not None and row.month > end_month):
            state.discarded.append({"month": row.month, "reason": "outside requested range"})
            continue

        reason = provenance.mismatch_reason(row)
        if reason is not None:
            state.discarded.append({"month": row.month, "reason": reason})
            prefix_open = False
            continue

        if not prefix_open or row.month > state.next_month:
            state.discarded.append({
                "month": row.month,
                "reason": f"not contiguous with the resumable prefix (resume restarts at month {state.next_month})",
            })
            prefix_open = False
            continue

        state.payloads.append(row.payload_json)
        state.next_month += 1

    return state
```

### File: `backend/app/services/climate_adaptation.py`
```python
"""Per-city annual climate adaptation analysis.

Stage 1 changes
---------------
* Exposure statistics (mean / max air temperature and GHI) are computed over
  the exposure window only via ``compute_exposure_window_statistics``, never
  over the padded ``weather.points`` buffer.
* Skin/core improvement averages use time-weighted integration.
* Sample days whose weather fails validation are recorded as skipped instead
  of aborting the whole city.
* The duplicate ``build_weighted_sample_days`` was removed; the canonical
  implementation lives in ``annual_sampling`` and is re-exported here.
* ``effective_cooling_hours`` keeps its numeric field (DB column, CSV) but
  an explicit definition is emitted in ``metric_definitions``.
"""

from collections.abc import Callable
from datetime import datetime, timedelta
from typing import Any, TypedDict

from app.core.cities import get_city
from app.schemas.global_batch import (
    DailyAdaptationResult,
    GlobalBatchCreate,
    MonthlyAdaptationResult,
    SkippedSample,
)
from app.schemas.simulation import WeatherSimulationRequest
from app.services.annual_sampling import (  # noqa: F401 (re-export)
    build_annual_sampling_plan,
    build_month_sampling_plan,
    build_weighted_sample_days,
    ordered_year_months,
)
from app.services.climate_analytics import build_city_analytics
from app.services.exposure_statistics import (
    compute_daily_maximum_air_temperature,
    compute_exposure_window_statistics,
    time_weighted_mean,
)
from app.services.heat_stress import (
    sample_heat_stress,
    sample_two_sided_comfort,
    summarize_heat_stress,
    summarize_month_heat_stress,
    summarize_month_two_sided_comfort,
    summarize_two_sided_comfort,
)
from app.services.scenario_summary import pair_scenarios
from app.services.weather import (
    get_historical_weather_range,
    slice_weather_time_series,
)
from app.services.weather_quality import WeatherDataError
from app.services.weather_simulation import (
    execute_weather_simulation_with_weather,
)
from app.services.uv_exposure import summarize_city_uv_exposure

from app.services.environment_model import weather_request_options

__all__ = [
    "analyze_city_climate_adaptation",
    "build_metric_definitions",
    "build_weighted_sample_days",
    "is_exposure_eligible",
    "summarize_month",
]


ProgressCallback = Callable[[int, str], None]

CheckpointCallback = Callable[
    [list[MonthlyAdaptationResult], int, int],
    None,
]


class DataQualitySummary(TypedDict):
    skipped_sample_count: int
    skipped_weighted_days: float
    skip_reasons: dict[str, int]
    monthly_weather_payload_sha256: dict[str, str | None]


class CityClimateAdaptationSummary(TypedDict):
    city_id: str
    city_name: str
    country: str
    latitude: float
    longitude: float
    climate_adaptation_rate_percent: float | None
    exposure_coverage_percent: float
    annual_average_skin_improvement_c: float | None
    annual_average_core_improvement_c: float | None
    annual_average_set_improvement_c: float | None
    maximum_skin_improvement_c: float | None
    effective_cooling_hours: float
    sampled_day_count: int
    eligible_sample_count: int
    evaluated_weighted_days: float
    beneficial_weighted_days: float
    completed_month_count: int
    skin_improvement_p50_c: float | None
    skin_improvement_p90_c: float | None
    skin_improvement_p95_c: float | None
    core_improvement_p50_c: float | None
    core_improvement_p90_c: float | None
    core_improvement_p95_c: float | None
    set_improvement_p50_c: float | None
    set_improvement_p90_c: float | None
    set_improvement_p95_c: float | None
    heatwave_analysis_available: bool
    heatwave_unavailable_reason: str | None
    heatwave_temperature_basis: str | None
    heatwave_event_count: int
    longest_heatwave_days: int
    heatwave_events: list[dict[str, Any]]
    data_quality: DataQualitySummary
    metric_definitions: dict[str, Any]
    monthly_results: list[dict[str, Any]]
    heat_stress: dict | None
    two_sided_comfort: dict | None
    net_comfort_benefit_degree_hours: float | None
    overcooling_degree_hours: float | None
    overcooling_weighted_days: int | None
    annual_mean_heat_load_reduction_w_m2: float | None
    uv_exposure: dict | None
    mean_uv_dose_sed: float | None


def build_metric_definitions(request: GlobalBatchCreate) -> dict:
    """Machine-readable definitions of derived metrics (see docs/metrics.md)."""
    return {
        "annual_average_set_improvement_c": {
            "display_name": "Annual mean Standard Effective Temperature (SET*) reduction",
            "formula": "sum(average_set_improvement_c * weight_days) / sum(weight_days) over exposure-eligible days",
            "unit": "degC",
            "interpretation": (
                "Day-weighted average of the time-weighted ASHRAE 55 two-node SET* "
                "reduction (control minus radiative-cooling garment) across exposure-eligible days."
            ),
        },
        "effective_cooling_hours": {
            "display_name": (
                "Estimated beneficial exposure hours under the configured "
                "daily exposure scenario"
            ),
            "formula": "beneficial_weighted_days * duration_minutes / 60",
            "interpretation": (
                "Sum over sampled days (weighted by the calendar days each "
                "sample represents) of the configured daily exposure "
                "duration, counted only when the sample is exposure-eligible "
                "and its time-weighted mean skin-temperature improvement is "
                ">= minimum_skin_improvement_c. It is not a measurement of "
                "hours during which cooling physically occurred."
            ),
            "inputs": {
                "local_start_hour": request.local_start_hour,
                "duration_minutes": request.duration_minutes,
                "minimum_skin_improvement_c": (
                    request.minimum_skin_improvement_c
                ),
                "minimum_air_temperature_c": (
                    request.minimum_air_temperature_c
                ),
                "minimum_solar_radiation_w_m2": (
                    request.minimum_solar_radiation_w_m2
                ),
                "exposure_match_mode": request.exposure_match_mode,
            },
            "statistics_window": (
                "[local_start_hour, local_start_hour + duration_minutes]; "
                "padding hours are excluded"
            ),
        },
        "skin_excess_degree_hours_avoided": {
            "display_name": "Skin excess degree-hours avoided by the RC garment",
            "formula": (
                "sum_samples weight_days * (DH_control - DH_rc), "
                "DH = integral of max(0, T_skin - skin_threshold_c) dt over the exposure window"
            ),
            "interpretation": (
                "Heat-stress dose removed per year under the configured daily exposure. All sampled "
                "days count, not only exposure-eligible ones. Not a clinical limit."
            ),
            "inputs": {
                "skin_threshold_c": request.skin_threshold_c,
                "duration_minutes": request.duration_minutes,
            },
            "statistics_window": "exposure window; exact piecewise-linear integral",
        },
        "core_exceedance_days": {
            "display_name": "Weighted days with peak core temperature above the threshold",
            "formula": "sum_samples weight_days * [peak T_core > core_threshold_c]",
            "interpretation": "Reported separately for control and RC garments.",
            "inputs": {"core_threshold_c": request.core_threshold_c},
            "statistics_window": "exposure window",
        },
        "net_comfort_benefit_degree_hours": {
            "display_name": "All-season net two-sided SET* comfort benefit (heat relief minus overcooling)",
            "formula": (
                "sum_samples weight_days * (DDH_control - DDH_rc), "
                "DDH = integral of [max(0, SET* - U) + max(0, L - SET*)] dt / 60"
            ),
            "unit": "degC*h",
            "interpretation": (
                "Evaluated across ALL sampled days regardless of hot/sunny eligibility filters. "
                "Positive values indicate warm-season relief outweighs cool-season overcooling."
            ),
            "inputs": {
                "comfort_band_lower_set_c": request.comfort_band_lower_set_c,
                "comfort_band_upper_set_c": request.comfort_band_upper_set_c,
            },
            "statistics_window": "exposure window; exact piecewise-linear integral",
        },
        "overcooling_degree_hours": {
            "display_name": "Cool-season overcooling penalty added by the RC garment",
            "formula": (
                "sum_samples weight_days * max(0, CDH_rc - CDH_control), "
                "CDH = integral of max(0, L - SET*) dt / 60"
            ),
            "unit": "degC*h",
            "interpretation": (
                "Additional cold SET* discomfort dose introduced by wearing the radiative-cooling garment "
                "instead of the control garment across all sampled days."
            ),
            "inputs": {"comfort_band_lower_set_c": request.comfort_band_lower_set_c},
            "statistics_window": "exposure window; exact piecewise-linear integral",
        },
        "mean_uv_dose_sed": {
            "display_name": "Mean outdoor erythemal UV dose per exposure window (SED)",
            "formula": "sum_samples weight_days * (integral E_ery(t) dt / 100) / sum_samples weight_days",
            "unit": "SED",
            "interpretation": (
                "Day-weighted mean ambient Standard Erythema Dose (1 SED = 100 J/m^2 CIE erythemal "
                "exposure) during the configured exposure window, incorporating solar altitude, "
                "elevation (+7%/km), and Haurwitz cloud modification."
            ),
            "statistics_window": "exposure window (300 s quadrature grid)",
        },
    }


def round_optional(value: float | None, digits: int = 4) -> float | None:
    if value is None:
        return None
    return round(value, digits)


def is_exposure_eligible(
    *,
    mean_air_temperature_c: float,
    mean_solar_radiation_w_m2: float,
    request: GlobalBatchCreate,
) -> bool:
    conditions: list[bool] = []

    if request.minimum_air_temperature_c is not None:
        conditions.append(
            mean_air_temperature_c >= request.minimum_air_temperature_c
        )

    if request.minimum_solar_radiation_w_m2 is not None:
        conditions.append(
            mean_solar_radiation_w_m2
            >= request.minimum_solar_radiation_w_m2
        )

    if not conditions:
        return True

    if request.exposure_match_mode == "any":
        return any(conditions)

    return all(conditions)


def get_next_month_start(*, year: int, month: int) -> datetime:
    if month == 12:
        return datetime(year + 1, 1, 1)
    return datetime(year, month + 1, 1)


def summarize_skip_reasons(
    skipped: list[SkippedSample],
) -> dict[str, int]:
    reasons: dict[str, int] = {}
    for item in skipped:
        reasons[item.reason_code] = reasons.get(item.reason_code, 0) + 1
    return reasons


def summarize_month(
    *,
    month: int,
    samples: list[DailyAdaptationResult],
    skipped: list[SkippedSample] | None = None,
    core_threshold_c: float | None = None,
) -> MonthlyAdaptationResult:
    skipped = list(skipped or [])

    total_weighted_days = sum(s.weight_days for s in samples)

    eligible_samples = [s for s in samples if s.exposure_eligible]

    evaluated_weighted_days = sum(s.weight_days for s in eligible_samples)

    beneficial_weighted_days = sum(
        s.weight_days for s in samples if s.beneficial
    )

    exposure_coverage_percent = (
        evaluated_weighted_days / total_weighted_days * 100.0
        if total_weighted_days
        else 0.0
    )

    climate_adaptation_rate_percent = (
        beneficial_weighted_days / evaluated_weighted_days * 100.0
        if evaluated_weighted_days
        else None
    )

    average_skin_improvement_c = (
        sum(s.average_skin_improvement_c * s.weight_days for s in eligible_samples)
        / evaluated_weighted_days
        if evaluated_weighted_days
        else None
    )

    average_core_improvement_c = (
        sum(s.average_core_improvement_c * s.weight_days for s in eligible_samples)
        / evaluated_weighted_days
        if evaluated_weighted_days
        else None
    )

    set_samples = [s for s in eligible_samples if s.average_set_improvement_c is not None]
    set_weighted_days = sum(s.weight_days for s in set_samples)
    average_set_improvement_c = (
        sum((s.average_set_improvement_c or 0.0) * s.weight_days for s in set_samples)
        / set_weighted_days
        if set_weighted_days
        else None
    )

    maximum_skin_improvement_c = (
        max(s.maximum_skin_improvement_c for s in eligible_samples)
        if eligible_samples
        else None
    )

    heat = (
        {}
        if core_threshold_c is None
        else summarize_month_heat_stress(samples, core_threshold_c)
    )
    two_sided = summarize_month_two_sided_comfort(samples)

    return MonthlyAdaptationResult(
        month=month,
        sampled_day_count=len(samples),
        eligible_sample_count=len(eligible_samples),
        total_weighted_days=total_weighted_days,
        evaluated_weighted_days=evaluated_weighted_days,
        beneficial_weighted_days=beneficial_weighted_days,
        exposure_coverage_percent=round(exposure_coverage_percent, 4),
        climate_adaptation_rate_percent=round_optional(
            climate_adaptation_rate_percent
        ),
        average_skin_improvement_c=round_optional(average_skin_improvement_c),
        average_core_improvement_c=round_optional(average_core_improvement_c),
        average_set_improvement_c=round_optional(average_set_improvement_c),
        maximum_skin_improvement_c=round_optional(maximum_skin_improvement_c),
        samples=samples,
        skipped_samples=skipped,
        skipped_weighted_days=sum(s.weight_days for s in skipped),
        **heat,
        **two_sided,
    )


def normalize_initial_monthly_results(
    *,
    request: GlobalBatchCreate,
    results: list[MonthlyAdaptationResult] | None,
) -> list[MonthlyAdaptationResult]:
    if not results:
        return []

    year_months = ordered_year_months(request)
    month_order = {m: idx for idx, (_, m) in enumerate(year_months)}
    results_by_month: dict[int, MonthlyAdaptationResult] = {}

    for result in results:
        if result.month in month_order:
            results_by_month[result.month] = result

    return [results_by_month[m] for m in sorted(results_by_month, key=lambda m: month_order[m])]


async def analyze_city_climate_adaptation(
    *,
    city_id: str,
    request: GlobalBatchCreate,
    progress_callback: ProgressCallback | None = None,
    checkpoint_callback: CheckpointCallback | None = None,
    initial_monthly_results: list[MonthlyAdaptationResult] | None = None,
) -> CityClimateAdaptationSummary:
    city = get_city(city_id)

    annual_plan = build_annual_sampling_plan(request)

    if not annual_plan:
        raise RuntimeError("No sampling dates were generated")

    total_sample_count = len(annual_plan)

    monthly_results = normalize_initial_monthly_results(
        request=request,
        results=initial_monthly_results,
    )

    completed_months = {r.month for r in monthly_results}

    completed_sample_count = sum(
        r.sampled_day_count + len(r.skipped_samples)
        for r in monthly_results
    )

    monthly_weather_payload_sha256: dict[str, str | None] = {}

    def report(progress: int, stage: str) -> None:
        if progress_callback is not None:
            progress_callback(max(0, min(progress, 100)), stage)

    def progress_now() -> int:
        return max(
            1,
            round(completed_sample_count / total_sample_count * 92),
        )

    year_months = ordered_year_months(request)
    month_order = {m: idx for idx, (_, m) in enumerate(year_months)}

    for month_year, month in year_months:
        if month in completed_months:
            report(
                progress_now(),
                f"restored_checkpoint_{month_year}-{month:02d}",
            )
            continue

        month_plan = build_month_sampling_plan(
            request=request,
            month=month,
            year=month_year,
        )

        month_start = datetime(month_year, month, 1, 0, 0, 0)

        next_month_start = get_next_month_start(
            year=month_year, month=month
        )

        # The final simulation day may continue into the next month.
        prefetch_end = next_month_start + timedelta(
            hours=request.local_start_hour,
            minutes=request.duration_minutes,
        )

        report(
            progress_now(),
            f"prefetching_weather_{month_year}-{month:02d}",
        )

        # Monthly prefetch: do not require whole-month coverage here; each
        # sample slice enforces coverage for its own exposure window.
        from app.services.environment_model import padding_hours_for

        pad_hours = padding_hours_for(request.environment_assumptions)
        month_weather = await get_historical_weather_range(
            city=city, start_time_local=month_start, end_time_local=prefetch_end,
            padding_hours=pad_hours, require_window_coverage=False,
            **weather_request_options(request.environment_assumptions),
        )

        monthly_weather_payload_sha256[f"{month:02d}"] = (
            month_weather.source.payload_sha256
        )

        month_samples: list[DailyAdaptationResult] = []
        month_skipped: list[SkippedSample] = []

        for sample_day in month_plan:
            start_time_local = datetime(
                sample_day.date_local.year,
                sample_day.date_local.month,
                sample_day.date_local.day,
                request.local_start_hour,
                0,
                0,
            )

            report(
                progress_now(),
                f"analyzing_{start_time_local:%Y-%m-%d}",
            )

            try:
                gap_kwargs = (
                    {"max_gap_fill_steps": request.environment_assumptions.weather_gap_fill_hours}
                    if request.environment_assumptions.weather_gap_fill_hours > 0
                    else {}
                )
                sample_weather = slice_weather_time_series(
                    weather=month_weather,
                    start_time_local=start_time_local,
                    duration_minutes=request.duration_minutes,
                    padding_hours=pad_hours,
                    **gap_kwargs,
                )

                simulation_request = WeatherSimulationRequest(
                    city_id=city.id,
                    start_time_local=start_time_local,
                    duration_minutes=request.duration_minutes,
                    output_interval_minutes=request.output_interval_minutes,
                    person=request.person,
                    control_material=request.control_material,
                    rc_material=request.rc_material,
                    environment_assumptions=request.environment_assumptions,
                )

                simulation = execute_weather_simulation_with_weather(
                    request=simulation_request,
                    weather=sample_weather,
                )

            except WeatherDataError as error:
                month_skipped.append(
                    SkippedSample(
                        sample_date_local=start_time_local,
                        weight_days=sample_day.weight_days,
                        reason_code=error.code,
                        message=str(error)[:500],
                    )
                )
                completed_sample_count += 1
                continue

            paired = pair_scenarios(simulation.control, simulation.radiative_cooling)

            stress = sample_heat_stress(
                simulation.control,
                simulation.radiative_cooling,
                skin_threshold_c=request.skin_threshold_c,
                core_threshold_c=request.core_threshold_c,
            )
            two_sided_sample = sample_two_sided_comfort(
                simulation.control,
                simulation.radiative_cooling,
                comfort_band_lower_set_c=request.comfort_band_lower_set_c,
                comfort_band_upper_set_c=request.comfort_band_upper_set_c,
                summary=simulation.summary,
            )

            exposure = compute_exposure_window_statistics(sample_weather)
            daily_maximum_air_temperature_c = compute_daily_maximum_air_temperature(
                month_weather,
                local_date=sample_day.date_local,
                timezone_name=city.timezone,
            )

            average_skin_improvement_c = paired.average_skin_c
            average_core_improvement_c = paired.average_core_c
            maximum_skin_improvement_c = paired.maximum_skin_c
            final_skin_improvement_c = paired.final_skin_c

            exposure_eligible = is_exposure_eligible(
                mean_air_temperature_c=exposure.mean_air_temperature_c,
                mean_solar_radiation_w_m2=exposure.mean_solar_radiation_w_m2,
                request=request,
            )

            beneficial = (
                exposure_eligible
                and average_skin_improvement_c
                >= request.minimum_skin_improvement_c
            )

            month_samples.append(
                DailyAdaptationResult(
                    sample_date_local=start_time_local,
                    weight_days=sample_day.weight_days,
                    mean_air_temperature_c=round(
                        exposure.mean_air_temperature_c, 4
                    ),
                    maximum_air_temperature_c=round(
                        exposure.maximum_air_temperature_c, 4
                    ),
                    mean_solar_radiation_w_m2=round(
                        exposure.mean_solar_radiation_w_m2, 4
                    ),
                    maximum_solar_radiation_w_m2=round(
                        exposure.maximum_solar_radiation_w_m2, 4
                    ),
                    exposure_eligible=exposure_eligible,
                    beneficial=beneficial,
                    average_skin_improvement_c=round(
                        average_skin_improvement_c, 4
                    ),
                    final_skin_improvement_c=round(
                        final_skin_improvement_c,
                        4,
                    ),
                    average_core_improvement_c=round(
                        average_core_improvement_c, 4
                    ),
                    average_set_improvement_c=round_optional(
                        paired.average_set_c
                    ),
                    maximum_skin_improvement_c=round(
                        maximum_skin_improvement_c, 4
                    ),
                    weather_from_cache=month_weather.source.from_cache,
                    daily_maximum_air_temperature_c=round_optional(
                        daily_maximum_air_temperature_c
                    ),
                    mean_sky_temperature_c=_series_mean(
                        simulation.radiative_cooling, "sky_temperature_c"
                    ),
                    mean_surround_temperature_c=_series_mean(
                        simulation.radiative_cooling, "surround_temperature_c"
                    ),
                    ambient_uv_dose_sed=(
                        None if simulation.uv_exposure is None else simulation.uv_exposure.ambient_uv_dose_sed
                    ),
                    rc_skin_uv_dose_sed=(
                        None if simulation.uv_exposure is None else simulation.uv_exposure.radiative_cooling.skin_uv_dose_sed
                    ),
                    peak_uv_index=(
                        None if simulation.uv_exposure is None else simulation.uv_exposure.peak_uv_index
                    ),
                    **stress,
                    **two_sided_sample,
                )
            )

            completed_sample_count += 1

        monthly_result = summarize_month(
            month=month,
            samples=month_samples,
            skipped=month_skipped,
            core_threshold_c=request.core_threshold_c,
        )

        monthly_results.append(monthly_result)
        monthly_results.sort(key=lambda r: month_order[r.month])
        completed_months.add(month)

        if checkpoint_callback is not None:
            checkpoint_callback(
                list(monthly_results),
                month,
                completed_sample_count,
            )

    all_samples = [s for m in monthly_results for s in m.samples]
    all_skipped = [s for m in monthly_results for s in m.skipped_samples]

    eligible_samples = [s for s in all_samples if s.exposure_eligible]

    total_weighted_days = sum(s.weight_days for s in all_samples)

    evaluated_weighted_days = sum(s.weight_days for s in eligible_samples)

    beneficial_weighted_days = sum(
        s.weight_days for s in all_samples if s.beneficial
    )

    exposure_coverage_percent = (
        evaluated_weighted_days / total_weighted_days * 100.0
        if total_weighted_days
        else 0.0
    )

    climate_adaptation_rate_percent = (
        beneficial_weighted_days / evaluated_weighted_days * 100.0
        if evaluated_weighted_days
        else None
    )

    annual_average_skin_improvement_c = (
        sum(s.average_skin_improvement_c * s.weight_days for s in eligible_samples)
        / evaluated_weighted_days
        if evaluated_weighted_days
        else None
    )

    annual_average_core_improvement_c = (
        sum(s.average_core_improvement_c * s.weight_days for s in eligible_samples)
        / evaluated_weighted_days
        if evaluated_weighted_days
        else None
    )

    annual_set_samples = [
        s for s in eligible_samples if s.average_set_improvement_c is not None
    ]
    annual_set_weighted_days = sum(s.weight_days for s in annual_set_samples)
    annual_average_set_improvement_c = (
        sum((s.average_set_improvement_c or 0.0) * s.weight_days for s in annual_set_samples)
        / annual_set_weighted_days
        if annual_set_weighted_days
        else None
    )

    maximum_skin_improvement_c = (
        max(s.maximum_skin_improvement_c for s in eligible_samples)
        if eligible_samples
        else None
    )

    effective_cooling_hours = (
        beneficial_weighted_days * request.duration_minutes / 60.0
    )

    analytics = build_city_analytics(samples=all_samples, request=request)

    two_sided_summary = summarize_two_sided_comfort(
        monthly_results,
        comfort_band_lower_set_c=request.comfort_band_lower_set_c,
        comfort_band_upper_set_c=request.comfort_band_upper_set_c,
    )
    uv_city_summary = summarize_city_uv_exposure(
        all_samples,
        control_material=request.control_material,
        rc_material=request.rc_material,
    )

    report(96, "generating_city_summary")

    return {
        "city_id": city.id,
        "city_name": city.name,
        "country": city.country,
        "latitude": city.latitude,
        "longitude": city.longitude,
        "climate_adaptation_rate_percent": round_optional(
            climate_adaptation_rate_percent
        ),
        "exposure_coverage_percent": round(exposure_coverage_percent, 4),
        "annual_average_skin_improvement_c": round_optional(
            annual_average_skin_improvement_c
        ),
        "annual_average_core_improvement_c": round_optional(
            annual_average_core_improvement_c
        ),
        "annual_average_set_improvement_c": round_optional(
            annual_average_set_improvement_c
        ),
        "maximum_skin_improvement_c": round_optional(
            maximum_skin_improvement_c
        ),
        "effective_cooling_hours": round(effective_cooling_hours, 2),
        "sampled_day_count": len(all_samples),
        "eligible_sample_count": len(eligible_samples),
        "evaluated_weighted_days": evaluated_weighted_days,
        "beneficial_weighted_days": beneficial_weighted_days,
        "completed_month_count": len(monthly_results),
        # Percentile analytics fields (guard against missing keys).
        "skin_improvement_p50_c": analytics.get("skin_improvement_p50_c"),
        "skin_improvement_p90_c": analytics.get("skin_improvement_p90_c"),
        "skin_improvement_p95_c": analytics.get("skin_improvement_p95_c"),
        "core_improvement_p50_c": analytics.get("core_improvement_p50_c"),
        "core_improvement_p90_c": analytics.get("core_improvement_p90_c"),
        "core_improvement_p95_c": analytics.get("core_improvement_p95_c"),
        "set_improvement_p50_c": analytics.get("set_improvement_p50_c"),
        "set_improvement_p90_c": analytics.get("set_improvement_p90_c"),
        "set_improvement_p95_c": analytics.get("set_improvement_p95_c"),
        # Heatwave analytics fields (conditional and default keys for a stable response schema).
        "heatwave_analysis_available": analytics.get(
            "heatwave_analysis_available", False
        ),
        "heatwave_unavailable_reason": analytics.get(
            "heatwave_unavailable_reason"
        ),
        "heatwave_temperature_basis": analytics.get(
            "heatwave_temperature_basis"
        ),
        "heatwave_event_count": analytics.get("heatwave_event_count", 0),
        "longest_heatwave_days": analytics.get("longest_heatwave_days", 0),
        "heatwave_events": analytics.get("heatwave_events", []),
        "data_quality": {
            "skipped_sample_count": len(all_skipped),
            "skipped_weighted_days": sum(s.weight_days for s in all_skipped),
            "skip_reasons": summarize_skip_reasons(all_skipped),
            "monthly_weather_payload_sha256": monthly_weather_payload_sha256,
        },
        "metric_definitions": build_metric_definitions(request),
        "monthly_results": [
            r.model_dump(mode="json") for r in monthly_results
        ],
        "heat_stress": summarize_heat_stress(
            monthly_results,
            skin_threshold_c=request.skin_threshold_c,
            core_threshold_c=request.core_threshold_c,
        ),
        "two_sided_comfort": two_sided_summary,
        "net_comfort_benefit_degree_hours": (
            None if two_sided_summary is None else two_sided_summary.get("net_comfort_benefit_degree_hours")
        ),
        "overcooling_degree_hours": (
            None if two_sided_summary is None else two_sided_summary.get("overcooling_degree_hours")
        ),
        "overcooling_weighted_days": (
            None if two_sided_summary is None else two_sided_summary.get("overcooling_weighted_days")
        ),
        "annual_mean_heat_load_reduction_w_m2": (
            None if two_sided_summary is None else two_sided_summary.get("annual_mean_heat_load_reduction_w_m2")
        ),
        "uv_exposure": uv_city_summary,
        "mean_uv_dose_sed": (
            None if uv_city_summary is None else uv_city_summary.get("mean_uv_dose_sed")
        ),
    }


def _series_mean(result, attribute: str) -> float | None:
    points = [
        (p.minute, getattr(p, attribute))
        for p in result.time_series
        if getattr(p, attribute, None) is not None
    ]
    if not points:
        return None
    return round(time_weighted_mean([m for m, _ in points], [v for _, v in points]), 4)
```

### File: `backend/app/services/climate_analytics.py`
```python
from __future__ import annotations

import math
from datetime import timedelta
from typing import Iterable

from app.schemas.global_batch import (
    DailyAdaptationResult,
    GlobalBatchCreate,
    HeatwaveEvent,
)

HEATWAVE_TEMPERATURE_BASIS = "local_calendar_day_maximum_air_temperature"

def _daily_maximum(sample: DailyAdaptationResult) -> float:
    if sample.daily_maximum_air_temperature_c is None:
        raise ValueError(
            "Heatwave detection requires daily_maximum_air_temperature_c "
            f"(missing for {sample.sample_date_local.date()})"
        )
    return sample.daily_maximum_air_temperature_c

def weighted_percentile(
    values: Iterable[tuple[float, int]],
    percentile: float,
) -> float | None:
    normalized = sorted(
        (
            float(value),
            int(weight),
        )
        for value, weight in values
        if weight > 0 and math.isfinite(value)
    )

    if not normalized:
        return None

    if percentile < 0.0 or percentile > 100.0:
        raise ValueError(
            "percentile must be between 0 and 100"
        )

    total_weight = sum(
        weight
        for _, weight in normalized
    )

    target_weight = (
        percentile
        / 100.0
        * total_weight
    )

    cumulative_weight = 0

    for value, weight in normalized:
        cumulative_weight += weight

        if cumulative_weight >= target_weight:
            return value

    return normalized[-1][0]


def round_optional(
    value: float | None,
    digits: int = 4,
) -> float | None:
    if value is None:
        return None

    return round(value, digits)


def build_heatwave_event(
    samples: list[DailyAdaptationResult],
) -> HeatwaveEvent:
    temperatures = [_daily_maximum(s) for s in samples]

    skin_improvements = [
        sample.average_skin_improvement_c
        for sample in samples
    ]

    p90 = weighted_percentile(
        (
            (
                improvement,
                1,
            )
            for improvement in skin_improvements
        ),
        percentile=90,
    )

    return HeatwaveEvent(
        start_date_local=samples[0].sample_date_local,
        end_date_local=samples[-1].sample_date_local,
        duration_days=len(samples),
        mean_maximum_air_temperature_c=round(
            sum(temperatures) / len(temperatures),
            4,
        ),
        peak_air_temperature_c=round(
            max(temperatures),
            4,
        ),
        mean_skin_improvement_c=round(
            sum(skin_improvements)
            / len(skin_improvements),
            4,
        ),
        p90_skin_improvement_c=round(
            p90 or 0.0,
            4,
        ),
        beneficial_day_count=sum(
            1
            for sample in samples
            if sample.beneficial
        ),
    )


def detect_heatwave_events(
    *,
    samples: list[DailyAdaptationResult],
    temperature_threshold_c: float,
    minimum_consecutive_days: int,
) -> list[HeatwaveEvent]:
    ordered_samples = sorted(
        samples,
        key=lambda sample: sample.sample_date_local,
    )

    events: list[HeatwaveEvent] = []
    current_event: list[DailyAdaptationResult] = []

    def flush_event() -> None:
        nonlocal current_event

        if (
            len(current_event)
            >= minimum_consecutive_days
        ):
            events.append(
                build_heatwave_event(
                    current_event
                )
            )

        current_event = []

    for sample in ordered_samples:
        qualifies = _daily_maximum(sample) >= temperature_threshold_c

        if not qualifies:
            flush_event()
            continue

        if current_event:
            expected_date = (
                current_event[-1].sample_date_local
                + timedelta(days=1)
            ).date()

            if (
                sample.sample_date_local.date()
                != expected_date
            ):
                flush_event()

        current_event.append(sample)

    flush_event()

    return events


def build_city_analytics(
    *,
    samples: list[DailyAdaptationResult],
    request: GlobalBatchCreate,
) -> dict:
    eligible_samples = [
        sample
        for sample in samples
        if sample.exposure_eligible
    ]

    skin_values = [
        (
            sample.average_skin_improvement_c,
            sample.weight_days,
        )
        for sample in eligible_samples
    ]

    core_values = [
        (
            sample.average_core_improvement_c,
            sample.weight_days,
        )
        for sample in eligible_samples
    ]

    set_values = [
        (
            sample.average_set_improvement_c,
            sample.weight_days,
        )
        for sample in eligible_samples
        if sample.average_set_improvement_c is not None
    ]

    configuration_allows_heatwave = (
        request.enable_heatwave_analysis
        and request.analysis_resolution == "daily"
        and request.daily_stride_days == 1
    )
    daily_maximum_available = all(
        s.daily_maximum_air_temperature_c is not None for s in samples
    )

    heatwave_available = configuration_allows_heatwave and daily_maximum_available

    heatwave_unavailable_reason: str | None = None
    if not configuration_allows_heatwave:
        heatwave_unavailable_reason = "requires daily resolution with a one-day stride"
    elif not daily_maximum_available:
        heatwave_unavailable_reason = (
            "one or more samples lack a full-day maximum "
            "(checkpoint predates Stage 6 or weather did not cover the day)"
        )

    heatwave_events: list[HeatwaveEvent] = []

    if heatwave_available:
        heatwave_events = detect_heatwave_events(
            samples=samples,
            temperature_threshold_c=(
                request
                .heatwave_temperature_threshold_c
            ),
            minimum_consecutive_days=(
                request
                .heatwave_minimum_consecutive_days
            ),
        )

    longest_heatwave_days = (
        max(
            event.duration_days
            for event in heatwave_events
        )
        if heatwave_events
        else 0
    )

    return {
        "skin_improvement_p50_c": round_optional(
            weighted_percentile(
                skin_values,
                50,
            )
        ),
        "skin_improvement_p90_c": round_optional(
            weighted_percentile(
                skin_values,
                90,
            )
        ),
        "skin_improvement_p95_c": round_optional(
            weighted_percentile(
                skin_values,
                95,
            )
        ),
        "core_improvement_p50_c": round_optional(
            weighted_percentile(
                core_values,
                50,
            )
        ),
        "core_improvement_p90_c": round_optional(
            weighted_percentile(
                core_values,
                90,
            )
        ),
        "core_improvement_p95_c": round_optional(
            weighted_percentile(
                core_values,
                95,
            )
        ),
        "set_improvement_p50_c": round_optional(
            weighted_percentile(
                set_values,
                50,
            )
        ),
        "set_improvement_p90_c": round_optional(
            weighted_percentile(
                set_values,
                90,
            )
        ),
        "set_improvement_p95_c": round_optional(
            weighted_percentile(
                set_values,
                95,
            )
        ),
        "heatwave_analysis_available": heatwave_available,
        "heatwave_unavailable_reason": heatwave_unavailable_reason,
        "heatwave_temperature_basis": HEATWAVE_TEMPERATURE_BASIS,

        "heatwave_event_count": (
            len(heatwave_events)
            if heatwave_available
            else None
        ),
        "longest_heatwave_days": (
            longest_heatwave_days
            if heatwave_available
            else None
        ),
        "heatwave_events": [
            event.model_dump(
                mode="json"
            )
            for event in heatwave_events
        ],
    }
```

### File: `backend/app/services/clothing.py`
```python
"""Clothing dry and evaporative resistances and area factor (Stage 3, Stage 25).

Dry pathway (see two_node.clothing_surface_temperature_c)
    (T_sk - T_cl) / R_cl = f_cl * [h_c (T_cl - T_a) + eps_cl sigma (T_cl^4 - T_env^4)]

Evaporative pathway
    E_max = (P_sk - P_a) / (Re,cl + Re,a)          [W/m^2]
    Re,a  = 1 / (LR(P) * f_cl * h_c(P))            [m^2 kPa/W]
    Re,cl = material value, or R_cl / (LR * i_cl)  when not supplied

Stage 25 hypobaric scaling (Nishi & Gagge 1977, ADR 0025):
    When atmospheric_pressure_pa is supplied, LR(P) = LR_0 * (P_0 / P) and
    porous fabric vapor diffusion resistance scales as Re,cl(P) = Re,cl,0 * (P / P_0).
    When atmospheric_pressure_pa is None, sea-level arithmetic is executed untouched.

f_cl = material value, or 1 + clothing_area_factor_slope * clo.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from math import exp
from typing import Literal

from app.schemas.simulation import MaterialInput
from app.services.model_parameters import get_parameter_value


CLO_TO_SI = get_parameter_value("clo_to_si")
LEWIS_RELATION = get_parameter_value("lewis_relation")
CLOTHING_VAPOR_PERMEATION_EFFICIENCY = get_parameter_value(
    "clothing_vapor_permeation_efficiency"
)
CLOTHING_AREA_FACTOR_SLOPE = get_parameter_value("clothing_area_factor_slope")
SEA_LEVEL_PRESSURE_PA = 101325.0

ParameterSourceLabel = Literal["material_input", "derived_from_clo"]


@dataclass(frozen=True)
class ClothingResistances:
    dry_resistance_m2k_w: float
    evaporative_resistance_m2kpa_w: float
    evaporative_resistance_source: ParameterSourceLabel
    infrared_transmittance: float
    area_factor: float
    area_factor_source: ParameterSourceLabel
    infrared_emissivity_window: float | None = None  # Stage 10 (ADR 0007)

    @property
    def evaporative_resistance_m2pa_w(self) -> float:
        return self.evaporative_resistance_m2kpa_w * 1000.0

    @property
    def is_nude(self) -> bool:
        return self.dry_resistance_m2k_w <= 0.0


def derive_evaporative_resistance_m2pa_w(clothing_insulation_clo: float) -> float:
    """Re,cl = R_cl / (LR * i_cl), expressed in m^2 Pa/W."""
    dry_resistance = CLO_TO_SI * clothing_insulation_clo
    return (
        dry_resistance
        / (LEWIS_RELATION * CLOTHING_VAPOR_PERMEATION_EFFICIENCY)
        * 1000.0
    )


def derive_clothing_area_factor(clothing_insulation_clo: float) -> float:
    """f_cl = 1 + slope * clo."""
    return 1.0 + CLOTHING_AREA_FACTOR_SLOPE * clothing_insulation_clo


def resolve_clothing(material: MaterialInput) -> ClothingResistances:
    dry_resistance = CLO_TO_SI * material.clothing_insulation_clo

    if material.evaporative_resistance_m2pa_w is not None:
        evaporative_m2pa_w = material.evaporative_resistance_m2pa_w
        evaporative_source: ParameterSourceLabel = "material_input"
    else:
        evaporative_m2pa_w = derive_evaporative_resistance_m2pa_w(
            material.clothing_insulation_clo
        )
        evaporative_source = "derived_from_clo"

    if material.clothing_area_factor is not None:
        area_factor = material.clothing_area_factor
        area_factor_source: ParameterSourceLabel = "material_input"
    else:
        area_factor = derive_clothing_area_factor(material.clothing_insulation_clo)
        area_factor_source = "derived_from_clo"

    return ClothingResistances(
        dry_resistance_m2k_w=dry_resistance,
        evaporative_resistance_m2kpa_w=evaporative_m2pa_w / 1000.0,
        evaporative_resistance_source=evaporative_source,
        infrared_transmittance=material.infrared_transmittance,
        area_factor=area_factor,
        area_factor_source=area_factor_source,
        infrared_emissivity_window=material.infrared_emissivity_window,
    )


def apply_clothing_pumping(
    clothing: ClothingResistances,
    *,
    wind_speed_m_s: float,
    walking_speed_m_s: float,
) -> ClothingResistances:
    """ISO 9920:2007 Annex C / Havenith & Nilsson (2004) dynamic pumping & wind reduction (Stage 28).

    Evaluated relative to still-air baseline ``v_ar = 0.15 m/s, v_walk = 0.0 m/s`` within the
    empirical regression domain ``v_ar in [0.15, 3.5] m/s`` and ``v_walk in [0.0, 1.8] m/s``.
    """
    if clothing.is_nude:
        return clothing
    v_ar = min(3.5, max(0.15, float(wind_speed_m_s)))
    v_w = min(1.8, max(0.0, float(walking_speed_m_s)))
    dv = v_ar - 0.15
    if dv <= 1e-9 and v_w <= 1e-9:
        return clothing

    corr_dry = exp(-0.281 * dv + 0.044 * (dv * dv) - 0.492 * v_w + 0.176 * (v_w * v_w))
    corr_evap = exp(-0.468 * dv + 0.080 * (dv * dv) - 0.874 * v_w + 0.358 * (v_w * v_w))
    corr_dry = min(1.0, max(0.35, corr_dry))
    corr_evap = min(1.0, max(0.25, corr_evap))

    return replace(
        clothing,
        dry_resistance_m2k_w=clothing.dry_resistance_m2k_w * corr_dry,
        evaporative_resistance_m2kpa_w=clothing.evaporative_resistance_m2kpa_w * corr_evap,
    )


def air_layer_evaporative_resistance_m2kpa_w(
    convection_coefficient: float,
    area_factor: float,
    *,
    pressure_ratio: float | None = None,
) -> float:
    if pressure_ratio is None:
        return 1.0 / (LEWIS_RELATION * area_factor * convection_coefficient)
    effective_lewis = LEWIS_RELATION / pressure_ratio
    return 1.0 / (effective_lewis * area_factor * convection_coefficient)


def maximum_evaporation_w_m2(
    clothing: ClothingResistances,
    convection_coefficient: float,
    skin_vapor_pressure_kpa: float,
    ambient_vapor_pressure_kpa: float,
    *,
    atmospheric_pressure_pa: float | None = None,
) -> float:
    if atmospheric_pressure_pa is None:
        total_resistance = (
            clothing.evaporative_resistance_m2kpa_w
            + air_layer_evaporative_resistance_m2kpa_w(
                convection_coefficient, clothing.area_factor
            )
        )
    else:
        pressure_ratio = atmospheric_pressure_pa / SEA_LEVEL_PRESSURE_PA
        total_resistance = (
            clothing.evaporative_resistance_m2kpa_w * pressure_ratio
            + air_layer_evaporative_resistance_m2kpa_w(
                convection_coefficient,
                clothing.area_factor,
                pressure_ratio=pressure_ratio,
            )
        )
    return max(
        0.0,
        (skin_vapor_pressure_kpa - ambient_vapor_pressure_kpa) / total_resistance,
    )


def assumptions_applied(
    clothing: ClothingResistances,
    *,
    solar_split_available: bool = False,
) -> list[str]:
    notes: list[str] = []

    if clothing.evaporative_resistance_source == "derived_from_clo":
        notes.append(
            "evaporative_resistance_m2pa_w not supplied; derived as "
            f"R_cl / (LR * i_cl) with i_cl = {CLOTHING_VAPOR_PERMEATION_EFFICIENCY} "
            f"-> {clothing.evaporative_resistance_m2pa_w:.2f} m^2 Pa/W"
        )

    if clothing.area_factor_source == "derived_from_clo":
        notes.append(
            "clothing_area_factor not supplied; derived as "
            f"1 + {CLOTHING_AREA_FACTOR_SLOPE} * clo -> {clothing.area_factor:.4f}"
        )

    if clothing.infrared_transmittance > 0.0:
        notes.append(
            "infrared_transmittance > 0: transmitted skin emission is a parallel "
            "path that bypasses the clothing surface balance (first-order model)"
        )

    notes.append(
        "solar radiation absorbed by the textile enters the clothing surface "
        "balance; transmitted solar reaches the skin node directly. "
        "absorbed_solar_to_body_fraction is ignored (ADR 0005)"
    )

    if solar_split_available:
        notes.append(
            "body-incident shortwave = f_p * DNI + 0.5 f_eff F_sky DHI "
            "+ 0.5 f_eff rho_g GHI (ASHRAE 55 Appendix C geometry, ADR 0006)"
        )
    else:
        notes.append(
            "no beam/diffuse split supplied; GHI treated as beam on the "
            "projected area (legacy Stage 0-4 geometry, ADR 0006)"
        )

    return notes

```

### File: `backend/app/services/environment_model.py`
```python
"""Derive model boundary conditions from ERA5 / reanalysis variables (Stage 2, 11, 25, 26)."""

from __future__ import annotations

import math

from app.schemas.environment import DEFAULT_WEATHER_SOURCE, EnvironmentAssumptions
from app.schemas.simulation import EnvironmentInput
from app.services.ground_surface import (
    brutsaert_cloud_sky_temperature_c,
    solve_ground_surface_temperature_c,
)
from app.services.model_parameters import get_parameter_value
from app.services.weather_quality import WeatherMissingVariableError


SWINBANK_COEFFICIENT = get_parameter_value("swinbank_coefficient")
STEFAN_BOLTZMANN = get_parameter_value("stefan_boltzmann_constant")
KELVIN_OFFSET = 273.15

SEA_LEVEL_PRESSURE_PA = 101325.0
ISA_LAPSE_FACTOR_PER_M = 2.25577e-5
ISA_PRESSURE_EXPONENT = 5.25588

CLOUD_COVER = "cloud_cover"
SOIL_TEMPERATURE = "soil_temperature_0_to_7cm"
LONGWAVE_DOWN = "longwave_down_w_m2"
FORCE_RESTORE_PADDING_HOURS = 24


def padding_hours_for(assumptions: EnvironmentAssumptions | None) -> int:
    """Weather padding hours required prior to exposure start (24 h spin-up for force_restore, 1 h default)."""
    if (
        assumptions is not None
        and assumptions.ground_model == "force_restore"
        and assumptions.mean_radiant_temperature_method == "ground_energy_balance"
    ):
        return FORCE_RESTORE_PADDING_HOURS
    return 1


def canyon_sky_factor(aspect_ratio: float) -> float:
    """2-D symmetric street-canyon floor sky-opening factor sqrt(1 + (H/W)^2) - H/W (Oke 1987)."""
    r = max(0.0, float(aspect_ratio))
    return math.sqrt(1.0 + r * r) - r


def canyon_sky_view_factor(open_sky_view_factor: float, aspect_ratio: float) -> float:
    return max(0.0, min(1.0, float(open_sky_view_factor) * canyon_sky_factor(aspect_ratio)))


def canyon_direct_shade_fraction(
    aspect_ratio: float,
    solar_altitude_deg: float | None = None,
) -> float:
    """Orientation-averaged street-canyon wall shadow fraction (Masson 2000 TEB)."""
    r = max(0.0, float(aspect_ratio))
    if r <= 0.0:
        return 0.0
    beta = 45.0 if solar_altitude_deg is None else float(solar_altitude_deg)
    if beta <= 0.5:
        return 1.0
    tan_beta = math.tan(math.radians(min(89.9, beta)))
    return min(1.0, max(0.0, (2.0 / math.pi) * r / tan_beta))


def barometric_pressure_pa(elevation_m: float) -> float:
    """International Standard Atmosphere (ISA) barometric pressure P(z) in Pa.

    Clamped to [-500 m, 9000 m] so synthetic or Dead-Sea-like sites remain inside
    the troposphere validity range and within EnvironmentInput bounds [30000, 110000] Pa.
    """
    z = min(9000.0, max(-500.0, float(elevation_m)))
    pressure = SEA_LEVEL_PRESSURE_PA * ((1.0 - ISA_LAPSE_FACTOR_PER_M * z) ** ISA_PRESSURE_EXPONENT)
    return min(110000.0, max(30000.0, pressure))


def reanalysis_longwave_sky_temperature_c(longwave_down_w_m2: float) -> float:
    """Effective blackbody sky temperature T_sky [C] from downwelling longwave L_down [W/m^2].

    Uses Stefan-Boltzmann L_down = sigma * T_sky^4 (Stage 26, ADR 0026). Clamped above
    1.0 W/m^2 (~64.8 K) so zero/corrupt flux inputs never produce non-physical NaNs.
    """
    flux = max(1.0, float(longwave_down_w_m2))
    return (flux / STEFAN_BOLTZMANN) ** 0.25 - KELVIN_OFFSET


def required_weather_variables(assumptions: EnvironmentAssumptions) -> tuple[str, ...]:
    """Open-Meteo hourly variables needed beyond the Stage 10 set.

    Note: ``longwave_down_w_m2`` is an intrinsic diagnostic parameter on providers that
    support downwelling longwave (e.g. NASA POWER ``ALLSKY_SFC_LW_DWN``), not an
    Open-Meteo extra query parameter, so it is validated directly in WeatherInterpolator
    and ``_sky_temperature_c``.
    """
    needed: list[str] = []
    if assumptions.sky_temperature_method == "brutsaert_cloud":
        needed.append(CLOUD_COVER)
    if assumptions.mean_radiant_temperature_method == "ground_energy_balance":
        needed.append(SOIL_TEMPERATURE)
    return tuple(needed)


def weather_request_options(assumptions: EnvironmentAssumptions) -> dict:
    """kwargs for get_historical_weather[_range] (Stage 22, ADR 0022).

    ``source`` is included only for a non-default source, so default calls keep
    the exact Stage 21 signature (and every patched weather function in tests).
    """
    options: dict = {"extra_variables": required_weather_variables(assumptions)}
    if assumptions.weather_source != DEFAULT_WEATHER_SOURCE:
        options["source"] = assumptions.weather_source
    if assumptions.weather_gap_fill_hours > 0:
        options["max_gap_fill_steps"] = assumptions.weather_gap_fill_hours
    return options


def _require(value: float | None, name: str) -> float:
    if value is None:
        raise WeatherMissingVariableError(
            f"Weather variable {name} is required by the selected environment "
            "assumptions but is missing",
            context={"variable": name},
        )
    return float(value)


def _sky_temperature_c(
    air: float,
    relative_humidity: float,
    cloud: float | None,
    a: EnvironmentAssumptions,
    longwave_down_w_m2: float | None = None,
) -> float:
    if a.sky_temperature_method == "humidity_offset":
        return air - (
            a.sky_offset_base_k + a.sky_offset_humidity_range_k * (1.0 - relative_humidity / 100.0)
        )
    if a.sky_temperature_method == "fixed_offset":
        return air - a.fixed_sky_offset_k
    if a.sky_temperature_method == "brutsaert_cloud":
        return brutsaert_cloud_sky_temperature_c(air, relative_humidity, _require(cloud, CLOUD_COVER))
    if a.sky_temperature_method == "reanalysis_longwave":
        return reanalysis_longwave_sky_temperature_c(_require(longwave_down_w_m2, LONGWAVE_DOWN))
    return SWINBANK_COEFFICIENT * (air + KELVIN_OFFSET) ** 1.5 - KELVIN_OFFSET


def sky_temperature_c(
    air_temperature_c: float,
    relative_humidity_percent: float,
    cloud_cover_percent: float | None,
    assumptions: EnvironmentAssumptions,
    longwave_down_w_m2: float | None = None,
) -> float:
    """Public form of the configured sky temperature rule (used by the Stage 22
    longwave diagnostic; identical to what derive_environment uses)."""
    relative_humidity = min(100.0, max(0.0, float(relative_humidity_percent)))
    return _sky_temperature_c(
        float(air_temperature_c),
        relative_humidity,
        cloud_cover_percent,
        assumptions,
        longwave_down_w_m2=longwave_down_w_m2,
    )


def derive_environment(
    *,
    air_temperature_c: float,
    relative_humidity_percent: float,
    wind_speed_m_s: float,
    ghi_w_m2: float,
    assumptions: EnvironmentAssumptions,
    direct_normal_irradiance_w_m2: float | None = None,
    diffuse_horizontal_irradiance_w_m2: float | None = None,
    cloud_cover_percent: float | None = None,
    soil_temperature_c: float | None = None,
    longwave_down_w_m2: float | None = None,
    elevation_m: float | None = None,
    solar_altitude_deg: float | None = None,
    ground_surface_temperature_override_c: float | None = None,
    canyon_solar_altitude_deg: float | None = None,
) -> EnvironmentInput:
    air = float(air_temperature_c)
    ghi = max(0.0, float(ghi_w_m2))
    relative_humidity = min(100.0, max(0.0, float(relative_humidity_percent)))
    wind = max(0.0, float(wind_speed_m_s)) * assumptions.wind_speed_scaling_factor
    zone_view_separation = assumptions.zone_view_separation
    sky = _sky_temperature_c(
        air,
        relative_humidity,
        cloud_cover_percent,
        assumptions,
        longwave_down_w_m2=longwave_down_w_m2,
    )

    method = assumptions.mean_radiant_temperature_method
    if method == "air_plus_solar_linear":
        mean_radiant = air + min(
            assumptions.solar_mrt_gain_cap_k,
            assumptions.solar_mrt_gain_k_per_w_m2 * ghi,
        )
    elif method == "ground_energy_balance":
        if ground_surface_temperature_override_c is not None:
            mean_radiant = float(ground_surface_temperature_override_c)
        else:
            mean_radiant = solve_ground_surface_temperature_c(
                air_c=air,
                sky_c=sky,
                ghi_w_m2=ghi,
                albedo=assumptions.ground_albedo,
                wind_speed_m_s=wind,
                soil_c=_require(soil_temperature_c, SOIL_TEMPERATURE),
                emissivity=assumptions.ground_emissivity,
                conductance_w_m2k=assumptions.ground_soil_conductance_w_m2k,
            )
    else:
        mean_radiant = air

    dni = None if direct_normal_irradiance_w_m2 is None else max(0.0, float(direct_normal_irradiance_w_m2))
    dhi = None if diffuse_horizontal_irradiance_w_m2 is None else max(0.0, float(diffuse_horizontal_irradiance_w_m2))
    if (dni is None) != (dhi is None):
        raise ValueError("DNI and DHI must be supplied together")

    effective_svf = assumptions.sky_view_factor
    if assumptions.urban_canyon_aspect_ratio is not None:
        r = float(assumptions.urban_canyon_aspect_ratio)
        psi = canyon_sky_factor(r)
        effective_svf = round(canyon_sky_view_factor(assumptions.sky_view_factor, r), 6)
        alt_for_canyon = (
            solar_altitude_deg if solar_altitude_deg is not None else canyon_solar_altitude_deg
        )
        f_shade = canyon_direct_shade_fraction(r, alt_for_canyon)
        if dni is not None and dhi is not None:
            beam_h = max(0.0, ghi - dhi)
            wall_sw = (beam_h * f_shade + dhi * (1.0 - psi)) / max(0.2, 2.0 * r)
            dni = dni * (1.0 - f_shade)
            ghi = dhi * psi + beam_h * (1.0 - f_shade)
        else:
            wall_sw = (ghi * f_shade) / max(0.2, 2.0 * r)
            ghi = ghi * (1.0 - f_shade)

        if method == "ground_energy_balance":
            wall_backing_c = (
                air if soil_temperature_c is None else 0.5 * (air + float(soil_temperature_c))
            )
            t_wall_c = solve_ground_surface_temperature_c(
                air_c=air,
                sky_c=sky,
                ghi_w_m2=wall_sw,
                albedo=min(0.8, assumptions.ground_albedo + 0.1),
                wind_speed_m_s=wind,
                soil_c=wall_backing_c,
                emissivity=assumptions.ground_emissivity,
                conductance_w_m2k=assumptions.ground_soil_conductance_w_m2k,
            )
        else:
            t_wall_c = mean_radiant

        f_ground = max(1e-6, 1.0 - assumptions.sky_view_factor)
        f_wall = max(0.0, assumptions.sky_view_factor - effective_svf)
        surr_k4 = (
            f_ground * (mean_radiant + KELVIN_OFFSET) ** 4
            + f_wall * (t_wall_c + KELVIN_OFFSET) ** 4
        ) / (f_ground + f_wall)
        mean_radiant = surr_k4**0.25 - KELVIN_OFFSET

    pressure_pa: float | None = None
    if assumptions.account_for_elevation_pressure and elevation_m is not None:
        pressure_pa = round(barometric_pressure_pa(elevation_m), 2)

    resolved_solar_alt: float | None = None
    if assumptions.account_for_solar_altitude and solar_altitude_deg is not None:
        resolved_solar_alt = round(min(90.0, max(-90.0, float(solar_altitude_deg))), 4)

    return EnvironmentInput(
        air_temperature_c=air,
        mean_radiant_temperature_c=mean_radiant,
        sky_temperature_c=sky,
        relative_humidity_percent=relative_humidity,
        wind_speed_m_s=wind,
        solar_radiation_w_m2=ghi,
        sky_view_factor=effective_svf,
        direct_normal_irradiance_w_m2=dni,
        diffuse_horizontal_irradiance_w_m2=dhi,
        ground_albedo=assumptions.ground_albedo,
        zone_view_separation=zone_view_separation,
        atmospheric_pressure_pa=pressure_pa,
        solar_altitude_deg=resolved_solar_alt,
        account_for_clothing_pumping=assumptions.account_for_clothing_pumping,
    )

```

### File: `backend/app/services/execution_profile.py`
```python
from app.schemas.global_batch import (
    ExecutionProfile,
    GlobalBatchCreate,
)
from app.services.annual_sampling import (
    estimate_sample_count,
)


def resolve_execution_profile(
    request: GlobalBatchCreate,
) -> ExecutionProfile:
    if request.execution_profile != "auto":
        return request.execution_profile

    samples_per_city = estimate_sample_count(
        request
    )

    if (
        samples_per_city >= 180
        or len(request.city_ids) >= 20
    ):
        return "large"

    return "standard"


def resolve_queue_name(
    request: GlobalBatchCreate,
) -> str:
    profile = resolve_execution_profile(
        request
    )

    if profile == "large":
        return "global_large"

    return "global_standard"
```

### File: `backend/app/services/exposure_statistics.py`
```python
"""Exposure-window statistics (Stage 1, PR-3).

Scenario-level weather statistics are computed strictly over the exposure
window ``[requested_start_time, requested_end_time]`` using time-weighted
(trapezoidal) integration of the piecewise-linear hourly series. They are
therefore invariant to the interpolation padding attached to
``weather.points``.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime, date, time, timedelta, timezone
from zoneinfo import ZoneInfo

import numpy as np

from app.schemas.weather import WeatherTimeSeries
from app.services.weather_quality import (
    WeatherInsufficientCoverageError,
)


@dataclass(frozen=True)
class ExposureWindowStatistics:
    window_start: datetime
    window_end: datetime
    mean_air_temperature_c: float
    maximum_air_temperature_c: float
    mean_solar_radiation_w_m2: float
    maximum_solar_radiation_w_m2: float


def time_weighted_mean(
    times: Sequence[float],
    values: Sequence[float],
) -> float:
    """Trapezoidal time average. Falls back to the arithmetic mean for a
    single point or a zero-length span."""
    t = np.asarray(times, dtype=float)
    y = np.asarray(values, dtype=float)

    if t.size == 0:
        raise ValueError("Cannot average an empty series")

    if t.size == 1 or t[-1] <= t[0]:
        return float(np.mean(y))

    return float(np.trapezoid(y, t) / (t[-1] - t[0]))


def _window_knots(
    relative_seconds: np.ndarray,
    start_s: float,
    end_s: float,
) -> np.ndarray:
    inside = relative_seconds[
        (relative_seconds > start_s) & (relative_seconds < end_s)
    ]
    return np.concatenate(([start_s], inside, [end_s]))


def compute_exposure_window_statistics(
    weather: WeatherTimeSeries,
    *,
    window_start: datetime | None = None,
    window_end: datetime | None = None,
) -> ExposureWindowStatistics:
    """Time-weighted mean / maximum over the exposure window only."""
    window_start = window_start or weather.requested_start_time
    window_end = window_end or weather.requested_end_time

    if window_end <= window_start:
        raise ValueError("window_end must be after window_start")

    origin = weather.points[0].timestamp

    relative_seconds = np.asarray(
        [elapsed_seconds(p.timestamp, origin) for p in weather.points],
        dtype=float,
    )

    start_s = elapsed_seconds(window_start, origin)
    end_s = elapsed_seconds(window_end, origin)

    if start_s < relative_seconds[0] - 1e-6 or end_s > relative_seconds[-1] + 1e-6:
        raise WeatherInsufficientCoverageError(
            "Weather series does not cover the requested statistics window "
            f"{window_start.isoformat()} to {window_end.isoformat()}"
        )

    knots = _window_knots(relative_seconds, start_s, end_s)

    temperatures = np.interp(
        knots,
        relative_seconds,
        [p.air_temperature_c for p in weather.points],
    )

    ghi = np.maximum(
        0.0,
        np.interp(
            knots,
            relative_seconds,
            [p.ghi_w_m2 for p in weather.points],
        ),
    )

    return ExposureWindowStatistics(
        window_start=window_start,
        window_end=window_end,
        mean_air_temperature_c=time_weighted_mean(knots, temperatures),
        maximum_air_temperature_c=float(temperatures.max()),
        mean_solar_radiation_w_m2=time_weighted_mean(knots, ghi),
        maximum_solar_radiation_w_m2=float(ghi.max()),
    )
    
def elapsed_seconds(later: datetime, earlier: datetime) -> float:
    """UTC-based elapsed time. Safe across tzinfo objects and DST transitions
    (plain aware-datetime subtraction ignores tzinfo when both share it)."""
    return later.timestamp() - earlier.timestamp()


def compute_daily_maximum_air_temperature(
    weather: WeatherTimeSeries,
    *,
    local_date: date,
    timezone_name: str,
) -> float | None:
    """Maximum air temperature over one local calendar day [00:00, 24:00).

    Returns None when the series does not fully bracket the day, so that a
    partial day is never reported as a daily maximum. Used for heatwave
    detection (Stage 6); the exposure-window maximum is a different quantity.
    """
    tz = ZoneInfo(timezone_name)
    day_start = datetime.combine(local_date, time(0), tzinfo=tz)
    day_end = datetime.combine(local_date + timedelta(days=1), time(0), tzinfo=tz)

    points = weather.points
    if elapsed_seconds(points[0].timestamp, day_start) > 1e-6:
        return None
    if elapsed_seconds(day_end, points[-1].timestamp) > 1e-6:
        return None

    origin = points[0].timestamp
    relative = np.asarray([elapsed_seconds(p.timestamp, origin) for p in points])
    temperatures = np.asarray([p.air_temperature_c for p in points])

    start_s = elapsed_seconds(day_start, origin)
    end_s = elapsed_seconds(day_end, origin)

    knots = _window_knots(relative, start_s, end_s)
    return float(np.interp(knots, relative, temperatures).max())
```

### File: `backend/app/services/gagge_benchmark.py`
```python
"""Transient comparison of the platform prototype with the Gagge two-node model.

Alignment
---------
The Gagge model has a single radiant temperature, no solar term, a fixed
clothing emissivity of 0.95 and derives Re,cl and f_cl from clo. The prototype
run is therefore configured so that both models see the same boundary
conditions; every alignment step is reported in ``alignment_applied``.
This is a diagnostic comparison, not an equivalence proof: convection
correlations, the clothing surface balance and the wettedness bookkeeping
differ by design.
"""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

import numpy as np
from pythermalcomfort.models import two_nodes_gagge

from app.schemas.simulation import (
    BenchmarkMetric,
    BenchmarkSeriesPoint,
    GaggeBenchmarkRequest,
    GaggeBenchmarkResponse,
    GaggeModelOutput,
    PrototypeBenchmarkOutput,
    ReferencePortParity,
)
from app.services.gagge_reference import run_gagge_reference
from app.services.two_node import relative_air_speed_m_s, simulate_material


LIBRARY_DURATION_MINUTES = 60
REFERENCE_CLOTHING_EMISSIVITY = 0.95


def _to_float(value: object) -> float:
    """Convert a Python float, NumPy scalar or single-element array to float."""
    if hasattr(value, "item"):
        return float(value.item())
    return float(value)


def _library_version() -> str:
    try:
        return version("pythermalcomfort")
    except PackageNotFoundError:
        return "unknown"


def _metric(
    prototype: np.ndarray,
    reference: np.ndarray,
    tolerance: float,
) -> BenchmarkMetric:
    difference = prototype - reference
    maximum = float(np.max(np.abs(difference)))
    return BenchmarkMetric(
        final_difference_c=round(float(difference[-1]), 4),
        maximum_absolute_difference_c=round(maximum, 4),
        root_mean_square_difference_c=round(float(np.sqrt(np.mean(difference**2))), 4),
        tolerance_c=tolerance,
        passed=maximum <= tolerance,
    )


def run_gagge_benchmark(request: GaggeBenchmarkRequest) -> GaggeBenchmarkResponse:
    alignment: list[str] = []

    # --- boundary conditions the reference model can represent ----------------
    environment = request.environment.model_copy(
        update={
            "solar_radiation_w_m2": 0.0,
            "direct_normal_irradiance_w_m2": 0.0,
            "diffuse_horizontal_irradiance_w_m2": 0.0,
            "sky_view_factor": 0.0,
            "sky_temperature_c": request.environment.mean_radiant_temperature_c,
        }
    )
    alignment.append("solar_radiation_w_m2 set to 0 (reference has no solar term)")
    alignment.append(
        "sky_view_factor set to 0 and sky temperature set equal to the mean "
        "radiant temperature (reference has a single radiant temperature)"
    )

    material = request.material.model_copy(
        update={
            "infrared_emissivity": REFERENCE_CLOTHING_EMISSIVITY,
            "infrared_transmittance": 0.0,
            "evaporative_resistance_m2pa_w": None,
            "clothing_area_factor": None,
            "infrared_emissivity_window": None,
            "infrared_emissivity_ground_facing": None,
        }
    )
    alignment.append(
        f"infrared_emissivity set to {REFERENCE_CLOTHING_EMISSIVITY} and "
        "infrared_transmittance to 0 (fixed in the reference)"
    )
    alignment.append(
        "evaporative_resistance_m2pa_w and clothing_area_factor derived from clo "
        "(the reference accepts clo only); the material is treated as a uniform gray emitter"
    )

# --- relative air speed (ADR 0012) ----------------------------------------
    air_speed = relative_air_speed_m_s(
        environment.wind_speed_m_s, request.person.walking_speed_m_s
    )
    if request.person.walking_speed_m_s > 0:
        alignment.append(
            f"reference air speed = relative air speed {air_speed:.2f} m/s "
            "(wind combined with walking, ADR 0012)"
        )
        
    # --- prototype ------------------------------------------------------------
    prototype = simulate_material(
        duration_minutes=request.duration_minutes,
        output_interval_minutes=1,
        environment=environment,
        person=request.person,
        material=material,
    )

    # --- reference trajectory (port) ------------------------------------------
    reference_kwargs = dict(
        tdb=environment.air_temperature_c,
        tr=environment.mean_radiant_temperature_c,
        v=air_speed,
        rh=environment.relative_humidity_percent,
        met=request.person.met,
        clo=material.clothing_insulation_clo,
        wme=0.0,
        body_surface_area=request.person.body_surface_area_m2,
        body_mass_kg=request.person.body_mass_kg,
        p_atm=101325.0,
        position=request.person.position,
        max_skin_blood_flow=90.0,
        max_sweating=500.0,
    )

    reference = run_gagge_reference(
        duration_minutes=request.duration_minutes, **reference_kwargs
    )

    # --- library result: SET and port parity (60 min, 70 kg) ------------------
    library = two_nodes_gagge(
        tdb=environment.air_temperature_c,
        tr=environment.mean_radiant_temperature_c,
        v=max(air_speed, 0.01),
        rh=environment.relative_humidity_percent,
        met=request.person.met,
        clo=material.clothing_insulation_clo,
        wme=0,
        body_surface_area=request.person.body_surface_area_m2,
        p_atm=101325,
        position=request.person.position,
        max_skin_blood_flow=90,
        max_sweating=500,
        round_output=False,
    )

    parity_reference = run_gagge_reference(
        duration_minutes=LIBRARY_DURATION_MINUTES,
        **{**reference_kwargs, "body_mass_kg": 70.0},
    ).final

    library_core = _to_float(library.t_core)
    library_skin = _to_float(library.t_skin)

    parity = ReferencePortParity(
        library_core_temperature_c=round(library_core, 4),
        port_core_temperature_c=round(parity_reference.core_temperature_c, 4),
        library_skin_temperature_c=round(library_skin, 4),
        port_skin_temperature_c=round(parity_reference.skin_temperature_c, 4),
        maximum_absolute_difference_c=round(
            max(
                abs(library_core - parity_reference.core_temperature_c),
                abs(library_skin - parity_reference.skin_temperature_c),
            ),
            4,
        ),
    )

    if request.person.body_mass_kg != 70.0:
        alignment.append(
            "reference trajectory uses body_mass_kg from the request; the library "
            "value (SET, parity) is fixed at 70 kg"
        )

    # --- align the two series minute by minute --------------------------------
    prototype_points = prototype.time_series
    reference_points = reference.points

    if len(prototype_points) != len(reference_points):
        raise RuntimeError(
            "Benchmark series length mismatch: "
            f"{len(prototype_points)} prototype vs {len(reference_points)} reference"
        )

    series = [
        BenchmarkSeriesPoint(
            minute=int(round(p.minute)),
            prototype_core_temperature_c=p.core_temperature_c,
            prototype_skin_temperature_c=p.skin_temperature_c,
            prototype_evaporation_w_m2=p.evaporation_w_m2,
            reference_core_temperature_c=round(r.core_temperature_c, 4),
            reference_skin_temperature_c=round(r.skin_temperature_c, 4),
            reference_evaporation_w_m2=round(r.skin_evaporation_w_m2, 4),
        )
        for p, r in zip(prototype_points, reference_points, strict=True)
    ]

    core_metric = _metric(
        np.asarray([s.prototype_core_temperature_c for s in series]),
        np.asarray([s.reference_core_temperature_c for s in series]),
        request.tolerances.core_temperature_c,
    )
    skin_metric = _metric(
        np.asarray([s.prototype_skin_temperature_c for s in series]),
        np.asarray([s.reference_skin_temperature_c for s in series]),
        request.tolerances.skin_temperature_c,
    )

    final_prototype = prototype_points[-1]
    final_reference = reference.final

    return GaggeBenchmarkResponse(
        reference_model="Gagge Two-Node",
        reference_library="pythermalcomfort",
        reference_library_version=_library_version(),
        environment_note=(
            "Boundary conditions were aligned to what the Gagge two-node model "
            "can represent; see alignment_applied."
        ),
        alignment_applied=alignment,
        prototype=PrototypeBenchmarkOutput(
            core_temperature_c=prototype.final_core_temperature_c,
            skin_temperature_c=prototype.final_skin_temperature_c,
            evaporation_w_m2=final_prototype.evaporation_w_m2,
            skin_wettedness=final_prototype.skin_wettedness or 0.0,
            skin_blood_flow_kg_h_m2=final_prototype.skin_blood_flow_kg_h_m2 or 0.0,
            energy_residual_percent=prototype.diagnostics.normalized_residual_percent,
        ),
        gagge=GaggeModelOutput(
            core_temperature_c=round(final_reference.core_temperature_c, 4),
            skin_temperature_c=round(final_reference.skin_temperature_c, 4),
            skin_evaporation_w_m2=round(final_reference.skin_evaporation_w_m2, 4),
            skin_heat_loss_w_m2=round(
                final_reference.skin_evaporation_w_m2
                + final_reference.sensible_heat_loss_w_m2,
                4,
            ),
            respiratory_heat_loss_w_m2=round(reference.respiratory_heat_loss_w_m2, 4),
            skin_blood_flow_kg_h_m2=round(final_reference.skin_blood_flow_kg_h_m2, 4),
            skin_wettedness=round(final_reference.skin_wettedness, 4),
            standard_effective_temperature_c=_to_float(library.set),
        ),
        difference_core_temperature_c=core_metric.final_difference_c,
        difference_skin_temperature_c=skin_metric.final_difference_c,
        core_temperature=core_metric,
        skin_temperature=skin_metric,
        passed=core_metric.passed and skin_metric.passed,
        time_series=series,
        reference_port_parity=parity,
        warning=(
            "Diagnostic comparison, not an equivalence verification. Both models "
            "share body heat capacity, the effective radiation area ratio and the "
            "Gagge 1986 controllers; they still differ in the convection "
            "correlation (8.3 v^0.5 vs 8.6 v^0.53 with a metabolic floor), the "
            "exact vs linearised radiation exchange, and the skin wettedness "
            "bookkeeping once w reaches w_max."
        ),
    )
```

### File: `backend/app/services/gagge_reference.py`
```python
"""Minute-by-minute Gagge two-node reference model.

This is a port of the algorithm used by ``pythermalcomfort.models.two_nodes_gagge``
(Tartarini & Schiavon 2020, MIT licence), which itself follows Gagge, Fobelets &
Berglund (1986) and the ASHRAE 55 SET reference procedure. The library returns
only the state after 60 minutes for a fixed 70 kg body; this port exposes the
full trajectory, the exposure duration and the body mass so the platform
prototype can be compared minute by minute.

Parity with the library at 60 minutes and 70 kg is enforced by
``tests/test_gagge_reference.py``. Do not "improve" the physics here: the value
of this module is that it reproduces the reference exactly, quirks included.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import exp
from typing import Literal


BodyPosition = Literal["standing", "sitting"]

MET_FACTOR_W_M2 = 58.2
STEFAN_BOLTZMANN = 5.6697e-8
SWEATING_COEFFICIENT = 170.0
VASODILATION_COEFFICIENT = 120.0
VASOCONSTRICTION_COEFFICIENT = 0.5
SKIN_NEUTRAL_C = 33.7
CORE_NEUTRAL_C = 36.8
SKIN_BLOOD_FLOW_NEUTRAL = 6.3
BODY_SPECIFIC_HEAT_WH_KGK = 0.97
CLOTHING_EMISSIVITY = 0.95
SURFACE_ITERATION_LIMIT = 150


def saturation_vapor_pressure_torr(temperature_c: float) -> float:
    return exp(18.6686 - 4030.183 / (temperature_c + 235.0))


@dataclass(frozen=True)
class GaggeReferencePoint:
    minute: int
    core_temperature_c: float
    skin_temperature_c: float
    skin_evaporation_w_m2: float
    sensible_heat_loss_w_m2: float
    skin_blood_flow_kg_h_m2: float
    skin_wettedness: float


@dataclass(frozen=True)
class GaggeReferenceResult:
    points: list[GaggeReferencePoint]
    respiratory_heat_loss_w_m2: float
    maximum_skin_wettedness: float

    @property
    def final(self) -> GaggeReferencePoint:
        return self.points[-1]


def run_gagge_reference(
    *,
    tdb: float,
    tr: float,
    v: float,
    rh: float,
    met: float,
    clo: float,
    wme: float = 0.0,
    body_surface_area: float = 1.8258,
    body_mass_kg: float = 70.0,
    p_atm: float = 101325.0,
    position: BodyPosition = "standing",
    max_skin_blood_flow: float = 90.0,
    max_sweating: float = 500.0,
    duration_minutes: int = 60,
    w_max: float | None = None,
) -> GaggeReferenceResult:
    if duration_minutes < 1:
        raise ValueError("duration_minutes must be at least 1")

    air_speed = max(v, 0.1)
    vapor_pressure = rh * saturation_vapor_pressure_torr(tdb) / 100.0  # torr

    alfa = 0.1
    body_neutral_c = alfa * SKIN_NEUTRAL_C + (1.0 - alfa) * CORE_NEUTRAL_C

    t_skin = SKIN_NEUTRAL_C
    t_core = CORE_NEUTRAL_C
    m_bl = SKIN_BLOOD_FLOW_NEUTRAL

    e_skin = 0.1 * met  # library initialisation (kept for parity)
    q_sensible = 0.0
    w = 0.0

    pressure_atm = p_atm / 101325.0
    r_clo = 0.155 * clo
    f_a_cl = 1.0 + 0.15 * clo
    lr = 2.2 / pressure_atm  # Lewis ratio, C/torr
    rm = (met - wme) * MET_FACTOR_W_M2
    m = met * MET_FACTOR_W_M2

    i_cl = 0.45 if clo > 0 else 1.0

    if w_max is None:
        w_max = (
            0.59 * air_speed ** -0.08 if clo > 0 else 0.38 * air_speed ** -0.29
        )

    h_cc = 3.0 * pressure_atm ** 0.53
    h_fc = 8.600001 * (air_speed * pressure_atm) ** 0.53
    h_cc = max(h_cc, h_fc)
    if met > 0.85:
        h_cc = max(h_cc, 5.66 * (met - 0.85) ** 0.39)

    h_r = 4.7
    h_t = h_r + h_cc
    r_a = 1.0 / (f_a_cl * h_t)
    t_op = (h_r * tr + h_cc * tdb) / h_t

    q_res = 0.0023 * m * (44.0 - vapor_pressure)
    c_res = 0.0014 * m * (34.0 - tdb)

    radiation_area_ratio = 0.7 if position == "sitting" else 0.73

    points = [
        GaggeReferencePoint(
            minute=0,
            core_temperature_c=t_core,
            skin_temperature_c=t_skin,
            skin_evaporation_w_m2=e_skin,
            sensible_heat_loss_w_m2=q_sensible,
            skin_blood_flow_kg_h_m2=m_bl,
            skin_wettedness=w,
        )
    ]

    for minute in range(1, duration_minutes + 1):
        # Clothing surface temperature with a temperature-dependent h_r.
        t_cl = (r_a * t_skin + r_clo * t_op) / (r_a + r_clo)
        for _ in range(SURFACE_ITERATION_LIMIT):
            h_r = (
                4.0 * CLOTHING_EMISSIVITY * STEFAN_BOLTZMANN
                * ((t_cl + tr) / 2.0 + 273.15) ** 3.0
                * radiation_area_ratio
            )
            h_t = h_r + h_cc
            r_a = 1.0 / (f_a_cl * h_t)
            t_op = (h_r * tr + h_cc * tdb) / h_t
            t_cl_new = (r_a * t_skin + r_clo * t_op) / (r_a + r_clo)
            converged = abs(t_cl_new - t_cl) <= 0.01
            t_cl = t_cl_new
            if converged:
                break
        else:
            raise RuntimeError("Gagge reference: clothing temperature did not converge")

        q_sensible = (t_skin - t_op) / (r_a + r_clo)
        hf_cs = (t_core - t_skin) * (5.28 + 1.163 * m_bl)
        s_core = m - hf_cs - q_res - c_res - wme
        s_skin = hf_cs - q_sensible - e_skin

        tc_sk = BODY_SPECIFIC_HEAT_WH_KGK * alfa * body_mass_kg
        tc_cr = BODY_SPECIFIC_HEAT_WH_KGK * (1.0 - alfa) * body_mass_kg
        t_skin += s_skin * body_surface_area / (tc_sk * 60.0)
        t_core += s_core * body_surface_area / (tc_cr * 60.0)
        t_body = alfa * t_skin + (1.0 - alfa) * t_core

        sk_sig = t_skin - SKIN_NEUTRAL_C
        warm_sk = max(sk_sig, 0.0)
        colds = max(-sk_sig, 0.0)
        c_reg_sig = t_core - CORE_NEUTRAL_C
        c_warm = max(c_reg_sig, 0.0)
        c_cold = max(-c_reg_sig, 0.0)
        warm_b = max(t_body - body_neutral_c, 0.0)

        m_bl = (SKIN_BLOOD_FLOW_NEUTRAL + VASODILATION_COEFFICIENT * c_warm) / (
            1.0 + VASOCONSTRICTION_COEFFICIENT * colds
        )
        m_bl = min(max(m_bl, 0.5), max_skin_blood_flow)

        m_rsw = min(SWEATING_COEFFICIENT * warm_b * exp(warm_sk / 10.7), max_sweating)
        e_rsw = 0.68 * m_rsw

        r_ea = 1.0 / (lr * f_a_cl * h_cc)
        r_ecl = r_clo / (lr * i_cl)
        e_max = (saturation_vapor_pressure_torr(t_skin) - vapor_pressure) / (r_ea + r_ecl)
        if e_max == 0.0:
            e_max = 0.001  # library guard against division by zero

        p_rsw = e_rsw / e_max
        w = 0.06 + 0.94 * p_rsw
        e_diff = w * e_max - e_rsw
        if w > w_max:
            w = w_max
            p_rsw = w_max / 0.94
            e_rsw = p_rsw * e_max
            e_diff = 0.06 * (1.0 - p_rsw) * e_max
        if e_max < 0.0:
            e_diff = 0.0
            e_rsw = 0.0
            w = w_max

        e_skin = e_rsw + e_diff
        met_shivering = 19.4 * colds * c_cold
        m = rm + met_shivering
        alfa = 0.0417737 + 0.7451833 / (m_bl + 0.585417)

        points.append(
            GaggeReferencePoint(
                minute=minute,
                core_temperature_c=t_core,
                skin_temperature_c=t_skin,
                skin_evaporation_w_m2=e_skin,
                sensible_heat_loss_w_m2=q_sensible,
                skin_blood_flow_kg_h_m2=m_bl,
                skin_wettedness=w,
            )
        )

    return GaggeReferenceResult(
        points=points,
        respiratory_heat_loss_w_m2=q_res + c_res,
        maximum_skin_wettedness=w_max,
    )
```

### File: `backend/app/services/global_batch_diurnal.py`
```python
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

```

### File: `backend/app/services/global_batch_export.py`
```python
import csv
import io
import json
import zipfile
from typing import Any

from app.models.global_batch import (
    GlobalBatchJob,
    GlobalCityResult,
)
from app.schemas.environment import LEGACY_PRESET, preset_assumptions
from app.services.heat_stress import MONTHLY_FIELDS, SAMPLE_FIELDS

HEAT_STRESS_SUMMARY_FIELDS: tuple[str, ...] = (
    "skin_threshold_c",
    "core_threshold_c",
    "control_skin_excess_degree_hours",
    "rc_skin_excess_degree_hours",
    "skin_excess_degree_hours_avoided",
    "skin_excess_reduction_percent",
    "control_core_excess_degree_hours",
    "rc_core_excess_degree_hours",
    "core_excess_degree_hours_avoided",
    "control_core_exceedance_days",
    "rc_core_exceedance_days",
)

TWO_SIDED_COMFORT_SUMMARY_FIELDS: tuple[str, ...] = (
    "net_comfort_benefit_degree_hours",
    "overcooling_degree_hours",
    "overcooling_weighted_days",
    "annual_mean_heat_load_reduction_w_m2",
    "control_mean_sweat_loss_g",
    "rc_mean_sweat_loss_g",
)


def get_attribute(
    obj: Any,
    name: str,
    default: Any = None,
) -> Any:
    return getattr(
        obj,
        name,
        default,
    )


def heat_stress_of(result: Any) -> dict[str, Any]:
    analytics = get_attribute(result, "analytics_json", {}) or {}
    if not isinstance(analytics, dict):
        return {}
    return analytics.get("heat_stress") or {}


def two_sided_comfort_of(result: Any) -> dict[str, Any]:
    direct = get_attribute(result, "two_sided_comfort", None)
    if isinstance(direct, dict):
        return direct
    if direct is not None and hasattr(direct, "model_dump"):
        return direct.model_dump()
    analytics = get_attribute(result, "analytics_json", {}) or {}
    if not isinstance(analytics, dict):
        return {}
    return analytics.get("two_sided_comfort") or {}


def uv_exposure_of(result: Any) -> dict[str, Any]:
    direct = get_attribute(result, "uv_exposure", None)
    if isinstance(direct, dict):
        return direct
    analytics = get_attribute(result, "analytics_json", {}) or {}
    if not isinstance(analytics, dict):
        return {}
    return analytics.get("uv_exposure") or {}


def analytics_metric_of(result: Any, name: str) -> Any:
    direct = get_attribute(result, name, None)
    if direct is not None:
        return direct
    analytics = get_attribute(result, "analytics_json", {}) or {}
    if isinstance(analytics, dict):
        return analytics.get(name)
    return None


def get_heatwave_events(
    result: GlobalCityResult,
) -> list[dict[str, Any]]:
    analytics = get_attribute(
        result,
        "analytics_json",
        {},
    ) or {}

    if not isinstance(analytics, dict):
        return []

    events = analytics.get(
        "heatwave_events",
        [],
    )

    if not isinstance(events, list):
        return []

    return [
        event
        for event in events
        if isinstance(event, dict)
    ]


def build_geojson_properties(
    result: GlobalCityResult,
) -> dict[str, Any]:
    return {
        "city_id": get_attribute(
            result,
            "city_id",
        ),
        "city_name": get_attribute(
            result,
            "city_name",
        ),
        "country": get_attribute(
            result,
            "country",
        ),
        "status": get_attribute(
            result,
            "status",
        ),
        "climate_adaptation_rate_percent": (
            get_attribute(
                result,
                "climate_adaptation_rate_percent",
            )
        ),
        "exposure_coverage_percent": (
            get_attribute(
                result,
                "exposure_coverage_percent",
            )
        ),
        "annual_average_skin_improvement_c": (
            get_attribute(
                result,
                "annual_average_skin_improvement_c",
            )
        ),
        "annual_average_core_improvement_c": (
            get_attribute(
                result,
                "annual_average_core_improvement_c",
            )
        ),
        "annual_average_set_improvement_c": analytics_metric_of(
            result,
            "annual_average_set_improvement_c",
        ),
        "maximum_skin_improvement_c": (
            get_attribute(
                result,
                "maximum_skin_improvement_c",
            )
        ),
        "effective_cooling_hours": (
            get_attribute(
                result,
                "effective_cooling_hours",
            )
        ),
        "sampled_day_count": get_attribute(
            result,
            "sampled_day_count",
            0,
        ),
        "eligible_sample_count": get_attribute(
            result,
            "eligible_sample_count",
            0,
        ),
        "evaluated_weighted_days": get_attribute(
            result,
            "evaluated_weighted_days",
            0,
        ),
        "beneficial_weighted_days": get_attribute(
            result,
            "beneficial_weighted_days",
            0,
        ),
        "skin_improvement_p50_c": get_attribute(
            result,
            "skin_improvement_p50_c",
        ),
        "skin_improvement_p90_c": get_attribute(
            result,
            "skin_improvement_p90_c",
        ),
        "skin_improvement_p95_c": get_attribute(
            result,
            "skin_improvement_p95_c",
        ),
        "core_improvement_p50_c": get_attribute(
            result,
            "core_improvement_p50_c",
        ),
        "core_improvement_p90_c": get_attribute(
            result,
            "core_improvement_p90_c",
        ),
        "core_improvement_p95_c": get_attribute(
            result,
            "core_improvement_p95_c",
        ),
        "heatwave_event_count": get_attribute(
            result,
            "heatwave_event_count",
            0,
        ),
        "longest_heatwave_days": get_attribute(
            result,
            "longest_heatwave_days",
            0,
        ),
        "skin_excess_degree_hours_avoided": heat_stress_of(result).get(
            "skin_excess_degree_hours_avoided"
        ),
        "skin_excess_reduction_percent": heat_stress_of(result).get(
            "skin_excess_reduction_percent"
        ),
        "net_comfort_benefit_degree_hours": two_sided_comfort_of(result).get(
            "net_comfort_benefit_degree_hours"
        ),
        "overcooling_degree_hours": two_sided_comfort_of(result).get(
            "overcooling_degree_hours"
        ),
        "overcooling_weighted_days": two_sided_comfort_of(result).get(
            "overcooling_weighted_days"
        ),
        "annual_mean_heat_load_reduction_w_m2": two_sided_comfort_of(result).get(
            "annual_mean_heat_load_reduction_w_m2"
        ),
        "mean_uv_dose_sed": uv_exposure_of(result).get("mean_uv_dose_sed"),
    }


def build_batch_geojson(
    batch: GlobalBatchJob,
) -> dict[str, Any]:
    request = batch.request_json or {}

    analysis_resolution = request.get(
        "analysis_resolution",
        "representative",
    )

    heatwave_analysis_available = (
        request.get(
            "enable_heatwave_analysis",
            True,
        )
        and analysis_resolution == "daily"
        and request.get(
            "daily_stride_days",
            1,
        ) == 1
    )

    features = []

    for result in (
        get_attribute(
            batch,
            "city_results",
            [],
        ) or []
    ):
        if result.status != "completed":
            continue

        features.append(
            {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [
                        result.longitude,
                        result.latitude,
                    ],
                },
                "properties": (
                    build_geojson_properties(
                        result
                    )
                ),
            }
        )

    return {
        "type": "FeatureCollection",
        "metadata": {
            "batch_id": batch.id,
            "status": batch.status,
            "year": request.get("year"),
            "method": (
                "daily_heat_exposure_weighted"
                if analysis_resolution == "daily"
                else (
                    "representative_day_"
                    "heat_exposure_weighted"
                )
            ),
            "analysis_resolution": (
                analysis_resolution
            ),
            "sample_days_per_month": (
                request.get(
                    "sample_days_per_month",
                    1,
                )
            ),
            "daily_stride_days": (
                request.get(
                    "daily_stride_days",
                    1,
                )
            ),
            "execution_profile": (
                request.get(
                    "execution_profile",
                    "auto",
                )
            ),
            "heatwave_analysis_available": (
                heatwave_analysis_available
            ),
            "mean_radiant_temperature_method": stored_environment(request)["mean_radiant_temperature_method"],
            "sky_temperature_method": stored_environment(request)["sky_temperature_method"],
            "environment_assumptions": stored_environment(request),
        },
        "features": features,
    }


def build_city_summary_csv(
    batch: GlobalBatchJob,
) -> str:
    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow(
        [
            "batch_id",
            "city_result_id",
            "city_id",
            "city_name",
            "country",
            "status",
            "stage",
            "progress",
            "latitude",
            "longitude",
            "climate_adaptation_rate_percent",
            "exposure_coverage_percent",
            "annual_average_skin_improvement_c",
            "annual_average_core_improvement_c",
            "annual_average_set_improvement_c",
            "maximum_skin_improvement_c",
            "effective_cooling_hours",
            "sampled_day_count",
            "eligible_sample_count",
            "evaluated_weighted_days",
            "beneficial_weighted_days",
            "skin_improvement_p50_c",
            "skin_improvement_p90_c",
            "skin_improvement_p95_c",
            "core_improvement_p50_c",
            "core_improvement_p90_c",
            "core_improvement_p95_c",
            "heatwave_event_count",
            "longest_heatwave_days",
            "completed_month_count",
            "last_checkpoint_month",
            "resumed_from_checkpoint",
            "last_heartbeat_at",
            "retry_count",
            "started_at",
            "completed_at",
            "error_message",
            *HEAT_STRESS_SUMMARY_FIELDS,
            *TWO_SIDED_COMFORT_SUMMARY_FIELDS,
        ]
    )

    city_results = get_attribute(
        batch,
        "city_results",
        [],
    ) or []

    batch_id = get_attribute(
        batch,
        "id",
    )

    for result in city_results:
        status = get_attribute(
            result,
            "status",
        )

        writer.writerow(
            [
                batch_id,
                get_attribute(
                    result,
                    "id",
                ),
                get_attribute(
                    result,
                    "city_id",
                ),
                get_attribute(
                    result,
                    "city_name",
                ),
                get_attribute(
                    result,
                    "country",
                ),
                status,
                get_attribute(
                    result,
                    "stage",
                    status,
                ),
                get_attribute(
                    result,
                    "progress",
                    (
                        100
                        if status == "completed"
                        else 0
                    ),
                ),
                get_attribute(
                    result,
                    "latitude",
                ),
                get_attribute(
                    result,
                    "longitude",
                ),
                get_attribute(
                    result,
                    (
                        "climate_adaptation_"
                        "rate_percent"
                    ),
                ),
                get_attribute(
                    result,
                    "exposure_coverage_percent",
                ),
                get_attribute(
                    result,
                    (
                        "annual_average_skin_"
                        "improvement_c"
                    ),
                ),
                get_attribute(
                    result,
                    (
                        "annual_average_core_"
                        "improvement_c"
                    ),
                ),
                analytics_metric_of(
                    result,
                    "annual_average_set_improvement_c",
                ),
                get_attribute(
                    result,
                    "maximum_skin_improvement_c",
                ),
                get_attribute(
                    result,
                    "effective_cooling_hours",
                    0,
                ),
                get_attribute(
                    result,
                    "sampled_day_count",
                    0,
                ),
                get_attribute(
                    result,
                    "eligible_sample_count",
                    0,
                ),
                get_attribute(
                    result,
                    "evaluated_weighted_days",
                    0,
                ),
                get_attribute(
                    result,
                    "beneficial_weighted_days",
                    0,
                ),
                get_attribute(
                    result,
                    "skin_improvement_p50_c",
                ),
                get_attribute(
                    result,
                    "skin_improvement_p90_c",
                ),
                get_attribute(
                    result,
                    "skin_improvement_p95_c",
                ),
                get_attribute(
                    result,
                    "core_improvement_p50_c",
                ),
                get_attribute(
                    result,
                    "core_improvement_p90_c",
                ),
                get_attribute(
                    result,
                    "core_improvement_p95_c",
                ),
                get_attribute(
                    result,
                    "heatwave_event_count",
                    0,
                ),
                get_attribute(
                    result,
                    "longest_heatwave_days",
                    0,
                ),
                get_attribute(
                    result,
                    "completed_month_count",
                    0,
                ),
                get_attribute(
                    result,
                    "last_checkpoint_month",
                ),
                get_attribute(
                    result,
                    "resumed_from_checkpoint",
                    False,
                ),
                get_attribute(
                    result,
                    "last_heartbeat_at",
                ),
                get_attribute(
                    result,
                    "retry_count",
                    0,
                ),
                get_attribute(
                    result,
                    "started_at",
                ),
                get_attribute(
                    result,
                    "completed_at",
                ),
                get_attribute(
                    result,
                    "error_message",
                ),
                *[
                    heat_stress_of(result).get(f)
                    for f in HEAT_STRESS_SUMMARY_FIELDS
                ],
                *[
                    two_sided_comfort_of(result).get(f)
                    for f in TWO_SIDED_COMFORT_SUMMARY_FIELDS
                ],
            ]
        )

    return output.getvalue()


def build_monthly_results_csv(
    batch: GlobalBatchJob,
) -> str:
    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow(
        [
            "batch_id",
            "city_id",
            "city_name",
            "country",
            "month",
            "sampled_day_count",
            "eligible_sample_count",
            "total_weighted_days",
            "evaluated_weighted_days",
            "beneficial_weighted_days",
            "exposure_coverage_percent",
            "climate_adaptation_rate_percent",
            "average_skin_improvement_c",
            "average_core_improvement_c",
            "average_set_improvement_c",
            "maximum_skin_improvement_c",
            *MONTHLY_FIELDS,
        ]
    )

    for result in (
        get_attribute(
            batch,
            "city_results",
            [],
        ) or []
    ):
        monthly_results = (
            result.monthly_json or []
        )

        for monthly_result in monthly_results:
            if not isinstance(
                monthly_result,
                dict,
            ):
                continue

            writer.writerow(
                [
                    batch.id,
                    result.city_id,
                    result.city_name,
                    result.country,
                    monthly_result.get(
                        "month"
                    ),
                    monthly_result.get(
                        "sampled_day_count"
                    ),
                    monthly_result.get(
                        "eligible_sample_count"
                    ),
                    monthly_result.get(
                        "total_weighted_days"
                    ),
                    monthly_result.get(
                        "evaluated_weighted_days"
                    ),
                    monthly_result.get(
                        "beneficial_weighted_days"
                    ),
                    monthly_result.get(
                        "exposure_coverage_percent"
                    ),
                    monthly_result.get(
                        (
                            "climate_adaptation_"
                            "rate_percent"
                        )
                    ),
                    monthly_result.get(
                        (
                            "average_skin_"
                            "improvement_c"
                        )
                    ),
                    monthly_result.get(
                        (
                            "average_core_"
                            "improvement_c"
                        )
                    ),
                    monthly_result.get(
                        "average_set_improvement_c"
                    ),
                    monthly_result.get(
                        (
                            "maximum_skin_"
                            "improvement_c"
                        )
                    ),
                    *[
                        monthly_result.get(f)
                        for f in MONTHLY_FIELDS
                    ],
                ]
            )

    return output.getvalue()


def normalize_month_samples(
    monthly_result: dict[str, Any],
) -> list[dict[str, Any]]:
    samples = monthly_result.get(
        "samples",
        [],
    )

    if isinstance(samples, list) and samples:
        return [
            sample
            for sample in samples
            if isinstance(sample, dict)
        ]

    representative_date = (
        monthly_result.get(
            "representative_date_local"
        )
    )

    if not representative_date:
        return []

    return [
        {
            "sample_date_local": (
                representative_date
            ),
            "weight_days": (
                monthly_result.get(
                    "weight_days",
                    1,
                )
            ),
            "mean_air_temperature_c": None,
            "maximum_air_temperature_c": None,
            "mean_solar_radiation_w_m2": None,
            "maximum_solar_radiation_w_m2": None,
            "exposure_eligible": True,
            "beneficial": (
                monthly_result.get(
                    "beneficial"
                )
            ),
            "average_skin_improvement_c": (
                monthly_result.get(
                    (
                        "average_skin_"
                        "improvement_c"
                    )
                )
            ),
            "final_skin_improvement_c": (
                monthly_result.get(
                    (
                        "final_skin_"
                        "improvement_c"
                    )
                )
            ),
            "average_core_improvement_c": (
                monthly_result.get(
                    (
                        "average_core_"
                        "improvement_c"
                    )
                )
            ),
            "maximum_skin_improvement_c": (
                monthly_result.get(
                    (
                        "maximum_skin_"
                        "improvement_c"
                    )
                )
            ),
            "weather_from_cache": None,
        }
    ]


def build_sample_results_csv(
    batch: GlobalBatchJob,
) -> str:
    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow(
        [
            "batch_id",
            "city_id",
            "city_name",
            "country",
            "month",
            "sample_date_local",
            "weight_days",
            "mean_air_temperature_c",
            "maximum_air_temperature_c",
            "daily_maximum_air_temperature_c",
            "mean_solar_radiation_w_m2",
            "maximum_solar_radiation_w_m2",
            "exposure_eligible",
            "beneficial",
            "average_skin_improvement_c",
            "final_skin_improvement_c",
            "average_core_improvement_c",
            "average_set_improvement_c",
            "maximum_skin_improvement_c",
            "mean_sky_temperature_c",
            "mean_surround_temperature_c",
            "weather_from_cache",
            *SAMPLE_FIELDS,
        ]
    )

    for result in (
        get_attribute(
            batch,
            "city_results",
            [],
        ) or []
    ):
        monthly_results = (
            result.monthly_json or []
        )

        for monthly_result in monthly_results:
            if not isinstance(
                monthly_result,
                dict,
            ):
                continue

            month = monthly_result.get(
                "month"
            )

            samples = normalize_month_samples(
                monthly_result
            )

            for sample in samples:
                writer.writerow(
                    [
                        batch.id,
                        result.city_id,
                        result.city_name,
                        result.country,
                        month,
                        sample.get(
                            "sample_date_local"
                        ),
                        sample.get(
                            "weight_days"
                        ),
                        sample.get(
                            "mean_air_temperature_c"
                        ),
                        sample.get(
                            (
                                "maximum_air_temperature_c"
                            )
                        ),
                        sample.get(
                            "daily_maximum_air_temperature_c"
                        ),
                        sample.get(
                            (
                                "mean_solar_"
                                "radiation_w_m2"
                            )
                        ),
                        sample.get(
                            (
                                "maximum_solar_"
                                "radiation_w_m2"
                            )
                        ),
                        sample.get(
                            "exposure_eligible"
                        ),
                        sample.get(
                            "beneficial"
                        ),
                        sample.get(
                            (
                                "average_skin_"
                                "improvement_c"
                            )
                        ),
                        sample.get(
                            (
                                "final_skin_"
                                "improvement_c"
                            )
                        ),
                        sample.get(
                            (
                                "average_core_"
                                "improvement_c"
                            )
                        ),
                        sample.get(
                            "average_set_improvement_c"
                        ),
                        sample.get(
                            (
                                "maximum_skin_"
                                "improvement_c"
                            )
                        ),
                        # Stage 12
                        sample.get("mean_sky_temperature_c"),
                        sample.get("mean_surround_temperature_c"),
                        sample.get("weather_from_cache"),
                        *[
                            sample.get(f)
                            for f in SAMPLE_FIELDS
                        ],
                    ]
                )

    return output.getvalue()


def build_heatwave_events_csv(
    batch: GlobalBatchJob,
) -> str:
    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow(
        [
            "batch_id",
            "city_id",
            "city_name",
            "country",
            "event_number",
            "start_date_local",
            "end_date_local",
            "duration_days",
            "mean_maximum_air_temperature_c",
            "peak_air_temperature_c",
            "mean_skin_improvement_c",
            "p90_skin_improvement_c",
            "beneficial_day_count",
        ]
    )

    for result in (
        get_attribute(
            batch,
            "city_results",
            [],
        ) or []
    ):
        events = get_heatwave_events(
            result
        )

        for event_number, event in enumerate(
            events,
            start=1,
        ):
            writer.writerow(
                [
                    batch.id,
                    result.city_id,
                    result.city_name,
                    result.country,
                    event_number,
                    event.get(
                        "start_date_local"
                    ),
                    event.get(
                        "end_date_local"
                    ),
                    event.get(
                        "duration_days"
                    ),
                    event.get(
                        (
                            "mean_maximum_air_"
                            "temperature_c"
                        )
                    ),
                    event.get(
                        "peak_air_temperature_c"
                    ),
                    event.get(
                        (
                            "mean_skin_"
                            "improvement_c"
                        )
                    ),
                    event.get(
                        (
                            "p90_skin_"
                            "improvement_c"
                        )
                    ),
                    event.get(
                        "beneficial_day_count"
                    ),
                ]
            )

    return output.getvalue()


def build_city_result_json(
    result: GlobalCityResult,
) -> dict[str, Any]:
    analytics = get_attribute(
        result,
        "analytics_json",
        {},
    ) or {}

    if not isinstance(analytics, dict):
        analytics = {}

    status = get_attribute(
        result,
        "status",
    )

    return {
        "id": get_attribute(
            result,
            "id",
        ),
        "batch_id": get_attribute(
            result,
            "batch_id",
        ),
        "celery_task_id": get_attribute(
            result,
            "celery_task_id",
        ),
        "city_id": get_attribute(
            result,
            "city_id",
        ),
        "city_name": get_attribute(
            result,
            "city_name",
        ),
        "country": get_attribute(
            result,
            "country",
        ),
        "latitude": get_attribute(
            result,
            "latitude",
        ),
        "longitude": get_attribute(
            result,
            "longitude",
        ),
        "status": status,
        "stage": get_attribute(
            result,
            "stage",
            status,
        ),
        "progress": get_attribute(
            result,
            "progress",
            100 if status == "completed" else 0,
        ),
        "climate_adaptation_rate_percent": (
            get_attribute(
                result,
                "climate_adaptation_rate_percent",
            )
        ),
        "exposure_coverage_percent": (
            get_attribute(
                result,
                "exposure_coverage_percent",
            )
        ),
        "annual_average_skin_improvement_c": (
            get_attribute(
                result,
                "annual_average_skin_improvement_c",
            )
        ),
        "annual_average_core_improvement_c": (
            get_attribute(
                result,
                "annual_average_core_improvement_c",
            )
        ),
        "annual_average_set_improvement_c": analytics_metric_of(
            result,
            "annual_average_set_improvement_c",
        ),
        "maximum_skin_improvement_c": (
            get_attribute(
                result,
                "maximum_skin_improvement_c",
            )
        ),
        "effective_cooling_hours": get_attribute(
            result,
            "effective_cooling_hours",
            0,
        ),
        "sampled_day_count": get_attribute(
            result,
            "sampled_day_count",
            0,
        ),
        "eligible_sample_count": get_attribute(
            result,
            "eligible_sample_count",
            0,
        ),
        "evaluated_weighted_days": get_attribute(
            result,
            "evaluated_weighted_days",
            0,
        ),
        "beneficial_weighted_days": get_attribute(
            result,
            "beneficial_weighted_days",
            0,
        ),
        "completed_month_count": get_attribute(
            result,
            "completed_month_count",
            0,
        ),
        "last_checkpoint_month": get_attribute(
            result,
            "last_checkpoint_month",
        ),
        "resumed_from_checkpoint": get_attribute(
            result,
            "resumed_from_checkpoint",
            False,
        ),
        "last_heartbeat_at": get_attribute(
            result,
            "last_heartbeat_at",
        ),
        "skin_improvement_percentiles_c": {
            "p50": get_attribute(
                result,
                "skin_improvement_p50_c",
            ),
            "p90": get_attribute(
                result,
                "skin_improvement_p90_c",
            ),
            "p95": get_attribute(
                result,
                "skin_improvement_p95_c",
            ),
        },
        "core_improvement_percentiles_c": {
            "p50": get_attribute(
                result,
                "core_improvement_p50_c",
            ),
            "p90": get_attribute(
                result,
                "core_improvement_p90_c",
            ),
            "p95": get_attribute(
                result,
                "core_improvement_p95_c",
            ),
        },
        "set_improvement_percentiles_c": {
            "p50": analytics_metric_of(result, "set_improvement_p50_c"),
            "p90": analytics_metric_of(result, "set_improvement_p90_c"),
            "p95": analytics_metric_of(result, "set_improvement_p95_c"),
        },
        "heatwave_event_count": get_attribute(
            result,
            "heatwave_event_count",
            0,
        ),
        "longest_heatwave_days": get_attribute(
            result,
            "longest_heatwave_days",
            0,
        ),
        "heatwave_analysis_available": (
            analytics.get(
                "heatwave_analysis_available",
                False,
            )
        ),
        "heatwave_events": get_heatwave_events(
            result
        ),
        "retry_count": get_attribute(
            result,
            "retry_count",
            0,
        ),
        "monthly_results": get_attribute(
            result,
            "monthly_json",
            [],
        ) or [],
        "data_quality": analytics.get("data_quality", {}),
        "metric_definitions": analytics.get("metric_definitions", {}),
        "heatwave_unavailable_reason": analytics.get("heatwave_unavailable_reason"),
        "lease_owner": get_attribute(result, "lease_owner"),
        "lease_expires_at": get_attribute(result, "lease_expires_at"),
        "error_message": get_attribute(
            result,
            "error_message",
        ),
        "started_at": get_attribute(
            result,
            "started_at",
        ),
        "completed_at": get_attribute(
            result,
            "completed_at",
        ),
        "heat_stress": heat_stress_of(result) or None,
        "two_sided_comfort": two_sided_comfort_of(result) or None,
        "net_comfort_benefit_degree_hours": two_sided_comfort_of(result).get(
            "net_comfort_benefit_degree_hours"
        ),
        "overcooling_degree_hours": two_sided_comfort_of(result).get(
            "overcooling_degree_hours"
        ),
        "overcooling_weighted_days": two_sided_comfort_of(result).get(
            "overcooling_weighted_days"
        ),
    }


def build_batch_json(
    batch: GlobalBatchJob,
) -> dict[str, Any]:
    city_results = get_attribute(
        batch,
        "city_results",
        [],
    ) or []

    status = get_attribute(
        batch,
        "status",
    )

    return {
        "id": getattr(
            batch,
            "id",
            None,
        ),
        "celery_group_id": getattr(
            batch,
            "celery_group_id",
            None,
        ),
        "status": status,
        "stage": getattr(
            batch,
            "stage",
            status,
        ),
        "progress": getattr(
            batch,
            "progress",
            100 if status == "completed" else 0,
        ),
        "total_city_count": getattr(
            batch,
            "total_city_count",
            len(city_results),
        ),
        "completed_city_count": getattr(
            batch,
            "completed_city_count",
            sum(
                1
                for result in city_results
                if getattr(
                    result,
                    "status",
                    None,
                ) == "completed"
            ),
        ),
        "failed_city_count": getattr(
            batch,
            "failed_city_count",
            sum(
                1
                for result in city_results
                if getattr(
                    result,
                    "status",
                    None,
                ) == "failed"
            ),
        ),
        "cancelled_city_count": getattr(
            batch,
            "cancelled_city_count",
            sum(
                1
                for result in city_results
                if getattr(
                    result,
                    "status",
                    None,
                ) == "cancelled"
            ),
        ),
        "request": get_attribute(
            batch,
            "request_json",
            {},
        ) or {},
        "summary": get_attribute(
            batch,
            "summary_json",
            {},
        ) or {},
        "error_message": getattr(
            batch,
            "error_message",
            None,
        ),
        "created_at": getattr(
            batch,
            "created_at",
            None,
        ),
        "updated_at": getattr(
            batch,
            "updated_at",
            None,
        ),
        "started_at": getattr(
            batch,
            "started_at",
            None,
        ),
        "completed_at": getattr(
            batch,
            "completed_at",
            None,
        ),
        "city_results": [
            build_city_result_json(result)
            for result in city_results
        ],
    }


def build_readme_text(
    batch: GlobalBatchJob,
) -> str:
    request = batch.request_json or {}

    return "\n".join(
        [
            "Global Climate Adaptation Analysis Export",
            "=========================================",
            "",
            f"Batch ID: {batch.id}",
            f"Status: {batch.status}",
            (
                "Analysis resolution: "
                f"{request.get('analysis_resolution', 'representative')}"
            ),
            (
                "Execution profile: "
                f"{request.get('execution_profile', 'auto')}"
            ),
            (
                "Environment: "
                f"{stored_environment(request)['mean_radiant_temperature_method']} / "
                f"{stored_environment(request)['sky_temperature_method']}"
            ),
            "",
            "Files",
            "-----",
            "",
            "city-summary.csv",
            (
                "One row per city containing annual, "
                "checkpoint, percentile, and heatwave "
                "summary metrics."
            ),
            "",
            "monthly-results.csv",
            (
                "One row per city and month containing "
                "weighted monthly adaptation metrics."
            ),
            "",
            "sample-results.csv",
            (
                "One row per sampled day containing "
                "weather exposure and thermal "
                "improvement metrics."
            ),
            "",
            "heatwave-events.csv",
            (
                "One row per detected heatwave event. "
                "This file may contain only its header "
                "when heatwave analysis is unavailable "
                "or no event was detected."
            ),
            "",
            "results.geojson",
            (
                "Completed city results represented as "
                "GeoJSON point features."
            ),
            "",
            "results.json",
            (
                "Complete batch request, summary, city "
                "analytics, monthly results, and "
                "heatwave events."
            ),
            "",
        ]
    )


def build_batch_export_zip(
    batch: GlobalBatchJob,
) -> bytes:
    memory_file = io.BytesIO()

    batch_json = build_batch_json(
        batch
    )

    with zipfile.ZipFile(
        memory_file,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
    ) as archive:
        archive.writestr(
            "README.txt",
            build_readme_text(batch),
        )

        archive.writestr(
            "city-summary.csv",
            build_city_summary_csv(batch),
        )

        archive.writestr(
            "monthly-results.csv",
            build_monthly_results_csv(batch),
        )

        archive.writestr(
            "sample-results.csv",
            build_sample_results_csv(batch),
        )

        archive.writestr(
            "heatwave-events.csv",
            build_heatwave_events_csv(batch),
        )

        archive.writestr(
            "results.geojson",
            json.dumps(
                build_batch_geojson(batch),
                ensure_ascii=False,
                indent=2,
                default=str,
            ),
        )

        archive.writestr(
            "results.json",
            json.dumps(
                batch_json,
                ensure_ascii=False,
                indent=2,
                default=str,
            ),
        )

    return memory_file.getvalue()


def stored_environment(request: dict[str, Any]) -> dict[str, Any]:
    """Environment assumptions a batch ran with (ADR 0009: missing -> legacy_stage1)."""
    stored = request.get("environment_assumptions")
    if stored:
        return stored
    return preset_assumptions(LEGACY_PRESET).model_dump(mode="json")
```

### File: `backend/app/services/global_batch_series.py`
```python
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

```

### File: `backend/app/services/global_batch_service.py`
```python
from datetime import datetime, timezone

from sqlalchemy import (
    func,
    select,
)
from sqlalchemy.orm import Session
from app.core.time import utc_now
from app.models.global_batch import GlobalBatchJob, GlobalCityCheckpoint, GlobalCityResult

from app.schemas.global_batch import (
    CityCheckpointListResponse,
    CityCheckpointResponse,
    GlobalBatchDetail,
    GlobalBatchProgressEvent,
    GlobalBatchResponse,
    GlobalCityProgress,
    GlobalCityResultResponse,
    GlobalBatchCreate,
    LeaseState,
)
from app.services.checkpoints import CheckpointProvenance, load_resume_state
from app.services.leases import db_now, derive_lease_state  # noqa: F401 (re-exported)
from app.services.job_state import derive_batch_status
from app.services.stored_requests import load_stored_request
from collections import defaultdict
import hashlib
import json

TERMINAL_CITY_STATUSES = {
    "completed",
    "failed",
    "cancelled",
}

def load_checkpoint_months(session: Session, batch_id: str) -> dict[str, list[int]]:
    """city_result_id -> sorted months with a durable checkpoint. Months only;
    payloads are never loaded here."""
    rows = session.execute(
        select(GlobalCityCheckpoint.city_result_id, GlobalCityCheckpoint.month)
        .join(GlobalCityResult, GlobalCityResult.id == GlobalCityCheckpoint.city_result_id)
        .where(GlobalCityResult.batch_id == batch_id)
        .order_by(GlobalCityCheckpoint.month)
    ).all()
    months: dict[str, list[int]] = defaultdict(list)
    for city_result_id, month in rows:
        months[city_result_id].append(month)
    return dict(months)

def city_result_to_response(
    result: GlobalCityResult,
    *,
    checkpoint_months: list[int] | None = None,
    now: datetime | None = None,
) -> GlobalCityResultResponse:
    analytics = result.analytics_json or {}
    return GlobalCityResultResponse(
        id=result.id,
        batch_id=result.batch_id,
        celery_task_id=result.celery_task_id,
        city_id=result.city_id,
        city_name=result.city_name,
        country=result.country,
        latitude=result.latitude,
        longitude=result.longitude,
        status=result.status,
        stage=result.stage,
        progress=result.progress,
        climate_adaptation_rate_percent=(
            result.climate_adaptation_rate_percent
        ),
        exposure_coverage_percent=(
            result.exposure_coverage_percent
        ),
        annual_average_skin_improvement_c=(
            result.annual_average_skin_improvement_c
        ),
        annual_average_core_improvement_c=(
            result.annual_average_core_improvement_c
        ),
        annual_average_set_improvement_c=analytics.get(
            "annual_average_set_improvement_c"
        ),
        maximum_skin_improvement_c=(
            result.maximum_skin_improvement_c
        ),
        effective_cooling_hours=(
            result.effective_cooling_hours
        ),
        sampled_day_count=result.sampled_day_count,
        eligible_sample_count=(
            result.eligible_sample_count
        ),
        evaluated_weighted_days=(
            result.evaluated_weighted_days
        ),
        beneficial_weighted_days=(
            result.beneficial_weighted_days
        ),
        completed_month_count=(
            result.completed_month_count
        ),
        last_checkpoint_month=(
            result.last_checkpoint_month
        ),
        resumed_from_checkpoint=(
            result.resumed_from_checkpoint
        ),
        last_heartbeat_at=(
            result.last_heartbeat_at
        ),
        skin_improvement_p50_c=(
            result.skin_improvement_p50_c
        ),
        skin_improvement_p90_c=(
            result.skin_improvement_p90_c
        ),
        skin_improvement_p95_c=(
            result.skin_improvement_p95_c
        ),
        core_improvement_p50_c=(
            result.core_improvement_p50_c
        ),
        core_improvement_p90_c=(
            result.core_improvement_p90_c
        ),
        core_improvement_p95_c=(
            result.core_improvement_p95_c
        ),
        set_improvement_p50_c=analytics.get("set_improvement_p50_c"),
        set_improvement_p90_c=analytics.get("set_improvement_p90_c"),
        set_improvement_p95_c=analytics.get("set_improvement_p95_c"),
        heatwave_event_count=(
            result.heatwave_event_count
        ),
        longest_heatwave_days=(
            result.longest_heatwave_days
        ),
        heatwave_events=(
            (
                result.analytics_json or {}
            ).get(
                "heatwave_events"
            )
        ),
        retry_count=result.retry_count,
        monthly_results=result.monthly_json,
        error_message=result.error_message,
        started_at=result.started_at,
        completed_at=result.completed_at,
        data_quality=analytics.get("data_quality"),
        metric_definitions=analytics.get("metric_definitions"),
        heatwave_analysis_available=analytics.get("heatwave_analysis_available"),
        heatwave_unavailable_reason=analytics.get("heatwave_unavailable_reason"),
        heatwave_temperature_basis=analytics.get("heatwave_temperature_basis"),
        # Stage 8
        lease_owner=getattr(result, "lease_owner", None),
        lease_expires_at=getattr(result, "lease_expires_at", None),
        lease_state=derive_lease_state(
            getattr(result, "lease_owner", None),
            getattr(result, "lease_expires_at", None),
            now,
        ),
        checkpoint_months=list(checkpoint_months or []),
        heat_stress=analytics.get("heat_stress"),
        two_sided_comfort=analytics.get("two_sided_comfort"),
        net_comfort_benefit_degree_hours=(
            (analytics.get("two_sided_comfort") or {}).get("net_comfort_benefit_degree_hours")
        ),
        overcooling_degree_hours=(
            (analytics.get("two_sided_comfort") or {}).get("overcooling_degree_hours")
        ),
        overcooling_weighted_days=(
            (analytics.get("two_sided_comfort") or {}).get("overcooling_weighted_days")
        ),
        annual_mean_heat_load_reduction_w_m2=(
            (analytics.get("two_sided_comfort") or {}).get("annual_mean_heat_load_reduction_w_m2")
        ),
        uv_exposure=analytics.get("uv_exposure"),
        mean_uv_dose_sed=(analytics.get("uv_exposure") or {}).get("mean_uv_dose_sed"),
    )


def batch_to_response(batch: GlobalBatchJob) -> GlobalBatchResponse:
    return GlobalBatchResponse(
        id=batch.id,
        celery_group_id=batch.celery_group_id,
        status=batch.status,
        stage=batch.stage,
        progress=batch.progress,
        total_city_count=batch.total_city_count,
        completed_city_count=(
            batch.completed_city_count
        ),
        failed_city_count=batch.failed_city_count,
        cancelled_city_count=(
            batch.cancelled_city_count
        ),
        summary=batch.summary_json,
        error_message=batch.error_message,
        created_at=batch.created_at,
        updated_at=batch.updated_at,
        started_at=batch.started_at,
        completed_at=batch.completed_at,
        control_material_version_id=getattr(batch, "control_material_version_id", None),
        rc_material_version_id=getattr(batch, "rc_material_version_id", None),
        # Stage 8
        attempt=getattr(batch, "attempt", 0) or 0,
        lease_owner=getattr(batch, "lease_owner", None),
        lease_expires_at=getattr(batch, "lease_expires_at", None),
        last_heartbeat_at=getattr(batch, "last_heartbeat_at", None),
        cancel_requested_at=getattr(batch, "cancel_requested_at", None),
        series_id=(getattr(batch, "request_json", None) or {}).get("series_id"),
        diurnal_group_id=(getattr(batch, "request_json", None) or {}).get("diurnal_group_id"),
    )


def batch_to_detail(
    batch: GlobalBatchJob,
    *,
    checkpoint_months: dict[str, list[int]] | None = None,
    now: datetime | None = None,
) -> GlobalBatchDetail:
    now = now or utc_now()
    months = checkpoint_months or {}
    return GlobalBatchDetail(
        **batch_to_response(batch).model_dump(),
        request=load_stored_request(GlobalBatchCreate, batch.request_json),
        city_results=[
            city_result_to_response(item, checkpoint_months=months.get(item.id), now=now)
            for item in batch.city_results
        ],
    )

def batch_progress_event(
    batch: GlobalBatchJob,
    checkpoint_months: dict[str, list[int]] | None = None,
    now: datetime | None = None,
) -> GlobalBatchProgressEvent:
    now = now or utc_now()
    months = checkpoint_months or {}
    return GlobalBatchProgressEvent(
        batch=batch_to_response(batch),
        cities=[
            GlobalCityProgress(
                id=item.id,
                city_id=item.city_id,
                status=item.status,
                stage=item.stage,
                progress=item.progress,
                retry_count=item.retry_count,
                completed_month_count=item.completed_month_count,
                last_checkpoint_month=item.last_checkpoint_month,
                last_heartbeat_at=item.last_heartbeat_at,
                lease_owner=getattr(item, "lease_owner", None),
                lease_expires_at=getattr(item, "lease_expires_at", None),
                lease_state=derive_lease_state(
                    getattr(item, "lease_owner", None),
                    getattr(item, "lease_expires_at", None),
                    now,
                ),
                checkpoint_months=list(months.get(item.id, [])),
                error_message=item.error_message,
            )
            for item in batch.city_results
        ],
    )

def _payload_sha256(payload: dict) -> str:
    serialized = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def city_checkpoints_to_response(
    session: Session, *, batch: GlobalBatchJob, city_result: GlobalCityResult,
) -> CityCheckpointListResponse:
    request = load_stored_request(GlobalBatchCreate, batch.request_json)
    provenance = CheckpointProvenance.for_request(request)

    rows = session.scalars(
        select(GlobalCityCheckpoint)
        .where(GlobalCityCheckpoint.city_result_id == city_result.id)
        .order_by(GlobalCityCheckpoint.month)
    ).all()

    resume = load_resume_state(
        session,
        city_result.id,
        start_month=request.start_month,
        end_month=request.end_month,
        provenance=provenance,
    )

    return CityCheckpointListResponse(
        batch_id=batch.id,
        city_result_id=city_result.id,
        city_id=city_result.city_id,
        start_month=request.start_month,
        end_month=request.end_month,
        resume_from_month=resume.next_month,
        items=[
            CityCheckpointResponse(
                id=row.id,
                month=row.month,
                attempt=row.attempt,
                created_at=row.created_at,
                payload_sha256=_payload_sha256(row.payload_json),
                sampled_day_count=int((row.payload_json or {}).get("sampled_day_count", 0)),
                skipped_sample_count=len((row.payload_json or {}).get("skipped_samples", [])),
                model_version=row.model_version,
                parameter_fingerprint=row.parameter_fingerprint,
                provenance_matches_batch=provenance.mismatch_reason(row) is None,
                mismatch_reason=provenance.mismatch_reason(row),
            )
            for row in rows
        ],
    )
    
    
def refresh_batch_status(
    session: Session,
    batch_id: str,
) -> None:
    batch = session.scalar(
        select(GlobalBatchJob)
        .where(GlobalBatchJob.id == batch_id)
        .with_for_update()
    )

    if batch is None:
        return

    status_counts = dict(
        session.execute(
            select(
                GlobalCityResult.status,
                func.count(GlobalCityResult.id),
            )
            .where(
                GlobalCityResult.batch_id == batch_id
            )
            .group_by(GlobalCityResult.status)
        ).all()
    )

    completed = status_counts.get(
        "completed",
        0,
    )
    failed = status_counts.get(
        "failed",
        0,
    )
    cancelled = status_counts.get(
        "cancelled",
        0,
    )
    running = status_counts.get(
        "running",
        0,
    )

    processed = (
        completed
        + failed
        + cancelled
    )

    batch.completed_city_count = completed
    batch.failed_city_count = failed
    batch.cancelled_city_count = cancelled

    if batch.total_city_count > 0:
        batch.progress = round(
            processed
            / batch.total_city_count
            * 100
        )

    if running > 0 and batch.status == "queued":
        batch.status = "running"
        batch.stage = "analyzing_cities"
        batch.started_at = datetime.now(
            timezone.utc
        )

    target = derive_batch_status(
        status_counts,
        batch.total_city_count,
        cancel_requested=batch.cancel_requested_at is not None,
    )
    if target is None:
        session.commit()
        return

    batch.progress = 100
    batch.completed_at = datetime.now(
        timezone.utc
    )
    batch.status = target.value
    batch.stage = target.value

    completed_results = session.scalars(
        select(GlobalCityResult).where(
            GlobalCityResult.batch_id == batch_id,
            GlobalCityResult.status == "completed",
        )
    ).all()

    if completed_results:
        rates = [
            item.climate_adaptation_rate_percent
            for item in completed_results
            if (
                item.climate_adaptation_rate_percent
                is not None
            )
        ]

        skin_values = [
            item.annual_average_skin_improvement_c
            for item in completed_results
            if (
                item.annual_average_skin_improvement_c
                is not None
            )
        ]

        coverage_values = [
            item.exposure_coverage_percent
            for item in completed_results
            if item.exposure_coverage_percent is not None
        ]
        
        avoided = [
            ((item.analytics_json or {}).get("heat_stress") or {}).get("skin_excess_degree_hours_avoided")
            for item in completed_results
        ]
        avoided = [v for v in avoided if v is not None]

        set_values = [
            (item.analytics_json or {}).get("annual_average_set_improvement_c")
            for item in completed_results
        ]
        set_values = [v for v in set_values if v is not None]
        
        batch.summary_json = {
            "completed_city_count": len(
                completed_results
            ),
            "mean_climate_adaptation_rate_percent": (
                round(
                    sum(rates) / len(rates),
                    4,
                )
                if rates
                else None
            ),
            "mean_exposure_coverage_percent": (
                round(
                    sum(coverage_values)
                    / len(coverage_values),
                    4,
                )
                if coverage_values
                else None
            ),
            "mean_annual_skin_improvement_c": (
                round(
                    sum(skin_values)
                    / len(skin_values),
                    4,
                )
                if skin_values
                else None
            ),
            "mean_annual_set_improvement_c": (
                round(sum(set_values) / len(set_values), 4)
                if set_values
                else None
            ),
            "mean_skin_excess_degree_hours_avoided": (
                round(sum(avoided) / len(avoided), 4) if avoided else None
            ),
        }

    session.commit()

def reconcile_batch(db: Session, batch_id: str) -> None:
    """Kept for callers; refresh_batch_status is the single implementation."""
    refresh_batch_status(db, batch_id)
```

### File: `backend/app/services/ground_surface.py`
```python
"""Sky emissivity with cloud and steady ground surface temperature (ADR 0008).

Ground balance per unit horizontal area (positive terms leave the surface):

    (1 - rho_g) GHI + eps_g sigma T_sky^4
        = eps_g sigma T_g^4 + h_g (T_g - T_a) + K (T_g - T_soil)

f(T_g) = left - right is strictly decreasing and concave, so Newton from any
start converges monotonically after the first step.
"""

from __future__ import annotations

import math

import numpy as np

from app.services.model_parameters import get_parameter_value as _param
from app.services.psychrometrics import vapor_pressure_kpa


SIGMA = _param("stefan_boltzmann_constant")
BRUTSAERT_COEFFICIENT = _param("brutsaert_coefficient")
BRUTSAERT_EXPONENT = _param("brutsaert_exponent")
GROUND_H0 = _param("ground_convection_still_air_coefficient")
GROUND_H1 = _param("ground_convection_wind_coefficient")

KELVIN_OFFSET = 273.15

# Numerical (not physical) settings.
MINIMUM_VAPOR_PRESSURE_HPA = 0.1
NEWTON_TOLERANCE_K = 1e-6
NEWTON_MAX_ITERATIONS = 50


def brutsaert_cloud_sky_emissivity(
    air_temperature_c: float,
    relative_humidity_percent: float,
    cloud_cover_percent: float,
) -> float:
    air_k = air_temperature_c + KELVIN_OFFSET
    e_hpa = max(
        MINIMUM_VAPOR_PRESSURE_HPA,
        vapor_pressure_kpa(air_temperature_c, relative_humidity_percent) * 10.0,
    )
    clear = min(1.0, BRUTSAERT_COEFFICIENT * (e_hpa / air_k) ** BRUTSAERT_EXPONENT)
    cloud = min(1.0, max(0.0, cloud_cover_percent / 100.0))
    return cloud + (1.0 - cloud) * clear


def brutsaert_cloud_sky_temperature_c(
    air_temperature_c: float,
    relative_humidity_percent: float,
    cloud_cover_percent: float,
) -> float:
    emissivity = brutsaert_cloud_sky_emissivity(
        air_temperature_c, relative_humidity_percent, cloud_cover_percent
    )
    return emissivity ** 0.25 * (air_temperature_c + KELVIN_OFFSET) - KELVIN_OFFSET


def ground_convection_coefficient(wind_speed_m_s: float) -> float:
    return GROUND_H0 + GROUND_H1 * max(0.0, wind_speed_m_s)


def ground_energy_residual(
    ground_c: float,
    *,
    air_c: float,
    sky_c: float,
    ghi_w_m2: float,
    albedo: float,
    wind_speed_m_s: float,
    soil_c: float,
    emissivity: float,
    conductance_w_m2k: float,
) -> float:
    t = ground_c + KELVIN_OFFSET
    gains = (1.0 - albedo) * max(0.0, ghi_w_m2) + emissivity * SIGMA * (sky_c + KELVIN_OFFSET) ** 4
    losses = (
        emissivity * SIGMA * t**4
        + ground_convection_coefficient(wind_speed_m_s) * (ground_c - air_c)
        + conductance_w_m2k * (ground_c - soil_c)
    )
    return gains - losses


def solve_ground_surface_temperature_c(
    *,
    air_c: float,
    sky_c: float,
    ghi_w_m2: float,
    albedo: float,
    wind_speed_m_s: float,
    soil_c: float,
    emissivity: float,
    conductance_w_m2k: float,
) -> float:
    h = ground_convection_coefficient(wind_speed_m_s)
    kwargs = dict(
        air_c=air_c, sky_c=sky_c, ghi_w_m2=ghi_w_m2, albedo=albedo,
        wind_speed_m_s=wind_speed_m_s, soil_c=soil_c,
        emissivity=emissivity, conductance_w_m2k=conductance_w_m2k,
    )

    t = max(air_c, soil_c)
    for _ in range(NEWTON_MAX_ITERATIONS):
        f = ground_energy_residual(t, **kwargs)
        slope = -4.0 * emissivity * SIGMA * (t + KELVIN_OFFSET) ** 3 - h - conductance_w_m2k
        step = f / slope
        t -= step
        if abs(step) < NEWTON_TOLERANCE_K:
            return t

    raise RuntimeError(
        f"Ground surface balance did not converge (T_a = {air_c:.2f} C, GHI = {ghi_w_m2:.0f})"
    )


# Stage 34 (ADR 0034): Deardorff (1978) diurnal force-restore ground thermal inertia.
# Kept outside model_parameters so default parameter_fingerprint stays invariant.
DIURNAL_OMEGA_RAD_S = 2.0 * math.pi / 86400.0
DEFAULT_GROUND_THERMAL_INERTIA_J_M2_K_S05 = 1500.0
FORCE_RESTORE_STEP_SECONDS = 300.0


def integrate_force_restore_ground_series(
    *,
    time_seconds: np.ndarray,
    air_c: np.ndarray,
    sky_c: np.ndarray,
    ghi_w_m2: np.ndarray,
    wind_speed_m_s: np.ndarray,
    soil_c: np.ndarray,
    albedo: float,
    emissivity: float,
    conductance_w_m2k: float,
    thermal_inertia_j_m2_k_s05: float = DEFAULT_GROUND_THERMAL_INERTIA_J_M2_K_S05,
) -> tuple[np.ndarray, np.ndarray]:
    """Pre-integrate Deardorff (1978) diurnal force-restore ground surface temperature T_g(t)."""
    t_arr = np.asarray(time_seconds, dtype=float)
    t_start = float(t_arr[0])
    t_end = float(t_arr[-1])
    fine = np.arange(t_start, t_end, FORCE_RESTORE_STEP_SECONDS, dtype=float)
    if len(fine) == 0 or fine[-1] < t_end:
        fine = np.append(fine, t_end)
    grid_t = np.unique(np.concatenate([fine, t_arr]))

    air_g = np.interp(grid_t, t_arr, np.asarray(air_c, dtype=float))
    sky_g = np.interp(grid_t, t_arr, np.asarray(sky_c, dtype=float))
    ghi_g = np.maximum(0.0, np.interp(grid_t, t_arr, np.asarray(ghi_w_m2, dtype=float)))
    wind_g = np.maximum(0.0, np.interp(grid_t, t_arr, np.asarray(wind_speed_m_s, dtype=float)))
    soil_g = np.interp(grid_t, t_arr, np.asarray(soil_c, dtype=float))

    c_slab = float(thermal_inertia_j_m2_k_s05) / math.sqrt(2.0 * DIURNAL_OMEGA_RAD_S)
    sky_k4 = (sky_g + KELVIN_OFFSET) ** 4
    shortwave_abs = (1.0 - float(albedo)) * ghi_g
    h_conv = GROUND_H0 + GROUND_H1 * wind_g

    def rhs(tg_c: float, idx: int) -> float:
        gains = shortwave_abs[idx] + float(emissivity) * SIGMA * sky_k4[idx]
        losses = (
            float(emissivity) * SIGMA * (tg_c + KELVIN_OFFSET) ** 4
            + h_conv[idx] * (tg_c - air_g[idx])
            + float(conductance_w_m2k) * (tg_c - soil_g[idx])
        )
        return (gains - losses) / c_slab

    out_tg = np.empty(len(grid_t), dtype=float)
    out_tg[0] = solve_ground_surface_temperature_c(
        air_c=float(air_g[0]),
        sky_c=float(sky_g[0]),
        ghi_w_m2=float(ghi_g[0]),
        albedo=float(albedo),
        wind_speed_m_s=float(wind_g[0]),
        soil_c=float(soil_g[0]),
        emissivity=float(emissivity),
        conductance_w_m2k=float(conductance_w_m2k),
    )

    for idx in range(len(grid_t) - 1):
        dt = float(grid_t[idx + 1] - grid_t[idx])
        curr = float(out_tg[idx])
        k1 = rhs(curr, idx)
        k2 = rhs(curr + dt * k1, idx + 1)
        out_tg[idx + 1] = curr + 0.5 * dt * (k1 + k2)

    return grid_t, out_tg
```

### File: `backend/app/services/heat_stress.py`
```python
"""Heat-stress outcomes of an exposure (Stage 14, ADR 0013)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from app.schemas.global_batch import HeatStressSummary, TwoSidedComfortSummary
from app.schemas.optimization import (
    DEFAULT_COMFORT_BAND_LOWER_SET_C,
    DEFAULT_COMFORT_BAND_UPPER_SET_C,
)
from app.services.exposure_statistics import time_weighted_mean
from app.services.optimization.metrics import (
    excess_integral,
    scenario_environmental_heat_load_series,
    set_discomfort_and_cold_dh,
)

OVERCOOLING_DAY_THRESHOLD_DH = 0.01

SAMPLE_FIELDS: tuple[str, ...] = (
    "control_skin_excess_degree_hours",
    "rc_skin_excess_degree_hours",
    "control_core_excess_degree_hours",
    "rc_core_excess_degree_hours",
    "control_peak_core_temperature_c",
    "rc_peak_core_temperature_c",
)
MONTHLY_SUM_FIELDS: tuple[str, ...] = SAMPLE_FIELDS[:4]
MONTHLY_FIELDS: tuple[str, ...] = (*MONTHLY_SUM_FIELDS, "control_core_exceedance_days", "rc_core_exceedance_days")


def excess_degree_hours(result: Any, attribute: str, threshold_c: float) -> float:
    minutes = [p.minute for p in result.time_series]
    values = [getattr(p, attribute) for p in result.time_series]
    return excess_integral(minutes, values, threshold_c) / 60.0


def sample_heat_stress(control: Any, rc: Any, *, skin_threshold_c: float, core_threshold_c: float) -> dict[str, float]:
    return {
        "control_skin_excess_degree_hours": round(excess_degree_hours(control, "skin_temperature_c", skin_threshold_c), 6),
        "rc_skin_excess_degree_hours": round(excess_degree_hours(rc, "skin_temperature_c", skin_threshold_c), 6),
        "control_core_excess_degree_hours": round(excess_degree_hours(control, "core_temperature_c", core_threshold_c), 6),
        "rc_core_excess_degree_hours": round(excess_degree_hours(rc, "core_temperature_c", core_threshold_c), 6),
        "control_peak_core_temperature_c": float(control.peak_core_temperature_c),
        "rc_peak_core_temperature_c": float(rc.peak_core_temperature_c),
    }


def summarize_month_heat_stress(samples: Sequence[Any], core_threshold_c: float) -> dict[str, Any]:
    """Weight-day sums. {} if any sample predates Stage 14; zeros for a month without samples."""
    if any(getattr(s, "control_skin_excess_degree_hours", None) is None for s in samples):
        return {}
    result: dict[str, Any] = {
        field: round(sum(s.weight_days * getattr(s, field) for s in samples), 6) for field in MONTHLY_SUM_FIELDS
    }
    result["control_core_exceedance_days"] = sum(
        s.weight_days for s in samples if s.control_peak_core_temperature_c > core_threshold_c)
    result["rc_core_exceedance_days"] = sum(
        s.weight_days for s in samples if s.rc_peak_core_temperature_c > core_threshold_c)
    return result


def summarize_heat_stress(monthly_results: Sequence[Any], *, skin_threshold_c: float,
                          core_threshold_c: float) -> dict | None:
    if not monthly_results or any(m.control_skin_excess_degree_hours is None for m in monthly_results):
        return None

    def total(field: str) -> float:
        return float(sum(getattr(m, field) or 0 for m in monthly_results))

    control_skin, rc_skin = total("control_skin_excess_degree_hours"), total("rc_skin_excess_degree_hours")
    control_core, rc_core = total("control_core_excess_degree_hours"), total("rc_core_excess_degree_hours")
    return HeatStressSummary(
        skin_threshold_c=skin_threshold_c,
        core_threshold_c=core_threshold_c,
        total_weighted_days=int(sum(m.total_weighted_days for m in monthly_results)),
        control_skin_excess_degree_hours=round(control_skin, 4),
        rc_skin_excess_degree_hours=round(rc_skin, 4),
        skin_excess_degree_hours_avoided=round(control_skin - rc_skin, 4),
        skin_excess_reduction_percent=(
            None if control_skin <= 0 else round((control_skin - rc_skin) / control_skin * 100.0, 2)
        ),
        control_core_excess_degree_hours=round(control_core, 4),
        rc_core_excess_degree_hours=round(rc_core, 4),
        core_excess_degree_hours_avoided=round(control_core - rc_core, 4),
        control_core_exceedance_days=int(total("control_core_exceedance_days")),
        rc_core_exceedance_days=int(total("rc_core_exceedance_days")),
    ).model_dump()


def sample_two_sided_comfort(
    control: Any,
    rc: Any,
    *,
    comfort_band_lower_set_c: float = DEFAULT_COMFORT_BAND_LOWER_SET_C,
    comfort_band_upper_set_c: float = DEFAULT_COMFORT_BAND_UPPER_SET_C,
    summary: Any = None,
) -> dict[str, float | None]:
    """Per-sample two-sided SET* discomfort/cold degree-hours, heat-load reduction, and sweat loss (ADR 0032)."""
    minutes = [float(p.minute) for p in rc.time_series]
    precomputed_heat = getattr(summary, "average_heat_load_reduction_w_m2", None)
    if precomputed_heat is not None:
        heat_load_red: float | None = float(precomputed_heat)
    else:
        ctrl_loads = scenario_environmental_heat_load_series(control)
        rc_loads = scenario_environmental_heat_load_series(rc)
        heat_load_red = (
            None
            if ctrl_loads is None or rc_loads is None
            else round(
                time_weighted_mean(
                    minutes,
                    [cl - rl for cl, rl in zip(ctrl_loads, rc_loads, strict=True)],
                ),
                4,
            )
        )

    ctrl_sweat = (
        None
        if getattr(control, "water_balance", None) is None
        else round(float(control.water_balance.total_sweat_loss_g), 4)
    )
    rc_sweat = (
        None
        if getattr(rc, "water_balance", None) is None
        else round(float(rc.water_balance.total_sweat_loss_g), 4)
    )

    c_sets = [getattr(p, "set_temperature_c", None) for p in control.time_series]
    r_sets = [getattr(p, "set_temperature_c", None) for p in rc.time_series]
    ctrl_ddh = rc_ddh = ctrl_cdh = rc_cdh = None
    if c_sets and r_sets and all(v is not None for v in c_sets) and all(v is not None for v in r_sets):
        c_d, c_c = set_discomfort_and_cold_dh(
            minutes,
            [float(v) for v in c_sets if v is not None],
            comfort_band_lower_set_c,
            comfort_band_upper_set_c,
        )
        r_d, r_c = set_discomfort_and_cold_dh(
            minutes,
            [float(v) for v in r_sets if v is not None],
            comfort_band_lower_set_c,
            comfort_band_upper_set_c,
        )
        ctrl_ddh = round(c_d, 6)
        rc_ddh = round(r_d, 6)
        ctrl_cdh = round(c_c, 6)
        rc_cdh = round(r_c, 6)

    return {
        "control_set_discomfort_degree_hours": ctrl_ddh,
        "rc_set_discomfort_degree_hours": rc_ddh,
        "control_set_cold_degree_hours": ctrl_cdh,
        "rc_set_cold_degree_hours": rc_cdh,
        "average_heat_load_reduction_w_m2": heat_load_red,
        "control_sweat_loss_g": ctrl_sweat,
        "rc_sweat_loss_g": rc_sweat,
    }


def summarize_month_two_sided_comfort(samples: Sequence[Any]) -> dict[str, Any]:
    """Weight-day monthly sums over all samples of the month ({} if any sample predates Stage 32)."""
    if any(getattr(s, "control_set_discomfort_degree_hours", None) is None for s in samples):
        return {}
    ctrl_d = sum(s.weight_days * float(s.control_set_discomfort_degree_hours) for s in samples)
    rc_d = sum(s.weight_days * float(s.rc_set_discomfort_degree_hours) for s in samples)
    ctrl_c = sum(s.weight_days * float(s.control_set_cold_degree_hours) for s in samples)
    rc_c = sum(s.weight_days * float(s.rc_set_cold_degree_hours) for s in samples)
    overcool_dh = sum(
        s.weight_days * max(0.0, float(s.rc_set_cold_degree_hours) - float(s.control_set_cold_degree_hours))
        for s in samples
    )
    overcool_days = sum(
        s.weight_days
        for s in samples
        if (float(s.rc_set_cold_degree_hours) - float(s.control_set_cold_degree_hours))
        > OVERCOOLING_DAY_THRESHOLD_DH
    )
    return {
        "control_set_discomfort_degree_hours": round(ctrl_d, 6),
        "rc_set_discomfort_degree_hours": round(rc_d, 6),
        "net_comfort_benefit_degree_hours": round(ctrl_d - rc_d, 6),
        "control_set_cold_degree_hours": round(ctrl_c, 6),
        "rc_set_cold_degree_hours": round(rc_c, 6),
        "overcooling_degree_hours": round(overcool_dh, 6),
        "overcooling_weighted_days": int(overcool_days),
    }


def summarize_two_sided_comfort(
    monthly_results: Sequence[Any],
    *,
    comfort_band_lower_set_c: float = DEFAULT_COMFORT_BAND_LOWER_SET_C,
    comfort_band_upper_set_c: float = DEFAULT_COMFORT_BAND_UPPER_SET_C,
) -> dict[str, Any] | None:
    if not monthly_results:
        return None
    all_samples = [s for m in monthly_results for s in getattr(m, "samples", [])]
    if not all_samples or any(
        getattr(s, "control_set_discomfort_degree_hours", None) is None for s in all_samples
    ):
        return None

    total_w = int(sum(s.weight_days for s in all_samples))
    if total_w <= 0:
        return None

    ctrl_d = sum(s.weight_days * float(s.control_set_discomfort_degree_hours) for s in all_samples)
    rc_d = sum(s.weight_days * float(s.rc_set_discomfort_degree_hours) for s in all_samples)
    ctrl_c = sum(s.weight_days * float(s.control_set_cold_degree_hours) for s in all_samples)
    rc_c = sum(s.weight_days * float(s.rc_set_cold_degree_hours) for s in all_samples)
    overcool_dh = sum(
        s.weight_days * max(0.0, float(s.rc_set_cold_degree_hours) - float(s.control_set_cold_degree_hours))
        for s in all_samples
    )
    overcool_days = sum(
        s.weight_days
        for s in all_samples
        if (float(s.rc_set_cold_degree_hours) - float(s.control_set_cold_degree_hours))
        > OVERCOOLING_DAY_THRESHOLD_DH
    )

    eligible_heat = [
        s
        for s in all_samples
        if getattr(s, "exposure_eligible", False)
        and getattr(s, "average_heat_load_reduction_w_m2", None) is not None
    ]
    heat_pool = eligible_heat if eligible_heat else [
        s for s in all_samples if getattr(s, "average_heat_load_reduction_w_m2", None) is not None
    ]
    heat_w = sum(s.weight_days for s in heat_pool)
    mean_heat_red = (
        round(
            sum(s.weight_days * float(s.average_heat_load_reduction_w_m2) for s in heat_pool) / heat_w,
            4,
        )
        if heat_w > 0
        else None
    )

    sweat_pool = [
        s
        for s in all_samples
        if getattr(s, "control_sweat_loss_g", None) is not None
        and getattr(s, "rc_sweat_loss_g", None) is not None
    ]
    sweat_w = sum(s.weight_days for s in sweat_pool)
    ctrl_sweat = (
        round(sum(s.weight_days * float(s.control_sweat_loss_g) for s in sweat_pool) / sweat_w, 4)
        if sweat_w > 0
        else None
    )
    rc_sweat = (
        round(sum(s.weight_days * float(s.rc_sweat_loss_g) for s in sweat_pool) / sweat_w, 4)
        if sweat_w > 0
        else None
    )

    return TwoSidedComfortSummary(
        comfort_band_lower_set_c=comfort_band_lower_set_c,
        comfort_band_upper_set_c=comfort_band_upper_set_c,
        total_weighted_days=total_w,
        control_discomfort_degree_hours=round(ctrl_d, 4),
        rc_discomfort_degree_hours=round(rc_d, 4),
        net_comfort_benefit_degree_hours=round(ctrl_d - rc_d, 4),
        control_cold_degree_hours=round(ctrl_c, 4),
        rc_cold_degree_hours=round(rc_c, 4),
        overcooling_degree_hours=round(overcool_dh, 4),
        overcooling_weighted_days=int(overcool_days),
        annual_mean_heat_load_reduction_w_m2=mean_heat_red,
        control_mean_sweat_loss_g=ctrl_sweat,
        rc_mean_sweat_loss_g=rc_sweat,
    ).model_dump()
```

### File: `backend/app/services/job_service.py`
```python
from datetime import datetime
from typing import Any

from sqlalchemy.orm import Session

from app.models.simulation_job import (
    SimulationJob,
)
from app.schemas.environment import DEFAULT_WEATHER_SOURCE
from app.schemas.job import (
    SimulationJobDetail,
    SimulationJobResponse,
)
from app.schemas.simulation import (
    WeatherSimulationRequest,
)
from app.services.leases import derive_lease_state
from app.services.stored_requests import load_stored_request


def _extract_request_metadata(payload: Any) -> dict[str, Any]:
    if not isinstance(payload, dict):
        return {
            "start_time_local": None,
            "duration_minutes": None,
            "control_material_name": None,
            "rc_material_name": None,
            "weather_source": DEFAULT_WEATHER_SOURCE,
        }
    try:
        parsed = load_stored_request(WeatherSimulationRequest, payload)
        return {
            "start_time_local": parsed.start_time_local,
            "duration_minutes": parsed.duration_minutes,
            "control_material_name": parsed.control_material.name,
            "rc_material_name": parsed.rc_material.name,
            "weather_source": parsed.environment_assumptions.weather_source,
        }
    except Exception:
        assumptions = payload.get("environment_assumptions")
        source = (
            assumptions.get("weather_source")
            if isinstance(assumptions, dict) and assumptions.get("weather_source")
            else DEFAULT_WEATHER_SOURCE
        )
        control = payload.get("control_material")
        rc = payload.get("rc_material")
        return {
            "start_time_local": None,
            "duration_minutes": payload.get("duration_minutes")
            if isinstance(payload.get("duration_minutes"), int)
            else None,
            "control_material_name": control.get("name") if isinstance(control, dict) else None,
            "rc_material_name": rc.get("name") if isinstance(rc, dict) else None,
            "weather_source": str(source),
        }


def job_to_response(job: SimulationJob, *, now: datetime | None = None) -> SimulationJobResponse:
    metadata = _extract_request_metadata(getattr(job, "request_json", None))
    return SimulationJobResponse(
        id=job.id,
        celery_task_id=job.celery_task_id,
        status=job.status,
        stage=job.stage,
        progress=job.progress,
        city_id=job.city_id,
        summary=job.summary_json,
        error_message=job.error_message,
        created_at=job.created_at,
        updated_at=job.updated_at,
        started_at=job.started_at,
        completed_at=job.completed_at,
        control_material_version_id=getattr(job, "control_material_version_id", None),
        rc_material_version_id=getattr(job, "rc_material_version_id", None),
        attempt=getattr(job, "attempt", 0) or 0,
        lease_owner=getattr(job, "lease_owner", None),
        lease_expires_at=getattr(job, "lease_expires_at", None),
        last_heartbeat_at=getattr(job, "last_heartbeat_at", None),
        lease_state=derive_lease_state(
            getattr(job, "lease_owner", None), getattr(job, "lease_expires_at", None), now
        ),
        **metadata,
    )


def job_to_detail(job: SimulationJob, *, now: datetime | None = None) -> SimulationJobDetail:
    return SimulationJobDetail(
        **job_to_response(job, now=now).model_dump(),
        request=load_stored_request(WeatherSimulationRequest, job.request_json),
    )


def get_job_or_none(
    session: Session,
    job_id: str,
) -> SimulationJob | None:
    return session.get(
        SimulationJob,
        job_id,
    )

```

### File: `backend/app/services/job_state.py`
```python
"""Status enums and legal transitions for batches, cities and single jobs.

Every status write in the worker and the API goes through ``assert_*``;
an illegal transition is a programming error, not a runtime condition.
"""

from enum import StrEnum


class BatchStatus(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    CANCELLING = "cancelling"
    COMPLETED = "completed"
    PARTIAL_COMPLETED = "partial_completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class CityStatus(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class JobStatus(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    CANCELLING = "cancelling"
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    FAILED = "failed"


BATCH_TRANSITIONS: dict[BatchStatus, frozenset[BatchStatus]] = {
    BatchStatus.QUEUED: frozenset({
        BatchStatus.RUNNING, BatchStatus.CANCELLING, BatchStatus.CANCELLED, BatchStatus.FAILED,
    }),
    BatchStatus.RUNNING: frozenset({
        BatchStatus.COMPLETED, BatchStatus.PARTIAL_COMPLETED, BatchStatus.FAILED,
        BatchStatus.CANCELLING, BatchStatus.CANCELLED,
    }),
    BatchStatus.CANCELLING: frozenset({
        BatchStatus.CANCELLED, BatchStatus.PARTIAL_COMPLETED, BatchStatus.COMPLETED, BatchStatus.FAILED,
    }),
    # POST /retry-failed re-opens a batch.
    BatchStatus.FAILED: frozenset({BatchStatus.RUNNING}),
    BatchStatus.PARTIAL_COMPLETED: frozenset({BatchStatus.RUNNING}),
    BatchStatus.COMPLETED: frozenset(),
    BatchStatus.CANCELLED: frozenset(),
}

TERMINAL_BATCH = frozenset({
    BatchStatus.COMPLETED, BatchStatus.PARTIAL_COMPLETED, BatchStatus.FAILED, BatchStatus.CANCELLED,
})

CITY_TRANSITIONS: dict[CityStatus, frozenset[CityStatus]] = {
    CityStatus.QUEUED: frozenset({CityStatus.RUNNING, CityStatus.CANCELLED}),
    # RUNNING -> QUEUED: lease expired (reaper) or retryable failure.
    CityStatus.RUNNING: frozenset({
        CityStatus.COMPLETED, CityStatus.FAILED, CityStatus.CANCELLED, CityStatus.QUEUED,
    }),
    CityStatus.COMPLETED: frozenset(),
    # FAILED -> QUEUED: explicit POST /retry-failed (Stage 9; was missing).
    CityStatus.FAILED: frozenset({CityStatus.QUEUED}),
    CityStatus.CANCELLED: frozenset(),
}

TERMINAL_CITY = frozenset({CityStatus.COMPLETED, CityStatus.FAILED, CityStatus.CANCELLED})

JOB_TRANSITIONS: dict[JobStatus, frozenset[JobStatus]] = {
    JobStatus.QUEUED: frozenset({JobStatus.RUNNING, JobStatus.CANCELLED, JobStatus.FAILED}),
    # RUNNING -> QUEUED: lease expired, re-queued by the reaper.
    JobStatus.RUNNING: frozenset({
        JobStatus.COMPLETED, JobStatus.FAILED, JobStatus.CANCELLING, JobStatus.CANCELLED, JobStatus.QUEUED,
    }),
    # Cancel requested while the worker was finishing: any terminal outcome is legal.
    JobStatus.CANCELLING: frozenset({JobStatus.CANCELLED, JobStatus.COMPLETED, JobStatus.FAILED}),
    JobStatus.COMPLETED: frozenset(),
    JobStatus.FAILED: frozenset(),
    JobStatus.CANCELLED: frozenset(),
}

TERMINAL_JOB = frozenset({JobStatus.COMPLETED, JobStatus.FAILED, JobStatus.CANCELLED})


class IllegalTransition(Exception):
    pass


def assert_batch_transition(current: str, target: str) -> None:
    if BatchStatus(target) not in BATCH_TRANSITIONS[BatchStatus(current)]:
        raise IllegalTransition(f"batch {current} -> {target}")


def assert_city_transition(current: str, target: str) -> None:
    if CityStatus(target) not in CITY_TRANSITIONS[CityStatus(current)]:
        raise IllegalTransition(f"city {current} -> {target}")


def assert_job_transition(current: str, target: str) -> None:
    if JobStatus(target) not in JOB_TRANSITIONS[JobStatus(current)]:
        raise IllegalTransition(f"job {current} -> {target}")


def derive_batch_status(
    counts: dict[str, int],
    total: int,
    cancel_requested: bool = False,
) -> BatchStatus | None:
    """Same rule as global_batch_service.refresh_batch_status.

    Returns None while any city is still pending. ``cancel_requested`` makes
    a batch that produced nothing report CANCELLED rather than FAILED.
    """
    completed = counts.get("completed", 0)
    failed = counts.get("failed", 0)
    cancelled = counts.get("cancelled", 0)

    if completed + failed + cancelled < total:
        return None
    if cancelled == total:
        return BatchStatus.CANCELLED
    if completed == 0:
        return BatchStatus.CANCELLED if cancel_requested else BatchStatus.FAILED
    if failed or cancelled:
        return BatchStatus.PARTIAL_COMPLETED
    return BatchStatus.COMPLETED
```

### File: `backend/app/services/leases.py`
```python
"""Row-level leases for GlobalCityResult (Stage 7) and SimulationJob (Stage 9).

Contract
--------
* ``acquire_*`` is one atomic UPDATE ... RETURNING. A caller that gets False
  must exit without writing anything: another worker owns the row, or the row
  is terminal.
* ``heartbeat_*`` is the only way a worker writes to its row. It is guarded by
  ``lease_owner == owner``; when the guard fails the whole transaction is
  rolled back (so anything staged in the same session, e.g. a checkpoint
  upsert, is discarded too) and False is returned.
* All time comparisons use the database clock (``func.now()``) so that the
  API, the workers and the reaper agree regardless of host clock drift.
"""

from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

from sqlalchemy import func, or_, select, update
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.time import utc_now
from app.models.global_batch import GlobalCityResult
from app.models.simulation_job import SimulationJob
from app.services.job_state import CityStatus, JobStatus
from app.models.optimization_job import OptimizationJob



LeaseState = str  # "none" | "live" | "expired"


def db_now(session: Session) -> datetime:
    """Database clock; the reference for every lease comparison."""
    return session.scalar(select(func.now()))


def derive_lease_state(
    owner: str | None,
    expires_at: datetime | None,
    now: datetime | None = None,
) -> LeaseState:
    if owner is None or expires_at is None:
        return "none"
    now = now or utc_now()
    return "live" if expires_at > now else "expired"


def _ttl() -> timedelta:
    return timedelta(seconds=settings.CITY_LEASE_TTL_SECONDS)


def _acquire(
    session: Session,
    model: Any,
    row_id: str,
    owner: str,
    active_statuses: tuple[str, ...],
    running_status: str,
) -> bool:
    stmt = (
        update(model)
        .where(
            model.id == row_id,
            model.status.in_(active_statuses),
            or_(
                model.lease_owner.is_(None),
                model.lease_expires_at < func.now(),
                model.lease_owner == owner,  # re-entrant for the same owner
            ),
        )
        .values(
            lease_owner=owner,
            lease_expires_at=func.now() + _ttl(),
            last_heartbeat_at=func.now(),
            status=running_status,
            started_at=func.coalesce(model.started_at, func.now()),
        )
        .returning(model.id)
    )
    got = session.execute(stmt).scalar_one_or_none()
    session.commit()
    return got is not None


def _heartbeat(session: Session, model: Any, row_id: str, owner: str, values: dict[str, Any]) -> bool:
    payload: dict[str, Any] = {
        "last_heartbeat_at": func.now(),
        "lease_expires_at": func.now() + _ttl(),
    }
    payload.update(values)  # caller values win

    result = session.execute(
        update(model)
        .where(model.id == row_id, model.lease_owner == owner)
        .values(**payload)
    )

    if result.rowcount == 1:
        session.commit()
        return True

    # Lease lost: discard everything staged in this transaction.
    session.rollback()
    return False


def _release(session: Session, model: Any, row_id: str, owner: str) -> None:
    session.execute(
        update(model)
        .where(model.id == row_id, model.lease_owner == owner)
        .values(lease_owner=None, lease_expires_at=None)
    )
    session.commit()


# --- cities -----------------------------------------------------------------

def acquire_city_lease(session: Session, city_result_id: str, owner: str) -> bool:
    return _acquire(
        session, GlobalCityResult, city_result_id, owner,
        (CityStatus.QUEUED, CityStatus.RUNNING), CityStatus.RUNNING,
    )


def heartbeat_city_lease(session: Session, city_result_id: str, owner: str, **values: Any) -> bool:
    return _heartbeat(session, GlobalCityResult, city_result_id, owner, values)


def release_city_lease(session: Session, city_result_id: str, owner: str) -> None:
    _release(session, GlobalCityResult, city_result_id, owner)


# --- single simulation jobs -------------------------------------------------

def acquire_job_lease(session: Session, job_id: str, owner: str) -> bool:
    return _acquire(
        session, SimulationJob, job_id, owner,
        (JobStatus.QUEUED, JobStatus.RUNNING), JobStatus.RUNNING,
    )


def heartbeat_job_lease(session: Session, job_id: str, owner: str, **values: Any) -> bool:
    return _heartbeat(session, SimulationJob, job_id, owner, values)


def release_job_lease(session: Session, job_id: str, owner: str) -> None:
    _release(session, SimulationJob, job_id, owner)
    
def acquire_optimization_lease(session: Session, job_id: str, owner: str) -> bool:
    return _acquire(
        session, OptimizationJob, job_id, owner,
        (JobStatus.QUEUED, JobStatus.RUNNING), JobStatus.RUNNING,
    )


def heartbeat_optimization_lease(session: Session, job_id: str, owner: str, **values: Any) -> bool:
    return _heartbeat(session, OptimizationJob, job_id, owner, values)


def release_optimization_lease(session: Session, job_id: str, owner: str) -> None:
    _release(session, OptimizationJob, job_id, owner)
```

### File: `backend/app/services/longwave.py`
```python
"""Two-band longwave exchange: atmospheric window (8-13 um) vs. rest (ADR 0007).

Gray materials (infrared_emissivity_window is None) never use this module's
band arithmetic: two_node keeps the single-band formula for them, so every
existing result is unchanged.

Sky model: outside the window the near-surface atmosphere is treated as
opaque at air temperature; inside the window its emissivity eps_sky,W is
chosen so that the broadband sky radiance equals sigma T_sky^4 from the
configured sky-temperature method.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.schemas.simulation import EnvironmentInput, MaterialInput
from app.services.model_parameters import get_parameter_value as _param
from app.services.planck import (
    WINDOW_LOWER_UM,
    WINDOW_UPPER_UM,
    band_fraction,
    band_power_k4,
    outside_window_emissivity,
)


KELVIN_OFFSET = 273.15
FALLBACK_SKY_OFFSET = _param("fallback_sky_temperature_offset")


@dataclass(frozen=True)
class LongwaveOptics:
    broadband: float
    window: float
    outside: float
    selective: bool


def resolve_longwave_optics(material: MaterialInput) -> LongwaveOptics:
    emissivity = material.infrared_emissivity
    window = material.infrared_emissivity_window

    if window is None:
        return LongwaveOptics(emissivity, emissivity, emissivity, False)

    # The schema has already rejected values outside [0, 1] beyond 1e-6.
    outside = min(1.0, max(0.0, outside_window_emissivity(emissivity, window)))
    return LongwaveOptics(emissivity, window, outside, True)


@dataclass(frozen=True)
class RadiantField:
    """Incoming longwave per band, divided by sigma (K^4)."""

    window_k4: float
    outside_k4: float
    sky_window_emissivity: float

    @property
    def total_k4(self) -> float:
        return self.window_k4 + self.outside_k4


def sky_window_emissivity(air_k: float, sky_k: float) -> float:
    fw = band_fraction(air_k)
    total = (sky_k / air_k) ** 4
    return min(1.0, max(0.0, (total - (1.0 - fw)) / fw))


def radiant_field(
    environment: EnvironmentInput,
    sky_view_factor: float | None = None,
) -> RadiantField:
    air_k = environment.air_temperature_c + KELVIN_OFFSET
    sky_c = environment.sky_temperature_c
    if sky_c is None:
        sky_c = environment.air_temperature_c - FALLBACK_SKY_OFFSET
    sky_k = sky_c + KELVIN_OFFSET
    surround_k = environment.mean_radiant_temperature_c + KELVIN_OFFSET
    f_sky = environment.sky_view_factor if sky_view_factor is None else sky_view_factor

    fw_air = band_fraction(air_k)
    eps_sky_w = sky_window_emissivity(air_k, sky_k)
    sky_window = eps_sky_w * fw_air * air_k**4
    sky_outside = (1.0 - fw_air) * air_k**4

    surround_window, _ = band_power_k4(surround_k)
    surround_total = surround_k**4

    return RadiantField(
        window_k4=f_sky * sky_window + (1.0 - f_sky) * surround_window,
        outside_k4=f_sky * sky_outside + (1.0 - f_sky) * (surround_total - surround_window),
        sky_window_emissivity=eps_sky_w,
    )


def net_exchange_k4(
    optics: LongwaveOptics,
    field: RadiantField,
    temperature_k: float,
) -> tuple[float, float, float]:
    """(net emission - absorption, its T-derivative, window-band part), / sigma."""
    window_emission, window_slope = band_power_k4(temperature_k)
    total_emission = temperature_k**4
    total_slope = 4.0 * temperature_k**3

    net_window = optics.window * (window_emission - field.window_k4)
    net_outside = optics.outside * (
        (total_emission - window_emission) - field.outside_k4
    )
    derivative = (
        optics.window * window_slope
        + optics.outside * (total_slope - window_slope)
    )
    return net_window + net_outside, derivative, net_window


def longwave_notes(optics: LongwaveOptics) -> list[str]:
    if not optics.selective:
        return []
    return [
        "selective longwave emitter: eps_W = "
        f"{optics.window:.3f} ({WINDOW_LOWER_UM:g}-{WINDOW_UPPER_UM:g} um), "
        f"eps_N = {optics.outside:.3f} (derived from broadband "
        f"{optics.broadband:.3f}); sky outside the window is treated as opaque "
        "at air temperature (ADR 0007)"
    ]

# --------------------------------------------------------------------------
# Two-zone garment (Stage 12, ADR 0010)
# --------------------------------------------------------------------------

def surroundings_fourth_power_k4(
    environment: EnvironmentInput,
    sky_view_factor: float | None = None,
) -> float:
    """F T_sky^4 + (1 - F) T_surround^4 for a given sky view (K^4)."""
    f = environment.sky_view_factor if sky_view_factor is None else sky_view_factor
    sky_c = environment.sky_temperature_c
    if sky_c is None:
        sky_c = environment.air_temperature_c - FALLBACK_SKY_OFFSET
    sky_k = sky_c + KELVIN_OFFSET
    surround_k = environment.mean_radiant_temperature_c + KELVIN_OFFSET
    return f * sky_k**4 + (1.0 - f) * surround_k**4


def zone_sky_views(sky_view_factor: float, separation: float) -> tuple[float, float]:
    """(sky view of the sky-facing zone, of the ground-facing zone).

    Zone areas are F and 1 - F, so F * up + (1 - F) * down == F for every s.
    """
    f, s = sky_view_factor, separation
    return f + s * (1.0 - f), f * (1.0 - s)


@dataclass(frozen=True)
class PreparedZone:
    name: str
    area_fraction: float
    sky_view_factor: float
    optics: LongwaveOptics
    field: RadiantField | None     # selective zones only
    surroundings_k4: float         # gray zones (and diagnostics)


def prepare_longwave_zones(
    material: MaterialInput,
    environment: EnvironmentInput,
    optics: LongwaveOptics,
) -> tuple[PreparedZone, ...] | None:
    """None for a uniform garment, so the Stage 11 code path is used unchanged."""
    ground = material.infrared_emissivity_ground_facing
    if ground is None:
        return None

    f = environment.sky_view_factor
    up_view, down_view = zone_sky_views(f, environment.zone_view_separation)
    ground_optics = LongwaveOptics(ground, ground, ground, False)

    zones: list[PreparedZone] = []
    for name, area, view, zone_optics in (
        ("sky_facing", f, up_view, optics),
        ("ground_facing", 1.0 - f, down_view, ground_optics),
    ):
        if area <= 0.0:
            continue
        zones.append(
            PreparedZone(
                name=name,
                area_fraction=area,
                sky_view_factor=view,
                optics=zone_optics,
                field=radiant_field(environment, sky_view_factor=view) if zone_optics.selective else None,
                surroundings_k4=surroundings_fourth_power_k4(environment, view),
            )
        )
    return tuple(zones)


def zoned_exchange_k4(
    zones: tuple[PreparedZone, ...],
    temperature_k: float,
) -> tuple[float, float, float | None]:
    """Area-weighted (net, d net/dT, window part) over zones, / sigma."""
    net = slope = 0.0
    window: float | None = None
    for zone in zones:
        if zone.field is not None:
            n, s, w = net_exchange_k4(zone.optics, zone.field, temperature_k)
            window = (window or 0.0) + zone.area_fraction * w
        else:
            eps = zone.optics.broadband
            n = eps * (temperature_k**4 - zone.surroundings_k4)
            s = 4.0 * eps * temperature_k**3
        net += zone.area_fraction * n
        slope += zone.area_fraction * s
    return net, slope, window


def zone_notes(zones: tuple[PreparedZone, ...] | None) -> list[str]:
    if not zones:
        return []
    parts = "; ".join(
        f"{z.name}: area {z.area_fraction:.2f}, sky view {z.sky_view_factor:.2f}, "
        f"eps {z.optics.broadband:.2f}{' (selective)' if z.optics.selective else ''}"
        for z in zones
    )
    return [
        f"two-zone garment (ADR 0010): {parts}. Both zones share one clothing "
        "surface temperature; the ground-facing zone is gray."
    ]
```

### File: `backend/app/services/material_fields.py`
```python
"""Material field manifest for ``GET /model/material-fields`` (Stage 4).

Everything is introspected from ``MaterialInput`` so bounds, defaults and
units cannot drift from the validation actually applied to requests.
"""

from __future__ import annotations

import types
from typing import Any, Union, get_args, get_origin

from pydantic.fields import FieldInfo
from pydantic_core import PydanticUndefined

from app.schemas.provenance import (
    MATERIAL_PHYSICAL_FIELD_ORDER,
    MaterialFieldDescriptor,
    MaterialFieldManifest,
    SourceType,
)
from app.schemas.simulation import MaterialInput
from app.services.model_parameters import build_model_metadata


def _bound(field: FieldInfo, attribute: str) -> float | None:
    for item in field.metadata:
        value = getattr(item, attribute, None)
        if value is not None:
            return float(value)
    return None


def _is_nullable(annotation: Any) -> bool:
    origin = get_origin(annotation)
    if origin is Union or origin is types.UnionType:
        return type(None) in get_args(annotation)
    return False


def _default(field: FieldInfo) -> float | None:
    value = field.default
    if value is PydanticUndefined or value is None:
        return None
    return float(value)


def _extra(field: FieldInfo, key: str) -> str | None:
    extra = field.json_schema_extra
    if isinstance(extra, dict):
        value = extra.get(key)
        return str(value) if value is not None else None
    return None


def describe_material_field(name: str) -> MaterialFieldDescriptor:
    field = MaterialInput.model_fields[name]

    return MaterialFieldDescriptor(
        name=name,
        unit=_extra(field, "unit") or "-",
        description=field.description or "",
        minimum=_bound(field, "ge"),
        maximum=_bound(field, "le"),
        default=_default(field),
        nullable=_is_nullable(field.annotation),
        derived_when_null=_extra(field, "derived_when_null"),
    )


def list_material_fields() -> list[MaterialFieldDescriptor]:
    return [describe_material_field(name) for name in MATERIAL_PHYSICAL_FIELD_ORDER]


def build_material_field_manifest() -> MaterialFieldManifest:
    return MaterialFieldManifest(
        **build_model_metadata().model_dump(),
        source_types=list(get_args(SourceType)),
        fields=list_material_fields(),
    )
```

### File: `backend/app/services/material_presets.py`
```python
"""Curated peer-reviewed radiative-cooling and baseline textile presets (Stage 24, ADR 0024)."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.material import Material, MaterialVersion
from app.schemas.material import (
    MaterialListItem,
    MaterialPresetItem,
    MaterialPresetSeedResponse,
    MaterialVersionCreate,
)
from app.schemas.provenance import ParameterSource
from app.services.planck import EMISSIVITY_REFERENCE_K, broadband_emissivity


def _lit(reference: str, note: str | None = None) -> ParameterSource:
    return ParameterSource(source_type="literature", reference=reference, note=note)


def _std(reference: str, note: str | None = None) -> ParameterSource:
    return ParameterSource(source_type="standard", reference=reference, note=note)


_SELECTIVE_WINDOW_EPS = 0.94
_SELECTIVE_OUTSIDE_EPS = 0.25
_SELECTIVE_BROADBAND_EPS = round(
    broadband_emissivity(
        _SELECTIVE_WINDOW_EPS,
        _SELECTIVE_OUTSIDE_EPS,
        reference_k=EMISSIVITY_REFERENCE_K,
    ),
    4,
)

LITERATURE_MATERIAL_PRESETS: tuple[MaterialPresetItem, ...] = (
    MaterialPresetItem(
        slug="conventional-dark-cotton",
        name="Conventional Dark Woven Cotton",
        category="baseline",
        institution="ISO 9920 / ASHRAE 55 Reference",
        citation="ISO 9920:2007; ASHRAE Standard 55-2023",
        description=(
            "Baseline dark dyed cotton shirt fabric with strong visible/NIR solar absorption "
            "and high broadband thermal emissivity."
        ),
        initial_version=MaterialVersionCreate(
            mode="ordinary",
            clothing_insulation_clo=0.55,
            solar_reflectance=0.18,
            solar_transmittance=0.02,
            infrared_emissivity=0.90,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=160.0,
            source_type="standard",
            source_reference="ISO 9920:2007; ASHRAE Standard 55-2023",
            notes="Control dark woven cotton work/casual shirt.",
            parameter_sources={
                "clothing_insulation_clo": _std("ISO 9920:2007 Table A.1"),
                "solar_reflectance": _lit("Typical dark dyed cotton (0.15-0.22)"),
                "infrared_emissivity": _std("ASHRAE 55-2023 textile broadband emissivity ~0.90"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="conventional-white-cotton",
        name="Conventional Bleached White Cotton",
        category="baseline",
        institution="ASHRAE 55 / Zeng et al. Control",
        citation="Zeng et al., Science 373, 692-696 (2021) control textile",
        description=(
            "Standard white cotton shirt fabric; reflects visible light moderately well but "
            "absorbs UV and near-infrared solar bands."
        ),
        initial_version=MaterialVersionCreate(
            mode="ordinary",
            clothing_insulation_clo=0.50,
            solar_reflectance=0.65,
            solar_transmittance=0.05,
            infrared_emissivity=0.90,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=145.0,
            source_type="literature",
            source_reference="Zeng et al., Science 373, 692-696 (2021)",
            notes="White cotton control fabric reported alongside wearable metafabrics.",
            parameter_sources={
                "clothing_insulation_clo": _std("ASHRAE 55-2023 summer shirt ensemble"),
                "solar_reflectance": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
                "infrared_emissivity": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="polyester-sportswear-knit",
        name="Athletic Polyester Knit Jersey",
        category="baseline",
        institution="ISO 9920 Athletic Reference",
        citation="ISO 9920:2007; Havenith et al., Ergonomics (1999)",
        description=(
            "Lightweight, moisture-permeable synthetic athletic jersey with low dry insulation "
            "and measured evaporative resistance."
        ),
        initial_version=MaterialVersionCreate(
            mode="ordinary",
            clothing_insulation_clo=0.36,
            evaporative_resistance_m2pa_w=14.0,
            solar_reflectance=0.52,
            solar_transmittance=0.06,
            infrared_emissivity=0.88,
            infrared_transmittance=0.02,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=125.0,
            source_type="literature",
            source_reference="ISO 9920:2007; Havenith et al., Ergonomics 42, 1999",
            notes="Breathable synthetic knit baseline for active outdoor exercise.",
            parameter_sources={
                "clothing_insulation_clo": _std("ISO 9920:2007 light athletic shirt"),
                "evaporative_resistance_m2pa_w": _lit("Havenith et al., Ergonomics 1999"),
                "solar_reflectance": _lit("Medium-light dyed polyester knit"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="nanope-ir-transparent",
        name="Nanoporous Polyethylene (NanoPE) IR-Transparent Textile",
        category="radiative_cooling",
        institution="Stanford University (Cui Group)",
        citation="Hsu et al., Science 353, 1019-1023 (2016), DOI:10.1126/science.aaf5471",
        description=(
            "50-1000 nm interconnected pores scatter visible light strongly while remaining "
            "highly transparent (~80 %) to 7-14 um human skin thermal radiation."
        ),
        initial_version=MaterialVersionCreate(
            mode="infrared_transparent",
            clothing_insulation_clo=0.35,
            solar_reflectance=0.85,
            solar_transmittance=0.05,
            infrared_emissivity=0.12,
            infrared_transmittance=0.80,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=95.0,
            source_type="literature",
            source_reference="Hsu et al., Science 353, 1019-1023 (2016)",
            notes="IR-transparent personal cooling textile; works best in moderate ambient temperatures.",
            parameter_sources={
                "solar_reflectance": _lit("Hsu et al., Science 2016, DOI:10.1126/science.aaf5471"),
                "infrared_transmittance": _lit("Hsu et al., Science 2016, DOI:10.1126/science.aaf5471"),
                "infrared_emissivity": _lit("Hsu et al., Science 2016, DOI:10.1126/science.aaf5471"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="porous-pvdf-hfp-coating",
        name="Hierarchically Porous P(VdF-HFP) Radiative Cooling Textile",
        category="radiative_cooling",
        institution="Columbia University (Yang Group)",
        citation="Mandal et al., Science 362, 315-319 (2018), DOI:10.1126/science.aat9513",
        description=(
            "Micro-/nano-porous fluoropolymer coating yielding near-unity AM1.5G solar reflectance "
            "(0.96) and broadband sky-window thermal emission (0.97)."
        ),
        initial_version=MaterialVersionCreate(
            mode="opaque_emitter",
            clothing_insulation_clo=0.45,
            solar_reflectance=0.96,
            solar_transmittance=0.0,
            infrared_emissivity=0.97,
            infrared_emissivity_window=0.97,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=185.0,
            source_type="literature",
            source_reference="Mandal et al., Science 362, 315-319 (2018)",
            notes="High-reflectance daytime radiative cooling polymer architecture.",
            parameter_sources={
                "solar_reflectance": _lit("Mandal et al., Science 2018, DOI:10.1126/science.aat9513"),
                "infrared_emissivity": _lit("Mandal et al., Science 2018, DOI:10.1126/science.aat9513"),
                "infrared_emissivity_window": _lit("Mandal et al., Science 2018, DOI:10.1126/science.aat9513"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="tio2-pla-ptfe-metafabric",
        name="Hierarchical TiO2-PLA / PTFE Wearable Metafabric",
        category="radiative_cooling",
        institution="Huazhong Univ. of Science & Technology / Zhejiang Univ.",
        citation="Zeng et al., Science 373, 692-696 (2021), DOI:10.1126/science.abi5484",
        description=(
            "Woven TiO2-PLA composite fiber laminated with porous PTFE for full-band UV-Vis-NIR "
            "scattering (0.924), high MIR emission (0.945), and wearable breathability."
        ),
        initial_version=MaterialVersionCreate(
            mode="opaque_emitter",
            clothing_insulation_clo=0.42,
            evaporative_resistance_m2pa_w=16.5,
            solar_reflectance=0.924,
            solar_transmittance=0.01,
            infrared_emissivity=0.945,
            infrared_emissivity_window=0.945,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=170.0,
            source_type="literature",
            source_reference="Zeng et al., Science 373, 692-696 (2021)",
            notes="Large-scale woven radiative cooling metafabric validated in outdoor wear trials.",
            parameter_sources={
                "solar_reflectance": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
                "infrared_emissivity": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
                "infrared_emissivity_window": _lit("Zeng et al., Science 2021, DOI:10.1126/science.abi5484"),
            },
        ),
    ),
    MaterialPresetItem(
        slug="selective-mir-window-emitter",
        name="Selective 8-13 um Atmospheric-Window Emitter Textile",
        category="radiative_cooling",
        institution="ADR 0007 Selective Emitter Benchmark",
        citation="Raman et al., Nature 515, 540-544 (2014); Zhu et al., Science 373 (2021); ADR 0007",
        description=(
            "High emissivity inside the 8-13 um sky window (0.94) paired with low out-of-window "
            "emissivity (0.25) to reject parasitic longwave heat gain from hot air and ground."
        ),
        initial_version=MaterialVersionCreate(
            mode="hybrid",
            clothing_insulation_clo=0.40,
            solar_reflectance=0.93,
            solar_transmittance=0.0,
            infrared_emissivity=_SELECTIVE_BROADBAND_EPS,
            infrared_emissivity_window=_SELECTIVE_WINDOW_EPS,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=155.0,
            source_type="literature",
            source_reference="Zhu et al., Science 373, 337 (2021); ADR 0007",
            notes=(
                f"Selective emitter with window emissivity {_SELECTIVE_WINDOW_EPS} and "
                f"Planck-weighted 307 K broadband emissivity {_SELECTIVE_BROADBAND_EPS}."
            ),
            parameter_sources={
                "solar_reflectance": _lit("Selective photonic/polymer textile typical value"),
                "infrared_emissivity_window": _lit("8-13 um selective emitter (0.94), ADR 0007"),
                "infrared_emissivity": ParameterSource(
                    source_type="derived",
                    reference="Planck-weighted at 307 K from eps_W=0.94, eps_N=0.25 (ADR 0007)",
                ),
            },
        ),
    ),
    MaterialPresetItem(
        slug="asymmetric-two-zone-metafabric",
        name="Asymmetric Sky-Emitting / Ground-Shielding Two-Zone Garment",
        category="radiative_cooling",
        institution="ADR 0010 Directional Garment Benchmark",
        citation="ADR 0010; Asymmetric outdoor radiative-cooling garment architecture",
        description=(
            "Upper sky-facing garment zone emits strongly (0.95) while lower ground-facing zone "
            "uses low IR emissivity (0.18) to block thermal radiation from sun-heated pavement."
        ),
        initial_version=MaterialVersionCreate(
            mode="hybrid",
            clothing_insulation_clo=0.42,
            solar_reflectance=0.92,
            solar_transmittance=0.0,
            infrared_emissivity=0.95,
            infrared_emissivity_window=0.95,
            infrared_emissivity_ground_facing=0.18,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
            areal_density_g_m2=165.0,
            source_type="literature",
            source_reference="ADR 0010 two-zone directional garment benchmark",
            notes="Suppresses upward longwave load from hot urban asphalt/desert ground.",
            parameter_sources={
                "solar_reflectance": _lit("High-albedo outer metafabric"),
                "infrared_emissivity": _lit("Sky-facing high-emissivity zone (ADR 0010)"),
                "infrared_emissivity_ground_facing": _lit("Ground-facing low-e shielding zone (ADR 0010)"),
            },
        ),
    ),
)


def list_material_presets() -> list[MaterialPresetItem]:
    return list(LITERATURE_MATERIAL_PRESETS)


def material_to_list_item(material: Material) -> MaterialListItem:
    latest = max(material.versions, key=lambda v: v.version_number, default=None)
    return MaterialListItem(
        id=material.id,
        name=material.name,
        slug=material.slug,
        institution=material.institution,
        is_archived=material.is_archived,
        latest_version_number=None if latest is None else latest.version_number,
        created_at=material.created_at,
        latest_mode=None if latest is None else latest.mode,
        clothing_insulation_clo=None if latest is None else latest.clothing_insulation_clo,
        solar_reflectance=None if latest is None else latest.solar_reflectance,
        infrared_emissivity=None if latest is None else latest.infrared_emissivity,
        infrared_emissivity_window=None if latest is None else latest.infrared_emissivity_window,
        infrared_transmittance=None if latest is None else latest.infrared_transmittance,
    )


def seed_material_presets(session: Session) -> MaterialPresetSeedResponse:
    """Idempotently seed all built-in literature presets missing by slug."""
    preset_slugs = [p.slug for p in LITERATURE_MATERIAL_PRESETS]
    existing_rows = session.scalars(
        select(Material)
        .options(selectinload(Material.versions))
        .where(Material.slug.in_(preset_slugs))
    ).all()
    by_slug = {m.slug: m for m in existing_rows}

    created_slugs: list[str] = []
    existing_slugs: list[str] = []

    for preset in LITERATURE_MATERIAL_PRESETS:
        if preset.slug in by_slug:
            existing_slugs.append(preset.slug)
            continue

        values = preset.initial_version.model_dump(mode="json")
        values["parameter_sources_json"] = values.pop("parameter_sources")
        values.pop("copy_spectra_from_version_id", None)

        material = Material(
            name=preset.name,
            slug=preset.slug,
            description=preset.description,
            institution=preset.institution,
        )
        material.versions.append(MaterialVersion(version_number=1, **values))
        session.add(material)
        created_slugs.append(preset.slug)

    if created_slugs:
        session.commit()

    reloaded = session.scalars(
        select(Material)
        .options(selectinload(Material.versions))
        .where(Material.slug.in_(preset_slugs))
        .execution_options(populate_existing=True)
    ).all()
    reload_by_slug = {m.slug: m for m in reloaded}
    ordered_items = [
        material_to_list_item(reload_by_slug[p.slug])
        for p in LITERATURE_MATERIAL_PRESETS
        if p.slug in reload_by_slug
    ]

    return MaterialPresetSeedResponse(
        created_count=len(created_slugs),
        existing_count=len(existing_slugs),
        created_slugs=created_slugs,
        existing_slugs=existing_slugs,
        items=ordered_items,
    )

```

### File: `backend/app/services/material_resolution.py`
```python
"""Resolve ``MaterialInput.material_version_id`` against the material library
(Stage 4, PR-4).

Contract
--------
* No ``material_version_id``      -> the input is returned untouched.
* Unknown id                       -> MaterialVersionNotFoundError (422).
* Physical field supplied and != stored value
                                   -> MaterialParameterConflictError (422).
* Physical field omitted           -> filled from the stored version.
* Provenance fields omitted        -> filled from the stored version.
* Stored version not a valid input -> MaterialVersionInvalidError (422).

Resolution happens once, at the API boundary, and the *resolved* request is
what gets persisted in ``request_json``. Workers never resolve again.
"""

from __future__ import annotations

import math
from typing import Any, TypeVar

from pydantic import BaseModel, ValidationError
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from app.models.material import MaterialVersion
from app.schemas.provenance import MATERIAL_PHYSICAL_FIELD_ORDER
from app.schemas.simulation import MaterialInput


MATERIAL_NAME_MAX_LENGTH = 100
FLOAT_TOLERANCE = 1e-9
PROVENANCE_FIELDS: tuple[str, ...] = (
    "source_type",
    "source_reference",
    "parameter_sources",
)

RequestT = TypeVar("RequestT", bound=BaseModel)


class MaterialResolutionError(ValueError):
    """Base class; mapped to HTTP 422 by ``app.api.errors``."""

    code: str = "MATERIAL_RESOLUTION_ERROR"

    def __init__(
        self,
        message: str,
        *,
        context: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.context: dict[str, Any] = dict(context or {})

    def to_detail(self) -> dict[str, Any]:
        return {"code": self.code, "message": str(self), **self.context}


class MaterialVersionNotFoundError(MaterialResolutionError):
    code = "MATERIAL_VERSION_NOT_FOUND"


class MaterialVersionInvalidError(MaterialResolutionError):
    code = "MATERIAL_VERSION_INVALID"


class MaterialParameterConflictError(MaterialResolutionError):
    code = "MATERIAL_PARAMETER_CONFLICT"


def version_display_name(version: MaterialVersion) -> str:
    name = f"{version.material.name} v{version.version_number}"
    return name[:MATERIAL_NAME_MAX_LENGTH]

# absorbed_solar_to_body_fraction is deprecated (ADR 0005) and not mapped.
def material_input_from_version(version: MaterialVersion) -> MaterialInput:
    """The single mapping from a stored version to a simulation input."""
    try:
        return MaterialInput(
            name=version_display_name(version),
            clothing_insulation_clo=version.clothing_insulation_clo,
            evaporative_resistance_m2pa_w=version.evaporative_resistance_m2pa_w,
            clothing_area_factor=version.clothing_area_factor,
            solar_reflectance=version.solar_reflectance,
            solar_transmittance=version.solar_transmittance,
            infrared_emissivity=version.infrared_emissivity,
            infrared_transmittance=version.infrared_transmittance,
            projected_solar_area_factor=version.projected_solar_area_factor,
            material_version_id=version.id,
            source_type=version.source_type,
            source_reference=version.source_reference,
            parameter_sources=version.parameter_sources_json,
            infrared_emissivity_window=getattr(version, "infrared_emissivity_window", None),
            infrared_emissivity_ground_facing=getattr(version, "infrared_emissivity_ground_facing", None),
        )
    except ValidationError as error:
        first = error.errors()[0]
        raise MaterialVersionInvalidError(
            f"Material version {version.id} cannot be used as a simulation "
            f"input: {first['msg']}",
            context={
                "material_version_id": version.id,
                "field": ".".join(str(part) for part in first["loc"]),
            },
        ) from error


def load_material_version(session: Session, version_id: str) -> MaterialVersion:
    version = session.scalar(
        select(MaterialVersion)
        .options(selectinload(MaterialVersion.material))
        .where(MaterialVersion.id == version_id)
    )

    if version is None:
        raise MaterialVersionNotFoundError(
            f"Material version {version_id} does not exist",
            context={"material_version_id": version_id},
        )

    return version


def _values_differ(requested: float | None, stored: float | None) -> bool:
    if requested is None or stored is None:
        return (requested is None) != (stored is None)

    return not math.isclose(
        float(requested), float(stored),
        rel_tol=FLOAT_TOLERANCE, abs_tol=FLOAT_TOLERANCE,
    )


def resolve_material_input(
    session: Session,
    material: MaterialInput,
) -> MaterialInput:
    if material.material_version_id is None:
        return material

    version = load_material_version(session, material.material_version_id)
    stored = material_input_from_version(version)

    explicit = material.model_fields_set
    conflicts: list[dict[str, Any]] = []
    updates: dict[str, Any] = {}

    for field in MATERIAL_PHYSICAL_FIELD_ORDER:
        requested_value = getattr(material, field)
        stored_value = getattr(stored, field)

        if field in explicit:
            if _values_differ(requested_value, stored_value):
                conflicts.append(
                    {
                        "field": field,
                        "requested": requested_value,
                        "stored": stored_value,
                    }
                )
        else:
            updates[field] = stored_value

    if conflicts:
        names = ", ".join(item["field"] for item in conflicts)
        raise MaterialParameterConflictError(
            f"Request values differ from material version "
            f"{version.id} ({version_display_name(version)}) for: {names}. "
            "Remove material_version_id to simulate a modified garment.",
            context={
                "material_version_id": version.id,
                "conflicts": conflicts,
            },
        )

    for field in PROVENANCE_FIELDS:
        if field not in explicit or getattr(material, field) is None:
            updates[field] = getattr(stored, field)

    try:
        return MaterialInput.model_validate(
            {**material.model_dump(), **updates}
        )
    except ValidationError as error:
        raise MaterialVersionInvalidError(
            f"Resolved material input for version {version.id} is invalid: "
            f"{error.errors()[0]['msg']}",
            context={"material_version_id": version.id},
        ) from error


def resolve_request_materials(
    session: Session,
    request: RequestT,
    *,
    fields: tuple[str, ...] = ("control_material", "rc_material"),
) -> RequestT:
    """Resolve every MaterialInput attribute named in ``fields``.

    Returns the same object when nothing needed resolving, so callers can
    detect "no library involvement" with an identity check.
    """
    updates: dict[str, MaterialInput] = {}

    for field in fields:
        material = getattr(request, field, None)

        if material is None:
            continue

        resolved = resolve_material_input(session, material)

        if resolved is not material:
            updates[field] = resolved

    return request.model_copy(update=updates) if updates else request


def linked_material_version_ids(
    request: BaseModel,
) -> tuple[str | None, str | None]:
    """(control, rc) version ids recorded on the job row."""
    control = getattr(request, "control_material", None)
    rc = getattr(request, "rc_material", None)

    return (
        getattr(control, "material_version_id", None),
        getattr(rc, "material_version_id", None),
    )
```

### File: `backend/app/services/model_parameters.py`
```python
"""Registry of every numeric constant used by the thermal model (Stage 3).

Rules
-----
* ``two_node.py``, ``clothing.py``, ``body.py`` and ``environment_model.py``
  must not contain bare physical constants; they bind values from here.
* Changing any value changes ``model_parameter_set_sha256()``, which is
  written into every simulation response and checked by the golden test.
* ``source_type == "assumed"`` marks values that still need validation.

Stage 3 changes
---------------
* Removed: core_heat_capacity, skin_heat_capacity (derived from body mass),
  linearized_radiative_coefficient (clothing surface temperature is solved),
  sweating_gain_core/skin, skin_blood_flow_core/skin_gain (replaced by the
  Gagge 1986 controllers).
* Added: body_specific_heat, skin_mass_fraction, clothing_area_factor_slope,
  sweating_gain_body, sweating_skin_signal_scale, vasodilation_gain,
  vasoconstriction_gain, maximum_wettedness_*, shivering_coefficient.

Stage 5 changes
---------------
* Renamed: effective_radiation_area_ratio -> effective_radiation_area_ratio_standing;
  added effective_radiation_area_ratio_sitting (selected by PersonInput.position).
* Added: diffuse_hemisphere_fraction (ASHRAE 55 Appendix C shortwave geometry).

Stage 11 changes
----------------
* Added: brutsaert_coefficient, brutsaert_exponent,
  ground_convection_still_air_coefficient, ground_convection_wind_coefficient.
  (Version bumped to 6.0.0 in Stage 13; the constants were added in Stage 11.)
"""

from __future__ import annotations

import hashlib
import json

from app.schemas.provenance import (
    ModelMetadata,
    ModelParameter,
    ModelParameterManifest,
    SourceType,
)


MODEL_PARAMETER_SET_VERSION = "6.0.0"

GAGGE_1986 = (
    "Gagge, Fobelets & Berglund (1986). A standard predictive index of "
    "human response to the thermal environment. ASHRAE Trans. 92(2B):709-731"
)
ASHRAE_FUNDAMENTALS = (
    "ASHRAE Handbook - Fundamentals (2017), Chapter 9: Thermal Comfort"
)
ASHRAE_55_SET = (
    "ASHRAE Standard 55-2020, Normative Appendix D (SET reference procedure); "
    "reference implementations: pythermalcomfort.two_nodes_gagge, comf::calc2Node"
)
ISO_7730 = "ISO 7730:2005, Annex D (Fanger 1970 respiratory heat loss)"
PROTOTYPE = "Project prototype value (radiative-cooling-platform, Stage 0-1)"


def _p(
    name: str,
    value: float,
    unit: str,
    description: str,
    source_type: SourceType,
    reference: str,
    note: str | None = None,
) -> ModelParameter:
    return ModelParameter(
        name=name, value=value, unit=unit, description=description,
        source_type=source_type, reference=reference, note=note,
    )


_PARAMETERS: tuple[ModelParameter, ...] = (
    # --- physical constants -------------------------------------------------
    _p("stefan_boltzmann_constant", 5.670374419e-8, "W/(m^2 K^4)",
       "Stefan-Boltzmann constant", "standard", "CODATA 2018"),
    _p("magnus_a", 0.61078, "kPa",
       "Saturation vapour pressure, Tetens/Murray form: a*exp(b*T/(T+c))",
       "literature", "Murray (1967) J. Appl. Meteorol. 6:203-204"),
    _p("magnus_b", 17.2694, "-", "Saturation vapour pressure exponent factor",
       "literature", "Murray (1967) J. Appl. Meteorol. 6:203-204"),
    _p("magnus_c", 237.3, "C", "Saturation vapour pressure denominator offset",
       "literature", "Murray (1967) J. Appl. Meteorol. 6:203-204"),

    # --- body thermal mass (Stage 3, ADR 0001) ------------------------------
    _p("body_specific_heat", 3490.0, "J/(kg K)",
       "Average specific heat of body tissue (0.97 W h/(kg K))",
       "literature", GAGGE_1986),
    _p("skin_mass_fraction", 0.1, "-",
       "Fraction of body mass assigned to the skin node (alpha)",
       "literature", GAGGE_1986,
       "Gagge lets alpha vary with skin blood flow "
       "(alpha = 0.0418 + 0.745/(SKBF + 0.585)). Kept constant here so the "
       "node heat capacities are state-independent."),

    # --- convection ---------------------------------------------------------
    _p("natural_convection_minimum_coefficient", 3.1, "W/(m^2 K)",
       "Lower bound of the convective heat transfer coefficient (still air)",
       "literature", ASHRAE_FUNDAMENTALS + ", Table 6 (seated, v < 0.2 m/s)"),
    _p("forced_convection_coefficient", 8.3, "W/(m^2 K (m/s)^-0.5)",
       "h_c = 8.3 * v^0.5",
       "literature", ASHRAE_FUNDAMENTALS + ", Table 6 (Mitchell 1974: 8.3 v^0.6)",
       "Exponent simplified from 0.6 to 0.5 in this prototype."),

    # --- radiation geometry (Stage 5: posture-dependent, ADR 0006) ----------
    _p("effective_radiation_area_ratio_standing", 0.73, "-",
       "A_r / A_D for a standing person: fraction of the DuBois area exchanging "
       "radiation with the surroundings (longwave, sky-diffuse and "
       "ground-reflected shortwave)",
       "literature",
       "Fanger (1970) Thermal Comfort, McGraw-Hill; " + ASHRAE_FUNDAMENTALS
       + " (0.73 standing); " + ASHRAE_55_SET),
    _p("effective_radiation_area_ratio_sitting", 0.70, "-",
       "A_r / A_D for a seated person",
       "literature",
       "Fanger (1970) Thermal Comfort, McGraw-Hill; " + ASHRAE_FUNDAMENTALS
       + " (0.70 seated); " + ASHRAE_55_SET),
    _p("diffuse_hemisphere_fraction", 0.5, "-",
       "Share of the effective radiation area facing one hemisphere; scales the "
       "sky-diffuse (upper) and ground-reflected (lower) shortwave terms",
       "standard",
       "ASHRAE Standard 55-2020, Normative Appendix C (Arens et al. 2015): "
       "ERF = [0.5 f_eff f_svv (I_diff + I_TH R_floor) + f_p f_bes I_dir] "
       "alpha_SW / alpha_LW"),
   # --- longwave spectral bands (Stage 10, ADR 0007) -----------------------
    _p("second_radiation_constant", 14387.768775, "um K",
       "Planck second radiation constant c2 = h c / k_B",
       "standard", "CODATA 2018"),
    _p("atmospheric_window_lower_um", 8.0, "um",
       "Lower edge of the atmospheric transparency window",
       "literature",
       "Granqvist & Hjortsberg (1981) J. Appl. Phys. 52:4205-4220"),
    _p("atmospheric_window_upper_um", 13.0, "um",
       "Upper edge of the atmospheric transparency window",
       "literature",
       "Granqvist & Hjortsberg (1981) J. Appl. Phys. 52:4205-4220"),
    _p("emissivity_reference_temperature", 305.0, "K",
       "Temperature at which a broadband emissivity is Planck-weighted when it "
       "is split into window and out-of-window bands",
       "assumed", PROTOTYPE,
       "Typical clothing surface temperature outdoors; affects only the "
       "split of selective materials, never gray ones."),
    # --- clothing -----------------------------------------------------------
    _p("clo_to_si", 0.155, "m^2 K/(W clo)", "1 clo = 0.155 m^2 K/W",
       "standard", "ISO 9920:2007"),
    _p("clothing_area_factor_slope", 0.15, "1/clo",
       "f_cl = 1 + slope * clo when the material supplies no measured f_cl",
       "literature", GAGGE_1986 + "; " + ASHRAE_55_SET,
       "ASHRAE Fundamentals Ch. 9 quotes 1 + 0.3 clo (McCullough & Jones "
       "1984). 0.15 is retained for parity with the reference model."),
    _p("lewis_relation", 16.5, "K/kPa",
       "Lewis relation h_e / h_c at sea level",
       "standard", ASHRAE_FUNDAMENTALS),
    _p("clothing_vapor_permeation_efficiency", 0.45, "-",
       "i_cl used to derive Re,cl = R_cl / (LR * i_cl) when the material "
       "does not supply a measured evaporative resistance",
       "literature", GAGGE_1986 + "; ASHRAE 55 SET procedure"),
    _p("skin_emissivity", 0.95, "-",
       "Longwave emissivity of skin, used for radiation transmitted through "
       "IR-transparent textiles",
       "literature", "Steketee (1973) Phys. Med. Biol. 18:686-694"),

    # --- thermoregulation (Gagge 1986 controllers, Stage 3 ADR 0002) --------
    _p("core_setpoint_temperature", 36.8, "C", "Core temperature set point",
       "literature", GAGGE_1986),
    _p("skin_setpoint_temperature", 33.7, "C", "Skin temperature set point",
       "literature", GAGGE_1986),
    _p("sweating_gain_body", 170.0, "g/(h m^2 K)",
       "Regulatory sweating per K of mean-body warm signal (c_sw)",
       "literature", GAGGE_1986),
    _p("sweating_skin_signal_scale", 10.7, "K",
       "Exponential skin modifier of sweating: exp(WSIG_sk / 10.7)",
       "literature", GAGGE_1986),
    _p("maximum_sweat_rate", 500.0, "g/(h m^2)", "Upper bound of sweating",
       "literature", GAGGE_1986),
    _p("latent_heat_of_sweat", 0.68, "W h/g",
       "Converts g/(h m^2) to W/m^2 (h_fg 2430 kJ/kg / 3600)",
       "standard", ASHRAE_FUNDAMENTALS),
    _p("skin_diffusion_fraction", 0.06, "-",
       "Skin diffusion wettedness: w = 0.06 + 0.94 * E_rsw / E_max",
       "literature", GAGGE_1986),
    _p("maximum_wettedness_clothed_coefficient", 0.59, "-",
       "w_max = 0.59 * v^-0.08 for a clothed subject", "literature", GAGGE_1986),
    _p("maximum_wettedness_clothed_exponent", -0.08, "-",
       "Exponent of w_max (clothed)", "literature", GAGGE_1986),
    _p("maximum_wettedness_nude_coefficient", 0.38, "-",
       "w_max = 0.38 * v^-0.29 for a nude subject", "literature", GAGGE_1986),
    _p("maximum_wettedness_nude_exponent", -0.29, "-",
       "Exponent of w_max (nude)", "literature", GAGGE_1986),
    _p("skin_blood_flow_basal", 6.3, "kg/(h m^2)", "Neutral skin blood flow",
       "literature", GAGGE_1986),
    _p("vasodilation_gain", 120.0, "kg/(h m^2 K)",
       "SKBF = (6.3 + c_dil * WSIG_cr) / (1 + c_str * CSIG_sk)",
       "literature", ASHRAE_55_SET,
       "ASHRAE Fundamentals Ch. 9 prints 200; 120 is the value of the "
       "SET reference code and is kept for benchmark parity."),
    _p("vasoconstriction_gain", 0.5, "1/K",
       "c_str in the skin blood flow controller", "literature", GAGGE_1986),
    _p("skin_blood_flow_minimum", 0.5, "kg/(h m^2)", "Lower clamp",
       "literature", GAGGE_1986),
    _p("skin_blood_flow_maximum", 90.0, "kg/(h m^2)", "Upper clamp",
       "literature", GAGGE_1986),
    _p("core_skin_conductance_basal", 5.28, "W/(m^2 K)",
       "Core-to-skin conductance without blood flow",
       "literature", GAGGE_1986),
    _p("blood_heat_capacity_per_flow", 1.163, "W h/(kg K)",
       "Blood c_p per unit flow (4186 J/(kg K) / 3600)",
       "literature", GAGGE_1986),
    _p("shivering_coefficient", 19.4, "W/(m^2 K^2)",
       "M_shiv = 19.4 * CSIG_sk * CSIG_cr", "literature", GAGGE_1986),

    # --- metabolism and respiration -----------------------------------------
    _p("metabolic_rate_per_met", 58.15, "W/m^2", "1 met",
       "standard", "ISO 7730:2005 (58.2 W/m^2); ASHRAE 55 (58.15)"),
    _p("respiratory_latent_coefficient", 1.7e-5, "1/Pa",
       "E_res = c * M * (p_ref - p_a)", "standard", ISO_7730,
       "ISO 7730 uses 1.72e-5."),
    _p("respiratory_reference_vapor_pressure", 5867.0, "Pa",
       "Reference vapour pressure in E_res", "standard", ISO_7730),
    _p("respiratory_sensible_coefficient", 0.0014, "1/K",
       "C_res = c * M * (t_ex - t_a)", "standard", ISO_7730),
    _p("exhaled_air_temperature", 34.0, "C", "t_ex in C_res",
       "standard", ISO_7730),

    # --- environment fallbacks and empirical sky models ---------------------
    _p("fallback_sky_temperature_offset", 15.0, "K",
       "Sky temperature depression used when a fixed environment supplies "
       "no sky temperature", "assumed", PROTOTYPE),
    _p("swinbank_coefficient", 0.0552, "K^-0.5",
       "Clear-sky T_sky[K] = 0.0552 * T_air[K]^1.5",
       "literature", "Swinbank (1963) Q. J. R. Meteorol. Soc. 89:339-348"),
    # --- radiant environment (Stage 11, ADR 0008) ---------------------------
    _p("brutsaert_coefficient", 1.24, "(K/hPa)^(1/7)",
       "Clear-sky emissivity eps = 1.24 (e_a[hPa] / T_a[K])^(1/7)",
       "literature", "Brutsaert (1975) Water Resour. Res. 11:742-744"),
    _p("brutsaert_exponent", 1.0 / 7.0, "-",
       "Exponent of the Brutsaert clear-sky emissivity",
       "literature", "Brutsaert (1975) Water Resour. Res. 11:742-744"),
    _p("ground_convection_still_air_coefficient", 2.8, "W/(m^2 K)",
       "h_g = a + b v for a horizontal ground surface",
       "literature", "Watmuff, Charters & Proctor (1977) COMPLES 2:56"),
    _p("ground_convection_wind_coefficient", 3.0, "W/(m^2 K (m/s))",
       "Wind term b of the ground convection coefficient",
       "literature", "Watmuff, Charters & Proctor (1977) COMPLES 2:56",
       "Evaluated with the body-height wind; a 2 m wind would be slightly lower."),
)


MODEL_PARAMETERS: dict[str, ModelParameter] = {
    parameter.name: parameter for parameter in _PARAMETERS
}

if len(MODEL_PARAMETERS) != len(_PARAMETERS):
    raise RuntimeError("Duplicate model parameter names in registry")


def get_parameter_value(name: str) -> float:
    try:
        return MODEL_PARAMETERS[name].value
    except KeyError as error:
        raise KeyError(f"Unknown model parameter: {name}") from error


def list_model_parameters() -> list[ModelParameter]:
    return list(_PARAMETERS)


def model_parameter_set_sha256() -> str:
    serialized = json.dumps(
        [{"name": p.name, "value": p.value, "unit": p.unit} for p in _PARAMETERS],
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def build_model_metadata() -> ModelMetadata:
    return ModelMetadata(
        parameter_set_version=MODEL_PARAMETER_SET_VERSION,
        parameter_set_sha256=model_parameter_set_sha256(),
    )


def build_model_parameter_manifest() -> ModelParameterManifest:
    return ModelParameterManifest(
        **build_model_metadata().model_dump(),
        parameters=list_model_parameters(),
    )
```

### File: `backend/app/services/optimization/__init__.py`
```python
"""Inverse design (Stage 3, Stage 10)."""
```

### File: `backend/app/services/optimization/evaluator.py`
```python
"""Prepared samples and the pure evaluate(x) used by every search algorithm.

Preparation happens once: weather is fetched and sliced, interpolators are
built, and the control garment is simulated once per sample day. Afterwards
evaluate(x) only integrates the candidate garment.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from datetime import datetime, timedelta

from app.core.cities import get_city
from app.schemas.assumption_variant import AssumptionVariant, resolve_variant_context
from app.schemas.optimization import EvaluationMetrics, OptimizationCreate
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import MaterialInput, PersonInput, ScenarioResult
from app.services.annual_sampling import build_weighted_sample_days
from app.services.climate_adaptation import get_next_month_start
from app.services.optimization.metrics import aggregate_city_metrics, compute_metrics
from app.services.optimization.variables import candidate_material, variable_value
from app.services.two_node import simulate_material_with_interpolator
from app.services.weather import get_historical_weather_range, slice_weather_time_series
from app.services.weather_interpolation import WeatherInterpolator
from app.services.weather_quality import WeatherDataError
from app.services.environment_model import padding_hours_for, weather_request_options

CACHE_DECIMALS = 6


@dataclass(frozen=True)
class PreparedSample:
    start_time_local: datetime
    weight_days: int
    interpolator: WeatherInterpolator
    control: ScenarioResult
    city_id: str = ""
    variant_key: str = ""
    person: PersonInput | None = None


@dataclass
class PreparationReport:
    samples: list[PreparedSample]
    skipped: list[dict] = field(default_factory=list)
    weather_payload_sha256: dict[str, str | None] = field(default_factory=dict)

@dataclass(frozen=True)
class SampleWindowSpec:
    """Everything prepare_samples reads; OptimizationCreate satisfies it as well."""

    city_id: str
    year: int
    months: tuple[int, ...]
    sample_days_per_month: int
    local_start_hour: int
    duration_minutes: int
    output_interval_minutes: int
    person: PersonInput
    control_material: MaterialInput
    environment_assumptions: EnvironmentAssumptions
    year_months: tuple[tuple[int, int], ...] = ()

async def prepare_samples(
    request: OptimizationCreate | SampleWindowSpec,
    *,
    progress: Callable[[int, str], None] | None = None,
    require_samples: bool = True,
) -> PreparationReport:
    city_ids: tuple[str, ...] = (
        request.effective_city_ids
        if hasattr(request, "effective_city_ids")
        else (request.city_id,)
    )
    window_year_months: tuple[tuple[int, int], ...] = (
        tuple(getattr(request, "year_months", ()) or ())
        or tuple((request.year, m) for m in request.months)
    )
    variants: tuple[AssumptionVariant | None, ...] = tuple(
        getattr(request, "assumption_variants", None) or (None,)
    )
    multi_city = len(city_ids) > 1
    multi_variant = variants != (None,)
    total_chunks = max(1, len(variants) * len(city_ids) * len(window_year_months))
    report = PreparationReport(samples=[])
    chunk_index = 0

    for variant in variants:
        if variant is not None:
            v_assumptions, v_person = resolve_variant_context(
                request.environment_assumptions,
                request.person,
                variant,
            )
            v_key = variant.key
        else:
            v_assumptions = request.environment_assumptions
            v_person = request.person
            v_key = ""

        for cid in city_ids:
            city = get_city(cid)
            for month_year, month in window_year_months:
                if progress:
                    parts = ["preparing"]
                    if multi_variant:
                        parts.append(v_key)
                    if multi_city:
                        parts.append(cid)
                    parts.append(f"{month_year}-{month:02d}")
                    progress(1 + round(18 * chunk_index / total_chunks), "_".join(parts))
                chunk_index += 1

                month_start = datetime(month_year, month, 1)
                prefetch_end = get_next_month_start(year=month_year, month=month) + timedelta(
                    hours=request.local_start_hour, minutes=request.duration_minutes
                )
                pad_hours = padding_hours_for(v_assumptions)
                month_weather = await get_historical_weather_range(
                    city=city, start_time_local=month_start, end_time_local=prefetch_end,
                    padding_hours=pad_hours, require_window_coverage=False,
                    **weather_request_options(v_assumptions),
                )
                if multi_variant and multi_city:
                    sha_key = f"{v_key}:{cid}-{month:02d}"
                elif multi_variant:
                    sha_key = f"{v_key}-{month:02d}"
                elif multi_city:
                    sha_key = f"{cid}-{month:02d}"
                else:
                    sha_key = f"{month:02d}"
                report.weather_payload_sha256[sha_key] = month_weather.source.payload_sha256

                days_in_month = (get_next_month_start(year=month_year, month=month) - month_start).days
                for day, weight in build_weighted_sample_days(
                    days_in_month=days_in_month, sample_count=request.sample_days_per_month
                ):
                    start = datetime(month_year, month, day, request.local_start_hour)
                    try:
                        gap_kwargs = (
                            {"max_gap_fill_steps": v_assumptions.weather_gap_fill_hours}
                            if v_assumptions.weather_gap_fill_hours > 0
                            else {}
                        )
                        sliced = slice_weather_time_series(
                            weather=month_weather, start_time_local=start,
                            duration_minutes=request.duration_minutes, padding_hours=pad_hours,
                            **gap_kwargs,
                        )
                        interpolator = WeatherInterpolator.from_series(
                            sliced, assumptions=v_assumptions
                        )
                        control = simulate_material_with_interpolator(
                            request.duration_minutes, request.output_interval_minutes,
                            interpolator, v_person, request.control_material,
                        )
                    except WeatherDataError as error:
                        skipped_entry = {
                            "sample_date_local": start.isoformat(),
                            "reason_code": error.code,
                            "message": str(error)[:500],
                        }
                        if multi_city:
                            skipped_entry["city_id"] = cid
                        if multi_variant:
                            skipped_entry["variant_key"] = v_key
                        report.skipped.append(skipped_entry)
                        continue

                    report.samples.append(
                        PreparedSample(
                            start,
                            weight,
                            interpolator,
                            control,
                            city_id=cid,
                            variant_key=v_key,
                            person=v_person if multi_variant else None,
                        )
                    )

    if require_samples and not report.samples:
        raise RuntimeError("No usable sample day: every sample failed weather validation")

    return report


class MaterialEvaluator:
    """evaluate(x) -> metrics. Deterministic, memoised on x rounded to 1e-6."""

    def __init__(
        self,
        request: OptimizationCreate,
        samples: Sequence[PreparedSample],
        *,
        on_evaluation: Callable[[int], None] | None = None,
    ) -> None:
        if not samples:
            raise ValueError("MaterialEvaluator requires at least one prepared sample")
        self.request = request
        self.samples = list(samples)
        self.names: tuple[str, ...] = tuple(v.name for v in request.variables)
        self.on_evaluation = on_evaluation
        self.evaluation_count = 0
        self.simulation_count = 0
        self._cache: dict[tuple[float, ...], EvaluationMetrics | None] = {}
        self._city_cache: dict[tuple[float, ...], dict[str, EvaluationMetrics] | None] = {}
        self._variant_cache: dict[tuple[float, ...], dict[str, EvaluationMetrics] | None] = {}

    # --- vector <-> parameters -------------------------------------------
    def key(self, x: Sequence[float]) -> tuple[float, ...]:
        return tuple(round(float(v), CACHE_DECIMALS) for v in x)

    def parameters(self, x: Sequence[float]) -> dict[str, float]:
        return {name: float(value) for name, value in zip(self.names, x, strict=True)}

    def vector(self, parameters: dict[str, float]) -> list[float]:
        return [float(parameters[name]) for name in self.names]

    def base_parameters(self) -> dict[str, float]:
        return {name: variable_value(self.request.base_material, name) for name in self.names}

    def material_for(self, parameters: dict[str, float]) -> MaterialInput | None:
        """Validated candidate, or None when it is physically impossible."""
        try:
            return candidate_material(self.request.base_material, parameters)
        except ValueError:  # pydantic.ValidationError is a ValueError
            return None

    # --- evaluation -------------------------------------------------------
    def evaluate(self, x: Sequence[float]) -> EvaluationMetrics | None:
        key = self.key(x)
        if key in self._cache:
            return self._cache[key]

        material = self.material_for(self.parameters(key))
        if material is None:
            self._cache[key] = None
            return None

        request = self.request
        city_ids = request.effective_city_ids
        multi_city = len(city_ids) > 1
        variants = request.assumption_variants or []
        multi_variant = len(variants) > 0
        pairs = []
        by_city_pairs: dict[str, list] = {cid: [] for cid in city_ids}
        by_variant_city_pairs: dict[str, dict[str, list]] = (
            {v.key: {cid: [] for cid in city_ids} for v in variants}
            if multi_variant
            else {}
        )

        for sample in self.samples:
            sample_person = sample.person or request.person
            candidate = simulate_material_with_interpolator(
                request.duration_minutes, request.output_interval_minutes,
                sample.interpolator, sample_person, material,
            )
            pair = (sample.weight_days, sample.control, candidate)
            pairs.append(pair)
            cid = sample.city_id or request.city_id
            if multi_variant:
                v_key = sample.variant_key or variants[0].key
                by_variant_city_pairs.setdefault(v_key, {}).setdefault(cid, []).append(pair)
            elif multi_city:
                by_city_pairs.setdefault(cid, []).append(pair)

        def _score_pairs(p_list: list) -> EvaluationMetrics:
            return compute_metrics(
                p_list,
                skin_threshold_c=request.skin_threshold_c,
                core_threshold_c=request.core_threshold_c,
                comfort_band_lower_set_c=request.comfort_band_lower_set_c,
                comfort_band_upper_set_c=request.comfort_band_upper_set_c,
            )

        if multi_variant:
            per_variant: dict[str, EvaluationMetrics] = {}
            per_city_across_variants: dict[str, dict[str, EvaluationMetrics]] = {cid: {} for cid in city_ids}
            for v in variants:
                vc_map = {
                    cid: _score_pairs(c_pairs)
                    for cid, c_pairs in by_variant_city_pairs.get(v.key, {}).items()
                    if c_pairs
                }
                if vc_map:
                    per_variant[v.key] = (
                        aggregate_city_metrics(vc_map, mode=request.city_aggregation)
                        if len(vc_map) > 1
                        else next(iter(vc_map.values()))
                    )
                    for cid, m_val in vc_map.items():
                        per_city_across_variants.setdefault(cid, {})[v.key] = m_val

            metrics = aggregate_city_metrics(per_variant, mode=request.assumption_aggregation)
            self._variant_cache[key] = per_variant
            if multi_city:
                self._city_cache[key] = {
                    cid: aggregate_city_metrics(v_map, mode=request.assumption_aggregation)
                    for cid, v_map in per_city_across_variants.items()
                    if v_map
                }
            else:
                self._city_cache[key] = None
        elif multi_city:
            per_city = {
                cid: _score_pairs(c_pairs)
                for cid, c_pairs in by_city_pairs.items()
                if c_pairs
            }
            metrics = aggregate_city_metrics(per_city, mode=request.city_aggregation)
            self._city_cache[key] = per_city
            self._variant_cache[key] = None
        else:
            metrics = _score_pairs(pairs)
            self._city_cache[key] = None
            self._variant_cache[key] = None

        self._cache[key] = metrics
        self.evaluation_count += 1
        self.simulation_count += len(self.samples)

        if self.on_evaluation is not None:
            self.on_evaluation(self.evaluation_count)  # may raise (cancel / lease lost)

        return metrics

    def per_city_metrics(self, parameters: dict[str, float]) -> dict[str, EvaluationMetrics] | None:
        key = self.key(self.vector(parameters))
        return self._city_cache.get(key)

    def per_variant_metrics(self, parameters: dict[str, float]) -> dict[str, EvaluationMetrics] | None:
        key = self.key(self.vector(parameters))
        return self._variant_cache.get(key)

    def cached_points(self) -> list[tuple[dict[str, float], EvaluationMetrics]]:
        """Every successfully evaluated point (parameters rounded to the cache key)."""
        return [
            (self.parameters(key), metrics)
            for key, metrics in self._cache.items()
            if metrics is not None
        ]
```

### File: `backend/app/services/optimization/export.py`
```python
"""Export of an optimization job as a ZIP (Stage 14)."""

from __future__ import annotations

import csv
import io
import json
import zipfile
from typing import Any, get_args

from app.schemas.optimization import CandidateEvaluation, MetricName, OptimizationJobDetail
from app.services.optimization.objective import constraint_label

METRIC_FIELDS: tuple[str, ...] = get_args(MetricName)


def _csv(header: list[str], rows: list[list[Any]]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(header)
    writer.writerows(rows)
    return output.getvalue()


def _roles(detail: OptimizationJobDetail) -> list[tuple[str, CandidateEvaluation]]:
    result = detail.result
    pairs = [("baseline", result.baseline), ("best", result.best),
             ("best_corner", result.best_corner), ("most_demanding", result.optical_upper_bound)]
    return [(role, c) for role, c in pairs if c is not None]


def candidates_csv(detail: OptimizationJobDetail) -> str:
    roles = _roles(detail)
    parameters = sorted({k for _, c in roles for k in c.parameters})
    excess = sorted({k for _, c in roles for k in c.constraint_excess})
    rows = []
    for role, c in roles:
        metrics = c.metrics.model_dump() if c.metrics else {}
        rows.append([role, c.feasible, c.objective_value, c.constraint_violation, c.material_demand,
                     *[c.parameters.get(p) for p in parameters],
                     *[metrics.get(m) for m in METRIC_FIELDS],
                     *[c.constraint_excess.get(k) for k in excess]])
    header = ["role", "feasible", "objective_value", "constraint_violation", "material_demand",
              *parameters, *METRIC_FIELDS, *[f"excess: {k}" for k in excess]]
    return _csv(header, rows)


def history_csv(detail: OptimizationJobDetail) -> str:
    parameters = sorted({k for record in detail.history for k in record.best_parameters})
    rows = [[r.generation, r.evaluation_count, r.penalised_objective, r.best_metric_value, r.best_feasible,
             *[r.best_parameters.get(p) for p in parameters]] for r in detail.history]
    return _csv(["generation", "evaluation_count", "penalised_objective", "best_metric_value",
                 "best_feasible", *parameters], rows)


def requirement_map_csv(detail: OptimizationJobDetail) -> str | None:
    grid = detail.result.requirement_map
    if grid is None:
        return None
    rows = []
    for j, y in enumerate(grid.y_values):
        for i, x in enumerate(grid.x_values):
            cell = grid.cells[j][i]
            rows.append([x, y, cell is None, None if cell is None else cell.metric_value,
                         None if cell is None else cell.constraint_violation,
                         None if cell is None else cell.feasible])
    return _csv([grid.x_variable, grid.y_variable, "physically_impossible", "metric_value",
                 "constraint_violation", "feasible"], rows)


def sensitivities_csv(detail: OptimizationJobDetail) -> str:
    rows = [[s.name, s.probe_low, s.probe_high, metric, effect]
            for s in detail.result.sensitivities for metric, effect in sorted(s.full_range_effects.items())]
    return _csv(["variable", "probe_low", "probe_high", "metric", "full_range_effect"], rows)


def readme_markdown(detail: OptimizationJobDetail) -> str:
    request, result = detail.request, detail.result
    search_lines: list[str] = []
    if result.search is not None:
        search = result.search
        search_lines = [
            "## Search", "",
            f"- Strategy: {search.strategy} (requested {search.requested}); stop: {search.stop_reason}",
            f"- Physics evaluations: {search.assisted_physics_evaluations} assisted + "
            f"{search.polish_physics_evaluations} polish (physics DE budget "
            f"{search.physics_de_equivalent_evaluations})",
            f"- Surrogate `{search.model_id}` ({search.target_mode}, {search.ranking}); in-domain weight "
            f"share {search.in_domain_weight_share}; {len(search.rounds)} round(s)", "",
        ]
    city_summary = (
        f"{', '.join(request.effective_city_ids)} ({request.city_aggregation})"
        if len(request.effective_city_ids) > 1
        else request.city_id
    )
    lines = [
        f"# {detail.name}", "",
        f"- Job: `{detail.id}`  City: {city_summary}  Year: {request.year}  Months: {request.months}",
        f"- Objective: {request.objective.sense} `{request.objective.metric}`",
        "- Constraints: " + ("; ".join(constraint_label(c) for c in request.constraints) or "none"),
        f"- Verdict: **{result.verdict}**: {result.message}", "",
        "## Best design", "",
        *[f"- `{k}` = {v:.4f}" for k, v in sorted(result.best.parameters.items())], "",
        *search_lines,
        "## Warnings", "", *([f"- {w}" for w in result.warnings] or ["- none"]), "",
        "## Provenance", "",
        f"- model_version `{result.model_version}`, parameter_fingerprint `{result.parameter_fingerprint}`",
        f"- {result.sample_count} sample day(s), {len(result.skipped_samples)} skipped, "
        f"{result.evaluation_count} evaluations, {result.simulation_count} simulations",
        *[f"- weather payload {month}: `{sha}`" for month, sha in sorted(result.weather_payload_sha256.items())],
        "",
        "Files: candidates.csv, history.csv, sensitivities.csv, requirement-map.csv (if built), result.json.",
    ]
    return "\n".join(lines) + "\n"


def build_optimization_export_zip(detail: OptimizationJobDetail) -> bytes:
    if detail.result is None:
        raise ValueError("optimization has no result")
    memory = io.BytesIO()
    with zipfile.ZipFile(memory, mode="w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("README.md", readme_markdown(detail))
        archive.writestr("candidates.csv", candidates_csv(detail))
        archive.writestr("history.csv", history_csv(detail))
        archive.writestr("sensitivities.csv", sensitivities_csv(detail))
        grid = requirement_map_csv(detail)
        if grid is not None:
            archive.writestr("requirement-map.csv", grid)
        archive.writestr("result.json", json.dumps(detail.model_dump(mode="json"), indent=2, ensure_ascii=False))
    return memory.getvalue()
```

### File: `backend/app/services/optimization/jobs.py`
```python
from datetime import datetime
from app.core.time import utc_now
from app.models.optimization_job import OptimizationJob
from app.schemas.optimization import (
    GenerationRecord,
    OptimizationCreate,
    OptimizationJobDetail,
    OptimizationJobResponse,
    OptimizationResult,
)
from app.services.leases import derive_lease_state
from app.services.stored_requests import load_stored_request

TERMINAL_OPTIMIZATION = frozenset({"completed", "failed", "cancelled"})

def optimization_to_response(job: OptimizationJob, *, now: datetime | None = None) -> OptimizationJobResponse:
    req = job.request_json if isinstance(job.request_json, dict) else {}
    raw_cities = req.get("city_ids")
    city_ids = [str(c) for c in raw_cities] if isinstance(raw_cities, list) and len(raw_cities) > 1 else None
    raw_agg = req.get("city_aggregation")
    city_agg = raw_agg if raw_agg in ("mean", "worst_case") else "mean"
    return OptimizationJobResponse(
        id=job.id, celery_task_id=job.celery_task_id, name=job.name, city_id=job.city_id,
        city_ids=city_ids, city_aggregation=city_agg,
        status=job.status, stage=job.stage, progress=job.progress,
        evaluation_count=job.evaluation_count or 0, error_message=job.error_message,
        created_at=job.created_at, updated_at=job.updated_at,
        started_at=job.started_at, completed_at=job.completed_at,
        attempt=job.attempt or 0, lease_owner=job.lease_owner,
        lease_expires_at=job.lease_expires_at, last_heartbeat_at=job.last_heartbeat_at,
        lease_state=derive_lease_state(job.lease_owner, job.lease_expires_at, now),
        cancel_requested_at=job.cancel_requested_at,
        control_material_version_id=job.control_material_version_id,
        base_material_version_id=job.base_material_version_id,
        robustness_study_id=job.robustness_study_id, variant_key=job.variant_key,
    )


def optimization_to_detail(job: OptimizationJob, *, now: datetime | None = None) -> OptimizationJobDetail:
    return OptimizationJobDetail(
        **optimization_to_response(job, now=now).model_dump(),
        request=load_stored_request(OptimizationCreate, job.request_json),
        history=[GenerationRecord.model_validate(r) for r in (job.history_json or [])],
        result=None if job.result_json is None else OptimizationResult.model_validate(job.result_json),
    )
    
def request_optimization_cancel(job: OptimizationJob, now: datetime | None = None) -> bool:
    """Shared by the optimization and robustness cancel endpoints. False = already terminal."""
    if job.status in TERMINAL_OPTIMIZATION:
        return False
    now = now or utc_now()
    job.cancel_requested_at = job.cancel_requested_at or now
    if job.status == "queued":
        job.status, job.stage, job.completed_at = "cancelled", "cancelled", now
    else:
        job.status, job.stage = "cancelling", "waiting_for_cooperative_cancel"
    return True
```

### File: `backend/app/services/optimization/metrics.py`
```python
"""Exposure-weighted performance metrics of one garment over prepared samples."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import numpy as np

from app.schemas.optimization import (
    DEFAULT_COMFORT_BAND_LOWER_SET_C,
    DEFAULT_COMFORT_BAND_UPPER_SET_C,
    MAX_AGGREGATED_METRICS,
    METRIC_DIRECTIONS,
    CityAggregation,
    EvaluationMetrics,
)
from app.schemas.simulation import ScenarioResult
from app.services.exposure_statistics import time_weighted_mean
from app.services.scenario_summary import pair_scenarios


def fraction_above(minutes: Sequence[float], values: Sequence[float], threshold: float) -> float:
    """Exact time fraction a piecewise-linear series spends above ``threshold``."""
    t = np.asarray(minutes, dtype=float)
    y = np.asarray(values, dtype=float)

    if t.size == 0:
        return 0.0
    if t.size == 1 or t[-1] <= t[0]:
        return float(y[0] > threshold)

    above = 0.0
    for t0, t1, y0, y1 in zip(t[:-1], t[1:], y[:-1], y[1:]):
        dt = t1 - t0
        if y0 > threshold and y1 > threshold:
            above += dt
        elif y0 <= threshold and y1 <= threshold:
            continue
        else:
            crossing = (threshold - y0) / (y1 - y0)
            above += dt * (1.0 - crossing) if y1 > threshold else dt * crossing

    return float(above / (t[-1] - t[0]))


def excess_integral(minutes: Sequence[float], values: Sequence[float], threshold: float) -> float:
    """Exact integral of max(0, y - threshold) dt for a piecewise-linear series (K*min)."""
    total = 0.0
    for t0, t1, y0, y1 in zip(minutes[:-1], minutes[1:], values[:-1], values[1:]):
        dt = float(t1) - float(t0)
        a, b = float(y0) - threshold, float(y1) - threshold
        if a >= 0.0 and b >= 0.0:
            total += dt * (a + b) / 2.0
        elif a <= 0.0 and b <= 0.0:
            continue
        else:
            crossing = a / (a - b)
            total += dt * crossing * a / 2.0 if a > 0.0 else dt * (1.0 - crossing) * b / 2.0
    return total


def deficit_integral(minutes: Sequence[float], values: Sequence[float], threshold: float) -> float:
    """Exact integral of max(0, threshold - y) dt for a piecewise-linear series (K*min)."""
    total = 0.0
    for t0, t1, y0, y1 in zip(minutes[:-1], minutes[1:], values[:-1], values[1:]):
        dt = float(t1) - float(t0)
        a, b = threshold - float(y0), threshold - float(y1)
        if a >= 0.0 and b >= 0.0:
            total += dt * (a + b) / 2.0
        elif a <= 0.0 and b <= 0.0:
            continue
        else:
            crossing = a / (a - b)
            total += dt * crossing * a / 2.0 if a > 0.0 else dt * (1.0 - crossing) * b / 2.0
    return total


def set_discomfort_and_cold_dh(
    minutes: Sequence[float],
    set_values: Sequence[float],
    lower_c: float = DEFAULT_COMFORT_BAND_LOWER_SET_C,
    upper_c: float = DEFAULT_COMFORT_BAND_UPPER_SET_C,
) -> tuple[float, float]:
    """Return (two-sided discomfort degree-hours, cold degree-hours) outside [lower_c, upper_c]."""
    warm_dh = excess_integral(minutes, set_values, upper_c) / 60.0
    cold_dh = deficit_integral(minutes, set_values, lower_c) / 60.0
    return warm_dh + cold_dh, cold_dh


def scenario_environmental_heat_load_series(result: ScenarioResult) -> list[float] | None:
    loads: list[float] = []
    for p in result.time_series:
        sol = getattr(p, "absorbed_solar_w_m2", None)
        conv = getattr(p, "convection_w_m2", None)
        lw = getattr(p, "longwave_radiation_w_m2", None)
        if sol is None or conv is None or lw is None:
            return None
        loads.append(float(sol - conv - lw))
    return loads


def compute_metrics(
    pairs: Sequence[tuple[int, ScenarioResult, ScenarioResult]],
    *,
    skin_threshold_c: float,
    core_threshold_c: float,
    comfort_band_lower_set_c: float = DEFAULT_COMFORT_BAND_LOWER_SET_C,
    comfort_band_upper_set_c: float = DEFAULT_COMFORT_BAND_UPPER_SET_C,
) -> EvaluationMetrics:
    """``pairs`` = (weight_days, control, candidate) per sample day."""
    if not pairs:
        raise ValueError("compute_metrics requires at least one sample")

    weights = np.asarray([w for w, _, _ in pairs], dtype=float)
    mean_skin, skin_exc, core_exc = [], [], []
    skin_dh, core_dh, cooling_skin, cooling_core = [], [], [], []
    mean_set, cooling_set, set_weights = [], [], []
    cand_discomfort_dh, cand_cold_dh, comfort_benefit_dh = [], [], []
    env_heat_load, heat_load_reduction, heat_weights = [], [], []
    sweat_losses, sweat_weights = [], []
    peak_skin = peak_core = -np.inf
    peak_set: float | None = None
    peak_dehydration: float | None = None

    for w, control, candidate in pairs:
        minutes = [p.minute for p in candidate.time_series]
        skin = [p.skin_temperature_c for p in candidate.time_series]
        core = [p.core_temperature_c for p in candidate.time_series]

        mean_skin.append(time_weighted_mean(minutes, skin))
        skin_exc.append(fraction_above(minutes, skin, skin_threshold_c))
        core_exc.append(fraction_above(minutes, core, core_threshold_c))
        skin_dh.append(excess_integral(minutes, skin, skin_threshold_c) / 60.0)
        core_dh.append(excess_integral(minutes, core, core_threshold_c) / 60.0)

        paired = pair_scenarios(control, candidate)
        cooling_skin.append(paired.average_skin_c)
        cooling_core.append(paired.average_core_c)

        cand_loads = scenario_environmental_heat_load_series(candidate)
        ctrl_loads = scenario_environmental_heat_load_series(control)
        if cand_loads is not None and ctrl_loads is not None:
            env_heat_load.append(time_weighted_mean(minutes, cand_loads))
            heat_load_reduction.append(
                time_weighted_mean(
                    minutes,
                    [cl - rl for cl, rl in zip(ctrl_loads, cand_loads, strict=True)],
                )
            )
            heat_weights.append(float(w))

        water_bal = getattr(candidate, "water_balance", None)
        if water_bal is not None:
            sweat_losses.append(float(water_bal.total_sweat_loss_g))
            sweat_weights.append(float(w))
            d_pct = float(water_bal.dehydration_percent_body_mass)
            peak_dehydration = d_pct if peak_dehydration is None else max(peak_dehydration, d_pct)

        peak_skin = max(peak_skin, candidate.peak_skin_temperature_c)
        peak_core = max(peak_core, candidate.peak_core_temperature_c)

        cand_set_vals = [p.set_temperature_c for p in candidate.time_series]
        ctrl_set_vals = [p.set_temperature_c for p in control.time_series]
        if (
            len(cand_set_vals) == len(minutes)
            and len(ctrl_set_vals) == len(minutes)
            and all(v is not None for v in cand_set_vals)
            and all(v is not None for v in ctrl_set_vals)
        ):
            c_sets = [float(v) for v in cand_set_vals if v is not None]
            k_sets = [float(v) for v in ctrl_set_vals if v is not None]
            mean_set.append(time_weighted_mean(minutes, c_sets))
            cooling_set.append(
                time_weighted_mean(minutes, [k - c for k, c in zip(k_sets, c_sets, strict=True)])
            )
            c_ddh, c_cdh = set_discomfort_and_cold_dh(
                minutes, c_sets, comfort_band_lower_set_c, comfort_band_upper_set_c
            )
            k_ddh, _ = set_discomfort_and_cold_dh(
                minutes, k_sets, comfort_band_lower_set_c, comfort_band_upper_set_c
            )
            cand_discomfort_dh.append(c_ddh)
            cand_cold_dh.append(c_cdh)
            comfort_benefit_dh.append(k_ddh - c_ddh)
            set_weights.append(float(w))
            cand_max_set = max(c_sets)
            peak_set = cand_max_set if peak_set is None else max(peak_set, cand_max_set)

    def weighted(values: list[float]) -> float:
        return float(np.average(values, weights=weights))

    def weighted_opt(values: list[float], val_weights: list[float], digits: int = 5) -> float | None:
        if not val_weights:
            return None
        return round(float(np.average(values, weights=np.asarray(val_weights, dtype=float))), digits)

    return EvaluationMetrics(
        sample_count=len(pairs),
        mean_skin_temperature_c=round(weighted(mean_skin), 5),
        peak_skin_temperature_c=round(float(peak_skin), 5),
        peak_core_temperature_c=round(float(peak_core), 5),
        skin_exceedance_fraction=round(weighted(skin_exc), 6),
        core_exceedance_fraction=round(weighted(core_exc), 6),
        skin_excess_degree_hours=round(weighted(skin_dh), 6),
        core_excess_degree_hours=round(weighted(core_dh), 6),
        mean_skin_cooling_c=round(weighted(cooling_skin), 5),
        mean_core_cooling_c=round(weighted(cooling_core), 5),
        mean_set_temperature_c=weighted_opt(mean_set, set_weights, 5),
        peak_set_temperature_c=None if peak_set is None else round(float(peak_set), 5),
        mean_set_cooling_c=weighted_opt(cooling_set, set_weights, 5),
        set_discomfort_degree_hours=weighted_opt(cand_discomfort_dh, set_weights, 6),
        set_cold_degree_hours=weighted_opt(cand_cold_dh, set_weights, 6),
        mean_comfort_benefit_degree_hours=weighted_opt(comfort_benefit_dh, set_weights, 6),
        mean_environmental_heat_load_w_m2=weighted_opt(env_heat_load, heat_weights, 4),
        mean_heat_load_reduction_w_m2=weighted_opt(heat_load_reduction, heat_weights, 4),
        mean_sweat_loss_g=weighted_opt(sweat_losses, sweat_weights, 4),
        peak_dehydration_percent=None if peak_dehydration is None else round(float(peak_dehydration), 5),
    )


def aggregate_city_metrics(
    by_city: Mapping[str, EvaluationMetrics],
    mode: CityAggregation = "mean",
) -> EvaluationMetrics:
    """Combine per-city EvaluationMetrics across multiple target cities (Stage 28/32, ADR 0028/0032).

    - ``mean``: equal-weight city average for mean/exceedance/degree-hour/cooling metrics and
      maximum across cities for peak metrics (``MAX_AGGREGATED_METRICS``).
    - ``worst_case``: worst city value on every metric according to ``METRIC_DIRECTIONS``
      (``max`` for minimize metrics, ``min`` for maximize metrics).
    """
    items = list(by_city.values())
    if not items:
        raise ValueError("aggregate_city_metrics requires at least one city")
    if len(items) == 1:
        return items[0]

    total_samples = sum(m.sample_count for m in items)

    def _agg(field: str, *, digits: int = 5) -> float | None:
        vals = [float(getattr(m, field)) for m in items if getattr(m, field) is not None]
        if not vals:
            return None
        worse = "min" if METRIC_DIRECTIONS[field] == "maximize" else "max"
        if mode == "worst_case":
            chosen = max(vals) if worse == "max" else min(vals)
        elif field in MAX_AGGREGATED_METRICS:
            chosen = max(vals)
        else:
            chosen = float(np.mean(vals))
        return round(chosen, digits)

    return EvaluationMetrics(
        sample_count=total_samples,
        mean_skin_temperature_c=_agg("mean_skin_temperature_c", digits=5) or 0.0,
        peak_skin_temperature_c=_agg("peak_skin_temperature_c", digits=5) or 0.0,
        peak_core_temperature_c=_agg("peak_core_temperature_c", digits=5) or 0.0,
        skin_exceedance_fraction=_agg("skin_exceedance_fraction", digits=6) or 0.0,
        core_exceedance_fraction=_agg("core_exceedance_fraction", digits=6) or 0.0,
        skin_excess_degree_hours=_agg("skin_excess_degree_hours", digits=6),
        core_excess_degree_hours=_agg("core_excess_degree_hours", digits=6),
        mean_skin_cooling_c=_agg("mean_skin_cooling_c", digits=5) or 0.0,
        mean_core_cooling_c=_agg("mean_core_cooling_c", digits=5) or 0.0,
        mean_set_temperature_c=_agg("mean_set_temperature_c", digits=5),
        peak_set_temperature_c=_agg("peak_set_temperature_c", digits=5),
        mean_set_cooling_c=_agg("mean_set_cooling_c", digits=5),
        set_discomfort_degree_hours=_agg("set_discomfort_degree_hours", digits=6),
        set_cold_degree_hours=_agg("set_cold_degree_hours", digits=6),
        mean_comfort_benefit_degree_hours=_agg("mean_comfort_benefit_degree_hours", digits=6),
        mean_environmental_heat_load_w_m2=_agg("mean_environmental_heat_load_w_m2", digits=4),
        mean_heat_load_reduction_w_m2=_agg("mean_heat_load_reduction_w_m2", digits=4),
        mean_sweat_loss_g=_agg("mean_sweat_loss_g", digits=4),
        peak_dehydration_percent=_agg("peak_dehydration_percent", digits=5),
    )
```

### File: `backend/app/services/optimization/objective.py`
```python
"""Scalarisation (Stage 10): feasibility-first ranking in normalised units.

* Constraint violations are divided by a per-metric scale before summing.
* Feasible:   sign * (value - reference) / scale + w * material_demand
* Infeasible: INFEASIBLE_OFFSET + normalised violation
The reference is the baseline garment, so DE tolerances act on differences of
order one rather than on the absolute magnitude of e.g. 39.5 C.
"""

from __future__ import annotations

from app.schemas.optimization import EvaluationMetrics, MetricConstraint, OptimizationCreate
from app.services.optimization.variables import demand_direction


METRIC_SCALES: dict[str, float] = {
    "mean_skin_temperature_c": 1.0,
    "peak_skin_temperature_c": 1.0,
    "peak_core_temperature_c": 1.0,
    "skin_exceedance_fraction": 0.1,
    "core_exceedance_fraction": 0.1,
    "skin_excess_degree_hours": 0.5,
    "core_excess_degree_hours": 0.5,
    "mean_skin_cooling_c": 1.0,
    "mean_core_cooling_c": 1.0,
    "mean_set_temperature_c": 1.0,
    "peak_set_temperature_c": 1.0,
    "mean_set_cooling_c": 0.5,
    "set_discomfort_degree_hours": 0.5,
    "set_cold_degree_hours": 0.5,
    "mean_comfort_benefit_degree_hours": 0.5,
    "mean_environmental_heat_load_w_m2": 5.0,
    "mean_heat_load_reduction_w_m2": 5.0,
    "mean_sweat_loss_g": 25.0,
    "peak_dehydration_percent": 0.1,
    "material_demand": 0.1,
}

INVALID_OBJECTIVE = 1.0e6
INFEASIBLE_OFFSET = 1.0e3
FEASIBILITY_TOLERANCE = 1e-9


def metric_value(metrics: EvaluationMetrics, name: str) -> float:
    value = getattr(metrics, name)
    if value is None:
        raise ValueError(f"metric {name} is not available on this result")
    return float(value)


def constraint_label(constraint: MetricConstraint) -> str:
    return f"{constraint.metric} {constraint.operator} {constraint.threshold:g}"


def constraint_scale(constraint: MetricConstraint) -> float:
    return constraint.scale if constraint.scale is not None else METRIC_SCALES[constraint.metric]


def signed_excess(metrics: EvaluationMetrics, constraint: MetricConstraint) -> float:
    value = metric_value(metrics, constraint.metric)
    return value - constraint.threshold if constraint.operator == "<=" else constraint.threshold - value


def constraint_excess(metrics: EvaluationMetrics, constraints: list[MetricConstraint]) -> dict[str, float]:
    return {constraint_label(c): round(signed_excess(metrics, c), 6) for c in constraints}


def constraint_violation(metrics: EvaluationMetrics, constraints: list[MetricConstraint]) -> float:
    return sum(max(0.0, signed_excess(metrics, c)) / constraint_scale(c) for c in constraints)


def material_demand(parameters: dict[str, float], request: OptimizationCreate) -> float:
    """0 = every variable at its least demanding bound, 1 = all at the most demanding."""
    total = weight = 0.0
    for variable in request.variables:
        span = variable.upper - variable.lower
        x = parameters[variable.name]
        if demand_direction(variable) == "increasing":
            normalised = (x - variable.lower) / span
        else:
            normalised = (variable.upper - x) / span
        total += variable.demand_weight * min(1.0, max(0.0, normalised))
        weight += variable.demand_weight
    return total / weight


def objective_value(
    metrics: EvaluationMetrics, parameters: dict[str, float], request: OptimizationCreate
) -> float:
    if request.objective.metric == "material_demand":
        return material_demand(parameters, request)
    return metric_value(metrics, request.objective.metric)


def is_feasible(metrics: EvaluationMetrics | None, request: OptimizationCreate) -> bool:
    return metrics is not None and (
        constraint_violation(metrics, request.constraints) <= FEASIBILITY_TOLERANCE
    )


class ObjectiveFunction:
    def __init__(self, request: OptimizationCreate, reference: float = 0.0) -> None:
        self.request = request
        self.sign = 1.0 if request.objective.sense == "minimize" else -1.0
        self.scale = METRIC_SCALES[request.objective.metric]
        self.reference = reference
        self.demand_weight = (
            0.0 if request.objective.metric == "material_demand" else request.secondary_demand_weight
        )

    def __call__(self, metrics: EvaluationMetrics | None, parameters: dict[str, float]) -> float:
        if metrics is None:
            return INVALID_OBJECTIVE

        violation = constraint_violation(metrics, self.request.constraints)
        if violation > FEASIBILITY_TOLERANCE:
            return INFEASIBLE_OFFSET + violation

        value = self.sign * (objective_value(metrics, parameters, self.request) - self.reference) / self.scale
        value += self.demand_weight * material_demand(parameters, self.request)
        return min(value, INFEASIBLE_OFFSET - 1.0)
```

### File: `backend/app/services/optimization/requirement_map.py`
```python
"""Grid over two decision variables with the others fixed at the reported optimum."""

from __future__ import annotations

from collections.abc import Callable, Iterable

import numpy as np

from app.schemas.optimization import (
    FrontierPoint,
    OptimizationCreate,
    RequirementCell,
    RequirementMapResult,
)
from app.services.optimization.objective import constraint_violation, is_feasible, metric_value
from app.services.optimization.runner import Evaluator
from app.services.optimization.search_space import SearchSpace


TREND_RELATIVE_TOLERANCE = 1e-3   # of the map metric range; ignores solver noise
PLATEAU_TOLERANCE = 1e-6


def map_metric(request: OptimizationCreate) -> tuple[str, str]:
    """(metric, sense) drawn on the map. material_demand is not a physical metric."""
    if request.objective.metric != "material_demand":
        return request.objective.metric, request.objective.sense
    if request.constraints:
        first = request.constraints[0]
        return first.metric, ("minimize" if first.operator == "<=" else "maximize")
    return "skin_excess_degree_hours", "minimize"


def _least_demanding_feasible(
    values: np.ndarray, line: list[RequirementCell | None], direction: str
) -> float | None:
    order = range(len(values)) if direction == "increasing" else reversed(range(len(values)))
    for i in order:
        cell = line[i]
        if cell is not None and cell.feasible:
            return round(float(values[i]), 6)
    return None


def _most_lenient(values: Iterable[float | None], direction: str) -> float | None:
    present = [v for v in values if v is not None]
    if not present:
        return None
    return min(present) if direction == "increasing" else max(present)


def _trend(
    lines: list[list[RequirementCell | None]], direction: str, sense: str, tolerance: float
) -> str:
    seen: set[str] = set()
    for line in lines:
        ordered = line if direction == "increasing" else list(reversed(line))
        values = [c.metric_value for c in ordered if c is not None]
        for a, b in zip(values, values[1:]):
            gain = (a - b) if sense == "minimize" else (b - a)
            if gain > tolerance:
                seen.add("improves")
            elif gain < -tolerance:
                seen.add("worsens")
    if not seen:
        return "flat"
    return seen.pop() if len(seen) == 1 else "mixed"


def build_requirement_map(
    evaluator: Evaluator,
    request: OptimizationCreate,
    fixed_parameters: dict[str, float],
    *,
    space: SearchSpace,
    on_cell: Callable[[int, int], None] | None = None,
) -> RequirementMapResult:
    spec = request.requirement_map
    if spec is None:
        raise ValueError("request has no requirement_map")

    metric_name, sense = map_metric(request)
    xi, yi = space.index(spec.x_variable), space.index(spec.y_variable)
    x_dir, y_dir = space.directions[xi], space.directions[yi]
    xs = np.linspace(space.lower[xi], space.upper[xi], spec.resolution)
    ys = np.linspace(space.lower[yi], space.upper[yi], spec.resolution)
    total = len(xs) * len(ys)

    cells: list[list[RequirementCell | None]] = []
    done = 0
    for y in ys:
        row: list[RequirementCell | None] = []
        for x in xs:
            parameters = {**fixed_parameters, spec.x_variable: float(x), spec.y_variable: float(y)}
            metrics = evaluator.evaluate([parameters[n] for n in space.names])
            if metrics is None:
                row.append(None)
            else:
                row.append(RequirementCell(
                    x=round(float(x), 6),
                    y=round(float(y), 6),
                    metric_value=metric_value(metrics, metric_name),
                    constraint_violation=constraint_violation(metrics, request.constraints),
                    feasible=is_feasible(metrics, request),
                ))
            done += 1
            if on_cell is not None:
                on_cell(done, total)
        cells.append(row)

    columns = [[cells[j][i] for j in range(len(ys))] for i in range(len(xs))]

    frontier: list[FrontierPoint] = []
    for y, row in zip(ys, cells):
        required = _least_demanding_feasible(xs, row, x_dir)
        frontier.append(FrontierPoint(y=round(float(y), 6), minimum_x=required, required_x=required))

    required_y_per_column = [_least_demanding_feasible(ys, column, y_dir) for column in columns]

    values = [c.metric_value for row in cells for c in row if c is not None]
    metric_min = min(values) if values else None
    metric_max = max(values) if values else None
    spread = (metric_max - metric_min) if values else 0.0
    tolerance = TREND_RELATIVE_TOLERANCE * spread + 1e-12
    plateau = (
        sum(abs(v - metric_min) <= PLATEAU_TOLERANCE * (1.0 + abs(metric_min)) for v in values) / len(values)
        if values else None
    )

    return RequirementMapResult(
        x_variable=spec.x_variable,
        y_variable=spec.y_variable,
        x_values=[round(float(v), 6) for v in xs],
        y_values=[round(float(v), 6) for v in ys],
        cells=cells,
        frontier=frontier,
        # Legacy readings (y at its upper bound / x at its upper bound).
        minimum_x_at_max_y=frontier[-1].required_x,
        minimum_y_at_max_x=required_y_per_column[-1],
        fixed_parameters={k: v for k, v in fixed_parameters.items()
                          if k not in (spec.x_variable, spec.y_variable)},
        x_demand_direction=x_dir,
        y_demand_direction=y_dir,
        required_x_at_best_y=_most_lenient((p.required_x for p in frontier), x_dir),
        required_y_at_best_x=_most_lenient(required_y_per_column, y_dir),
        objective_trend_x=_trend(cells, x_dir, sense, tolerance) if values else None,
        objective_trend_y=_trend(columns, y_dir, sense, tolerance) if values else None,
        plateau_fraction=plateau,
        metric_min=metric_min,
        metric_max=metric_max,
    )
```

### File: `backend/app/services/optimization/robustness.py`
```python
"""Aggregation of an inverse-design study over modelling assumptions (Stage 17, ADR 0017).

Pure functions except run_cross_evaluation, which runs physics. Every number in
the result comes from physics: the per-variant optima from the child
optimization jobs, the regret matrix from re-simulating each design under each
variant.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from time import perf_counter

from app.schemas.optimization import CandidateEvaluation, OptimizationCreate, OptimizationResult
from app.schemas.robustness import (
    AssumptionVariant,
    CrossEvaluation,
    CrossEvaluationCell,
    ParameterStability,
    RequirementEnvelope,
    RobustnessResult,
    RobustnessStudyCreate,
    VariantOutcome,
)
from app.services.optimization.evaluator import MaterialEvaluator, prepare_samples
from app.services.optimization.objective import METRIC_SCALES
from app.services.optimization.requirement_map import map_metric
from app.services.optimization.service import candidate_from
from app.services.optimization.variables import demand_direction
from app.services.reproducibility import canonical_json
from app.services.two_node import MODEL_VERSION

BASELINE_DESIGN = "baseline"
FLAT_EFFECT_FRACTION = 0.01          # |effect| below this fraction of the metric scale counts as flat
REPRODUCTION_TOLERANCE = 1e-6        # diagonal of the cross-evaluation vs the child optimum
ROUND = 6

Evaluate = Callable[[str, str], CandidateEvaluation]


@dataclass
class VariantRun:
    variant: AssumptionVariant
    request: OptimizationCreate
    optimization_id: str
    status: str
    result: OptimizationResult | None

    @property
    def key(self) -> str:
        return self.variant.key


def completed_runs(runs: Sequence[VariantRun]) -> list[VariantRun]:
    return [r for r in runs if r.result is not None]


def environment_label(request: OptimizationCreate) -> str:
    a, p = request.environment_assumptions, request.person
    return (f"{a.mean_radiant_temperature_method} / {a.sky_temperature_method}, F_sky {a.sky_view_factor:g}; "
            f"{p.met:g} met, {p.walking_speed_m_s:g} m/s")


def setup_signature(request: OptimizationCreate) -> str:
    return canonical_json({
        "environment": request.environment_assumptions.model_dump(mode="json"),
        "person": request.person.model_dump(mode="json"),
    })


# --------------------------------------------------------------------------
# Per-variant summaries
# --------------------------------------------------------------------------

def summarize_outcomes(runs: Sequence[VariantRun]) -> list[VariantOutcome]:
    outcomes = []
    for run in runs:
        result = run.result
        grid = result.requirement_map if result else None
        outcomes.append(VariantOutcome(
            key=run.key, label=run.variant.label, optimization_id=run.optimization_id, status=run.status,
            verdict=result.verdict if result else None,
            best_parameters=dict(result.best.parameters) if result else {},
            best_objective=result.best.objective_value if result else None,
            best_feasible=result.best.feasible if result else None,
            best_material_demand=result.best.material_demand if result else None,
            best_metrics=result.best.metrics if result else None,
            required_x=grid.required_x_at_best_y if grid else None,
            required_y=grid.required_y_at_best_x if grid else None,
            warning_count=len(result.warnings) if result else 0,
            environment_label=environment_label(run.request),
            parameter_fingerprint=result.parameter_fingerprint if result else None,
        ))
    return outcomes


def _effect_sign(result: OptimizationResult, variable: str, metric: str, scale: float) -> int:
    sensitivity = next((s for s in result.sensitivities if s.name == variable), None)
    effect = None if sensitivity is None else sensitivity.full_range_effects.get(metric)
    if effect is None or abs(effect) <= FLAT_EFFECT_FRACTION * scale:
        return 0
    return 1 if effect > 0 else -1


def parameter_stability(
    base: OptimizationCreate, runs: Sequence[VariantRun], tolerance: float
) -> list[ParameterStability]:
    done = completed_runs(runs)
    if not done:
        return []
    metric, _ = map_metric(base)
    scale = METRIC_SCALES[metric]

    out: list[ParameterStability] = []
    for variable in base.variables:
        values = {r.key: float(r.result.best.parameters[variable.name])
                  for r in done if variable.name in r.result.best.parameters}
        if not values:
            continue
        low, high = min(values.values()), max(values.values())
        spread = (high - low) / (variable.upper - variable.lower)
        signs = {r.key: _effect_sign(r.result, variable.name, metric, scale) for r in done}
        nonzero = {s for s in signs.values() if s}
        direction = "flat" if not nonzero else ("consistent" if len(nonzero) == 1 else "mixed")
        out.append(ParameterStability(
            name=variable.name, lower=variable.lower, upper=variable.upper,
            values={k: round(v, ROUND) for k, v in values.items()},
            minimum=round(low, ROUND), maximum=round(high, ROUND), relative_spread=round(spread, ROUND),
            stable=spread <= tolerance + 1e-12, effect_metric=metric, effect_signs=signs, direction=direction,
        ))
    return out


def requirement_envelopes(base: OptimizationCreate, runs: Sequence[VariantRun]) -> list[RequirementEnvelope]:
    spec = base.requirement_map
    done = [r for r in completed_runs(runs) if r.result.requirement_map is not None]
    if spec is None or not done:
        return []
    variables = {v.name: v for v in base.variables}

    out: list[RequirementEnvelope] = []
    for axis, name, attribute in (("x", spec.x_variable, "required_x_at_best_y"),
                                  ("y", spec.y_variable, "required_y_at_best_x")):
        direction = demand_direction(variables[name])
        per_variant = {r.key: getattr(r.result.requirement_map, attribute) for r in done}
        reachable = [v for v in per_variant.values() if v is not None]
        envelope = None if not reachable else (max(reachable) if direction == "increasing" else min(reachable))
        out.append(RequirementEnvelope(
            axis=axis, variable=name, demand_direction=direction, per_variant=per_variant,
            envelope=envelope, unreachable_in=sorted(k for k, v in per_variant.items() if v is None),
        ))
    return out


# --------------------------------------------------------------------------
# Cross-evaluation
# --------------------------------------------------------------------------

def _objective_sign(base: OptimizationCreate) -> float:
    maximize = base.objective.sense == "maximize" and base.objective.metric != "material_demand"
    return -1.0 if maximize else 1.0


def build_cross_evaluation(
    base: OptimizationCreate,
    designs: Mapping[str, dict[str, float]],
    variants: Sequence[str],
    evaluate: Evaluate,
    simulation_count: int = 0,
) -> CrossEvaluation:
    metric = base.objective.metric
    scale = METRIC_SCALES[metric]
    sign = _objective_sign(base)
    grid = {(d, v): evaluate(d, v) for d in designs for v in variants}

    references: dict[str, float | None] = {}
    for v in variants:
        scored = [(c.feasible, sign * c.objective_value)
                  for d in designs if (c := grid[d, v]).objective_value is not None]
        pool = [s for feasible, s in scored if feasible] or [s for _, s in scored]
        references[v] = min(pool) if pool else None

    cells: list[CrossEvaluationCell] = []
    max_regret: dict[str, float | None] = {}
    everywhere: dict[str, bool] = {}
    worst: dict[str, float | None] = {}
    for d in designs:
        regrets: list[float | None] = []
        violations: list[float | None] = []
        feasible_all = True
        for v in variants:
            c = grid[d, v]
            regret = (None if c.objective_value is None or references[v] is None
                      else round((sign * c.objective_value - references[v]) / scale, ROUND))
            regrets.append(regret)
            violations.append(c.constraint_violation)
            feasible_all &= c.feasible
            cells.append(CrossEvaluationCell(
                design=d, variant=v, feasible=c.feasible, objective_value=c.objective_value, regret=regret,
                constraint_violation=c.constraint_violation, metrics=c.metrics,
            ))
        max_regret[d] = None if any(r is None for r in regrets) else max(regrets)
        everywhere[d] = feasible_all
        worst[d] = None if any(x is None for x in violations) else max(violations)

    demand = {d: grid[d, variants[0]].material_demand or 0.0 for d in designs}
    robust, basis = None, None
    feasible = [d for d in designs if everywhere[d] and max_regret[d] is not None]
    if feasible:
        robust = min(feasible, key=lambda d: (max_regret[d], demand[d]))
        basis = "feasible_everywhere"
    else:
        candidates = [d for d in designs if worst[d] is not None]
        if candidates:
            robust = min(candidates, key=lambda d: (worst[d], max_regret[d] if max_regret[d] is not None else math.inf))
            basis = "least_violation"

    return CrossEvaluation(
        objective_metric=metric, objective_scale=scale, designs=list(designs), variants=list(variants),
        design_parameters={d: {k: round(float(x), ROUND) for k, x in p.items()} for d, p in designs.items()},
        cells=cells, max_regret=max_regret, feasible_everywhere=everywhere, worst_violation=worst,
        robust_design=robust, robust_basis=basis, simulation_count=simulation_count,
    )


async def run_cross_evaluation(base: OptimizationCreate, runs: Sequence[VariantRun]) -> CrossEvaluation:
    """Re-simulate every variant's optimum and the baseline garment under every variant."""
    done = completed_runs(runs)
    designs: dict[str, dict[str, float]] = {BASELINE_DESIGN: dict(done[0].result.baseline.parameters)}
    for run in done:
        designs[run.key] = dict(run.result.best.parameters)

    evaluators: dict[str, MaterialEvaluator] = {}
    control_runs = 0
    for run in done:
        preparation = await prepare_samples(run.request)
        evaluators[run.key] = MaterialEvaluator(run.request, preparation.samples)
        control_runs += len(preparation.samples)

    def evaluate(design: str, variant: str) -> CandidateEvaluation:
        evaluator = evaluators[variant]
        parameters = designs[design]
        return candidate_from(parameters, evaluator.evaluate(evaluator.vector(parameters)), evaluator.request)

    cross = build_cross_evaluation(base, designs, [r.key for r in done], evaluate)
    return cross.model_copy(update={
        "simulation_count": control_runs + sum(e.simulation_count for e in evaluators.values())
    })


# --------------------------------------------------------------------------
# Conclusions and warnings
# --------------------------------------------------------------------------

def _format_parameters(parameters: Mapping[str, float]) -> str:
    return ", ".join(f"{k} = {v:.3f}" for k, v in parameters.items())


def build_conclusions(
    outcomes: Sequence[VariantOutcome],
    parameters: Sequence[ParameterStability],
    requirements: Sequence[RequirementEnvelope],
    cross: CrossEvaluation | None,
) -> list[str]:
    lines: list[str] = []
    verdicts = {o.key: o.verdict for o in outcomes if o.verdict}
    distinct = sorted(set(verdicts.values()))
    if len(distinct) == 1:
        lines.append(f"Verdict '{distinct[0]}' in all {len(verdicts)} completed variants.")
    elif distinct:
        groups = "; ".join(
            f"{v} in {', '.join(k for k, x in verdicts.items() if x == v)}" for v in distinct
        )
        lines.append(f"The verdict depends on the assumptions: {groups}.")

    for p in parameters:
        if p.stable:
            lines.append(f"Best {p.name} is stable across variants: {p.minimum:.3f}–{p.maximum:.3f} "
                         f"({p.relative_spread:.0%} of its search range).")
        else:
            low_key = min(p.values, key=p.values.get)
            high_key = max(p.values, key=p.values.get)
            lines.append(f"Best {p.name} depends on the assumptions: {p.minimum:.3f} ({low_key}) to "
                         f"{p.maximum:.3f} ({high_key}), {p.relative_spread:.0%} of its search range.")
        if p.direction == "mixed":
            up = ", ".join(k for k, s in p.effect_signs.items() if s > 0)
            down = ", ".join(k for k, s in p.effect_signs.items() if s < 0)
            lines.append(f"Increasing {p.name} raises {p.effect_metric} in {up} but lowers it in {down}: "
                         f"the direction of the material recommendation for {p.name} is assumption-dependent.")

    for e in requirements:
        symbol = "≥" if e.demand_direction == "increasing" else "≤"
        if e.envelope is None:
            lines.append(f"No variant reaches a feasible {e.variable} on its requirement map.")
        elif e.unreachable_in:
            lines.append(f"{e.variable} {symbol} {e.envelope:.3f} meets the map constraints in every variant "
                         f"where they are reachable; not reachable in {', '.join(e.unreachable_in)}.")
        else:
            lines.append(f"{e.variable} {symbol} {e.envelope:.3f} meets the map constraints in all variants "
                         "(most demanding of the per-variant readings).")

    if cross is not None and cross.robust_design is not None:
        design = cross.robust_design
        parameters_text = _format_parameters(cross.design_parameters[design])
        if cross.robust_basis == "feasible_everywhere":
            lines.append(f"Robust design: '{design}' ({parameters_text}) is feasible in every variant with the "
                         f"smallest worst-case regret ({cross.max_regret[design]:.3g} objective-scale units).")
        else:
            lines.append(f"No candidate design is feasible in every variant; '{design}' ({parameters_text}) has "
                         f"the smallest worst-case constraint violation ({cross.worst_violation[design]:.3g}).")
    return lines


def build_warnings(
    base: OptimizationCreate,
    runs: Sequence[VariantRun],
    outcomes: Sequence[VariantOutcome],
    cross: CrossEvaluation | None,
) -> list[str]:
    warnings: list[str] = []
    missing = [r.key for r in runs if r.result is None]
    if missing:
        warnings.append(f"variants without a result are excluded: {', '.join(missing)}")

    by_signature: dict[str, list[str]] = {}
    for run in runs:
        by_signature.setdefault(setup_signature(run.request), []).append(run.key)
    for keys in by_signature.values():
        if len(keys) > 1:
            warnings.append(f"variants {', '.join(keys)} have identical environment and person; "
                            "they add no information")

    for run in runs:
        if ("ground_soil_conductance_w_m2k" in run.variant.environment_overrides
                and run.request.environment_assumptions.mean_radiant_temperature_method != "ground_energy_balance"):
            warnings.append(f"variant {run.key} changes the soil conductance, which only ground_energy_balance uses")

    if base.requirement_map is not None:
        warnings.append("requirement maps fix the other variables at each variant's own optimum; the envelope "
                        "combines maps with different anchors")
    if base.objective.metric == "material_demand":
        warnings.append("objective is material_demand: regret compares material demand only; "
                        "the physics enters through feasibility")

    versions = {r.result.model_version for r in completed_runs(runs)}
    if len(versions) > 1:
        warnings.append(f"variants were computed with different model versions: {sorted(versions)}")

    if cross is not None:
        cells = {(c.design, c.variant): c for c in cross.cells}
        for outcome in outcomes:
            cell = cells.get((outcome.key, outcome.key))
            if cell is None or cell.objective_value is None or outcome.best_objective is None:
                continue
            if abs(cell.objective_value - outcome.best_objective) > REPRODUCTION_TOLERANCE * max(1.0, abs(outcome.best_objective)):
                warnings.append(f"cross-evaluation does not reproduce the optimum of {outcome.key} "
                                f"({cell.objective_value:.6g} vs {outcome.best_objective:.6g}); check weather cache")
    return warnings


def build_robustness_result(
    study: RobustnessStudyCreate,
    runs: Sequence[VariantRun],
    cross: CrossEvaluation | None,
    started: float | None = None,
) -> RobustnessResult:
    base = study.base
    outcomes = summarize_outcomes(runs)
    parameters = parameter_stability(base, runs, study.stability_tolerance_fraction)
    requirements = requirement_envelopes(base, runs)
    verdicts = {o.key: o.verdict for o in outcomes if o.verdict}
    return RobustnessResult(
        objective_metric=base.objective.metric,
        objective_sense=base.objective.sense,
        outcomes=outcomes,
        completed_variant_count=len(completed_runs(runs)),
        verdicts=verdicts,
        verdict_consistent=len(set(verdicts.values())) <= 1,
        parameters=parameters,
        requirements=requirements,
        cross_evaluation=cross,
        conclusions=build_conclusions(outcomes, parameters, requirements, cross),
        warnings=build_warnings(base, runs, outcomes, cross),
        model_version=MODEL_VERSION,
        elapsed_seconds=round(perf_counter() - started, 3) if started is not None else 0.0,
    )
```

### File: `backend/app/services/optimization/robustness_export.py`
```python
"""ZIP export of a robustness study (Stage 17)."""

from __future__ import annotations

import csv
import io
import json
import zipfile
from typing import Any

from app.schemas.robustness import RobustnessStudyDetail


def _csv(header: list[str], rows: list[list[Any]]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(header)
    writer.writerows(rows)
    return output.getvalue()


def variants_csv(detail: RobustnessStudyDetail) -> str:
    result = detail.result
    names = [v.name for v in detail.request.base.variables]
    rows = [[o.key, o.label, o.optimization_id, o.status, o.verdict, o.best_objective, o.best_feasible,
             o.best_material_demand, o.required_x, o.required_y, o.environment_label,
             *[o.best_parameters.get(n) for n in names]] for o in result.outcomes]
    return _csv(["variant", "label", "optimization_id", "status", "verdict", "best_objective", "best_feasible",
                 "material_demand", "required_x", "required_y", "environment", *names], rows)


def parameters_csv(detail: RobustnessStudyDetail) -> str:
    rows = [[p.name, variant, value, p.effect_signs.get(variant), p.relative_spread, p.stable, p.direction]
            for p in detail.result.parameters for variant, value in p.values.items()]
    return _csv(["variable", "variant", "best_value", "effect_sign", "relative_spread", "stable", "direction"], rows)


def cross_csv(detail: RobustnessStudyDetail) -> str | None:
    cross = detail.result.cross_evaluation
    if cross is None:
        return None
    rows = [[c.design, c.variant, c.feasible, c.objective_value, c.regret, c.constraint_violation]
            for c in cross.cells]
    return _csv(["design", "variant", "feasible", "objective_value", "regret", "constraint_violation"], rows)


def readme(detail: RobustnessStudyDetail) -> str:
    result = detail.result
    base = detail.request.base
    lines = [
        f"# {detail.name}", "",
        f"- Study `{detail.id}`, status {detail.status}, model {result.model_version}",
        f"- City {base.city_id}, year {base.year}, months {base.months}",
        f"- Objective: {result.objective_sense} `{result.objective_metric}`",
        f"- Variants: {', '.join(v.key for v in detail.request.variants)}", "",
        "## Conclusions", "", *[f"- {c}" for c in result.conclusions], "",
        "## Warnings", "", *([f"- {w}" for w in result.warnings] or ["- none"]), "",
        "Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.",
        "Every number is a physics result; variants differ only in environment assumptions and person.",
    ]
    return "\n".join(lines) + "\n"


def build_robustness_export_zip(detail: RobustnessStudyDetail) -> bytes:
    if detail.result is None:
        raise ValueError("robustness study has no result")
    memory = io.BytesIO()
    with zipfile.ZipFile(memory, mode="w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("README.md", readme(detail))
        archive.writestr("variants.csv", variants_csv(detail))
        archive.writestr("parameters.csv", parameters_csv(detail))
        cross = cross_csv(detail)
        if cross is not None:
            archive.writestr("cross-evaluation.csv", cross)
        archive.writestr("result.json", json.dumps(detail.model_dump(mode="json"), indent=2, ensure_ascii=False))
    return memory.getvalue()
```

### File: `backend/app/services/optimization/robustness_jobs.py`
```python
"""ORM -> response conversion for robustness studies."""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.optimization_job import OptimizationJob
from app.models.robustness import RobustnessStudy
from app.schemas.robustness import (
    RobustnessChild,
    RobustnessResult,
    RobustnessStudyCreate,
    RobustnessStudyDetail,
    RobustnessStudyResponse,
)

TERMINAL_STUDY = frozenset({"completed", "partial_completed", "failed", "cancelled"})


def study_children(session: Session, study_id: str) -> list[OptimizationJob]:
    return list(session.scalars(
        select(OptimizationJob)
        .where(OptimizationJob.robustness_study_id == study_id)
        .order_by(OptimizationJob.created_at, OptimizationJob.id)
    ).all())


def study_to_response(study: RobustnessStudy) -> RobustnessStudyResponse:
    return RobustnessStudyResponse(
        id=study.id, name=study.name, status=study.status, stage=study.stage, progress=study.progress,
        variant_count=len((study.request_json or {}).get("variants", [])),
        error_message=study.error_message, created_at=study.created_at, updated_at=study.updated_at,
        started_at=study.started_at, completed_at=study.completed_at,
        cancel_requested_at=study.cancel_requested_at,
    )


def study_to_detail(study: RobustnessStudy, children: list[OptimizationJob]) -> RobustnessStudyDetail:
    request = RobustnessStudyCreate.model_validate(study.request_json)
    labels = {v.key: v.label for v in request.variants}
    # Children are inserted in one transaction, so created_at is identical (PostgreSQL now() is the
    # transaction start) and the uuid tie-break is random. Order by the request instead.
    order = {v.key: i for i, v in enumerate(request.variants)}
    ordered = sorted(children, key=lambda job: (order.get(job.variant_key or "", len(order)), job.id))
    return RobustnessStudyDetail(
        **study_to_response(study).model_dump(),
        request=request,
        children=[
            RobustnessChild(
                optimization_id=job.id, variant_key=job.variant_key,
                label=labels.get(job.variant_key or "", job.variant_key or "?"),
                status=job.status, stage=job.stage, progress=job.progress,
                evaluation_count=job.evaluation_count or 0,
                verdict=(job.result_json or {}).get("verdict"),
            )
            for job in ordered
        ],
        result=None if study.result_json is None else RobustnessResult.model_validate(study.result_json),
    )
```

### File: `backend/app/services/optimization/runner.py`
```python
"""Differential evolution over the decision vector (scipy)."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Protocol, Sequence

import numpy as np
from scipy.optimize import LinearConstraint, differential_evolution

from app.schemas.optimization import EvaluationMetrics, GenerationRecord, OptimizationCreate
from app.services.optimization.objective import ObjectiveFunction, is_feasible, objective_value
from app.services.optimization.search_space import SearchSpace, build_search_space


class OptimizationCancelled(Exception):
    pass


class Evaluator(Protocol):
    evaluation_count: int

    def evaluate(self, x: Sequence[float]) -> EvaluationMetrics | None: ...
    def parameters(self, x: Sequence[float]) -> dict[str, float]: ...


@dataclass
class DifferentialEvolutionOutcome:
    x: np.ndarray
    fun: float
    message: str
    generations: int
    history: list[GenerationRecord] = field(default_factory=list)


def run_differential_evolution(
    evaluator: Evaluator,
    request: OptimizationCreate,
    *,
    space: SearchSpace | None = None,
    objective: ObjectiveFunction | None = None,
    on_generation: Callable[[GenerationRecord], None] | None = None,
    init: np.ndarray | None = None,           # Stage 15
    max_generations: int | None = None,       # Stage 21: physics polish inside the trust region
) -> DifferentialEvolutionOutcome:
    space = space or build_search_space(request)
    objective = objective or ObjectiveFunction(request)
    history: list[GenerationRecord] = []

    def fun(x: np.ndarray) -> float:
        return objective(evaluator.evaluate(x), evaluator.parameters(x))

    def callback(intermediate_result) -> None:
        x = np.asarray(intermediate_result.x, dtype=float)
        metrics = evaluator.evaluate(x)  # memoised; no extra physics
        parameters = evaluator.parameters(x)
        record = GenerationRecord(
            generation=len(history) + 1,
            penalised_objective=float(intermediate_result.fun),
            best_parameters=parameters,
            best_metric_value=(
                None if metrics is None else objective_value(metrics, parameters, request)
            ),
            best_feasible=is_feasible(metrics, request),
            evaluation_count=evaluator.evaluation_count,
        )
        history.append(record)
        if on_generation is not None:
            on_generation(record)  # may raise OptimizationCancelled

    constraints = ()
    if space.linear_pairs:
        matrix = np.zeros((len(space.linear_pairs), len(space.names)))
        for row, (i, j) in enumerate(space.linear_pairs):
            matrix[row, i] = matrix[row, j] = 1.0
        constraints = (LinearConstraint(matrix, -np.inf, 1.0),)

    # Stage 10: the objective is normalised (order one, reference = baseline),
    # so convergence is purely absolute. tol=0 removes the relative term that
    # stopped earlier runs after one generation on a ~39.5 C objective.
    result = differential_evolution(
        fun,
        bounds=list(zip(space.lower, space.upper)),
        constraints=constraints,
        popsize=request.population_multiplier,
        maxiter=request.max_generations if max_generations is None else max_generations,
        rng=np.random.default_rng(request.seed),
        init=init if init is not None else "latinhypercube",
        updating="immediate",
        polish=False,
        tol=0.0,
        atol=request.convergence_tolerance,
        callback=callback,
    )

    return DifferentialEvolutionOutcome(
        x=np.asarray(result.x, dtype=float),
        fun=float(result.fun),
        message=str(result.message),
        generations=len(history),
        history=history,
    )
```

### File: `backend/app/services/optimization/search_space.py`
```python
"""Decision-variable bounds and optical energy constraints x_a + x_b <= 1.

Pairs
-----
* solar:   rho_sol + tau_sol <= 1                          (always)
* gray IR: eps + tau_IR <= 1                               (gray studies)
* band IR: eps_W + tau_IR <= 1 and eps_N + tau_IR <= 1     (selective studies)

A study is "selective" when a band emissivity is a decision variable or the
base garment already carries infrared_emissivity_window. The gray pair is then
implied (eps is a convex combination of eps_W and eps_N) and is not applied.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from app.schemas.optimization import EMISSIVITY_BAND_VARIABLES, OptimizationCreate
from app.services.optimization.variables import demand_direction, variable_value


SOLAR_PAIRS: tuple[tuple[str, str], ...] = (("solar_reflectance", "solar_transmittance"),)
GRAY_IR_PAIRS: tuple[tuple[str, str], ...] = (("infrared_emissivity", "infrared_transmittance"),)
BAND_IR_PAIRS: tuple[tuple[str, str], ...] = (
    ("infrared_emissivity_window", "infrared_transmittance"),
    ("infrared_emissivity_outside_window", "infrared_transmittance"),
)

LOWER_BOUND_SUM_TOLERANCE = 1e-9


@dataclass(frozen=True)
class SearchSpace:
    names: tuple[str, ...]
    lower: np.ndarray
    upper: np.ndarray
    # Index pairs (i, j) with x_i + x_j <= 1 (both are decision variables).
    linear_pairs: tuple[tuple[int, int], ...]
    directions: tuple[str, ...]

    def index(self, name: str) -> int:
        return self.names.index(name)

    def span(self, name: str) -> float:
        i = self.index(name)
        return float(self.upper[i] - self.lower[i])

    def least_demanding_bound(self, name: str) -> float:
        i = self.index(name)
        return float(self.lower[i] if self.directions[i] == "increasing" else self.upper[i])

    def most_demanding_bound(self, name: str) -> float:
        i = self.index(name)
        return float(self.upper[i] if self.directions[i] == "increasing" else self.lower[i])


def is_selective_study(request: OptimizationCreate) -> bool:
    names = {v.name for v in request.variables}
    return bool(EMISSIVITY_BAND_VARIABLES & names) or (
        request.base_material.infrared_emissivity_window is not None
    )

GROUND_IR_PAIRS: tuple[tuple[str, str], ...] = (
    ("infrared_emissivity_ground_facing", "infrared_transmittance"),
)

def has_ground_facing_zone(request: OptimizationCreate) -> bool:
    names = {v.name for v in request.variables}
    return "infrared_emissivity_ground_facing" in names or (
        request.base_material.infrared_emissivity_ground_facing is not None
    )

def build_search_space(request: OptimizationCreate) -> SearchSpace:
    names = tuple(v.name for v in request.variables)
    lower = {v.name: float(v.lower) for v in request.variables}
    upper = {v.name: float(v.upper) for v in request.variables}
    base = request.base_material
    pairs: list[tuple[int, int]] = []

    for a, b in optical_pairs(request):
        has_a, has_b = a in upper, b in upper
        if has_a and has_b:
            pairs.append((names.index(a), names.index(b)))
        elif has_a:
            upper[a] = min(upper[a], 1.0 - variable_value(base, b))
        elif has_b:
            upper[b] = min(upper[b], 1.0 - variable_value(base, a))

        if has_a and has_b and lower[a] + lower[b] > 1.0 + LOWER_BOUND_SUM_TOLERANCE:
            raise ValueError(f"lower bounds of {a} and {b} already sum above 1")

    for name in names:
        if lower[name] >= upper[name]:
            raise ValueError(
                f"{name}: no feasible range left after applying the optical "
                f"energy constraint with the fixed base material "
                f"(lower {lower[name]}, effective upper {upper[name]:.4f})"
            )

    return SearchSpace(
        names=names,
        lower=np.asarray([lower[n] for n in names], dtype=float),
        upper=np.asarray([upper[n] for n in names], dtype=float),
        linear_pairs=tuple(pairs),
        directions=tuple(demand_direction(v) for v in request.variables),
    )


def optical_pairs(request: OptimizationCreate) -> tuple[tuple[str, str], ...]:
    pairs = SOLAR_PAIRS + (BAND_IR_PAIRS if is_selective_study(request) else GRAY_IR_PAIRS)
    return pairs + (GROUND_IR_PAIRS if has_ground_facing_zone(request) else ())
```

### File: `backend/app/services/optimization/service.py`
```python
"""End-to-end optimization (Stage 10).

Order: baseline -> differential evolution -> corners + most demanding design
-> requirement map -> best point -> sensitivity -> warnings -> verdict.
"""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from itertools import product
from time import perf_counter

from app.schemas.optimization import (
    CandidateEvaluation,
    EvaluationMetrics,
    OptimizationCreate,
    OptimizationEstimate,
    OptimizationResult,
    ParameterSensitivity,
    RequirementMapResult,
    SkippedOptimizationSample,
    SurrogateSearchReport,
)
from app.services.optimization.evaluator import MaterialEvaluator, PreparationReport
from app.services.optimization.objective import (
    METRIC_SCALES,
    ObjectiveFunction,
    constraint_excess,
    constraint_label,
    constraint_violation,
    is_feasible,
    material_demand,
    objective_value,
)
from app.services.optimization.requirement_map import build_requirement_map
from app.services.optimization.runner import run_differential_evolution
from app.services.optimization.search_space import SearchSpace, build_search_space
from app.services.reproducibility import parameter_fingerprint
from app.services.two_node import MODEL_VERSION


Reporter = Callable[..., None]  # (progress=, stage=, history_record=, force=)

SENSITIVITY_STEP_FRACTION = 0.05
BOUND_TOLERANCE_FRACTION = 1e-3
PLATEAU_WARNING_FRACTION = 0.2
SATURATION_REACH_FRACTION = 0.25
FLAT_OBJECTIVE_FRACTION = 0.01

EFFECT_METRICS: tuple[str, ...] = (
    "mean_skin_temperature_c",
    "peak_skin_temperature_c",
    "peak_core_temperature_c",
    "skin_exceedance_fraction",
    "core_exceedance_fraction",
    "skin_excess_degree_hours",
    "core_excess_degree_hours",
    "mean_skin_cooling_c",
    "mean_core_cooling_c",
    "mean_set_temperature_c",
    "peak_set_temperature_c",
    "mean_set_cooling_c",
    "set_discomfort_degree_hours",
    "set_cold_degree_hours",
    "mean_comfort_benefit_degree_hours",
    "mean_environmental_heat_load_w_m2",
    "mean_heat_load_reduction_w_m2",
    "mean_sweat_loss_g",
    "peak_dehydration_percent",
)


# --------------------------------------------------------------------------
# Estimate
# --------------------------------------------------------------------------

def physics_de_budget(request: OptimizationCreate) -> int:
    return request.population_multiplier * len(request.variables) * (request.max_generations + 1)


def assisted_budgets(request: OptimizationCreate) -> tuple[int, int]:
    """(assisted physics evaluations, polish physics evaluations), upper bounds."""
    assist = request.surrogate_assist
    assisted = min(assist.physics_budget, assist.max_rounds * assist.infill_per_round)
    polish = 0 if assist.polish_generations == 0 else (
        max(5, assist.polish_population_multiplier * len(request.variables)) * (assist.polish_generations + 1)
    )
    return assisted, polish


def estimate_optimization(request: OptimizationCreate) -> OptimizationEstimate:
    n = len(request.variables)
    population = request.population_multiplier * n
    physics_optimizer = physics_de_budget(request)
    assisted = request.search_mode == "surrogate_assisted"
    optimizer = sum(assisted_budgets(request)) if assisted else physics_optimizer
    grid = request.requirement_map.resolution ** 2 if request.requirement_map else 0
    corners = 2 ** n
    sensitivity = 2 * n
    city_count = len(request.effective_city_ids)
    variant_count = len(request.assumption_variants) if request.assumption_variants else 1
    samples = (
        variant_count
        * city_count
        * sum(request.samples_per_month(m, y) for y, m in request.year_months)
    )
    context = samples if assisted else 0
    candidates = optimizer + grid + corners + sensitivity + 2
    return OptimizationEstimate(
        variable_count=n,
        population_size=population,
        optimizer_evaluation_budget=optimizer,
        requirement_map_evaluations=grid,
        sample_count=samples,
        thermal_simulation_budget=candidates * samples + samples + context,
        weather_requests=variant_count * city_count * len(request.year_months),
        corner_evaluations=corners,
        sensitivity_evaluations=sensitivity,
        search_mode=request.search_mode,
        physics_de_evaluation_budget=physics_optimizer,
        surrogate_context_simulations=context,
    )


# --------------------------------------------------------------------------
# Candidates and ranking
# --------------------------------------------------------------------------

def candidate_from(
    parameters: dict[str, float],
    metrics: EvaluationMetrics | None,
    request: OptimizationCreate,
    *,
    per_city_metrics: dict[str, EvaluationMetrics] | None = None,
    per_variant_metrics: dict[str, EvaluationMetrics] | None = None,
) -> CandidateEvaluation:
    rounded = {k: round(float(v), 6) for k, v in parameters.items()}
    demand = round(material_demand(parameters, request), 6)
    if metrics is None:
        return CandidateEvaluation(
            parameters=rounded, metrics=None, objective_value=None,
            constraint_violation=None, feasible=False, material_demand=demand,
        )
    return CandidateEvaluation(
        parameters=rounded,
        metrics=metrics,
        objective_value=objective_value(metrics, parameters, request),
        constraint_violation=round(constraint_violation(metrics, request.constraints), 6),
        feasible=is_feasible(metrics, request),
        constraint_excess=constraint_excess(metrics, request.constraints),
        material_demand=demand,
        per_city_metrics=per_city_metrics,
        per_variant_metrics=per_variant_metrics,
    )


def evaluate_candidate(
    evaluator: MaterialEvaluator,
    request: OptimizationCreate,
    parameters: dict[str, float],
) -> CandidateEvaluation:
    metrics = evaluator.evaluate(evaluator.vector(parameters))
    return candidate_from(
        parameters,
        metrics,
        request,
        per_city_metrics=evaluator.per_city_metrics(parameters) if metrics is not None else None,
        per_variant_metrics=evaluator.per_variant_metrics(parameters) if metrics is not None else None,
    )


def candidate_rank(candidate: CandidateEvaluation, request: OptimizationCreate) -> tuple:
    """Lower is better: feasible first, then violation, objective, demand."""
    if candidate.metrics is None or candidate.objective_value is None:
        return (2, math.inf, math.inf, math.inf)
    sign = -1.0 if request.objective.sense == "maximize" else 1.0
    objective = round(sign * candidate.objective_value, 9)
    demand = candidate.material_demand or 0.0
    if candidate.feasible:
        return (0, 0.0, objective, demand)
    return (1, candidate.constraint_violation or 0.0, objective, demand)


def rank_points(
    points: Sequence[tuple[dict[str, float], EvaluationMetrics]],
    request: OptimizationCreate,
) -> CandidateEvaluation | None:
    candidates = [candidate_from(p, m, request) for p, m in points]
    if not candidates:
        return None
    return min(candidates, key=lambda c: candidate_rank(c, request))


def best_evaluated(evaluator: MaterialEvaluator, request: OptimizationCreate) -> CandidateEvaluation | None:
    chosen = rank_points(evaluator.cached_points(), request)
    if chosen is not None and chosen.metrics is not None:
        updates: dict = {}
        if chosen.per_city_metrics is None:
            per_city = evaluator.per_city_metrics(chosen.parameters)
            if per_city is not None:
                updates["per_city_metrics"] = per_city
        if chosen.per_variant_metrics is None:
            per_variant = evaluator.per_variant_metrics(chosen.parameters)
            if per_variant is not None:
                updates["per_variant_metrics"] = per_variant
        if updates:
            chosen = chosen.model_copy(update=updates)
    return chosen


def corner_parameters(space: SearchSpace) -> list[dict[str, float]]:
    """All 2^n corners of the (tightened) search box."""
    return [
        dict(zip(space.names, map(float, combo)))
        for combo in product(*[(lo, hi) for lo, hi in zip(space.lower, space.upper)])
    ]


def most_demanding_parameters(space: SearchSpace) -> dict[str, float]:
    return {name: space.most_demanding_bound(name) for name in space.names}


# --------------------------------------------------------------------------
# Sensitivity
# --------------------------------------------------------------------------

def sensitivity_analysis(
    evaluator: MaterialEvaluator,
    space: SearchSpace,
    best_parameters: dict[str, float],
) -> list[ParameterSensitivity]:
    """Central difference at the optimum, scaled to each variable's full range.

    A probe that is physically impossible falls back to the centre point, so the
    estimate degrades to a one-sided difference instead of being dropped.
    """
    center = evaluator.evaluate(evaluator.vector(best_parameters))
    if center is None:
        return []

    out: list[ParameterSensitivity] = []
    for i, name in enumerate(space.names):
        lower, upper = float(space.lower[i]), float(space.upper[i])
        span = upper - lower
        x = float(best_parameters[name])
        step = SENSITIVITY_STEP_FRACTION * span

        probes: list[tuple[float, EvaluationMetrics]] = []
        for value in (max(lower, x - step), min(upper, x + step)):
            metrics = evaluator.evaluate(evaluator.vector({**best_parameters, name: value}))
            probes.append((value, metrics) if metrics is not None else (x, center))

        (x_low, m_low), (x_high, m_high) = probes
        if x_high - x_low <= 1e-12:
            continue

        effects: dict[str, float] = {}
        for metric in EFFECT_METRICS:
            a, b = getattr(m_low, metric), getattr(m_high, metric)
            if a is None or b is None:
                continue
            effects[metric] = round((b - a) / (x_high - x_low) * span, 6)

        out.append(ParameterSensitivity(
            name=name, probe_low=round(x_low, 6), probe_high=round(x_high, 6),
            full_range_effects=effects,
        ))
    return out


def total_reach(sensitivities: list[ParameterSensitivity], metric: str) -> float:
    """Linearised upper bound on how far the search box can move ``metric``."""
    return sum(abs(s.full_range_effects.get(metric, 0.0)) for s in sensitivities)


# --------------------------------------------------------------------------
# Warnings and verdict
# --------------------------------------------------------------------------

def build_warnings(
    request: OptimizationCreate,
    space: SearchSpace,
    best: CandidateEvaluation,
    baseline: CandidateEvaluation,
    most_demanding: CandidateEvaluation | None,
    requirement_map: RequirementMapResult | None,
    sensitivities: list[ParameterSensitivity],
) -> list[str]:
    warnings: list[str] = []

    # 1. Optimum on a bound.
    at_lower_bound: set[str] = set()
    for i, name in enumerate(space.names):
        span = float(space.upper[i] - space.lower[i])
        x = best.parameters.get(name)
        if x is None:
            continue
        if abs(x - space.lower[i]) <= BOUND_TOLERANCE_FRACTION * span:
            at_lower_bound.add(name)
            warnings.append(
                f"best {name} sits at its lower search bound ({space.lower[i]:g}); "
                "the optimum may lie outside the searched range"
            )
        elif abs(x - space.upper[i]) <= BOUND_TOLERANCE_FRACTION * span:
            warnings.append(
                f"best {name} sits at its upper search bound ({space.upper[i]:g}); "
                "the optimum may lie outside the searched range"
            )

    # 2. Constraints out of reach / saturated threshold metrics.
    for constraint in request.constraints:
        label = constraint_label(constraint)
        excess = best.constraint_excess.get(label, 0.0)
        if excess <= 0:
            continue
        reach = total_reach(sensitivities, constraint.metric)
        if reach < excess:
            warnings.append(
                f"{label}: violated by {excess:.4g}, but the whole search range moves "
                f"{constraint.metric} by only about {reach:.4g} (linearised at the "
                "optimum); the target is out of reach of the selected variables"
            )
        if constraint.metric.endswith("exceedance_fraction") and reach < SATURATION_REACH_FRACTION * excess:
            replacement = constraint.metric.replace("exceedance_fraction", "excess_degree_hours")
            warnings.append(
                f"{constraint.metric} is saturated: the threshold is crossed in almost "
                f"the whole design space, so the metric has no usable gradient. Use "
                f"{replacement}, which keeps one."
            )

    # 3. Flat objective.
    if request.objective.metric != "material_demand" and sensitivities:
        reach = total_reach(sensitivities, request.objective.metric)
        if reach < FLAT_OBJECTIVE_FRACTION * METRIC_SCALES[request.objective.metric]:
            warnings.append(
                f"objective {request.objective.metric} is flat over the search range "
                f"(total linearised effect {reach:.3g}); the reported optimum is arbitrary"
            )

    # 4. Non-monotone performance.
    if (
        request.objective.metric != "material_demand"
        and most_demanding is not None
        and most_demanding.objective_value is not None
        and best.objective_value is not None
        and best.feasible == most_demanding.feasible
    ):
        sign = -1.0 if request.objective.sense == "maximize" else 1.0
        margin = 1e-6 * METRIC_SCALES[request.objective.metric]
        if sign * best.objective_value < sign * most_demanding.objective_value - margin:
            warnings.append(
                "best beats the most demanding design: performance is non-monotone in "
                "at least one variable (check demand directions and the trends below)"
            )

    # 5. Requirement map readings.
    if requirement_map is not None:
        for axis, variable, trend, required in (
            ("x", requirement_map.x_variable, requirement_map.objective_trend_x,
             requirement_map.required_x_at_best_y),
            ("y", requirement_map.y_variable, requirement_map.objective_trend_y,
             requirement_map.required_y_at_best_x),
        ):
            if trend == "mixed":
                warnings.append(
                    f"map metric is non-monotone along {variable}; requirement readings "
                    "are least-demanding feasible values, not thresholds"
                )
            elif trend == "worsens":
                warnings.append(
                    f"performance worsens as {variable} becomes more demanding; its "
                    "demand_direction is probably inverted for this scenario"
                )
            if required is not None and abs(required - space.least_demanding_bound(variable)) <= 1e-9:
                warnings.append(
                    f"{variable} requirement reads at its least demanding bound "
                    f"({required:g}): the true requirement lies beyond the searched range"
                )
        if (requirement_map.plateau_fraction or 0.0) > PLATEAU_WARNING_FRACTION:
            warnings.append(
                f"{requirement_map.plateau_fraction:.0%} of map cells share the minimum; "
                "ties are resolved towards the least demanding design"
            )

    # 6. Baseline tie.
    if all(abs(best.parameters[k] - baseline.parameters.get(k, math.nan)) < 1e-6 for k in best.parameters):
        warnings.append("best equals the baseline garment")

    # 7. Mean radiant temperature proxy (ADR 0007, ADR 0008).
    method = request.environment_assumptions.mean_radiant_temperature_method
    ir_names = {"infrared_emissivity", "infrared_emissivity_window", "infrared_emissivity_outside_window", "infrared_emissivity_ground_facing"}
    if method == "air_plus_solar_linear" and ir_names & set(space.names):
        warnings.append(
            "air_plus_solar_linear adds a GHI term to the non-sky longwave temperature although "
            "body shortwave is computed explicitly, so the sun is counted twice and hot "
            "surroundings are over-stated (ADR 0008). Infrared conclusions should be checked "
            "with mean_radiant_temperature_method = ground_energy_balance."
        )
        for name in ("infrared_emissivity", "infrared_emissivity_outside_window"):
            if name in at_lower_bound:
                warnings.append(
                    f"low {name} is favoured under the double-counting proxy; do not report "
                    "this without the ground_energy_balance rerun"
                )

    # 8. Two-zone garments (ADR 0010).
    if "infrared_emissivity_ground_facing" in space.names:
        s = request.environment_assumptions.zone_view_separation
        if s < 0.05:
            warnings.append(
                "zone_view_separation is ~0: both zones see the same radiant field, so only "
                "the area-weighted emissivity is identifiable; ground-facing and sky-facing "
                "values are not separately meaningful"
            )
        warnings.append(
            f"the ground-facing emissivity requirement depends on the assumed "
            f"zone_view_separation = {s:g} (not measured, ADR 0010); report it together "
            "with the separation sweep of experiment L2"
        )
        
    return warnings


def _verdict(
    request: OptimizationCreate,
    best: CandidateEvaluation,
    most_demanding: CandidateEvaluation | None,
) -> tuple[str, str]:
    metric = request.objective.metric
    value = "n/a" if best.objective_value is None else f"{best.objective_value:.4f}"
    if not request.constraints:
        return "unconstrained", f"No constraints were given; best {metric} = {value}."
    if best.feasible:
        return "feasible", (
            f"All constraints satisfied. Best {metric} = {value} "
            f"(material demand {best.material_demand:.3f})."
        )

    excess = "; ".join(f"{k} (+{v:.4g})" for k, v in best.constraint_excess.items() if v > 0)
    text = (
        "No candidate inside the bounds satisfies the constraints. Smallest normalised "
        f"violation {best.constraint_violation:.4f}: {excess}."
    )
    if most_demanding is not None and most_demanding.metrics is not None and not most_demanding.feasible:
        text += (
            " The most demanding design is also infeasible: the target is beyond the "
            "passive limit of this model for this climate, activity and garment."
        )
    return "infeasible", text


# --------------------------------------------------------------------------
# Orchestration
# --------------------------------------------------------------------------

def execute_optimization(
    request: OptimizationCreate,
    evaluator: MaterialEvaluator,
    preparation: PreparationReport,
    *,
    report: Reporter | None = None,
    initial_population=None,              # Stage 15
    initialization: dict | None = None,   # Stage 15
    search=None,                          # Stage 21: AssistedSearch | None
    search_report: SurrogateSearchReport | None = None,
) -> OptimizationResult:
    started = perf_counter()

    def progress(value: int, stage: str, **extra) -> None:
        if report is not None:
            report(progress=value, stage=stage, **extra)

    space = build_search_space(request)

    # 1. Baseline; it is also the reference of the normalised objective.
    progress(20, "evaluating_baseline", force=True)
    baseline = evaluate_candidate(evaluator, request, evaluator.base_parameters())
    reference = (
        baseline.objective_value
        if baseline.objective_value is not None and request.objective.metric != "material_demand"
        else 0.0
    )
    objective = ObjectiveFunction(request, reference=reference)

    # 2. Search: physics DE, or surrogate rounds + physics polish.
    generations = search.planned_generations if search is not None else request.max_generations

    def on_generation(record) -> None:
        progress(
            20 + round(64 * min(record.generation, generations) / max(1, generations)),
            f"generation_{record.generation}", history_record=record, force=True,
        )

    if search is not None:
        progress(21, "surrogate_assisted_search", force=True)
        outcome, search_report = search.run(
            evaluator, request, space=space, objective=objective, on_generation=on_generation,
        )
    else:
        outcome = run_differential_evolution(
            evaluator, request, space=space, objective=objective,
            on_generation=on_generation, init=initial_population,
        )


    # 3. Corners and the most demanding design (populate the cache).
    progress(84, "evaluating_corners", force=True)
    corners = [evaluate_candidate(evaluator, request, p) for p in corner_parameters(space)]
    corner_best = min(corners, key=lambda c: candidate_rank(c, request))
    most_demanding = evaluate_candidate(evaluator, request, most_demanding_parameters(space))

    anchor = best_evaluated(evaluator, request) or evaluate_candidate(
        evaluator, request, evaluator.parameters(outcome.x)
    )

    # 4. Requirement map with the other variables at the current optimum.
    requirement_map = None
    if request.requirement_map is not None:
        progress(86, "building_requirement_map", force=True)
        requirement_map = build_requirement_map(
            evaluator,
            request,
            anchor.parameters,
            space=space,
            on_cell=lambda done, total: progress(
                86 + round(10 * done / total), "building_requirement_map"
            ),
        )

    # 5. Final reported point over everything evaluated so far.
    best = best_evaluated(evaluator, request) or anchor

    # 6. Sensitivity at that point (probes do not change ``best``).
    progress(97, "sensitivity_analysis", force=True)
    sensitivities = sensitivity_analysis(evaluator, space, best.parameters)

    warnings = build_warnings(
        request, space, best, baseline, most_demanding, requirement_map, sensitivities
    )
    if initialization is not None:
        predicted_best = initialization.get("predicted_best")
        if predicted_best:
            metrics = evaluator.evaluate(evaluator.vector(predicted_best["parameters"]))
            initialization["predicted_best_physics"] = (
                None if metrics is None
                else {k: getattr(metrics, k) for k in predicted_best["predicted"]}
            )
        warnings += list(initialization.get("warnings", []))
    if search_report is not None:
        warnings += list(search_report.warnings)
    verdict, message = _verdict(request, best, most_demanding)

    return OptimizationResult(
        verdict=verdict,
        message=message,
        objective=request.objective,
        constraints=request.constraints,
        best=best,
        baseline=baseline,
        optical_upper_bound=most_demanding,
        best_corner=corner_best,
        requirement_map=requirement_map,
        sample_count=len(preparation.samples),
        skipped_samples=[SkippedOptimizationSample.model_validate(s) for s in preparation.skipped],
        weather_payload_sha256=preparation.weather_payload_sha256,
        evaluation_count=evaluator.evaluation_count,
        simulation_count=(evaluator.simulation_count + len(preparation.samples)
                          + (search_report.anchor_simulations if search_report is not None else 0)),
        generations=outcome.generations,
        algorithm=request.algorithm,
        algorithm_message=outcome.message,
        elapsed_seconds=round(perf_counter() - started, 3),
        model_version=MODEL_VERSION,
        parameter_fingerprint=parameter_fingerprint(request.environment_assumptions),
        warnings=warnings,
        sensitivities=sensitivities,
        objective_reference=reference,
        objective_scale=objective.scale,
        initialization=initialization,
        search=search_report,
        variant_breakdown=best.per_variant_metrics,
    )
```

### File: `backend/app/services/optimization/surrogate_assist.py`
```python
"""Surrogate-assisted inverse design (Stage 21, ADR 0021)."""

from __future__ import annotations

import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass, replace

import numpy as np
import pandas as pd
from scipy.optimize import differential_evolution
from scipy.stats import qmc

from app.schemas.optimization import (
    CityAggregation,
    EvaluationMetrics,
    GenerationRecord,
    OptimizationCreate,
    SurrogateAssistSpec,
    SurrogateRoundRecord,
    SurrogateSearchReport,
)
from app.schemas.surrogate import DEFAULT_MAE_THRESHOLDS, SurrogateDatasetCreate
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.objective import (
    FEASIBILITY_TOLERANCE,
    INFEASIBLE_OFFSET,
    INVALID_OBJECTIVE,
    ObjectiveFunction,
    constraint_scale,
    is_feasible,
    material_demand,
    objective_value,
)
from app.services.optimization.requirement_map import map_metric
from app.services.optimization.runner import DifferentialEvolutionOutcome, run_differential_evolution
from app.services.optimization.search_space import SearchSpace
from app.services.optimization.service import physics_de_budget
from app.services.optimization.variables import variable_value
from app.services.surrogate.anchors import anchor_material
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.inference import sample_domain_violations
from app.services.surrogate.predictor import bundle_target_mode, is_anchored, predict_table, with_features
from app.services.surrogate.screening import (
    COOLING_TARGETS,
    MAX_AGGREGATED,
    Accumulator,
    aggregate_city_triples,
)

Triple = tuple[np.ndarray, np.ndarray, np.ndarray]
Tick = Callable[[], None]

SHRINK_RATIO = 0.25
EXPAND_RATIO = 0.75
SHRINK_FACTOR = 0.5
EXPAND_FACTOR = 2.0
EDGE_FRACTION = 0.2
MIN_SEPARATION_FRACTION = 0.1
PRIOR_WEIGHT = 0.5
IMPROVEMENT_TOLERANCE = 1e-9
UNRELIABLE_ROUNDS = 2
MIN_POPULATION = 5
SHARE_TOLERANCE = 1e-12
STOP_REASONS = (
    "max_rounds",
    "physics_budget",
    "no_new_candidate",
    "trust_region_converged",
    "stalled",
    "surrogate_unreliable",
    "no_physics_start_point",
)


def to_unit(x, lower: np.ndarray, upper: np.ndarray) -> np.ndarray:
    return (np.asarray(x, dtype=float) - lower) / (upper - lower)


def from_unit(u, lower: np.ndarray, upper: np.ndarray) -> np.ndarray:
    return lower + np.asarray(u, dtype=float) * (upper - lower)


def trust_box(center, radius: float) -> tuple[np.ndarray, np.ndarray]:
    c = np.clip(np.asarray(center, dtype=float), 0.0, 1.0)
    return np.maximum(0.0, c - radius), np.minimum(1.0, c + radius)


def update_radius(radius: float, ratio: float | None, on_edge: bool, *, maximum: float = 1.0) -> float:
    if ratio is None or ratio < SHRINK_RATIO:
        return radius * SHRINK_FACTOR
    if ratio > EXPAND_RATIO and on_edge:
        return min(radius * EXPAND_FACTOR, maximum)
    return radius


def select_infill(points: np.ndarray, scores: np.ndarray, count: int, *, min_distance: float,
                  exclude: np.ndarray | None = None) -> list[int]:
    taken: list[np.ndarray] = [] if exclude is None else [row for row in np.atleast_2d(exclude)]
    chosen: list[int] = []
    for i in np.argsort(scores, kind="stable"):
        if not np.isfinite(scores[i]) or scores[i] >= INVALID_OBJECTIVE:
            break
        if any(np.linalg.norm(points[i] - q) < min_distance for q in taken):
            continue
        chosen.append(int(i))
        taken.append(points[i])
        if len(chosen) >= count:
            break
    return chosen


def kernel_correction(points: np.ndarray, archive: np.ndarray, residuals: np.ndarray, *,
                      length: float, prior_weight: float = PRIOR_WEIGHT) -> np.ndarray:
    points = np.atleast_2d(points)
    residuals = np.asarray(residuals, dtype=float)
    if residuals.ndim == 1:
        residuals = residuals[:, None]
    archive = np.asarray(archive, dtype=float)
    if archive.size == 0:
        return np.zeros((len(points), residuals.shape[1]))
    d2 = ((points[:, None, :] - archive[None, :, :]) ** 2).sum(axis=-1)
    weights = np.exp(-0.5 * d2 / max(length, 1e-6) ** 2)
    return (weights @ np.nan_to_num(residuals)) / (prior_weight + weights.sum(axis=1, keepdims=True))


def surrogate_scores(predicted: dict[str, Triple], request: OptimizationCreate, objective: ObjectiveFunction,
                     parameters: Sequence[dict[str, float]], rule: str) -> np.ndarray:
    size = len(parameters)
    violation = np.zeros(size)
    for constraint in request.constraints:
        point, lower, upper = predicted[constraint.metric]
        value = point if rule == "point" else (
            upper if constraint.operator == "<=" else lower
        )
        excess = value - constraint.threshold if constraint.operator == "<=" else constraint.threshold - value
        violation += np.maximum(0.0, excess) / constraint_scale(constraint)
    demand = np.asarray([material_demand(p, request) for p in parameters], dtype=float)
    if request.objective.metric == "material_demand":
        value = demand
    else:
        value = np.asarray(predicted[request.objective.metric][0], dtype=float)
    score = objective.sign * (value - objective.reference) / objective.scale + objective.demand_weight * demand
    score = np.minimum(score, INFEASIBLE_OFFSET - 1.0)
    return np.where(violation > FEASIBILITY_TOLERANCE, INFEASIBLE_OFFSET + violation, score)


def _lhs(dimension: int, size: int, seed: int) -> np.ndarray:
    try:
        engine = qmc.LatinHypercube(d=dimension, rng=np.random.default_rng(seed))
    except TypeError:
        engine = qmc.LatinHypercube(d=dimension, seed=seed)
    return engine.random(size)


@dataclass(frozen=True)
class DayContext:
    weight: float
    values: dict[str, float]
    city_id: str = ""


class SurrogateMetricModel:
    """Aggregated surrogate metrics of candidate garments over in-domain sample days."""

    def __init__(
        self,
        bundle: dict,
        evaluator: MaterialEvaluator,
        days: Sequence[DayContext],
        *,
        city_aggregation: CityAggregation = "mean",
    ) -> None:
        self.bundle = bundle
        self.spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
        self.targets = list(bundle["targets"])
        self.evaluator = evaluator
        self.days = list(days)
        self.city_aggregation: CityAggregation = city_aggregation
        self.prediction_rows = 0

    def predict(self, points: np.ndarray) -> tuple[np.ndarray, dict[str, Triple]]:
        points = np.atleast_2d(np.asarray(points, dtype=float))
        size = len(points)
        valid = np.zeros(size, dtype=bool)
        rows: list[dict] = []
        for i, x in enumerate(points):
            material = self.evaluator.material_for(self.evaluator.parameters(x))
            if material is None:
                continue
            valid[i] = True
            k = len(rows)
            rows.append({
                "material_index": k,
                **{n: variable_value(material, n) for n in self.spec.variable_names},
                **material_quantities(material),
            })

        out = {t: (np.full(size, np.nan), np.full(size, np.nan), np.full(size, np.nan))
               for t in self.targets}
        if not rows:
            return valid, out
        table = pd.DataFrame(rows)
        city_order = list(dict.fromkeys(day.city_id for day in self.days if day.city_id))
        if len(city_order) <= 1:
            accumulator = Accumulator(self.targets, len(rows))
            for day in self.days:
                frame = with_features(self.bundle, self.spec, table.assign(**day.values))
                accumulator.add(day.weight, predict_table(self.bundle, frame))
            combined = accumulator.result()
        else:
            by_city = {cid: Accumulator(self.targets, len(rows)) for cid in city_order}
            for day in self.days:
                frame = with_features(self.bundle, self.spec, table.assign(**day.values))
                by_city[day.city_id].add(day.weight, predict_table(self.bundle, frame))
            combined = aggregate_city_triples(
                [by_city[cid].result() for cid in city_order],
                self.targets,
                mode=self.city_aggregation,
            )
        self.prediction_rows += len(rows) * len(self.days)
        index = np.flatnonzero(valid)
        for target, triple in combined.items():
            for full, part in zip(out[target], triple):
                full[index] = part
        return valid, out


@dataclass
class ArchivePoint:
    unit: np.ndarray
    parameters: dict[str, float]
    metrics: EvaluationMetrics
    score: float
    residual: np.ndarray


class AssistedSearch:
    def __init__(self, model: SurrogateMetricModel, spec: SurrogateAssistSpec,
                 report: SurrogateSearchReport, *, monitor_threshold: float | None,
                 tick: Tick | None = None) -> None:
        self.model = model
        self.spec = spec
        self.report = report
        self.monitor_threshold = monitor_threshold
        self.tick = tick

    @property
    def planned_generations(self) -> int:
        return self.spec.max_rounds + self.spec.polish_generations

    def _corrected(self, units: np.ndarray, points: np.ndarray, archive: list[ArchivePoint],
                   length: float) -> tuple[np.ndarray, dict[str, Triple]]:
        valid, predicted = self.model.predict(points)
        if not self.spec.residual_correction or not archive:
            return valid, predicted
        residual_units = np.vstack([a.unit for a in archive])
        residuals = np.vstack([a.residual for a in archive])
        shift = kernel_correction(units, residual_units, residuals, length=length)
        return valid, {t: tuple(arr + shift[:, j] for arr in predicted[t])
                       for j, t in enumerate(self.model.targets)}

    def _score(self, valid: np.ndarray, predicted: dict[str, Triple], points: np.ndarray,
               request: OptimizationCreate, objective: ObjectiveFunction,
               evaluator: MaterialEvaluator) -> np.ndarray:
        scores = np.full(len(points), INVALID_OBJECTIVE)
        index = np.flatnonzero(valid)
        if index.size:
            subset = {t: tuple(a[index] for a in triple) for t, triple in predicted.items()}
            parameters = [evaluator.parameters(points[i]) for i in index]
            scores[index] = surrogate_scores(subset, request, objective, parameters, self.spec.ranking)
        return scores

    def _archive_point(self, evaluator, objective, lower, upper, parameters, metrics) -> ArchivePoint:
        x = np.asarray(evaluator.vector(parameters), dtype=float)
        _, predicted = self.model.predict(x[None, :])
        residual = []
        for target in self.model.targets:
            value = getattr(metrics, target, None)
            guess = float(predicted[target][0][0])
            residual.append(0.0 if value is None or not math.isfinite(guess) else float(value) - guess)
        return ArchivePoint(to_unit(x, lower, upper), dict(parameters), metrics,
                            float(objective(metrics, parameters)), np.asarray(residual))

    def _surrogate_de(self, evaluator, request, objective, lower, upper, low, high,
                      archive, length, seed) -> tuple[np.ndarray, np.ndarray]:
        logged_points: list[np.ndarray] = []
        logged_scores: list[np.ndarray] = []

        def score_units(units: np.ndarray) -> np.ndarray:
            units = np.asarray(units, dtype=float)
            if units.ndim == 1:
                units = units[:, None]
            unit_points = units.T
            points = from_unit(unit_points, lower, upper)
            valid, predicted = self._corrected(unit_points, points, archive, length)
            scores = self._score(valid, predicted, points, request, objective, evaluator)
            logged_points.append(unit_points.copy())
            logged_scores.append(scores.copy())
            if self.tick is not None:
                self.tick()
            return scores

        differential_evolution(
            score_units, bounds=list(zip(low, high)),
            popsize=self.spec.surrogate_population_multiplier,
            maxiter=self.spec.surrogate_generations,
            rng=np.random.default_rng(seed), init="latinhypercube",
            updating="deferred", vectorized=True, polish=False,
            tol=0.0, atol=request.convergence_tolerance,
        )
        return np.vstack(logged_points), np.concatenate(logged_scores)

    def run(self, evaluator: MaterialEvaluator, request: OptimizationCreate, *,
            space: SearchSpace, objective: ObjectiveFunction,
            on_generation: Callable[[GenerationRecord], None] | None = None,
            ) -> tuple[DifferentialEvolutionOutcome, SurrogateSearchReport]:
        assist = self.spec
        report = self.report
        lower, upper = space.lower, space.upper
        dimension = len(space.names)
        seed = request.seed or 0
        history: list[GenerationRecord] = []

        def emit(record: GenerationRecord) -> None:
            record = record.model_copy(update={"generation": len(history) + 1})
            history.append(record)
            if on_generation is not None:
                on_generation(record)

        archive = [self._archive_point(evaluator, objective, lower, upper, p, m)
                   for p, m in evaluator.cached_points()]
        start = evaluator.evaluation_count
        fallback = not archive
        stop = "no_physics_start_point" if fallback else "max_rounds"
        radius = assist.initial_radius
        monitored, _ = map_metric(request)
        monitored = monitored if monitored in self.model.targets else None
        limit = None if monitored is None or self.monitor_threshold is None else (
            self.monitor_threshold * assist.max_infill_error_factor
        )
        incumbent = 0 if fallback else min(range(len(archive)), key=lambda i: archive[i].score)
        stall = unreliable = 0

        for round_number in range(1, (0 if fallback else assist.max_rounds) + 1):
            left = assist.physics_budget - (evaluator.evaluation_count - start)
            if left <= 0:
                stop = "physics_budget"
                break
            center = archive[incumbent].unit
            low, high = trust_box(center, radius)
            length = max(radius, assist.minimum_radius)
            points, scores = self._surrogate_de(
                evaluator, request, objective, lower, upper, low, high,
                archive, length, seed + round_number,
            )
            chosen = select_infill(
                points, scores, min(assist.infill_per_round, left),
                min_distance=MIN_SEPARATION_FRACTION * radius,
                exclude=np.vstack([p.unit for p in archive]),
            )
            if not chosen:
                stop = "no_new_candidate"
                break

            chosen_units = points[chosen]
            chosen_points = from_unit(chosen_units, lower, upper)
            _, chosen_predicted = self._corrected(chosen_units, chosen_points, archive, length)
            center_point = from_unit(center[None, :], lower, upper)
            valid_center, predicted_center = self._corrected(
                center[None, :], center_point, archive, length,
            )
            predicted_incumbent = float(self._score(
                valid_center, predicted_center, center_point, request, objective, evaluator,
            )[0])
            predicted_best = float(scores[chosen[0]])
            before = archive[incumbent].score

            new_indices: list[int] = []
            errors: list[float] = []
            for j, x in enumerate(chosen_points):
                metrics = evaluator.evaluate(x)
                if metrics is None:
                    continue
                archive.append(self._archive_point(
                    evaluator, objective, lower, upper, evaluator.parameters(x), metrics,
                ))
                new_indices.append(len(archive) - 1)
                if monitored is not None:
                    value = getattr(metrics, monitored)
                    guess = float(chosen_predicted[monitored][0][j])
                    if value is not None and math.isfinite(guess):
                        errors.append(abs(float(value) - guess))

            best_new = min(new_indices, key=lambda i: archive[i].score, default=None)
            best_score = math.inf if best_new is None else archive[best_new].score
            actual = before - best_score
            gain = predicted_incumbent - predicted_best
            ratio = None if gain <= IMPROVEMENT_TOLERANCE or not math.isfinite(actual) else actual / gain
            improved = best_new is not None and best_score < before - IMPROVEMENT_TOLERANCE
            on_edge = best_new is not None and (
                float(np.max(np.abs(archive[best_new].unit - center))) >= (1.0 - EDGE_FRACTION) * radius
            )
            if improved:
                incumbent, stall = best_new, 0
            else:
                stall += 1
            round_radius = radius
            radius = update_radius(radius, ratio, on_edge)
            mae = float(np.mean(errors)) if errors else None
            unreliable = unreliable + 1 if (
                mae is not None and limit is not None and mae > limit
            ) else 0

            report.rounds.append(SurrogateRoundRecord(
                round=round_number, radius=round(round_radius, 6),
                surrogate_candidates=int(len(points)), infill_count=len(new_indices),
                predicted_best_score=round(predicted_best, 6),
                physics_best_score=None if best_new is None else round(best_score, 6),
                incumbent_score=round(archive[incumbent].score, 6),
                improvement_ratio=None if ratio is None else round(ratio, 4),
                improved=improved, monitored_metric=monitored,
                monitored_mae=None if mae is None else round(mae, 6),
            ))
            best = archive[incumbent]
            emit(GenerationRecord(
                generation=0, penalised_objective=best.score,
                best_parameters=best.parameters,
                best_metric_value=objective_value(best.metrics, best.parameters, request),
                best_feasible=is_feasible(best.metrics, request),
                evaluation_count=evaluator.evaluation_count,
            ))

            if unreliable >= UNRELIABLE_ROUNDS:
                stop, fallback = "surrogate_unreliable", True
                break
            if radius < assist.minimum_radius:
                stop = "trust_region_converged"
                break
            if stall >= assist.stall_rounds:
                stop = "stalled"
                break

        report.assisted_physics_evaluations = evaluator.evaluation_count - start
        report.final_radius = round(radius, 6)
        report.stop_reason = stop

        polish_start = evaluator.evaluation_count
        if fallback:
            report.strategy = "physics_fallback"
            report.warnings.append(
                f"surrogate-assisted search stopped ({stop}); continued with plain physics "
                "differential evolution over the full search range"
            )
            run_differential_evolution(
                evaluator, request, space=space, objective=objective, on_generation=emit,
            )
        elif assist.polish_generations > 0:
            best = archive[incumbent]
            low, high = trust_box(best.unit, max(radius, assist.minimum_radius))
            sub = replace(space, lower=from_unit(low, lower, upper),
                          upper=from_unit(high, lower, upper))
            size = max(MIN_POPULATION, assist.polish_population_multiplier * dimension)
            init = qmc.scale(_lhs(dimension, size, seed), sub.lower, sub.upper)
            init[0] = np.clip(from_unit(best.unit, lower, upper), sub.lower, sub.upper)
            run_differential_evolution(
                evaluator, request, space=sub, objective=objective,
                on_generation=emit, init=init, max_generations=assist.polish_generations,
            )
        report.polish_physics_evaluations = evaluator.evaluation_count - polish_start
        report.surrogate_predictions = self.model.prediction_rows

        best_parameters, best_score = min(
            ((p, objective(m, p)) for p, m in evaluator.cached_points()),
            key=lambda item: item[1],
        )
        outcome = DifferentialEvolutionOutcome(
            x=np.asarray(evaluator.vector(best_parameters), dtype=float),
            fun=float(best_score),
            message=f"surrogate-assisted search ({report.strategy}): {stop}",
            generations=len(history), history=history,
        )
        return outcome, report


@dataclass
class AssistBuild:
    search: AssistedSearch | None
    report: SurrogateSearchReport


def physics_fallback_report(request: OptimizationCreate, reason: str, *,
                            model_id: str | None = None,
                            report: SurrogateSearchReport | None = None) -> SurrogateSearchReport:
    report = report or SurrogateSearchReport(
        strategy="physics_fallback", model_id=model_id,
        physics_de_equivalent_evaluations=physics_de_budget(request),
    )
    report.strategy = "physics_fallback"
    report.stop_reason = f"fallback: {reason}"[:300]
    report.warnings.append(
        f"surrogate-assisted search unavailable, ran physics differential evolution: {reason}"
    )
    return report


def build_assisted_search(request: OptimizationCreate, evaluator: MaterialEvaluator,
                          samples: Sequence[PreparedSample], bundle: dict, model_id: str,
                          *, tick: Tick | None = None) -> AssistBuild:
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    assist = request.surrogate_assist
    report = SurrogateSearchReport(
        strategy="surrogate_assisted", model_id=model_id,
        target_mode=bundle_target_mode(bundle), ranking=assist.ranking,
        physics_de_equivalent_evaluations=physics_de_budget(request),
    )
    anchored = is_anchored(bundle)
    anchor = anchor_material(spec) if anchored else None
    days: list[DayContext] = []
    total = inside = 0.0
    for sample in samples:
        values = weather_features(sample.interpolator, spec.duration_minutes)
        if anchored:
            values.update(anchor_context_values(sample, spec, bundle, anchor))
            report.anchor_simulations += 1
        total += sample.weight_days
        if tick is not None:
            tick()
        if sample_domain_violations(bundle, values):
            report.out_of_domain_samples += 1
            continue
        report.in_domain_samples += 1
        inside += sample.weight_days
        days.append(DayContext(float(sample.weight_days), values, sample.city_id))

    share = inside / total if total > 0 else 0.0
    report.in_domain_weight_share = round(share, 4)
    if not days or share < assist.minimum_in_domain_share - SHARE_TOLERANCE:
        reason = (f"in-domain weight share {share:.2f} is below "
                  f"{assist.minimum_in_domain_share:g} (box + context distance, ADR 0016)")
        return AssistBuild(None, physics_fallback_report(request, reason, model_id=model_id, report=report))
    if report.out_of_domain_samples:
        report.warnings.append(
            f"{report.out_of_domain_samples} sample day(s) outside the surrogate domain are ignored by "
            "the surrogate score"
        )

    thresholds = {**DEFAULT_MAE_THRESHOLDS, **bundle.get("training", {}).get("mae_thresholds", {})}
    monitored, _ = map_metric(request)
    model = SurrogateMetricModel(bundle, evaluator, days, city_aggregation=request.city_aggregation)
    search = AssistedSearch(
        model, assist, report, monitor_threshold=thresholds.get(monitored), tick=tick,
    )
    return AssistBuild(search, report)

```

### File: `backend/app/services/optimization/variables.py`
```python
"""Decision-variable semantics shared by search space, evaluator and objective.

Band emissivities
-----------------
* infrared_emissivity_window: eps in 8-13 um. Varying it alone keeps the
  out-of-window emissivity of the base garment fixed.
* infrared_emissivity_outside_window: eps outside the window. Virtual: it is
  mapped to the broadband infrared_emissivity at the reference temperature.
A gray base garment has eps_W = eps_N = infrared_emissivity.
"""

from __future__ import annotations

from app.schemas.optimization import DEFAULT_DEMAND_DIRECTION, DecisionVariable
from app.schemas.simulation import MaterialInput
from app.services.clothing import derive_evaporative_resistance_m2pa_w
from app.services.planck import broadband_emissivity, outside_window_emissivity


WINDOW = "infrared_emissivity_window"
OUTSIDE_WINDOW = "infrared_emissivity_outside_window"

PROVENANCE_RESET = {
    "material_version_id": None,
    "parameter_sources": None,
    "source_type": "derived",
    "source_reference": "optimization candidate",
}


def demand_direction(variable: DecisionVariable) -> str:
    return variable.demand_direction or DEFAULT_DEMAND_DIRECTION[variable.name]


def variable_value(material: MaterialInput, name: str) -> float:
    """Value of a decision variable on a concrete garment (handles virtual ones)."""
    if name in (WINDOW, OUTSIDE_WINDOW):
        window = material.infrared_emissivity_window
        if window is None:
            return float(material.infrared_emissivity)
        if name == WINDOW:
            return float(window)
        return float(outside_window_emissivity(material.infrared_emissivity, window))

    if name == "infrared_emissivity_ground_facing" and material.infrared_emissivity_ground_facing is None:
        # Uniform base garment: the ground-facing zone starts at the broadband value.
        return float(material.infrared_emissivity)
    
    if name == "evaporative_resistance_m2pa_w" and material.evaporative_resistance_m2pa_w is None:
        return float(derive_evaporative_resistance_m2pa_w(material.clothing_insulation_clo))

    return float(getattr(material, name))


def candidate_material(base: MaterialInput, parameters: dict[str, float]) -> MaterialInput:
    """Validated candidate garment. Raises ValueError when physically impossible."""
    update = {name: float(value) for name, value in parameters.items()}
    outside = update.pop(OUTSIDE_WINDOW, None)

    if WINDOW in update or outside is not None:
        window = update.get(WINDOW)
        if window is None:
            window = variable_value(base, WINDOW)
        if outside is None:
            outside = variable_value(base, OUTSIDE_WINDOW)
        update[WINDOW] = window
        update["infrared_emissivity"] = broadband_emissivity(window, outside)

    return MaterialInput.model_validate({**base.model_dump(), **update, **PROVENANCE_RESET})
```

### File: `backend/app/services/optimization/warm_start.py`
```python
"""Surrogate-proposed initial population for differential evolution (Stage 15, ADR 0015).

Every member is still evaluated by the physics engine. The surrogate only
decides where the search starts, so reported results remain physics results.
"""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from types import SimpleNamespace
from typing import Any

import numpy as np
import pandas as pd
from scipy.stats import qmc

from app.schemas.assumption_variant import AssumptionVariant, resolve_variant_context
from app.schemas.optimization import CityAggregation, OptimizationCreate
from app.schemas.provenance import MATERIAL_PHYSICAL_FIELD_ORDER
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.optimization.evaluator import MaterialEvaluator, PreparedSample
from app.services.optimization.objective import ObjectiveFunction
from app.services.optimization.search_space import build_search_space
from app.services.optimization.variables import variable_value
from app.services.surrogate.anchors import anchor_material
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.inference import sample_domain_violations
from app.services.surrogate.predictor import is_anchored, predict_table, with_features
from app.services.surrogate.sampling import scale_optical_simplex_unit
from app.services.surrogate.screening import Accumulator, aggregate_city_triples, required_metrics

MATCHED_FIELDS = (
    "local_start_hour",
    "duration_minutes",
    "output_interval_minutes",
    "skin_threshold_c",
    "core_threshold_c",
    "comfort_band_lower_set_c",
    "comfort_band_upper_set_c",
)
BOUND_TOLERANCE = 1e-9
MIN_POPULATION = 5  # scipy requires at least 5 rows in an init array


def _physical(material) -> dict:
    return {f: getattr(material, f) for f in MATERIAL_PHYSICAL_FIELD_ORDER}


def compatibility_issues(model_spec: SurrogateDatasetCreate, targets: Sequence[str],
                         request: OptimizationCreate) -> list[str]:
    """Empty list = the model's context covers the optimization request."""
    issues: list[str] = []
    for name in MATCHED_FIELDS:
        model_value, request_value = getattr(model_spec, name), getattr(request, name)
        if model_value != request_value:
            issues.append(f"{name}: model {model_value} vs request {request_value}")
    if model_spec.person.model_dump(mode="json") != request.person.model_dump(mode="json"):
        issues.append("person differs from the model context")
    if _physical(model_spec.control_material) != _physical(request.control_material):
        issues.append("control_material differs from the model context")
    if _physical(model_spec.base_material) != _physical(request.base_material):
        issues.append("base_material differs from the model context")
    model_source = model_spec.environment_assumptions.weather_source
    request_source = request.environment_assumptions.weather_source
    if model_source != request_source:  # Stage 22 (ADR 0022): named explicitly
        issues.append(f"weather_source: model {model_source} vs request {request_source}")
    if (model_spec.environment_assumptions.model_dump(mode="json", exclude={"weather_source"})
            != request.environment_assumptions.model_dump(mode="json", exclude={"weather_source"})):
        issues.append("environment_assumptions differ from the model context")

    model_vars = {v.name: v for v in model_spec.variables}
    for variable in request.variables:
        model_variable = model_vars.get(variable.name)
        if model_variable is None:
            issues.append(f"{variable.name} is not a variable of the surrogate model")
        elif (variable.lower < model_variable.lower - BOUND_TOLERANCE
              or variable.upper > model_variable.upper + BOUND_TOLERANCE):
            issues.append(f"{variable.name}: range [{variable.lower}, {variable.upper}] exceeds the model "
                          f"range [{model_variable.lower}, {model_variable.upper}]")
    for name in set(model_vars) - {v.name for v in request.variables}:
        value = variable_value(request.base_material, name)
        mv = model_vars[name]
        if value < mv.lower - BOUND_TOLERANCE or value > mv.upper + BOUND_TOLERANCE:
            issues.append(f"fixed {name} = {value:g} lies outside the model range [{mv.lower}, {mv.upper}]")

    missing = sorted(required_metrics(request) - set(targets))
    if missing:
        issues.append("objective/constraint metrics are not surrogate targets: " + ", ".join(missing))
    return issues


def variant_optimization_request(
    request: OptimizationCreate,
    variant: AssumptionVariant,
) -> OptimizationCreate:
    """Project one AssumptionVariant into an equivalent single-context OptimizationCreate."""
    v_env, v_person = resolve_variant_context(
        request.environment_assumptions,
        request.person,
        variant,
    )
    return request.model_copy(
        update={
            "environment_assumptions": v_env,
            "person": v_person,
            "assumption_variants": None,
            "variant_surrogate_model_ids": None,
            "initialization": "latinhypercube",
            "search_mode": "physics",
            "surrogate_model_id": None,
        }
    )


def _engine(kind, d: int, seed: int):
    try:  # SciPy >= 1.15
        return kind(d=d, rng=np.random.default_rng(seed))
    except TypeError:
        return kind(d=d, seed=seed)


def population_size(request: OptimizationCreate) -> int:
    return max(MIN_POPULATION, request.population_multiplier * len(request.variables))


def mix_population(ranked: np.ndarray, lower: np.ndarray, upper: np.ndarray, size: int,
                   fraction: float, seed: int | None) -> np.ndarray:
    """Top-ranked surrogate points first, the rest Latin hypercube for diversity."""
    take = min(len(ranked), max(1, round(fraction * size)), size)
    parts = [np.asarray(ranked[:take], dtype=float)]
    rest = size - take
    if rest > 0:
        unit = _engine(qmc.LatinHypercube, len(lower), (seed or 0) + 7).random(rest)
        parts.append(qmc.scale(unit, lower, upper))
    return np.vstack(parts)


@dataclass
class WarmStart:
    population: np.ndarray | None
    report: dict


def _fallback(report: dict, reason: str) -> WarmStart:
    report["strategy"] = "latinhypercube"
    report["warnings"].append(f"surrogate initialization unavailable, fell back to Latin hypercube: {reason}")
    return WarmStart(None, report)


def _sample_candidates(
    request: OptimizationCreate,
    evaluator: MaterialEvaluator,
) -> tuple[Any, int, list[tuple[np.ndarray, dict[str, float], Any]]]:
    space = build_search_space(request)
    names = space.names
    exponent = int(math.log2(request.surrogate_candidate_count))
    unit = _engine(qmc.Sobol, len(names), request.seed or 0).random_base2(m=exponent)
    has_transmittance_simplex = any(
        n in {"infrared_transmittance", "solar_transmittance"} for n in names
    )
    if has_transmittance_simplex:
        points = np.clip(
            scale_optical_simplex_unit(unit, request.variables, request.base_material),
            space.lower,
            space.upper,
        )
    else:
        points = qmc.scale(unit, space.lower, space.upper)
    candidates: list[tuple[np.ndarray, dict[str, float], Any]] = []
    for x in points:
        parameters = {n: float(v) for n, v in zip(names, x)}
        material = evaluator.material_for(parameters)
        if material is not None:
            candidates.append((np.asarray(x, dtype=float), parameters, material))
    return space, int(len(points)), candidates


def _predict_candidates(
    samples: Sequence[PreparedSample],
    candidates: Sequence[tuple[np.ndarray, dict[str, float], Any]],
    bundle: dict,
    *,
    targets: Sequence[str],
    city_aggregation: CityAggregation,
) -> tuple[dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]] | None, int, int, int]:
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    target_list = list(targets)
    # Model variables that the optimization does not vary take the value of the
    # actual candidate garment (e.g. a uniform garment has eps_g == eps), not the
    # model's base value, so the surrogate sees the garment physics will simulate.
    material_table = pd.DataFrame([
        {"material_index": i, **{n: variable_value(m, n) for n in spec.variable_names}}
        for i, (_, _, m) in enumerate(candidates)
    ])
    quantities = pd.DataFrame([
        {"material_index": i, **material_quantities(m)}
        for i, (_, _, m) in enumerate(candidates)
    ])

    anchored = is_anchored(bundle)
    anchor = anchor_material(spec) if anchored else None
    city_order = list(dict.fromkeys(s.city_id for s in samples if s.city_id))
    multi_city = len(city_order) > 1
    accumulator = None if multi_city else Accumulator(target_list, len(candidates))
    by_city = {cid: Accumulator(target_list, len(candidates)) for cid in city_order} if multi_city else {}
    in_domain = out_of_domain = anchor_runs = 0
    for sample in samples:
        values = weather_features(sample.interpolator, spec.duration_minutes)
        if anchored:
            values.update(anchor_context_values(sample, spec, bundle, anchor))
            anchor_runs += 1
        if sample_domain_violations(bundle, values):
            out_of_domain += 1
            continue
        in_domain += 1
        table = with_features(bundle, spec, material_table.assign(**values), quantities)
        raw_preds = predict_table(bundle, table)
        subset_preds = {t: raw_preds[t] for t in target_list}
        if multi_city:
            by_city[sample.city_id].add(sample.weight_days, subset_preds)
        else:
            assert accumulator is not None
            accumulator.add(sample.weight_days, subset_preds)

    if in_domain == 0:
        return None, 0, out_of_domain, anchor_runs
    if multi_city:
        active_city_results = [by_city[cid].result() for cid in city_order if by_city[cid].weight > 0]
        predicted = aggregate_city_triples(active_city_results, target_list, mode=city_aggregation)
    else:
        assert accumulator is not None
        predicted = accumulator.result()
    return predicted, in_domain, out_of_domain, anchor_runs


def _rank_and_populate(
    request: OptimizationCreate,
    space: Any,
    candidates: Sequence[tuple[np.ndarray, dict[str, float], Any]],
    predicted: Mapping[str, tuple[np.ndarray, np.ndarray, np.ndarray]],
    targets: Sequence[str],
    report: dict,
) -> WarmStart:
    objective = ObjectiveFunction(request)  # reference only shifts the score; ranking is unchanged
    scores = np.empty(len(candidates))
    for i, (_, parameters, _) in enumerate(candidates):
        metrics = SimpleNamespace(**{t: float(predicted[t][0][i]) for t in targets})
        scores[i] = objective(metrics, parameters)
    order = np.argsort(scores, kind="stable")
    ranked = np.vstack([candidates[i][0] for i in order])

    size = population_size(request)
    population = mix_population(
        ranked, space.lower, space.upper, size, request.surrogate_init_fraction, request.seed
    )
    best = int(order[0])
    surrogate_count = int(min(len(ranked), max(1, round(request.surrogate_init_fraction * size)), size))
    report.update(
        population_size=size,
        surrogate_members=surrogate_count,
        lhs_members=int(size - surrogate_count),
        predicted_best={
            "parameters": {k: round(v, 6) for k, v in candidates[best][1].items()},
            "predicted": {t: round(float(predicted[t][0][best]), 6) for t in targets},
        },
        predicted_best_physics=None,
    )
    return WarmStart(population, report)


def build_warm_start(request: OptimizationCreate, evaluator: MaterialEvaluator,
                     samples: Sequence[PreparedSample], bundle: dict, model_id: str) -> WarmStart:
    targets = list(bundle["targets"])
    report: dict = {"strategy": "surrogate", "requested": "surrogate", "model_id": model_id, "warnings": []}
    space, total_scored, candidates = _sample_candidates(request, evaluator)
    report["candidates_scored"] = total_scored
    report["valid_candidates"] = len(candidates)
    if not candidates:
        return _fallback(report, "every surrogate candidate is physically impossible")

    predicted, in_domain, out_of_domain, anchor_runs = _predict_candidates(
        samples,
        candidates,
        bundle,
        targets=targets,
        city_aggregation=request.city_aggregation,
    )
    report.update(
        in_domain_samples=in_domain,
        out_of_domain_samples=out_of_domain,
        anchor_simulations=anchor_runs,
    )
    if predicted is None or in_domain == 0:
        return _fallback(report, "no sample day lies inside the surrogate training domain")
    if out_of_domain:
        report["warnings"].append(
            f"{out_of_domain} sample day(s) outside the surrogate domain were "
            "ignored when ranking initial candidates"
        )
    return _rank_and_populate(request, space, candidates, predicted, targets, report)


def build_variant_warm_start(
    request: OptimizationCreate,
    evaluator: MaterialEvaluator,
    samples: Sequence[PreparedSample],
    bundles_by_variant: Mapping[str, tuple[str, dict]],
) -> WarmStart:
    """Multi-variant surrogate warm-start across assumption_variants (Stage 35, ADR 0035)."""
    variants = list(request.assumption_variants or [])
    if not variants:
        raise ValueError("build_variant_warm_start requires assumption_variants")
    variant_model_ids = {v.key: bundles_by_variant[v.key][0] for v in variants if v.key in bundles_by_variant}
    primary_model_id = next(iter(variant_model_ids.values()), None)
    report: dict = {
        "strategy": "surrogate",
        "requested": "surrogate",
        "model_id": primary_model_id,
        "variant_model_ids": variant_model_ids,
        "per_variant": {},
        "warnings": [],
    }
    space, total_scored, candidates = _sample_candidates(request, evaluator)
    report["candidates_scored"] = total_scored
    report["valid_candidates"] = len(candidates)
    if not candidates:
        return _fallback(report, "every surrogate candidate is physically impossible")

    first_bundle = bundles_by_variant[variants[0].key][1]
    common_targets = [
        t
        for t in first_bundle["targets"]
        if all(t in bundles_by_variant[v.key][1]["targets"] for v in variants)
    ]
    missing = sorted(required_metrics(request) - set(common_targets))
    if missing:
        return _fallback(report, "variant models do not share required targets: " + ", ".join(missing))

    variant_triples: list[dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]]] = []
    total_in = total_out = total_anchors = 0
    for variant in variants:
        v_model_id, v_bundle = bundles_by_variant[variant.key]
        v_samples = [s for s in samples if s.variant_key == variant.key]
        predicted_v, in_dom, out_dom, anchor_runs = _predict_candidates(
            v_samples,
            candidates,
            v_bundle,
            targets=common_targets,
            city_aggregation=request.city_aggregation,
        )
        report["per_variant"][variant.key] = {
            "model_id": v_model_id,
            "in_domain_samples": in_dom,
            "out_of_domain_samples": out_dom,
            "anchor_simulations": anchor_runs,
        }
        total_in += in_dom
        total_out += out_dom
        total_anchors += anchor_runs
        if predicted_v is None or in_dom == 0:
            report.update(
                in_domain_samples=total_in,
                out_of_domain_samples=total_out,
                anchor_simulations=total_anchors,
            )
            return _fallback(
                report,
                f"variant '{variant.key}' had no sample day inside its surrogate training domain",
            )
        if out_dom:
            report["warnings"].append(
                f"variant '{variant.key}': {out_dom} sample day(s) outside the surrogate domain were ignored"
            )
        variant_triples.append(predicted_v)

    report.update(
        in_domain_samples=total_in,
        out_of_domain_samples=total_out,
        anchor_simulations=total_anchors,
    )
    combined = aggregate_city_triples(
        variant_triples,
        common_targets,
        mode=request.assumption_aggregation,
    )
    return _rank_and_populate(request, space, candidates, combined, common_targets, report)
```

### File: `backend/app/services/planck.py`
```python
"""Planck band integrals (Stage 10, ADR 0007).

F(lambda*T) = integral_0^lambda E_b,lambda d lambda / (sigma T^4).

For zeta = c2/(lambda T) >= 1 the exponential series of Siegel & Howell is
used; for zeta < 1 the Bernoulli series of integral_0^zeta u^3/(e^u-1) du.
Both are accurate to ~1e-12 in their ranges, so no table is needed.
"""

from __future__ import annotations

from math import exp, expm1, pi

from app.services.model_parameters import get_parameter_value as _param


SECOND_RADIATION_CONSTANT = _param("second_radiation_constant")  # um K
WINDOW_LOWER_UM = _param("atmospheric_window_lower_um")
WINDOW_UPPER_UM = _param("atmospheric_window_upper_um")
EMISSIVITY_REFERENCE_K = _param("emissivity_reference_temperature")

# Numerical (not physical) settings.
_NORMALIZATION = 15.0 / pi**4
_SERIES_SWITCH_ZETA = 1.0
_MAX_TERMS = 60
_OVERFLOW_ZETA = 700.0


def _lower_integral(zeta: float) -> float:
    """integral_0^zeta u^3 / (e^u - 1) du, valid for zeta < 2 pi."""
    z2 = zeta * zeta
    return zeta**3 * (
        1.0 / 3.0
        - zeta / 8.0
        + z2 / 60.0
        - z2**2 / 5040.0
        + z2**3 / 272160.0
        - z2**4 / 13305600.0
    )


def _upper_integral(zeta: float) -> float:
    """integral_zeta^inf u^3 / (e^u - 1) du."""
    total = 0.0
    for n in range(1, _MAX_TERMS + 1):
        term = exp(-n * zeta) / n * (
            zeta**3 + 3.0 * zeta**2 / n + 6.0 * zeta / n**2 + 6.0 / n**3
        )
        total += term
        if term <= 1e-16 * total:
            break
    return total


def blackbody_fraction(lambda_t_um_k: float) -> float:
    """Fraction of blackbody emission below wavelength lambda at temperature T."""
    if lambda_t_um_k <= 0.0:
        return 0.0
    zeta = SECOND_RADIATION_CONSTANT / lambda_t_um_k
    if zeta < _SERIES_SWITCH_ZETA:
        return max(0.0, 1.0 - _NORMALIZATION * _lower_integral(zeta))
    if zeta > _OVERFLOW_ZETA:
        return 0.0
    return min(1.0, _NORMALIZATION * _upper_integral(zeta))


def blackbody_fraction_slope(lambda_t_um_k: float) -> float:
    """dF/d(lambda T) in 1/(um K)."""
    if lambda_t_um_k <= 0.0:
        return 0.0
    zeta = SECOND_RADIATION_CONSTANT / lambda_t_um_k
    if zeta > _OVERFLOW_ZETA:
        return 0.0
    return _NORMALIZATION * zeta**4 / (lambda_t_um_k * expm1(zeta))


def band_fraction(
    temperature_k: float,
    lower_um: float = WINDOW_LOWER_UM,
    upper_um: float = WINDOW_UPPER_UM,
) -> float:
    return blackbody_fraction(upper_um * temperature_k) - blackbody_fraction(
        lower_um * temperature_k
    )


def band_power_k4(
    temperature_k: float,
    lower_um: float = WINDOW_LOWER_UM,
    upper_um: float = WINDOW_UPPER_UM,
) -> tuple[float, float]:
    """(band emission / sigma, d/dT of it) in K^4 and K^3."""
    t = temperature_k
    fraction = band_fraction(t, lower_um, upper_um)
    slope = (
        upper_um * blackbody_fraction_slope(upper_um * t)
        - lower_um * blackbody_fraction_slope(lower_um * t)
    )
    return fraction * t**4, 4.0 * t**3 * fraction + t**4 * slope


def outside_window_emissivity(
    broadband: float,
    window: float,
    reference_k: float = EMISSIVITY_REFERENCE_K,
) -> float:
    """eps_N such that F_W eps_W + (1 - F_W) eps_N = eps_broadband at T_ref."""
    fw = band_fraction(reference_k)
    return (broadband - fw * window) / (1.0 - fw)


def broadband_emissivity(
    window: float,
    outside: float,
    reference_k: float = EMISSIVITY_REFERENCE_K,
) -> float:
    fw = band_fraction(reference_k)
    return fw * window + (1.0 - fw) * outside


def planck_shape(wavelength_um: float, temperature_k: float) -> float:
    """Spectral emissive power up to the constant c1 (use for ratios only)."""
    zeta = SECOND_RADIATION_CONSTANT / (wavelength_um * temperature_k)
    if zeta > _OVERFLOW_ZETA:
        return 0.0
    return 1.0 / (wavelength_um**5 * expm1(zeta))
```

### File: `backend/app/services/psychrometrics.py`
```python
"""Psychrometric helpers shared by the body model and the environment model."""

from __future__ import annotations

from math import exp

from app.services.model_parameters import get_parameter_value as _param


MAGNUS_A = _param("magnus_a")
MAGNUS_B = _param("magnus_b")
MAGNUS_C = _param("magnus_c")


def saturation_vapor_pressure_kpa(temperature_c: float) -> float:
    return MAGNUS_A * exp(MAGNUS_B * temperature_c / (temperature_c + MAGNUS_C))


def vapor_pressure_kpa(temperature_c: float, relative_humidity_percent: float) -> float:
    return relative_humidity_percent / 100.0 * saturation_vapor_pressure_kpa(temperature_c)
```

### File: `backend/app/services/reproducibility.py`
```python
"""Helpers for regression ("golden") cases.

Two layers of protection
------------------------
1. Numeric comparison (``compare_regression_payloads``, unchanged): skin/core
   temperatures against the stored fixture, with ``temperature_atol``.
2. Parameter fingerprint (new): a SHA-256 over *every constant that can
   change a result*. Compared exactly, before any number is looked at.

Why the second layer
    A 1 % tweak to one constant can move the 2-hour Dubai case by less than
    ``temperature_atol`` and slip through layer 1. Layer 2 has no tolerance,
    and on mismatch names the key that changed and its old/new value.

What is NOT in the fingerprint
    Library versions. Upgrading numpy in CI must not fail the golden test;
    if the upgrade really changes results, layer 1 still catches it.

Hard limit
    Only constants registered in ``model_parameters.MODEL_PARAMETERS``,
    or ``EnvironmentAssumptions`` are
    visible here. A literal left inside ``two_node.py`` is invisible.
"""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping
from typing import Any

import numpy as np

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import WeatherSimulationResponse

# Import the module, not the names, so tests can monkeypatch
# ``mp.MODEL_PARAMETERS`` and prove the fingerprint reacts.
from app.services import model_parameters as mp

# Bump only when the *shape* of the snapshot changes (new section, renamed
# key). A changed constant value must bump ``mp.MODEL_PARAMETER_SET_VERSION``.
SNAPSHOT_SCHEMA_VERSION = 1


# --------------------------------------------------------------------------
# Canonical serialisation
# --------------------------------------------------------------------------


def _to_builtin(value: Any) -> Any:
    """Recursively convert numpy / tuple values to JSON builtins.

    Must be idempotent and must agree with a JSON round-trip, because the
    fixture stores the snapshot as JSON and we re-hash it on load.
    """
    if isinstance(value, Mapping):
        return {str(k): _to_builtin(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_to_builtin(v) for v in value]
    if isinstance(value, np.ndarray):
        return [_to_builtin(v) for v in value.tolist()]
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, float) and (value != value or value in (float("inf"), float("-inf"))):
        raise ValueError("Non-finite float in parameter snapshot")
    return value


def canonical_json(obj: Any) -> str:
    """Stable JSON: sorted keys, no whitespace, ASCII only, NaN forbidden."""
    return json.dumps(
        _to_builtin(obj),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
        allow_nan=False,
    )


# --------------------------------------------------------------------------
# Snapshot and fingerprint
# --------------------------------------------------------------------------


def parameter_snapshot(
    environment_assumptions: EnvironmentAssumptions | None,
) -> dict[str, Any]:
    """Every constant that can change a simulation result, as one dict.

    ``environment_assumptions`` is recorded exactly as given. ``None`` is a
    legitimate value for the constant-environment endpoint; do not
    substitute defaults here.
    """
    return {
        "schema_version": SNAPSHOT_SCHEMA_VERSION,
        "model_parameter_set_version": mp.MODEL_PARAMETER_SET_VERSION,
        "model_parameter_set_sha256": mp.model_parameter_set_sha256(),
        "model_parameters": {
            p.name: p.value for p in mp.list_model_parameters()
        },
        "environment_assumptions": (
            None
            if environment_assumptions is None
            else environment_assumptions.model_dump(mode="json")
        ),
    }


def fingerprint_of_snapshot(snapshot: Mapping[str, Any]) -> str:
    """SHA-256 hex digest of a snapshot (fresh or loaded from a fixture)."""
    return hashlib.sha256(canonical_json(snapshot).encode("utf-8")).hexdigest()


def parameter_fingerprint(
    environment_assumptions: EnvironmentAssumptions | None,
) -> str:
    """Convenience: fingerprint of the *current* constants."""
    return fingerprint_of_snapshot(parameter_snapshot(environment_assumptions))


# --------------------------------------------------------------------------
# Diagnostics
# --------------------------------------------------------------------------


def flatten_snapshot(
    snapshot: Mapping[str, Any],
    prefix: str = "",
) -> dict[str, Any]:
    """``{"a": {"b": 1}}`` -> ``{"a.b": 1}``. Lists stay as leaf values."""
    flat: dict[str, Any] = {}
    for key, value in snapshot.items():
        path = f"{prefix}.{key}" if prefix else str(key)
        if isinstance(value, Mapping):
            flat.update(flatten_snapshot(value, path))
        else:
            flat[path] = value
    return flat


def diff_snapshots(
    expected: Mapping[str, Any],
    actual: Mapping[str, Any],
) -> list[str]:
    """One line per differing key: ``section.key: old -> new``."""
    flat_expected = flatten_snapshot(_to_builtin(expected))
    flat_actual = flatten_snapshot(_to_builtin(actual))

    lines: list[str] = []
    for key in sorted(set(flat_expected) | set(flat_actual)):
        if key not in flat_actual:
            lines.append(f"parameter_snapshot.{key}: REMOVED (was {flat_expected[key]!r})")
        elif key not in flat_expected:
            lines.append(f"parameter_snapshot.{key}: ADDED ({flat_actual[key]!r})")
        elif flat_expected[key] != flat_actual[key]:
            lines.append(
                f"parameter_snapshot.{key}: {flat_expected[key]!r} -> {flat_actual[key]!r}"
            )
    return lines


_REGEN_HINT = (
    "If intentional: bump MODEL_PARAMETER_SET_VERSION in "
    "app/services/model_parameters.py, record the change in "
    "docs/acceptance/<stage>/golden-refresh.md, then regenerate the fixture "
    "(UPDATE_GOLDEN=1 python -m pytest tests/test_golden_dubai_2h.py). "
    "Otherwise revert the constant."
)

def _compare_parameter_fingerprint(
    expected: Mapping[str, Any],
    actual: Mapping[str, Any],
) -> list[str]:
    """Exact fingerprint check, plus a key-level explanation on mismatch."""
    expected_fp = expected.get("parameter_fingerprint")
    expected_snapshot = expected.get("parameter_snapshot")
    actual_fp = actual["parameter_fingerprint"]
    actual_snapshot = actual["parameter_snapshot"]

    # Old fixture predating this check: fail loudly rather than skip.
    if expected_fp is None or expected_snapshot is None:
        return [
            "parameter_fingerprint: fixture has no fingerprint/snapshot; "
            "regenerate it (UPDATE_GOLDEN=1 python -m pytest tests/test_golden_dubai_2h.py)"
        ]

    # Fixture integrity: catches hand-edited snapshots with a stale hash.
    recomputed = fingerprint_of_snapshot(expected_snapshot)
    if recomputed != expected_fp:
        return [
            "parameter_fingerprint: fixture is internally inconsistent "
            f"(stored {expected_fp}, snapshot hashes to {recomputed}); regenerate it"
        ]

    if expected_fp == actual_fp:
        return []

    lines = [
        f"parameter_fingerprint: {expected_fp} != {actual_fp} "
        "(model constants changed since the fixture was recorded)"
    ]
    changes = diff_snapshots(expected_snapshot, actual_snapshot)
    lines.extend(changes or ["parameter_snapshot: no key-level difference found; check canonical_json"])
    lines.append(_REGEN_HINT)
    return lines


# --------------------------------------------------------------------------
# Golden payload
# --------------------------------------------------------------------------


def summarize_result_for_regression(
    result: WeatherSimulationResponse,
    *,
    environment_assumptions: EnvironmentAssumptions | None = None,  # <-- PR-2: if the
) -> dict[str, Any]:
    """Reduce a result to the numeric fields we want to keep stable,
    plus a snapshot/fingerprint of the constants that produced them."""
    assumptions = (
        environment_assumptions
        if environment_assumptions is not None
        else getattr(result, "environment_assumptions", None)
    )
    if assumptions is None:
        # Results stored before Stage 2 were produced by the Stage 1 rules.
        from app.schemas.environment import LEGACY_PRESET, preset_assumptions
        assumptions = preset_assumptions(LEGACY_PRESET)
        
    snapshot = parameter_snapshot(assumptions)
    return {
        "model_version": result.model_version,
        "parameter_fingerprint": fingerprint_of_snapshot(snapshot),
        "parameter_snapshot": snapshot,
        "city": result.city,
        "duration_minutes": result.duration_minutes,
        "summary": result.summary.model_dump(),
        "weather": {
            "point_count": len(result.weather.points),
            "payload_sha256": result.weather.source.payload_sha256,
            "quality": (
                result.weather.source.quality.model_dump(mode="json")
                if result.weather.source.quality
                else None
            ),
        },
        "control": [
            {
                "minute": p.minute,
                "core_temperature_c": p.core_temperature_c,
                "skin_temperature_c": p.skin_temperature_c,
            }
            for p in result.control.time_series
        ],
        "radiative_cooling": [
            {
                "minute": p.minute,
                "core_temperature_c": p.core_temperature_c,
                "skin_temperature_c": p.skin_temperature_c,
            }
            for p in result.radiative_cooling.time_series
        ],
    }

def compare_regression_payloads(
    expected: dict[str, Any],
    actual: dict[str, Any],
    *,
    temperature_atol: float = 1e-6,
) -> list[str]:
    """Return a list of human-readable differences (empty means identical).

    The fingerprint is checked first and exactly. Numeric checks still run
    afterwards so the report shows whether the constant change actually
    moved any temperature.
    """
    differences: list[str] = []

    # --- new: exact constants check -------------------------------------
    differences.extend(_compare_parameter_fingerprint(expected, actual))

    # --- unchanged from here ---------------------------------------------
    for key in ("model_version", "city", "duration_minutes"):
        if expected.get(key) != actual.get(key):
            differences.append(f"{key}: {expected.get(key)!r} != {actual.get(key)!r}")

    for key, value in expected["summary"].items():
        actual_value = actual["summary"].get(key)
        if isinstance(value, (int, float)):
            if actual_value is None or abs(value - actual_value) > temperature_atol:
                differences.append(f"summary.{key}: {value} != {actual_value}")
        else:
            if value != actual_value:
                differences.append(f"summary.{key}: {value!r} != {actual_value!r}")

    for scenario in ("control", "radiative_cooling"):
        expected_points = expected[scenario]
        actual_points = actual[scenario]

        if len(expected_points) != len(actual_points):
            differences.append(
                f"{scenario}: {len(expected_points)} vs {len(actual_points)} points"
            )
            continue

        for index, (e, a) in enumerate(zip(expected_points, actual_points)):
            for field in ("minute", "core_temperature_c", "skin_temperature_c"):
                if abs(e[field] - a[field]) > temperature_atol:
                    differences.append(
                        f"{scenario}[{index}].{field}: {e[field]} != {a[field]}"
                    )

    if expected["weather"]["payload_sha256"] != actual["weather"]["payload_sha256"]:
        differences.append("weather payload sha256 differs")

    return differences
```

### File: `backend/app/services/result_export.py`
```python
import csv
import io
import json
from typing import Any

from app.schemas.simulation import WeatherSimulationResponse


CSV_HEADERS = [
    "minute",
    "control_core_temperature_c",
    "control_skin_temperature_c",
    "rc_core_temperature_c",
    "rc_skin_temperature_c",
    "control_convection_w_m2",
    "rc_convection_w_m2",
    "control_longwave_w_m2",
    "rc_longwave_w_m2",
    "control_evaporation_w_m2",
    "rc_evaporation_w_m2",
    "control_absorbed_solar_w_m2",
    "rc_absorbed_solar_w_m2",
    # Stage 2 / 3 diagnostics; blank for results stored before they existed.
    "control_maximum_evaporation_w_m2",
    "rc_maximum_evaporation_w_m2",
    "control_skin_wettedness",
    "rc_skin_wettedness",
    "control_clothing_surface_temperature_c",
    "rc_clothing_surface_temperature_c",
    # Stage 5
    "control_solar_incident_w_m2",
    "rc_solar_incident_w_m2",
    # Stage 10
    "control_longwave_window_w_m2",
    "rc_longwave_window_w_m2",
    # Stage 11 (boundary conditions; identical for both garments)
    "sky_temperature_c",
    "surround_temperature_c",
    # Stage 24 (ADR 0024): transient thermal comfort and cumulative exceedance
    "control_set_temperature_c",
    "rc_set_temperature_c",
    "control_thermal_sensation",
    "rc_thermal_sensation",
    "control_thermal_discomfort",
    "rc_thermal_discomfort",
    "control_cumulative_skin_excess_degree_hours",
    "rc_cumulative_skin_excess_degree_hours",
    "control_cumulative_core_excess_degree_hours",
    "rc_cumulative_core_excess_degree_hours",
]

WEATHER_RESULT_CSV_HEADERS = [
    "timestamp",
    "elapsed_minutes",
    "city_id",
    "source_id",
    "air_temperature_c",
    "relative_humidity_percent",
    "wind_speed_m_s",
    "ghi_w_m2",
    "direct_radiation_w_m2",
    "diffuse_radiation_w_m2",
    "dni_w_m2",
    "cloud_cover_percent",
    "soil_temperature_c",
    "longwave_down_w_m2",
]


def _optional(point: Any, name: str) -> Any:
    value = getattr(point, name, None)
    return "" if value is None else value


def export_result_csv(result: WeatherSimulationResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(CSV_HEADERS)

    for control, rc in zip(
        result.control.time_series,
        result.radiative_cooling.time_series,
        strict=True,
    ):
        writer.writerow(
            [
                control.minute,
                control.core_temperature_c,
                control.skin_temperature_c,
                rc.core_temperature_c,
                rc.skin_temperature_c,
                control.convection_w_m2,
                rc.convection_w_m2,
                control.longwave_radiation_w_m2,
                rc.longwave_radiation_w_m2,
                control.evaporation_w_m2,
                rc.evaporation_w_m2,
                control.absorbed_solar_w_m2,
                rc.absorbed_solar_w_m2,
                _optional(control, "maximum_evaporation_w_m2"),
                _optional(rc, "maximum_evaporation_w_m2"),
                _optional(control, "skin_wettedness"),
                _optional(rc, "skin_wettedness"),
                _optional(control, "clothing_surface_temperature_c"),
                _optional(rc, "clothing_surface_temperature_c"),
                _optional(control, "solar_incident_w_m2"),
                _optional(rc, "solar_incident_w_m2"),
                _optional(control, "longwave_window_w_m2"),
                _optional(rc, "longwave_window_w_m2"),
                _optional(rc, "sky_temperature_c"),
                _optional(rc, "surround_temperature_c"),
                _optional(control, "set_temperature_c"),
                _optional(rc, "set_temperature_c"),
                _optional(control, "thermal_sensation"),
                _optional(rc, "thermal_sensation"),
                _optional(control, "thermal_discomfort"),
                _optional(rc, "thermal_discomfort"),
                _optional(control, "cumulative_skin_excess_degree_hours"),
                _optional(rc, "cumulative_skin_excess_degree_hours"),
                _optional(control, "cumulative_core_excess_degree_hours"),
                _optional(rc, "cumulative_core_excess_degree_hours"),
            ]
        )

    return output.getvalue()


def export_weather_result_csv(result: WeatherSimulationResponse) -> str:
    """Export raw hourly meteorological chart series for <WeatherChart> (Stage 26, ADR 0026)."""
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(WEATHER_RESULT_CSV_HEADERS)

    weather = result.weather
    start_ts = weather.requested_start_time.timestamp()
    source_id = weather.source.source_id or "open_meteo_era5"
    for pt in weather.points:
        elapsed_min = round((pt.timestamp.timestamp() - start_ts) / 60.0, 2)
        writer.writerow([
            pt.timestamp.isoformat(),
            elapsed_min,
            weather.city.id,
            source_id,
            pt.air_temperature_c,
            pt.relative_humidity_percent,
            pt.wind_speed_m_s,
            pt.ghi_w_m2,
            pt.direct_radiation_w_m2,
            pt.diffuse_radiation_w_m2,
            pt.dni_w_m2,
            "" if pt.cloud_cover_percent is None else pt.cloud_cover_percent,
            "" if pt.soil_temperature_c is None else pt.soil_temperature_c,
            "" if pt.longwave_down_w_m2 is None else pt.longwave_down_w_m2,
        ])

    return output.getvalue()


def export_result_json(result: WeatherSimulationResponse) -> str:
    return json.dumps(result.model_dump(mode="json"), ensure_ascii=False, indent=2)

```

### File: `backend/app/services/result_storage.py`
```python
import gzip
import json
from pathlib import Path

from app.core.config import settings
from app.schemas.simulation import (
    WeatherSimulationResponse,
)


def save_simulation_result(
    job_id: str,
    result: WeatherSimulationResponse,
) -> Path:
    result_directory = (
        settings.result_directory
    )
    result_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    final_path = (
        result_directory
        / f"{job_id}.json.gz"
    )

    temporary_path = (
        result_directory
        / f"{job_id}.tmp.json.gz"
    )

    with gzip.open(
        temporary_path,
        mode="wt",
        encoding="utf-8",
    ) as file:
        json.dump(
            result.model_dump(mode="json"),
            file,
            ensure_ascii=False,
            separators=(",", ":"),
        )

    temporary_path.replace(final_path)

    return final_path


def load_simulation_result(
    result_path: str,
) -> WeatherSimulationResponse:
    path = Path(result_path)

    if not path.exists():
        raise FileNotFoundError(
            f"The result file does not exist:{path}"
        )

    with gzip.open(
        path,
        mode="rt",
        encoding="utf-8",
    ) as file:
        payload = json.load(file)

    return WeatherSimulationResponse.model_validate(
        payload
    )
```

### File: `backend/app/services/scenario_summary.py`
```python
"""Shared control-vs-RC summary (Stage 6, PR-1a).

Every entry point that compares a control garment with a radiative-cooling
garment -- fixed environment (/simulations/run), single weather run
(/simulations/run-weather, Celery job) and annual sampling
(climate_adaptation) -- must build its summary here. "Average improvement"
therefore has exactly one meaning: the time-weighted (trapezoidal) mean of
the paired temperature difference over the exposure window.

The two series are paired point by point and must share the same time axis;
equal length alone is not sufficient.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.schemas.optimization import (
    DEFAULT_COMFORT_BAND_LOWER_SET_C,
    DEFAULT_COMFORT_BAND_UPPER_SET_C,
)
from app.schemas.simulation import ScenarioResult, SimulationSummary
from app.services.exposure_statistics import time_weighted_mean


AVERAGING_METHOD = "time_weighted_trapezoid"
PAIRING_TOLERANCE_MINUTES = 1e-6


class ScenarioPairingError(ValueError):
    """Control and RC time series do not share the same time axis."""


@dataclass(frozen=True)
class PairedImprovement:
    """control - rc at every shared output time (positive = RC is cooler)."""

    minutes: list[float]
    skin_c: list[float]
    core_c: list[float]
    set_c: list[float] | None = None

    @property
    def average_skin_c(self) -> float:
        return time_weighted_mean(self.minutes, self.skin_c)

    @property
    def average_core_c(self) -> float:
        return time_weighted_mean(self.minutes, self.core_c)

    @property
    def average_set_c(self) -> float | None:
        if not self.set_c:
            return None
        return time_weighted_mean(self.minutes, self.set_c)

    @property
    def final_skin_c(self) -> float:
        return self.skin_c[-1]

    @property
    def final_core_c(self) -> float:
        return self.core_c[-1]

    @property
    def final_set_c(self) -> float | None:
        if not self.set_c:
            return None
        return self.set_c[-1]

    @property
    def maximum_skin_c(self) -> float:
        return max(self.skin_c)


def pair_scenarios(control: ScenarioResult, rc: ScenarioResult) -> PairedImprovement:
    control_points = control.time_series
    rc_points = rc.time_series

    if not control_points or not rc_points:
        raise ScenarioPairingError("Cannot summarise an empty time series")

    if len(control_points) != len(rc_points):
        raise ScenarioPairingError(
            f"Series length mismatch: {len(control_points)} control vs "
            f"{len(rc_points)} radiative-cooling points"
        )

    minutes: list[float] = []
    skin: list[float] = []
    core: list[float] = []
    set_diffs: list[float] = []
    has_all_set = True

    for index, (c, r) in enumerate(zip(control_points, rc_points, strict=True)):
        if abs(c.minute - r.minute) > PAIRING_TOLERANCE_MINUTES:
            raise ScenarioPairingError(
                f"Time axis mismatch at index {index}: "
                f"control minute {c.minute} vs RC minute {r.minute}"
            )
        minutes.append(c.minute)
        skin.append(c.skin_temperature_c - r.skin_temperature_c)
        core.append(c.core_temperature_c - r.core_temperature_c)
        c_set = getattr(c, "set_temperature_c", None)
        r_set = getattr(r, "set_temperature_c", None)
        if c_set is not None and r_set is not None:
            set_diffs.append(c_set - r_set)
        else:
            has_all_set = False

    return PairedImprovement(
        minutes=minutes,
        skin_c=skin,
        core_c=core,
        set_c=set_diffs if has_all_set and len(set_diffs) == len(minutes) else None,
    )


def build_simulation_summary(
    control: ScenarioResult,
    rc: ScenarioResult,
    *,
    comfort_band_lower_set_c: float = DEFAULT_COMFORT_BAND_LOWER_SET_C,
    comfort_band_upper_set_c: float = DEFAULT_COMFORT_BAND_UPPER_SET_C,
) -> SimulationSummary:
    from app.services.optimization.metrics import (
        scenario_environmental_heat_load_series,
        set_discomfort_and_cold_dh,
    )

    paired = pair_scenarios(control, rc)
    ctrl_loads = scenario_environmental_heat_load_series(control)
    rc_loads = scenario_environmental_heat_load_series(rc)
    heat_load_red = (
        None
        if ctrl_loads is None or rc_loads is None
        else round(
            time_weighted_mean(
                paired.minutes,
                [cl - rl for cl, rl in zip(ctrl_loads, rc_loads, strict=True)],
            ),
            4,
        )
    )

    ctrl_wb = getattr(control, "water_balance", None)
    rc_wb = getattr(rc, "water_balance", None)
    ctrl_sweat = None if ctrl_wb is None else ctrl_wb.total_sweat_loss_g
    rc_sweat = None if rc_wb is None else rc_wb.total_sweat_loss_g
    sweat_red = (
        None
        if ctrl_sweat is None or rc_sweat is None
        else round(ctrl_sweat - rc_sweat, 4)
    )
    ctrl_dehyd = None if ctrl_wb is None else ctrl_wb.dehydration_percent_body_mass
    rc_dehyd = None if rc_wb is None else rc_wb.dehydration_percent_body_mass

    ctrl_cold_dh: float | None = None
    rc_cold_dh: float | None = None
    net_benefit_dh: float | None = None
    c_sets = [getattr(p, "set_temperature_c", None) for p in control.time_series]
    r_sets = [getattr(p, "set_temperature_c", None) for p in rc.time_series]
    if all(v is not None for v in c_sets) and all(v is not None for v in r_sets):
        ctrl_ddh, ctrl_cdh = set_discomfort_and_cold_dh(
            paired.minutes,
            [float(v) for v in c_sets if v is not None],
            comfort_band_lower_set_c,
            comfort_band_upper_set_c,
        )
        rc_ddh, rc_cdh = set_discomfort_and_cold_dh(
            paired.minutes,
            [float(v) for v in r_sets if v is not None],
            comfort_band_lower_set_c,
            comfort_band_upper_set_c,
        )
        ctrl_cold_dh = round(ctrl_cdh, 6)
        rc_cold_dh = round(rc_cdh, 6)
        net_benefit_dh = round(ctrl_ddh - rc_ddh, 6)

    return SimulationSummary(
        final_skin_temperature_improvement_c=round(paired.final_skin_c, 4),
        final_core_temperature_improvement_c=round(paired.final_core_c, 4),
        average_skin_temperature_improvement_c=round(paired.average_skin_c, 4),
        averaging_method=AVERAGING_METHOD,
        average_set_temperature_improvement_c=(
            None if paired.average_set_c is None else round(paired.average_set_c, 4)
        ),
        average_heat_load_reduction_w_m2=heat_load_red,
        control_sweat_loss_g=ctrl_sweat,
        rc_sweat_loss_g=rc_sweat,
        sweat_loss_reduction_g=sweat_red,
        control_dehydration_percent=ctrl_dehyd,
        rc_dehydration_percent=rc_dehyd,
        control_set_cold_degree_hours=ctrl_cold_dh,
        rc_set_cold_degree_hours=rc_cold_dh,
        net_comfort_benefit_degree_hours=net_benefit_dh,
    )
```

### File: `backend/app/services/simulation_comparison.py`
```python
"""Side-by-side comparison of transient weather-driven simulation jobs (Stage 23–24, ADR 0023/0024)."""

from __future__ import annotations

import csv
import io
import json
import math
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

import numpy as np

from app.schemas.simulation import WeatherSimulationRequest, WeatherSimulationResponse
from app.schemas.simulation_comparison import (
    DEFAULT_CORE_THRESHOLD_C,
    DEFAULT_SKIN_THRESHOLD_C,
    MAX_COMPARED_SIMULATIONS,
    MIN_COMPARED_SIMULATIONS,
    SIMULATION_COMPARISON_METRICS,
    SimulationComparisonMember,
    SimulationComparisonResponse,
    SimulationMetricComparisonRow,
    SimulationRequestDifference,
    SimulationSeriesPointComparison,
)
from app.services.heat_stress import excess_degree_hours
from app.services.optimization.metrics import excess_integral
from app.services.reproducibility import flatten_snapshot
from app.services.stored_requests import load_stored_request


class SimulationComparisonError(ValueError):
    """Invalid selection of simulation jobs for comparison."""


@dataclass(frozen=True)
class LoadedSimulationRun:
    job: Any
    request: WeatherSimulationRequest
    result: WeatherSimulationResponse


def _finite(value: Any) -> float | None:
    if value is None:
        return None
    val = float(value)
    return val if math.isfinite(val) else None


def _member(run: LoadedSimulationRun) -> SimulationComparisonMember:
    req = run.request
    assumptions = req.environment_assumptions
    return SimulationComparisonMember(
        id=run.job.id,
        city_id=req.city_id,
        city_name=run.result.city,
        start_time_local=req.start_time_local,
        duration_minutes=req.duration_minutes,
        output_interval_minutes=req.output_interval_minutes,
        weather_source=assumptions.weather_source,
        environment_label=(
            f"{assumptions.mean_radiant_temperature_method} / "
            f"{assumptions.sky_temperature_method}"
        ),
        model_version=run.result.model_version,
        control_material_name=req.control_material.name,
        rc_material_name=req.rc_material.name,
        rc_solar_reflectance=req.rc_material.solar_reflectance,
        rc_infrared_emissivity=req.rc_material.infrared_emissivity,
        rc_infrared_emissivity_window=req.rc_material.infrared_emissivity_window,
        rc_infrared_emissivity_ground_facing=req.rc_material.infrared_emissivity_ground_facing,
        rc_clothing_insulation_clo=req.rc_material.clothing_insulation_clo,
        met=req.person.met,
        walking_speed_m_s=req.person.walking_speed_m_s,
        created_at=run.job.created_at,
    )


def _compute_run_metrics(
    run: LoadedSimulationRun,
    *,
    skin_threshold_c: float,
    core_threshold_c: float,
) -> dict[str, float | None]:
    control = run.result.control
    rc = run.result.radiative_cooling
    summary = run.result.summary

    control_skin_dh = excess_degree_hours(control, "skin_temperature_c", skin_threshold_c)
    rc_skin_dh = excess_degree_hours(rc, "skin_temperature_c", skin_threshold_c)
    control_core_dh = excess_degree_hours(control, "core_temperature_c", core_threshold_c)
    rc_core_dh = excess_degree_hours(rc, "core_temperature_c", core_threshold_c)

    rc_final_set = rc.time_series[-1].set_temperature_c if rc.time_series else None
    ctrl_final_set = control.time_series[-1].set_temperature_c if control.time_series else None
    set_improvement = (
        None
        if rc_final_set is None or ctrl_final_set is None
        else ctrl_final_set - rc_final_set
    )

    return {
        "average_skin_temperature_improvement_c": float(summary.average_skin_temperature_improvement_c),
        "final_skin_temperature_improvement_c": float(summary.final_skin_temperature_improvement_c),
        "final_core_temperature_improvement_c": float(summary.final_core_temperature_improvement_c),
        "rc_peak_skin_temperature_c": float(rc.peak_skin_temperature_c),
        "rc_peak_core_temperature_c": float(rc.peak_core_temperature_c),
        "rc_skin_excess_degree_hours": rc_skin_dh,
        "skin_excess_degree_hours_avoided": control_skin_dh - rc_skin_dh,
        "rc_core_excess_degree_hours": rc_core_dh,
        "core_excess_degree_hours_avoided": control_core_dh - rc_core_dh,
        "rc_final_set_temperature_c": rc_final_set,
        "final_set_temperature_improvement_c": set_improvement,
    }


def _request_differences(runs: Sequence[LoadedSimulationRun]) -> list[SimulationRequestDifference]:
    flats = [
        flatten_snapshot(run.request.model_dump(mode="json"))
        for run in runs
    ]
    keys = sorted(set().union(*flats))
    return [
        SimulationRequestDifference(field=key, values=[flat.get(key) for flat in flats])
        for key in keys
        if len({repr(flat.get(key)) for flat in flats}) > 1
    ]


def _interp_series(
    minutes: np.ndarray,
    values: list[float | None],
    target_grid: np.ndarray,
) -> list[float | None]:
    if len(minutes) == 0 or any(v is None for v in values):
        return [None] * len(target_grid)
    numeric = np.asarray(values, dtype=float)
    min_t = float(minutes[0])
    max_t = float(minutes[-1])
    interpolated = np.interp(target_grid, minutes, numeric)
    out: list[float | None] = []
    for t, val in zip(target_grid, interpolated, strict=True):
        if t < min_t - 1e-9 or t > max_t + 1e-9:
            out.append(None)
        else:
            out.append(round(float(val), 5))
    return out


def _running_excess_series(
    minutes: np.ndarray,
    values: list[float],
    threshold_c: float,
) -> list[float]:
    running = 0.0
    out = [0.0]
    for idx in range(1, len(minutes)):
        seg_t = [float(minutes[idx - 1]), float(minutes[idx])]
        running += excess_integral(seg_t, [values[idx - 1], values[idx]], threshold_c) / 60.0
        out.append(running)
    return out


def _align_time_series(
    runs: Sequence[LoadedSimulationRun],
    *,
    skin_threshold_c: float,
) -> tuple[list[float], list[SimulationSeriesPointComparison]]:
    minute_sets = [
        np.asarray([round(float(p.minute), 6) for p in run.result.radiative_cooling.time_series], dtype=float)
        for run in runs
    ]
    union_grid = np.unique(np.concatenate(minute_sets)) if minute_sets else np.asarray([], dtype=float)
    aligned_minutes = [round(float(m), 6) for m in union_grid]

    channels = (
        "rc_skin_temperature_c",
        "rc_core_temperature_c",
        "control_skin_temperature_c",
        "skin_cooling_c",
        "core_cooling_c",
        "rc_clothing_surface_temperature_c",
        "rc_longwave_radiation_w_m2",
        "rc_evaporation_w_m2",
        "rc_absorbed_solar_w_m2",
        "rc_set_temperature_c",
        "rc_thermal_sensation",
        "rc_cumulative_skin_excess_degree_hours",
        "control_core_temperature_c",
        "rc_thermal_discomfort",
    )
    per_channel: dict[str, list[list[float | None]]] = {name: [] for name in channels}

    for run, minutes in zip(runs, minute_sets, strict=True):
        ctrl_pts = run.result.control.time_series
        rc_pts = run.result.radiative_cooling.time_series

        per_channel["rc_skin_temperature_c"].append(
            _interp_series(minutes, [p.skin_temperature_c for p in rc_pts], union_grid)
        )
        per_channel["rc_core_temperature_c"].append(
            _interp_series(minutes, [p.core_temperature_c for p in rc_pts], union_grid)
        )
        per_channel["control_skin_temperature_c"].append(
            _interp_series(minutes, [p.skin_temperature_c for p in ctrl_pts], union_grid)
        )
        per_channel["skin_cooling_c"].append(
            _interp_series(
                minutes,
                [c.skin_temperature_c - r.skin_temperature_c for c, r in zip(ctrl_pts, rc_pts, strict=True)],
                union_grid,
            )
        )
        per_channel["core_cooling_c"].append(
            _interp_series(
                minutes,
                [c.core_temperature_c - r.core_temperature_c for c, r in zip(ctrl_pts, rc_pts, strict=True)],
                union_grid,
            )
        )
        per_channel["rc_clothing_surface_temperature_c"].append(
            _interp_series(minutes, [p.clothing_surface_temperature_c for p in rc_pts], union_grid)
        )
        per_channel["rc_longwave_radiation_w_m2"].append(
            _interp_series(minutes, [p.longwave_radiation_w_m2 for p in rc_pts], union_grid)
        )
        per_channel["rc_evaporation_w_m2"].append(
            _interp_series(minutes, [p.evaporation_w_m2 for p in rc_pts], union_grid)
        )
        per_channel["rc_absorbed_solar_w_m2"].append(
            _interp_series(minutes, [p.absorbed_solar_w_m2 for p in rc_pts], union_grid)
        )
        per_channel["rc_set_temperature_c"].append(
            _interp_series(minutes, [p.set_temperature_c for p in rc_pts], union_grid)
        )
        per_channel["rc_thermal_sensation"].append(
            _interp_series(minutes, [p.thermal_sensation for p in rc_pts], union_grid)
        )
        running_skin_excess = (
            _running_excess_series(minutes, [p.skin_temperature_c for p in rc_pts], skin_threshold_c)
            if len(rc_pts) > 0
            else []
        )
        per_channel["rc_cumulative_skin_excess_degree_hours"].append(
            _interp_series(minutes, running_skin_excess, union_grid)
        )
        per_channel["control_core_temperature_c"].append(
            _interp_series(minutes, [p.core_temperature_c for p in ctrl_pts], union_grid)
        )
        per_channel["rc_thermal_discomfort"].append(
            _interp_series(minutes, [p.thermal_discomfort for p in rc_pts], union_grid)
        )

    points: list[SimulationSeriesPointComparison] = []
    for idx, minute in enumerate(aligned_minutes):
        points.append(
            SimulationSeriesPointComparison(
                minute=minute,
                rc_skin_temperature_c=[series[idx] for series in per_channel["rc_skin_temperature_c"]],
                rc_core_temperature_c=[series[idx] for series in per_channel["rc_core_temperature_c"]],
                control_skin_temperature_c=[series[idx] for series in per_channel["control_skin_temperature_c"]],
                skin_cooling_c=[series[idx] for series in per_channel["skin_cooling_c"]],
                core_cooling_c=[series[idx] for series in per_channel["core_cooling_c"]],
                rc_clothing_surface_temperature_c=[
                    series[idx] for series in per_channel["rc_clothing_surface_temperature_c"]
                ],
                rc_longwave_radiation_w_m2=[
                    series[idx] for series in per_channel["rc_longwave_radiation_w_m2"]
                ],
                rc_evaporation_w_m2=[series[idx] for series in per_channel["rc_evaporation_w_m2"]],
                rc_absorbed_solar_w_m2=[series[idx] for series in per_channel["rc_absorbed_solar_w_m2"]],
                rc_set_temperature_c=[series[idx] for series in per_channel["rc_set_temperature_c"]],
                rc_thermal_sensation=[series[idx] for series in per_channel["rc_thermal_sensation"]],
                rc_cumulative_skin_excess_degree_hours=[
                    series[idx] for series in per_channel["rc_cumulative_skin_excess_degree_hours"]
                ],
                control_core_temperature_c=[
                    series[idx] for series in per_channel["control_core_temperature_c"]
                ],
                rc_thermal_discomfort=[
                    series[idx] for series in per_channel["rc_thermal_discomfort"]
                ],
            )
        )
    return aligned_minutes, points


def compare_simulations(
    jobs_and_results: Sequence[tuple[Any, WeatherSimulationResponse]],
    *,
    baseline_id: str | None = None,
    skin_threshold_c: float = DEFAULT_SKIN_THRESHOLD_C,
    core_threshold_c: float = DEFAULT_CORE_THRESHOLD_C,
) -> SimulationComparisonResponse:
    ids = [job.id for job, _ in jobs_and_results]
    if not MIN_COMPARED_SIMULATIONS <= len(ids) <= MAX_COMPARED_SIMULATIONS:
        raise SimulationComparisonError(
            f"compare between {MIN_COMPARED_SIMULATIONS} and {MAX_COMPARED_SIMULATIONS} simulations"
        )
    if len(set(ids)) != len(ids):
        raise SimulationComparisonError("simulation job ids must be unique")

    baseline_id = baseline_id or ids[0]
    if baseline_id not in ids:
        raise SimulationComparisonError("baseline must be one of the compared simulation jobs")
    base_idx = ids.index(baseline_id)

    runs = [
        LoadedSimulationRun(
            job=job,
            request=load_stored_request(WeatherSimulationRequest, job.request_json),
            result=result,
        )
        for job, result in jobs_and_results
    ]

    per_run_metrics = [
        _compute_run_metrics(run, skin_threshold_c=skin_threshold_c, core_threshold_c=core_threshold_c)
        for run in runs
    ]

    metric_rows: list[SimulationMetricComparisonRow] = []
    for metric in SIMULATION_COMPARISON_METRICS:
        raw_vals = [_finite(m.get(metric)) for m in per_run_metrics]
        base_val = raw_vals[base_idx]
        metric_rows.append(
            SimulationMetricComparisonRow(
                metric=metric,
                values=[None if v is None else round(v, 5) for v in raw_vals],
                deltas=[
                    None if v is None or base_val is None else round(v - base_val, 5)
                    for v in raw_vals
                ],
            )
        )

    aligned_minutes, time_series = _align_time_series(runs, skin_threshold_c=skin_threshold_c)
    members = [_member(run) for run in runs]
    differences = _request_differences(runs)

    warnings: list[str] = []
    if len({m.model_version for m in members if m.model_version}) > 1:
        warnings.append(
            "simulations were computed with different model versions; differences mix physics and setup"
        )
    if len({m.weather_source for m in members}) > 1:
        warnings.append(
            "simulations use different weather data sources (ADR 0022); differences include reanalysis offsets"
        )
    if len({m.duration_minutes for m in members}) > 1:
        warnings.append(
            "simulations have different durations; shorter runs have blank values after their end minute"
        )
    if len({m.output_interval_minutes for m in members}) > 1:
        warnings.append(
            "simulations have different output intervals; coarser series are linearly interpolated onto the union minute grid"
        )
    control_snapshots = {
        json.dumps(run.request.control_material.model_dump(mode="json", exclude={"name"}), sort_keys=True)
        for run in runs
    }
    if len(control_snapshots) > 1:
        warnings.append(
            "simulations use different control clothing parameters; cooling improvements (control - RC) are relative to each job's own control"
        )

    return SimulationComparisonResponse(
        baseline_job_id=baseline_id,
        skin_threshold_c=skin_threshold_c,
        core_threshold_c=core_threshold_c,
        members=members,
        metrics=list(SIMULATION_COMPARISON_METRICS),
        metric_rows=metric_rows,
        aligned_minutes=aligned_minutes,
        time_series=time_series,
        request_differences=differences,
        warnings=warnings,
    )


def _member_tag(index: int, member: SimulationComparisonMember) -> str:
    letter = chr(65 + index)
    return f"{letter}_{member.city_id}_{member.id[:8]}"


def simulation_comparison_summary_csv(comparison: SimulationComparisonResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    tags = [_member_tag(i, m) for i, m in enumerate(comparison.members)]
    header = ["metric"]
    for tag in tags:
        header.extend([f"{tag}_value", f"{tag}_delta_vs_baseline"])
    writer.writerow(header)

    for row in comparison.metric_rows:
        line: list[Any] = [row.metric]
        for val, delta in zip(row.values, row.deltas, strict=True):
            line.extend(["" if val is None else val, "" if delta is None else delta])
        writer.writerow(line)
    return output.getvalue()


def simulation_comparison_timeseries_csv(comparison: SimulationComparisonResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    tags = [_member_tag(i, m) for i, m in enumerate(comparison.members)]
    series_fields = (
        "rc_skin_temperature_c",
        "rc_core_temperature_c",
        "control_skin_temperature_c",
        "skin_cooling_c",
        "core_cooling_c",
        "rc_clothing_surface_temperature_c",
        "rc_longwave_radiation_w_m2",
        "rc_evaporation_w_m2",
        "rc_absorbed_solar_w_m2",
        "rc_set_temperature_c",
        "rc_thermal_sensation",
        "rc_cumulative_skin_excess_degree_hours",
        "control_core_temperature_c",
        "rc_thermal_discomfort",
    )
    header = ["minute"]
    for tag in tags:
        for field in series_fields:
            header.append(f"{tag}_{field}")
    writer.writerow(header)

    for point in comparison.time_series:
        line: list[Any] = [point.minute]
        for idx in range(len(tags)):
            for field in series_fields:
                val = getattr(point, field)[idx]
                line.append("" if val is None else val)
        writer.writerow(line)
    return output.getvalue()


def simulation_comparison_json(comparison: SimulationComparisonResponse) -> str:
    return json.dumps(comparison.model_dump(mode="json"), ensure_ascii=False, indent=2)

```

### File: `backend/app/services/solar.py`
```python
"""Shortwave irradiance incident on the clothed body (Stage 5, ADR 0006).

Per unit DuBois area:

    I_body = f_p * DNI                          direct beam on the projected area
           + 0.5 * f_eff * F_sky * DHI          sky diffuse, upper hemisphere
           + 0.5 * f_eff * rho_g * GHI          ground reflected, lower hemisphere

This is the geometry of ASHRAE 55-2020 Normative Appendix C (Arens et al.
2015) with the measured diffuse component instead of the 0.2 * I_dir estimate,
the sky view factor limiting the sky-diffuse term, and f_bes = 1 (no shading).

Legacy path: when the beam/diffuse split is not available the whole GHI is
treated as beam on the projected area (Stage 0-4 geometry). Fixed-environment
requests that do not send DNI/DHI therefore keep their incident irradiance;
only the surface-balance treatment (ADR 0005) changes their results.

Partition at the textile (ADR 0005):
    absorbed by textile   = (1 - rho_sol - tau_sol) * I_body   -> surface balance
    transmitted to skin   = tau_sol * I_body                   -> skin node
"""

from __future__ import annotations

from dataclasses import dataclass

from app.schemas.simulation import BodyPosition, EnvironmentInput, MaterialInput
from app.services.model_parameters import get_parameter_value
from app.services.solar_position import projected_area_factor_from_altitude


HEMISPHERE_FRACTION = get_parameter_value("diffuse_hemisphere_fraction")


@dataclass(frozen=True)
class SolarLoad:
    incident_w_m2: float
    direct_w_m2: float
    sky_diffuse_w_m2: float
    ground_reflected_w_m2: float
    absorbed_by_textile_w_m2: float
    transmitted_to_skin_w_m2: float
    split_available: bool
    projected_area_factor: float = 0.25

    @property
    def entering_system_w_m2(self) -> float:
        """Solar energy that ends up in the clothing-body system."""
        return self.absorbed_by_textile_w_m2 + self.transmitted_to_skin_w_m2


def solar_absorptance(material: MaterialInput) -> float:
    value = 1.0 - material.solar_reflectance - material.solar_transmittance
    return min(1.0, max(0.0, value))


def solar_load(
    environment: EnvironmentInput,
    material: MaterialInput,
    radiation_area_ratio: float,
    position: BodyPosition = "standing",
) -> SolarLoad:
    ghi = max(0.0, environment.solar_radiation_w_m2)
    if environment.solar_altitude_deg is not None:
        projected = projected_area_factor_from_altitude(
            environment.solar_altitude_deg,
            position=position,
        )
    else:
        projected = material.projected_solar_area_factor

    dni = environment.direct_normal_irradiance_w_m2
    dhi = environment.diffuse_horizontal_irradiance_w_m2

    if dni is None or dhi is None:
        direct = projected * ghi
        sky_diffuse = 0.0
        ground_reflected = 0.0
        split_available = False
    else:
        direct = projected * max(0.0, dni)
        sky_diffuse = (
            HEMISPHERE_FRACTION
            * radiation_area_ratio
            * environment.sky_view_factor
            * max(0.0, dhi)
        )
        ground_reflected = (
            HEMISPHERE_FRACTION
            * radiation_area_ratio
            * environment.ground_albedo
            * ghi
        )
        split_available = True

    incident = direct + sky_diffuse + ground_reflected

    return SolarLoad(
        incident_w_m2=incident,
        direct_w_m2=direct,
        sky_diffuse_w_m2=sky_diffuse,
        ground_reflected_w_m2=ground_reflected,
        absorbed_by_textile_w_m2=solar_absorptance(material) * incident,
        transmitted_to_skin_w_m2=material.solar_transmittance * incident,
        split_available=split_available,
        projected_area_factor=projected,
    )
```

### File: `backend/app/services/solar_position.py`
```python
"""Solar geometry and ASHRAE 55-2020 Appendix C human projected area factor (Stage 28, ADR 0028).

Implements:
1. ``solar_altitude_deg``: deterministic solar elevation angle [deg] from site latitude,
   longitude, and UTC timestamp using the Spencer (1971) / NOAA equation-of-time and
   solar-declination Fourier series.
2. ``projected_area_factor_from_altitude``: azimuth-averaged human projected area factor
   ``f_p(beta)`` as a function of solar altitude ``beta`` and posture (``standing`` or
   ``sitting``) interpolated from ASHRAE Standard 55-2020 Normative Appendix C (Table C-1,
   Arens et al. 2015).
"""

from __future__ import annotations

import calendar
from datetime import datetime, timezone
from math import asin, cos, degrees, pi, radians, sin

import numpy as np

from app.schemas.simulation import BodyPosition

# ASHRAE Standard 55-2020 Appendix C / Table C-1 azimuth-averaged projected area factors.
ASHRAE55_ALTITUDE_KNOTS_DEG: tuple[float, ...] = (0.0, 15.0, 30.0, 45.0, 60.0, 75.0, 90.0)
ASHRAE55_FP_STANDING: tuple[float, ...] = (0.308, 0.298, 0.276, 0.241, 0.193, 0.136, 0.082)
ASHRAE55_FP_SITTING: tuple[float, ...] = (0.290, 0.294, 0.280, 0.254, 0.214, 0.164, 0.116)

_ALT_GRID = np.asarray(ASHRAE55_ALTITUDE_KNOTS_DEG, dtype=float)
_FP_STANDING_GRID = np.asarray(ASHRAE55_FP_STANDING, dtype=float)
_FP_SITTING_GRID = np.asarray(ASHRAE55_FP_SITTING, dtype=float)


def solar_altitude_deg(
    latitude_deg: float,
    longitude_deg: float,
    timestamp_utc: datetime,
) -> float:
    """Return solar elevation angle [deg] in [-90, 90] for a UTC instant and site coordinates."""
    utc_dt = (
        timestamp_utc.astimezone(timezone.utc)
        if timestamp_utc.tzinfo is not None
        else timestamp_utc.replace(tzinfo=timezone.utc)
    )
    days_in_year = 366.0 if calendar.isleap(utc_dt.year) else 365.0
    day_of_year = float(utc_dt.timetuple().tm_yday)
    utc_hours = (
        utc_dt.hour
        + utc_dt.minute / 60.0
        + (utc_dt.second + utc_dt.microsecond / 1e6) / 3600.0
    )

    gamma = (2.0 * pi / days_in_year) * (day_of_year - 1.0 + (utc_hours - 12.0) / 24.0)

    # Spencer (1971) equation of time [minutes] and solar declination [radians].
    eqtime_min = 229.18 * (
        0.000075
        + 0.001868 * cos(gamma)
        - 0.032077 * sin(gamma)
        - 0.014615 * cos(2.0 * gamma)
        - 0.040849 * sin(2.0 * gamma)
    )
    decl_rad = (
        0.006918
        - 0.399912 * cos(gamma)
        + 0.070257 * sin(gamma)
        - 0.006758 * cos(2.0 * gamma)
        + 0.000907 * sin(2.0 * gamma)
        - 0.002697 * cos(3.0 * gamma)
        + 0.001480 * sin(3.0 * gamma)
    )

    utc_minutes = utc_hours * 60.0
    true_solar_minutes = (utc_minutes + eqtime_min + 4.0 * float(longitude_deg)) % 1440.0
    hour_angle_deg = true_solar_minutes / 4.0 - 180.0
    hour_angle_rad = radians(hour_angle_deg)
    lat_rad = radians(float(latitude_deg))

    sin_alt = (
        sin(lat_rad) * sin(decl_rad)
        + cos(lat_rad) * cos(decl_rad) * cos(hour_angle_rad)
    )
    sin_alt = max(-1.0, min(1.0, sin_alt))
    return degrees(asin(sin_alt))


def projected_area_factor_from_altitude(
    solar_altitude_deg_value: float,
    position: BodyPosition = "standing",
) -> float:
    """ASHRAE 55-2020 Table C-1 azimuth-averaged human projected area factor ``f_p``.

    Returns ``0.0`` when the sun is at or below the horizon (``solar_altitude_deg <= 0``).
    """
    alt = float(solar_altitude_deg_value)
    if alt <= 0.0:
        return 0.0
    clamped = min(90.0, alt)
    table = _FP_SITTING_GRID if position == "sitting" else _FP_STANDING_GRID
    return float(np.interp(clamped, _ALT_GRID, table))

```

### File: `backend/app/services/solar_spectrum.py`
```python
"""ASTM G173-03 AM1.5 Global Tilt solar spectral weighting and dual-band derivation (Stage 23, ADR 0023).

Tabulated knots cover 0.28-2.50 um of ASTM G173-03 (Hemispherical Tilt 37 deg, AM1.5G,
spectral irradiance in W / (m^2 um)), capturing the UV rise (0.28-0.40 um), the visible
peak (0.40-0.70 um), and the NIR continuum with major atmospheric O2 and H2O absorption
troughs (0.76, 0.94, 1.13, 1.38, and 1.87 um).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from app.schemas.material import (
    SolarSpectrumBandSummary,
    SolarSpectrumType,
    SpectralOpticalDerivation,
    SpectrumBandSummary,
)
from app.schemas.provenance import ParameterSource
from app.schemas.simulation import _check_spectral_emissivity
from app.services.environment_model import SEA_LEVEL_PRESSURE_PA, barometric_pressure_pa
from app.services.planck import EMISSIVITY_REFERENCE_K, broadband_emissivity
from app.services.spectral_summary import summarize_ir_spectrum

REFERENCE_SPECTRUM_NAME = "ASTM G173-03 AM1.5 Global Tilt"
REFERENCE_AIR_MASS = 1.5
SOLAR_LOWER_UM = 0.28
UV_UPPER_UM = 0.40
VIS_UPPER_UM = 0.70
SOLAR_UPPER_UM = 2.50

MINIMUM_SOLAR_COVERAGE = 0.90
MINIMUM_IR_WINDOW_COVERAGE = 0.95
SOLAR_SUBGRID_POINTS = 501

# Representative ASTM G173-03 AM1.5 Global Tilt knots: (wavelength_um, irradiance_w_m2_um).
ASTM_G173_AM15G_KNOTS: tuple[tuple[float, float], ...] = (
    (0.280, 0.08),
    (0.290, 0.52),
    (0.300, 1.02),
    (0.310, 50.9),
    (0.320, 181.0),
    (0.330, 395.0),
    (0.340, 446.0),
    (0.350, 483.0),
    (0.360, 518.0),
    (0.370, 642.0),
    (0.380, 660.0),
    (0.390, 720.0),
    (0.400, 1114.0),
    (0.420, 1184.0),
    (0.440, 1390.0),
    (0.460, 1529.0),
    (0.480, 1618.0),
    (0.500, 1545.0),
    (0.520, 1524.0),
    (0.540, 1542.0),
    (0.560, 1496.0),
    (0.580, 1495.0),
    (0.600, 1475.0),
    (0.620, 1456.0),
    (0.650, 1388.0),
    (0.680, 1359.0),
    (0.700, 1298.0),
    (0.720, 1020.0),
    (0.740, 1211.0),
    (0.762, 345.0),   # O2 A-band trough
    (0.780, 1172.0),
    (0.800, 1108.0),
    (0.825, 868.0),   # weak H2O trough
    (0.850, 1003.0),
    (0.880, 948.0),
    (0.900, 796.0),
    (0.940, 260.0),   # H2O rho-sigma-tau trough
    (0.980, 646.0),
    (1.000, 742.0),
    (1.050, 665.0),
    (1.100, 486.0),
    (1.130, 108.0),   # H2O phi trough
    (1.180, 442.0),
    (1.240, 495.0),
    (1.300, 382.0),
    (1.380, 2.5),     # deep H2O psi absorption band
    (1.450, 62.0),
    (1.520, 264.0),
    (1.600, 248.0),
    (1.680, 221.0),
    (1.750, 174.0),
    (1.800, 36.0),
    (1.870, 1.2),     # deep H2O omega absorption band
    (1.960, 62.0),
    (2.050, 95.0),
    (2.150, 86.0),
    (2.250, 72.0),
    (2.350, 56.0),
    (2.450, 26.0),
    (2.500, 9.0),
)

_REF_WAVELENGTHS = np.asarray([w for w, _ in ASTM_G173_AM15G_KNOTS], dtype=float)
_REF_IRRADIANCE = np.asarray([e for _, e in ASTM_G173_AM15G_KNOTS], dtype=float)


@dataclass(frozen=True)
class SolarBandIntegral:
    weighted_irradiance: float
    covered_irradiance: float
    total_band_irradiance: float

    @property
    def average(self) -> float | None:
        if self.covered_irradiance <= 0.0:
            return None
        return self.weighted_irradiance / self.covered_irradiance

    @property
    def coverage(self) -> float:
        if self.total_band_irradiance <= 0.0:
            return 0.0
        return min(1.0, max(0.0, self.covered_irradiance / self.total_band_irradiance))


def _rayleigh_vertical_optical_depth(wavelengths_um: np.ndarray) -> np.ndarray:
    """Hansen & Travis (1974) / Bucholtz (1995) sea-level Rayleigh optical depth tau_R(lambda)."""
    w2 = np.maximum(wavelengths_um, 0.25) ** 2
    w4 = w2 * w2
    return 0.008569 / w4 * (1.0 + 0.0113 / w2 + 0.00013 / w4)


def am15g_irradiance(wavelengths_um: np.ndarray, *, elevation_m: float = 0.0) -> np.ndarray:
    """Piecewise-linear ASTM G173-03 AM1.5G spectral irradiance (W / (m^2 um)).

    When ``elevation_m > 0`` (Stage 28, ADR 0028, e.g. Lhasa 3650 m), scales direct/scattered
    shortwave attenuation by reduced atmospheric column pressure P(z)/P0, capturing high-altitude
    UV enhancement while remaining bit-identical to tabulated AM1.5G at ``elevation_m == 0``.
    """
    base = np.interp(wavelengths_um, _REF_WAVELENGTHS, _REF_IRRADIANCE, left=0.0, right=0.0)
    if elevation_m <= 0.0:
        return base
    pressure_ratio = barometric_pressure_pa(elevation_m) / SEA_LEVEL_PRESSURE_PA
    tau_r = _rayleigh_vertical_optical_depth(np.asarray(wavelengths_um, dtype=float))
    # Limit enhancement factor to physically bounded range (especially below 0.31 um ozone cutoff).
    enhancement = np.exp(np.minimum(1.2, tau_r * REFERENCE_AIR_MASS * max(0.0, 1.0 - pressure_ratio)))
    return base * enhancement


def _reference_band_irradiance(lower_um: float, upper_um: float, *, elevation_m: float = 0.0) -> float:
    if upper_um <= lower_um:
        return 0.0
    inside = _REF_WAVELENGTHS[(_REF_WAVELENGTHS > lower_um) & (_REF_WAVELENGTHS < upper_um)]
    grid = np.unique(np.concatenate([np.linspace(lower_um, upper_um, SOLAR_SUBGRID_POINTS), inside]))
    return float(np.trapezoid(am15g_irradiance(grid, elevation_m=elevation_m), grid))


def solar_band_integral(
    wavelengths: np.ndarray,
    values: np.ndarray,
    lower_um: float,
    upper_um: float,
    *,
    elevation_m: float = 0.0,
) -> SolarBandIntegral:
    total = _reference_band_irradiance(lower_um, upper_um, elevation_m=elevation_m)
    lo = max(lower_um, float(wavelengths[0]))
    hi = min(upper_um, float(wavelengths[-1]))
    if hi <= lo or total <= 0.0:
        return SolarBandIntegral(0.0, 0.0, total)

    sample_knots = wavelengths[(wavelengths > lo) & (wavelengths < hi)]
    ref_knots = _REF_WAVELENGTHS[(_REF_WAVELENGTHS > lo) & (_REF_WAVELENGTHS < hi)]
    grid = np.unique(
        np.concatenate([np.linspace(lo, hi, SOLAR_SUBGRID_POINTS), sample_knots, ref_knots])
    )
    optical = np.interp(grid, wavelengths, values)
    irradiance = am15g_irradiance(grid, elevation_m=elevation_m)

    weighted = float(np.trapezoid(optical * irradiance, grid))
    covered = float(np.trapezoid(irradiance, grid))
    return SolarBandIntegral(
        weighted_irradiance=weighted,
        covered_irradiance=covered,
        total_band_irradiance=total,
    )


def _rounded(value: float | None, digits: int = 5) -> float | None:
    return None if value is None else round(float(value), digits)


def _reference_spectrum_label(elevation_m: float) -> str:
    if elevation_m <= 0.0:
        return REFERENCE_SPECTRUM_NAME
    return f"{REFERENCE_SPECTRUM_NAME} (altitude-adjusted {elevation_m:.0f} m)"


def summarize_solar_spectrum(
    points: list[dict],
    *,
    spectrum_type: SolarSpectrumType,
    elevation_m: float = 0.0,
) -> SolarSpectrumBandSummary:
    wavelengths = np.asarray([p["wavelength_um"] for p in points], dtype=float)
    values = np.asarray([p["value"] for p in points], dtype=float)

    full = solar_band_integral(wavelengths, values, SOLAR_LOWER_UM, SOLAR_UPPER_UM, elevation_m=elevation_m)
    uv = solar_band_integral(wavelengths, values, SOLAR_LOWER_UM, UV_UPPER_UM, elevation_m=elevation_m)
    visible = solar_band_integral(wavelengths, values, UV_UPPER_UM, VIS_UPPER_UM, elevation_m=elevation_m)
    nir = solar_band_integral(wavelengths, values, VIS_UPPER_UM, SOLAR_UPPER_UM, elevation_m=elevation_m)

    usable = full.average is not None and full.coverage >= MINIMUM_SOLAR_COVERAGE

    return SolarSpectrumBandSummary(
        spectrum_type=spectrum_type,
        reference_spectrum=_reference_spectrum_label(elevation_m),
        solar_lower_um=SOLAR_LOWER_UM,
        solar_upper_um=SOLAR_UPPER_UM,
        measured_lower_um=float(wavelengths[0]),
        measured_upper_um=float(wavelengths[-1]),
        solar_weighted_average=_rounded(full.average),
        solar_coverage=round(full.coverage, 5),
        uv_average=_rounded(uv.average),
        uv_coverage=round(uv.coverage, 5),
        visible_average=_rounded(visible.average),
        visible_coverage=round(visible.coverage, 5),
        nir_average=_rounded(nir.average),
        nir_coverage=round(nir.coverage, 5),
        usable_for_version=usable,
    )


def derive_version_optical_parameters(
    spectra_points_by_type: dict[str, list[dict]],
    *,
    material_version_id: str,
    version_number: int,
    temperature_k: float = EMISSIVITY_REFERENCE_K,
    elevation_m: float = 0.0,
    existing_solar_reflectance: float = 0.5,
    existing_solar_transmittance: float = 0.0,
    existing_infrared_emissivity: float = 0.9,
    existing_infrared_transmittance: float = 0.0,
) -> SpectralOpticalDerivation:
    """Combine uploaded solar and MIR spectra on a version into validated MaterialInput fields."""
    solar_refl_summary: SolarSpectrumBandSummary | None = None
    solar_trans_summary: SolarSpectrumBandSummary | None = None
    mir_emis_summary: SpectrumBandSummary | None = None
    mir_trans_summary: SpectrumBandSummary | None = None

    derived_fields: dict[str, float] = {}
    derived_provenance: dict[str, ParameterSource] = {}
    warnings: list[str] = []
    ref_spec_name = _reference_spectrum_label(elevation_m)
    ver_label = f"v{version_number}" if version_number > 0 else "uploaded"

    if "solar_reflectance" in spectra_points_by_type:
        solar_refl_summary = summarize_solar_spectrum(
            spectra_points_by_type["solar_reflectance"],
            spectrum_type="solar_reflectance",
            elevation_m=elevation_m,
        )
        if solar_refl_summary.usable_for_version and solar_refl_summary.solar_weighted_average is not None:
            derived_fields["solar_reflectance"] = round(solar_refl_summary.solar_weighted_average, 4)
            derived_provenance["solar_reflectance"] = ParameterSource(
                source_type="derived",
                reference=(
                    f"{ref_spec_name} weighted integral of {ver_label} "
                    f"solar_reflectance ({SOLAR_LOWER_UM}-{SOLAR_UPPER_UM} um, "
                    f"coverage {solar_refl_summary.solar_coverage * 100:.1f}%)"
                ),
            )
        else:
            warnings.append(
                f"solar_reflectance covers {solar_refl_summary.solar_coverage * 100:.1f}% of AM1.5G "
                f"irradiance (minimum {MINIMUM_SOLAR_COVERAGE * 100:.0f}% required)."
            )

    if "solar_transmittance" in spectra_points_by_type:
        solar_trans_summary = summarize_solar_spectrum(
            spectra_points_by_type["solar_transmittance"],
            spectrum_type="solar_transmittance",
            elevation_m=elevation_m,
        )
        if solar_trans_summary.usable_for_version and solar_trans_summary.solar_weighted_average is not None:
            derived_fields["solar_transmittance"] = round(solar_trans_summary.solar_weighted_average, 4)
            derived_provenance["solar_transmittance"] = ParameterSource(
                source_type="derived",
                reference=(
                    f"{ref_spec_name} weighted integral of {ver_label} "
                    f"solar_transmittance ({SOLAR_LOWER_UM}-{SOLAR_UPPER_UM} um, "
                    f"coverage {solar_trans_summary.solar_coverage * 100:.1f}%)"
                ),
            )
        else:
            warnings.append(
                f"solar_transmittance covers {solar_trans_summary.solar_coverage * 100:.1f}% of AM1.5G "
                f"irradiance (minimum {MINIMUM_SOLAR_COVERAGE * 100:.0f}% required)."
            )

    if "mir_emissivity" in spectra_points_by_type:
        mir_emis_summary = summarize_ir_spectrum(
            spectra_points_by_type["mir_emissivity"],
            spectrum_type="mir_emissivity",
            temperature_k=temperature_k,
        )
        if (
            mir_emis_summary.window_coverage >= MINIMUM_IR_WINDOW_COVERAGE
            and mir_emis_summary.window_average is not None
            and mir_emis_summary.outside_window_average is not None
        ):
            eps_w = round(mir_emis_summary.window_average, 4)
            eps_broad = round(
                broadband_emissivity(
                    mir_emis_summary.window_average,
                    mir_emis_summary.outside_window_average,
                    reference_k=EMISSIVITY_REFERENCE_K,
                ),
                4,
            )
            ref = (
                f"Planck-weighted band average of {ver_label} mir_emissivity "
                f"at {temperature_k} K (8-13 um coverage {mir_emis_summary.window_coverage * 100:.1f}%)"
            )
            derived_fields["infrared_emissivity_window"] = eps_w
            derived_fields["infrared_emissivity"] = eps_broad
            derived_provenance["infrared_emissivity_window"] = ParameterSource(
                source_type="derived", reference=ref
            )
            derived_provenance["infrared_emissivity"] = ParameterSource(
                source_type="derived", reference=ref
            )
        else:
            warnings.append(
                f"mir_emissivity covers {mir_emis_summary.window_coverage * 100:.1f}% of 8-13 um "
                f"blackbody emission (minimum {MINIMUM_IR_WINDOW_COVERAGE * 100:.0f}% required) "
                "or lacks out-of-window points."
            )

    if "mir_transmittance" in spectra_points_by_type:
        mir_trans_summary = summarize_ir_spectrum(
            spectra_points_by_type["mir_transmittance"],
            spectrum_type="mir_transmittance",
            temperature_k=temperature_k,
        )
        if (
            mir_trans_summary.window_coverage >= MINIMUM_IR_WINDOW_COVERAGE
            and mir_trans_summary.window_average is not None
        ):
            derived_fields["infrared_transmittance"] = round(mir_trans_summary.window_average, 4)
            derived_provenance["infrared_transmittance"] = ParameterSource(
                source_type="derived",
                reference=(
                    f"Planck-weighted 8-13 um average of {ver_label} mir_transmittance "
                    f"at {temperature_k} K"
                ),
            )
        else:
            warnings.append(
                f"mir_transmittance covers {mir_trans_summary.window_coverage * 100:.1f}% of 8-13 um "
                f"blackbody emission (minimum {MINIMUM_IR_WINDOW_COVERAGE * 100:.0f}% required)."
            )

    # Validate optical conservation against derived + fallback version values.
    rho_sol = derived_fields.get("solar_reflectance", existing_solar_reflectance)
    tau_sol = derived_fields.get("solar_transmittance", existing_solar_transmittance)
    if rho_sol + tau_sol > 1.0 + 1e-6:
        warnings.append(
            f"Optical conservation violated: solar_reflectance ({rho_sol:.4f}) + "
            f"solar_transmittance ({tau_sol:.4f}) = {rho_sol + tau_sol:.4f} > 1."
        )
        derived_fields.pop("solar_reflectance", None)
        derived_fields.pop("solar_transmittance", None)
        derived_provenance.pop("solar_reflectance", None)
        derived_provenance.pop("solar_transmittance", None)

    eps_ir = derived_fields.get("infrared_emissivity", existing_infrared_emissivity)
    tau_ir = derived_fields.get("infrared_transmittance", existing_infrared_transmittance)
    eps_win = derived_fields.get("infrared_emissivity_window")
    ir_invalid = False
    if eps_ir + tau_ir > 1.0 + 1e-6:
        ir_invalid = True
        warnings.append(
            f"Optical conservation violated: infrared_emissivity ({eps_ir:.4f}) + "
            f"infrared_transmittance ({tau_ir:.4f}) = {eps_ir + tau_ir:.4f} > 1."
        )
    elif eps_win is not None:
        try:
            _check_spectral_emissivity(eps_ir, eps_win, tau_ir)
        except ValueError as exc:
            ir_invalid = True
            warnings.append(f"Infrared band conservation violated: {exc}")

    if ir_invalid:
        for key in ("infrared_emissivity", "infrared_emissivity_window", "infrared_transmittance"):
            derived_fields.pop(key, None)
            derived_provenance.pop(key, None)

    return SpectralOpticalDerivation(
        material_version_id=material_version_id,
        version_number=version_number,
        temperature_k=temperature_k,
        minimum_solar_coverage=MINIMUM_SOLAR_COVERAGE,
        minimum_ir_window_coverage=MINIMUM_IR_WINDOW_COVERAGE,
        solar_reflectance_summary=solar_refl_summary,
        solar_transmittance_summary=solar_trans_summary,
        mir_emissivity_summary=mir_emis_summary,
        mir_transmittance_summary=mir_trans_summary,
        derived_fields=derived_fields,
        derived_provenance=derived_provenance,
        usable=bool(derived_fields),
        warnings=warnings,
    )

```

### File: `backend/app/services/spectral_summary.py`
```python
"""Planck-weighted band averages of uploaded IR spectra (Stage 10)."""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from app.schemas.material import SpectrumBandSummary
from app.services.planck import (
    WINDOW_LOWER_UM,
    WINDOW_UPPER_UM,
    blackbody_fraction,
    planck_shape,
)

GRID_POINTS = 401  # numerical: dense sub-grid so the Planck weight is well resolved


@dataclass(frozen=True)
class BandIntegral:
    weighted: float   # integral eps * B
    weight: float     # integral B
    coverage: float   # covered blackbody fraction / target blackbody fraction

    @property
    def average(self) -> float | None:
        return self.weighted / self.weight if self.weight > 0 else None


def band_integral(
    wavelengths: np.ndarray,
    values: np.ndarray,
    lower_um: float,
    upper_um: float,
    temperature_k: float,
) -> BandIntegral:
    lo = max(lower_um, float(wavelengths[0]))
    hi = min(upper_um, float(wavelengths[-1]))
    target = blackbody_fraction(upper_um * temperature_k) - blackbody_fraction(
        lower_um * temperature_k
    )

    if hi <= lo or target <= 0:
        return BandIntegral(0.0, 0.0, 0.0)

    inside = wavelengths[(wavelengths > lo) & (wavelengths < hi)]
    grid = np.unique(np.concatenate([np.linspace(lo, hi, GRID_POINTS), inside]))
    eps = np.interp(grid, wavelengths, values)
    weight = np.asarray([planck_shape(float(w), temperature_k) for w in grid])

    covered = blackbody_fraction(hi * temperature_k) - blackbody_fraction(lo * temperature_k)

    return BandIntegral(
        weighted=float(np.trapezoid(eps * weight, grid)),
        weight=float(np.trapezoid(weight, grid)),
        coverage=covered / target,
    )


def summarize_ir_spectrum(
    points: list[dict],
    *,
    spectrum_type: str,
    temperature_k: float,
) -> SpectrumBandSummary:
    wavelengths = np.asarray([p["wavelength_um"] for p in points], dtype=float)
    values = np.asarray([p["value"] for p in points], dtype=float)

    window = band_integral(wavelengths, values, WINDOW_LOWER_UM, WINDOW_UPPER_UM, temperature_k)
    measured = band_integral(wavelengths, values, 0.0, math.inf, temperature_k)

    outside_weight = measured.weight - window.weight
    outside = (
        (measured.weighted - window.weighted) / outside_weight
        if outside_weight > 1e-12 * max(measured.weight, 1e-300)
        else None
    )

    def rounded(value: float | None) -> float | None:
        return None if value is None else round(value, 5)

    return SpectrumBandSummary(
        spectrum_type=spectrum_type,
        temperature_k=temperature_k,
        window_lower_um=WINDOW_LOWER_UM,
        window_upper_um=WINDOW_UPPER_UM,
        measured_lower_um=float(wavelengths[0]),
        measured_upper_um=float(wavelengths[-1]),
        window_average=rounded(window.average),
        window_coverage=round(window.coverage, 5),
        broadband_average=rounded(measured.average),
        broadband_coverage=round(measured.coverage, 5),
        outside_window_average=rounded(outside),
    )
```

### File: `backend/app/services/spectrum_parser.py`
```python
from __future__ import annotations

import csv
import hashlib
import io
import math
from dataclasses import dataclass


MAX_SPECTRUM_FILE_SIZE = 2 * 1024 * 1024
MAX_SPECTRUM_POINTS = 20_000


@dataclass
class ParsedSpectrum:
    points: list[dict[str, float]]
    checksum_sha256: str
    minimum_wavelength_um: float
    maximum_wavelength_um: float


def _normalize_header(value: str) -> str:
    return (
        value.strip()
        .lower()
        .replace(" ", "_")
        .replace("µ", "u")
        .replace("μ", "u")
    )


def parse_spectrum_csv(
    file_bytes: bytes,
) -> ParsedSpectrum:
    if not file_bytes:
        raise ValueError("Uploaded file is empty")

    if len(file_bytes) > MAX_SPECTRUM_FILE_SIZE:
        raise ValueError(
            "Spectrum CSV cannot exceed 2 MB"
        )

    try:
        text = file_bytes.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise ValueError(
            "CSV must use UTF-8 encoding"
        ) from error

    reader = csv.DictReader(
        io.StringIO(text)
    )

    if not reader.fieldnames:
        raise ValueError("CSV is missing headers")

    header_map = {
        _normalize_header(name): name
        for name in reader.fieldnames
    }

    wavelength_candidates = [
        "wavelength_um",
        "wavelength",
        "lambda_um",
    ]

    value_candidates = [
        "value",
        "reflectance",
        "emissivity",
        "transmittance",
    ]

    wavelength_column = next(
        (
            header_map[name]
            for name in wavelength_candidates
            if name in header_map
        ),
        None,
    )

    value_column = next(
        (
            header_map[name]
            for name in value_candidates
            if name in header_map
        ),
        None,
    )

    if wavelength_column is None:
        raise ValueError(
            "CSV must include a 'wavelength_um' column"
        )

    if value_column is None:
        raise ValueError(
            "CSV must include a 'value' column"
        )

    points: list[dict[str, float]] = []

    for row_number, row in enumerate(
        reader,
        start=2,
    ):
        try:
            wavelength = float(
                row[wavelength_column]
            )
            value = float(
                row[value_column]
            )
        except (
            TypeError,
            ValueError,
            KeyError,
        ) as error:
            raise ValueError(
                f"Row {row_number} contains invalid values"
            ) from error

        if not math.isfinite(wavelength):
            raise ValueError(
                f"Row {row_number} wavelength is not a finite value"
            )

        if not math.isfinite(value):
            raise ValueError(
                f"Row {row_number} spectrum value is not a finite value"
            )

        if wavelength <= 0:
            raise ValueError(
                f"Row {row_number} wavelength must be positive"
            )

        if not 0 <= value <= 1:
            raise ValueError(
                f"Row {row_number} spectrum value must be between 0 and 1"
            )

        points.append(
            {
                "wavelength_um": wavelength,
                "value": value,
            }
        )

        if len(points) > MAX_SPECTRUM_POINTS:
            raise ValueError(
                f"Row {row_number} spectrum points cannot exceed 20000"
            )

    if len(points) < 2:
        raise ValueError("Spectrum file must contain at least two data points")

    wavelengths = [point["wavelength_um"] for point in points]

    for position, (previous, current) in enumerate(zip(wavelengths, wavelengths[1:]), start=3):
        if current <= previous:
            raise ValueError(
                f"Row {position}: wavelengths must be strictly increasing and unique"
            )

    return ParsedSpectrum(
        points=points,
        checksum_sha256=hashlib.sha256(
            file_bytes
        ).hexdigest(),
        minimum_wavelength_um=wavelengths[0],
        maximum_wavelength_um=wavelengths[-1],
    )
```

### File: `backend/app/services/stored_requests.py`
```python
"""Load request_json persisted by earlier stages (ADR 0009).

Requests stored before Stage 2 have no ``environment_assumptions`` key. Since
Stage 12 the schema default is the physical environment, so validating those
payloads directly would silently re-interpret them. Every load from the
database goes through ``load_stored_request``.
"""

from __future__ import annotations

from typing import Any, TypeVar

from pydantic import BaseModel

from app.schemas.environment import LEGACY_PRESET, preset_assumptions

ModelT = TypeVar("ModelT", bound=BaseModel)


def with_stored_environment(payload: dict[str, Any] | None) -> dict[str, Any]:
    data = dict(payload or {})
    if data.get("environment_assumptions") is None:
        data["environment_assumptions"] = preset_assumptions(LEGACY_PRESET).model_dump(mode="json")
    return data


def load_stored_request(model: type[ModelT], payload: dict[str, Any] | None) -> ModelT:
    return model.model_validate(with_stored_environment(payload))
```

### File: `backend/app/services/surrogate/__init__.py`
```python
"""Physics-trained surrogate models (Stage 13)."""
```

### File: `backend/app/services/surrogate/aggregate.py`
```python
"""Aggregate-level validation and error attribution (Stage 20, ADR 0020)."""

from __future__ import annotations

import hashlib
import math
from collections.abc import Mapping, Sequence
from typing import Any

import numpy as np
import pandas as pd

from app.schemas.optimization import MAX_AGGREGATED_METRICS
from app.schemas.surrogate import AggregateIntervalCalibration, AggregateMetrics, RegimeError

MAX_AGGREGATED = MAX_AGGREGATED_METRICS
ELIGIBLE_BASIS_TARGETS = frozenset({
    "mean_skin_cooling_c",
    "mean_core_cooling_c",
    "mean_set_cooling_c",
    "mean_heat_load_reduction_w_m2",
})
MIN_UNIT_DAYS = 3
MIN_AGGREGATE_UNITS = 8
ROUND = 6

BREAKDOWN_BINS: dict[str, tuple[float, ...]] = {
    "air_temperature_mean_c": (-math.inf, 10.0, 20.0, 30.0, 35.0, math.inf),
    "ghi_mean_w_m2": (-math.inf, 100.0, 300.0, 600.0, math.inf),
    "anchor_mean_skin_temperature_c": (-math.inf, 33.7, 35.0, math.inf),
    "anchor_state_skin_wettedness_mean": (-math.inf, 0.2, 0.4, 0.6, math.inf),
}


def is_cooling_target(target: str) -> bool:
    return target in ELIGIBLE_BASIS_TARGETS or "cooling" in target


def exposure_mask(frame: pd.DataFrame, minimum_air_temperature_c: float | None,
                  minimum_solar_radiation_w_m2: float | None, match_mode: str = "all") -> np.ndarray:
    conditions: list[np.ndarray] = []
    if minimum_air_temperature_c is not None and "air_temperature_mean_c" in frame.columns:
        conditions.append(frame["air_temperature_mean_c"].to_numpy(dtype=float) >= minimum_air_temperature_c)
    if minimum_solar_radiation_w_m2 is not None and "ghi_mean_w_m2" in frame.columns:
        conditions.append(frame["ghi_mean_w_m2"].to_numpy(dtype=float) >= minimum_solar_radiation_w_m2)
    if not conditions:
        return np.ones(len(frame), dtype=bool)
    stacked = np.vstack(conditions)
    return stacked.any(axis=0) if match_mode == "any" else stacked.all(axis=0)


def aggregation_units(frame: pd.DataFrame) -> np.ndarray:
    years = frame["sample_date"].astype(str).str.slice(0, 4)
    return (frame["city_id"].astype(str) + "|" + years + "|" + frame["material_index"].astype(str)).to_numpy()


def _aggregate(units: np.ndarray, weights: np.ndarray, y: np.ndarray, p: np.ndarray, target: str) -> pd.DataFrame:
    table = pd.DataFrame({"unit": units, "w": weights, "y": y, "p": p})
    sizes = table.groupby("unit")["y"].transform("size")
    table = table[sizes >= MIN_UNIT_DAYS]
    if table.empty:
        return table
    if target in MAX_AGGREGATED:
        return table.groupby("unit")[["y", "p"]].max()
    table = table.assign(wy=table["w"] * table["y"], wp=table["w"] * table["p"])
    sums = table.groupby("unit")[["w", "wy", "wp"]].sum()
    return pd.DataFrame({"y": sums["wy"] / sums["w"], "p": sums["wp"] / sums["w"]})


def _aggregate_triples(
    units: np.ndarray,
    cities: np.ndarray,
    weights: np.ndarray,
    y: np.ndarray,
    p: np.ndarray,
    lo: np.ndarray,
    hi: np.ndarray,
    target: str,
) -> pd.DataFrame:
    table = pd.DataFrame({
        "unit": units,
        "city": cities,
        "w": weights,
        "y": y,
        "p": p,
        "lo": lo,
        "hi": hi,
    })
    sizes = table.groupby("unit")["y"].transform("size")
    table = table[sizes >= MIN_UNIT_DAYS]
    if table.empty:
        return table
    city_by_unit = table.groupby("unit")["city"].first()
    if target in MAX_AGGREGATED:
        agg = table.groupby("unit")[["y", "p", "lo", "hi"]].max()
        agg["city"] = city_by_unit
        return agg
    table = table.assign(
        wy=table["w"] * table["y"],
        wp=table["w"] * table["p"],
        wlo=table["w"] * table["lo"],
        whi=table["w"] * table["hi"],
    )
    sums = table.groupby("unit")[["w", "wy", "wp", "wlo", "whi"]].sum()
    return pd.DataFrame({
        "y": sums["wy"] / sums["w"],
        "p": sums["wp"] / sums["w"],
        "lo": sums["wlo"] / sums["w"],
        "hi": sums["whi"] / sums["w"],
        "city": city_by_unit,
    })


def _signed_conformal_margin(y: np.ndarray, lower: np.ndarray, upper: np.ndarray, alpha: float) -> float:
    """Signed split-conformal quantile/ensemble margin (Romano et al., 2019)."""
    scores = np.maximum(lower - y, y - upper)
    n = len(scores)
    level = min(1.0, np.ceil((n + 1) * (1.0 - alpha)) / n)
    return float(np.quantile(scores, level, method="higher"))


def _balanced_two_half_mask(unit_ids: Sequence[str], cities: Sequence[str]) -> np.ndarray:
    distinct_cities = sorted(set(cities))
    if len(distinct_cities) >= 2:
        ranked_cities = sorted(
            distinct_cities,
            key=lambda cid: (hashlib.sha256(cid.encode("utf-8")).hexdigest(), cid),
        )
        half_a_cities = {cid for idx, cid in enumerate(ranked_cities) if idx % 2 == 0}
        mask = np.asarray([cid in half_a_cities for cid in cities], dtype=bool)
        if int(mask.sum()) >= 2 and int((~mask).sum()) >= 2:
            return mask
    ranked_units = sorted(
        set(unit_ids),
        key=lambda uid: (hashlib.sha256(uid.encode("utf-8")).hexdigest(), uid),
    )
    half_a_units = {uid for idx, uid in enumerate(ranked_units) if idx % 2 == 0}
    return np.asarray([uid in half_a_units for uid in unit_ids], dtype=bool)


def calibrate_aggregate_intervals_oof(
    frame: pd.DataFrame,
    targets: Sequence[str],
    observed: Mapping[str, np.ndarray],
    oof_triples: Mapping[str, np.ndarray],
    mask: np.ndarray,
    options: Any,
    *,
    calibration_split: str,
    nominal_coverage: float,
) -> tuple[list[AggregateIntervalCalibration], dict[str, float]]:
    """Calibrate city-year-material aggregate intervals from out-of-fold predictions (Stage 33, ADR 0033)."""
    units = aggregation_units(frame)
    cities = frame["city_id"].astype(str).to_numpy()
    weights = frame["weight_days"].to_numpy(dtype=float)
    eligible = exposure_mask(
        frame,
        options.aggregate_minimum_air_temperature_c,
        options.aggregate_minimum_solar_radiation_w_m2,
        options.aggregate_exposure_match_mode,
    )
    alpha = 1.0 - float(nominal_coverage)
    calibrations: list[AggregateIntervalCalibration] = []
    margins: dict[str, float] = {}
    for target in targets:
        if target not in oof_triples:
            continue
        y = np.asarray(observed[target], dtype=float)
        triple = np.asarray(oof_triples[target], dtype=float)
        p, lo, hi = triple[0], triple[1], triple[2]
        rows = mask & np.isfinite(y) & np.isfinite(p) & np.isfinite(lo) & np.isfinite(hi)
        cooling = is_cooling_target(target)
        if cooling:
            rows &= eligible
        if not rows.any():
            continue
        grouped = _aggregate_triples(
            units[rows], cities[rows], weights[rows], y[rows], p[rows], lo[rows], hi[rows], target
        )
        if len(grouped) < MIN_AGGREGATE_UNITS:
            continue

        y_agg = grouped["y"].to_numpy(dtype=float)
        p_agg = grouped["p"].to_numpy(dtype=float)
        lo_agg = grouped["lo"].to_numpy(dtype=float)
        hi_agg = grouped["hi"].to_numpy(dtype=float)

        raw_cov = float(np.mean((y_agg >= lo_agg - 1e-12) & (y_agg <= hi_agg + 1e-12)))
        raw_width = float(np.mean(hi_agg - lo_agg))
        full_margin = _signed_conformal_margin(y_agg, lo_agg, hi_agg, alpha)

        half_a = _balanced_two_half_mask(
            grouped.index.astype(str).tolist(),
            grouped["city"].astype(str).tolist(),
        )
        half_b = ~half_a
        if int(half_a.sum()) >= 2 and int(half_b.sum()) >= 2:
            m_a = _signed_conformal_margin(y_agg[half_a], lo_agg[half_a], hi_agg[half_a], alpha)
            m_b = _signed_conformal_margin(y_agg[half_b], lo_agg[half_b], hi_agg[half_b], alpha)
            lo_cal = np.empty_like(lo_agg)
            hi_cal = np.empty_like(hi_agg)
            lo_cal[half_b] = np.minimum(lo_agg[half_b] - m_a, p_agg[half_b])
            hi_cal[half_b] = np.maximum(hi_agg[half_b] + m_a, p_agg[half_b])
            lo_cal[half_a] = np.minimum(lo_agg[half_a] - m_b, p_agg[half_a])
            hi_cal[half_a] = np.maximum(hi_agg[half_a] + m_b, p_agg[half_a])
        else:
            lo_cal = np.minimum(lo_agg - full_margin, p_agg)
            hi_cal = np.maximum(hi_agg + full_margin, p_agg)

        cal_cov = float(np.mean((y_agg >= lo_cal - 1e-12) & (y_agg <= hi_cal + 1e-12)))
        cal_width = float(np.mean(hi_cal - lo_cal))
        rounded_margin = round(full_margin, ROUND)
        margins[target] = rounded_margin
        calibrations.append(AggregateIntervalCalibration(
            target=target,
            basis="eligible" if cooling else "all",
            calibration_split=calibration_split,
            unit_count=int(len(grouped)),
            nominal_coverage=round(float(nominal_coverage), ROUND),
            raw_coverage=round(raw_cov, ROUND),
            calibrated_coverage=round(cal_cov, ROUND),
            raw_mean_width=round(raw_width, ROUND),
            calibrated_mean_width=round(cal_width, ROUND),
            margin=rounded_margin,
        ))
    return calibrations, margins


def aggregate_metrics(frame: pd.DataFrame, targets: Sequence[str], observed: Mapping[str, np.ndarray],
                      point: Mapping[str, np.ndarray], mask: np.ndarray, options: Any) -> list[AggregateMetrics]:
    units = aggregation_units(frame)
    weights = frame["weight_days"].to_numpy(dtype=float)
    eligible = exposure_mask(
        frame,
        options.aggregate_minimum_air_temperature_c,
        options.aggregate_minimum_solar_radiation_w_m2,
        options.aggregate_exposure_match_mode,
    )
    out: list[AggregateMetrics] = []
    for target in targets:
        y = np.asarray(observed[target], dtype=float)
        p = np.asarray(point[target], dtype=float)
        rows = mask & np.isfinite(y) & np.isfinite(p)
        cooling = is_cooling_target(target)
        if cooling:
            rows &= eligible
        if not rows.any():
            continue
        grouped = _aggregate(units[rows], weights[rows], y[rows], p[rows], target)
        if grouped.empty:
            continue
        errors = (grouped["p"] - grouped["y"]).to_numpy(dtype=float)
        out.append(AggregateMetrics(
            target=target,
            basis="eligible" if cooling else "all",
            unit_count=int(len(grouped)),
            mae=round(float(np.mean(np.abs(errors))), ROUND),
            bias=round(float(np.mean(errors)), ROUND),
            max_abs_error=round(float(np.max(np.abs(errors))), ROUND),
            physics_spread=round(float(grouped["y"].std(ddof=0)), ROUND),
        ))
    return out


def _bin_label(edges: Sequence[float], index: int) -> str:
    low, high = edges[index], edges[index + 1]
    if math.isinf(low):
        return f"< {high:g}"
    if math.isinf(high):
        return f">= {low:g}"
    return f"[{low:g}, {high:g})"


def error_breakdown(frame: pd.DataFrame, targets: Sequence[str], observed: Mapping[str, np.ndarray],
                    point: Mapping[str, np.ndarray], mask: np.ndarray) -> list[RegimeError]:
    total = int(mask.sum())
    if total == 0:
        return []
    out: list[RegimeError] = []
    for feature, edges in BREAKDOWN_BINS.items():
        if feature not in frame.columns:
            continue
        values = frame[feature].to_numpy(dtype=float)
        bins = np.digitize(values, np.asarray(edges[1:-1], dtype=float))
        valid = mask & np.isfinite(values)
        for target in targets:
            errors = np.asarray(point[target], dtype=float) - np.asarray(observed[target], dtype=float)
            finite = valid & np.isfinite(errors)
            for index in range(len(edges) - 1):
                selected = finite & (bins == index)
                count = int(selected.sum())
                if count == 0:
                    continue
                e = errors[selected]
                out.append(RegimeError(
                    target=target, feature=feature, bin=_bin_label(edges, index), count=count,
                    share=round(count / total, 4), mae=round(float(np.mean(np.abs(e))), ROUND),
                    bias=round(float(np.mean(e)), ROUND),
                    p90_abs_error=round(float(np.quantile(np.abs(e), 0.9)), ROUND),
                ))
    return out

```

### File: `backend/app/services/surrogate/anchors.py`
```python
"""Physics anchors for residual surrogates (Stage 15/20).

Anchor runs contain the base-garment metric vector and, for format 2, time-weighted
thermoregulatory state features.
"""

from __future__ import annotations

import math
from collections.abc import Mapping
from typing import Any, get_args

from app.schemas.optimization import MetricName
from app.schemas.simulation import MaterialInput, ScenarioResult
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.exposure_statistics import time_weighted_mean
from app.services.model_parameters import get_parameter_value
from app.services.optimization.metrics import fraction_above
from app.services.optimization.variables import candidate_material, variable_value

ANCHOR_PREFIX = "anchor_"
ANCHOR_KEYS: tuple[str, ...] = ("city_id", "sample_date")
CLASSIC_ANCHOR_METRICS: tuple[str, ...] = (
    "mean_skin_temperature_c",
    "peak_skin_temperature_c",
    "peak_core_temperature_c",
    "skin_exceedance_fraction",
    "core_exceedance_fraction",
    "skin_excess_degree_hours",
    "core_excess_degree_hours",
    "mean_skin_cooling_c",
    "mean_core_cooling_c",
)
OPTIONAL_SET_ANCHOR_METRICS: tuple[str, ...] = (
    "mean_set_temperature_c",
    "peak_set_temperature_c",
    "mean_set_cooling_c",
    "set_discomfort_degree_hours",
    "set_cold_degree_hours",
    "mean_comfort_benefit_degree_hours",
    "mean_environmental_heat_load_w_m2",
    "mean_heat_load_reduction_w_m2",
    "mean_sweat_loss_g",
    "peak_dehydration_percent",
)
METRICS: tuple[str, ...] = get_args(MetricName)

REGIME_FEATURE_SET = "regime_informed"
ANCHOR_FORMAT_METRICS = 1
ANCHOR_FORMAT_STATE = 2
SKIN_SETPOINT_C = get_parameter_value("skin_setpoint_temperature")


def anchor_column(metric: str) -> str:
    return f"{ANCHOR_PREFIX}{metric}"


# Preserves exact 9-column compatibility with all pre-Stage-28 Parquet datasets & bundles.
ANCHOR_COLUMNS: tuple[str, ...] = tuple(anchor_column(m) for m in CLASSIC_ANCHOR_METRICS)
ALL_ANCHOR_COLUMNS: tuple[str, ...] = tuple(anchor_column(m) for m in METRICS)
ANCHOR_STATE_COLUMNS: tuple[str, ...] = (
    "anchor_state_skin_wettedness_mean",
    "anchor_state_evaporative_reserve_mean",
    "anchor_state_skin_blood_flow_mean",
    "anchor_state_skin_below_setpoint_fraction",
    "anchor_state_convection_mean_w_m2",
    "anchor_state_longwave_mean_w_m2",
    "anchor_state_absorbed_solar_mean_w_m2",
    "anchor_state_core_to_skin_mean_w_m2",
)


def uses_anchor_state(source: Mapping[str, Any] | str | None) -> bool:
    feature_set = source if isinstance(source, str) or source is None else source.get("feature_set")
    return feature_set == REGIME_FEATURE_SET


def base_parameters(spec: SurrogateDatasetCreate) -> dict[str, float]:
    return {name: variable_value(spec.base_material, name) for name in spec.variable_names}


def anchor_material(spec: SurrogateDatasetCreate) -> MaterialInput:
    return candidate_material(spec.base_material, base_parameters(spec))


def anchor_values(metrics) -> dict[str, float]:
    out: dict[str, float] = {}
    for m in CLASSIC_ANCHOR_METRICS:
        out[anchor_column(m)] = float(getattr(metrics, m))
    for m in OPTIONAL_SET_ANCHOR_METRICS:
        val = getattr(metrics, m, None)
        if val is not None:
            out[anchor_column(m)] = float(val)
    return out


def _mean(minutes, values) -> float:
    pairs = [(float(m), float(v)) for m, v in zip(minutes, values)
             if v is not None and math.isfinite(float(v))]
    if not pairs:
        return math.nan
    return float(time_weighted_mean([m for m, _ in pairs], [v for _, v in pairs]))


def _evaporative_reserve(point) -> float | None:
    maximum = point.maximum_evaporation_w_m2
    if maximum is None:
        return None
    if maximum <= 0.0:
        return 0.0
    return min(1.0, max(0.0, 1.0 - point.evaporation_w_m2 / maximum))


def anchor_state_values(result: ScenarioResult) -> dict[str, float]:
    points = result.time_series
    minutes = [p.minute for p in points]
    skin = [p.skin_temperature_c for p in points]
    below = 1.0 - fraction_above(minutes, skin, SKIN_SETPOINT_C) if points else math.nan
    return {
        "anchor_state_skin_wettedness_mean": _mean(minutes, [p.skin_wettedness for p in points]),
        "anchor_state_evaporative_reserve_mean": _mean(minutes, [_evaporative_reserve(p) for p in points]),
        "anchor_state_skin_blood_flow_mean": _mean(minutes, [p.skin_blood_flow_kg_h_m2 for p in points]),
        "anchor_state_skin_below_setpoint_fraction": float(below),
        "anchor_state_convection_mean_w_m2": _mean(minutes, [p.convection_w_m2 for p in points]),
        "anchor_state_longwave_mean_w_m2": _mean(minutes, [p.longwave_radiation_w_m2 for p in points]),
        "anchor_state_absorbed_solar_mean_w_m2": _mean(minutes, [p.absorbed_solar_w_m2 for p in points]),
        "anchor_state_core_to_skin_mean_w_m2": _mean(minutes, [p.core_to_skin_w_m2 for p in points]),
    }

```

### File: `backend/app/services/surrogate/atlas.py`
```python
"""Surrogate climate atlas: precomputed day context + fast material queries (Stage 18, ADR 0018).

Build: per (city, sample day) run the control garment, the anchor (anchored models), the weather
features, the domain check, the exposure statistics and the control degree-hours once.
Query: surrogate inference on in-domain days only, aggregated with the global-batch rules, so a
verification batch with the same context measures surrogate error and nothing else.
"""

from __future__ import annotations

import asyncio
import csv
import io
import math
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta
from functools import lru_cache
from pathlib import Path
from time import perf_counter
from typing import Any

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from app.core.cities import get_city
from app.schemas.atlas import (
    AtlasCityContext, AtlasCityPrediction, AtlasComparisonRow, AtlasContextSummary, AtlasCreate,
    AtlasDetail, AtlasMaterial, AtlasMaterialResult, AtlasMaterialSummary, AtlasMetricSummary,
    AtlasQueryResponse, AtlasResponse, AtlasVerificationComparison, AtlasVerificationRecord,
)
from app.schemas.global_batch import GlobalBatchCreate
from app.schemas.simulation import MaterialInput
from app.schemas.surrogate import DEFAULT_MAE_THRESHOLDS, SurrogateDatasetCreate, TargetPrediction
from app.services.climate_adaptation import get_next_month_start, is_exposure_eligible
from app.services.environment_model import padding_hours_for, weather_request_options
from app.services.exposure_statistics import time_weighted_mean
from app.services.global_batch_export import analytics_metric_of, heat_stress_of, two_sided_comfort_of
from app.services.heat_stress import excess_degree_hours
from app.services.optimization.evaluator import SampleWindowSpec, prepare_samples
from app.services.optimization.metrics import set_discomfort_and_cold_dh
from app.services.weather import get_historical_weather_range
from app.services.optimization.variables import candidate_material
from app.services.surrogate.anchors import anchor_material, base_parameters
from app.services.surrogate.domain import bundle_material_domain
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.dataset_io import file_sha256
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import evaluate_material
from app.services.surrogate.inference import MATERIAL_DISTANCE, sample_domain_violations
from app.services.surrogate.predictor import bundle_target_mode, is_anchored, predict_table, with_features
from app.services.weather_interpolation import WeatherInterpolator
from app.services.surrogate.temporal import IN_TRAINING, temporal_warning

COOLING = "mean_skin_cooling_c"
CORE = "mean_core_cooling_c"
SET_COOLING = "mean_set_cooling_c"
DOSE = "skin_excess_degree_hours"
HEAT_LOAD_REDUCTION = "mean_heat_load_reduction_w_m2"
COMFORT_BENEFIT = "mean_comfort_benefit_degree_hours"
COLD_DOSE = "set_cold_degree_hours"
SWEAT_LOSS = "mean_sweat_loss_g"
PEAK_DEHYDRATION = "peak_dehydration_percent"
BOUND_TOLERANCE = 1e-9
SHARE_TOLERANCE = 1e-12

METRIC_COOLING = "annual_mean_skin_cooling_c"
METRIC_SET_COOLING = "annual_mean_set_cooling_c"
METRIC_RATE = "adaptation_rate_percent"
METRIC_DOSE = "skin_excess_degree_hours_avoided"
METRIC_HEAT_LOAD = "annual_mean_heat_load_reduction_w_m2"
METRIC_NET_COMFORT = "net_comfort_benefit_degree_hours"
METRIC_OVERCOOLING = "overcooling_degree_hours"
VERIFY_METRICS: tuple[str, ...] = (METRIC_COOLING, METRIC_RATE, METRIC_DOSE)
VERIFY_MAE_FACTOR = 1.5
VERIFY_MIN_SPEARMAN = 0.8
VERIFY_RATE_MAE_PP = 10.0
MIN_SPEARMAN_CITIES = 3
RANK_SPREAD_FACTOR = 2.0

Progress = Callable[[int, str], None]
Triple = tuple[np.ndarray, np.ndarray, np.ndarray]


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------

def window_exposure(interpolator: WeatherInterpolator, duration_minutes: int) -> tuple[float, float]:
    """Exposure-window mean air temperature and GHI, identical to compute_exposure_window_statistics."""
    end = duration_minutes * 60.0
    relative = interpolator.relative_seconds
    knots = np.concatenate(([0.0], relative[(relative > 0.0) & (relative < end)], [end]))
    air = np.interp(knots, relative, interpolator.temperatures)
    ghi = np.maximum(0.0, np.interp(knots, relative, interpolator.ghi_values))
    return time_weighted_mean(knots, air), time_weighted_mean(knots, ghi)


def _control_two_sided_fields(control: Any, spec: SurrogateDatasetCreate) -> dict[str, float | None]:
    minutes = [float(p.minute) for p in control.time_series]
    c_sets = [getattr(p, "set_temperature_c", None) for p in control.time_series]
    ctrl_ddh: float | None = None
    ctrl_cdh: float | None = None
    if c_sets and all(v is not None for v in c_sets):
        d_val, c_val = set_discomfort_and_cold_dh(
            minutes,
            [float(v) for v in c_sets if v is not None],
            spec.comfort_band_lower_set_c,
            spec.comfort_band_upper_set_c,
        )
        ctrl_ddh = round(d_val, 6)
        ctrl_cdh = round(c_val, 6)
    wb = getattr(control, "water_balance", None)
    ctrl_sweat = None if wb is None else round(float(wb.total_sweat_loss_g), 4)
    return {
        "control_set_discomfort_degree_hours": ctrl_ddh,
        "control_set_cold_degree_hours": ctrl_cdh,
        "control_sweat_loss_g": ctrl_sweat,
    }


def atlas_window(spec: SurrogateDatasetCreate, request: AtlasCreate, city_id: str) -> SampleWindowSpec:
    return SampleWindowSpec(
        city_id=city_id, year=request.year, months=request.months,
        sample_days_per_month=request.sample_days_per_month,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes, person=spec.person,
        control_material=spec.control_material, environment_assumptions=spec.environment_assumptions,
        year_months=request.ordered_year_months,
    )


@dataclass
class AtlasContextOutput:
    frame: pd.DataFrame
    summary: AtlasContextSummary


async def build_atlas_context(
    request: AtlasCreate, bundle: dict, *, progress: Progress = lambda p, s: None,
) -> AtlasContextOutput:
    started = perf_counter()
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    anchored = is_anchored(bundle)
    anchor = anchor_material(spec) if anchored else None
    cities = [get_city(c) for c in (request.city_ids or [])]
    if not cities:
        raise ValueError("atlas has no cities")

    rows: list[dict] = []
    skipped: list[dict] = []
    payloads: dict[str, str | None] = {}
    simulations = 0
    for position, city in enumerate(cities):
        progress(2 + round(93 * position / len(cities)), f"preparing_{city.id}")
        if city.id.startswith("grid_") and len(request.ordered_year_months) > 1:
            first_y, first_m = request.ordered_year_months[0]
            last_y, last_m = request.ordered_year_months[-1]
            span_start = datetime(first_y, first_m, 1)
            span_end = get_next_month_start(year=last_y, month=last_m) + timedelta(
                hours=spec.local_start_hour,
                minutes=spec.duration_minutes,
            )
            for attempt in range(3):
                try:
                    await get_historical_weather_range(
                        city=city,
                        start_time_local=span_start,
                        end_time_local=span_end,
                        padding_hours=padding_hours_for(spec.environment_assumptions),
                        require_window_coverage=False,
                        **weather_request_options(spec.environment_assumptions),
                    )
                    break
                except Exception:  # noqa: BLE001
                    if attempt == 2:
                        break
                    await asyncio.sleep(1.0 * (attempt + 1))
        report = await prepare_samples(atlas_window(spec, request, city.id), require_samples=False)
        skipped.extend({**item, "city_id": city.id} for item in report.skipped)
        payloads.update({f"{city.id}-{month}": sha for month, sha in report.weather_payload_sha256.items()})
        for sample in report.samples:
            progress(2 + round(93 * position / len(cities)), f"analyzing_{city.id}")
            simulations += 1  # control run inside prepare_samples
            values = weather_features(sample.interpolator, spec.duration_minutes)
            if anchored:
                values.update(anchor_context_values(sample, spec, bundle, anchor))
                simulations += 1
            violations = sample_domain_violations(bundle, values)
            air, ghi = window_exposure(sample.interpolator, spec.duration_minutes)
            rows.append({
                "city_id": city.id,
                "latitude": city.latitude,
                "month": sample.start_time_local.month,
                "sample_date": sample.start_time_local.date().isoformat(),
                "weight_days": int(sample.weight_days),
                "exposure_mean_air_temperature_c": air,
                "exposure_mean_ghi_w_m2": ghi,
                "exposure_eligible": bool(is_exposure_eligible(
                    mean_air_temperature_c=air, mean_solar_radiation_w_m2=ghi, request=request)),
                "control_skin_excess_degree_hours": excess_degree_hours(
                    sample.control, "skin_temperature_c", spec.skin_threshold_c),
                **_control_two_sided_fields(sample.control, spec),
                "in_domain": not violations,
                "domain_violations": ",".join(violations),
                **values,
            })
    if not rows:
        raise RuntimeError("No usable sample day: every sample failed weather validation")

    frame = pd.DataFrame(rows)
    training = set(bundle.get("training_cities", []))
    contexts = []
    for city in cities:
        part = frame[frame["city_id"] == city.id]
        weights = part["weight_days"].to_numpy(dtype=float)
        inside = part["in_domain"].to_numpy(dtype=bool)
        eligible = inside & part["exposure_eligible"].to_numpy(dtype=bool)
        total = float(weights.sum())
        contexts.append(AtlasCityContext(
            city_id=city.id, city_name=city.name, country=city.country, latitude=city.latitude,
            longitude=city.longitude, in_training=city.id in training, sample_count=len(part),
            skipped_sample_count=sum(1 for s in skipped if s["city_id"] == city.id),
            weighted_days=int(total), in_domain_weighted_days=int(weights[inside].sum()),
            eligible_weighted_days=int(weights[eligible].sum()),
            in_domain_share=round(float(weights[inside].sum()) / total, 4) if total > 0 else 0.0,
        ))

    summary = AtlasContextSummary(
        target_mode=bundle_target_mode(bundle), sample_count=len(frame),
        in_domain_sample_count=int(frame["in_domain"].sum()), skipped_sample_count=len(skipped),
        context_simulations=simulations, cities=contexts,
        untrained_city_ids=sorted(c.id for c in cities if c.id not in training),
        skipped_samples=skipped, weather_payload_sha256=payloads,
        elapsed_seconds=round(perf_counter() - started, 3),
    )
    return AtlasContextOutput(frame, summary)


@lru_cache(maxsize=8)
def load_atlas_context(path: str, sha256: str) -> pd.DataFrame:
    """Read-only cached context. Callers must not mutate the returned frame."""
    file = Path(path)
    if not file.exists():
        raise FileNotFoundError(f"atlas context not found: {path}")
    if file_sha256(file) != sha256:
        raise ValueError(f"atlas context checksum mismatch: {path}")
    return pd.read_parquet(file)


# --------------------------------------------------------------------------
# Query
# --------------------------------------------------------------------------

@dataclass
class ResolvedMaterial:
    label: str
    parameters: dict[str, float]
    material: MaterialInput | None
    message: str | None
    out_of_range: list[str]


def resolve_atlas_material(spec: SurrogateDatasetCreate, item: AtlasMaterial) -> ResolvedMaterial:
    names = spec.variable_names
    parameters = {**base_parameters(spec), **{k: float(v) for k, v in item.parameters.items() if k in names}}
    unknown = sorted(set(item.parameters) - set(names))
    if unknown:
        return ResolvedMaterial(item.label, parameters, None,
                                "not variables of the surrogate model: " + ", ".join(unknown), [])
    try:
        material = candidate_material(spec.base_material, parameters)
    except ValueError as error:
        return ResolvedMaterial(item.label, parameters, None, f"physically impossible garment: {error}"[:300], [])
    out = [v.name for v in spec.variables
           if parameters[v.name] < v.lower - BOUND_TOLERANCE or parameters[v.name] > v.upper + BOUND_TOLERANCE]
    message = None if not out else "outside the surrogate training range: " + ", ".join(out)
    return ResolvedMaterial(item.label, parameters, material, message, out)


def _weighted_mean(weights: np.ndarray, values: np.ndarray) -> float | None:
    total = float(weights.sum())
    return None if total <= 0 else float(np.dot(weights, values) / total)


def _triple(
    weights: np.ndarray,
    frame: pd.DataFrame,
    target: str,
    margin: float | None = None,
) -> TargetPrediction | None:
    if f"p:{target}" not in frame.columns:
        return None
    point = _weighted_mean(weights, frame[f"p:{target}"].to_numpy(dtype=float))
    if point is None:
        return None
    lower = _weighted_mean(weights, frame[f"lo:{target}"].to_numpy(dtype=float))
    upper = _weighted_mean(weights, frame[f"hi:{target}"].to_numpy(dtype=float))
    if margin is not None:
        lower = min(lower - margin, point)
        upper = max(upper + margin, point)
    return TargetPrediction(value=round(point, 6), lower=round(lower, 6), upper=round(upper, 6))


@dataclass(frozen=True)
class _PreindexedCitySlice:
    city: Any
    total: float
    covered: float
    share: float
    scale: float
    ins_idx: np.ndarray
    row_weights: np.ndarray
    elig_idx: np.ndarray
    eligible_weights: np.ndarray
    elig_sum: float
    ctrl_dose: np.ndarray | None
    ctrl_cdh: np.ndarray | None


@dataclass(frozen=True)
class _PreindexedAtlasContext:
    inside: pd.DataFrame
    inside_len: int
    city_slices: tuple[_PreindexedCitySlice, ...]


def _preindex_atlas_context(context: pd.DataFrame) -> _PreindexedAtlasContext:
    in_domain_mask = context["in_domain"].to_numpy(dtype=bool)
    inside = context.loc[in_domain_mask].reset_index(drop=True)
    ctx_city_col = context["city_id"].astype(str)
    ins_city_col = inside["city_id"].astype(str)
    city_order = list(dict.fromkeys(ctx_city_col))
    ctx_groups = context.groupby(ctx_city_col, sort=False).indices
    ins_groups = inside.groupby(ins_city_col, sort=False).indices

    ctx_weights = context["weight_days"].to_numpy(dtype=float)
    ins_weights = inside["weight_days"].to_numpy(dtype=float)
    ins_eligible = inside["exposure_eligible"].to_numpy(dtype=bool)
    has_ctrl_dose = "control_skin_excess_degree_hours" in inside.columns
    ins_ctrl_dose = (
        inside["control_skin_excess_degree_hours"].to_numpy(dtype=float)
        if has_ctrl_dose
        else None
    )
    has_ctrl_cdh = "control_set_cold_degree_hours" in inside.columns
    ins_ctrl_cdh_series = inside["control_set_cold_degree_hours"] if has_ctrl_cdh else None

    empty_idx = np.empty(0, dtype=int)
    slices: list[_PreindexedCitySlice] = []
    for city_id in city_order:
        city = get_city(city_id)
        c_idx = np.asarray(ctx_groups.get(city_id, empty_idx), dtype=int)
        i_idx = np.asarray(ins_groups.get(city_id, empty_idx), dtype=int)
        total = float(ctx_weights[c_idx].sum()) if len(c_idx) else 0.0
        row_w = ins_weights[i_idx]
        covered = float(row_w.sum()) if len(i_idx) else 0.0
        share = covered / total if total > 0 else 0.0
        scale = (total / covered) if covered > 0 else 1.0
        elig_local = ins_eligible[i_idx]
        e_idx = i_idx[elig_local]
        elig_w = row_w[elig_local]
        elig_sum = float(elig_w.sum()) if len(e_idx) else 0.0
        c_dose = ins_ctrl_dose[i_idx] if (ins_ctrl_dose is not None and len(i_idx)) else None
        c_cdh: np.ndarray | None = None
        if (
            ins_ctrl_cdh_series is not None
            and len(i_idx)
            and bool(ins_ctrl_cdh_series.iloc[i_idx].notna().all())
        ):
            c_cdh = ins_ctrl_cdh_series.iloc[i_idx].to_numpy(dtype=float)
        slices.append(
            _PreindexedCitySlice(
                city=city,
                total=total,
                covered=covered,
                share=share,
                scale=scale,
                ins_idx=i_idx,
                row_weights=row_w,
                elig_idx=e_idx,
                eligible_weights=elig_w,
                elig_sum=elig_sum,
                ctrl_dose=c_dose,
                ctrl_cdh=c_cdh,
            )
        )
    return _PreindexedAtlasContext(
        inside=inside,
        inside_len=len(inside),
        city_slices=tuple(slices),
    )


def _triple_indexed(
    weights: np.ndarray,
    weight_sum: float,
    idx: np.ndarray,
    pred_arrays: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]],
    target: str,
    margin: float | None = None,
) -> TargetPrediction | None:
    if target not in pred_arrays or weight_sum <= 0:
        return None
    p_arr, lo_arr, hi_arr = pred_arrays[target]
    point = float(np.dot(weights, p_arr[idx]) / weight_sum)
    lower = float(np.dot(weights, lo_arr[idx]) / weight_sum)
    upper = float(np.dot(weights, hi_arr[idx]) / weight_sum)
    if margin is not None:
        lower = min(lower - margin, point)
        upper = max(upper + margin, point)
    return TargetPrediction(value=round(point, 6), lower=round(lower, 6), upper=round(upper, 6))


def summarize_cities(
    context: pd.DataFrame,
    predictions: dict[str, Triple],
    *,
    request: AtlasCreate,
    values_trusted: bool,
    aggregate_margins: dict[str, float] | None = None,
    _preindexed: _PreindexedAtlasContext | None = None,
) -> list[AtlasCityPrediction]:
    """Global-batch aggregation per city. ``predictions`` are aligned with the in-domain rows of ``context``."""
    margins = aggregate_margins or {}
    pre = _preindex_atlas_context(context) if _preindexed is None else _preindexed
    pred_arrays: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
    for target, (point, lower, upper) in predictions.items():
        if len(point) != pre.inside_len:
            raise ValueError("predictions are not aligned with the in-domain rows of the atlas")
        pred_arrays[target] = (
            np.asarray(point, dtype=float),
            np.asarray(lower, dtype=float),
            np.asarray(upper, dtype=float),
        )

    threshold = request.minimum_skin_improvement_c
    m_cooling = float(margins[COOLING]) if COOLING in margins else None
    m_core = float(margins[CORE]) if CORE in margins else None
    m_set = float(margins[SET_COOLING]) if SET_COOLING in margins else None
    m_heat = float(margins[HEAT_LOAD_REDUCTION]) if HEAT_LOAD_REDUCTION in margins else None
    m_sweat = float(margins[SWEAT_LOSS]) if SWEAT_LOSS in margins else None

    out: list[AtlasCityPrediction] = []
    for cs in pre.city_slices:
        city = cs.city
        total = cs.total
        covered = cs.covered
        share = cs.share
        scale = cs.scale
        ins_idx = cs.ins_idx
        row_weights = cs.row_weights
        elig_idx = cs.elig_idx
        eligible_weights = cs.eligible_weights
        elig_sum = cs.elig_sum

        cooling = _triple_indexed(eligible_weights, elig_sum, elig_idx, pred_arrays, COOLING, m_cooling)
        core = _triple_indexed(eligible_weights, elig_sum, elig_idx, pred_arrays, CORE, m_core)
        set_cooling = _triple_indexed(eligible_weights, elig_sum, elig_idx, pred_arrays, SET_COOLING, m_set)

        rates: list[float | None] = [None, None, None]
        if cooling is not None:
            c_triples = pred_arrays[COOLING]
            rates = [
                round(100.0 * float(eligible_weights[arr[elig_idx] >= threshold].sum()) / elig_sum, 4)
                for arr in c_triples
            ]

        dose, extrapolated = None, False
        if DOSE in pred_arrays and covered > 0 and cs.ctrl_dose is not None:
            control = cs.ctrl_dose
            extrapolated = share < 1.0 - SHARE_TOLERANCE
            p_d, lo_d, hi_d = pred_arrays[DOSE]
            val_dose = float(np.dot(row_weights, control - p_d[ins_idx])) * scale
            lo_dose = float(np.dot(row_weights, control - hi_d[ins_idx])) * scale
            hi_dose = float(np.dot(row_weights, control - lo_d[ins_idx])) * scale
            if DOSE in margins:
                scaled_m = total * float(margins[DOSE])
                lo_dose = min(lo_dose - scaled_m, val_dose)
                hi_dose = max(hi_dose + scaled_m, val_dose)
            dose = TargetPrediction(
                value=round(val_dose, 4),
                lower=round(lo_dose, 4),
                upper=round(hi_dose, 4),
            )

        if elig_sum > 0:
            heat_load = _triple_indexed(
                eligible_weights, elig_sum, elig_idx, pred_arrays, HEAT_LOAD_REDUCTION, m_heat
            )
        else:
            heat_load = _triple_indexed(
                row_weights, covered, ins_idx, pred_arrays, HEAT_LOAD_REDUCTION, m_heat
            )

        net_comfort = None
        if COMFORT_BENEFIT in pred_arrays and covered > 0:
            extrapolated = extrapolated or (share < 1.0 - SHARE_TOLERANCE)
            p_cb, lo_cb, hi_cb = pred_arrays[COMFORT_BENEFIT]
            val_cb = float(np.dot(row_weights, p_cb[ins_idx])) * scale
            lo_cb = min(float(np.dot(row_weights, lo_cb[ins_idx])) * scale, val_cb)
            hi_cb = max(float(np.dot(row_weights, hi_cb[ins_idx])) * scale, val_cb)
            if COMFORT_BENEFIT in margins:
                scaled_m = total * float(margins[COMFORT_BENEFIT])
                lo_cb = min(lo_cb - scaled_m, val_cb)
                hi_cb = max(hi_cb + scaled_m, val_cb)
            net_comfort = TargetPrediction(
                value=round(val_cb, 4),
                lower=round(lo_cb, 4),
                upper=round(hi_cb, 4),
            )

        overcooling = None
        if COLD_DOSE in pred_arrays and covered > 0 and cs.ctrl_cdh is not None:
            extrapolated = extrapolated or (share < 1.0 - SHARE_TOLERANCE)
            ctrl_cdh = cs.ctrl_cdh
            p_cd, lo_cd, hi_cd = pred_arrays[COLD_DOSE]
            val_oc = float(np.dot(row_weights, np.maximum(0.0, p_cd[ins_idx] - ctrl_cdh))) * scale
            lo_oc = min(
                float(np.dot(row_weights, np.maximum(0.0, lo_cd[ins_idx] - ctrl_cdh))) * scale,
                val_oc,
            )
            hi_oc = max(
                float(np.dot(row_weights, np.maximum(0.0, hi_cd[ins_idx] - ctrl_cdh))) * scale,
                val_oc,
            )
            if COLD_DOSE in margins:
                scaled_m = total * float(margins[COLD_DOSE])
                lo_oc = min(lo_oc - scaled_m, val_oc)
                hi_oc = max(hi_oc + scaled_m, val_oc)
            overcooling = TargetPrediction(
                value=round(val_oc, 4),
                lower=round(lo_oc, 4),
                upper=round(hi_oc, 4),
            )

        rc_sweat = _triple_indexed(row_weights, covered, ins_idx, pred_arrays, SWEAT_LOSS, m_sweat)

        peak_dehydration = None
        if PEAK_DEHYDRATION in pred_arrays and len(ins_idx) > 0:
            p_dh, lo_dh, hi_dh = pred_arrays[PEAK_DEHYDRATION]
            val_dh = float(np.max(p_dh[ins_idx]))
            lo_dh = min(float(np.max(lo_dh[ins_idx])), val_dh)
            hi_dh = max(float(np.max(hi_dh[ins_idx])), val_dh)
            if PEAK_DEHYDRATION in margins:
                m_dh = float(margins[PEAK_DEHYDRATION])
                lo_dh = min(lo_dh - m_dh, val_dh)
                hi_dh = max(hi_dh + m_dh, val_dh)
            peak_dehydration = TargetPrediction(
                value=round(val_dh, 6),
                lower=round(lo_dh, 6),
                upper=round(hi_dh, 6),
            )

        trusted = values_trusted and share >= request.minimum_in_domain_share - SHARE_TOLERANCE
        out.append(AtlasCityPrediction(
            city_id=city.id, city_name=city.name, country=city.country, latitude=city.latitude,
            longitude=city.longitude, source="surrogate" if trusted else "physics_required",
            in_domain_share=round(share, 4), weighted_days=int(total),
            eligible_weighted_days=int(elig_sum),
            annual_mean_skin_cooling_c=cooling, annual_mean_core_cooling_c=core,
            annual_mean_set_cooling_c=set_cooling,
            adaptation_rate_percent=rates[0], adaptation_rate_lower_percent=rates[1],
            adaptation_rate_upper_percent=rates[2],
            skin_excess_degree_hours_avoided=dose, degree_hours_extrapolated=extrapolated,
            annual_mean_heat_load_reduction_w_m2=heat_load,
            net_comfort_benefit_degree_hours=net_comfort,
            overcooling_degree_hours=overcooling,
            rc_mean_sweat_loss_g=rc_sweat,
            peak_dehydration_percent=peak_dehydration,
        ))
    return out


def material_summary(cities: Sequence[AtlasCityPrediction]) -> AtlasMaterialSummary:
    trusted = {c.city_id: c.annual_mean_skin_cooling_c.value for c in cities
               if c.source == "surrogate" and c.annual_mean_skin_cooling_c is not None}
    trusted_set = [c.annual_mean_set_cooling_c.value for c in cities
                   if c.source == "surrogate" and c.annual_mean_set_cooling_c is not None]
    trusted_heat = [c.annual_mean_heat_load_reduction_w_m2.value for c in cities
                    if c.source == "surrogate" and c.annual_mean_heat_load_reduction_w_m2 is not None]
    return AtlasMaterialSummary(
        surrogate_city_count=sum(c.source == "surrogate" for c in cities),
        physics_required_city_count=sum(c.source == "physics_required" for c in cities),
        mean_annual_skin_cooling_c=round(float(np.mean(list(trusted.values()))), 6) if trusted else None,
        mean_annual_set_cooling_c=round(float(np.mean(trusted_set)), 6) if trusted_set else None,
        mean_annual_heat_load_reduction_w_m2=round(float(np.mean(trusted_heat)), 4) if trusted_heat else None,
        best_city_id=max(trusted, key=trusted.get) if trusted else None,
        worst_city_id=min(trusted, key=trusted.get) if trusted else None,
    )


AGGREGATE_RULE_FIELDS = (
    ("aggregate_minimum_air_temperature_c", "minimum_air_temperature_c"),
    ("aggregate_minimum_solar_radiation_w_m2", "minimum_solar_radiation_w_m2"),
    ("aggregate_exposure_match_mode", "exposure_match_mode"),
)


def aggregate_rule_mismatch(bundle: dict, request: AtlasCreate) -> list[str]:
    training = bundle.get("training") or {}
    return [atlas_field for model_field, atlas_field in AGGREGATE_RULE_FIELDS
            if model_field in training and training[model_field] != getattr(request, atlas_field)]


def rank_materials(results: Sequence[AtlasMaterialResult]) -> None:
    """Within-city rank by annual mean skin cooling (ranking use, ADR 0016)."""
    valid = [r for r in results if r.cities]
    if not valid:
        return
    for index in range(len(valid[0].cities)):
        scored = [(r.cities[index].annual_mean_skin_cooling_c.value, r) for r in valid
                  if r.cities[index].annual_mean_skin_cooling_c is not None]
        for rank, (_, result) in enumerate(sorted(scored, key=lambda item: -item[0]), start=1):
            result.cities[index].rank = rank


def query_atlas(
    bundle: dict, context: pd.DataFrame, request: AtlasCreate, items: Sequence[AtlasMaterial], *,
    atlas_id: str, model_id: str, values_trusted: bool, accepted_uses: Sequence[str],
    temporal_status: str = IN_TRAINING, training_years: Sequence[int] = (),
) -> AtlasQueryResponse:
    started = perf_counter()
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    mat_domain = bundle_material_domain(bundle)
    aggregate_margins = {k: float(v) for k, v in (bundle.get("aggregate_margins") or {}).items()}
    interval_calibrated = bool(aggregate_margins)
    pre = _preindex_atlas_context(context)
    inside = pre.inside
    inside_len = pre.inside_len
    resolved_entries: list[tuple[AtlasMaterial, ResolvedMaterial, dict[str, float], bool]] = []
    valid_batch_indices: list[int] = []
    for pos, item in enumerate(items):
        resolved = resolve_atlas_material(spec, item)
        rounded = {k: round(v, 6) for k, v in resolved.parameters.items()}
        is_valid = resolved.material is not None and not resolved.out_of_range
        mat_sparse = (
            is_valid
            and mat_domain is not None
            and mat_domain.distance_of(resolved.parameters) > mat_domain.threshold
        )
        resolved_entries.append((item, resolved, rounded, mat_sparse))
        if is_valid:
            valid_batch_indices.append(pos)

    batched_predictions: dict[int, dict[str, Triple]] = {}
    rows = 0
    if inside_len > 0 and valid_batch_indices:
        if len(valid_batch_indices) == 1:
            only_pos = valid_batch_indices[0]
            _, only_res, _, _ = resolved_entries[only_pos]
            q_vals = material_quantities(only_res.material)
            table = inside.assign(**only_res.parameters, **q_vals, material_index=0)
            batched_predictions[only_pos] = predict_table(
                bundle,
                with_features(bundle, spec, table),
            )
            rows = inside_len
        else:
            tables = []
            for batch_k, entry_pos in enumerate(valid_batch_indices):
                _, res, _, _ = resolved_entries[entry_pos]
                q_vals = material_quantities(res.material)
                tables.append(inside.assign(**res.parameters, **q_vals, material_index=batch_k))
            combined_table = pd.concat(tables, ignore_index=True)
            combined_preds = predict_table(
                bundle,
                with_features(bundle, spec, combined_table),
            )
            rows = len(combined_table)
            for batch_k, entry_pos in enumerate(valid_batch_indices):
                sl = slice(batch_k * inside_len, (batch_k + 1) * inside_len)
                batched_predictions[entry_pos] = {
                    t: (p[sl], lo[sl], hi[sl])
                    for t, (p, lo, hi) in combined_preds.items()
                }

    results: list[AtlasMaterialResult] = []
    for pos, (item, resolved, rounded, mat_sparse) in enumerate(resolved_entries):
        if resolved.material is None or resolved.out_of_range:
            results.append(AtlasMaterialResult(
                label=item.label, parameters=rounded, valid=resolved.material is not None,
                message=resolved.message, out_of_range_variables=resolved.out_of_range))
            continue
        predictions = batched_predictions.get(pos, {})
        cities = summarize_cities(
            context,
            predictions,
            request=request,
            values_trusted=values_trusted and not mat_sparse,
            aggregate_margins=aggregate_margins,
            _preindexed=pre,
        )
        mat_message = (
            "material lies in a sparse region of the training material simplex "
            f"(distance > {mat_domain.threshold:.2f}); verify with physics"
            if mat_sparse and mat_domain is not None
            else None
        )
        results.append(AtlasMaterialResult(
            label=item.label,
            parameters=rounded,
            valid=True,
            message=mat_message,
            out_of_range_variables=[MATERIAL_DISTANCE] if mat_sparse else [],
            cities=cities,
            summary=material_summary(cities),
        ))
    rank_materials(results)

    warnings: list[str] = []
    year_label: int | str = (
        f"{request.year}–{request.year + 1}" if request.start_month > request.end_month else request.year
    )
    note = temporal_warning(temporal_status, year_label, training_years)
    if note:
        warnings.append(note)
    if not values_trusted:
        warnings.append("model is not accepted for aggregate prediction, is stale, or the year is an unvalidated "
                        "temporal extrapolation: city values are indicative; only within-city ranks are supported "
                        "(ADR 0016, ADR 0020). Verify with physics.")
    mismatched = aggregate_rule_mismatch(bundle, request)
    if mismatched:
        warnings.append("aggregate acceptance used different exposure rules ("
                        + ", ".join(mismatched) + "); the aggregate error may not apply exactly")
    untrained = sorted(set(context["city_id"].astype(str)) - set(bundle.get("training_cities", [])))
    if untrained:
        warnings.append("cities not in the training set (generalisation tested only by leave-one-city): "
                        + ", ".join(untrained))
    physics_required = sorted({c.city_id for r in results for c in r.cities if c.source == "physics_required"})
    if physics_required and values_trusted:
        warnings.append("in-domain share below the minimum, run physics for: " + ", ".join(physics_required))
    if any(c.degree_hours_extrapolated for r in results for c in r.cities):
        warnings.append("degree-hours avoided are scaled from in-domain days to all days where coverage < 100 %")
    if not interval_calibrated:
        warnings.append("aggregated intervals are weighted means of per-day intervals; they are not calibrated")

    return AtlasQueryResponse(
        atlas_id=atlas_id, model_id=model_id, target_mode=bundle_target_mode(bundle),
        values_trusted=values_trusted, accepted_uses=list(accepted_uses),
        minimum_in_domain_share=request.minimum_in_domain_share, materials=results,
        prediction_rows=rows, elapsed_ms=round((perf_counter() - started) * 1000.0, 2), warnings=warnings,
        temporal_status=temporal_status, training_years=list(training_years),
        interval_calibrated=interval_calibrated,
        grid=request.grid,
    )


ATLAS_CSV_HEADER = [
    "material", "city_id", "city_name", "country", "latitude", "longitude", "source", "in_domain_share",
    "eligible_weighted_days", "annual_mean_skin_cooling_c", "skin_cooling_lower", "skin_cooling_upper",
    "adaptation_rate_percent", "adaptation_rate_lower_percent", "adaptation_rate_upper_percent",
    "skin_excess_degree_hours_avoided", "degree_hours_extrapolated", "rank",
    "annual_mean_set_cooling_c", "set_cooling_lower", "set_cooling_upper",
    "annual_mean_heat_load_reduction_w_m2", "heat_load_reduction_lower", "heat_load_reduction_upper",
    "net_comfort_benefit_degree_hours", "net_comfort_benefit_lower", "net_comfort_benefit_upper",
    "overcooling_degree_hours", "overcooling_lower", "overcooling_upper",
    "rc_mean_sweat_loss_g", "peak_dehydration_percent",
]


def atlas_query_csv(response: AtlasQueryResponse) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(ATLAS_CSV_HEADER)
    for material in response.materials:
        for c in material.cities:
            cooling, dose = c.annual_mean_skin_cooling_c, c.skin_excess_degree_hours_avoided
            set_cool = c.annual_mean_set_cooling_c
            heat_load = c.annual_mean_heat_load_reduction_w_m2
            net_comfort = c.net_comfort_benefit_degree_hours
            overcool = c.overcooling_degree_hours
            writer.writerow([
                material.label, c.city_id, c.city_name, c.country, c.latitude, c.longitude, c.source,
                c.in_domain_share, c.eligible_weighted_days,
                None if cooling is None else cooling.value, None if cooling is None else cooling.lower,
                None if cooling is None else cooling.upper, c.adaptation_rate_percent,
                c.adaptation_rate_lower_percent, c.adaptation_rate_upper_percent,
                None if dose is None else dose.value, c.degree_hours_extrapolated, c.rank,
                None if set_cool is None else set_cool.value,
                None if set_cool is None else set_cool.lower,
                None if set_cool is None else set_cool.upper,
                None if heat_load is None else heat_load.value,
                None if heat_load is None else heat_load.lower,
                None if heat_load is None else heat_load.upper,
                None if net_comfort is None else net_comfort.value,
                None if net_comfort is None else net_comfort.lower,
                None if net_comfort is None else net_comfort.upper,
                None if overcool is None else overcool.value,
                None if overcool is None else overcool.lower,
                None if overcool is None else overcool.upper,
                None if c.rc_mean_sweat_loss_g is None else c.rc_mean_sweat_loss_g.value,
                None if c.peak_dehydration_percent is None else c.peak_dehydration_percent.value,
            ])
    return output.getvalue()


def atlas_query_json(response: AtlasQueryResponse) -> str:
    return response.model_dump_json(indent=2)


# --------------------------------------------------------------------------
# Physics verification
# --------------------------------------------------------------------------

def verification_batch_request(
    request: AtlasCreate, spec: SurrogateDatasetCreate, material: MaterialInput, *, label: str,
    city_ids: Sequence[str],
) -> GlobalBatchCreate:
    """A global batch whose context equals the atlas context (ADR 0018)."""
    return GlobalBatchCreate(
        name=f"Atlas verification: {label}"[:200], city_ids=list(city_ids), year=request.year,
        start_month=request.start_month, end_month=request.end_month,
        analysis_resolution="representative", sample_days_per_month=request.sample_days_per_month,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes,
        minimum_skin_improvement_c=request.minimum_skin_improvement_c,
        minimum_air_temperature_c=request.minimum_air_temperature_c,
        minimum_solar_radiation_w_m2=request.minimum_solar_radiation_w_m2,
        exposure_match_mode=request.exposure_match_mode,
        skin_threshold_c=spec.skin_threshold_c, core_threshold_c=spec.core_threshold_c,
        comfort_band_lower_set_c=spec.comfort_band_lower_set_c,
        comfort_band_upper_set_c=spec.comfort_band_upper_set_c,
        person=spec.person, control_material=spec.control_material,
        rc_material=material.model_copy(update={"name": label[:100]}),
        environment_assumptions=spec.environment_assumptions,
        enable_heatwave_analysis=False,
    )


def _atlas_value(city: AtlasCityPrediction, metric: str) -> tuple[float, float, float] | None:
    if metric == METRIC_RATE:
        if city.adaptation_rate_percent is None:
            return None
        return city.adaptation_rate_percent, city.adaptation_rate_lower_percent, city.adaptation_rate_upper_percent
    if metric == METRIC_COOLING:
        value = city.annual_mean_skin_cooling_c
    elif metric == METRIC_SET_COOLING:
        value = city.annual_mean_set_cooling_c
    elif metric == METRIC_HEAT_LOAD:
        value = city.annual_mean_heat_load_reduction_w_m2
    elif metric == METRIC_NET_COMFORT:
        value = city.net_comfort_benefit_degree_hours
    elif metric == METRIC_OVERCOOLING:
        value = city.overcooling_degree_hours
    else:
        value = city.skin_excess_degree_hours_avoided
    return None if value is None else (value.value, value.lower, value.upper)


def _physics_value(result: Any, metric: str) -> float | None:
    if metric == METRIC_COOLING:
        value = result.annual_average_skin_improvement_c
    elif metric == METRIC_SET_COOLING:
        value = analytics_metric_of(result, "annual_average_set_improvement_c")
    elif metric == METRIC_RATE:
        value = result.climate_adaptation_rate_percent
    elif metric in (METRIC_HEAT_LOAD, METRIC_NET_COMFORT, METRIC_OVERCOOLING):
        value = two_sided_comfort_of(result).get(metric)
    else:
        value = heat_stress_of(result).get("skin_excess_degree_hours_avoided")
    return None if value is None else float(value)


def _spearman(a: Sequence[float], b: Sequence[float]) -> float | None:
    if len(a) < MIN_SPEARMAN_CITIES or np.ptp(a) == 0 or np.ptp(b) == 0:
        return None
    value = float(spearmanr(a, b).statistic)
    return None if math.isnan(value) else round(value, 4)


def compare_with_batch(
    material: AtlasMaterialResult, city_results: Sequence[Any], *, atlas_id: str, batch_id: str,
    batch_status: str, minimum_share: float, cooling_threshold: float,
    heat_load_threshold: float = DEFAULT_MAE_THRESHOLDS[HEAT_LOAD_REDUCTION],
) -> AtlasVerificationComparison:
    physics = {r.city_id: r for r in city_results}
    active_list: list[str] = [METRIC_COOLING]
    if any(c.annual_mean_set_cooling_c is not None for c in material.cities):
        active_list.append(METRIC_SET_COOLING)
    active_list.extend([METRIC_RATE, METRIC_DOSE])
    if any(c.annual_mean_heat_load_reduction_w_m2 is not None for c in material.cities):
        active_list.append(METRIC_HEAT_LOAD)
    if any(c.net_comfort_benefit_degree_hours is not None for c in material.cities):
        active_list.append(METRIC_NET_COMFORT)
    if any(c.overcooling_degree_hours is not None for c in material.cities):
        active_list.append(METRIC_OVERCOOLING)
    active_metrics: tuple[str, ...] = tuple(active_list)
    rows: list[AtlasComparisonRow] = []
    pairs: dict[str, list[tuple[float, float, bool]]] = {m: [] for m in active_metrics}

    for city in material.cities:
        result = physics.get(city.city_id)
        for metric in active_metrics:
            atlas = _atlas_value(city, metric)
            observed = None if result is None or result.status != "completed" else _physics_value(result, metric)
            reason = None
            if result is None:
                reason = "city not in the verification batch"
            elif result.status != "completed":
                reason = f"physics city is {result.status}"
            elif city.in_domain_share < minimum_share - SHARE_TOLERANCE:
                reason = "atlas in-domain share below the minimum"
            elif atlas is None:
                reason = "no atlas value (no eligible in-domain day, or target not modelled)"
            elif observed is None:
                reason = "no physics value"
            if reason is not None:
                rows.append(AtlasComparisonRow(
                    city_id=city.city_id, city_name=city.city_name, metric=metric,
                    atlas=None if atlas is None else atlas[0], atlas_lower=None if atlas is None else atlas[1],
                    atlas_upper=None if atlas is None else atlas[2], physics=observed, error=None,
                    inside_interval=None, compared=False, reason=reason))
                continue
            value, lower, upper = atlas
            inside = lower - BOUND_TOLERANCE <= observed <= upper + BOUND_TOLERANCE
            rows.append(AtlasComparisonRow(
                city_id=city.city_id, city_name=city.city_name, metric=metric, atlas=value, atlas_lower=lower,
                atlas_upper=upper, physics=observed, error=round(value - observed, 6), inside_interval=inside,
                compared=True))
            pairs[metric].append((value, observed, inside))

    limits = {
        METRIC_COOLING: VERIFY_MAE_FACTOR * cooling_threshold,
        METRIC_SET_COOLING: None,
        METRIC_RATE: VERIFY_RATE_MAE_PP,
        METRIC_DOSE: None,
        METRIC_HEAT_LOAD: VERIFY_MAE_FACTOR * heat_load_threshold,
        METRIC_NET_COMFORT: None,
        METRIC_OVERCOOLING: None,
    }
    metrics: list[AtlasMetricSummary] = []
    for metric in active_metrics:
        data = pairs[metric]
        limit = limits[metric]
        if not data:
            metrics.append(AtlasMetricSummary(metric=metric, count=0, mae=None, bias=None, max_abs_error=None,
                                              interval_coverage=None, spearman=None, limit=limit, passed=None))
            continue
        errors = np.asarray([a - p for a, p, _ in data])
        observed = np.asarray([p for _, p, _ in data])
        spread = round(float(observed.std()), 6) if len(observed) > 1 else 0.0
        spearman = _spearman([a for a, _, _ in data], [p for _, p, _ in data])
        mae = float(np.mean(np.abs(errors)))
        passed = None
        rank_gated = None
        if limit is not None:
            passed = mae <= limit
            if metric == METRIC_COOLING:
                rank_gated = len(data) >= MIN_SPEARMAN_CITIES and spread >= RANK_SPREAD_FACTOR * limit
                if rank_gated:
                    passed = passed and spearman is not None and spearman >= VERIFY_MIN_SPEARMAN
        metrics.append(AtlasMetricSummary(
            metric=metric, count=len(data), mae=round(mae, 6), bias=round(float(errors.mean()), 6),
            max_abs_error=round(float(np.max(np.abs(errors))), 6),
            interval_coverage=round(float(np.mean([i for _, _, i in data])), 4),
            spearman=spearman, limit=limit, passed=passed,
            physics_spread=spread, rank_gated=rank_gated))

    gated = [m for m in metrics if m.limit is not None]
    finished = batch_status in ("completed", "partial_completed")
    overall = (
        None if not finished or any(m.count == 0 for m in gated)
        else all(bool(m.passed) for m in gated)
    )
    warnings: list[str] = []
    if batch_status not in ("completed", "partial_completed"):
        warnings.append(f"verification batch is {batch_status}; comparison is provisional")
    cooling = next(m for m in metrics if m.metric == METRIC_COOLING)
    if cooling.count < MIN_SPEARMAN_CITIES:
        warnings.append(f"city rank agreement needs at least {MIN_SPEARMAN_CITIES} compared cities")
    elif cooling.rank_gated is False:
        warnings.append(
            f"city rank agreement of {METRIC_COOLING} is reported, not gated: physics spread across cities "
            f"{cooling.physics_spread:.3f} °C < {RANK_SPREAD_FACTOR:g} x MAE limit {cooling.limit:.3f} (ADR 0019)"
        )
    if not material.cities:
        warnings.append(material.message or "material has no atlas prediction")
    return AtlasVerificationComparison(
        atlas_id=atlas_id, batch_id=batch_id, batch_status=batch_status, label=material.label,
        parameters=material.parameters, rows=rows, metrics=metrics, passed=overall, warnings=warnings)


def cooling_threshold_of(bundle: dict) -> float:
    thresholds = {**DEFAULT_MAE_THRESHOLDS, **bundle.get("training", {}).get("mae_thresholds", {})}
    return float(thresholds[COOLING])


def heat_load_threshold_of(bundle: dict) -> float:
    thresholds = {**DEFAULT_MAE_THRESHOLDS, **bundle.get("training", {}).get("mae_thresholds", {})}
    return float(thresholds[HEAT_LOAD_REDUCTION])


# --------------------------------------------------------------------------
# ORM -> response
# --------------------------------------------------------------------------

def atlas_to_response(atlas) -> AtlasResponse:
    return AtlasResponse(
        id=atlas.id, name=atlas.name, model_id=atlas.model_id, status=atlas.status, stage=atlas.stage,
        progress=atlas.progress, model_version=atlas.model_version, error_message=atlas.error_message,
        created_at=atlas.created_at, updated_at=atlas.updated_at, started_at=atlas.started_at,
        completed_at=atlas.completed_at, cancel_requested_at=atlas.cancel_requested_at,
    )


def atlas_to_detail(atlas) -> AtlasDetail:
    return AtlasDetail(
        **atlas_to_response(atlas).model_dump(),
        request=AtlasCreate.model_validate(atlas.request_json),
        summary=None if atlas.summary_json is None else AtlasContextSummary.model_validate(atlas.summary_json),
        verifications=[AtlasVerificationRecord.model_validate(v) for v in (atlas.verifications_json or [])],
    )
```

### File: `backend/app/services/surrogate/benchmark.py`
```python
"""Apples-to-apples timing helpers and chunk-timing guards for surrogate models (Stage 38, ADR 0038).

Ensures surrogate inference latency (us/row) and numerical physics latency (s/sim)
can be measured under identical single-core, in-memory, warmed-up conditions, and
prevents disk-cached Parquet chunk resumes from polluting ODE timing estimates.
"""

from __future__ import annotations

import asyncio
from collections.abc import Mapping, Sequence
import statistics
from time import perf_counter
from typing import Any

import numpy as np

from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.optimization.evaluator import PreparedSample, prepare_samples
from app.services.surrogate.generation import evaluate_material, window_spec
from app.services.surrogate.sampling import sample_materials

MIN_VALID_CHUNK_SECONDS = 0.25


def valid_chunk_physics_rate(
    chunks: Sequence[Any],
    *,
    min_chunk_seconds: float = MIN_VALID_CHUNK_SECONDS,
) -> float | None:
    """Compute seconds/simulation strictly across chunks that executed live ODE runs.

    Chunks resumed from pre-existing on-disk Parquet files have ``elapsed_seconds=None``
    or sub-100 ms disk-read timings and must be excluded so they do not corrupt the
    denominator with non-ODE I/O times.
    """
    total_seconds = 0.0
    total_simulations = 0
    for chunk in chunks:
        elapsed = getattr(chunk, "elapsed_seconds", None)
        sims = int(getattr(chunk, "simulation_count", 0) or 0)
        if elapsed is None or float(elapsed) < min_chunk_seconds or sims <= 0:
            continue
        total_seconds += float(elapsed)
        total_simulations += sims
    if total_simulations <= 0:
        return None
    return round(total_seconds / total_simulations, 6)


def _predict_all_estimators(est_list: Sequence[Any], timing: np.ndarray) -> None:
    from app.services.surrogate.training import preproject_anchor_features

    cached_proj = None
    cached_preprojected = None
    for estimator in est_list:
        proj = getattr(estimator, "anchor_projector", None)
        if proj is not None:
            if cached_proj != proj:
                cached_proj = proj
                cached_preprojected = preproject_anchor_features(proj, timing)
            estimator.predict(timing, _preprojected=cached_preprojected)
        else:
            estimator.predict(timing)


def measure_surrogate_microseconds_per_row(
    estimators: Mapping[str, Any],
    features: np.ndarray,
    *,
    max_rows: int = 10_000,
    warmup: int = 1,
    repeats: int = 3,
) -> float:
    """Measure warmed-up single-thread per-row latency (us) across all target estimators."""
    timing = np.ascontiguousarray(features[:max_rows], dtype=float)
    n_rows = max(1, len(timing))
    est_list = list(estimators.values())
    if not est_list:
        return 0.0
    for _ in range(max(0, warmup)):
        _predict_all_estimators(est_list, timing)
    samples_us: list[float] = []
    for _ in range(max(1, repeats)):
        t0 = perf_counter()
        _predict_all_estimators(est_list, timing)
        samples_us.append((perf_counter() - t0) / n_rows * 1e6)
    return round(float(statistics.median(samples_us)), 3)


def measure_single_core_physics_seconds(
    spec: SurrogateDatasetCreate,
    samples: Sequence[PreparedSample],
    *,
    n_materials: int = 24,
    warmup: int = 2,
) -> float:
    """Measure warmed-up single-core in-memory 2-node ODE evaluation time (s/sim)."""
    if not samples:
        raise ValueError("measure_single_core_physics_seconds requires at least one PreparedSample")
    pool_count = max(8, n_materials + warmup)
    sampled, _ = sample_materials(spec.model_copy(update={"material_count": pool_count}))
    if not sampled:
        raise ValueError("no valid materials sampled for physics timing calibration")

    for idx in range(max(0, warmup)):
        mat = sampled[idx % len(sampled)].material
        sample = samples[idx % len(samples)]
        evaluate_material(sample, mat, spec)

    runs = max(1, n_materials)
    t0 = perf_counter()
    for idx in range(runs):
        mat = sampled[(idx + warmup) % len(sampled)].material
        sample = samples[idx % len(samples)]
        evaluate_material(sample, mat, spec)
    elapsed = perf_counter() - t0
    return round(elapsed / runs, 6)


def calibrate_single_core_physics_seconds(
    spec: SurrogateDatasetCreate,
    *,
    sample_city_id: str | None = None,
    n_materials: int = 16,
    warmup: int = 2,
) -> float | None:
    """Prepare one cached sample window from ``spec`` and measure single-core ODE s/sim."""
    city_ids = [sample_city_id] if sample_city_id else list(spec.city_ids)
    years = list(spec.effective_years)
    months = list(spec.months)
    if not city_ids or not years or not months:
        return None
    for cid in city_ids[:4]:
        try:
            wspec = window_spec(spec, cid, months[0], year=years[-1])
            prep = asyncio.run(prepare_samples(wspec, require_samples=False))
            if prep.samples:
                return measure_single_core_physics_seconds(
                    spec,
                    prep.samples[: min(3, len(prep.samples))],
                    n_materials=n_materials,
                    warmup=warmup,
                )
        except Exception:  # noqa: BLE001
            continue
    return None

```

### File: `backend/app/services/surrogate/context.py`
```python
"""Context hash: every field a surrogate model assumes fixed (ADR 0011)."""

from __future__ import annotations

import hashlib

from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.reproducibility import canonical_json, parameter_fingerprint

CONTEXT_FIELDS = frozenset({
    "local_start_hour", "duration_minutes", "output_interval_minutes",
    "skin_threshold_c", "core_threshold_c",
    "comfort_band_lower_set_c", "comfort_band_upper_set_c",
    "person", "control_material",
    "base_material", "environment_assumptions", "variables",
})


def context_sha256(spec: SurrogateDatasetCreate) -> str:
    payload = spec.model_dump(mode="json", include=set(CONTEXT_FIELDS))
    return hashlib.sha256(canonical_json(payload).encode("utf-8")).hexdigest()


def current_fingerprint(spec: SurrogateDatasetCreate) -> str:
    return parameter_fingerprint(spec.environment_assumptions)
```

### File: `backend/app/services/surrogate/dataset_io.py`
```python
"""File layout and atomic writes for surrogate datasets and artifacts."""

from __future__ import annotations

import hashlib
import json
import os
from collections.abc import Iterable
from pathlib import Path
from typing import Any
from uuid import uuid4

import pandas as pd

from app.core.config import settings


def surrogate_root() -> Path:
    return Path(settings.surrogate_directory)


def dataset_directory(dataset_id: str) -> Path:
    return surrogate_root() / "datasets" / dataset_id


def _chunk_stem(city_id: str, month: int, year: int | None) -> str:
    return f"{city_id}-{month:02d}" if year is None else f"{city_id}-{year}-{month:02d}"


def chunk_path(dataset_id: str, city_id: str, month: int, *, year: int | None = None) -> Path:
    return dataset_directory(dataset_id) / f"part-{_chunk_stem(city_id, month, year)}.parquet"


def model_artifact_path(model_id: str) -> Path:
    return surrogate_root() / "models" / f"{model_id}.joblib"


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def _temporary(path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    return path.parent / f".t-{uuid4().hex[:12]}.tmp"


def write_frame(frame: pd.DataFrame, path: Path) -> str:
    temporary = _temporary(path)
    try:
        frame.to_parquet(temporary, index=False)
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise
    return file_sha256(path)


def write_json(path: Path, payload: Any) -> None:
    temporary = _temporary(path)
    try:
        temporary.write_text(json.dumps(payload, indent=2, sort_keys=True, default=str), encoding="utf-8")
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def load_frame(paths: Iterable[str]) -> pd.DataFrame:
    frames = [pd.read_parquet(p) for p in paths]
    if not frames:
        raise ValueError("dataset has no completed chunk files")
    return pd.concat(frames, ignore_index=True)

def anchor_path(dataset_id: str, city_id: str, month: int, *, year: int | None = None) -> Path:
    return dataset_directory(dataset_id) / f"anchors-{_chunk_stem(city_id, month, year)}.parquet"


def load_optional_frame(paths: Iterable[str], columns: Iterable[str]) -> pd.DataFrame:
    frames = [pd.read_parquet(p) for p in paths]
    if not frames:
        return pd.DataFrame(columns=list(columns))
    return pd.concat(frames, ignore_index=True)

def atlas_path(atlas_id: str) -> Path:
    return surrogate_root() / "atlases" / f"{atlas_id}.parquet"
```

### File: `backend/app/services/surrogate/domain.py`
```python
"""Joint domain check over the day-level context of a surrogate (Stage 16, ADR 0016).

The per-feature box of ADR 0011 accepts combinations of weather features that
never occurred together in training. The context domain adds a nearest-neighbour
test in a robustly scaled space of the day-level context (weather features and,
for anchored models, the physics anchors).

The acceptance radius is calibrated on the training days themselves: the
q-quantile of each training day's distance to the nearest day of a *different*
city. A new day that is closer than that to some training day is as close as
training cities typically are to each other.

Self-contained (numpy / pandas / scipy) so training, inference, screening and
warm start can all import it without cycles.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

DAY_KEYS: tuple[str, str] = ("city_id", "sample_date")
DEFAULT_DOMAIN_QUANTILE = 0.95
MIN_DOMAIN_DAYS = 8
MIN_MATERIAL_DOMAIN_POINTS = 16
DEFAULT_MATERIAL_DOMAIN_QUANTILE = 0.95
MATERIAL_DOMAIN_MARGIN = 1.15
BOX_TOLERANCE = 1e-9
SCALE_FLOOR = 1e-12
THRESHOLD_FLOOR = 1e-9
BUNDLE_CACHE_KEY = "_context_domain"
MATERIAL_BUNDLE_CACHE_KEY = "_material_domain"


def box_mask(frame: pd.DataFrame, ranges: Mapping[str, tuple[float, float]]) -> np.ndarray:
    """Per-feature box check (ADR 0011). Missing values pass."""
    mask = np.ones(len(frame), dtype=bool)
    for name, (low, high) in ranges.items():
        if name not in frame.columns:
            continue
        values = frame[name].to_numpy(dtype=float)
        margin = BOX_TOLERANCE * max(1.0, abs(low), abs(high))
        mask &= ~np.isfinite(values) | ((values >= low - margin) & (values <= high + margin))
    return mask


def day_keys(frame: pd.DataFrame) -> np.ndarray:
    return (frame["city_id"].astype(str) + "|" + frame["sample_date"].astype(str)).to_numpy()


def day_table(frame: pd.DataFrame, columns: Sequence[str]) -> pd.DataFrame:
    """One row per (city, sample day) with the requested context columns."""
    present = [c for c in columns if c in frame.columns]
    return frame.drop_duplicates(subset=list(DAY_KEYS))[[*DAY_KEYS, *present]].reset_index(drop=True)


def _scaled(raw: np.ndarray, center: np.ndarray, scale: np.ndarray) -> np.ndarray:
    z = (raw - center) / scale
    return np.where(np.isfinite(z), z, 0.0)  # missing feature -> training median


def _reference_distances(points: np.ndarray, groups: np.ndarray) -> np.ndarray:
    unique = np.unique(groups)
    if len(unique) < 2:
        if len(points) < 2:
            return np.zeros(len(points))
        distance, _ = cKDTree(points).query(points, k=2)
        return distance[:, 1]  # leave-one-out within the only group
    out = np.empty(len(points))
    for group in unique:
        inside = groups == group
        distance, _ = cKDTree(points[~inside]).query(points[inside], k=1)
        out[inside] = distance
    return out


@dataclass
class ContextDomain:
    columns: list[str]
    center: np.ndarray
    scale: np.ndarray
    points: np.ndarray
    threshold: float
    quantile: float
    _tree: Any = field(default=None, repr=False, compare=False)

    def _index(self) -> cKDTree:
        if self._tree is None:
            self._tree = cKDTree(self.points)
        return self._tree

    def distances(self, values: Any) -> np.ndarray:
        raw = np.atleast_2d(np.asarray(values, dtype=float))
        distance, _ = self._index().query(_scaled(raw, self.center, self.scale), k=1)
        return np.atleast_1d(np.asarray(distance, dtype=float))

    def distance_of(self, features: Mapping[str, float | None]) -> float:
        row = [np.nan if features.get(c) is None else float(features[c]) for c in self.columns]
        return float(self.distances(row)[0])

    def row_mask(self, frame: pd.DataFrame) -> np.ndarray:
        """In-domain flag per row; distances are computed once per sample day."""
        days = day_table(frame, self.columns)
        inside = self.distances(days[self.columns].to_numpy(dtype=float)) <= self.threshold
        lookup = dict(zip(day_keys(days), inside))
        return np.asarray([lookup[key] for key in day_keys(frame)], dtype=bool)

    def to_dict(self) -> dict:
        return {
            "columns": list(self.columns), "center": self.center.tolist(), "scale": self.scale.tolist(),
            "points": self.points.tolist(), "threshold": self.threshold, "quantile": self.quantile,
        }

    @classmethod
    def from_dict(cls, payload: Mapping[str, Any]) -> "ContextDomain":
        return cls(
            columns=list(payload["columns"]),
            center=np.asarray(payload["center"], dtype=float),
            scale=np.asarray(payload["scale"], dtype=float),
            points=np.asarray(payload["points"], dtype=float),
            threshold=float(payload["threshold"]),
            quantile=float(payload["quantile"]),
        )


def fit_context_domain(
    days: pd.DataFrame,
    columns: Sequence[str],
    *,
    quantile: float = DEFAULT_DOMAIN_QUANTILE,
    group_column: str = "city_id",
) -> ContextDomain | None:
    """None when there are too few days or no usable column (box check only)."""
    usable = [c for c in columns if c in days.columns and days[c].notna().any()]
    if not usable or len(days) < MIN_DOMAIN_DAYS:
        return None
    raw = days[usable].to_numpy(dtype=float)
    center = np.nanmedian(raw, axis=0)
    q75, q25 = np.nanpercentile(raw, [75, 25], axis=0)
    spread = q75 - q25
    std = np.nanstd(raw, axis=0)
    scale = np.where(spread > SCALE_FLOOR, spread, np.where(std > SCALE_FLOOR, std, 1.0))
    points = _scaled(raw, center, scale)
    reference = _reference_distances(points, days[group_column].astype(str).to_numpy())
    threshold = max(float(np.quantile(reference, quantile)), THRESHOLD_FLOOR)
    return ContextDomain(usable, center, scale, points, threshold, quantile)


def bundle_context_domain(bundle: dict) -> ContextDomain | None:
    """Context domain of a bundle (format >= 4); memoised inside the cached bundle."""
    cached = bundle.get(BUNDLE_CACHE_KEY)
    if cached is None and bundle.get("context_domain"):
        cached = ContextDomain.from_dict(bundle["context_domain"])
        bundle[BUNDLE_CACHE_KEY] = cached
    return cached


def material_table(frame: pd.DataFrame, columns: Sequence[str]) -> pd.DataFrame:
    """One row per distinct training material (by material_index when available)."""
    present = [c for c in columns if c in frame.columns]
    if not present:
        return pd.DataFrame()
    if "material_index" in frame.columns:
        return frame.drop_duplicates(subset=["material_index"])[present].reset_index(drop=True)
    return frame[present].drop_duplicates().reset_index(drop=True)


def fit_material_domain(
    frame: pd.DataFrame,
    columns: Sequence[str],
    *,
    quantile: float = DEFAULT_MATERIAL_DOMAIN_QUANTILE,
    margin: float = MATERIAL_DOMAIN_MARGIN,
) -> ContextDomain | None:
    """Joint nearest-neighbour density gate over multidimensional material parameter space (ADR 0030).

    Calibrated from leave-one-out k=2 nearest-neighbour distances across the training
    materials so well-sampled simplex interiors and strata pass while starved optical
    simplex corners (e.g. high-tau_IR NanoPE on a hypercube-sampled dataset) are flagged
    for authoritative physics fallback.
    """
    usable = [c for c in columns if c in frame.columns and frame[c].notna().any()]
    if len(usable) < 2:
        return None
    materials = material_table(frame, usable).dropna(subset=usable).reset_index(drop=True)
    if len(materials) < MIN_MATERIAL_DOMAIN_POINTS:
        return None
    raw = materials[usable].to_numpy(dtype=float)
    center = np.nanmedian(raw, axis=0)
    q75, q25 = np.nanpercentile(raw, [75, 25], axis=0)
    spread = q75 - q25
    std = np.nanstd(raw, axis=0)
    scale = np.where(spread > SCALE_FLOOR, spread, np.where(std > SCALE_FLOOR, std, 1.0))
    points = _scaled(raw, center, scale)
    distance, _ = cKDTree(points).query(points, k=2)
    loo_nn = distance[:, 1]
    threshold = max(float(np.quantile(loo_nn, quantile)) * float(margin), THRESHOLD_FLOOR)
    return ContextDomain(usable, center, scale, points, threshold, quantile)


def bundle_material_domain(bundle: dict) -> ContextDomain | None:
    """Material-space joint domain of a bundle (Stage 30+); None for legacy bundles."""
    cached = bundle.get(MATERIAL_BUNDLE_CACHE_KEY)
    if cached is None and bundle.get("material_domain"):
        cached = ContextDomain.from_dict(bundle["material_domain"])
        bundle[MATERIAL_BUNDLE_CACHE_KEY] = cached
    return cached
```

### File: `backend/app/services/surrogate/features.py`
```python
"""Feature extraction for surrogate models (ADR 0011).

Weather features describe the environment the physics engine actually used
(derived T_sky and T_surround included), averaged over the exposure window.
"""

from __future__ import annotations

import math

import numpy as np

from app.schemas.environment import EnvironmentAssumptions
from app.services.clothing import SEA_LEVEL_PRESSURE_PA
from app.services.exposure_statistics import time_weighted_mean
from app.services.psychrometrics import vapor_pressure_kpa
from app.services.weather_interpolation import WeatherInterpolator

PRESSURE_FEATURE = "atmospheric_pressure_mean_pa"
SOLAR_ALTITUDE_FEATURE = "solar_altitude_mean_deg"

WEATHER_FEATURES: tuple[str, ...] = (
    "air_temperature_mean_c",
    "air_temperature_max_c",
    "relative_humidity_mean_percent",
    "vapor_pressure_mean_kpa",
    "wind_speed_mean_m_s",
    "ghi_mean_w_m2",
    "ghi_max_w_m2",
    "dni_mean_w_m2",
    "dhi_mean_w_m2",
    "sky_temperature_mean_c",
    "surround_temperature_mean_c",
    "surround_temperature_max_c",
)


def weather_feature_names(
    assumptions: EnvironmentAssumptions | None = None,
) -> tuple[str, ...]:
    """Return weather feature columns; includes optional physics features only when active."""
    cols = list(WEATHER_FEATURES)
    if assumptions is not None:
        if assumptions.account_for_elevation_pressure:
            cols.append(PRESSURE_FEATURE)
        if assumptions.account_for_solar_altitude:
            cols.append(SOLAR_ALTITUDE_FEATURE)
    return tuple(cols)

FEATURE_STEP_SECONDS = 300.0


def window_times(duration_minutes: int) -> np.ndarray:
    end = duration_minutes * 60.0
    times = np.arange(0.0, end + 0.1, FEATURE_STEP_SECONDS)
    if times[-1] < end:
        times = np.append(times, end)
    return times


def weather_features(interpolator: WeatherInterpolator, duration_minutes: int) -> dict[str, float]:
    times = window_times(duration_minutes)
    environments = [interpolator.environment_at(float(t)) for t in times]

    def series(getter) -> list[float]:
        return [float(getter(e)) for e in environments]

    def mean(values: list[float]) -> float:
        if any(math.isnan(v) for v in values):
            return math.nan
        return time_weighted_mean(times, values)

    air = series(lambda e: e.air_temperature_c)
    rh = series(lambda e: e.relative_humidity_percent)
    ghi = series(lambda e: e.solar_radiation_w_m2)
    surround = series(lambda e: e.mean_radiant_temperature_c)
    nan = math.nan

    out = {
        "air_temperature_mean_c": mean(air),
        "air_temperature_max_c": max(air),
        "relative_humidity_mean_percent": mean(rh),
        "vapor_pressure_mean_kpa": mean([vapor_pressure_kpa(a, r) for a, r in zip(air, rh)]),
        "wind_speed_mean_m_s": mean(series(lambda e: e.wind_speed_m_s)),
        "ghi_mean_w_m2": mean(ghi),
        "ghi_max_w_m2": max(ghi),
        "dni_mean_w_m2": mean(series(lambda e: nan if e.direct_normal_irradiance_w_m2 is None
                                     else e.direct_normal_irradiance_w_m2)),
        "dhi_mean_w_m2": mean(series(lambda e: nan if e.diffuse_horizontal_irradiance_w_m2 is None
                                     else e.diffuse_horizontal_irradiance_w_m2)),
        "sky_temperature_mean_c": mean(series(lambda e: nan if e.sky_temperature_c is None
                                              else e.sky_temperature_c)),
        "surround_temperature_mean_c": mean(surround),
        "surround_temperature_max_c": max(surround),
    }
    if interpolator.assumptions.account_for_elevation_pressure:
        out[PRESSURE_FEATURE] = mean(
            series(
                lambda e: SEA_LEVEL_PRESSURE_PA
                if e.atmospheric_pressure_pa is None
                else e.atmospheric_pressure_pa
            )
        )
    if interpolator.assumptions.account_for_solar_altitude:
        out[SOLAR_ALTITUDE_FEATURE] = mean(
            series(lambda e: 0.0 if e.solar_altitude_deg is None else e.solar_altitude_deg)
        )
    return out

# --------------------------------------------------------------------------
# Stage 14: physics-informed features (ADR 0011 amendment)
# --------------------------------------------------------------------------
import pandas as pd  # noqa: E402

from app.schemas.environment import EnvironmentAssumptions  # noqa: E402
from app.schemas.simulation import MaterialInput, PersonInput  # noqa: E402
from app.services.model_parameters import get_parameter_value  # noqa: E402
from app.services.solar import HEMISPHERE_FRACTION, solar_absorptance  # noqa: E402
from app.services.two_node import effective_radiation_area_ratio  # noqa: E402

SIGMA = get_parameter_value("stefan_boltzmann_constant")
FALLBACK_SKY_OFFSET = get_parameter_value("fallback_sky_temperature_offset")
KELVIN_OFFSET = 273.15

# Per-material quantities (not features themselves; inputs of the derived features).
MATERIAL_QUANTITIES: tuple[str, ...] = (
    "q_solar_absorptance",
    "q_projected_area_factor",
    "q_emissivity_sky",
    "q_emissivity_ground",
)

DERIVED_FEATURES: tuple[str, ...] = (
    "incident_solar_mean_w_m2",
    "absorbed_solar_proxy_w_m2",
    "sky_exchange_proxy_w_m2",
    "ground_exchange_proxy_w_m2",
)


def material_quantities(material: MaterialInput) -> dict[str, float]:
    ground = material.infrared_emissivity_ground_facing
    return {
        "q_solar_absorptance": solar_absorptance(material),
        "q_projected_area_factor": float(material.projected_solar_area_factor),
        "q_emissivity_sky": float(material.infrared_emissivity),
        "q_emissivity_ground": float(material.infrared_emissivity if ground is None else ground),
    }


def derived_features(
    table: pd.DataFrame, *, person: PersonInput, assumptions: EnvironmentAssumptions
) -> pd.DataFrame:
    """First-order energy terms the trees would otherwise have to rebuild from products.

    `table` holds WEATHER_FEATURES and MATERIAL_QUANTITIES. Proxies use window means
    and the air temperature as the reference surface temperature; they are monotone
    transforms of the physics, not part of it.
    """

    def column(name: str) -> np.ndarray:
        return table[name].to_numpy(dtype=float)

    area = effective_radiation_area_ratio(person.position)
    f_sky = assumptions.sky_view_factor
    ghi, dni, dhi = column("ghi_mean_w_m2"), column("dni_mean_w_m2"), column("dhi_mean_w_m2")
    projected = column("q_projected_area_factor")

    split = np.isfinite(dni) & np.isfinite(dhi)
    diffuse = HEMISPHERE_FRACTION * area * (f_sky * np.nan_to_num(dhi) + assumptions.ground_albedo * ghi)
    incident = np.where(split, projected * np.nan_to_num(dni) + diffuse, projected * ghi)

    air_c = column("air_temperature_mean_c")
    sky_c = column("sky_temperature_mean_c")
    air_k = air_c + KELVIN_OFFSET
    sky_k = np.where(np.isfinite(sky_c), sky_c, air_c - FALLBACK_SKY_OFFSET) + KELVIN_OFFSET
    surround_k = column("surround_temperature_mean_c") + KELVIN_OFFSET

    return pd.DataFrame(
        {
            "incident_solar_mean_w_m2": incident,
            "absorbed_solar_proxy_w_m2": column("q_solar_absorptance") * incident,
            "sky_exchange_proxy_w_m2": column("q_emissivity_sky") * f_sky * SIGMA * (air_k**4 - sky_k**4),
            "ground_exchange_proxy_w_m2": (
                column("q_emissivity_ground") * (1.0 - f_sky) * SIGMA * (surround_k**4 - air_k**4)
            ),
        },
        index=table.index,
    )
```

### File: `backend/app/services/surrogate/generation.py`
```python
"""Physics-labelled rows for surrogate training (Stage 13, ADR 0011; anchors Stage 15, ADR 0014)."""

from __future__ import annotations

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any, get_args

import pandas as pd

from app.core.cities import get_city
from app.schemas.optimization import EvaluationMetrics, MetricName
from app.schemas.simulation import MaterialInput, ScenarioResult
from app.schemas.surrogate import SurrogateDatasetCreate, SurrogateDatasetEstimate
from app.services.optimization.evaluator import PreparedSample, SampleWindowSpec, prepare_samples
from app.services.optimization.metrics import compute_metrics
from app.services.surrogate.anchors import (
    ALL_ANCHOR_COLUMNS,
    ANCHOR_COLUMNS,
    ANCHOR_KEYS,
    ANCHOR_STATE_COLUMNS,
    anchor_material,
    anchor_state_values,
    anchor_values,
    uses_anchor_state,
)
from app.services.surrogate.features import WEATHER_FEATURES, weather_feature_names, weather_features
from app.services.surrogate.sampling import sample_materials
from app.services.two_node import simulate_material_with_interpolator

LABEL_COLUMNS: tuple[str, ...] = get_args(MetricName)
CONTEXT_COLUMNS: tuple[str, ...] = (
    "city_id", "latitude", "month", "sample_date", "weight_days", "material_index",
)
ANCHOR_FRAME_COLUMNS: tuple[str, ...] = (*ANCHOR_KEYS, *ALL_ANCHOR_COLUMNS, *ANCHOR_STATE_COLUMNS)
CANCEL_CHECK_EVERY = 16


class SurrogateCancelled(Exception):
    pass


def empty_anchor_frame() -> pd.DataFrame:
    return pd.DataFrame(columns=list(ANCHOR_FRAME_COLUMNS))


@dataclass
class ChunkOutput:
    frame: pd.DataFrame
    anchors: pd.DataFrame = field(default_factory=empty_anchor_frame)
    skipped: list[dict] = field(default_factory=list)
    weather_payload_sha256: str | None = None
    simulation_count: int = 0
    rejected_material_count: int = 0


@dataclass
class AnchorOutput:
    anchors: pd.DataFrame
    simulation_count: int
    weather_payload_sha256: str | None


def frame_columns(spec: SurrogateDatasetCreate) -> list[str]:
    return [
        *CONTEXT_COLUMNS,
        *weather_feature_names(getattr(spec, "environment_assumptions", None)),
        *spec.variable_names,
        *LABEL_COLUMNS,
    ]


def window_spec(spec: SurrogateDatasetCreate, city_id: str, month: int, *, year: int | None = None) -> SampleWindowSpec:
    return SampleWindowSpec(
        city_id=city_id, year=spec.year if year is None else year, months=(month,),
        sample_days_per_month=spec.sample_days_per_month,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes, person=spec.person,
        control_material=spec.control_material,
        environment_assumptions=spec.environment_assumptions,
    )


def simulate_and_score(
    sample: PreparedSample, material: MaterialInput, spec: SurrogateDatasetCreate
) -> tuple[ScenarioResult, EvaluationMetrics]:
    candidate = simulate_material_with_interpolator(
        spec.duration_minutes, spec.output_interval_minutes,
        sample.interpolator, spec.person, material,
    )
    metrics = compute_metrics(
        [(1, sample.control, candidate)],
        skin_threshold_c=spec.skin_threshold_c,
        core_threshold_c=spec.core_threshold_c,
        comfort_band_lower_set_c=spec.comfort_band_lower_set_c,
        comfort_band_upper_set_c=spec.comfort_band_upper_set_c,
    )
    return candidate, metrics


def evaluate_material(
    sample: PreparedSample, material: MaterialInput, spec: SurrogateDatasetCreate
) -> EvaluationMetrics:
    """The single physics evaluation shared by generation, anchors, screening and fallback."""
    return simulate_and_score(sample, material, spec)[1]


def anchor_context_values(
    sample: PreparedSample, spec: SurrogateDatasetCreate, bundle: Mapping[str, Any] | str | None,
    material: MaterialInput | None = None,
) -> dict[str, float]:
    result, metrics = simulate_and_score(sample, material or anchor_material(spec), spec)
    values = anchor_values(metrics)
    if uses_anchor_state(bundle):
        values.update(anchor_state_values(result))
    return values


def anchor_record(
    sample: PreparedSample, city_id: str, material: MaterialInput, spec: SurrogateDatasetCreate
) -> dict:
    result, metrics = simulate_and_score(sample, material, spec)
    return {
        "city_id": city_id,
        "sample_date": sample.start_time_local.date().isoformat(),
        **anchor_values(metrics),
        **anchor_state_values(result),
    }


async def generate_chunk(
    spec: SurrogateDatasetCreate,
    city_id: str,
    month: int,
    *,
    year: int | None = None,
    should_cancel: Callable[[], bool] = lambda: False,
) -> ChunkOutput:
    preparation = await prepare_samples(window_spec(spec, city_id, month, year=year), require_samples=False)
    materials, rejected = sample_materials(spec)
    city = get_city(city_id)
    anchor = anchor_material(spec)

    rows: list[dict] = []
    anchors: list[dict] = []
    simulations = len(preparation.samples)  # one control run per sample day
    for sample in preparation.samples:
        anchors.append(anchor_record(sample, city.id, anchor, spec))
        simulations += 1
        weather = weather_features(sample.interpolator, spec.duration_minutes)
        for position, sampled in enumerate(materials):
            if position % CANCEL_CHECK_EVERY == 0 and should_cancel():
                raise SurrogateCancelled()
            metrics = evaluate_material(sample, sampled.material, spec)
            simulations += 1
            rows.append({
                "city_id": city.id,
                "latitude": city.latitude,
                "month": month,
                "sample_date": sample.start_time_local.date().isoformat(),
                "weight_days": sample.weight_days,
                "material_index": sampled.index,
                **weather,
                **sampled.parameters,
                **{label: getattr(metrics, label) for label in LABEL_COLUMNS},
            })

    return ChunkOutput(
        frame=pd.DataFrame(rows, columns=frame_columns(spec)),
        anchors=pd.DataFrame(anchors, columns=list(ANCHOR_FRAME_COLUMNS)),
        skipped=list(preparation.skipped),
        weather_payload_sha256=preparation.weather_payload_sha256.get(f"{month:02d}"),
        simulation_count=simulations,
        rejected_material_count=rejected,
    )


async def generate_anchor_chunk(spec: SurrogateDatasetCreate, city_id: str, month: int, *, year: int | None = None) -> AnchorOutput:
    """Anchors only (backfill of Stage 13/14 datasets). Same samples as generate_chunk."""
    preparation = await prepare_samples(window_spec(spec, city_id, month, year=year), require_samples=False)
    city = get_city(city_id)
    anchor = anchor_material(spec)
    records = [anchor_record(sample, city.id, anchor, spec) for sample in preparation.samples]
    return AnchorOutput(
        anchors=pd.DataFrame(records, columns=list(ANCHOR_FRAME_COLUMNS)),
        simulation_count=2 * len(preparation.samples),
        weather_payload_sha256=preparation.weather_payload_sha256.get(f"{month:02d}"),
    )


def estimate_dataset_cost(spec: SurrogateDatasetCreate) -> SurrogateDatasetEstimate:
    materials, rejected = sample_materials(spec)
    samples = spec.weather_sample_count()
    return SurrogateDatasetEstimate(
        chunk_count=len(spec.chunk_keys()),
        weather_sample_count=samples,
        material_count=spec.material_count,
        valid_material_count=len(materials),
        rejected_material_count=rejected,
        thermal_simulation_count=samples * (len(materials) + 2),  # + control + anchor
    )


def materials_frame(spec: SurrogateDatasetCreate) -> pd.DataFrame:
    materials, _ = sample_materials(spec)
    return pd.DataFrame([{"material_index": m.index, **m.parameters} for m in materials])
```

### File: `backend/app/services/surrogate/grid.py`
```python
"""Global land-mask grid generator and batch elevation resolver (Stage 34, ADR 0034)."""

from __future__ import annotations

from collections.abc import Callable, Sequence
import hashlib
import json
import math
import os
from pathlib import Path
import time
from uuid import uuid4

from global_land_mask import globe
import httpx
import numpy as np

from app.core.cities import CityConfig
from app.core.config import BACKEND_DIRECTORY
from app.core.grid_sites import format_grid_city_id, parse_grid_city
from app.schemas.atlas import MAX_GRID_POINTS, AtlasGridSpec

OPEN_METEO_ELEVATION_URL = "https://api.open-meteo.com/v1/elevation"
ELEVATION_BATCH_SIZE = 100
ELEVATION_CACHE_DIRECTORY = BACKEND_DIRECTORY / "data" / "cache" / "elevation"


def _axis_centers(low: float, high: float, resolution: float) -> list[float]:
    span = high - low
    if span < resolution - 1e-9:
        return [round(0.5 * (low + high), 2)]
    count = max(1, int(math.floor((span + 1e-9) / resolution)))
    centers = [round(low + (idx + 0.5) * resolution, 2) for idx in range(count)]
    return [c for c in centers if low - 1e-9 <= c <= high + 1e-9]


def land_grid_coordinates(spec: AtlasGridSpec) -> list[tuple[float, float]]:
    """Generate (latitude, longitude) cell centers filtered to continental/island land."""
    lats = _axis_centers(spec.min_latitude, spec.max_latitude, spec.resolution_deg)
    lons = _axis_centers(spec.min_longitude, spec.max_longitude, spec.resolution_deg)
    if not lats or not lons:
        raise ValueError("Grid bounding box produced zero candidate cells")

    lat_grid, lon_grid = np.meshgrid(
        np.asarray(lats, dtype=float),
        np.asarray(lons, dtype=float),
        indexing="ij",
    )
    flat_lats = lat_grid.ravel()
    flat_lons = lon_grid.ravel()
    # global_land_mask expects lon in [-180, 180)
    safe_lons = np.clip(flat_lons, -180.0, 179.9999)
    land_mask = np.asarray(globe.is_land(flat_lats, safe_lons), dtype=bool)

    coords = [
        (round(float(lat), 2), round(float(lon), 2))
        for lat, lon, is_land in zip(flat_lats, flat_lons, land_mask, strict=True)
        if is_land
    ]
    if not coords:
        raise ValueError(
            "Selected bounding box contains 0 land grid cells after ocean masking; "
            "expand the bounding box or choose finer resolution_deg"
        )
    if len(coords) > MAX_GRID_POINTS:
        raise ValueError(
            f"Grid contains {len(coords)} land cells, exceeding the {MAX_GRID_POINTS}-cell limit; "
            "increase resolution_deg (e.g. 5.0 or 10.0) or narrow the bounding box"
        )
    return coords


def _elevation_cache_path(coords: Sequence[tuple[float, float]]) -> Path:
    serialized = json.dumps([[round(lat, 2), round(lon, 2)] for lat, lon in coords], separators=(",", ":"))
    digest = hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:24]
    return ELEVATION_CACHE_DIRECTORY / f"elev-{digest}.json"


def fetch_elevations_m(coords: Sequence[tuple[float, float]]) -> list[float]:
    """Batch-resolve DEM elevations [m] from Open-Meteo Elevation API with local disk caching."""
    if not coords:
        return []
    cache_file = _elevation_cache_path(coords)
    if cache_file.exists():
        try:
            cached = json.loads(cache_file.read_text(encoding="utf-8"))
            if isinstance(cached, list) and len(cached) == len(coords):
                return [float(v) for v in cached]
        except (OSError, ValueError):
            pass

    elevations: list[float] = []
    with httpx.Client(timeout=httpx.Timeout(30.0)) as client:
        for start in range(0, len(coords), ELEVATION_BATCH_SIZE):
            chunk = coords[start : start + ELEVATION_BATCH_SIZE]
            params = {
                "latitude": ",".join(f"{lat:.2f}" for lat, _ in chunk),
                "longitude": ",".join(f"{lon:.2f}" for _, lon in chunk),
            }
            last_error: Exception | None = None
            for attempt in range(3):
                try:
                    response = client.get(OPEN_METEO_ELEVATION_URL, params=params)
                    if response.status_code == 200:
                        body = response.json()
                        raw_list = body.get("elevation") or []
                        if len(raw_list) != len(chunk):
                            raise RuntimeError(
                                f"Open-Meteo Elevation returned {len(raw_list)} values for {len(chunk)} points"
                            )
                        elevations.extend(
                            0.0 if v is None or not math.isfinite(float(v)) else float(v)
                            for v in raw_list
                        )
                        last_error = None
                        break
                    last_error = RuntimeError(
                        f"Open-Meteo Elevation HTTP {response.status_code}: {response.text[:200]}"
                    )
                except Exception as exc:  # noqa: BLE001
                    last_error = exc
                time.sleep(0.6 * (attempt + 1))
            if last_error is not None:
                raise RuntimeError(f"Unable to resolve grid elevations: {last_error}") from last_error

    try:
        ELEVATION_CACHE_DIRECTORY.mkdir(parents=True, exist_ok=True)
        tmp = cache_file.with_name(f"{cache_file.name}.{uuid4().hex}.tmp")
        tmp.write_text(json.dumps(elevations), encoding="utf-8")
        os.replace(tmp, cache_file)
    except OSError:
        pass
    return elevations


def resolve_grid_cities(
    spec: AtlasGridSpec,
    *,
    elevation_fetcher: Callable[[Sequence[tuple[float, float]]], list[float]] | None = None,
) -> list[CityConfig]:
    coords = land_grid_coordinates(spec)
    fetcher = elevation_fetcher or fetch_elevations_m
    elevations = fetcher(coords)
    if len(elevations) != len(coords):
        raise ValueError("elevation_fetcher returned mismatched length")
    return [
        parse_grid_city(format_grid_city_id(lat, lon, elev))
        for (lat, lon), elev in zip(coords, elevations, strict=True)
    ]

```

### File: `backend/app/services/surrogate/inference.py`
```python
"""Surrogate prediction with domain checks and physics fallback (ADR 0011; anchors ADR 0014)."""

from __future__ import annotations

import math
import threading
from collections import OrderedDict
from dataclasses import dataclass, field
from datetime import datetime, time
from time import perf_counter

import anyio
import numpy as np
import pandas as pd
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.cities import get_city
from app.models.surrogate import SurrogateModel
from app.schemas.simulation import MaterialInput
from app.schemas.surrogate import (
    SUPPORTED_BUNDLE_FORMATS,
    MaterialPrediction,
    SurrogateDatasetCreate,
    SurrogatePredictRequest,
    SurrogatePredictResponse,
    SurrogateScenarioOverride,
    TargetPrediction,
    TemporalStatus,
)
from app.schemas.weather import WeatherTimeSeries
from app.services.environment_model import padding_hours_for, weather_request_options
from app.services.optimization.evaluator import PreparedSample
from app.services.optimization.variables import candidate_material, variable_value
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import evaluate_material
from app.services.surrogate.model_context import is_canonical_context
from app.services.surrogate.predictor import bundle_target_mode, is_anchored, predict_table, with_features
from app.services.surrogate.registry import load_bundle
from app.services.surrogate.domain import ContextDomain, box_mask, bundle_context_domain, bundle_material_domain
from app.services.two_node import MODEL_VERSION, simulate_material_with_interpolator
from app.services.weather import get_historical_weather
from app.services.weather_interpolation import WeatherInterpolator
from app.services.surrogate.temporal import model_temporal, temporal_status, temporal_warning

# Stage 26 (ADR 0026): sized >= 42 so a complete 1 + 41-point interactive parameter
# sweep on /surrogate/sweep falls back 100% to authoritative physics whenever the
# model fails prediction acceptance or the weather window / points exceed domain bounds.
PHYSICS_LIMIT_PER_REQUEST = 64
DOMAIN_TOLERANCE = 1e-9
CONTEXT_CACHE_SIZE = 64
CONTEXT_DISTANCE = "context_distance"
MATERIAL_DISTANCE = "material_distance"



class SurrogateModelNotFoundError(LookupError):
    pass


def resolve_model(session: Session, model_id: str | None) -> SurrogateModel:
    if model_id:
        model = session.get(SurrogateModel, model_id)
        if model is None or model.status != "completed":
            raise SurrogateModelNotFoundError(f"Surrogate model {model_id} not found or not trained")
        return model
    candidates = list(
        session.scalars(
            select(SurrogateModel)
            .where(
                SurrogateModel.status == "completed",
                SurrogateModel.accepted.is_(True),
                SurrogateModel.bundle_format.in_(sorted(SUPPORTED_BUNDLE_FORMATS)),
                SurrogateModel.model_version == MODEL_VERSION,  # Stage 15: never auto-select stale models
            )
            .order_by(SurrogateModel.completed_at.desc(), SurrogateModel.created_at.desc())
        ).all()
    )
    if not candidates:
        raise SurrogateModelNotFoundError("No accepted surrogate model is available")
    for candidate in candidates:
        try:
            if candidate.spec_json and is_canonical_context(
                SurrogateDatasetCreate.model_validate(candidate.spec_json)
            ):
                return candidate
        except Exception:  # noqa: BLE001
            continue
    return candidates[0]


def apply_scenario_override(
    spec: SurrogateDatasetCreate,
    override: SurrogateScenarioOverride | None,
) -> tuple[SurrogateDatasetCreate, bool]:
    """Apply optional physics-only scenario overrides and re-validate (including schedule duration)."""
    if override is None or not override.has_overrides:
        return spec, False
    payload = spec.model_dump(mode="json")
    if override.person is not None:
        payload["person"] = override.person.model_dump(mode="json")
    if override.local_start_hour is not None:
        payload["local_start_hour"] = int(override.local_start_hour)
    if override.duration_minutes is not None:
        payload["duration_minutes"] = int(override.duration_minutes)
    if override.environment_assumptions is not None:
        payload["environment_assumptions"] = override.environment_assumptions.model_dump(mode="json")
    return SurrogateDatasetCreate.model_validate(payload), True


def bundle_spec(bundle: dict) -> SurrogateDatasetCreate:
    return SurrogateDatasetCreate.model_validate(bundle["spec"])


def bundle_is_stale(bundle: dict, spec: SurrogateDatasetCreate) -> bool:
    return (bundle["model_version"] != MODEL_VERSION
            or bundle["parameter_fingerprint"] != current_fingerprint(spec))


def domain_violations(features: dict[str, float], ranges: dict[str, tuple[float, float]]) -> list[str]:
    violations = []
    for name, (low, high) in ranges.items():
        value = features.get(name)
        if value is None or not math.isfinite(value):
            continue
        margin = DOMAIN_TOLERANCE * max(1.0, abs(low), abs(high))
        if value < low - margin or value > high + margin:
            violations.append(name)
    return violations


def in_domain_mask(frame: pd.DataFrame, ranges: dict[str, tuple[float, float]]) -> np.ndarray:
    return box_mask(frame, ranges)


def sample_domain_violations(bundle: dict, values: dict[str, float]) -> list[str]:
    """Box (ADR 0011) plus joint context distance (ADR 0016) for one sample day."""
    violations = domain_violations(values, bundle["feature_ranges"])
    domain = bundle_context_domain(bundle)
    if domain is not None and domain.distance_of(values) > domain.threshold:
        violations.append(CONTEXT_DISTANCE)
    return violations


def _first_error(error: ValueError) -> str:
    errors = getattr(error, "errors", None)
    if callable(errors):
        try:
            return str(errors()[0]["msg"])
        except Exception:  # noqa: BLE001
            pass
    return str(error)


# --------------------------------------------------------------------------
# Per-weather-window context (interpolator, control run, anchors), cached
# --------------------------------------------------------------------------

@dataclass
class _Context:
    interpolator: WeatherInterpolator
    weather_values: dict[str, float]
    sample: PreparedSample | None = None
    anchors: dict[str, float] | None = None
    lock: threading.RLock = field(default_factory=threading.RLock, repr=False, compare=False)


class _ContextCache:
    def __init__(self, size: int) -> None:
        self._items: OrderedDict[tuple, _Context] = OrderedDict()
        self._lock = threading.Lock()
        self._size = size

    def get(self, key: tuple) -> _Context | None:
        with self._lock:
            value = self._items.get(key)
            if value is not None:
                self._items.move_to_end(key)
            return value

    def put(self, key: tuple, value: _Context) -> None:
        with self._lock:
            self._items[key] = value
            self._items.move_to_end(key)
            while len(self._items) > self._size:
                self._items.popitem(last=False)

    def clear(self) -> None:
        with self._lock:
            self._items.clear()


_context_cache = _ContextCache(CONTEXT_CACHE_SIZE)


def clear_context_cache() -> None:
    _context_cache.clear()


def _context_for(model_id: str, weather: WeatherTimeSeries, spec: SurrogateDatasetCreate) -> _Context:
    key = (model_id, context_sha256(spec), weather.city.id, weather.source.payload_sha256,
           weather.requested_start_time.isoformat(), weather.requested_end_time.isoformat())
    cached = _context_cache.get(key)
    if cached is not None:
        return cached
    interpolator = WeatherInterpolator.from_series(weather, assumptions=spec.environment_assumptions)
    context = _Context(interpolator, weather_features(interpolator, spec.duration_minutes))
    _context_cache.put(key, context)
    return context


def _ensure_sample(context: _Context, spec: SurrogateDatasetCreate, weather: WeatherTimeSeries) -> int:
    with context.lock:
        if context.sample is not None:
            return 0
        control = simulate_material_with_interpolator(
            spec.duration_minutes, spec.output_interval_minutes, context.interpolator,
            spec.person, spec.control_material,
        )
        context.sample = PreparedSample(weather.requested_start_time, 1, context.interpolator, control)
        return 1


def _ensure_anchors(context: _Context, spec: SurrogateDatasetCreate, weather: WeatherTimeSeries,
                    bundle: dict) -> int:
    with context.lock:
        runs = _ensure_sample(context, spec, weather)
        if context.anchors is None:
            context.anchors = anchor_context_values(context.sample, spec, bundle)
            runs += 1
        return runs


@dataclass
class _Entry:
    parameters: dict[str, float]
    material: MaterialInput | None = None
    features: dict[str, float] | None = None
    violations: list[str] = field(default_factory=list)
    message: str | None = None
    surrogate: dict[str, TargetPrediction] | None = None
    physics: dict[str, float] | None = None
    material_distance: float | None = None


def _prepare_entries(raw_materials: list[dict[str, float]], spec: SurrogateDatasetCreate,
                     context_values: dict[str, float], ranges: dict,
                     material_domain: ContextDomain | None = None) -> list[_Entry]:
    names = spec.variable_names
    base = {n: variable_value(spec.base_material, n) for n in names}
    entries: list[_Entry] = []
    for raw in raw_materials:
        entry = _Entry(parameters={**base, **{k: float(v) for k, v in raw.items() if k in names}})
        unknown = sorted(set(raw) - set(names))
        if unknown:
            entry.message = "unknown variables: " + ", ".join(unknown)
        else:
            try:
                entry.material = candidate_material(spec.base_material, entry.parameters)
                entry.features = {**context_values, **entry.parameters}
                entry.violations = domain_violations(entry.features, ranges)
                if material_domain is not None:
                    mat_dist = material_domain.distance_of(entry.parameters)
                    entry.material_distance = round(mat_dist, 4)
                    if mat_dist > material_domain.threshold:
                        entry.violations.append(MATERIAL_DISTANCE)
            except ValueError as error:
                entry.message = f"physically impossible garment: {_first_error(error)}"[:300]
        entries.append(entry)
    return entries


def predict_from_weather(*, bundle: dict, model_id: str, model_name: str, accepted: bool,
                         request: SurrogatePredictRequest, weather: WeatherTimeSeries,
                         started: float | None = None,
                         temporal_status_value: TemporalStatus | None = None,
                         training_years: list[int] | None = None,
                         spec: SurrogateDatasetCreate | None = None) -> SurrogatePredictResponse:
    started = perf_counter() if started is None else started
    raw_spec = bundle_spec(bundle)
    stale = bundle_is_stale(bundle, raw_spec)
    if spec is None:
        spec, overridden = apply_scenario_override(raw_spec, request.scenario_override)
    else:
        overridden = request.scenario_override is not None and request.scenario_override.has_overrides
    unvalidated_temporal = temporal_status_value == "unvalidated_extrapolation"
    trusted_model = accepted and not stale and not unvalidated_temporal
    targets: list[str] = list(bundle["targets"])
    anchored = is_anchored(bundle)
    wants_surrogate = request.mode != "physics"

    warnings: list[str] = []
    if stale:
        warnings.append("model was trained with a different physics version or parameter fingerprint")
    if not accepted:
        warnings.append("model did not pass its validation thresholds; physics results are authoritative")
    if temporal_status_value is not None:
        years = training_years if training_years is not None else list(bundle.get("training_years", [spec.year]))
        note = temporal_warning(temporal_status_value, request.sample_date.year, years)
        if note:
            warnings.append(note)

    context = _context_for(model_id, weather, spec)
    context_runs = 0
    if anchored and wants_surrogate:
        context_runs += _ensure_anchors(context, spec, weather, bundle)
    context_values = {**context.weather_values, **(context.anchors or {})} if anchored else context.weather_values

    domain = bundle_context_domain(bundle) if wants_surrogate else None
    mat_domain = bundle_material_domain(bundle) if wants_surrogate else None
    context_distance = None if domain is None else domain.distance_of(context_values)
    context_outside = context_distance is not None and context_distance > domain.threshold
    if context_outside:
        warnings.append(
            f"weather window lies {context_distance:.2f} from the nearest training day "
            f"(limit {domain.threshold:.2f}); surrogate not trusted for this window"
        )

    entries = _prepare_entries(request.materials, spec, context_values, bundle["feature_ranges"], mat_domain)
    mat_outside_count = sum(1 for e in entries if MATERIAL_DISTANCE in e.violations)
    if mat_outside_count and mat_domain is not None:
        warnings.append(
            f"{mat_outside_count} material(s) lie outside the training material simplex density "
            f"(distance > {mat_domain.threshold:.2f}); authoritative physics fallback applied where available"
        )
    if context_outside:
        for entry in entries:
            if entry.material is not None:
                entry.violations.append(CONTEXT_DISTANCE)
    valid = [e for e in entries if e.material is not None]

    def trusted(entry: _Entry) -> bool:
        return trusted_model and not entry.violations

    run_surrogate_table = wants_surrogate and (trusted_model or request.mode == "both")
    if run_surrogate_table and valid:
        table = pd.DataFrame([
            {**e.features, **material_quantities(e.material), "material_index": i}
            for i, e in enumerate(valid)
        ])
        outputs = predict_table(bundle, with_features(bundle, spec, table))
        for i, entry in enumerate(valid):
            entry.surrogate = {
                t: TargetPrediction(value=round(float(p[i]), 6), lower=round(float(lo[i]), 6),
                                    upper=round(float(hi[i]), 6))
                for t, (p, lo, hi) in outputs.items()
            }

    wanted = [e for e in valid
              if request.mode != "surrogate" or (request.physics_fallback and not trusted(e))]
    limited = wanted[:PHYSICS_LIMIT_PER_REQUEST]
    if limited:
        context_runs += _ensure_sample(context, spec, weather)
        for entry in limited:
            metrics = evaluate_material(context.sample, entry.material, spec)
            entry.physics = {t: float(getattr(metrics, t)) for t in targets}
    if len(wanted) > len(limited):
        warnings.append(f"physics limited to {PHYSICS_LIMIT_PER_REQUEST} evaluations per request; "
                        f"{len(wanted) - len(limited)} point(s) have no trusted result")

    predictions = []
    for entry in entries:
        if entry.material is None:
            source = "none"
        elif request.mode == "physics":
            source = "physics" if entry.physics is not None else "none"
        elif trusted(entry):
            source = "surrogate"
        elif entry.physics is not None:
            source = "physics"
        else:
            source = "none"
        message = entry.message
        if source == "none" and entry.material is not None and message is None:
            message = "surrogate not trusted for this point and no physics evaluation was run"
        exposed_surrogate = (
            entry.surrogate
            if (source == "surrogate" or request.mode == "both")
            else None
        )
        predictions.append(MaterialPrediction(
            parameters=entry.parameters, valid=entry.material is not None,
            within_domain=entry.material is not None and not entry.violations,
            out_of_domain_features=entry.violations, source=source,
            surrogate=exposed_surrogate, physics=entry.physics, message=message,
            material_distance=entry.material_distance,
        ))

    return SurrogatePredictResponse(
        model_id=model_id, model_name=model_name, accepted=accepted, stale=stale,
        city_id=request.city_id, sample_date=request.sample_date,
        city_in_training=request.city_id in bundle["training_cities"],
        start_time_local=weather.requested_start_time, duration_minutes=spec.duration_minutes,
        weather_features={k: (None if math.isnan(v) else round(v, 4)) for k, v in context.weather_values.items()},
        weather_payload_sha256=weather.source.payload_sha256,
        predictions=predictions, physics_evaluations=len(limited),
        physics_limit=PHYSICS_LIMIT_PER_REQUEST,
        elapsed_ms=round((perf_counter() - started) * 1000.0, 2), warnings=warnings,
        target_mode=bundle_target_mode(bundle), context_simulations=context_runs,
        context_distance=None if context_distance is None else round(context_distance, 4),
        context_distance_threshold=None if domain is None else round(domain.threshold, 4),
        material_distance_threshold=None if mat_domain is None else round(mat_domain.threshold, 4),
        temporal_status=temporal_status_value,
        scenario_overridden=overridden,
    )


async def run_prediction(session: Session, request: SurrogatePredictRequest) -> SurrogatePredictResponse:
    started = perf_counter()
    model = await anyio.to_thread.run_sync(resolve_model, session, request.model_id)
    training_years, validated = model_temporal(model, "prediction")
    status = temporal_status(request.sample_date.year, training_years, validated)
    bundle = await anyio.to_thread.run_sync(load_bundle, model.artifact_path, model.artifact_sha256)
    raw_spec = bundle_spec(bundle)
    spec, _ = apply_scenario_override(raw_spec, request.scenario_override)
    city = get_city(request.city_id)
    pad = padding_hours_for(spec.environment_assumptions)
    pad_kwargs = {"padding_hours": pad} if pad != 1 else {}
    weather = await get_historical_weather(
        city=city,
        start_time_local=datetime.combine(request.sample_date, time(spec.local_start_hour)),
        duration_minutes=spec.duration_minutes,
        **pad_kwargs,
        **weather_request_options(spec.environment_assumptions),
    )
    model_id, model_name, accepted = model.id, model.name, model.accepted
    return await anyio.to_thread.run_sync(lambda: predict_from_weather(
        bundle=bundle, model_id=model_id, model_name=model_name, accepted=accepted,
        request=request.model_copy(update={"city_id": city.id}), weather=weather, started=started,
        temporal_status_value=status, training_years=training_years, spec=spec,
    ))
```

### File: `backend/app/services/surrogate/jobs.py`
```python
"""ORM -> response conversion for surrogate datasets, models and screenings."""

from __future__ import annotations

from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel, SurrogateScreening
from app.schemas.surrogate import (
    DEFAULT_REGRESSOR_TYPE,
    MODEL_USES,
    SUPPORTED_BUNDLE_FORMATS,
    ScreeningCreate,
    ScreeningDetail,
    ScreeningResponse,
    ScreeningResult,
    SurrogateDatasetChunkResponse,
    SurrogateDatasetCreate,
    SurrogateDatasetDetail,
    SurrogateDatasetResponse,
    SurrogateModelDetail,
    SurrogateModelResponse,
    SurrogateTrainingCreate,
    ValidationReport,
)
from app.services.optimization.variables import variable_value
from app.services.surrogate.context import current_fingerprint
from app.services.surrogate.model_context import context_label, is_canonical_context
from app.services.two_node import MODEL_VERSION
from app.services.surrogate.temporal import report_training_years, temporal_validation_passed


def dataset_to_response(d: SurrogateDataset) -> SurrogateDatasetResponse:
    return SurrogateDatasetResponse(
        id=d.id, name=d.name, status=d.status, total_chunks=d.total_chunks,
        completed_chunks=d.completed_chunks, failed_chunks=d.failed_chunks,
        anchored_chunks=d.anchored_chunks or 0, row_count=d.row_count,
        valid_material_count=d.valid_material_count, model_version=d.model_version,
        parameter_fingerprint=d.parameter_fingerprint, context_sha256=d.context_sha256,
        error_message=d.error_message, created_at=d.created_at, updated_at=d.updated_at,
        completed_at=d.completed_at,
        years=report_training_years(None, d.spec_json),
    )


def chunk_to_response(c: SurrogateDatasetChunk) -> SurrogateDatasetChunkResponse:
    return SurrogateDatasetChunkResponse(
        id=c.id, city_id=c.city_id, year=c.year, month=c.month, status=c.status, attempt=c.attempt,
        row_count=c.row_count, skipped_sample_count=len(c.skipped_json or []),
        elapsed_seconds=c.elapsed_seconds, error_message=c.error_message,
        has_anchors=c.anchor_file_path is not None,
        anchor_format=getattr(c, "anchor_format", None),
    )


def dataset_to_detail(d: SurrogateDataset, chunks: list[SurrogateDatasetChunk]) -> SurrogateDatasetDetail:
    return SurrogateDatasetDetail(
        **dataset_to_response(d).model_dump(),
        spec=SurrogateDatasetCreate.model_validate(d.spec_json),
        chunks=[chunk_to_response(c) for c in sorted(chunks, key=lambda c: (c.city_id, c.year or 0, c.month))],
    )


def model_is_stale(m: SurrogateModel) -> bool:
    if m.model_version != MODEL_VERSION:
        return True
    return m.parameter_fingerprint != current_fingerprint(SurrogateDatasetCreate.model_validate(m.spec_json))


def model_accepted_uses(m: SurrogateModel) -> list[str]:
    uses = getattr(m, "accepted_uses", None)
    if uses is not None:
        return list(uses)
    return ["prediction"] if m.accepted else []


def model_is_usable(m: SurrogateModel, use: str = "ranking") -> bool:
    """Accepted for ``use``, current physics and a loadable bundle format.

    A model accepted for prediction is also usable for ranking (ADR 0015 behaviour);
    a model accepted only for ranking is never served as a trusted prediction.
    """
    uses = model_accepted_uses(m)
    allowed = use in uses or (use in ("ranking", "aggregate") and "prediction" in uses)
    return (m.status == "completed" and allowed and m.bundle_format in SUPPORTED_BUNDLE_FORMATS
            and not model_is_stale(m))


def headline_mae(report_json: dict | None) -> dict[str, float]:
    for split in (report_json or {}).get("splits", []):
        if split["split"] == "leave_one_city":
            return {m["target"]: m["mae"] for m in split["metrics"]}
    return {}


def temporal_mae(report_json: dict | None) -> dict[str, float]:
    for split in (report_json or {}).get("splits", []):
        if split["split"] == "leave_one_year":
            metrics = split.get("in_domain_metrics") or split["metrics"]
            return {m["target"]: m["mae"] for m in metrics}
    return {}


def model_target_mode(m: SurrogateModel) -> str:
    return (m.training_spec_json or {}).get("target_mode", "absolute")


def model_regressor_type(m: SurrogateModel) -> str:
    return (m.training_spec_json or {}).get("regressor_type", DEFAULT_REGRESSOR_TYPE)


def model_to_response(m: SurrogateModel) -> SurrogateModelResponse:
    ctx_label = ""
    canonical_ctx = True
    if m.spec_json:
        try:
            parsed_spec = SurrogateDatasetCreate.model_validate(m.spec_json)
            ctx_label = context_label(parsed_spec)
            canonical_ctx = is_canonical_context(parsed_spec)
        except Exception:  # noqa: BLE001
            pass
    return SurrogateModelResponse(
        id=m.id, name=m.name, dataset_id=m.dataset_id, status=m.status, accepted=m.accepted,
        targets=list(m.targets_json), model_version=m.model_version,
        parameter_fingerprint=m.parameter_fingerprint, stale=model_is_stale(m),
        headline_mae=headline_mae(m.report_json), error_message=m.error_message,
        created_at=m.created_at, updated_at=m.updated_at, completed_at=m.completed_at,
        bundle_format=m.bundle_format,
        outdated=m.status == "completed" and m.bundle_format not in SUPPORTED_BUNDLE_FORMATS,
        target_mode=model_target_mode(m),
        regressor_type=model_regressor_type(m),
        accepted_uses=model_accepted_uses(m),
        training_years=report_training_years(m.report_json, m.spec_json),
        temporal_validated_uses=[u for u in MODEL_USES if temporal_validation_passed(m.report_json, u)],
        temporal_mae=temporal_mae(m.report_json),
        context_label=ctx_label,
        canonical_context=canonical_ctx,
    )


def model_to_detail(m: SurrogateModel) -> SurrogateModelDetail:
    spec = SurrogateDatasetCreate.model_validate(m.spec_json)
    report = None if m.report_json is None else ValidationReport.model_validate(m.report_json)
    return SurrogateModelDetail(
        **model_to_response(m).model_dump(),
        training=SurrogateTrainingCreate.model_validate(m.training_spec_json),
        report=report,
        variables=spec.variables,
        base_parameters={n: variable_value(spec.base_material, n) for n in spec.variable_names},
        training_cities=report.training_cities if report else list(spec.city_ids),
        year=spec.year, years=list(spec.all_years), months=spec.months,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        sampling_strategy=spec.sampling_strategy,
    )


def screening_to_response(s: SurrogateScreening) -> ScreeningResponse:
    return ScreeningResponse(
        id=s.id, name=s.name, model_id=s.model_id, status=s.status, stage=s.stage,
        progress=s.progress, error_message=s.error_message, created_at=s.created_at,
        updated_at=s.updated_at, started_at=s.started_at, completed_at=s.completed_at,
        cancel_requested_at=s.cancel_requested_at,
    )


def screening_to_detail(s: SurrogateScreening) -> ScreeningDetail:
    return ScreeningDetail(
        **screening_to_response(s).model_dump(),
        request=ScreeningCreate.model_validate(s.request_json),
        result=None if s.result_json is None else ScreeningResult.model_validate(s.result_json),
    )
```

### File: `backend/app/services/surrogate/model_context.py`
```python
"""Surrogate model context classification and human-readable labels (Stage 35, ADR 0035)."""

from __future__ import annotations

from app.schemas.activity import SCHEDULE_TEMPLATES
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.surrogate import SurrogateDatasetCreate

CANONICAL_START_HOUR = 12
CANONICAL_DURATION_MINUTES = 120


def is_canonical_context(spec: SurrogateDatasetCreate) -> bool:
    """Return True for the standard open-site midday 120-min constant-activity context.

    Specialized context models (e.g., morning commute schedule or urban street-canyon geometry)
    return False so default model auto-selection prefers general-purpose canonical models.
    """
    if spec.person.activity_schedule is not None:
        return False
    if spec.local_start_hour != CANONICAL_START_HOUR or spec.duration_minutes != CANONICAL_DURATION_MINUTES:
        return False

    env = spec.environment_assumptions
    default_env = EnvironmentAssumptions()
    return (
        env.urban_canyon_aspect_ratio is None
        and env.ground_model == default_env.ground_model
        and abs(env.sky_view_factor - default_env.sky_view_factor) <= 1e-9
        and env.sky_temperature_method == default_env.sky_temperature_method
        and env.mean_radiant_temperature_method == default_env.mean_radiant_temperature_method
    )


def _schedule_short_label(spec: SurrogateDatasetCreate) -> str:
    schedule = spec.person.activity_schedule
    if not schedule:
        return f"{spec.person.met:g} met, v={spec.person.walking_speed_m_s:g} m/s"
    dumped = [p.model_dump(mode="json") for p in schedule]
    for template in SCHEDULE_TEMPLATES.values():
        if [p.model_dump(mode="json") for p in template.phases] == dumped:
            if template.name == "commute_120":
                return "Commute 120"
            if template.name == "outdoor_work_120":
                return "Outdoor work 120"
            return template.label
    return f"{len(schedule)}-phase schedule"


def context_label(spec: SurrogateDatasetCreate) -> str:
    """Concise human-readable summary of a surrogate model's fixed scenario context."""
    parts = [
        _schedule_short_label(spec),
        f"{spec.local_start_hour:02d}:00",
        f"{spec.duration_minutes} min",
    ]
    env = spec.environment_assumptions
    default_env = EnvironmentAssumptions()
    if env.urban_canyon_aspect_ratio is not None:
        parts.append(f"canyon H/W={env.urban_canyon_aspect_ratio:g}")
    elif abs(env.sky_view_factor - default_env.sky_view_factor) > 1e-9:
        parts.append(f"SVF={env.sky_view_factor:g}")
    else:
        parts.append("open site")

    if env.ground_model != default_env.ground_model:
        parts.append(f"ground={env.ground_model}")
    if env.account_for_elevation_pressure:
        parts.append("ISA pressure")
    return " · ".join(parts)

```

### File: `backend/app/services/surrogate/model_export.py`
```python
"""Raw CSV and JSON export for surrogate model validation reports (Stage 25, ADR 0025)."""

from __future__ import annotations

import csv
import io
import json
from typing import Any

from app.schemas.surrogate import SurrogateModelDetail


def export_model_validation_csv(detail: SurrogateModelDetail) -> str:
    if detail.report is None:
        raise ValueError("Surrogate model has no completed validation report to export")

    report = detail.report
    header = [
        "section",
        "model_id",
        "model_name",
        "regressor_type",
        "feature_set",
        "target_mode",
        "split",
        "use_or_scope",
        "target",
        "count_or_units",
        "mae",
        "rmse_or_bias",
        "r2_or_max_abs_error",
        "interval_coverage",
        "mean_interval_width",
        "median_spearman",
        "mean_top1_regret",
        "in_domain_share",
        "threshold",
        "passed",
    ]

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(header)

    common_prefix = [
        detail.id,
        detail.name,
        detail.regressor_type,
        report.feature_set,
        report.target_mode,
    ]

    for check in report.acceptance:
        row: list[Any] = [
            "acceptance_check",
            *common_prefix,
            check.split,
            f"{check.use} ({check.basis})",
            check.target,
            "" if check.unit_count is None else check.unit_count,
            "" if check.mae is None else check.mae,
            "",
            "",
            "" if check.interval_coverage is None else check.interval_coverage,
            "",
            "" if check.median_spearman is None else check.median_spearman,
            "" if check.mean_top1_regret is None else check.mean_top1_regret,
            "" if check.in_domain_share is None else check.in_domain_share,
            (
                check.mae_threshold
                if check.mae_threshold is not None
                else ("" if check.regret_threshold is None else check.regret_threshold)
            ),
            check.passed,
        ]
        writer.writerow(row)

    for split in report.splits:
        for metric in split.metrics:
            writer.writerow([
                "split_metrics",
                *common_prefix,
                split.split,
                "all_rows",
                metric.target,
                metric.count,
                metric.mae,
                metric.rmse,
                "" if metric.r2 is None else metric.r2,
                metric.interval_coverage,
                metric.mean_interval_width,
                "",
                "",
                "" if split.in_domain_share is None else split.in_domain_share,
                "",
                "",
            ])
        for metric in split.in_domain_metrics:
            writer.writerow([
                "split_metrics",
                *common_prefix,
                split.split,
                "in_domain_rows",
                metric.target,
                metric.count,
                metric.mae,
                metric.rmse,
                "" if metric.r2 is None else metric.r2,
                metric.interval_coverage,
                metric.mean_interval_width,
                "",
                "",
                "" if split.in_domain_share is None else split.in_domain_share,
                "",
                "",
            ])
        for rank in split.ranking:
            writer.writerow([
                "split_ranking",
                *common_prefix,
                split.split,
                "within_day_ranking",
                rank.target,
                rank.day_count,
                "",
                "",
                "",
                "",
                "",
                rank.median_spearman,
                rank.mean_top1_regret,
                "" if split.in_domain_share is None else split.in_domain_share,
                "",
                "",
            ])
        for agg in split.aggregate:
            writer.writerow([
                "split_aggregate",
                *common_prefix,
                split.split,
                f"aggregate_{agg.basis}",
                agg.target,
                agg.unit_count,
                agg.mae,
                agg.bias,
                agg.max_abs_error,
                "",
                "",
                "",
                "",
                "" if split.in_domain_share is None else split.in_domain_share,
                "",
                "",
            ])

    for cal in report.aggregate_interval_calibrations:
        writer.writerow([
            "aggregate_calibration",
            *common_prefix,
            cal.calibration_split,
            f"aggregate_{cal.basis}",
            cal.target,
            cal.unit_count,
            "",
            cal.margin,
            cal.raw_coverage,
            cal.calibrated_coverage,
            cal.calibrated_mean_width,
            "",
            "",
            "",
            cal.nominal_coverage,
            "",
        ])

    if report.context_domain_threshold is not None:
        writer.writerow([
            "domain_metadata",
            *common_prefix,
            "all",
            f"sampling={detail.sampling_strategy}",
            "context_domain",
            len(report.context_domain_columns),
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            report.context_domain_threshold,
            "",
        ])
    if report.material_domain_threshold is not None:
        writer.writerow([
            "domain_metadata",
            *common_prefix,
            "all",
            f"sampling={detail.sampling_strategy}",
            "material_domain",
            len(report.material_domain_columns),
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            report.material_domain_threshold,
            "",
        ])

    return output.getvalue()


def export_model_validation_json(detail: SurrogateModelDetail) -> str:
    return json.dumps(detail.model_dump(mode="json"), ensure_ascii=False, indent=2)

```

### File: `backend/app/services/surrogate/predictor.py`
```python
"""Bundle-level prediction shared by inference, screening, warm start and evaluation (Stage 15)."""

from __future__ import annotations

import numpy as np
import pandas as pd

from app.schemas.surrogate import SurrogateDatasetCreate, TargetMetrics
from app.services.surrogate.anchors import anchor_column
from app.services.surrogate.training import (
    ANCHORED,
    add_feature_set,
    preproject_anchor_features,
    target_metrics,
)

Prediction = tuple[np.ndarray, np.ndarray, np.ndarray]


def bundle_target_mode(bundle: dict) -> str:
    return bundle.get("target_mode", "absolute")


def bundle_feature_set(bundle: dict) -> str:
    return bundle.get("feature_set", "base")


def is_anchored(bundle: dict) -> bool:
    return bundle_target_mode(bundle) == ANCHORED


def with_features(bundle: dict, spec: SurrogateDatasetCreate, table: pd.DataFrame,
                  quantities: pd.DataFrame | None = None) -> pd.DataFrame:
    """table: weather features, variables, material_index (and anchors in anchored mode)."""
    return add_feature_set(table, spec, bundle_feature_set(bundle), quantities=quantities)


def predict_table(bundle: dict, table: pd.DataFrame) -> dict[str, Prediction]:
    """(point, lower, upper) per target in native units; anchors are added back."""
    features = np.ascontiguousarray(table[bundle["feature_columns"]].to_numpy(dtype=float))
    anchored = is_anchored(bundle)
    cached_proj = None
    cached_preprojected = None
    out: dict[str, Prediction] = {}
    for target in bundle["targets"]:
        est = bundle["estimators"][target]
        proj = getattr(est, "anchor_projector", None)
        if proj is not None:
            if cached_proj != proj:
                cached_proj = proj
                cached_preprojected = preproject_anchor_features(proj, features)
            point, lower, upper = est.predict(features, _preprojected=cached_preprojected)
        else:
            point, lower, upper = est.predict(features)
        if anchored:
            offset = table[anchor_column(target)].to_numpy(dtype=float)
            point, lower, upper = point + offset, lower + offset, upper + offset
        out[target] = (point, lower, upper)
    return out


def evaluate_bundle(bundle: dict, table: pd.DataFrame) -> list[TargetMetrics]:
    results = []
    for target, (point, lower, upper) in predict_table(bundle, table).items():
        y = table[target].to_numpy(dtype=float)
        mask = np.isfinite(y)
        results.append(target_metrics(target, y[mask], point[mask], lower[mask], upper[mask]))
    return results
```

### File: `backend/app/services/surrogate/registry.py`
```python
"""Model artifact storage. Artifacts are joblib pickles: load only server-made files."""

from __future__ import annotations

import os
from functools import lru_cache
from pathlib import Path
from uuid import uuid4

import joblib

from app.schemas.surrogate import CURRENT_BUNDLE_FORMAT, SUPPORTED_BUNDLE_FORMATS
from app.services.surrogate.dataset_io import file_sha256


class SurrogateArtifactError(RuntimeError):
    pass


class SurrogateArtifactOutdatedError(SurrogateArtifactError):
    """The artifact was written by an older bundle format; the model must be retrained."""


def save_bundle(bundle: dict, path: Path) -> str:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.parent / f".t-{uuid4().hex[:12]}.tmp"
    try:
        joblib.dump(bundle, temporary, compress=3)
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise
    return file_sha256(path)


@lru_cache(maxsize=4)
def load_bundle(path: str, sha256: str) -> dict:
    artifact = Path(path)
    if not artifact.exists():
        raise SurrogateArtifactError(f"artifact not found: {path}")
    if file_sha256(artifact) != sha256:
        raise SurrogateArtifactError(f"artifact checksum mismatch: {path}")
    bundle = joblib.load(artifact)
    version = bundle.get("format")
    if version not in SUPPORTED_BUNDLE_FORMATS:
        raise SurrogateArtifactOutdatedError(
            f"artifact format {version} is not supported (supported {sorted(SUPPORTED_BUNDLE_FORMATS)}, "
            f"current {CURRENT_BUNDLE_FORMAT}); retrain the model"
        )
    return bundle
```

### File: `backend/app/services/surrogate/report.py`
```python
"""Markdown rendering of a validation report (Stage 16: uses, domain, ranking)."""

from __future__ import annotations

from app.schemas.surrogate import RankingMetrics, SurrogateTrainingCreate, TargetMetrics, ValidationReport

GROUP_SPLITS = ("leave_one_city", "leave_one_season", "leave_one_year")


def _f(value: float | None, spec: str = ".4f") -> str:
    return "—" if value is None else format(value, spec)


def _metrics_table(metrics: list[TargetMetrics]) -> list[str]:
    lines = ["| target | n | MAE | RMSE | R² | coverage | mean width |", "|---|---|---|---|---|---|---|"]
    for m in metrics:
        lines.append(f"| {m.target} | {m.count} | {m.mae:.4f} | {m.rmse:.4f} | {_f(m.r2)} | "
                     f"{m.interval_coverage:.3f} | {m.mean_interval_width:.4f} |")
    return lines


def _ranking_table(rows: list[RankingMetrics]) -> list[str]:
    lines = ["| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |", "|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r.target} | {r.day_count} | {r.median_spearman:.3f} | "
                     f"{r.mean_top1_regret:.4f} | {r.p90_top1_regret:.4f} |")
    return lines


def render_validation_report(*, name: str, model_id: str, dataset_id: str | None,
                             report: ValidationReport, training: SurrogateTrainingCreate,
                             sampling_strategy: str | None = None) -> str:
    uses = ", ".join(report.accepted_uses) or "none"
    years = ", ".join(str(y) for y in report.training_years) or "—"
    temporal = ("leave-one-year evaluated (part of acceptance)" if report.temporal_validation
                else "not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)")
    regressor_note = f"`{report.regressor_type}`"
    if training.regressor_type == "mlp_ensemble":
        layers = "x".join(str(w) for w in training.mlp_hidden_layers)
        regressor_note = (
            f"`mlp_ensemble` ({training.mlp_ensemble_size} x MLP [{layers}], "
            "Gaussian spread + split-conformal calibration)"
        )
    mat_domain_note = (
        f"; material simplex radius {_f(report.material_domain_threshold, '.3f')} "
        f"({len(report.material_domain_columns)} variables)"
        if report.material_domain_threshold is not None
        else ""
    )
    sampling_line = (
        [f"- Dataset sampling strategy: `{sampling_strategy}`"]
        if sampling_strategy
        else []
    )
    lines = [
        f"# Surrogate validation report – {name}", "",
        f"- Model: `{model_id}`  Dataset: `{dataset_id}`",
        f"- Regressor family: {regressor_note}",
        *sampling_line,
        f"- Rows: {report.row_count}; training cities: {', '.join(report.training_cities)}",
        f"- Weather years: {years}; temporal validation: {temporal}",
        f"- Interval: quantiles {training.lower_quantile:g}–{training.upper_quantile:g} "
        f"(nominal coverage {report.nominal_interval_coverage:.0%})",
        f"- Acceptance basis: `{report.acceptance_basis}`; minimum in-domain share "
        f"{training.minimum_in_domain_share:g}; context radius {_f(report.context_domain_threshold, '.3f')} "
        f"(q = {training.domain_quantile:g}, {len(report.context_domain_columns)} features){mat_domain_note}",
        f"- Aggregate rule: T_air >= {training.aggregate_minimum_air_temperature_c} C; "
        f"GHI >= {training.aggregate_minimum_solar_radiation_w_m2} W/m² "
        f"(mode `{training.aggregate_exposure_match_mode}`); factor "
        f"{training.aggregate_mae_factor:g} x MAE threshold",
        f"- Feature set: `{report.feature_set}`; target mode: `{report.target_mode}`",
        f"- Accepted for: **{uses}** (prediction = trusted per-day values; aggregate = trusted Atlas "
        "city-year means; ranking = screening and warm start, always followed by physics)",
        f"- Verdict (prediction): **{'ACCEPTED' if report.passed else 'REJECTED'}**", "",
        "## Acceptance checks", "",
        "| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | "
        "top-1 regret | regret limit | passed |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for c in report.acceptance:
        lines.append(
            f"| {c.use} | {c.split} | {c.target} | {c.basis} | {_f(c.in_domain_share, '.2f')} | {_f(c.mae)} | "
            f"{_f(c.mae_threshold, 'g')} | {_f(c.interval_coverage, '.3f')} | {_f(c.median_spearman, '.3f')} | "
            f"{_f(c.mean_top1_regret)} | {_f(c.regret_threshold, 'g')} | {'yes' if c.passed else 'NO'} |"
        )
    if not report.acceptance:
        lines.append("| — | — | no acceptance split could be evaluated | | | | | | | | | NO |")

    if report.aggregate_interval_calibrations:
        lines += [
            "",
            "## Aggregate interval calibration",
            "",
            "| target | basis | split | units | nominal | raw coverage | calibrated coverage | "
            "raw width | calibrated width | CQR margin |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        for cal in report.aggregate_interval_calibrations:
            lines.append(
                f"| {cal.target} | {cal.basis} | {cal.calibration_split} | {cal.unit_count} | "
                f"{cal.nominal_coverage:.3f} | {cal.raw_coverage:.3f} | {cal.calibrated_coverage:.3f} | "
                f"{cal.raw_mean_width:.4f} | {cal.calibrated_mean_width:.4f} | {cal.margin:+.4f} |"
            )

    for split in report.splits:
        fold_label = (
            f"{split.fold_count} grouped city folds"
            if split.split == "leave_one_city" and training.city_holdout_folds is not None
            else f"{split.fold_count} folds"
        )
        lines += ["", f"## {split.split} ({fold_label})", "", "All rows:", "",
                  *_metrics_table(split.metrics)]
        if split.in_domain_metrics:
            lines += ["", f"In-domain rows ({split.in_domain_share:.1%} of all):", "",
                      *_metrics_table(split.in_domain_metrics)]
        if split.ranking:
            lines += ["", "Within-day ranking:", "", *_ranking_table(split.ranking)]
        if split.aggregate:
            lines += [
                "", "City x year x material aggregates (out-of-fold):", "",
                "| target | basis | units | MAE | bias | max abs error |",
                "|---|---|---|---|---|---|",
            ]
            for aggregate in split.aggregate:
                lines.append(
                    f"| {aggregate.target} | {aggregate.basis} | {aggregate.unit_count} | "
                    f"{aggregate.mae:.4f} | {aggregate.bias:+.4f} | {aggregate.max_abs_error:.4f} |"
                )
        if split.error_breakdown:
            lines += [
                "", "Error by regime (acceptance-basis rows):", "",
                "| target | feature | bin | count | share | MAE | bias | p90 abs |",
                "|---|---|---|---|---|---|---|---|",
            ]
            for row in split.error_breakdown:
                lines.append(
                    f"| {row.target} | {row.feature} | {row.bin} | {row.count} | "
                    f"{row.share:.1%} | {row.mae:.4f} | {row.bias:+.4f} | "
                    f"{row.p90_abs_error:.4f} |"
                )
        if split.split in GROUP_SPLITS:
            targets = [m.target for m in split.metrics]
            lines += ["", "| held-out group | in-domain share | " + " | ".join(targets) + " |",
                      "|---|---|" + "---|" * len(targets)]
            for group, values in sorted(split.group_mae.items()):
                share = _f(split.group_in_domain_share.get(group), ".2f")
                lines.append(f"| {group} | {share} | " + " | ".join(f"{values[t]:.4f}" for t in targets) + " |")

    lines += ["", "## Cost", "",
              f"- Surrogate: {report.prediction_microseconds_per_row:.1f} µs per material (all targets)"]
    if report.physics_seconds_per_simulation:
        speedup = report.physics_seconds_per_simulation * 1e6 / max(report.prediction_microseconds_per_row, 1e-9)
        lines += [f"- Physics: {report.physics_seconds_per_simulation:.4f} s per simulation",
                  f"- Speed-up: ~{speedup:,.0f}x"]
    lines += [f"- Training time: {report.training_seconds:.1f} s; scikit-learn {report.sklearn_version}"]
    return "\n".join(lines) + "\n"
```

### File: `backend/app/services/surrogate/sampling.py`
```python
"""Scrambled Sobol sampling of material variables (ADR 0011; optical simplex ADR 0030)."""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass

import numpy as np
from scipy.stats import qmc

from app.schemas.optimization import DecisionVariable
from app.schemas.simulation import MaterialInput
from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.optimization.variables import (
    OUTSIDE_WINDOW,
    WINDOW,
    candidate_material,
    variable_value,
)

PARAMETER_DECIMALS = 6
SIMPLX_SAFETY_EPS = 1e-6
OPAQUE_IR_BOUNDARY_ATOM = 0.20
OPAQUE_SOLAR_BOUNDARY_ATOM = 0.15

IR_EMISSIVITY_VARIABLES: tuple[str, ...] = (
    "infrared_emissivity",
    WINDOW,
    OUTSIDE_WINDOW,
    "infrared_emissivity_ground_facing",
)


@dataclass(frozen=True)
class SampledMaterial:
    index: int
    parameters: dict[str, float]
    material: MaterialInput


def _sobol(dimension: int, seed: int) -> qmc.Sobol:
    try:  # SciPy >= 1.15
        return qmc.Sobol(d=dimension, scramble=True, rng=np.random.default_rng(seed))
    except TypeError:
        return qmc.Sobol(d=dimension, scramble=True, seed=seed)


def _boundary_unit(u: np.ndarray, lower: float, upper: float, atom: float) -> np.ndarray:
    """Deterministic piecewise-linear map pinning `atom` share of Sobol draws to `lower == 0`."""
    if lower == 0.0 and upper > 0.0 and 0.0 < atom < 1.0:
        return np.maximum(0.0, (u - atom) / (1.0 - atom))
    return u


def _fixed_ir_emissivity_floor(base: MaterialInput, var_names: set[str]) -> float:
    """Minimum active IR emissivity imposed by fixed fields on ``base``."""
    floors: list[float] = []
    if "infrared_emissivity" not in var_names:
        if WINDOW not in var_names and OUTSIDE_WINDOW not in var_names:
            floors.append(float(base.infrared_emissivity))
        else:
            if WINDOW not in var_names:
                floors.append(float(variable_value(base, WINDOW)))
            if OUTSIDE_WINDOW not in var_names:
                floors.append(float(variable_value(base, OUTSIDE_WINDOW)))
    if (
        base.infrared_emissivity_ground_facing is not None
        and "infrared_emissivity_ground_facing" not in var_names
    ):
        floors.append(float(base.infrared_emissivity_ground_facing))
    return max(floors) if floors else 0.0


def scale_optical_simplex_unit(
    unit: np.ndarray,
    variables: Sequence[DecisionVariable],
    base_material: MaterialInput,
) -> np.ndarray:
    """Map unit Sobol draws [0, 1]^d onto coupled shortwave & longwave optical simplexes."""
    names = [v.name for v in variables]
    idx = {name: i for i, name in enumerate(names)}
    bounds = {v.name: (float(v.lower), float(v.upper)) for v in variables}
    var_set = set(names)

    lower = np.asarray([v.lower for v in variables], dtype=float)
    upper = np.asarray([v.upper for v in variables], dtype=float)
    points = qmc.scale(unit, lower, upper)

    # 1. Shortwave simplex: solar_reflectance + solar_transmittance <= 1.0
    has_rho = "solar_reflectance" in idx
    has_tau_sol = "solar_transmittance" in idx
    if has_rho and has_tau_sol:
        i_rho, i_ts = idx["solar_reflectance"], idx["solar_transmittance"]
        l_rho, u_rho = bounds["solar_reflectance"]
        l_ts, u_ts = bounds["solar_transmittance"]
        u_rho_eff = max(l_rho, min(u_rho, 1.0 - l_ts - SIMPLX_SAFETY_EPS))
        rho = l_rho + unit[:, i_rho] * (u_rho_eff - l_rho)
        points[:, i_rho] = rho

        u_ts_eff = np.maximum(l_ts, np.minimum(u_ts, 1.0 - rho - SIMPLX_SAFETY_EPS))
        u_ts_unit = _boundary_unit(unit[:, i_ts], l_ts, u_ts, OPAQUE_SOLAR_BOUNDARY_ATOM)
        points[:, i_ts] = l_ts + u_ts_unit * (u_ts_eff - l_ts)
    elif has_rho:
        fixed_ts = float(base_material.solar_transmittance or 0.0)
        i_rho = idx["solar_reflectance"]
        l_rho, u_rho = bounds["solar_reflectance"]
        u_rho_eff = max(l_rho, min(u_rho, 1.0 - fixed_ts - SIMPLX_SAFETY_EPS))
        points[:, i_rho] = l_rho + unit[:, i_rho] * (u_rho_eff - l_rho)
    elif has_tau_sol:
        fixed_rho = float(base_material.solar_reflectance)
        i_ts = idx["solar_transmittance"]
        l_ts, u_ts = bounds["solar_transmittance"]
        u_ts_eff = max(l_ts, min(u_ts, 1.0 - fixed_rho - SIMPLX_SAFETY_EPS))
        u_ts_unit = _boundary_unit(unit[:, i_ts], l_ts, u_ts_eff, OPAQUE_SOLAR_BOUNDARY_ATOM)
        points[:, i_ts] = l_ts + u_ts_unit * (u_ts_eff - l_ts)

    # 2. Longwave simplex: max(active IR emissivities) + infrared_transmittance <= 1.0
    active_eps = [name for name in IR_EMISSIVITY_VARIABLES if name in idx]
    has_tau_ir = "infrared_transmittance" in idx
    if has_tau_ir:
        i_tir = idx["infrared_transmittance"]
        l_tir, u_tir = bounds["infrared_transmittance"]
        eps_lower_floor = max(
            [bounds[e][0] for e in active_eps] + [_fixed_ir_emissivity_floor(base_material, var_set)]
        )
        u_tir_eff = max(l_tir, min(u_tir, 1.0 - eps_lower_floor - SIMPLX_SAFETY_EPS))
        u_tir_unit = _boundary_unit(unit[:, i_tir], l_tir, u_tir_eff, OPAQUE_IR_BOUNDARY_ATOM)
        tau_ir = l_tir + u_tir_unit * (u_tir_eff - l_tir)
        points[:, i_tir] = tau_ir
    else:
        tau_ir = np.full(len(unit), float(base_material.infrared_transmittance or 0.0))

    for eps_name in active_eps:
        i_eps = idx[eps_name]
        l_eps, u_eps = bounds[eps_name]
        u_eps_eff = np.maximum(l_eps, np.minimum(u_eps, 1.0 - tau_ir - SIMPLX_SAFETY_EPS))
        points[:, i_eps] = l_eps + unit[:, i_eps] * (u_eps_eff - l_eps)

    return points


def _scale_sobol_simplex(unit: np.ndarray, spec: SurrogateDatasetCreate) -> np.ndarray:
    return scale_optical_simplex_unit(unit, spec.variables, spec.base_material)


def sample_materials(spec: SurrogateDatasetCreate) -> tuple[list[SampledMaterial], int]:
    """(valid materials, rejected count). Deterministic for a given spec."""
    names = spec.variable_names
    lower = np.asarray([v.lower for v in spec.variables], dtype=float)
    upper = np.asarray([v.upper for v in spec.variables], dtype=float)

    unit = _sobol(len(names), spec.seed).random_base2(m=int(math.log2(spec.material_count)))
    if getattr(spec, "sampling_strategy", "sobol") == "sobol_simplex":
        points = _scale_sobol_simplex(unit, spec)
    else:
        points = qmc.scale(unit, lower, upper)

    valid: list[SampledMaterial] = []
    rejected = 0
    for index, row in enumerate(points):
        parameters = {name: round(float(value), PARAMETER_DECIMALS) for name, value in zip(names, row)}
        try:
            material = candidate_material(spec.base_material, parameters)
        except ValueError:
            rejected += 1
            continue
        valid.append(SampledMaterial(index=index, parameters=parameters, material=material))
    return valid, rejected

```

### File: `backend/app/services/surrogate/screening.py`
```python
"""Surrogate screening of a material space with physics verification (Stage 15, ADR 0015).

1. Prepare sample days (weather, control run) for every requested city.
2. Anchored models: one physics anchor per day. Days outside the training
   domain are excluded from ranking and verification.
3. Predict every Sobol material on every in-domain day; aggregate with the
   same rule as compute_metrics (weighted mean, max for peaks).
4. Rank feasibility-first ("pessimistic": the unfavourable interval bound).
5. Physics-verify the top-k, a random audit set and the base garment.
Recommendations are taken from physics results only.
"""

from __future__ import annotations

import calendar
import math
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from time import perf_counter
from types import SimpleNamespace
from typing import get_args

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

from app.schemas.optimization import (
    MAX_AGGREGATED_METRICS,
    METRIC_DIRECTIONS,
    CityAggregation,
    DecisionVariable,
    MetricName,
)
from app.schemas.surrogate import (
    DEFAULT_MAE_THRESHOLDS,
    ScreeningCandidate,
    ScreeningCreate,
    ScreeningEstimate,
    ScreeningResult,
    ScreeningTargetError,
    SurrogateDatasetCreate,
    TargetPrediction,
)
from app.services.optimization.evaluator import PreparedSample, SampleWindowSpec, prepare_samples
from app.services.optimization.objective import FEASIBILITY_TOLERANCE, constraint_scale, material_demand
from app.services.surrogate.anchors import anchor_material, base_parameters
from app.services.surrogate.generation import anchor_context_values
from app.services.surrogate.features import material_quantities, weather_features
from app.services.surrogate.generation import evaluate_material
from app.services.surrogate.inference import sample_domain_violations
from app.services.surrogate.predictor import bundle_target_mode, is_anchored, predict_table, with_features
from app.services.surrogate.sampling import sample_materials

METRICS: tuple[str, ...] = get_args(MetricName)
MAX_AGGREGATED = MAX_AGGREGATED_METRICS
COOLING_TARGETS = frozenset(m for m, sense in METRIC_DIRECTIONS.items() if sense == "maximize")
AUDIT_WARNING_FACTOR = 1.5
BOUND_TOLERANCE = 1e-9
Triple = tuple[np.ndarray, np.ndarray, np.ndarray]
Progress = Callable[[int, str], None]


# --------------------------------------------------------------------------
# Validation helpers (also used by the API)
# --------------------------------------------------------------------------

def screening_variables(model_spec: SurrogateDatasetCreate,
                        overrides: Sequence[DecisionVariable] | None) -> list[DecisionVariable]:
    model_vars = {v.name: v for v in model_spec.variables}
    by_name = {v.name: v for v in overrides or []}
    unknown = sorted(set(by_name) - set(model_vars))
    if unknown:
        raise ValueError("not variables of the surrogate model: " + ", ".join(unknown))
    out = []
    for name, model_variable in model_vars.items():
        variable = by_name.get(name, model_variable)
        if (variable.lower < model_variable.lower - BOUND_TOLERANCE
                or variable.upper > model_variable.upper + BOUND_TOLERANCE):
            raise ValueError(
                f"{name}: screening range must lie inside the model range "
                f"[{model_variable.lower}, {model_variable.upper}]"
            )
        out.append(variable)
    return out


def required_metrics(request) -> set[str]:
    needed = {c.metric for c in request.constraints}
    if request.objective.metric != "material_demand":
        needed.add(request.objective.metric)
    return needed


def validate_metrics(request, targets: Sequence[str]) -> None:
    missing = sorted(required_metrics(request) - set(targets))
    if missing:
        raise ValueError("objective/constraint metrics are not surrogate targets: " + ", ".join(missing))


def screening_window(spec: SurrogateDatasetCreate, request: ScreeningCreate, city_id: str) -> SampleWindowSpec:
    return SampleWindowSpec(
        city_id=city_id, year=request.year, months=tuple(request.months),
        sample_days_per_month=request.sample_days_per_month,
        local_start_hour=spec.local_start_hour, duration_minutes=spec.duration_minutes,
        output_interval_minutes=spec.output_interval_minutes, person=spec.person,
        control_material=spec.control_material, environment_assumptions=spec.environment_assumptions,
        year_months=request.year_months,
    )


def _sampling_spec(spec: SurrogateDatasetCreate, request: ScreeningCreate, variables) -> SurrogateDatasetCreate:
    effective_strategy = request.sampling_strategy or spec.sampling_strategy
    return spec.model_copy(update={
        "variables": list(variables),
        "material_count": request.material_count,
        "seed": request.seed,
        "sampling_strategy": effective_strategy,
    })


def estimate_screening(request: ScreeningCreate, spec: SurrogateDatasetCreate, *, anchored: bool) -> ScreeningEstimate:
    variables = screening_variables(spec, request.variables)
    materials, rejected = sample_materials(_sampling_spec(spec, request, variables))
    per_city = sum(
        min(request.sample_days_per_month, calendar.monthrange(y, m)[1])
        for y, m in request.year_months
    )
    samples = per_city * len(request.city_ids)
    valid = len(materials)
    chosen = min(request.top_k, valid) + min(request.audit_count, max(0, valid - request.top_k)) + 1
    return ScreeningEstimate(
        sample_count=samples, valid_material_count=valid, rejected_material_count=rejected,
        prediction_rows=samples * (valid + 1),
        context_simulations=samples * (2 if anchored else 1),
        verification_simulations=samples * chosen if request.physics_verify else 0,
        full_physics_equivalent_simulations=samples * (valid + 2),
    )


# --------------------------------------------------------------------------
# Aggregation and ranking (pure; unit-tested)
# --------------------------------------------------------------------------

class Accumulator:
    """Weighted mean over sample days; max for peak metrics (same rule as compute_metrics)."""

    def __init__(self, metrics: Sequence[str], size: int) -> None:
        self.metrics = list(metrics)
        self.weight = 0.0
        self.values = {
            m: np.full((3, size), -np.inf) if m in MAX_AGGREGATED else np.zeros((3, size))
            for m in self.metrics
        }

    def add(self, weight: float, values: dict[str, Triple]) -> None:
        self.weight += float(weight)
        for m in self.metrics:
            stacked = np.vstack(values[m])
            if m in MAX_AGGREGATED:
                np.maximum(self.values[m], stacked, out=self.values[m])
            else:
                self.values[m] += float(weight) * stacked

    def result(self) -> dict[str, Triple]:
        if self.weight <= 0:
            raise ValueError("no sample was aggregated")
        out = {}
        for m, v in self.values.items():
            arr = v if m in MAX_AGGREGATED else v / self.weight
            out[m] = (arr[0], arr[1], arr[2])
        return out


def apply_aggregate_margins(
    triples: dict[str, Triple],
    margins: Mapping[str, float] | None,
) -> dict[str, Triple]:
    """Apply Stage 33 aggregate split-conformal margins to per-city aggregated triples."""
    if not margins:
        return triples
    out: dict[str, Triple] = {}
    for target, (point, lower, upper) in triples.items():
        if target in margins:
            m = float(margins[target])
            out[target] = (
                point,
                np.minimum(lower - m, point),
                np.maximum(upper + m, point),
            )
        else:
            out[target] = (point, lower, upper)
    return out


def aggregate_city_triples(
    per_city: Sequence[dict[str, Triple]],
    targets: Sequence[str],
    mode: CityAggregation = "mean",
) -> dict[str, Triple]:
    """Combine per-city aggregated triples using equal-city-weight mean or worst_case (ADR 0029/0030)."""
    if not per_city:
        raise ValueError("aggregate_city_triples requires at least one city")
    if len(per_city) == 1:
        return dict(per_city[0])

    out: dict[str, Triple] = {}
    for target in targets:
        stacked_point = np.vstack([c[target][0] for c in per_city])
        stacked_lower = np.vstack([c[target][1] for c in per_city])
        stacked_upper = np.vstack([c[target][2] for c in per_city])
        if mode == "worst_case":
            reducer = np.min if target in COOLING_TARGETS else np.max
        elif target in MAX_AGGREGATED:
            reducer = np.max
        else:
            reducer = np.mean
        out[target] = (
            reducer(stacked_point, axis=0),
            reducer(stacked_lower, axis=0),
            reducer(stacked_upper, axis=0),
        )
    return out


@dataclass
class Scores:
    feasible: np.ndarray
    violation: np.ndarray
    objective: np.ndarray
    sign: float
    demand: np.ndarray

    def order(self, indices: Sequence[int] | np.ndarray | None = None) -> np.ndarray:
        """Feasible first, then normalised violation, objective, material demand."""
        idx = np.arange(len(self.feasible)) if indices is None else np.asarray(indices, dtype=int)
        if idx.size == 0:
            return idx
        keys = (
            self.demand[idx],
            self.sign * self.objective[idx],
            np.where(self.feasible[idx], 0.0, self.violation[idx]),
            (~self.feasible[idx]).astype(int),
        )
        return idx[np.lexsort(keys)]


def _pick(values: dict[str, Triple], metric: str, worse_when_high: bool, rule: str) -> np.ndarray:
    point, lower, upper = values[metric]
    if rule == "point":
        return point
    return upper if worse_when_high else lower


def score(values: dict[str, Triple], request, parameters: Sequence[dict[str, float]],
          variables: Sequence[DecisionVariable], rule: str) -> Scores:
    n = len(parameters)
    violation = np.zeros(n)
    for constraint in request.constraints:
        value = _pick(values, constraint.metric, constraint.operator == "<=", rule)
        excess = value - constraint.threshold if constraint.operator == "<=" else constraint.threshold - value
        violation += np.maximum(0.0, excess) / constraint_scale(constraint)
    holder = SimpleNamespace(variables=list(variables))
    demand = np.asarray([material_demand(p, holder) for p in parameters], dtype=float)
    minimize = request.objective.sense == "minimize" or request.objective.metric == "material_demand"
    if request.objective.metric == "material_demand":
        objective = demand
    else:
        objective = _pick(values, request.objective.metric, minimize, rule)
    return Scores(
        feasible=violation <= FEASIBILITY_TOLERANCE, violation=violation,
        objective=np.asarray(objective, dtype=float), sign=1.0 if minimize else -1.0, demand=demand,
    )


def _spearman(x: Sequence[float], y: Sequence[float]) -> float | None:
    if len(x) < 3 or np.ptp(x) == 0 or np.ptp(y) == 0:
        return None
    value = float(spearmanr(x, y).statistic)
    return None if math.isnan(value) else round(value, 4)


def _errors(targets, predicted, physics, chosen, role) -> list[ScreeningTargetError]:
    js = [j for j, (_, r) in enumerate(chosen) if r == role]
    if not js or physics is None:
        return []
    positions = [chosen[j][0] for j in js]
    out = []
    for t in targets:
        y = physics[t][js]
        point, lower, upper = (a[positions] for a in predicted[t])
        error = np.abs(point - y)
        out.append(ScreeningTargetError(
            target=t, count=len(js), mae=round(float(error.mean()), 6),
            max_abs_error=round(float(error.max()), 6),
            interval_coverage=round(float(np.mean((y >= lower - 1e-9) & (y <= upper + 1e-9))), 4),
        ))
    return out


# --------------------------------------------------------------------------
# Orchestration
# --------------------------------------------------------------------------

@dataclass
class ScreeningInputs:
    request: ScreeningCreate
    bundle: dict
    model_id: str


async def run_screening(inputs: ScreeningInputs, *, progress: Progress = lambda p, s: None) -> ScreeningResult:
    started = perf_counter()
    request, bundle = inputs.request, inputs.bundle
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    targets = list(bundle["targets"])
    validate_metrics(request, targets)
    variables = screening_variables(spec, request.variables)
    anchored = is_anchored(bundle)
    anchor = anchor_material(spec)
    warnings: list[str] = []

    # 1. sample days -----------------------------------------------------------
    samples: list[tuple[str, PreparedSample]] = []
    skipped: list[dict] = []
    payloads: dict[str, str | None] = {}
    for position, city_id in enumerate(request.city_ids):
        progress(2 + round(18 * position / len(request.city_ids)), f"preparing_{city_id}")
        report = await prepare_samples(screening_window(spec, request, city_id), require_samples=False)
        skipped.extend({**item, "city_id": city_id} for item in report.skipped)
        payloads.update({f"{city_id}-{month}": sha for month, sha in report.weather_payload_sha256.items()})
        samples.extend((city_id, sample) for sample in report.samples)
    if not samples:
        raise RuntimeError("No usable sample day: every sample failed weather validation")

    # 2. weather features, anchors, domain -------------------------------------
    context_runs = len(samples)  # one control simulation per sample day
    contexts: list[tuple[str, PreparedSample, dict[str, float]]] = []
    for city_id, sample in samples:
        values = weather_features(sample.interpolator, spec.duration_minutes)
        if anchored:
            values.update(anchor_context_values(sample, spec, bundle, anchor))
            context_runs += 1
        violations = sample_domain_violations(bundle, values)
        if violations:
            skipped.append({
                "city_id": city_id, "sample_date_local": sample.start_time_local.isoformat(),
                "reason_code": "SURROGATE_OUT_OF_DOMAIN",
                "message": "outside the training range: " + ", ".join(violations),
            })
            continue
        contexts.append((city_id, sample, values))
    if not contexts:
        raise RuntimeError("every sample day lies outside the surrogate training domain")

    # 3. materials and prediction ------------------------------------------------
    sampling_spec = _sampling_spec(spec, request, variables)
    materials, rejected = sample_materials(sampling_spec)
    if not materials:
        raise RuntimeError("every sampled material is physically impossible")
    entries = [(m.index, m.parameters, m.material) for m in materials] + [(-1, base_parameters(spec), anchor)]
    n = len(materials)
    base_position = n
    material_table = pd.DataFrame([
        {"material_index": i, **p, **material_quantities(mat)}
        for i, p, mat in entries
    ])

    active_cities = list(dict.fromkeys(cid for cid, _, _ in contexts))
    multi_city = len(active_cities) > 1
    aggregate_margins = {k: float(v) for k, v in (bundle.get("aggregate_margins") or {}).items()}
    interval_calibrated = bool(aggregate_margins)
    city_surrogate_results: dict[str, dict[str, Triple]] | None = None
    clock = perf_counter()
    if not multi_city:
        accumulator = Accumulator(targets, len(entries))
        for k, (_, sample, values) in enumerate(contexts):
            progress(20 + round(30 * k / len(contexts)), "surrogate_prediction")
            table = with_features(bundle, spec, material_table.assign(**values))
            accumulator.add(sample.weight_days, predict_table(bundle, table))
        predicted = apply_aggregate_margins(accumulator.result(), aggregate_margins)
    else:
        by_city = {cid: Accumulator(targets, len(entries)) for cid in active_cities}
        for k, (cid, sample, values) in enumerate(contexts):
            progress(20 + round(30 * k / len(contexts)), "surrogate_prediction")
            table = with_features(bundle, spec, material_table.assign(**values))
            by_city[cid].add(sample.weight_days, predict_table(bundle, table))
        city_surrogate_results = {
            cid: apply_aggregate_margins(by_city[cid].result(), aggregate_margins)
            for cid in active_cities
        }
        predicted = aggregate_city_triples(
            [city_surrogate_results[cid] for cid in active_cities],
            targets,
            mode=request.city_aggregation,
        )
    prediction_seconds = perf_counter() - clock

    # 4. ranking -------------------------------------------------------------------
    parameters = [p for _, p, _ in entries]
    scores = score(predicted, request, parameters, variables, request.ranking)
    order = scores.order(np.arange(n))
    surrogate_rank = np.zeros(len(entries), dtype=int)
    surrogate_rank[order] = np.arange(1, n + 1)
    top = order[: request.top_k]
    remaining = order[request.top_k:]
    rng = np.random.default_rng(request.seed + 1)
    audit = (rng.choice(remaining, size=min(request.audit_count, len(remaining)), replace=False)
             if len(remaining) and request.audit_count else np.array([], dtype=int))
    chosen = ([(int(i), "top") for i in top] + [(int(i), "audit") for i in sorted(audit)]
              + [(base_position, "base")])

    # 5. physics verification --------------------------------------------------------
    physics: dict[str, np.ndarray] | None = None
    city_physics_results: dict[str, dict[str, Triple]] | None = None
    physics_scores: Scores | None = None
    physics_rank: dict[int, int] = {}
    verification_runs = 0
    physics_seconds = 0.0
    top_k_spearman: float | None = None
    top1_confirmed: bool | None = None
    if request.physics_verify:
        clock = perf_counter()
        if not multi_city:
            physics_accumulator = Accumulator(METRICS, len(chosen))
            for k, (_, sample, _) in enumerate(contexts):
                progress(50 + round(45 * k / len(contexts)), "physics_verification")
                arrays = {m: np.empty(len(chosen)) for m in METRICS}
                for j, (position, _) in enumerate(chosen):
                    metrics = evaluate_material(sample, entries[position][2], spec)
                    for m in METRICS:
                        arrays[m][j] = float(getattr(metrics, m))
                physics_accumulator.add(sample.weight_days, {m: (a, a, a) for m, a in arrays.items()})
                verification_runs += len(chosen)
            physics = {m: v[0] for m, v in physics_accumulator.result().items()}
        else:
            phys_by_city = {cid: Accumulator(METRICS, len(chosen)) for cid in active_cities}
            for k, (cid, sample, _) in enumerate(contexts):
                progress(50 + round(45 * k / len(contexts)), "physics_verification")
                arrays = {m: np.empty(len(chosen)) for m in METRICS}
                for j, (position, _) in enumerate(chosen):
                    metrics = evaluate_material(sample, entries[position][2], spec)
                    for m in METRICS:
                        arrays[m][j] = float(getattr(metrics, m))
                phys_by_city[cid].add(sample.weight_days, {m: (a, a, a) for m, a in arrays.items()})
                verification_runs += len(chosen)
            city_physics_results = {cid: phys_by_city[cid].result() for cid in active_cities}
            combined_phys = aggregate_city_triples(
                [city_physics_results[cid] for cid in active_cities],
                METRICS,
                mode=request.city_aggregation,
            )
            physics = {m: v[0] for m, v in combined_phys.items()}
        physics_seconds = perf_counter() - clock

        chosen_parameters = [entries[p][1] for p, _ in chosen]
        physics_scores = score({m: (v, v, v) for m, v in physics.items()}, request,
                               chosen_parameters, variables, "point")
        verified = [j for j, (_, role) in enumerate(chosen) if role != "base"]
        physics_rank = {int(j): r + 1 for r, j in enumerate(physics_scores.order(verified))}
        top_js = [j for j, (_, role) in enumerate(chosen) if role == "top"]
        top_order = physics_scores.order(top_js)
        within = {int(j): r + 1 for r, j in enumerate(top_order)}
        top_k_spearman = _spearman([surrogate_rank[chosen[j][0]] for j in top_js], [within[j] for j in top_js])
        top1_confirmed = bool(top_js) and int(top_order[0]) == top_js[0]

    # 6. assemble ---------------------------------------------------------------------
    def prediction_of(position: int) -> dict[str, TargetPrediction]:
        return {t: TargetPrediction(value=round(float(predicted[t][0][position]), 6),
                                    lower=round(float(predicted[t][1][position]), 6),
                                    upper=round(float(predicted[t][2][position]), 6)) for t in targets}

    candidates: list[ScreeningCandidate] = []
    for j, (position, role) in enumerate(chosen):
        phys = None if physics is None else {m: round(float(physics[m][j]), 6) for m in METRICS}
        inside = None if phys is None else {
            t: bool(predicted[t][1][position] - 1e-9 <= phys[t] <= predicted[t][2][position] + 1e-9)
            for t in targets
        }
        per_city_surr = (
            None
            if city_surrogate_results is None
            else {
                cid: {t: round(float(city_surrogate_results[cid][t][0][position]), 6) for t in targets}
                for cid in active_cities
            }
        )
        per_city_phys = (
            None
            if city_physics_results is None
            else {
                cid: {m: round(float(city_physics_results[cid][m][0][j]), 6) for m in METRICS}
                for cid in active_cities
            }
        )
        candidates.append(ScreeningCandidate(
            material_index=entries[position][0], role=role,
            parameters={k: round(float(v), 6) for k, v in entries[position][1].items()},
            surrogate_rank=None if role == "base" else int(surrogate_rank[position]),
            surrogate=prediction_of(position),
            surrogate_feasible=bool(scores.feasible[position]),
            surrogate_objective=round(float(scores.objective[position]), 6),
            physics=phys,
            physics_feasible=None if physics_scores is None else bool(physics_scores.feasible[j]),
            physics_rank=physics_rank.get(j),
            inside_interval=inside,
            per_city_surrogate=per_city_surr,
            per_city_physics=per_city_phys,
        ))
    recommended = next((c for c in candidates if c.physics_rank == 1), None)
    top_errors = _errors(targets, predicted, physics, chosen, "top")
    audit_errors = _errors(targets, predicted, physics, chosen, "audit")

    untrained = sorted(set(request.city_ids) - set(bundle["training_cities"]))
    if untrained:
        warnings.append("cities not in the training set (generalisation only tested by leave-one-city): "
                        + ", ".join(untrained))
    out_of_domain = sum(1 for s in skipped if s["reason_code"] == "SURROGATE_OUT_OF_DOMAIN")
    if out_of_domain:
        warnings.append(f"{out_of_domain} sample day(s) outside the training domain were excluded "
                        "from ranking and verification")
    thresholds = {**DEFAULT_MAE_THRESHOLDS, **bundle.get("training", {}).get("mae_thresholds", {})}
    used = required_metrics(request)
    for error in audit_errors:
        if error.target in used and error.mae > AUDIT_WARNING_FACTOR * thresholds.get(error.target, math.inf):
            warnings.append(f"audit MAE of {error.target} ({error.mae:.4g}) exceeds "
                            f"{AUDIT_WARNING_FACTOR}x its threshold; the surrogate ranking is not reliable here")
    if top1_confirmed is False:
        warnings.append("the surrogate's rank-1 material is not the physics best within the top-k")
    if not request.physics_verify:
        warnings.append("no physics verification: results are surrogate-only and must not be reported")
    if not interval_calibrated:
        warnings.append("aggregated intervals are weighted means (max for peak metrics) of per-sample "
                        "intervals; they are not calibrated intervals of the aggregate")

    return ScreeningResult(
        model_id=inputs.model_id, model_version=bundle["model_version"],
        parameter_fingerprint=bundle["parameter_fingerprint"], target_mode=bundle_target_mode(bundle),
        ranking=request.ranking, objective=request.objective, constraints=request.constraints,
        sample_count=len(samples), in_domain_sample_count=len(contexts), skipped_samples=skipped,
        material_count=request.material_count, valid_material_count=n, rejected_material_count=rejected,
        surrogate_feasible_count=int(scores.feasible[:n].sum()),
        prediction_seconds=round(prediction_seconds, 3), physics_seconds=round(physics_seconds, 3),
        context_simulations=context_runs, verification_simulations=verification_runs,
        full_physics_equivalent_simulations=len(contexts) * (n + 2),
        candidates=candidates, top_k_spearman=top_k_spearman, top1_confirmed=top1_confirmed,
        recommended=recommended, top_errors=top_errors, audit_errors=audit_errors,
        weather_payload_sha256=payloads, warnings=warnings,
        elapsed_seconds=round(perf_counter() - started, 3),
        city_aggregation=request.city_aggregation,
        sampling_strategy=sampling_spec.sampling_strategy,
        interval_calibrated=interval_calibrated,
    )
```

### File: `backend/app/services/surrogate/screening_export.py`
```python
"""Raw CSV and JSON export for surrogate candidate screenings (Stage 24, ADR 0024)."""

from __future__ import annotations

import csv
import io
import json
from typing import Any

from app.schemas.surrogate import ScreeningDetail


def export_screening_csv(detail: ScreeningDetail) -> str:
    if detail.result is None:
        raise ValueError("Screening has no completed result to export")

    result = detail.result
    candidates = result.candidates
    param_names = sorted(candidates[0].parameters.keys()) if candidates else []
    metric_names = sorted(
        {
            *(c.metric for c in result.constraints),
            *(
                []
                if result.objective.metric == "material_demand"
                else [result.objective.metric]
            ),
            *(m for cand in candidates for m in cand.surrogate.keys()),
        }
    )

    header: list[str] = [
        "material_index",
        "role",
        "surrogate_rank",
        "physics_rank",
        "surrogate_feasible",
        "physics_feasible",
        "surrogate_objective",
        *param_names,
    ]
    for metric in metric_names:
        header.extend(
            [
                f"{metric}_surrogate",
                f"{metric}_lower",
                f"{metric}_upper",
                f"{metric}_physics",
                f"{metric}_inside_interval",
            ]
        )
    city_ids = (
        list(detail.request.city_ids)
        if len(detail.request.city_ids) > 1
        and result.objective.metric != "material_demand"
        and any(c.per_city_surrogate is not None for c in candidates)
        else []
    )
    obj_metric = result.objective.metric
    for cid in city_ids:
        header.extend([f"{cid}_{obj_metric}_surrogate", f"{cid}_{obj_metric}_physics"])

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(header)

    for cand in candidates:
        row: list[Any] = [
            cand.material_index,
            cand.role,
            "" if cand.surrogate_rank is None else cand.surrogate_rank,
            "" if cand.physics_rank is None else cand.physics_rank,
            cand.surrogate_feasible,
            "" if cand.physics_feasible is None else cand.physics_feasible,
            cand.surrogate_objective,
            *(cand.parameters.get(p, "") for p in param_names),
        ]
        for metric in metric_names:
            pred = cand.surrogate.get(metric)
            phys = None if cand.physics is None else cand.physics.get(metric)
            inside = None if cand.inside_interval is None else cand.inside_interval.get(metric)
            row.extend(
                [
                    "" if pred is None else pred.value,
                    "" if pred is None else pred.lower,
                    "" if pred is None else pred.upper,
                    "" if phys is None else phys,
                    "" if inside is None else inside,
                ]
            )
        for cid in city_ids:
            cs = None if cand.per_city_surrogate is None else cand.per_city_surrogate.get(cid, {}).get(obj_metric)
            cp = None if cand.per_city_physics is None else cand.per_city_physics.get(cid, {}).get(obj_metric)
            row.extend(["" if cs is None else cs, "" if cp is None else cp])
        writer.writerow(row)

    return output.getvalue()


def export_screening_json(detail: ScreeningDetail) -> str:
    return json.dumps(detail.model_dump(mode="json"), ensure_ascii=False, indent=2)

```

### File: `backend/app/services/surrogate/temporal.py`
```python
"""Temporal validity of surrogate models (Stage 19, ADR 0019)."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

IN_TRAINING = "in_training"
VALIDATED = "validated_extrapolation"
UNVALIDATED = "unvalidated_extrapolation"
TEMPORAL_SPLIT = "leave_one_year"


def report_training_years(report: Mapping[str, Any] | None, spec: Mapping[str, Any] | None = None) -> list[int]:
    years = list((report or {}).get("training_years") or [])
    if not years and spec:
        years = list(spec.get("years") or ([spec["year"]] if spec.get("year") is not None else []))
    return sorted({int(y) for y in years})


def _temporal_checks_pass(report: Mapping[str, Any], use: str) -> bool:
    checks = [c for c in report.get("acceptance") or []
              if c.get("split") == TEMPORAL_SPLIT and c.get("use", "prediction") == use]
    return bool(checks) and all(bool(c.get("passed")) for c in checks)


def temporal_validation_passed(report: Mapping[str, Any] | None, use: str = "prediction") -> bool:
    if not report or not report.get("temporal_validation"):
        return False
    if use in ("ranking", "aggregate") and _temporal_checks_pass(report, "prediction"):
        return True
    return _temporal_checks_pass(report, use)


def model_temporal(model: Any, use: str = "prediction") -> tuple[list[int], bool]:
    report = getattr(model, "report_json", None) or {}
    return report_training_years(report, getattr(model, "spec_json", None)), temporal_validation_passed(report, use)


def temporal_status(year: int, training_years: Sequence[int], validated: bool) -> str:
    if int(year) in {int(y) for y in training_years}:
        return IN_TRAINING
    return VALIDATED if validated else UNVALIDATED


def span_temporal_status(years: Sequence[int], training_years: Sequence[int], validated: bool) -> str:
    known = {int(y) for y in training_years}
    if years and all(int(y) in known for y in years):
        return IN_TRAINING
    return VALIDATED if validated else UNVALIDATED


def temporal_warning(status: str, year: int | str, training_years: Sequence[int]) -> str | None:
    years = ", ".join(str(y) for y in training_years) or "unknown"
    if status == VALIDATED:
        return (f"{year} is not a training year ({years}); temporal transfer is supported by passing "
                "leave-one-year validation (ADR 0019)")
    if status == UNVALIDATED:
        return (f"{year} is not a training year ({years}) and the model has no passing leave-one-year "
                "validation: values are an unvalidated temporal extrapolation (ADR 0019)")
    return None

```

### File: `backend/app/services/surrogate/training.py`
```python
"""Training and validation of surrogate models.

Stage 13 (ADR 0011), Stage 14 calibration fix, Stage 15 anchored residuals (ADR 0014),
Stage 16 domain-aware cross-validation and use-specific acceptance (ADR 0016),
Stage 25 selectable MLP neural network ensemble with spread + conformal uncertainty (ADR 0025).
"""

from __future__ import annotations

import os
import warnings
from collections.abc import Sequence
from dataclasses import dataclass, field
from time import perf_counter

import joblib
import numpy as np
import pandas as pd
import sklearn
from scipy.stats import norm, spearmanr
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold, GroupShuffleSplit, LeaveOneGroupOut
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.surrogate import (
    ACCEPTANCE_SPLITS,
    CURRENT_BUNDLE_FORMAT,
    DEFAULT_MAE_THRESHOLDS,
    MODEL_USES,
    AcceptanceCheck,
    AggregateIntervalCalibration,
    RankingMetrics,
    SplitReport,
    SurrogateDatasetCreate,
    SurrogateTrainingCreate,
    TargetMetrics,
    ValidationReport,
)
from app.services.surrogate.aggregate import (
    MIN_AGGREGATE_UNITS,
    aggregate_metrics,
    calibrate_aggregate_intervals_oof,
    error_breakdown,
)
from app.services.surrogate.anchors import (
    ALL_ANCHOR_COLUMNS,
    ANCHOR_COLUMNS,
    ANCHOR_KEYS,
    ANCHOR_STATE_COLUMNS,
    OPTIONAL_SET_ANCHOR_METRICS,
    REGIME_FEATURE_SET,
    anchor_column,
    anchor_material,
    base_parameters,
)
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.domain import (
    ContextDomain,
    box_mask,
    day_keys,
    day_table,
    fit_context_domain,
    fit_material_domain,
)
from app.services.surrogate.features import (
    DERIVED_FEATURES,
    FALLBACK_SKY_OFFSET,
    HEMISPHERE_FRACTION,
    KELVIN_OFFSET,
    MATERIAL_QUANTITIES,
    SIGMA,
    WEATHER_FEATURES,
    derived_features,
    effective_radiation_area_ratio,
    material_quantities,
    weather_feature_names,
)
from app.services.surrogate.sampling import sample_materials
from app.services.surrogate.benchmark import measure_surrogate_microseconds_per_row
from app.services.two_node import MODEL_VERSION

ANCHORED = "anchored_residual"
DERIVED_FEATURE_SETS = frozenset({"physics_informed", REGIME_FEATURE_SET})
GROUPED_FOLDS = 5
TIMING_ROWS = 10_000
CALIBRATION_FRACTION = 0.25
MIN_CALIBRATION_GROUPS = 3
MIN_RANKING_MATERIALS = 8
LBFGS_MAX_ROWS = 5_000
PREFERRED_CALIBRATION_SPLITS: tuple[str, ...] = (
    "leave_one_city",
    "leave_one_year",
    "leave_one_season",
    "grouped_kfold",
)

SEASON_BY_MONTH = {
    12: "DJF", 1: "DJF", 2: "DJF", 3: "MAM", 4: "MAM", 5: "MAM",
    6: "JJA", 7: "JJA", 8: "JJA", 9: "SON", 10: "SON", 11: "SON",
}


def season_label(month: int, latitude: float) -> str:
    """Northern-hemisphere-equivalent meteorological season."""
    equivalent = month if latitude >= 0 else (month + 5) % 12 + 1
    return SEASON_BY_MONTH[equivalent]


def anchor_columns_for(feature_set: str, targets: Sequence[str] = ()) -> list[str]:
    columns = list(ANCHOR_COLUMNS)
    for metric in OPTIONAL_SET_ANCHOR_METRICS:
        if metric in targets:
            col = anchor_column(metric)
            if col not in columns:
                columns.append(col)
    if feature_set == REGIME_FEATURE_SET:
        columns += list(ANCHOR_STATE_COLUMNS)
    return columns


def context_columns(
    target_mode: str = "absolute",
    feature_set: str = "base",
    assumptions: EnvironmentAssumptions | None = None,
    targets: Sequence[str] = (),
) -> list[str]:
    """Day-level context: what the domain box and the context domain cover."""
    columns = list(weather_feature_names(assumptions))
    if target_mode == ANCHORED:
        columns += anchor_columns_for(feature_set, targets)
    return columns


def target_maximized(target: str) -> bool:
    """Use central METRIC_DIRECTIONS registry (falling back to 'cooling' substring for synthetic names)."""
    from app.schemas.optimization import METRIC_DIRECTIONS

    if target in METRIC_DIRECTIONS:
        return METRIC_DIRECTIONS[target] == "maximize"
    return "cooling" in target


def feature_columns_for(
    spec: SurrogateDatasetCreate,
    feature_set: str = "base",
    target_mode: str = "absolute",
    targets: Sequence[str] = (),
) -> list[str]:
    assumptions = getattr(spec, "environment_assumptions", None)
    columns = [*weather_feature_names(assumptions), *spec.variable_names]
    if feature_set in DERIVED_FEATURE_SETS:
        columns += list(DERIVED_FEATURES)
    if target_mode == ANCHORED:
        columns += anchor_columns_for(feature_set, targets)
    return columns


def material_quantity_frame(spec: SurrogateDatasetCreate) -> pd.DataFrame:
    materials, _ = sample_materials(spec)
    return pd.DataFrame([{"material_index": m.index, **material_quantities(m.material)} for m in materials])


def add_feature_set(
    frame: pd.DataFrame,
    spec: SurrogateDatasetCreate,
    feature_set: str,
    quantities: pd.DataFrame | None = None,
) -> pd.DataFrame:
    if feature_set not in DERIVED_FEATURE_SETS:
        return frame
    if all(col in frame.columns for col in MATERIAL_QUANTITIES):
        derived = derived_features(
            frame,
            person=spec.person,
            assumptions=spec.environment_assumptions,
        )
        return frame.assign(**{name: derived[name] for name in DERIVED_FEATURES})
    quantities = material_quantity_frame(spec) if quantities is None else quantities
    if (
        len(quantities) == 1
        and "material_index" in frame.columns
        and len(frame) > 0
        and bool((frame["material_index"].to_numpy() == quantities["material_index"].iloc[0]).all())
    ):
        q_row = quantities.iloc[0]
        combined = frame.assign(**{name: float(q_row[name]) for name in MATERIAL_QUANTITIES})
        derived = derived_features(
            combined,
            person=spec.person,
            assumptions=spec.environment_assumptions,
        )
        return frame.assign(**{name: derived[name] for name in DERIVED_FEATURES})
    merged = frame[["material_index"]].merge(quantities, on="material_index", how="left", validate="many_to_one")
    if merged[list(MATERIAL_QUANTITIES)].isna().to_numpy().any():
        raise ValueError("dataset rows reference materials that the dataset spec does not produce")
    merged.index = frame.index
    derived = derived_features(
        pd.concat([frame, merged[list(MATERIAL_QUANTITIES)]], axis=1),
        person=spec.person, assumptions=spec.environment_assumptions,
    )
    return frame.assign(**{name: derived[name] for name in DERIVED_FEATURES})


def attach_anchors(frame: pd.DataFrame, anchors: pd.DataFrame | None,
                   columns: Sequence[str] = ANCHOR_COLUMNS) -> pd.DataFrame:
    if anchors is None or anchors.empty:
        raise ValueError(
            "dataset has no anchor rows; run POST /api/v1/surrogate/datasets/{id}/backfill-anchors first"
        )
    anchor_columns = list(columns)
    frame = frame.drop(columns=[c for c in ALL_ANCHOR_COLUMNS + ANCHOR_STATE_COLUMNS if c in frame.columns])
    keys = list(ANCHOR_KEYS)
    available = [c for c in anchor_columns if c in anchors.columns]
    missing_columns = sorted(set(anchor_columns) - set(available))
    if missing_columns:
        raise ValueError(
            "dataset anchor chunks lack state features; POST /datasets/{id}/backfill-anchors"
            "?include_state=true first"
        )
    merged = frame.merge(anchors[keys + anchor_columns], on=keys, how="left", validate="many_to_one")
    missing = int(merged[anchor_columns].isna().any(axis=1).sum())
    if missing:
        raise ValueError(f"{missing} row(s) have no anchor for their (city, sample day); backfill anchors")
    merged.index = frame.index
    return merged


def target_offsets(frame: pd.DataFrame, targets: list[str], target_mode: str) -> dict[str, np.ndarray]:
    if target_mode != ANCHORED:
        return {t: np.zeros(len(frame)) for t in targets}
    return {t: frame[anchor_column(t)].to_numpy(dtype=float) for t in targets}


@dataclass
class TargetEstimator:
    point: HistGradientBoostingRegressor
    lower: HistGradientBoostingRegressor
    upper: HistGradientBoostingRegressor
    margin: float = 0.0

    def predict(self, features: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        point = self.point.predict(features)
        lower = np.minimum(self.lower.predict(features) - self.margin, point)
        upper = np.maximum(self.upper.predict(features) + self.margin, point)
        return point, lower, upper


@dataclass(frozen=True)
class AnchorBoundaryProjector:
    """Localized Shepard/Coons Gaussian boundary projector enforcing r(x_ctx, m_anchor) == 0 (ADR 0035)."""

    var_indices: tuple[int, ...]
    anchor_values: tuple[float, ...]
    var_spans: tuple[float, ...]
    sigma: float = 0.52
    has_derived: bool = False
    ghi_idx: int = -1
    dni_idx: int = -1
    dhi_idx: int = -1
    air_idx: int = -1
    sky_idx: int = -1
    surround_idx: int = -1
    inc_idx: int = -1
    abs_idx: int = -1
    sky_ex_idx: int = -1
    gnd_ex_idx: int = -1
    area_ratio: float = 0.73
    sky_view_factor: float = 0.5
    ground_albedo: float = 0.2
    q_solar_absorptance: float = 0.0
    q_projected_area_factor: float = 0.25
    q_emissivity_sky: float = 0.9
    q_emissivity_ground: float = 0.9

    def project(self, features: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        xa = features.copy()
        v_idx = list(self.var_indices)
        a_vec = np.asarray(self.anchor_values, dtype=float)
        spans = np.maximum(np.asarray(self.var_spans, dtype=float), 1e-9)
        diff = (features[:, v_idx] - a_vec) / spans
        xa[:, v_idx] = a_vec

        if self.has_derived:
            ghi = xa[:, self.ghi_idx]
            dni = xa[:, self.dni_idx]
            dhi = xa[:, self.dhi_idx]
            split = np.isfinite(dni) & np.isfinite(dhi)
            diffuse = (
                HEMISPHERE_FRACTION
                * self.area_ratio
                * (self.sky_view_factor * np.nan_to_num(dhi) + self.ground_albedo * ghi)
            )
            incident = np.where(
                split,
                self.q_projected_area_factor * np.nan_to_num(dni) + diffuse,
                self.q_projected_area_factor * ghi,
            )
            air_c = xa[:, self.air_idx]
            sky_c = xa[:, self.sky_idx]
            air_k = air_c + KELVIN_OFFSET
            sky_k = np.where(np.isfinite(sky_c), sky_c, air_c - FALLBACK_SKY_OFFSET) + KELVIN_OFFSET
            surround_k = xa[:, self.surround_idx] + KELVIN_OFFSET

            xa[:, self.inc_idx] = incident
            xa[:, self.abs_idx] = self.q_solar_absorptance * incident
            xa[:, self.sky_ex_idx] = (
                self.q_emissivity_sky * self.sky_view_factor * SIGMA * (air_k**4 - sky_k**4)
            )
            xa[:, self.gnd_ex_idx] = (
                self.q_emissivity_ground * (1.0 - self.sky_view_factor) * SIGMA * (surround_k**4 - air_k**4)
            )

        dist2 = np.sum(diff**2, axis=1)
        weights = np.exp(-0.5 * dist2 / (self.sigma**2))
        return xa, weights


def build_anchor_projector(
    spec: SurrogateDatasetCreate,
    columns: Sequence[str],
    feature_set: str,
    target_mode: str,
    *,
    sigma: float = 0.52,
) -> AnchorBoundaryProjector | None:
    if target_mode != ANCHORED or not spec.variables:
        return None
    col_idx = {c: i for i, c in enumerate(columns)}
    if any(v.name not in col_idx for v in spec.variables):
        return None
    anc_p = base_parameters(spec)
    var_indices = tuple(col_idx[v.name] for v in spec.variables)
    anchor_values = tuple(float(anc_p[v.name]) for v in spec.variables)
    var_spans = tuple(float(v.upper - v.lower) for v in spec.variables)
    has_derived = feature_set in DERIVED_FEATURE_SETS and all(c in col_idx for c in DERIVED_FEATURES)
    if not has_derived:
        return AnchorBoundaryProjector(
            var_indices=var_indices,
            anchor_values=anchor_values,
            var_spans=var_spans,
            sigma=sigma,
            has_derived=False,
        )
    anc_q = material_quantities(anchor_material(spec))
    assumptions = spec.environment_assumptions
    return AnchorBoundaryProjector(
        var_indices=var_indices,
        anchor_values=anchor_values,
        var_spans=var_spans,
        sigma=sigma,
        has_derived=True,
        ghi_idx=col_idx["ghi_mean_w_m2"],
        dni_idx=col_idx["dni_mean_w_m2"],
        dhi_idx=col_idx["dhi_mean_w_m2"],
        air_idx=col_idx["air_temperature_mean_c"],
        sky_idx=col_idx["sky_temperature_mean_c"],
        surround_idx=col_idx["surround_temperature_mean_c"],
        inc_idx=col_idx["incident_solar_mean_w_m2"],
        abs_idx=col_idx["absorbed_solar_proxy_w_m2"],
        sky_ex_idx=col_idx["sky_exchange_proxy_w_m2"],
        gnd_ex_idx=col_idx["ground_exchange_proxy_w_m2"],
        area_ratio=float(effective_radiation_area_ratio(spec.person.position)),
        sky_view_factor=float(assumptions.sky_view_factor),
        ground_albedo=float(assumptions.ground_albedo),
        q_solar_absorptance=float(anc_q["q_solar_absorptance"]),
        q_projected_area_factor=float(anc_q["q_projected_area_factor"]),
        q_emissivity_sky=float(anc_q["q_emissivity_sky"]),
        q_emissivity_ground=float(anc_q["q_emissivity_ground"]),
    )


def _mlp_member_predict_unscaled(
    member: MLPRegressor,
    scaled_x: np.ndarray,
    target_scaler: StandardScaler,
) -> np.ndarray:
    """Direct NumPy BLAS forward pass matching sklearn MLPRegressor + StandardScaler."""
    scale = (
        float(target_scaler.scale_[0])
        if getattr(target_scaler, "scale_", None) is not None
        else 1.0
    )
    mean = (
        float(target_scaler.mean_[0])
        if getattr(target_scaler, "mean_", None) is not None
        else 0.0
    )
    act = getattr(member, "activation", None)
    out_act = getattr(member, "out_activation_", "identity")
    if (
        hasattr(member, "coefs_")
        and hasattr(member, "intercepts_")
        and out_act == "identity"
        and act in {"relu", "tanh", "logistic", "identity"}
    ):
        h = np.asarray(scaled_x, dtype=float)
        for w, b in zip(member.coefs_[:-1], member.intercepts_[:-1]):
            h = h @ w + b
            if act == "relu":
                np.maximum(h, 0.0, out=h)
            elif act == "tanh":
                np.tanh(h, out=h)
            elif act == "logistic":
                h = 1.0 / (1.0 + np.exp(-h))
        raw = (h @ member.coefs_[-1] + member.intercepts_[-1]).ravel()
        return raw * scale + mean
    return target_scaler.inverse_transform(member.predict(scaled_x).reshape(-1, 1)).ravel()


def _deduplicate_anchor_rows(
    anchor_x: np.ndarray,
) -> tuple[np.ndarray, np.ndarray | None, bool]:
    """Deduplicate identical day-context anchor rows before scaling and MLP evaluation."""
    n = len(anchor_x)
    if n <= 1 or not bool(np.isfinite(anchor_x).all()):
        return anchor_x, None, False
    if np.array_equal(anchor_x[0], anchor_x[-1]) and bool((anchor_x == anchor_x[0]).all()):
        return anchor_x[:1], None, True
    if n >= 16:
        unique_ax, inverse_idx = np.unique(
            np.ascontiguousarray(anchor_x),
            axis=0,
            return_inverse=True,
        )
        if len(unique_ax) < n:
            return unique_ax, inverse_idx, False
    return anchor_x, None, False


def preproject_anchor_features(
    proj: AnchorBoundaryProjector,
    features: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray | None, bool]:
    """Project and deduplicate anchor features once across targets sharing ``proj``."""
    anchor_x, weights = proj.project(features)
    unique_ax, inv_idx, single_row = _deduplicate_anchor_rows(anchor_x)
    return unique_ax, weights, inv_idx, single_row


@dataclass
class MlpEnsembleEstimator:
    """Small neural network bootstrap ensemble with Gaussian spread + conformal margin (ADR 0025)."""

    feature_scaler: StandardScaler
    target_scaler: StandardScaler
    members: list[MLPRegressor]
    lower_z: float
    upper_z: float
    margin: float = 0.0
    anchor_projector: AnchorBoundaryProjector | None = None

    def raw_bounds(
        self,
        features: np.ndarray,
        *,
        _preprojected: tuple[np.ndarray, np.ndarray, np.ndarray | None, bool] | None = None,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        scaled_x = self.feature_scaler.transform(features)
        proj = getattr(self, "anchor_projector", None)
        if proj is not None:
            if _preprojected is not None:
                unique_ax, weights, inv_idx, single_row = _preprojected
            else:
                unique_ax, weights, inv_idx, single_row = preproject_anchor_features(proj, features)
            scaled_ax = self.feature_scaler.transform(unique_ax)
            preds_list: list[np.ndarray] = []
            for member in self.members:
                px = _mlp_member_predict_unscaled(member, scaled_x, self.target_scaler)
                pa_u = _mlp_member_predict_unscaled(member, scaled_ax, self.target_scaler)
                if single_row:
                    preds_list.append(px - weights * float(pa_u[0]))
                elif inv_idx is not None:
                    preds_list.append(px - weights * pa_u[inv_idx])
                else:
                    preds_list.append(px - weights * pa_u)
            member_predictions = np.vstack(preds_list)
        else:
            member_predictions = np.vstack([
                _mlp_member_predict_unscaled(member, scaled_x, self.target_scaler)
                for member in self.members
            ])
        point = np.mean(member_predictions, axis=0)
        if len(self.members) > 1:
            spread = np.std(member_predictions, axis=0, ddof=1)
        else:
            spread = np.zeros_like(point)
        raw_lower = point + self.lower_z * spread
        raw_upper = point + self.upper_z * spread
        return point, raw_lower, raw_upper

    def predict(
        self,
        features: np.ndarray,
        *,
        _preprojected: tuple[np.ndarray, np.ndarray, np.ndarray | None, bool] | None = None,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        point, raw_lower, raw_upper = self.raw_bounds(features, _preprojected=_preprojected)
        lower = np.minimum(raw_lower - self.margin, point)
        upper = np.maximum(raw_upper + self.margin, point)
        return point, lower, upper


SurrogateTargetEstimator = TargetEstimator | MlpEnsembleEstimator


def _regressor(training: SurrogateTrainingCreate, quantile: float | None = None) -> HistGradientBoostingRegressor:
    params: dict = dict(
        max_iter=training.max_iter, learning_rate=training.learning_rate,
        max_leaf_nodes=training.max_leaf_nodes, min_samples_leaf=training.min_samples_leaf,
        l2_regularization=training.l2_regularization, early_stopping=False,
        random_state=training.random_seed,
    )
    if quantile is not None:
        params.update(loss="quantile", quantile=quantile)
    elif training.point_loss != "squared_error":
        params.update(loss=training.point_loss)
    return HistGradientBoostingRegressor(**params)


def _fit_mlp_ensemble_core(
    features: np.ndarray,
    target: np.ndarray,
    training: SurrogateTrainingCreate,
    anchor_projector: AnchorBoundaryProjector | None = None,
) -> MlpEnsembleEstimator:
    feature_scaler = StandardScaler().fit(features)
    target_scaler = StandardScaler().fit(target.reshape(-1, 1))
    scaled_x = feature_scaler.transform(features)
    scaled_y = target_scaler.transform(target.reshape(-1, 1)).ravel()

    n_rows = len(features)
    solver = "lbfgs" if n_rows <= LBFGS_MAX_ROWS else "adam"
    large_adam = solver == "adam" and n_rows >= 20_000
    alpha = (
        max(float(training.l2_regularization), 1e-5)
        if large_adam
        else max(float(training.l2_regularization), 1e-2)
    )
    hidden = tuple(int(w) for w in training.mlp_hidden_layers)
    max_iter = min(int(training.max_iter), 400)
    lr_init = min(float(training.learning_rate), 0.01)
    tol = 1e-6 if large_adam else 1e-4

    rng = np.random.default_rng(training.random_seed)
    subsample_size = max(4, int(round(0.8 * n_rows)))
    members: list[MLPRegressor] = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        for idx in range(training.mlp_ensemble_size):
            if idx == 0 or n_rows < 6 or large_adam:
                sample_idx = np.arange(n_rows)
            else:
                sample_idx = rng.choice(n_rows, size=subsample_size, replace=True)
            member_seed = int((training.random_seed * 1009 + idx * 997) % (2**31 - 1))
            use_early_stopping = solver == "adam" and len(sample_idx) >= 200
            adam_batch = (
                512
                if large_adam
                else min(1024, max(200, len(sample_idx) // 6))
            )
            no_change = 20 if (large_adam and use_early_stopping) else (15 if use_early_stopping else 10)
            mlp = MLPRegressor(
                hidden_layer_sizes=hidden,
                activation="relu",
                solver=solver,
                alpha=alpha,
                batch_size=adam_batch if solver == "adam" else "auto",
                learning_rate_init=lr_init,
                max_iter=max_iter,
                tol=tol,
                early_stopping=use_early_stopping,
                n_iter_no_change=no_change,
                random_state=member_seed,
            )
            mlp.fit(scaled_x[sample_idx], scaled_y[sample_idx])
            members.append(mlp)

    return MlpEnsembleEstimator(
        feature_scaler=feature_scaler,
        target_scaler=target_scaler,
        members=members,
        lower_z=float(norm.ppf(training.lower_quantile)),
        upper_z=float(norm.ppf(training.upper_quantile)),
        margin=0.0,
        anchor_projector=anchor_projector,
    )


def conformal_margin(y: np.ndarray, lower: np.ndarray, upper: np.ndarray, alpha: float) -> float:
    """Split-conformal quantile/ensemble regression (Romano et al., 2019)."""
    scores = np.maximum(lower - y, y - upper)
    n = len(scores)
    level = min(1.0, np.ceil((n + 1) * (1.0 - alpha)) / n)
    return float(np.quantile(scores, level, method="higher"))


def _groups(frame: pd.DataFrame, split: str) -> np.ndarray:
    if split == "grouped_kfold":
        return day_keys(frame)
    if split == "leave_one_city":
        return frame["city_id"].astype(str).to_numpy()
    if split == "leave_one_season":
        return np.asarray([season_label(int(m), float(lat))
                           for m, lat in zip(frame["month"], frame["latitude"])])
    if split == "leave_one_year":
        return sample_year_labels(frame)
    raise ValueError(f"unknown split {split}")


def sample_year_labels(frame: pd.DataFrame) -> np.ndarray:
    return frame["sample_date"].astype(str).str.slice(0, 4).to_numpy()


def training_years_of(frame: pd.DataFrame) -> list[int]:
    return sorted({int(year) for year in sample_year_labels(frame)})


def effective_validation_splits(frame: pd.DataFrame, requested: Sequence[str]) -> list[str]:
    """leave-one-year needs at least two weather years; single-year data skip it."""
    multi_year = len(set(sample_year_labels(frame))) >= 2
    return [split for split in requested if split != "leave_one_year" or multi_year]


def calibration_groups(frame: pd.DataFrame) -> np.ndarray:
    cities = frame["city_id"].astype(str).to_numpy()
    if len(np.unique(cities)) >= MIN_CALIBRATION_GROUPS:
        return cities
    return _groups(frame, "grouped_kfold")


def fit_target(
    features: np.ndarray,
    target: np.ndarray,
    training: SurrogateTrainingCreate,
    groups: np.ndarray | None = None,
    anchor_projector: AnchorBoundaryProjector | None = None,
) -> SurrogateTargetEstimator:
    if training.regressor_type == "mlp_ensemble":
        margin = 0.0
        n_groups = 0 if groups is None else len(np.unique(groups))
        if groups is not None and n_groups >= MIN_CALIBRATION_GROUPS:
            if n_groups <= 5:
                oof_lower = np.empty(len(target), dtype=float)
                oof_upper = np.empty(len(target), dtype=float)
                for fit_index, cal_index in GroupKFold(n_splits=n_groups).split(features, groups=groups):
                    cal_ensemble = _fit_mlp_ensemble_core(
                        features[fit_index],
                        target[fit_index],
                        training,
                        anchor_projector=anchor_projector,
                    )
                    _, raw_l, raw_u = cal_ensemble.raw_bounds(features[cal_index])
                    oof_lower[cal_index] = raw_l
                    oof_upper[cal_index] = raw_u
                margin = conformal_margin(
                    target,
                    oof_lower,
                    oof_upper,
                    alpha=1.0 - training.nominal_coverage,
                )
            else:
                splitter = GroupShuffleSplit(
                    n_splits=1,
                    test_size=CALIBRATION_FRACTION,
                    random_state=training.random_seed,
                )
                fit_index, calibration_index = next(splitter.split(features, groups=groups))
                cal_ensemble = _fit_mlp_ensemble_core(
                    features[fit_index],
                    target[fit_index],
                    training,
                    anchor_projector=anchor_projector,
                )
                _, raw_lower, raw_upper = cal_ensemble.raw_bounds(features[calibration_index])
                margin = conformal_margin(
                    target[calibration_index],
                    raw_lower,
                    raw_upper,
                    alpha=1.0 - training.nominal_coverage,
                )
        final_ensemble = _fit_mlp_ensemble_core(
            features,
            target,
            training,
            anchor_projector=anchor_projector,
        )
        final_ensemble.margin = margin
        return final_ensemble

    margin = 0.0
    if groups is not None and len(np.unique(groups)) >= MIN_CALIBRATION_GROUPS:
        splitter = GroupShuffleSplit(n_splits=1, test_size=CALIBRATION_FRACTION,
                                     random_state=training.random_seed)
        fit_index, calibration_index = next(splitter.split(features, groups=groups))
        lower = _regressor(training, training.lower_quantile).fit(features[fit_index], target[fit_index])
        upper = _regressor(training, training.upper_quantile).fit(features[fit_index], target[fit_index])
        margin = conformal_margin(
            target[calibration_index],
            lower.predict(features[calibration_index]),
            upper.predict(features[calibration_index]),
            alpha=1.0 - training.nominal_coverage,
        )
    return TargetEstimator(
        point=_regressor(training).fit(features, target),
        lower=_regressor(training, training.lower_quantile).fit(features, target),
        upper=_regressor(training, training.upper_quantile).fit(features, target),
        margin=margin,
    )


def _training_n_jobs() -> int:
    raw = os.environ.get("SURROGATE_TRAINING_N_JOBS", "1").strip()
    try:
        return max(1, int(raw))
    except ValueError:
        return 1


def _fit_predict_fold(
    features_train: np.ndarray,
    residual_train: np.ndarray,
    features_test: np.ndarray,
    training: SurrogateTrainingCreate,
    fold_groups: np.ndarray,
    anchor_projector: AnchorBoundaryProjector | None = None,
) -> np.ndarray:
    estimator = fit_target(
        features_train,
        residual_train,
        training,
        fold_groups,
        anchor_projector=anchor_projector,
    )
    return np.vstack(estimator.predict(features_test))


def _folds(
    groups: np.ndarray,
    split: str,
    training: SurrogateTrainingCreate | None = None,
) -> list[tuple[np.ndarray, np.ndarray]]:
    distinct = len(np.unique(groups))
    if distinct < 2:
        return []
    if split == "grouped_kfold":
        splitter = GroupKFold(n_splits=min(GROUPED_FOLDS, distinct))
    elif split == "leave_one_city" and training is not None and training.city_holdout_folds is not None:
        splitter = GroupKFold(n_splits=min(int(training.city_holdout_folds), distinct))
    else:
        splitter = LeaveOneGroupOut()
    return list(splitter.split(groups, groups=groups))


def target_metrics(target: str, y: np.ndarray, point: np.ndarray,
                   lower: np.ndarray, upper: np.ndarray) -> TargetMetrics:
    return TargetMetrics(
        target=target,
        count=int(len(y)),
        mae=round(float(mean_absolute_error(y, point)), 6),
        rmse=round(float(np.sqrt(mean_squared_error(y, point))), 6),
        r2=round(float(r2_score(y, point)), 6) if np.ptp(y) > 0 else None,
        interval_coverage=round(float(np.mean((y >= lower) & (y <= upper))), 6),
        mean_interval_width=round(float(np.mean(upper - lower)), 6),
    )


def ranking_metrics(target: str, days: np.ndarray, y: np.ndarray, point: np.ndarray) -> RankingMetrics | None:
    """Spearman and top-1 regret of the material ordering within each sample day.

    Days with fewer than MIN_RANKING_MATERIALS rows or without spread in the true
    metric carry no ranking information and are skipped.
    """
    if len(y) == 0:
        return None
    maximize = target_maximized(target)
    table = pd.DataFrame({"day": days, "y": y, "p": point})
    rhos: list[float] = []
    regrets: list[float] = []
    for _, group in table.groupby("day", sort=False):
        truth = group["y"].to_numpy(dtype=float)
        guess = group["p"].to_numpy(dtype=float)
        if len(truth) < MIN_RANKING_MATERIALS or np.ptp(truth) <= 0:
            continue
        rho = 0.0 if np.ptp(guess) <= 0 else float(spearmanr(truth, guess).statistic)
        rhos.append(0.0 if np.isnan(rho) else rho)
        pick = int(np.argmax(guess) if maximize else np.argmin(guess))
        best = truth.max() if maximize else truth.min()
        regrets.append(abs(float(best - truth[pick])))
    if not rhos:
        return None
    return RankingMetrics(
        target=target, day_count=len(rhos),
        median_spearman=round(float(np.median(rhos)), 4),
        mean_top1_regret=round(float(np.mean(regrets)), 6),
        p90_top1_regret=round(float(np.quantile(regrets, 0.9)), 6),
    )


def fold_domain_mask(train: pd.DataFrame, test: pd.DataFrame, columns: list[str], quantile: float) -> np.ndarray:
    """Rows of ``test`` the surrogate would serve if only ``train`` had been seen."""
    ranges: dict[str, tuple[float, float]] = {}
    for column in columns:
        if column in train.columns:
            values = train[column].dropna()
            if len(values):
                ranges[column] = (float(values.min()), float(values.max()))
    mask = box_mask(test, ranges)
    domain = fit_context_domain(day_table(train, columns), columns, quantile=quantile)
    if domain is not None:
        mask &= domain.row_mask(test)
    return mask


def _cross_validate_with_oof(
    frame: pd.DataFrame,
    features: np.ndarray,
    targets: list[str],
    training: SurrogateTrainingCreate,
    split: str,
    offsets: dict[str, np.ndarray] | None = None,
    domain_columns: list[str] | None = None,
    anchor_projector: AnchorBoundaryProjector | None = None,
) -> tuple[SplitReport, dict[str, np.ndarray], np.ndarray] | None:
    """Metrics on the absolute metric (anchor added back); returns out-of-fold triples for aggregate calibration."""
    groups = _groups(frame, split)
    folds = _folds(groups, split, training)
    if not folds:
        return None

    offsets = offsets or {t: np.zeros(len(frame)) for t in targets}
    observed = {t: frame[t].to_numpy(dtype=float) for t in targets}
    residuals = {t: observed[t] - offsets[t] for t in targets}
    out_of_fold = {t: np.full((3, len(frame)), np.nan) for t in targets}
    check_domain = split in ACCEPTANCE_SPLITS and bool(domain_columns)
    in_domain = np.ones(len(frame), dtype=bool)
    fold_groups_list = [calibration_groups(frame.iloc[tr]) for tr, _ in folds]
    n_jobs = _training_n_jobs()

    if n_jobs > 1 and len(folds) * len(targets) > 1:
        tasks = [(fold_idx, t) for fold_idx in range(len(folds)) for t in targets]
        with joblib.parallel_config(backend="loky", n_jobs=n_jobs, inner_max_num_threads=1):
            preds = joblib.Parallel()(
                joblib.delayed(_fit_predict_fold)(
                    features[folds[fold_idx][0]],
                    residuals[t][folds[fold_idx][0]],
                    features[folds[fold_idx][1]],
                    training,
                    fold_groups_list[fold_idx],
                    anchor_projector,
                )
                for fold_idx, t in tasks
            )
        for (fold_idx, t), pred in zip(tasks, preds, strict=True):
            _, test_index = folds[fold_idx]
            out_of_fold[t][:, test_index] = pred + offsets[t][test_index]
        if check_domain:
            for train_index, test_index in folds:
                in_domain[test_index] = fold_domain_mask(
                    frame.iloc[train_index], frame.iloc[test_index], domain_columns, training.domain_quantile
                )
    else:
        for fold_idx, (train_index, test_index) in enumerate(folds):
            fold_groups = fold_groups_list[fold_idx]
            for t in targets:
                pred = _fit_predict_fold(
                    features[train_index],
                    residuals[t][train_index],
                    features[test_index],
                    training,
                    fold_groups,
                    anchor_projector,
                )
                out_of_fold[t][:, test_index] = pred + offsets[t][test_index]
            if check_domain:
                in_domain[test_index] = fold_domain_mask(
                    frame.iloc[train_index], frame.iloc[test_index], domain_columns, training.domain_quantile
                )

    group_mae = {
        str(group): {
            t: round(float(np.mean(np.abs(observed[t][groups == group] - out_of_fold[t][0][groups == group]))), 6)
            for t in targets
        }
        for group in np.unique(groups)
    }
    report = dict(
        split=split, fold_count=len(folds),
        metrics=[target_metrics(t, observed[t], *out_of_fold[t]) for t in targets],
        group_mae=group_mae,
    )
    if check_domain:
        report["in_domain_share"] = round(float(in_domain.mean()), 6)
        report["group_in_domain_share"] = {
            str(g): round(float(in_domain[groups == g].mean()), 6) for g in np.unique(groups)
        }
        if in_domain.any():
            report["in_domain_metrics"] = [
                target_metrics(t, observed[t][in_domain], *(a[in_domain] for a in out_of_fold[t]))
                for t in targets
            ]
    basis_mask = (
        in_domain
        if (split in ACCEPTANCE_SPLITS and training.acceptance_basis == "in_domain")
        else np.ones(len(frame), dtype=bool)
    )
    if split in ACCEPTANCE_SPLITS:
        keys = day_keys(frame)[basis_mask]
        points = {t: out_of_fold[t][0] for t in targets}
        report["ranking"] = [
            r for t in targets
            if (r := ranking_metrics(t, keys, observed[t][basis_mask], points[t][basis_mask])) is not None
        ]
        report["aggregate"] = aggregate_metrics(frame, targets, observed, points, basis_mask, training)
        report["error_breakdown"] = error_breakdown(frame, targets, observed, points, basis_mask)
    return SplitReport(**report), out_of_fold, basis_mask


def cross_validate(frame: pd.DataFrame, features: np.ndarray, targets: list[str],
                   training: SurrogateTrainingCreate, split: str,
                   offsets: dict[str, np.ndarray] | None = None,
                   domain_columns: list[str] | None = None) -> SplitReport | None:
    """Metrics on the absolute metric (anchor added back); domain-aware for acceptance splits."""
    result = _cross_validate_with_oof(
        frame, features, targets, training, split, offsets, domain_columns
    )
    return None if result is None else result[0]


def _mae_threshold(training: SurrogateTrainingCreate, target: str) -> float:
    return training.mae_thresholds.get(target, DEFAULT_MAE_THRESHOLDS[target])


def acceptance_checks(splits: list[SplitReport], training: SurrogateTrainingCreate) -> list[AcceptanceCheck]:
    """Prediction and ranking checks per acceptance split and target (ADR 0016).

    MAE thresholds are unchanged. With basis "in_domain" they are judged on the rows the
    surrogate would serve, and the share of such rows is gated separately.
    """
    checks: list[AcceptanceCheck] = []
    for report in splits:
        if report.split not in ACCEPTANCE_SPLITS:
            continue
        domain_basis = training.acceptance_basis == "in_domain" and report.in_domain_share is not None
        basis = "in_domain" if domain_basis else "all"
        share = report.in_domain_share if domain_basis else 1.0
        share_ok = share >= training.minimum_in_domain_share
        metrics = {m.target: m for m in (report.in_domain_metrics if domain_basis else report.metrics)}
        ranking = {r.target: r for r in report.ranking}
        aggregate = {a.target: a for a in report.aggregate}

        for target in training.targets:
            threshold = _mae_threshold(training, target)
            metric = metrics.get(target)
            coverage_ok = metric is not None and metric.interval_coverage >= training.minimum_interval_coverage
            common = dict(
                split=report.split, target=target, basis=basis,
                in_domain_share=share, minimum_in_domain_share=training.minimum_in_domain_share,
                interval_coverage=None if metric is None else metric.interval_coverage,
                minimum_coverage=training.minimum_interval_coverage,
            )
            checks.append(AcceptanceCheck(
                use="prediction", mae=None if metric is None else metric.mae, mae_threshold=threshold,
                passed=bool(share_ok and coverage_ok and metric.mae <= threshold), **common,
            ))

            rank = ranking.get(target)
            regret_threshold = training.regret_factor * threshold
            if rank is None:  # no day with within-day spread: nothing to rank
                rank_ok = True
            else:
                rank_ok = (rank.mean_top1_regret <= regret_threshold
                           and rank.median_spearman >= training.minimum_rank_spearman)
            checks.append(AcceptanceCheck(
                use="ranking",
                median_spearman=None if rank is None else rank.median_spearman,
                minimum_spearman=training.minimum_rank_spearman,
                mean_top1_regret=None if rank is None else rank.mean_top1_regret,
                regret_threshold=regret_threshold,
                passed=bool(share_ok and coverage_ok and rank_ok), **common,
            ))
            agg = aggregate.get(target)
            aggregate_threshold = training.aggregate_mae_factor * threshold
            aggregate_ok = (agg is not None and agg.unit_count >= MIN_AGGREGATE_UNITS
                            and agg.mae <= aggregate_threshold)
            checks.append(AcceptanceCheck(
                use="aggregate",
                mae=None if agg is None else agg.mae,
                mae_threshold=aggregate_threshold,
                unit_count=None if agg is None else agg.unit_count,
                minimum_unit_count=MIN_AGGREGATE_UNITS,
                passed=bool(share_ok and coverage_ok and aggregate_ok),
                **common,
            ))
    return checks


def accepted_uses(checks: list[AcceptanceCheck]) -> list[str]:
    uses = []
    for use in MODEL_USES:
        relevant = [c for c in checks if c.use == use]
        if relevant and all(c.passed for c in relevant):
            uses.append(use)
    return uses


def feature_ranges(
    frame: pd.DataFrame,
    spec: SurrogateDatasetCreate,
    target_mode: str = "absolute",
    feature_set: str = "base",
    targets: Sequence[str] = (),
) -> dict[str, tuple[float, float]]:
    ranges: dict[str, tuple[float, float]] = {}
    assumptions = getattr(spec, "environment_assumptions", None)
    for column in context_columns(target_mode, feature_set, assumptions, targets):
        if column in frame.columns:
            values = frame[column].dropna()
            if len(values):
                ranges[column] = (float(values.min()), float(values.max()))
    for variable in spec.variables:
        ranges[variable.name] = (float(variable.lower), float(variable.upper))
    return ranges


@dataclass
class TrainingOutcome:
    report: ValidationReport
    estimators: dict[str, SurrogateTargetEstimator]
    feature_columns: list[str]
    feature_ranges: dict[str, tuple[float, float]]
    target_mode: str = "absolute"
    context_domain: ContextDomain | None = None
    material_domain: ContextDomain | None = None
    aggregate_margins: dict[str, float] = field(default_factory=dict)


def prepare_frame(frame: pd.DataFrame, spec: SurrogateDatasetCreate,
                  training: SurrogateTrainingCreate) -> pd.DataFrame:
    missing = set(feature_columns_for(spec) + list(training.targets)) - set(frame.columns)
    if missing:
        raise ValueError(f"dataset is missing columns: {sorted(missing)}")
    frame = frame.dropna(subset=list(training.targets)).reset_index(drop=True)
    if training.max_rows is not None and len(frame) > training.max_rows:
        frame = frame.sample(n=training.max_rows, random_state=training.random_seed).reset_index(drop=True)
    if frame.empty:
        raise ValueError("dataset has no labelled rows")
    return frame


def train_and_validate(frame: pd.DataFrame, spec: SurrogateDatasetCreate,
                       training: SurrogateTrainingCreate, *,
                       anchors: pd.DataFrame | None = None,
                       physics_seconds_per_simulation: float | None = None) -> TrainingOutcome:
    started = perf_counter()
    targets = list(training.targets)
    if training.target_mode == ANCHORED:
        frame = attach_anchors(frame, anchors, anchor_columns_for(training.feature_set, targets))
    frame = add_feature_set(prepare_frame(frame, spec, training), spec, training.feature_set)
    columns = feature_columns_for(spec, training.feature_set, training.target_mode, targets)
    domain_columns = [
        c
        for c in context_columns(
            training.target_mode,
            training.feature_set,
            getattr(spec, "environment_assumptions", None),
            targets,
        )
        if c in frame.columns
    ]
    features = frame[columns].to_numpy(dtype=float)
    offsets = target_offsets(frame, targets, training.target_mode)
    anchor_projector = (
        build_anchor_projector(spec, columns, training.feature_set, training.target_mode)
        if (training.regressor_type == "mlp_ensemble" and len(frame) >= 20_000)
        else None
    )

    splits: list[SplitReport] = []
    oof_by_split: dict[str, tuple[dict[str, np.ndarray], np.ndarray]] = {}
    for split in effective_validation_splits(frame, training.validation_splits):
        cv_res = _cross_validate_with_oof(
            frame,
            features,
            targets,
            training,
            split,
            offsets,
            domain_columns,
            anchor_projector=anchor_projector,
        )
        if cv_res is not None:
            split_report, oof_triples, basis_mask = cv_res
            splits.append(split_report)
            oof_by_split[split] = (oof_triples, basis_mask)

    agg_calibrations: list[AggregateIntervalCalibration] = []
    agg_margins: dict[str, float] = {}
    if training.calibrate_aggregate_intervals and oof_by_split:
        cal_split = next(
            (s for s in PREFERRED_CALIBRATION_SPLITS if s in oof_by_split),
            next(iter(oof_by_split)),
        )
        cal_oof, cal_mask = oof_by_split[cal_split]
        observed = {t: frame[t].to_numpy(dtype=float) for t in targets}
        agg_calibrations, agg_margins = calibrate_aggregate_intervals_oof(
            frame,
            targets,
            observed,
            cal_oof,
            cal_mask,
            training,
            calibration_split=cal_split,
            nominal_coverage=training.nominal_coverage,
        )

    groups = calibration_groups(frame)
    n_jobs = _training_n_jobs()
    if n_jobs > 1 and len(targets) > 1:
        with joblib.parallel_config(backend="loky", n_jobs=min(n_jobs, len(targets)), inner_max_num_threads=1):
            fitted = joblib.Parallel()(
                joblib.delayed(fit_target)(
                    features,
                    frame[t].to_numpy(dtype=float) - offsets[t],
                    training,
                    groups,
                    anchor_projector,
                )
                for t in targets
            )
        estimators = dict(zip(targets, fitted, strict=True))
    else:
        estimators = {
            t: fit_target(
                features,
                frame[t].to_numpy(dtype=float) - offsets[t],
                training,
                groups,
                anchor_projector=anchor_projector,
            )
            for t in targets
        }

    per_row = measure_surrogate_microseconds_per_row(
        estimators,
        features,
        max_rows=TIMING_ROWS,
    )

    context_domain = fit_context_domain(day_table(frame, domain_columns), domain_columns,
                                        quantile=training.domain_quantile)
    material_domain = fit_material_domain(frame, list(spec.variable_names))
    checks = acceptance_checks(splits, training)
    uses = accepted_uses(checks)
    report = ValidationReport(
        row_count=len(frame),
        feature_columns=columns,
        targets=targets,
        training_cities=sorted(frame["city_id"].astype(str).unique().tolist()),
        splits=splits,
        acceptance=checks,
        passed="prediction" in uses,
        nominal_interval_coverage=round(training.nominal_coverage, 6),
        training_seconds=round(perf_counter() - started, 3),
        prediction_microseconds_per_row=round(per_row, 3),
        physics_seconds_per_simulation=physics_seconds_per_simulation,
        sklearn_version=sklearn.__version__,
        feature_set=training.feature_set,
        conformal_margins={t: round(e.margin, 6) for t, e in estimators.items()},
        target_mode=training.target_mode,
        regressor_type=training.regressor_type,
        accepted_uses=uses,
        acceptance_basis=training.acceptance_basis,
        context_domain_columns=[] if context_domain is None else context_domain.columns,
        context_domain_threshold=None if context_domain is None else round(context_domain.threshold, 6),
        material_domain_columns=[] if material_domain is None else material_domain.columns,
        material_domain_threshold=None if material_domain is None else round(material_domain.threshold, 6),
        training_years=training_years_of(frame),
        temporal_validation=any(s.split == "leave_one_year" for s in splits),
        aggregate_interval_calibrations=agg_calibrations,
    )
    return TrainingOutcome(
        report,
        estimators,
        columns,
        feature_ranges(frame, spec, training.target_mode, training.feature_set, targets),
        training.target_mode,
        context_domain,
        material_domain,
        agg_margins,
    )


def evaluate_estimators(estimators: dict[str, SurrogateTargetEstimator], columns: list[str],
                        frame: pd.DataFrame, target_mode: str = "absolute") -> list[TargetMetrics]:
    features = frame[columns].to_numpy(dtype=float)
    results = []
    for target, estimator in estimators.items():
        mask = frame[target].notna().to_numpy()
        offset = target_offsets(frame, [target], target_mode)[target][mask]
        point, lower, upper = estimator.predict(features[mask])
        results.append(target_metrics(target, frame[target].to_numpy(dtype=float)[mask],
                                      point + offset, lower + offset, upper + offset))
    return results


def build_bundle(outcome: TrainingOutcome, *, spec: SurrogateDatasetCreate,
                 training: SurrogateTrainingCreate, model_id: str, dataset_id: str | None) -> dict:
    return {
        "format": CURRENT_BUNDLE_FORMAT,
        "model_id": model_id,
        "dataset_id": dataset_id,
        "spec": spec.model_dump(mode="json"),
        "training": training.model_dump(mode="json"),
        "feature_set": training.feature_set,
        "regressor_type": training.regressor_type,
        "anchor_state": training.feature_set == REGIME_FEATURE_SET,
        "target_mode": outcome.target_mode,
        "targets": list(outcome.estimators),
        "estimators": outcome.estimators,
        "feature_columns": outcome.feature_columns,
        "feature_ranges": outcome.feature_ranges,
        "context_domain": None if outcome.context_domain is None else outcome.context_domain.to_dict(),
        "material_domain": None if outcome.material_domain is None else outcome.material_domain.to_dict(),
        "accepted_uses": list(outcome.report.accepted_uses),
        "aggregate_margins": dict(outcome.aggregate_margins),
        "training_cities": outcome.report.training_cities,
        "training_years": list(outcome.report.training_years),
        "context_sha256": context_sha256(spec),
        "model_version": MODEL_VERSION,
        "parameter_fingerprint": current_fingerprint(spec),
        "sklearn_version": sklearn.__version__,
    }

```

### File: `backend/app/services/thermal_comfort.py`
```python
"""Post-processed transient thermal comfort and cumulative exceedance metrics (Stage 24, ADR 0024).

Computes ASHRAE Standard 55 / Gagge et al. (1986) Standard Effective Temperature
(SET*), physiological Thermal Sensation (TSENS), Thermal Discomfort (DISC), and
piecewise-exact running cumulative excess degree-hours at every output point
without modifying the ODE trajectory or MODEL_PARAMETERS.
"""

from __future__ import annotations

import math
from scipy.optimize import brentq

from app.schemas.simulation import PersonInput, TimeSeriesPoint
from app.schemas.simulation_comparison import (
    DEFAULT_CORE_THRESHOLD_C,
    DEFAULT_SKIN_THRESHOLD_C,
)
from app.services.optimization.metrics import excess_integral

MET_TO_W_M2 = 58.15
STEFAN_BOLTZMANN = 5.6697e-8
STANDARD_EMISSIVITY = 0.95
STANDARD_RADIATION_AREA_RATIO = 0.72
LEWIS_RATIO_K_PER_KPA = 16.5
STANDARD_PERMEABILITY_INDEX = 0.45
CLO_TO_M2K_W = 0.155
NEUTRAL_SKIN_C = 33.7
NEUTRAL_CORE_C = 36.8
BASAL_WETTEDNESS = 0.06


def _saturated_vapor_pressure_kpa(temperature_c: float) -> float:
    """Antoine saturation vapor pressure in kPa (Gagge 1986 / ASHRAE 55)."""
    clamped = max(-50.0, min(110.0, temperature_c))
    return math.exp(18.6686 - 4030.183 / (clamped + 235.0)) / 7.50062


def _standard_clothing_clo(met: float) -> float:
    """Activity-adapted standard clothing insulation I_cl,s in clo (ASHRAE 55 SET*)."""
    if met <= 1.0:
        return 0.60
    adapted = 1.2529 / (met + 0.7383) - 0.0953
    return max(0.04, min(0.90, adapted))


def _standard_convective_coefficient(met: float) -> float:
    """Standard calm-air convective coefficient h_c,s in W/(m^2 K) (Gagge 1986)."""
    if met <= 0.85:
        return 3.0
    active = 5.66 * ((met - 0.85) ** 0.39)
    return max(3.0, active)


def compute_instantaneous_set_c(
    *,
    skin_temperature_c: float,
    skin_wettedness: float,
    total_skin_heat_loss_w_m2: float,
    met: float,
) -> float:
    """Solve ASHRAE-55 two-node SET* (°C) matching instantaneous total skin heat loss."""
    w = max(0.0, min(1.0, skin_wettedness))
    clo_s = _standard_clothing_clo(met)
    r_cl_s = CLO_TO_M2K_W * clo_s
    f_cl_s = 1.0 + 0.25 * clo_s
    h_c_s = _standard_convective_coefficient(met)
    p_sk_kpa = _saturated_vapor_pressure_kpa(skin_temperature_c)

    # Iterative clothing surface temperature + radiative conductance inside standard enclosure.
    def residual(env_temp_c: float) -> float:
        t_cl = skin_temperature_c - 0.5 * (skin_temperature_c - env_temp_c)
        for _ in range(4):
            mean_k = 0.5 * (t_cl + env_temp_c) + 273.15
            h_r_s = (
                4.0
                * STANDARD_EMISSIVITY
                * STEFAN_BOLTZMANN
                * STANDARD_RADIATION_AREA_RATIO
                * (mean_k**3)
            )
            h_s = h_c_s + h_r_s
            r_a_s = 1.0 / (f_cl_s * h_s)
            t_cl = (r_a_s * skin_temperature_c + r_cl_s * env_temp_c) / (r_cl_s + r_a_s)

        mean_k = 0.5 * (t_cl + env_temp_c) + 273.15
        h_r_s = (
            4.0
            * STANDARD_EMISSIVITY
            * STEFAN_BOLTZMANN
            * STANDARD_RADIATION_AREA_RATIO
            * (mean_k**3)
        )
        h_s = h_c_s + h_r_s
        h_dry_s = 1.0 / (r_cl_s + 1.0 / (f_cl_s * h_s))
        h_evap_s = (LEWIS_RATIO_K_PER_KPA * STANDARD_PERMEABILITY_INDEX) / (
            r_cl_s + 1.0 / (f_cl_s * h_c_s)
        )
        q_dry = h_dry_s * (skin_temperature_c - env_temp_c)
        q_evap = w * h_evap_s * (p_sk_kpa - 0.50 * _saturated_vapor_pressure_kpa(env_temp_c))
        return (q_dry + q_evap) - total_skin_heat_loss_w_m2

    low_c = -40.0
    high_c = 90.0
    f_low = residual(low_c)
    f_high = residual(high_c)
    if f_low <= 0.0:
        return low_c
    if f_high >= 0.0:
        return high_c
    return float(brentq(residual, low_c, high_c, xtol=1e-5, maxiter=60))


def compute_tsens_and_disc(
    *,
    core_temperature_c: float,
    skin_temperature_c: float,
    skin_wettedness: float,
    skin_blood_flow_kg_h_m2: float,
    met: float,
) -> tuple[float, float]:
    """Gagge (1986) / Fobelets & Gagge (1988) TSENS and DISC on [-5.0, +5.0]."""
    m_w_m2 = met * MET_TO_W_M2
    m_bl = max(0.0, skin_blood_flow_kg_h_m2)
    alpha = 0.0417737 + 0.7451832 / (m_bl + 0.585417)
    alpha = max(0.04, min(0.90, alpha))

    t_body = alpha * skin_temperature_c + (1.0 - alpha) * core_temperature_c
    t_body_low = (0.194 / 58.15) * m_w_m2 + 36.301
    t_body_high = (0.347 / 58.15) * m_w_m2 + 36.669

    if t_body < t_body_low:
        tsens = 0.4685 * (t_body - t_body_low)
    else:
        evap_eff = 0.85
        span = max(0.05, t_body_high - t_body_low)
        tsens = 4.7 * evap_eff * (t_body - t_body_low) / span

    tsens = max(-5.0, min(5.0, tsens))

    if t_body <= t_body_low:
        disc = tsens
    else:
        w = max(0.0, min(1.0, skin_wettedness))
        reg_fraction = max(0.0, w - BASAL_WETTEDNESS) / (1.0 - BASAL_WETTEDNESS)
        disc = 4.7 * reg_fraction
        # Blend body-storage discomfort when wettedness saturates under extreme heat.
        if tsens > disc:
            disc = max(disc, 0.5 * (disc + tsens))

    disc = max(-5.0, min(5.0, disc))
    return tsens, disc


def attach_thermal_comfort_series(
    points: list[TimeSeriesPoint],
    person: PersonInput,
    *,
    skin_threshold_c: float = DEFAULT_SKIN_THRESHOLD_C,
    core_threshold_c: float = DEFAULT_CORE_THRESHOLD_C,
) -> list[TimeSeriesPoint]:
    """Populate Stage 24 thermal-comfort and running exceedance fields in place."""
    if not points:
        return points

    minutes = [float(p.minute) for p in points]
    skins = [float(p.skin_temperature_c) for p in points]
    cores = [float(p.core_temperature_c) for p in points]

    running_skin_dh = 0.0
    running_core_dh = 0.0

    for idx, point in enumerate(points):
        if idx > 0:
            seg_t = [minutes[idx - 1], minutes[idx]]
            running_skin_dh += (
                excess_integral(seg_t, [skins[idx - 1], skins[idx]], skin_threshold_c) / 60.0
            )
            running_core_dh += (
                excess_integral(seg_t, [cores[idx - 1], cores[idx]], core_threshold_c) / 60.0
            )

        wettedness = point.skin_wettedness if point.skin_wettedness is not None else BASAL_WETTEDNESS
        blood_flow = point.skin_blood_flow_kg_h_m2 if point.skin_blood_flow_kg_h_m2 is not None else 6.3
        net_sensible_loss = (
            point.convection_w_m2 + point.longwave_radiation_w_m2 - point.absorbed_solar_w_m2
        )
        total_skin_loss = net_sensible_loss + point.evaporation_w_m2

        schedule = person.activity_schedule
        if (
            schedule
            and point.phase_index is not None
            and 0 <= point.phase_index < len(schedule)
        ):
            effective_met = float(schedule[point.phase_index].met)
        else:
            effective_met = person.met

        set_c = compute_instantaneous_set_c(
            skin_temperature_c=point.skin_temperature_c,
            skin_wettedness=wettedness,
            total_skin_heat_loss_w_m2=total_skin_loss,
            met=effective_met,
        )
        tsens, disc = compute_tsens_and_disc(
            core_temperature_c=point.core_temperature_c,
            skin_temperature_c=point.skin_temperature_c,
            skin_wettedness=wettedness,
            skin_blood_flow_kg_h_m2=blood_flow,
            met=effective_met,
        )

        point.set_temperature_c = round(set_c, 4)
        point.thermal_sensation = round(tsens, 4)
        point.thermal_discomfort = round(disc, 4)
        point.cumulative_skin_excess_degree_hours = round(running_skin_dh, 6)
        point.cumulative_core_excess_degree_hours = round(running_core_dh, 6)

    return points

```

### File: `backend/app/services/two_node.py`
```python
"""Two-node transient human thermal model.

Stage 5 changes (ADR 0005, ADR 0006)
------------------------------------
* Solar radiation absorbed by the textile is a source term in the clothing
  surface balance; the share reaching the skin is an outcome of that balance.
  ``MaterialInput.absorbed_solar_to_body_fraction`` is ignored.
* Solar transmitted through the textile is deposited on the skin node.
* Incident shortwave uses the beam/diffuse split when available
  (``services.solar``); ``PersonInput.position`` selects A_r/A_D.

Retained from Stage 3: body-mass heat capacities (ADR 0001), Gagge 1986
controllers (ADR 0002), explicit clothing surface temperature (ADR 0003).
Every numeric constant is bound from ``model_parameters``.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from math import exp, sqrt

import numpy as np
from scipy.integrate import solve_ivp

from app.schemas.activity import ActivityPhase
from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import (
    ActivityPhaseSummary,
    BodyPosition,
    BodyThermalSummary,
    ClothingSummary,
    EnergyDiagnostics,
    EnvironmentInput,
    MaterialInput,
    PersonInput,
    ScenarioResult,
    TimeSeriesPoint,
    WaterBalanceSummary,
    validate_schedule_duration,
)
from app.schemas.weather import WeatherTimeSeries
from app.services.body import BodyHeatCapacities, body_heat_capacities
from app.services.clothing import (
    SEA_LEVEL_PRESSURE_PA,
    ClothingResistances,
    apply_clothing_pumping,
    assumptions_applied,
    maximum_evaporation_w_m2,
    resolve_clothing,
)
from app.services.model_parameters import get_parameter_value as _param
from app.services.solar import solar_load
from app.services.weather_interpolation import WeatherInterpolator
from app.services.longwave import (
    LongwaveOptics,
    RadiantField,
    longwave_notes,
    net_exchange_k4,
    radiant_field,
    resolve_longwave_optics,
    PreparedZone, 
    prepare_longwave_zones, 
    surroundings_fourth_power_k4, 
    zone_notes, 
    zoned_exchange_k4
)

from app.services.psychrometrics import saturation_vapor_pressure_kpa

# Version of the physics engine written into every response. Bump together
# with MODEL_PARAMETER_SET_VERSION whenever results change.
MODEL_VERSION = "0.11.0"  # Stage 13: walking speed in the relative air speed (ADR 0012)

# Bound once at import. The registry is the single source of truth.
SIGMA = _param("stefan_boltzmann_constant")
NATURAL_CONVECTION_MINIMUM = _param("natural_convection_minimum_coefficient")
FORCED_CONVECTION_COEFFICIENT = _param("forced_convection_coefficient")
SKIN_EMISSIVITY = _param("skin_emissivity")
RADIATION_AREA_RATIO_STANDING = _param("effective_radiation_area_ratio_standing")
RADIATION_AREA_RATIO_SITTING = _param("effective_radiation_area_ratio_sitting")
SKIN_MASS_FRACTION = _param("skin_mass_fraction")
CORE_SETPOINT = _param("core_setpoint_temperature")
SKIN_SETPOINT = _param("skin_setpoint_temperature")
SWEATING_GAIN_BODY = _param("sweating_gain_body")
SWEATING_SKIN_SIGNAL_SCALE = _param("sweating_skin_signal_scale")
MAXIMUM_SWEAT_RATE = _param("maximum_sweat_rate")
LATENT_HEAT_PER_GRAM_HOUR = _param("latent_heat_of_sweat")
SKIN_DIFFUSION_FRACTION = _param("skin_diffusion_fraction")
W_MAX_CLOTHED_COEFFICIENT = _param("maximum_wettedness_clothed_coefficient")
W_MAX_CLOTHED_EXPONENT = _param("maximum_wettedness_clothed_exponent")
W_MAX_NUDE_COEFFICIENT = _param("maximum_wettedness_nude_coefficient")
W_MAX_NUDE_EXPONENT = _param("maximum_wettedness_nude_exponent")
SKIN_BLOOD_FLOW_BASAL = _param("skin_blood_flow_basal")
VASODILATION_GAIN = _param("vasodilation_gain")
VASOCONSTRICTION_GAIN = _param("vasoconstriction_gain")
SKIN_BLOOD_FLOW_MINIMUM = _param("skin_blood_flow_minimum")
SKIN_BLOOD_FLOW_MAXIMUM = _param("skin_blood_flow_maximum")
CORE_SKIN_CONDUCTANCE_BASAL = _param("core_skin_conductance_basal")
BLOOD_HEAT_CAPACITY_PER_FLOW = _param("blood_heat_capacity_per_flow")
SHIVERING_COEFFICIENT = _param("shivering_coefficient")
METABOLIC_RATE_PER_MET = _param("metabolic_rate_per_met")
RESPIRATORY_LATENT_COEFFICIENT = _param("respiratory_latent_coefficient")
RESPIRATORY_REFERENCE_PRESSURE = _param("respiratory_reference_vapor_pressure")
RESPIRATORY_SENSIBLE_COEFFICIENT = _param("respiratory_sensible_coefficient")
EXHALED_AIR_TEMPERATURE = _param("exhaled_air_temperature")
FALLBACK_SKY_OFFSET = _param("fallback_sky_temperature_offset")


KELVIN_OFFSET = 273.15
BODY_SETPOINT = (
    SKIN_MASS_FRACTION * SKIN_SETPOINT + (1.0 - SKIN_MASS_FRACTION) * CORE_SETPOINT
)
HYPOBARIC_CONVECTION_EXPONENT = 0.55  # Nishi & Gagge (1977), ASHRAE Fundamentals Ch. 9

# Numerical (not physical) settings.
SOLVER_METHOD = "RK45"
SOLVER_RTOL = 1e-6
SOLVER_ATOL = 1e-8
SOLVER_MAX_STEP_SECONDS = 60.0
SURFACE_TEMPERATURE_TOLERANCE_K = 1e-5
SURFACE_TEMPERATURE_MAX_ITERATIONS = 30
NUDE_RESISTANCE_THRESHOLD_M2K_W = 1e-6
# Gagge's w_max correlations were fitted for v >= 0.1 m/s.
MINIMUM_WIND_FOR_WETTEDNESS_M_S = 0.1

# Stage 32 (ADR 0032): micro-environment assumptions for shaded and indoor activity phases.
# Kept outside model_parameters so parameter_fingerprint of existing jobs stays invariant.
SHADE_SKY_VIEW_FACTOR = 0.2
SHADE_NO_SPLIT_GHI_FRACTION = 0.2
INDOOR_CALM_AIR_SPEED_M_S = 0.1
SCHEDULE_DIAGNOSTIC_INTERVAL_SECONDS = 10.0

EnvironmentAt = Callable[[float], EnvironmentInput]


@dataclass
class HeatFluxes:
    convection: float
    longwave_radiation: float
    longwave_transmitted: float
    evaporation: float
    maximum_evaporation: float
    skin_wettedness: float
    maximum_skin_wettedness: float
    solar_incident: float
    solar_absorbed_by_textile: float
    solar_transmitted: float
    absorbed_solar: float  # solar entering the clothing-body system
    core_to_skin: float
    respiration: float
    metabolism: float
    skin_blood_flow: float
    clothing_surface_temperature_c: float
    radiation_area_ratio: float
    # Stage 10 (selective emitters only)
    longwave_window: float | None = None
    sky_window_emissivity: float | None = None
    # Stage 32 (ADR 0032): regulatory sweat secretion rate [g/(h m^2)]
    regulatory_sweat_rate_g_h_m2: float = 0.0
    # Stage 36 (ADR 0036): respiratory latent heat flux [W/m^2] and transient clothing node storage [W/m^2]
    respiration_latent: float = 0.0
    clothing_storage: float = 0.0

    @property
    def environmental_heat_load_w_m2(self) -> float:
        """Net sensible + solar environmental heat load entering the clothing-body system."""
        return self.absorbed_solar - self.convection - self.longwave_radiation

    @property
    def net_body_gain(self) -> float:
        """Whole-body net heat gain; core_to_skin is internal and cancels."""
        return (
            self.metabolism
            - self.respiration
            + self.absorbed_solar
            - self.convection
            - self.longwave_radiation
            - self.evaporation
        )


def clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(value, upper))


def clothing_heat_capacity_from_fabric(
    areal_density_g_m2: float,
    specific_heat_j_kgk: float,
    area_factor: float = 1.15,
) -> float:
    """Derive lumped clothing heat capacity C_cl [J/(m^2 K) of DuBois area] from fabric gsm, c_p, and f_cl (ADR 0036)."""
    if areal_density_g_m2 < 0.0 or specific_heat_j_kgk < 0.0 or area_factor <= 0.0:
        raise ValueError(
            "Fabric areal density and specific heat must be >= 0 and area_factor must be > 0"
        )
    return round(
        (float(areal_density_g_m2) / 1000.0) * float(specific_heat_j_kgk) * float(area_factor),
        4,
    )


def effective_radiation_area_ratio(position: BodyPosition) -> float:
    """A_r / A_D for the given posture (ADR 0006)."""
    if position == "sitting":
        return RADIATION_AREA_RATIO_SITTING
    return RADIATION_AREA_RATIO_STANDING



def convection_coefficient_w_m2k(
    wind_speed_m_s: float,
    atmospheric_pressure_pa: float | None = None,
) -> float:
    base = max(
        NATURAL_CONVECTION_MINIMUM,
        FORCED_CONVECTION_COEFFICIENT * sqrt(max(wind_speed_m_s, 0.0)),
    )
    if atmospheric_pressure_pa is None:
        return base
    return base * ((atmospheric_pressure_pa / SEA_LEVEL_PRESSURE_PA) ** HYPOBARIC_CONVECTION_EXPONENT)


def environment_radiant_fourth_power_k4(environment: EnvironmentInput) -> float:
    """F_sky * T_sky^4 + (1 - F_sky) * T_mrt^4 in K^4."""
    sky_temperature_c = environment.sky_temperature_c
    if sky_temperature_c is None:
        sky_temperature_c = environment.air_temperature_c - FALLBACK_SKY_OFFSET

    sky_k = sky_temperature_c + KELVIN_OFFSET
    radiant_k = environment.mean_radiant_temperature_c + KELVIN_OFFSET
    f = environment.sky_view_factor

    return f * sky_k**4 + (1.0 - f) * radiant_k**4

def clothing_surface_temperature_c(
    *,
    skin_temperature_c: float,
    air_temperature_c: float,
    environment_fourth_k4: float,
    clothing: ClothingResistances,
    convection_coefficient: float,
    emissivity: float,
    radiation_area_ratio: float,
    absorbed_solar_w_m2: float = 0.0,
    optics: LongwaveOptics | None = None,
    field: RadiantField | None = None,
    zones: Sequence[PreparedZone] | None = None,
) -> float:
    """Solve the clothing surface balance (ADR 0003 + 0005 + 0007).

    Gray path: (A_r/A_D) eps sigma (T_cl^4 - T_env^4). Selective path: the
    same balance with window and out-of-window bands. Both emission terms
    increase with T_cl, so the residual stays strictly decreasing.
    """
    if clothing.dry_resistance_m2k_w < NUDE_RESISTANCE_THRESHOLD_M2K_W:
        return skin_temperature_c

    selective = optics is not None and optics.selective and field is not None

    resistance = clothing.dry_resistance_m2k_w
    area_factor = clothing.area_factor
    skin_k = skin_temperature_c + KELVIN_OFFSET
    air_k = air_temperature_c + KELVIN_OFFSET
    gray_factor = radiation_area_ratio * emissivity * SIGMA

    t = skin_k

    for _ in range(SURFACE_TEMPERATURE_MAX_ITERATIONS):
        if zones is not None:
            net, net_slope, _ = zoned_exchange_k4(tuple(zones), t)
            emission = radiation_area_ratio * SIGMA * net
            emission_slope = radiation_area_ratio * SIGMA * net_slope
        elif selective:
            net, net_slope, _ = net_exchange_k4(optics, field, t)
            emission = radiation_area_ratio * SIGMA * net
            emission_slope = radiation_area_ratio * SIGMA * net_slope
        else:
            emission = gray_factor * (t**4 - environment_fourth_k4)
            emission_slope = 4.0 * gray_factor * t**3

        residual = (
            (skin_k - t) / resistance
            + absorbed_solar_w_m2
            - area_factor * (convection_coefficient * (t - air_k) + emission)
        )
        derivative = -1.0 / resistance - area_factor * (
            convection_coefficient + emission_slope
        )
        step = residual / derivative
        t -= step

        if abs(step) < SURFACE_TEMPERATURE_TOLERANCE_K:
            return t - KELVIN_OFFSET

    raise RuntimeError(
        "Clothing surface temperature iteration did not converge "
        f"(T_sk = {skin_temperature_c:.3f} C, T_a = {air_temperature_c:.3f} C, "
        f"S_abs = {absorbed_solar_w_m2:.1f} W/m^2)"
    )

def maximum_skin_wettedness(wind_speed_m_s: float, clothing: ClothingResistances) -> float:
    v = max(wind_speed_m_s, MINIMUM_WIND_FOR_WETTEDNESS_M_S)
    if clothing.is_nude:
        w_max = W_MAX_NUDE_COEFFICIENT * v**W_MAX_NUDE_EXPONENT
    else:
        w_max = W_MAX_CLOTHED_COEFFICIENT * v**W_MAX_CLOTHED_EXPONENT
    return clamp(w_max, SKIN_DIFFUSION_FRACTION, 1.0)


def calculate_fluxes(
    core_temperature_c: float,
    skin_temperature_c: float,
    environment: EnvironmentInput,
    person: PersonInput,
    material: MaterialInput,
    clothing: ClothingResistances | None = None,
    optics: LongwaveOptics | None = None,
    *,
    clothing_surface_temperature_override_c: float | None = None,
) -> HeatFluxes:
    if clothing is None:
        clothing = resolve_clothing(material)
    if optics is None:
        optics = resolve_longwave_optics(material)

    air_temperature_c = environment.air_temperature_c
    area_ratio = effective_radiation_area_ratio(person.position)

    # --- thermoregulatory signals (Gagge 1986) ------------------------------
    warm_skin = max(skin_temperature_c - SKIN_SETPOINT, 0.0)
    cold_skin = max(SKIN_SETPOINT - skin_temperature_c, 0.0)
    warm_core = max(core_temperature_c - CORE_SETPOINT, 0.0)
    cold_core = max(CORE_SETPOINT - core_temperature_c, 0.0)

    body_temperature_c = (
        SKIN_MASS_FRACTION * skin_temperature_c
        + (1.0 - SKIN_MASS_FRACTION) * core_temperature_c
    )
    warm_body = max(body_temperature_c - BODY_SETPOINT, 0.0)

    # --- solar (ADR 0005 / 0006 / 0028) -------------------------------------
    solar = solar_load(environment, material, area_ratio, position=person.position)

    effective_clothing = (
        apply_clothing_pumping(
            clothing,
            wind_speed_m_s=environment.wind_speed_m_s,
            walking_speed_m_s=person.walking_speed_m_s,
        )
        if environment.account_for_clothing_pumping
        else clothing
    )

    # --- dry heat: clothing surface balance with the solar source -----------
    air_speed = relative_air_speed_m_s(environment.wind_speed_m_s, person.walking_speed_m_s)
    convection_coefficient = convection_coefficient_w_m2k(
        air_speed,
        environment.atmospheric_pressure_pa,
    )

    zones = prepare_longwave_zones(material, environment, optics)
    if zones is not None:
        field = None
        environment_fourth = surroundings_fourth_power_k4(environment)
    elif optics.selective:
        field = radiant_field(environment)
        environment_fourth = field.total_k4
    else:
        field = None
        environment_fourth = environment_radiant_fourth_power_k4(environment)

    use_dynamic_cl = (
        clothing_surface_temperature_override_c is not None
        and effective_clothing.dry_resistance_m2k_w >= NUDE_RESISTANCE_THRESHOLD_M2K_W
    )
    if use_dynamic_cl and clothing_surface_temperature_override_c is not None:
        surface_c = float(clothing_surface_temperature_override_c)
    else:
        surface_c = clothing_surface_temperature_c(
            skin_temperature_c=skin_temperature_c,
            air_temperature_c=air_temperature_c,
            environment_fourth_k4=environment_fourth,
            clothing=effective_clothing,
            convection_coefficient=convection_coefficient,
            emissivity=material.infrared_emissivity,
            radiation_area_ratio=area_ratio,
            absorbed_solar_w_m2=solar.absorbed_by_textile_w_m2,
            optics=optics,
            field=field,
            zones=zones,
        )
    surface_k = surface_c + KELVIN_OFFSET
    skin_k = skin_temperature_c + KELVIN_OFFSET

    convection = effective_clothing.area_factor * convection_coefficient * (
        surface_c - air_temperature_c
    )

    longwave_window: float | None = None
    if zones is not None:
        net, _, net_window = zoned_exchange_k4(zones, surface_k)
        scale = effective_clothing.area_factor * area_ratio * SIGMA
        longwave_surface = scale * net
        longwave_window = None if net_window is None else scale * net_window
    elif field is not None:
        net, _, net_window = net_exchange_k4(optics, field, surface_k)
        longwave_surface = effective_clothing.area_factor * area_ratio * SIGMA * net
        longwave_window = effective_clothing.area_factor * area_ratio * SIGMA * net_window
    else:
        longwave_surface = (
            effective_clothing.area_factor
            * area_ratio
            * material.infrared_emissivity
            * SIGMA
            * (surface_k**4 - environment_fourth)
        )

    # Skin emission transmitted through an IR-transparent textile sees the
    # body-average field (zone views are area-consistent, ADR 0010).
    longwave_transmitted = (
        area_ratio
        * effective_clothing.infrared_transmittance
        * SKIN_EMISSIVITY
        * SIGMA
        * (skin_k**4 - environment_fourth)
    )

    longwave_radiation = longwave_surface + longwave_transmitted
    if use_dynamic_cl:
        clothing_storage = (
            (skin_temperature_c - surface_c) / effective_clothing.dry_resistance_m2k_w
            + solar.absorbed_by_textile_w_m2
            - (convection + longwave_surface)
        )
    else:
        clothing_storage = 0.0

    # --- evaporation --------------------------------------------------------
    ambient_vapor_pressure_kpa = (
        environment.relative_humidity_percent / 100.0
        * saturation_vapor_pressure_kpa(air_temperature_c)
    )
    skin_vapor_pressure_kpa = saturation_vapor_pressure_kpa(skin_temperature_c)

    maximum_evaporation = maximum_evaporation_w_m2(
        effective_clothing,
        convection_coefficient,
        skin_vapor_pressure_kpa,
        ambient_vapor_pressure_kpa,
        atmospheric_pressure_pa=environment.atmospheric_pressure_pa,
    )

    regulatory_sweating_g_h_m2 = min(
        SWEATING_GAIN_BODY * warm_body * exp(warm_skin / SWEATING_SKIN_SIGNAL_SCALE),
        MAXIMUM_SWEAT_RATE,
    )
    regulatory_evaporation = regulatory_sweating_g_h_m2 * LATENT_HEAT_PER_GRAM_HOUR

    w_max = maximum_skin_wettedness(air_speed, effective_clothing)


    if maximum_evaporation <= 0.0:
        skin_wettedness = w_max
        evaporation = 0.0
    else:
        sweat_ratio = regulatory_evaporation / maximum_evaporation
        skin_wettedness = min(
            SKIN_DIFFUSION_FRACTION + (1.0 - SKIN_DIFFUSION_FRACTION) * sweat_ratio,
            w_max,
        )
        evaporation = skin_wettedness * maximum_evaporation

    # --- core <-> skin ------------------------------------------------------
    skin_blood_flow = clamp(
        (SKIN_BLOOD_FLOW_BASAL + VASODILATION_GAIN * warm_core)
        / (1.0 + VASOCONSTRICTION_GAIN * cold_skin),
        SKIN_BLOOD_FLOW_MINIMUM,
        SKIN_BLOOD_FLOW_MAXIMUM,
    )

    core_skin_conductance = (
        CORE_SKIN_CONDUCTANCE_BASAL + BLOOD_HEAT_CAPACITY_PER_FLOW * skin_blood_flow
    )

    core_to_skin = core_skin_conductance * (core_temperature_c - skin_temperature_c)

    # --- metabolism and respiration -----------------------------------------
    metabolism = (
        person.met * METABOLIC_RATE_PER_MET
        + SHIVERING_COEFFICIENT * cold_skin * cold_core
    )

    respiration_latent = max(
        0.0,
        RESPIRATORY_LATENT_COEFFICIENT
        * metabolism
        * (RESPIRATORY_REFERENCE_PRESSURE - ambient_vapor_pressure_kpa * 1000.0),
    )

    respiration_sensible = (
        RESPIRATORY_SENSIBLE_COEFFICIENT
        * metabolism
        * (EXHALED_AIR_TEMPERATURE - air_temperature_c)
    )

    respiration = max(0.0, respiration_latent + respiration_sensible)

    return HeatFluxes(
        convection=convection,
        longwave_radiation=longwave_radiation,
        longwave_transmitted=longwave_transmitted,
        evaporation=evaporation,
        maximum_evaporation=maximum_evaporation,
        skin_wettedness=skin_wettedness,
        maximum_skin_wettedness=w_max,
        solar_incident=solar.incident_w_m2,
        solar_absorbed_by_textile=solar.absorbed_by_textile_w_m2,
        solar_transmitted=solar.transmitted_to_skin_w_m2,
        absorbed_solar=solar.entering_system_w_m2,
        core_to_skin=core_to_skin,
        respiration=respiration,
        metabolism=metabolism,
        skin_blood_flow=skin_blood_flow,
        clothing_surface_temperature_c=surface_c,
        radiation_area_ratio=area_ratio,
        longwave_window=longwave_window,
        sky_window_emissivity=None if field is None else field.sky_window_emissivity,
        regulatory_sweat_rate_g_h_m2=regulatory_sweating_g_h_m2,
        respiration_latent=respiration_latent,
        clothing_storage=clothing_storage,
    )


def apply_phase_environment(environment: EnvironmentInput, phase: ActivityPhase) -> EnvironmentInput:
    """Apply micro-environment boundary overrides for a shaded or indoor schedule phase (ADR 0032)."""
    if phase.exposure == "sun":
        return environment
    if phase.exposure == "shade":
        updates: dict[str, float | None] = {
            "mean_radiant_temperature_c": environment.air_temperature_c,
            "sky_view_factor": min(environment.sky_view_factor, SHADE_SKY_VIEW_FACTOR),
        }
        if environment.has_solar_split:
            dhi = float(environment.diffuse_horizontal_irradiance_w_m2 or 0.0)
            updates["direct_normal_irradiance_w_m2"] = 0.0
            updates["solar_radiation_w_m2"] = dhi
        else:
            updates["solar_radiation_w_m2"] = (
                environment.solar_radiation_w_m2 * SHADE_NO_SPLIT_GHI_FRACTION
            )
        return environment.model_copy(update=updates)

    # indoor
    t_in = phase.indoor_air_temperature_c
    indoor_updates: dict[str, float | None] = {
        "air_temperature_c": t_in,
        "mean_radiant_temperature_c": t_in,
        "sky_temperature_c": t_in,
        "relative_humidity_percent": phase.indoor_relative_humidity_percent,
        "wind_speed_m_s": INDOOR_CALM_AIR_SPEED_M_S,
        "solar_radiation_w_m2": 0.0,
        "sky_view_factor": 0.0,
        "solar_altitude_deg": None,
    }
    if environment.has_solar_split:
        indoor_updates["direct_normal_irradiance_w_m2"] = 0.0
        indoor_updates["diffuse_horizontal_irradiance_w_m2"] = 0.0
    return environment.model_copy(update=indoor_updates)


def _output_times(duration_seconds: float, interval_seconds: float) -> np.ndarray:
    times = np.arange(0.0, duration_seconds + 0.1, interval_seconds)
    if times[-1] < duration_seconds:
        times = np.append(times, duration_seconds)
    return times


def _energy_diagnostics(
    times_seconds: np.ndarray,
    core_temperatures: np.ndarray,
    skin_temperatures: np.ndarray,
    net_heat_fluxes: np.ndarray,
    solver_function_evaluations: int,
    capacities: BodyHeatCapacities,
    *,
    integrated_net_heat_override: float | None = None,
    diagnostic_interval_seconds: float | None = None,
    clothing_temperatures: np.ndarray | None = None,
    clothing_heat_capacity_j_m2k: float = 0.0,
) -> EnergyDiagnostics:
    integrated_net_heat = (
        float(integrated_net_heat_override)
        if integrated_net_heat_override is not None
        else float(np.trapezoid(net_heat_fluxes, times_seconds))
    )

    stored_energy_change = float(
        capacities.core_j_m2k * (core_temperatures[-1] - core_temperatures[0])
        + capacities.skin_j_m2k * (skin_temperatures[-1] - skin_temperatures[0])
    )
    if clothing_temperatures is not None and clothing_heat_capacity_j_m2k > 0.0:
        stored_energy_change += float(
            clothing_heat_capacity_j_m2k * (clothing_temperatures[-1] - clothing_temperatures[0])
        )

    residual = stored_energy_change - integrated_net_heat
    denominator = max(abs(stored_energy_change), abs(integrated_net_heat), 1.0)

    def max_step(values: np.ndarray) -> float:
        return float(np.max(np.abs(np.diff(values)))) if len(values) > 1 else 0.0

    return EnergyDiagnostics(
        stored_energy_change_j_m2=round(stored_energy_change, 4),
        integrated_net_heat_j_m2=round(integrated_net_heat, 4),
        energy_residual_j_m2=round(residual, 4),
        normalized_residual_percent=round(abs(residual) / denominator * 100.0, 6),
        maximum_core_step_c=round(max_step(core_temperatures), 6),
        maximum_skin_step_c=round(max_step(skin_temperatures), 6),
        solver_function_evaluations=int(solver_function_evaluations),
        diagnostic_interval_seconds=(
            DIAGNOSTIC_INTERVAL_SECONDS
            if diagnostic_interval_seconds is None
            else diagnostic_interval_seconds
        ),
    )


def barometric_notes(environment: EnvironmentInput) -> list[str]:
    if environment.atmospheric_pressure_pa is None:
        return []
    ratio = environment.atmospheric_pressure_pa / SEA_LEVEL_PRESSURE_PA
    return [
        f"hypobaric / altitude pressure correction enabled (P = {environment.atmospheric_pressure_pa:.0f} Pa, "
        f"P/P0 = {ratio:.4f}): h_c scaled by (P/P0)^0.55, Lewis relation scaled by P0/P, "
        "and Re,cl scaled by P/P0 (Nishi & Gagge 1977, ADR 0025)"
    ]


def _make_time_series_point(
    *,
    time_seconds: float,
    core_c: float,
    skin_c: float,
    environment: EnvironmentInput,
    fluxes: HeatFluxes,
    phase_index: int | None = None,
) -> TimeSeriesPoint:
    sky_c = environment.sky_temperature_c
    if sky_c is None:
        sky_c = environment.air_temperature_c - FALLBACK_SKY_OFFSET

    return TimeSeriesPoint(
        minute=round(float(time_seconds) / 60.0, 4),
        core_temperature_c=round(float(core_c), 4),
        skin_temperature_c=round(float(skin_c), 4),
        convection_w_m2=round(fluxes.convection, 4),
        longwave_radiation_w_m2=round(fluxes.longwave_radiation, 4),
        evaporation_w_m2=round(fluxes.evaporation, 4),
        absorbed_solar_w_m2=round(fluxes.absorbed_solar, 4),
        core_to_skin_w_m2=round(fluxes.core_to_skin, 4),
        maximum_evaporation_w_m2=round(fluxes.maximum_evaporation, 4),
        skin_wettedness=round(fluxes.skin_wettedness, 4),
        clothing_surface_temperature_c=round(fluxes.clothing_surface_temperature_c, 4),
        skin_blood_flow_kg_h_m2=round(fluxes.skin_blood_flow, 4),
        solar_incident_w_m2=round(fluxes.solar_incident, 4),
        solar_absorbed_by_textile_w_m2=round(fluxes.solar_absorbed_by_textile, 4),
        solar_transmitted_w_m2=round(fluxes.solar_transmitted, 4),
        longwave_window_w_m2=(
            None if fluxes.longwave_window is None else round(fluxes.longwave_window, 4)
        ),
        sky_temperature_c=round(sky_c, 4),
        surround_temperature_c=round(environment.mean_radiant_temperature_c, 4),
        phase_index=phase_index,
        sweat_rate_g_h_m2=round(fluxes.regulatory_sweat_rate_g_h_m2, 4),
        net_environmental_heat_load_w_m2=round(fluxes.environmental_heat_load_w_m2, 4),
    )


def _water_balance_summary(
    integrated_sweat_g_m2: float,
    person: PersonInput,
    *,
    integrated_resp_latent_j_m2: float = 0.0,
) -> WaterBalanceSummary:
    total_g = float(integrated_sweat_g_m2) * person.body_surface_area_m2
    dehydration_pct = total_g / (person.body_mass_kg * 1000.0) * 100.0
    resp_g = (
        float(integrated_resp_latent_j_m2)
        * person.body_surface_area_m2
        / (LATENT_HEAT_PER_GRAM_HOUR * 3600.0)
    )
    combined_g = total_g + resp_g
    combined_dehydration_pct = combined_g / (person.body_mass_kg * 1000.0) * 100.0
    return WaterBalanceSummary(
        total_sweat_loss_g=round(total_g, 4),
        dehydration_percent_body_mass=round(dehydration_pct, 4),
        respiratory_water_loss_g=round(resp_g, 4),
        total_water_loss_g=round(combined_g, 4),
        total_dehydration_percent_body_mass=round(combined_dehydration_pct, 4),
    )


def clothing_thermal_mass_notes(c_cl: float, active: bool) -> list[str]:
    if not active:
        return []
    return [
        f"transient clothing thermal mass enabled (C_cl = {c_cl:.2f} J/(m^2 K) of DuBois area, "
        "3rd ODE state T_cl, ADR 0036)"
    ]


def schedule_notes(schedule: Sequence[ActivityPhase] | None) -> list[str]:
    if not schedule:
        return []
    parts = []
    elapsed = 0
    has_shade = False
    has_indoor = False
    for idx, phase in enumerate(schedule):
        end = elapsed + phase.duration_minutes
        label = phase.label or f"Phase {idx + 1}"
        parts.append(
            f"[{elapsed}-{end} min] {label}: {phase.met:.1f} met, v_walk={phase.walking_speed_m_s:.2f} m/s, "
            f"{phase.position}, {phase.exposure}"
        )
        has_shade = has_shade or phase.exposure == "shade"
        has_indoor = has_indoor or phase.exposure == "indoor"
        elapsed = end
    notes = [f"piecewise activity schedule ({len(schedule)} phases, ADR 0032): " + "; ".join(parts)]
    if has_shade:
        notes.append(
            f"shade phase assumption (ADR 0032): DNI=0 (or {SHADE_NO_SPLIT_GHI_FRACTION:.2f}*GHI without beam/diffuse split), "
            f"T_surround=T_air, F_sky<= {SHADE_SKY_VIEW_FACTOR:.2f}"
        )
    if has_indoor:
        notes.append(
            f"indoor phase assumption (ADR 0032): T_air=T_mrt=T_sky=indoor setpoint, GHI=0, F_sky=0, v_air={INDOOR_CALM_AIR_SPEED_M_S:.2f} m/s"
        )
    return notes


def _integrate(
    *,
    duration_minutes: int,
    output_interval_minutes: int,
    environment_at: EnvironmentAt,
    person: PersonInput,
    material: MaterialInput,
    failure_label: str,
) -> ScenarioResult:
    validate_schedule_duration(person, duration_minutes)
    schedule = person.activity_schedule

    clothing = resolve_clothing(material)
    optics = resolve_longwave_optics(material)
    capacities = body_heat_capacities(person)
    area_ratio = effective_radiation_area_ratio(person.position)
    initial_environment = (
        apply_phase_environment(environment_at(0.0), schedule[0])
        if schedule
        else environment_at(0.0)
    )
    solar_split_available = initial_environment.has_solar_split
    initial_zones = prepare_longwave_zones(material, initial_environment, optics)

    duration_seconds = duration_minutes * 60.0
    output_times = _output_times(duration_seconds, output_interval_minutes * 60.0)
    eval_times = _diagnostic_times(duration_seconds, output_times)

    raw_c_cl = material.clothing_heat_capacity_j_m2k
    c_cl_active = bool(
        raw_c_cl is not None
        and raw_c_cl > 0.0
        and clothing.dry_resistance_m2k_w * 0.35 >= NUDE_RESISTANCE_THRESHOLD_M2K_W
    )
    c_cl = float(raw_c_cl) if c_cl_active and raw_c_cl is not None else 0.0

    time_series: list[TimeSeriesPoint] = []
    activity_phases_summary: list[ActivityPhaseSummary] | None = None
    integrated_resp_latent_j_m2 = 0.0

    if not schedule:
        if not c_cl_active:
            def derivatives(time_seconds: float, state: np.ndarray) -> list[float]:
                fluxes = calculate_fluxes(
                    core_temperature_c=float(state[0]),
                    skin_temperature_c=float(state[1]),
                    environment=environment_at(float(time_seconds)),
                    person=person,
                    material=material,
                    clothing=clothing,
                    optics=optics,
                )

                core_storage = fluxes.metabolism - fluxes.respiration - fluxes.core_to_skin
                # absorbed_solar = textile absorption (routed through the surface
                # balance, which already raised convection/longwave) + transmission.
                skin_storage = (
                    fluxes.core_to_skin
                    + fluxes.absorbed_solar
                    - fluxes.convection
                    - fluxes.longwave_radiation
                    - fluxes.evaporation
                )

                return [
                    core_storage / capacities.core_j_m2k,
                    skin_storage / capacities.skin_j_m2k,
                ]

            y0_init = [person.initial_core_temperature_c, person.initial_skin_temperature_c]
        else:
            init_fluxes = calculate_fluxes(
                core_temperature_c=person.initial_core_temperature_c,
                skin_temperature_c=person.initial_skin_temperature_c,
                environment=initial_environment,
                person=person,
                material=material,
                clothing=clothing,
                optics=optics,
            )

            def derivatives(time_seconds: float, state: np.ndarray) -> list[float]:
                fluxes = calculate_fluxes(
                    core_temperature_c=float(state[0]),
                    skin_temperature_c=float(state[1]),
                    environment=environment_at(float(time_seconds)),
                    person=person,
                    material=material,
                    clothing=clothing,
                    optics=optics,
                    clothing_surface_temperature_override_c=float(state[2]),
                )

                core_storage = fluxes.metabolism - fluxes.respiration - fluxes.core_to_skin
                skin_storage = (
                    fluxes.core_to_skin
                    + fluxes.absorbed_solar
                    - fluxes.convection
                    - fluxes.longwave_radiation
                    - fluxes.evaporation
                    - fluxes.clothing_storage
                )

                return [
                    core_storage / capacities.core_j_m2k,
                    skin_storage / capacities.skin_j_m2k,
                    fluxes.clothing_storage / c_cl,
                ]

            y0_init = [
                person.initial_core_temperature_c,
                person.initial_skin_temperature_c,
                float(init_fluxes.clothing_surface_temperature_c),
            ]

        solution = solve_ivp(
            fun=derivatives,
            t_span=(0.0, duration_seconds),
            y0=y0_init,
            t_eval=eval_times,
            method=SOLVER_METHOD,
            rtol=SOLVER_RTOL,
            atol=SOLVER_ATOL,
            max_step=SOLVER_MAX_STEP_SECONDS,
        )

        if not solution.success:
            raise RuntimeError(f"{failure_label}: {solution.message}")

        times = np.asarray(solution.t, dtype=float)
        core_array = np.asarray(solution.y[0], dtype=float)
        skin_array = np.asarray(solution.y[1], dtype=float)
        clothing_array = np.asarray(solution.y[2], dtype=float) if c_cl_active else None
        is_output = np.isin(times, output_times)

        net_heat: list[float] = []
        sweat_rates: list[float] = []
        resp_latents: list[float] = []

        for pt_idx, (time_seconds, core_c, skin_c, emit) in enumerate(
            zip(times, core_array, skin_array, is_output, strict=True)
        ):
            environment = environment_at(float(time_seconds))
            cl_override = None if clothing_array is None else float(clothing_array[pt_idx])
            fluxes = calculate_fluxes(
                core_temperature_c=float(core_c),
                skin_temperature_c=float(skin_c),
                environment=environment,
                person=person,
                material=material,
                clothing=clothing,
                optics=optics,
                clothing_surface_temperature_override_c=cl_override,
            )
            net_heat.append(fluxes.net_body_gain)
            sweat_rates.append(fluxes.regulatory_sweat_rate_g_h_m2)
            resp_latents.append(fluxes.respiration_latent)

            if not emit:
                continue

            time_series.append(
                _make_time_series_point(
                    time_seconds=float(time_seconds),
                    core_c=float(core_c),
                    skin_c=float(skin_c),
                    environment=environment,
                    fluxes=fluxes,
                    phase_index=None,
                )
            )

        integrated_sweat_g_m2 = float(np.trapezoid(np.asarray(sweat_rates), times)) / 3600.0
        integrated_resp_latent_j_m2 = float(np.trapezoid(np.asarray(resp_latents), times))
        diagnostics = _energy_diagnostics(
            times,
            core_array,
            skin_array,
            np.asarray(net_heat),
            solution.nfev,
            capacities,
            clothing_temperatures=clothing_array,
            clothing_heat_capacity_j_m2k=c_cl,
        )
    else:
        schedule_eval_times = _diagnostic_times(
            duration_seconds,
            output_times,
            interval_seconds=SCHEDULE_DIAGNOSTIC_INTERVAL_SECONDS,
        )
        total_nfev = 0
        integrated_net_heat_total = 0.0
        integrated_sweat_g_m2 = 0.0
        stitched_times: list[float] = []
        stitched_core: list[float] = []
        stitched_skin: list[float] = []
        stitched_clothing: list[float] = []
        activity_phases_summary = []

        if not c_cl_active:
            current_y0 = [person.initial_core_temperature_c, person.initial_skin_temperature_c]
        else:
            phase0_person = person.model_copy(
                update={
                    "met": schedule[0].met,
                    "walking_speed_m_s": schedule[0].walking_speed_m_s,
                    "position": schedule[0].position,
                    "activity_schedule": None,
                }
            )
            init_fluxes = calculate_fluxes(
                core_temperature_c=person.initial_core_temperature_c,
                skin_temperature_c=person.initial_skin_temperature_c,
                environment=initial_environment,
                person=phase0_person,
                material=material,
                clothing=clothing,
                optics=optics,
            )
            current_y0 = [
                person.initial_core_temperature_c,
                person.initial_skin_temperature_c,
                float(init_fluxes.clothing_surface_temperature_c),
            ]

        elapsed_minutes = 0
        num_phases = len(schedule)

        for idx, phase in enumerate(schedule):
            start_min = elapsed_minutes
            end_min = elapsed_minutes + int(phase.duration_minutes)
            elapsed_minutes = end_min
            t_start = start_min * 60.0
            t_end = end_min * 60.0
            is_last_phase = idx == num_phases - 1

            activity_phases_summary.append(
                ActivityPhaseSummary(
                    phase_index=idx,
                    label=phase.label or f"Phase {idx + 1} ({phase.exposure})",
                    start_minute=start_min,
                    end_minute=end_min,
                    met=phase.met,
                    walking_speed_m_s=phase.walking_speed_m_s,
                    position=phase.position,
                    exposure=phase.exposure,
                )
            )

            phase_person = person.model_copy(
                update={
                    "met": phase.met,
                    "walking_speed_m_s": phase.walking_speed_m_s,
                    "position": phase.position,
                    "activity_schedule": None,
                }
            )
            in_span = schedule_eval_times[
                (schedule_eval_times >= t_start - 1e-9) & (schedule_eval_times <= t_end + 1e-9)
            ]
            seg_times = np.unique(np.concatenate([[t_start], in_span, [t_end]]))

            if not c_cl_active:
                def phase_derivatives(
                    time_seconds: float,
                    state: np.ndarray,
                    _phase: ActivityPhase = phase,
                    _person: PersonInput = phase_person,
                ) -> list[float]:
                    env_t = apply_phase_environment(environment_at(float(time_seconds)), _phase)
                    fluxes = calculate_fluxes(
                        core_temperature_c=float(state[0]),
                        skin_temperature_c=float(state[1]),
                        environment=env_t,
                        person=_person,
                        material=material,
                        clothing=clothing,
                        optics=optics,
                    )
                    core_storage = fluxes.metabolism - fluxes.respiration - fluxes.core_to_skin
                    skin_storage = (
                        fluxes.core_to_skin
                        + fluxes.absorbed_solar
                        - fluxes.convection
                        - fluxes.longwave_radiation
                        - fluxes.evaporation
                    )
                    return [
                        core_storage / capacities.core_j_m2k,
                        skin_storage / capacities.skin_j_m2k,
                    ]
            else:
                def phase_derivatives(
                    time_seconds: float,
                    state: np.ndarray,
                    _phase: ActivityPhase = phase,
                    _person: PersonInput = phase_person,
                ) -> list[float]:
                    env_t = apply_phase_environment(environment_at(float(time_seconds)), _phase)
                    fluxes = calculate_fluxes(
                        core_temperature_c=float(state[0]),
                        skin_temperature_c=float(state[1]),
                        environment=env_t,
                        person=_person,
                        material=material,
                        clothing=clothing,
                        optics=optics,
                        clothing_surface_temperature_override_c=float(state[2]),
                    )
                    core_storage = fluxes.metabolism - fluxes.respiration - fluxes.core_to_skin
                    skin_storage = (
                        fluxes.core_to_skin
                        + fluxes.absorbed_solar
                        - fluxes.convection
                        - fluxes.longwave_radiation
                        - fluxes.evaporation
                        - fluxes.clothing_storage
                    )
                    return [
                        core_storage / capacities.core_j_m2k,
                        skin_storage / capacities.skin_j_m2k,
                        fluxes.clothing_storage / c_cl,
                    ]

            seg_solution = solve_ivp(
                fun=phase_derivatives,
                t_span=(t_start, t_end),
                y0=current_y0,
                t_eval=seg_times,
                method=SOLVER_METHOD,
                rtol=SOLVER_RTOL,
                atol=SOLVER_ATOL,
                max_step=SOLVER_MAX_STEP_SECONDS,
            )
            if not seg_solution.success:
                raise RuntimeError(f"{failure_label} (phase {idx + 1}): {seg_solution.message}")

            total_nfev += int(seg_solution.nfev)
            s_t = np.asarray(seg_solution.t, dtype=float)
            s_core = np.asarray(seg_solution.y[0], dtype=float)
            s_skin = np.asarray(seg_solution.y[1], dtype=float)
            s_cl = np.asarray(seg_solution.y[2], dtype=float) if c_cl_active else None
            current_y0 = (
                [float(s_core[-1]), float(s_skin[-1])]
                if s_cl is None
                else [float(s_core[-1]), float(s_skin[-1]), float(s_cl[-1])]
            )

            seg_net_heat: list[float] = []
            seg_sweat: list[float] = []
            seg_resp_latent: list[float] = []
            seg_is_output = np.isin(s_t, output_times)

            for pt_idx, (time_seconds, core_c, skin_c, emit) in enumerate(
                zip(s_t, s_core, s_skin, seg_is_output, strict=True)
            ):
                env_t = apply_phase_environment(environment_at(float(time_seconds)), phase)
                cl_override = None if s_cl is None else float(s_cl[pt_idx])
                fluxes = calculate_fluxes(
                    core_temperature_c=float(core_c),
                    skin_temperature_c=float(skin_c),
                    environment=env_t,
                    person=phase_person,
                    material=material,
                    clothing=clothing,
                    optics=optics,
                    clothing_surface_temperature_override_c=cl_override,
                )
                seg_net_heat.append(fluxes.net_body_gain)
                seg_sweat.append(fluxes.regulatory_sweat_rate_g_h_m2)
                seg_resp_latent.append(fluxes.respiration_latent)

                # Deduplicate interior boundaries across stitched audit arrays.
                if idx == 0 or pt_idx > 0:
                    stitched_times.append(float(time_seconds))
                    stitched_core.append(float(core_c))
                    stitched_skin.append(float(skin_c))
                    if s_cl is not None:
                        stitched_clothing.append(float(s_cl[pt_idx]))

                # Boundary ownership: [t_start, t_end) belongs to phase idx; final endpoint belongs to last phase.
                at_end_boundary = pt_idx == len(s_t) - 1
                if emit and (is_last_phase or not at_end_boundary):
                    time_series.append(
                        _make_time_series_point(
                            time_seconds=float(time_seconds),
                            core_c=float(core_c),
                            skin_c=float(skin_c),
                            environment=env_t,
                            fluxes=fluxes,
                            phase_index=idx,
                        )
                    )

            integrated_net_heat_total += float(np.trapezoid(np.asarray(seg_net_heat), s_t))
            integrated_sweat_g_m2 += float(np.trapezoid(np.asarray(seg_sweat), s_t)) / 3600.0
            integrated_resp_latent_j_m2 += float(np.trapezoid(np.asarray(seg_resp_latent), s_t))

        times = np.asarray(stitched_times, dtype=float)
        core_array = np.asarray(stitched_core, dtype=float)
        skin_array = np.asarray(stitched_skin, dtype=float)
        clothing_array = np.asarray(stitched_clothing, dtype=float) if c_cl_active else None
        diagnostics = _energy_diagnostics(
            times,
            core_array,
            skin_array,
            np.zeros_like(times),
            total_nfev,
            capacities,
            integrated_net_heat_override=integrated_net_heat_total,
            diagnostic_interval_seconds=SCHEDULE_DIAGNOSTIC_INTERVAL_SECONDS,
            clothing_temperatures=clothing_array,
            clothing_heat_capacity_j_m2k=c_cl,
        )

    from app.services.thermal_comfort import attach_thermal_comfort_series

    attach_thermal_comfort_series(time_series, person)
    water_balance = _water_balance_summary(
        integrated_sweat_g_m2,
        person,
        integrated_resp_latent_j_m2=integrated_resp_latent_j_m2,
    )

    return ScenarioResult(
        material_name=material.name,
        time_series=time_series,
        final_core_temperature_c=time_series[-1].core_temperature_c,
        final_skin_temperature_c=time_series[-1].skin_temperature_c,
        peak_core_temperature_c=round(float(core_array.max()), 4),
        peak_skin_temperature_c=round(float(skin_array.max()), 4),
        diagnostics=diagnostics,
        clothing=ClothingSummary(
            dry_resistance_m2k_w=round(clothing.dry_resistance_m2k_w, 6),
            evaporative_resistance_m2pa_w=round(clothing.evaporative_resistance_m2pa_w, 4),
            evaporative_resistance_source=clothing.evaporative_resistance_source,
            infrared_transmittance=clothing.infrared_transmittance,
            clothing_area_factor=round(clothing.area_factor, 6),
            clothing_area_factor_source=clothing.area_factor_source,
            infrared_emissivity_window=round(optics.window, 6) if optics.selective else None,
            infrared_emissivity_outside_window=round(optics.outside, 6) if optics.selective else None,
            infrared_emissivity_ground_facing=material.infrared_emissivity_ground_facing,
            clothing_heat_capacity_j_m2k=round(c_cl, 4) if c_cl_active else None,
        ),
        assumptions_applied=(
            assumptions_applied(clothing, solar_split_available=solar_split_available)
            + longwave_notes(optics)
            + zone_notes(initial_zones)
            + (
                schedule_notes(schedule)
                if schedule
                else activity_notes(person, pumping_enabled=initial_environment.account_for_clothing_pumping)
            )
            + barometric_notes(initial_environment)
            + solar_altitude_notes(initial_environment)
            + clothing_thermal_mass_notes(c_cl, c_cl_active)
        ),
        body=BodyThermalSummary(
            body_mass_kg=person.body_mass_kg,
            body_surface_area_m2=person.body_surface_area_m2,
            core_heat_capacity_j_m2k=round(capacities.core_j_m2k, 2),
            skin_heat_capacity_j_m2k=round(capacities.skin_j_m2k, 2),
            position=person.position,
            effective_radiation_area_ratio=area_ratio,
            walking_speed_m_s=person.walking_speed_m_s,
        ),
        water_balance=water_balance,
        activity_phases=activity_phases_summary,
    )


def simulate_material(
    duration_minutes: int,
    output_interval_minutes: int,
    environment: EnvironmentInput,
    person: PersonInput,
    material: MaterialInput,
) -> ScenarioResult:
    return _integrate(
        duration_minutes=duration_minutes,
        output_interval_minutes=output_interval_minutes,
        environment_at=lambda _time_seconds: environment,
        person=person,
        material=material,
        failure_label="Fixed-environment numerical solution failed",
    )

def simulate_material_with_interpolator(
    duration_minutes: int,
    output_interval_minutes: int,
    interpolator: WeatherInterpolator,
    person: PersonInput,
    material: MaterialInput,
) -> ScenarioResult:
    """Same physics as simulate_material_with_weather, but reuses a prebuilt
    interpolator (optimization evaluates thousands of garments per window)."""
    interpolator.ensure_covers(0.0, duration_minutes * 60.0)

    return _integrate(
        duration_minutes=duration_minutes,
        output_interval_minutes=output_interval_minutes,
        environment_at=interpolator.environment_at,
        person=person,
        material=material,
        failure_label="Weather-driven numerical solution failed",
    )

def simulate_material_with_weather(
    duration_minutes: int,
    output_interval_minutes: int,
    weather: WeatherTimeSeries,
    person: PersonInput,
    material: MaterialInput,
    assumptions: EnvironmentAssumptions | None = None,
) -> ScenarioResult:
    interpolator = WeatherInterpolator.from_series(
        weather, assumptions=assumptions or EnvironmentAssumptions()
    )
    return simulate_material_with_interpolator(
        duration_minutes, output_interval_minutes, interpolator, person, material
    )
    
# Numerical (not physical) settings.
DIAGNOSTIC_INTERVAL_SECONDS = 60.0  # energy audit grid, independent of output interval


def _diagnostic_times(
    duration_seconds: float,
    output_times: np.ndarray,
    *,
    interval_seconds: float = DIAGNOSTIC_INTERVAL_SECONDS,
) -> np.ndarray:
    """Union of a fixed audit grid and the requested output times.

    solve_ivp chooses its steps independently of t_eval, so evaluating on a
    denser grid does not change the trajectory at the output times; it only
    makes the energy-balance integral independent of output_interval_minutes.
    """
    fine = np.arange(0.0, duration_seconds + 0.1, interval_seconds)
    if fine[-1] < duration_seconds:
        fine = np.append(fine, duration_seconds)
    return np.unique(np.concatenate([fine, output_times]))

def relative_air_speed_m_s(wind_speed_m_s: float, walking_speed_m_s: float = 0.0) -> float:
    """Relative air speed at the body (ADR 0012).

    Root-mean-square relative speed for a walking direction uniformly
    distributed with respect to the wind: sqrt(v_wind^2 + v_walk^2).
    A stationary person returns the wind speed exactly (bit-identical results).
    """
    wind = max(0.0, wind_speed_m_s)
    walk = max(0.0, walking_speed_m_s)
    if walk == 0.0:
        return wind
    return sqrt(wind * wind + walk * walk)

def solar_altitude_notes(environment: EnvironmentInput) -> list[str]:
    if environment.solar_altitude_deg is None:
        return []
    return [
        f"dynamic solar-altitude projected area factor f_p(beta) enabled "
        f"(initial beta = {environment.solar_altitude_deg:.2f} deg, ASHRAE 55-2020 Table C-1, ADR 0028)"
    ]


def activity_notes(person: PersonInput, *, pumping_enabled: bool = False) -> list[str]:
    if person.walking_speed_m_s <= 0.0 and not pumping_enabled:
        return []
    if pumping_enabled:
        return [
            f"walking at {person.walking_speed_m_s:.2f} m/s: relative air speed = "
            "sqrt(v_wind^2 + v_walk^2) (ADR 0012) and ISO 9920:2007 clothing pumping "
            "reduction of I_cl and Re,cl enabled (ADR 0028)"
        ]
    return [
        f"walking at {person.walking_speed_m_s:.2f} m/s: relative air speed = "
        "sqrt(v_wind^2 + v_walk^2) (RMS over a uniformly distributed walking "
        "direction, ADR 0012); clothing pumping is not modelled"
    ]
```

### File: `backend/app/services/uv_exposure.py`
```python
"""Erythemal ultraviolet (UV) exposure, Standard Erythema Dose (SED), and UPF diagnostics (Stage 36, ADR 0036).

Model summary
-------------
* Solar elevation ``beta(t)`` is evaluated on a 300 s grid over the exposure window using
  ``solar_position.solar_altitude_deg``.
* Clear-sky UV Index follows the Madronich (2007) / WHO power-law parameterization with
  altitude enhancement (+7 % per km above sea level; Blumthaler et al. 1997):
      ``UVI_clear(t) = 12.5 * (sin beta)^2.42 * (1 + 0.07 * max(0, elev_m / 1000))``  for ``beta > 0``.
* Cloud / aerosol attenuation uses an empirical shortwave Cloud Modification Factor (CMF)
  referenced to Haurwitz (1945) clear-sky global horizontal irradiance:
      ``GHI_clear(t) = 1098 * mu0 * exp(-0.057 / mu0)``  [W/m^2],
      ``CMF(t) = clip(GHI(t) / GHI_clear(t), 0.0, 1.2)``  when ``GHI_clear(t) > 5 W/m^2`` else ``0``.
* CIE erythemal irradiance ``E_ery(t) = UVI(t) / 40`` [W/m^2] (1 UVI = 25 mW/m^2);
  1 Standard Erythema Dose (SED) = 100 J/m^2 (ISO/CIE 17166).
* Garment UV transmittance uses ``MaterialInput.ultraviolet_transmittance`` when supplied,
  otherwise falls back to ``MaterialInput.solar_transmittance``. Effective UPF is capped at
  50.0 (``50+`` rating under AS/NZS 4399 and EN 13758-1).
"""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime, timedelta, timezone
from math import exp, radians, sin
from typing import Any
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

import numpy as np

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import (
    GarmentUvSummary,
    MaterialInput,
    UvExposureSummary,
    UvProtectionCategory,
)
from app.schemas.weather import WeatherTimeSeries
from app.services.solar_position import solar_altitude_deg

UV_GRID_STEP_SECONDS = 300.0
CLEAR_SKY_NOON_UVI_SEA_LEVEL = 12.5
CLEAR_SKY_ZENITH_EXPONENT = 2.42
ELEVATION_UV_GAIN_PER_KM = 0.07
HAURWITZ_A_W_M2 = 1098.0
HAURWITZ_B = 0.057
MIN_CLEAR_SKY_GHI_W_M2 = 5.0
MAX_CMF = 1.2
UVI_PER_W_M2_ERYTHEMAL = 40.0
JOULES_PER_M2_PER_SED = 100.0
MAX_RATED_UPF = 50.0


def classify_upf(effective_upf: float) -> UvProtectionCategory:
    """AS/NZS 4399 / EN 13758-1 UPF protection category."""
    if effective_upf >= 40.0:
        return "excellent"
    if effective_upf >= 25.0:
        return "very_good"
    if effective_upf >= 15.0:
        return "good"
    return "low"


def resolve_garment_uv(
    material: MaterialInput,
    ambient_uv_dose_sed: float,
) -> GarmentUvSummary:
    if material.ultraviolet_transmittance is not None:
        tau_uv = float(material.ultraviolet_transmittance)
        source = "material_input"
    else:
        tau_uv = float(material.solar_transmittance)
        source = "solar_transmittance_fallback"

    tau_uv = min(1.0, max(0.0, tau_uv))
    skin_sed = float(ambient_uv_dose_sed) * tau_uv
    effective_upf = round(min(MAX_RATED_UPF, 1.0 / max(tau_uv, 1e-6)), 2)
    return GarmentUvSummary(
        ultraviolet_transmittance=round(tau_uv, 6),
        transmittance_source=source,  # type: ignore[arg-type]
        skin_uv_dose_sed=round(skin_sed, 4),
        effective_upf=effective_upf,
        protection_category=classify_upf(effective_upf),
    )


def instantaneous_uv_index(
    *,
    solar_altitude_deg_value: float,
    ghi_w_m2: float,
    elevation_m: float = 0.0,
) -> float:
    """Estimate instantaneous UV Index from solar altitude, GHI, and site elevation."""
    if solar_altitude_deg_value <= 0.0:
        return 0.0
    mu0 = sin(radians(min(90.0, float(solar_altitude_deg_value))))
    if mu0 <= 1e-6:
        return 0.0

    elev_factor = 1.0 + ELEVATION_UV_GAIN_PER_KM * max(0.0, float(elevation_m) / 1000.0)
    uvi_clear = CLEAR_SKY_NOON_UVI_SEA_LEVEL * (mu0 ** CLEAR_SKY_ZENITH_EXPONENT) * elev_factor
    ghi_clear = HAURWITZ_A_W_M2 * mu0 * exp(-HAURWITZ_B / mu0)
    if ghi_clear <= MIN_CLEAR_SKY_GHI_W_M2:
        return 0.0
    cmf = min(MAX_CMF, max(0.0, max(0.0, float(ghi_w_m2)) / ghi_clear))
    return uvi_clear * cmf


def _ensure_aware_in_city_tz(dt: datetime, tz_name: str) -> datetime:
    if dt.tzinfo is not None:
        return dt
    try:
        return dt.replace(tzinfo=ZoneInfo(tz_name))
    except (ZoneInfoNotFoundError, ValueError):
        return dt.replace(tzinfo=timezone.utc)


def compute_uv_exposure(
    *,
    weather: WeatherTimeSeries,
    duration_minutes: int,
    control_material: MaterialInput,
    rc_material: MaterialInput,
    assumptions: EnvironmentAssumptions | None = None,
) -> UvExposureSummary:
    """Compute window-integrated erythemal UV exposure and UPF attenuation for control & RC garments."""
    assumptions = assumptions or EnvironmentAssumptions()
    duration_s = max(0.0, float(duration_minutes) * 60.0)

    t_grid = np.arange(0.0, duration_s + 0.1, UV_GRID_STEP_SECONDS, dtype=float)
    if len(t_grid) == 0:
        t_grid = np.asarray([0.0], dtype=float)
    if t_grid[-1] < duration_s:
        t_grid = np.append(t_grid, duration_s)

    tz_name = weather.city.timezone
    start_aware = _ensure_aware_in_city_tz(weather.requested_start_time, tz_name)
    start_utc = start_aware.astimezone(timezone.utc)

    rel_seconds = np.asarray(
        [
            _ensure_aware_in_city_tz(p.timestamp, tz_name).timestamp() - start_aware.timestamp()
            for p in weather.points
        ],
        dtype=float,
    )
    ghi_points = np.asarray([max(0.0, float(p.ghi_w_m2)) for p in weather.points], dtype=float)

    if len(rel_seconds) == 0:
        ghi_grid = np.zeros_like(t_grid)
    elif assumptions.radiation_time_convention == "preceding_hour_mean_step":
        indices = np.searchsorted(rel_seconds, t_grid, side="left")
        indices = np.clip(indices, 0, len(ghi_points) - 1)
        ghi_grid = ghi_points[indices]
    else:
        ghi_grid = np.interp(t_grid, rel_seconds, ghi_points)

    lat = float(weather.city.latitude)
    lon = float(weather.city.longitude)
    elev_m = float(weather.city.elevation_m)

    uvi_values = np.asarray(
        [
            instantaneous_uv_index(
                solar_altitude_deg_value=solar_altitude_deg(
                    lat,
                    lon,
                    start_utc + timedelta(seconds=float(t_sec)),
                ),
                ghi_w_m2=float(ghi_val),
                elevation_m=elev_m,
            )
            for t_sec, ghi_val in zip(t_grid, ghi_grid, strict=True)
        ],
        dtype=float,
    )

    erythemal_w_m2 = uvi_values / UVI_PER_W_M2_ERYTHEMAL
    ambient_j_m2 = float(np.trapezoid(erythemal_w_m2, t_grid)) if len(t_grid) > 1 else 0.0
    ambient_sed = ambient_j_m2 / JOULES_PER_M2_PER_SED
    peak_uvi = float(np.max(uvi_values)) if len(uvi_values) > 0 else 0.0
    mean_uvi = (
        float(np.trapezoid(uvi_values, t_grid) / duration_s)
        if duration_s > 0.0 and len(t_grid) > 1
        else peak_uvi
    )

    ctrl_uv = resolve_garment_uv(control_material, ambient_sed)
    rc_uv = resolve_garment_uv(rc_material, ambient_sed)

    return UvExposureSummary(
        peak_uv_index=round(peak_uvi, 3),
        mean_uv_index=round(mean_uvi, 3),
        ambient_erythemal_dose_j_m2=round(ambient_j_m2, 2),
        ambient_uv_dose_sed=round(ambient_sed, 4),
        elevation_m=round(elev_m, 1),
        control=ctrl_uv,
        radiative_cooling=rc_uv,
        skin_uv_dose_reduction_sed=round(
            ctrl_uv.skin_uv_dose_sed - rc_uv.skin_uv_dose_sed,
            4,
        ),
    )


def summarize_city_uv_exposure(
    samples: Sequence[Any],
    *,
    control_material: MaterialInput,
    rc_material: MaterialInput,
) -> dict[str, Any] | None:
    """Aggregate day-weighted UV dose and peak UV index across sampled exposure windows."""
    valid = [
        s
        for s in samples
        if getattr(s, "ambient_uv_dose_sed", None) is not None
    ]
    if not valid:
        return None

    total_weight = sum(int(getattr(s, "weight_days", 1)) for s in valid)
    if total_weight <= 0:
        return None

    annual_ambient_sed = sum(
        float(getattr(s, "ambient_uv_dose_sed", 0.0) or 0.0) * int(getattr(s, "weight_days", 1))
        for s in valid
    )
    mean_ambient_sed = annual_ambient_sed / total_weight

    annual_rc_skin_sed = sum(
        float(getattr(s, "rc_skin_uv_dose_sed", 0.0) or 0.0) * int(getattr(s, "weight_days", 1))
        for s in valid
    )
    mean_rc_skin_sed = annual_rc_skin_sed / total_weight

    peaks = [
        float(getattr(s, "peak_uv_index"))
        for s in valid
        if getattr(s, "peak_uv_index", None) is not None
    ]
    max_peak_uvi = max(peaks) if peaks else 0.0

    ctrl_ref = resolve_garment_uv(control_material, mean_ambient_sed)
    rc_ref = resolve_garment_uv(rc_material, mean_ambient_sed)

    return {
        "total_weighted_days": total_weight,
        "mean_uv_dose_sed": round(mean_ambient_sed, 4),
        "mean_rc_skin_uv_dose_sed": round(mean_rc_skin_sed, 4),
        "annual_ambient_uv_dose_sed": round(annual_ambient_sed, 2),
        "annual_rc_skin_uv_dose_sed": round(annual_rc_skin_sed, 2),
        "max_peak_uv_index": round(max_peak_uvi, 3),
        "control_effective_upf": ctrl_ref.effective_upf,
        "rc_effective_upf": rc_ref.effective_upf,
        "rc_protection_category": rc_ref.protection_category,
    }

```

### File: `backend/app/services/weather.py`
```python
from __future__ import annotations

import hashlib
import json
import logging
from datetime import (
    date,
    datetime,
    timedelta,
    timezone,
)
from datetime import timezone as dt_timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import httpx

from app.core.cities import CITIES, CityConfig
from app.schemas.weather import (
    CityResponse,
    WeatherPoint,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)

import asyncio
import os
from uuid import uuid4

from redis.asyncio import Redis

from redis.exceptions import RedisError

from app.core.config import BACKEND_DIRECTORY, settings

from app.services.weather_quality import (
    DEFAULT_STEP_SECONDS,
    WeatherInsufficientCoverageError,
    ensure_window_covered,
    fill_short_gaps,
    normalize_timeline,
    payload_sha256,
)
from app.services.weather_catalog import (
    evict_overlapping_subwindow_caches,
    find_covering_cached_payloads,
    params_dates,
    record_catalog_entry,
)
from app.services.weather_sources import DEFAULT_WEATHER_SOURCE, get_provider

OPEN_METEO_ARCHIVE_URL = (
    "https://archive-api.open-meteo.com/v1/archive"
)

HOURLY_VARIABLES = [
    "temperature_2m",
    "relative_humidity_2m",
    "wind_speed_10m",
    "shortwave_radiation",
    "direct_radiation",
    "diffuse_radiation",
    "direct_normal_irradiance",
]
# Stage 11: requested only when the environment assumptions need them, so the
# default request (and therefore the cache key and payload hash) is unchanged.
OPTIONAL_HOURLY_VARIABLES: dict[str, str] = {
    "cloud_cover": "cloud_cover_percent",
    "soil_temperature_0_to_7cm": "soil_temperature_c",
}

CACHE_DIRECTORY = BACKEND_DIRECTORY / "data" / "cache" / "weather"


def city_to_response(
    city: CityConfig,
) -> CityResponse:
    return CityResponse(
        id=city.id,
        name=city.name,
        country=city.country,
        latitude=city.latitude,
        longitude=city.longitude,
        elevation_m=city.elevation_m,
        timezone=city.timezone,
        climate_type=city.climate_type,
        custom=city.id not in CITIES,
    )


def normalize_local_datetime(
    value: datetime,
    timezone_name: str,
) -> datetime:
    city_timezone = ZoneInfo(timezone_name)

    if value.tzinfo is None:
        return value.replace(
            tzinfo=city_timezone
        )

    return value.astimezone(city_timezone)


def validate_archive_date(
    end_time: datetime,
) -> None:
    # ERA5 historical archive typically lags by ~5 days.
    latest_safe_date = (
        datetime.now(timezone.utc).date()
        - timedelta(days=5)
    )

    if end_time.date() > latest_safe_date:
        raise ValueError(
            "ERA5 historical data are typically delayed by approximately "
            "five days. Please select a date no later than "
            f"{latest_safe_date.isoformat()}."
        )


def build_request_params(
    city: CityConfig,
    start_date: date,
    end_date: date,
    extra_variables: tuple[str, ...] = (),
) -> dict[str, str | float]:
    unknown = set(extra_variables) - set(OPTIONAL_HOURLY_VARIABLES)
    if unknown:
        raise ValueError(f"Unsupported weather variables: {sorted(unknown)}")

    hourly = HOURLY_VARIABLES + sorted(set(extra_variables))
    return {
        "latitude": city.latitude,
        "longitude": city.longitude,
        "elevation": city.elevation_m,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "hourly": ",".join(hourly),
        "timezone": city.timezone,
        "wind_speed_unit": "ms",
        "temperature_unit": "celsius",
        "models": "era5",
        "cell_selection": "land",
    }


def build_cache_path(
    params: dict[str, str | float],
) -> Path:
    serialized = json.dumps(
        params,
        sort_keys=True,
        ensure_ascii=True,
    )

    digest = hashlib.sha256(
        serialized.encode("utf-8")
    ).hexdigest()[:20]

    return CACHE_DIRECTORY / f"{digest}.json"

def read_cached_payload(
    cache_path: Path,
) -> dict | None:
    if not cache_path.exists():
        return None

    try:
        return json.loads(
            cache_path.read_text(
                encoding="utf-8"
            )
        )
    except (
        OSError,
        json.JSONDecodeError,
    ):
        return None


def write_cached_payload_atomic(
    cache_path: Path,
    payload: dict,
) -> None:
    temporary_path = cache_path.with_name(
        f"{cache_path.name}."
        f"{uuid4().hex}.tmp"
    )

    temporary_path.write_text(
        json.dumps(
            payload,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    os.replace(
        temporary_path,
        cache_path,
    )


def build_weather_lock_name(
    cache_path: Path,
) -> str:
    return (
        "weather-download-lock:"
        f"{cache_path.stem}"
    )

async def request_open_meteo(
    params: dict[str, str | float],
    *,
    force_refresh: bool = False,
) -> tuple[dict, bool]:
    # The global name is resolved at call time so tests can patch the downloader.
    refresh_kwargs = {"force_refresh": True} if force_refresh else {}
    return await request_cached_payload(
        params, lambda p: download_open_meteo_payload(p), **refresh_kwargs
    )


_DEFAULT_REQUEST_OPEN_METEO = request_open_meteo


async def request_cached_payload(
    params: dict[str, str | float],
    downloader,
    *,
    force_refresh: bool = False,
) -> tuple[dict, bool]:
    """Disk cache + Redis lock shared by every weather source (Stage 22, 27).

    ``params`` is the cache key material; non-default providers include a
    ``provider`` entry so their keys never collide with Open-Meteo keys.
    When ``force_refresh=True`` (Stage 27, ADR 0027), bypasses any existing
    cached file and atomically overwrites it with fresh upstream data.
    """
    cache_path = build_cache_path(
        params
    )

    CACHE_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True,
    )

    if not force_refresh:
        cached_payload = read_cached_payload(
            cache_path
        )

        if cached_payload is not None:
            return cached_payload, True

    redis_client = Redis.from_url(
        settings.weather_lock_redis_url,
        decode_responses=True,
    )

    lock = redis_client.lock(
        build_weather_lock_name(
            cache_path
        ),
        timeout=(
            settings
            .weather_lock_timeout_seconds
        ),
        blocking_timeout=(
            settings
            .weather_lock_blocking_timeout_seconds
        ),
    )

    acquired = False

    try:
        acquired = await lock.acquire()

        if not acquired:
            raise RuntimeError(
                "Timed out while waiting for "
                "the weather download lock"
            )

        if not force_refresh:
            cached_payload = read_cached_payload(
                cache_path
            )

            if cached_payload is not None:
                return cached_payload, True

        payload = await downloader(
            params
        )

        write_cached_payload_atomic(
            cache_path,
            payload,
        )

        return payload, False

    except (RedisError, OSError):
        # Redis is unreachable or timed out. redis-py raises RedisError
        # subclasses (NOT the builtin ConnectionError); OSError covers socket
        # level failures. Weather must stay available without the lock.
        if not force_refresh:
            cached_payload = read_cached_payload(cache_path)
            if cached_payload is not None:
                return cached_payload, True
        payload = await downloader(params)
        write_cached_payload_atomic(cache_path, payload)
        return payload, False

    finally:
        if acquired:
            try:
                await lock.release()
            except Exception:
                pass

        await redis_client.aclose()

def require_hourly_array(
    hourly: dict,
    name: str,
    expected_length: int,
) -> list:
    values = hourly.get(name)

    if values is None:
        raise RuntimeError(
            f"Open-Meteo response is missing variable: {name}"
        )

    if len(values) != expected_length:
        raise RuntimeError(
            f"Open-Meteo variable {name} has inconsistent length"
        )

    return values


def safe_float(
    value: object,
    variable_name: str,
    index: int,
) -> float:
    if value is None:
        raise RuntimeError(
            f"{variable_name} is missing at index {index}"
        )

    return float(value)

logger = logging.getLogger(__name__)


def to_utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        raise ValueError("to_utc requires an aware datetime")
    return value.astimezone(dt_timezone.utc)


def payload_timezone(payload: dict, city: CityConfig):
    """Fixed offset Open-Meteo applied when rendering local time strings.

    Open-Meteo returns one utc_offset_seconds per response and renders every
    hourly time string with it. Re-applying the same fixed offset is the exact
    inverse; ZoneInfo(city.timezone) is not, because on a DST fall-back day it
    maps two different instants to the same wall-clock string.
    """
    offset = payload.get("utc_offset_seconds")
    if offset is None:
        logger.warning(
            "Open-Meteo payload lacks utc_offset_seconds; falling back to "
            "ZoneInfo(%s). DST days may be mis-parsed.", city.timezone,
        )
        return ZoneInfo(city.timezone)
    return dt_timezone(timedelta(seconds=int(offset)))

def parse_weather_points(
    payload: dict,
    city: CityConfig,
) -> list[WeatherPoint]:
    hourly = payload.get("hourly")

    if not hourly:
        raise RuntimeError(
            "Open-Meteo response is missing hourly data"
        )

    times = hourly.get("time", [])
    expected_length = len(times)

    if expected_length == 0:
        raise RuntimeError(
            "Open-Meteo response is missing weather time points"
        )

    temperature = require_hourly_array(
        hourly,
        "temperature_2m",
        expected_length,
    )
    humidity = require_hourly_array(
        hourly,
        "relative_humidity_2m",
        expected_length,
    )
    wind_speed = require_hourly_array(
        hourly,
        "wind_speed_10m",
        expected_length,
    )
    ghi = require_hourly_array(
        hourly,
        "shortwave_radiation",
        expected_length,
    )
    direct = require_hourly_array(
        hourly,
        "direct_radiation",
        expected_length,
    )
    diffuse = require_hourly_array(
        hourly,
        "diffuse_radiation",
        expected_length,
    )
    dni = require_hourly_array(
        hourly,
        "direct_normal_irradiance",
        expected_length,
    )

    optional_series: dict[str, list] = {}
    for api_name, field_name in OPTIONAL_HOURLY_VARIABLES.items():
        values = hourly.get(api_name)
        if values is None:
            continue
        if len(values) != expected_length:
            raise RuntimeError(f"Open-Meteo variable {api_name} has inconsistent length")
        optional_series[field_name] = values
        
    tz = payload_timezone(payload, city)
    points: list[WeatherPoint] = []

    for index, timestamp_text in enumerate(times):
        # Open-Meteo returns local timestamps without an embedded UTC offset
        # when a timezone parameter is requested.
        timestamp = datetime.fromisoformat(timestamp_text).replace(tzinfo=tz)

        points.append(
            WeatherPoint(
                timestamp=timestamp,
                air_temperature_c=safe_float(
                    temperature[index],
                    "temperature_2m",
                    index,
                ),
                relative_humidity_percent=safe_float(
                    humidity[index],
                    "relative_humidity_2m",
                    index,
                ),
                wind_speed_m_s=safe_float(
                    wind_speed[index],
                    "wind_speed_10m",
                    index,
                ),
                ghi_w_m2=max(
                    0.0,
                    safe_float(
                        ghi[index],
                        "shortwave_radiation",
                        index,
                    ),
                ),
                direct_radiation_w_m2=max(
                    0.0,
                    safe_float(
                        direct[index],
                        "direct_radiation",
                        index,
                    ),
                ),
                diffuse_radiation_w_m2=max(
                    0.0,
                    safe_float(
                        diffuse[index],
                        "diffuse_radiation",
                        index,
                    ),
                ),
                dni_w_m2=max(
                    0.0,
                    safe_float(
                        dni[index],
                        "direct_normal_irradiance",
                        index,
                    ),
                ),
                **{
                    field: (None if values[index] is None else float(values[index]))
                    for field, values in optional_series.items()
                },
            )
        )

    return points


async def get_historical_weather(
    city: CityConfig,
    start_time_local: datetime,
    duration_minutes: int,
    extra_variables: tuple[str, ...] = (),
    source: str | None = None,
    *,
    force_refresh: bool = False,
    padding_hours: int = 1,
    max_gap_fill_steps: int = 0,
) -> WeatherTimeSeries:
    start_time = normalize_local_datetime(start_time_local, city.timezone)
    end_time = (to_utc(start_time) + timedelta(minutes=duration_minutes)).astimezone(
        ZoneInfo(city.timezone)
    )
    # ``source`` and ``force_refresh`` are forwarded only when non-default so patched
    # range functions with the Stage 21 signature keep working.
    extra_kwargs: dict = {}
    if source not in (None, DEFAULT_WEATHER_SOURCE):
        extra_kwargs["source"] = source
    if force_refresh:
        extra_kwargs["force_refresh"] = True
    if max_gap_fill_steps > 0:
        extra_kwargs["max_gap_fill_steps"] = max_gap_fill_steps
    return await get_historical_weather_range(
        city=city,
        start_time_local=start_time,
        end_time_local=end_time,
        padding_hours=padding_hours,
        extra_variables=extra_variables,
        **extra_kwargs,
    )

async def get_historical_weather_range(
    *,
    city: CityConfig,
    start_time_local: datetime,
    end_time_local: datetime,
    padding_hours: int = 1,
    require_window_coverage: bool = True,
    extra_variables: tuple[str, ...] = (),
    source: str | None = None,
    force_refresh: bool = False,
    max_gap_fill_steps: int = 0,
) -> WeatherTimeSeries:
    """Fetch, normalise and validate an hourly series for a local time range.

    ``source`` selects the public data source (ADR 0022); None means ERA5 via
    Open-Meteo, whose request parameters and cache keys are those of Stage 21.
    ``require_window_coverage=True`` (default) rejects any response that does
    not fully bracket ``[start, end]`` or that has a gap inside it. Callers
    that prefetch a long range and slice it later (monthly analysis) pass
    ``False``; each slice then enforces coverage for its own window.
    """
    start_time = normalize_local_datetime(
        start_time_local,
        city.timezone,
    )

    end_time = normalize_local_datetime(
        end_time_local,
        city.timezone,
    )

    if end_time <= start_time:
        raise ValueError(
            "end_time_local must be after start_time_local"
        )

    provider = get_provider(source)
    is_default_source = provider.descriptor.id == DEFAULT_WEATHER_SOURCE
    label = provider.descriptor.short_label
    extra_variables = tuple(extra_variables)

    provider.validate_window(start_time, end_time)

    query_start = start_time - timedelta(hours=padding_hours)
    query_end = end_time + timedelta(hours=padding_hours)

    params = provider.build_params(city, query_start, query_end, extra_variables)
    exact_cache_path = build_cache_path(params)
    req_start_iso, req_end_iso = params_dates(params)

    # Stage 28 (ADR 0028): If exact cache key misses and force_refresh is False, attempt to
    # slice directly from a covering monthly/7-day cached payload recorded in weather_catalog.
    if (
        not force_refresh
        and (not is_default_source or request_open_meteo is _DEFAULT_REQUEST_OPEN_METEO)
        and read_cached_payload(exact_cache_path) is None
        and req_start_iso
        and req_end_iso
    ):
        for candidate_path in find_covering_cached_payloads(
            CACHE_DIRECTORY,
            city_id=city.id,
            source_id=provider.descriptor.id,
            start_date=date.fromisoformat(req_start_iso),
            end_date=date.fromisoformat(req_end_iso),
            extra_variables=extra_variables,
            latitude=city.latitude,
            longitude=city.longitude,
        ):
            superset_payload = read_cached_payload(candidate_path)
            if superset_payload is None:
                continue
            try:
                superset_raw = provider.parse(superset_payload, city)
                superset_cleaned, superset_quality = normalize_timeline(
                    superset_raw,
                    expected_step_seconds=DEFAULT_STEP_SECONDS,
                )
                if max_gap_fill_steps > 0:
                    superset_cleaned, superset_quality = fill_short_gaps(
                        superset_cleaned,
                        superset_quality,
                        max_missing_steps=max_gap_fill_steps,
                    )
                if require_window_coverage:
                    ensure_window_covered(
                        superset_cleaned,
                        window_start=start_time,
                        window_end=end_time,
                        step_seconds=superset_quality.expected_step_seconds,
                        label=f"{label} weather for {city.name}",
                    )
                sliced_pts = [
                    pt for pt in superset_cleaned if query_start <= pt.timestamp <= query_end
                ]
                if len(sliced_pts) < 2:
                    continue
                _, sliced_quality = normalize_timeline(
                    sliced_pts,
                    expected_step_seconds=DEFAULT_STEP_SECONDS,
                )
                if max_gap_fill_steps > 0 and superset_quality.notes:
                    fill_notes = [n for n in superset_quality.notes if "linearly interpolated" in n]
                    if fill_notes:
                        sliced_quality = sliced_quality.model_copy(
                            update={"notes": [*sliced_quality.notes, *fill_notes]}
                        )
                digest = payload_sha256(superset_payload)
                return WeatherTimeSeries(
                    city=city_to_response(city),
                    requested_start_time=start_time,
                    requested_end_time=end_time,
                    points=sliced_pts,
                    source=provider.source_metadata(
                        superset_payload,
                        city,
                        from_cache=True,
                        payload_sha256=digest,
                        quality=sliced_quality,
                        extra_variables=extra_variables,
                    ),
                )
            except Exception:  # noqa: BLE001
                continue

    refresh_kwargs = {"force_refresh": True} if force_refresh else {}
    if is_default_source:
        payload, from_cache = await request_open_meteo(params, **refresh_kwargs)
    else:
        payload, from_cache = await request_cached_payload(
            params, provider.download, **refresh_kwargs
        )

    raw_points = provider.parse(payload, city)

    raw_cleaned_points, raw_quality = normalize_timeline(
        raw_points,
        expected_step_seconds=DEFAULT_STEP_SECONDS,  # hourly data was requested; never infer
    )
    if max_gap_fill_steps > 0:
        cleaned_points, quality = fill_short_gaps(
            raw_cleaned_points,
            raw_quality,
            max_missing_steps=max_gap_fill_steps,
        )
    else:
        cleaned_points, quality = raw_cleaned_points, raw_quality

    if require_window_coverage:
        ensure_window_covered(
            cleaned_points,
            window_start=start_time,
            window_end=end_time,
            step_seconds=quality.expected_step_seconds,
            label=f"{label} weather for {city.name}",
        )

    selected_points = [
        point
        for point in cleaned_points
        if query_start <= point.timestamp <= query_end
    ]

    if not require_window_coverage and len(selected_points) < 2:
        raise WeatherInsufficientCoverageError(
            f"{label} returned fewer than two weather points for "
            f"{city.name} between {query_start.isoformat()} and "
            f"{query_end.isoformat()}"
        )

    digest = payload_sha256(payload)
    _record_catalog(
        params=params, city=city, source_id=provider.descriptor.id,
        points=raw_cleaned_points, quality=raw_quality, digest=digest,
        from_cache=from_cache, extra_variables=extra_variables,
    )
    if force_refresh and not from_cache and req_start_iso and req_end_iso:
        try:
            evict_overlapping_subwindow_caches(
                CACHE_DIRECTORY,
                city_id=city.id,
                source_id=provider.descriptor.id,
                refreshed_cache_path=exact_cache_path,
                start_date=date.fromisoformat(req_start_iso),
                end_date=date.fromisoformat(req_end_iso),
            )
        except Exception:  # noqa: BLE001
            logger.warning("Could not evict overlapping weather sub-window caches", exc_info=True)

    return WeatherTimeSeries(
        city=city_to_response(city),
        requested_start_time=start_time,
        requested_end_time=end_time,
        points=selected_points,
        source=provider.source_metadata(
            payload, city, from_cache=from_cache, payload_sha256=digest,
            quality=quality, extra_variables=extra_variables,
        ),
    )


def _record_catalog(*, params, city, source_id, points, quality, digest, from_cache,
                    extra_variables) -> None:
    """Best effort: the catalog must never fail a weather request (ADR 0022)."""
    try:
        record_catalog_entry(
            build_cache_path(params), source_id=source_id, city_id=city.id, params=params,
            points=points, quality=quality, payload_digest=digest,
            from_cache=from_cache, extra_variables=extra_variables,
            latitude=city.latitude, longitude=city.longitude, elevation_m=city.elevation_m,
        )
    except Exception:  # noqa: BLE001
        logger.warning("Could not record weather catalog entry", exc_info=True)

def slice_weather_time_series(
    *,
    weather: WeatherTimeSeries,
    start_time_local: datetime,
    duration_minutes: int,
    padding_hours: int = 1,
    max_gap_fill_steps: int = 0,
) -> WeatherTimeSeries:
    """Cut a padded sub-series and enforce coverage of the exposure window."""
    start_time = normalize_local_datetime(
        start_time_local,
        weather.city.timezone,
    )

    end_time = (to_utc(start_time) + timedelta(minutes=duration_minutes)).astimezone(
        ZoneInfo(weather.city.timezone)
    )

    points = weather.points
    source_meta = weather.source
    step_seconds = (
        source_meta.quality.expected_step_seconds
        if source_meta.quality is not None
        else DEFAULT_STEP_SECONDS
    )
    if max_gap_fill_steps > 0:
        base_quality = (
            source_meta.quality
            if source_meta.quality is not None
            else normalize_timeline(points, expected_step_seconds=step_seconds)[1]
        )
        filled_pts, filled_quality = fill_short_gaps(
            points,
            base_quality,
            max_missing_steps=max_gap_fill_steps,
        )
        if len(filled_pts) != len(points):
            points = filled_pts
            source_meta = source_meta.model_copy(update={"quality": filled_quality})

    # Validate against the FULL prefetched series first, so that a window
    # outside the data reports "does not cover" rather than "fewer than two".
    ensure_window_covered(
        points,
        window_start=start_time,
        window_end=end_time,
        step_seconds=step_seconds,
        label="Prefetched weather",
    )

    query_start = start_time - timedelta(hours=padding_hours)
    query_end = end_time + timedelta(hours=padding_hours)

    selected_points = [
        point
        for point in points
        if query_start <= point.timestamp <= query_end
    ]

    return WeatherTimeSeries(
        city=weather.city,
        requested_start_time=start_time,
        requested_end_time=end_time,
        points=selected_points,
        source=source_meta,
    )

async def download_open_meteo_payload(
    params: dict[str, str | float],
) -> dict:
    async with httpx.AsyncClient(
        timeout=httpx.Timeout(60.0),
    ) as client:
        response = await client.get(
            OPEN_METEO_ARCHIVE_URL,
            params=params,
        )

    if response.status_code != 200:
        try:
            error_body = response.json()
            reason = error_body.get(
                "reason",
                response.text,
            )
        except ValueError:
            reason = response.text

        raise RuntimeError(
            "Open-Meteo request failed: "
            f"HTTP {response.status_code}: "
            f"{reason}"
        )

    return response.json()
```

### File: `backend/app/services/weather_catalog.py`
```python
"""Weather cache catalog (Stage 22, ADR 0022).

Every cached payload ``<digest>.json`` may have a sidecar ``<digest>.meta.json``
describing what it contains (source, site, dates, variables, quality). The
sidecar is written by the process that holds the payload, never shared between
writers, and replaced atomically, so no database table or lock is needed.
"""

from __future__ import annotations

import json
import os
from collections.abc import Iterable, Sequence
from datetime import date, datetime, timezone
from pathlib import Path
from uuid import uuid4

from app.schemas.weather import WeatherPoint, WeatherQualityReport

CATALOG_FORMAT = 1
SIDECAR_SUFFIX = ".meta.json"
DEFAULT_SOURCE_ID = "open_meteo_era5"


def sidecar_path(cache_path: Path) -> Path:
    return cache_path.with_name(f"{cache_path.stem}{SIDECAR_SUFFIX}")


def _iso_date(value: object) -> str | None:
    if value is None:
        return None
    text = str(value)
    if len(text) == 8 and text.isdigit():  # NASA POWER YYYYMMDD
        return date(int(text[:4]), int(text[4:6]), int(text[6:])).isoformat()
    return text


def params_dates(params: dict) -> tuple[str | None, str | None]:
    """(start, end) ISO dates of the request, for either provider's parameter names."""
    return (_iso_date(params.get("start_date", params.get("start"))),
            _iso_date(params.get("end_date", params.get("end"))))


def _write_atomic(path: Path, payload: dict) -> None:
    temporary = path.with_name(f"{path.name}.{uuid4().hex}.tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    os.replace(temporary, path)


def record_catalog_entry(
    cache_path: Path,
    *,
    source_id: str,
    city_id: str,
    params: dict,
    points: Sequence[WeatherPoint],
    quality: WeatherQualityReport,
    payload_digest: str,
    from_cache: bool,
    extra_variables: Iterable[str],
    latitude: float | None = None,
    longitude: float | None = None,
    elevation_m: float | None = None,
) -> dict | None:
    """Write the sidecar after a download. Cache hits never write (older files are
    indexed by scripts/backfill_weather_catalog.py), so reading a cache has no side effects."""
    if not cache_path.exists():
        return None
    side = sidecar_path(cache_path)
    if from_cache:
        return None
    start, end = params_dates(params)
    entry = {
        "catalog_format": CATALOG_FORMAT,
        "cache_file": cache_path.name,
        "source": source_id,
        "city_id": city_id,
        "start_date": start,
        "end_date": end,
        "variables": sorted(set(extra_variables)),
        "payload_sha256": payload_digest,
        "point_count": len(points),
        "gap_count": len(quality.gaps),
        "missing_steps": sum(gap.missing_steps for gap in quality.gaps),
        "first_timestamp": None if quality.first_timestamp is None else quality.first_timestamp.isoformat(),
        "last_timestamp": None if quality.last_timestamp is None else quality.last_timestamp.isoformat(),
        "byte_size": cache_path.stat().st_size,
        "recorded_at": datetime.now(timezone.utc).isoformat(),
    }
    if latitude is not None:
        entry["latitude"] = float(latitude)
    if longitude is not None:
        entry["longitude"] = float(longitude)
    if elevation_m is not None:
        entry["elevation_m"] = float(elevation_m)
    _write_atomic(side, entry)
    return entry


def _is_payload(path: Path) -> bool:
    return path.suffix == ".json" and not path.name.endswith(SIDECAR_SUFFIX)


def list_catalog(
    directory: Path,
    *,
    city_id: str | None = None,
    source: str | None = None,
) -> tuple[list[dict], int]:
    """Entries matching the filters and the number of payloads without a sidecar."""
    if not directory.exists():
        return [], 0
    entries: list[dict] = []
    indexed: set[str] = set()
    for side in directory.glob(f"*{SIDECAR_SUFFIX}"):
        try:
            entry = json.loads(side.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        indexed.add(str(entry.get("cache_file")))
        if not (directory / str(entry.get("cache_file"))).exists():
            continue  # payload removed by hand; ignore the stale sidecar
        if city_id and entry.get("city_id") != city_id:
            continue
        if source and entry.get("source", DEFAULT_SOURCE_ID) != source:
            continue
        entries.append(entry)
    unindexed = sum(1 for path in directory.glob("*.json") if _is_payload(path) and path.name not in indexed)
    entries.sort(key=lambda e: (str(e.get("city_id")), str(e.get("source")), str(e.get("start_date"))))
    return entries, unindexed


def find_covering_cached_payloads(
    directory: Path,
    *,
    city_id: str,
    source_id: str,
    start_date: date,
    end_date: date,
    extra_variables: Iterable[str],
    latitude: float | None = None,
    longitude: float | None = None,
) -> list[Path]:
    """Return cached payload paths whose date span and variable set cover the requested window.

    Ordered newest-first by ``recorded_at`` so freshly prefetched monthly or ``recent_7d``
    payloads satisfy single-day or sub-window queries with zero upstream HTTP downloads (Stage 28).
    """
    if not directory.exists():
        return []
    needed_vars = set(extra_variables)
    start_iso = start_date.isoformat()
    end_iso = end_date.isoformat()
    matches: list[tuple[str, int, Path]] = []

    for side in directory.glob(f"*{SIDECAR_SUFFIX}"):
        try:
            entry = json.loads(side.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if entry.get("city_id") != city_id:
            continue
        if entry.get("source", DEFAULT_SOURCE_ID) != source_id:
            continue
        if latitude is not None and entry.get("latitude") is not None:
            if abs(float(entry["latitude"]) - float(latitude)) > 1e-4:
                continue
        if longitude is not None and entry.get("longitude") is not None:
            if abs(float(entry["longitude"]) - float(longitude)) > 1e-4:
                continue
        entry_vars = set(entry.get("variables") or ())
        if not needed_vars.issubset(entry_vars):
            continue
        entry_start = entry.get("start_date")
        entry_end = entry.get("end_date")
        if not isinstance(entry_start, str) or not isinstance(entry_end, str):
            continue
        if not (entry_start <= start_iso and entry_end >= end_iso):
            continue
        payload_path = directory / str(entry.get("cache_file") or "")
        if not payload_path.is_file():
            continue
        matches.append(
            (
                str(entry.get("recorded_at") or ""),
                int(entry.get("point_count") or 0),
                payload_path,
            )
        )

    matches.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [item[2] for item in matches]


def evict_overlapping_subwindow_caches(
    directory: Path,
    *,
    city_id: str,
    source_id: str,
    refreshed_cache_path: Path,
    start_date: date,
    end_date: date,
) -> int:
    """Remove stale narrower cached sub-windows superseded by a ``force_refresh=True`` download."""
    if not directory.exists():
        return 0
    start_iso = start_date.isoformat()
    end_iso = end_date.isoformat()
    evicted = 0

    for side in list(directory.glob(f"*{SIDECAR_SUFFIX}")):
        try:
            entry = json.loads(side.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        cache_file = str(entry.get("cache_file") or "")
        if not cache_file or cache_file == refreshed_cache_path.name:
            continue
        if entry.get("city_id") != city_id or entry.get("source", DEFAULT_SOURCE_ID) != source_id:
            continue
        entry_start = entry.get("start_date")
        entry_end = entry.get("end_date")
        if not isinstance(entry_start, str) or not isinstance(entry_end, str):
            continue
        # Evict any narrower or equal sub-window enclosed by the newly refreshed range.
        if entry_start >= start_iso and entry_end <= end_iso:
            payload_path = directory / cache_file
            try:
                payload_path.unlink(missing_ok=True)
                side.unlink(missing_ok=True)
                evicted += 1
            except OSError:
                continue
    return evicted

```

### File: `backend/app/services/weather_comparison.py`
```python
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

```

### File: `backend/app/services/weather_interpolation.py`
```python
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

import numpy as np

from app.schemas.environment import EnvironmentAssumptions
from app.schemas.simulation import EnvironmentInput
from app.schemas.weather import WeatherTimeSeries
from app.services.environment_model import (
    CLOUD_COVER,
    LONGWAVE_DOWN,
    SOIL_TEMPERATURE,
    derive_environment,
    required_weather_variables,
    sky_temperature_c,
)
from app.services.ground_surface import integrate_force_restore_ground_series
from app.services.solar_position import solar_altitude_deg
from app.services.weather_quality import (
    WeatherInsufficientCoverageError,
    WeatherMissingVariableError,
)


BOUNDS_TOLERANCE_SECONDS = 1e-6

_POINT_FIELD = {
    CLOUD_COVER: "cloud_cover_percent",
    SOIL_TEMPERATURE: "soil_temperature_c",
    LONGWAVE_DOWN: "longwave_down_w_m2",
}


class InterpolationOutOfRangeError(WeatherInsufficientCoverageError):
    code = "WEATHER_INTERPOLATION_OUT_OF_RANGE"


@dataclass
class WeatherInterpolator:
    relative_seconds: np.ndarray
    temperatures: np.ndarray
    humidities: np.ndarray
    wind_speeds: np.ndarray
    ghi_values: np.ndarray
    assumptions: EnvironmentAssumptions = field(default_factory=EnvironmentAssumptions)
    dni_values: np.ndarray | None = None
    dhi_values: np.ndarray | None = None
    # Stage 11 (instantaneous variables, linear interpolation)
    cloud_values: np.ndarray | None = None
    soil_values: np.ndarray | None = None
    # Stage 25 (ADR 0025): site elevation in metres (used only when account_for_elevation_pressure=True).
    elevation_m: float | None = None
    # Stage 26 (ADR 0026): reanalysis downwelling longwave irradiance [W/m^2].
    longwave_values: np.ndarray | None = None
    # Stage 28 (ADR 0028): site coordinates & UTC start time (used only when account_for_solar_altitude=True).
    latitude_deg: float | None = None
    longitude_deg: float | None = None
    start_timestamp_utc: datetime | None = None
    # Stage 34 (ADR 0034): pre-integrated Deardorff (1978) force-restore ground temperature trajectory.
    _ground_grid_seconds: np.ndarray | None = field(default=None, init=False, repr=False)
    _ground_grid_temperatures: np.ndarray | None = field(default=None, init=False, repr=False)

    def __post_init__(self) -> None:
        arrays = [self.relative_seconds, self.temperatures, self.humidities, self.wind_speeds, self.ghi_values]
        arrays += [
            a
            for a in (
                self.dni_values,
                self.dhi_values,
                self.cloud_values,
                self.soil_values,
                self.longwave_values,
            )
            if a is not None
        ]

        if len({len(a) for a in arrays}) != 1:
            raise ValueError("All interpolation arrays must have the same length")
        if len(self.relative_seconds) < 2:
            raise WeatherInsufficientCoverageError("Interpolation requires at least two weather points")
        if not np.all(np.diff(self.relative_seconds) > 0):
            raise ValueError("relative_seconds must be strictly increasing")

        required = required_weather_variables(self.assumptions)
        if CLOUD_COVER in required and self.cloud_values is None:
            raise WeatherMissingVariableError(
                "cloud_cover is required but was not provided",
                context={"variable": CLOUD_COVER},
            )
        if SOIL_TEMPERATURE in required and self.soil_values is None:
            raise WeatherMissingVariableError(
                "soil temperature is required but was not provided",
                context={"variable": SOIL_TEMPERATURE},
            )
        if self.assumptions.sky_temperature_method == "reanalysis_longwave" and self.longwave_values is None:
            raise WeatherMissingVariableError(
                "longwave_down_w_m2 is required by sky_temperature_method='reanalysis_longwave' "
                "(available on weather_source='nasa_power')",
                context={"variable": LONGWAVE_DOWN},
            )
        if (
            self.assumptions.ground_model == "force_restore"
            and self.assumptions.mean_radiant_temperature_method == "ground_energy_balance"
            and self.soil_values is not None
        ):
            n = len(self.relative_seconds)
            sky_series = np.asarray(
                [
                    sky_temperature_c(
                        air_temperature_c=float(self.temperatures[i]),
                        relative_humidity_percent=float(self.humidities[i]),
                        cloud_cover_percent=(
                            None if self.cloud_values is None else float(self.cloud_values[i])
                        ),
                        assumptions=self.assumptions,
                        longwave_down_w_m2=(
                            None if self.longwave_values is None else float(self.longwave_values[i])
                        ),
                    )
                    for i in range(n)
                ],
                dtype=float,
            )
            scaled_wind = np.maximum(0.0, self.wind_speeds) * self.assumptions.wind_speed_scaling_factor
            self._ground_grid_seconds, self._ground_grid_temperatures = (
                integrate_force_restore_ground_series(
                    time_seconds=self.relative_seconds,
                    air_c=self.temperatures,
                    sky_c=sky_series,
                    ghi_w_m2=self.ghi_values,
                    wind_speed_m_s=scaled_wind,
                    soil_c=self.soil_values,
                    albedo=self.assumptions.ground_albedo,
                    emissivity=self.assumptions.ground_emissivity,
                    conductance_w_m2k=self.assumptions.ground_soil_conductance_w_m2k,
                )
            )

    @property
    def t_min(self) -> float:
        return float(self.relative_seconds[0])

    @property
    def t_max(self) -> float:
        return float(self.relative_seconds[-1])

    def ensure_covers(self, start_seconds: float, end_seconds: float) -> None:
        if (
            start_seconds < self.t_min - BOUNDS_TOLERANCE_SECONDS
            or end_seconds > self.t_max + BOUNDS_TOLERANCE_SECONDS
        ):
            raise WeatherInsufficientCoverageError(
                "Weather data cover "
                f"[{self.t_min:.0f} s, {self.t_max:.0f} s] relative to the "
                "requested start, but the simulation requires "
                f"[{start_seconds:.0f} s, {end_seconds:.0f} s]",
                context={
                    "available_start_seconds": f"{self.t_min:.0f}",
                    "available_end_seconds": f"{self.t_max:.0f}",
                    "required_start_seconds": f"{start_seconds:.0f}",
                    "required_end_seconds": f"{end_seconds:.0f}",
                },
            )

    @staticmethod
    def _optional_array(weather: WeatherTimeSeries, variable: str, required: bool) -> np.ndarray | None:
        name = _POINT_FIELD[variable]
        values = [getattr(p, name, None) for p in weather.points]
        if all(v is None for v in values):
            if required:
                raise WeatherMissingVariableError(
                    f"{variable} is required by the selected environment assumptions but is missing",
                    context={"variable": variable},
                )
            return None
        if any(v is None for v in values):
            if required:
                raise WeatherMissingVariableError(
                    f"{variable} has missing values inside the simulated window",
                    context={"variable": variable},
                )
            return None
        return np.asarray(values, dtype=float)

    @classmethod
    def from_series(
        cls,
        weather: WeatherTimeSeries,
        *,
        check_requested_window: bool = True,
        assumptions: EnvironmentAssumptions | None = None,
    ) -> "WeatherInterpolator":
        assumptions = assumptions or EnvironmentAssumptions()
        required = required_weather_variables(assumptions)
        needs_longwave = assumptions.sky_temperature_method == "reanalysis_longwave"
        start_time = weather.requested_start_time

        interpolator = cls(
            relative_seconds=np.asarray(
                [p.timestamp.timestamp() - start_time.timestamp() for p in weather.points], dtype=float
            ),
            temperatures=np.asarray([p.air_temperature_c for p in weather.points], dtype=float),
            humidities=np.asarray([p.relative_humidity_percent for p in weather.points], dtype=float),
            wind_speeds=np.asarray([p.wind_speed_m_s for p in weather.points], dtype=float),
            ghi_values=np.asarray([p.ghi_w_m2 for p in weather.points], dtype=float),
            assumptions=assumptions,
            dni_values=np.asarray([p.dni_w_m2 for p in weather.points], dtype=float),
            dhi_values=np.asarray([p.diffuse_radiation_w_m2 for p in weather.points], dtype=float),
            cloud_values=cls._optional_array(weather, CLOUD_COVER, CLOUD_COVER in required),
            soil_values=cls._optional_array(weather, SOIL_TEMPERATURE, SOIL_TEMPERATURE in required),
            elevation_m=float(weather.city.elevation_m),
            longwave_values=cls._optional_array(weather, LONGWAVE_DOWN, needs_longwave),
            latitude_deg=float(weather.city.latitude),
            longitude_deg=float(weather.city.longitude),
            start_timestamp_utc=(
                start_time.astimezone(timezone.utc)
                if start_time.tzinfo is not None
                else start_time.replace(tzinfo=timezone.utc)
            ),
        )

        if check_requested_window:
            interpolator.ensure_covers(
                0.0, weather.requested_end_time.timestamp() - start_time.timestamp()
            )
        return interpolator

    def _check_bounds(self, elapsed_seconds: float) -> None:
        if (
            elapsed_seconds < self.t_min - BOUNDS_TOLERANCE_SECONDS
            or elapsed_seconds > self.t_max + BOUNDS_TOLERANCE_SECONDS
        ):
            raise InterpolationOutOfRangeError(
                f"Requested time {elapsed_seconds:.3f} s is outside the "
                f"weather data range [{self.t_min:.0f} s, {self.t_max:.0f} s]",
                context={
                    "requested_seconds": f"{elapsed_seconds:.3f}",
                    "available_start_seconds": f"{self.t_min:.0f}",
                    "available_end_seconds": f"{self.t_max:.0f}",
                },
            )

    def _interpolate(self, values: np.ndarray, elapsed_seconds: float) -> float:
        return float(np.interp(elapsed_seconds, self.relative_seconds, values))

    def _interpolate_optional(self, values: np.ndarray | None, elapsed_seconds: float) -> float | None:
        return None if values is None else self._interpolate(values, elapsed_seconds)

    def _interpolate_radiation(self, values: np.ndarray, elapsed_seconds: float) -> float:
        if self.assumptions.radiation_time_convention == "instantaneous_linear":
            return self._interpolate(values, elapsed_seconds)
        index = int(np.searchsorted(self.relative_seconds, elapsed_seconds, side="left"))
        index = min(max(index, 0), len(values) - 1)
        return float(values[index])

    def environment_at(self, elapsed_seconds: float) -> EnvironmentInput:
        self._check_bounds(elapsed_seconds)
        inst_alt_deg: float | None = None
        if (
            (
                self.assumptions.account_for_solar_altitude
                or self.assumptions.urban_canyon_aspect_ratio is not None
            )
            and self.start_timestamp_utc is not None
            and self.latitude_deg is not None
            and self.longitude_deg is not None
        ):
            inst_alt_deg = solar_altitude_deg(
                self.latitude_deg,
                self.longitude_deg,
                self.start_timestamp_utc + timedelta(seconds=float(elapsed_seconds)),
            )
        alt_deg = inst_alt_deg if self.assumptions.account_for_solar_altitude else None
        ground_override: float | None = None
        if (
            self._ground_grid_seconds is not None
            and self._ground_grid_temperatures is not None
        ):
            ground_override = float(
                np.interp(elapsed_seconds, self._ground_grid_seconds, self._ground_grid_temperatures)
            )
        return derive_environment(
            air_temperature_c=self._interpolate(self.temperatures, elapsed_seconds),
            relative_humidity_percent=self._interpolate(self.humidities, elapsed_seconds),
            wind_speed_m_s=self._interpolate(self.wind_speeds, elapsed_seconds),
            ghi_w_m2=self._interpolate_radiation(self.ghi_values, elapsed_seconds),
            direct_normal_irradiance_w_m2=(
                None if self.dni_values is None
                else self._interpolate_radiation(self.dni_values, elapsed_seconds)
            ),
            diffuse_horizontal_irradiance_w_m2=(
                None if self.dhi_values is None
                else self._interpolate_radiation(self.dhi_values, elapsed_seconds)
            ),
            cloud_cover_percent=self._interpolate_optional(self.cloud_values, elapsed_seconds),
            soil_temperature_c=self._interpolate_optional(self.soil_values, elapsed_seconds),
            longwave_down_w_m2=(
                None if self.longwave_values is None
                else self._interpolate_radiation(self.longwave_values, elapsed_seconds)
            ),
            assumptions=self.assumptions,
            elevation_m=self.elevation_m,
            solar_altitude_deg=alt_deg,
            ground_surface_temperature_override_c=ground_override,
            canyon_solar_altitude_deg=inst_alt_deg,
        )

```

### File: `backend/app/services/weather_prefetch.py`
```python
"""On-demand and scheduled weather prefetch & refresh (Stage 22, 24 & 26, ADR 0022/0024/0026).

A prefetch warms the cache entries that global batches, optimizations and
surrogate datasets request: one call per (site, month) with the monthly window
``[month start, next month start + start hour + duration]`` and the optional
variables of the chosen environment preset. Stage 24 adds immediate on-demand
refresh for both ``latest_complete_month`` and ``recent_7d`` rolling windows.
Stage 26 adds atomic file-backed runtime schedule overrides so the Web UI can
toggle and configure scheduled Celery Beat refreshes without editing ``.env``.
"""

from __future__ import annotations

import csv
import io
import json
import os
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from uuid import uuid4

from app.core.cities import get_city
from app.core.config import BACKEND_DIRECTORY, settings
from app.schemas.environment import DEFAULT_WEATHER_SOURCE, WEATHER_SOURCE_IDS, preset_assumptions
from app.schemas.weather import WeatherTimeSeries
from app.schemas.weather_pipeline import (
    MAX_ON_DEMAND_REFRESH_ITEMS,
    WEATHER_BEAT_POLL_SECONDS,
    WeatherPrefetchCreate,
    WeatherPrefetchItem,
    WeatherRefreshConfigResponse,
    WeatherRefreshConfigUpdate,
    WeatherRefreshCreate,
    WeatherRefreshResponse,
)
from app.services.climate_adaptation import get_next_month_start
from app.services.environment_model import required_weather_variables
from app.services.weather import get_historical_weather_range
from app.services.weather_quality import WeatherDataError
from app.services.weather_sources import get_provider, list_descriptors

DEFAULT_REFRESH_FALLBACK_CITIES: tuple[str, ...] = (
    "dubai",
    "guangzhou",
    "phoenix",
    "singapore",
)
RECENT_REFRESH_WINDOW_DAYS = 7
REFRESH_CONFIG_PATH: Path = BACKEND_DIRECTORY / "data" / "sites" / "weather_refresh_config.json"
REFRESH_STATE_PATH: Path = BACKEND_DIRECTORY / "data" / "sites" / "weather_refresh_state.json"

WEATHER_HISTORY_CSV_HEADERS: list[str] = [
    "timestamp",
    "city_id",
    "source_id",
    "air_temperature_c",
    "relative_humidity_percent",
    "wind_speed_m_s",
    "ghi_w_m2",
    "direct_radiation_w_m2",
    "diffuse_radiation_w_m2",
    "dni_w_m2",
    "cloud_cover_percent",
    "soil_temperature_c",
    "longwave_down_w_m2",
]


@dataclass(frozen=True)
class EffectiveRefreshSchedule:
    enabled: bool
    interval_seconds: int
    city_ids: list[str]
    sources: list[str]
    override_active: bool


def load_refresh_schedule_override(path: Path | None = None) -> WeatherRefreshConfigUpdate | None:
    target = path if path is not None else REFRESH_CONFIG_PATH
    if not target.exists():
        return None
    try:
        raw = json.loads(target.read_text(encoding="utf-8"))
        return WeatherRefreshConfigUpdate.model_validate(raw)
    except (OSError, ValueError, KeyError):
        return None


def save_refresh_schedule_override(
    update: WeatherRefreshConfigUpdate,
    *,
    path: Path | None = None,
) -> WeatherRefreshConfigUpdate:
    for city_id in update.configured_city_ids:
        get_city(city_id)
    target = path if path is not None else REFRESH_CONFIG_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = update.model_dump(mode="json")
    temp = target.with_name(f"{target.name}.{uuid4().hex}.tmp")
    temp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temp, target)
    return update


def effective_refresh_schedule(path: Path | None = None) -> EffectiveRefreshSchedule:
    override = load_refresh_schedule_override(path)
    if override is not None:
        return EffectiveRefreshSchedule(
            enabled=override.scheduled_enabled,
            interval_seconds=override.interval_seconds,
            city_ids=list(override.configured_city_ids),
            sources=list(override.configured_sources),
            override_active=True,
        )
    return EffectiveRefreshSchedule(
        enabled=settings.WEATHER_REFRESH_ENABLED,
        interval_seconds=settings.WEATHER_REFRESH_INTERVAL_SECONDS,
        city_ids=settings.weather_refresh_city_list,
        sources=settings.weather_refresh_source_list,
        override_active=False,
    )


def _resolve_state_path(state_path: Path | None, config_path: Path | None = None) -> Path:
    if state_path is not None:
        return state_path
    base = config_path if config_path is not None else REFRESH_CONFIG_PATH
    return base.with_name("weather_refresh_state.json")


def load_last_scheduled_refresh_at(
    state_path: Path | None = None,
    *,
    config_path: Path | None = None,
) -> datetime | None:
    target = _resolve_state_path(state_path, config_path)
    if not target.exists():
        return None
    try:
        raw = json.loads(target.read_text(encoding="utf-8"))
        stamp = raw.get("last_scheduled_refresh_at")
        if not isinstance(stamp, str) or not stamp:
            return None
        parsed = datetime.fromisoformat(stamp)
        return parsed if parsed.tzinfo is not None else parsed.replace(tzinfo=timezone.utc)
    except (OSError, ValueError, TypeError):
        return None


def save_last_scheduled_refresh_at(
    refreshed_at: datetime,
    *,
    state_path: Path | None = None,
    config_path: Path | None = None,
) -> None:
    target = _resolve_state_path(state_path, config_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    utc_value = (
        refreshed_at.astimezone(timezone.utc)
        if refreshed_at.tzinfo is not None
        else refreshed_at.replace(tzinfo=timezone.utc)
    )
    temp = target.with_name(f"{target.name}.{uuid4().hex}.tmp")
    temp.write_text(
        json.dumps({"last_scheduled_refresh_at": utc_value.isoformat()}, indent=2),
        encoding="utf-8",
    )
    os.replace(temp, target)


def is_scheduled_refresh_due(
    now: datetime,
    interval_seconds: int,
    last_refresh_at: datetime | None,
) -> bool:
    if last_refresh_at is None:
        return True
    elapsed = (now.astimezone(timezone.utc) - last_refresh_at.astimezone(timezone.utc)).total_seconds()
    return elapsed >= max(60, int(interval_seconds))


def export_weather_history_csv(series: WeatherTimeSeries) -> str:
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(WEATHER_HISTORY_CSV_HEADERS)
    source_id = series.source.source_id or DEFAULT_WEATHER_SOURCE
    for pt in series.points:
        writer.writerow([
            pt.timestamp.isoformat(),
            series.city.id,
            source_id,
            pt.air_temperature_c,
            pt.relative_humidity_percent,
            pt.wind_speed_m_s,
            pt.ghi_w_m2,
            pt.direct_radiation_w_m2,
            pt.diffuse_radiation_w_m2,
            pt.dni_w_m2,
            "" if pt.cloud_cover_percent is None else pt.cloud_cover_percent,
            "" if pt.soil_temperature_c is None else pt.soil_temperature_c,
            "" if pt.longwave_down_w_m2 is None else pt.longwave_down_w_m2,
        ])
    return output.getvalue()


def export_weather_history_parquet(series: WeatherTimeSeries) -> bytes:
    """Serialize cleaned hourly weather points to Apache Parquet with Zstandard compression (Stage 36, ADR 0036)."""
    import pandas as pd

    source_id = series.source.source_id or DEFAULT_WEATHER_SOURCE
    digest = series.source.payload_sha256
    rows = [
        {
            "timestamp": pt.timestamp.isoformat(),
            "city_id": series.city.id,
            "source_id": source_id,
            "air_temperature_c": float(pt.air_temperature_c),
            "relative_humidity_percent": float(pt.relative_humidity_percent),
            "wind_speed_m_s": float(pt.wind_speed_m_s),
            "ghi_w_m2": float(pt.ghi_w_m2),
            "direct_radiation_w_m2": float(pt.direct_radiation_w_m2),
            "diffuse_radiation_w_m2": float(pt.diffuse_radiation_w_m2),
            "dni_w_m2": float(pt.dni_w_m2),
            "cloud_cover_percent": (
                None if pt.cloud_cover_percent is None else float(pt.cloud_cover_percent)
            ),
            "soil_temperature_c": (
                None if pt.soil_temperature_c is None else float(pt.soil_temperature_c)
            ),
            "longwave_down_w_m2": (
                None if pt.longwave_down_w_m2 is None else float(pt.longwave_down_w_m2)
            ),
            "payload_sha256": digest,
        }
        for pt in series.points
    ]
    columns = [*WEATHER_HISTORY_CSV_HEADERS, "payload_sha256"]
    df = pd.DataFrame(rows, columns=columns)
    buf = io.BytesIO()
    df.to_parquet(buf, engine="pyarrow", compression="zstd", index=False)
    return buf.getvalue()


def monthly_prefetch_window(
    year: int,
    month: int,
    local_start_hour: int,
    duration_minutes: int,
) -> tuple[datetime, datetime]:
    """Same window as optimization.evaluator and climate_adaptation (cache-key parity)."""
    start = datetime(year, month, 1)
    end = get_next_month_start(year=year, month=month) + timedelta(
        hours=local_start_hour,
        minutes=duration_minutes,
    )
    return start, end


def prefetch_plan(request: WeatherPrefetchCreate) -> list[tuple[str, int, int]]:
    for city_id in request.city_ids:
        get_city(city_id)  # fail fast on unknown sites
    return [(city_id, year, month) for city_id in request.city_ids for year, month in request.months]


async def prefetch_month(
    *,
    city_id: str,
    source: str,
    year: int,
    month: int,
    extra_variables: tuple[str, ...],
    local_start_hour: int = 12,
    duration_minutes: int = 120,
    force_refresh: bool = False,
) -> WeatherPrefetchItem:
    start, end = monthly_prefetch_window(year, month, local_start_hour, duration_minutes)
    call_kwargs: dict = {} if source == DEFAULT_WEATHER_SOURCE else {"source": source}
    if force_refresh:
        call_kwargs["force_refresh"] = True
    try:
        series = await get_historical_weather_range(
            city=get_city(city_id),
            start_time_local=start,
            end_time_local=end,
            padding_hours=1,
            require_window_coverage=False,
            extra_variables=extra_variables,
            **call_kwargs,
        )
    except (WeatherDataError, ValueError, RuntimeError) as error:
        return WeatherPrefetchItem(
            city_id=city_id,
            source=source,
            year=year,
            month=month,
            status="failed",
            error=str(error)[:500],
        )
    quality = series.source.quality
    return WeatherPrefetchItem(
        city_id=city_id,
        source=source,
        year=year,
        month=month,
        status="cached" if series.source.from_cache else "downloaded",
        point_count=len(series.points),
        gap_count=0 if quality is None else len(quality.gaps),
        payload_sha256=series.source.payload_sha256,
    )


async def refresh_recent_window(
    *,
    city_id: str,
    source: str,
    today: date,
    extra_variables: tuple[str, ...],
    window_days: int = RECENT_REFRESH_WINDOW_DAYS,
    force_refresh: bool = False,
) -> WeatherPrefetchItem:
    """Warm or overwrite a trailing N-day rolling window ending at ``today - latency_days``."""
    descriptor = get_provider(source).descriptor
    end_day = today - timedelta(days=descriptor.latency_days)
    start_day = end_day - timedelta(days=max(1, window_days - 1))
    start = datetime(start_day.year, start_day.month, start_day.day, 0, 0)
    end = datetime(end_day.year, end_day.month, end_day.day, 14, 0)
    call_kwargs: dict = {} if source == DEFAULT_WEATHER_SOURCE else {"source": source}
    if force_refresh:
        call_kwargs["force_refresh"] = True
    try:
        series = await get_historical_weather_range(
            city=get_city(city_id),
            start_time_local=start,
            end_time_local=end,
            padding_hours=1,
            require_window_coverage=False,
            extra_variables=extra_variables,
            **call_kwargs,
        )
    except (WeatherDataError, ValueError, RuntimeError) as error:
        return WeatherPrefetchItem(
            city_id=city_id,
            source=source,
            year=end_day.year,
            month=end_day.month,
            status="failed",
            error=str(error)[:500],
        )
    quality = series.source.quality
    return WeatherPrefetchItem(
        city_id=city_id,
        source=source,
        year=end_day.year,
        month=end_day.month,
        status="cached" if series.source.from_cache else "downloaded",
        point_count=len(series.points),
        gap_count=0 if quality is None else len(quality.gaps),
        payload_sha256=series.source.payload_sha256,
    )


def preset_extra_variables(request: WeatherPrefetchCreate) -> tuple[str, ...]:
    return required_weather_variables(preset_assumptions(request.environment_preset))


def summarize(items: list[WeatherPrefetchItem]) -> dict:
    counts = Counter(item.status for item in items)
    return {
        "total": len(items),
        **{k: counts.get(k, 0) for k in ("downloaded", "cached", "failed")},
    }


def latest_complete_month(today: date, latency_days: int) -> tuple[int, int]:
    """Latest month whose prefetch window (which ends on the 1st of the next month)
    is older than the source latency."""
    cutoff = today - timedelta(days=latency_days + 1)
    first_of_cutoff_month = cutoff.replace(day=1)
    previous = first_of_cutoff_month - timedelta(days=1)
    return previous.year, previous.month


def build_refresh_config(
    today: date | None = None,
    *,
    path: Path | None = None,
    state_path: Path | None = None,
) -> WeatherRefreshConfigResponse:
    ref_day = today or datetime.now(timezone.utc).date()
    schedule = effective_refresh_schedule(path)
    default_cities = schedule.city_ids if schedule.city_ids else list(DEFAULT_REFRESH_FALLBACK_CITIES)
    latest_by_source: dict[str, str] = {}
    for desc in list_descriptors():
        year, month = latest_complete_month(ref_day, desc.latency_days)
        latest_by_source[desc.id] = f"{year:04d}-{month:02d}"

    return WeatherRefreshConfigResponse(
        scheduled_enabled=schedule.enabled,
        interval_seconds=schedule.interval_seconds,
        configured_city_ids=schedule.city_ids,
        configured_sources=schedule.sources,
        default_on_demand_city_ids=default_cities,
        latest_complete_month_by_source=latest_by_source,
        recent_window_days=RECENT_REFRESH_WINDOW_DAYS,
        override_active=schedule.override_active,
        last_scheduled_refresh_at=load_last_scheduled_refresh_at(state_path, config_path=path),
        beat_poll_seconds=min(settings.WEATHER_REFRESH_INTERVAL_SECONDS, WEATHER_BEAT_POLL_SECONDS),
    )


async def run_on_demand_refresh(
    request: WeatherRefreshCreate,
    *,
    today: date | None = None,
) -> WeatherRefreshResponse:
    ref_day = today or datetime.now(timezone.utc).date()
    schedule = effective_refresh_schedule()
    city_ids = (
        request.city_ids
        if request.city_ids is not None
        else (schedule.city_ids or list(DEFAULT_REFRESH_FALLBACK_CITIES))
    )
    for city_id in city_ids:
        get_city(city_id)

    total_pairs = len(city_ids) * len(request.sources)
    if total_pairs > MAX_ON_DEMAND_REFRESH_ITEMS:
        raise ValueError(
            f"on-demand refresh covers {total_pairs} site-source pairs; "
            f"the limit is {MAX_ON_DEMAND_REFRESH_ITEMS}"
        )

    extra = required_weather_variables(preset_assumptions(request.environment_preset))
    items: list[WeatherPrefetchItem] = []

    for source in request.sources:
        descriptor = get_provider(source).descriptor
        year, month = latest_complete_month(ref_day, descriptor.latency_days)
        for city_id in city_ids:
            if request.mode == "recent_7d":
                item = await refresh_recent_window(
                    city_id=city_id,
                    source=source,
                    today=ref_day,
                    extra_variables=extra,
                    force_refresh=request.force_overwrite,
                )
            else:
                item = await prefetch_month(
                    city_id=city_id,
                    source=source,
                    year=year,
                    month=month,
                    extra_variables=extra,
                    force_refresh=request.force_overwrite,
                )
            items.append(item)

    return WeatherRefreshResponse(
        mode=request.mode,
        refreshed_at=datetime.now(timezone.utc),
        items=items,
        summary=summarize(items),
    )


async def execute_scheduled_refresh(
    *,
    now: datetime | None = None,
    config_path: Path | None = None,
    state_path: Path | None = None,
    prefetch_month_fn=None,
    refresh_recent_window_fn=None,
) -> dict:
    """Dynamic Beat driver (Stage 27, ADR 0027): honors runtime ``interval_seconds`` and refreshes
    ``recent_7d`` with ``force_refresh=True`` on zero-latency forecast sources."""
    ref_now = now or datetime.now(timezone.utc)
    if ref_now.tzinfo is None:
        ref_now = ref_now.replace(tzinfo=timezone.utc)

    schedule = effective_refresh_schedule(config_path)
    if not schedule.enabled:
        return {"enabled": False}

    last_run = load_last_scheduled_refresh_at(state_path, config_path=config_path)
    if not is_scheduled_refresh_due(ref_now, schedule.interval_seconds, last_run):
        return {
            "enabled": True,
            "due": False,
            "interval_seconds": schedule.interval_seconds,
            "last_scheduled_refresh_at": last_run.isoformat() if last_run else None,
            "items": [],
        }

    month_runner = prefetch_month_fn or prefetch_month
    recent_runner = refresh_recent_window_fn or refresh_recent_window
    extra_variables = required_weather_variables(preset_assumptions("open_ground_physical"))
    today = ref_now.astimezone(timezone.utc).date()
    results: list[dict] = []

    for source in schedule.sources:
        if source not in WEATHER_SOURCE_IDS:
            continue
        descriptor = get_provider(source).descriptor
        year, month = latest_complete_month(today, descriptor.latency_days)
        for city_id in schedule.city_ids:
            try:
                get_city(city_id)
            except ValueError:
                continue
            if descriptor.latency_days == 0:
                # Zero-latency NWP forecast/recent-analysis source: refresh rolling recent_7d live!
                item = await recent_runner(
                    city_id=city_id,
                    source=source,
                    today=today,
                    extra_variables=extra_variables,
                    force_refresh=True,
                )
            else:
                item = await month_runner(
                    city_id=city_id,
                    source=source,
                    year=year,
                    month=month,
                    extra_variables=extra_variables,
                )
            results.append(item.model_dump(mode="json"))

    save_last_scheduled_refresh_at(ref_now, state_path=state_path, config_path=config_path)
    return {
        "enabled": True,
        "due": True,
        "interval_seconds": schedule.interval_seconds,
        "last_scheduled_refresh_at": ref_now.isoformat(),
        "items": results,
    }

```

### File: `backend/app/services/weather_quality.py`
```python
"""Weather timeline validation (Stage 1, PR-1).

Every weather series that reaches the thermal model must pass through
``normalize_timeline`` (sort / de-duplicate / detect gaps). The exposure
window that is actually simulated must additionally pass
``ensure_window_covered``, which rejects any series that does not fully
bracket the window or that has a missing step inside it.

Design decisions
----------------
* Errors subclass ``ValueError`` so the existing API handlers map them to
  HTTP 422 without changes. Each error carries a stable ``code`` string.
* No interpolation across missing hours is performed silently. A gap inside
  the exposure window is always an error.
* Timestamps must be timezone-aware. Naive timestamps are rejected rather
  than guessed.
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter
from collections.abc import Sequence
from datetime import datetime, timedelta

from app.schemas.weather import (
    WeatherGap,
    WeatherPoint,
    WeatherQualityReport,
)


DEFAULT_STEP_SECONDS = 3600
STEP_TOLERANCE_FRACTION = 0.001


class WeatherDataError(ValueError):
    """Base class for weather-data problems that invalidate a simulation."""

    code: str = "WEATHER_DATA_ERROR"

    def __init__(
        self,
        message: str,
        *,
        context: dict[str, str] | None = None,
    ) -> None:
        super().__init__(message)
        self.context: dict[str, str] = dict(context or {})

    def to_detail(self) -> dict[str, str]:
        """Structured payload for HTTP error responses."""
        return {
            "code": self.code,
            "message": str(self),
            **self.context,
        }


class WeatherNaiveTimestampError(WeatherDataError):
    code = "WEATHER_NAIVE_TIMESTAMP"


class WeatherDuplicateConflictError(WeatherDataError):
    code = "WEATHER_DUPLICATE_CONFLICT"


class WeatherGapInWindowError(WeatherDataError):
    code = "WEATHER_GAP_IN_WINDOW"


class WeatherInsufficientCoverageError(WeatherDataError):
    code = "WEATHER_INSUFFICIENT_COVERAGE"


def payload_sha256(payload: dict) -> str:
    """Deterministic hash of a provider payload for reproducibility records."""
    serialized = json.dumps(
        payload,
        sort_keys=True,
        ensure_ascii=True,
        separators=(",", ":"),
        default=str,
    )
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def infer_step_seconds(timestamps: Sequence[datetime]) -> int:
    """Return the most common positive spacing, defaulting to one hour."""
    if len(timestamps) < 2:
        return DEFAULT_STEP_SECONDS

    diffs = Counter(
        int((later - earlier).total_seconds())
        for earlier, later in zip(timestamps, timestamps[1:])
        if later > earlier
    )

    if not diffs:
        return DEFAULT_STEP_SECONDS

    return diffs.most_common(1)[0][0]


def _values_without_timestamp(point: WeatherPoint) -> dict:
    return point.model_dump(exclude={"timestamp"})


def detect_gaps(
    points: Sequence[WeatherPoint],
    step_seconds: int,
) -> list[WeatherGap]:
    """Find consecutive pairs spaced by more than one expected step."""
    step = timedelta(seconds=step_seconds)
    tolerance = timedelta(
        seconds=step_seconds * (1.0 + STEP_TOLERANCE_FRACTION)
    )

    gaps: list[WeatherGap] = []

    for previous, current in zip(points, points[1:]):
        delta_seconds = current.timestamp.timestamp() - previous.timestamp.timestamp()

        if delta_seconds > step_seconds * (1.0 + STEP_TOLERANCE_FRACTION):
            missing_steps = int(round(delta_seconds / step_seconds)) - 1
            gaps.append(WeatherGap(start=previous.timestamp, end=current.timestamp,
                                missing_steps=max(1, missing_steps)))
    return gaps


def normalize_timeline(
    points: Sequence[WeatherPoint],
    *,
    expected_step_seconds: int | None = None,
) -> tuple[list[WeatherPoint], WeatherQualityReport]:
    """Sort, de-duplicate and audit a raw weather timeline.

    Returns the cleaned points and a report. Raises on conditions that
    cannot be repaired safely (naive timestamps, conflicting duplicates).
    Gaps are recorded in the report but not raised here; use
    ``ensure_window_covered`` for the window that is actually simulated.
    """
    notes: list[str] = []

    if not points:
        return [], WeatherQualityReport(
            expected_step_seconds=(
                expected_step_seconds or DEFAULT_STEP_SECONDS
            ),
            point_count=0,
            notes=["input timeline is empty"],
        )

    for point in points:
        timestamp = point.timestamp

        if timestamp.tzinfo is None or timestamp.utcoffset() is None:
            raise WeatherNaiveTimestampError(
                "Weather timestamps must be timezone-aware; "
                f"received naive timestamp {timestamp.isoformat()}",
                context={"timestamp": timestamp.isoformat()},
            )

    timestamps = [point.timestamp for point in points]

    was_sorted = all(
        later >= earlier
        for earlier, later in zip(timestamps, timestamps[1:])
    )

    ordered = sorted(points, key=lambda point: point.timestamp)

    if not was_sorted:
        notes.append("input points were not sorted; sorted by timestamp")

    deduplicated: list[WeatherPoint] = []
    duplicates_removed = 0

    for point in ordered:
        if (
            deduplicated
            and deduplicated[-1].timestamp == point.timestamp
        ):
            if _values_without_timestamp(
                deduplicated[-1]
            ) == _values_without_timestamp(point):
                duplicates_removed += 1
                continue

            raise WeatherDuplicateConflictError(
                "Conflicting weather values share the same timestamp "
                f"{point.timestamp.isoformat()}",
                context={"timestamp": point.timestamp.isoformat()},
            )

        deduplicated.append(point)

    if duplicates_removed:
        notes.append(
            f"removed {duplicates_removed} identical duplicate timestamp(s)"
        )

    step_seconds = expected_step_seconds or infer_step_seconds(
        [point.timestamp for point in deduplicated]
    )

    gaps = detect_gaps(deduplicated, step_seconds)

    if gaps:
        notes.append(f"detected {len(gaps)} gap(s) in the timeline")

    report = WeatherQualityReport(
        expected_step_seconds=step_seconds,
        point_count=len(deduplicated),
        first_timestamp=deduplicated[0].timestamp,
        last_timestamp=deduplicated[-1].timestamp,
        was_sorted=was_sorted,
        duplicates_removed=duplicates_removed,
        gaps=gaps,
        notes=notes,
    )

    return deduplicated, report


_MANDATORY_WEATHER_FLOAT_FIELDS: tuple[str, ...] = (
    "air_temperature_c",
    "relative_humidity_percent",
    "wind_speed_m_s",
    "ghi_w_m2",
    "direct_radiation_w_m2",
    "diffuse_radiation_w_m2",
    "dni_w_m2",
)

_OPTIONAL_WEATHER_FLOAT_FIELDS: tuple[str, ...] = (
    "cloud_cover_percent",
    "soil_temperature_c",
    "longwave_down_w_m2",
)


def fill_short_gaps(
    points: Sequence[WeatherPoint],
    report: WeatherQualityReport,
    *,
    max_missing_steps: int,
) -> tuple[list[WeatherPoint], WeatherQualityReport]:
    """Linearly interpolate interior gaps with ``1 <= missing_steps <= max_missing_steps`` (Stage 36, ADR 0036).

    Gaps wider than ``max_missing_steps`` are left untouched so ``ensure_window_covered`` still
    rejects them with ``WeatherGapInWindowError``. Every filled gap is audited in ``report.notes``.
    """
    if max_missing_steps <= 0 or len(points) < 2:
        return list(points), report

    step_seconds = report.expected_step_seconds or DEFAULT_STEP_SECONDS
    filled_points: list[WeatherPoint] = [points[0]]
    filled_gap_count = 0
    interpolated_point_count = 0

    for prev, curr in zip(points, points[1:]):
        delta_seconds = curr.timestamp.timestamp() - prev.timestamp.timestamp()
        if delta_seconds > step_seconds * (1.0 + STEP_TOLERANCE_FRACTION):
            missing_steps = max(1, int(round(delta_seconds / step_seconds)) - 1)
            if 1 <= missing_steps <= max_missing_steps:
                for k in range(1, missing_steps + 1):
                    frac = k / float(missing_steps + 1)
                    ts = prev.timestamp + timedelta(seconds=step_seconds * k)
                    interp_kwargs: dict[str, object] = {"timestamp": ts}
                    for field_name in _MANDATORY_WEATHER_FLOAT_FIELDS:
                        v0 = float(getattr(prev, field_name))
                        v1 = float(getattr(curr, field_name))
                        interp_kwargs[field_name] = v0 + frac * (v1 - v0)
                    for opt_name in _OPTIONAL_WEATHER_FLOAT_FIELDS:
                        o0 = getattr(prev, opt_name, None)
                        o1 = getattr(curr, opt_name, None)
                        interp_kwargs[opt_name] = (
                            None
                            if o0 is None or o1 is None
                            else float(o0) + frac * (float(o1) - float(o0))
                        )
                    filled_points.append(WeatherPoint(**interp_kwargs))  # type: ignore[arg-type]
                    interpolated_point_count += 1
                filled_gap_count += 1
        filled_points.append(curr)

    if filled_gap_count == 0:
        return list(points), report

    remaining_gaps = detect_gaps(filled_points, step_seconds)
    updated_notes = [
        *report.notes,
        (
            f"linearly interpolated {interpolated_point_count} missing point(s) across "
            f"{filled_gap_count} short gap(s) (max_missing_steps={max_missing_steps}, ADR 0036)"
        ),
    ]
    updated_report = WeatherQualityReport(
        expected_step_seconds=step_seconds,
        point_count=len(filled_points),
        first_timestamp=filled_points[0].timestamp,
        last_timestamp=filled_points[-1].timestamp,
        was_sorted=report.was_sorted,
        duplicates_removed=report.duplicates_removed,
        gaps=remaining_gaps,
        notes=updated_notes,
    )
    return filled_points, updated_report


def ensure_window_covered(
    points: Sequence[WeatherPoint],
    *,
    window_start: datetime,
    window_end: datetime,
    step_seconds: int = DEFAULT_STEP_SECONDS,
    label: str = "Weather series",
) -> None:
    """Raise unless ``points`` fully bracket ``[window_start, window_end]``.

    ``points`` must already be normalised (sorted, unique timestamps).
    Linear interpolation needs a point at or before the window start and a
    point at or after the window end, with no missing step in between.
    """
    if window_end <= window_start:
        raise ValueError("window_end must be after window_start")

    if len(points) < 2:
        raise WeatherInsufficientCoverageError(
            f"{label} has fewer than two points",
            context={
                "window_start": window_start.isoformat(),
                "window_end": window_end.isoformat(),
            },
        )

    first = points[0].timestamp
    last = points[-1].timestamp

    if first > window_start or last < window_end:
        raise WeatherInsufficientCoverageError(
            f"{label} does not cover the exposure window "
            f"{window_start.isoformat()} to {window_end.isoformat()}; "
            f"available data spans {first.isoformat()} to {last.isoformat()}",
            context={
                "window_start": window_start.isoformat(),
                "window_end": window_end.isoformat(),
                "available_start": first.isoformat(),
                "available_end": last.isoformat(),
            },
        )

    for gap in detect_gaps(points, step_seconds):
        overlaps_window = (
            gap.end > window_start and gap.start < window_end
        )

        if overlaps_window:
            raise WeatherGapInWindowError(
                f"{label} has a gap of {gap.missing_steps} missing step(s) "
                f"between {gap.start.isoformat()} and {gap.end.isoformat()} "
                "inside the exposure window",
                context={
                    "gap_start": gap.start.isoformat(),
                    "gap_end": gap.end.isoformat(),
                    "missing_steps": str(gap.missing_steps),
                },
            )

class WeatherMissingVariableError(WeatherDataError):
    code = "WEATHER_MISSING_VARIABLE"
```

### File: `backend/app/services/weather_simulation.py`
```python
from collections.abc import Callable

from app.core.cities import get_city
from app.schemas.simulation import (
    SimulationSummary,
    WeatherSimulationRequest,
    WeatherSimulationResponse,
)
from app.services.scenario_summary import build_simulation_summary
from app.schemas.weather import (
    WeatherTimeSeries,
)
from app.services.two_node import (
    MODEL_VERSION, simulate_material_with_weather,
)
from app.services.weather import (
    get_historical_weather,
)

from app.services.model_parameters import build_model_metadata

from app.services.environment_model import padding_hours_for, weather_request_options
from app.services.uv_exposure import compute_uv_exposure

MODEL_NAME = "Weather-driven transient two-node prototype"

ProgressCallback = Callable[
    [int, str],
    None,
]

RESULT_WARNING = (
    "This result comes from a weather-driven simplified human thermal "
    "balance prototype. Verification through thermal manikin or human "
    "experiments is still required."
)

def execute_weather_simulation_with_weather(
    *,
    request: WeatherSimulationRequest,
    weather: WeatherTimeSeries,
    city_name: str | None = None,
    progress_callback: ProgressCallback | None = None,
) -> WeatherSimulationResponse:
    def report(progress: int, stage: str) -> None:
        if progress_callback is not None:
            progress_callback(progress, stage)

    if city_name is None:
        city_name = get_city(request.city_id).name

    assumptions = request.environment_assumptions

    report(30, "running_control_simulation")
    control_result = simulate_material_with_weather(
        duration_minutes=request.duration_minutes,
        output_interval_minutes=request.output_interval_minutes,
        weather=weather,
        person=request.person,
        material=request.control_material,
        assumptions=assumptions,
    )

    report(65, "running_radiative_cooling_simulation")
    rc_result = simulate_material_with_weather(
        duration_minutes=request.duration_minutes,
        output_interval_minutes=request.output_interval_minutes,
        weather=weather,
        person=request.person,
        material=request.rc_material,
        assumptions=assumptions,
    )

    report(90, "generating_summary")

    uv_summary = (
        compute_uv_exposure(
            weather=weather,
            duration_minutes=request.duration_minutes,
            control_material=request.control_material,
            rc_material=request.rc_material,
            assumptions=assumptions,
        )
        if hasattr(weather, "city")
        and hasattr(weather, "points")
        and hasattr(weather, "requested_start_time")
        else None
    )

    return WeatherSimulationResponse(
        model_name=MODEL_NAME,
        model_version=MODEL_VERSION,
        city=city_name,
        duration_minutes=request.duration_minutes,
        control=control_result,
        radiative_cooling=rc_result,
        summary=build_simulation_summary(control_result, rc_result),
        warning=RESULT_WARNING,
        weather=weather,
        environment_model_note=" ".join(assumptions.describe()),
        environment_assumptions=assumptions,
        model_metadata=build_model_metadata(),
        uv_exposure=uv_summary,
    )


async def execute_weather_simulation(
    request: WeatherSimulationRequest,
    progress_callback: ProgressCallback | None = None,
) -> WeatherSimulationResponse:
    def report(
        progress: int,
        stage: str,
    ) -> None:
        if progress_callback is not None:
            progress_callback(
                progress,
                stage,
            )

    city = get_city(request.city_id)

    report(
        10,
        "downloading_weather",
    )

    pad_hours = padding_hours_for(request.environment_assumptions)
    pad_kwargs = {"padding_hours": pad_hours} if pad_hours != 1 else {}
    weather = await get_historical_weather(
        city=city,
        start_time_local=request.start_time_local,
        duration_minutes=request.duration_minutes,
        **pad_kwargs,
        **weather_request_options(request.environment_assumptions),
    )

    return execute_weather_simulation_with_weather(
        request=request,
        weather=weather,
        city_name=city.name,
        progress_callback=progress_callback,
    )
```

### File: `backend/app/services/weather_sources/__init__.py`
```python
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

```

### File: `backend/app/services/weather_sources/base.py`
```python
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

```

### File: `backend/app/services/weather_sources/nasa_power.py`
```python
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

```

### File: `backend/app/services/weather_sources/open_meteo.py`
```python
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

```

### File: `backend/app/services/weather_sources/open_meteo_forecast.py`
```python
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

```

