/**
 * Stage 23 (ADR 0023): pure helpers and mirrored constants for transient simulation
 * comparison, ASTM G173-03 solar spectral derivation links, and optimization handoff.
 */
import { broadbandEmissivity, outsideWindowEmissivity } from "@/lib/planck";
import type { SimulationSeriesChannel } from "@/types/comparison";
import type { SpectralOpticalDerivation } from "@/types/material";
import type { OptimizationJobDetail } from "@/types/optimization";
import type { MaterialInput, TimeSeriesPoint, WeatherSimulationRequest } from "@/types/simulation";

export const DEFAULT_SKIN_THRESHOLD_C = 35;
export const DEFAULT_CORE_THRESHOLD_C = 38;
export const MIN_COMPARED_SIMULATIONS = 2;
export const MAX_COMPARED_SIMULATIONS = 6;

export const SOLAR_LOWER_UM = 0.28;
export const SOLAR_UPPER_UM = 2.5;
export const MINIMUM_SOLAR_COVERAGE = 0.9;

export const SIMULATION_COMPARISON_METRICS = [
  "average_skin_temperature_improvement_c",
  "final_skin_temperature_improvement_c",
  "final_core_temperature_improvement_c",
  "rc_peak_skin_temperature_c",
  "rc_peak_core_temperature_c",
  "rc_skin_excess_degree_hours",
  "skin_excess_degree_hours_avoided",
  "rc_core_excess_degree_hours",
  "core_excess_degree_hours_avoided",
] as const;

export type SimulationComparisonMetric = (typeof SIMULATION_COMPARISON_METRICS)[number];

export const SIMULATION_METRIC_LABELS: Record<SimulationComparisonMetric, string> = {
  average_skin_temperature_improvement_c: "Mean skin cooling (°C)",
  final_skin_temperature_improvement_c: "Final skin cooling (°C)",
  final_core_temperature_improvement_c: "Final core cooling (°C)",
  rc_peak_skin_temperature_c: "Peak RC skin temperature (°C)",
  rc_peak_core_temperature_c: "Peak RC core temperature (°C)",
  rc_skin_excess_degree_hours: "RC skin excess degree-hours (°C·h)",
  skin_excess_degree_hours_avoided: "Skin excess degree-hours avoided (°C·h)",
  rc_core_excess_degree_hours: "RC core excess degree-hours (°C·h)",
  core_excess_degree_hours_avoided: "Core excess degree-hours avoided (°C·h)",
};

export const SIMULATION_SERIES_OPTIONS: {
  value: SimulationSeriesChannel;
  label: string;
  yAxisTitle: string;
}[] = [
  { value: "rc_skin_temperature_c", label: "RC skin temperature", yAxisTitle: "Skin temperature (°C)" },
  { value: "rc_core_temperature_c", label: "RC core temperature", yAxisTitle: "Core temperature (°C)" },
  { value: "skin_cooling_c", label: "Skin cooling (Control - RC)", yAxisTitle: "Skin cooling (°C)" },
  { value: "core_cooling_c", label: "Core cooling (Control - RC)", yAxisTitle: "Core cooling (°C)" },
  {
    value: "rc_clothing_surface_temperature_c",
    label: "RC clothing surface temperature",
    yAxisTitle: "Clothing surface temperature (°C)",
  },
  {
    value: "rc_longwave_radiation_w_m2",
    label: "RC net longwave heat loss",
    yAxisTitle: "Heat flux (W/m²)",
  },
  {
    value: "rc_evaporation_w_m2",
    label: "RC evaporative heat loss",
    yAxisTitle: "Heat flux (W/m²)",
  },
  {
    value: "rc_absorbed_solar_w_m2",
    label: "RC solar entering system",
    yAxisTitle: "Heat flux (W/m²)",
  },
  {
    value: "control_skin_temperature_c",
    label: "Control skin temperature",
    yAxisTitle: "Skin temperature (°C)",
  },
];

/**
 * Exact piecewise-linear integral of max(0, T(t) - threshold) in degree-hours (°C·h),
 * matching backend app/services/optimization/metrics.py::excess_integral / 60.
 */
export function piecewiseExcessDegreeHours(
  points: Pick<TimeSeriesPoint, "minute" | "skin_temperature_c" | "core_temperature_c">[],
  field: "skin_temperature_c" | "core_temperature_c",
  thresholdC: number,
): number {
  if (points.length < 2) return 0;
  let degreeMinutes = 0;
  for (let i = 0; i < points.length - 1; i += 1) {
    const dt = points[i + 1].minute - points[i].minute;
    if (dt <= 0) continue;
    const y0 = points[i][field] - thresholdC;
    const y1 = points[i + 1][field] - thresholdC;
    if (y0 <= 0 && y1 <= 0) continue;
    if (y0 >= 0 && y1 >= 0) {
      degreeMinutes += 0.5 * (y0 + y1) * dt;
    } else if (y0 > 0 && y1 < 0) {
      const frac = y0 / (y0 - y1);
      degreeMinutes += 0.5 * y0 * (frac * dt);
    } else {
      const frac = -y0 / (y1 - y0);
      degreeMinutes += 0.5 * y1 * ((1 - frac) * dt);
    }
  }
  return degreeMinutes / 60;
}

/** Add or remove a simulation job id while enforcing MAX_COMPARED_SIMULATIONS. */
export function toggleComparedJobId(selected: string[], jobId: string): string[] {
  if (selected.includes(jobId)) {
    return selected.filter((id) => id !== jobId);
  }
  if (selected.length >= MAX_COMPARED_SIMULATIONS) {
    return selected;
  }
  return [...selected, jobId];
}

/** Format "2023-07-15T12:00:00+04:00" or "2023-07-15T12:00:00" for datetime-local input. */
export function toDateTimeLocalInput(iso: string): string {
  const match = /^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2})/.exec(iso);
  return match ? match[1] : iso.slice(0, 16);
}

/**
 * Mirror of backend app/services/optimization/variables.py::candidate_material.
 * Converts virtual infrared_emissivity_outside_window into broadband infrared_emissivity
 * and detaches library version ids so the resolved candidate validates cleanly.
 */
export function applyOptimizationCandidateToMaterial(
  base: MaterialInput,
  parameters: Record<string, number>,
  label = "Optimized RC candidate",
): MaterialInput {
  const copy: MaterialInput = {
    ...base,
    name: label,
    material_version_id: null,
    parameter_sources: null,
    source_type: "derived",
    source_reference: "optimization candidate",
  };

  const hasWindowUpdate = Object.prototype.hasOwnProperty.call(parameters, "infrared_emissivity_window");
  const hasOutsideUpdate = Object.prototype.hasOwnProperty.call(
    parameters,
    "infrared_emissivity_outside_window",
  );

  for (const [key, val] of Object.entries(parameters)) {
    if (key === "infrared_emissivity_outside_window") continue;
    (copy as Record<string, unknown>)[key] = val;
  }

  if (hasWindowUpdate || hasOutsideUpdate) {
    const baseWindow = base.infrared_emissivity_window ?? base.infrared_emissivity;
    const baseOutside =
      base.infrared_emissivity_window != null
        ? outsideWindowEmissivity(base.infrared_emissivity, base.infrared_emissivity_window)
        : base.infrared_emissivity;

    const windowVal = hasWindowUpdate ? parameters.infrared_emissivity_window : baseWindow;
    const outsideVal = hasOutsideUpdate ? parameters.infrared_emissivity_outside_window : baseOutside;
    copy.infrared_emissivity_window = Number(windowVal.toFixed(5));
    copy.infrared_emissivity = Number(broadbandEmissivity(windowVal, outsideVal).toFixed(5));
  }

  return copy;
}

/** Build a ready-to-run WeatherSimulationRequest from a completed OptimizationJobDetail. */
export function optimizationToWeatherSimulationRequest(
  detail: OptimizationJobDetail,
): WeatherSimulationRequest | null {
  if (!detail.result) return null;
  const req = detail.request;
  const month = req.months[0] ?? 7;
  const pad = (n: number) => String(n).padStart(2, "0");
  const startLocal = `${req.year}-${pad(month)}-15T${pad(req.local_start_hour)}:00`;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    req.base_material,
    detail.result.best.parameters,
    `${detail.name} (best candidate)`.slice(0, 100),
  );
  return {
    city_id: req.city_id,
    start_time_local: startLocal,
    duration_minutes: req.duration_minutes,
    output_interval_minutes: req.output_interval_minutes,
    person: req.person,
    control_material: req.control_material,
    rc_material: rcMaterial,
    environment_assumptions: req.environment_assumptions,
  };
}

/** Build the query URL for `/materials/[id]/versions/new` from a SpectralOpticalDerivation. */
export function buildNewVersionHrefFromDerivation(
  materialId: string,
  derivation: SpectralOpticalDerivation,
): string | null {
  if (!derivation.usable || Object.keys(derivation.derived_fields).length === 0) {
    return null;
  }
  const params = new URLSearchParams({
    from_version: String(derivation.version_number),
    t: String(derivation.temperature_k),
  });
  const fields = derivation.derived_fields;
  if (fields.solar_reflectance != null) {
    params.set("solar_reflectance", fields.solar_reflectance.toFixed(4));
  }
  if (fields.solar_transmittance != null) {
    params.set("solar_transmittance", fields.solar_transmittance.toFixed(4));
  }
  if (fields.infrared_emissivity_window != null) {
    params.set("ir_window", fields.infrared_emissivity_window.toFixed(4));
  }
  if (fields.infrared_emissivity != null) {
    params.set("ir_broadband", fields.infrared_emissivity.toFixed(4));
  }
  if (fields.infrared_transmittance != null) {
    params.set("ir_transmittance", fields.infrared_transmittance.toFixed(4));
  }
  return `/materials/${materialId}/versions/new?${params.toString()}`;
}
