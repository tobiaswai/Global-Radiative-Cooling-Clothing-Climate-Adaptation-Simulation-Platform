# ADR 0030: Optical-Simplex Sobol Sampling, Material-Space Domain Gating, 8-Variable & Cross-Year Multi-City Parity, Multi-Metric Global Map, and Paired-$\Delta T$ Calibration

* **Status**: Accepted
* **Date**: 2026-12-16
* **Stage**: 30

## Context

Following Stage 29 (`ADR 0029`), all primary functional chapters in `sysetm_requirement.md` (§1–§6) were operational. A post-Stage-29 numerical and cross-module audit identified five remaining precision and consistency seams:

1. **8D Optical-Simplex Sampling Starvation & Material-Space Domain Blindness (§4.5)**:
   - Standard hypercube scrambled Sobol sampling (`sampling_strategy = "sobol"`) draws uniformly in $[L, U]^d$ and discards garments violating $\rho_{\text{sol}} + \tau_{\text{sol}} \le 1$ or $\max(\varepsilon_w, \varepsilon_{\text{out}}, \varepsilon_g) + \tau_{\text{IR}} \le 1$.
   - In 8D (`ε_w, ε_out, ε_g ∈ [0.10, 0.98]`, `τ_IR ∈ [0.0, 0.85]`), the acceptance volume for IR-transparent **NanoPE** ($\tau_{\text{IR}} \ge 0.70$, requiring all three band/zone emissivities $\le 0.30$) is $< 1\%$, starving the corner on $N = 128$–$512$ Sobol draws while wasting $> 45\%$ of draws to rejection.
   - `domain.py::ContextDomain` checked kNN distance only over weather/anchor context features while checking material parameters solely via 1D marginal bounds (`box_mask`), marking starved 8D simplex corners as `within_domain = True` instead of triggering authoritative two-node ODE fallback.
2. **8-Variable Inverse Design, Multi-City Screening Aggregation, & Cross-Year Seasonal Windows (§4.4 & §4.5)**:
   - `OptimizationCreate.variables` capped decision variables at `6` even though 8D surrogate datasets and models support all `8` optical/thermal/evaporative parameters simultaneously.
   - `ScreeningCreate` pooled `weight_days` flatly across cities instead of supporting equal-city-weight `"mean"` and `"worst_case"` multi-city aggregation (with per-city candidate breakdowns), and neither `OptimizationCreate` nor `ScreeningCreate` supported contiguous cross-year Austral windows (`Dec -> Feb`).
3. **Global Batch Adaptation Map Multi-Metric Visualization & Atlas `SET*` Physics Verification (§4.3 & §4.5)**:
   - `GlobalAdaptationMap` hardcoded circle size and color exclusively to `climate_adaptation_rate_percent`, and `atlas.py::compare_with_batch` omitted `annual_mean_set_cooling_c` vs `annual_average_set_improvement_c` in Atlas-to-Global-Batch verification tables.
4. **Paired Cooling-Difference ($\Delta T = T_{\text{control}} - T_{\text{rc}}$) & Multi-Run Comparison Calibration (§6)**:
   - `ExperimentalOverlayPanel` supported single-garment absolute trajectories (`T_sk, T_cr, SET*`) on single runs/benchmarks, lacking direct paired cooling-depression calibration ($\Delta T_{\text{exp}}(t)$ vs $\Delta T_{\text{sim}}(t)$) and mounting on `/simulations/compare`.
5. **Contract, Metric Dictionary, README, & Cross-Platform Build Sync (§5.6)**:
   - `docs/metrics.md`, `README.md`, `api-contract.json`, and `frontend/package.json` (`next build --webpack` for Windows PostCSS stability) required synchronization through Stage 30.

## Decisions

1. **Opt-In Optical-Simplex Reparameterized Sobol Sampling (`sampling_strategy = "sobol_simplex"`)**:
   - Added `sampling_strategy: Literal["sobol", "sobol_simplex"] = "sobol"` to `SurrogateDatasetCreate` (excluded from `CONTEXT_FIELDS` so `context_sha256` of every existing dataset and trained model remains invariant) and optional `sampling_strategy` override on `ScreeningCreate`.
   - `"sobol_simplex"` maps scrambled Sobol unit draws onto the coupled shortwave ($\rho_{\text{sol}} + \tau_{\text{sol}} \le 1$) and longwave ($\max_k \varepsilon_k + \tau_{\text{IR}} \le 1$) optical simplexes via deterministic boundary-enriched piecewise-linear conditioning (`OPAQUE_IR_BOUNDARY_ATOM = 0.20`, `OPAQUE_SOLAR_BOUNDARY_ATOM = 0.15`), yielding `0%` rejection waste, ~20% exact opaque-textile coverage ($\tau_{\text{IR}} = 0$), and dense high-$\tau_{\text{IR}}$ NanoPE coverage ($\tau_{\text{IR}} \in [0.70, 0.85]$).
2. **Joint Material-Space Nearest-Neighbor Domain Gate (`fit_material_domain` & `MATERIAL_DISTANCE`)**:
   - Added `fit_material_domain` (`domain.py`) calibrated from leave-one-out `k=2` nearest-neighbor spacing (`quantile = 0.95`, `margin = 1.15`) across distinct training materials (`material_index`), persisted in `bundle["material_domain"]` (returning `None` on pre-Stage-30 bundles for seamless backward compatibility).
   - Queries exceeding `material_domain.threshold` append `"material_distance"` to `out_of_domain_features`, triggering automatic two-node physics ODE fallback in `predict_from_weather` and marking Atlas city predictions as `source = "physics_required"`.
3. **8-Variable Optimization, Multi-City (`mean` / `worst_case`) Screening, & Contiguous `cross_year` Windows**:
   - Raised `MAX_OPTIMIZATION_VARIABLES` from `6` to `8` across `OptimizationCreate` and `/optimizations/new`.
   - Added `resolve_season_year_months` and opt-in `cross_year: bool = False` (omitted when `False` in `OptimizationCreate` serialization) to `OptimizationCreate` and `ScreeningCreate`, evaluating late-year months in `year` and early-year months in `year + 1` with `span_temporal_status` governance.
   - Upgraded `run_screening` and `export_screening_csv` to aggregate per-city `Accumulator` triples via `aggregate_city_triples(..., mode=request.city_aggregation)` (`"mean"` or `"worst_case"`) and expose `per_city_surrogate` & `per_city_physics` on `ScreeningCandidate`.
4. **5-Metric Global Adaptation Map & Atlas `SET*` Verification Row**:
   - Upgraded `GlobalAdaptationMap` with real-time MapLibre paint switching across `Adaptation Rate (%)`, `Mean Skin Cooling (°C)`, `Mean SET* Reduction (°C)`, `Skin °C·h Avoided`, and `Effective Cooling Hours (h)`, dynamic legends, and enriched city popups.
   - Extended `atlas.py::compare_with_batch` to evaluate `annual_mean_set_cooling_c` against `annual_average_set_improvement_c` whenever `SET*` is modelled.
5. **Paired Cooling-Difference ($\Delta T$) Calibration & Repository Sync**:
   - Added `buildPairedCoolingSeries` and `mode: "paired_delta"` CSV parsing (direct `delta_*` / `*_cooling_c` columns or automatic `control_* − rc_*` differencing) across `/simulations/[jobId]`, `/simulations/new`, `/simulations/compare`, and `/benchmarks/gagge`.
   - Updated `frontend/package.json` (`"build": "next build --webpack"`), `docs/metrics.md`, `README.md`, and `api-contract.json`.

## Consequences

* **Positive**: Eliminates 8D optical-simplex sampling waste and silent NanoPE corner extrapolation; unifies 8-variable, multi-city (`mean` / `worst_case`), and cross-year semantics across optimization, screening, global batches, and atlases; requires zero Alembic DDL migrations and breaks zero existing SHA-256 hashes or stored artifacts.
* **Trade-offs**: Legacy pre-Stage-30 pickle bundles do not contain `bundle["material_domain"]` unless retrained, preserving deterministic reproduction of historical runs while protecting all Stage 30+ models.
