import { describe, expect, it } from "vitest";

import {
  MAX_COMPARED_SIMULATIONS,
  applyOptimizationCandidateToMaterial,
  buildNewVersionHrefFromDerivation,
  piecewiseExcessDegreeHours,
  toDateTimeLocalInput,
  toggleComparedJobId,
} from "@/lib/simulation-comparison";
import type { SpectralOpticalDerivation } from "@/types/material";
import type { MaterialInput } from "@/types/simulation";

describe("piecewiseExcessDegreeHours", () => {
  it("computes exact trapezoid above threshold including zero-crossing segments", () => {
    const points = [
      { minute: 0, skin_temperature_c: 34, core_temperature_c: 37 },
      { minute: 60, skin_temperature_c: 36, core_temperature_c: 37.5 },
      { minute: 120, skin_temperature_c: 36, core_temperature_c: 38.0 },
    ];
    expect(piecewiseExcessDegreeHours(points, "skin_temperature_c", 35)).toBeCloseTo(1.25, 6);
    expect(piecewiseExcessDegreeHours(points, "core_temperature_c", 38)).toBeCloseTo(0, 6);
  });
});

describe("toggleComparedJobId", () => {
  it("toggles selection and caps at MAX_COMPARED_SIMULATIONS", () => {
    let ids: string[] = [];
    for (let i = 1; i <= MAX_COMPARED_SIMULATIONS + 2; i += 1) {
      ids = toggleComparedJobId(ids, `job-${i}`);
    }
    expect(ids).toHaveLength(MAX_COMPARED_SIMULATIONS);
    ids = toggleComparedJobId(ids, "job-2");
    expect(ids).not.toContain("job-2");
    expect(ids).toHaveLength(MAX_COMPARED_SIMULATIONS - 1);
  });
});

describe("applyOptimizationCandidateToMaterial", () => {
  const base: MaterialInput = {
    name: "Base RC",
    clothing_insulation_clo: 0.4,
    clothing_area_factor: null,
    solar_reflectance: 0.85,
    solar_transmittance: 0,
    infrared_emissivity: 0.9,
    projected_solar_area_factor: 0.25,
    material_version_id: "ver-123",
  };

  it("maps virtual infrared_emissivity_outside_window into broadband infrared_emissivity", () => {
    const candidate = applyOptimizationCandidateToMaterial(base, {
      solar_reflectance: 0.96,
      infrared_emissivity_window: 0.95,
      infrared_emissivity_outside_window: 0.1,
    });
    expect(candidate.material_version_id).toBeNull();
    expect(candidate.solar_reflectance).toBeCloseTo(0.96, 4);
    expect(candidate.infrared_emissivity_window).toBeCloseTo(0.95, 4);
    expect(candidate.infrared_emissivity).toBeGreaterThan(0.1);
    expect(candidate.infrared_emissivity).toBeLessThan(0.95);
  });
});

describe("buildNewVersionHrefFromDerivation", () => {
  it("serializes combined solar and MIR derived optical properties into query parameters", () => {
    const derivation: SpectralOpticalDerivation = {
      material_version_id: "v1",
      version_number: 1,
      temperature_k: 305,
      minimum_solar_coverage: 0.9,
      minimum_ir_window_coverage: 0.95,
      solar_reflectance_summary: null,
      solar_transmittance_summary: null,
      mir_emissivity_summary: null,
      mir_transmittance_summary: null,
      derived_fields: {
        solar_reflectance: 0.9321,
        infrared_emissivity_window: 0.958,
        infrared_emissivity: 0.4412,
      },
      derived_provenance: {},
      usable: true,
      warnings: [],
    };
    const href = buildNewVersionHrefFromDerivation("mat-1", derivation);
    expect(href).toContain("/materials/mat-1/versions/new?");
    expect(href).toContain("solar_reflectance=0.9321");
    expect(href).toContain("ir_window=0.9580");
    expect(href).toContain("ir_broadband=0.4412");
  });

  it("formats ISO strings for datetime-local inputs", () => {
    expect(toDateTimeLocalInput("2023-07-15T12:00:00+04:00")).toBe("2023-07-15T12:00");
  });
});
