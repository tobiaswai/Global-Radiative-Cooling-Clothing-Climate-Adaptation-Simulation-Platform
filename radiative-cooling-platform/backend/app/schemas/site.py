"""User-registered sites (Stage 22, ADR 0022)."""

from __future__ import annotations

from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from pydantic import BaseModel, ConfigDict, Field, field_validator

SITE_ID_PATTERN = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
CLIMATE_TYPE_PATTERN = r"^[a-z0-9_]{1,40}$"


class CustomSiteCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(min_length=2, max_length=40, pattern=SITE_ID_PATTERN,
                    description="Lower-case slug, e.g. kuwait-city; immutable")
    name: str = Field(min_length=1, max_length=80)
    country: str = Field(min_length=1, max_length=80)
    latitude: float = Field(ge=-90.0, le=90.0)
    longitude: float = Field(ge=-180.0, le=180.0)
    elevation_m: float = Field(ge=-430.0, le=8850.0,
                               description="Site elevation; Open-Meteo uses it for downscaling")
    timezone: str = Field(min_length=1, max_length=64, description="IANA time zone, e.g. Asia/Kuwait")
    climate_type: str = Field(default="unspecified", pattern=CLIMATE_TYPE_PATTERN)
    note: str | None = Field(default=None, max_length=500)

    @field_validator("id", mode="before")
    @classmethod
    def _normalise_id(cls, value: object) -> object:
        return value.strip().lower() if isinstance(value, str) else value

    @field_validator("timezone")
    @classmethod
    def _valid_timezone(cls, value: str) -> str:
        try:
            ZoneInfo(value)
        except (ZoneInfoNotFoundError, ValueError) as error:
            raise ValueError(f"unknown IANA time zone '{value}'") from error
        return value


class CustomSite(CustomSiteCreate):
    model_config = ConfigDict(extra="ignore")

    created_at: datetime
    archived_at: datetime | None = None


class CustomSiteResponse(CustomSite):
    warnings: list[str] = Field(default_factory=list)


class CustomSiteList(BaseModel):
    sites: list[CustomSite]
