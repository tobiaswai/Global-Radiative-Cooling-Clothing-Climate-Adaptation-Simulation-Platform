"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { listScreenings } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import { TERMINAL_SCREENING } from "@/lib/screening";
import type { Screening } from "@/types/surrogate";

export default function ScreeningListPage() {
  const [items, setItems] = useState<Screening[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const response = await listScreenings();
        if (disposed) return;
        setItems(response.items);
        setError("");
        if (response.items.some((s) => !TERMINAL_SCREENING.has(s.status))) timer = window.setTimeout(load, 5000);
      } catch (caught) {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load screenings");
      } finally {
        if (!disposed) setLoading(false);
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, []);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <nav className="mb-4 text-sm text-slate-400">
          <Link href="/surrogate" className="hover:text-white">Surrogate models</Link> / <span className="text-slate-200">Screenings</span>
        </nav>
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <h1 className="text-3xl font-bold">Surrogate Screenings</h1>
            <p className="mt-2 max-w-3xl text-slate-400">
              Rank a material space with the surrogate, then verify the top candidates, a random audit set and the
              base garment with physics. Recommendations are taken from physics results only (ADR 0015).
            </p>
          </div>
          <Link href="/surrogate/screenings/new" className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950">
            New screening
          </Link>
        </header>

        {error && <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-900 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-4">Name</th><th className="px-5 py-4">Status</th>
                <th className="px-5 py-4">Progress</th><th className="px-5 py-4">Model</th><th className="px-5 py-4">Created</th>
              </tr>
            </thead>
            <tbody>
              {items.map((s) => (
                <tr key={s.id} className="border-t border-slate-800">
                  <td className="px-5 py-4">
                    <Link href={`/surrogate/screenings/${s.id}`} className="text-cyan-300 hover:underline">{s.name}</Link>
                    <p className="font-mono text-xs text-slate-500">{s.id.slice(0, 8)}</p>
                  </td>
                  <td className="px-5 py-4">{s.status}<p className="text-xs text-slate-500">{s.stage}</p></td>
                  <td className="px-5 py-4">{s.progress}%</td>
                  <td className="px-5 py-4 font-mono text-xs">{s.model_id?.slice(0, 8) ?? "—"}</td>
                  <td className="px-5 py-4 text-slate-400">{formatRelativeTime(s.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {loading && <div className="p-10 text-center text-slate-400">Loading…</div>}
          {!loading && items.length === 0 && <div className="p-10 text-center text-slate-400">No screenings yet.</div>}
        </section>
      </div>
    </main>
  );
}