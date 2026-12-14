# Global Radiative Cooling Clothing Climate Adaptation Simulation Platform

An interactive virtual testing and inverse-design platform for evaluating how radiative-cooling clothing performs across global climates without requiring proprietary human or laboratory experiment data. It unifies multi-source meteorological data pipelines, a transient two-node human-clothing-environment heat-transfer solver, constrained Bayesian inverse optimization, environmental robustness analysis, and physics-labeled machine-learning surrogate models.

The backend API is currently versioned as `0.4.0` (delivered through **Stage 25 / ADR 0025**).

## 1. Research Purpose

Radiative-cooling textiles reject human heat load by combining high solar reflectance with strong mid-infrared emission through the `8-13 um` atmospheric transparency window. Field trials across diverse climate regimes—such as hot-humid Guangzhou and Singapore, hot-arid Dubai, and high-altitude/high-UV Lhasa—across full seasonal cycles are expensive and difficult to control. This platform provides a reproducible digital twin that maps fabric optical/thermal properties and hourly meteorological forcing to physiological and thermal-comfort outcomes.

The platform operates on five core principles:

- **Public meteorological big data:** historical reanalysis and zero-latency numerical weather prediction (NWP) series rather than private weather stations;
- **First-principles dynamic thermoregulation:** coupled human-clothing-environment ODE integration solving skin temperature, core temperature, skin wettedness, dynamic thermal comfort (`SET*`, `TSENS`, `DISC`), and cumulative excess degree-hours;
- **Literature-grounded material inputs:** peer-reviewed radiative-cooling textile presets with full parameter provenance plus dual-band spectral derivation (ASTM G173-03 AM1.5G solar + Planck-weighted `8-13 um` MIR);
- **Physics as source of truth:** forward evaluations, candidate verifications, and final material design recommendations are anchored to numerical physics;
- **Calibrated ML acceleration:** physics-trained tabular surrogates (`gradient_boosting` and `mlp_ensemble`) provide millisecond-scale interactive sweeps, large-grid screening, global climate atlases, and optimization warm starts, falling back automatically to the physics engine whenever out of domain or unaccepted.

## 2. Main Features

### Weather pipeline and material library

- **Three public weather sources:** Open-Meteo ERA5 historical archive (`open_meteo_era5`), Open-Meteo NWP forecast/recent analysis (`open_meteo_forecast`, zero-day latency for near-real-time days and forecasts), and NASA POWER (`nasa_power`).
- **Built-in and custom sites:** preconfigured typical climate cities (Guangzhou, Singapore, Dubai, Lhasa, Phoenix, Riyadh, etc.) plus user-defined latitude/longitude/elevation sites.
- **Caching and refresh:** standardized hourly ingestion (`T_air`, `RH`, `GHI`, `DNI`, `DHI`, wind speed, cloud cover, soil temperature), quality checks, PostgreSQL payload caching with SHA-256 provenance, on-demand Web UI refresh, optional scheduled Celery Beat refresh, and cross-source comparison (`/weather/compare`) with CSV/JSON export.
- **Literature material presets and versioning:** 8 curated peer-reviewed textile presets (conventional cotton baseline, broadband porous polymers such as `P(VdF-HFP)`, hierarchical `PTFE`/`PEO`/`TiO2`-`PLA` fabrics, selective `8-13 um` metamaterial textiles, and nanoporous `PE`) with one-click seeding into the versioned Material Library (`/materials`).
- **Dual-band spectral derivation:** upload `0.28-2.50 um` solar reflectance/transmittance and `2.5-25 um` MIR emissivity/transmittance curves to automatically derive optical parameters via ASTM G173-03 AM1.5G and 307 K Planck blackbody integration while enforcing optical conservation ($\rho + \tau \le 1$, $\varepsilon + \tau \le 1$).

### Physical simulation engine

- **Transient Gagge two-node ODE solver:** adaptive `RK45` / `Radau` / `BDF` integration of core and skin compartments with clothing dry/evaporative resistance ($I_{\text{cl}}$, $R_{\text{et}}$ / $i_m$), posture/activity pumping, shivering, vasomotor blood flow, and regulatory sweating.
- **Dynamic thermal comfort & heat-stress metrics:** time-series and exposure-window summaries of $T_{\text{sk}}(t)$, $T_{\text{cr}}(t)$, `SET*`, `TSENS`, `DISC`, and cumulative skin/core excess degree-hours.
- **Configurable environmental physics:** selectable sky longwave models (constant offset, Martin-Berdahl clear sky, Brutsaert + cloud cover), 1-D force-restore ground surface energy balance, and optional ISA high-altitude barometric pressure correction (`account_for_elevation_pressure` scaling convective transfer by $(P/P_0)^{0.55}$ and evaporative Lewis ratio by $P_0/P$ for plateau cities such as Lhasa at `3650 m`).
- **Batch Matrix & multi-run comparison:** run single scenarios (`/simulations/new`), historical/forecast weather exposures and `Multi-City` / `Multi-Season` / `Multi-Material` Batch Matrices (`/simulations/weather`), and overlay 2-6 completed trajectories side-by-side (`/simulations/compare`) with raw CSV/JSON chart exports.

### Global and comparative climate analysis

- **Resumable multi-city global batches:** representative-day or daily-stride annual/multi-month evaluations with durable per-city monthly checkpoints, worker leases, SSE live progress, heatwave event detection, MapLibre GL GeoJSON mapping, and multi-batch Spearman rank comparisons (`/global-analysis`, `/global-analysis/compare`).

### Constrained inverse optimization and robustness

- **Inverse material design (`/optimizations`):** constrained black-box optimization (Latin Hypercube Sampling + Gaussian Process Expected Improvement with Constraints `EIC` + local Nelder-Mead/Powell refinement) across broadband and selective `8-13 um` optical/thermal parameters, with optional surrogate warm-start and mandatory physics verification.
- **Design diagnostics and library promotion:** 2-D parameter response maps, one-at-a-time / Sobol sensitivity summaries, and one-click promotion (`<SaveCandidateButton>`) of optimal or screened candidates directly into the Material Library.
- **Environmental robustness studies (`/robustness`):** evaluate whether design rankings and feasibility hold across alternative weather sources and sky/ground longwave assumptions.

### Surrogate modeling, screening, and fast closed-loop workbench

- **End-to-end Web dataset builder (`/surrogate/datasets/new`):** Sobol quasi-Monte Carlo sampling over configurable material decision variables, cities, multi-year windows, and anchored residual contexts with live simulation-budget estimation.
- **Dual tabular model families (`/surrogate`):** train either **Quantile Gradient Boosted Trees (`gradient_boosting`)** or a **Bootstrap Neural Network Ensemble (`mlp_ensemble`)** with `StandardScaler` + cross-conformal uncertainty intervals.
- **Rigorous scientific validation:** grouped K-fold, `leave_one_city`, `leave_one_season`, and `leave_one_year` temporal splits; Mahalanobis context-domain gating; separate acceptance gates for `prediction`, `ranking` (within-day Spearman + top-1 regret), and `aggregate` uses; structured CSV/JSON validation report export; and automatic fallback to physics when out of domain.
- **Interactive sweep, large-grid screening, and climate atlas:** millisecond parameter sweeps (`/surrogate/sweep`), 1024-candidate multi-city coarse screenings with pessimistic lower-bound ranking and top-K physics confirmation (`/surrogate/screenings`), precomputed global Climate Atlases (`/surrogate/atlases`), and the **Home `/` Fast Material-to-Climate Closed-Loop Workbench & Canonical Case Studies Gallery**.

### Operations and benchmarks

- **Gagge reference benchmark (`/benchmarks/gagge`):** transient cross-verification against `pythermalcomfort` reference outputs with downloadable CSV/JSON comparison curves.
- **Operations dashboard (`/ops`):** inspect Celery workers, task queues, Redis/PostgreSQL health, weather cache statistics, active leases, and stuck-job recovery actions.

## 3. System Architecture

```text
Browser
  |
  v
Next.js 16 Frontend (28 routes, Plotly, MapLibre GL, 5-menu categorized NavBar)
  |
  v
FastAPI REST API (v0.4.0)
  |--> PostgreSQL 17 (materials, weather cache, simulations, batches, optimizations, surrogates)
  |--> Redis 7 (Celery broker, result backend, progress events)
  `--> Celery Workers + Celery Beat
         |-- Queues: default, global_standard, global_large, optimization, surrogate
         |-- Transient 2-node heat-transfer ODE solver + AM1.5G / Planck spectral integrators
         `--> Constrained Bayesian optimizer, robustness driver, and GBDT / MLP surrogate engine
```

Docker Compose runs PostgreSQL 17 and Redis 7. FastAPI, Celery workers, Celery Beat, and the Next.js frontend run locally (either via one-command scripts or separate terminals).

## 4. Technology Stack

- **Frontend:** Next.js 16, React 19, TypeScript, Tailwind CSS, Plotly, MapLibre GL
- **Backend:** Python 3.12, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic
- **Numerical & Physics Engine:** NumPy, SciPy, pandas, pythermalcomfort, Numba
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
│   ├── english-terminology.md
│   └── metrics.md
├── scripts/
│   ├── check-non-english-text.py
│   ├── dump_api_contract.py
│   └── run_golden_case.py
└── radiative-cooling-platform/
    ├── compose.yaml
    ├── start-all.ps1 / stop-all.ps1
    ├── start-all.sh / stop-all.sh
    ├── backend/
    │   ├── alembic/
    │   ├── app/
    │   ├── docs/
    │   │   ├── acceptance/   (reproducible stage-2 .. stage-25 reports & metrics.json)
    │   │   └── decisions/    (ADR 0001 .. ADR 0025)
    │   ├── scripts/          (stage acceptance & experiment runners)
    │   ├── tests/
    │   └── requirements.txt
    └── frontend/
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

Do not commit local `.env` files. Optional environment variables in `app/core/config.py` control multi-source weather defaults and scheduled Beat refreshes (`NASA_POWER_COMMUNITY`, `WEATHER_REFRESH_ENABLED`, `WEATHER_REFRESH_CITY_IDS`, `WEATHER_REFRESH_SOURCES`, `WEATHER_REFRESH_INTERVAL_SECONDS`).

### 7.3 Configure the frontend

Create `radiative-cooling-platform/frontend/.env.local`:

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

## 8. Installation and Running

### Option A: One-Command Startup Scripts

After creating `backend/.venv` (`python -m venv .venv && pip install -r requirements.txt`) and installing frontend packages (`npm ci`), launch the entire stack (PostgreSQL/Redis check, FastAPI, multi-queue Celery workers, Celery Beat, and Next.js):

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

#### Windows PowerShell

Terminal 1 — Backend API:

```powershell
cd radiative-cooling-platform/backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m alembic upgrade head
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Terminal 2 — Celery Worker (must bind all 5 queues):

```powershell
cd radiative-cooling-platform/backend
.\.venv\Scripts\Activate.ps1
celery -A app.worker.celery_app:celery_app worker -Q default,global_standard,global_large,optimization,surrogate --loglevel=info --pool=solo --prefetch-multiplier=1
```

Terminal 3 (optional, recommended) — Celery Beat:

```powershell
cd radiative-cooling-platform/backend
.\.venv\Scripts\Activate.ps1
celery -A app.worker.celery_app:celery_app beat --loglevel=info
```

Terminal 4 — Next.js Frontend:

```powershell
cd radiative-cooling-platform/frontend
npm ci
npm run dev
```

#### macOS, Linux, or WSL2

Terminal 1 — Backend API:

```bash
cd radiative-cooling-platform/backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m alembic upgrade head
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Terminal 2 — Celery Worker (all 5 queues) & optional Terminal 3 — Celery Beat:

```bash
cd radiative-cooling-platform/backend
source .venv/bin/activate
celery -A app.worker.celery_app:celery_app worker -Q default,global_standard,global_large,optimization,surrogate --loglevel=info --concurrency=4 --prefetch-multiplier=1
# Optional Beat terminal:
# celery -A app.worker.celery_app:celery_app beat --loglevel=info
```

Terminal 4 — Next.js Frontend:

```bash
cd radiative-cooling-platform/frontend
npm ci
npm run dev
```

Service URLs:

- Web Platform: http://localhost:3000
- API Health: http://127.0.0.1:8000/api/v1/health
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 9. Main Web Pages

The top navigation bar groups all 28 application routes into five workflow menus (**Workbench**, **Materials & Weather**, **Simulations**, **Design & ML**, and **Validation & Ops**):

- `/` — Fast Material-to-Climate Closed-Loop Workbench & Canonical Case Studies Gallery (Guangzhou, Dubai, Lhasa, Singapore)
- `/materials` & `/materials/new` — Versioned Material Library, 8 literature presets, and AM1.5G / Planck spectral derivation
- `/weather` & `/weather/compare` — Multi-source weather catalog (`open_meteo_era5`, `open_meteo_forecast`, `nasa_power`), on-demand refresh, custom sites, and cross-source comparison
- `/simulations/new` — Steady-state or custom transient thermal simulation with raw CSV/JSON export
- `/simulations/weather` — Historical/forecast weather simulation and `Multi-City` / `Multi-Season` / `Multi-Material` Batch Matrix launcher
- `/simulations` & `/simulations/compare` — Asynchronous job list and 2-6 run transient trajectory overlay comparator
- `/global-analysis`, `/global-analysis/batches`, & `/global-analysis/compare` — Multi-city climate-adaptation batch runner, MapLibre GeoJSON view, and multi-batch comparison
- `/optimizations` & `/optimizations/new` — Constrained Bayesian inverse material optimization, 2-D response maps, and sensitivity analysis
- `/robustness` & `/robustness/new` — Multi-assumption environmental and weather-source robustness studies
- `/surrogate` & `/surrogate/datasets/new` — Surrogate dataset builder, GBDT & MLP ensemble model training, and validation reports
- `/surrogate/sweep` — Interactive millisecond parameter sweep with 1-click physics confirmation
- `/surrogate/screenings` & `/surrogate/screenings/new` — Large-grid Sobol candidate screening with top-K physics verification
- `/surrogate/atlases` & `/surrogate/atlases/new` — Precomputed global surrogate Climate Atlases and physics verification batches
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

Repository checks (run from repository root):

```bash
python scripts/check-non-english-text.py
python scripts/run_golden_case.py
python scripts/dump_api_contract.py
```

Reproducible architecture decision records and empirical stage acceptance reports (including machine-readable `metrics.json` artifacts) are archived under:

- **ADRs (`0001`–`0025`):** `radiative-cooling-platform/backend/docs/decisions/` (including ADR 0023 solar spectral weighting & run comparison, ADR 0024 dynamic `SET*`/`TSENS`/`DISC` & literature presets & NWP forecast, and ADR 0025 Web dataset builder, closed-loop workbench, MLP ensemble & ISA high-altitude barometric pressure)
- **Stage Acceptance Reports (`stage-2`–`stage-25`):** `radiative-cooling-platform/backend/docs/acceptance/`

## 11. API Contract and Metrics Reference

- Machine-readable OpenAPI contract: [`api-contract.json`](api-contract.json)
- Metric definitions and physical sign conventions: [`docs/metrics.md`](docs/metrics.md)
- Detailed step-by-step terminal setup & troubleshooting guide: [`START-WEB-APPLICATION.md`](START-WEB-APPLICATION.md)

## 12. Method and Scope Boundaries

- Meteorological inputs and sky/ground longwave models represent configurable public datasets and physical approximations rather than on-site radiometer measurements.
- Missing or low-coverage weather intervals are explicitly flagged and skipped rather than silently interpolated into climate claims.
- Core platform workflows require zero proprietary human or fabric laboratory data; literature presets carry explicit citation provenance.
- Surrogate models accelerate exploration and coarse screening; scientific claims and final material recommendations are always verified by the numerical physics engine.
