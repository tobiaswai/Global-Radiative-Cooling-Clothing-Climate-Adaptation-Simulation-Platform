"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import type { Data } from "plotly.js";
import { Suspense, useEffect, useMemo, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { ExperimentalOverlayPanel } from "@/components/simulation/experimental-overlay-panel";
import {
  compareSimulations,
  getSimulationComparisonExportUrl,
} from "@/lib/api-client";
import { memberLetter } from "@/lib/comparison-labels";
import type { OverlayScenario } from "@/lib/experimental-overlay";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import {
  DEFAULT_CORE_THRESHOLD_C,
  DEFAULT_SKIN_THRESHOLD_C,
  MIN_COMPARED_SIMULATIONS,
  SIMULATION_METRIC_LABELS,
  SIMULATION_SERIES_OPTIONS,
  type SimulationComparisonMetric,
} from "@/lib/simulation-comparison";
import { weatherSourceLabel } from "@/lib/weather-sources";
import type { SimulationComparison, SimulationSeriesChannel } from "@/types/comparison";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

export default function SimulationComparePage() {
  return (
    <Suspense
      fallback={
        <main className="min-h-screen bg-slate-950 p-10 text-slate-400">
          Loading comparison...
        </main>
      }
    >
      <SimulationCompareContent />
    </Suspense>
  );
}

function SimulationCompareContent() {
  const params = useSearchParams();
  const idsText = params.get("ids") ?? "";
  const ids = useMemo(() => idsText.split(",").filter(Boolean), [idsText]);

  const [baseline, setBaseline] = useState<string | null>(params.get("baseline"));
  const [skinThresholdC, setSkinThresholdC] = useState<number>(DEFAULT_SKIN_THRESHOLD_C);
  const [coreThresholdC, setCoreThresholdC] = useState<number>(DEFAULT_CORE_THRESHOLD_C);
  const [channel, setChannel] = useState<SimulationSeriesChannel>("rc_skin_temperature_c");
  const [result, setResult] = useState<{ key: string; data: SimulationComparison } | null>(null);
  const [error, setError] = useState("");

  const queryKey = `${idsText}|${baseline ?? ""}|${skinThresholdC}|${coreThresholdC}`;

  useEffect(() => {
    if (ids.length < MIN_COMPARED_SIMULATIONS) return;
    let disposed = false;

    compareSimulations(ids, {
      baseline,
      skinThresholdC,
      coreThresholdC,
    })
      .then((data) => {
        if (!disposed) {
          setResult({ key: queryKey, data });
          setError("");
        }
      })
      .catch((caught: unknown) => {
        if (!disposed) {
          setError(caught instanceof Error ? caught.message : "Simulation comparison failed");
        }
      });

    return () => {
      disposed = true;
    };
  }, [ids, baseline, skinThresholdC, coreThresholdC, queryKey]);

  const data = result?.key === queryKey ? result.data : null;
  const baseIndex = data ? data.members.findIndex((m) => m.id === data.baseline_job_id) : 0;
  const activeSeriesMeta =
    SIMULATION_SERIES_OPTIONS.find((opt) => opt.value === channel) ??
    SIMULATION_SERIES_OPTIONS[0];

  const chartTraces: Data[] = data
    ? data.members.map((member, j) => ({
        type: "scatter" as const,
        mode: "lines" as const,
        name: `${memberLetter(j)} ${member.city_name} · ${member.rc_material_name}`,
        x: data.time_series.map((pt) => pt.minute),
        y: data.time_series.map((pt) => pt[channel][j]),
        connectgaps: false,
      }))
    : [];

  const exportOptions = { baseline, skinThresholdC, coreThresholdC };

  const overlayScenarios: OverlayScenario[] = useMemo(() => {
    if (!data) return [];
    const list: OverlayScenario[] = [];
    data.members.forEach((member, j) => {
      const tag = `${memberLetter(j)} ${member.city_name} · ${member.rc_material_name}`;
      const absPoints = data.time_series.flatMap((pt) => {
        const skin = pt.rc_skin_temperature_c[j];
        const core = pt.rc_core_temperature_c[j];
        if (skin == null || core == null) return [];
        return [
          {
            minute: pt.minute,
            skin_temperature_c: skin,
            core_temperature_c: core,
            set_temperature_c: pt.rc_set_temperature_c?.[j] ?? null,
          },
        ];
      });
      if (absPoints.length > 0) {
        list.push({
          key: `rc-${member.id}`,
          label: `${tag} (RC Trajectory)`,
          points: absPoints,
          mode: "absolute",
        });
      }
      const deltaPoints = data.time_series.flatMap((pt) => {
        const dSkin = pt.skin_cooling_c[j];
        const dCore = pt.core_cooling_c[j];
        if (dSkin == null || dCore == null) return [];
        return [
          {
            minute: pt.minute,
            skin_temperature_c: dSkin,
            core_temperature_c: dCore,
            set_temperature_c: null,
          },
        ];
      });
      if (deltaPoints.length > 0) {
        list.push({
          key: `delta-${member.id}`,
          label: `${tag} (Paired Cooling Δ = Control − RC)`,
          points: deltaPoints,
          mode: "paired_delta",
        });
      }
    });
    return list;
  }, [data]);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-[95rem] space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/simulations" className="hover:text-white">
            Simulation Jobs
          </Link>{" "}
          / <span className="text-slate-200">Compare</span>
        </nav>

        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <h1 className="text-3xl font-bold">
              Multi-Material &amp; Multi-City Transient Comparison
            </h1>
            <p className="mt-1 text-sm text-slate-400">
              Overlay dynamic thermal trajectories, audit request differences, and export raw
              chart and summary tables.
            </p>
          </div>

          {ids.length >= MIN_COMPARED_SIMULATIONS && (
            <div className="flex flex-wrap gap-3">
              <a
                href={getSimulationComparisonExportUrl(ids, "timeseries", exportOptions)}
                className="rounded-lg bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950"
              >
                Download Time-Series CSV
              </a>
              <a
                href={getSimulationComparisonExportUrl(ids, "summary", exportOptions)}
                className="rounded-lg border border-cyan-700 px-4 py-2 text-sm text-cyan-300"
              >
                Download Summary CSV
              </a>
              <a
                href={getSimulationComparisonExportUrl(ids, "json", exportOptions)}
                className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200"
              >
                Download JSON
              </a>
            </div>
          )}
        </header>

        {ids.length < MIN_COMPARED_SIMULATIONS && (
          <p className="text-amber-300">
            Select at least two completed simulation jobs on the{" "}
            <Link href="/simulations" className="underline">
              Simulation Jobs
            </Link>{" "}
            page.
          </p>
        )}

        {error && (
          <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        {data?.warnings.map((w) => (
          <div
            key={w}
            className="rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200"
          >
            {w}
          </div>
        ))}

        {data && (
          <>
            <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <h2 className="mb-3 text-xl font-semibold">Compared Simulations</h2>
              <table className="w-full min-w-[70rem] text-left text-sm">
                <thead className="text-xs uppercase text-slate-500">
                  <tr>
                    <th className="px-3 py-2">Baseline</th>
                    <th className="px-3 py-2">Run</th>
                    <th className="px-3 py-2">City &amp; Local Start</th>
                    <th className="px-3 py-2">Weather &amp; Environment</th>
                    <th className="px-3 py-2">Activity</th>
                    <th className="px-3 py-2">RC Garment</th>
                    <th className="px-3 py-2">Optics (rho / eps / eps_W / clo)</th>
                  </tr>
                </thead>
                <tbody>
                  {data.members.map((m, j) => (
                    <tr key={m.id} className="border-t border-slate-800">
                      <td className="px-3 py-2">
                        <input
                          type="radio"
                          name="baseline"
                          checked={m.id === data.baseline_job_id}
                          onChange={() => setBaseline(m.id)}
                          className="accent-cyan-400"
                        />
                      </td>
                      <td className="px-3 py-2">
                        <span className="mr-2 font-mono text-cyan-300">{memberLetter(j)}</span>
                        <Link
                          href={`/simulations/${m.id}`}
                          className="font-mono hover:underline"
                        >
                          {m.id.slice(0, 8)}
                        </Link>
                      </td>
                      <td className="px-3 py-2">
                        <span className="font-medium">{m.city_name}</span>
                        <p className="font-mono text-xs text-slate-400">
                          {m.start_time_local.slice(0, 16).replace("T", " ")} · {m.duration_minutes}m
                        </p>
                      </td>
                      <td className="px-3 py-2 text-xs">
                        <span className="text-slate-200">
                          {weatherSourceLabel(m.weather_source)}
                        </span>
                        <p className="font-mono text-slate-500">{m.environment_label}</p>
                      </td>
                      <td className="px-3 py-2">
                        {m.met} met · {m.walking_speed_m_s} m/s
                      </td>
                      <td className="px-3 py-2">{m.rc_material_name}</td>
                      <td className="px-3 py-2 font-mono text-xs text-cyan-300">
                        {m.rc_solar_reflectance.toFixed(2)} / {m.rc_infrared_emissivity.toFixed(2)} /{" "}
                        {m.rc_infrared_emissivity_window != null
                          ? m.rc_infrared_emissivity_window.toFixed(2)
                          : "gray"}{" "}
                        / {m.rc_clothing_insulation_clo.toFixed(2)}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </section>

            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <div className="grid gap-5 md:grid-cols-3">
                <SelectField
                  label="Time-series curve"
                  value={channel}
                  options={SIMULATION_SERIES_OPTIONS.map((o) => ({
                    value: o.value,
                    label: o.label,
                  }))}
                  onChange={(val) => setChannel(val as SimulationSeriesChannel)}
                />
                <NumberField
                  label="Skin excess threshold"
                  suffix="°C"
                  value={skinThresholdC}
                  min={20}
                  max={45}
                  step={0.5}
                  onChange={setSkinThresholdC}
                />
                <NumberField
                  label="Core excess threshold"
                  suffix="°C"
                  value={coreThresholdC}
                  min={35}
                  max={43}
                  step={0.1}
                  onChange={setCoreThresholdC}
                />
              </div>

              <div className="mt-5 overflow-hidden rounded-xl border border-slate-800 bg-slate-950 p-2">
                <Plot
                  data={chartTraces}
                  layout={{
                    autosize: true,
                    height: 440,
                    paper_bgcolor: "#020617",
                    plot_bgcolor: "#020617",
                    font: { color: "#e2e8f0" },
                    xaxis: { title: { text: "Elapsed exposure time (minutes)" }, gridcolor: "#1e293b" },
                    yaxis: { title: { text: activeSeriesMeta.yAxisTitle }, gridcolor: "#1e293b" },
                    legend: { orientation: "h", y: 1.14 },
                    margin: { l: 60, r: 24, t: 40, b: 50 },
                  }}
                  style={{ width: "100%" }}
                  useResizeHandler
                />
              </div>
            </section>

            <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <h2 className="mb-3 text-xl font-semibold">
                Summary &amp; Heat-Stress Dose Comparison
              </h2>
              <table className="w-full min-w-[60rem] text-left text-sm">
                <thead className="text-xs uppercase text-slate-500">
                  <tr>
                    <th className="px-3 py-2">Metric</th>
                    {data.members.map((m, j) => (
                      <th key={m.id} className="px-3 py-2">
                        {memberLetter(j)} {m.city_name} · {m.rc_material_name}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {data.metric_rows.map((row) => {
                    const label =
                      SIMULATION_METRIC_LABELS[row.metric as SimulationComparisonMetric] ??
                      row.metric;
                    return (
                      <tr key={row.metric} className="border-t border-slate-800">
                        <td className="px-3 py-2.5 text-slate-300">{label}</td>
                        {row.values.map((val, j) => (
                          <td key={j} className="px-3 py-2.5 font-mono">
                            <span className="text-cyan-300">{formatNumber(val, 4)}</span>
                            {j !== baseIndex && row.deltas[j] != null && (
                              <span className="ml-2 text-xs text-slate-400">
                                ({formatSignedNumber(row.deltas[j], 4)})
                              </span>
                            )}
                          </td>
                        ))}
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </section>

            <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <h2 className="mb-3 text-xl font-semibold">What differs between the requests</h2>
              {data.request_differences.length === 0 ? (
                <p className="text-sm text-slate-500">All request parameters are identical.</p>
              ) : (
                <table className="w-full text-left text-sm">
                  <tbody>
                    {data.request_differences.map((diff) => (
                      <tr key={diff.field} className="border-t border-slate-800">
                        <td className="px-3 py-2 font-mono text-xs text-slate-300">
                          {diff.field}
                        </td>
                        {diff.values.map((val, j) => (
                          <td key={j} className="px-3 py-2 font-mono text-xs">
                            <span className="text-cyan-300">{memberLetter(j)}</span>{" "}
                            {val === null || val === undefined ? "null" : String(val)}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </section>

            {overlayScenarios.length > 0 && (
              <ExperimentalOverlayPanel
                defaultScenarioKey={overlayScenarios[0]?.key}
                scenarios={overlayScenarios}
              />
            )}
          </>
        )}
      </div>
    </main>
  );
}
