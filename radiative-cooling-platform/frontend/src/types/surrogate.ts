import type {
  CityAggregationMode,
  DecisionVariable,
  MetricConstraint,
  MetricName,
  ObjectiveName,
  Sense,
} from "@/types/optimization";
import type {
  EnvironmentAssumptions,
  MaterialInput,
  PersonInput,
} from "@/types/simulation";

export type SurrogateDatasetStatus =
  | "running"
  | "finalizing"
  | "completed"
  | "partial_completed"
  | "failed"
  | "cancelled";
export type SurrogateModelStatus = "queued" | "training" | "completed" | "failed";
export type PredictionSource = "surrogate" | "physics" | "none";
export type FeatureSet = "base" | "physics_informed" | "regime_informed";
export type TargetMode = "absolute" | "anchored_residual";
export type RegressorType = "gradient_boosting" | "mlp_ensemble";
export type PointLoss = "squared_error" | "absolute_error";
export type SamplingStrategy = "sobol" | "sobol_simplex";
export type ScreeningStatus =
  | "queued"
  | "running"
  | "completed"
  | "failed"
  | "cancelled";
export type RankingRule = "point" | "pessimistic";
export type CandidateRole = "top" | "audit" | "base";
export type ModelUse = "prediction" | "ranking" | "aggregate";
export type ExposureMatchRule = "all" | "any";

export type AggregateRuleFields = {
  aggregate_mae_factor?: number;
  aggregate_minimum_air_temperature_c?: number | null;
  aggregate_minimum_solar_radiation_w_m2?: number | null;
  aggregate_exposure_match_mode?: ExposureMatchRule;
};
export type TemporalStatus = "in_training" | "validated_extrapolation" | "unvalidated_extrapolation";

export type SurrogateDatasetCreate = {
  name: string;
  city_ids: string[];
  year: number;
  years?: number[] | null;
  months: number[];
  sample_days_per_month: number;
  local_start_hour: number;
  duration_minutes: number;
  output_interval_minutes: number;
  skin_threshold_c: number;
  core_threshold_c: number;
  comfort_band_lower_set_c?: number;
  comfort_band_upper_set_c?: number;
  person: PersonInput;
  control_material: MaterialInput;
  base_material: MaterialInput;
  environment_assumptions: EnvironmentAssumptions;
  variables: DecisionVariable[];
  material_count: number;
  seed: number;
  sampling_strategy?: SamplingStrategy;
};

export type SurrogateDatasetEstimate = {
  chunk_count: number;
  weather_sample_count: number;
  material_count: number;
  valid_material_count: number;
  rejected_material_count: number;
  thermal_simulation_count: number;
};

export type SurrogateDataset = {
  id: string;
  name: string;
  status: SurrogateDatasetStatus;
  total_chunks: number;
  completed_chunks: number;
  failed_chunks: number;
  anchored_chunks: number;
  row_count: number;
  valid_material_count: number;
  model_version: string;
  parameter_fingerprint: string;
  context_sha256: string;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  completed_at: string | null;
  years: number[];
};

export type SurrogateDatasetChunk = {
  id: string;
  city_id: string;
  year: number;
  month: number;
  status: string;
  attempt?: number;
  row_count?: number;
  anchor_file_path?: string | null;
  anchor_format?: number | null;
  weather_payload_sha256?: string | null;
  error_message?: string | null;
};

export type SurrogateDatasetDetail = SurrogateDataset & {
  spec?: SurrogateDatasetCreate;
  chunks: SurrogateDatasetChunk[];
};

export type SurrogateModel = {
  id: string;
  name: string;
  dataset_id: string | null;
  status: SurrogateModelStatus;
  accepted: boolean;
  accepted_uses: ModelUse[];
  targets: MetricName[];
  model_version: string;
  parameter_fingerprint: string;
  stale: boolean;
  headline_mae: Partial<Record<MetricName, number>>;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  completed_at: string | null;
  bundle_format: number | null;
  outdated: boolean;
  target_mode: TargetMode;
  regressor_type?: RegressorType;
  training_years: number[];
  temporal_validated_uses: ModelUse[];
  temporal_mae: Partial<Record<MetricName, number>>;
  context_label?: string;
  canonical_context?: boolean;
};

export type TargetMetrics = {
  target: MetricName;
  count: number;
  mae: number;
  rmse: number;
  r2: number | null;
  interval_coverage: number;
  mean_interval_width: number;
};

export type AcceptanceCheck = {
  split: string;
  target: string;
  use: ModelUse;
  basis: "all" | "in_domain";
  mae: number | null;
  mae_threshold: number | null;
  interval_coverage: number | null;
  minimum_coverage: number | null;
  in_domain_share: number | null;
  minimum_in_domain_share?: number | null;
  median_spearman: number | null;
  minimum_spearman?: number | null;
  mean_top1_regret: number | null;
  regret_threshold: number | null;
  unit_count?: number | null;
  minimum_unit_count?: number | null;
  passed: boolean;
};

export type RankingMetrics = {
  target: string;
  day_count: number;
  median_spearman: number;
  mean_top1_regret: number;
  p90_top1_regret: number;
};

export type AggregateMetrics = {
  target: string;
  basis: "eligible" | "all";
  unit_count: number;
  mae: number;
  bias: number;
  max_abs_error: number;
  physics_spread: number | null;
};

export type AggregateIntervalCalibration = {
  target: string;
  basis: "eligible" | "all";
  calibration_split: string;
  unit_count: number;
  nominal_coverage: number;
  raw_coverage: number;
  calibrated_coverage: number;
  raw_mean_width: number;
  calibrated_mean_width: number;
  margin: number;
};

export type RegimeError = {
  target: string;
  feature: string;
  bin: string;
  count: number;
  share: number;
  mae: number;
  bias: number;
  p90_abs_error: number;
};

export type SplitReport = {
  split: string;
  fold_count: number;
  metrics: TargetMetrics[];
  group_mae: Record<string, Record<string, number>>;
  in_domain_share?: number | null;
  group_in_domain_share?: Record<string, number>;
  in_domain_metrics?: TargetMetrics[];
  ranking?: RankingMetrics[];
  aggregate?: AggregateMetrics[];
  error_breakdown?: RegimeError[];
};

export type ValidationReport = {
  row_count: number;
  feature_columns: string[];
  targets: MetricName[];
  training_cities: string[];
  splits: SplitReport[];
  acceptance: AcceptanceCheck[];
  accepted_uses: ModelUse[];
  passed: boolean;
  nominal_interval_coverage: number;
  training_seconds: number;
  prediction_microseconds_per_row: number;
  physics_seconds_per_simulation: number | null;
  sklearn_version: string;
  feature_set: string;
  conformal_margins: Record<string, number>;
  target_mode: TargetMode;
  regressor_type?: RegressorType;
  training_years: number[];
  temporal_validation: boolean;
  acceptance_basis?: "all" | "in_domain";
  context_domain_columns?: string[];
  context_domain_threshold?: number | null;
  material_domain_columns?: string[];
  material_domain_threshold?: number | null;
  aggregate_interval_calibrations?: AggregateIntervalCalibration[];
};

export type SurrogateTrainingCreate = {
  name: string;
  dataset_id: string;
  targets?: MetricName[];
  lower_quantile?: number;
  upper_quantile?: number;
  max_iter?: number;
  learning_rate?: number;
  max_leaf_nodes?: number;
  min_samples_leaf?: number;
  l2_regularization?: number;
  feature_set?: FeatureSet;
  target_mode?: TargetMode;
  regressor_type?: RegressorType;
  point_loss?: PointLoss;
  mlp_hidden_layers?: number[];
  mlp_ensemble_size?: number;
  max_rows?: number | null;
  acceptance_basis?: "all" | "in_domain";
  minimum_in_domain_share?: number;
  domain_quantile?: number;
  calibrate_aggregate_intervals?: boolean;
  city_holdout_folds?: number | null;
} & AggregateRuleFields;

export type SurrogateModelDetail = SurrogateModel & {
  training: {
    lower_quantile: number;
    upper_quantile: number;
    targets: MetricName[];
    feature_set?: FeatureSet;
    target_mode?: TargetMode;
    regressor_type?: RegressorType;
    point_loss?: PointLoss;
    mlp_hidden_layers?: number[];
    mlp_ensemble_size?: number;
    calibrate_aggregate_intervals?: boolean;
    city_holdout_folds?: number | null;
  } & AggregateRuleFields;
  report: ValidationReport | null;
  variables: DecisionVariable[];
  base_parameters: Record<string, number>;
  training_cities: string[];
  year: number;
  years: number[];
  months: number[];
  local_start_hour: number;
  duration_minutes: number;
  sampling_strategy?: SamplingStrategy;
};

/** GET /surrogate/models/{id}/context: the fixed context the model is valid in. */
export type SurrogateModelContext = {
  name: string;
  city_ids: string[];
  year: number;
  months: number[];
  sample_days_per_month: number;
  local_start_hour: number;
  duration_minutes: number;
  output_interval_minutes: number;
  skin_threshold_c: number;
  core_threshold_c: number;
  comfort_band_lower_set_c?: number;
  comfort_band_upper_set_c?: number;
  person: PersonInput;
  control_material: MaterialInput;
  base_material: MaterialInput;
  environment_assumptions: EnvironmentAssumptions;
  variables: DecisionVariable[];
  material_count: number;
  seed: number;
  sampling_strategy?: SamplingStrategy;
};

export type SurrogateScenarioOverride = {
  person?: PersonInput | null;
  local_start_hour?: number | null;
  duration_minutes?: number | null;
  environment_assumptions?: EnvironmentAssumptions | null;
};

export type ModelCompatibility = {
  model_id: string;
  name: string;
  accepted_uses: ModelUse[];
  context_label: string;
  canonical_context: boolean;
  compatible: boolean;
  issues: string[];
  variant_issues?: Record<string, string[]> | null;
};

export type SurrogatePredictRequest = {
  model_id?: string | null;
  city_id: string;
  sample_date: string;
  materials: Record<string, number>[];
  mode?: "surrogate" | "physics" | "both";
  physics_fallback?: boolean;
  scenario_override?: SurrogateScenarioOverride | null;
};

export type TargetPrediction = { value: number; lower: number; upper: number };

export type MaterialPrediction = {
  parameters: Record<string, number>;
  valid: boolean;
  within_domain: boolean;
  out_of_domain_features: string[];
  source: PredictionSource;
  surrogate: Partial<Record<MetricName, TargetPrediction>> | null;
  physics: Partial<Record<MetricName, number>> | null;
  message: string | null;
  material_distance?: number | null;
};

export type SurrogatePredictResponse = {
  model_id: string;
  model_name: string;
  accepted: boolean;
  stale: boolean;
  city_id: string;
  sample_date: string;
  city_in_training: boolean;
  start_time_local: string;
  duration_minutes: number;
  weather_features: Record<string, number | null>;
  weather_payload_sha256: string | null;
  predictions: MaterialPrediction[];
  physics_evaluations: number;
  physics_limit: number;
  elapsed_ms: number;
  warnings: string[];
  target_mode: TargetMode;
  context_simulations: number;
  context_distance: number | null;
  context_distance_threshold: number | null;
  material_distance_threshold?: number | null;
  temporal_status: TemporalStatus | null;
  scenario_overridden?: boolean;
};

// --- Stage 15 screening (ADR 0015) -----------------------------------------

export type ScreeningCreate = {
  name: string;
  model_id: string;
  city_ids: string[];
  city_aggregation?: CityAggregationMode;
  year: number;
  months: number[];
  cross_year?: boolean;
  sample_days_per_month: number;
  variables: DecisionVariable[] | null;
  material_count: number;
  seed: number;
  sampling_strategy?: SamplingStrategy | null;
  objective: { metric: ObjectiveName; sense: Sense };
  constraints: MetricConstraint[];
  ranking: RankingRule;
  top_k: number;
  audit_count: number;
  physics_verify: boolean;
};

export type ScreeningEstimate = {
  sample_count: number;
  valid_material_count: number;
  rejected_material_count: number;
  prediction_rows: number;
  context_simulations: number;
  verification_simulations: number;
  full_physics_equivalent_simulations: number;
};

export type ScreeningCandidate = {
  material_index: number;
  role: CandidateRole;
  parameters: Record<string, number>;
  surrogate_rank: number | null;
  surrogate: Record<string, TargetPrediction>;
  surrogate_feasible: boolean;
  surrogate_objective: number;
  physics: Record<string, number> | null;
  physics_feasible: boolean | null;
  physics_rank: number | null;
  inside_interval: Record<string, boolean> | null;
  per_city_surrogate?: Record<string, Record<string, number>> | null;
  per_city_physics?: Record<string, Record<string, number>> | null;
};

export type ScreeningTargetError = {
  target: MetricName;
  count: number;
  mae: number;
  max_abs_error: number;
  interval_coverage: number;
};

export type ScreeningResult = {
  model_id: string;
  model_version: string;
  parameter_fingerprint: string;
  target_mode: TargetMode;
  ranking: RankingRule;
  objective: { metric: ObjectiveName; sense: Sense };
  constraints: MetricConstraint[];
  sample_count: number;
  in_domain_sample_count: number;
  skipped_samples: {
    city_id: string;
    sample_date_local: string;
    reason_code: string;
    message: string;
  }[];
  material_count: number;
  valid_material_count: number;
  rejected_material_count: number;
  surrogate_feasible_count: number;
  prediction_seconds: number;
  physics_seconds: number;
  context_simulations: number;
  verification_simulations: number;
  full_physics_equivalent_simulations: number;
  candidates: ScreeningCandidate[];
  top_k_spearman: number | null;
  top1_confirmed: boolean | null;
  recommended: ScreeningCandidate | null;
  top_errors: ScreeningTargetError[];
  audit_errors: ScreeningTargetError[];
  weather_payload_sha256: Record<string, string | null>;
  warnings: string[];
  elapsed_seconds: number;
  temporal_status: TemporalStatus | null;
  city_aggregation?: CityAggregationMode;
  sampling_strategy?: SamplingStrategy;
  interval_calibrated?: boolean;
};

export type Screening = {
  id: string;
  name: string;
  model_id: string | null;
  status: ScreeningStatus;
  stage: string;
  progress: number;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  cancel_requested_at: string | null;
};

export type ScreeningDetail = Screening & {
  request: ScreeningCreate;
  result: ScreeningResult | null;
};

export type Paged<T> = {
  items: T[];
  total: number;
  limit: number;
  offset: number;
};