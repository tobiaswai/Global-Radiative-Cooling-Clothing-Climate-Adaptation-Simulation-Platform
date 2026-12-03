"""Training and validation of surrogate models.

Stage 13 (ADR 0011), Stage 14 calibration fix, Stage 15 anchored residuals (ADR 0014),
Stage 16 domain-aware cross-validation and use-specific acceptance (ADR 0016).
"""

from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Sequence
from time import perf_counter

import numpy as np
import pandas as pd
import sklearn
from scipy.stats import spearmanr
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold, GroupShuffleSplit, LeaveOneGroupOut

from app.schemas.surrogate import (
    ACCEPTANCE_SPLITS,
    CURRENT_BUNDLE_FORMAT,
    DEFAULT_MAE_THRESHOLDS,
    MODEL_USES,
    AcceptanceCheck,
    RankingMetrics,
    SplitReport,
    SurrogateDatasetCreate,
    SurrogateTrainingCreate,
    TargetMetrics,
    ValidationReport,
)
from app.services.surrogate.anchors import (
    ANCHOR_COLUMNS, ANCHOR_KEYS, ANCHOR_STATE_COLUMNS, REGIME_FEATURE_SET, anchor_column,
)
from app.services.surrogate.aggregate import MIN_AGGREGATE_UNITS, aggregate_metrics, error_breakdown
from app.services.surrogate.context import context_sha256, current_fingerprint
from app.services.surrogate.domain import ContextDomain, box_mask, day_keys, day_table, fit_context_domain
from app.services.surrogate.features import (
    DERIVED_FEATURES,
    MATERIAL_QUANTITIES,
    WEATHER_FEATURES,
    derived_features,
    material_quantities,
)
from app.services.surrogate.sampling import sample_materials
from app.services.two_node import MODEL_VERSION

ANCHORED = "anchored_residual"
DERIVED_FEATURE_SETS = frozenset({"physics_informed", REGIME_FEATURE_SET})
GROUPED_FOLDS = 5
TIMING_ROWS = 10_000
CALIBRATION_FRACTION = 0.25
MIN_CALIBRATION_GROUPS = 3
MIN_RANKING_MATERIALS = 8

SEASON_BY_MONTH = {
    12: "DJF", 1: "DJF", 2: "DJF", 3: "MAM", 4: "MAM", 5: "MAM",
    6: "JJA", 7: "JJA", 8: "JJA", 9: "SON", 10: "SON", 11: "SON",
}


def season_label(month: int, latitude: float) -> str:
    """Northern-hemisphere-equivalent meteorological season."""
    equivalent = month if latitude >= 0 else (month + 5) % 12 + 1
    return SEASON_BY_MONTH[equivalent]


def anchor_columns_for(feature_set: str) -> list[str]:
    columns = list(ANCHOR_COLUMNS)
    if feature_set == REGIME_FEATURE_SET:
        columns += list(ANCHOR_STATE_COLUMNS)
    return columns


def context_columns(target_mode: str = "absolute", feature_set: str = "base") -> list[str]:
    """Day-level context: what the domain box and the context domain cover."""
    columns = list(WEATHER_FEATURES)
    if target_mode == ANCHORED:
        columns += anchor_columns_for(feature_set)
    return columns


def target_maximized(target: str) -> bool:
    """Same convention as the frontend defaultSense: cooling metrics are maximised."""
    return "cooling" in target


def feature_columns_for(
    spec: SurrogateDatasetCreate, feature_set: str = "base", target_mode: str = "absolute"
) -> list[str]:
    columns = [*WEATHER_FEATURES, *spec.variable_names]
    if feature_set in DERIVED_FEATURE_SETS:
        columns += list(DERIVED_FEATURES)
    if target_mode == ANCHORED:
        columns += anchor_columns_for(feature_set)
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
    quantities = material_quantity_frame(spec) if quantities is None else quantities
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
    frame = frame.drop(columns=[c for c in ANCHOR_COLUMNS + ANCHOR_STATE_COLUMNS if c in frame.columns])
    keys = list(ANCHOR_KEYS)
    available = [c for c in anchor_columns if c in anchors.columns]
    missing_columns = sorted(set(anchor_columns) - set(available))
    if missing_columns:
        raise ValueError(
            f"dataset anchor chunks lack state features; POST /datasets/{{id}}/backfill-anchors"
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


def _regressor(training: SurrogateTrainingCreate, quantile: float | None = None) -> HistGradientBoostingRegressor:
    params: dict = dict(
        max_iter=training.max_iter, learning_rate=training.learning_rate,
        max_leaf_nodes=training.max_leaf_nodes, min_samples_leaf=training.min_samples_leaf,
        l2_regularization=training.l2_regularization, early_stopping=False,
        random_state=training.random_seed,
    )
    if quantile is not None:
        params.update(loss="quantile", quantile=quantile)
    return HistGradientBoostingRegressor(**params)


def conformal_margin(y: np.ndarray, lower: np.ndarray, upper: np.ndarray, alpha: float) -> float:
    """Split-conformal quantile regression (Romano et al., 2019)."""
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


def fit_target(features: np.ndarray, target: np.ndarray, training: SurrogateTrainingCreate,
               groups: np.ndarray | None = None) -> TargetEstimator:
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


def _folds(groups: np.ndarray, split: str) -> list[tuple[np.ndarray, np.ndarray]]:
    distinct = len(np.unique(groups))
    if distinct < 2:
        return []
    splitter = GroupKFold(n_splits=min(GROUPED_FOLDS, distinct)) if split == "grouped_kfold" else LeaveOneGroupOut()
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


def cross_validate(frame: pd.DataFrame, features: np.ndarray, targets: list[str],
                   training: SurrogateTrainingCreate, split: str,
                   offsets: dict[str, np.ndarray] | None = None,
                   domain_columns: list[str] | None = None) -> SplitReport | None:
    """Metrics on the absolute metric (anchor added back); domain-aware for acceptance splits."""
    groups = _groups(frame, split)
    folds = _folds(groups, split)
    if not folds:
        return None

    offsets = offsets or {t: np.zeros(len(frame)) for t in targets}
    observed = {t: frame[t].to_numpy(dtype=float) for t in targets}
    out_of_fold = {t: np.full((3, len(frame)), np.nan) for t in targets}
    check_domain = split in ACCEPTANCE_SPLITS and bool(domain_columns)
    in_domain = np.ones(len(frame), dtype=bool)

    for train_index, test_index in folds:
        fold_groups = calibration_groups(frame.iloc[train_index])
        for t in targets:
            residual = observed[t] - offsets[t]
            estimator = fit_target(features[train_index], residual[train_index], training, fold_groups)
            out_of_fold[t][:, test_index] = np.vstack(estimator.predict(features[test_index])) + offsets[t][test_index]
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
    if split in ACCEPTANCE_SPLITS:
        rank_mask = in_domain if training.acceptance_basis == "in_domain" else np.ones(len(frame), dtype=bool)
        keys = day_keys(frame)[rank_mask]
        points = {t: out_of_fold[t][0] for t in targets}
        report["ranking"] = [
            r for t in targets
            if (r := ranking_metrics(t, keys, observed[t][rank_mask], points[t][rank_mask])) is not None
        ]
        report["aggregate"] = aggregate_metrics(frame, targets, observed, points, rank_mask, training)
        report["error_breakdown"] = error_breakdown(frame, targets, observed, points, rank_mask)
    return SplitReport(**report)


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


def feature_ranges(frame: pd.DataFrame, spec: SurrogateDatasetCreate,
                   target_mode: str = "absolute", feature_set: str = "base") -> dict[str, tuple[float, float]]:
    ranges: dict[str, tuple[float, float]] = {}
    for column in context_columns(target_mode, feature_set):
        values = frame[column].dropna()
        if len(values):
            ranges[column] = (float(values.min()), float(values.max()))
    for variable in spec.variables:
        ranges[variable.name] = (float(variable.lower), float(variable.upper))
    return ranges


@dataclass
class TrainingOutcome:
    report: ValidationReport
    estimators: dict[str, TargetEstimator]
    feature_columns: list[str]
    feature_ranges: dict[str, tuple[float, float]]
    target_mode: str = "absolute"
    context_domain: ContextDomain | None = None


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
    if training.target_mode == ANCHORED:
        frame = attach_anchors(frame, anchors, anchor_columns_for(training.feature_set))
    frame = add_feature_set(prepare_frame(frame, spec, training), spec, training.feature_set)
    columns = feature_columns_for(spec, training.feature_set, training.target_mode)
    domain_columns = context_columns(training.target_mode, training.feature_set)
    features = frame[columns].to_numpy(dtype=float)
    targets = list(training.targets)
    offsets = target_offsets(frame, targets, training.target_mode)

    splits = [
        report for split in effective_validation_splits(frame, training.validation_splits)
        if (report := cross_validate(frame, features, targets, training, split, offsets, domain_columns)) is not None
    ]

    groups = calibration_groups(frame)
    estimators = {
        t: fit_target(features, frame[t].to_numpy(dtype=float) - offsets[t], training, groups) for t in targets
    }

    timing = features[:TIMING_ROWS]
    timer = perf_counter()
    for estimator in estimators.values():
        estimator.predict(timing)
    per_row = (perf_counter() - timer) / max(1, len(timing)) * 1e6

    context_domain = fit_context_domain(day_table(frame, domain_columns), domain_columns,
                                        quantile=training.domain_quantile)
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
        accepted_uses=uses,
        acceptance_basis=training.acceptance_basis,
        context_domain_columns=[] if context_domain is None else context_domain.columns,
        context_domain_threshold=None if context_domain is None else round(context_domain.threshold, 6),
        training_years=training_years_of(frame),
        temporal_validation=any(s.split == "leave_one_year" for s in splits),
    )
    return TrainingOutcome(report, estimators, columns,
                           feature_ranges(frame, spec, training.target_mode, training.feature_set),
                           training.target_mode, context_domain)


def evaluate_estimators(estimators: dict[str, TargetEstimator], columns: list[str],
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
        "anchor_state": training.feature_set == REGIME_FEATURE_SET,
        "target_mode": outcome.target_mode,
        "targets": list(outcome.estimators),
        "estimators": outcome.estimators,
        "feature_columns": outcome.feature_columns,
        "feature_ranges": outcome.feature_ranges,
        "context_domain": None if outcome.context_domain is None else outcome.context_domain.to_dict(),
        "accepted_uses": list(outcome.report.accepted_uses),
        "training_cities": outcome.report.training_cities,
        "context_sha256": context_sha256(spec),
        "model_version": MODEL_VERSION,
        "parameter_fingerprint": current_fingerprint(spec),
        "sklearn_version": sklearn.__version__,
    }