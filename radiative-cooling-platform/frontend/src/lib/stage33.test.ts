import { describe, expect, it } from "vitest";

import {
  CANDIDATE_SERIES_YEARS,
  SERIES_METRIC_LABELS,
  SERIES_METRIC_UNITS,
  toggleSeriesYear,
  validateSeriesYears,
} from "@/lib/global-batch-series";
import {
  MAX_SERIES_YEARS,
  MIN_SERIES_YEARS,
  SERIES_METRIC_KEYS,
} from "@/types/global-batch";

describe("Stage 33 multi-year climatology series & frontend helpers", () => {
  it("exposes all 6 series climatology metrics with labels and units", () => {
    expect(SERIES_METRIC_KEYS).toHaveLength(6);
    expect(MIN_SERIES_YEARS).toBe(2);
    expect(MAX_SERIES_YEARS).toBe(10);
    expect(CANDIDATE_SERIES_YEARS.length).toBe(10);

    for (const key of SERIES_METRIC_KEYS) {
      expect(SERIES_METRIC_LABELS[key]).toBeTruthy();
      expect(SERIES_METRIC_UNITS[key]).toBeTruthy();
    }
  });

  it("toggles and validates series years including cross-year seasonal bounds", () => {
    expect(toggleSeriesYear([2021, 2023], 2022)).toEqual([2021, 2022, 2023]);
    expect(toggleSeriesYear([2021, 2022, 2023], 2022)).toEqual([2021, 2023]);

    expect(validateSeriesYears([2021, 2022, 2023], 1, 12)).toBeNull();
    expect(validateSeriesYears([2023], 1, 12)).toContain("between 2 and 10");
    expect(validateSeriesYears([2022, 2022], 1, 12)).toContain("duplicate");
    expect(validateSeriesYears([2099, 2100], 12, 2)).toContain("< 2100");
  });
});
