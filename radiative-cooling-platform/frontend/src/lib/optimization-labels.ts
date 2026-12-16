import type {
  CityAggregationMode,
  DecisionVariableName,
  DemandDirection,
  MetricName,
  ObjectiveName,
  ObjectiveTrend,
  OptimizationCreate,
  Sense,
} from "@/types/optimization";

export const VARIABLE_LABELS: Record<DecisionVariableName, string> = {
  solar_reflectance: "Solar reflectance ρ",
  solar_transmittance: "Solar transmittance τ_sol",
  infrared_emissivity: "IR emissivity ε (gray)",
  infrared_emissivity_window: "IR emissivity ε_W (8–13 µm)",
  infrared_emissivity_outside_window: "IR emissivity ε_N (outside window)",
  infrared_transmittance: "IR transmittance τ_IR",
  clothing_insulation_clo: "Insulation (clo)",
  evaporative_resistance_m2pa_w: "Re,cl (m²·Pa/W)",
  infrared_emissivity_ground_facing: "IR emissivity ε_g (ground-facing)",
};

/** Mirrors DEFAULT_DEMAND_DIRECTION in app/schemas/optimization.py. */
export const DEFAULT_DEMAND_DIRECTION: Record<DecisionVariableName, DemandDirection> = {
  solar_reflectance: "increasing",
  solar_transmittance: "decreasing",
  infrared_emissivity: "increasing",
  infrared_emissivity_window: "increasing",
  infrared_emissivity_outside_window: "decreasing",
  infrared_transmittance: "increasing",
  clothing_insulation_clo: "decreasing",
  evaporative_resistance_m2pa_w: "decreasing",
  infrared_emissivity_ground_facing: "decreasing",
};

export const EMISSIVITY_BAND_VARIABLES = new Set<DecisionVariableName>([
  "infrared_emissivity_window",
  "infrared_emissivity_outside_window",
]);

export const DEFAULT_COMFORT_BAND_LOWER_SET_C = 22.2;
export const DEFAULT_COMFORT_BAND_UPPER_SET_C = 25.6;

export const METRIC_LABELS: Record<MetricName, string> = {
  mean_skin_temperature_c: "Mean skin temperature (°C)",
  peak_skin_temperature_c: "Peak skin temperature (°C)",
  peak_core_temperature_c: "Peak core temperature (°C)",
  skin_exceedance_fraction: "Time fraction T_sk > threshold",
  core_exceedance_fraction: "Time fraction T_core > threshold",
  skin_excess_degree_hours: "Skin excess above threshold (°C·h)",
  core_excess_degree_hours: "Core excess above threshold (°C·h)",
  mean_skin_cooling_c: "Mean skin cooling vs control (°C)",
  mean_core_cooling_c: "Mean core cooling vs control (°C)",
  mean_set_temperature_c: "Mean SET* comfort temperature (°C)",
  peak_set_temperature_c: "Peak SET* comfort temperature (°C)",
  mean_set_cooling_c: "Mean SET* reduction vs control (°C)",
  set_discomfort_degree_hours: "Two-sided SET* discomfort outside band (°C·h)",
  set_cold_degree_hours: "Cool-side SET* deficit below band (°C·h)",
  mean_comfort_benefit_degree_hours: "Net two-sided SET* comfort benefit vs control (°C·h)",
  mean_environmental_heat_load_w_m2: "Mean environmental heat load (W/m²)",
  mean_heat_load_reduction_w_m2: "Mean heat-load reduction vs control (W/m²)",
  mean_sweat_loss_g: "Mean regulatory sweat loss (g)",
  peak_dehydration_percent: "Peak body-mass dehydration (%)",
};

/** Mirrors METRIC_DIRECTIONS in app/schemas/optimization.py (Stage 32, ADR 0032). */
export const METRIC_DIRECTIONS: Record<MetricName, Sense> = {
  mean_skin_temperature_c: "minimize",
  peak_skin_temperature_c: "minimize",
  peak_core_temperature_c: "minimize",
  skin_exceedance_fraction: "minimize",
  core_exceedance_fraction: "minimize",
  skin_excess_degree_hours: "minimize",
  core_excess_degree_hours: "minimize",
  mean_skin_cooling_c: "maximize",
  mean_core_cooling_c: "maximize",
  mean_set_temperature_c: "minimize",
  peak_set_temperature_c: "minimize",
  mean_set_cooling_c: "maximize",
  set_discomfort_degree_hours: "minimize",
  set_cold_degree_hours: "minimize",
  mean_comfort_benefit_degree_hours: "maximize",
  mean_environmental_heat_load_w_m2: "minimize",
  mean_heat_load_reduction_w_m2: "maximize",
  mean_sweat_loss_g: "minimize",
  peak_dehydration_percent: "minimize",
};

export const MAX_AGGREGATED_METRICS = new Set<MetricName>([
  "peak_skin_temperature_c",
  "peak_core_temperature_c",
  "peak_set_temperature_c",
  "peak_dehydration_percent",
]);

export const CITY_AGGREGATION_LABELS: Record<CityAggregationMode, string> = {
  mean: "Mean across selected cities",
  worst_case: "Worst-case city guarantee (minimax / maximin)",
};

export const OBJECTIVE_LABELS: Record<ObjectiveName, string> = {
  ...METRIC_LABELS,
  material_demand: "Material demand (0 = least demanding)",
};

/** Mirrors METRIC_SCALES in app/services/optimization/objective.py. */
export const METRIC_SCALES: Record<ObjectiveName, number> = {
  mean_skin_temperature_c: 1,
  peak_skin_temperature_c: 1,
  peak_core_temperature_c: 1,
  skin_exceedance_fraction: 0.1,
  core_exceedance_fraction: 0.1,
  skin_excess_degree_hours: 0.5,
  core_excess_degree_hours: 0.5,
  mean_skin_cooling_c: 1,
  mean_core_cooling_c: 1,
  mean_set_temperature_c: 1,
  peak_set_temperature_c: 1,
  mean_set_cooling_c: 0.5,
  set_discomfort_degree_hours: 0.5,
  set_cold_degree_hours: 0.5,
  mean_comfort_benefit_degree_hours: 0.5,
  mean_environmental_heat_load_w_m2: 5,
  mean_heat_load_reduction_w_m2: 5,
  mean_sweat_loss_g: 25,
  peak_dehydration_percent: 0.1,
  material_demand: 0.1,
};

export const METRIC_OPTIONS = (Object.keys(METRIC_LABELS) as MetricName[]).map((value) => ({
  value,
  label: METRIC_LABELS[value],
}));

export const OBJECTIVE_OPTIONS = (Object.keys(OBJECTIVE_LABELS) as ObjectiveName[]).map((value) => ({
  value,
  label: OBJECTIVE_LABELS[value],
}));

export const TREND_LABELS: Record<ObjectiveTrend, string> = {
  improves: "improves as it becomes more demanding",
  worsens: "worsens as it becomes more demanding",
  flat: "flat",
  mixed: "non-monotone",
};

/** Same rule as requirement_map.map_metric on the backend. */
export function mapMetricFor(request: OptimizationCreate): { metric: MetricName; sense: Sense } {
  if (request.objective.metric !== "material_demand") {
    return { metric: request.objective.metric, sense: request.objective.sense };
  }
  const first = request.constraints[0];
  if (first) return { metric: first.metric, sense: first.operator === "<=" ? "minimize" : "maximize" };
  return { metric: "skin_excess_degree_hours", sense: "minimize" };
}

export const TERMINAL_OPTIMIZATION = new Set(["completed", "failed", "cancelled"]);