# ADR 0036: Multi-Window Diurnal Global Batches, Transient Clothing Thermal Mass & Respiratory Water Balance, Erythemal UV Diagnostics, and Parquet Weather Pipeline

* **Status:** Accepted
* **Date:** 2026-12-18
* **Stage:** 36 (`G4`, `G5`, `G6`, `G7`)

## Context

Following Stage 35's closure of global 44-site 10-target surrogate modelling, Stage-32 gridded atlas layers, and specialized activity/canyon models (`G1`–`G3`), four domain-depth and data-pipeline gaps remained against `sysetm_requirement.md`:

1. **`G4` — Multi-window diurnal global climate adaptation (`§4.4`, `§6.3`)**: Single global batches evaluate one fixed `local_start_hour` per run. Comparing morning (`08:00`), midday (`12:00`), late-afternoon (`16:00`), and evening (`20:00`) exposure regimes across cities required manual submission and lacked unified diurnal aggregation, best/worst hour detection, spread quantification, and diurnal profile export.
2. **`G5` — Respiratory water loss & transient clothing thermal inertia (`§4.2.1`)**: While `calculate_fluxes` computed respiratory latent heat loss $E_{\text{res,lat}}$ in the core energy balance, `WaterBalanceSummary` reported only regulatory sweat mass loss. In addition, the clothing surface node solved an instantaneous algebraic flux equilibrium ($C_{\text{cl}} = 0$), omitting transient garment thermal capacitance during rapid sun/shade/indoor transitions.
3. **`G6` — Ultraviolet (UV) exposure & UPF protection diagnostics (`§4.1.2`, `§4.2.2`)**: High-reflectance or IR-transparent textiles (such as porous NanoPE or thin white fabrics) differ markedly in ultraviolet (290–400 nm) transmittance, particularly at high-altitude sites such as Lhasa (3650 m), yet simulations and global city summaries reported no erythemal UV Index (UVI), Standard Erythema Dose (SED), or Ultraviolet Protection Factor (UPF) diagnostics.
4. **`G7` — Weather short-gap linear interpolation, Apache Parquet weather export, and 600-cell regional grid capacity (`§4.1.1`, `§4.4`, `§5.1`)**: `normalize_timeline` strictly rejected any 1–3 h missing interior step without an opt-in audited gap-fill policy; `/api/v1/weather/history/export` and the weather cache catalog lacked columnar Apache Parquet export; and `MAX_GRID_POINTS = 400` constrained `5.0°` continental/hemispheric land grids between 401 and 600 cells.

## Decisions

### 1. Zero-DDL Multi-Window Diurnal Global Batches (`G4`)
* Added optional `diurnal_group_id: str | None = None` on `GlobalBatchCreate` (omitted from serialized JSON when `None`) and `GlobalBatchResponse`, excluding `"diurnal_group_id"` from `REQUEST_HASH_EXCLUDED_FIELDS` (`checkpoints.py`) and `REQUEST_DIFF_EXCLUDED` (`batch_comparison.py`) without altering PostgreSQL tables.
* Added `POST /api/v1/global-batches/diurnal`, `GET /api/v1/global-batches/diurnal`, `GET /api/v1/global-batches/diurnal/{diurnal_group_id}`, `/geojson`, and `/export?format=csv|json`, aggregating `2..6` distinct local start hours (`0..23`) across 7 metrics (`DIURNAL_METRIC_KEYS`) with `window_mean`, `minimum`, `maximum`, `spread`, direction-aware `best_hour` / `worst_hour` (minimizing `overcooling_degree_hours`, maximizing cooling/comfort metrics), and Plotly diurnal curves in `/global-analysis/diurnal/[groupId]`.

### 2. Respiratory Water Loss & Opt-In 3rd ODE Clothing Heat-Capacity Node (`G5`)
* Preserved `MODEL_VERSION = "0.11.0"` and `model_parameters.py` untouched.
* Extended `WaterBalanceSummary` with optional `respiratory_water_loss_g`, `total_water_loss_g`, and `total_dehydration_percent_body_mass` by trapezoidally integrating `respiration_latent` [$\text{W}/\text{m}^2$] over the audit time grid and converting via the latent heat of vaporization (`LATENT_HEAT_PER_GRAM_HOUR * 3600` $\text{J}/\text{g}$), leaving `total_sweat_loss_g` and `dehydration_percent_body_mass` bit-identical.
* Added optional `MaterialInput.clothing_heat_capacity_j_m2k: float | None = None` ($C_{\text{cl}} \in [0, 20000]\ \text{J}/(\text{m}^2\cdot\text{K})$ per unit DuBois body area, omitted when `None`, plus helper `clothing_heat_capacity_from_fabric(gsm, c_p, area_factor)`).
* When $C_{\text{cl}} > 0$ on a clothed garment, `_integrate` (both constant and piecewise `activity_schedule` paths) initializes $T_{\text{cl}}(0)$ from the $t = 0$ steady clothing surface balance and integrates the 3-state ODE $[T_{\text{cr}}, T_{\text{sk}}, T_{\text{cl}}]$:
  $$C_{\text{cl}} \frac{dT_{\text{cl}}}{dt} = Q_{\text{store,cl}} = \frac{T_{\text{sk}} - T_{\text{cl}}}{R_{\text{cl,eff}}} + S_{\text{abs,textile}} - \left(C_{\text{conv}}(T_{\text{cl}}) + R_{\text{lw,surface}}(T_{\text{cl}})\right)$$
  with $Q_{\text{store,sk}}$ reduced by $Q_{\text{store,cl}}$ and `_energy_diagnostics` accounting for $C_{\text{cl}}(T_{\text{cl}}(T) - T_{\text{cl}}(0))$, preserving exact whole-system energy conservation ($Q_{\text{store,cr}} + Q_{\text{store,sk}} + Q_{\text{store,cl}} \equiv Q_{\text{net,body}}$, normalized residual $< 0.1\%$). `GaggeBenchmarkRequest` rejects `clothing_heat_capacity_j_m2k > 0` with HTTP 422 because Gagge (1986) assumes massless quasi-steady clothing. When `clothing_heat_capacity_j_m2k` is `None` or `0`, the 2-state solver executes untouched with bit-identical trajectories.

### 3. Erythemal UV Index, SED, and Garment UPF Diagnostics (`G6`)
* Added optional `MaterialInput.ultraviolet_transmittance: float | None = None` (omitted when `None`, excluded from `MATERIAL_PHYSICAL_FIELD_ORDER` so existing material library versions and surrogate dataset hashes remain invariant; falls back to `solar_transmittance` when `None`).
* Implemented `app/services/uv_exposure.py` evaluating solar altitude $\beta(t)$ on a 300 s grid over the exposure window:
  $$\text{UVI}_{\text{clear}}(t) = 12.5\,(\sin\beta)^{2.42}\left(1 + 0.07\max(0, z_{\text{km}})\right), \quad \text{CMF}(t) = \operatorname{clip}\!\left(\frac{\text{GHI}(t)}{1098\mu_0 e^{-0.057/\mu_0}}, 0, 1.2\right)$$
  converting $\text{UVI}(t) = \text{UVI}_{\text{clear}}(t)\cdot\text{CMF}(t)$ to CIE erythemal irradiance $E_{\text{ery}} = \text{UVI}/40\ \text{W}/\text{m}^2$, ambient Standard Erythema Dose ($\text{1 SED} = 100\ \text{J}/\text{m}^2$), beneath-garment skin SED, and AS/NZS 4399 / EN 13758-1 rated UPF ($\min(50, 1/\max(\tau_{\text{UV}}, 10^{-6}))$: `excellent` $\ge 40$, `very_good` $\ge 25$, `good` $\ge 15$, `low` $< 15$).
* Surfaced `uv_exposure` on `WeatherSimulationResponse`, per-sample and city-level UV rollups in `climate_adaptation.py` and `GlobalCityResult.analytics_json["uv_exposure"]`, `mean_uv_dose_sed` as the 8th metric layer on `GlobalAdaptationMap`, and UV + respiratory water cards on `/simulations/[jobId]`.

### 4. Audited Short-Gap Weather Interpolation, Parquet Export, & 600-Point Grid Limit (`G7`)
* Added `EnvironmentAssumptions.weather_gap_fill_hours: int = 0` (`0..3`, omitted when `0`). When `> 0`, `fill_short_gaps` linearly interpolates interior missing steps with $1 \le \text{missing\_steps} \le \text{weather\_gap\_fill\_hours}$ prior to `ensure_window_covered`, recording an explicit audit note in `WeatherQualityReport.notes` while continuing to reject wider gaps (`>= 4` missing hours) with `WeatherGapInWindowError`.
* Extended `GET /api/v1/weather/history/export?format=csv|json|parquet` (`application/vnd.apache.parquet`, Zstandard compression) and added `scripts/export_weather_catalog_parquet.py` to export indexed weather cache files into partitioned `data/exports/weather-parquet/source=<src>/city_id=<cid>/year=<YYYY>/part.parquet` with `manifest.json` using short atomic temp filenames safe under Windows `MAX_PATH`.
* Raised `MAX_GRID_POINTS` from `400` to `600` in `app/schemas/atlas.py` and `frontend/src/types/atlas.ts`.

## Verification Gates (`FG0`–`FG5`)
* **`FG0`**: Zero SHA-256 or trajectory mismatches across all persisted PostgreSQL surrogate datasets, models (including Stage 35 `M11`/`M12`/`M13`), atlases (`A4`–`A7b`), checkpoints, and Stage 32 baseline trajectories.
* **`FG1`**: Live 4-window diurnal analysis (`08:00`, `12:00`, `16:00`, `20:00` local time) across `guangzhou`, `dubai`, `lhasa`, and `singapore` (Jul–Aug 2023), verifying diurnal profiles, GeoJSON, and CSV/JSON exports.
* **`FG2`**: Respiratory water loss positivity and monotonicity in metabolic rate and ambient dryness; 3rd ODE clothing thermal mass attenuating step-solar clothing surface temperature spikes with energy residual `< 0.1%` and exact bit-identity when `clothing_heat_capacity_j_m2k` is `None`.
* **`FG3`**: UV exposure diagnostics across `lhasa` (`3650 m`), `dubai`, and `london` verifying altitude UVI enhancement, UPF category scaling, and non-negative SED doses.
* **`FG4`**: Short-gap interpolation (`1–3 h` filled with audit note; `4 h` rejected with HTTP 422 / `WeatherGapInWindowError`), `/weather/history/export?format=parquet` round-trip parity, partitioned catalog Parquet export, and `MAX_GRID_POINTS == 600` accepting `401..600`-cell `5.0°` grids.
* **`FG5`**: Live FastAPI OpenAPI schema bit-identical to `api-contract.json`.
