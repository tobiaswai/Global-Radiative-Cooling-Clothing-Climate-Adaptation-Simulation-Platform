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
      simulationBudget({
        context_simulations: 0,
        verification_simulations: 0,
        full_physics_equivalent_simulations: 10,
      }).ratio,
    ).toBeNull();
  });

  it("maximizes cooling metrics and minimizes the others", () => {
    expect(defaultSense("mean_skin_cooling_c")).toBe("maximize");
    expect(defaultSense("skin_excess_degree_hours")).toBe("minimize");
  });
});

const base = {
  status: "completed" as const,
  stale: false,
  outdated: false,
};

describe("isUsableModel", () => {
  it("lets prediction imply aggregate and ranking", () => {
    const model = {
      ...base,
      accepted: true,
      accepted_uses: ["prediction" as const],
    };
    expect(isUsableModel(model, "aggregate")).toBe(true);
    expect(isUsableModel(model, "ranking")).toBe(true);
  });

  it("does not upgrade ranking or aggregate-only models", () => {
    expect(isUsableModel({
      ...base,
      accepted: false,
      accepted_uses: ["aggregate" as const],
    }, "prediction")).toBe(false);
    expect(isUsableModel({
      ...base,
      accepted: false,
      accepted_uses: ["ranking" as const],
    }, "aggregate")).toBe(false);
  });
  it("allows ranking-only models for screening but not for prediction", () => {
    const model = {
      ...base,
      accepted: false,
      accepted_uses: ["ranking" as const],
    };
    expect(isUsableModel(model)).toBe(true);
    expect(isUsableModel(model, "prediction")).toBe(false);
  });

  it("treats legacy accepted models as prediction (and therefore ranking)", () => {
    const model = {
      ...base,
      accepted: true,
      accepted_uses: undefined as never,
    };
    expect(isUsableModel(model, "ranking")).toBe(true);
  });

  it("rejects stale models", () => {
    expect(
      isUsableModel({
        ...base,
        stale: true,
        accepted: true,
        accepted_uses: ["prediction"],
      }),
    ).toBe(false);
  });

  it("only treats accepted, current models as usable", () => {
    const model = {
      ...base,
      accepted: true,
      accepted_uses: ["prediction" as const],
    };
    expect(isUsableModel(model)).toBe(true);
    expect(
      isUsableModel({ ...model, accepted: false, accepted_uses: [] }),
    ).toBe(false);
    expect(isUsableModel({ ...model, stale: true })).toBe(false);
    expect(isUsableModel({ ...model, outdated: true })).toBe(false);
  });
});