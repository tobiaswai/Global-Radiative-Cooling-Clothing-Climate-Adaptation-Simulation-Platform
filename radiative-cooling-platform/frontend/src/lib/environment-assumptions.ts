import type { EnvironmentAssumptions, GroundModel } from "@/types/simulation";

/**
 * Mirrors the backend defaults (ADR 0009): open-ground physical environment.
 * Deliberately without `weather_source` or `account_for_elevation_pressure`: the
 * backend omits both default values from its schema dump and `test_frontend_mirrors.py`
 * compares these keys with it.
 */
export const DEFAULT_ENVIRONMENT_ASSUMPTIONS: EnvironmentAssumptions = {
  mean_radiant_temperature_method: "ground_energy_balance",
  solar_mrt_gain_k_per_w_m2: 0.012,
  solar_mrt_gain_cap_k: 15,
  sky_temperature_method: "brutsaert_cloud",
  sky_offset_base_k: 5,
  sky_offset_humidity_range_k: 10,
  fixed_sky_offset_k: 15,
  sky_view_factor: 0.5,
  wind_speed_scaling_factor: 1,
  ground_albedo: 0.2,
  radiation_time_convention: "instantaneous_linear",
  ground_emissivity: 0.95,
  ground_soil_conductance_w_m2k: 15,
  zone_view_separation: 0.5,
};

export type EnvironmentPresetName = "open_ground_physical" | "legacy_stage1";

/** Mirrors ENVIRONMENT_PRESETS in app/schemas/environment.py. */
export const ENVIRONMENT_PRESETS: Record<
  EnvironmentPresetName,
  { label: string; overrides: Partial<EnvironmentAssumptions> }
> = {
  open_ground_physical: { label: "Open ground, physical sky and ground (default)", overrides: {} },
  legacy_stage1: {
    label: "Legacy Stage 1 proxies (reproduces stored results)",
    overrides: {
      mean_radiant_temperature_method: "air_plus_solar_linear",
      sky_temperature_method: "humidity_offset",
    },
  },
};

export function presetAssumptions(name: EnvironmentPresetName): EnvironmentAssumptions {
  return { ...DEFAULT_ENVIRONMENT_ASSUMPTIONS, ...ENVIRONMENT_PRESETS[name].overrides };
}

/**
 * Toggle Stage 25 ISA elevation barometric pressure correction while omitting
 * the key when disabled so default payloads remain byte-identical.
 */
export function withElevationPressure(
  current: EnvironmentAssumptions,
  enabled: boolean,
): EnvironmentAssumptions {
  if (enabled) {
    return { ...current, account_for_elevation_pressure: true };
  }
  const rest = { ...current };
  delete rest.account_for_elevation_pressure;
  return rest;
}

/**
 * Toggle Stage 28 ASHRAE 55 Table C-1 solar-altitude projected area f_p(beta) while
 * omitting the key when disabled so default payloads remain byte-identical.
 */
export function withSolarAltitude(
  current: EnvironmentAssumptions,
  enabled: boolean,
): EnvironmentAssumptions {
  if (enabled) {
    return { ...current, account_for_solar_altitude: true };
  }
  const rest = { ...current };
  delete rest.account_for_solar_altitude;
  return rest;
}

/**
 * Toggle Stage 28 ISO 9920 dynamic clothing pumping while omitting the key when disabled.
 */
export function withClothingPumping(
  current: EnvironmentAssumptions,
  enabled: boolean,
): EnvironmentAssumptions {
  if (enabled) {
    return { ...current, account_for_clothing_pumping: true };
  }
  const rest = { ...current };
  delete rest.account_for_clothing_pumping;
  return rest;
}

/**
 * Toggle Stage 34 Deardorff force-restore ground thermal inertia while omitting
 * `ground_model` when equal to the default `"steady"`.
 */
export function withGroundModel(
  current: EnvironmentAssumptions,
  model: GroundModel,
): EnvironmentAssumptions {
  if (model === "force_restore") {
    return { ...current, ground_model: "force_restore" };
  }
  const rest = { ...current };
  delete rest.ground_model;
  return rest;
}

/**
 * Set optional Stage 34 urban street-canyon H/W aspect ratio while omitting the key when null.
 */
export function withUrbanCanyonAspectRatio(
  current: EnvironmentAssumptions,
  aspectRatio: number | null | undefined,
): EnvironmentAssumptions {
  if (typeof aspectRatio === "number" && Number.isFinite(aspectRatio)) {
    return { ...current, urban_canyon_aspect_ratio: aspectRatio };
  }
  const rest = { ...current };
  delete rest.urban_canyon_aspect_ratio;
  return rest;
}

/**
 * Set optional Stage 36 short-gap linear interpolation limit (0..3 hours), omitting key when 0.
 */
export function withWeatherGapFillHours(
  current: EnvironmentAssumptions,
  hours: number | null | undefined,
): EnvironmentAssumptions {
  const n = typeof hours === "number" && Number.isFinite(hours) ? Math.trunc(hours) : 0;
  if (n > 0) {
    return { ...current, weather_gap_fill_hours: Math.min(3, n) };
  }
  const rest = { ...current };
  delete rest.weather_gap_fill_hours;
  return rest;
}

/**
 * Preset values that keep the caller's weather source (Stage 22): a preset describes how
 * weather becomes boundary conditions, not where the weather comes from.
 */
export function applyPreset(
  name: EnvironmentPresetName,
  current: EnvironmentAssumptions,
): EnvironmentAssumptions {
  const next = presetAssumptions(name);
  return current.weather_source ? { ...next, weather_source: current.weather_source } : next;
}

/** Only preset keys are compared, so `weather_source` never makes a preset "custom". */
export function matchPreset(value: EnvironmentAssumptions): EnvironmentPresetName | "custom" {
  if (
    value.account_for_elevation_pressure ||
    value.account_for_solar_altitude ||
    value.account_for_clothing_pumping ||
    (value.ground_model && value.ground_model !== "steady") ||
    value.urban_canyon_aspect_ratio != null ||
    (value.weather_gap_fill_hours != null && value.weather_gap_fill_hours > 0)
  ) {
    return "custom";
  }
  for (const name of Object.keys(ENVIRONMENT_PRESETS) as EnvironmentPresetName[]) {
    const preset = presetAssumptions(name);
    const keys = Object.keys(preset) as (keyof EnvironmentAssumptions)[];
    if (keys.every((key) => preset[key] === value[key])) return name;
  }
  return "custom";
}
