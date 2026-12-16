"""Cross-source weather comparison schemas (Stage 22, ADR 0022)."""

from __future__ import annotations

from datetime import date

from pydantic import BaseModel, Field, model_validator

from app.schemas.environment import EnvironmentAssumptions, WeatherSourceId
from app.schemas.weather import CityResponse

# Stage 28 (ADR 0028): raised from 62 to 366 days so full-year (8,760-hour) seasonal
# cross-source meteorology and sky-longwave checks run directly on /weather/compare.
MAX_COMPARISON_DAYS = 366


class WeatherComparisonCreate(BaseModel):
    city_id: str = Field(min_length=1, max_length=40)
    start_date: date
    end_date: date
    sources: list[WeatherSourceId] = Field(
        default_factory=lambda: ["open_meteo_era5", "nasa_power"], min_length=2, max_length=2,
    )
    # Supplies the offsets of the sky-temperature rules evaluated by the longwave diagnostic.
    environment_assumptions: EnvironmentAssumptions = Field(default_factory=EnvironmentAssumptions)

    @model_validator(mode="after")
    def _check(self) -> "WeatherComparisonCreate":
        if self.end_date < self.start_date:
            raise ValueError("end_date must not be before start_date")
        if (self.end_date - self.start_date).days + 1 > MAX_COMPARISON_DAYS:
            raise ValueError(f"a comparison covers at most {MAX_COMPARISON_DAYS} days")
        if len(set(self.sources)) != 2:
            raise ValueError("sources must be two different weather sources")
        return self


class VariableAgreement(BaseModel):
    variable: str
    unit: str
    n: int
    mean_a: float | None = None
    mean_b: float | None = None
    bias_b_minus_a: float | None = None
    mae: float | None = None
    rmse: float | None = None
    pearson_r: float | None = None
    note: str | None = None


class LagCorrelation(BaseModel):
    lag_hours: int
    n: int
    pearson_r: float | None = None


class SkyLongwaveCheck(BaseModel):
    source: str
    sky_method: str
    n: int
    mean_model_w_m2: float | None = None
    mean_reference_w_m2: float | None = None
    bias_w_m2: float | None = None
    rmse_w_m2: float | None = None
    pearson_r: float | None = None


class WeatherComparisonResponse(BaseModel):
    city: CityResponse
    start_date: date
    end_date: date
    sources: list[str]
    aligned_hours: int
    variables: list[VariableAgreement]
    ghi_lag: list[LagCorrelation]
    ghi_best_lag_hours: int | None = None
    reference_longwave_source: str | None = None
    sky_longwave: list[SkyLongwaveCheck] = Field(default_factory=list)
    payload_sha256: dict[str, str | None] = Field(default_factory=dict)
    substitutions: dict[str, list[str]] = Field(default_factory=dict)
    warnings: list[str] = Field(default_factory=list)
