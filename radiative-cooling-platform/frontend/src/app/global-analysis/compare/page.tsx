"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useMemo, useState } from "react";
import type { Data } from "plotly.js";

import { SelectField } from "@/components/forms/select-field";
import { compareGlobalBatches, getComparisonExportUrl } from "@/lib/api-client";
import { COMPARISON_METRIC_LABELS, memberLetter } from "@/lib/comparison-labels";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import type { BatchComparison } from "@/types/comparison";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

export default function ComparePage() {
  return (
    <Suspense fallback={<main className="min-h-screen bg-slate-950 p-10 text-slate-400">Loading…</main>}>
      <CompareContent />
    </Suspense>
  );
}

function CompareContent() {
  const params = useSearchParams();
  const idsText = params.get("ids") ?? "";
  const ids = useMemo(() => idsText.split(",").filter(Boolean), [idsText]);
  const [baseline, setBaseline] = useState<string | null>(params.get("baseline"));
  const [metric, setMetric] = useState("annual_average_skin_improvement_c");
  const [result, setResult] = useState<{ key: string; data: BatchComparison } | null>(null);
  const [error, setError] = useState("");
  const key = `${idsText}|${baseline ?? ""}`;

  useEffect(() => {
    if (ids.length < 2) return;
    let disposed = false;
    compareGlobalBatches(ids, baseline)
      .then((data) => { if (!disposed) { setResult({ key, data }); setError(""); } })
      .catch((caught: unknown) => { if (!disposed) setError(caught instanceof Error ? caught.message : "Comparison failed"); });
    return () => { disposed = true; };
  }, [ids, baseline, key]);

  const data = result?.key === key ? result.data : null;
  const baseIndex = data ? data.members.findIndex((m) => m.id === data.baseline_batch_id) : 0;
  const rows = data ? data.rows.filter((r) => r.metric === metric) : [];

  const chart: Data[] = data
    ? data.members.map((member, j) => ({
        type: "bar" as const, name: `${memberLetter(j)} ${member.name}`,
        x: rows.map((r) => r.city_name), y: rows.map((r) => r.values[j]),
      }))
    : [];

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-[95rem] space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/global-analysis/batches" className="hover:text-white">Batches</Link> /{" "}
          <span className="text-slate-200">Compare</span>
        </nav>
        <header className="flex flex-wrap items-center justify-between gap-4">
          <h1 className="text-3xl font-bold">Batch Comparison</h1>
          {ids.length >= 2 && (
            <a href={getComparisonExportUrl(ids, baseline)} className="rounded-lg border border-cyan-700 px-5 py-2 text-cyan-300">
              Download CSV
            </a>
          )}
        </header>

        {ids.length < 2 && <p className="text-amber-300">Select at least two batches on the batch list.</p>}
        {error && <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}
        {data?.warnings.map((w) => (
          <div key={w} className="rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">{w}</div>
        ))}

        {data && (
          <>
            <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <h2 className="mb-3 text-xl font-semibold">Batches</h2>
              <table className="w-full min-w-[60rem] text-left text-sm">
                <thead className="text-xs uppercase text-slate-500">
                  <tr><th className="px-3 py-2">Baseline</th><th className="px-3 py-2">Batch</th>
                    <th className="px-3 py-2">Environment</th><th className="px-3 py-2">Activity</th>
                    <th className="px-3 py-2">RC garment</th><th className="px-3 py-2">Model</th>
                    <th className="px-3 py-2">Completed cities</th></tr>
                </thead>
                <tbody>
                  {data.members.map((m, j) => (
                    <tr key={m.id} className="border-t border-slate-800">
                      <td className="px-3 py-2">
                        <input type="radio" name="baseline" checked={m.id === data.baseline_batch_id}
                          onChange={() => setBaseline(m.id)} className="accent-cyan-400" />
                      </td>
                      <td className="px-3 py-2">
                        <span className="mr-2 font-mono text-cyan-300">{memberLetter(j)}</span>
                        <Link href={`/global-analysis/${m.id}`} className="hover:underline">{m.name}</Link>
                        <p className="text-xs text-slate-500">{m.status}</p>
                      </td>
                      <td className="px-3 py-2 font-mono text-xs">{m.environment_label}</td>
                      <td className="px-3 py-2">{m.met} met · {m.walking_speed_m_s} m/s</td>
                      <td className="px-3 py-2">{m.rc_material_name}</td>
                      <td className="px-3 py-2 font-mono text-xs">{m.model_version ?? "—"}</td>
                      <td className="px-3 py-2">{m.completed_city_count}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </section>

            <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <h2 className="mb-3 text-xl font-semibold">What differs between the requests</h2>
              {data.request_differences.length === 0 ? (
                <p className="text-sm text-slate-500">Identical apart from name, cities and execution profile.</p>
              ) : (
                <table className="w-full text-left text-sm">
                  <tbody>
                    {data.request_differences.map((d) => (
                      <tr key={d.field} className="border-t border-slate-800">
                        <td className="px-3 py-2 font-mono text-xs text-slate-300">{d.field}</td>
                        {d.values.map((v, j) => (
                          <td key={j} className="px-3 py-2 font-mono text-xs">
                            <span className="text-cyan-300">{memberLetter(j)}</span> {String(v)}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </section>

            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <div className="grid gap-5 md:grid-cols-3">
                <SelectField label="Metric" value={metric}
                  options={data.metrics.map((m) => ({ value: m, label: COMPARISON_METRIC_LABELS[m] ?? m }))}
                  onChange={setMetric} />
              </div>
              <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-6">
                {data.members.map((m, j) => {
                  const s = data.summary.find((x) => x.metric === metric && x.batch_id === m.id);
                  const r = data.rank_agreement.find((x) => x.metric === metric && x.batch_id === m.id);
                  return (
                    <div key={m.id} className="rounded-xl border border-slate-800 bg-slate-950 p-4">
                      <dt className="text-xs text-slate-500">{memberLetter(j)} mean ({s?.city_count ?? 0} cities)</dt>
                      <dd className="mt-1 text-lg font-semibold text-cyan-300">{formatNumber(s?.mean, 3)}</dd>
                      {j !== baseIndex && (
                        <dd className="mt-1 text-xs text-slate-400">
                          Δ {formatSignedNumber(s?.mean_delta, 3)} · Spearman {formatNumber(r?.spearman, 2)}
                        </dd>
                      )}
                    </div>
                  );
                })}
              </dl>
            </section>

            <section className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
              <Plot data={chart}
                layout={{ autosize: true, height: 420, barmode: "group", paper_bgcolor: "#0f172a", plot_bgcolor: "#0f172a",
                  font: { color: "#cbd5e1" }, margin: { l: 65, r: 30, t: 20, b: 90 },
                  yaxis: { title: { text: COMPARISON_METRIC_LABELS[metric] ?? metric }, gridcolor: "#334155" },
                  legend: { orientation: "h", y: -0.35 } }}
                config={{ responsive: true, displaylogo: false }} useResizeHandler style={{ width: "100%", height: "100%" }} />
            </section>

            <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900">
              <table className="w-full min-w-[60rem] text-left text-sm">
                <thead className="bg-slate-950 text-xs uppercase text-slate-500">
                  <tr>
                    <th className="px-4 py-3">City</th>
                    {data.members.map((m, j) => <th key={m.id} className="px-4 py-3">{memberLetter(j)}</th>)}
                  </tr>
                </thead>
                <tbody>
                  {rows.map((row) => (
                    <tr key={row.city_id} className="border-t border-slate-800">
                      <td className="px-4 py-3">{row.city_name}<p className="text-xs text-slate-500">{row.country}</p></td>
                      {row.values.map((v, j) => {
                        const delta = row.deltas[j];
                        return (
                          <td key={j} className="px-4 py-3 font-mono">
                            {formatNumber(v, 3)}
                            {j !== baseIndex && delta !== null && (
                              <span className={`ml-2 text-xs ${delta >= 0 ? "text-emerald-300" : "text-red-300"}`}>
                                {formatSignedNumber(delta, 3)}
                              </span>
                            )}
                          </td>
                        );
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
              {Object.entries(data.missing_city_ids).some(([, cities]) => cities.length > 0) && (
                <p className="p-4 text-xs text-slate-500">
                  Not completed:{" "}
                  {data.members.map((m, j) => `${memberLetter(j)}: ${data.missing_city_ids[m.id]?.join(", ") || "none"}`).join(" · ")}
                </p>
              )}
            </section>
          </>
        )}
      </div>
    </main>
  );
}