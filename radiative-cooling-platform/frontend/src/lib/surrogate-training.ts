import type { MetricName } from "@/types/optimization";
import type {
  AggregateRuleFields,
  FeatureSet,
  PointLoss,
  RegressorType,
  SamplingStrategy,
  SurrogateDataset,
  SurrogateDatasetChunk,
  SurrogateTrainingCreate,
  TargetMode,
} from "@/types/surrogate";

export const ANCHORED_TARGET_MODE: TargetMode = "anchored_residual";
export const REGIME_FEATURE_SET: FeatureSet = "regime_informed";
export const ANCHOR_FORMAT_STATE = 2;

export const REGRESSOR_TYPES: readonly RegressorType[] = [
  "gradient_boosting",
  "mlp_ensemble",
] as const;
export const DEFAULT_REGRESSOR_TYPE: RegressorType = "gradient_boosting";

export const POINT_LOSSES: readonly PointLoss[] = [
  "squared_error",
  "absolute_error",
] as const;
export const DEFAULT_POINT_LOSS: PointLoss = "squared_error";

export const POINT_LOSS_LABELS: Record<PointLoss, string> = {
  squared_error: "L2 Squared Error (mean estimator)",
  absolute_error: "L1 Absolute Error (MAE-aligned estimator, Stage 27)",
};

export const SAMPLING_STRATEGIES: readonly SamplingStrategy[] = [
  "sobol",
  "sobol_simplex",
] as const;
export const DEFAULT_SAMPLING_STRATEGY: SamplingStrategy = "sobol";

export const SAMPLING_STRATEGY_LABELS: Record<SamplingStrategy, string> = {
  sobol_simplex:
    "Optical-Simplex Sobol (0% rejection, full opaque + IR-transparent NanoPE coverage; Stage 30)",
  sobol: "Standard Hypercube Sobol (rejection filter on impossible garments)",
};

export const DEFAULT_SURROGATE_TARGETS: readonly MetricName[] = [
  "mean_skin_cooling_c",
  "mean_core_cooling_c",
  "skin_excess_degree_hours",
  "peak_core_temperature_c",
] as const;

export const ATLAS_CORE_TARGETS: readonly MetricName[] = [
  "mean_skin_cooling_c",
  "mean_core_cooling_c",
  "skin_excess_degree_hours",
] as const;

export const ALL_SURROGATE_TARGETS: readonly MetricName[] = [
  "mean_skin_cooling_c",
  "mean_core_cooling_c",
  "skin_excess_degree_hours",
  "core_excess_degree_hours",
  "peak_core_temperature_c",
  "peak_skin_temperature_c",
  "mean_skin_temperature_c",
  "skin_exceedance_fraction",
  "core_exceedance_fraction",
  "mean_set_cooling_c",
  "mean_set_temperature_c",
  "peak_set_temperature_c",
  "set_discomfort_degree_hours",
  "set_cold_degree_hours",
  "mean_comfort_benefit_degree_hours",
  "mean_environmental_heat_load_w_m2",
  "mean_heat_load_reduction_w_m2",
  "mean_sweat_loss_g",
  "peak_dehydration_percent",
] as const;

export type TrainingHyperparameters = {
  targets?: MetricName[];
  point_loss?: PointLoss;
  max_iter?: number;
  max_leaf_nodes?: number;
  learning_rate?: number;
  min_samples_leaf?: number;
  l2_regularization?: number;
  mlp_hidden_layers?: number[];
  mlp_ensemble_size?: number;
  lower_quantile?: number;
  upper_quantile?: number;
  city_holdout_folds?: number | null;
};

export const DEFAULT_TRAINING_HYPERPARAMETERS: Required<TrainingHyperparameters> = {
  targets: [...DEFAULT_SURROGATE_TARGETS],
  point_loss: DEFAULT_POINT_LOSS,
  max_iter: 300,
  max_leaf_nodes: 31,
  learning_rate: 0.08,
  min_samples_leaf: 40,
  l2_regularization: 0.0,
  mlp_hidden_layers: [64, 32],
  mlp_ensemble_size: 5,
  lower_quantile: 0.1,
  upper_quantile: 0.9,
  city_holdout_folds: null,
};

export const REGRESSOR_LABELS: Record<RegressorType, string> = {
  gradient_boosting: "Gradient Boosting + Quantile / Conformal",
  mlp_ensemble: "Small Neural Network (MLP) Ensemble + Spread / Conformal",
};

export const DATASET_MATERIAL_COUNTS = [
  16, 32, 64, 128, 256, 512, 1024, 2048, 4096,
] as const;

export type AggregateOptions = Required<AggregateRuleFields>;

export const AGGREGATE_DEFAULTS: AggregateOptions = {
  aggregate_mae_factor: 1.0,
  aggregate_minimum_air_temperature_c: 30.0,
  aggregate_minimum_solar_radiation_w_m2: 300.0,
  aggregate_exposure_match_mode: "all",
};

export const FEATURE_SET_OPTIONS: { value: FeatureSet; label: string; anchoredOnly: boolean }[] = [
  { value: "regime_informed", label: "Regime-informed (anchor state, Stage 20)", anchoredOnly: true },
  { value: "physics_informed", label: "Physics-informed", anchoredOnly: false },
  { value: "base", label: "Base", anchoredOnly: false },
];

export function featureSetAllowed(featureSet: FeatureSet, targetMode: TargetMode): boolean {
  return featureSet !== REGIME_FEATURE_SET || targetMode === ANCHORED_TARGET_MODE;
}

export function featureSetOptionsFor(targetMode: TargetMode) {
  return FEATURE_SET_OPTIONS
    .filter((option) => !option.anchoredOnly || targetMode === ANCHORED_TARGET_MODE)
    .map(({ value, label }) => ({ value, label }));
}

export function normalizeFeatureSet(featureSet: FeatureSet, targetMode: TargetMode): FeatureSet {
  return featureSetAllowed(featureSet, targetMode) ? featureSet : "physics_informed";
}

export function validateAggregateOptions(options: AggregateOptions): string | null {
  if (!(options.aggregate_mae_factor > 0 && options.aggregate_mae_factor <= 3)) {
    return "Aggregate MAE factor must be in (0, 3].";
  }
  const air = options.aggregate_minimum_air_temperature_c;
  if (air !== null && (air < -50 || air > 70)) {
    return "Aggregate minimum air temperature must be in [-50, 70] °C.";
  }
  const ghi = options.aggregate_minimum_solar_radiation_w_m2;
  if (ghi !== null && (ghi < 0 || ghi > 1500)) {
    return "Aggregate minimum GHI must be in [0, 1500] W/m².";
  }
  return null;
}

export function aggregateFactorRelaxed(
  options: Pick<AggregateOptions, "aggregate_mae_factor">,
): boolean {
  return options.aggregate_mae_factor > 1 + 1e-9;
}

export function trainingRequest(
  dataset: Pick<SurrogateDataset, "id" | "name">,
  featureSet: FeatureSet,
  targetMode: TargetMode,
  aggregate: AggregateOptions,
  regressorType: RegressorType = DEFAULT_REGRESSOR_TYPE,
  hyperparams?: TrainingHyperparameters,
): SurrogateTrainingCreate {
  const resolved = normalizeFeatureSet(featureSet, targetMode);
  const suffix = targetMode === ANCHORED_TARGET_MODE ? "anchored" : "absolute";
  const familySuffix = regressorType === "mlp_ensemble" ? " mlp-ensemble" : "";
  const lossSuffix =
    regressorType === "gradient_boosting" && hyperparams?.point_loss === "absolute_error"
      ? " l1"
      : "";

  const extra: Partial<SurrogateTrainingCreate> = {};
  if (hyperparams) {
    if (hyperparams.targets && hyperparams.targets.length > 0) {
      extra.targets = [...hyperparams.targets];
    }
    if (hyperparams.point_loss && hyperparams.point_loss !== DEFAULT_POINT_LOSS) {
      extra.point_loss = hyperparams.point_loss;
    }
    if (hyperparams.max_iter !== undefined && hyperparams.max_iter !== 300) {
      extra.max_iter = hyperparams.max_iter;
    }
    if (hyperparams.max_leaf_nodes !== undefined && hyperparams.max_leaf_nodes !== 31) {
      extra.max_leaf_nodes = hyperparams.max_leaf_nodes;
    }
    if (hyperparams.learning_rate !== undefined && Math.abs(hyperparams.learning_rate - 0.08) > 1e-9) {
      extra.learning_rate = hyperparams.learning_rate;
    }
    if (hyperparams.min_samples_leaf !== undefined && hyperparams.min_samples_leaf !== 40) {
      extra.min_samples_leaf = hyperparams.min_samples_leaf;
    }
    if (hyperparams.l2_regularization !== undefined && hyperparams.l2_regularization > 0) {
      extra.l2_regularization = hyperparams.l2_regularization;
    }
    if (hyperparams.mlp_hidden_layers && hyperparams.mlp_hidden_layers.length > 0) {
      const isDefault =
        hyperparams.mlp_hidden_layers.length === 2 &&
        hyperparams.mlp_hidden_layers[0] === 64 &&
        hyperparams.mlp_hidden_layers[1] === 32;
      if (!isDefault) extra.mlp_hidden_layers = [...hyperparams.mlp_hidden_layers];
    }
    if (hyperparams.mlp_ensemble_size !== undefined && hyperparams.mlp_ensemble_size !== 5) {
      extra.mlp_ensemble_size = hyperparams.mlp_ensemble_size;
    }
    if (hyperparams.lower_quantile !== undefined && Math.abs(hyperparams.lower_quantile - 0.1) > 1e-9) {
      extra.lower_quantile = hyperparams.lower_quantile;
    }
    if (hyperparams.upper_quantile !== undefined && Math.abs(hyperparams.upper_quantile - 0.9) > 1e-9) {
      extra.upper_quantile = hyperparams.upper_quantile;
    }
    if (hyperparams.city_holdout_folds !== undefined && hyperparams.city_holdout_folds !== null) {
      extra.city_holdout_folds = Math.trunc(hyperparams.city_holdout_folds);
    }
  }

  return {
    name: `${dataset.name} ${suffix} ${resolved}${familySuffix}${lossSuffix}`,
    dataset_id: dataset.id,
    feature_set: resolved,
    target_mode: targetMode,
    regressor_type: regressorType,
    ...extra,
    ...aggregate,
  };
}

export function hasStateAnchors(chunk: Pick<SurrogateDatasetChunk, "anchor_format">): boolean {
  return (chunk.anchor_format ?? 0) >= ANCHOR_FORMAT_STATE;
}

export function anchorFormatLabel(
  chunk: Pick<SurrogateDatasetChunk, "anchor_format" | "anchor_file_path">,
): string {
  if (hasStateAnchors(chunk)) return "metrics + state (v2)";
  if (chunk.anchor_format === 1 || chunk.anchor_file_path) return "metrics only (v1)";
  return "none";
}

export function stateAnchorProgress(
  chunks: SurrogateDatasetChunk[],
): { ready: number; total: number; complete: boolean } {
  const relevant = chunks.filter((chunk) =>
    chunk.status === "completed" && (chunk.row_count ?? 1) > 0,
  );
  const ready = relevant.filter(hasStateAnchors).length;
  return {
    ready,
    total: relevant.length,
    complete: relevant.length > 0 && ready === relevant.length,
  };
}
