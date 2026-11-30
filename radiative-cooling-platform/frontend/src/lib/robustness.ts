import type { AssumptionVariant } from "@/types/robustness";

export const TERMINAL_ROBUSTNESS = new Set(["completed", "partial_completed", "failed", "cancelled"]);

/** "key = value, ..." for the overrides of a variant; the reference variant has none. */
export function describeOverrides(variant: AssumptionVariant): string {
  const parts = [...Object.entries(variant.environment_overrides), ...Object.entries(variant.person_overrides)]
    .map(([key, value]) => `${key} = ${String(value)}`);
  return parts.length > 0 ? parts.join(", ") : "no change (reference)";
}

/** Selected presets in catalog order, so child jobs and tables have a stable order. */
export function orderedSelection(presets: AssumptionVariant[], selected: string[]): AssumptionVariant[] {
  return presets.filter((preset) => selected.includes(preset.key));
}

export function signLabel(sign: number): string {
  return sign > 0 ? "↑" : sign < 0 ? "↓" : "·";
}