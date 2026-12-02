import { describe, expect, it } from "vitest";

import { formatYears, modelTemporalStatus, temporalStatus } from "./temporal";

describe("temporal status", () => {
  it("classifies years like the backend", () => {
    expect(temporalStatus(2023, [2023], false)).toBe("in_training");
    expect(temporalStatus(2022, [2023], false)).toBe("unvalidated_extrapolation");
    expect(temporalStatus(2022, [2019, 2021, 2023], true)).toBe("validated_extrapolation");
  });

  it("lets prediction validation imply ranking", () => {
    const model = { training_years: [2019, 2023], temporal_validated_uses: ["prediction" as const] };
    expect(modelTemporalStatus(model, 2022, "ranking")).toBe("validated_extrapolation");
  });

  it("formats year ranges", () => {
    expect(formatYears([2023, 2019, 2021, 2022])).toBe("2019, 2021–2023");
    expect(formatYears([])).toBe("—");
  });
});
