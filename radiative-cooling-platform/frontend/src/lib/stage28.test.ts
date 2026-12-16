import { describe, expect, it } from "vitest";

import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  matchPreset,
  withClothingPumping,
  withElevationPressure,
  withSolarAltitude,
} from "./environment-assumptions";
import {
  CITY_AGGREGATION_LABELS,
  METRIC_LABELS,
  METRIC_SCALES,
} from "./optimization-labels";
import {
  MAX_COMPARED_SIMULATIONS,
  SIMULATION_SERIES_OPTIONS,
  buildNewVersionHrefFromDerivation,
  toggleComparedJobId,
} from "./simulation-comparison";
import { ALL_SURROGATE_TARGETS } from "./surrogate-training";
import { COMPARISON_MAX_DAYS } from "./weather-sources";

describe("Stage 28 (ADR 0028) frontend mirrors and helpers", () => {
  it("omits disabled opt-in physics switches and marks enabled ones as custom", () => {
    const base = { ...DEFAULT_ENVIRONMENT_ASSUMPTIONS };
    expect("account_for_solar_altitude" in base).toBe(false);
    expect("account_for_clothing_pumping" in base).toBe(false);
    expect(matchPreset(base)).toBe("open_ground_physical");

    const withAlt = withSolarAltitude(base, true);
    expect(withAlt.account_for_solar_altitude).toBe(true);
    expect(matchPreset(withAlt)).toBe("custom");
    const clearedAlt = withSolarAltitude(withAlt, false);
    expect("account_for_solar_altitude" in clearedAlt).toBe(false);

    const withPump = withClothingPumping(base, true);
    expect(withPump.account_for_clothing_pumping).toBe(true);
    expect(matchPreset(withPump)).toBe("custom");
    const clearedPump = withClothingPumping(withPump, false);
    expect("account_for_clothing_pumping" in clearedPump).toBe(false);

    const withElev = withElevationPressure(base, true);
    expect(matchPreset(withElev)).toBe("custom");
  });

  it("supports up to 16 compared simulations and exposes DISC & control core channels", () => {
    expect(MAX_COMPARED_SIMULATIONS).toBe(16);
    let selected: string[] = [];
    for (let i = 0; i < 18; i += 1) {
      selected = toggleComparedJobId(selected, `sim-${i}`);
    }
    expect(selected).toHaveLength(16);
    expect(selected[15]).toBe("sim-15");

    const channelValues = SIMULATION_SERIES_OPTIONS.map((o) => o.value);
    expect(channelValues).toContain("rc_thermal_discomfort");
    expect(channelValues).toContain("control_core_temperature_c");
  });

  it("propagates from_version_id when building spectral version creation href", () => {
    const href = buildNewVersionHrefFromDerivation("mat-123", {
      material_version_id: "ver-456",
      version_number: 1,
      temperature_k: 305,
      minimum_solar_coverage: 0.9,
      minimum_ir_window_coverage: 0.8,
      solar_reflectance_summary: null,
      solar_transmittance_summary: null,
      mir_emissivity_summary: null,
      mir_transmittance_summary: null,
      derived_fields: { solar_reflectance: 0.9312, infrared_emissivity: 0.945 },
      derived_provenance: {},
      usable: true,
      warnings: [],
    });
    expect(href).toContain("from_version=1");
    expect(href).toContain("from_version_id=ver-456");
    expect(href).toContain("solar_reflectance=0.9312");
  });

  it("mirrors SET* comfort metrics, multi-city aggregation modes, and 366-day weather comparison", () => {
    expect(COMPARISON_MAX_DAYS).toBe(366);
    expect(CITY_AGGREGATION_LABELS.mean).toBeTruthy();
    expect(CITY_AGGREGATION_LABELS.worst_case).toBeTruthy();

    for (const metric of [
      "mean_set_temperature_c",
      "peak_set_temperature_c",
      "mean_set_cooling_c",
    ] as const) {
      expect(METRIC_LABELS[metric]).toBeTruthy();
      expect(METRIC_SCALES[metric]).toBe(metric === "mean_set_cooling_c" ? 0.5 : 1);
      expect(ALL_SURROGATE_TARGETS).toContain(metric);
    }
  });
});
