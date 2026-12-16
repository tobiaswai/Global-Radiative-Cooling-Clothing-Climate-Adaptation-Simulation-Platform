/**
 * Stage 23–24 (ADR 0023 / ADR 0024): pure helpers and mirrored constants for
 * transient simulation comparison, ASTM G173-03 solar spectral derivation links,
 * literature preset conversion, and closed-loop discovery-to-simulation handoffs.
 */
import { broadbandEmissivity, outsideWindowEmissivity } from "@/lib/planck";
import type { SimulationSeriesChannel } from "@/types/comparison";
import type { GlobalBatchCreate } from "@/types/global-batch";
import type {
  MaterialCreate,
  MaterialMode,
  MaterialPresetItem,
  SpectralOpticalDerivation,
} from "@/types/material";
import type { OptimizationJobDetail } from "@/types/optimization";
import type { RobustnessStudyDetail } from "@/types/robustness";
import type { MaterialInput, TimeSeriesPoint, WeatherSimulationRequest } from "@/types/simulation";
import type { ScreeningDetail, SurrogateModelContext } from "@/types/surrogate";

export const DEFAULT_SKIN_THRESHOLD_C = 35;
export const DEFAULT_CORE_THRESHOLD_C = 38;
export const MIN_COMPARED_SIMULATIONS = 2;
export const MAX_COMPARED_SIMULATIONS = 16;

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
  "rc_final_set_temperature_c",
  "final_set_temperature_improvement_c",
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
  rc_final_set_temperature_c: "RC final SET* (°C)",
  final_set_temperature_improvement_c: "Final SET* reduction (°C)",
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
    value: "rc_set_temperature_c",
    label: "RC Standard Effective Temperature (SET*)",
    yAxisTitle: "SET* (°C)",
  },
  {
    value: "rc_thermal_sensation",
    label: "RC thermal sensation (TSENS)",
    yAxisTitle: "TSENS (-5 to +5)",
  },
  {
    value: "rc_thermal_discomfort",
    label: "RC thermal discomfort (Gagge DISC)",
    yAxisTitle: "DISC (-5 to +5)",
  },
  {
    value: "rc_cumulative_skin_excess_degree_hours",
    label: "RC cumulative skin excess degree-hours",
    yAxisTitle: "Cumulative skin excess (°C·h)",
  },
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
  {
    value: "control_core_temperature_c",
    label: "Control core temperature",
    yAxisTitle: "Core temperature (°C)",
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

/** Convert a built-in MaterialPresetItem into a simulation form MaterialInput. */
export function materialPresetToInput(preset: MaterialPresetItem): MaterialInput {
  const v = preset.initial_version;
  return {
    name: preset.name.slice(0, 100),
    clothing_insulation_clo: v.clothing_insulation_clo,
    evaporative_resistance_m2pa_w: v.evaporative_resistance_m2pa_w,
    clothing_area_factor: v.clothing_area_factor,
    solar_reflectance: v.solar_reflectance,
    solar_transmittance: v.solar_transmittance,
    infrared_emissivity: v.infrared_emissivity,
    infrared_emissivity_window: v.infrared_emissivity_window ?? null,
    infrared_emissivity_ground_facing: v.infrared_emissivity_ground_facing ?? null,
    infrared_transmittance: v.infrared_transmittance,
    projected_solar_area_factor: v.projected_solar_area_factor,
    material_version_id: null,
    source_type: v.source_type,
    source_reference: v.source_reference,
    parameter_sources: v.parameter_sources ?? null,
  };
}

/**
 * Stage 29 (ADR 0029): Project a MaterialInput onto the decision-variable space
 * of a surrogate model or Climate Atlas, deriving virtual infrared_emissivity_outside_window
 * via Planck 8-13 um window decomposition when needed.
 */
export function materialToVariableParameters(
  material: MaterialInput,
  variableNames: readonly string[],
): Record<string, number> {
  const windowEps = material.infrared_emissivity_window ?? material.infrared_emissivity;
  const outsideEps =
    material.infrared_emissivity_window != null
      ? outsideWindowEmissivity(material.infrared_emissivity, material.infrared_emissivity_window)
      : material.infrared_emissivity;

  const allValues: Record<string, number> = {
    solar_reflectance: material.solar_reflectance,
    solar_transmittance: material.solar_transmittance,
    infrared_emissivity: material.infrared_emissivity,
    infrared_emissivity_window: Number(windowEps.toFixed(5)),
    infrared_emissivity_outside_window: Number(Math.min(1, Math.max(0, outsideEps)).toFixed(5)),
    infrared_transmittance: material.infrared_transmittance ?? 0,
    clothing_insulation_clo: material.clothing_insulation_clo,
    evaporative_resistance_m2pa_w:
      material.evaporative_resistance_m2pa_w ??
      Number(((0.155 / (0.0165 * 0.34)) * material.clothing_insulation_clo).toFixed(2)),
    infrared_emissivity_ground_facing:
      material.infrared_emissivity_ground_facing ?? material.infrared_emissivity,
  };

  if (variableNames.length === 0) {
    return {
      solar_reflectance: material.solar_reflectance,
      infrared_emissivity: material.infrared_emissivity,
    };
  }
  const out: Record<string, number> = {};
  for (const name of variableNames) {
    if (name in allValues) {
      out[name] = allValues[name];
    }
  }
  return out;
}

/** Effective target city IDs of a single-city or multi-city optimization request (Stage 29). */
export function effectiveOptimizationCityIds(req: {
  city_id: string;
  city_ids?: readonly string[] | null;
}): string[] {
  if (req.city_ids && req.city_ids.length > 0) {
    return [...req.city_ids];
  }
  return [req.city_id];
}

/** Human-readable city label for single-city or multi-city optimization jobs (Stage 29). */
export function formatOptimizationCities(job: {
  city_id: string;
  city_ids?: readonly string[] | null;
  city_aggregation?: string | null;
}): string {
  const ids = effectiveOptimizationCityIds(job);
  if (ids.length <= 1) return ids[0] ?? job.city_id;
  const agg = job.city_aggregation === "worst_case" ? "worst-case" : "mean";
  return `${ids[0]} +${ids.length - 1} cities (${agg})`;
}

/**
 * Infer the tightest contiguous [startMonth, endMonth] span on the 12-month circle,
 * preserving cross-year Southern Hemisphere windows such as [12, 1, 2] -> { startMonth: 12, endMonth: 2 }.
 */
export function inferContiguousMonthSpan(months: readonly number[]): {
  startMonth: number;
  endMonth: number;
} {
  const unique = [...new Set(months.filter((m) => m >= 1 && m <= 12))].sort((a, b) => a - b);
  if (unique.length === 0 || unique.length === 12) {
    return { startMonth: 1, endMonth: 12 };
  }
  if (unique.length === 1) {
    return { startMonth: unique[0], endMonth: unique[0] };
  }
  let bestGap = -1;
  let bestGapIndex = 0;
  for (let i = 0; i < unique.length; i += 1) {
    const current = unique[i];
    const next = i + 1 < unique.length ? unique[i + 1] : unique[0] + 12;
    const gap = next - current;
    // Tie-break in favor of wrap-around index (unique.length - 1) so [1..6] keeps start=1, end=6.
    if (gap > bestGap || (gap === bestGap && i === unique.length - 1)) {
      bestGap = gap;
      bestGapIndex = i;
    }
  }
  const startMonth = unique[(bestGapIndex + 1) % unique.length];
  const endMonth = unique[bestGapIndex];
  return { startMonth, endMonth };
}

/**
 * Mirror of backend resolve_season_year_months validation for cross_year=true (Stage 30):
 * requires a contiguous wrap-around seasonal subset containing both Dec (12) and Jan (1).
 */
export function isValidCrossYearMonths(months: readonly number[]): boolean {
  const unique = [...new Set(months.filter((m) => m >= 1 && m <= 12))].sort((a, b) => a - b);
  if (unique.length >= 12 || !unique.includes(12) || !unique.includes(1)) {
    return false;
  }
  const unselected: number[] = [];
  for (let m = 1; m <= 12; m += 1) {
    if (!unique.includes(m)) unselected.push(m);
  }
  return (
    unselected.length > 0 &&
    unselected.length === unselected[unselected.length - 1] - unselected[0] + 1
  );
}

/** Resolve the chronological first month of a single-year or cross-year seasonal request. */
export function firstChronologicalMonth(
  months: readonly number[],
  crossYear?: boolean | null,
): number {
  if (crossYear && isValidCrossYearMonths(months)) {
    return inferContiguousMonthSpan(months).startMonth;
  }
  return months[0] ?? 7;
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
  const month = firstChronologicalMonth(req.months, req.cross_year);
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

/** Build a WeatherSimulationRequest from a Surrogate Sweep selection + SurrogateModelContext (Stage 24). */
export function surrogateSweepToWeatherSimulationRequest(
  context: SurrogateModelContext,
  options: {
    cityId?: string | null;
    sampleDate?: string | null;
    parameters: Record<string, number>;
    label?: string;
  },
): WeatherSimulationRequest {
  const pad = (n: number) => String(n).padStart(2, "0");
  const cityId = options.cityId || context.city_ids[0] || "dubai";
  const month = context.months[0] ?? 7;
  const datePart =
    options.sampleDate && /^\d{4}-\d{2}-\d{2}$/.test(options.sampleDate)
      ? options.sampleDate
      : `${context.year}-${pad(month)}-15`;
  const startLocal = `${datePart}T${pad(context.local_start_hour)}:00`;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    context.base_material,
    options.parameters,
    (options.label ?? `${context.name} (sweep candidate)`).slice(0, 100),
  );
  return {
    city_id: cityId,
    start_time_local: startLocal,
    duration_minutes: context.duration_minutes,
    output_interval_minutes: context.output_interval_minutes,
    person: context.person,
    control_material: context.control_material,
    rc_material: rcMaterial,
    environment_assumptions: context.environment_assumptions,
  };
}

/** Build a WeatherSimulationRequest from a completed ScreeningDetail + SurrogateModelContext (Stage 24). */
export function screeningToWeatherSimulationRequest(
  screening: ScreeningDetail,
  context: SurrogateModelContext,
): WeatherSimulationRequest | null {
  const recommended = screening.result?.recommended;
  if (!recommended) return null;
  const pad = (n: number) => String(n).padStart(2, "0");
  const cityId = screening.request.city_ids[0] ?? context.city_ids[0] ?? "dubai";
  const month = firstChronologicalMonth(
    screening.request.months.length > 0 ? screening.request.months : context.months,
    screening.request.cross_year,
  );
  const sampleDate = `${screening.request.year}-${pad(month)}-15`;
  return surrogateSweepToWeatherSimulationRequest(context, {
    cityId,
    sampleDate,
    parameters: recommended.parameters,
    label: `${screening.name} (rank-1 candidate)`,
  });
}

/** Build a WeatherSimulationRequest from a completed RobustnessStudyDetail (Stage 24). */
export function robustnessToWeatherSimulationRequest(
  study: RobustnessStudyDetail,
): WeatherSimulationRequest | null {
  if (!study.result) return null;
  const cross = study.result.cross_evaluation;
  let chosenParams: Record<string, number> | null = null;
  let tag = "robust candidate";

  if (cross?.robust_design && cross.design_parameters[cross.robust_design]) {
    chosenParams = cross.design_parameters[cross.robust_design];
    tag = `robust: ${cross.robust_design}`;
  } else {
    const firstCompleted = study.result.outcomes.find(
      (o) => Object.keys(o.best_parameters).length > 0,
    );
    if (firstCompleted) {
      chosenParams = firstCompleted.best_parameters;
      tag = `${firstCompleted.key} optimum`;
    }
  }
  if (!chosenParams) return null;

  const base = study.request.base;
  const pad = (n: number) => String(n).padStart(2, "0");
  const month = firstChronologicalMonth(base.months, base.cross_year);
  const startLocal = `${base.year}-${pad(month)}-15T${pad(base.local_start_hour)}:00`;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    base.base_material,
    chosenParams,
    `${study.name} (${tag})`.slice(0, 100),
  );
  return {
    city_id: base.city_id,
    start_time_local: startLocal,
    duration_minutes: base.duration_minutes,
    output_interval_minutes: base.output_interval_minutes,
    person: base.person,
    control_material: base.control_material,
    rc_material: rcMaterial,
    environment_assumptions: base.environment_assumptions,
  };
}

/** Slugify a candidate material name into a valid MaterialCreate slug. */
export function slugifyMaterialName(name: string, suffix?: string): string {
  const base = name
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 160)
    .replace(/-+$/g, "");
  const root = base || "derived-rc-candidate";
  return suffix ? `${root}-${suffix}` : root;
}

/** Build a persistent MaterialCreate payload from a base MaterialInput and candidate parameters (Stage 24). */
export function candidateToMaterialCreate(options: {
  baseMaterial: MaterialInput;
  parameters: Record<string, number>;
  name: string;
  slug: string;
  sourceReference: string;
  description?: string | null;
}): MaterialCreate {
  const resolved = applyOptimizationCandidateToMaterial(
    options.baseMaterial,
    options.parameters,
    options.name.slice(0, 100),
  );
  const irTrans = resolved.infrared_transmittance ?? 0;
  let mode: MaterialMode = "opaque_emitter";
  if (irTrans > 0.2) {
    mode = "infrared_transparent";
  } else if (
    resolved.infrared_emissivity_window != null ||
    resolved.infrared_emissivity_ground_facing != null
  ) {
    mode = "hybrid";
  }

  return {
    name: options.name.trim(),
    slug: options.slug.trim(),
    description: options.description ?? `Derived from ${options.sourceReference}`,
    institution: "Platform Closed-Loop Design",
    initial_version: {
      mode,
      clothing_insulation_clo: resolved.clothing_insulation_clo,
      clothing_area_factor: resolved.clothing_area_factor ?? null,
      evaporative_resistance_m2pa_w: resolved.evaporative_resistance_m2pa_w ?? null,
      solar_reflectance: resolved.solar_reflectance,
      solar_transmittance: resolved.solar_transmittance,
      infrared_emissivity: resolved.infrared_emissivity,
      infrared_emissivity_window: resolved.infrared_emissivity_window ?? null,
      infrared_emissivity_ground_facing: resolved.infrared_emissivity_ground_facing ?? null,
      infrared_transmittance: irTrans,
      projected_solar_area_factor: resolved.projected_solar_area_factor,
      areal_density_g_m2: null,
      specific_heat_j_kgk: null,
      source_type: "derived",
      source_reference: options.sourceReference,
      notes: `Closed-loop candidate parameters: ${Object.entries(options.parameters)
        .map(([k, v]) => `${k}=${v.toFixed(4)}`)
        .join(", ")}`,
      parameter_sources: Object.fromEntries(
        Object.keys(options.parameters)
          .filter((k) => k !== "infrared_emissivity_outside_window")
          .map((k) => [
            k,
            {
              source_type: "derived" as const,
              reference: options.sourceReference,
            },
          ]),
      ),
    },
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
  if (derivation.material_version_id && derivation.material_version_id !== "preview") {
    params.set("from_version_id", derivation.material_version_id);
  }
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

/**
 * Stage 27 (ADR 0027): Closed-loop converters mapping completed inverse-design
 * optimizations, surrogate screenings, parameter sweeps, and robustness studies
 * directly into ready-to-submit multi-city GlobalBatchCreate requests.
 */
export function optimizationToGlobalBatchCreate(
  base: GlobalBatchCreate,
  detail: OptimizationJobDetail,
  allCityIds: string[],
): GlobalBatchCreate | null {
  if (!detail.result) return null;
  const req = detail.request;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    req.base_material,
    detail.result.best.parameters,
    `${detail.name} (best candidate)`.slice(0, 100),
  );
  const { startMonth, endMonth } = inferContiguousMonthSpan(req.months);
  const targetCities = effectiveOptimizationCityIds(req);
  return {
    ...base,
    name: `Global confirmation: ${detail.name}`.slice(0, 200),
    city_ids: allCityIds.length > 0 ? allCityIds : targetCities,
    year: req.year,
    start_month: startMonth,
    end_month: endMonth,
    local_start_hour: req.local_start_hour,
    duration_minutes: req.duration_minutes,
    skin_threshold_c: req.skin_threshold_c,
    core_threshold_c: req.core_threshold_c,
    person: req.person,
    control_material: req.control_material,
    rc_material: rcMaterial,
    environment_assumptions: req.environment_assumptions,
  };
}

export function surrogateSweepToGlobalBatchCreate(
  base: GlobalBatchCreate,
  context: SurrogateModelContext,
  parameters: Record<string, number>,
  allCityIds: string[],
): GlobalBatchCreate {
  const rcMaterial = applyOptimizationCandidateToMaterial(
    context.base_material,
    parameters,
    `${context.name} (sweep candidate)`.slice(0, 100),
  );
  const { startMonth, endMonth } = inferContiguousMonthSpan(context.months);
  return {
    ...base,
    name: `Global confirmation: ${context.name} sweep`.slice(0, 200),
    city_ids: allCityIds.length > 0 ? allCityIds : context.city_ids,
    year: context.year,
    start_month: startMonth,
    end_month: endMonth,
    local_start_hour: context.local_start_hour,
    duration_minutes: context.duration_minutes,
    skin_threshold_c: context.skin_threshold_c,
    core_threshold_c: context.core_threshold_c,
    person: context.person,
    control_material: context.control_material,
    rc_material: rcMaterial,
    environment_assumptions: context.environment_assumptions,
  };
}

export function screeningToGlobalBatchCreate(
  base: GlobalBatchCreate,
  screening: ScreeningDetail,
  context: SurrogateModelContext,
  allCityIds: string[],
): GlobalBatchCreate | null {
  const recommended = screening.result?.recommended;
  if (!recommended) return null;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    context.base_material,
    recommended.parameters,
    `${screening.name} (rank-1 candidate)`.slice(0, 100),
  );
  const { startMonth, endMonth } = inferContiguousMonthSpan(screening.request.months);
  return {
    ...base,
    name: `Global confirmation: ${screening.name}`.slice(0, 200),
    city_ids: allCityIds.length > 0 ? allCityIds : screening.request.city_ids,
    year: screening.request.year,
    start_month: startMonth,
    end_month: endMonth,
    local_start_hour: context.local_start_hour,
    duration_minutes: context.duration_minutes,
    skin_threshold_c: context.skin_threshold_c,
    core_threshold_c: context.core_threshold_c,
    person: context.person,
    control_material: context.control_material,
    rc_material: rcMaterial,
    environment_assumptions: context.environment_assumptions,
  };
}

export function robustnessToGlobalBatchCreate(
  base: GlobalBatchCreate,
  study: RobustnessStudyDetail,
  allCityIds: string[],
): GlobalBatchCreate | null {
  const simReq = robustnessToWeatherSimulationRequest(study);
  if (!simReq) return null;
  const baseOpt = study.request.base;
  const { startMonth, endMonth } = inferContiguousMonthSpan(baseOpt.months);
  const targetCities = effectiveOptimizationCityIds(baseOpt);
  return {
    ...base,
    name: `Global confirmation: ${study.name}`.slice(0, 200),
    city_ids: allCityIds.length > 0 ? allCityIds : targetCities,
    year: baseOpt.year,
    start_month: startMonth,
    end_month: endMonth,
    local_start_hour: baseOpt.local_start_hour,
    duration_minutes: baseOpt.duration_minutes,
    skin_threshold_c: baseOpt.skin_threshold_c,
    core_threshold_c: baseOpt.core_threshold_c,
    person: simReq.person,
    control_material: simReq.control_material,
    rc_material: simReq.rc_material,
    environment_assumptions: simReq.environment_assumptions ?? base.environment_assumptions,
  };
}
