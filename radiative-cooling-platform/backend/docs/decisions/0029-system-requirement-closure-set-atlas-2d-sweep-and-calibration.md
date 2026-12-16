# ADR 0029: System Requirement Full Closure — Cross-Year Seasonal UX & Atlases, `SET*` Global/Atlas Comfort Analytics, 2D Contour Surrogate Sweeps, Multi-City Equal-Weight Surrogate Alignment, High-Order Dynamic Scene Controls & Experimental CSV Calibration Overlay

- **Status**: Accepted
- **Date**: 2026-12-16
- **Stage**: 29

## Context

Following Stage 28 (`ADR 0028`), an end-to-end requirement audit against `sysetm_requirement.md` identified six remaining engineering and scientific refinements needed to achieve complete closure across every workflow (with bilingual UI explicitly excluded by stakeholder decision in favor of a unified academic English interface):

1. **Cross-Year Seasonal Timeline & Navigation Polish**:
   - Stage 28 enabled cross-year Southern Hemisphere seasonal global batches (`start_month > end_month`, e.g., `Dec–Feb` summer), but `frontend/src/lib/checkpoint-cells.ts` still evaluated `month < startMonth || month > endMonth` (marking all 12 months `"outside"` when `startMonth = 12, endMonth = 2`) and `global-analysis/[batchId]` computed `endMonth - startMonth + 1` (`-9` months).
   - `NavBar.tsx` pointed its brand logo to `/simulations/weather` rather than `/` (leaving the Home Fast Closed-Loop Workbench unreachable from the top header), and `navigation.ts` still referenced `"2-6"` instead of `"2-16"` curves.
2. **Surrogate Peak `SET*` Aggregation & Multi-City Equal-Weight Surrogate Alignment**:
   - `surrogate/screening.py::MAX_AGGREGATED` included `peak_skin_temperature_c` and `peak_core_temperature_c` but omitted `peak_set_temperature_c`, causing `Accumulator` to take a day-weighted mean rather than the maximum across sample days.
   - `optimization/surrogate_assist.py::SurrogateMetricModel` pooled sample-day weights across cities in multi-city mode rather than computing per-city weighted means first and combining equally across cities (`mean` or `worst_case`), diverging slightly from `optimization/metrics.py::aggregate_city_metrics` whenever one city had skipped sample days.
   - Frontend closed-loop handoffs from multi-city inverse-design / robustness runs collapsed to `[city_id]` instead of pre-populating multi-city batch simulation mode (`batch_cities`) and preserving cross-year month spans (`inferContiguousMonthSpan`).
3. **`SET*` Comfort Analytics in Global Batches & Climate Atlases + Cross-Year Atlases & JSON Export**:
   - Although transient two-node simulations (`TimeSeriesPoint.set_temperature_c`) and `S28-M8` (`mean_set_cooling_c`) already modeled ASHRAE 55 two-node Standard Effective Temperature (`SET*`), global batch adaptation summaries (`DailyAdaptationResult`, `MonthlyAdaptationResult`, `CityClimateAdaptationSummary`, GeoJSON/CSV/ZIP exports, and `batch_comparison.py`) and Climate Atlas queries (`AtlasCityPrediction`, `AtlasMaterialSummary`) did not yet expose `SET*` reduction (`°C`).
   - `AtlasCreate` still forbade `start_month > end_month` and only offered CSV export (`/query/export`).
4. **Literature Presets / Material Library Quick-Load & 2D Contour / Heatmap Parameter Sweep**:
   - `/surrogate/atlases/[atlasId]` and `/surrogate/sweep` lacked 1-click loading from the 8 built-in Literature Presets and saved Material Library versions, and `/surrogate/sweep` only offered 1D (`41`-point) line sweeps rather than 2D iso-contour / heatmap sweeps across arbitrary `(X, Y)` optical/thermal parameter pairs.
5. **High-Order Dynamic Scene Controls**:
   - `EnvironmentInputFields` (`/simulations/new` and `/benchmarks/gagge`) and the Home `/` 4-Climate ODE Preview did not yet expose `solar_altitude_deg` (`f_p(γ)`) or `account_for_clothing_pumping` (`ISO 9920`).
6. **Optional External Experimental / Thermal-Manikin CSV Calibration (`sysetm_requirement.md` §6)**:
   - Section 6 notes that while delivery does not depend on proprietary experimental measurements, future measured data may serve as calibration input. Providing a purely optional client-side time-series CSV overlay and bias/MAE/RMSE calibration panel fulfills this extension path without introducing any external data dependency.

## Decisions

1. **Zero-DDL Persistence & Strict Hash Invariance**:
   - `MODEL_VERSION` (`"0.11.0"`), `MODEL_PARAMETER_SET_VERSION` (`"6.0.0"`), `GlobalBatchCreate`, and `SurrogateDatasetCreate` canonical JSON hashes remain untouched.
   - City-level `annual_average_set_improvement_c` and `set_improvement_p50_c / p90_c / p95_c` are persisted inside `GlobalCityResult.analytics_json` (`JSONB`) and deserialized as optional fields (`None` on pre-Stage-29 rows and checkpoints), requiring **zero PostgreSQL DDL migrations** and preserving 100% of stored datasets, models (`S28-M8`), atlases (`S28-A3`), and checkpoints.
2. **Surrogate Peak & Multi-City Isomorphism**:
   - `MAX_AGGREGATED` now includes `"peak_set_temperature_c"`.
   - `SurrogateMetricModel` aggregates per city first and combines across cities via `aggregate_city_triples(..., mode=request.city_aggregation)` (`mean` equal-city-weight average with `max` for peaks, or `worst_case` `min`/`max`), matching `aggregate_city_metrics` identically.
3. **Cross-Year (`start_month > end_month`) Climate Atlases & `SET*` Atlas Queries**:
   - `AtlasCreate` permits `start_month > end_month` (requiring `year < 2100`), exposing `ordered_year_months` (`[(year, start..12), (year+1, 1..end)]`) and `spanned_years`, passed through `SampleWindowSpec.year_months` so cross-year Atlases and their physics verification batches share identical calendar dates and day weights (including leap-year Februaries).
   - `span_temporal_status` enforces conservative `ADR 0019 / 0020` temporal governance across all years spanned by a cross-year Atlas.
   - `query_atlas` computes `annual_mean_set_cooling_c` whenever the underlying surrogate model predicts `mean_set_cooling_c` (immediately active on `S28-A3` / `S28-M8` without rebuilding!), and `POST /api/v1/surrogate/atlases/{id}/query/export?format=csv|json` supports both CSV and structured JSON export.
4. **2D Contour / Heatmap Parameter Sweep with Domain-Gated Resolution**:
   - `/surrogate/sweep` supports both `1D Curve (41 pts)` and `2D Contour / Heatmap` (`21 × 21 = 441` points `<= 500` for millisecond trusted surrogate evaluation, automatically stepping down to `7 × 7 = 49` points `<= 64 = PHYSICS_LIMIT_PER_REQUEST` when authoritative ODE physics fallback is required), masking physically impossible optical cells (`ρ_sol + τ_sol > 1` or `ε_ir + τ_ir > 1`) as `null`.
5. **High-Order Scene Controls & Optional Experimental CSV Calibration Overlay**:
   - `EnvironmentInputFields` exposes optional `solar_altitude_deg` (`0–90°`) and `account_for_clothing_pumping`, and the Home 4-Climate Preview offers opt-in dynamic solar-altitude and clothing-pumping toggles (defaulting to `false` to preserve baseline Atlas parity).
   - `ExperimentalOverlayPanel` (`lib/experimental-overlay.ts`) is embedded as a collapsible optional tool on `/simulations/[jobId]`, `/simulations/new`, and `/benchmarks/gagge`, computing interpolated `MAE`, `RMSE`, `Mean Bias (Sim − Exp)`, `Bias-Corrected RMSE`, and `Pearson r` with constant-offset trajectory preview and CSV report export.

## Consequences

- Every functional, physical, inverse-design, surrogate, global-atlas, and future-calibration clause in `sysetm_requirement.md` is closed end-to-end while keeping all 65+ persisted PostgreSQL surrogate artifacts hash-valid and current.
