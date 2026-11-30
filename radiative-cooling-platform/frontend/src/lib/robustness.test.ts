import { describe, expect, it } from "vitest";

import { describeOverrides, orderedSelection, signLabel } from "@/lib/robustness";

const reference = { key: "reference", label: "Ref", environment_overrides: {}, person_overrides: {} };
const shaded = {
  key: "shaded", label: "Shaded",
  environment_overrides: { mean_radiant_temperature_method: "equal_to_air" }, person_overrides: {},
};

describe("robustness helpers", () => {
  it("describes overrides", () => {
    expect(describeOverrides(reference)).toBe("no change (reference)");
    expect(describeOverrides(shaded)).toBe("mean_radiant_temperature_method = equal_to_air");
  });

  it("keeps catalog order", () => {
    expect(orderedSelection([reference, shaded], ["shaded", "reference"]).map((v) => v.key))
      .toEqual(["reference", "shaded"]);
  });

  it("labels effect signs", () => {
    expect([signLabel(1), signLabel(-1), signLabel(0)]).toEqual(["↑", "↓", "·"]);
  });
});