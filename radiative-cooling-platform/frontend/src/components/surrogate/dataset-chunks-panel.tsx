"use client";

import { useEffect, useRef, useState } from "react";

import { getSurrogateDataset } from "@/lib/api-client";
import {
  anchorFormatLabel,
  hasStateAnchors,
  stateAnchorProgress,
} from "@/lib/surrogate-training";
import type { SurrogateDatasetDetail } from "@/types/surrogate";

const POLL_MS = 10000;

export function DatasetChunksPanel({
  datasetId,
  watching,
  onStateReady,
}: {
  datasetId: string;
  watching: boolean;
  onStateReady?: () => void;
}) {
  const [detail, setDetail] = useState<SurrogateDatasetDetail | null>(null);
  const [error, setError] = useState("");
  const readyRef = useRef(onStateReady);

  useEffect(() => {
    readyRef.current = onStateReady;
  }, [onStateReady]);

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const next = await getSurrogateDataset(datasetId);
        if (disposed) return;
        setDetail(next);
        setError("");
        const progress = stateAnchorProgress(next.chunks ?? []);
        if (progress.complete) readyRef.current?.();
        else if (watching) timer = window.setTimeout(load, POLL_MS);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load dataset");
        if (watching) timer = window.setTimeout(load, POLL_MS * 2);
      }
    }

    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [datasetId, watching]);

  if (error) return <p className="p-4 text-sm text-red-300">{error}</p>;
  if (!detail) return <p className="p-4 text-sm text-slate-500">Loading chunks…</p>;

  const chunks = detail.chunks ?? [];
  const progress = stateAnchorProgress(chunks);

  return (
    <div className="space-y-3 bg-slate-950/60 p-4">
      <p className="text-sm">
        State anchors (ADR 0020):{" "}
        <span className={progress.complete ? "text-emerald-300" : "text-amber-300"}>
          {progress.ready} / {progress.total} chunks
        </span>
        {watching && !progress.complete && (
          <span className="ml-2 text-slate-500">backfilling, refreshing…</span>
        )}
      </p>
      <div className="max-h-80 overflow-auto rounded-lg border border-slate-800">
        <table className="w-full min-w-[48rem] text-left text-xs">
          <thead className="sticky top-0 bg-slate-900 text-slate-500">
            <tr>
              <th className="px-3 py-2">City</th>
              <th className="px-3 py-2">Year</th>
              <th className="px-3 py-2">Month</th>
              <th className="px-3 py-2">Status</th>
              <th className="px-3 py-2">Rows</th>
              <th className="px-3 py-2">Anchors</th>
              <th className="px-3 py-2">Message</th>
            </tr>
          </thead>
          <tbody>
            {chunks.map((chunk) => (
              <tr key={chunk.id} className="border-t border-slate-800">
                <td className="px-3 py-1.5">{chunk.city_id}</td>
                <td className="px-3 py-1.5 font-mono">{chunk.year}</td>
                <td className="px-3 py-1.5 font-mono">{chunk.month}</td>
                <td className="px-3 py-1.5">{chunk.status}</td>
                <td className="px-3 py-1.5 font-mono">
                  {chunk.row_count?.toLocaleString() ?? "—"}
                </td>
                <td className={`px-3 py-1.5 ${hasStateAnchors(chunk) ? "text-emerald-300" : "text-amber-300"}`}>
                  {anchorFormatLabel(chunk)}
                </td>
                <td className="px-3 py-1.5 text-red-300">{chunk.error_message ?? ""}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
