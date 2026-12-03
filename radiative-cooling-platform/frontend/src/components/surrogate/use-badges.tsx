import {
  MODEL_USES,
  USE_DESCRIPTIONS,
  USE_LABELS,
  acceptedUses,
} from "@/lib/screening";
import type { ModelUse, SurrogateModel } from "@/types/surrogate";

const TONE: Record<ModelUse, string> = {
  prediction: "bg-emerald-950 text-emerald-300",
  aggregate: "bg-cyan-950 text-cyan-300",
  ranking: "bg-violet-950 text-violet-300",
};

export function UseBadges({
  model,
}: {
  model: Pick<SurrogateModel, "accepted" | "accepted_uses">;
}) {
  const uses = acceptedUses(model);
  if (uses.length === 0) {
    return (
      <span className="ml-2 rounded-full bg-amber-950 px-2 py-0.5 text-xs text-amber-300">
        rejected
      </span>
    );
  }
  const implied = uses.includes("prediction")
    ? MODEL_USES.filter((use) => !uses.includes(use))
    : [];
  return (
    <>
      {MODEL_USES.filter((use) => uses.includes(use)).map((use) => (
        <span
          key={use}
          title={USE_DESCRIPTIONS[use]}
          className={`ml-2 rounded-full px-2 py-0.5 text-xs ${TONE[use]}`}
        >
          {USE_LABELS[use]}
        </span>
      ))}
      {implied.map((use) => (
        <span
          key={use}
          title={`${USE_DESCRIPTIONS[use]} (implied by prediction)`}
          className="ml-2 rounded-full border border-slate-700 px-2 py-0.5 text-xs text-slate-400"
        >
          {USE_LABELS[use]}
        </span>
      ))}
    </>
  );
}
