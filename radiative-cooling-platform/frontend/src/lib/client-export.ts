/**
 * Stage 24, 25 & 26 (ADR 0024, ADR 0025, ADR 0026): pure client-side CSV and JSON
 * serializers plus browser file-download helper for interactive views without
 * server-persisted job IDs (/, /simulations/new, /surrogate/sweep, /weather,
 * /weather/compare, /benchmarks/gagge).
 */
import type { GaggeBenchmarkResponse } from "@/types/benchmark";
import type { MetricName } from "@/types/optimization";
import type {
  MaterialInput,
  SimulationResponse,
  WeatherTimeSeries,
} from "@/types/simulation";
import type { MaterialPrediction } from "@/types/surrogate";
import type { WeatherComparisonResponse } from "@/types/weather";

export type FourClimatePreviewExportRow = {
  cityId: string;
  cityName: string;
  climateLabel: string;
  elevationM: number;
  meanSkinCoolingC: number;
  finalSkinCoolingC: number;
  finalCoreCoolingC: number;
  setReductionC: number | null;
  excessAvoidedDegHours: number | null;
};

function csvCell(value: unknown): string {
  if (value === null || value === undefined) return "";
  const text = String(value);
  if (/[",\n\r]/.test(text)) {
    return `"${text.replace(/"/g, '""')}"`;
  }
  return text;
}

export function encodeCsv(headers: string[], rows: unknown[][]): string {
  const lines = [headers.map(csvCell).join(",")];
  for (const row of rows) {
    lines.push(row.map(csvCell).join(","));
  }
  return `${lines.join("\n")}\n`;
}

export function triggerTextDownload(
  filename: string,
  content: string,
  mimeType: "text/csv;charset=utf-8" | "application/json;charset=utf-8",
): void {
  if (typeof window === "undefined" || typeof document === "undefined") return;
  const bomPrefixed = mimeType.startsWith("text/csv") ? `\uFEFF${content}` : content;
  const blob = new Blob([bomPrefixed], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = filename;
  document.body.appendChild(anchor);
  anchor.click();
  document.body.removeChild(anchor);
  URL.revokeObjectURL(url);
}

/** Serialize constant-environment SimulationResponse (/simulations/new) to CSV. */
export function simulationResponseToCsv(result: SimulationResponse): string {
  const headers = [
    "minute",
    "control_core_temperature_c",
    "control_skin_temperature_c",
    "rc_core_temperature_c",
    "rc_skin_temperature_c",
    "control_convection_w_m2",
    "rc_convection_w_m2",
    "control_longwave_w_m2",
    "rc_longwave_w_m2",
    "control_evaporation_w_m2",
    "rc_evaporation_w_m2",
    "control_absorbed_solar_w_m2",
    "rc_absorbed_solar_w_m2",
    "control_skin_wettedness",
    "rc_skin_wettedness",
    "control_clothing_surface_temperature_c",
    "rc_clothing_surface_temperature_c",
    "control_set_temperature_c",
    "rc_set_temperature_c",
    "control_thermal_sensation",
    "rc_thermal_sensation",
    "control_thermal_discomfort",
    "rc_thermal_discomfort",
    "control_cumulative_skin_excess_degree_hours",
    "rc_cumulative_skin_excess_degree_hours",
    "control_cumulative_core_excess_degree_hours",
    "rc_cumulative_core_excess_degree_hours",
  ];

  const rows: unknown[][] = [];
  const count = Math.min(
    result.control.time_series.length,
    result.radiative_cooling.time_series.length,
  );
  for (let i = 0; i < count; i += 1) {
    const c = result.control.time_series[i];
    const r = result.radiative_cooling.time_series[i];
    rows.push([
      c.minute,
      c.core_temperature_c,
      c.skin_temperature_c,
      r.core_temperature_c,
      r.skin_temperature_c,
      c.convection_w_m2,
      r.convection_w_m2,
      c.longwave_radiation_w_m2,
      r.longwave_radiation_w_m2,
      c.evaporation_w_m2,
      r.evaporation_w_m2,
      c.absorbed_solar_w_m2,
      r.absorbed_solar_w_m2,
      c.skin_wettedness ?? "",
      r.skin_wettedness ?? "",
      c.clothing_surface_temperature_c ?? "",
      r.clothing_surface_temperature_c ?? "",
      c.set_temperature_c ?? "",
      r.set_temperature_c ?? "",
      c.thermal_sensation ?? "",
      r.thermal_sensation ?? "",
      c.thermal_discomfort ?? "",
      r.thermal_discomfort ?? "",
      c.cumulative_skin_excess_degree_hours ?? "",
      r.cumulative_skin_excess_degree_hours ?? "",
      c.cumulative_core_excess_degree_hours ?? "",
      r.cumulative_core_excess_degree_hours ?? "",
    ]);
  }
  return encodeCsv(headers, rows);
}

/** Serialize Surrogate Quick Sweep curve + current/fallback physics points (/surrogate/sweep) to CSV. */
export function surrogateSweepToCsv(options: {
  sweepVariable: string;
  targets: MetricName[];
  currentPoint: MaterialPrediction | null;
  verifiedPoint: MaterialPrediction | null;
  sweepPoints: MaterialPrediction[];
}): string {
  const paramKeys = Object.keys(
    options.currentPoint?.parameters ?? options.sweepPoints[0]?.parameters ?? {},
  ).sort();

  const headers = [
    "row_type",
    "sweep_variable",
    "source",
    "within_domain",
    ...paramKeys,
    ...options.targets.flatMap((t) => [
      `${t}_surrogate`,
      `${t}_lower`,
      `${t}_upper`,
      `${t}_physics`,
    ]),
  ];

  const buildRow = (
    rowType: "current_design" | "sweep_grid",
    pred: MaterialPrediction,
    physicsOverride?: MaterialPrediction | null,
  ): unknown[] => [
    rowType,
    options.sweepVariable,
    pred.source,
    pred.within_domain,
    ...paramKeys.map((k) => pred.parameters[k] ?? ""),
    ...options.targets.flatMap((t) => {
      const s = pred.surrogate?.[t];
      const p = physicsOverride?.physics?.[t] ?? pred.physics?.[t];
      return [
        s ? s.value : "",
        s ? s.lower : "",
        s ? s.upper : "",
        p !== undefined ? p : "",
      ];
    }),
  ];

  const rows: unknown[][] = [];
  if (options.currentPoint) {
    rows.push(buildRow("current_design", options.currentPoint, options.verifiedPoint));
  }
  for (const pt of options.sweepPoints) {
    rows.push(buildRow("sweep_grid", pt));
  }
  return encodeCsv(headers, rows);
}

/** Serialize Weather Source Comparison tables (/weather/compare) to CSV. */
export function weatherComparisonToCsv(result: WeatherComparisonResponse): string {
  const headers = [
    "section",
    "city_id",
    "start_date",
    "end_date",
    "source_a",
    "source_b",
    "name",
    "unit_or_method",
    "n",
    "mean_a_or_model",
    "mean_b_or_reference",
    "bias",
    "mae",
    "rmse",
    "pearson_r",
    "note",
  ];
  const [sourceA = "", sourceB = ""] = result.sources;
  const rows: unknown[][] = [];

  for (const v of result.variables) {
    rows.push([
      "variable_agreement",
      result.city.id,
      result.start_date,
      result.end_date,
      sourceA,
      sourceB,
      v.variable,
      v.unit,
      v.n,
      v.mean_a,
      v.mean_b,
      v.bias_b_minus_a,
      v.mae,
      v.rmse,
      v.pearson_r,
      v.note ?? "",
    ]);
  }

  for (const lag of result.ghi_lag) {
    rows.push([
      "ghi_lag",
      result.city.id,
      result.start_date,
      result.end_date,
      sourceA,
      sourceB,
      `lag_${lag.lag_hours}h`,
      "hours",
      lag.n,
      "",
      "",
      "",
      "",
      "",
      lag.pearson_r,
      result.ghi_best_lag_hours === lag.lag_hours ? "best_lag" : "",
    ]);
  }

  for (const sky of result.sky_longwave) {
    rows.push([
      "sky_longwave",
      result.city.id,
      result.start_date,
      result.end_date,
      sky.source,
      result.reference_longwave_source ?? "",
      "downwelling_longwave",
      sky.sky_method,
      sky.n,
      sky.mean_model_w_m2,
      sky.mean_reference_w_m2,
      sky.bias_w_m2,
      "",
      sky.rmse_w_m2,
      sky.pearson_r,
      "W/m^2",
    ]);
  }

  return encodeCsv(headers, rows);
}

/** Stage 25 (ADR 0025): Serialize Gagge Two-Node Benchmark trajectory (/benchmarks/gagge) to CSV. */
export function gaggeBenchmarkToCsv(result: GaggeBenchmarkResponse): string {
  const headers = [
    "minute",
    "prototype_core_temperature_c",
    "reference_core_temperature_c",
    "core_difference_c",
    "prototype_skin_temperature_c",
    "reference_skin_temperature_c",
    "skin_difference_c",
    "prototype_evaporation_w_m2",
    "reference_evaporation_w_m2",
    "evaporation_difference_w_m2",
  ];
  const rows: unknown[][] = result.time_series.map((pt) => [
    pt.minute,
    pt.prototype_core_temperature_c,
    pt.reference_core_temperature_c,
    Number((pt.prototype_core_temperature_c - pt.reference_core_temperature_c).toFixed(6)),
    pt.prototype_skin_temperature_c,
    pt.reference_skin_temperature_c,
    Number((pt.prototype_skin_temperature_c - pt.reference_skin_temperature_c).toFixed(6)),
    pt.prototype_evaporation_w_m2,
    pt.reference_evaporation_w_m2,
    Number((pt.prototype_evaporation_w_m2 - pt.reference_evaporation_w_m2).toFixed(6)),
  ]);
  return encodeCsv(headers, rows);
}

/** Stage 26 (ADR 0026): Serialize Home (/) 4-Climate Physics Preview summary table to CSV. */
export function fourClimatePreviewToCsv(
  candidate: MaterialInput,
  rows: FourClimatePreviewExportRow[],
): string {
  const headers = [
    "city_id",
    "city_name",
    "climate_label",
    "elevation_m",
    "material_name",
    "solar_reflectance",
    "solar_transmittance",
    "infrared_emissivity",
    "infrared_emissivity_window",
    "infrared_emissivity_ground_facing",
    "infrared_transmittance",
    "clothing_insulation_clo",
    "evaporative_resistance_m2pa_w",
    "mean_skin_cooling_c",
    "final_skin_cooling_c",
    "final_core_cooling_c",
    "set_reduction_c",
    "skin_excess_degree_hours_avoided",
  ];
  const dataRows: unknown[][] = rows.map((r) => [
    r.cityId,
    r.cityName,
    r.climateLabel,
    r.elevationM,
    candidate.name,
    candidate.solar_reflectance,
    candidate.solar_transmittance ?? 0,
    candidate.infrared_emissivity,
    candidate.infrared_emissivity_window ?? "",
    candidate.infrared_emissivity_ground_facing ?? "",
    candidate.infrared_transmittance ?? 0,
    candidate.clothing_insulation_clo,
    candidate.evaporative_resistance_m2pa_w ?? "",
    r.meanSkinCoolingC,
    r.finalSkinCoolingC,
    r.finalCoreCoolingC,
    r.setReductionC ?? "",
    r.excessAvoidedDegHours ?? "",
  ]);
  return encodeCsv(headers, dataRows);
}

/** Stage 26 (ADR 0026): Serialize cleaned hourly WeatherTimeSeries (/weather) to CSV. */
export function weatherHistoryToCsv(series: WeatherTimeSeries): string {
  const headers = [
    "timestamp",
    "city_id",
    "source_id",
    "air_temperature_c",
    "relative_humidity_percent",
    "wind_speed_m_s",
    "ghi_w_m2",
    "direct_radiation_w_m2",
    "diffuse_radiation_w_m2",
    "dni_w_m2",
    "cloud_cover_percent",
    "soil_temperature_c",
    "longwave_down_w_m2",
  ];
  const sourceId = series.source.source_id ?? "open_meteo_era5";
  const rows: unknown[][] = series.points.map((pt) => [
    pt.timestamp,
    series.city.id,
    sourceId,
    pt.air_temperature_c,
    pt.relative_humidity_percent,
    pt.wind_speed_m_s,
    pt.ghi_w_m2,
    pt.direct_radiation_w_m2,
    pt.diffuse_radiation_w_m2,
    pt.dni_w_m2,
    pt.cloud_cover_percent ?? "",
    pt.soil_temperature_c ?? "",
    pt.longwave_down_w_m2 ?? "",
  ]);
  return encodeCsv(headers, rows);
}
