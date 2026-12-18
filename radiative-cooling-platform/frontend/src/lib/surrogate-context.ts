/**
 * Stage 35 (ADR 0035): Helpers for surrogate context labels, canonical-context
 * default model selection, optimization compatibility probing, and physics-only
 * scenario overrides on interactive parameter sweeps.
 */
import type { OptimizationCreate } from "@/types/optimization";
import type { EnvironmentAssumptions, PersonInput } from "@/types/simulation";
import type {
  ModelCompatibility,
  SurrogateModel,
  SurrogateScenarioOverride,
} from "@/types/surrogate";

export type SelectableModel = Pick<
  SurrogateModel,
  "id" | "accepted" | "canonical_context"
>;

/**
 * Prefer the newest model trained on the canonical open-site midday 120-min context
 * so specialized models (e.g., morning commute or street-canyon H/W=1) are not
 * accidentally picked as defaults unless no canonical model is available.
 */
export function pickPreferredSurrogateModel<T extends SelectableModel>(
  models: readonly T[],
  options?: { preferAccepted?: boolean },
): string | null {
  if (models.length === 0) return null;
  const preferAccepted = options?.preferAccepted ?? false;
  if (preferAccepted) {
    const canonicalAccepted = models.find(
      (m) => m.accepted && m.canonical_context !== false,
    );
    if (canonicalAccepted) return canonicalAccepted.id;
    const anyAccepted = models.find((m) => m.accepted);
    if (anyAccepted) return anyAccepted.id;
  }
  const canonical = models.find((m) => m.canonical_context !== false);
  return (canonical ?? models[0])?.id ?? null;
}

export function formatSurrogateModelOptionLabel(
  model: Pick<
    SurrogateModel,
    "name" | "target_mode" | "context_label" | "canonical_context" | "stale"
  >,
  usesLabel?: string,
): string {
  const parts: string[] = [model.name, model.target_mode];
  if (usesLabel) parts.push(usesLabel);
  if (model.context_label) {
    parts.push(`[${model.context_label}]`);
  } else if (model.canonical_context === false) {
    parts.push("[specialized context]");
  }
  return `${parts.join(" · ")}${model.stale ? " (stale)" : ""}`;
}

/**
 * Normalize an in-progress OptimizationCreate before calling POST /surrogate/models/compatible
 * so unfinished surrogate initialization selections never trip request-level model ID checks.
 */
export function buildCompatibilityProbeRequest(
  request: OptimizationCreate,
): OptimizationCreate {
  const probe: OptimizationCreate = {
    ...request,
    initialization: "latinhypercube",
    search_mode: "physics",
    surrogate_model_id: null,
  };
  delete probe.variant_surrogate_model_ids;
  return probe;
}

export function findCompatibleModelForVariant(
  compatList: readonly ModelCompatibility[],
  variantKey: string,
): ModelCompatibility | null {
  return (
    compatList.find((item) => {
      const issues = item.variant_issues?.[variantKey];
      return Array.isArray(issues) && issues.length === 0;
    }) ?? null
  );
}

export function buildScenarioOverridePayload(options: {
  enabled: boolean;
  person: PersonInput;
  localStartHour: number;
  durationMinutes: number;
  environmentAssumptions: EnvironmentAssumptions;
}): SurrogateScenarioOverride | null {
  if (!options.enabled) return null;
  return {
    person: options.person,
    local_start_hour: options.localStartHour,
    duration_minutes: options.durationMinutes,
    environment_assumptions: options.environmentAssumptions,
  };
}
