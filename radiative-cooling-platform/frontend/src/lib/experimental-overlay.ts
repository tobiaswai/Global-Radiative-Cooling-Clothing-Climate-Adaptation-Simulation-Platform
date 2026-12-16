/**
 * Stage 29 (ADR 0029): Optional External Experimental / Thermal-Manikin CSV
 * Time-Series Overlay & Bias Calibration Evaluator (sysetm_requirement.md §6).
 *
 * Pure client-side mathematics: requires zero proprietary data to operate, while
 * allowing labs with thermal-manikin or climate-chamber CSV logs to quantify
 * MAE, RMSE, Mean Bias (Sim - Exp), and constant bias-offset calibration curves.
 */

export type OverlayChannel =
  | "skin_temperature_c"
  | "core_temperature_c"
  | "set_temperature_c";

export const OVERLAY_CHANNEL_LABELS: Record<OverlayChannel, string> = {
  skin_temperature_c: "Mean Skin Temperature T_sk (°C)",
  core_temperature_c: "Core Temperature T_cr (°C)",
  set_temperature_c: "Standard Effective Temperature SET* (°C)",
};

export type OverlaySimPoint = {
  minute: number;
  skin_temperature_c: number;
  core_temperature_c: number;
  set_temperature_c?: number | null;
};

export type OverlayScenario = {
  key: string;
  label: string;
  points: OverlaySimPoint[];
};

export type ExperimentalPoint = {
  minute: number;
  skin_temperature_c: number | null;
  core_temperature_c: number | null;
  set_temperature_c: number | null;
};

export type ParseExperimentalCsvResult = {
  rows: ExperimentalPoint[];
  availableChannels: OverlayChannel[];
  warnings: string[];
  error: string | null;
};

export type CalibrationPair = {
  minute: number;
  experimental: number;
  simulated: number;
  /** simulated - experimental (°C) */
  error: number;
  /** simulated - meanBias (°C) */
  biasCorrected: number;
};

export type ChannelCalibrationSummary = {
  channel: OverlayChannel;
  count: number;
  mae: number;
  rmse: number;
  /** mean(simulated - experimental) in °C */
  meanBias: number;
  maxAbsError: number;
  biasCorrectedRmse: number;
  pearsonR: number | null;
  pairs: CalibrationPair[];
};

const HEADER_ALIASES: Record<"minute" | OverlayChannel, readonly string[]> = {
  minute: ["minute", "minutes", "time_min", "time_minutes", "t_min", "time"],
  skin_temperature_c: [
    "skin_temperature_c",
    "t_skin_c",
    "tskin_c",
    "t_sk_c",
    "t_sk",
    "skin_c",
    "skin_temp_c",
  ],
  core_temperature_c: [
    "core_temperature_c",
    "t_core_c",
    "tcore_c",
    "t_cr_c",
    "t_cr",
    "core_c",
    "core_temp_c",
  ],
  set_temperature_c: [
    "set_temperature_c",
    "set_c",
    "set_star_c",
    "set*",
    "set_temp_c",
  ],
};

function detectDelimiter(headerLine: string): string {
  if (headerLine.includes("\t")) return "\t";
  if (headerLine.includes(";") && !headerLine.includes(",")) return ";";
  return ",";
}

function normalizeHeader(raw: string): string {
  return raw.trim().replace(/^["']|["']$/g, "").toLowerCase();
}

function parseOptionalNumber(raw: string | undefined): number | null {
  if (raw === undefined) return null;
  const trimmed = raw.trim().replace(/^["']|["']$/g, "");
  if (!trimmed) return null;
  const n = Number(trimmed);
  return Number.isFinite(n) ? n : null;
}

export function parseExperimentalCsv(csvText: string): ParseExperimentalCsvResult {
  const lines = csvText
    .replace(/^\uFEFF/, "")
    .split(/\r?\n/)
    .map((l) => l.trim())
    .filter((l) => l.length > 0 && !l.startsWith("#"));

  if (lines.length < 2) {
    return {
      rows: [],
      availableChannels: [],
      warnings: [],
      error: "Provide a CSV header row and at least one timestamped measurement row.",
    };
  }

  const delimiter = detectDelimiter(lines[0]);
  const headers = lines[0].split(delimiter).map(normalizeHeader);

  const findColumn = (aliases: readonly string[]): number =>
    headers.findIndex((h) => aliases.includes(h));

  const minuteCol = findColumn(HEADER_ALIASES.minute);
  const skinCol = findColumn(HEADER_ALIASES.skin_temperature_c);
  const coreCol = findColumn(HEADER_ALIASES.core_temperature_c);
  const setCol = findColumn(HEADER_ALIASES.set_temperature_c);

  if (minuteCol < 0) {
    return {
      rows: [],
      availableChannels: [],
      warnings: [],
      error:
        "Missing time column. Expected a header named 'minute' (or 'time_min').",
    };
  }
  if (skinCol < 0 && coreCol < 0 && setCol < 0) {
    return {
      rows: [],
      availableChannels: [],
      warnings: [],
      error:
        "Missing measured temperature column. Include at least one of 'skin_temperature_c', 'core_temperature_c', or 'set_temperature_c'.",
    };
  }

  const warnings: string[] = [];
  const rows: ExperimentalPoint[] = [];
  let skippedRows = 0;

  for (let i = 1; i < lines.length; i += 1) {
    const cells = lines[i].split(delimiter);
    const minute = parseOptionalNumber(cells[minuteCol]);
    if (minute === null || minute < 0) {
      skippedRows += 1;
      continue;
    }
    const skin = skinCol >= 0 ? parseOptionalNumber(cells[skinCol]) : null;
    const core = coreCol >= 0 ? parseOptionalNumber(cells[coreCol]) : null;
    const setVal = setCol >= 0 ? parseOptionalNumber(cells[setCol]) : null;
    if (skin === null && core === null && setVal === null) {
      skippedRows += 1;
      continue;
    }
    rows.push({
      minute,
      skin_temperature_c: skin,
      core_temperature_c: core,
      set_temperature_c: setVal,
    });
  }

  if (skippedRows > 0) {
    warnings.push(`Skipped ${skippedRows} malformed or empty CSV row(s).`);
  }
  if (rows.length === 0) {
    return {
      rows: [],
      availableChannels: [],
      warnings,
      error: "No valid numeric measurement rows were found in the CSV.",
    };
  }

  rows.sort((a, b) => a.minute - b.minute);

  const availableChannels: OverlayChannel[] = [];
  if (rows.some((r) => r.skin_temperature_c !== null)) {
    availableChannels.push("skin_temperature_c");
  }
  if (rows.some((r) => r.core_temperature_c !== null)) {
    availableChannels.push("core_temperature_c");
  }
  if (rows.some((r) => r.set_temperature_c !== null)) {
    availableChannels.push("set_temperature_c");
  }

  return { rows, availableChannels, warnings, error: null };
}

export function interpolateSimSeries(
  points: readonly OverlaySimPoint[],
  minute: number,
  channel: OverlayChannel,
): number | null {
  if (points.length === 0) return null;
  const first = points[0];
  const last = points[points.length - 1];
  const tol = 1e-6;
  if (minute < first.minute - tol || minute > last.minute + tol) {
    return null;
  }

  for (let i = 0; i < points.length; i += 1) {
    const p = points[i];
    if (Math.abs(p.minute - minute) <= tol) {
      const val = p[channel];
      return typeof val === "number" && Number.isFinite(val) ? val : null;
    }
    if (i + 1 < points.length) {
      const next = points[i + 1];
      if (minute >= p.minute && minute <= next.minute) {
        const y0 = p[channel];
        const y1 = next[channel];
        if (
          typeof y0 !== "number" ||
          typeof y1 !== "number" ||
          !Number.isFinite(y0) ||
          !Number.isFinite(y1)
        ) {
          return null;
        }
        const dt = next.minute - p.minute;
        if (dt <= 0) return y0;
        const frac = (minute - p.minute) / dt;
        return y0 + frac * (y1 - y0);
      }
    }
  }
  return null;
}

export function evaluateExperimentalOverlay(
  simPoints: readonly OverlaySimPoint[],
  expRows: readonly ExperimentalPoint[],
  channel: OverlayChannel,
): ChannelCalibrationSummary | null {
  const rawPairs: Array<{ minute: number; experimental: number; simulated: number }> = [];

  for (const row of expRows) {
    const expVal = row[channel];
    if (expVal === null) continue;
    const simVal = interpolateSimSeries(simPoints, row.minute, channel);
    if (simVal === null) continue;
    rawPairs.push({ minute: row.minute, experimental: expVal, simulated: simVal });
  }

  if (rawPairs.length === 0) return null;

  const n = rawPairs.length;
  const errors = rawPairs.map((p) => p.simulated - p.experimental);
  const meanBias = errors.reduce((acc, e) => acc + e, 0) / n;
  const mae = errors.reduce((acc, e) => acc + Math.abs(e), 0) / n;
  const rmse = Math.sqrt(errors.reduce((acc, e) => acc + e * e, 0) / n);
  const maxAbsError = Math.max(...errors.map((e) => Math.abs(e)));

  const pairs: CalibrationPair[] = rawPairs.map((p, idx) => ({
    minute: p.minute,
    experimental: p.experimental,
    simulated: Number(p.simulated.toFixed(5)),
    error: Number(errors[idx].toFixed(5)),
    biasCorrected: Number((p.simulated - meanBias).toFixed(5)),
  }));

  const biasCorrectedRmse = Math.sqrt(
    pairs.reduce((acc, p) => {
      const diff = p.biasCorrected - p.experimental;
      return acc + diff * diff;
    }, 0) / n,
  );

  let pearsonR: number | null = null;
  if (n >= 2) {
    const meanExp = rawPairs.reduce((a, p) => a + p.experimental, 0) / n;
    const meanSim = rawPairs.reduce((a, p) => a + p.simulated, 0) / n;
    let cov = 0;
    let varExp = 0;
    let varSim = 0;
    for (const p of rawPairs) {
      const dx = p.experimental - meanExp;
      const dy = p.simulated - meanSim;
      cov += dx * dy;
      varExp += dx * dx;
      varSim += dy * dy;
    }
    if (varExp > 1e-12 && varSim > 1e-12) {
      pearsonR = Number((cov / Math.sqrt(varExp * varSim)).toFixed(4));
    }
  }

  return {
    channel,
    count: n,
    mae: Number(mae.toFixed(4)),
    rmse: Number(rmse.toFixed(4)),
    meanBias: Number(meanBias.toFixed(4)),
    maxAbsError: Number(maxAbsError.toFixed(4)),
    biasCorrectedRmse: Number(biasCorrectedRmse.toFixed(4)),
    pearsonR,
    pairs,
  };
}

/**
 * Build a deterministic synthetic thermal-manikin / climate-chamber CSV template
 * from the active simulated trajectory so users can inspect the overlay and
 * constant-offset calibration workflow without requiring proprietary lab logs.
 */
export function buildSyntheticChamberDemoCsv(
  simPoints: readonly OverlaySimPoint[],
  skinBiasOffsetC = 0.14,
): string {
  if (simPoints.length === 0) {
    return "minute,skin_temperature_c,core_temperature_c\n0,33.70,36.80\n60,34.15,37.12\n";
  }
  const hasSet = simPoints.every((p) => typeof p.set_temperature_c === "number");
  const sampleCount = Math.min(9, simPoints.length);
  const indices = Array.from({ length: sampleCount }, (_, k) =>
    sampleCount === 1
      ? 0
      : Math.round((k * (simPoints.length - 1)) / (sampleCount - 1)),
  );
  const uniqueIndices = [...new Set(indices)];

  const header = hasSet
    ? "minute,skin_temperature_c,core_temperature_c,set_temperature_c"
    : "minute,skin_temperature_c,core_temperature_c";
  const lines = [
    "# Synthetic thermal-manikin / climate-chamber illustration template (replace with measured lab CSV)",
    header,
  ];

  uniqueIndices.forEach((idx, j) => {
    const p = simPoints[idx];
    const ripple = ((j % 3) - 1) * 0.04;
    const expSkin = (p.skin_temperature_c - skinBiasOffsetC + ripple).toFixed(3);
    const expCore = (p.core_temperature_c - skinBiasOffsetC * 0.35 + ripple * 0.3).toFixed(3);
    if (hasSet && typeof p.set_temperature_c === "number") {
      const expSet = (p.set_temperature_c - skinBiasOffsetC * 1.1 + ripple).toFixed(3);
      lines.push(`${p.minute},${expSkin},${expCore},${expSet}`);
    } else {
      lines.push(`${p.minute},${expSkin},${expCore}`);
    }
  });

  return lines.join("\n");
}

export function experimentalCalibrationToCsv(
  scenarioLabel: string,
  summary: ChannelCalibrationSummary,
): string {
  const lines = [
    `# Scenario: ${scenarioLabel}`,
    `# Channel: ${summary.channel}`,
    `# Matched_Points: ${summary.count}`,
    `# MAE_C: ${summary.mae}`,
    `# RMSE_C: ${summary.rmse}`,
    `# Mean_Bias_Sim_Minus_Exp_C: ${summary.meanBias}`,
    `# Bias_Corrected_RMSE_C: ${summary.biasCorrectedRmse}`,
    `# Pearson_r: ${summary.pearsonR ?? ""}`,
    "minute,experimental_c,simulated_c,error_sim_minus_exp_c,bias_corrected_sim_c",
    ...summary.pairs.map(
      (p) =>
        `${p.minute},${p.experimental},${p.simulated},${p.error},${p.biasCorrected}`,
    ),
  ];
  return lines.join("\n");
}
