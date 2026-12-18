import type { WeatherSourceId } from "@/types/weather";

export type ParameterSourceType =
  | "measured"
  | "manufacturer"
  | "literature"
  | "standard"
  | "derived"
  | "assumed"
  | "manual";

export type ParameterSource = {
  source_type: ParameterSourceType;
  reference?: string | null;
  note?: string | null;
};

/** How the solver obtained a resolved clothing quantity. */
export type ResolvedParameterSource = "material_input" | "derived_from_clo";
export type MeanRadiantTemperatureMethod =
  | "air_plus_solar_linear"
  | "equal_to_air"
  | "ground_energy_balance";
  
export type SkyTemperatureMethod =
  | "humidity_offset"
  | "fixed_offset"
  | "swinbank"
  | "brutsaert_cloud"
  | "reanalysis_longwave";

export type RadiationTimeConvention =
  | "instantaneous_linear"
  | "preceding_hour_mean_step";

export type GroundModel = "steady" | "force_restore";

export type EnvironmentAssumptions = {
  mean_radiant_temperature_method: MeanRadiantTemperatureMethod;
  solar_mrt_gain_k_per_w_m2: number;
  solar_mrt_gain_cap_k: number;
  sky_temperature_method: SkyTemperatureMethod;
  sky_offset_base_k: number;
  sky_offset_humidity_range_k: number;
  fixed_sky_offset_k: number;
  sky_view_factor: number;
  wind_speed_scaling_factor: number;
  ground_albedo: number;
  radiation_time_convention: RadiationTimeConvention;
  ground_emissivity: number;
  ground_soil_conductance_w_m2k: number;
  zone_view_separation: number;
  /**
   * Stage 22 (ADR 0022). The backend omits the key when it equals the default
   * "open_meteo_era5"; treat a missing value as the default.
   */
  weather_source?: WeatherSourceId;
  /**
   * Stage 25 (ADR 0025). Optional ISA elevation barometric pressure correction.
   * Omitted when false so default context hashes stay byte-identical.
   */
  account_for_elevation_pressure?: boolean;
  /**
   * Stage 28 (ADR 0028). Optional ASHRAE 55 Table C-1 solar-altitude projected area f_p(beta)
   * and ISO 9920 dynamic clothing pumping. Omitted when false.
   */
  account_for_solar_altitude?: boolean;
  account_for_clothing_pumping?: boolean;
  /**
   * Stage 34 (ADR 0034). Optional Deardorff (1978) diurnal force-restore ground thermal inertia
   * and Oke (1987) 2-D urban street-canyon H/W aspect ratio. Omitted when equal to defaults.
   */
  ground_model?: GroundModel;
  urban_canyon_aspect_ratio?: number | null;
  /**
   * Stage 36 (ADR 0036). Optional linear gap-fill threshold (0..3 missing hourly steps).
   * Omitted when 0.
   */
  weather_gap_fill_hours?: number;
};

export type WeatherGap = { start: string; end: string; missing_steps: number };

export type WeatherQualityReport = {
  expected_step_seconds: number;
  point_count: number;
  first_timestamp: string | null;
  last_timestamp: string | null;
  was_sorted: boolean;
  duplicates_removed: number;
  gaps: WeatherGap[];
  notes: string[];
};

export type BodyPosition = "standing" | "sitting";

export type PhaseExposure = "sun" | "shade" | "indoor";

export type ActivityPhase = {
  label?: string | null;
  duration_minutes: number;
  met: number;
  walking_speed_m_s?: number;
  position?: BodyPosition;
  exposure?: PhaseExposure;
  indoor_air_temperature_c?: number;
  indoor_relative_humidity_percent?: number;
};

export type ActivityPhaseSummary = {
  phase_index: number;
  label: string;
  start_minute: number;
  end_minute: number;
  met: number;
  walking_speed_m_s: number;
  position: BodyPosition;
  exposure: PhaseExposure;
};

export type WaterBalanceSummary = {
  total_sweat_loss_g: number;
  dehydration_percent_body_mass: number;
  respiratory_water_loss_g?: number | null;
  total_water_loss_g?: number | null;
  total_dehydration_percent_body_mass?: number | null;
};

export type EnvironmentInput = {
  air_temperature_c: number;
  mean_radiant_temperature_c: number;
  sky_temperature_c: number | null;
  relative_humidity_percent: number;
  wind_speed_m_s: number;
  /** Global horizontal irradiance. */
  solar_radiation_w_m2: number;
  sky_view_factor: number;
  /** Stage 5: supply both DNI and DHI or neither. */
  direct_normal_irradiance_w_m2: number | null;
  diffuse_horizontal_irradiance_w_m2: number | null;
  ground_albedo: number;
  zone_view_separation?: number;
  /** Stage 25 (ADR 0025): optional barometric pressure in Pa (null/absent = 101325 Pa). */
  atmospheric_pressure_pa?: number | null;
  /** Stage 28 (ADR 0028): optional solar altitude angle (deg) and clothing pumping switch. */
  solar_altitude_deg?: number | null;
  account_for_clothing_pumping?: boolean;
};

export type PersonInput = {
  met: number;
  body_mass_kg: number;
  body_surface_area_m2: number;
  initial_core_temperature_c: number;
  initial_skin_temperature_c: number;
  /** Stage 5 (ADR 0006). */
  position: BodyPosition;
  /** Stage 13 (ADR 0012): walking speed over the ground, m/s. */
  walking_speed_m_s?: number;
  /** Stage 32 (ADR 0032): optional piecewise activity & exposure schedule. */
  activity_schedule?: ActivityPhase[] | null;
};

export type MaterialInput = {
  name: string;
  clothing_insulation_clo: number;
  /** Stage 3: f_cl in [1, 2]. `null` lets the backend derive it from clo. */
  clothing_area_factor: number | null;
  evaporative_resistance_m2pa_w?: number | null;
  solar_reflectance: number;
  solar_transmittance: number;
  infrared_emissivity: number;
  infrared_transmittance?: number;
  projected_solar_area_factor: number;
  /** @deprecated Stage 5, ignored by the backend. */ 
  absorbed_solar_to_body_fraction?: number | null;
  material_version_id?: string | null;
  parameter_sources?: Record<string, ParameterSource> | null;
  source_type?: string | null;
  source_reference?: string | null;
  /** Stage 10: emissivity in 8–13 µm. null/absent = gray emitter. */
  infrared_emissivity_window?: number | null;
  /** Stage 12 (ADR 0010): gray emissivity of the ground-facing zone. null = uniform. */
  infrared_emissivity_ground_facing?: number | null;
  /** Stage 36 (ADR 0036): optional lumped clothing heat capacity [J/(m^2 K)] and UV transmittance. */
  clothing_heat_capacity_j_m2k?: number | null;
  ultraviolet_transmittance?: number | null;
};

export type SimulationRequest = {
  city: string;
  duration_minutes: number;
  output_interval_minutes: number;
  environment: EnvironmentInput;
  person: PersonInput;
  control_material: MaterialInput;
  rc_material: MaterialInput;
};

/**
 * Optional members are nullable on the wire and may be absent entirely on
 * results persisted before Stage 3. Always read them defensively.
 */
export type TimeSeriesPoint = {
  minute: number;
  core_temperature_c: number;
  skin_temperature_c: number;
  convection_w_m2: number;
  longwave_radiation_w_m2: number;
  evaporation_w_m2: number;
  absorbed_solar_w_m2: number;
  core_to_skin_w_m2: number;
  maximum_evaporation_w_m2?: number | null;
  skin_wettedness?: number | null;
  /** Stage 3 */
  clothing_surface_temperature_c?: number | null;
  /** Stage 3 */
  skin_blood_flow_kg_h_m2?: number | null;
  solar_incident_w_m2?: number | null; 
  solar_absorbed_by_textile_w_m2?: number | null; 
  solar_transmitted_w_m2?: number | null;
  longwave_window_w_m2?: number | null;
  sky_temperature_c?: number | null;
  surround_temperature_c?: number | null;
  /** Stage 24 (ADR 0024): transient thermal comfort & cumulative exceedance. */
  set_temperature_c?: number | null;
  thermal_sensation?: number | null;
  thermal_discomfort?: number | null;
  cumulative_skin_excess_degree_hours?: number | null;
  cumulative_core_excess_degree_hours?: number | null;
  /** Stage 32 (ADR 0032): phase index, sweat rate, and net environmental heat load. */
  phase_index?: number | null;
  sweat_rate_g_h_m2?: number | null;
  net_environmental_heat_load_w_m2?: number | null;
};

export type EnergyDiagnostics = {
  stored_energy_change_j_m2: number;
  integrated_net_heat_j_m2: number;
  energy_residual_j_m2: number;
  normalized_residual_percent: number;
  maximum_core_step_c: number;
  maximum_skin_step_c: number;
  solver_function_evaluations: number;
};

export type ClothingSummary = {
  dry_resistance_m2k_w: number;
  evaporative_resistance_m2pa_w: number;
  evaporative_resistance_source: ResolvedParameterSource;
  infrared_transmittance: number;
  /** Stage 3 */
  clothing_area_factor?: number | null;
  /** Stage 3 */
  clothing_area_factor_source?: ResolvedParameterSource | null;
  infrared_emissivity_window?: number | null;
  infrared_emissivity_outside_window?: number | null;
  infrared_emissivity_ground_facing?: number | null;
  clothing_heat_capacity_j_m2k?: number | null;
};

/** Stage 3 (ADR 0001): heat capacities derived from PersonInput. */
export type BodyThermalSummary = {
  body_mass_kg: number;
  body_surface_area_m2: number;
  core_heat_capacity_j_m2k: number;
  skin_heat_capacity_j_m2k: number;
  position?: BodyPosition | null;
  effective_radiation_area_ratio?: number | null;
};

export type ScenarioResult = {
  material_name: string;
  time_series: TimeSeriesPoint[];
  final_core_temperature_c: number;
  final_skin_temperature_c: number;
  peak_core_temperature_c: number;
  peak_skin_temperature_c: number;
  diagnostics: EnergyDiagnostics;
  assumptions_applied?: string[];
  clothing?: ClothingSummary | null;
  /** Stage 3 */
  body?: BodyThermalSummary | null;
  /** Stage 32 (ADR 0032) */
  water_balance?: WaterBalanceSummary | null;
  activity_phases?: ActivityPhaseSummary[] | null;
};

export type ModelMetadata = {
  parameter_set_version: string;
  parameter_set_sha256: string;
};

export type SimulationSummary = {
  final_skin_temperature_improvement_c: number;
  final_core_temperature_improvement_c: number;
  average_skin_temperature_improvement_c: number;
  averaging_method?: string | null;
  /** Stage 32 (ADR 0032) */
  average_set_temperature_improvement_c?: number | null;
  average_heat_load_reduction_w_m2?: number | null;
  control_sweat_loss_g?: number | null;
  rc_sweat_loss_g?: number | null;
  sweat_loss_reduction_g?: number | null;
  control_dehydration_percent?: number | null;
  rc_dehydration_percent?: number | null;
  control_set_cold_degree_hours?: number | null;
  rc_set_cold_degree_hours?: number | null;
  net_comfort_benefit_degree_hours?: number | null;
};

export type UvProtectionCategory = "excellent" | "very_good" | "good" | "low";

export type GarmentUvSummary = {
  ultraviolet_transmittance: number;
  transmittance_source: "material_input" | "solar_transmittance_fallback";
  skin_uv_dose_sed: number;
  effective_upf: number;
  protection_category: UvProtectionCategory;
};

export type UvExposureSummary = {
  peak_uv_index: number;
  mean_uv_index: number;
  ambient_erythemal_dose_j_m2: number;
  ambient_uv_dose_sed: number;
  elevation_m: number;
  control: GarmentUvSummary;
  radiative_cooling: GarmentUvSummary;
  skin_uv_dose_reduction_sed: number;
};

export type SimulationResponse = {
  model_name: string;
  model_version: string;
  model_metadata?: ModelMetadata | null;
  city: string;
  duration_minutes: number;
  control: ScenarioResult;
  radiative_cooling: ScenarioResult;
  summary: SimulationSummary;
  warning: string;
  uv_exposure?: UvExposureSummary | null;
};

export type City = {
  id: string;
  name: string;
  country: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  climate_type: string;
  /** Stage 22: true for user-registered sites. */
  custom?: boolean;
};

export type WeatherPoint = {
  timestamp: string;
  air_temperature_c: number;
  relative_humidity_percent: number;
  wind_speed_m_s: number;
  ghi_w_m2: number;
  direct_radiation_w_m2: number;
  diffuse_radiation_w_m2: number;
  dni_w_m2: number;
  cloud_cover_percent?: number | null;
  soil_temperature_c?: number | null;
  /** Stage 22: downwelling longwave, only from sources that provide it. */
  longwave_down_w_m2?: number | null;
};

export type WeatherSourceMetadata = {
  provider: string;
  dataset: string;
  model: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  downloaded_at: string;
  from_cache: boolean;
  attribution: string;
  payload_sha256?: string | null;
  quality?: WeatherQualityReport | null;
  /** Stage 22 (ADR 0022). Absent on results stored before Stage 22. */
  source_id?: string | null;
  time_convention?: string | null;
  /** Variables replaced by a proxy, e.g. soil temperature by earth skin temperature. */
  substitutions?: string[];
};

export type WeatherTimeSeries = {
  city: City;
  requested_start_time: string;
  requested_end_time: string;
  points: WeatherPoint[];
  source: WeatherSourceMetadata;
};

export type LeaseState = "none" | "live" | "expired";

export type WeatherSimulationRequest = {
  city_id: string;
  start_time_local: string;
  duration_minutes: number;
  output_interval_minutes: number;
  person: PersonInput;
  control_material: MaterialInput;
  rc_material: MaterialInput;
  environment_assumptions?: EnvironmentAssumptions;
};

export type WeatherSimulationResponse = SimulationResponse & {
  weather: WeatherTimeSeries;
  environment_model_note: string;
  environment_assumptions?: EnvironmentAssumptions | null;
};

export type SimulationJobStatus =
  | "queued"
  | "running"
  | "cancelling"
  | "cancelled"
  | "completed"
  | "failed";

export type SimulationJob = {
  id: string;
  celery_task_id: string | null;
  status: SimulationJobStatus;
  stage: string;
  progress: number;
  city_id: string;
  summary: Record<string, number> | null;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  control_material_version_id?: string | null;
  rc_material_version_id?: string | null;
  attempt?: number;
  lease_owner?: string | null;
  lease_expires_at?: string | null;
  last_heartbeat_at?: string | null;
  lease_state?: LeaseState;
  /** Stage 23 (ADR 0023): hydrated from request_json for list and comparison UI. */
  start_time_local?: string | null;
  duration_minutes?: number | null;
  control_material_name?: string | null;
  rc_material_name?: string | null;
  weather_source?: string;
};

export type SimulationJobDetail = SimulationJob & {
  request: WeatherSimulationRequest;
};

export type SimulationJobList = {
  items: SimulationJob[];
  total: number;
  limit: number;
  offset: number;
};

export type BatchSimulationSubmitted = {
  jobs: SimulationJob[];
  compare_ids: string[];
};

export type MaterialFieldDescriptor = {
  name: string;
  unit: string;
  description: string;
  minimum: number | null;
  maximum: number | null;
  default: number | null;
  nullable: boolean;
  derived_when_null: string | null;
};

export type MaterialFieldManifest = ModelMetadata & {
  source_types: ParameterSourceType[];
  fields: MaterialFieldDescriptor[];
};

export type ModelParameter = {
  name: string;
  value: number;
  unit: string;
  description: string;
  source_type: ParameterSourceType;
  reference: string;
  note: string | null;
};

export type ModelParameterManifest = ModelMetadata & {
  parameters: ModelParameter[];
};