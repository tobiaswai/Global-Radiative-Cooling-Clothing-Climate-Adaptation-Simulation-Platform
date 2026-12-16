# ADR 0033: Multi-Year Global Climatology Series, Min-Max Assumption-Robust Optimization, and Aggregate Split-Conformal Interval Calibration

* **Status**: Accepted
* **Date**: 2026-12-16
* **Stage**: 33

## Context

Following Stage 32 (`ADR 0032`), which closed all P1 requirement gaps against `sysetm_requirement.md`, three secondary (P2-a) scientific and analytical gaps remained across global climate analysis, inverse material optimization, and surrogate uncertainty quantification:

1. **Multi-Year Climate Adaptation Climatology & Interannual Trend (`sysetm_requirement.md` §4.1, §4.4)**:
   - While surrogate datasets (`Stage 19`) supported multi-year weather training (`years`), global climate adaptation batches (`GlobalBatchCreate`) operated on a single `year` (or single cross-year season) at a time, requiring manual multi-batch comparisons without automated multi-year mean, interannual standard deviation, min–max range, or ordinary least-squares (OLS) annual trend rollups.
2. **Joint Min-Max Robust Optimization Across Environmental & Activity Assumptions (`sysetm_requirement.md` §4.3, §4.4)**:
   - `Stage 17` (`ADR 0017`) introduced post-hoc Robustness Studies that run separate single-variant optimizations and cross-evaluate their optima afterward. However, when two operating regimes pull fabric properties in opposing directions (e.g., outdoor sunny walking vs. cool air-conditioned indoor rest), neither single-variant optimum minimizes the worst-case discomfort across both regimes; solving the true saddle/compromise design requires evaluating all assumption variants inside a single Differential Evolution loop.
3. **Calibrated Aggregate Surrogate Uncertainty Intervals (`sysetm_requirement.md` §4.5)**:
   - `Stage 14` and `Stage 25` calibrated per-day surrogate prediction intervals (`TargetEstimator.margin` / `MlpEnsembleEstimator.margin`), while `Stage 15` (`ScreeningResult`) and `Stage 18` (`AtlasQueryResponse`) averaged per-day lower/upper bounds across sample days and explicitly warned that *"aggregated intervals are weighted means of per-day intervals; they are not calibrated"*. Because day-to-day random errors partially cancel in city-year weighted means while peak aggregations (`max`) shift tails upward, uncalibrated aggregate intervals systematically over-cover mean cooling targets (e.g., `~97%` at `90%` nominal) and can under-cover peak temperature targets (`~82.6%` at `90%` nominal).

## Decisions

1. **Zero-DDL Multi-Year Global Batch Series (`/api/v1/global-batches/series`)**:
   - Added optional `series_id: str | None = None` to `GlobalBatchCreate` (omitted when `None` via `@model_serializer(mode="wrap")`) and excluded `"series_id"` from `REQUEST_HASH_EXCLUDED_FIELDS` (`checkpoints.py`) and `REQUEST_DIFF_EXCLUDED` (`batch_comparison.py`), preserving zero DDL and `100%` checkpoint SHA-256 invariance.
   - `POST /api/v1/global-batches/series` accepts `GlobalBatchSeriesCreate` (`base: GlobalBatchCreate`, `years: list[int]` of length `2..10`, unique sorted calendar years) and submits linked annual `GlobalBatchJob` rows sharing a generated `series_id`.
   - `GET /api/v1/global-batches/series`, `GET /series/{series_id}`, `GET /series/{series_id}/geojson`, and `GET /series/{series_id}/export?format=csv|json` (registered ahead of `GET /{batch_id}`) compute per-city `MetricClimatology` across 6 headline metrics (`annual_average_skin_improvement_c`, `annual_average_set_improvement_c`, `climate_adaptation_rate_percent`, `skin_excess_degree_hours_avoided`, `net_comfort_benefit_degree_hours`, `overcooling_degree_hours`): multi-year `mean`, Bessel-corrected sample `std` (`ddof = 1` when `n >= 2`), `minimum`, `maximum`, and centered OLS linear slope `trend_per_year` ($\sum (y_i - \bar{y})(v_i - \bar{v}) / \sum (y_i - \bar{y})^2$).
2. **Joint Min-Max / Mean Assumption-Robust Optimization (`OptimizationCreate.assumption_variants`)**:
   - Extracted shared `AssumptionVariant` and `resolve_variant_context` into `app/schemas/assumption_variant.py` (re-exported by `app/schemas/robustness.py`).
   - Extended `OptimizationCreate` with `assumption_variants: list[AssumptionVariant] | None = None` (`2..6` unique non-reserved keys) and `assumption_aggregation: CityAggregation = "worst_case"` (both omitted from serialized JSON when `assumption_variants` is `None`).
   - Enforced `search_mode == "physics"` and `initialization == "latinhypercube"` when `assumption_variants` is active, because surrogate models are trained on and bound to a single fixed `(EnvironmentAssumptions, PersonInput)` context.
   - `prepare_samples` prepares weather/control samples per `(variant, city, month)` and `MaterialEvaluator` performs two-level aggregation: first across cities within each variant via `city_aggregation`, then across assumption variants via `assumption_aggregation` (`"worst_case"` uses `METRIC_DIRECTIONS` to take the worst variant per metric: `max` for minimized metrics and `min` for maximized metrics). Per-variant breakdowns are exposed on `CandidateEvaluation.per_variant_metrics` and `OptimizationResult.variant_breakdown`.
3. **Two-Sided Aggregate Split-Conformal Interval Calibration (`AggregateIntervalCalibration`)**:
   - Added `calibrate_aggregate_intervals: bool = True` on `SurrogateTrainingCreate` (omitted when `True`).
   - During `train_and_validate`, out-of-fold `(point, lower, upper)` predictions on the preferred generalization split (`leave_one_city` first) are aggregated to `city_id | year | material_index` units (`>= 3` sample days/unit, `>= 8` units, applying exposure eligibility for cooling targets and `max` for `MAX_AGGREGATED_METRICS`).
   - Signed split-conformal quantile/ensemble margins (`Romano et al., 2019`: $s_u = \max(\hat{l}_u - y_u, y_u - \hat{u}_u)$, quantile $\lceil (n+1)(1-\alpha)\rceil / n$) are stored in `bundle["aggregate_margins"]` (keeping `CURRENT_BUNDLE_FORMAT = 5`) and evaluated honestly via balanced two-half city cross-calibration (`AggregateIntervalCalibration`).
   - At inference time (`atlas.py`, `screening.py`), calibrated bounds clamp around the point prediction (`lower = min(raw_lower - m, point)`, `upper = max(raw_upper + m, point)`), widening under-covering targets ($m > 0$) and sharpening over-covering targets ($m < 0$). In `atlas.py`, `skin_excess_degree_hours_avoided` scales `m` by `total = sum(weight_days)` to convert per-day `°C·h/day` margins into full-period `°C·h` units. Legacy bundles without `aggregate_margins` (`S31-M9` / `S31-A4`) execute the uncalibrated path bit-for-bit (`interval_calibrated = False`).

## Limitations

- Multi-year global batch series aggregate across completed annual child batches; years still running or failed are listed in `missing_years` with explicit warnings until completed.
- Joint `assumption_variants` optimization requires direct physics evaluation (`N_variants` multiplier on thermal simulation budget) rather than surrogate-assisted trust-region search.
