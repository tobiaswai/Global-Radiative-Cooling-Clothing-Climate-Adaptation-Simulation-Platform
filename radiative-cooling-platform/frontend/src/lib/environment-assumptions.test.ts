import { describe, expect, it } from "vitest";

import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  applyPreset,
  matchPreset,
  presetAssumptions,
} from "@/lib/environment-assumptions";

describe("environment presets and weather source", () => {
  it("keeps the default assumptions free of weather_source", () => {
    expect(DEFAULT_ENVIRONMENT_ASSUMPTIONS).not.toHaveProperty("weather_source");
    expect(presetAssumptions("legacy_stage1")).not.toHaveProperty("weather_source");
  });

  it("keeps the current weather source when a preset is applied", () => {
    const current = { ...DEFAULT_ENVIRONMENT_ASSUMPTIONS, weather_source: "nasa_power" as const };
    const legacy = applyPreset("legacy_stage1", current);
    expect(legacy.weather_source).toBe("nasa_power");
    expect(legacy.mean_radiant_temperature_method).toBe("air_plus_solar_linear");
    expect(applyPreset("open_ground_physical", DEFAULT_ENVIRONMENT_ASSUMPTIONS)).not.toHaveProperty(
      "weather_source",
    );
  });

  it("ignores weather_source when matching presets", () => {
    expect(matchPreset({ ...DEFAULT_ENVIRONMENT_ASSUMPTIONS, weather_source: "nasa_power" })).toBe(
      "open_ground_physical",
    );
    expect(
      matchPreset({ ...presetAssumptions("legacy_stage1"), weather_source: "nasa_power" }),
    ).toBe("legacy_stage1");
    expect(matchPreset({ ...DEFAULT_ENVIRONMENT_ASSUMPTIONS, sky_view_factor: 0.3 })).toBe("custom");
  });
});
