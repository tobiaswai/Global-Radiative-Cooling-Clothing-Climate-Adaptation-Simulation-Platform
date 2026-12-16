"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { SaveCandidateButton } from "@/components/materials/save-candidate-button";
import { CrossEvaluationChart } from "@/components/robustness/cross-evaluation-chart";
import { cancelRobustnessStudy, getRobustnessExportUrl, getRobustnessStudy } from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { METRIC_LABELS, OBJECTIVE_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { TERMINAL_ROBUSTNESS, signLabel } from "@/lib/robustness";
import type { DecisionVariableName, MetricName, ObjectiveName } from "@/types/optimization";
import type { RobustnessResult, RobustnessStudyDetail } from "@/types/robustness";

const variableLabel = (name: string) => VARIABLE_LABELS[name as DecisionVariableName] ?? name;

export default function RobustnessDetailPage() {
  const { studyId } = useParams<{ studyId: string }>();
  const [detail, setDetail] = useState<RobustnessStudyDetail | null>(null);
  const [error, setError] = useState("");
  const [revision, setRevision] = useState(0);
  const [cancelling, setCancelling] = useState(false);

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const d = await getRobustnessStudy(studyId);
        if (disposed) return;
        setDetail(d);
        setError("");
        if (!TERMINAL_ROBUSTNESS.has(d.status)) timer = window.setTimeout(load, 4000);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load study");
        timer = window.setTimeout(load, 6000);
      }
    }
    void load();
    return () => { disposed = true; if (timer !== null) window.clearTimeout(timer); };
  }, [studyId, revision]);

  async function handleCancel() {
    setCancelling(true);
    try {
      await cancelRobustnessStudy(studyId);
      setRevision((r) => r + 1);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to cancel");
    } finally {
      setCancelling(false);
    }
  }

  if (!detail) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error ? <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
               : <p className="text-slate-400">Loading…</p>}
      </main>
    );
  }

  const base = detail.request.base;
  const result = detail.result;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/robustness" className="hover:text-white">Robustness studies</Link> / <span className="text-slate-200">{detail.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{detail.name}</h1>
              <p className="mt-1 text-sm text-slate-400">
                {base.city_id} · months {base.months.join(", ")} · {base.objective.sense}{" "}
                {OBJECTIVE_LABELS[base.objective.metric as ObjectiveName]} · {detail.variant_count} variants
              </p>
            </div>
            <div className="flex flex-wrap gap-3">
              <Link
                href={`/optimizations/new?from_robustness=${encodeURIComponent(detail.id)}&robust_minmax=1`}
                className="rounded-lg border border-violet-700 bg-violet-950/40 px-4 py-2 text-sm text-violet-200 hover:bg-violet-900/50"
              >
                Run min-max robust design →
              </Link>
              {result && (
                <>
                  <Link
                    href={`/simulations/weather?robustness=${encodeURIComponent(detail.id)}`}
                    className="rounded-lg bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
                  >
                    Simulate robust design
                  </Link>
                  <Link
                    href={`/global-analysis?robustness=${encodeURIComponent(detail.id)}`}
                    className="rounded-lg border border-cyan-700 px-4 py-2 text-sm text-cyan-300 hover:bg-cyan-950"
                  >
                    Global Climate Batch →
                  </Link>
                  <a href={getRobustnessExportUrl(detail.id)} className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:bg-slate-800">
                    Download export
                  </a>
                </>
              )}
              {detail.status === "running" && (
                <button type="button" onClick={handleCancel} disabled={cancelling}
                  className="rounded-lg border border-red-800 px-4 py-2 text-red-300 disabled:opacity-50">Cancel</button>
              )}
            </div>
          </div>
          <div className="mt-5 h-3 overflow-hidden rounded-full bg-slate-800">
            <div className="h-full bg-cyan-400 transition-all" style={{ width: `${detail.progress}%` }} />
          </div>
          <p className="mt-2 text-sm text-slate-400">{detail.status} · {detail.stage} · {detail.progress}%</p>
          {detail.error_message && <p className="mt-3 text-sm text-red-300">{detail.error_message}</p>}
          {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
        </section>

        <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Variant optimizations</h2>
          <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr><th className="px-3 py-2">Variant</th><th className="px-3 py-2">Status</th>
                <th className="px-3 py-2">Progress</th><th className="px-3 py-2">Evaluations</th><th className="px-3 py-2">Verdict</th></tr>
            </thead>
            <tbody>
              {detail.children.map((c) => (
                <tr key={c.optimization_id} className="border-b border-slate-800">
                  <td className="px-3 py-2">
                    <Link href={`/optimizations/${c.optimization_id}`} className="text-cyan-300 hover:underline">{c.label}</Link>
                    <p className="font-mono text-xs text-slate-500">{c.variant_key}</p>
                  </td>
                  <td className="px-3 py-2">{c.status}<p className="text-xs text-slate-500">{c.stage}</p></td>
                  <td className="px-3 py-2">{c.progress}%</td>
                  <td className="px-3 py-2">{c.evaluation_count}</td>
                  <td className="px-3 py-2">{c.verdict ?? "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>

        {result && <ResultSections study={detail} result={result} />}
      </div>
    </main>
  );
}

function ResultSections({ study, result }: { study: RobustnessStudyDetail; result: RobustnessResult }) {
  const keys = result.outcomes.filter((o) => o.verdict).map((o) => o.key);
  const cross = result.cross_evaluation;
  return (
    <>
      <section className={`rounded-2xl border p-6 ${result.verdict_consistent ? "border-emerald-800 bg-emerald-950/30" : "border-amber-800 bg-amber-950/30"}`}>
        <p className="text-sm uppercase tracking-wide opacity-70">Conclusions</p>
        <ul className="mt-3 list-inside list-disc space-y-2">
          {result.conclusions.map((c) => <li key={c}>{c}</li>)}
        </ul>
      </section>

      {result.warnings.length > 0 && (
        <section className="rounded-2xl border border-amber-800 bg-amber-950/30 p-6">
          <h2 className="text-lg font-semibold text-amber-200">Warnings</h2>
          <ul className="mt-3 list-inside list-disc space-y-2 text-sm text-amber-100">
            {result.warnings.map((w) => <li key={w}>{w}</li>)}
          </ul>
        </section>
      )}

      <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
        <h2 className="text-xl font-semibold">Best parameters per variant</h2>
        <p className="mt-1 text-sm text-slate-400">
          Arrows: sign of the effect of increasing the variable on the map metric at each optimum (· = flat).
        </p>
        <table className="mt-4 w-full min-w-[56rem] text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-2">Variable</th>
              {keys.map((k) => <th key={k} className="px-3 py-2">{k}</th>)}
              <th className="px-3 py-2">Spread</th><th className="px-3 py-2">Effect direction</th>
            </tr>
          </thead>
          <tbody>
            {result.parameters.map((p) => (
              <tr key={p.name} className="border-b border-slate-800">
                <td className="px-3 py-2 text-slate-300">{variableLabel(p.name)}</td>
                {keys.map((k) => (
                  <td key={k} className="px-3 py-2 font-mono">
                    {formatNumber(p.values[k], 3)} <span className="text-slate-500">{signLabel(p.effect_signs[k] ?? 0)}</span>
                  </td>
                ))}
                <td className={`px-3 py-2 ${p.stable ? "text-emerald-300" : "text-amber-300"}`}>
                  {(p.relative_spread * 100).toFixed(0)} % {p.stable ? "stable" : "assumption-dependent"}
                </td>
                <td className={`px-3 py-2 ${p.direction === "mixed" ? "text-red-300" : "text-slate-300"}`}>{p.direction}</td>
              </tr>
            ))}
            <tr className="border-b border-slate-800">
              <td className="px-3 py-2 text-slate-300">Verdict</td>
              {keys.map((k) => <td key={k} className="px-3 py-2">{result.verdicts[k]}</td>)}
              <td className="px-3 py-2" colSpan={2}>{result.verdict_consistent ? "consistent" : "differs"}</td>
            </tr>
          </tbody>
        </table>
      </section>

      {result.requirements.length > 0 && (
        <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Requirement envelope</h2>
          <table className="mt-4 w-full text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr><th className="px-3 py-2">Variable</th>
                {keys.map((k) => <th key={k} className="px-3 py-2">{k}</th>)}
                <th className="px-3 py-2">All variants</th></tr>
            </thead>
            <tbody>
              {result.requirements.map((e) => {
                const symbol = e.demand_direction === "increasing" ? "≥" : "≤";
                return (
                  <tr key={e.variable} className="border-b border-slate-800">
                    <td className="px-3 py-2 text-slate-300">{variableLabel(e.variable)}</td>
                    {keys.map((k) => (
                      <td key={k} className="px-3 py-2 font-mono">
                        {e.per_variant[k] == null ? "not reachable" : `${symbol} ${e.per_variant[k]!.toFixed(3)}`}
                      </td>
                    ))}
                    <td className="px-3 py-2 font-mono text-cyan-300">
                      {e.envelope == null ? "—" : `${symbol} ${e.envelope.toFixed(3)}`}
                      {e.unreachable_in.length > 0 && <span className="block text-xs text-amber-300">not reachable in {e.unreachable_in.join(", ")}</span>}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </section>
      )}

      {cross && (
        <>
          <CrossEvaluationChart cross={cross} />
          {cross.robust_design && (
            <section className="rounded-2xl border border-cyan-900 bg-slate-900 p-6">
              <div className="flex flex-wrap items-start justify-between gap-4">
                <div>
                  <p className="text-sm uppercase tracking-wide text-cyan-400">
                    Robust design ({cross.robust_basis === "feasible_everywhere" ? "feasible in every variant" : "least worst-case violation"})
                  </p>
                  <p className="mt-2 text-lg">
                    {cross.robust_design}: {Object.entries(cross.design_parameters[cross.robust_design])
                      .map(([k, v]) => `${variableLabel(k)} = ${v.toFixed(3)}`).join(" · ")}
                  </p>
                  <p className="mt-1 text-sm text-slate-400">
                    worst-case regret {formatNumber(cross.max_regret[cross.robust_design], 4)} ·
                    worst violation {formatNumber(cross.worst_violation[cross.robust_design], 4)} ·
                    metric {METRIC_LABELS[cross.objective_metric as MetricName] ?? cross.objective_metric}
                  </p>
                </div>
                <div className="flex flex-wrap items-center gap-3">
                  <Link
                    href={`/simulations/weather?robustness=${encodeURIComponent(study.id)}`}
                    className="rounded-lg bg-cyan-400 px-4 py-2 text-xs font-semibold text-slate-950 hover:bg-cyan-300"
                  >
                    Simulate 2h trajectory →
                  </Link>
                  <Link
                    href={`/global-analysis?robustness=${encodeURIComponent(study.id)}`}
                    className="rounded-lg border border-cyan-700 px-4 py-2 text-xs font-medium text-cyan-300 hover:bg-cyan-950"
                  >
                    Global Climate Batch →
                  </Link>
                  <SaveCandidateButton
                    baseMaterial={study.request.base.base_material}
                    parameters={cross.design_parameters[cross.robust_design]}
                    defaultName={`${study.name} (${cross.robust_design} robust)`}
                    sourceReference={`robustness study ${study.id}`}
                    buttonLabel="Save robust design"
                  />
                </div>
              </div>
            </section>
          )}
        </>
      )}
    </>
  );
}