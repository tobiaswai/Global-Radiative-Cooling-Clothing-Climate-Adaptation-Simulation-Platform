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