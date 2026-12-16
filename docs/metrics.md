# Platform Metric Definitions

> **Scope**: Reference definitions for all quantitative metrics computed, persisted, exported, and validated by the Global Radiative Cooling Clothing Climate Adaptation Simulation Platform through **Stage 32** (`MODEL_VERSION = "0.11.0"`, `MODEL_PARAMETER_SET_VERSION = "6.0.0"`, API `v0.4.0`, ADRs 0001–0032).
>
> Following the repository's metric-hygiene convention, each section specifies the **formula**, **unit**, **inputs & thresholds**, **integration / aggregation window**, **canonical implementation**, and **what the metric does NOT mean**.

---

## 1. Transient Two-Node Heat-Transfer & Energy-Balance Metrics

Implemented in `app/services/two_node.py`, `app/services/scenario_summary.py`, and `app/schemas/simulation.py` (ADRs 0001–0012, 0023, 0025–0026).

### 1.1 Node & Surface Temperatures
- **`core_temperature_c` / `skin_temperature_c`** (`°C`): Instantaneous Gagge two-node core ($T_{\text{cr}}$) and skin ($T_{\text{sk}}$) temperatures solved on `[0, duration_minutes]` with node heat capacities $C_{\text{cr}} = m c_p (1 - \alpha)/A_D$ and $C_{\text{sk}} = m c_p \alpha / A_D$ ($c_p = 3490\ \text{J/(kg·K)}$, $\alpha = 0.10$, ADR 0001).
- **`clothing_surface_temperature_c`** (`°C`): Outer garment surface temperature $T_{\text{cl}}$ solved via Newton iteration of the dry + radiative + absorbed-shortwave surface balance at every evaluation (ADRs 0003, 0005, 0007, 0010). For two-zone garments (`infrared_emissivity_ground_facing != None`), reports the area-weighted outer surface temperature across sky-facing and ground-facing zones.
- **`final_core_temperature_c` / `final_skin_temperature_c`** (`°C`): Node temperatures at $t = \text{duration\_minutes}$.
- **`peak_core_temperature_c` / `peak_skin_temperature_c`** (`°C`): Maxima over all emitted `time_series` points on `[0, duration_minutes]`.
- **Not**: Spatial peak temperature of an individual organ or localized sun-exposed skin patch; the model represents a whole-body two-node average per unit DuBois surface area $A_D$.

### 1.2 Paired Garment Cooling Improvements (`SimulationSummary`)
- **`average_skin_temperature_improvement_c` / `average_core_improvement_c`** (`°C`):
  - **Formula**: Trapezoidal time-weighted mean of $\Delta T(t) = T_{\text{control}}(t) - T_{\text{rc}}(t)$ over `[0, duration_minutes]`:
    $$\overline{\Delta T} = \frac{1}{t_N - t_0} \sum_{k=0}^{N-1} \frac{\Delta T(t_k) + \Delta T(t_{k+1})}{2}\,(t_{k+1} - t_k)$$
  - **Metadata**: `averaging_method = "time_weighted_trapezoid"` (`None` only on legacy pre-Stage-6 stored records that used an unweighted point mean).
- **`final_skin_temperature_improvement_c` / `final_core_temperature_improvement_c`** (`°C`):
  - **Formula**: $T_{\text{control}}(t_N) - T_{\text{rc}}(t_N)$ at the end of the exposure window.
- **Sign convention**: Positive values (`> 0`) indicate the radiative-cooling (RC) candidate kept the wearer cooler than the control garment; negative values indicate net warming relative to control.
- **Not**: Steady-state equilibrium temperature depression or sub-ambient fabric cooling measured on a passive flat plate without metabolic heat generation.

### 1.3 Surface Heat-Flux & Thermoregulatory Channels (`TimeSeriesPoint`)
All fluxes are normalized per unit DuBois body surface area (`W/m²`):
- **`convection_w_m2`**: Sensible convective heat loss from clothing outer surface to ambient air using posture/walking relative air speed $v_{\text{rel}}$ (ADR 0012) and altitude barometric pressure scaling $(P/P_0)^{0.55}$ when enabled (ADR 0025).
- **`longwave_radiation_w_m2`**: Net thermal infrared heat loss from the garment + IR-transmitted skin path ($\tau_{\text{IR}}$) to the sky ($T_{\text{sky}}$) and non-sky surroundings ($T_{\text{surround}}$), scaled by posture effective radiation area ratio $A_r / A_D$ (`0.73` standing, `0.70` sitting, ADRs 0003, 0006, 0007, 0010).
- **`longwave_window_w_m2`**: Net `8–13 µm` atmospheric-window band radiative heat loss (populated for spectrally selective emitters when `infrared_emissivity_window` is specified, ADR 0007).
- **`solar_incident_w_m2` / `solar_absorbed_by_textile_w_m2` / `solar_transmitted_w_m2` / `absorbed_solar_w_m2`**: Incident shortwave irradiance on the clothed body (beam DNI + sky diffuse DHI + ground-reflected GHI, ADR 0006), shortwave flux absorbed on the outer fabric node ($\alpha_{\text{sol}} = 1 - \rho_{\text{sol}} - \tau_{\text{sol}}$), shortwave flux transmitted directly to skin ($\tau_{\text{sol}}$), and total shortwave load accounting for AM1.5G spectral weighting when spectral data are attached (ADR 0023).
- **`evaporation_w_m2` / `maximum_evaporation_w_m2`**: Actual skin evaporative heat loss $E_{\text{sk}}$ and environment-limited evaporative capacity $E_{\max}$ (incorporating intrinsic clothing evaporative resistance $R_{e,\text{cl}}$ and sea-level/altitude Lewis-ratio scaling $P_0/P$, ADR 0025).
- **`core_to_skin_w_m2`**: Internal tissue + skin-blood-flow (`skin_blood_flow_kg_h_m2` in `kg/(h·m²)`) heat transfer from core to skin (ADR 0002).
- **`skin_wettedness`** (`-`, `[0.06, w_max]`): Fraction of skin surface effectively wet for regulatory + basal perspiration.

### 1.4 First-Law ODE Energy-Balance Diagnostics (`EnergyDiagnostics`)
Audited on a dense internal grid (`diagnostic_interval_seconds`, independent of `output_interval_minutes`):
- **`stored_energy_change_j_m2`** (`J/m²`): Exact enthalpy change $C_{\text{cr}}\Delta T_{\text{cr}} + C_{\text{sk}}\Delta T_{\text{sk}}$ between $t = 0$ and $t = \text{duration\_minutes}$.
- **`integrated_net_heat_j_m2`** (`J/m²`): Trapezoidal time integral of net heat storage rate $(M - W - Q_{\text{res}} - Q_{\text{conv}} - Q_{\text{lw}} - E_{\text{sk}} + Q_{\text{sol,eff}})$ over the audit grid.
- **`energy_residual_j_m2`** (`J/m²`): `stored_energy_change_j_m2 - integrated_net_heat_j_m2`.
- **`normalized_residual_percent`** (`%`): $|\text{energy\_residual\_j\_m2}| / \max(1.0,\ \int |q_{\text{total}}|\,dt) \times 100$. Typical platform tolerance is `< 0.05%`.
- **`maximum_core_step_c` / `maximum_skin_step_c`** (`°C`): Largest temperature jump between consecutive audit-grid samples.
- **Not**: `maximum_*_step_c` is **not** the adaptive Runge-Kutta solver's internal step size, and `normalized_residual_percent` measures numerical quadrature/ODE consistency rather than experimental validation error.

---

## 2. Dynamic Thermal Comfort & Multi-Run Comparison Metrics

Implemented in `app/services/thermal_comfort.py`, `app/services/simulation_comparison.py`, and `app/schemas/simulation_comparison.py` (Stages 23–24, ADRs 0023–0024).

### 2.1 `set_temperature_c` (Standard Effective Temperature, `SET*`)
- **Unit**: `°C` (post-processed at every `TimeSeriesPoint`, clamped to `[-40, 90] °C`).
- **Formula**: Solves via Brent's root-finding method (`xtol = 1e-5 °C`) for the uniform temperature $T_{\text{SET*}}$ of an imaginary ASHRAE Standard 55 reference enclosure (`50%` RH, calm air $h_{c,s}(\text{met})$, activity-adapted standard clothing $I_{\text{cl},s}(\text{met})$, $\varepsilon = 0.95$, $A_r/A_D = 0.72$) in which a person at the **same** instantaneous $T_{\text{sk}}$ and `skin_wettedness` $w$ loses the **same** total heat flux from the skin ($Q_{\text{conv}} + Q_{\text{lw}} - Q_{\text{sol,abs}} + E_{\text{sk}}$) as in the actual outdoor radiative environment.
- **Scenario & paired summaries (`ScenarioSummary` & `SimulationSummary`, Stage 29)**: `average_set_c`, `final_set_c`, and paired `average_set_improvement_c` (trapezoidal time-weighted mean of $\text{SET*}_{\text{control}}(t) - \text{SET*}_{\text{rc}}(t)$ over `[0, duration_minutes]`).
- **Comparison metrics**: `rc_final_set_temperature_c` (`SET*` of RC garment at $t_N$) and `final_set_temperature_improvement_c` ($\text{SET*}_{\text{control}}(t_N) - \text{SET*}_{\text{rc}}(t_N)$).
- **Not**: Air temperature or UTCI/WBGT; `SET*` maps a complex asymmetric shortwave/longwave/humidity exposure onto an equivalent indoor isothermal reference temperature.

### 2.2 `thermal_sensation` (`TSENS`) and `thermal_discomfort` (`DISC`)
- **Unit**: Dimensionless Gagge 11-point bipolar scale on `[-5.0, +5.0]` (`0` = neutral, `+1` slightly warm, `+2` warm, `+3` hot, `+4` very hot, `+5` intolerable).
- **Formula**:
  - Dynamic skin mass fraction $\alpha(m_{\text{bl}}) = \text{clip}(0.0417737 + 0.7451832 / (m_{\text{bl}} + 0.585417),\ 0.04,\ 0.90)$ and mean body temperature $T_{\text{body}} = \alpha T_{\text{sk}} + (1 - \alpha) T_{\text{cr}}$.
  - `TSENS` scales linearly with $T_{\text{body}} - T_{\text{body,low}}(M)$ below and across the evaporative regulation zone $[T_{\text{body,low}}, T_{\text{body,high}}]$.
  - `DISC` equals `TSENS` in the cold/neutral zone ($T_{\text{body}} \le T_{\text{body,low}}$) and tracks regulatory skin-wettedness strain $4.7\,(w - 0.06)/(1 - 0.06)$ in the warm zone, blended with `TSENS` when wettedness saturates under extreme heat.
- **Not**: Subjective questionnaire votes from human-subject trials; both are deterministic physiological indices derived from the two-node state.

### 2.3 `cumulative_skin_excess_degree_hours` / `cumulative_core_excess_degree_hours`
- **Unit**: `°C·h` (degree-hours).
- **Formula**: Exact analytical integral of piecewise-linear threshold exceedance from $t = 0$ up to minute $t_k$:
  $$\text{DH}(t_k) = \frac{1}{60}\int_0^{t_k} \max\!\big(0,\ T(\tau) - T_{\text{thresh}}\big)\,d\tau$$
  computed with exact zero-crossing interpolation (`app/services/optimization/metrics.py::excess_integral`). Default thresholds: `skin_threshold_c = 35.0 °C`, `core_threshold_c = 38.0 °C`.
- **Comparison metrics**: `rc_skin_excess_degree_hours`, `skin_excess_degree_hours_avoided` ($\text{DH}_{\text{control}} - \text{DH}_{\text{rc}}$), `rc_core_excess_degree_hours`, `core_excess_degree_hours_avoided`, and baseline-aligned `deltas` across `2–6` compared runs.
- **Not**: Clinical heat-stroke diagnosis thresholds or occupational permissible exposure limits (PEL).

---

## 3. Global Climate Adaptation, Heat-Stress Dose & Heatwave Metrics

Implemented in `app/services/climate_adaptation.py`, `app/services/climate_analytics.py`, `app/services/exposure_statistics.py`, `app/services/heat_stress.py`, `app/services/batch_comparison.py`, and `app/schemas/global_batch.py` (Stages 4.2–4.4, 6, 9, 13–14, ADR 0013).

### 3.1 Sample-Day Window Meteorology (`DailyAdaptationResult`)
- **`mean_air_temperature_c` / `mean_solar_radiation_w_m2` / `mean_sky_temperature_c` / `mean_surround_temperature_c`**: Trapezoidal time-weighted mean of the piecewise-linear hourly weather/boundary series strictly over the configured daily exposure window `[local_start_hour, local_start_hour + duration_minutes]`. Interpolation padding hours outside the exposure window are **never** included.
- **`maximum_air_temperature_c` / `maximum_solar_radiation_w_m2`**: Maxima over exposure-window knots (exact window endpoints plus hourly knots inside the window).
- **`daily_maximum_air_temperature_c`**: Maximum air temperature across the full 24-hour local calendar day (`[00:00, 24:00)` local time); used exclusively as the meteorological basis for heatwave detection (`HEATWAVE_TEMPERATURE_BASIS = "local_calendar_day_maximum_air_temperature"`).

### 3.2 Sampling Weights, Eligibility & Benefit Classification
- **`weight_days`** (`days`): Number of calendar days in the month represented by a simulated sample day (`annual_sampling.py`). Sum of `weight_days` over valid + skipped samples equals the calendar month length.
- **`exposure_eligible`** (`bool`): `True` when the sample day's exposure-window `mean_air_temperature_c >= minimum_air_temperature_c` (default `30.0 °C`) and/or `mean_solar_radiation_w_m2 >= minimum_solar_radiation_w_m2` (default `300.0 W/m²`), combined via `exposure_match_mode` (`"all"` or `"any"`). If both thresholds are `None`, every valid day is eligible.
- **`beneficial`** (`bool`): `exposure_eligible AND (average_skin_improvement_c >= minimum_skin_improvement_c)` (default `0.2 °C`).
- **`total_weighted_days` / `evaluated_weighted_days` / `beneficial_weighted_days`** (`days`): Sums of `weight_days` over all valid simulated days, over `exposure_eligible` days, and over `beneficial` days respectively.

### 3.3 Core Adaptation KPIs (`MonthlyAdaptationResult` & `GlobalCityResultResponse`)
- **`exposure_coverage_percent`** (`%`):
  $$\frac{\text{evaluated\_weighted\_days}}{\text{total\_weighted\_days}} \times 100$$
  Share of valid calendar days in the period whose outdoor exposure window meets the warm/sunny eligibility criteria.
- **`climate_adaptation_rate_percent`** (`%` or `None` when `evaluated_weighted_days == 0`):
  $$\frac{\text{beneficial\_weighted\_days}}{\text{evaluated\_weighted\_days}} \times 100$$
  Conditional success rate of the RC garment **given** that outdoor heat/solar conditions warrant cooling (`exposure_eligible == True`).
  - **Not**: Share of all 365 calendar days; cold or overcast days excluded by `exposure_eligible` are removed from the denominator so winter months do not artificially penalize warm-season garments.
- **`effective_cooling_hours`** (`h`):
  - **Display name**: Estimated beneficial exposure hours under the configured daily exposure scenario.
  - **Formula**: $\text{beneficial\_weighted\_days} \times \frac{\text{duration\_minutes}}{60}$.
  - **Window**: `[local_start_hour, local_start_hour + duration_minutes]` per represented calendar day.
  - **Not**: Continuous 24-hour physical cooling duration, nor a safe physiological exposure duration limit.
- **`annual_average_skin_improvement_c` / `annual_average_core_improvement_c` / `annual_average_set_improvement_c`** (`°C` or `None`, Stage 29): `weight_days`-weighted mean of `average_skin_improvement_c`, `average_core_improvement_c`, or `average_set_improvement_c` computed **over `exposure_eligible` samples** (`evaluated_weighted_days` denominator).
- **`skin_improvement_p50_c` / `p90_c` / `p95_c`, `core_improvement_p50_c` / `p90_c` / `p95_c`, & `set_improvement_p50_c` / `p90_c` / `p95_c`** (`°C`, Stage 29): `weight_days`-weighted empirical percentiles (`climate_analytics.py::weighted_percentile`) over valid simulated samples.

### 3.4 Annual & Monthly Heat-Stress Outcome Summary (`HeatStressSummary`, ADR 0013)
- **`control_skin_excess_degree_hours` / `rc_skin_excess_degree_hours` / `control_core_excess_degree_hours` / `rc_core_excess_degree_hours`** (`°C·h`):
  $$\sum_{s \in \text{valid samples}} w_s \cdot \text{DH}_s$$
  Annualized (or period-total) cumulative excess degree-hours under the configured daily exposure window.
- **`skin_excess_degree_hours_avoided` / `core_excess_degree_hours_avoided`** (`°C·h`): $\text{DH}_{\text{control}} - \text{DH}_{\text{rc}}$.
- **`skin_excess_reduction_percent`** (`%` or `None` when `control_skin_excess_degree_hours <= 0`):
  $$\frac{\text{DH}_{\text{skin,control}} - \text{DH}_{\text{skin,rc}}}{\text{DH}_{\text{skin,control}}} \times 100$$
- **`control_core_exceedance_days` / `rc_core_exceedance_days`** (`days`):
  $$\sum_{s \in \text{valid samples}} w_s \cdot \mathbb{I}\!\big[\text{peak } T_{\text{cr},s} > \text{core\_threshold\_c}\big]$$
- **Important distinction vs `effective_cooling_hours`**: **All** valid simulated days contribute to `HeatStressSummary` (not only `exposure_eligible` days), because excess degree-hours are naturally zero on cool days and capture any unexpected heat-trapping penalty on mild/warm transition days.

### 3.5 All-Season Two-Sided SET* Comfort, Overcooling & Water-Balance Metrics (`TwoSidedComfortSummary`, Stage 32, ADR 0032)
- **`set_discomfort_degree_hours` (`DDH`) & `set_cold_degree_hours` (`CDH`)** (`°C·h`):
  $$\text{DDH} = \frac{1}{60}\int_0^{t_N}\!\big[\max(0,\ \text{SET*}(t) - U) + \max(0,\ L - \text{SET*}(t))\big]\,dt,\qquad \text{CDH} = \frac{1}{60}\int_0^{t_N}\!\max(0,\ L - \text{SET*}(t))\,dt$$
  where `[L, U]` is the configurable ASHRAE `SET*` comfort band (`comfort_band_lower_set_c = 22.2 °C`, `comfort_band_upper_set_c = 25.6 °C`).
- **`mean_comfort_benefit_degree_hours` / `net_comfort_benefit_degree_hours`** (`°C·h`): $\text{DDH}_{\text{control}} - \text{DDH}_{\text{rc}}$ (day-weighted mean in optimization/surrogate; annualized weighted sum across **all** sampled days in global batches). Positive values indicate warm-season heat relief exceeds cool-season overcooling.
- **`overcooling_degree_hours` & `overcooling_weighted_days`** (`°C·h`, `days`):
  $$\sum_{s \in \text{valid samples}} w_s \cdot \max\!\big(0,\ \text{CDH}_{\text{rc},s} - \text{CDH}_{\text{control},s}\big),\qquad \sum_{s \in \text{valid samples}} w_s \cdot \mathbb{I}\!\big[\text{CDH}_{\text{rc},s} - \text{CDH}_{\text{control},s} > 0.01\big]$$
- **`mean_environmental_heat_load_w_m2` & `mean_heat_load_reduction_w_m2`** (`W/m²`): Time-weighted mean of $(Q_{\text{sol,abs}} - Q_{\text{conv}} - Q_{\text{lw}})$ and paired reduction $\text{control} - \text{candidate}$ per unit DuBois area.
- **`total_sweat_loss_g` (`mean_sweat_loss_g`) & `dehydration_percent_body_mass` (`peak_dehydration_percent`)** (`g`, `%`): Trapezoidal audit-grid integral of regulatory sweat secretion $\frac{A_D}{3600}\int \dot{m}_{\text{rsw}}(t)\,dt$ (including non-evaporated dripping sweat; excluding respiratory water loss) and percentage of `body_mass_kg`.
- **Not**: Full-day 24 h heat-stress burden or clinical morbidity risk.

### 3.5 Heatwave Event Metrics (`HeatwaveEvent`)
Available **only** when `enable_heatwave_analysis == True`, `analysis_resolution == "daily"`, and `daily_stride_days == 1` (contiguous calendar days required; otherwise `heatwave_analysis_available = False` with explicit `heatwave_unavailable_reason`):
- **Event definition**: Any contiguous run of $\ge \text{heatwave\_minimum\_consecutive\_days}$ (default `3`) days with `daily_maximum_air_temperature_c >= heatwave_temperature_threshold_c` (default `35.0 °C`).
- **Metrics**: `heatwave_event_count`, `longest_heatwave_days`, per-event `duration_days`, `mean_maximum_air_temperature_c`, `peak_air_temperature_c`, `mean_skin_improvement_c`, `p90_skin_improvement_c`, and `beneficial_day_count`.

### 3.6 Data Quality (`data_quality.skipped_*`) & Multi-Batch Comparison
- **`skipped_sample_count` / `skipped_weighted_days` / `skip_reasons`**: Planned sample days rejected by `weather_quality.py` (`WEATHER_INSUFFICIENT_COVERAGE`, `WEATHER_GAP_IN_WINDOW`, `WEATHER_MISSING_VARIABLE`, etc.). Skipped days are **excluded** from `total_weighted_days`; they count neither as evaluated nor as beneficial.
- **Multi-batch comparison (`BatchComparisonResponse`)**: Aligns `2–6` completed batches across `common_city_ids`, reporting per-city `deltas` ($\text{value} - \text{baseline}$), `ComparisonSummary.mean_delta`, and cross-city `RankAgreement.spearman` ($\rho_s \in [-1, 1]$).

---

## 4. Inverse Design, Requirement Frontier & Robustness Metrics

Implemented in `app/services/optimization/metrics.py`, `app/services/optimization/objective.py`, `app/services/optimization/requirement_map.py`, `app/services/optimization/robustness.py`, `app/schemas/optimization.py`, and `app/schemas/robustness.py` (Stages 3, 10, 17, 21, ADRs 0007, 0017, 0021).

### 4.1 Candidate `EvaluationMetrics` (`MetricName`)
Evaluated across prepared sample days with sample weights $w_s$:

| Metric (`MetricName`) | Unit | Aggregation across sample days $s$ |
|---|---|---|
| `mean_skin_temperature_c` | `°C` | $\sum_s w_s \overline{T}_{\text{sk},s} / \sum_s w_s$ (trapezoidal mean per day) |
| `peak_skin_temperature_c` | `°C` | $\max_s T_{\text{sk,peak},s}$ (worst-case peak across all sample days) |
| `peak_core_temperature_c` | `°C` | $\max_s T_{\text{cr,peak},s}$ (worst-case peak across all sample days) |
| `skin_exceedance_fraction` | `-` `[0, 1]` | Weighted mean of exact piecewise-linear time fraction with $T_{\text{sk}}(t) > T_{\text{sk,thresh}}$ |
| `core_exceedance_fraction` | `-` `[0, 1]` | Weighted mean of exact piecewise-linear time fraction with $T_{\text{cr}}(t) > T_{\text{cr,thresh}}$ |
| `skin_excess_degree_hours` | `°C·h` | Weighted mean per-exposure excess degree-hours above `skin_threshold_c` |
| `core_excess_degree_hours` | `°C·h` | Weighted mean per-exposure excess degree-hours above `core_threshold_c` |
| `mean_skin_cooling_c` | `°C` | Weighted mean of trapezoidal $\overline{T_{\text{sk,control}} - T_{\text{sk,candidate}}}$ |
| `mean_core_cooling_c` | `°C` | Weighted mean of trapezoidal $\overline{T_{\text{cr,control}} - T_{\text{cr,candidate}}}$ |
| `mean_set_temperature_c` | `°C` | Weighted mean of trapezoidal $\overline{\text{SET*}_{\text{candidate}}}$ (Stage 28) |
| `peak_set_temperature_c` | `°C` | $\max_s \text{SET*}_{\text{peak},s}$ (worst-case peak `SET*` across sample days, Stage 28/29) |
| `mean_set_cooling_c` | `°C` | Weighted mean of trapezoidal $\overline{\text{SET*}_{\text{control}} - \text{SET*}_{\text{candidate}}}$ (Stage 28) |

- **Multi-city aggregation (`city_aggregation = "mean" | "worst_case"`, Stages 28–30)**: Across `2–16` optimization cities or `2–20` screening cities, per-city metrics are first aggregated over each city's sample days (including contiguous cross-year Austral windows when `cross_year = True`), then combined across cities either by equal-city-weight arithmetic mean (`"mean"`, using $\max_c$ for `peak_*` metrics) or minimax worst-city guarantee (`"worst_case"`: $\min_c$ for `*_cooling_c`, $\max_c$ for temperature/dose/exceedance metrics).

- **Note on degree-hours scaling**: In `EvaluationMetrics` (used by inverse design, surrogate training, and screening), `skin_excess_degree_hours` is the **weighted mean per daily exposure** (`°C·h / exposure`), whereas in `GlobalCityResultResponse.heat_stress` (§3.4) it is the **weighted sum across all calendar days in the period** (`°C·h / period`).

### 4.2 `material_demand`, Constraint Violation & Feasibility-First Scalarization
- **`material_demand`** (`-`, `[0, 1]`):
  $$\frac{\sum_{i} \omega_i \, u_i(x_i)}{\sum_{i} \omega_i}, \quad u_i(x_i) = \begin{cases}\dfrac{x_i - L_i}{U_i - L_i}, & \text{demand\_direction} = \text{increasing}\\[6pt]\dfrac{U_i - x_i}{U_i - L_i}, & \text{demand\_direction} = \text{decreasing}\end{cases}$$
  Measures normalized fabrication difficulty (`0` = least demanding bound on all decision variables, `1` = optical/thermal upper bound such as maximum reflectance and minimum insulation).
- **`constraint_excess` & `constraint_violation`**:
  - `signed_excess` (native metric units): $y - \tau$ for `<=` constraints or $\tau - y$ for `>=` constraints (`> 0` means violated).
  - `constraint_violation` (dimensionless): $\sum_c \max(0, \text{signed\_excess}_c) / \text{scale}_c$, using `METRIC_SCALES` (`1.0 °C` for temperatures/cooling, `0.1` for exceedance fractions & `material_demand`, `0.5 °C·h` for degree-hours). A candidate is `feasible` iff `constraint_violation <= 1e-9`.
- **`penalised_objective`** (Differential Evolution scalar score):
  - Feasible candidates: $\pm \frac{J(x) - J_{\text{baseline}}}{\text{scale}_J} + w_{\text{demand}} \cdot \text{material\_demand}(x)$ (default $w_{\text{demand}} = 10^{-3}$ resolves performance plateaus in favor of easier-to-manufacture textiles).
  - Infeasible candidates: $1000 + \text{constraint\_violation}$ (strict Deb feasibility-first ordering).

### 4.3 Requirement Map, Local Sensitivity & Assumption Robustness
- **2D Requirement Map (`RequirementMapResult`)**: Evaluates an $M \times M$ grid over `(x_variable, y_variable)` (other variables fixed at optimum), reporting per-cell `feasible`, `FrontierPoint.required_x` (minimum demanding `x` achieving feasibility at each `y`), `required_x_at_best_y`, `required_y_at_best_x`, and `plateau_fraction`.
- **`ParameterSensitivity.full_range_effects`**: Central finite-difference derivative at the optimum scaled by $(U_i - L_i)$, estimating full-span metric sensitivity in native units.
- **Assumption Robustness (`RobustnessResult`, ADR 0017)**: Runs an identical inverse-design problem across `2–8` environment/activity/weather-source variants (`reference`, `legacy`, `shaded`, `canyon`, `clear-sky`, `soil-k5`, `soil-k40`, `standing`, `brisk-walk`, `nasa-power`):
  - `ParameterStability.relative_spread`: $(\max_v x_{i,v}^* - \min_v x_{i,v}^*) / (U_i - L_i)$; marked `stable = True` when `<= stability_tolerance_fraction` (default `0.10`).
  - `RequirementEnvelope.envelope`: Most demanding `required_x` / `required_y` across all variants where the target is reachable.
  - `CrossEvaluationCell.regret`: Normalized objective loss $(J(d, v) - J_v^*) / \text{scale}_J$ when design $d$ is cross-evaluated under variant $v$; selects `robust_design` by minimax regret among `feasible_everywhere` designs (`robust_basis = "feasible_everywhere"`), or minimum `worst_violation` otherwise (`"least_violation"`).

---

## 5. Physics-Trained Surrogate ML, Acceptance, Screening & Atlas Metrics

Implemented in `app/services/surrogate/`, `app/schemas/surrogate.py`, and `app/schemas/atlas.py` (Stages 11, 14–21, 25–26, ADRs 0011, 0014–0016, 0018–0021, 0025–0026).

### 5.1 Out-of-Fold Regression & Split-Conformal Uncertainty (`TargetMetrics`)
Evaluated across grouped validation splits (`grouped_kfold`, `leave_one_city`, `leave_one_season`, `leave_one_year`) for both `gradient_boosting` (point + quantile GBDT) and `mlp_ensemble` (5-member standardized ReLU MLP ensemble, ADR 0025):
- **`mae` / `rmse` / `r2`**: Out-of-fold Mean Absolute Error, Root Mean Square Error, and coefficient of determination on the reconstructed physical target (for `anchored_residual` models, $\hat{y} = y_{\text{anchor}} + \hat{\Delta y}$, ADR 0014).
- **`interval_coverage`** (`-`, `[0, 1]`): Empirical fraction of held-out physics targets falling inside the split-conformalized interval $[\hat{y}_{\text{low}} - \delta_t,\ \hat{y}_{\text{high}} + \delta_t]$, where `conformal_margins[t]` ($\delta_t \ge 0$) calibrates nominal coverage $q_{\text{upper}} - q_{\text{lower}}$ (default `0.80`, minimum acceptance gate `minimum_interval_coverage = 0.75`).
- **`mean_interval_width`**: Mean width $(\hat{y}_{\text{high}} + \delta_t) - (\hat{y}_{\text{low}} - \delta_t)$ in native target units.

### 5.2 Applicability Domain, Optical-Simplex Sampling & Temporal Validity Metrics (ADRs 0011, 0016, 0019, 0030)
- **`sampling_strategy = "sobol" | "sobol_simplex"` (Stage 30, ADR 0030)**: `"sobol"` draws uniform points in the hypercube `[lower, upper]^d` with physical rejection filtering; `"sobol_simplex"` reparameterizes scrambled Sobol draws directly onto the coupled shortwave ($\rho_{\text{sol}} + \tau_{\text{sol}} \le 1$) and longwave ($\max_k \varepsilon_k + \tau_{\text{IR}} \le 1$) optical simplexes with deterministic opaque-face boundary strata ($\tau_{\text{IR}} = 0$, $\tau_{\text{sol}} = 0$), achieving `0%` rejection and uniform high-$\tau_{\text{IR}}$ NanoPE coverage across up to `8` decision variables.
- **`within_domain`** (`bool`): `True` iff (a) all material and weather features lie within training box bounds, (b) the joint weather/anchor nearest-neighbor distance satisfies `context_distance <= context_distance_threshold` (calibrated at `domain_quantile = 0.95` across cities), **and** (c) for Stage 30+ models, the joint material-simplex nearest-neighbor distance satisfies `material_distance <= material_distance_threshold` (calibrated from leave-one-out `k=2` spacing across distinct training materials, flagging starved optical simplex corners with `"material_distance"` for authoritative physics ODE fallback).
- **`in_domain_share`** (`-`, `[0, 1]`): Fraction of evaluated rows or weighted sample days satisfying `within_domain == True`.
- **`temporal_status`**:
  - `"in_training"`: Query year is in `training_years`.
  - `"validated_extrapolation"`: Query year is outside `training_years`, and the model passed `leave_one_year` validation (`temporal_validation == True`).
  - `"unvalidated_extrapolation"`: Single-year model queried on an unseen calendar year (triggers explicit warning or fallback).

### 5.3 Use-Specific Acceptance Gates (`accepted_uses`, ADRs 0016, 0020)
A trained surrogate is gated independently on generalization splits (`leave_one_city`, `leave_one_season`, `leave_one_year`) for three distinct uses:
1. **`"prediction"`** (`SurrogateModelResponse.accepted`): Point-wise daily accuracy; requires out-of-fold `mae <= mae_thresholds[t]` (defaults: `mean_skin_cooling_c <= 0.05 °C`, `mean_core_cooling_c <= 0.03 °C`, `peak_core_temperature_c <= 0.05 °C`, `peak_skin_temperature_c <= 0.08 °C`, `skin_excess_degree_hours <= 0.10 °C·h`), `interval_coverage >= 0.75`, and `in_domain_share >= minimum_in_domain_share`.
2. **`"ranking"`** (`RankingMetrics`, used by large-space screening & DE warm-start): Within-day material ordering accuracy; requires `median_spearman >= minimum_rank_spearman` (default `0.80`) and `mean_top1_regret <= regret_factor * mae_threshold`.
3. **`"aggregate"`** (`AggregateMetrics`, used by Climate Atlases, ADR 0020): Rollup accuracy over `(city × year × material)` averages on exposure-eligible days (for cooling targets) or all days (for heat-stress dose); requires `mae <= aggregate_mae_factor * mae_threshold` across held-out cities/years.
- **Stage 26 Mandatory Physics Fallback (`ADR 0026`)**: Whenever `accepted == False` (or `stale == True` or `within_domain == False`) and `physics_fallback == True`, `predict_from_weather` refuses to report `source = "surrogate"` and executes exact two-node physics simulations up to `PHYSICS_LIMIT_PER_REQUEST = 64` points per request (covering full 42-point interactive sweeps).
- **Not**: Passing `"ranking"` or `"aggregate"` does **not** certify unverified single-day point predictions (`"prediction"`).

### 5.4 Large-Space Screening (`ScreeningResult`) & Climate Atlas (`AtlasQueryResponse`)
- **Screening metrics (ADR 0015)**:
  - `surrogate_objective`: Ranked by `"point"` ($\hat{y}$) or `"pessimistic"` ($\hat{y}_{\text{upper}}$ when minimizing, $\hat{y}_{\text{lower}}$ when maximizing; feasibility checked against conservative conformal bounds).
  - Physics verification (`top_k` candidates + random `audit_count` candidates): `top_k_spearman` (rank correlation between surrogate and exact physics among verified top-$k$), `top1_confirmed` (`bool`: whether surrogate rank-1 is feasible and within `mae_threshold` of the best physics-verified candidate), and `ScreeningTargetError` (`mae`, `max_abs_error`, `interval_coverage`).
- **Climate Atlas metrics (ADRs 0018, 0029, 0030)**:
  - Instantaneous multi-city query rollups per material (single-year or cross-year `start_month > end_month`): `annual_mean_skin_cooling_c` (`value`, `lower`, `upper`), `annual_mean_core_cooling_c`, `annual_mean_set_cooling_c` (`SET*` reduction rollup), `adaptation_rate_percent` (with `[adaptation_rate_lower_percent, adaptation_rate_upper_percent]` propagated from conformal cooling bounds against `minimum_skin_improvement_c`), and annualized `skin_excess_degree_hours_avoided`.
  - Cities with `in_domain_share < minimum_in_domain_share` (default `0.80`) or materials exceeding `material_domain_threshold` (`"material_distance"`) are flagged `source = "physics_required"` rather than extrapolated silently.
  - Atlas-vs-Batch physics verification (`AtlasVerificationComparison`): compares Atlas predictions against a full physics `GlobalBatch` across cities (including `annual_mean_set_cooling_c` vs `annual_average_set_improvement_c` whenever modelled), reporting `mae`, `bias`, `max_abs_error`, `interval_coverage`, and cross-city `spearman`.

---

## 6. Benchmark Parity & Multi-Source Weather Comparison Metrics

Implemented in `app/services/gagge_benchmark.py`, `app/services/weather_comparison.py`, `app/schemas/simulation.py`, and `app/schemas/weather_comparison.py` (Stages 3, 22, 26, ADRs 0002–0003, 0022, 0026).

### 6.1 Gagge (1986) / ASHRAE 55 Reference Parity (`GaggeBenchmarkResponse`)
Compares the platform's aligned gray-enclosure two-node trajectory against the ASHRAE 55 `pythermalcomfort` two-node reference port over `[1, duration_minutes]`:
- **`final_difference_c`**: $T_{\text{prototype}}(t_N) - T_{\text{reference}}(t_N)$ (`°C`).
- **`maximum_absolute_difference_c`**: $\max_{t} |T_{\text{prototype}}(t) - T_{\text{reference}}(t)|$ (`°C`), gated against `BenchmarkTolerances` (default `0.3 °C` core, `1.0 °C` skin).
- **`root_mean_square_difference_c`**: Trajectory RMSE (`°C`).
- **`reference_port_parity.maximum_absolute_difference_c`**: 60-minute numerical parity check between the continuous internal Gagge reference port and `pythermalcomfort.models.two_nodes_gagge`.

### 6.2 Cross-Source Meteorology & Sky-Longwave Diagnostics (`WeatherComparisonResponse`)
Compares two distinct weather providers (`open_meteo_era5`, `nasa_power`, `open_meteo_forecast`) over up to `62` aligned UTC hours (`aligned_hours`):
- **`VariableAgreement`** (for $T_a$, RH, 10 m wind, GHI, DNI, DHI, cloud cover, soil temperature): sample count `n`, `mean_a`, `mean_b`, `bias_b_minus_a` ($\overline{B - A}$), `mae`, `rmse`, and `pearson_r`.
- **`LagCorrelation` (`ghi_best_lag_hours`)**: Pearson correlation of GHI across integer hour shifts $\Delta h \in [-3, +3]$ to diagnose timestamp-convention offsets (instantaneous vs period-averaged irradiance).
- **`SkyLongwaveCheck`**: Evaluates parameterized sky-emissivity rules (`brutsaert_cloud`, `swinbank`, `humidity_offset`, and Stage 26 `reanalysis_longwave` where $\sigma T_{\text{sky}}^4 \equiv L_{\downarrow}$) against NASA POWER / CERES satellite-assimilated downwelling longwave irradiance (`ALLSKY_SFC_LW_DWN`, `W/m²`), reporting `bias_w_m2`, `rmse_w_m2`, and `pearson_r`.

### 6.3 Optional External Experimental / Thermal-Manikin CSV Calibration Metrics (ADRs 0029, 0030)
Computed client-side in `frontend/src/lib/experimental-overlay.ts` across timestamp-aligned measured points $\{(t_k, y_{\text{exp},k})\}$ and piecewise-linearly interpolated simulated trajectories $y_{\text{sim}}(t_k)$, supporting both **absolute trajectories** ($T_{\text{sk}}, T_{\text{cr}}, \text{SET*}$) and **paired cooling-depression trajectories** ($\Delta T(t) = T_{\text{control}}(t) - T_{\text{rc}}(t)$):
- **`mae` / `rmse` / `maxAbsError`** (`°C`): $\frac{1}{n}\sum_k |e_k|$, $\sqrt{\frac{1}{n}\sum_k e_k^2}$, and $\max_k |e_k|$ where $e_k = y_{\text{sim}}(t_k) - y_{\text{exp},k}$.
- **`meanBias`** (`°C`): Systematic offset $\bar{e} = \frac{1}{n}\sum_k (y_{\text{sim}}(t_k) - y_{\text{exp},k})$.
- **`biasCorrectedRmse`** (`°C`): Residual dynamic-shape RMSE after constant offset calibration $y_{\text{cal}}(t) = y_{\text{sim}}(t) - \bar{e}$.
- **`pearsonR`** (`-`, `[-1, 1]`): Temporal correlation between measured and simulated trajectories when $n \ge 2$ and both series have non-zero variance.
- **Not**: Automatic modification of internal Gagge physiological parameters; the platform's core physics engine requires zero proprietary experimental calibration data to operate.

---

## Stage 32 & Stage 33 Metrics (`ADR 0032`, `ADR 0033`)

### Two-Sided ASHRAE `SET*` Discomfort, Overcooling, Heat-Load, & Water-Balance Metrics (`ADR 0032`)

Given the configurable two-sided `SET*` comfort band $[L, U]$ (default $[22.2, 25.6]\,^\circ\text{C}$, ASHRAE Fundamentals Ch. 9):

- **`set_discomfort_degree_hours`** (`°C·h`, minimize): Total warm + cold thermal discomfort outside $[L, U]$:
  $$\text{DDH} = \frac{1}{60}\int_0^D \bigl[\max(0, \text{SET}^*(t) - U) + \max(0, L - \text{SET}^*(t))\bigr]\,dt$$
- **`set_cold_degree_hours`** (`°C·h`, minimize): Cool-side deficit integral below $L$:
  $$\text{CDH} = \frac{1}{60}\int_0^D \max(0, L - \text{SET}^*(t))\,dt$$
- **`mean_comfort_benefit_degree_hours` / `net_comfort_benefit_degree_hours`** (`°C·h`, maximize): Reduction in total two-sided discomfort relative to the control garment ($\text{DDH}_{\text{ctrl}} - \text{DDH}_{\text{rc}}$), summed with sample-day weights across all sampled days in global batches (`TwoSidedComfortSummary`).
- **`overcooling_degree_hours`** (`°C·h`, minimize): Weighted annual/seasonal cold-discomfort penalty induced by radiative-cooling clothing relative to control, $\sum_s w_s \max(0, \text{CDH}_{\text{rc},s} - \text{CDH}_{\text{ctrl},s})$, paired with **`overcooling_weighted_days`** ($\text{CDH}_{\text{rc},s} - \text{CDH}_{\text{ctrl},s} > 0.01\,^\circ\text{C}\cdot\text{h}$).
- **`mean_environmental_heat_load_w_m2`** (`W/m²`, minimize) & **`mean_heat_load_reduction_w_m2`** (`W/m²`, maximize): Time-weighted mean net environmental dry + solar heat load on the clothed body, $Q_{\text{env}}(t) = Q_{\text{sol,abs}}(t) - Q_{\text{conv}}(t) - Q_{\text{lw}}(t)$, and its reduction relative to control ($Q_{\text{env,ctrl}} - Q_{\text{env,rc}}$).
- **`mean_sweat_loss_g`** (`g`, minimize) & **`peak_dehydration_percent`** (`% body mass`, minimize, max-aggregated): Cumulative regulatory sweat secretion integrated over exposure ($\int_0^D \dot{m}_{\text{rsw}}(t) A_D\,dt / 3600$, including unevaporated dripping sweat; respiratory moisture loss excluded) and percentage of body mass lost ($100 \cdot m_{\text{sweat}} / m_{\text{body}}$).

### Multi-Year Climatology, Min-Max Assumption Aggregation, & Calibrated Aggregate Intervals (`ADR 0033`)

- **Multi-year city climatology (`MetricClimatology`)**: Across $n$ completed calendar years $\{y_1, \dots, y_n\}$ with annual metric values $\{v_1, \dots, v_n\}$:
  - **`mean`**: $\bar{v} = \frac{1}{n}\sum_{i=1}^n v_i$
  - **`std`**: Bessel-corrected interannual sample standard deviation $\sqrt{\frac{1}{n-1}\sum_{i=1}^n (v_i - \bar{v})^2}$ ($n \ge 2$)
  - **`trend_per_year`**: Ordinary least-squares annual trend slope $\frac{\sum_{i=1}^n (y_i - \bar{y})(v_i - \bar{v})}{\sum_{i=1}^n (y_i - \bar{y})^2}$ (`unit / yr`, $n \ge 2$)
- **Min-max assumption-variant aggregation (`assumption_aggregation = "worst_case"`)**: Evaluates each candidate across variants $v \in \mathcal{V}$ and reduces per metric direction ($\max_{v \in \mathcal{V}} M_v(x)$ for minimized metrics; $\min_{v \in \mathcal{V}} M_v(x)$ for maximized metrics).
- **Aggregate split-conformal interval margin (`AggregateIntervalCalibration`)**: Signed CQR nonconformity quantile $m_t = Q_{\lceil(N+1)(1-\alpha)\rceil / N}\bigl(\{\max(\bar{l}_u - \bar{y}_u, \bar{y}_u - \bar{u}_u)\}_{u=1}^N\bigr)$ over out-of-fold `city | year | material` units, producing calibrated aggregate bounds $[\min(\bar{l} - m_t, \bar{p}), \max(\bar{u} + m_t, \bar{p})]$.

---

## Stage 34 Spatial Land-Grid Atlas & Microclimate Physics (`ADR 0034`)

- **Gridded Land-Cell Climate Atlas (`AtlasGridSpec`)**: Evaluates regular latitude–longitude cell centers at $\Delta\theta \in \{2.5^\circ, 5.0^\circ, 10.0^\circ\}$ across $[\phi_{\min}, \phi_{\max}] \times [\lambda_{\min}, \lambda_{\max}]$, retaining terrestrial cells via `global-land-mask` (`MAX_GRID_POINTS = 400`, e.g., `127` land cells globally at $10^\circ$), resolving Open-Meteo DEM elevations $z$ (`grid_{ns}{lat}_{ew}{lon}_z{elev}`), and reporting identical calibrated aggregate cooling, adaptation-rate, and excess degree-hour metrics per $\Delta\theta \times \Delta\theta$ polygon cell.
- **Deardorff (1978) Force-Restore Ground Surface Temperature (`ground_model = "force_restore"`)**:
  $$C_{\text{slab}}\frac{dT_g}{dt} = (1 - \alpha_g)\text{GHI} + \varepsilon_g \sigma (T_{\text{sky}}^4 - T_g^4) - h_g(T_g - T_a) - K_{\text{soil}}(T_g - T_{\text{soil}}), \qquad C_{\text{slab}} = \frac{P_g}{\sqrt{2\omega_1}}$$
  with $\omega_1 = 2\pi / 86400\,\text{s}^{-1}$, $P_g = 1500\,\text{J m}^{-2}\,\text{K}^{-1}\,\text{s}^{-1/2}$, and `24 h` pre-exposure spin-up padding.
- **Oke (1987) / Masson (2000) 2-D Urban Street-Canyon Geometry (`urban_canyon_aspect_ratio` $r = H/W \in [0.2, 3.0]$)**:
  - Canyon sky factor $\psi_{\text{canyon}}(r) = \sqrt{1 + r^2} - r$ and effective sky view factor $\text{SVF}_{\text{eff}} = \text{SVF}_0 \cdot \psi_{\text{canyon}}(r)$.
  - Azimuthally averaged direct-beam wall shading fraction $f_{\text{shade}}(\beta, r) = \min\!\bigl(1, \frac{2}{\pi}\frac{r}{\max(10^{-3}, \tan\beta)}\bigr)$ at solar elevation $\beta$.
  - Fourth-power floor/wall surroundings radiative temperature $T_{\text{surround}} = \bigl[\psi_{\text{canyon}} T_{\text{floor}}^4 + (1 - \psi_{\text{canyon}}) T_{\text{wall}}^4\bigr]^{1/4}$ with $T_{\text{wall}} = T_a + 0.25(T_{\text{floor}} - T_a)$.
