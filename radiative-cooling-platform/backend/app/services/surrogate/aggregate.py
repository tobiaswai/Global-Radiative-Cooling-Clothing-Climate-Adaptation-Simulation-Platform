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
