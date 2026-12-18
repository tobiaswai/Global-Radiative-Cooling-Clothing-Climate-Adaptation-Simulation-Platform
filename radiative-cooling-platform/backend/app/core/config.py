"""Application settings."""

from functools import lru_cache
from pathlib import Path
from pydantic import Field


from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


BACKEND_DIRECTORY = Path(__file__).resolve().parents[2]


def split_csv_setting(value: str) -> list[str]:
    """Split a comma-separated application setting."""
    return [
        item.strip()
        for item in value.split(",")
        if item.strip()
    ]


class Settings(BaseSettings):
    app_name: str = "Radiative Cooling Simulation API"
    app_env: str = "development"

    database_url: str = (
        "postgresql+psycopg://"
        "rc_user:rc_password@localhost:5432/"
        "radiative_cooling"
    )

    celery_broker_url: str = "redis://localhost:6379/0"
    celery_result_backend: str = "redis://localhost:6379/1"

    frontend_origin: str = "http://localhost:3000"

    result_directory: Path = (
        BACKEND_DIRECTORY / "data" / "results"
    )

    # Leave this empty to use the operating system temporary directory.
    numba_cache_dir: str | None = Field(
        default=None,
        validation_alias="NUMBA_CACHE_DIR",
    )

    # Stage 37 (ADR 0037): Optional single shared API access token.
    # Leave unset/empty in local development to keep authentication disabled.
    api_access_token: str | None = Field(
        default=None,
        validation_alias="API_ACCESS_TOKEN",
    )

    cors_origins: str = "http://localhost:3000"
    cors_methods: str = (
        "GET,POST,PUT,PATCH,DELETE,OPTIONS"
    )
    cors_headers: str = (
        "Accept,Authorization,Content-Type,Origin,"
        "X-Requested-With,Last-Event-ID,X-API-Token"
    )
    cors_expose_headers: str = "Content-Disposition"
    cors_allow_credentials: bool = True

    model_config = SettingsConfigDict(
        env_file=BACKEND_DIRECTORY / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    
    weather_lock_redis_url: str = (
        "redis://localhost:6379/2"
    )

    weather_lock_timeout_seconds: int = 180
    weather_lock_blocking_timeout_seconds: int = 190

    @property
    def cors_origin_list(self) -> list[str]:
        return split_csv_setting(self.cors_origins)

    @property
    def cors_method_list(self) -> list[str]:
        return [
            method.upper()
            for method in split_csv_setting(
                self.cors_methods
            )
        ]

    @property
    def cors_header_list(self) -> list[str]:
        headers = split_csv_setting(self.cors_headers)
        existing_lower = {item.lower() for item in headers}
        for auth_header in ("Authorization", "X-API-Token"):
            if auth_header.lower() not in existing_lower:
                headers.append(auth_header)
        return headers

    @property
    def cors_exposed_header_list(self) -> list[str]:
        return split_csv_setting(
            self.cors_expose_headers
        )

    @property
    def auth_enabled(self) -> bool:
        return bool(self.api_access_token and self.api_access_token.strip())
    
    # Stage 7 reliability
    CITY_LEASE_TTL_SECONDS: int = 180        # lease validity window
    CITY_HEARTBEAT_SECONDS: int = 30         # heartbeat interval; must be << TTL
    CITY_MAX_RETRIES: int = 3                # retry_count ceiling
    LEASE_REAPER_INTERVAL_SECONDS: int = 60  # beat reaper period
    CHECKPOINT_EVERY_MONTHS: int = 1         # one checkpoint per month
    # Stage 13 surrogate datasets and model artifacts
    surrogate_directory: Path = BACKEND_DIRECTORY / "data" / "surrogate"
    # Stage 14: recovery of surrogate work whose worker died
    SURROGATE_CHUNK_TIMEOUT_SECONDS: int = 3 * 3600
    SURROGATE_CHUNK_MAX_ATTEMPTS: int = 4
    SURROGATE_TRAINING_TIMEOUT_SECONDS: int = 6 * 3600
    SURROGATE_REAPER_INTERVAL_SECONDS: int = 600
    # Stage 17: a study stuck in "finalizing" longer than this is retried by the beat task
    ROBUSTNESS_FINALIZE_TIMEOUT_SECONDS: int = 1800
    # Stage 22 (ADR 0022): multi-source weather, custom sites, catalog and refresh
    NASA_POWER_LATENCY_DAYS: int = 7
    NASA_POWER_COMMUNITY: str = "RE"
    custom_sites_path: Path = BACKEND_DIRECTORY / "data" / "sites" / "custom_sites.json"
    WEATHER_REFRESH_ENABLED: bool = False
    WEATHER_REFRESH_CITY_IDS: str = ""
    WEATHER_REFRESH_SOURCES: str = "open_meteo_era5"
    WEATHER_REFRESH_INTERVAL_SECONDS: int = 86400
    WEATHER_PREFETCH_MAX_ITEMS: int = 240

    @property
    def weather_refresh_city_list(self) -> list[str]:
        return [c.lower() for c in split_csv_setting(self.WEATHER_REFRESH_CITY_IDS)]

    @property
    def weather_refresh_source_list(self) -> list[str]:
        return split_csv_setting(self.WEATHER_REFRESH_SOURCES)

@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return the cached application settings."""
    application_settings = Settings()
    application_settings.surrogate_directory.mkdir(parents=True, exist_ok=True)
    application_settings.result_directory.mkdir(
        parents=True,
        exist_ok=True,
    )

    return application_settings


# Keep this alias for modules that still import `settings` directly.
settings = get_settings()