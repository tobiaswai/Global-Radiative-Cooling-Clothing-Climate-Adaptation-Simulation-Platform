import type { DemandDirection, EvaluationMetrics, OptimizationCreate } from "@/types/optimization";

export type RobustnessStatus =
  | "running" | "cancelling" | "finalizing" | "completed" | "partial_completed" | "failed" | "cancelled";

export type AssumptionVariant = {
  key: string;
  label: string;
  environment_overrides: Record<string, unknown>;
  person_overrides: Record<string, unknown>;
};

export type VariantPresetCatalog = { presets: AssumptionVariant[]; default_keys: string[] };

export type RobustnessStudyCreate = {
  name: string;
  base: OptimizationCreate;
  variants: AssumptionVariant[];
  stability_tolerance_fraction: number;
  cross_evaluate: boolean;
};

export type RobustnessEstimate = {
  variant_count: number;
  optimizer_simulation_budget: number;
  cross_evaluation_simulations: number;
  total_simulation_budget: number;
  weather_requests: number;
};

export type VariantOutcome = {
  key: string; label: string; optimization_id: string; status: string;
  verdict: string | null; best_parameters: Record<string, number>;
  best_objective: number | null; best_feasible: boolean | null; best_material_demand: number | null;
  best_metrics: EvaluationMetrics | null; required_x: number | null; required_y: number | null;
  warning_count: number; environment_label: string; parameter_fingerprint: string | null;
};

export type ParameterStability = {
  name: string; lower: number; upper: number; values: Record<string, number>;
  minimum: number; maximum: number; relative_spread: number; stable: boolean;
  effect_metric: string; effect_signs: Record<string, number>; direction: "consistent" | "mixed" | "flat";
};

export type RequirementEnvelope = {
  axis: "x" | "y"; variable: string; demand_direction: DemandDirection;
  per_variant: Record<string, number | null>; envelope: number | null; unreachable_in: string[];
};

export type CrossEvaluationCell = {
  design: string; variant: string; feasible: boolean; objective_value: number | null;
  regret: number | null; constraint_violation: number | null; metrics: EvaluationMetrics | null;
};

export type CrossEvaluation = {
  objective_metric: string; objective_scale: number; designs: string[]; variants: string[];
  design_parameters: Record<string, Record<string, number>>; cells: CrossEvaluationCell[];
  max_regret: Record<string, number | null>; feasible_everywhere: Record<string, boolean>;
  worst_violation: Record<string, number | null>; robust_design: string | null;
  robust_basis: "feasible_everywhere" | "least_violation" | null; simulation_count: number;
};

export type RobustnessResult = {
  objective_metric: string; objective_sense: string; outcomes: VariantOutcome[];
  completed_variant_count: number; verdicts: Record<string, string>; verdict_consistent: boolean;
  parameters: ParameterStability[]; requirements: RequirementEnvelope[];
  cross_evaluation: CrossEvaluation | null; conclusions: string[]; warnings: string[];
  model_version: string; elapsed_seconds: number;
};

export type RobustnessChild = {
  optimization_id: string; variant_key: string | null; label: string; status: string;
  stage: string; progress: number; evaluation_count: number; verdict: string | null;
};

export type RobustnessStudy = {
  id: string; name: string; status: RobustnessStatus; stage: string; progress: number;
  variant_count: number; error_message: string | null; created_at: string; updated_at: string;
  started_at: string | null; completed_at: string | null; cancel_requested_at: string | null;
};

export type RobustnessStudyDetail = RobustnessStudy & {
  request: RobustnessStudyCreate;
  children: RobustnessChild[];
  result: RobustnessResult | null;
};

export type RobustnessStudyList = { items: RobustnessStudy[]; total: number; limit: number; offset: number };