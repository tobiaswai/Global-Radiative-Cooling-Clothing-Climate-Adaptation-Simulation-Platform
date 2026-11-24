"""Heat-stress outcomes of an exposure (Stage 14, ADR 0013)."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from app.schemas.global_batch import HeatStressSummary
from app.services.optimization.metrics import excess_integral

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