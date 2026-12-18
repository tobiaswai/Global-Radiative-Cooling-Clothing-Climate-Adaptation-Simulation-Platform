import {
  MAX_DIURNAL_WINDOWS,
  MIN_DIURNAL_WINDOWS,
  type DiurnalMetricKey,
} from "@/types/global-batch";

export const CANDIDATE_DIURNAL_HOURS = [
  0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22,
] as const;

export const DIURNAL_METRIC_LABELS: Record<DiurnalMetricKey, string> = {
  annual_average_skin_improvement_c: "Mean Skin Cooling",
  annual_average_set_improvement_c: "Mean SET* Cooling",
  climate_adaptation_rate_percent: "Climate Adaptation Rate",
  skin_excess_degree_hours_avoided: "Skin Excess Degree-Hours Avoided",
  net_comfort_benefit_degree_hours: "Net SET* Comfort Benefit",
  overcooling_degree_hours: "Cold Overcooling Penalty",
  annual_mean_heat_load_reduction_w_m2: "Mean Heat-Load Reduction",
};

export const DIURNAL_METRIC_UNITS: Record<DiurnalMetricKey, string> = {
  annual_average_skin_improvement_c: "°C",
  annual_average_set_improvement_c: "°C",
  climate_adaptation_rate_percent: "%",
  skin_excess_degree_hours_avoided: "°C·h",
  net_comfort_benefit_degree_hours: "°C·h",
  overcooling_degree_hours: "°C·h",
  annual_mean_heat_load_reduction_w_m2: "W/m²",
};

export function formatLocalHour(hour: number | null | undefined): string {
  if (hour == null || !Number.isFinite(hour)) return "—";
  return `${String(Math.trunc(hour)).padStart(2, "0")}:00`;
}

export function toggleDiurnalHour(hours: number[], hour: number): number[] {
  const exists = hours.includes(hour);
  if (exists) {
    return hours.filter((h) => h !== hour);
  }
  return [...hours, hour].sort((a, b) => a - b);
}

export function validateDiurnalHours(hours: number[]): string | null {
  const unique = Array.from(new Set(hours)).sort((a, b) => a - b);
  if (unique.length !== hours.length) {
    return "Diurnal start hours cannot contain duplicate hours.";
  }
  if (
    unique.length < MIN_DIURNAL_WINDOWS ||
    unique.length > MAX_DIURNAL_WINDOWS
  ) {
    return `Select between ${MIN_DIURNAL_WINDOWS} and ${MAX_DIURNAL_WINDOWS} distinct local start hours.`;
  }
  for (const h of unique) {
    if (!Number.isInteger(h) || h < 0 || h > 23) {
      return `Local start hour ${h} must be between 0 and 23.`;
    }
  }
  return null;
}
