import { METRIC_DIRECTIONS } from "@/lib/optimization-labels";
import type { MetricName } from "@/types/optimization";
import type {
  CandidateRole,
  ModelUse,
  ScreeningResult,
  SurrogateModel,
} from "@/types/surrogate";

export const TERMINAL_SCREENING = new Set(["completed", "failed", "cancelled"]);

export const MATERIAL_COUNT_OPTIONS = [64, 128, 256, 512, 1024, 2048, 4096];

export const ROLE_LABELS: Record<CandidateRole, string> = {
  top: "Top-ranked",
  audit: "Random audit",
  base: "Base garment",
};

export const MODEL_USES: readonly ModelUse[] = ["prediction", "ranking", "aggregate"];

export const USE_LABELS: Record<ModelUse, string> = {
  prediction: "prediction",
  ranking: "ranking",
  aggregate: "aggregate",
};

export const USE_DESCRIPTIONS: Record<ModelUse, string> = {
  prediction: "Trusted per-day values (/predict, sweep)",
  aggregate: "Trusted city x year means served by climate atlases (ADR 0020)",
  ranking: "Screening and warm start; always followed by physics",
};

export function acceptedUses(
  model: Pick<SurrogateModel, "accepted" | "accepted_uses">,
): ModelUse[] {
  return model.accepted_uses ?? (model.accepted ? ["prediction"] : []);
}

/** Accepted for use, current physics and a loadable bundle (ADR 0016). */
export function isUsableModel(
  model: Pick<
    SurrogateModel,
    "status" | "accepted" | "accepted_uses" | "stale" | "outdated"
  >,
  use: ModelUse = "ranking",
): boolean {
  const uses = acceptedUses(model);
  const allowed =
    uses.includes(use) ||
    (use !== "prediction" && uses.includes("prediction"));
  return (
    model.status === "completed" && allowed && !model.stale && !model.outdated
  );
}

export function simulationBudget(
  result: Pick<
    ScreeningResult,
    | "context_simulations"
    | "verification_simulations"
    | "full_physics_equivalent_simulations"
  >,
): { used: number; full: number; ratio: number | null } {
  const used = result.context_simulations + result.verification_simulations;
  const full = result.full_physics_equivalent_simulations;
  return { used, full, ratio: used > 0 ? full / used : null };
}

export function defaultSense(metric: string): "minimize" | "maximize" {
  const known = METRIC_DIRECTIONS[metric as MetricName];
  if (known) return known;
  return metric.includes("cooling") ? "maximize" : "minimize";
}