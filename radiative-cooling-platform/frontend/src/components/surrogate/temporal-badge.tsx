import { TEMPORAL_LABELS, TEMPORAL_TONE } from "@/lib/temporal";
import type { TemporalStatus } from "@/types/surrogate";

export function TemporalBadge({ status }: { status: TemporalStatus | null | undefined }) {
  if (!status) return null;
  return (
    <span
      title="ADR 0019: requested weather year vs the model's training years"
      className={`rounded-full px-2.5 py-1 text-xs ${TEMPORAL_TONE[status]}`}
    >
      {TEMPORAL_LABELS[status]}
    </span>
  );
}
