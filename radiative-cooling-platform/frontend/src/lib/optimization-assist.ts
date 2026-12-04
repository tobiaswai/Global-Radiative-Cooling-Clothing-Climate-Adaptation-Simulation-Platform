import type { SurrogateAssistSpec } from "@/types/optimization";

export const DEFAULT_SURROGATE_ASSIST: SurrogateAssistSpec = {
  max_rounds: 8,
  infill_per_round: 4,
  physics_budget: 48,
  initial_radius: 0.5,
  minimum_radius: 0.05,
  surrogate_population_multiplier: 15,
  surrogate_generations: 60,
  ranking: "pessimistic",
  residual_correction: true,
  minimum_in_domain_share: 0.5,
  max_infill_error_factor: 3,
  stall_rounds: 2,
  polish_population_multiplier: 5,
  polish_generations: 6,
};
