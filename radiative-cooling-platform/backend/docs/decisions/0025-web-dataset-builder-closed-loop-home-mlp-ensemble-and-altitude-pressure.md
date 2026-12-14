# ADR 0025: Web Surrogate Dataset Builder, Closed-Loop Home Workbench, MLP Ensemble Surrogate, and High-Altitude Barometric Correction

- **Status**: Accepted
- **Date**: 2026-12-14
- **Stage**: 25

## Context

A line-by-line audit of `sysetm_requirement.md` after Stage 24 identified four remaining capabilities needed for 100% requirement closure:

1. **Browser-Driven Surrogate Dataset Generation (§4.5, §5.6)**: While `POST /api/v1/surrogate/datasets/estimate` and `POST /api/v1/surrogate/datasets` existed on the backend, researchers still needed a CLI script to create training datasets instead of configuring Sobol material spaces, cities, and weather years in the Web UI.
2. **Guided Material-to-Global-Climate Closed-Loop Home Workbench & Canonical Cases (§2, §4.1, §4.2, §4.4, §6)**: Navigating to `/` redirected immediately to `/simulations/new` rather than providing a single-screen closed-loop demonstration from textile optical/thermal sliders to multi-climate cooling predictions and one-click canonical case studies (Dubai 2-hour street walk, Guangzhou August inverse design, Four Typical Climates matrix, Lhasa plateau solar exposure).
3. **Selectable Surrogate Regressor Family with Ensemble Uncertainty (§4.5)**: The surrogate training pipeline supported `HistGradientBoostingRegressor` with quantile + split-conformal intervals, whereas §4.5 specifies tabular regression via gradient boosting *or small neural networks* with quantile *or ensemble* uncertainty.
4. **High-Altitude Barometric Pressure Physics & Final Two Raw Exports (§1, §4.1, §4.3)**: High-altitude plateau cities such as Lhasa (`3650 m`, ~`64.5 kPa`) experience ~36% lower air density than sea level, altering convective heat transfer and evaporative mass diffusion. In addition, `/benchmarks/gagge` and `/surrogate/models/[modelId]` needed structured CSV/JSON table exports alongside existing simulation, batch, screening, and atlas exports.

## Decision

1. **Web Surrogate Dataset Builder (`/surrogate/datasets/new`)**:
   - Add `estimateSurrogateDataset` and `createSurrogateDataset` to the frontend API client and build `/surrogate/datasets/new` with multi-city chips, multi-year selection (`1–6` years), month toggles, Sobol power-of-two material counts (`16–4096`), decision variable range editors, literature garment pickers, and debounced thermal simulation cost estimation.

2. **Home `/` Guided Closed-Loop Demo Workbench & Canonical Case Studies**:
   - Replace the `/` redirect with an interactive workbench that combines literature preset loading and parameter sliders (`solar_reflectance`, `infrared_emissivity`, `clothing_insulation_clo`, optional `evaporative_resistance_m2pa_w`) with:
     - Instant 4-climate physics evaluation (`POST /api/v1/simulations/run` across representative noon boundary conditions for Guangzhou, Singapore, Dubai, and Lhasa `3650 m`), working with zero external dependencies on fresh deployments;
     - Millisecond Global Climate Atlas querying (`POST /api/v1/surrogate/atlases/{id}/query`) whenever a completed Atlas is present;
     - Direct closed-loop handoff to Material Library persistence, `/simulations/weather`, 4-climate batch matrix comparison, and `/optimizations/new`.
   - Support `?case=...` query-parameter prefilling on `/simulations/weather` and `/optimizations/new`.

3. **Small Neural Network Ensemble Surrogate (`mlp_ensemble`) & Model Validation Export**:
   - Extend `SurrogateTrainingCreate`, `ValidationReport`, and `SurrogateModelResponse` with `regressor_type: Literal["gradient_boosting", "mlp_ensemble"] = "gradient_boosting"`.
   - Implement `MlpEnsembleEstimator` in `app/services/surrogate/training.py` using `StandardScaler` on features and targets, a seeded bootstrap ensemble of `MLPRegressor` networks (default `5` networks of hidden layers `(64, 32)`), Gaussian ensemble spread `mean ± z * std`, and split-conformal calibration (`conformal_margin`) on held-out calibration groups.
   - Keep `CURRENT_BUNDLE_FORMAT = 5` because `MlpEnsembleEstimator` satisfies the exact `.predict(features) -> (point, lower, upper)` and `.margin` protocol consumed by `predictor.py`.
   - Add `GET /api/v1/surrogate/models/{model_id}/export?format=csv|json`.

4. **Optional High-Altitude Barometric Pressure Correction & Gagge Benchmark Export**:
   - Add `account_for_elevation_pressure: bool = False` to `EnvironmentAssumptions`, omitted during serialization when `False` so every default ERA5 request hash, parameter fingerprint, and stored Surrogate/Atlas context hash stays byte-identical.
   - Add optional `atmospheric_pressure_pa: float | None = None` (`30000..110000 Pa`) to `EnvironmentInput`.
   - When enabled in weather-driven runs, derive barometric pressure from `city.elevation_m` using the ISA troposphere relation $P(z) = 101325 (1 - 2.25577 \times 10^{-5} z)^{5.25588}$, scale convective heat transfer by $(P / P_0)^{0.55}$, scale the psychrometric Lewis relation by $\text{LR}(P) = \text{LR}_0 (P_0 / P)$, and scale intrinsic porous clothing evaporative resistance by $(P / P_0)$ following Nishi & Gagge (1977).
   - Add client-side UTF-8 BOM CSV and JSON export actions to `/benchmarks/gagge`.

## Consequences

- **Zero Breaking Changes**: `MODEL_VERSION = "0.11.0"`, `MODEL_PARAMETER_SET_VERSION = "6.0.0"`, `test_golden_dubai_2h.py`, and all 59 stored Surrogate/Atlas SHA-256 hashes remain completely invariant when `account_for_elevation_pressure` is `False` (default) and `regressor_type` is `"gradient_boosting"` (default).
- **Complete `sysetm_requirement.md` Coverage**: Every functional, physical, machine-learning, export, and closed-loop demonstration requirement in `sysetm_requirement.md` §§1–6 is now operable end-to-end from the Web UI.
