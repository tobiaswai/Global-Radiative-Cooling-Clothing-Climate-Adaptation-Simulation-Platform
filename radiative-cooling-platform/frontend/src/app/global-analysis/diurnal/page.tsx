"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { listGlobalBatchDiurnal } from "@/lib/api-client";
import { formatLocalHour } from "@/lib/global-batch-diurnal";
import { isTerminalBatchStatus } from "@/lib/global-batch-progress";
import { formatRelativeTime } from "@/lib/relative-time";
import type { GlobalBatchDiurnalSummaryItem } from "@/types/global-batch";

const PAGE_SIZE = 20;
const REFRESH_MS = 10000;

export default function GlobalBatchDiurnalListPage() {
  const [items, setItems] = useState<GlobalBatchDiurnalSummaryItem[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const response = await listGlobalBatchDiurnal(PAGE_SIZE, offset);
        if (disposed) return;
        setItems(response.items);
        setTotal(response.total);
        setError("");
        if (response.items.some((s) => !isTerminalBatchStatus(s.status))) {
          timer = window.setTimeout(load, REFRESH_MS);
        }
      } catch (caught) {
        if (!disposed) {
          setError(
            caught instanceof Error
              ? caught.message
              : "Unable to load diurnal profile groups.",
          );
        }
      } finally {
        if (!disposed) setLoading(false);
      }
    }

    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [offset]);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Global Analysis · Stage 36</p>
            <h1 className="mt-2 text-3xl font-bold">Multi-Window Diurnal Profiles</h1>
            <p className="mt-2 max-w-3xl text-sm text-slate-400">
              Grouped multi-hour global adaptation batches comparing morning, midday, afternoon,
              and evening local exposure windows across cities.
            </p>
          </div>
          <div className="flex flex-wrap gap-3">
            <Link
              href="/global-analysis/series"
              className="rounded-lg border border-slate-700 px-5 py-2.5 text-slate-200 hover:bg-slate-800"
            >
              Multi-Year Series
            </Link>
            <Link
              href="/global-analysis/batches"
              className="rounded-lg border border-slate-700 px-5 py-2.5 text-slate-200 hover:bg-slate-800"
            >
              Single-Year Batches
            </Link>
            <Link
              href="/global-analysis"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950 hover:bg-cyan-300"
            >
              New Analysis / Diurnal
            </Link>
          </div>
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-900 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-4">Group</th>
                <th className="px-5 py-4">Name</th>
                <th className="px-5 py-4">Year</th>
                <th className="px-5 py-4">Local Start Hours</th>
                <th className="px-5 py-4">Duration</th>
                <th className="px-5 py-4">Status</th>
                <th className="px-5 py-4">Completed Windows</th>
                <th className="px-5 py-4">Created</th>
              </tr>
            </thead>
            <tbody>
              {items.map((group) => (
                <tr key={group.diurnal_group_id} className="border-t border-slate-800 bg-slate-950">
                  <td className="px-5 py-4">
                    <Link
                      href={`/global-analysis/diurnal/${group.diurnal_group_id}`}
                      className="font-mono text-cyan-300 hover:underline"
                    >
                      {group.diurnal_group_id.slice(0, 8)}
                    </Link>
                  </td>
                  <td className="px-5 py-4 text-slate-200">{group.name}</td>
                  <td className="px-5 py-4 font-mono text-slate-300">{group.year}</td>
                  <td className="px-5 py-4 font-mono text-xs text-slate-300">
                    {group.start_hours.map((h) => formatLocalHour(h)).join(", ")}
                  </td>
                  <td className="px-5 py-4 font-mono text-xs text-slate-300">
                    {group.duration_minutes} min
                  </td>
                  <td className="px-5 py-4">
                    <span
                      className={`rounded-full px-3 py-1 text-xs font-medium ${statusClass(group.status)}`}
                    >
                      {group.status.replace("_", " ")}
                    </span>
                  </td>
                  <td className="px-5 py-4 text-slate-300">
                    {group.completed_batch_count} / {group.batch_count}
                  </td>
                  <td className="px-5 py-4 text-slate-400">
                    {formatRelativeTime(group.created_at)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          {loading && <div className="p-10 text-center text-slate-400">Loading…</div>}
          {!loading && items.length === 0 && (
            <div className="p-10 text-center text-slate-400">
              No multi-window diurnal profile groups yet. Switch to &quot;Multi-Window Diurnal
              Profile&quot; on the Global Analysis form to launch one.
            </div>
          )}
        </section>

        <div className="mt-6 flex items-center justify-between text-sm text-slate-400">
          <span>
            {total === 0 ? "0" : `${offset + 1}–${Math.min(offset + PAGE_SIZE, total)}`} of {total}
          </span>
          <div className="flex gap-3">
            <button
              type="button"
              disabled={offset === 0}
              onClick={() => setOffset(Math.max(0, offset - PAGE_SIZE))}
              className="rounded-lg border border-slate-700 px-4 py-2 disabled:cursor-not-allowed disabled:opacity-50"
            >
              Previous
            </button>
            <button
              type="button"
              disabled={offset + PAGE_SIZE >= total}
              onClick={() => setOffset(offset + PAGE_SIZE)}
              className="rounded-lg border border-slate-700 px-4 py-2 disabled:cursor-not-allowed disabled:opacity-50"
            >
              Next
            </button>
          </div>
        </div>
      </div>
    </main>
  );
}

function statusClass(status: string): string {
  switch (status) {
    case "completed":
      return "bg-emerald-950 text-emerald-300";
    case "partial_completed":
      return "bg-amber-950 text-amber-300";
    case "running":
      return "bg-cyan-950 text-cyan-300";
    case "failed":
      return "bg-red-950 text-red-300";
    default:
      return "bg-slate-800 text-slate-300";
  }
}
