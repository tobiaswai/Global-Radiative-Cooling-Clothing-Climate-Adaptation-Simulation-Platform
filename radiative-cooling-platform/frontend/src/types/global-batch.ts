import type {
  MaterialInput,
  PersonInput,
  EnvironmentAssumptions,
} from "@/types/simulation";


export type GlobalBatchStatus =
  | "queued"
  | "running"
  | "cancelling"
  | "cancelled"
  | "completed"
  | "partial_completed"
  | "failed";


export type GlobalCityStatus =
  | "queued"
  | "running"
  | "cancelled"
  | "completed"
  | "failed";


export type ExposureMatchMode =
  | "all"
  | "any";


export type AnalysisResolution =
  | "representative"
  | "daily";


export type ExecutionProfile =
  | "auto"
  | "standard"
  | "large";


export type GlobalCity = {
  id: string;
  name: string;
  country: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  climate_type: string;
};


export type HeatStressSummary = {
  skin_threshold_c: number;
  core_threshold_c: number;
  total_weighted_days: number;
  control_skin_excess_degree_hours: number;
  rc_skin_excess_degree_hours: number;
  skin_excess_degree_hours_avoided: number;
  skin_excess_reduction_percent: number | null;
  control_core_excess_degree_hours: number;
  rc_core_excess_degree_hours: number;
  core_excess_degree_hours_avoided: number;
  control_core_exceedance_days: number;
  rc_core_exceedance_days: number;
};

export type TwoSidedComfortSummary = {
  comfort_band_lower_set_c: number;
  comfort_band_upper_set_c: number;
  total_weighted_days: number;
  control_discomfort_degree_hours: number;
  rc_discomfort_degree_hours: number;
  net_comfort_benefit_degree_hours: number;
  control_cold_degree_hours: number;
  rc_cold_degree_hours: number;
  overcooling_degree_hours: number;
  overcooling_weighted_days: number;
  annual_mean_heat_load_reduction_w_m2?: number | null;
  control_mean_sweat_loss_g?: number | null;
  rc_mean_sweat_loss_g?: number | null;
};


export type GlobalBatchCreate = {
  name: string;
  city_ids: string[];

  year: number;
  start_month: number;
  end_month: number;

  analysis_resolution: AnalysisResolution;

  sample_days_per_month: number;
  daily_stride_days: number;

  execution_profile: ExecutionProfile;
  resume_from_checkpoint: boolean;

  enable_heatwave_analysis: boolean;
  heatwave_temperature_threshold_c: number;
  heatwave_minimum_consecutive_days: number;

  representative_day?: number | null;

  local_start_hour: number;
  duration_minutes: number;
  output_interval_minutes: number;

  minimum_skin_improvement_c: number;

  minimum_air_temperature_c:
    | number
    | null;

  minimum_solar_radiation_w_m2:
    | number
    | null;

  exposure_match_mode: ExposureMatchMode;

  skin_threshold_c: number;
  core_threshold_c: number;
  comfort_band_lower_set_c?: number;
  comfort_band_upper_set_c?: number;
  series_id?: string | null;
  diurnal_group_id?: string | null;

  person: PersonInput;
  control_material: MaterialInput;
  rc_material: MaterialInput;
  environment_assumptions?: EnvironmentAssumptions;
};


export type DailyAdaptationResult = {
  sample_date_local: string;
  weight_days: number;

  mean_air_temperature_c: number;
  maximum_air_temperature_c: number;

  mean_solar_radiation_w_m2: number;
  maximum_solar_radiation_w_m2: number;

  exposure_eligible: boolean;
  beneficial: boolean;

  average_skin_improvement_c: number;
  final_skin_improvement_c: number;
  average_core_improvement_c: number;
  maximum_skin_improvement_c: number;
  average_set_improvement_c?: number | null;

  weather_from_cache: boolean;
  mean_sky_temperature_c?: number | null;
  mean_surround_temperature_c?: number | null;

  // Heat-stress sample fields (Step 3.1 / SAMPLE_FIELDS)
  control_skin_excess_degree_hours?: number | null;
  rc_skin_excess_degree_hours?: number | null;
  skin_excess_degree_hours_avoided?: number | null;
  control_core_excess_degree_hours?: number | null;
  rc_core_excess_degree_hours?: number | null;
  control_core_exceeded?: number | null;
  // Stage 32 (ADR 0032)
  control_set_discomfort_degree_hours?: number | null;
  rc_set_discomfort_degree_hours?: number | null;
  control_set_cold_degree_hours?: number | null;
  rc_set_cold_degree_hours?: number | null;
  average_heat_load_reduction_w_m2?: number | null;
  control_sweat_loss_g?: number | null;
  rc_sweat_loss_g?: number | null;
  // Stage 36 (ADR 0036)
  ambient_uv_dose_sed?: number | null;
  rc_skin_uv_dose_sed?: number | null;
  peak_uv_index?: number | null;
};


export type MonthlyAdaptationResult = {
  month: number;

  sampled_day_count: number;
  eligible_sample_count: number;

  total_weighted_days: number;
  evaluated_weighted_days: number;
  beneficial_weighted_days: number;

  exposure_coverage_percent: number;
  skipped_weighted_days?: number;

  climate_adaptation_rate_percent:
    | number
    | null;

  average_skin_improvement_c:
    | number
    | null;

  average_core_improvement_c:
    | number
    | null;

  average_set_improvement_c?:
    | number
    | null;

  maximum_skin_improvement_c:
    | number
    | null;

  samples: DailyAdaptationResult[];

  representative_date_local?:
    | string
    | null;

  weight_days?:
    | number
    | null;

  final_skin_improvement_c?:
    | number
    | null;

  beneficial?:
    | boolean
    | null;

  // Heat-stress monthly fields (Step 3.1 / MONTHLY_FIELDS)
  control_skin_excess_degree_hours?: number | null;
  rc_skin_excess_degree_hours?: number | null;
  skin_excess_degree_hours_avoided?: number | null;
  control_core_excess_degree_hours?: number | null;
  rc_core_excess_degree_hours?: number | null;
  control_core_exceedance_days?: number | null;
  // Stage 32 (ADR 0032)
  control_set_discomfort_degree_hours?: number | null;
  rc_set_discomfort_degree_hours?: number | null;
  net_comfort_benefit_degree_hours?: number | null;
  control_set_cold_degree_hours?: number | null;
  rc_set_cold_degree_hours?: number | null;
  overcooling_degree_hours?: number | null;
  overcooling_weighted_days?: number | null;
};


export type HeatwaveEvent = {
  start_date_local: string;
  end_date_local: string;

  duration_days: number;

  mean_maximum_air_temperature_c: number;
  peak_air_temperature_c: number;

  mean_skin_improvement_c: number;
  p90_skin_improvement_c: number;

  beneficial_day_count: number;
};

export type LeaseState = "none" | "live" | "expired";

export type DataQualityInfo = {
  skipped_sample_count: number;
  skipped_weighted_days: number;
  skip_reasons: Record<string, number>;
  monthly_weather_payload_sha256: Record<string, string | null>;
  /** Stage 9 */
  checkpoints_discarded?: Array<{ month: number; reason: string }>;
  checkpoint_provenance?: {
    model_version: string;
    parameter_fingerprint: string;
    request_sha256: string;
  };
};

export type MetricDefinition = {
  display_name: string;
  formula?: string | null;
  interpretation?: string | null;
  inputs?: Record<string, unknown>;
  statistics_window?: string | null;
};

export type CityUvExposureSummary = {
  total_weighted_days: number;
  mean_uv_dose_sed: number;
  mean_rc_skin_uv_dose_sed: number;
  annual_ambient_uv_dose_sed: number;
  annual_rc_skin_uv_dose_sed: number;
  max_peak_uv_index: number;
  control_effective_upf: number;
  rc_effective_upf: number;
  rc_protection_category: "excellent" | "very_good" | "good" | "low";
};

export type GlobalCityResult = {
  id: string;
  batch_id: string;
  celery_task_id: string | null;

  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;

  status: GlobalCityStatus;
  stage: string;
  progress: number;

  climate_adaptation_rate_percent:
    | number
    | null;

  exposure_coverage_percent:
    | number
    | null;

  annual_average_skin_improvement_c:
    | number
    | null;

  annual_average_core_improvement_c:
    | number
    | null;

  annual_average_set_improvement_c?:
    | number
    | null;

  maximum_skin_improvement_c:
    | number
    | null;

  effective_cooling_hours:
    | number
    | null;

  sampled_day_count:
    | number
    | null;

  eligible_sample_count:
    | number
    | null;

  evaluated_weighted_days:
    | number
    | null;

  beneficial_weighted_days:
    | number
    | null;

  completed_month_count: number;

  last_checkpoint_month:
    | number
    | null;

  resumed_from_checkpoint: boolean;

  last_heartbeat_at:
    | string
    | null;

  skin_improvement_p50_c:
    | number
    | null;

  skin_improvement_p90_c:
    | number
    | null;

  skin_improvement_p95_c:
    | number
    | null;

  core_improvement_p50_c:
    | number
    | null;

  core_improvement_p90_c:
    | number
    | null;

  core_improvement_p95_c:
    | number
    | null;

  set_improvement_p50_c?:
    | number
    | null;

  set_improvement_p90_c?:
    | number
    | null;

  set_improvement_p95_c?:
    | number
    | null;

  heatwave_event_count:
    | number
    | null;

  longest_heatwave_days:
    | number
    | null;

  heatwave_events:
    | HeatwaveEvent[]
    | null;

  retry_count: number;

  monthly_results:
    | MonthlyAdaptationResult[]
    | null;

  error_message: string | null;
  started_at: string | null;
  completed_at: string | null;

  // Stage 8
  lease_owner?: string | null;
  lease_expires_at?: string | null;
  lease_state?: LeaseState;
  checkpoint_months?: number[];
  data_quality?: DataQualityInfo | null;
  metric_definitions?: Record<string, MetricDefinition> | null;

  // Stage 9
  heatwave_analysis_available?: boolean | null;
  heatwave_unavailable_reason?: string | null;
  heatwave_temperature_basis?: string | null;

  // Heat-stress summary (Stage 6.1)
  heat_stress?: HeatStressSummary | null;
  // Stage 32 (ADR 0032): two-sided comfort & overcooling summary
  two_sided_comfort?: TwoSidedComfortSummary | null;
  net_comfort_benefit_degree_hours?: number | null;
  overcooling_degree_hours?: number | null;
  overcooling_weighted_days?: number | null;
  annual_mean_heat_load_reduction_w_m2?: number | null;
  uv_exposure?: CityUvExposureSummary | null;
  mean_uv_dose_sed?: number | null;
};


export type GlobalBatch = {
  id: string;
  celery_group_id: string | null;

  status: GlobalBatchStatus;
  stage: string;
  progress: number;

  total_city_count: number;
  completed_city_count: number;
  failed_city_count: number;
  cancelled_city_count: number;

  summary: Record<string, unknown> | null;
  error_message: string | null;

  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  control_material_version_id?: string | null;
  rc_material_version_id?: string | null;

  // Stage 8
  attempt?: number;
  lease_owner?: string | null;
  lease_expires_at?: string | null;
  last_heartbeat_at?: string | null;
  cancel_requested_at?: string | null;
  series_id?: string | null;
  diurnal_group_id?: string | null;
};

export type GlobalCityProgress = {
  id: string;
  city_id: string;
  status: GlobalCityStatus;
  stage: string;
  progress: number;
  retry_count: number;
  completed_month_count: number;
  last_checkpoint_month: number | null;
  last_heartbeat_at: string | null;
  lease_owner: string | null;
  lease_expires_at: string | null;
  lease_state: LeaseState;
  checkpoint_months: number[];
  error_message: string | null;
};


export type GlobalBatchProgressEvent = {
  batch: GlobalBatch;
  cities: GlobalCityProgress[];
};

export type CityCheckpoint = {
  id: string;
  month: number;
  attempt: number;
  created_at: string;
  payload_sha256: string;
  sampled_day_count: number;
  skipped_sample_count: number;
  model_version?: string | null;
  parameter_fingerprint?: string | null;
  provenance_matches_batch?: boolean;
  mismatch_reason?: string | null;
};

export type CityCheckpointList = {
  batch_id: string;
  city_result_id: string;
  city_id: string;
  start_month: number;
  end_month: number;
  items: CityCheckpoint[];
  resume_from_month: number;
};

export type GlobalBatchDetail =
  GlobalBatch & {
    request: GlobalBatchCreate;
    city_results: GlobalCityResult[];
  };


export type GlobalBatchListResponse = {
  items: GlobalBatch[];
  total: number;
  limit: number;
  offset: number;
};


export type GlobalBatchEstimate = {
  city_count: number;
  month_count: number;

  samples_per_city: number;
  total_samples: number;

  thermal_simulation_count: number;
  estimated_weather_requests: number;

  analysis_resolution: AnalysisResolution;

  resolved_execution_profile:
    ExecutionProfile;

  resolved_queue: string;

  checkpoint_count_per_city: number;

  heatwave_analysis_available: boolean;
};


export type GeoJsonFeatureProperties = {
  city_id: string;
  city_name: string;
  country: string;

  status: string;

  climate_adaptation_rate_percent:
    | number
    | null;

  exposure_coverage_percent:
    | number
    | null;

  annual_average_skin_improvement_c:
    | number
    | null;

  annual_average_core_improvement_c:
    | number
    | null;

  annual_average_set_improvement_c?:
    | number
    | null;

  maximum_skin_improvement_c:
    | number
    | null;

  effective_cooling_hours:
    | number
    | null;

  sampled_day_count:
    | number
    | null;

  eligible_sample_count:
    | number
    | null;

  evaluated_weighted_days:
    | number
    | null;

  beneficial_weighted_days:
    | number
    | null;

  skin_improvement_p50_c:
    | number
    | null;

  skin_improvement_p90_c:
    | number
    | null;

  skin_improvement_p95_c:
    | number
    | null;

  core_improvement_p50_c:
    | number
    | null;

  core_improvement_p90_c:
    | number
    | null;

  core_improvement_p95_c:
    | number
    | null;

  set_improvement_p50_c?:
    | number
    | null;

  set_improvement_p90_c?:
    | number
    | null;

  set_improvement_p95_c?:
    | number
    | null;

  heatwave_event_count:
    | number
    | null;

  longest_heatwave_days:
    | number
    | null;

  skin_excess_degree_hours_avoided?:
    | number
    | null;

  skin_excess_reduction_percent?:
    | number
    | null;

  net_comfort_benefit_degree_hours?:
    | number
    | null;

  overcooling_degree_hours?:
    | number
    | null;

  overcooling_weighted_days?:
    | number
    | null;

  annual_mean_heat_load_reduction_w_m2?:
    | number
    | null;

  mean_uv_dose_sed?:
    | number
    | null;
};


export type GeoJsonFeatureCollection = {
  type: "FeatureCollection";

  metadata: {
    batch_id?: string;
    status?: string;
    year?: number;
    method?: string;

    analysis_resolution?:
      AnalysisResolution;

    sample_days_per_month?: number;
    daily_stride_days?: number;

    execution_profile?:
      ExecutionProfile;

    heatwave_analysis_available?:
      boolean;

    [key: string]: unknown;
  };

  features: Array<{
    type: "Feature";

    geometry: {
      type: "Point";
      coordinates: [number, number];
    };

    properties: GeoJsonFeatureProperties;
  }>;
};

// Stage 33 (ADR 0033): Multi-year global climate adaptation series & climatology.
export const MIN_SERIES_YEARS = 2;
export const MAX_SERIES_YEARS = 10;

export const SERIES_METRIC_KEYS = [
  "annual_average_skin_improvement_c",
  "annual_average_set_improvement_c",
  "climate_adaptation_rate_percent",
  "skin_excess_degree_hours_avoided",
  "net_comfort_benefit_degree_hours",
  "overcooling_degree_hours",
] as const;

export type SeriesMetricKey = (typeof SERIES_METRIC_KEYS)[number];

export type GlobalBatchSeriesCreate = {
  name: string;
  base: GlobalBatchCreate;
  years: number[];
};

export type MetricClimatology = {
  metric: string;
  n_years: number;
  mean: number | null;
  std: number | null;
  minimum: number | null;
  maximum: number | null;
  trend_per_year: number | null;
  values_by_year: Record<string, number | null>;
};

export type SeriesCityClimatology = {
  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;
  completed_years: number[];
  missing_years: number[];
  metrics: Record<string, MetricClimatology>;
};

export type GlobalBatchSeriesMember = {
  batch_id: string;
  year: number;
  name: string;
  status: GlobalBatchStatus;
  progress: number;
  completed_city_count: number;
  total_city_count: number;
  created_at: string;
  completed_at: string | null;
};

export type GlobalBatchSeriesSummaryItem = {
  series_id: string;
  name: string;
  years: number[];
  batch_count: number;
  completed_batch_count: number;
  status: GlobalBatchStatus;
  created_at: string;
};

export type GlobalBatchSeriesListResponse = {
  items: GlobalBatchSeriesSummaryItem[];
  total: number;
};

export type GlobalBatchSeriesDetail = {
  series_id: string;
  name: string;
  years: number[];
  status: GlobalBatchStatus;
  progress: number;
  completed_years: number[];
  missing_years: number[];
  batches: GlobalBatchSeriesMember[];
  cities: SeriesCityClimatology[];
  warnings: string[];
};

// Stage 36 (ADR 0036): Multi-window diurnal global climate adaptation profile.
export const MIN_DIURNAL_WINDOWS = 2;
export const MAX_DIURNAL_WINDOWS = 6;

export const DIURNAL_METRIC_KEYS = [
  ...SERIES_METRIC_KEYS,
  "annual_mean_heat_load_reduction_w_m2",
] as const;

export type DiurnalMetricKey = (typeof DIURNAL_METRIC_KEYS)[number];

export type GlobalBatchDiurnalCreate = {
  name: string;
  base: GlobalBatchCreate;
  start_hours: number[];
};

export type DiurnalMetricProfile = {
  metric: string;
  n_windows: number;
  window_mean: number | null;
  minimum: number | null;
  maximum: number | null;
  spread: number | null;
  best_hour: number | null;
  worst_hour: number | null;
  values_by_hour: Record<string, number | null>;
};

export type DiurnalCityProfile = {
  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;
  completed_hours: number[];
  missing_hours: number[];
  metrics: Record<string, DiurnalMetricProfile>;
};

export type GlobalBatchDiurnalMember = {
  batch_id: string;
  local_start_hour: number;
  duration_minutes: number;
  name: string;
  status: GlobalBatchStatus;
  progress: number;
  completed_city_count: number;
  total_city_count: number;
  created_at: string;
  completed_at: string | null;
};

export type GlobalBatchDiurnalSummaryItem = {
  diurnal_group_id: string;
  name: string;
  year: number;
  duration_minutes: number;
  start_hours: number[];
  batch_count: number;
  completed_batch_count: number;
  status: GlobalBatchStatus;
  created_at: string;
};

export type GlobalBatchDiurnalListResponse = {
  items: GlobalBatchDiurnalSummaryItem[];
  total: number;
};

export type GlobalBatchDiurnalDetail = {
  diurnal_group_id: string;
  name: string;
  year: number;
  duration_minutes: number;
  start_hours: number[];
  status: GlobalBatchStatus;
  progress: number;
  completed_hours: number[];
  missing_hours: number[];
  batches: GlobalBatchDiurnalMember[];
  cities: DiurnalCityProfile[];
  warnings: string[];
};