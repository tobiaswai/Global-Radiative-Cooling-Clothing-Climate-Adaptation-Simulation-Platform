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