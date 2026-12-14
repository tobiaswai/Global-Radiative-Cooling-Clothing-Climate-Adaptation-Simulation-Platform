# Global Radiative Cooling Clothing Climate Adaptation Simulation Platform

An interactive research platform for evaluating how radiative-cooling clothing may perform across global climates. It combines weather data, human-clothing-environment heat transfer, asynchronous physical simulations, material optimization, robustness studies, and machine-learning surrogate models.

The backend API is currently versioned as `0.4.0`.

## 1. Research Purpose

Radiative-cooling materials can dissipate heat through infrared emission, but laboratory or in-field human trials across many cities and seasons are costly and difficult to scale. This project provides a virtual testbed that maps material properties and weather scenarios to thermal and climate-adaptation outcomes.

The system uses:

- publicly accessible weather data and configurable historical weather scenarios;
- a numerical human-clothing-environment heat-transfer model;
- published or literature-derived material parameters rather than privately collected physiological experiment data;
- physical simulations as the reference source for analysis and optimization;
- surrogate models to accelerate parameter sweeps and coarse screening.

Surrogate predictions support exploration; key results and final material recommendations should be confirmed by the physical engine.

## 2. Main Features

### Weather and materials

- Browse and fetch multi-source weather data (Open-Meteo ERA5 and NASA POWER) for built-in cities and custom sites.
- Manage the weather catalog, configure optional scheduled refreshes, and compare weather datasets across sources.
- Validate and inspect hourly weather timelines and weather quality.
- Create, edit, compare, and version material specifications.
- Model solar reflectance, infrared emissivity, thermal resistance, moisture resistance, and spectral properties.

### Physical simulation

- Run single-city, weather-driven or representative-scenario simulations.
- Run asynchronous jobs through Celery and Redis.
- Inspect temperature trajectories, heat stress, exposure statistics, and cooling improvement.
- Export simulation data and reports as JSON or CSV.

### Global and comparative analysis

- Launch multi-city and multi-year global analysis batches.
- Resume and inspect batch progress and checkpoints.
- Compare batches and individual simulation results.
- Produce climate-adaptation summaries and GeoJSON outputs.

### Optimization and robustness

- Search material parameters for target thermal-comfort or heat-stress constraints, including surrogate-assisted inverse design verified by the physical engine.
- Inspect optimization iterations, parameter participation, and exportable results.
- Run robustness studies across weather data sources, weather scenarios, and longwave-environment assumptions.
- Compare sensitivity and stability of conclusions.

### Surrogate and validation workflows

- Train and manage single-year, multi-year, and regime-aware surrogate models from physical-simulation samples.
- Create screening and parameter-sweep jobs.
- Build and inspect surrogate atlases.
- Review acceptance and aggregate acceptance metrics, leave-one-year temporal validity, domain coverage, ranking quality, and interval coverage.
- Run Gagge and two-node benchmark comparisons against reference implementations.

### Operations and observability

- Inspect worker, queue, cache, and system status.
- Track job leases, cancellation, provenance, and processing state.
- Requeue or recover relevant jobs through the operations API and dashboard.

## 3. System Architecture

```text
Browser
  |
  v
Next.js 16 frontend
  |
  v
FastAPI REST API
  |--> PostgreSQL 17 (persistent data)
  |--> Redis 7 (Celery broker/result backend)
  `--> Celery worker (simulation and batch tasks)
           |
           `--> Physical heat-transfer engine
                    |
                    `--> Surrogate screening, optimization, and export workflows
```

Docker Compose starts PostgreSQL and Redis. The API, worker, and frontend run locally as separate processes.

## 4. Technology Stack

- **Frontend:** Next.js 16, React 19, TypeScript, Tailwind CSS, MapLibre GL, Plotly
- **Backend:** Python 3.12, FastAPI, Pydantic, SQLAlchemy, Alembic
- **Numerical engine:** NumPy, SciPy, pandas, pythermalcomfort, Numba
- **Machine learning:** scikit-learn, joblib
- **Asynchronous jobs:** Celery, Redis
- **Database:** PostgreSQL
- **Data interchange:** JSON, CSV, Parquet, GeoJSON
- **Testing:** pytest, pytest-cov, Vitest
- **Containers:** Docker Compose

## 5. Repository Layout

```text
.
├── README.md
├── README_chinese_version.md
├── START-WEB-APPLICATION.md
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
    ├── backend/
    │   ├── app/
    │   ├── alembic/
    │   ├── tests/
    │   └── requirements.txt
    ├── frontend/
    │   └── src/app/
    └── start-all.sh / stop-all.sh
```

## 6. Requirements

- Git
- Python 3.12
- Node.js 22
- npm
- Docker Desktop
- Windows PowerShell, macOS, Linux, or WSL2

Verify the tools:

```bash
git --version
python --version
node --version
npm --version
docker --version
docker compose version
```

## 7. Local Setup

### 7.1 Start PostgreSQL and Redis

```bash
cd radiative-cooling-platform
docker compose up -d
docker compose ps
```

Expected services:

- PostgreSQL on `5432`
- Redis on `6379`

Useful health checks:

```bash
docker compose exec postgres pg_isready -U rc_user -d radiative_cooling
docker compose exec redis redis-cli ping
```

Stop the infrastructure while preserving data:

```bash
docker compose down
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

Do not commit local `.env` files or credentials.

Optional settings in `radiative-cooling-platform/backend/app/core/config.py` also configure multi-source weather and scheduled refreshes (such as `NASA_POWER_COMMUNITY`, `WEATHER_REFRESH_ENABLED`, `WEATHER_REFRESH_CITY_IDS`, `WEATHER_REFRESH_SOURCES`, and `WEATHER_REFRESH_INTERVAL_SECONDS`).

### 7.3 Configure the frontend

Create `radiative-cooling-platform/frontend/.env.local`:

```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

Restart Next.js after changing this file.

## 8. Installation and Running

### Windows PowerShell

```powershell
cd radiative-cooling-platform/backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m alembic upgrade head
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

In another terminal, start Celery:

```powershell
cd radiative-cooling-platform/backend
.\.venv\Scripts\Activate.ps1
celery -A app.worker.celery_app:celery_app worker --loglevel=info --pool=solo
```

In a third terminal, start the frontend:

```powershell
cd radiative-cooling-platform/frontend
npm ci
npm run dev
```

### macOS, Linux, or WSL2

```bash
cd radiative-cooling-platform/backend
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m alembic upgrade head
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Start Celery in a second terminal:

```bash
cd radiative-cooling-platform/backend
source .venv/bin/activate
celery -A app.worker.celery_app:celery_app worker --loglevel=info --concurrency=2
```

Start the frontend in a third terminal:

```bash
cd radiative-cooling-platform/frontend
npm ci
npm run dev
```

Open:

- Application: http://localhost:3000
- API health: http://127.0.0.1:8000/api/v1/health
- Swagger: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 9. Database and Backend Operations

Run migrations from `radiative-cooling-platform/backend`:

```bash
python -m alembic upgrade head
python -m alembic current
python -m alembic check
```

Verify a Celery worker:

```bash
celery -A app.worker.celery_app:celery_app inspect ping
```

## 10. Main Web Pages

The application redirects `/` to the new-simulation workflow.

- `/materials` - material library
- `/materials/new` - create a material
- `/weather` - weather catalog, multi-source fetching, and custom sites
- `/weather/compare` - cross-source weather comparison
- `/simulations` - simulation job list
- `/simulations/new` - create a simulation
- `/simulations/weather` - historical weather simulation
- `/global-analysis` - global analysis and batch runs
- `/optimizations` - material optimization
- `/robustness` - environmental robustness studies
- `/surrogate` - surrogate models, screenings, atlases, and sweeps
- `/benchmarks/gagge` - Gagge model benchmark
- `/ops` - operations dashboard

## 11. Testing

Backend tests:

```bash
cd radiative-cooling-platform/backend
python -m pytest
python -m pytest -m unit
python -m pytest -m integration
python -m pytest -m benchmark
python -m pytest --cov=app --cov-report=term-missing --cov-report=html
```

Frontend checks:

```bash
cd radiative-cooling-platform/frontend
npm run test
npm run lint
npm run build
```

Run the repository golden-case script from the repository root:

```bash
python scripts/run_golden_case.py
```

The backend suite covers the API, weather quality, heat transfer, exposure calculations, global batches, optimization, robustness, surrogate models, exports, workers, and benchmark behavior.

## 12. API Documentation

The FastAPI application exposes REST endpoints grouped under:

- Benchmarks
- Materials
- Simulations
- Weather
- Global analysis batches and comparisons
- Surrogate models, screenings, sweeps, and atlases
- Optimizations
- Robustness studies
- Operations

The machine-readable contract is stored at [`api-contract.json`](api-contract.json). It can be regenerated with:

```bash
python scripts/dump_api_contract.py
```

Metric definitions and display semantics are documented in [`docs/metrics.md`](docs/metrics.md).

## 13. Method and Scope Notes

- Weather values and longwave assumptions come from configured data sources and physical approximations; they are not a substitute for field measurements.
- Gaps, skipped weather days, and weather-quality limits are reported rather than silently interpolated into scientific conclusions.
- The project does not require privately collected human or material experiment data for core operation.
- The machine-learning surrogate accelerates screening and exploration. It does not replace physical conservation or heat-transfer calculations.
- Production-grade physiological or occupational-safety conclusions require independent validation and appropriate domain expertise.

## 14. Startup Guide

For detailed terminal setup, migration checks, Docker troubleshooting, and a complete Windows workflow, see [`START-WEB-APPLICATION.md`](START-WEB-APPLICATION.md).