from celery import Celery
from kombu import Queue

from app.core.config import settings
from app.schemas.weather_pipeline import WEATHER_BEAT_POLL_SECONDS


celery_app = Celery(
    "radiative_cooling_worker",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
    include=["app.worker.tasks", "app.worker.optimization_tasks", "app.worker.surrogate_tasks",
             "app.worker.robustness_tasks", "app.worker.atlas_tasks", "app.worker.weather_tasks"],
)

celery_app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
    task_reject_on_worker_lost=True,
    worker_prefetch_multiplier=1,
    broker_connection_retry_on_startup=True,
    result_expires=3600,
    task_queues=(
        Queue("default"), Queue("global_standard"), Queue("global_large"),
        Queue("optimization"), Queue("surrogate"),
    ),
    task_default_queue="default",
    task_routes={
        "simulation.run_weather": {"queue": "default"},
        "global_batch.run_city": {"queue": "global_standard"},
        "optimization.run": {"queue": "optimization"},
        "surrogate.*": {"queue": "surrogate"},
        "robustness.*": {"queue": "default"},
        "weather.*": {"queue": "default"},
    },
)

# One entry per reaper task. Two entries pointing at the same task run it twice.
celery_app.conf.beat_schedule = {
    "reap-expired-city-leases": {
        "task": "global_batch.reap_expired_leases",
        "schedule": settings.LEASE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
    "reap-expired-job-leases": {
        "task": "simulation.reap_expired_leases",
        "schedule": settings.LEASE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
    "reap-expired-optimization-leases": {
        "task": "optimization.reap_expired_leases",
        "schedule": settings.LEASE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
        "reap-stuck-surrogate-work": {
        "task": "surrogate.reap_stuck",
        "schedule": settings.SURROGATE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
    "advance-robustness-studies": {
        "task": "robustness.advance_all",
        "schedule": settings.LEASE_REAPER_INTERVAL_SECONDS,
        "options": {"queue": "default"},
    },
    # Stage 22 & 27 (ADR 0022, ADR 0027): polls every <=300 s and honors runtime
    # interval_seconds / enabled overrides from data/sites/weather_refresh_config.json.
    "refresh-recent-weather": {
        "task": "weather.refresh_recent",
        "schedule": min(settings.WEATHER_REFRESH_INTERVAL_SECONDS, WEATHER_BEAT_POLL_SECONDS),
        "options": {"queue": "default"},
    },
}