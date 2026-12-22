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
