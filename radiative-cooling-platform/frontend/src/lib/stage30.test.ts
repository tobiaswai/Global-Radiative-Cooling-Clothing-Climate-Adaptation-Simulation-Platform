import { describe, expect, it } from "vitest";

import {
  GLOBAL_MAP_METRICS,
  buildGlobalMapColorExpression,
  buildGlobalMapRadiusExpression,
  getGlobalMapMetricSpec,
} from "./../components/global-adaptation-map";
import {
  buildPairedCoolingSeries,
  buildSyntheticChamberDemoCsv,
  evaluateExperimentalOverlay,
  overlayChannelLabel,
  parseExperimentalCsv,
} from "./experimental-overlay";
import {
  firstChronologicalMonth,
  isValidCrossYearMonths,
} from "./simulation-comparison";
import {
  DEFAULT_SAMPLING_STRATEGY,
  SAMPLING_STRATEGIES,
} from "./surrogate-training";

describe("Stage 30 (ADR 0030) frontend precision closure helpers", () => {
  it("mirrors sampling strategies and validates contiguous cross-year month spans", () => {
    expect(SAMPLING_STRATEGIES).toEqual(["sobol", "sobol_simplex"]);
    expect(DEFAULT_SAMPLING_STRATEGY).toBe("sobol");

    expect(isValidCrossYearMonths([1, 2, 12])).toBe(true);
    expect(isValidCrossYearMonths([1, 2, 11, 12])).toBe(true);
    expect(isValidCrossYearMonths([6, 7, 8])).toBe(false);
    expect(isValidCrossYearMonths([1, 7, 12])).toBe(false);
    expect(isValidCrossYearMonths([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])).toBe(false);

    expect(firstChronologicalMonth([1, 2, 12], true)).toBe(12);
    expect(firstChronologicalMonth([1, 2, 11, 12], true)).toBe(11);
    expect(firstChronologicalMonth([1, 2, 12], false)).toBe(1);
  });

  it("computes paired cooling-depression series ΔT = Control − RC and parses paired CSV formats", () => {
    const control = [
      { minute: 0, skin_temperature_c: 33.7, core_temperature_c: 36.8, set_temperature_c: 30.0 },
      { minute: 60, skin_temperature_c: 35.2, core_temperature_c: 37.3, set_temperature_c: 34.5 },
      { minute: 120, skin_temperature_c: 35.8, core_temperature_c: 37.6, set_temperature_c: 36.0 },
    ];
    const rc = [
      { minute: 0, skin_temperature_c: 33.7, core_temperature_c: 36.8, set_temperature_c: 30.0 },
      { minute: 60, skin_temperature_c: 34.5, core_temperature_c: 37.15, set_temperature_c: 32.8 },
      { minute: 120, skin_temperature_c: 34.9, core_temperature_c: 37.38, set_temperature_c: 33.9 },
    ];

    const delta = buildPairedCoolingSeries(control, rc);
    expect(delta).toHaveLength(3);
    expect(delta[1].skin_temperature_c).toBeCloseTo(0.7, 5);
    expect(delta[1].core_temperature_c).toBeCloseTo(0.15, 5);
    expect(delta[1].set_temperature_c).toBeCloseTo(1.7, 5);
    expect(delta[2].skin_temperature_c).toBeCloseTo(0.9, 5);

    // 1. Direct delta_skin_temperature_c CSV
    const demoCsv = buildSyntheticChamberDemoCsv(delta, 0.14, "paired_delta");
    expect(demoCsv).toContain("delta_skin_temperature_c");
    const parsedDirect = parseExperimentalCsv(demoCsv, "paired_delta");
    expect(parsedDirect.error).toBeNull();
    expect(parsedDirect.availableChannels).toContain("skin_temperature_c");
    expect(parsedDirect.availableChannels).toContain("set_temperature_c");

    const summary = evaluateExperimentalOverlay(
      delta,
      parsedDirect.rows,
      "skin_temperature_c",
    );
    expect(summary).not.toBeNull();
    expect(summary!.count).toBe(3);
    expect(summary!.mae).toBeGreaterThan(0);

    // 2. Two-garment control_skin_temperature_c + rc_skin_temperature_c CSV auto-differencing
    const twoGarmentCsv = [
      "minute,control_skin_temperature_c,rc_skin_temperature_c",
      "0,33.70,33.70",
      "60,35.10,34.45",
      "120,35.75,34.90",
    ].join("\n");
    const parsedPaired = parseExperimentalCsv(twoGarmentCsv, "paired_delta");
    expect(parsedPaired.error).toBeNull();
    expect(parsedPaired.rows[1].skin_temperature_c).toBeCloseTo(0.65, 4);
    expect(overlayChannelLabel("skin_temperature_c", "paired_delta")).toContain("ΔT_sk");
  });

  it("defines global adaptation map metrics and valid MapLibre expressions", () => {
    expect(GLOBAL_MAP_METRICS.map((m) => m.key).slice(0, 5)).toEqual([
      "climate_adaptation_rate_percent",
      "annual_average_skin_improvement_c",
      "annual_average_set_improvement_c",
      "skin_excess_degree_hours_avoided",
      "effective_cooling_hours",
    ]);

    const setSpec = getGlobalMapMetricSpec("annual_average_set_improvement_c");
    const radiusExpr = buildGlobalMapRadiusExpression(setSpec);
    const colorExpr = buildGlobalMapColorExpression(setSpec);
    expect(Array.isArray(radiusExpr)).toBe(true);
    expect(Array.isArray(colorExpr)).toBe(true);
    expect(JSON.stringify(colorExpr)).toContain("annual_average_set_improvement_c");
  });
});
