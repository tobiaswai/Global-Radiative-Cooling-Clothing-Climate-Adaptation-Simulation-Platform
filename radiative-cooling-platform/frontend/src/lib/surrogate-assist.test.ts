import { describe, expect, it } from "vitest";

import type { GenerationRecord, OptimizationCreate, SurrogateSearchReport } from "@/types/optimization";
import {
  DEFAULT_SURROGATE_ASSIST,
  assistedBudgets,
  estimateRatio,
  physicsDeBudget,
  physicsOnlyRequest,
  searchEvaluationSummary,
  splitHistory,
  stopReasonLabel,
  validateAssist,
  withSearchMode,
} from "./surrogate-assist";

function request(overrides: Partial<OptimizationCreate> = {}): OptimizationCreate {
  return {
    variables: [
      { name: "solar_reflectance", lower: 0.3, upper: 0.98 },
      { name: "infrared_emissivity", lower: 0.5, upper: 0.99 },
    ],
    population_multiplier: 10,
    max_generations: 30,
    initialization: "surrogate",
    surrogate_model_id: null,
    search_mode: "physics",
    surrogate_assist: DEFAULT_SURROGATE_ASSIST,
    ...overrides,
  } as unknown as OptimizationCreate;
}

const record = (generation: number): GenerationRecord => ({
  generation,
  penalised_objective: 0,
  best_parameters: {},
  best_metric_value: null,
  best_feasible: true,
  evaluation_count: generation,
});

describe("validateAssist", () => {
  it("accepts defaults and rejects invalid values", () => {
    expect(validateAssist(DEFAULT_SURROGATE_ASSIST)).toBeNull();
    expect(validateAssist({ ...DEFAULT_SURROGATE_ASSIST, minimum_radius: 0.5 })).toMatch(/minimum_radius/);
    expect(validateAssist({ ...DEFAULT_SURROGATE_ASSIST, max_rounds: 0 })).toMatch(/max_rounds/);
    expect(validateAssist({ ...DEFAULT_SURROGATE_ASSIST, infill_per_round: 2.5 })).toMatch(/integer/);
    expect(validateAssist({ ...DEFAULT_SURROGATE_ASSIST, minimum_in_domain_share: 0 })).toMatch(/\(0, 1\]/);
  });
});

describe("search mode switching", () => {
  it("forces Latin hypercube and picks a fallback model", () => {
    const next = withSearchMode(request(), "surrogate_assisted", "model-1");
    expect(next.search_mode).toBe("surrogate_assisted");
    expect(next.initialization).toBe("latinhypercube");
    expect(next.surrogate_model_id).toBe("model-1");
  });

  it("keeps an explicitly chosen model", () => {
    const next = withSearchMode(request({ surrogate_model_id: "chosen" }), "surrogate_assisted", "other");
    expect(next.surrogate_model_id).toBe("chosen");
  });

  it("removes surrogate use for robustness", () => {
    const next = physicsOnlyRequest(request({ search_mode: "surrogate_assisted", surrogate_model_id: "m" }));
    expect(next).toMatchObject({ search_mode: "physics", initialization: "latinhypercube", surrogate_model_id: null });
  });
});

describe("budgets", () => {
  it("mirrors the two-variable backend estimate", () => {
    const r = request();
    expect(physicsDeBudget(r)).toBe(620);
    expect(assistedBudgets(r)).toEqual({ assisted: 32, polish: 70, total: 102 });
    expect(assistedBudgets(r).total).toBeLessThanOrEqual(0.3 * physicsDeBudget(r));
  });

  it("calculates assisted estimate ratio", () => {
    expect(estimateRatio({
      search_mode: "surrogate_assisted",
      optimizer_evaluation_budget: 102,
      physics_de_evaluation_budget: 620,
    })).toBeCloseTo(102 / 620);
    expect(estimateRatio({
      search_mode: "physics",
      optimizer_evaluation_budget: 620,
      physics_de_evaluation_budget: 620,
    })).toBeNull();
  });
});

describe("report helpers", () => {
  const report = {
    strategy: "surrogate_assisted",
    rounds: [{ round: 1 }, { round: 2 }],
    assisted_physics_evaluations: 8,
    polish_physics_evaluations: 70,
    physics_de_equivalent_evaluations: 620,
  } as unknown as SurrogateSearchReport;

  it("splits history and summarizes evaluations", () => {
    const split = splitHistory([1, 2, 3, 4].map(record), report);
    expect(split.rounds.map((r) => r.generation)).toEqual([1, 2]);
    expect(split.rest.map((r) => r.generation)).toEqual([3, 4]);
    expect(split.restLabel).toBe("Physics polish");
    expect(searchEvaluationSummary(report)).toEqual({ used: 78, physicsDe: 620, ratio: 78 / 620 });
  });

  it("labels fallback and stop reasons", () => {
    const fallback = { ...report, strategy: "physics_fallback" } as SurrogateSearchReport;
    expect(splitHistory([1, 2, 3].map(record), fallback).restLabel).toBe("Physics DE (fallback)");
    expect(stopReasonLabel("stalled")).toMatch(/No physics improvement/);
    expect(stopReasonLabel("fallback: in-domain weight share 0.10")).toBe("Physics fallback: in-domain weight share 0.10");
  });
});
