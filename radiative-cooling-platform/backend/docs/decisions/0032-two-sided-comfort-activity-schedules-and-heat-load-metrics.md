# ADR 0032: All-Season Two-Sided SET* Comfort & Overcooling Penalty, Piecewise Activity Schedules, and Heat-Load / Sweat / Dehydration Metrics

* **Status**: Accepted
* **Date**: 2026-12-16
* **Stage**: 32

## Context

An audit of the Stage 31 platform against `sysetm_requirement.md` identified three P1 refinements where core modules existed in full, yet specific physical/functional aspects remained single-sided or constant:

1. **All-Season Two-Sided Comfort & Cool-Season Overcooling (`sysetm_requirement.md` §1, §4.2)**:
   - Prior metrics scored cooling improvements monotonically ("cooler is always better") and `GlobalBatchCreate` defaulted to hot-sunny exposure filtering (`T_air >= 30 °C`, `GHI >= 300 W/m²`), while the 16 built-in cities were exclusively tropical, arid, or subtropical-highland.
   - In cool seasons, overcast weather, or temperate cities, high-emissivity / IR-transparent radiative-cooling textiles can push `SET*` below the comfort zone (overcooling).
2. **Piecewise Activity & Micro-Environment Schedules (`sysetm_requirement.md` §4.2, §4.3)**:
   - `PersonInput` held a single constant `(met, walking_speed_m_s, position)` for the entire duration, preventing multi-phase real-world exposures such as commuting (`sun walk -> shaded wait -> indoor transit -> sun walk -> indoor office`) or occupational work-rest cycles.
3. **Environmental Heat-Load, Sweat-Loss, and Dehydration Metrics (`sysetm_requirement.md` §4.2, §4.4, §5.4)**:
   - Optimization objectives and constraints covered temperatures and `SET*` / threshold degree-hours, without explicit `W/m²` environmental heat-load reduction ("散熱效能 / 熱負荷") or cumulative sweat-loss / body-mass dehydration safety constraints.

## Decisions

1. **Zero-DDL Persistence, Omit-When-Default Serialization, & Bit-Identical Constant Path**:
   - `MODEL_VERSION` (`"0.11.0"`) and `model_parameters` remain untouched.
   - `PersonInput.activity_schedule` (omitted when `None`) and `comfort_band_lower_set_c = 22.2` / `comfort_band_upper_set_c = 25.6` on `GlobalBatchCreate`, `OptimizationCreate`, and `SurrogateDatasetCreate` (omitted when equal to defaults) keep every default canonical JSON payload and SHA-256 (`context_sha256`, `request_sha256`, `parameter_fingerprint`) byte-identical to Stage 31.
   - When `activity_schedule` is `None`, `two_node._integrate` executes the single-`solve_ivp` code path unchanged, producing bit-identical temperature and comfort trajectories.
2. **Two-Sided `SET*` Discomfort & Overcooling Metrics + Temperate Cities**:
   - Relative to the configurable ASHRAE `SET*` comfort band `[L, U]` (default `[22.2, 25.6] °C`), we define exact piecewise-linear integrals (`deficit_integral` + `excess_integral`):
     - `set_discomfort_degree_hours` (`DDH`): $\frac{1}{60}\int [\max(0, \text{SET*} - U) + \max(0, L - \text{SET*})]\,dt$
     - `set_cold_degree_hours` (`CDH`): $\frac{1}{60}\int \max(0, L - \text{SET*})\,dt$
     - `mean_comfort_benefit_degree_hours`: $\text{DDH}_{\text{control}} - \text{DDH}_{\text{candidate}}$
   - Global batch city rollups compute `TwoSidedComfortSummary` across **all** sampled days (independent of hot/sunny eligibility filters), storing `analytics_json["two_sided_comfort"]` (zero DDL) with `net_comfort_benefit_degree_hours`, `overcooling_degree_hours = sum_s w_s max(0, CDH_rc - CDH_ctrl)`, and `overcooling_weighted_days` (`CDH_rc - CDH_ctrl > 0.01 °C·h`).
   - Added 4 temperate / continental / Mediterranean cities (`beijing`, `london`, `melbourne`, `madrid`; 20 built-in cities total). Untrained cities automatically trigger `physics_required` domain gating on `S31-M9`.
3. **Piecewise Activity & Micro-Environment Schedules**:
   - Extended `ACTIVITY_PRESETS` to 7 presets (`seated_rest` `1.0 met`, `outdoor_labor` `4.0 met`, `jogging` `7.0 met`) and added `ActivityPhase` (`sun | shade | indoor`) plus 120-minute `commute_120` and `outdoor_work_120` templates.
   - Module-level micro-environment assumptions (outside `model_parameters`): `shade` blocks direct beam (`DNI = 0`, `GHI = DHI` or `0.2 * GHI` without split, `T_mrt = T_air`, `F_sky <= 0.2`); `indoor` sets `T_air = T_mrt = T_sky = indoor_air_temperature_c`, `RH = indoor_RH`, `GHI = 0`, `F_sky = 0`, `v_air = 0.1 m/s`.
   - `_integrate` chains per-phase `solve_ivp` integrations with continuous state handoff, a `10 s` piecewise energy-audit grid, and phase-specific `met` for `SET*` / `TSENS` / `DISC`. `GaggeBenchmarkRequest` rejects `activity_schedule` explicitly because the ASHRAE reference port assumes constant boundary conditions.
4. **Heat-Load, Regulatory Sweat-Loss, & Dehydration Metrics + Central `METRIC_DIRECTIONS`**:
   - Added `mean_environmental_heat_load_w_m2` ($Q_{\text{sol,abs}} - Q_{\text{conv}} - Q_{\text{lw}}$), `mean_heat_load_reduction_w_m2` ($\text{control} - \text{candidate}$), `mean_sweat_loss_g` ($\int \dot{m}_{\text{rsw}} A_D\,dt / 3600$, capturing total regulatory sweat secretion including dripping sweat), and `peak_dehydration_percent` ($100 \cdot m_{\text{sweat}} / m_{\text{body}}$; respiratory water loss excluded).
   - Centralized `METRIC_DIRECTIONS` and `MAX_AGGREGATED_METRICS` across all 19 `MetricName`s so multi-city aggregation, DE objectives/constraints, surrogate screening, and frontend `defaultSense` never rely on `"cooling" in name` heuristics.
   - Training a new Stage 32 target against a pre-Stage-32 Parquet dataset returns HTTP `422` with explicit missing-column guidance.

## Limitations

- `shade` and `indoor` phase transitions apply step boundary changes without building thermal-mass modeling; respiratory moisture loss is excluded from `WaterBalanceSummary`.
- Pre-Stage-32 persisted surrogate datasets (`S31-D8`) retain their 12 original label columns; training models on the 7 new Stage 32 targets requires generating a Stage 32+ dataset.
