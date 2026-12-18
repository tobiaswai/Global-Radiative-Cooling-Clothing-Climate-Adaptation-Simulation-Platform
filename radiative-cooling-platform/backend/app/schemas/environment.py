"""Explicit rules for deriving boundary conditions that ERA5 does not provide
(Stage 2; Stage 5 ground albedo; Stage 11 physical sky and ground, ADR 0008).

Defaults reproduce the Stage 1 estimates exactly.

``mean_radiant_temperature`` in EnvironmentInput is used by the model only as
the longwave temperature of the NON-SKY part of the view. The legacy rule
``air_plus_solar_linear`` raises it with GHI although body shortwave is
computed explicitly since Stage 5, i.e. it counts the sun twice (ADR 0008).
"""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_serializer


MeanRadiantTemperatureMethod = Literal[
    "air_plus_solar_linear",   # legacy: T_air + min(cap, gain * GHI)
    "equal_to_air",            # shaded / indoor-like
    "ground_energy_balance",   # Stage 11: steady ground surface balance
]

SkyTemperatureMethod = Literal[
    "humidity_offset",       # T_sky = T_air - (base + range * (1 - RH))
    "fixed_offset",          # T_sky = T_air - fixed_offset
    "swinbank",              # T_sky[K] = 0.0552 * T_air[K]^1.5 (clear sky)
    "brutsaert_cloud",       # Stage 11: Brutsaert + cloud fraction
    "reanalysis_longwave",   # Stage 26: T_sky[K] = (L_down / sigma)^0.25 from reanalysis LW
]

RadiationTimeConvention = Literal[
    "instantaneous_linear",
    "preceding_hour_mean_step",
]

# Stage 34 (ADR 0034): steady algebraic ground balance vs Deardorff (1978) diurnal force-restore thermal inertia.
GroundModel = Literal["steady", "force_restore"]

# Stage 22 & 24 (ADR 0022, ADR 0024): public weather data source of the hourly boundary conditions.
WeatherSourceId = Literal["open_meteo_era5", "nasa_power", "open_meteo_forecast"]
DEFAULT_WEATHER_SOURCE: WeatherSourceId = "open_meteo_era5"
WEATHER_SOURCE_IDS: tuple[str, ...] = ("open_meteo_era5", "nasa_power", "open_meteo_forecast")
_SOURCE_LABEL = {
    "open_meteo_era5": "ERA5",
    "nasa_power": "NASA POWER",
    "open_meteo_forecast": "Open-Meteo Forecast NWP",
}
_SOURCE_SENTENCE = {
    "open_meteo_era5": (
        "Air temperature, relative humidity, 10 m wind speed and GHI are "
        "taken from ERA5 via Open-Meteo."
    ),
    "nasa_power": (
        "Air temperature, relative humidity, 10 m wind speed and GHI are "
        "taken from the NASA POWER hourly API (MERRA-2 meteorology, CERES radiation)."
    ),
    "open_meteo_forecast": (
        "Air temperature, relative humidity, 10 m wind speed and GHI are "
        "taken from the near-real-time Open-Meteo Forecast & Recent-Past NWP API."
    ),
}

_STAGE1 = {"source_type": "assumed", "reference": "Stage 1 prototype"}


class EnvironmentAssumptions(BaseModel):
    model_config = ConfigDict(extra="forbid")

    mean_radiant_temperature_method: MeanRadiantTemperatureMethod = Field(
        default="ground_energy_balance",
        json_schema_extra={"source_type": "assumed", "reference": "ADR 0008, ADR 0009"},
    )
    solar_mrt_gain_k_per_w_m2: float = Field(
        default=0.012, ge=0.0, le=0.05,
        description="MRT rise per W/m^2 of GHI (air_plus_solar_linear only)",
        json_schema_extra=_STAGE1,
    )
    solar_mrt_gain_cap_k: float = Field(
        default=15.0, ge=0.0, le=40.0,
        description="Upper bound of the solar MRT rise",
        json_schema_extra=_STAGE1,
    )

    sky_temperature_method: SkyTemperatureMethod = Field(
        default="brutsaert_cloud",
        json_schema_extra={"source_type": "assumed", "reference": "ADR 0008, ADR 0009"},
    )
    sky_offset_base_k: float = Field(
        default=5.0, ge=0.0, le=40.0,
        description="humidity_offset: depression at 100 % RH", json_schema_extra=_STAGE1,
    )
    sky_offset_humidity_range_k: float = Field(
        default=10.0, ge=0.0, le=40.0,
        description="humidity_offset: additional depression at 0 % RH", json_schema_extra=_STAGE1,
    )
    fixed_sky_offset_k: float = Field(
        default=15.0, ge=0.0, le=50.0,
        description="fixed_offset: T_air - T_sky", json_schema_extra=_STAGE1,
    )

    sky_view_factor: float = Field(
        default=0.5, ge=0.0, le=1.0,
        description="Fraction of the body's radiative view occupied by sky",
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Standing person on an open, unobstructed site",
        },
    )

    wind_speed_scaling_factor: float = Field(
        default=1.0, gt=0.0, le=1.5,
        description=(
            "Multiplier from ERA5 10 m wind to body-height wind. 1.0 keeps "
            "Stage 1 behaviour; ~0.67 approximates 1.1 m height via a "
            "logarithmic profile over open terrain."
        ),
        json_schema_extra=_STAGE1,
    )

    ground_albedo: float = Field(
        default=0.2, ge=0.0, le=1.0,
        description="Shortwave reflectance of the ground surface",
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Typical dry soil / urban pavement (0.15-0.25)",
        },
    )

    radiation_time_convention: RadiationTimeConvention = Field(
        default="instantaneous_linear",
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Open-Meteo hourly parameter definition (preceding hour mean)",
        },
    )

    # Stage 11 (ADR 0008), ground_energy_balance only.
    ground_emissivity: float = Field(
        default=0.95, ge=0.8, le=1.0,
        description="Longwave emissivity of the ground surface",
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Typical soil, asphalt and concrete (0.92-0.97)",
        },
    )
    ground_soil_conductance_w_m2k: float = Field(
        default=15.0, ge=2.0, le=200.0,
        description=(
            "Effective conductance between the ground surface and the ERA5 "
            "0-7 cm soil layer (k/d)"
        ),
        json_schema_extra={
            "source_type": "assumed",
            "reference": "Order of magnitude for dry soil to pavement; not measured",
        },
    )

    # Stage 12 (ADR 0010). Used only by garments with a ground-facing emissivity.
    zone_view_separation: float = Field(
        default=0.5, ge=0.0, le=1.0,
        description=(
            "How strongly the sky-facing and ground-facing garment zones see different "
            "hemispheres: 0 = both see the body-average mix, 1 = perfect partition"
        ),
        json_schema_extra={
            "source_type": "assumed",
            "reference": "ADR 0010; idealised two-zone garment, not measured",
        },
    )

    # Stage 22 (ADR 0022). Omitted from serialisation when it equals the default, so
    # surrogate context hashes, parameter fingerprints and stored request hashes of
    # every ERA5 request stay byte-identical to Stage 21.
    weather_source: WeatherSourceId = Field(
        default=DEFAULT_WEATHER_SOURCE,
        description="Public weather data source of the hourly boundary conditions",
        json_schema_extra={"source_type": "assumed", "reference": "ADR 0022"},
    )

    # Stage 25 (ADR 0025). Optional hypobaric / high-altitude barometric correction
    # derived from city elevation via the ISA troposphere formula. Omitted when False
    # so default context hashes and parameter fingerprints remain byte-identical.
    account_for_elevation_pressure: bool = Field(
        default=False,
        description=(
            "Derive barometric pressure P(z) from site elevation and scale convective "
            "and evaporative heat transfer for high-altitude cities (Nishi & Gagge 1977)"
        ),
        json_schema_extra={"source_type": "literature", "reference": "Nishi & Gagge 1977; ADR 0025"},
    )

    # Stage 28 (ADR 0028). Opt-in dynamic solar-altitude projected area factor f_p(beta)
    # and ISO 9920 walking/wind clothing pumping reduction. Omitted when False so default
    # request hashes, parameter fingerprints, and stored surrogate hashes stay byte-identical.
    account_for_solar_altitude: bool = Field(
        default=False,
        description=(
            "Derive instantaneous solar altitude from site latitude, longitude and time to "
            "evaluate posture-dependent ASHRAE 55 Table C-1 projected area factor f_p(beta)"
        ),
        json_schema_extra={"source_type": "literature", "reference": "ASHRAE 55-2020 Appendix C; ADR 0028"},
    )
    account_for_clothing_pumping: bool = Field(
        default=False,
        description=(
            "Apply ISO 9920:2007 dynamic walking and wind pumping reduction to intrinsic "
            "clothing thermal insulation (I_cl) and evaporative resistance (Re,cl)"
        ),
        json_schema_extra={"source_type": "literature", "reference": "ISO 9920:2007 Annex C; ADR 0028"},
    )
    # Stage 34 (ADR 0034): optional diurnal force-restore ground thermal inertia and 2-D urban street-canyon H/W geometry.
    # Both are omitted when equal to their defaults ("steady" / None) so default hashes and trajectories stay byte-identical.
    ground_model: GroundModel = Field(
        default="steady",
        description=(
            "Ground surface temperature formulation when mean_radiant_temperature_method='ground_energy_balance': "
            "'steady' solves instantaneous flux equilibrium; 'force_restore' integrates Deardorff (1978) diurnal thermal inertia"
        ),
        json_schema_extra={"source_type": "literature", "reference": "Deardorff 1978; ADR 0034"},
    )
    urban_canyon_aspect_ratio: float | None = Field(
        default=None,
        ge=0.2,
        le=3.0,
        description=(
            "Optional symmetric street-canyon height-to-width ratio H/W (0.2-3.0, Oke 1987): "
            "reduces sky view factor, attenuates direct solar beam by canyon wall shading, and mixes wall radiant emission"
        ),
        json_schema_extra={"source_type": "literature", "reference": "Oke 1987; Masson 2000; ADR 0034"},
    )
    # Stage 36 (ADR 0036): optional short-gap linear interpolation threshold (0..3 missing hourly steps).
    # Omitted when 0 so default schema dumps, parameter fingerprints, and stored context hashes stay byte-identical.
    weather_gap_fill_hours: int = Field(
        default=0,
        ge=0,
        le=3,
        description=(
            "Maximum interior missing hourly steps (0-3) linearly interpolated before exposure-window validation; "
            "0 preserves strict no-interpolation gap rejection"
        ),
        json_schema_extra={"source_type": "assumed", "reference": "ADR 0036"},
    )

    @model_serializer(mode="wrap")
    def _omit_default_optional_assumptions(self, handler):
        data = handler(self)
        if isinstance(data, dict):
            if data.get("weather_source") == DEFAULT_WEATHER_SOURCE:
                data.pop("weather_source", None)
            if data.get("account_for_elevation_pressure") is False:
                data.pop("account_for_elevation_pressure", None)
            if data.get("account_for_solar_altitude") is False:
                data.pop("account_for_solar_altitude", None)
            if data.get("account_for_clothing_pumping") is False:
                data.pop("account_for_clothing_pumping", None)
            if data.get("ground_model") == "steady":
                data.pop("ground_model", None)
            if data.get("urban_canyon_aspect_ratio") is None:
                data.pop("urban_canyon_aspect_ratio", None)
            if data.get("weather_gap_fill_hours") == 0:
                data.pop("weather_gap_fill_hours", None)
        return data

    def describe(self) -> list[str]:
        """Human-readable summary written into ``environment_model_note``."""
        if self.mean_radiant_temperature_method == "air_plus_solar_linear":
            mrt = (
                f"T_mrt = T_air + min({self.solar_mrt_gain_cap_k} K, "
                f"{self.solar_mrt_gain_k_per_w_m2} K/(W/m^2) * GHI)"
            )
        elif self.mean_radiant_temperature_method == "ground_energy_balance":
            mrt = (
                "Non-sky surroundings = ground surface temperature from "
                "(1 - rho_g) GHI + eps_g sigma T_sky^4 = eps_g sigma T_g^4 "
                "+ h_g (T_g - T_air) + K (T_g - T_soil,0-7cm), "
                f"eps_g = {self.ground_emissivity}, "
                f"K = {self.ground_soil_conductance_w_m2k} W/(m^2 K)"
            )
        else:
            mrt = "T_mrt = T_air"

        if self.sky_temperature_method == "humidity_offset":
            sky = (
                f"T_sky = T_air - ({self.sky_offset_base_k} K + "
                f"{self.sky_offset_humidity_range_k} K * (1 - RH))"
            )
        elif self.sky_temperature_method == "fixed_offset":
            sky = f"T_sky = T_air - {self.fixed_sky_offset_k} K"
        elif self.sky_temperature_method == "brutsaert_cloud":
            sky = (
                "T_sky = eps_sky^0.25 T_air, eps_sky = c + (1 - c) * 1.24 "
                f"(e_a/T_air)^(1/7), c = {_SOURCE_LABEL[self.weather_source]} total cloud cover "
                "(Brutsaert 1975; Crawford & Duchon 1999 form)"
            )
        elif self.sky_temperature_method == "reanalysis_longwave":
            sky = (
                f"T_sky[K] = (L_down / sigma)^0.25 from {_SOURCE_LABEL[self.weather_source]} "
                "all-sky downwelling longwave irradiance (ADR 0026)"
            )
        else:
            sky = "T_sky[K] = 0.0552 * T_air[K]^1.5 (Swinbank 1963, clear sky)"

        if self.radiation_time_convention == "preceding_hour_mean_step":
            radiation = (
                "GHI/DNI/DHI are treated as preceding-hour means held constant "
                "over (t-1h, t] (energy-conserving)."
            )
        else:
            radiation = (
                "GHI/DNI/DHI hourly means are treated as instantaneous values at "
                "the stamped hour and interpolated linearly (approximation; "
                "shifts the solar profile by up to 30 min)."
            )

        label = _SOURCE_LABEL[self.weather_source]
        notes = [
            _SOURCE_SENTENCE[self.weather_source],
            mrt,
            sky,
            f"Sky view factor = {self.sky_view_factor}",
            f"Body-height wind = {self.wind_speed_scaling_factor} * {label} 10 m wind",
            "Direct normal and diffuse horizontal irradiance are taken from "
            f"{label}; the body-incident shortwave follows ASHRAE 55 Appendix C "
            "geometry (ADR 0006).",
            f"Ground albedo = {self.ground_albedo}",
            radiation,
            f"Zone view separation = {self.zone_view_separation} "
            "(two-zone garments only, ADR 0010)",
        ]
        if (self.weather_source == "nasa_power"
                and self.mean_radiant_temperature_method == "ground_energy_balance"):
            notes.append(
                "NASA POWER has no 0-7 cm soil layer: T_soil is the POWER earth skin "
                "temperature (TS), a proxy recorded in the weather source substitutions (ADR 0022)."
            )
        if (self.weather_source == "open_meteo_forecast"
                and self.mean_radiant_temperature_method == "ground_energy_balance"):
            notes.append(
                "Open-Meteo Forecast provides 0 cm surface soil temperature (soil_temperature_0cm) "
                "in place of ERA5 0-7 cm soil temperature, recorded in source substitutions (ADR 0024)."
            )
        if self.account_for_elevation_pressure:
            notes.append(
                "Elevation barometric pressure correction enabled: P(z) from the ISA troposphere "
                "formula scales convective heat transfer by (P/P0)^0.55 and evaporative mass "
                "transfer via LR(P) = LR0 * (P0/P) (Nishi & Gagge 1977, ADR 0025)."
            )
        if self.account_for_solar_altitude:
            notes.append(
                "Dynamic solar-altitude geometry enabled: direct-beam projected area factor f_p(beta) "
                "follows ASHRAE Standard 55-2020 Table C-1 from instantaneous site solar elevation (ADR 0028)."
            )
        if self.account_for_clothing_pumping:
            notes.append(
                "Clothing pumping enabled: walking speed and relative air motion dynamically reduce "
                "effective dry thermal insulation and evaporative resistance per ISO 9920:2007 (ADR 0028)."
            )
        if (
            self.ground_model == "force_restore"
            and self.mean_radiant_temperature_method == "ground_energy_balance"
        ):
            notes.append(
                "Force-restore ground thermal inertia enabled: dT_g/dt integrates net ground radiative-convective "
                "flux with diurnal restore rate omega = 2*pi/86400 s^-1 and pavement/soil thermal inertia "
                "P_g = 1500 J/(m^2 K s^0.5) (Deardorff 1978, ADR 0034)."
            )
        if self.urban_canyon_aspect_ratio is not None:
            notes.append(
                f"Urban street-canyon geometry enabled (H/W = {self.urban_canyon_aspect_ratio:g}): "
                "sky view factor scales by sqrt(1 + (H/W)^2) - H/W, direct solar beam is shaded by canyon walls, "
                "and non-sky longwave surroundings mix street floor and canyon wall temperatures (Oke 1987, ADR 0034)."
            )
        if self.weather_gap_fill_hours > 0:
            notes.append(
                f"Short-gap weather interpolation enabled: interior missing gaps up to {self.weather_gap_fill_hours} "
                "hourly step(s) are linearly interpolated and audited in quality notes (ADR 0036)."
            )
        return notes

EnvironmentPresetName = Literal["open_ground_physical", "legacy_stage1"]

# Overrides on top of the schema defaults. open_ground_physical IS the default.
ENVIRONMENT_PRESETS: dict[str, dict[str, object]] = {
    "open_ground_physical": {},
    "legacy_stage1": {
        "mean_radiant_temperature_method": "air_plus_solar_linear",
        "sky_temperature_method": "humidity_offset",
    },
}

LEGACY_PRESET: EnvironmentPresetName = "legacy_stage1"


def preset_assumptions(name: str) -> EnvironmentAssumptions:
    try:
        overrides = ENVIRONMENT_PRESETS[name]
    except KeyError as error:
        raise ValueError(
            f"Unknown environment preset '{name}'. Known: {sorted(ENVIRONMENT_PRESETS)}"
        ) from error
    return EnvironmentAssumptions(**overrides)