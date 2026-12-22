# Global Radiative Cooling Clothing Climate Adaptation Simulation Platform — Consolidated Final Technical Report (`v0.5.0`)

- **Platform Release**: `v0.5.0` (`MODEL_VERSION = "0.11.0"`, Parameter Fingerprint `4e08b169ffe11abb...`)
- **Generated Dynamically (UTC)**: `2026-12-22 06:32:11 UTC` via `backend/scripts/build_final_report.py` (zero hardcoded evaluation numbers)
- **Primary Requirements Baseline**: [sysetm_requirement.md](../../sysetm_requirement.md) (`§1`–`§6`)
- **Top-Level Reproducibility Runner**: [scripts/reproduce_all.py](../../scripts/reproduce_all.py)

---

## 1. Executive Summary & Research Motivation (`§1`–`§3`)

Personal radiative cooling (PRC) textiles—engineered to reflect solar irradiance ($0.3\text{–}2.5\ \mu\text{m}$) while selectively emitting or transmitting human thermal radiation through the mid-infrared atmospheric transparency window ($8\text{–}13\ \mu\text{m}$)—offer passive thermoregulatory relief without external energy input. However, materials scientists face a severe translational bottleneck: physical garments cannot feasibly be field-tested on human subjects across dozens of global climate regimes, seasons, altitudes, diurnal schedules, and urban canyon geometries.

This platform resolves that bottleneck through a **zero-proprietary-experiment digital twin and data-driven inverse-design architecture**:

1. **Three-Source Meteorological Data Pipeline & Columnar Parquet Catalog**: Automated ingestion, validation, clear-sky solar decomposition, controlled short-gap interpolation (`0..3 h`), and disk-cached + Apache Parquet export across **Open-Meteo Historical ERA5**, **NASA POWER MERRA-2** reanalyses, and **zero-latency Open-Meteo NWP forecast/analysis** (`4` baseline city-year Parquet partitions containing `35,040` hourly meteorological rows across `14` standardized physical columns, extensible to any land coordinate worldwide).
2. **Dynamic Human–Clothing–Environment Heat-Transfer & UV Engine (`MODEL_VERSION = "0.11.0"`)**: Coupled Gagge two-node thermophysiology (`[T_cr, T_sk]`) with an optional 3rd ODE transient fabric thermal-capacitance node (`[T_cr, T_sk, T_cl]`), dual-band spectral solar/MIR optics (including directional ground-facing vs sky-facing MIR emissivity and uploaded CSV spectrum integration), configurable ground-surface energy balance & street-canyon $H/W$ view factors, trapezoidal respiratory heat/water balance, and altitude-aware solar-elevation UV/UPF Standard Erythemal Dose (`SED`) diagnostics.
3. **Global Multi-Year & Multi-Window Diurnal Climate Adaptation**: Fault-tolerant Celery 5-queue batch orchestration with PostgreSQL row leases, monthly SHA-256 provenance checkpoints (`4,346` persisted checkpoints), multi-year climate series, and synchronized 4-window (`08:00`, `12:00`, `16:00`, `20:00` LST) diurnal profile envelopes.
4. **Constrained Inverse Design & Multi-Variant Robustness**: Constrained black-box Differential Evolution (`differential_evolution`), trust-region surrogate-assisted DE (`surrogate_assisted`), and Sobol-screened multi-variant surrogate warm-start (`initialization="surrogate"`, `192` completed optimization jobs) coupled with environmental/physiological perturbation robustness studies.
5. **Global 44-Site 10-Target Calibrated Deep Ensemble Surrogate & Land-Grid Climate Atlas**: Trained purely on physics-generated labels (`S35-D9`, `101,376` rows across `44` Köppen-diverse global sites), `S35-M11` passes **`90/90`** strict LOCO/LOSO/LOYO acceptance gates across all `10` targets, achieving **`1,323x`–`1,467x` same-basis single-core per-evaluation speedup** (`60.02–66.53 us/row` vs `88.03 ms/sim` ODE), **`584x` interactive 2D `21×21` contour sweep acceleration** (`69.6 ms` vs `40.67 s`), **`53.6x` end-to-end physics-verified 4-city `1,024`-candidate screening speedup** (`1,509x` pure ML ranking), and **`94.49%` (`120/127`)** trusted land-grid coverage on the global `10.0°` Climate Atlas (`S35-A7`, **`1,111x`** marginal 8-preset query speedup), while enforcing automatic `physics_required` fallback whenever out-of-domain thresholds are exceeded.

---

## 2. System Architecture, Deployment & Security (`§4.3`, `§5.6`)

The platform is structured as a modular, production-ready distributed web system:

- **Interactive Web Workbench (`Next.js 16` / `React 19` / `TypeScript`)**: Categorized scientific workbench ([NavBar.tsx](../../radiative-cooling-platform/frontend/src/components/layout/NavBar.tsx)) spanning single-walk weather simulation, Gagge benchmark verification, spectral material library management, multi-city / multi-year / diurnal global climate adaptation maps, inverse optimization, robustness analysis, ML surrogate training/screening, instant global land-grid Climate Atlas queries, and `/ops` pipeline health monitoring.
- **Simulation & Scientific API (`FastAPI v0.5.0` / `SQLAlchemy 2` / `Alembic`)**: Versioned OpenAPI contract ([api-contract.json](../../api-contract.json)) backed by `PostgreSQL 17` and `Redis 7`.
- **Asynchronous 5-Queue Worker & Beat Topology (`Celery 5.6`)**: Dedicated queues (`default`, `global_standard`, `global_large`, `optimization`, `surrogate`) prevent large global batches or dataset generation chunks from starving interactive jobs, reinforced by lease heartbeats, automatic expired-lease reaping, and non-destructive stale cancellation recovery (`POST /api/v1/ops/recover-stale-cancellations`).
- **Dual Docker Compose Topologies & Optional Shared Token Security**:
  - Local development infrastructure: [compose.yaml](../../radiative-cooling-platform/compose.yaml) (`PostgreSQL :5432`, `Redis :6379`).
  - Self-contained full-stack production deployment: [compose.full.yaml](../../radiative-cooling-platform/compose.full.yaml) (`postgres :5433`, `redis :6380`, `api :8001`, `worker`, `beat`, `frontend :3001`) built from [backend/Dockerfile](../../radiative-cooling-platform/backend/Dockerfile) and [frontend/Dockerfile](../../radiative-cooling-platform/frontend/Dockerfile).
  - Optional shared bearer/query access token (`API_ACCESS_TOKEN` via [auth.py](../../radiative-cooling-platform/backend/app/core/auth.py) and [api-fetch.ts](../../radiative-cooling-platform/frontend/src/lib/api-fetch.ts)), disabled by default for zero-friction local research and enforceable across REST, SSE `EventSource`, and file exports in shared deployments.

---

## 3. Multi-Source Meteorological Data Pipeline & Parquet Store (`§4.1`, `§5.1`)

Implemented across [weather.py](../../radiative-cooling-platform/backend/app/services/weather.py), [weather_sources/__init__.py](../../radiative-cooling-platform/backend/app/services/weather_sources/__init__.py), [weather_quality.py](../../radiative-cooling-platform/backend/app/services/weather_quality.py), and [weather_prefetch.py](../../radiative-cooling-platform/backend/app/services/weather_prefetch.py):

- **Three Public Meteorological Sources (Two Reanalyses + Zero-Latency NWP Forecast)**: Seamless switching and side-by-side statistical comparison across **Open-Meteo Historical ERA5** (`open_meteo_era5`), **NASA POWER MERRA-2 + CERES** (`nasa_power`), and **Open-Meteo NWP Forecast / Near-Real-Time Analysis** (`open_meteo_forecast`), supporting built-in climate benchmark cities (Guangzhou, Singapore, Dubai, Lhasa, etc.), arbitrary custom coordinate sites, and automated land-mask lat/lon grid generation up to **`600` land cells** (`5.0°` full global inhabited belt resolves `526` land cells).
- **Quality Control & Controlled Short-Gap Interpolation**: Timeline validation detects missing timestamps, duplicates, and physical range anomalies. Optional `weather_gap_fill_hours` (`0..3 h`, default `0` strict) linearly interpolates isolated `1–3 h` reanalysis dropouts with explicit audit trail notes while strictly rejecting gaps `>= 4 h` (`4 h` gap rejection verified: `True`).
- **Standardized Parquet & CSV Export**: `GET /api/v1/weather/history/export?format=parquet` and offline catalog exporter [export_weather_catalog_parquet.py](../../radiative-cooling-platform/backend/scripts/export_weather_catalog_parquet.py) persist standardized Snappy-compressed Parquet partitions (`35,040` rows verified in `data/exports/weather-parquet/`, schema-identical to CSV exports: `True`).

---

## 4. Thermophysiological, Transient Clothing & UV Physics Engine (`§4.2`, `§5.2`)

Implemented in [two_node.py](../../radiative-cooling-platform/backend/app/services/two_node.py), [environment_model.py](../../radiative-cooling-platform/backend/app/services/environment_model.py), [spectral_summary.py](../../radiative-cooling-platform/backend/app/services/spectral_summary.py), and [uv_exposure.py](../../radiative-cooling-platform/backend/app/services/uv_exposure.py):

1. **Core–Skin–Clothing Coupled ODE Integration**:
   - Standard mode integrates Gagge's 2-node `[T_cr, T_sk]` energy balance with vascular blood-flow regulation, shivering, regulatory sweating, hidromeiosis, dehydration tracking, and ASHRAE 55 SET* thermal comfort.
   - When `clothing_heat_capacity_j_m2k > 0` (derivable from fabric areal mass $\text{gsm}$ and specific heat $c_p$), the solver promotes the garment layer to a **3rd dynamic ODE state** $C_{\text{cl}}\,\mathrm{d}T_{\text{cl}}/\mathrm{d}t = q_{\text{sk}\to\text{cl}} + q_{\text{solar,abs,cl}} - q_{\text{cl}\to\text{env}}$. Under a sharp indoor-to-direct-sunlight transition (`950 W/m²`), a $C_{\text{cl}} = 1800\ \text{J/(m}^2\cdot\text{K)}$ outer layer attenuates peak sun-entry garment temperature by **`5.86 °C`** (`38.26 °C` vs `44.12 °C`) and exhibits a `3.57 °C` shade-entry release lag, closing the 3-state energy budget within **`0.0064%`**. Setting `C_cl = 0` or `None` preserves bit-identical baseline trajectories (`True`).
2. **Trapezoidal Respiratory Water Loss**: Integrates latent (`q_res_latent`) and sensible (`q_res_sensible`) respiratory fluxes into cumulative `respiratory_water_loss_g` and `total_water_loss_g`, capturing metabolic scaling (`32.0 g` at `1.2 met` -> `74.8 g` at `2.8 met` dry) and humidity suppression (`31.3 g` at `88% RH`).
3. **Altitude-Aware UV Exposure & UPF Diagnostics**: Couples solar zenith angle, cloud-cover transmittance, surface elevation (+7%/km clear-sky UV enhancement; Lhasa `3650 m` clear-sky ratio = **`1.256x`** sea level), and fabric $\tau_{\text{UV}}$ to compute ambient & beneath-garment `SED` (`1 SED = 100 J/m²` erythemal) and AS/NZS 4399 UPF ratings. On July 15, 2023 midday windows, upgrading from untreated cotton ($\tau_{\text{UV}} = 0.08$, UPF `12.5`) to TiO₂-PLA/PTFE metafabric ($\tau_{\text{UV}} = 0.004$, UPF `50+`) reduces beneath-garment skin UV dose in Lhasa from **`1.2721 SED`** to **`0.0636 SED`** (`-95.0%`).

![Transient Clothing Thermal Mass & Respiratory Water Balance](figures/fig4_transient_clothing_thermal_mass_and_respiration.png)

![High-Altitude UV Exposure & Beneath-Garment UPF Attenuation](figures/fig5_uv_exposure_and_upf_altitude_comparison.png)

---

## 5. Multi-Year & Multi-Window Diurnal Climate Adaptation (`§4.2`, `§4.3`, `§5.3`)

Single-hour midday snapshots obscure a critical physical trade-off of passive radiative cooling garments: strong daytime solar reflection + MIR emission cools the wearer under midday sun, whereas persistent high MIR emission after sunset can induce **nocturnal overcooling** in arid or high-altitude climates. Stage 36 introduced synchronized multi-window diurnal batch groups (`[08:00, 12:00, 16:00, 20:00]` LST; live group `43a356a1-733c-4d28-bd1e-41b23aa10054`):

| City | `08:00` $\Delta T_{\text{sk}}$ (°C) | `12:00` $\Delta T_{\text{sk}}$ (°C) | `16:00` $\Delta T_{\text{sk}}$ (°C) | `20:00` $\Delta T_{\text{sk}}$ (°C) | Diurnal Spread (°C) | Peak Cooling Window | Midday Mean Ambient UV (SED) |
| :--- | ---: | ---: | ---: | ---: | ---: | :---: | ---: |
| `guangzhou` | +0.7271 | +0.4354 | +0.4983 | -0.2057 | 0.9328 | `08:00` | 15.26 |
| `dubai` | +0.2685 | +0.1103 | +0.0700 | -0.5133 | 0.7818 | `08:00` | 18.90 |
| `lhasa` | +1.8966 | +1.5831 | +1.3395 | +0.8961 | 1.0005 | `08:00` | 16.54 |
| `singapore` | +0.5776 | +0.6222 | +0.6581 | +0.0902 | 0.5679 | `16:00` | 12.69 |

As shown in Figure 3, daytime windows (`08:00`–`16:00` LST) deliver substantial skin cooling and heat-load reduction across all four benchmark climates, whereas at `20:00` LST (post-sunset), solar reflection benefit vanishes and net two-sided comfort turns negative across Dubai (`-288.7 °C·h`), Guangzhou (`-146.3 °C·h`), Lhasa (`-188.7 °C·h`), and Singapore (`-103.4 °C·h`), quantitatively motivating daytime vs evening garment switching or adaptive-emissivity textiles.

![Synchronized 4-Window Diurnal Climate Adaptation Profiles](figures/fig3_diurnal_4city_adaptation_profiles.png)

---

## 6. Global 44-Site 10-Target Calibrated Surrogate & Land-Grid Climate Atlas (`§4.5`, `§5.5`)

### 6.1 Global Köppen Training Dataset (`S35-D9`) & Deep Ensemble (`S35-M11`)
- **Dataset `S35-D9`** (`d4ecef21-1e68-4a44-bd48-72153be14612`): `101,376` physics-labeled simulation rows across **`44` global cities/sites** spanning tropical, arid, temperate, continental, highland/plateau, subarctic, and Southern Hemisphere climate zones over `2021–2023`.
- **Calibrated Model `S35-M11`** (`0ef282e6-9593-435a-973a-b5b5fe541a05`): Multi-seed `MLPRegressor` deep ensemble with split conformal interval calibration and context/material Mahalanobis + convex-hull domain gating. Accepted for all three operational uses (`prediction, ranking, aggregate`) across all **`10` targets** (`90/90` checks passed):

| Target Metric | LOCO MAE | LOSO MAE | LOYO MAE | Threshold | LOCO 90% Interval Cov. | LOCO Spearman $\rho$ | Gate |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `mean_skin_cooling_c` | 0.0263 | 0.0283 | 0.0278 | <= 0.0500 | 93.1% | 0.999 | PASS |
| `mean_core_cooling_c` | 0.0067 | 0.0068 | 0.0066 | <= 0.0300 | 88.4% | 0.999 | PASS |
| `skin_excess_degree_hours` | 0.0212 | 0.0206 | 0.0208 | <= 0.1000 | 87.6% | 0.999 | PASS |
| `peak_core_temperature_c` | 0.0124 | 0.0125 | 0.0127 | <= 0.0500 | 89.3% | 0.998 | PASS |
| `mean_set_cooling_c` | 0.0478 | 0.0513 | 0.0529 | <= 0.1500 | 92.8% | 1.000 | PASS |
| `mean_heat_load_reduction_w_m2` | 0.3098 | 0.3172 | 0.3290 | <= 2.0000 | 92.3% | 1.000 | PASS |
| `mean_comfort_benefit_degree_hours` | 0.1305 | 0.1401 | 0.1388 | <= 0.1500 | 92.1% | 0.999 | PASS |
| `set_cold_degree_hours` | 0.0642 | 0.0737 | 0.0706 | <= 0.1000 | 93.8% | 0.961 | PASS |
| `mean_sweat_loss_g` | 5.2431 | 5.2066 | 5.2924 | <= 10.0000 | 87.4% | 0.999 | PASS |
| `peak_dehydration_percent` | 0.0074 | 0.0075 | 0.0074 | <= 0.0500 | 87.3% | 0.999 | PASS |

### 6.2 Global `10.0°` Land-Grid Climate Atlas (`S35-A7`) & 20-Cell ODE Hold-Out Verification
- Expanding from 16 cities (`S33-M10`) to 44 global sites (`S35-M11`) raised trusted in-domain coverage across the **`127`-cell global `10.0°` land grid** from **`55.12%` (`70/127`)** to **`94.49%` (`120/127`)** (`+39.37 pp`), while reserving `physics_required` flags for the remaining `7` extreme high-latitude/polar cells.
- On `20` geographically stratified hold-out grid cells never seen during training, evaluated across `4` distinct textile archetypes against full annual 2-node ODE physics batches:
  - **Pooled Skin Cooling MAE**: **`0.036722 °C`** (gate `<= 0.075 °C`)
  - **Pooled Heat-Load Reduction MAE**: **`0.6615 W/m²`** (gate `<= 3.0 W/m²`)
  - **Pooled Climate Adaptation Rate MAE**: **`1.1467 pp`** (gate `<= 10.0 pp`)

| Archetype Key | Garment Description | Compared Cells | Skin Cooling MAE (°C) | Heat-Load MAE (W/m²) | Adaptation Rate MAE (pp) |
| :--- | :--- | ---: | ---: | ---: | ---: |
| `tio2_pla_ptfe_metafabric` | TiO2-PLA/PTFE Metafabric (Zeng et al., Science 2021) | 14 | 0.000336 | 0.0614 | 0.00 |
| `nanope_ir_transparent` | NanoPE IR-Transparent (Hsu et al., Science 2016) | 14 | 0.032771 | 0.6314 | 0.00 |
| `broadband_white_cotton` | Broadband White Cotton (R_sol=0.72, eps_IR=0.90) | 14 | 0.035821 | 1.1908 | 3.26 |
| `selective_mir_emitter` | Selective MIR Emitter (R_sol=0.88, eps_win=0.90) | 14 | 0.077961 | 0.7623 | 1.32 |

![Global 10-Degree Land-Grid Climate Atlas Coverage & Skin Cooling](figures/fig1_global_10deg_atlas_coverage_and_cooling.png)

![S35-M11 10-Target LOCO/LOYO Validation & 20-Cell Hold-Out ODE Parity](figures/fig2_surrogate_10target_loco_loyo_validation.png)

### 6.3 End-to-End Surrogate Acceleration & Hybrid Physics-Verification Benchmarks (`§4.5`)
- **Same-Basis Timing Calibration & Bit-Identical Vectorization ([ADR 0038](../../radiative-cooling-platform/backend/docs/decisions/0038-apples-to-apples-surrogate-acceleration-and-end-to-end-benchmarks.md))**: Both numerical physics (`evaluate_material` 2-hour Gagge 2-node ODE + comfort integration) and 10-target conformal ensemble inference (`S35-M11`) are benchmarked in-memory on the exact same single CPU thread via [benchmark.py](../../radiative-cooling-platform/backend/app/services/surrogate/benchmark.py), eliminating disk-cache resume I/O artifacts while accelerating MLP forward passes, shared `AnchorBoundaryProjector` day-context deduplication, and pre-indexed Climate Atlas city aggregation with **`0.000e+00` numerical deviation** from reference `scikit-learn` evaluation.
- **Two-Tier Speedup Accounting**: To provide transparent engineering evidence for `§4.5`, Table 6.3 reports both **(i) Pure / Marginal ML Surrogate Speedup** (interactive sweeps and amortized atlas queries) and **(ii) Complete Physics-Verified Hybrid Workflow Speedup** (explicitly including one-time control/anchor context ODE simulations and mandatory Top-K + Random-Audit 2-node ODE verification):

| `§4.5` Application Workload | Evaluation Scale | Full 2-Node ODE Physics | Pure / Marginal ML Surrogate | Hybrid ML + ODE Physics Verification | Speedup (Pure ML / Verified Hybrid) | Verified Accuracy & Parity |
| :--- | ---: | ---: | ---: | ---: | :---: | :--- |
| **Single Evaluation Micro-Benchmark** | `1` window × `10` targets | `88.03 ms` | `60.02 us` (`66.53 us` multi-day) | — | **`1,467x`** (`1,323x` multi-day) | `90/90` LOCO/LOSO/LOYO gates (`0.000e+00` vectorization diff) |
| **Interactive 1D Parameter Sweep** | `41` pts (`1` city-day) | `3.92 s` | `14.6 ms` (warm slider) | 1-click ODE confirmation on chosen point | **`268x`** | Sub-50 ms real-time interactive response |
| **Interactive 2D Contour Sweep** | `441` pts (`21×21` grid) | `40.67 s` | `69.6 ms` (warm) | `208.6 ms` (cold + `2` anchor ODEs) | **`584x`** / **`195x`** | 441-pt Skin MAE `0.0363 °C`, $\rho = 0.9967$ |
| **4-City `1,024`-Candidate Sobol Screening** | `8,208` ODE-equiv sims | `748.4 s` | `0.49 s` (`8,200` rows) | `14.0 s` (`152` ODEs run) | **`1,509x`** / **`53.6x`** | Top-K Skin MAE `0.0279 °C`, `54.0x` ODE budget reduction |
| **Global `10.0°` Land-Grid Atlas × `8` Presets** | `12,192` window-evals (`127` cells) | `1073.3 s` (`1207.4 s` w/ ctrl) | `0.966 s` (`168 ms` / 1 preset) | 1-time build amortizes at **`K = 2` garments** | **`1,111x`** (marginal query) | 20-cell ODE hold-out MAE `0.0367 °C` (`94.49%` trusted) |
| **Constrained 5-Var Inverse Design (DE)** | `738` vs `142` ODEs | `67.7 s` (Pure DE) | `6,138` trust-region ML evals | `16.4 s` (Surrogate-Assisted DE) | **`4.12x`** (`5.20x` fewer ODEs) | 100% ODE-verified optimum (`+0.785 °C` vs `+0.785 °C`) |

![End-to-End Surrogate Acceleration & Global Atlas Amortization](figures/fig7_surrogate_end_to_end_speedup_benchmarks.png)

---

## 7. Context-Specialized Surrogates & Multi-Variant Inverse Design (`§4.4`, `§5.4`)

Because urban street canyons (`H/W = 1.0`, reduced sky view factor, elevated wall longwave emission) and low-sun morning commutes (`08:00` LST, `2.3 met` brisk walking) alter the radiative boundary conditions relative to open-field midday exposure, the platform enforces strict `context_sha256` compatibility and provides dedicated specialized models:

- **`S35-M12-commute-0800`** (`95bd63b2-4c2c-4497-a5f0-ba5f8a8def25`, 10-target accepted `['prediction', 'ranking', 'aggregate']`) for morning commute pedestrian scenarios.
- **`S35-M13-canyon-hw1`** (`aa06f20a-6c98-4640-8d9e-1f2200c9c65b`, 10-target accepted `['prediction', 'ranking', 'aggregate']`) for `H/W = 1.0` urban street canyons.
- **Multi-Variant Surrogate Warm-Start (`EG5`)**: Simultaneous worst-case inverse design across `open` (`S35-M11`) + `canyon-hw1` (`S35-M13`) scored `256` candidates in seconds before ODE verification, identifying a selective low-ground-emissivity solution ($\rho_{\text{solar}} = 0.980$, $\varepsilon_{8\text{–}13\,\mu\text{m}} = 0.386$, $\varepsilon_{\text{ground}} = 0.162$, $\text{clo} = 0.809$) achieving **`1.307 °C`** worst-case skin cooling across both environments (Figure 6).

![Context-Specialized Surrogates & Multi-Variant Canyon Inverse Design](figures/fig6_multivariant_inverse_design_and_canyon_tradeoff.png)

---

## 8. Model Boundaries, Engineering Limitations & Future Extensions (`§6`)

In accordance with `§6` of [sysetm_requirement.md](../../sysetm_requirement.md), key physical and statistical boundaries are explicitly documented:

1. **Zero-Proprietary-Experiment Scope**: All thermophysiological responses derive from Gagge's 2-node/3-node heat-balance equations driven by ERA5/MERRA-2 reanalysis and published literature fabric parameters. Future climatic chamber or human wear-trial measurements can be ingested as calibration priors without structural changes.
2. **Simplex Corner Density on Ultra-Ideal Selective MIR Emitters**: Under 8-dimensional `sobol_simplex` sampling, the ultra-narrow selective emitter corner ($\varepsilon_{8\text{–}13} > 0.90$ simultaneously with $\varepsilon_{\text{non-win}} < 0.12$ and $\tau_{\text{MIR}} < 0.06$) occupies ~`0.4%` of the feasible optical simplex volume, explaining why hold-out skin MAE on `selective_mir_emitter` (`0.0780 °C`) is higher than on broadband `Zeng 2021 Metafabric` (`0.000336 °C`). Final design sign-off therefore always executes full ODE physics verification.
3. **Liquid Sweat Wicking & Sorption Hysteresis**: The 3rd ODE fabric thermal-capacitance node ($C_{\text{cl}}$) captures dry sensible thermal storage and solar-step damping; coupled liquid-vapor phase-change sorption inside hygroscopic fibers (wool/cotton wet conductivity shift) remains a natural extension for heavy-exercise sportswear modeling.
4. **Clear-Sky / Cloud-Modified Erythemal UV Proxy**: `uv_exposure.py` derives `UVI` and `SED` from solar elevation, altitude, and reanalysis cloud/clear-sky shortwave ratios rather than satellite ozone-column grids (e.g., TROPOMI/OMI), providing consistent comparative UPF and altitude diagnostics within ~10–15% of clear-sky erythemal climatology.

---

## 9. Complete Requirements Traceability Matrix (`sysetm_requirement.md` `§1`–`§6`)

| Requirement Section | Requirement Summary | Primary Implementation Modules | ADR & Acceptance Evidence | Status |
| :--- | :--- | :--- | :--- | :---: |
| **`§1` & `§2`** | Digital-twin virtual testing platform solving global multi-climate textile evaluation without field trials | [page.tsx (Workbench)](../../radiative-cooling-platform/frontend/src/app/page.tsx), [main.py](../../radiative-cooling-platform/backend/app/main.py) | ADRs `0001`–`0038`; Release `v0.5.0` | **100% Closed** |
| **`§3`** | Zero-proprietary-experiment methodology: public reanalysis weather + literature presets + physics-labeled ML | [material_presets.py](../../radiative-cooling-platform/backend/app/services/material_presets.py), [model_parameters.py](../../radiative-cooling-platform/backend/app/services/model_parameters.py) | `MODEL_VERSION = "0.11.0"`; Golden Case [run_golden_case.py](../../scripts/run_golden_case.py) | **100% Closed** |
| **`§4.1` & `§5.1`** | Automated three-source hourly weather pipeline (Open-Meteo ERA5 archive + Open-Meteo NWP forecast + NASA POWER MERRA-2/CERES), benchmark cities + custom/grid sites, QC, gap-fill (`0..3 h`), cache, scheduled/on-demand refresh & Parquet/CSV store | [weather.py](../../radiative-cooling-platform/backend/app/services/weather.py), [weather_sources/__init__.py](../../radiative-cooling-platform/backend/app/services/weather_sources/__init__.py), [weather_quality.py](../../radiative-cooling-platform/backend/app/services/weather_quality.py), [weather_prefetch.py](../../radiative-cooling-platform/backend/app/services/weather_prefetch.py) | ADR `0022`, ADR `0036` (`FG4`: `35,040` Parquet rows, `600`-cell grid limit) | **100% Closed** |
| **`§4.2` & `§5.2`** | Dynamic human–clothing–environment ODE engine (`[T_cr, T_sk]` + optional 3rd node `T_cl`), configurable sky/ground/canyon longwave, spectral optics, respiratory water balance & UV/UPF SED | [two_node.py](../../radiative-cooling-platform/backend/app/services/two_node.py), [environment_model.py](../../radiative-cooling-platform/backend/app/services/environment_model.py), [spectral_summary.py](../../radiative-cooling-platform/backend/app/services/spectral_summary.py), [uv_exposure.py](../../radiative-cooling-platform/backend/app/services/uv_exposure.py) | ADRs `0010`, `0019`, `0023`, `0032`, `0036` (`FG2`, `FG3`) | **100% Closed** |
| **`§4.3` & `§5.3`** | Interactive Web dashboard for single-walk curves, multi-city / multi-year / 4-window diurnal climate maps, material comparison, and CSV/JSON/Parquet export | [global-adaptation-map.tsx](../../radiative-cooling-platform/frontend/src/components/global-adaptation-map.tsx), [global_batch_diurnal.py](../../radiative-cooling-platform/backend/app/services/global_batch_diurnal.py), [simulations/page.tsx](../../radiative-cooling-platform/frontend/src/app/simulations/page.tsx) | ADRs `0004`–`0009`, `0025`, `0036` (`FG1` Diurnal `43a356a1-733c-4d28-bd1e-41b23aa10054`) | **100% Closed** |
| **`§4.4` & `§5.4`** | Constrained black-box inverse optimization (`differential_evolution`, trust-region `surrogate_assisted` DE, Sobol `surrogate` warm-start, selective MIR emitter bounds) & environmental/parameter robustness sensitivity | [evaluator.py](../../radiative-cooling-platform/backend/app/services/optimization/evaluator.py), [runner.py](../../radiative-cooling-platform/backend/app/services/optimization/runner.py), [surrogate_assist.py](../../radiative-cooling-platform/backend/app/services/optimization/surrogate_assist.py), [api/robustness.py](../../radiative-cooling-platform/backend/app/api/robustness.py), [optimizations/page.tsx](../../radiative-cooling-platform/frontend/src/app/optimizations/page.tsx) | ADRs `0012`, `0015`, `0017`, `0021`, `0033`, `0035` (`EG5` multi-variant warm-start) | **100% Closed** |
| **`§4.5` & `§5.5`** | Calibrated ML surrogate + uncertainty intervals + LOCO/LOSO/LOYO gating + automatic ODE fallback + Global Land-Grid Climate Atlas, end-to-end acceleration benchmarks & warm-start | [training.py](../../radiative-cooling-platform/backend/app/services/surrogate/training.py), [atlas.py](../../radiative-cooling-platform/backend/app/services/surrogate/atlas.py), [benchmark.py](../../radiative-cooling-platform/backend/app/services/surrogate/benchmark.py), [stage-38/README.md](../../radiative-cooling-platform/backend/docs/acceptance/stage-38/README.md) | ADRs `0035`, `0038` (`S35-M11` `90/90` checks; `1,467x` single-eval & `584x` 2D-sweep speedup; `S35-A7` `94.49%` global coverage) | **100% Closed** |
| **`§5.6` & `§6`** | Complete deliverable system: full-stack Dockerization, optional API token security, ops hygiene, read-only audit, consolidated report & 1-command reproducibility | [compose.full.yaml](../../radiative-cooling-platform/compose.full.yaml), [auth.py](../../radiative-cooling-platform/backend/app/core/auth.py), [ops.py](../../radiative-cooling-platform/backend/app/api/ops.py), [artifact-audit.md](../../radiative-cooling-platform/backend/docs/acceptance/stage-37/artifact-audit.md), [reproduce_all.py](../../scripts/reproduce_all.py) | ADR `0037` (`GG0`–`GG5` all `PASS`; `cancelling_batches = 0`) | **100% Closed** |
