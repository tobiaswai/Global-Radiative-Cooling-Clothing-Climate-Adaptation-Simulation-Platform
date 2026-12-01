"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { listAtlases } from "@/lib/api-client";
import { TERMINAL_ATLAS } from "@/lib/atlas";
import { formatRelativeTime } from "@/lib/relative-time";
import type { Atlas } from "@/types/atlas";

export default function AtlasListPage() {
  const [items, setItems] = useState<Atlas[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const response = await listAtlases();
        if (disposed) return;
        setItems(response.items);
        setError("");
        if (response.items.some((a) => !TERMINAL_ATLAS.has(a.status))) timer = window.setTimeout(load, 5000);
      } catch (caught) {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load atlases");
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
          <Link href="/surrogate" className="hover:text-white">Surrogate models</Link> /{" "}
          <span className="text-slate-200">Climate atlases</span>
        </nav>
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <h1 className="text-3xl font-bold">Surrogate Climate Atlases</h1>
            <p className="mt-2 max-w-3xl text-slate-400">
              Weather context and physics anchors are computed once per city and sample day; afterwards any garment
              can be queried across all cities in under a second. Cities with too little in-domain weather are
              reported as &quot;physics required&quot;, and any candidate can be verified with a global batch (ADR 0018).
            </p>
          </div>
          <Link href="/surrogate/atlases/new" className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950">
            New atlas
          </Link>
        </header>

        {error && <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-900 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-4">Name</th><th className="px-5 py-4">Status</th>
                <th className="px-5 py-4">Progress</th><th className="px-5 py-4">Model</th>
                <th className="px-5 py-4">Physics</th><th className="px-5 py-4">Created</th>
              </tr>
            </thead>
            <tbody>
              {items.map((a) => (
                <tr key={a.id} className="border-t border-slate-800">
                  <td className="px-5 py-4">
                    <Link href={`/surrogate/atlases/${a.id}`} className="text-cyan-300 hover:underline">{a.name}</Link>
                    <p className="font-mono text-xs text-slate-500">{a.id.slice(0, 8)}</p>
                  </td>
                  <td className="px-5 py-4">
                    {a.status}
                    <p className="text-xs text-slate-500">{a.stage}</p>
                    {a.cancel_requested_at && <p className="text-xs text-amber-300">cancel requested</p>}
                  </td>
                  <td className="px-5 py-4">{a.progress}%</td>
                  <td className="px-5 py-4 font-mono text-xs">{a.model_id?.slice(0, 8) ?? "deleted"}</td>
                  <td className="px-5 py-4 font-mono text-xs">{a.model_version}</td>
                  <td className="px-5 py-4 text-slate-400">{formatRelativeTime(a.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {loading && <div className="p-10 text-center text-slate-400">Loading…</div>}
          {!loading && items.length === 0 && <div className="p-10 text-center text-slate-400">No atlases yet.</div>}
        </section>
      </div>
    </main>
  );
}