"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { getAtlasVerification } from "@/lib/api-client";
import {
  ATLAS_METRIC_LABELS,
  VERDICT_LABELS,
  verificationVerdict,
  type VerificationVerdict,
} from "@/lib/atlas";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import { isTerminalBatchStatus } from "@/lib/global-batch-progress";
import { VARIABLE_LABELS } from "@/lib/optimization-labels";
import type { AtlasVerificationComparison, AtlasVerificationRecord } from "@/types/atlas";
import type { DecisionVariableName } from "@/types/optimization";

const POLL_MS = 10000;
const VERDICT_STYLES: Record<VerificationVerdict, string> = {
  passed: "border-emerald-800 bg-emerald-950 text-emerald-300",
  failed: "border-red-800 bg-red-950 text-red-300",
  provisional: "border-amber-800 bg-amber-950 text-amber-300",
  not_evaluated: "border-slate-700 bg-slate-950 text-slate-400",
};

export function AtlasVerificationPanel({ atlasId, record }: { atlasId: string; record: AtlasVerificationRecord }) {
  const [comparison, setComparison] = useState<AtlasVerificationComparison | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const next = await getAtlasVerification(atlasId, record.batch_id);
        if (disposed) return;
        setComparison(next);
        setError("");
        if (!isTerminalBatchStatus(next.batch_status)) timer = window.setTimeout(load, POLL_MS);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load verification");
        timer = window.setTimeout(load, POLL_MS * 2);
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [atlasId, record.batch_id]);

  const verdict = comparison ? verificationVerdict(comparison) : null;

  return (
    <article className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h3 className="text-lg font-semibold">{record.label}</h3>
          <p className="mt-1 font-mono text-xs text-slate-500">
            {Object.entries(record.parameters)
              .map(([k, v]) => `${VARIABLE_LABELS[k as DecisionVariableName] ?? k} = ${v.toFixed(3)}`)
              .join(" · ")}
          </p>
        </div>
        <div className="flex items-center gap-3 text-sm">
          <Link href={`/global-analysis/${record.batch_id}`} className="font-mono text-cyan-300 hover:underline">
            batch {record.batch_id.slice(0, 8)}
          </Link>
          <span className="text-slate-400">{comparison?.batch_status ?? "loading…"}</span>
          {verdict && (
            <span
              title={verdict === "provisional" ? "The batch is still running; no verdict yet" : undefined}
              className={`rounded-full border px-2.5 py-1 text-xs font-medium ${VERDICT_STYLES[verdict]}`}
            >
              {VERDICT_LABELS[verdict]}
            </span>
          )}
        </div>
      </div>

      {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
      {verdict === "provisional" && (
        <p className="mt-3 text-sm text-amber-200">
          Provisional comparison over the cities completed so far; it becomes a verdict when the batch finishes.
        </p>
      )}

      {comparison && comparison.metrics.length > 0 && (
        <table className="mt-4 w-full text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-2">Metric</th><th className="px-3 py-2">n</th>
              <th className="px-3 py-2">MAE</th><th className="px-3 py-2">Bias</th>
              <th className="px-3 py-2">Max |error|</th><th className="px-3 py-2">Coverage</th>
              <th className="px-3 py-2">Spearman</th><th className="px-3 py-2">Spread</th><th className="px-3 py-2">Limit</th>
              <th className="px-3 py-2">Pass</th>
            </tr>
          </thead>
          <tbody>
            {comparison.metrics.map((m) => (
              <tr key={m.metric} className="border-b border-slate-800">
                <td className="px-3 py-2 text-slate-300">{ATLAS_METRIC_LABELS[m.metric] ?? m.metric}</td>
                <td className="px-3 py-2">{m.count}</td>
                <td className="px-3 py-2 font-mono">{formatNumber(m.mae, 3)}</td>
                <td className="px-3 py-2 font-mono">{formatSignedNumber(m.bias, 3)}</td>
                <td className="px-3 py-2 font-mono">{formatNumber(m.max_abs_error, 3)}</td>
                <td className="px-3 py-2 font-mono">
                  {m.interval_coverage === null ? "—" : `${(m.interval_coverage * 100).toFixed(0)} %`}
                </td>
                <td className="px-3 py-2 font-mono">
                  {formatNumber(m.spearman, 2)}
                  {m.rank_gated === false && <span className="ml-1 text-xs text-slate-500">(not gated)</span>}
                </td>
                <td className="px-3 py-2 font-mono">{formatNumber(m.physics_spread, 3)}</td>
                <td className="px-3 py-2 font-mono">{m.limit === null ? "reported" : formatNumber(m.limit, 3)}</td>
                <td className={`px-3 py-2 ${m.passed === false ? "text-red-300" : m.passed ? "text-emerald-300" : "text-slate-500"}`}>
                  {m.passed === null ? "—" : m.passed ? "yes" : "no"}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}

      {comparison && comparison.rows.length > 0 && (
        <details className="mt-4 text-sm">
          <summary className="cursor-pointer text-slate-400">Per-city rows ({comparison.rows.length})</summary>
          <table className="mt-3 w-full text-left text-xs">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr>
                <th className="px-3 py-2">City</th><th className="px-3 py-2">Metric</th>
                <th className="px-3 py-2">Atlas [interval]</th><th className="px-3 py-2">Physics</th>
                <th className="px-3 py-2">Error</th>
              </tr>
            </thead>
            <tbody>
              {comparison.rows.map((r) => (
                <tr key={`${r.city_id}-${r.metric}`} className="border-b border-slate-800">
                  <td className="px-3 py-2">{r.city_name}</td>
                  <td className="px-3 py-2 font-mono">{r.metric}</td>
                  <td className="px-3 py-2 font-mono">
                    {formatNumber(r.atlas, 3)}
                    {r.atlas_lower !== null && ` [${formatNumber(r.atlas_lower, 3)}, ${formatNumber(r.atlas_upper, 3)}]`}
                  </td>
                  <td className={`px-3 py-2 font-mono ${r.inside_interval === false ? "text-amber-300" : "text-emerald-300"}`}>
                    {formatNumber(r.physics, 3)}
                  </td>
                  <td className="px-3 py-2 font-mono">
                    {r.compared ? formatSignedNumber(r.error, 3) : <span className="text-slate-500">{r.reason}</span>}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </details>
      )}

      {comparison?.warnings.map((w) => (
        <p key={w} className="mt-3 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">{w}</p>
      ))}
    </article>
  );
}