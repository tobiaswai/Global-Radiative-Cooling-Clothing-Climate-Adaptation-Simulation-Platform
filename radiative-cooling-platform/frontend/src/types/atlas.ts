import type { ExposureMatchMode } from "@/types/global-batch";
import type { TargetPrediction, TemporalStatus } from "@/types/surrogate";

/** Stage 18 (ADR 0018): surrogate climate atlas. Mirrors the backend atlas schemas. */
export type AtlasStatus = "queued" | "running" | "completed" | "failed" | "cancelled";
export type AtlasCitySource = "surrogate" | "physics_required";

export const ALLOWED_GRID_RESOLUTIONS = [2.5, 5.0, 10.0] as const;
export const MAX_GRID_POINTS = 600;

export type AtlasGridSpec = {
  min_latitude: number;
  max_latitude: number;
  min_longitude: number;
  max_longitude: number;
  resolution_deg: number;
};

export type AtlasCreate = {
  name: string;
  model_id: string;
  /** null = every configured city (or resolved grid cells when `grid` is provided). */
  city_ids: string[] | null;
  year: number;
  start_month: number;
  end_month: number;
  sample_days_per_month: number;
  minimum_skin_improvement_c: number;
  minimum_air_temperature_c: number | null;
  minimum_solar_radiation_w_m2: number | null;
  exposure_match_mode: ExposureMatchMode;
  minimum_in_domain_share: number;
  include_custom_sites?: boolean;
  grid?: AtlasGridSpec | null;
};

export type AtlasEstimate = {
  city_count: number;
  sample_count: number;
  anchored: boolean;
  context_simulations: number;
  untrained_city_ids: string[];
  temporal_status: TemporalStatus;
  training_years: number[];
};

export type Atlas = {
  id: string;
  name: string;
  model_id: string | null;
  status: AtlasStatus;
  stage: string;
  progress: number;
  model_version: string;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  cancel_requested_at: string | null;
};

export type AtlasCityContext = {
  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;
  in_training: boolean;
  sample_count: number;
  skipped_sample_count: number;
  weighted_days: number;
  in_domain_weighted_days: number;
  eligible_weighted_days: number;
  in_domain_share: number;
};

export type AtlasContextSummary = {
  target_mode: string;
  sample_count: number;
  in_domain_sample_count: number;
  skipped_sample_count: number;
  context_simulations: number;
  cities: AtlasCityContext[];
  untrained_city_ids: string[];
  elapsed_seconds: number;
};

export type AtlasVerificationRecord = {
  batch_id: string;
  label: string;
  parameters: Record<string, number>;
  created_at: string;
};

export type AtlasDetail = Atlas & {
  request: AtlasCreate;
  summary: AtlasContextSummary | null;
  verifications: AtlasVerificationRecord[];
};

export type AtlasMaterial = {
  label: string;
  parameters: Record<string, number>;
};

export type AtlasCityPrediction = {
  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;
  source: AtlasCitySource;
  in_domain_share: number;
  weighted_days: number;
  eligible_weighted_days: number;
  annual_mean_skin_cooling_c: TargetPrediction | null;
  annual_mean_core_cooling_c: TargetPrediction | null;
  annual_mean_set_cooling_c?: TargetPrediction | null;
  adaptation_rate_percent: number | null;
  adaptation_rate_lower_percent: number | null;
  adaptation_rate_upper_percent: number | null;
  skin_excess_degree_hours_avoided: TargetPrediction | null;
  degree_hours_extrapolated: boolean;
  rank: number | null;
  annual_mean_heat_load_reduction_w_m2?: TargetPrediction | null;
  net_comfort_benefit_degree_hours?: TargetPrediction | null;
  overcooling_degree_hours?: TargetPrediction | null;
  rc_mean_sweat_loss_g?: TargetPrediction | null;
  peak_dehydration_percent?: TargetPrediction | null;
};

export type AtlasMaterialSummary = {
  surrogate_city_count: number;
  physics_required_city_count: number;
  mean_annual_skin_cooling_c: number | null;
  mean_annual_set_cooling_c?: number | null;
  mean_annual_heat_load_reduction_w_m2?: number | null;
  best_city_id: string | null;
  worst_city_id: string | null;
};

export type AtlasMaterialResult = {
  label: string;
  parameters: Record<string, number>;
  valid: boolean;
  message: string | null;
  out_of_range_variables: string[];
  cities: AtlasCityPrediction[];
  summary: AtlasMaterialSummary | null;
};

export type AtlasQueryResponse = {
  atlas_id: string;
  model_id: string;
  target_mode: string;
  values_trusted: boolean;
  accepted_uses: string[];
  minimum_in_domain_share: number;
  materials: AtlasMaterialResult[];
  prediction_rows: number;
  elapsed_ms: number;
  warnings: string[];
  temporal_status: TemporalStatus;
  training_years: number[];
  interval_calibrated?: boolean;
  grid?: AtlasGridSpec | null;
};

export type AtlasComparisonRow = {
  city_id: string;
  city_name: string;
  metric: string;
  atlas: number | null;
  atlas_lower: number | null;
  atlas_upper: number | null;
  physics: number | null;
  error: number | null;
  inside_interval: boolean | null;
  compared: boolean;
  reason: string | null;
};

export type AtlasMetricSummary = {
  metric: string;
  count: number;
  mae: number | null;
  bias: number | null;
  max_abs_error: number | null;
  interval_coverage: number | null;
  spearman: number | null;
  /** null = reported only, not gated. */
  limit: number | null;
  passed: boolean | null;
  physics_spread: number | null;
  rank_gated: boolean | null;
};

export type AtlasVerificationComparison = {
  atlas_id: string;
  batch_id: string;
  batch_status: string;
  label: string;
  parameters: Record<string, number>;
  rows: AtlasComparisonRow[];
  metrics: AtlasMetricSummary[];
  passed: boolean | null;
  warnings: string[];
};