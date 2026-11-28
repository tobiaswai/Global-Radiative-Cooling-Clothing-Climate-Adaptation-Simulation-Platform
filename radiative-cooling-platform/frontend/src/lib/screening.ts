import type { CandidateRole, ScreeningResult, SurrogateModel } from "@/types/surrogate";

export const TERMINAL_SCREENING = new Set(["completed", "failed", "cancelled"]);

export const MATERIAL_COUNT_OPTIONS = [64, 128, 256, 512, 1024, 2048, 4096];

export const ROLE_LABELS: Record<CandidateRole, string> = {
  top: "Top-ranked",
  audit: "Random audit",
  base: "Base garment",
};

/** Accepted, current physics and a loadable bundle: usable for screening and warm starts. */
export function isUsableModel(
  model: Pick<SurrogateModel, "status" | "accepted" | "stale" | "outdated">,
): boolean {
  return model.status === "completed" && model.accepted && !model.stale && !model.outdated;
}

export function simulationBudget(
  result: Pick<
    ScreeningResult,
    "context_simulations" | "verification_simulations" | "full_physics_equivalent_simulations"
  >,
): { used: number; full: number; ratio: number | null } {
  const used = result.context_simulations + result.verification_simulations;
  const full = result.full_physics_equivalent_simulations;
  return { used, full, ratio: used > 0 ? full / used : null };
}

export function defaultSense(metric: string): "minimize" | "maximize" {
  return metric.includes("cooling") ? "maximize" : "minimize";
}