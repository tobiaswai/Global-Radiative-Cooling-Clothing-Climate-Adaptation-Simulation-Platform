import type {
  GenerationRecord,
  OptimizationCreate,
  OptimizationEstimate,
  SearchMode,
  SearchStrategy,
  SurrogateAssistSpec,
  SurrogateSearchReport,
} from "@/types/optimization";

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
  max_infill_error_factor: 3.0,
  stall_rounds: 2,
  polish_population_multiplier: 5,
  polish_generations: 6,
};

type NumericKey = Exclude<keyof SurrogateAssistSpec, "ranking" | "residual_correction">;

export const ASSIST_BOUNDS: Record<NumericKey, readonly [number, number]> = {
  max_rounds: [1, 30],
  infill_per_round: [1, 20],
  physics_budget: [2, 2000],
  initial_radius: [0, 1],
  minimum_radius: [0, 0.5],
  surrogate_population_multiplier: [4, 50],
  surrogate_generations: [5, 500],
  minimum_in_domain_share: [0, 1],
  max_infill_error_factor: [0, 50],
  stall_rounds: [1, 10],
  polish_population_multiplier: [2, 30],
  polish_generations: [0, 100],
};

const EXCLUSIVE_LOWER = new Set<NumericKey>([
  "initial_radius",
  "minimum_radius",
  "minimum_in_domain_share",
  "max_infill_error_factor",
]);
const FLOAT_FIELDS = new Set<NumericKey>([...EXCLUSIVE_LOWER]);

export const SEARCH_MODE_LABELS: Record<SearchMode, string> = {
  physics: "Physics differential evolution",
  surrogate_assisted: "Surrogate-assisted (trust region, physics infill)",
};

export const STRATEGY_LABELS: Record<SearchStrategy, string> = {
  surrogate_assisted: "Surrogate-assisted",
  physics_fallback: "Physics fallback",
};

export const STOP_REASONS = [
  "max_rounds",
  "physics_budget",
  "no_new_candidate",
  "trust_region_converged",
  "stalled",
  "surrogate_unreliable",
  "no_physics_start_point",
] as const;
export type StopReason = (typeof STOP_REASONS)[number];

export const STOP_REASON_LABELS: Record<StopReason, string> = {
  max_rounds: "Maximum number of rounds reached",
  physics_budget: "Physics evaluation budget used",
  no_new_candidate: "No new distinct candidate inside the trust region",
  trust_region_converged: "Trust region shrank below the minimum radius",
  stalled: "No physics improvement for consecutive rounds",
  surrogate_unreliable: "Surrogate error too large; switched to physics DE",
  no_physics_start_point: "No physics start point; ran physics DE",
};

export function stopReasonLabel(reason: string | null | undefined): string {
  if (!reason) return "—";
  if (reason.startsWith("fallback:")) return `Physics fallback: ${reason.slice("fallback:".length).trim()}`;
  return (STOP_REASON_LABELS as Record<string, string>)[reason] ?? reason;
}

export function searchModeOf(request: Pick<OptimizationCreate, "search_mode">): SearchMode {
  return request.search_mode ?? "physics";
}

export function assistOf(request: Pick<OptimizationCreate, "surrogate_assist">): SurrogateAssistSpec {
  return request.surrogate_assist ?? DEFAULT_SURROGATE_ASSIST;
}

export function withSearchMode(
  request: OptimizationCreate,
  mode: SearchMode,
  fallbackModelId: string | null,
): OptimizationCreate {
  if (mode === "physics") return { ...request, search_mode: "physics" };
  return {
    ...request,
    search_mode: "surrogate_assisted",
    initialization: "latinhypercube",
    surrogate_model_id: request.surrogate_model_id ?? fallbackModelId,
    surrogate_assist: assistOf(request),
  };
}

export function physicsOnlyRequest(request: OptimizationCreate): OptimizationCreate {
  return { ...request, search_mode: "physics", initialization: "latinhypercube", surrogate_model_id: null };
}

export function validateAssist(spec: SurrogateAssistSpec): string | null {
  for (const key of Object.keys(ASSIST_BOUNDS) as NumericKey[]) {
    const [low, high] = ASSIST_BOUNDS[key];
    const value = spec[key];
    if (typeof value !== "number" || !Number.isFinite(value)) return `${key} must be a number.`;
    if ((EXCLUSIVE_LOWER.has(key) ? value <= low : value < low) || value > high) {
      return `${key} must be in ${EXCLUSIVE_LOWER.has(key) ? "(" : "["}${low}, ${high}].`;
    }
    if (!FLOAT_FIELDS.has(key) && !Number.isInteger(value)) return `${key} must be an integer.`;
  }
  if (spec.minimum_radius >= spec.initial_radius) {
    return "minimum_radius must be smaller than initial_radius.";
  }
  return null;
}

export function physicsDeBudget(
  request: Pick<OptimizationCreate, "population_multiplier" | "variables" | "max_generations">,
): number {
  return request.population_multiplier * request.variables.length * (request.max_generations + 1);
}

export function assistedBudgets(request: Pick<OptimizationCreate, "variables" | "surrogate_assist">) {
  const a = assistOf(request);
  const n = request.variables.length;
  const assisted = Math.min(a.physics_budget, a.max_rounds * a.infill_per_round);
  const polish = a.polish_generations === 0
    ? 0
    : Math.max(5, a.polish_population_multiplier * n) * (a.polish_generations + 1);
  return { assisted, polish, total: assisted + polish };
}

export function estimateRatio(
  estimate: Pick<OptimizationEstimate, "search_mode" | "optimizer_evaluation_budget" | "physics_de_evaluation_budget">,
): number | null {
  if (estimate.search_mode !== "surrogate_assisted") return null;
  const reference = estimate.physics_de_evaluation_budget ?? 0;
  return reference > 0 ? estimate.optimizer_evaluation_budget / reference : null;
}

export function searchEvaluationSummary(
  report: Pick<SurrogateSearchReport, "assisted_physics_evaluations" | "polish_physics_evaluations" | "physics_de_equivalent_evaluations">,
) {
  const used = report.assisted_physics_evaluations + report.polish_physics_evaluations;
  const physicsDe = report.physics_de_equivalent_evaluations;
  return { used, physicsDe, ratio: physicsDe > 0 ? used / physicsDe : null };
}

export function splitHistory(
  history: GenerationRecord[],
  report: Pick<SurrogateSearchReport, "rounds" | "strategy"> | null | undefined,
) {
  const count = report ? Math.min(report.rounds.length, history.length) : 0;
  const restLabel =
    report?.strategy === "physics_fallback" ? "Physics DE (fallback)" : count > 0 ? "Physics polish" : "Physics DE";
  return { rounds: history.slice(0, count), rest: history.slice(count), restLabel };
}
