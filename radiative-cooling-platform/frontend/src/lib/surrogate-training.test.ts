import { describe, expect, it } from "vitest";

import {
  AGGREGATE_DEFAULTS,
  aggregateFactorRelaxed,
  featureSetOptionsFor,
  normalizeFeatureSet,
  stateAnchorProgress,
  trainingRequest,
  validateAggregateOptions,
} from "./surrogate-training";

describe("feature set rules", () => {
  it("drops regime_informed for absolute targets", () => {
    expect(normalizeFeatureSet("regime_informed", "absolute")).toBe("physics_informed");
    expect(normalizeFeatureSet("regime_informed", "anchored_residual")).toBe("regime_informed");
    expect(featureSetOptionsFor("absolute").map((option) => option.value)).not.toContain("regime_informed");
  });

  it("normalizes absolute training requests", () => {
    const body = trainingRequest(
      { id: "d", name: "D4" },
      "regime_informed",
      "absolute",
      AGGREGATE_DEFAULTS,
    );
    expect(body.feature_set).toBe("physics_informed");
  });
});

describe("aggregate options", () => {
  it("accepts defaults and flags relaxation", () => {
    expect(validateAggregateOptions(AGGREGATE_DEFAULTS)).toBeNull();
    expect(aggregateFactorRelaxed({ aggregate_mae_factor: 1.5 })).toBe(true);
    expect(validateAggregateOptions({
      ...AGGREGATE_DEFAULTS,
      aggregate_mae_factor: 4,
    })).not.toBeNull();
  });
});

describe("state anchor progress", () => {
  it("counts completed chunks with rows only", () => {
    const progress = stateAnchorProgress([
      { id: "a", city_id: "x", year: 2023, month: 7, status: "completed", row_count: 16, anchor_format: 2 },
      { id: "b", city_id: "x", year: 2023, month: 7, status: "completed", row_count: 16, anchor_format: 1 },
      { id: "c", city_id: "x", year: 2023, month: 7, status: "completed", row_count: 0, anchor_format: null },
      { id: "d", city_id: "x", year: 2023, month: 7, status: "failed", row_count: 0 },
    ]);
    expect(progress).toEqual({ ready: 1, total: 2, complete: false });
  });
});
