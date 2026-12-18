import { describe, expect, it } from "vitest";

import { GLOBAL_MAP_METRICS } from "@/components/global-adaptation-map";
import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  matchPreset,
  withWeatherGapFillHours,
} from "@/lib/environment-assumptions";
import {
  DIURNAL_METRIC_LABELS,
  DIURNAL_METRIC_UNITS,
  formatLocalHour,
  toggleDiurnalHour,
  validateDiurnalHours,
} from "@/lib/global-batch-diurnal";
import { MAX_GRID_POINTS } from "@/types/atlas";
import { DIURNAL_METRIC_KEYS } from "@/types/global-batch";

describe("Stage 36 diurnal profiles, UV map layer, weather gap fill, and 600-point grid limit", () => {
  it("validates and formats multi-window diurnal start hours", () => {
    expect(formatLocalHour(8)).toBe("08:00");
    expect(formatLocalHour(20)).toBe("20:00");
    expect(formatLocalHour(null)).toBe("—");

    let hours = [8, 16];
    hours = toggleDiurnalHour(hours, 12);
    expect(hours).toEqual([8, 12, 16]);
    hours = toggleDiurnalHour(hours, 12);
    expect(hours).toEqual([8, 16]);

    expect(validateDiurnalHours([8, 12, 16, 20])).toBeNull();
    expect(validateDiurnalHours([12])).toContain("between 2 and 6");
    expect(validateDiurnalHours([6, 8, 10, 12, 14, 16, 18])).toContain("between 2 and 6");
    expect(validateDiurnalHours([8, 8])).toContain("duplicate");
    expect(validateDiurnalHours([8, 24])).toContain("between 0 and 23");

    for (const key of DIURNAL_METRIC_KEYS) {
      expect(DIURNAL_METRIC_LABELS[key]).toBeTruthy();
      expect(DIURNAL_METRIC_UNITS[key]).toBeTruthy();
    }
  });

  it("omits weather_gap_fill_hours when 0 and marks preset custom when > 0", () => {
    const base = { ...DEFAULT_ENVIRONMENT_ASSUMPTIONS };
    expect(matchPreset(base)).toBe("open_ground_physical");

    const gap2 = withWeatherGapFillHours(base, 2);
    expect(gap2.weather_gap_fill_hours).toBe(2);
    expect(matchPreset(gap2)).toBe("custom");

    const cleared = withWeatherGapFillHours(gap2, 0);
    expect("weather_gap_fill_hours" in cleared).toBe(false);
    expect(matchPreset(cleared)).toBe("open_ground_physical");
  });

  it("exposes mean_uv_dose_sed on GlobalAdaptationMap and MAX_GRID_POINTS = 600", () => {
    expect(MAX_GRID_POINTS).toBe(600);
    expect(GLOBAL_MAP_METRICS.map((m) => m.key)).toContain("mean_uv_dose_sed");
  });
});
