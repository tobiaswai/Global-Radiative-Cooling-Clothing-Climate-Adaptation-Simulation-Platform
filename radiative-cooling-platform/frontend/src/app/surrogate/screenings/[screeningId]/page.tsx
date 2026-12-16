"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import type { Data } from "plotly.js";

import { SaveCandidateButton } from "@/components/materials/save-candidate-button";
import {
  cancelScreening,
  getScreening,
  getScreeningExportUrl,
  getSurrogateModelContext,
} from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { METRIC_LABELS, OBJECTIVE_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { ROLE_LABELS, TERMINAL_SCREENING, simulationBudget } from "@/lib/screening";
import { TemporalBadge } from "@/components/surrogate/temporal-badge";
import type { DecisionVariableName, MetricName } from "@/types/optimization";
import type {
  CandidateRole,
  ScreeningCandidate,
  ScreeningDetail,
  ScreeningResult,
  ScreeningTargetError,
  SurrogateModelContext,
} from "@/types/surrogate";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });
const ROLE_COLORS: Record<CandidateRole, string> = { top: "#22d3ee", audit: "#f59e0b", base: "#f8fafc" };

export default function ScreeningDetailPage() {
  const { screeningId } = useParams<{ screeningId: string }>();
  const [detail, setDetail] = useState<ScreeningDetail | null>(null);
  const [modelContext, setModelContext] = useState<SurrogateModelContext | null>(null);
  const [error, setError] = useState("");
  const [revision, setRevision] = useState(0);
  const [cancelling, setCancelling] = useState(false);

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const d = await getScreening(screeningId);
        if (disposed) return;
        setDetail(d);
        setError("");
        if (!TERMINAL_SCREENING.has(d.status)) timer = window.setTimeout(load, 3000);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load screening");
        timer = window.setTimeout(load, 5000);
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [screeningId, revision]);

  useEffect(() => {
    const modelId = detail?.model_id;
    if (!modelId) return;
    let disposed = false;
    getSurrogateModelContext(modelId)
      .then((ctx) => {
        if (!disposed) setModelContext(ctx);
      })
      .catch(() => {
        // Optional context for material library persistence
      });
    return () => {
      disposed = true;
    };
  }, [detail?.model_id]);

  async function handleCancel() {
    setCancelling(true);
    try {
      await cancelScreening(screeningId);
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

  const terminal = TERMINAL_SCREENING.has(detail.status);
  const result = detail.result;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate/screenings" className="hover:text-white">Screenings</Link> / <span className="text-slate-200">{detail.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{detail.name}</h1>
              <p className="mt-1 text-sm text-slate-400">
                {detail.request.city_ids.join(", ")}
                {detail.request.city_ids.length > 1 && ` (${detail.request.city_aggregation ?? "mean"})`} ·{" "}
                {detail.request.cross_year ? `${detail.request.year}–${detail.request.year + 1}` : detail.request.year} ·{" "}
                months {detail.request.months.join(", ")} ·{" "}
                {detail.request.objective.sense} {OBJECTIVE_LABELS[detail.request.objective.metric]}
              </p>
            </div>
            <div className="flex flex-wrap items-center gap-3">
              {result && (
                <>
                  <a
                    href={getScreeningExportUrl(detail.id, "csv")}
                    className="rounded-lg bg-cyan-400 px-4 py-2 text-xs font-semibold text-slate-950"
                  >
                    Export CSV
                  </a>
                  <a
                    href={getScreeningExportUrl(detail.id, "json")}
                    className="rounded-lg border border-slate-700 px-4 py-2 text-xs text-slate-200 hover:bg-slate-800"
                  >
                    Export JSON
                  </a>
                </>
              )}
              {!terminal && (
                <button type="button" onClick={handleCancel} disabled={cancelling || Boolean(detail.cancel_requested_at)}
                  className="rounded-lg border border-red-800 px-4 py-2 text-red-300 disabled:opacity-50">
                  {detail.cancel_requested_at ? "Cancel requested…" : "Cancel"}
                </button>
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

        {result && <Summary result={result} />}
        {result && result.warnings.length > 0 && (
          <section className="rounded-2xl border border-amber-800 bg-amber-950/30 p-6">
            <h2 className="text-lg font-semibold text-amber-200">Warnings</h2>
            <ul className="mt-3 list-inside list-disc space-y-2 text-sm text-amber-100">
              {result.warnings.map((w) => <li key={w}>{w}</li>)}
            </ul>
          </section>
        )}
        {result?.recommended && (
          <Recommended
            screeningId={detail.id}
            screeningName={detail.name}
            modelContext={modelContext}
            result={result}
            candidate={result.recommended}
          />
        )}
        {result && <AgreementPlot result={result} />}
        {result && <CandidateTable result={result} />}
        {result && (result.top_errors.length > 0 || result.audit_errors.length > 0) && (
          <div className="grid gap-6 lg:grid-cols-2">
            <ErrorTable title="Surrogate error on top-k" rows={result.top_errors} />
            <ErrorTable title="Surrogate error on random audit" rows={result.audit_errors} />
          </div>
        )}
        {result && result.skipped_samples.length > 0 && (
          <details className="rounded-2xl border border-slate-800 bg-slate-900 p-6 text-sm">
            <summary className="cursor-pointer font-semibold">Excluded sample days ({result.skipped_samples.length})</summary>
            <ul className="mt-3 space-y-1 text-slate-400">
              {result.skipped_samples.map((s, i) => (
                <li key={i}><span className="font-mono text-amber-300">{s.reason_code}</span> {s.city_id} {s.sample_date_local}: {s.message}</li>
              ))}
            </ul>
          </details>
        )}
      </div>
    </main>
  );
}

function Summary({ result }: { result: ScreeningResult }) {
  const budget = simulationBudget(result);
  const cards: [string, string][] = [
    ["Sample days (in domain / total)", `${result.in_domain_sample_count} / ${result.sample_count}`],
    ["Valid materials", `${result.valid_material_count} (${result.rejected_material_count} impossible)`],
    ["Surrogate-feasible", String(result.surrogate_feasible_count)],
    ["Physics simulations used", budget.used.toLocaleString()],
    ["Full-physics equivalent", budget.full.toLocaleString()],
    ["Saving", budget.ratio === null ? "—" : `${budget.ratio.toFixed(1)}×`],
    ["Top-k rank agreement (Spearman)", formatNumber(result.top_k_spearman, 2)],
    ["Surrogate rank 1 confirmed", result.top1_confirmed === null ? "—" : result.top1_confirmed ? "yes" : "no"],
  ];
  return (
    <section className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
      <div className="flex flex-wrap items-center gap-2 md:col-span-2 lg:col-span-4">
        <TemporalBadge status={result.temporal_status} />
        {result.interval_calibrated && (
          <span className="rounded-full bg-emerald-950 px-2.5 py-1 text-xs text-emerald-300">
            calibrated aggregate intervals
          </span>
        )}
      </div>
      {cards.map(([label, value]) => (
        <div key={label} className="rounded-xl border border-slate-800 bg-slate-900 p-5">
          <p className="text-sm text-slate-400">{label}</p>
          <p className="mt-2 text-xl font-semibold text-cyan-300">{value}</p>
        </div>
      ))}
      <p className="text-xs text-slate-500 md:col-span-2 lg:col-span-4">
        target mode {result.target_mode} · ranking {result.ranking} ·{" "}
        {result.city_aggregation ? `city aggregation ${result.city_aggregation} · ` : ""}
        {result.sampling_strategy ? `sampling ${result.sampling_strategy} · ` : ""}
        prediction {result.prediction_seconds.toFixed(2)} s ·
        physics {result.physics_seconds.toFixed(1)} s · model {result.model_version} · fingerprint {result.parameter_fingerprint.slice(0, 12)}…
      </p>
    </section>
  );
}

function usedMetrics(result: ScreeningResult): MetricName[] {
  const metrics = new Set<MetricName>(result.constraints.map((c) => c.metric));
  if (result.objective.metric !== "material_demand") metrics.add(result.objective.metric);
  return [...metrics];
}

function Recommended({
  screeningId,
  screeningName,
  modelContext,
  result,
  candidate,
}: {
  screeningId: string;
  screeningName: string;
  modelContext: SurrogateModelContext | null;
  result: ScreeningResult;
  candidate: ScreeningCandidate;
}) {
  return (
    <section className={`rounded-2xl border p-6 ${candidate.physics_feasible ? "border-emerald-800 bg-emerald-950/30" : "border-red-800 bg-red-950/30"}`}>
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-wide opacity-70">Recommended (physics rank 1)</p>
          <p className="mt-1 text-lg">
            {Object.entries(candidate.parameters).map(([k, v]) => `${VARIABLE_LABELS[k as DecisionVariableName] ?? k} = ${v.toFixed(3)}`).join(" · ")}
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-3">
          <Link
            href={`/simulations/weather?screening=${encodeURIComponent(screeningId)}`}
            className="rounded-lg bg-cyan-400 px-4 py-2 text-xs font-semibold text-slate-950 hover:bg-cyan-300"
          >
            Simulate 2h trajectory →
          </Link>
          <Link
            href={`/global-analysis?screening=${encodeURIComponent(screeningId)}`}
            className="rounded-lg border border-cyan-700 px-4 py-2 text-xs font-medium text-cyan-300 hover:bg-cyan-950"
          >
            Global Climate Batch →
          </Link>
          {modelContext && (
            <SaveCandidateButton
              baseMaterial={modelContext.base_material}
              parameters={candidate.parameters}
              defaultName={`${screeningName} (rank-1)`}
              sourceReference={`surrogate screening ${screeningId}`}
            />
          )}
        </div>
      </div>
      <p className="mt-2 text-sm text-slate-300">
        {candidate.physics_feasible ? "Satisfies all constraints in physics." : "No verified candidate satisfies the constraints; this one has the smallest violation."}
        {" "}Surrogate rank {candidate.surrogate_rank ?? "—"}.
      </p>
      <dl className="mt-4 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
        {usedMetrics(result).map((m) => (
          <div key={m}>
            <dt className="text-slate-400">{METRIC_LABELS[m]}</dt>
            <dd className="mt-1 font-mono">physics {formatNumber(candidate.physics?.[m], 3)} · surrogate {formatNumber(candidate.surrogate[m]?.value, 3)}</dd>
          </div>
        ))}
      </dl>
      {candidate.per_city_surrogate && Object.keys(candidate.per_city_surrogate).length > 1 && (
        <details className="mt-4 rounded-xl border border-slate-800 bg-slate-950/60 p-4 text-xs">
          <summary className="cursor-pointer font-semibold text-slate-300">
            Per-city breakdown ({Object.keys(candidate.per_city_surrogate).length} cities ·{" "}
            {result.city_aggregation ?? "mean"} rule)
          </summary>
          <div className="mt-3 overflow-x-auto">
            <table className="w-full text-left">
              <thead className="border-b border-slate-800 text-slate-400">
                <tr>
                  <th className="px-2 py-1.5">City</th>
                  {usedMetrics(result).map((m) => (
                    <th key={m} className="px-2 py-1.5">
                      {METRIC_LABELS[m]} (S / P)
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {Object.keys(candidate.per_city_surrogate).map((cid) => (
                  <tr key={cid} className="border-b border-slate-900 font-mono">
                    <td className="px-2 py-1.5 text-slate-300">{cid}</td>
                    {usedMetrics(result).map((m) => (
                      <td key={m} className="px-2 py-1.5 text-cyan-200">
                        {formatNumber(candidate.per_city_surrogate?.[cid]?.[m], 3)} /{" "}
                        {formatNumber(candidate.per_city_physics?.[cid]?.[m], 3)}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </details>
      )}
    </section>
  );
}

function AgreementPlot({ result }: { result: ScreeningResult }) {
  const metric = result.objective.metric;
  if (metric === "material_demand" || result.candidates.every((c) => c.physics === null)) return null;

  const roles: CandidateRole[] = ["top", "audit", "base"];
  const traces: Data[] = roles.map((role) => {
    const cs = result.candidates.filter((c) => c.role === role && c.physics !== null && c.surrogate[metric]);
    return {
      type: "scatter", mode: "markers", name: ROLE_LABELS[role],
      x: cs.map((c) => c.surrogate[metric].value),
      y: cs.map((c) => c.physics![metric]),
      error_x: {
        type: "data", symmetric: false,
        array: cs.map((c) => c.surrogate[metric].upper - c.surrogate[metric].value),
        arrayminus: cs.map((c) => c.surrogate[metric].value - c.surrogate[metric].lower),
      },
      marker: { color: ROLE_COLORS[role], size: 10 },
    };
  });
  const values = result.candidates.flatMap((c) =>
    c.physics ? [c.physics[metric], c.surrogate[metric]?.lower ?? c.physics[metric], c.surrogate[metric]?.upper ?? c.physics[metric]] : [],
  );
  const low = Math.min(...values);
  const high = Math.max(...values);
  traces.push({ type: "scatter", mode: "lines", name: "y = x", x: [low, high], y: [low, high],
    line: { color: "#64748b", dash: "dash" }, hoverinfo: "skip" });

  return (
    <section className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-4 text-xl font-semibold">Surrogate vs physics: {METRIC_LABELS[metric]}</h2>
      <Plot data={traces}
        layout={{
          autosize: true, height: 440, paper_bgcolor: "#0f172a", plot_bgcolor: "#0f172a",
          font: { color: "#cbd5e1" }, margin: { l: 65, r: 30, t: 20, b: 60 },
          xaxis: { title: { text: "Surrogate (aggregated interval)" }, gridcolor: "#334155" },
          yaxis: { title: { text: "Physics" }, gridcolor: "#334155" },
          legend: { orientation: "h", y: -0.25 },
        }}
        config={{ responsive: true, displaylogo: false }} useResizeHandler style={{ width: "100%", height: "100%" }} />
    </section>
  );
}

function CandidateTable({ result }: { result: ScreeningResult }) {
  const parameterNames = Object.keys(result.candidates[0]?.parameters ?? {});
  const metrics = usedMetrics(result);
  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Verified candidates</h2>
      <table className="mt-4 w-full min-w-[64rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Role</th><th className="px-3 py-2">Surrogate rank</th><th className="px-3 py-2">Physics rank</th>
            {parameterNames.map((p) => <th key={p} className="px-3 py-2">{VARIABLE_LABELS[p as DecisionVariableName] ?? p}</th>)}
            {metrics.map((m) => <th key={m} className="px-3 py-2">{METRIC_LABELS[m]}<span className="block text-xs">surrogate [interval] / physics</span></th>)}
            <th className="px-3 py-2">Feasible (S / P)</th>
          </tr>
        </thead>
        <tbody>
          {result.candidates.map((c) => (
            <tr key={`${c.role}-${c.material_index}`} className={`border-b border-slate-800 ${c.physics_rank === 1 ? "bg-emerald-950/30" : ""}`}>
              <td className="px-3 py-2" style={{ color: ROLE_COLORS[c.role] }}>{ROLE_LABELS[c.role]}</td>
              <td className="px-3 py-2">{c.surrogate_rank ?? "—"}</td>
              <td className="px-3 py-2">{c.physics_rank ?? "—"}</td>
              {parameterNames.map((p) => <td key={p} className="px-3 py-2 font-mono">{c.parameters[p]?.toFixed(3)}</td>)}
              {metrics.map((m) => {
                const s = c.surrogate[m];
                return (
                  <td key={m} className="px-3 py-2 font-mono text-xs">
                    {s ? `${s.value.toFixed(3)} [${s.lower.toFixed(3)}, ${s.upper.toFixed(3)}]` : "—"}
                    <span className={`block ${c.inside_interval?.[m] === false ? "text-amber-300" : "text-emerald-300"}`}>
                      {formatNumber(c.physics?.[m], 3)}
                    </span>
                  </td>
                );
              })}
              <td className="px-3 py-2">
                {c.surrogate_feasible ? "yes" : "no"} / {c.physics_feasible === null ? "—" : c.physics_feasible ? "yes" : "no"}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function ErrorTable({ title, rows }: { title: string; rows: ScreeningTargetError[] }) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-lg font-semibold">{title}</h2>
      {rows.length === 0 ? <p className="mt-3 text-sm text-slate-500">No rows.</p> : (
        <table className="mt-3 w-full text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr><th className="px-3 py-2">Target</th><th className="px-3 py-2">n</th><th className="px-3 py-2">MAE</th>
              <th className="px-3 py-2">Max |error|</th><th className="px-3 py-2">Coverage</th></tr>
          </thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.target} className="border-b border-slate-800">
                <td className="px-3 py-2">{METRIC_LABELS[r.target] ?? r.target}</td>
                <td className="px-3 py-2">{r.count}</td>
                <td className="px-3 py-2 font-mono">{r.mae.toFixed(4)}</td>
                <td className="px-3 py-2 font-mono">{r.max_abs_error.toFixed(4)}</td>
                <td className="px-3 py-2 font-mono">{(r.interval_coverage * 100).toFixed(0)} %</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}