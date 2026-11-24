import { formatNumber } from "@/lib/format";
import type { HeatStressSummary } from "@/types/global-batch";

export function HeatStressPanel({ stress }: { stress: HeatStressSummary | null | undefined }) {
  if (!stress) {
    return (
      <p className="mt-8 text-sm text-slate-500">
        Heat-stress metrics are not available for this result (computed before Stage 14).
      </p>
    );
  }
  const cards = [
    ["Skin °C·h, control", formatNumber(stress.control_skin_excess_degree_hours, 1)],
    ["Skin °C·h, RC", formatNumber(stress.rc_skin_excess_degree_hours, 1)],
    ["Skin °C·h avoided", formatNumber(stress.skin_excess_degree_hours_avoided, 1)],
    ["Reduction", formatNumber(stress.skin_excess_reduction_percent, 1, " %")],
    ["Core °C·h avoided", formatNumber(stress.core_excess_degree_hours_avoided, 2)],
    ["Core > threshold, control", `${stress.control_core_exceedance_days} d`],
    ["Core > threshold, RC", `${stress.rc_core_exceedance_days} d`],
    ["Represented days", String(stress.total_weighted_days)],
  ];
  return (
    <div className="mt-8">
      <h3 className="text-lg font-semibold">Heat Stress (ADR 0013)</h3>
      <p className="mt-1 text-sm text-slate-400">
        Degree-hours above {stress.skin_threshold_c} °C skin / {stress.core_threshold_c} °C core during the
        configured daily exposure, summed over all represented days. Thresholds are not clinical limits.
      </p>
      <div className="mt-4 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {cards.map(([label, value]) => (
          <div key={label} className="rounded-xl border border-slate-800 bg-slate-950 p-4">
            <p className="text-xs uppercase tracking-wide text-slate-500">{label}</p>
            <p className="mt-2 text-lg font-semibold text-cyan-300">{value}</p>
          </div>
        ))}
      </div>
    </div>
  );
}