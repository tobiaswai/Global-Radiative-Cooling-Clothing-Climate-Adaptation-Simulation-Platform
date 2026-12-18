# ADR 0035: Climate-Stratified Global Surrogate Training, Stage-32 Atlas Comfort/Heat-Load Layers, Context-Aware Model Registry, Physics Scenario Override, and Multi-Variant Warm-Start

* **Status**: Accepted
* **Date**: 2026-12-17
* **Stage**: 35

## Context

An end-to-end audit of the Stage 34 platform (`ADR 0034`) against `sysetm_requirement.md` (§2, §4.2–§4.5) identified three primary (P1) coverage and generalizability gaps in the machine-learning surrogate and inverse-design acceleration pipeline:

1. **Global Climate Domain Coverage (`G1`, `sysetm_requirement.md` §2, §4.5)**:
   - The persisted Stage 31/33 production model (`S33-M10`) was trained on 16 predominantly tropical, arid, and subtropical-highland cities. Temperate built-in cities added in Stage 32 (`beijing`, `london`, `melbourne`, `madrid`) and cool-temperate / continental / high-elevation cells on the global `10.0°` land grid (`127` cells) frequently fell outside the context domain (`physics_required`).
   - Expanding to `44` sites (`20` built-in cities + `24` climate-stratified global land-grid medoids) × `3` years × `10` targets increases cross-validation workload roughly `7×`, requiring deterministic multi-core training parallelism and optional grouped city hold-out folds (`city_holdout_folds`).
2. **Stage-32 Metrics in Surrogate Models & Climate Atlases (`G2`, `sysetm_requirement.md` §4.2, §4.5)**:
   - Stage 32 (`ADR 0032`) introduced environmental heat-load reduction (`mean_heat_load_reduction_w_m2`), two-sided ASHRAE `SET*` net comfort benefit (`mean_comfort_benefit_degree_hours`), cool-season overcooling (`set_cold_degree_hours` / `overcooling_degree_hours`), sweat loss (`mean_sweat_loss_g`), and dehydration (`peak_dehydration_percent`). None of these targets were trained in a persisted surrogate model or exposed on `SurrogateAtlas` queries, map layers, CSV exports, or physics verification comparisons.
3. **Single-Context Surrogate Binding (`G3`, `sysetm_requirement.md` §4.3–§4.5)**:
   - Every surrogate model is bound to a single fixed `(person, local_start_hour, duration_minutes, environment_assumptions)` context (`context_sha256`). Previously:
     - Default model auto-selection (`resolve_model(..., model_id=None)`) simply chose the most recently completed model without distinguishing general-purpose canonical models (`12:00`, `120 min`, open site, constant activity) from specialized context models (e.g., morning `commute_120` schedule or `urban_canyon_aspect_ratio = 1.0`).
     - Interactive 1D/2D sweeps (`/surrogate/sweep`) could not override activity schedules, exposure hours, or microclimate assumptions on the fly via physics mode.
     - Assumption-robust inverse design (`OptimizationCreate.assumption_variants`, `ADR 0033`) locked `initialization = "latinhypercube"` because a single `surrogate_model_id` could not match multiple variant contexts simultaneously.

## Decisions

1. **Deterministic Parallel Cross-Validation & Grouped City Hold-Out Folds (`training.py`)**:
   - Extracted top-level `_fit_predict_fold` and parallelized `(fold, target)` cross-validation fits plus final multi-target fits via `joblib.Parallel` (`backend="loky"`, `inner_max_num_threads=1`) controlled by `SURROGATE_TRAINING_N_JOBS` (default `1`), preserving bit-identical out-of-fold predictions relative to serial execution.
   - Added optional `city_holdout_folds: int | None = Field(default=None, ge=3, le=50)` on `SurrogateTrainingCreate` (omitted when `None`). When set, `leave_one_city` partitions distinct cities via `GroupKFold(n_splits=min(K, distinct))` while continuing to report per-city out-of-fold MAE and in-domain shares across every held-out city (`## leave_one_city (K grouped city folds)`).
2. **Climate-Stratified `44`-Site Dataset (`S35-D9`), `10`-Target Model (`S35-M11`), & Global `10°` Land Atlas (`S35-A7`)**:
   - Prefetched 2023 ERA5 meteorology across all `127` global `10.0°` land cells (`[-55°, 65°] × [-180°, 180°]`) and clustered 6 standardized climate descriptors (annual mean $T_a$, monthly $T_a$ seasonality std, annual mean RH, annual mean GHI, elevation, normalized $|{\text{lat}}|$) via `KMeans(k=24, random_state=35)` to select `24` representative medoid grid cells alongside `20` stratified hold-out verification cells.
   - Built `S35-D9-44site-3yr-global` (`20` built-in cities + `24` global grid medoids, `2019/2021/2023`, `64` `sobol_simplex` 8-D garments/day = `101,376` rows) and trained calibrated `10`-target `S35-M11-44site-global-10target` (`['prediction', 'ranking', 'aggregate']` accepted across all `10` targets on 11-fold grouped LOCO, LOSO, and LOYO) using full-data Deep Ensembles (`n_rows >= 20,000`, `batch_size = 512`, `tol = 1e-6`, `alpha = l2_regularization`) and a localized Gaussian Shepard/Coons `AnchorBoundaryProjector` ($\sigma = 0.52$) enforcing exact zero residual at the physics anchor garment ($r(x_{\text{ctx}}, m_{\text{anchor}}) \equiv 0$) while preserving 100% backward compatibility with pre-Stage-35 pickled bundles and small datasets.
   - Extended `EnvironmentInput` physical validation bounds to subarctic/polar reanalysis extremes (`air_temperature_c >= -90 °C`, `mean_radiant_temperature_c >= -100 °C`, `sky_temperature_c >= -140 °C`, `wind_speed_m_s <= 60 m/s`) and shortened atomic temporary filenames in `dataset_io.py` / `registry.py` for Windows `MAX_PATH` safety on long `grid_*` site IDs.
3. **Stage-32 Metrics in Climate Atlases (`atlas.py`)**:
   - `build_atlas_context` records `control_set_discomfort_degree_hours`, `control_set_cold_degree_hours`, and `control_sweat_loss_g` per sample day (gracefully returning `None` for `overcooling_degree_hours` on pre-Stage-35 context Parquets).
   - `summarize_cities` and `AtlasCityPrediction` expose `annual_mean_heat_load_reduction_w_m2` (eligible in-domain days when available, else all in-domain days), `net_comfort_benefit_degree_hours`, `overcooling_degree_hours` ($\text{scale}\cdot\sum w_s \max(0, \widehat{\text{CDH}}_{\text{rc},s} - \text{CDH}_{\text{ctrl},s})$), `rc_mean_sweat_loss_g`, and `peak_dehydration_percent` with split-conformal aggregate margin clamping, appended CSV export columns, MapLibre layers, and `compare_with_batch` heat-load verification gating (`1.5 × 2.0 = 3.0 W/m²`).
4. **Context-Aware Model Registry, Physics Scenario Override, & Multi-Variant Surrogate Warm-Start**:
   - Added `app/services/surrogate/model_context.py` (`is_canonical_context`, `context_label`) exposed dynamically on `SurrogateModelResponse` (zero DDL). `resolve_model(..., model_id=None)` and frontend default selectors prefer canonical-context models so specialized context models (`S35-M12` morning commute `08:00`, `S35-M13` urban street canyon $H/W=1.0$) never hijack general-purpose defaults.
   - Added `SurrogateScenarioOverride` (`person`, `local_start_hour`, `duration_minutes`, `environment_assumptions`) on `SurrogatePredictRequest` (omitted when `None`), enforcing `mode == "physics"` (`HTTP 422` otherwise) and keying `_context_cache` by `context_sha256(spec)`.
   - Added `POST /api/v1/surrogate/models/compatible` and `OptimizationCreate.variant_surrogate_model_ids` (`build_variant_warm_start`), enabling surrogate-proposed initial populations for multi-variant min-max / mean robust optimizations while keeping Differential Evolution evaluations strictly in physics mode.

## Limitations

- Because `sobol_simplex` samples `infrared_transmittance` first over `[0, 0.85]` before scaling active band emissivities into `[l_eps, 1 - tau_ir]`, only `~0.4%` of 8-D Sobol draws fall in the IR-opaque, high-window / low-out-of-window selective-emitter corner (`selective_mir_emitter`, where 20-cell hold-out skin MAE is `0.0780 °C` vs `0.0003–0.0358 °C` across broadband metafabric, IR-transparent NanoPE, and white cotton, and `0.0367 °C` pooled across the 4-archetype panel).
- Physics-only `scenario_override` on `/surrogate/sweep` is bounded by `PHYSICS_LIMIT_PER_REQUEST = 64` (`41`-point 1D curves or `7 × 7 = 49`-point 2D grids); millisecond `21 × 21` surrogate sweeps still require training or selecting a context-matching surrogate model.
- Polar latitudes beyond `[-55°, 65°]` and small oceanic islands not resolved at `10.0°` land-mask centers remain handled via custom sites or finer regional `2.5°` / `5.0°` Atlases.
