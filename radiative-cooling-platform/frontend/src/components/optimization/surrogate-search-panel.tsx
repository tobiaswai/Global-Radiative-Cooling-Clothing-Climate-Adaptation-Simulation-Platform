import { formatNumber } from "@/lib/format";
import { METRIC_LABELS } from "@/lib/optimization-labels";
import { STRATEGY_LABELS, searchEvaluationSummary, stopReasonLabel } from "@/lib/surrogate-assist";
import type { MetricName, SurrogateSearchReport } from "@/types/optimization";

const SHRINK_RATIO = 0.25;
const EXPAND_RATIO = 0.75;

export function SurrogateSearchPanel({ report }: { report: SurrogateSearchReport }) {
  const fallback = report.strategy === "physics_fallback";
  const summary = searchEvaluationSummary(report);
  const share = report.in_domain_weight_share;
  const width = (value: number) =>
    summary.physicsDe > 0 ? `${Math.min(100, (100 * value) / summary.physicsDe)}%` : "0%";

  return (
    <section className={`rounded-2xl border p-6 ${fallback ? "border-amber-800 bg-amber-950/20" : "border-slate-800 bg-slate-900"}`}>
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h2 className="text-xl font-semibold">Search</h2>
          <p className="mt-1 text-sm text-slate-400">Surrogate inside the search; physics on every reported point.</p>
        </div>
        <span className={`rounded-full px-3 py-1 text-xs font-medium ${fallback ? "bg-amber-950 text-amber-300" : "bg-violet-950 text-violet-300"}`}>
          {STRATEGY_LABELS[report.strategy]}
        </span>
      </div>
      <p className={`mt-4 text-sm ${fallback ? "text-amber-200" : "text-slate-300"}`}>
        Stop: {stopReasonLabel(report.stop_reason)}
      </p>
      <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
        <Item label="Model" value={report.model_id ? report.model_id.slice(0, 8) : "—"} mono />
        <Item label="Target / rule" value={`${report.target_mode ?? "—"} · ${report.ranking ?? "—"}`} />
        <Item label="In-domain weight share" value={share == null ? "—" : `${(share * 100).toFixed(0)} %`} />
        <Item label="Sample days in / out" value={`${report.in_domain_samples} / ${report.out_of_domain_samples}`} />
        <Item label="Anchor simulations" value={String(report.anchor_simulations)} />
        <Item label="Surrogate predictions" value={report.surrogate_predictions.toLocaleString()} />
        <Item label="Final radius" value={formatNumber(report.final_radius, 3)} />
        <Item label="Rounds" value={String(report.rounds.length)} />
      </dl>
      <div className="mt-6 space-y-2 text-sm">
        <p className="text-slate-400">Physics evaluations of the optimizer</p>
        <div className="flex items-center gap-3">
          <div className="h-3 w-full overflow-hidden rounded-full bg-slate-800">
            <div className="flex h-full">
              <div className="h-full bg-violet-400" style={{ width: width(report.assisted_physics_evaluations) }} />
              <div className="h-full bg-cyan-400" style={{ width: width(report.polish_physics_evaluations) }} />
            </div>
          </div>
          <span className="whitespace-nowrap font-mono text-xs text-slate-300">
            {report.assisted_physics_evaluations} assisted + {report.polish_physics_evaluations} =
            {" "}{summary.ratio === null ? "—" : `${(summary.ratio * 100).toFixed(0)} %`}
          </span>
        </div>
      </div>
      {report.rounds.length > 0 && (
        <div className="mt-6 overflow-x-auto">
          <table className="w-full min-w-[60rem] text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr>
                <th className="px-3 py-2">Round</th><th className="px-3 py-2">Radius</th>
                <th className="px-3 py-2">Candidates</th><th className="px-3 py-2">Infill</th>
                <th className="px-3 py-2">Predicted</th><th className="px-3 py-2">Physics</th>
                <th className="px-3 py-2">Incumbent</th><th className="px-3 py-2">Ratio</th>
                <th className="px-3 py-2">Improved</th><th className="px-3 py-2">Infill MAE</th>
              </tr>
            </thead>
            <tbody>
              {report.rounds.map((r) => (
                <tr key={r.round} className="border-b border-slate-800">
                  <td className="px-3 py-2">{r.round}</td>
                  <td className="px-3 py-2 font-mono">{formatNumber(r.radius, 3)}</td>
                  <td className="px-3 py-2">{r.surrogate_candidates.toLocaleString()}</td>
                  <td className="px-3 py-2">{r.infill_count}</td>
                  <td className="px-3 py-2 font-mono">{formatNumber(r.predicted_best_score, 4)}</td>
                  <td className="px-3 py-2 font-mono">{formatNumber(r.physics_best_score, 4)}</td>
                  <td className="px-3 py-2 font-mono">{formatNumber(r.incumbent_score, 4)}</td>
                  <td className={`px-3 py-2 font-mono ${(r.improvement_ratio ?? 0) < SHRINK_RATIO ? "text-amber-300" : (r.improvement_ratio ?? 0) > EXPAND_RATIO ? "text-emerald-300" : "text-slate-200"}`}>
                    {formatNumber(r.improvement_ratio, 2)}
                  </td>
                  <td className={r.improved ? "px-3 py-2 text-emerald-300" : "px-3 py-2 text-slate-500"}>
                    {r.improved ? "yes" : "no"}
                  </td>
                  <td className="px-3 py-2 font-mono text-xs">
                    {r.monitored_metric
                      ? `${formatNumber(r.monitored_mae, 4)} (${METRIC_LABELS[r.monitored_metric as MetricName] ?? r.monitored_metric})`
                      : "—"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}

function Item({ label, value, mono = false }: { label: string; value: string; mono?: boolean }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className={`mt-1 text-slate-200 ${mono ? "font-mono text-xs" : ""}`}>{value}</dd>
    </div>
  );
}
