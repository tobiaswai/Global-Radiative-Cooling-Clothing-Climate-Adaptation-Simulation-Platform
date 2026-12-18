/**
 * Stage 29 (ADR 0029): Pure helpers for 2D Contour / Heatmap Surrogate Sweeps,
 * variable-bound clamping when loading Literature Presets or Material Library
 * garments, and 2D CSV grid export.
 */
import type { DecisionVariable, MetricName } from "@/types/optimization";
import type { MaterialPrediction } from "@/types/surrogate";

export const FOUR_LITERATURE_ARCHETYPE_SLUGS = [
  "conventional-white-cotton",
  "nanope-ir-transparent",
  "tio2-pla-ptfe-metafabric",
  "selective-mir-window-emitter",
] as const;

/** 1 + 21*21 = 442 <= MAX_PREDICTION_MATERIALS (500). */
export const SWEEP_2D_FAST_RESOLUTION = 21;

/** 1 + 7*7 = 50 <= PHYSICS_LIMIT_PER_REQUEST (64). */
export const SWEEP_2D_FALLBACK_RESOLUTION = 7;

export function linspace2D(lower: number, upper: number, count: number): number[] {
  if (count <= 1) return [lower];
  return Array.from({ length: count }, (_, i) =>
    Number((lower + ((upper - lower) * i) / (count - 1)).toFixed(6)),
  );
}

/**
 * Clamp projected garment parameters into the surrogate model's [lower, upper]
 * training domain so loaded presets never fail out-of-range checks unintentionally.
 */
export function clampToVariableBounds(
  parameters: Record<string, number>,
  variables: readonly DecisionVariable[],
): { clamped: Record<string, number>; clampedNames: string[] } {
  const clamped: Record<string, number> = { ...parameters };
  const clampedNames: string[] = [];
  for (const v of variables) {
    const raw = parameters[v.name];
    if (typeof raw !== "number" || !Number.isFinite(raw)) continue;
    if (raw < v.lower - 1e-9) {
      clamped[v.name] = v.lower;
      clampedNames.push(v.name);
    } else if (raw > v.upper + 1e-9) {
      clamped[v.name] = v.upper;
      clampedNames.push(v.name);
    }
  }
  return { clamped, clampedNames };
}

export function build2DSweepGrid(options: {
  baseParameters: Record<string, number>;
  xVar: DecisionVariable;
  yVar: DecisionVariable;
  resolution: number;
}): {
  xValues: number[];
  yValues: number[];
  materials: Record<string, number>[];
} {
  const res = Math.max(2, Math.trunc(options.resolution));
  const xValues = linspace2D(options.xVar.lower, options.xVar.upper, res);
  const yValues = linspace2D(options.yVar.lower, options.yVar.upper, res);
  const materials: Record<string, number>[] = [];

  for (const y of yValues) {
    for (const x of xValues) {
      materials.push({
        ...options.baseParameters,
        [options.xVar.name]: x,
        [options.yVar.name]: y,
      });
    }
  }

  return { xValues, yValues, materials };
}

export type Best2DCell = {
  xIndex: number;
  yIndex: number;
  x: number;
  y: number;
  value: number;
  parameters: Record<string, number>;
};

const LOWER_IS_BETTER_TARGETS = new Set<MetricName>([
  "mean_skin_temperature_c",
  "peak_skin_temperature_c",
  "peak_core_temperature_c",
  "skin_exceedance_fraction",
  "core_exceedance_fraction",
  "skin_excess_degree_hours",
  "core_excess_degree_hours",
  "mean_set_temperature_c",
  "peak_set_temperature_c",
  "set_discomfort_degree_hours",
  "set_cold_degree_hours",
  "mean_environmental_heat_load_w_m2",
  "mean_sweat_loss_g",
  "peak_dehydration_percent",
]);

export function extractPredictionMetric(
  prediction: MaterialPrediction | undefined,
  target: MetricName,
): number | null {
  if (!prediction || !prediction.valid) return null;
  if (prediction.source === "physics" && prediction.physics?.[target] !== undefined) {
    const val = prediction.physics[target];
    return typeof val === "number" && Number.isFinite(val) ? val : null;
  }
  const sur = prediction.surrogate?.[target]?.value;
  if (typeof sur === "number" && Number.isFinite(sur)) return sur;
  const phy = prediction.physics?.[target];
  return typeof phy === "number" && Number.isFinite(phy) ? phy : null;
}

export function reshape2DSweepMatrix(options: {
  predictions: readonly MaterialPrediction[];
  xValues: readonly number[];
  yValues: readonly number[];
  target: MetricName;
}): {
  z: (number | null)[][];
  validCount: number;
  invalidCount: number;
  bestCell: Best2DCell | null;
} {
  const { predictions, xValues, yValues, target } = options;
  const nx = xValues.length;
  const ny = yValues.length;
  const z: (number | null)[][] = [];
  const minimize = LOWER_IS_BETTER_TARGETS.has(target);

  let validCount = 0;
  let invalidCount = 0;
  let bestCell: Best2DCell | null = null;

  for (let iy = 0; iy < ny; iy += 1) {
    const row: (number | null)[] = [];
    for (let ix = 0; ix < nx; ix += 1) {
      const idx = iy * nx + ix;
      const pred = predictions[idx];
      if (!pred || !pred.valid) {
        invalidCount += 1;
        row.push(null);
        continue;
      }
      const val = extractPredictionMetric(pred, target);
      if (val === null) {
        row.push(null);
        continue;
      }
      validCount += 1;
      row.push(val);
      if (
        bestCell === null ||
        (minimize ? val < bestCell.value : val > bestCell.value)
      ) {
        bestCell = {
          xIndex: ix,
          yIndex: iy,
          x: xValues[ix],
          y: yValues[iy],
          value: val,
          parameters: pred.parameters,
        };
      }
    }
    z.push(row);
  }

  return { z, validCount, invalidCount, bestCell };
}

function csvCell(v: string | number | boolean | null | undefined): string {
  if (v === null || v === undefined) return "";
  const s = String(v);
  if (/[",\n\r]/.test(s)) {
    return `"${s.replace(/"/g, '""')}"`;
  }
  return s;
}

export function sweep2DToCsv(options: {
  xName: string;
  yName: string;
  target: MetricName;
  xValues: readonly number[];
  yValues: readonly number[];
  predictions: readonly MaterialPrediction[];
}): string {
  const { xName, yName, target, xValues, yValues, predictions } = options;
  const header = [
    xName,
    yName,
    "valid",
    "source",
    "within_domain",
    `${target}_value`,
    `${target}_surrogate_lower`,
    `${target}_surrogate_upper`,
    `${target}_physics`,
    "message",
  ];
  const lines = [header.join(",")];
  const nx = xValues.length;
  for (let iy = 0; iy < yValues.length; iy += 1) {
    for (let ix = 0; ix < nx; ix += 1) {
      const pred = predictions[iy * nx + ix];
      const sur = pred?.surrogate?.[target];
      const phy = pred?.physics?.[target];
      const val = extractPredictionMetric(pred, target);
      lines.push(
        [
          csvCell(xValues[ix]),
          csvCell(yValues[iy]),
          csvCell(pred?.valid ?? false),
          csvCell(pred?.source ?? "none"),
          csvCell(pred?.within_domain ?? false),
          csvCell(val),
          csvCell(sur?.lower ?? null),
          csvCell(sur?.upper ?? null),
          csvCell(phy ?? null),
          csvCell(pred?.message ?? null),
        ].join(","),
      );
    }
  }
  return lines.join("\n");
}
