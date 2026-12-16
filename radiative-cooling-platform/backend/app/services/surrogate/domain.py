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