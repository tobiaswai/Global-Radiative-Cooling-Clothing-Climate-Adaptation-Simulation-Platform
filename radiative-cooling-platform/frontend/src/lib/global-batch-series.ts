import {
  MAX_SERIES_YEARS,
  MIN_SERIES_YEARS,
  type SeriesMetricKey,
} from "@/types/global-batch";

export const CANDIDATE_SERIES_YEARS = [
  2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025,
] as const;

export const SERIES_METRIC_LABELS: Record<SeriesMetricKey, string> = {
  annual_average_skin_improvement_c: "Mean Skin Cooling",
  annual_average_set_improvement_c: "Mean SET* Cooling",
  climate_adaptation_rate_percent: "Climate Adaptation Rate",
  skin_excess_degree_hours_avoided: "Skin Excess Degree-Hours Avoided",
  net_comfort_benefit_degree_hours: "Net SET* Comfort Benefit",
  overcooling_degree_hours: "Cold Overcooling Penalty",
};

export const SERIES_METRIC_UNITS: Record<SeriesMetricKey, string> = {
  annual_average_skin_improvement_c: "°C",
  annual_average_set_improvement_c: "°C",
  climate_adaptation_rate_percent: "%",
  skin_excess_degree_hours_avoided: "°C·h",
  net_comfort_benefit_degree_hours: "°C·h",
  overcooling_degree_hours: "°C·h",
};

export function toggleSeriesYear(years: number[], year: number): number[] {
  const exists = years.includes(year);
  if (exists) {
    return years.filter((y) => y !== year);
  }
  return [...years, year].sort((a, b) => a - b);
}

export function validateSeriesYears(
  years: number[],
  startMonth: number,
  endMonth: number,
): string | null {
  const unique = Array.from(new Set(years)).sort((a, b) => a - b);
  if (unique.length !== years.length) {
    return "Series years cannot contain duplicate calendar years.";
  }
  if (unique.length < MIN_SERIES_YEARS || unique.length > MAX_SERIES_YEARS) {
    return `Select between ${MIN_SERIES_YEARS} and ${MAX_SERIES_YEARS} distinct calendar years.`;
  }
  for (const y of unique) {
    if (!Number.isInteger(y) || y < 1940 || y > 2100) {
      return `Year ${y} must be between 1940 and 2100.`;
    }
  }
  if (startMonth > endMonth && unique[unique.length - 1] >= 2100) {
    return "Cross-year seasonal span requires all years < 2100.";
  }
  return null;
}
