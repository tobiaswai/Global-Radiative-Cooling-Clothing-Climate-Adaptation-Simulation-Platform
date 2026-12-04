import { describe, expect, it } from "vitest";

import {
  coolingColor,
  coolingDomain,
  duplicateLabels,
  formatInterval,
  isAtlasCapable,
  toFeatureCollection,
  uniqueLabel,
  aggregateRuleMismatch,
  trustsAggregateValues,
  verificationVerdict,
} from "./atlas";
import type { AtlasCityPrediction } from "@/types/atlas";

const model = (overrides: Record<string, unknown> = {}) => ({
  status: "completed" as const,
  accepted: false,
  accepted_uses: ["ranking" as const],
  stale: false,
  outdated: false,
  targets: ["mean_skin_cooling_c" as const],
  ...overrides,
});

const city = (overrides: Partial<AtlasCityPrediction> = {}): AtlasCityPrediction => ({
  city_id: "dubai",
  city_name: "Dubai",
  country: "AE",
  latitude: 25.2,
  longitude: 55.3,
  source: "surrogate",
  in_domain_share: 0.9,
  weighted_days: 365,
  eligible_weighted_days: 200,
  annual_mean_skin_cooling_c: { value: 1, lower: 0.5, upper: 1.5 },
  annual_mean_core_cooling_c: null,
  adaptation_rate_percent: 80,
  adaptation_rate_lower_percent: 70,
  adaptation_rate_upper_percent: 90,
  skin_excess_degree_hours_avoided: null,
  degree_hours_extrapolated: false,
  rank: 1,
  ...overrides,
});

describe("atlas helpers", () => {
  it("filters models like the backend", () => {
    expect(isAtlasCapable(model())).toBe(true);
    expect(isAtlasCapable(model({ accepted_uses: ["prediction"] }))).toBe(true);
    expect(isAtlasCapable(model({ accepted_uses: ["aggregate"] }))).toBe(true);
    expect(isAtlasCapable(model({ accepted_uses: [] }))).toBe(false);
    expect(isAtlasCapable(model({ stale: true }))).toBe(false);
    expect(isAtlasCapable(model({ targets: ["peak_core_temperature_c"] }))).toBe(false);
  });

  it("builds a non-degenerate domain over non-negative values", () => {
    expect(coolingDomain([0.5, 1.5, null, -0.3])).toEqual([0.5, 1.5]);
    expect(coolingDomain([])).toEqual([0, 1]);
    expect(coolingDomain([2, 2])).toEqual([2, 3]);
  });

  it("colours missing, negative and extreme values", () => {
    expect(coolingColor(null, [0, 2])).toBe("#64748b");
    expect(coolingColor(-0.1, [0, 2])).toBe("#ef4444");
    expect(coolingColor(0, [0, 2])).toBe("rgb(254, 240, 138)");
    expect(coolingColor(2, [0, 2])).toBe("rgb(30, 64, 175)");
  });

  it("emits [lon, lat] and hollow markers for physics-required cities", () => {
    const fc = toFeatureCollection([city(), city({ city_id: "oslo", source: "physics_required" })]);
    expect(fc.features[0].geometry.coordinates).toEqual([55.3, 25.2]);
    expect(fc.features[0].properties?.opacity).toBe(0.9);
    expect(fc.features[1].properties?.opacity).toBe(0);
  });

  it("formats and labels", () => {
    expect(formatInterval({ value: 1, lower: 0.5, upper: 1.25 })).toBe("1.00 [0.50, 1.25]");
    expect(formatInterval(null)).toBe("—");
    expect(uniqueLabel(["A", "A 2"], "A")).toBe("A 3");
    expect(duplicateLabels([
      { label: "A", parameters: {} },
      { label: "A ", parameters: {} },
      { label: "B", parameters: {} },
    ])).toEqual(["A"]);
  });

  it("detects aggregate exposure rule mismatches", () => {
    const request = {
      minimum_air_temperature_c: 30,
      minimum_solar_radiation_w_m2: 300,
      exposure_match_mode: "all" as const,
    };
    expect(aggregateRuleMismatch({}, request)).toEqual([]);
    expect(aggregateRuleMismatch({
      aggregate_minimum_air_temperature_c: null,
      aggregate_minimum_solar_radiation_w_m2: 300,
      aggregate_exposure_match_mode: "any",
    }, request)).toEqual(["minimum_air_temperature_c", "exposure_match_mode"]);
  });

  it("trusts aggregate or prediction uses, not ranking only", () => {
    expect(trustsAggregateValues({ accepted: false, accepted_uses: ["aggregate", "ranking"] })).toBe(true);
    expect(trustsAggregateValues({ accepted: true, accepted_uses: ["prediction"] })).toBe(true);
    expect(trustsAggregateValues({ accepted: false, accepted_uses: ["ranking"] })).toBe(false);
  });

  it("reports provisional, pass and no-evidence states", () => {
    expect(verificationVerdict({ passed: null, batch_status: "running" })).toBe("provisional");
    expect(verificationVerdict({ passed: null, batch_status: "queued" })).toBe("provisional");
    expect(verificationVerdict({ passed: true, batch_status: "completed" })).toBe("passed");
    expect(verificationVerdict({ passed: false, batch_status: "partial_completed" })).toBe("failed");
    expect(verificationVerdict({ passed: null, batch_status: "completed" })).toBe("not_evaluated");
  });
});