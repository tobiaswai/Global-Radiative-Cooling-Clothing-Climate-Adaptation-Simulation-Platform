export type BatchComparisonMember = {
  id: string; name: string; status: string; created_at: string; completed_city_count: number;
  environment_label: string; model_version: string | null; rc_material_name: string;
  met: number; walking_speed_m_s: number;
};

export type ComparisonRow = {
  city_id: string; city_name: string; country: string; metric: string;
  values: (number | null)[]; deltas: (number | null)[];
};

export type BatchComparison = {
  baseline_batch_id: string;
  members: BatchComparisonMember[];
  metrics: string[];
  common_city_ids: string[];
  missing_city_ids: Record<string, string[]>;
  rows: ComparisonRow[];
  summary: { metric: string; batch_id: string; city_count: number; mean: number | null; mean_delta: number | null }[];
  rank_agreement: { metric: string; batch_id: string; city_count: number; spearman: number | null }[];
  request_differences: { field: string; values: unknown[] }[];
  warnings: string[];
};

export type SimulationComparisonMember = {
  id: string;
  city_id: string;
  city_name: string;
  start_time_local: string;
  duration_minutes: number;
  output_interval_minutes: number;
  weather_source: string;
  environment_label: string;
  model_version: string | null;
  control_material_name: string;
  rc_material_name: string;
  rc_solar_reflectance: number;
  rc_infrared_emissivity: number;
  rc_infrared_emissivity_window: number | null;
  rc_infrared_emissivity_ground_facing: number | null;
  rc_clothing_insulation_clo: number;
  met: number;
  walking_speed_m_s: number;
  created_at: string;
};

export type SimulationMetricComparisonRow = {
  metric: string;
  values: (number | null)[];
  deltas: (number | null)[];
};

export type SimulationSeriesChannel =
  | "rc_skin_temperature_c"
  | "rc_core_temperature_c"
  | "control_skin_temperature_c"
  | "skin_cooling_c"
  | "core_cooling_c"
  | "rc_clothing_surface_temperature_c"
  | "rc_longwave_radiation_w_m2"
  | "rc_evaporation_w_m2"
  | "rc_absorbed_solar_w_m2"
  | "rc_set_temperature_c"
  | "rc_thermal_sensation"
  | "rc_cumulative_skin_excess_degree_hours"
  | "control_core_temperature_c"
  | "rc_thermal_discomfort";

export type SimulationSeriesPointComparison = {
  minute: number;
} & Record<SimulationSeriesChannel, (number | null)[]>;

export type SimulationComparison = {
  baseline_job_id: string;
  skin_threshold_c: number;
  core_threshold_c: number;
  members: SimulationComparisonMember[];
  metrics: string[];
  metric_rows: SimulationMetricComparisonRow[];
  aligned_minutes: number[];
  time_series: SimulationSeriesPointComparison[];
  request_differences: { field: string; values: unknown[] }[];
  warnings: string[];
};
