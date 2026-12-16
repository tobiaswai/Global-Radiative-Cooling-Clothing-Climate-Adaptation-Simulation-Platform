"""Aggregate-level validation and error attribution (Stage 20, ADR 0020)."""

from __future__ import annotations

import math
from collections.abc import Mapping, Sequence
from typing import Any

import numpy as np
import pandas as pd

from app.schemas.optimization import MAX_AGGREGATED_METRICS
from app.schemas.surrogate import AggregateMetrics, RegimeError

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
