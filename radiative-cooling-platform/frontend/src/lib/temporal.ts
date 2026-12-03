import type { ModelUse, SurrogateModel, TemporalStatus } from "@/types/surrogate";

export const TEMPORAL_LABELS: Record<TemporalStatus, string> = {
  in_training: "training year",
  validated_extrapolation: "unseen year · leave-one-year validated",
  unvalidated_extrapolation: "unseen year · not validated",
};

export const TEMPORAL_TONE: Record<TemporalStatus, string> = {
  in_training: "bg-emerald-950 text-emerald-300",
  validated_extrapolation: "bg-cyan-950 text-cyan-300",
  unvalidated_extrapolation: "bg-amber-950 text-amber-300",
};

export function temporalStatus(year: number, trainingYears: readonly number[], validated: boolean): TemporalStatus {
  if (trainingYears.includes(year)) return "in_training";
  return validated ? "validated_extrapolation" : "unvalidated_extrapolation";
}

export function modelTemporalStatus(
  model: Pick<SurrogateModel, "training_years" | "temporal_validated_uses">,
  year: number,
  use: ModelUse = "prediction",
): TemporalStatus {
  const uses = model.temporal_validated_uses ?? [];
  const validated =
    uses.includes(use) ||
    (use !== "prediction" && uses.includes("prediction"));
  return temporalStatus(year, model.training_years ?? [], validated);
}

export function formatYears(years: readonly number[] | null | undefined): string {
  const sorted = [...new Set(years ?? [])].sort((a, b) => a - b);
  if (sorted.length === 0) return "—";
  const parts: string[] = [];
  let start = sorted[0];
  let previous = sorted[0];
  for (const year of [...sorted.slice(1), Number.NaN]) {
    if (year === previous + 1) {
      previous = year;
      continue;
    }
    parts.push(start === previous ? String(start) : `${start}–${previous}`);
    start = previous = year;
  }
  return parts.join(", ");
}
