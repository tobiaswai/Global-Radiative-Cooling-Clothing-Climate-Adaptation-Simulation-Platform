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
