# Global Radiative Cooling Clothing Climate Adaptation Simulation Platform

An interactive virtual testing and inverse-design platform for evaluating how radiative-cooling clothing performs across global climates without requiring proprietary human or laboratory experiment data. It unifies multi-source meteorological data pipelines, a transient two-node human-clothing-environment heat-transfer solver, constrained Differential Evolution inverse optimization, environmental robustness analysis, and physics-labeled machine-learning surrogate models.

The backend API is currently versioned as `0.5.0` (delivered through **Stage 38 / ADR 0038**).

## 1. Research Purpose

Radiative-cooling textiles reject human heat load by combining high solar reflectance with strong mid-infrared emission through the `8-13 um` atmospheric transparency window (or high `7-14 um` infrared transmittance). Field trials across diverse climate regimes—such as hot-humid Guangzhou and Singapore, hot-arid Dubai, and high-altitude/high-UV Lhasa—across full seasonal cycles are expensive and difficult to control. This platform provides a reproducible digital twin that maps fabric optical/thermal properties and hourly meteorological forcing to physiological and thermal-comfort outcomes.

The platform operates on five core principles:

- **Public meteorological big data:** historical reanalysis and zero-latency numerical weather prediction (NWP) series rather than private weather stations;
- **First-principles dynamic thermoregulation:** coupled human-clothing-environment ODE integration solving skin temperature, core temperature, clothing surface temperature, skin wettedness, dynamic thermal comfort (`SET*`, `TSENS`, `DISC`), and cumulative excess degree-hours;
- **Literature-grounded material inputs:** peer-reviewed radiative-cooling textile presets (broadband emitters, IR-transparent NanoPE, selective `8-13 um` window emitters, and asymmetric two-zone garments) with full parameter provenance plus dual-band spectral derivation (ASTM G173-03 AM1.5G solar + Planck-weighted `8-13 um` MIR);
- **Physics as source of truth:** forward evaluations, candidate verifications, and final material design recommendations are anchored to numerical physics;
- **Calibrated ML acceleration with mandatory fallback:** physics-trained tabular surrogates (`gradient_boosting` and `mlp_ensemble`) provide millisecond-scale interactive sweeps, large-grid screening, global climate atlases, and optimization acceleration, enforcing automatic fallback to the numerical physics engine whenever validation thresholds are exceeded or queries fall out of domain.

## 2. Main Features

### Weather pipeline and material library

- **Three public weather sources:** Open-Meteo ERA5 historical archive (`open_meteo_era5`), Open-Meteo NWP forecast/recent analysis (`open_meteo_forecast`, zero-day latency for near-real-time days and forecasts), and NASA POWER (`nasa_power`, MERRA-2 meteorology + CERES shortwave and all-sky downwelling longwave).
- **Built-in and custom sites:** 20 preconfigured typical climate cities spanning hot-humid, hot-arid, plateau, and temperate/continental/Mediterranean regimes (Guangzhou, Singapore, Dubai, Lhasa, Phoenix, Riyadh, Beijing, London, Melbourne, Madrid, etc.) plus user-defined latitude/longitude/elevation sites (`data/sites/custom_sites.json`).
- **Disk caching, superset slicing, short-gap interpolation, Parquet export, and scheduled/on-demand refresh:** standardized hourly ingestion (`T_air`, `RH`, `GHI`, `DNI`, `DHI`, wind speed, cloud cover, soil temperature, downwelling longwave), quality checks with optional controlled short-gap linear interpolation (`weather_gap_fill_hours = 0..3`, strictly rejecting gaps `>= 4 h`), atomic local JSON payload caching (`backend/data/cache/weather/`) with `.meta.json` sidecar catalog, zero-network-call superset window slicing, SHA-256 provenance, interactive hourly time-series explorer with up-to-1-year (`8,760`-hour) CSV/JSON/Apache Parquet export (`/weather`, `format=parquet`, plus offline catalog partition exporter `backend/scripts/export_weather_catalog_parquet.py`), runtime-enforced Celery Beat refresh cadence (`weather_refresh_schedule.json` + `weather_refresh_state.json`), immediate `force_refresh` live cache overwrite (with overlapping sub-window eviction), and up-to-366-day full-annual cross-source comparison (`/weather/compare`).
- **Literature material presets and versioning:** 8 curated peer-reviewed textile presets (conventional cotton baselines, athletic polyester, IR-transparent nanoporous `PE`, porous `P(VdF-HFP)`, hierarchical `TiO2`-`PLA`/`PTFE` metafabric, selective `8-13 um` emitter, and asymmetric two-zone garment) with one-click seeding into the versioned Material Library (`/materials`).
- **1-step dual-band spectral derivation & plateau UV weighting:** upload `0.28-2.50 um` solar reflectance/transmittance and `2.5-25 um` MIR emissivity/transmittance curves directly during `Version 1` creation (`/materials/new`, `POST /api/v1/materials/derive-spectra`) or on existing versions to automatically derive optical parameters via ASTM G173-03 AM1.5G (with optional high-altitude Rayleigh UV enhancement, e.g., Lhasa `3650 m`) and 305 K Planck blackbody integration while enforcing optical conservation ($\rho + \tau \le 1$, $\varepsilon + \tau \le 1$).

### Physical simulation engine

- **Transient Gagge two-node + optional 3rd ODE clothing thermal-capacitance solver:** adaptive SciPy integration of core and skin compartments (`[T_cr, T_sk]`)—or coupled 3-state `[T_cr, T_sk, T_cl]` integration when `clothing_heat_capacity_j_m2k > 0` (derivable from fabric areal mass `gsm` and specific heat $c_p$) to capture solar-step damping and shade-entry thermal lag—with explicit clothing surface energy balance, dry/evaporative clothing resistance ($I_{\text{cl}}$, $R_{\text{e,cl}}$), posture-dependent effective radiation area, walking relative air speed, shivering, vasomotor blood flow, and regulatory sweating.
- **Dynamic thermal comfort, heat-load, respiratory water balance, & UV/UPF diagnostics:** time-series and exposure-window summaries of $T_{\text{sk}}(t)$, $T_{\text{cr}}(t)$, $T_{\text{cl}}(t)$, `SET*`, `TSENS`, `DISC`, cumulative skin/core excess degree-hours, two-sided ASHRAE `SET*` discomfort & cool-side deficit degree-hours (`[22.2, 25.6] °C`), environmental heat-load reduction (`W/m²`), cumulative regulatory sweat loss + trapezoidal **respiratory water loss (`g`)** & body-mass dehydration (`%`), **altitude-aware solar-elevation UV exposure (`UVI`, Standard Erythemal Dose `SED`) & AS/NZS 4399 UPF protection ratings** (`ultraviolet_transmittance`), plus optional **piecewise activity & micro-environment schedules** (`sun` / `shade` / `indoor` phases such as `commute_120` and `outdoor_work_120`).
- **Configurable environmental & dynamic clothing physics:** selectable sky longwave models (constant/humidity offsets, Swinbank clear sky, Brutsaert + cloud cover, and direct reanalysis downwelling longwave `reanalysis_longwave` via CERES $L_{\downarrow} = \sigma T_{\text{sky}}^4$), steady algebraic or **Deardorff (1978) diurnal force-restore ground thermal inertia (`ground_model = "force_restore"`)**, optional **Oke (1987) / Masson (2000) 2-D urban street-canyon geometry (`urban_canyon_aspect_ratio` $H/W$)** coupling sky-view obstruction, direct-beam wall shading, and floor/wall longwave surroundings, optional ISA high-altitude barometric pressure correction (`account_for_elevation_pressure` scaling convective transfer by $(P/P_0)^{0.55}$ and evaporative Lewis ratio by $P_0/P$ for plateau cities such as Lhasa at `3650 m`, with interactive UI assist for sites `>= 1000 m`), optional ASHRAE 55 Table C-1 solar-altitude projected area $f_p(\beta)$ (`account_for_solar_altitude`), and optional ISO 9920 dynamic walking/wind clothing pumping (`account_for_clothing_pumping`).
- **Batch Matrix & 16-run comparison:** run single scenarios (`/simulations/new`), historical/forecast weather exposures and `Multi-City` / `Multi-Season` / `Multi-Material` Batch Matrices (`/simulations/weather`), export trajectory and ambient weather CSV/JSON data (`/simulations/[jobId]`), and overlay 2-16 completed trajectories side-by-side including `SET*`, `TSENS`, `DISC`, and control core temperature (`/simulations/compare`).

### Global and comparative climate analysis

- **Resumable multi-city, cross-year seasonal, multi-year climatology, & synchronized multi-window diurnal global batches:** representative-day or daily-stride annual, multi-month, cross-year Southern Hemisphere (`start_month > end_month`, e.g., `Dec-Feb`), **multi-year climatology series (`2-10` calendar years, `/global-analysis/series`)** reporting multi-year mean, Bessel sample standard deviation (`ddof = 1`), min-max range, and ordinary least-squares (OLS) annual trend slope per city, or **synchronized multi-window diurnal profile groups (`2-8` local start hours such as `[08:00, 12:00, 16:00, 20:00]`, `/global-analysis/diurnal`)** quantifying daytime solar cooling peaks vs post-sunset nocturnal overcooling envelopes; backed by durable per-city monthly checkpoints, worker leases, SSE live progress, annual/monthly/percentile `SET*` comfort, two-sided overcooling & ambient UV `SED` rollups (`annual_average_set_improvement_c`, `net_comfort_benefit_degree_hours`, `overcooling_degree_hours`, `mean_uv_dose_sed`), heatwave event detection, high-altitude ISA barometric pressure assist (`>= 1000 m`), 8-metric interactive MapLibre GL GeoJSON mapping, multi-batch Spearman rank comparisons (`/global-analysis`, `/global-analysis/compare`), and one-click closed-loop candidate handoffs.

### Constrained inverse optimization and robustness

- **Single-, multi-city, & assumption-robust inverse material design (`/optimizations`):** constrained black-box Differential Evolution (`scipy.optimize.differential_evolution`) and optional Trust-Region Surrogate-Assisted Differential Evolution with Gaussian-kernel local residual correction and physics polish across up to **8** simultaneous broadband, selective `8-13 um`, IR-transparent, two-zone, and thermal/evaporative parameters; supports multi-city joint trade-off optimization (`city_ids`, `city_aggregation = "mean" | "worst_case"`), **joint min-max / mean robust optimization across `2-6` environmental & activity assumption variants (`assumption_variants`, `assumption_aggregation = "worst_case" | "mean"`)**, contiguous cross-year Austral seasonal spans (`cross_year = true`), direct two-sided `SET*` comfort, heat-load, and dehydration objectives/constraints, per-city and per-variant metric breakdowns, and optional surrogate population warm-start.
- **Design diagnostics and library promotion:** 2-D parameter requirement maps, full-range sensitivity tables, ZIP artifact bundles (`candidates.csv`, `history.csv`, `sensitivities.csv`, `requirement-map.csv`, `result.json`), and one-click promotion (`<SaveCandidateButton>`) into the Material Library.
- **Environmental robustness studies (`/robustness`):** cross-evaluate whether optimal material designs and rankings remain stable across 17 built-in weather-source, sky/ground longwave, CERES reanalysis (`ceres-longwave`), ISA hypobaric (`elevation-pressure`), solar-altitude (`solar-altitude`), dynamic clothing-pumping (`clothing-pumping`), Deardorff ground thermal-inertia (`force-restore-ground`), and urban street-canyon (`urban-canyon-hw1`, `urban-canyon-hw2`) presets plus custom `EnvironmentAssumptions` variants.

### Surrogate modeling, screening, and fast closed-loop workbench

- **End-to-end Web dataset builder (`/surrogate/datasets/new`):** standard hypercube or **optical-simplex reparameterized Sobol (`sobol_simplex`, 0% rejection with opaque + IR-transparent NanoPE boundary coverage)** quasi-Monte Carlo sampling over up to 8 configurable material decision variables, cities, dynamic multi-year windows (`2016..previousCompleteYear` + custom years), high-altitude ISA pressure assist, and anchored residual contexts with live simulation-budget estimation.
- **Dual tabular model families & global 44-site 10-target calibrated ensemble (`/surrogate`):** train either **Quantile Gradient Boosted Trees (`gradient_boosting`)** or a **Bootstrap Neural Network Ensemble (`mlp_ensemble`)** with `StandardScaler` + split-conformal uncertainty intervals across all **10 physiological, comfort, heat-load, and hydration targets**; includes persisted **44-site Köppen-diverse global model `S35-M11`** (`101,376` rows, 90/90 LOCO/LOSO/LOYO acceptance checks passed for `['prediction', 'ranking', 'aggregate']`) plus context-specialized models **`S35-M12`** (morning commute `08:00`) and **`S35-M13`** (urban street canyon `H/W = 1.0`) supporting multi-variant optimization warm-start.
- **Rigorous scientific validation & enforced physics fallback:** grouped K-fold, `leave_one_city`, `leave_one_season`, and `leave_one_year` temporal splits; conditional hypobaric (`atmospheric_pressure_mean_pa`) and solar-altitude (`solar_altitude_mean_deg`) surrogate features; robust context-distance domain gating; use-specific acceptance gates (`prediction`, `ranking`, `aggregate`); structured CSV/JSON validation exports; and automatic physics fallback whenever validation thresholds are not met, queries lie outside the training domain, or weather windows trigger `unvalidated_extrapolation`.
- **Interactive 1D/2D sweep, large-grid screening, and global `10.0°` / `5.0°` land-cell climate atlas (`<= 600` land cells):** 1D curve (`41 pts`) and **2D contour/heatmap (`21×21` surrogate / `7×7` physics fallback)** parameter sweeps (`/surrogate/sweep`), 1024-candidate multi-city (`mean` / `worst_case`) & cross-year coarse screenings (`/surrogate/screenings`), precomputed single- or cross-year **city or regular global/regional land-grid (`2.5°` / `5.0°` / `10.0°` up to `600` land cells)** Climate Atlases (`S35-A7` achieving **`94.49%` (`120/127`)** trusted global `10.0°` land-grid coverage and `0.0367 °C` 20-cell 4-archetype hold-out ODE MAE), and the **Home `/` Fast Material-to-Climate Closed-Loop Workbench & Canonical Case Studies Gallery**.
- **Optional experimental / thermal-manikin CSV calibration overlay:** upload or paste external chamber, thermal-manikin, or paired outdoor garment CSV time series (absolute `T_sk, T_cr, SET*` or paired cooling difference `ΔT = Control − RC`) on `/simulations/[jobId]`, `/simulations/new`, `/simulations/compare`, and `/benchmarks/gagge` to compute `MAE`, `RMSE`, `Mean Bias`, `Bias-Calibrated RMSE`, `Pearson r`, and constant-offset calibration curves.

### Operations and benchmarks

- **Gagge reference benchmark (`/benchmarks/gagge`):** transient cross-verification against `pythermalcomfort` reference outputs with downloadable CSV/JSON comparison curves.
- **Operations dashboard, optional API token security, & full-stack Dockerization (`/ops`):** inspect Celery workers, task queues, Redis/PostgreSQL health, active leases, API token enforcement status, and non-destructive stale-cancellation recovery (`POST /api/v1/ops/recover-stale-cancellations`); deploy either locally (`compose.yaml` + host servers) or as a self-contained 6-container production stack (`compose.full.yaml` with optional `API_ACCESS_TOKEN`).

## 3. System Architecture

```text
Browser
  |
  v
Next.js 16 Frontend (38 App Router pages, Plotly, MapLibre GL, 5-menu categorized NavBar + API Token control)
  |
  v
FastAPI REST API (v0.5.0, optional API_ACCESS_TOKEN ASGI middleware)
  |--> PostgreSQL 17 (materials, simulations, batches, checkpoints, optimizations, surrogates)
  |--> Local Data Store (data/cache/weather/*.json + .meta.json sidecars, Parquet datasets/atlases, custom sites)
  |--> Redis 7 (Celery broker, result backend, progress events)
  `--> Celery Workers + Celery Beat
         |-- Queues: default, global_standard, global_large, optimization, surrogate
         |-- Transient 2-node heat-transfer ODE solver + AM1.5G / Planck spectral integrators
         `--> Constrained Differential Evolution optimizer, robustness driver, and GBDT / MLP surrogate engine
```

Docker Compose runs PostgreSQL 17 and Redis 7. FastAPI, Celery workers, Celery Beat, and the Next.js frontend run locally (either via one-command scripts or separate terminals).

## 4. Technology Stack

- **Frontend:** Next.js 16, React 19, TypeScript, Tailwind CSS, Plotly, MapLibre GL
- **Backend:** Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic
- **Numerical, Geospatial & Physics Engine:** NumPy, SciPy, pandas, pythermalcomfort, Numba, global-land-mask
- **Machine Learning:** scikit-learn (`HistGradientBoostingRegressor`, `MLPRegressor`, `StandardScaler`), joblib, PyArrow (Parquet)
- **Asynchronous Processing:** Celery 5 (workers + Beat scheduler), Redis 7
- **Database:** PostgreSQL 17
- **Testing:** pytest, pytest-cov, Vitest, ESLint

## 5. Repository Layout

```text
.
├── README.md
├── START-WEB-APPLICATION.md
├── sysetm_requirement.md
├── api-contract.json
├── docs/
│   ├── metrics.md
│   └── final-report/
│       ├── final-report.md   (Master's-level English consolidated technical report & traceability matrix)
│       └── figures/          (7 dynamically generated 300-DPI validation, climate & acceleration figures)
├── scripts/
│   ├── dump_api_contract.py
│   ├── reproduce_all.py      (1-command end-to-end verification & report orchestrator)
│   └── run_golden_case.py
└── radiative-cooling-platform/
    ├── compose.yaml          (local dev PostgreSQL :5432 + Redis :6379)
    ├── compose.full.yaml     (isolated 6-service full-stack deployment :5433/:6380/:8001/:3001)
    ├── start-all.ps1 / stop-all.ps1
    ├── start-all.sh / stop-all.sh
    ├── backend/
    │   ├── Dockerfile
    │   ├── alembic/
    │   ├── app/
    │   ├── docs/
    │   │   ├── acceptance/   (reproducible stage-2 .. stage-38 reports & metrics.json)
    │   │   └── decisions/    (ADR 0001 .. ADR 0038)
    │   ├── scripts/          (stage acceptance, artifact audit & final report builders)
    │   ├── tests/
    │   └── requirements.txt
    └── frontend/
        ├── Dockerfile
        └── src/
```

## 6. Requirements

- Git
- Python 3.12
- Node.js 22 and npm
- Docker Desktop
- Windows PowerShell 5.1+, macOS, Linux, or WSL2

## 7. Local Setup

### 7.1 Start PostgreSQL and Redis

```bash
cd radiative-cooling-platform
docker compose up -d
docker compose ps
```

### 7.2 Configure the backend

Create `radiative-cooling-platform/backend/.env`:

```env
APP_NAME=Radiative Cooling Simulation API
APP_ENV=development

DATABASE_URL=postgresql+psycopg://rc_user:rc_password@localhost:5432/radiative_cooling

CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/1

FRONTEND_ORIGIN=http://localhost:3000
```

Do not commit local `.env` files. Default Beat refresh settings (`WEATHER_REFRESH_ENABLED`, `WEATHER_REFRESH_CITY_IDS`, `WEATHER_REFRESH_SOURCES`, `WEATHER_REFRESH_INTERVAL_SECONDS`) can be overridden either via `.env` or live from the `/weather` Web UI (`PUT /api/v1/weather/refresh-config`).

### 7.3 Configure the frontend

Create `radiative-cooling-platform/frontend/.env.local`:

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

## 8. Installation and Running

### Option A: One-Command Startup Scripts

**Windows PowerShell:**

```powershell
cd radiative-cooling-platform
.\start-all.ps1 -RunMigrations
# Stop all managed processes:
.\stop-all.ps1
```

**macOS, Linux, WSL2, or Git Bash:**

```bash
cd radiative-cooling-platform
./start-all.sh
# Stop all managed processes:
./stop-all.sh
```

### Option B: Manual Terminal Startup

1. **Backend API (`radiative-cooling-platform/backend`):**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   python -m alembic upgrade head
   python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```
2. **Celery Worker (all 5 queues):**
   ```powershell
   celery -A app.worker.celery_app:celery_app worker -Q default,global_standard,global_large,optimization,surrogate --loglevel=info --pool=solo --prefetch-multiplier=1
   ```
3. **Celery Beat (optional, recommended):**
   ```powershell
   celery -A app.worker.celery_app:celery_app beat --loglevel=info
   ```
4. **Next.js Frontend (`radiative-cooling-platform/frontend`):**
   ```powershell
   npm run dev
   ```

Service URLs:

- Web Platform: http://localhost:3000
- API Health: http://127.0.0.1:8000/api/v1/health
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

### Option C: Self-Contained Full-Stack Docker Deployment (`compose.full.yaml`)

Run all 6 services (`postgres`, `redis`, `api`, `worker` on all 5 queues, `beat`, and standalone `frontend`) on isolated ports (`5433`, `6380`, `8001`, `3001`) without touching the local development `compose.yaml` (`5432`, `6379`):

```bash
cd radiative-cooling-platform
# Optional: enforce a shared access token across REST, SSE, and file exports:
# export API_ACCESS_TOKEN="replace-with-strong-secret"
docker compose -f compose.full.yaml up --build -d
```

- Full-Stack Web UI: http://localhost:3001 (use the top-right **API Token** button if `API_ACCESS_TOKEN` is set)
- Full-Stack API Health: http://localhost:8001/api/v1/health

## 9. Main Web Pages

The top navigation bar links directly to the Home `/` **Workbench** and organizes all 38 Next.js App Router pages (`27` static workflow routes and `11` dynamic detail/version routes) across five categorized workflow menus (**Data & Materials**, **Simulation & Analysis**, **Design & Robustness**, **ML Surrogate**, and **Validation & Ops**):

- `/` — Fast Material-to-Climate Closed-Loop Workbench (with advanced optical controls, 4-climate 2h Plotly trajectories, full 8-preset Atlas coverage & CSV/JSON export) & Canonical Case Studies Gallery
- `/materials` & `/materials/new` — Versioned Material Library, 8 literature presets, and 1-step AM1.5G (sea-level / plateau UV) & Planck spectral derivation
- `/weather` & `/weather/compare` — Multi-source weather catalog, superset cache slicing, interactive hourly time-series explorer & CSV/JSON export, live Beat schedule configuration, on-demand refresh, custom sites, and up-to-366-day cross-source comparison
- `/simulations/new` — Steady-state or custom transient thermal simulation with raw CSV/JSON export
- `/simulations/weather` — Historical/forecast weather simulation, high-altitude ISA pressure assist, and `Multi-City` / `Multi-Season` / `Multi-Material` Batch Matrix launcher
- `/simulations` & `/simulations/compare` — Asynchronous job list, trajectory & ambient weather CSV/JSON exports, and 2-16 run overlay comparator
- `/global-analysis`, `/global-analysis/batches`, `/global-analysis/series`, `/global-analysis/diurnal`, & `/global-analysis/compare` — Multi-city, cross-year seasonal, multi-year climatology series, and synchronized multi-window diurnal (`[08:00, 12:00, 16:00, 20:00]`) climate-adaptation runners, 8-metric MapLibre GeoJSON view, and multi-batch comparison
- `/optimizations` & `/optimizations/new` — Single- & multi-city (`mean` / `worst_case`) Differential Evolution & Trust-Region Surrogate-Assisted inverse design with `SET*` comfort objectives, 2-D requirement maps, and sensitivity analysis
- `/robustness` & `/robustness/new` — Multi-assumption environmental and weather-source robustness studies
- `/surrogate` & `/surrogate/datasets/new` — Surrogate dataset builder, GBDT & MLP ensemble model training, and validation reports
- `/surrogate/sweep` — Interactive parameter sweep with automatic threshold/domain physics fallback and 1-click transient handoff
- `/surrogate/screenings` & `/surrogate/screenings/new` — Large-grid Sobol candidate screening with top-K physics verification
- `/surrogate/atlases` & `/surrogate/atlases/new` — Precomputed city or global/regional land-grid surrogate Climate Atlases and physics verification batches
- `/benchmarks/gagge` — Gagge two-node reference benchmark and CSV/JSON export
- `/ops` — Worker, queue, cache, and lease operations dashboard

## 10. Testing, Quality Gates, and Reproducible Acceptance

Backend test suite:

```bash
cd radiative-cooling-platform/backend
python -m pytest
python -m pytest -m unit
python -m pytest -m integration
python -m pytest -m benchmark
```

Frontend unit tests, linter, and production build:

```bash
cd radiative-cooling-platform/frontend
npm run test
npm run lint
npm run build
```

Repository checks & full end-to-end reproducibility pipeline (run from repository root):

```bash
python scripts/run_golden_case.py
python scripts/dump_api_contract.py api-contract.json
python scripts/reproduce_all.py --dry-run
python scripts/reproduce_all.py
```

Reproducible architecture decision records, consolidated technical report, and empirical stage acceptance reports (including machine-readable `metrics.json` artifacts) are archived under:

- **Consolidated Final Technical Report & Figures:** [`docs/final-report/final-report.md`](docs/final-report/final-report.md)
- **ADRs (`0001`–`0038`):** `radiative-cooling-platform/backend/docs/decisions/`
- **Stage Acceptance Reports (`stage-2`–`stage-38`):** `radiative-cooling-platform/backend/docs/acceptance/`

## 11. API Contract and Metrics Reference

- Machine-readable OpenAPI contract: [`api-contract.json`](api-contract.json)
- Metric definitions and physical sign conventions: [`docs/metrics.md`](docs/metrics.md)
- Detailed step-by-step terminal setup & troubleshooting guide: [`START-WEB-APPLICATION.md`](START-WEB-APPLICATION.md)

## 12. Method and Scope Boundaries

- Meteorological inputs and sky/ground longwave models represent configurable public datasets and physical approximations (including optional CERES reanalysis downwelling longwave) rather than on-site radiometer measurements.
- Missing or low-coverage weather intervals are explicitly flagged and skipped rather than silently interpolated into climate claims.
- Core platform workflows require zero proprietary human or fabric laboratory data; literature presets carry explicit citation provenance.
- Surrogate models accelerate exploration and coarse screening; scientific claims and out-of-threshold/out-of-domain queries fall back to and are verified by the numerical physics engine.
