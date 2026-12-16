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