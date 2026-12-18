# Backend – 07_misc

## Directory Structure
```text
backend/Dockerfile
backend/alembic.ini
backend/app/__init__.py
backend/app/db/__init__.py
backend/app/db/base.py
backend/app/db/session.py
backend/app/main.py
backend/app/utils/date_defaults.py
backend/experiments/y2-guangzhou-aug.json
backend/experiments/z6-dubai-2h.json
backend/experiments/z7-4cities-jul.json
backend/experiments/z8-guangzhou-aug.json
```

---

## Source Code

### File: `backend/Dockerfile`
```
# Stage 37 (ADR 0037): Production FastAPI + Celery image for the Radiative Cooling Platform
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    NUMBA_CACHE_DIR=/tmp/numba_cache \
    MPLCONFIGDIR=/tmp/matplotlib

RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        curl \
        libgomp1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt ./
RUN python -m pip install --upgrade pip \
    && python -m pip install -r requirements.txt

RUN addgroup --system rcapp \
    && adduser --system --ingroup rcapp rcapp

COPY . .

RUN mkdir -p \
        /app/data/results \
        /app/data/surrogate \
        /app/data/cache \
        /app/data/sites \
        /app/data/exports \
        /tmp/numba_cache \
        /tmp/matplotlib \
    && chown -R rcapp:rcapp /app /tmp/numba_cache /tmp/matplotlib

USER rcapp

EXPOSE 8000

CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"]

```

### File: `backend/alembic.ini`
```ini
# A generic, single database configuration.

[alembic]
# path to migration scripts.
# this is typically a path given in POSIX (e.g. forward slashes)
# format, relative to the token %(here)s which refers to the location of this
# ini file
script_location = %(here)s/alembic

# template used to generate migration file names; The default value is %%(rev)s_%%(slug)s
# Uncomment the line below if you want the files to be prepended with date and time
# see https://alembic.sqlalchemy.org/en/latest/tutorial.html#editing-the-ini-file
# for all available tokens
# file_template = %%(year)d_%%(month).2d_%%(day).2d_%%(hour).2d%%(minute).2d-%%(rev)s_%%(slug)s
# Or organize into date-based subdirectories (requires recursive_version_locations = true)
# file_template = %%(year)d/%%(month).2d/%%(day).2d_%%(hour).2d%%(minute).2d_%%(second).2d_%%(rev)s_%%(slug)s

# sys.path path, will be prepended to sys.path if present.
# defaults to the current working directory.  for multiple paths, the path separator
# is defined by "path_separator" below.
prepend_sys_path = .


# timezone to use when rendering the date within the migration file
# as well as the filename.
# If specified, requires the tzdata library which can be installed by adding
# `alembic[tz]` to the pip requirements.
# string value is passed to ZoneInfo()
# leave blank for localtime
# timezone =

# max length of characters to apply to the "slug" field
# truncate_slug_length = 40

# set to 'true' to run the environment during
# the 'revision' command, regardless of autogenerate
# revision_environment = false

# set to 'true' to allow .pyc and .pyo files without
# a source .py file to be detected as revisions in the
# versions/ directory
# sourceless = false

# version location specification; This defaults
# to <script_location>/versions.  When using multiple version
# directories, initial revisions must be specified with --version-path.
# The path separator used here should be the separator specified by "path_separator"
# below.
# version_locations = %(here)s/bar:%(here)s/bat:%(here)s/alembic/versions

# path_separator; This indicates what character is used to split lists of file
# paths, including version_locations and prepend_sys_path within configparser
# files such as alembic.ini.
# The default rendered in new alembic.ini files is "os", which uses os.pathsep
# to provide os-dependent path splitting.
#
# Note that in order to support legacy alembic.ini files, this default does NOT
# take place if path_separator is not present in alembic.ini.  If this
# option is omitted entirely, fallback logic is as follows:
#
# 1. Parsing of the version_locations option falls back to using the legacy
#    "version_path_separator" key, which if absent then falls back to the legacy
#    behavior of splitting on spaces and/or commas.
# 2. Parsing of the prepend_sys_path option falls back to the legacy
#    behavior of splitting on spaces, commas, or colons.
#
# Valid values for path_separator are:
#
# path_separator = :
# path_separator = ;
# path_separator = space
# path_separator = newline
#
# Use os.pathsep. Default configuration used for new projects.
path_separator = os

# set to 'true' to search source files recursively
# in each "version_locations" directory
# new in Alembic version 1.10
# recursive_version_locations = false

# the output encoding used when revision files
# are written from script.py.mako
# output_encoding = utf-8

# database URL.  This is consumed by the user-maintained env.py script only.
# other means of configuring database URLs may be customized within the env.py
# file.
sqlalchemy.url = driver://user:pass@localhost/dbname


[post_write_hooks]
# post_write_hooks defines scripts or Python functions that are run
# on newly generated revision scripts.  See the documentation for further
# detail and examples

# format using "black" - use the console_scripts runner, against the "black" entrypoint
# hooks = black
# black.type = console_scripts
# black.entrypoint = black
# black.options = -l 79 REVISION_SCRIPT_FILENAME

# lint with attempts to fix using "ruff" - use the module runner, against the "ruff" module
# hooks = ruff
# ruff.type = module
# ruff.module = ruff
# ruff.options = check --fix REVISION_SCRIPT_FILENAME

# Alternatively, use the exec runner to execute a binary found on your PATH
# hooks = ruff
# ruff.type = exec
# ruff.executable = ruff
# ruff.options = check --fix REVISION_SCRIPT_FILENAME

# Logging configuration.  This is also consumed by the user-maintained
# env.py script only.
[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARNING
handlers = console
qualname =

[logger_sqlalchemy]
level = WARNING
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers =
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatter_generic]
format = %(levelname)-5.5s [%(name)s] %(message)s
datefmt = %H:%M:%S

```

### File: `backend/app/__init__.py`
```python

```

### File: `backend/app/db/__init__.py`
```python

```

### File: `backend/app/db/base.py`
```python
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
```

### File: `backend/app/db/session.py`
```python
from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import (
    Session,
    sessionmaker,
)

from app.core.config import settings


engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False,
)


def get_db() -> Generator[Session, None, None]:
    with SessionLocal() as session:
        yield session
```

### File: `backend/app/main.py`
```python
"""FastAPI application entry point."""

from datetime import datetime, timezone

from fastapi import FastAPI

from app.core.auth import add_api_token_middleware
from app.core.config import get_settings
from app.core.cors import add_cors_middleware
from app.core.runtime import configure_runtime


settings = get_settings()

# Must run before any module that imports Numba (pythermalcomfort).
configure_runtime(numba_cache_dir=settings.numba_cache_dir)

from app.api.errors import register_exception_handlers  # noqa: E402
from app.api.router import api_router  # noqa: E402


app = FastAPI(
    title="Global Radiative Cooling Clothing Climate Adaptation API",
    description=(
        "Backend API for simulating and evaluating radiative cooling "
        "clothing under global climate conditions."
    ),
    version="0.5.0",
)

# Register auth middleware before CORS so CORSMiddleware runs outermost
# and attaches CORS headers even on 401 responses.
add_api_token_middleware(app)

add_cors_middleware(
    app,
    origins=settings.cors_origin_list,
    methods=settings.cors_method_list,
    headers=settings.cors_header_list,
    expose_headers=settings.cors_exposed_header_list,
    allow_credentials=settings.cors_allow_credentials,
)

register_exception_handlers(app)

app.include_router(api_router)


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "service": "radiative-cooling-api",
        "version": app.version,
        "time": datetime.now(timezone.utc).isoformat(),
    }
```

### File: `backend/app/utils/date_defaults.py`
```python
"""Dynamic application date defaults."""

from __future__ import annotations

from datetime import date, datetime


def get_previous_complete_year(
    today: date | None = None,
) -> int:
    """Return the year before the current calendar year."""
    current_date = today or date.today()
    return current_date.year - 1


def get_default_simulation_datetime(
    now: datetime | None = None,
) -> datetime:
    """Return the representative datetime in the previous year."""
    current_datetime = now or datetime.now().astimezone()

    return datetime(
        year=current_datetime.year - 1,
        month=7,
        day=15,
        hour=10,
        minute=0,
        second=0,
        microsecond=0,
        tzinfo=current_datetime.tzinfo,
    )
```

### File: `backend/experiments/y2-guangzhou-aug.json`
```json
{
  "name": "Y2 Guangzhou Aug skin DH",
  "city_id": "guangzhou",
  "year": 2023,
  "months": [8],
  "sample_days_per_month": 3,
  "objective": {"metric": "skin_excess_degree_hours", "sense": "minimize"},
  "constraints": [{"metric": "peak_core_temperature_c", "operator": "<=", "threshold": 38.0}],
  "population_multiplier": 10,
  "max_generations": 30
}

```

### File: `backend/experiments/z6-dubai-2h.json`
```json
{
  "city_id": "dubai",
  "start_time_local": "2023-07-15T10:00:00",
  "duration_minutes": 120,
  "output_interval_minutes": 5,
  "person": {
    "met": 2.8,
    "position": "standing",
    "body_mass_kg": 70.0,
    "walking_speed_m_s": 1.11,
    "body_surface_area_m2": 1.8,
    "initial_core_temperature_c": 36.8,
    "initial_skin_temperature_c": 33.7
  },
  "control_material": {
    "name": "Conventional clothing",
    "clothing_insulation_clo": 0.5,
    "solar_reflectance": 0.3,
    "solar_transmittance": 0.0,
    "infrared_emissivity": 0.9,
    "projected_solar_area_factor": 0.25
  },
  "rc_material": {
    "name": "RC candidate",
    "clothing_insulation_clo": 0.4,
    "solar_reflectance": 0.9,
    "solar_transmittance": 0.0,
    "infrared_emissivity": 0.95,
    "projected_solar_area_factor": 0.25
  }
}

```

### File: `backend/experiments/z7-4cities-jul.json`
```json
{
  "name": "Z7 4-city July 2023 source comparison",
  "city_ids": ["guangzhou", "dubai", "lhasa", "singapore"],
  "year": 2023,
  "start_month": 7,
  "end_month": 7,
  "analysis_resolution": "representative",
  "sample_days_per_month": 3,
  "local_start_hour": 12,
  "duration_minutes": 120,
  "output_interval_minutes": 5,
  "skin_threshold_c": 35.0,
  "core_threshold_c": 38.0,
  "person": {
    "met": 2.8,
    "position": "standing",
    "body_mass_kg": 70.0,
    "walking_speed_m_s": 1.11,
    "body_surface_area_m2": 1.8,
    "initial_core_temperature_c": 36.8,
    "initial_skin_temperature_c": 33.7
  },
  "control_material": {
    "name": "Conventional clothing",
    "clothing_insulation_clo": 0.5,
    "solar_reflectance": 0.3,
    "solar_transmittance": 0.0,
    "infrared_emissivity": 0.9,
    "projected_solar_area_factor": 0.25
  },
  "rc_material": {
    "name": "RC candidate",
    "clothing_insulation_clo": 0.4,
    "solar_reflectance": 0.9,
    "solar_transmittance": 0.0,
    "infrared_emissivity": 0.95,
    "projected_solar_area_factor": 0.25
  }
}

```

### File: `backend/experiments/z8-guangzhou-aug.json`
```json
{
  "name": "Z8 Guangzhou Aug skin DH",
  "city_id": "guangzhou",
  "year": 2023,
  "months": [8],
  "sample_days_per_month": 3,
  "local_start_hour": 12,
  "duration_minutes": 120,
  "output_interval_minutes": 5,
  "skin_threshold_c": 35.0,
  "core_threshold_c": 38.0,
  "person": {
    "met": 2.8,
    "position": "standing",
    "body_mass_kg": 70.0,
    "walking_speed_m_s": 1.11,
    "body_surface_area_m2": 1.8,
    "initial_core_temperature_c": 36.8,
    "initial_skin_temperature_c": 33.7
  },
  "control_material": {
    "name": "Conventional clothing",
    "clothing_insulation_clo": 0.5,
    "solar_reflectance": 0.3,
    "solar_transmittance": 0.0,
    "infrared_emissivity": 0.9,
    "projected_solar_area_factor": 0.25
  },
  "base_material": {
    "name": "RC candidate",
    "clothing_insulation_clo": 0.4,
    "solar_reflectance": 0.9,
    "solar_transmittance": 0.0,
    "infrared_emissivity": 0.95,
    "projected_solar_area_factor": 0.25
  },
  "variables": [
    {"name": "solar_reflectance", "lower": 0.3, "upper": 0.98},
    {"name": "infrared_emissivity", "lower": 0.5, "upper": 0.99}
  ],
  "objective": {"metric": "skin_excess_degree_hours", "sense": "minimize"},
  "constraints": [{"metric": "peak_core_temperature_c", "operator": "<=", "threshold": 38.0}],
  "population_multiplier": 8,
  "max_generations": 20
}

```

