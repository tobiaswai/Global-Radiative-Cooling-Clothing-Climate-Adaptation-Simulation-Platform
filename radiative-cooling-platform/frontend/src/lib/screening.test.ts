import { describe, expect, it } from "vitest";

import { defaultSense, isUsableModel, simulationBudget } from "./screening";

describe("screening helpers", () => {
  it("computes the physics budget and the saving ratio", () => {
    const budget = simulationBudget({
      context_simulations: 30,
      verification_simulations: 285,
      full_physics_equivalent_simulations: 15 * 1026,
    });
    expect(budget.used).toBe(315);
    expect(budget.ratio).toBeCloseTo(15390 / 315);
  });

  it("returns no ratio when no physics ran", () => {
    expect(
      simulationBudget({ context_simulations: 0, verification_simulations: 0, full_physics_equivalent_simulations: 10 })
        .ratio,
    ).toBeNull();
  });

  it("only treats accepted, current models as usable", () => {
    const base = { status: "completed" as const, accepted: true, stale: false, outdated: false };
    expect(isUsableModel(base)).toBe(true);
    expect(isUsableModel({ ...base, accepted: false })).toBe(false);
    expect(isUsableModel({ ...base, stale: true })).toBe(false);
    expect(isUsableModel({ ...base, outdated: true })).toBe(false);
  });

  it("maximizes cooling metrics and minimizes the others", () => {
    expect(defaultSense("mean_skin_cooling_c")).toBe("maximize");
    expect(defaultSense("skin_excess_degree_hours")).toBe("minimize");
  });
});