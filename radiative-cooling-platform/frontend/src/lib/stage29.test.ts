import { describe, expect, it } from "vitest";

import {
  buildCheckpointCells,
  isMonthInWindow,
  orderedBatchMonths,
} from "@/lib/checkpoint-cells";
import {
  buildSyntheticChamberDemoCsv,
  evaluateExperimentalOverlay,
  experimentalCalibrationToCsv,
  interpolateSimSeries,
  parseExperimentalCsv,
} from "@/lib/experimental-overlay";
import {
  effectiveOptimizationCityIds,
  formatOptimizationCities,
  inferContiguousMonthSpan,
  materialToVariableParameters,
} from "@/lib/simulation-comparison";
import {
  SWEEP_2D_FALLBACK_RESOLUTION,
  SWEEP_2D_FAST_RESOLUTION,
  build2DSweepGrid,
  clampToVariableBounds,
  extractPredictionMetric,
  reshape2DSweepMatrix,
  sweep2DToCsv,
} from "@/lib/sweep-2d";
import { NAV_GROUPS } from "@/config/navigation";

describe("Stage 29 (ADR 0029) closure helpers", () => {
  it("handles cross-year Southern Hemisphere checkpoint cells and execution order", () => {
    expect(orderedBatchMonths(12, 2)).toEqual([12, 1, 2]);
    expect(orderedBatchMonths(6, 8)).toEqual([6, 7, 8]);
    expect(isMonthInWindow(12, 12, 2)).toBe(true);
    expect(isMonthInWindow(1, 12, 2)).toBe(true);
    expect(isMonthInWindow(2, 12, 2)).toBe(true);
    expect(isMonthInWindow(7, 12, 2)).toBe(false);

    // When month 12 is checkpointed in a running 12..2 batch, month 1 is "running" and month 2 is "pending"
    const cellsAfterDec = buildCheckpointCells(12, 2, [12], "running");
    const byMonth = new Map(cellsAfterDec.map((c) => [c.month, c.state]));
    expect(byMonth.get(12)).toBe("checkpointed");
    expect(byMonth.get(1)).toBe("running");
    expect(byMonth.get(2)).toBe("pending");
    expect(byMonth.get(6)).toBe("outside");

    // Before any checkpoint in a running 12..2 batch, month 12 (NOT month 1!) must be "running"
    const cellsInitial = buildCheckpointCells(12, 2, [], "running");
    const initByMonth = new Map(cellsInitial.map((c) => [c.month, c.state]));
    expect(initByMonth.get(12)).toBe("running");
    expect(initByMonth.get(1)).toBe("pending");
  });

  it("updates Transient Jobs navigation copy to 2-16 curves", () => {
    const simGroup = NAV_GROUPS.find((g) => g.id === "simulation-analysis");
    const jobsItem = simGroup?.items.find((i) => i.href === "/simulations");
    expect(jobsItem?.description).toContain("2-16");
  });

  it("preserves multi-city optimization targets, cross-year month spans, and Planck variable projection", () => {
    expect(effectiveOptimizationCityIds({ city_id: "dubai", city_ids: ["dubai", "lhasa", "sydney"] })).toEqual([
      "dubai",
      "lhasa",
      "sydney",
    ]);
    expect(
      formatOptimizationCities({
        city_id: "dubai",
        city_ids: ["dubai", "lhasa", "sydney"],
        city_aggregation: "worst_case",
      }),
    ).toBe("dubai +2 cities (worst-case)");

    expect(inferContiguousMonthSpan([12, 1, 2])).toEqual({ startMonth: 12, endMonth: 2 });
    expect(inferContiguousMonthSpan([6, 7, 8])).toEqual({ startMonth: 6, endMonth: 8 });
    expect(inferContiguousMonthSpan([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])).toEqual({
      startMonth: 1,
      endMonth: 12,
    });

    const projected = materialToVariableParameters(
      {
        name: "Selective Emitter",
        clothing_insulation_clo: 0.42,
        clothing_area_factor: null,
        evaporative_resistance_m2pa_w: 16.5,
        solar_reflectance: 0.93,
        solar_transmittance: 0.02,
        infrared_emissivity: 0.55,
        infrared_emissivity_window: 0.94,
        infrared_emissivity_ground_facing: 0.25,
        infrared_transmittance: 0.01,
        projected_solar_area_factor: 0.25,
      },
      [
        "solar_reflectance",
        "infrared_emissivity_window",
        "infrared_emissivity_outside_window",
        "infrared_emissivity_ground_facing",
      ],
    );
    expect(projected.solar_reflectance).toBeCloseTo(0.93, 4);
    expect(projected.infrared_emissivity_window).toBeCloseTo(0.94, 4);
    expect(projected.infrared_emissivity_outside_window).toBeGreaterThanOrEqual(0);
    expect(projected.infrared_emissivity_outside_window).toBeLessThan(0.55);
    expect(projected.infrared_emissivity_ground_facing).toBeCloseTo(0.25, 4);
  });

  it("builds 2D contour grids, masks invalid optical cells, and exports CSV", () => {
    expect(1 + SWEEP_2D_FAST_RESOLUTION ** 2).toBeLessThanOrEqual(500);
    expect(1 + SWEEP_2D_FALLBACK_RESOLUTION ** 2).toBeLessThanOrEqual(64);

    const xVar = { name: "solar_reflectance" as const, lower: 0.2, upper: 0.9 };
    const yVar = { name: "solar_transmittance" as const, lower: 0.0, upper: 0.4 };
    const { clamped, clampedNames } = clampToVariableBounds(
      { solar_reflectance: 0.96, solar_transmittance: 0.1 },
      [xVar, yVar],
    );
    expect(clamped.solar_reflectance).toBe(0.9);
    expect(clampedNames).toEqual(["solar_reflectance"]);

    const grid = build2DSweepGrid({
      baseParameters: { solar_reflectance: 0.5, solar_transmittance: 0.1 },
      xVar,
      yVar,
      resolution: 3,
    });
    expect(grid.materials).toHaveLength(9);

    const mockPreds = grid.materials.map((params) => {
      const valid = params.solar_reflectance + params.solar_transmittance <= 1.0;
      return {
        parameters: params,
        valid,
        within_domain: valid,
        out_of_domain_features: [],
        source: valid ? ("surrogate" as const) : ("none" as const),
        surrogate: valid
          ? {
              mean_skin_cooling_c: {
                value: params.solar_reflectance - 0.5 * params.solar_transmittance,
                lower: 0.1,
                upper: 1.2,
              },
            }
          : null,
        physics: null,
        message: valid ? null : "physically impossible garment",
      };
    });

    const matrix = reshape2DSweepMatrix({
      predictions: mockPreds,
      xValues: grid.xValues,
      yValues: grid.yValues,
      target: "mean_skin_cooling_c",
    });
    expect(matrix.validCount).toBe(7);
    expect(matrix.invalidCount).toBe(2);
    expect(matrix.z[1][2]).toBeNull(); // 0.9 + 0.2 = 1.1 > 1
    expect(matrix.z[2][2]).toBeNull(); // 0.9 + 0.4 = 1.3 > 1
    expect(matrix.bestCell?.x).toBeCloseTo(0.9, 5);
    expect(matrix.bestCell?.y).toBeCloseTo(0.0, 5);

    const csvText = sweep2DToCsv({
      xName: "solar_reflectance",
      yName: "solar_transmittance",
      target: "mean_skin_cooling_c",
      xValues: grid.xValues,
      yValues: grid.yValues,
      predictions: mockPreds,
    });
    expect(csvText.split("\n")).toHaveLength(10);

    // Untrusted point with source="none" must never fall back to raw surrogate values
    expect(
      extractPredictionMetric(
        {
          parameters: { solar_reflectance: 0.9, solar_transmittance: 0.0 },
          valid: true,
          within_domain: false,
          out_of_domain_features: ["material_distance"],
          source: "none",
          surrogate: {
            mean_skin_cooling_c: { value: 1.23, lower: 1.0, upper: 1.5 },
          },
          physics: null,
          message: "surrogate not trusted for this point and no physics evaluation was run",
        },
        "mean_skin_cooling_c",
      ),
    ).toBeNull();
  });

  it("parses experimental CSV logs, interpolates trajectories, and computes MAE/RMSE/Bias", () => {
    const simPoints = [
      { minute: 0, skin_temperature_c: 33.7, core_temperature_c: 36.8, set_temperature_c: 30.0 },
      { minute: 60, skin_temperature_c: 34.3, core_temperature_c: 37.1, set_temperature_c: 31.2 },
      { minute: 120, skin_temperature_c: 34.9, core_temperature_c: 37.4, set_temperature_c: 32.4 },
    ];
    expect(interpolateSimSeries(simPoints, 30, "skin_temperature_c")).toBeCloseTo(34.0, 5);

    const csvInput = [
      "# Thermal manikin chamber run",
      "time_min,t_skin_c,t_core_c",
      "0,33.50,36.75",
      "30,33.80,36.90",
      "120,34.70,37.35",
    ].join("\n");

    const parsed = parseExperimentalCsv(csvInput);
    expect(parsed.error).toBeNull();
    expect(parsed.availableChannels).toEqual(["skin_temperature_c", "core_temperature_c"]);
    expect(parsed.rows).toHaveLength(3);

    const evalSkin = evaluateExperimentalOverlay(simPoints, parsed.rows, "skin_temperature_c");
    expect(evalSkin).not.toBeNull();
    // Constant +0.20 °C offset (Sim - Exp = +0.20 at 0, 30, 120 min)
    expect(evalSkin!.count).toBe(3);
    expect(evalSkin!.meanBias).toBeCloseTo(0.2, 4);
    expect(evalSkin!.mae).toBeCloseTo(0.2, 4);
    expect(evalSkin!.rmse).toBeCloseTo(0.2, 4);
    expect(evalSkin!.biasCorrectedRmse).toBeCloseTo(0.0, 4);
    expect(evalSkin!.pearsonR).toBeCloseTo(1.0, 4);

    const demoCsv = buildSyntheticChamberDemoCsv(simPoints);
    expect(parseExperimentalCsv(demoCsv).error).toBeNull();
    expect(experimentalCalibrationToCsv("RC Garment", evalSkin!)).toContain("Mean_Bias_Sim_Minus_Exp_C");
  });
});
