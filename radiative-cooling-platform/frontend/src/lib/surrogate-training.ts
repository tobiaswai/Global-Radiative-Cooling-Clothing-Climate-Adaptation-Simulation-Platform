import type {
  AggregateRuleFields,
  FeatureSet,
  RegressorType,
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
): SurrogateTrainingCreate {
  const resolved = normalizeFeatureSet(featureSet, targetMode);
  const suffix = targetMode === ANCHORED_TARGET_MODE ? "anchored" : "absolute";
  const familySuffix = regressorType === "mlp_ensemble" ? " mlp-ensemble" : "";
  return {
    name: `${dataset.name} ${suffix} ${resolved}${familySuffix}`,
    dataset_id: dataset.id,
    feature_set: resolved,
    target_mode: targetMode,
    regressor_type: regressorType,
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
