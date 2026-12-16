export const COMPARISON_METRIC_LABELS: Record<string, string> = {
  climate_adaptation_rate_percent: "Adaptation rate (%)",
  exposure_coverage_percent: "Exposure coverage (%)",
  annual_average_skin_improvement_c: "Mean skin cooling (°C)",
  annual_average_core_improvement_c: "Mean core cooling (°C)",
  annual_average_set_improvement_c: "Mean SET* reduction (°C)",
  skin_improvement_p90_c: "P90 skin cooling (°C)",
  skin_excess_degree_hours_avoided: "Skin °C·h above threshold avoided",
  core_excess_degree_hours_avoided: "Core °C·h above threshold avoided",
  rc_core_exceedance_days: "Days with RC peak core above threshold",
  net_comfort_benefit_degree_hours: "All-season net SET* comfort benefit (°C·h)",
  overcooling_degree_hours: "Cool-season overcooling penalty (°C·h)",
};

export const memberLetter = (index: number) => String.fromCharCode(65 + index);