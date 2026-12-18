"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useMemo, useState } from "react";
import type { Data } from "plotly.js";

import {
  getGlobalBatchDiurnal,
  getGlobalBatchDiurnalExportUrl,
  getGlobalBatchDiurnalGeoJson,
} from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import {
  DIURNAL_METRIC_LABELS,
  DIURNAL_METRIC_UNITS,
  formatLocalHour,
} from "@/lib/global-batch-diurnal";
import { isTerminalBatchStatus } from "@/lib/global-batch-progress";
import {
  DIURNAL_METRIC_KEYS,
  type DiurnalMetricKey,
  type GeoJsonFeatureCollection,
  type GlobalBatchDiurnalDetail,
} from "@/types/global-batch";

const GlobalAdaptationMap = dynamic(
  () => import("@/components/global-adaptation-map"),
  {
    ssr: false,
    loading: () => (
      <div className="flex h-[32rem] items-center justify-center rounded-2xl bg-slate-950 text-slate-400">
        Loading diurnal window-mean map…
      </div>
    ),
  },
);

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

export default function GlobalBatchDiurnalDetailPage() {
  const { groupId } = useParams<{ groupId: string }>();
  const [detail, setDetail] = useState<GlobalBatchDiurnalDetail | null>(null);
  const [geoJson, setGeoJson] = useState<GeoJsonFeatureCollection | null>(null);
  const [metric, setMetric] = useState<DiurnalMetricKey>(
    "net_comfort_benefit_degree_hours",
  );
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const next = await getGlobalBatchDiurnal(groupId);
        if (disposed) return;
        setDetail(next);
        setError("");
        if (next.completed_hours.length > 0) {
          getGlobalBatchDiurnalGeoJson(groupId)
            .then((geo) => {
              if (!disposed) setGeoJson(geo);
            })
            .catch(() => {
              // Optional map overlay
            });
        }
        if (!isTerminalBatchStatus(next.status)) {
          timer = window.setTimeout(load, 4000);
        }
      } catch (caught) {
        if (!disposed) {
          setError(
            caught instanceof Error
              ? caught.message
              : "Unable to load diurnal profile detail.",
          );
        }
      }
    }

    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [groupId]);

  const chartTraces = useMemo<Data[]>(() => {
    if (!detail || detail.cities.length === 0) return [];
    const xLabels = detail.start_hours.map((h) => formatLocalHour(h));
    return detail.cities
      .filter((c) => c.metrics[metric]?.n_windows > 0)
      .slice(0, 12)
      .map((city) => ({
        type: "scatter",
        mode: "lines+markers",
        name: city.city_name,
        x: xLabels,
        y: detail.start_hours.map(
          (h) => city.metrics[metric]?.values_by_hour?.[String(h)] ?? null,
        ),
        connectgaps: true,
      }));
  }, [detail, metric]);

  if (!detail) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        <div className="mx-auto max-w-7xl">
          {error ? (
            <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
              {error}
            </div>
          ) : (
            <p className="text-slate-400">Loading multi-window diurnal profile…</p>
          )}
        </div>
      </main>
    );
  }

  const unit = DIURNAL_METRIC_UNITS[metric];
  const label = DIURNAL_METRIC_LABELS[metric];

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-[95rem] space-y-8 px-6 py-10">
        <nav className="flex items-center gap-2 text-sm text-slate-400">
          <Link href="/global-analysis" className="hover:text-white">
            Global Analysis
          </Link>
          <span>/</span>
          <Link href="/global-analysis/diurnal" className="hover:text-white">
            Diurnal Profiles
          </Link>
          <span>/</span>
          <span className="text-slate-200">{detail.name}</span>
        </nav>

        <header className="flex flex-wrap items-start justify-between gap-4 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div>
            <p className="text-xs uppercase tracking-wide text-cyan-400">
              Multi-Window Diurnal Climate Adaptation Profile (Stage 36)
            </p>
            <h1 className="mt-2 text-3xl font-bold">{detail.name}</h1>
            <p className="mt-2 text-sm text-slate-400">
              Group ID:{" "}
              <span className="font-mono text-slate-300">
                {detail.diurnal_group_id}
              </span>{" "}
              · Year: <span className="font-mono text-slate-200">{detail.year}</span> ·
              Windows:{" "}
              <span className="font-mono text-slate-200">
                {detail.start_hours.map((h) => formatLocalHour(h)).join(", ")}
              </span>{" "}
              ({detail.duration_minutes} min each) · Status:{" "}
              <span className="font-semibold text-cyan-300">{detail.status}</span> (
              {detail.progress}%)
            </p>
          </div>
          <div className="flex flex-wrap gap-3">
            {detail.batches.length >= 2 && (
              <Link
                href={`/global-analysis/compare?ids=${detail.batches
                  .slice(0, 6)
                  .map((b) => b.batch_id)
                  .join(",")}`}
                className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200 hover:bg-slate-800"
              >
                Compare Child Windows
              </Link>
            )}
            <a
              href={getGlobalBatchDiurnalExportUrl(
                detail.diurnal_group_id,
                "csv",
              )}
              className="rounded-lg bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
            >
              Export Diurnal CSV
            </a>
            <a
              href={getGlobalBatchDiurnalExportUrl(
                detail.diurnal_group_id,
                "json",
              )}
              className="rounded-lg border border-cyan-700 px-4 py-2 text-sm text-cyan-300 hover:bg-cyan-950"
            >
              Export JSON
            </a>
          </div>
        </header>

        {detail.warnings.length > 0 && (
          <section className="rounded-2xl border border-amber-800 bg-amber-950/30 p-5 text-sm text-amber-200">
            <ul className="list-inside list-disc space-y-1">
              {detail.warnings.map((w) => (
                <li key={w}>{w}</li>
              ))}
            </ul>
          </section>
        )}

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Member Local-Hour Window Batches</h2>
          <div className="mt-4 overflow-x-auto">
            <table className="w-full min-w-[44rem] text-left text-sm">
              <thead className="border-b border-slate-700 text-slate-400">
                <tr>
                  <th className="px-3 py-2">Local Start Hour</th>
                  <th className="px-3 py-2">Duration</th>
                  <th className="px-3 py-2">Batch</th>
                  <th className="px-3 py-2">Status</th>
                  <th className="px-3 py-2">Progress</th>
                  <th className="px-3 py-2">Cities Completed</th>
                </tr>
              </thead>
              <tbody>
                {detail.batches.map((b) => (
                  <tr key={b.batch_id} className="border-b border-slate-800">
                    <td className="px-3 py-2 font-mono font-semibold text-cyan-300">
                      {formatLocalHour(b.local_start_hour)}
                    </td>
                    <td className="px-3 py-2 font-mono text-xs text-slate-300">
                      {b.duration_minutes} min
                    </td>
                    <td className="px-3 py-2">
                      <Link
                        href={`/global-analysis/${b.batch_id}`}
                        className="font-mono text-slate-200 hover:text-cyan-300 hover:underline"
                      >
                        {b.batch_id.slice(0, 8)}
                      </Link>
                    </td>
                    <td className="px-3 py-2">{b.status.replace("_", " ")}</td>
                    <td className="px-3 py-2">
                      <div className="flex items-center gap-3">
                        <div className="h-2 w-28 overflow-hidden rounded-full bg-slate-800">
                          <div
                            className="h-full bg-cyan-400"
                            style={{ width: `${b.progress}%` }}
                          />
                        </div>
                        <span className="text-xs text-slate-400">{b.progress}%</span>
                      </div>
                    </td>
                    <td className="px-3 py-2 text-slate-300">
                      {b.completed_city_count} / {b.total_city_count}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>

        {geoJson && geoJson.features.length > 0 && (
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="mb-4 text-xl font-semibold">
              Diurnal Window-Mean Map (
              {detail.completed_hours.map((h) => formatLocalHour(h)).join(", ")})
            </h2>
            <GlobalAdaptationMap data={geoJson} />
          </section>
        )}

        <section className="space-y-5 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <h2 className="text-xl font-semibold">
                Diurnal Exposure Window Profile — {label} ({unit})
              </h2>
              <p className="mt-1 text-xs text-slate-400">
                Tracks time-of-day shifts between solar-dominated daytime cooling and nocturnal /
                evening radiative overcooling across local hours.
              </p>
            </div>
            <div className="flex flex-wrap gap-2 text-xs">
              {DIURNAL_METRIC_KEYS.map((key) => (
                <button
                  key={key}
                  type="button"
                  onClick={() => setMetric(key)}
                  className={`rounded-lg border px-3 py-1.5 ${
                    metric === key
                      ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                      : "border-slate-700 text-slate-400 hover:border-slate-500"
                  }`}
                >
                  {DIURNAL_METRIC_LABELS[key]}
                </button>
              ))}
            </div>
          </div>

          {chartTraces.length > 0 && (
            <div className="h-80 w-full rounded-xl border border-slate-800 bg-slate-950 p-2">
              <Plot
                data={chartTraces}
                layout={{
                  autosize: true,
                  paper_bgcolor: "rgba(0,0,0,0)",
                  plot_bgcolor: "rgba(0,0,0,0)",
                  font: { color: "#cbd5e1", size: 11 },
                  margin: { l: 55, r: 20, t: 20, b: 50 },
                  yaxis: {
                    title: { text: `${label} (${unit})` },
                    gridcolor: "#1e293b",
                  },
                  xaxis: {
                    title: { text: "Local Exposure Start Hour" },
                    gridcolor: "#1e293b",
                  },
                  legend: { orientation: "h", y: 1.15 },
                }}
                config={{ displayModeBar: false, responsive: true }}
                style={{ width: "100%", height: "100%" }}
              />
            </div>
          )}

          <div className="overflow-x-auto">
            <table className="w-full min-w-[68rem] text-left text-sm">
              <thead className="border-b border-slate-700 text-slate-400">
                <tr>
                  <th className="px-3 py-2">City</th>
                  <th className="px-3 py-2">Windows (n)</th>
                  <th className="px-3 py-2">Window Mean ({unit})</th>
                  <th className="px-3 py-2">Spread ({unit})</th>
                  <th className="px-3 py-2">Best Hour</th>
                  <th className="px-3 py-2">Worst Hour</th>
                  <th className="px-3 py-2">Min .. Max</th>
                  {detail.start_hours.map((h) => (
                    <th key={h} className="px-3 py-2 font-mono">
                      {formatLocalHour(h)}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {detail.cities.map((city) => {
                  const stat = city.metrics[metric];
                  return (
                    <tr key={city.city_id} className="border-b border-slate-800">
                      <td className="px-3 py-2">
                        <span className="font-medium text-slate-200">
                          {city.city_name}
                        </span>
                        <span className="ml-2 text-xs text-slate-500">
                          {city.country}
                        </span>
                      </td>
                      <td className="px-3 py-2 font-mono">
                        {stat?.n_windows ?? 0}
                      </td>
                      <td className="px-3 py-2 font-mono font-semibold text-cyan-300">
                        {formatNumber(stat?.window_mean ?? null, 3)}
                      </td>
                      <td className="px-3 py-2 font-mono text-slate-300">
                        {formatNumber(stat?.spread ?? null, 3)}
                      </td>
                      <td className="px-3 py-2 font-mono text-emerald-300">
                        {formatLocalHour(stat?.best_hour)}
                      </td>
                      <td className="px-3 py-2 font-mono text-amber-300">
                        {formatLocalHour(stat?.worst_hour)}
                      </td>
                      <td className="px-3 py-2 font-mono text-xs text-slate-300">
                        {stat?.minimum != null && stat?.maximum != null
                          ? `${formatNumber(stat.minimum, 3)} .. ${formatNumber(stat.maximum, 3)}`
                          : "—"}
                      </td>
                      {detail.start_hours.map((h) => (
                        <td
                          key={h}
                          className="px-3 py-2 font-mono text-xs text-slate-400"
                        >
                          {formatNumber(
                            stat?.values_by_hour?.[String(h)] ?? null,
                            3,
                          )}
                        </td>
                      ))}
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </section>
      </div>
    </main>
  );
}
