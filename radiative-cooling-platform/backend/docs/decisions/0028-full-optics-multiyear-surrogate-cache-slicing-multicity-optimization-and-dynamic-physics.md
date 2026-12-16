# ADR 0028: Full-Architecture Multi-Year 16-City Surrogate & Atlas, Weather Cache Superset Slicing, Multi-City SET* Inverse Optimization, and Dynamic High-Order Physics

- **Status**: Accepted (Stage 28)
- **Date**: 2026-12-15
- **Supersedes / Extends**: ADR 0011, ADR 0016, ADR 0018, ADR 0019, ADR 0022, ADR 0024, ADR 0025, ADR 0026, ADR 0027

## Context

Following Stage 27 (`ADR 0027`), an end-to-end requirement audit against `sysetm_requirement.md` identified five final scientific, empirical, and workflow closure targets:

1. **Empirical Full-Architecture Multi-Year 16-City Surrogate & Climate Atlas**:
   The only previously accepted surrogate model (`S27-M7-selective-MLP-ensemble`) covered 8 cities (excluding Lhasa `3650 m`), a single year (`[2023]`), and 3 optical variables (`solar_reflectance`, `infrared_emissivity_window`, `infrared_emissivity_outside_window`), causing IR-transparent (`nanope-ir-transparent`, `tau_IR = 0.80`), asymmetric two-zone (`eps_ground = 0.18`), and custom `clo` / `Re,cl` presets to hit domain or architecture warnings on Home `/` and forcing temporal extrapolation fallback on non-2023 years.
2. **Weather Cache Superset Slicing, Cross-Year Southern Hemisphere Seasons, & Full-Year Reanalysis Comparison**:
   Sub-window weather queries (`2 h` or single-day windows) previously missed existing covering monthly cache files because cache filenames hashed `(start_date, end_date)` directly. In addition, `GlobalBatchCreate` required `start_month <= end_month` (preventing contiguous Southern Hemisphere `Dec–Feb` summer batches), and `WeatherComparisonCreate` capped reanalysis agreement checks at `62` days.
3. **Multi-City Joint Inverse Optimization & `SET*` Comfort Objectives**:
   Differential Evolution inverse design previously accepted only a single `city_id` and 9 skin/core thermal metrics, preventing multi-climate trade-off optimization (e.g., hot-humid Guangzhou + hot-arid Dubai + plateau Lhasa) and direct optimization or constraint enforcement on transient Standard Effective Temperature (`SET*`).
4. **Opt-In High-Order Dynamic Physics & Plateau UV Spectral Weighting**:
   Projected solar area `f_p` and clothing thermal/evaporative resistances `I_cl`, `R_{e,cl}` were static constants during exposure, and ASTM G173-03 AM1.5G spectral derivation did not offer high-altitude Rayleigh UV enhancement (`3650 m`).
5. **1-Step Spectral Material `v1` Creation, 16-Simulation Comparison, & Home Dynamic Trajectory Workbench**:
   Creating a spectrally derived material previously required saving a placeholder `v1` before uploading CSV spectra to create `v2`; `/simulations/compare` capped comparisons at `6` jobs (below the 16-city matrix size); and Home `/` lacked interactive advanced optical sliders and 2-hour transient trajectory plots.

## Decisions

### 1. Strict Hash & Golden-Case Invariance for Opt-In Extensions
- `MODEL_VERSION = "0.11.0"` and `MODEL_PARAMETER_SET_VERSION = "6.0.0"` remain unchanged.
- `EnvironmentAssumptions` adds `account_for_solar_altitude: bool = False` and `account_for_clothing_pumping: bool = False`; both are omitted by `_omit_default_optional_assumptions` when `False`.
- `OptimizationCreate` omits `city_ids` and `city_aggregation` when targeting a single city, and `AtlasCreate` omits `include_custom_sites` when `False`.
- `ANCHOR_COLUMNS` preserves the 9 classic columns for backward compatibility with all pre-Stage-28 Parquet datasets, while `ANCHOR_FRAME_COLUMNS` writes all 12 metric anchors (including `SET*`) on new datasets and `anchor_columns_for(feature_set, targets)` conditionally includes `SET*` anchors only when requested in `targets`.
- Result: **zero** hash, fingerprint, or `context_sha256` drift across all previously persisted PostgreSQL rows and 100% golden-case reproducibility.

### 2. Persisted 16-City × 3-Year × 8-Variable MLP Ensemble & Global Climate Atlas
- Persisted `S28-D7-16city-3yr-full-optics` across all **16 built-in cities** (including Lhasa `3650 m` with `account_for_elevation_pressure = True`), **3 weather years** (`[2019, 2021, 2023]`), **12 months** (`1..12`), and **8 decision variables** (`solar_reflectance`, `solar_transmittance`, `infrared_emissivity_window`, `infrared_emissivity_outside_window`, `infrared_transmittance`, `infrared_emissivity_ground_facing`, `clothing_insulation_clo`, `evaporative_resistance_m2pa_w`).
- Trained and persisted `S28-M8-16city-3yr-full-MLP-ensemble` (`MlpEnsembleEstimator`, `[96, 48]`, 5-member bootstrap ReLU ensemble, `regime_informed` + `anchored_residual`), passing `accepted = True` (`['prediction', 'ranking', 'aggregate']`) across `leave_one_city`, `leave_one_season`, and `leave_one_year` under the unmodified `0.05 °C` skin-cooling MAE threshold, plus `mean_set_cooling_c`.
- Built and persisted 16-city annual Climate Atlas `S28-A3-16city-full-optics-atlas`, unblocking trusted millisecond queries across all 8 built-in literature presets without optical truncation warnings.

### 3. Weather Cache Superset Slicing, Cross-Year Seasons, & 366-Day Source Comparison
- `weather_catalog.py` records site coordinates and exposes `find_covering_cached_payloads` and `evict_overlapping_subwindow_caches`.
- `get_historical_weather_range` slices sub-windows directly from covering cached monthly/7-day payloads (`from_cache = True`, 0 network calls) when exact keys miss, and evicts overlapping sub-window caches on `force_refresh = True`.
- `GlobalBatchCreate` and `ordered_year_months` support `start_month > end_month` cross-year spans (`year` -> `year + 1`), and `MAX_COMPARISON_DAYS` is raised to `366`.

### 4. Multi-City Joint Inverse Design (`mean` / `worst_case`) & `SET*` Comfort Metrics
- Added `mean_set_temperature_c`, `peak_set_temperature_c`, and `mean_set_cooling_c` to `MetricName`, `ObjectiveName`, `EvaluationMetrics`, `METRIC_SCALES`, and `DEFAULT_MAE_THRESHOLDS`.
- Added `city_ids` (up to 8 cities) and `city_aggregation: Literal["mean", "worst_case"]` to `OptimizationCreate`, computing per-city `EvaluationMetrics` (`per_city_metrics` on `CandidateEvaluation`) and minimax/maximin worst-case guarantees across climates.

### 5. Opt-In Dynamic Solar Altitude, Clothing Pumping, Plateau UV, & UX Closures
- `solar_position.py`: Spencer (1971) solar altitude angle and ASHRAE 55-2020 Table C-1 posture-dependent `f_p(\beta)`.
- `clothing.py`: ISO 9920:2007 dynamic walking and wind pumping reductions for `I_cl` and `R_{e,cl}`.
- `solar_spectrum.py`: Rayleigh air-mass atmospheric UV enhancement for elevated sites (`elevation_m`, e.g., Lhasa `3650 m`).
- `POST /api/v1/materials/derive-spectra` + `MaterialCreate.initial_spectra` + `MaterialVersionCreate.copy_spectra_from_version_id` for 1-step spectral `v1` creation; `MAX_COMPARED_SIMULATIONS = 16` with `rc_thermal_discomfort` & `control_core_temperature_c`; and Home `/` collapsible Advanced Optical Architecture sliders + 4-Climate 2-Hour Plotly Dynamic Trajectory Chart.
