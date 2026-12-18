import type { EnvironmentAssumptions, LeaseState, MaterialInput, PersonInput } from "@/types/simulation";

export type DecisionVariableName =
  | "solar_reflectance"
  | "solar_transmittance"
  | "infrared_emissivity"
  | "infrared_emissivity_window"
  | "infrared_emissivity_outside_window"
  | "infrared_transmittance"
  | "clothing_insulation_clo"
  | "evaporative_resistance_m2pa_w"
  | "infrared_emissivity_ground_facing";

export type MetricName =
  | "mean_skin_temperature_c"
  | "peak_skin_temperature_c"
  | "peak_core_temperature_c"
  | "skin_exceedance_fraction"
  | "core_exceedance_fraction"
  | "skin_excess_degree_hours"
  | "core_excess_degree_hours"
  | "mean_skin_cooling_c"
  | "mean_core_cooling_c"
  | "mean_set_temperature_c"
  | "peak_set_temperature_c"
  | "mean_set_cooling_c"
  | "set_discomfort_degree_hours"
  | "set_cold_degree_hours"
  | "mean_comfort_benefit_degree_hours"
  | "mean_environmental_heat_load_w_m2"
  | "mean_heat_load_reduction_w_m2"
  | "mean_sweat_loss_g"
  | "peak_dehydration_percent";

export type CityAggregationMode = "mean" | "worst_case";
export const MAX_OPTIMIZATION_VARIABLES = 8;

export type AssumptionVariant = {
  key: string;
  label: string;
  environment_overrides: Record<string, unknown>;
  person_overrides: Record<string, unknown>;
};

export type ObjectiveName = MetricName | "material_demand";
export type DemandDirection = "increasing" | "decreasing";
export type ObjectiveTrend = "improves" | "worsens" | "flat" | "mixed";
export type Sense = "minimize" | "maximize";

export type InitializationStrategy = "latinhypercube" | "surrogate";
export type SearchMode = "physics" | "surrogate_assisted";
export type SurrogateRule = "point" | "pessimistic";
export type SearchStrategy = "surrogate_assisted" | "physics_fallback";

export type SurrogateAssistSpec = {
  max_rounds: number;
  infill_per_round: number;
  physics_budget: number;
  initial_radius: number;
  minimum_radius: number;
  surrogate_population_multiplier: number;
  surrogate_generations: number;
  ranking: SurrogateRule;
  residual_correction: boolean;
  minimum_in_domain_share: number;
  max_infill_error_factor: number;
  stall_rounds: number;
  polish_population_multiplier: number;
  polish_generations: number;
};

export type DecisionVariable = {
  name: DecisionVariableName;
  lower: number;
  upper: number;
  demand_direction?: DemandDirection | null;
  demand_weight?: number;
};

export type MetricConstraint = {
  metric: MetricName;
  operator: "<=" | ">=";
  threshold: number;
  scale?: number | null;
};

export type OptimizationObjective = { metric: ObjectiveName; sense: Sense };

export type RequirementMapSpec = {
  x_variable: DecisionVariableName;
  y_variable: DecisionVariableName;
  resolution: number;
};

export type OptimizationCreate = {
  name: string;
  city_id: string;
  city_ids?: string[] | null;
  city_aggregation?: CityAggregationMode;
  year: number;
  months: number[];
  cross_year?: boolean;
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
  environment_assumptions?: EnvironmentAssumptions;
  variables: DecisionVariable[];
  objective: OptimizationObjective;
  constraints: MetricConstraint[];
  algorithm: "differential_evolution";
  population_multiplier: number;
  max_generations: number;
  seed: number | null;
  secondary_demand_weight: number;
  convergence_tolerance: number;
  requirement_map: RequirementMapSpec | null;
  initialization: InitializationStrategy;
  surrogate_model_id: string | null;
  surrogate_candidate_count: number;
  surrogate_init_fraction: number;
  search_mode?: SearchMode;
  surrogate_assist?: SurrogateAssistSpec;
  assumption_variants?: AssumptionVariant[] | null;
  assumption_aggregation?: CityAggregationMode;
  variant_surrogate_model_ids?: Record<string, string> | null;
};

export type OptimizationEstimate = {
  variable_count: number;
  population_size: number;
  optimizer_evaluation_budget: number;
  requirement_map_evaluations: number;
  sample_count: number;
  thermal_simulation_budget: number;
  weather_requests: number;
  corner_evaluations: number;
  sensitivity_evaluations: number;
  search_mode?: SearchMode;
  physics_de_evaluation_budget?: number | null;
  surrogate_context_simulations?: number;
};

export type EvaluationMetrics = { sample_count: number } & Record<MetricName, number | null>;

export type CandidateEvaluation = {
  parameters: Record<string, number>;
  metrics: EvaluationMetrics | null;
  objective_value: number | null;
  constraint_violation: number | null;
  feasible: boolean;
  constraint_excess: Record<string, number>;
  material_demand: number | null;
  per_city_metrics?: Record<string, EvaluationMetrics> | null;
  per_variant_metrics?: Record<string, EvaluationMetrics> | null;
};

export type GenerationRecord = {
  generation: number;
  penalised_objective: number;
  best_parameters: Record<string, number>;
  best_metric_value: number | null;
  best_feasible: boolean;
  evaluation_count: number;
};

export type RequirementCell = {
  x: number;
  y: number;
  metric_value: number;
  constraint_violation: number;
  feasible: boolean;
};

export type FrontierPoint = { y: number; minimum_x: number | null; required_x?: number | null };

export type RequirementMapResult = {
  x_variable: DecisionVariableName;
  y_variable: DecisionVariableName;
  x_values: number[];
  y_values: number[];
  cells: (RequirementCell | null)[][];
  frontier: FrontierPoint[];
  minimum_x_at_max_y: number | null;
  minimum_y_at_max_x: number | null;
  fixed_parameters: Record<string, number>;
  x_demand_direction?: DemandDirection;
  y_demand_direction?: DemandDirection;
  required_x_at_best_y?: number | null;
  required_y_at_best_x?: number | null;
  objective_trend_x?: ObjectiveTrend | null;
  objective_trend_y?: ObjectiveTrend | null;
  plateau_fraction?: number | null;
  metric_min?: number | null;
  metric_max?: number | null;
};

export type ParameterSensitivity = {
  name: DecisionVariableName;
  probe_low: number;
  probe_high: number;
  full_range_effects: Partial<Record<MetricName, number>>;
};

export type InitializationReport = {
  strategy: InitializationStrategy;
  requested: InitializationStrategy;
  model_id: string | null;
  warnings: string[];
  candidates_scored?: number;
  valid_candidates?: number;
  in_domain_samples?: number;
  out_of_domain_samples?: number;
  anchor_simulations?: number;
  population_size?: number;
  surrogate_members?: number;
  lhs_members?: number;
  predicted_best?: { parameters: Record<string, number>; predicted: Record<string, number> } | null;
  predicted_best_physics?: Record<string, number | null> | null;
  variant_model_ids?: Record<string, string>;
  per_variant?: Record<
    string,
    {
      model_id: string;
      in_domain_samples: number;
      out_of_domain_samples: number;
      anchor_simulations: number;
    }
  >;
};

export type SurrogateRoundRecord = {
  round: number;
  radius: number;
  surrogate_candidates: number;
  infill_count: number;
  predicted_best_score: number | null;
  physics_best_score: number | null;
  incumbent_score: number;
  improvement_ratio: number | null;
  improved: boolean;
  monitored_metric?: string | null;
  monitored_mae?: number | null;
};

export type SurrogateSearchReport = {
  requested: SearchMode;
  strategy: SearchStrategy;
  model_id: string | null;
  target_mode: string | null;
  ranking: SurrogateRule | null;
  in_domain_weight_share: number | null;
  in_domain_samples: number;
  out_of_domain_samples: number;
  anchor_simulations: number;
  rounds: SurrogateRoundRecord[];
  assisted_physics_evaluations: number;
  polish_physics_evaluations: number;
  surrogate_predictions: number;
  final_radius: number | null;
  stop_reason: string;
  physics_de_equivalent_evaluations: number;
  warnings: string[];
};

export type OptimizationResult = {
  verdict: "feasible" | "infeasible" | "unconstrained";
  message: string;
  objective: OptimizationObjective;
  constraints: MetricConstraint[];
  best: CandidateEvaluation;
  baseline: CandidateEvaluation;
  optical_upper_bound: CandidateEvaluation | null;
  best_corner?: CandidateEvaluation | null;
  requirement_map: RequirementMapResult | null;
  sample_count: number;
  skipped_samples: { sample_date_local: string; reason_code: string; message: string }[];
  weather_payload_sha256: Record<string, string | null>;
  evaluation_count: number;
  simulation_count: number;
  generations: number;
  algorithm: string;
  algorithm_message: string;
  elapsed_seconds: number;
  model_version: string;
  parameter_fingerprint: string;
  warnings?: string[];
  sensitivities?: ParameterSensitivity[];
  objective_reference?: number | null;
  objective_scale?: number | null;
  initialization?: InitializationReport | null;
  search?: SurrogateSearchReport | null;
  variant_breakdown?: Record<string, EvaluationMetrics> | null;
};

export type OptimizationStatus = "queued" | "running" | "cancelling" | "cancelled" | "completed" | "failed";

export type OptimizationJob = {
  id: string;
  celery_task_id: string | null;
  name: string;
  city_id: string;
  city_ids?: string[];
  city_aggregation?: CityAggregationMode;
  status: OptimizationStatus;
  stage: string;
  progress: number;
  evaluation_count: number;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  attempt: number;
  lease_owner: string | null;
  lease_expires_at: string | null;
  last_heartbeat_at: string | null;
  lease_state: LeaseState;
  cancel_requested_at: string | null;
  control_material_version_id?: string | null;
  base_material_version_id?: string | null;
  robustness_study_id?: string | null;
  variant_key?: string | null;
};

export type OptimizationJobDetail = OptimizationJob & {
  request: OptimizationCreate;
  history: GenerationRecord[];
  result: OptimizationResult | null;
};

export type OptimizationJobList = { items: OptimizationJob[]; total: number; limit: number; offset: number };