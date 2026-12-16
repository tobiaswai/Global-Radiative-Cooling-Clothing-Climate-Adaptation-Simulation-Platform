"use client";

import dynamic from "next/dynamic";
import { type ChangeEvent, useMemo, useState } from "react";
import type { Data } from "plotly.js";

import { triggerTextDownload } from "@/lib/client-export";
import {
  type OverlayChannel,
  type OverlayMode,
  type OverlayScenario,
  buildSyntheticChamberDemoCsv,
  evaluateExperimentalOverlay,
  experimentalCalibrationToCsv,
  overlayChannelLabel,
  parseExperimentalCsv,
} from "@/lib/experimental-overlay";
import { formatNumber, formatSignedNumber } from "@/lib/format";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

type ExperimentalOverlayPanelProps = {
  scenarios: OverlayScenario[];
  defaultScenarioKey?: string;
  title?: string;
};

export function ExperimentalOverlayPanel({
  scenarios,
  defaultScenarioKey,
  title = "Optional Experimental / Thermal-Manikin CSV Overlay & Bias Calibration",
}: ExperimentalOverlayPanelProps) {
  const [scenarioKey, setScenarioKey] = useState<string>(
    defaultScenarioKey ?? scenarios[0]?.key ?? "",
  );
  const [csvText, setCsvText] = useState("");
  const [channel, setChannel] = useState<OverlayChannel>("skin_temperature_c");
  const [showBiasCalibrated, setShowBiasCalibrated] = useState(true);
  const [fileName, setFileName] = useState("");

  const activeScenario =
    scenarios.find((s) => s.key === scenarioKey) ?? scenarios[0] ?? null;
  const activeMode: OverlayMode = activeScenario?.mode ?? "absolute";

  const parsed = useMemo(() => {
    if (!csvText.trim()) return null;
    return parseExperimentalCsv(csvText, activeMode);
  }, [csvText, activeMode]);

  const effectiveChannel: OverlayChannel = useMemo(() => {
    if (!parsed || parsed.availableChannels.length === 0) return channel;
    if (parsed.availableChannels.includes(channel)) return channel;
    return parsed.availableChannels[0];
  }, [parsed, channel]);

  const summary = useMemo(() => {
    if (!activeScenario || !parsed || parsed.error || parsed.rows.length === 0) {
      return null;
    }
    return evaluateExperimentalOverlay(
      activeScenario.points,
      parsed.rows,
      effectiveChannel,
    );
  }, [activeScenario, parsed, effectiveChannel]);

  function handleFileUpload(event: ChangeEvent<HTMLInputElement>) {
    const file = event.target.files?.[0];
    if (!file) return;
    setFileName(file.name);
    const reader = new FileReader();
    reader.onload = () => {
      if (typeof reader.result === "string") {
        setCsvText(reader.result);
      }
    };
    reader.readAsText(file);
  }

  function handleLoadDemo() {
    if (!activeScenario) return;
    setFileName(
      activeMode === "paired_delta"
        ? "synthetic-paired-cooling-template.csv"
        : "synthetic-chamber-template.csv",
    );
    setCsvText(buildSyntheticChamberDemoCsv(activeScenario.points, 0.14, activeMode));
  }

  const chartData: Data[] = useMemo(() => {
    if (!activeScenario || !summary) return [];
    const simXs = activeScenario.points.map((p) => p.minute);
    const simYs = activeScenario.points.map((p) => p[effectiveChannel] ?? null);

    const traces: Data[] = [
      {
        type: "scatter",
        mode: "lines",
        name: `Simulated (${activeScenario.label})`,
        x: simXs,
        y: simYs,
        line: { color: "#22d3ee", width: 2.8 },
      },
      {
        type: "scatter",
        mode: "markers",
        name: "Experimental / Manikin CSV",
        x: summary.pairs.map((p) => p.minute),
        y: summary.pairs.map((p) => p.experimental),
        marker: {
          color: "#fbbf24",
          size: 10,
          symbol: "circle",
          line: { color: "#0f172a", width: 1.5 },
        },
      },
    ];

    if (showBiasCalibrated) {
      traces.push({
        type: "scatter",
        mode: "lines",
        name: `Bias-calibrated Sim (Δ = ${formatSignedNumber(-summary.meanBias, 3)} °C)`,
        x: simXs,
        y: simYs.map((v) =>
          typeof v === "number" ? Number((v - summary.meanBias).toFixed(4)) : null,
        ),
        line: { color: "#34d399", width: 2.2, dash: "dash" },
      });
    }

    return traces;
  }, [activeScenario, summary, effectiveChannel, showBiasCalibrated]);

  if (!activeScenario) return null;

  return (
    <details className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <summary className="cursor-pointer list-none">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <span className="rounded-full border border-cyan-800/70 bg-cyan-950/60 px-2.5 py-0.5 text-[11px] font-medium text-cyan-300">
              Optional Calibration Tool (ADR 0029)
            </span>
            <h3 className="mt-2 text-lg font-semibold text-white">{title}</h3>
            <p className="mt-1 text-xs text-slate-400">
              Upload or paste timestamped thermal-manikin / climate-chamber CSV logs (
              <span className="font-mono">
                minute, skin_temperature_c[, core_temperature_c, set_temperature_c]
              </span>
              ) to evaluate MAE, RMSE, systematic bias, and constant-offset calibration curves.
            </p>
          </div>
          <span className="rounded-lg border border-slate-700 px-3 py-1.5 text-xs text-slate-300">
            Expand / Collapse
          </span>
        </div>
      </summary>

      <div className="mt-5 space-y-5 border-t border-slate-800 pt-5">
        <div className="flex flex-wrap items-center gap-3 text-xs">
          {scenarios.length > 1 && (
            <label className="flex items-center gap-2 text-slate-300">
              <span>Compare against:</span>
              <select
                value={activeScenario.key}
                onChange={(e) => setScenarioKey(e.target.value)}
                className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-1.5 text-slate-200"
              >
                {scenarios.map((s) => (
                  <option key={s.key} value={s.key}>
                    {s.label}
                  </option>
                ))}
              </select>
            </label>
          )}

          <label className="cursor-pointer rounded-lg border border-cyan-800 bg-cyan-950/50 px-3.5 py-1.5 font-medium text-cyan-300 hover:bg-cyan-950">
            Upload Measured CSV…
            <input
              type="file"
              accept=".csv,.txt,.tsv,text/csv"
              onChange={handleFileUpload}
              className="hidden"
            />
          </label>

          <button
            type="button"
            onClick={handleLoadDemo}
            className="rounded-lg border border-slate-700 px-3.5 py-1.5 text-slate-200 hover:bg-slate-800"
          >
            Load Synthetic Chamber Example
          </button>

          {csvText.trim().length > 0 && (
            <button
              type="button"
              onClick={() => {
                setCsvText("");
                setFileName("");
              }}
              className="rounded-lg border border-slate-800 px-3 py-1.5 text-slate-400 hover:text-white"
            >
              Clear
            </button>
          )}

          {fileName && (
            <span className="font-mono text-slate-400">Source: {fileName}</span>
          )}
        </div>

        <label className="block">
          <span className="mb-1.5 block text-xs text-slate-400">
            CSV input (
            <span className="font-mono">
              {activeMode === "paired_delta"
                ? "minute,delta_skin_temperature_c[,delta_core_temperature_c,delta_set_temperature_c] or control_*,rc_*"
                : "minute,skin_temperature_c,core_temperature_c,set_temperature_c"}
            </span>
            )
          </span>
          <textarea
            rows={5}
            value={csvText}
            onChange={(e) => setCsvText(e.target.value)}
            placeholder={
              activeMode === "paired_delta"
                ? "minute,delta_skin_temperature_c,delta_core_temperature_c\n0,0.00,0.00\n30,0.34,0.05\n60,0.52,0.10\n120,0.64,0.16"
                : "minute,skin_temperature_c,core_temperature_c\n0,33.70,36.80\n30,34.05,36.96\n60,34.28,37.11\n120,34.42,37.25"
            }
            className="w-full rounded-xl border border-slate-800 bg-slate-950 p-3 font-mono text-xs text-slate-200 outline-none focus:border-cyan-600"
          />
        </label>

        {parsed?.error && (
          <div role="alert" className="rounded-lg border border-red-900 bg-red-950/60 p-3 text-xs text-red-300">
            {parsed.error}
          </div>
        )}
        {parsed?.warnings.map((w) => (
          <div key={w} className="rounded-lg border border-amber-800 bg-amber-950/40 p-2.5 text-xs text-amber-200">
            {w}
          </div>
        ))}

        {parsed && !parsed.error && (
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div className="flex flex-wrap items-center gap-2 text-xs">
              <span className="text-slate-400">Channel:</span>
              {parsed.availableChannels.map((ch) => (
                <button
                  key={ch}
                  type="button"
                  aria-pressed={effectiveChannel === ch}
                  onClick={() => setChannel(ch)}
                  className={`rounded-lg border px-3 py-1.5 ${
                    effectiveChannel === ch
                      ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                      : "border-slate-700 text-slate-400"
                  }`}
                >
                  {overlayChannelLabel(ch, activeMode)}
                </button>
              ))}
            </div>

            <label className="flex items-center gap-2 text-xs text-slate-300">
              <input
                type="checkbox"
                checked={showBiasCalibrated}
                onChange={(e) => setShowBiasCalibrated(e.target.checked)}
                className="h-3.5 w-3.5 accent-cyan-400"
              />
              <span>Overlay constant bias-offset calibrated trajectory</span>
            </label>
          </div>
        )}

        {parsed && !parsed.error && !summary && (
          <p className="text-xs text-amber-300">
            No CSV timestamps overlap the simulated window ({activeScenario.points[0]?.minute ?? 0}–
            {activeScenario.points.at(-1)?.minute ?? 0} min) for{" "}
            {overlayChannelLabel(effectiveChannel, activeMode)}.
          </p>
        )}

        {summary && (
          <>
            <dl className="grid gap-3 text-sm sm:grid-cols-2 lg:grid-cols-6">
              <StatCard label="Matched Points" value={String(summary.count)} />
              <StatCard label="MAE" value={`${formatNumber(summary.mae, 3)} °C`} />
              <StatCard label="RMSE" value={`${formatNumber(summary.rmse, 3)} °C`} />
              <StatCard
                label="Mean Bias (Sim − Exp)"
                value={`${formatSignedNumber(summary.meanBias, 3)} °C`}
              />
              <StatCard
                label="Bias-Calibrated RMSE"
                value={`${formatNumber(summary.biasCorrectedRmse, 3)} °C`}
              />
              <StatCard
                label="Pearson r"
                value={summary.pearsonR !== null ? formatNumber(summary.pearsonR, 4) : "—"}
              />
            </dl>

            <div className="overflow-hidden rounded-xl border border-slate-800 bg-slate-950 p-3">
              <Plot
                data={chartData}
                layout={{
                  autosize: true,
                  height: 360,
                  paper_bgcolor: "#020617",
                  plot_bgcolor: "#020617",
                  font: { color: "#cbd5e1" },
                  margin: { l: 65, r: 25, t: 20, b: 55 },
                  xaxis: { title: { text: "Exposure time (min)" }, gridcolor: "#1e293b" },
                  yaxis: {
                    title: { text: overlayChannelLabel(effectiveChannel, activeMode) },
                    gridcolor: "#1e293b",
                  },
                  legend: { orientation: "h", y: -0.24 },
                  hovermode: "x unified",
                }}
                config={{ responsive: true, displaylogo: false }}
                useResizeHandler
                style={{ width: "100%", height: "100%" }}
              />
            </div>

            <div className="flex flex-wrap items-center justify-between gap-3">
              <p className="text-xs text-slate-400">
                Max |Error|: <span className="font-mono text-slate-200">{formatNumber(summary.maxAbsError, 3)} °C</span>
                {" · "}
                Constant calibration shift applied to preview:{" "}
                <span className="font-mono text-emerald-300">
                  {formatSignedNumber(-summary.meanBias, 3)} °C
                </span>
              </p>
              <button
                type="button"
                onClick={() =>
                  triggerTextDownload(
                    `calibration-${activeScenario.key}-${effectiveChannel}.csv`,
                    experimentalCalibrationToCsv(activeScenario.label, summary, activeMode),
                    "text/csv;charset=utf-8",
                  )
                }
                className="rounded-lg border border-cyan-800 px-3.5 py-1.5 text-xs font-medium text-cyan-300 hover:bg-cyan-950"
              >
                Export Calibration Report CSV
              </button>
            </div>
          </>
        )}
      </div>
    </details>
  );
}

function StatCard({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950 p-3.5">
      <dt className="text-[11px] uppercase tracking-wide text-slate-500">{label}</dt>
      <dd className="mt-1 font-mono text-base font-semibold text-cyan-300">{value}</dd>
    </div>
  );
}
