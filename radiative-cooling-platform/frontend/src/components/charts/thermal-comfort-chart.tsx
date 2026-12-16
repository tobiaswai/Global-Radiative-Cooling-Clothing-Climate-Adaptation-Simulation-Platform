"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";
import { useState } from "react";

import { buildPlotlyPhaseOverlays, extractActivityPhases } from "@/lib/activity-schedule";
import { hasOptionalSeries, pluckOptionalSeries } from "@/lib/time-series";
import type { SimulationResponse } from "@/types/simulation";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

type ThermalComfortChartProps = {
  result: SimulationResponse;
};

type ViewMode = "set_and_sensation" | "cumulative_exceedance";

/**
 * Stage 24 (ADR 0024): transient thermal comfort (ASHRAE-55 SET*, Gagge TSENS/DISC)
 * and cumulative skin/core excess degree-hour trajectories.
 * Renders nothing for results persisted before Stage 24.
 */
export function ThermalComfortChart({ result }: ThermalComfortChartProps) {
  const [view, setView] = useState<ViewMode>("set_and_sensation");
  const control = result.control.time_series;
  const rc = result.radiative_cooling.time_series;

  const hasSet =
    hasOptionalSeries(control, "set_temperature_c") ||
    hasOptionalSeries(rc, "set_temperature_c");
  const hasCumulative =
    hasOptionalSeries(control, "cumulative_skin_excess_degree_hours") ||
    hasOptionalSeries(rc, "cumulative_skin_excess_degree_hours");

  if (!hasSet && !hasCumulative) {
    return null;
  }

  const controlMinutes = control.map((p) => p.minute);
  const rcMinutes = rc.map((p) => p.minute);
  const phaseOverlays = buildPlotlyPhaseOverlays(
    extractActivityPhases(result.radiative_cooling),
  );

  const comfortTraces: Data[] = [
    {
      x: controlMinutes,
      y: pluckOptionalSeries(control, "set_temperature_c"),
      type: "scatter",
      mode: "lines",
      name: "Standard Clothing: SET* (°C)",
      line: { color: "#f97316", width: 3 },
      yaxis: "y",
    },
    {
      x: rcMinutes,
      y: pluckOptionalSeries(rc, "set_temperature_c"),
      type: "scatter",
      mode: "lines",
      name: "Radiative Cooling: SET* (°C)",
      line: { color: "#22d3ee", width: 3 },
      yaxis: "y",
    },
    {
      x: controlMinutes,
      y: pluckOptionalSeries(control, "thermal_sensation"),
      type: "scatter",
      mode: "lines",
      name: "Standard Clothing: TSENS",
      line: { color: "#fdba74", width: 2, dash: "dot" },
      yaxis: "y2",
    },
    {
      x: rcMinutes,
      y: pluckOptionalSeries(rc, "thermal_sensation"),
      type: "scatter",
      mode: "lines",
      name: "Radiative Cooling: TSENS",
      line: { color: "#67e8f9", width: 2, dash: "dot" },
      yaxis: "y2",
    },
    {
      x: controlMinutes,
      y: pluckOptionalSeries(control, "thermal_discomfort"),
      type: "scatter",
      mode: "lines",
      name: "Standard Clothing: DISC",
      line: { color: "#fb7185", width: 2, dash: "dash" },
      yaxis: "y2",
      visible: "legendonly",
    },
    {
      x: rcMinutes,
      y: pluckOptionalSeries(rc, "thermal_discomfort"),
      type: "scatter",
      mode: "lines",
      name: "Radiative Cooling: DISC",
      line: { color: "#34d399", width: 2, dash: "dash" },
      yaxis: "y2",
      visible: "legendonly",
    },
  ];

  const exceedanceTraces: Data[] = [
    {
      x: controlMinutes,
      y: pluckOptionalSeries(control, "cumulative_skin_excess_degree_hours"),
      type: "scatter",
      mode: "lines",
      name: "Standard Clothing: Skin Excess (> 35 °C)",
      line: { color: "#f97316", width: 3 },
      yaxis: "y",
    },
    {
      x: rcMinutes,
      y: pluckOptionalSeries(rc, "cumulative_skin_excess_degree_hours"),
      type: "scatter",
      mode: "lines",
      name: "Radiative Cooling: Skin Excess (> 35 °C)",
      line: { color: "#22d3ee", width: 3 },
      yaxis: "y",
    },
    {
      x: controlMinutes,
      y: pluckOptionalSeries(control, "cumulative_core_excess_degree_hours"),
      type: "scatter",
      mode: "lines",
      name: "Standard Clothing: Core Excess (> 38 °C)",
      line: { color: "#ef4444", width: 2, dash: "dot" },
      yaxis: "y2",
    },
    {
      x: rcMinutes,
      y: pluckOptionalSeries(rc, "cumulative_core_excess_degree_hours"),
      type: "scatter",
      mode: "lines",
      name: "Radiative Cooling: Core Excess (> 38 °C)",
      line: { color: "#10b981", width: 2, dash: "dot" },
      yaxis: "y2",
    },
  ];

  const activeMode: ViewMode =
    view === "set_and_sensation" && !hasSet ? "cumulative_exceedance" : view;

  return (
    <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        <h2 className="text-xl font-semibold">
          Dynamic Thermal Comfort &amp; Cumulative Exceedance
        </h2>
        <div className="flex rounded-lg border border-slate-700 bg-slate-950 p-1 text-xs">
          {hasSet && (
            <button
              type="button"
              onClick={() => setView("set_and_sensation")}
              className={`rounded-md px-3 py-1.5 font-medium transition ${
                activeMode === "set_and_sensation"
                  ? "bg-cyan-400 text-slate-950"
                  : "text-slate-300 hover:text-white"
              }`}
            >
              SET* &amp; Sensation (TSENS / DISC)
            </button>
          )}
          {hasCumulative && (
            <button
              type="button"
              onClick={() => setView("cumulative_exceedance")}
              className={`rounded-md px-3 py-1.5 font-medium transition ${
                activeMode === "cumulative_exceedance"
                  ? "bg-cyan-400 text-slate-950"
                  : "text-slate-300 hover:text-white"
              }`}
            >
              Cumulative Exceedance (°C·h)
            </button>
          )}
        </div>
      </div>

      {activeMode === "set_and_sensation" ? (
        <Plot
          data={comfortTraces}
          layout={{
            autosize: true,
            height: 420,
            paper_bgcolor: "#0f172a",
            plot_bgcolor: "#0f172a",
            font: { color: "#cbd5e1" },
            margin: { l: 65, r: 70, t: 20, b: 60 },
            xaxis: { title: { text: "Time (min)" }, gridcolor: "#334155" },
            yaxis: {
              title: { text: "Standard Effective Temperature SET* (°C)" },
              gridcolor: "#334155",
            },
            yaxis2: {
              title: { text: "Gagge TSENS / DISC (-5 to +5)" },
              overlaying: "y",
              side: "right",
              range: [-5, 5],
              showgrid: false,
            },
            legend: { orientation: "h", y: -0.25 },
            hovermode: "x unified",
            ...phaseOverlays,
          }}
          config={{ responsive: true, displaylogo: false }}
          useResizeHandler
          style={{ width: "100%", height: "100%" }}
        />
      ) : (
        <Plot
          data={exceedanceTraces}
          layout={{
            autosize: true,
            height: 420,
            paper_bgcolor: "#0f172a",
            plot_bgcolor: "#0f172a",
            font: { color: "#cbd5e1" },
            margin: { l: 65, r: 70, t: 20, b: 60 },
            xaxis: { title: { text: "Time (min)" }, gridcolor: "#334155" },
            yaxis: {
              title: { text: "Cumulative Skin Excess > 35 °C (°C·h)" },
              gridcolor: "#334155",
            },
            yaxis2: {
              title: { text: "Cumulative Core Excess > 38 °C (°C·h)" },
              overlaying: "y",
              side: "right",
              showgrid: false,
            },
            legend: { orientation: "h", y: -0.25 },
            hovermode: "x unified",
            ...phaseOverlays,
          }}
          config={{ responsive: true, displaylogo: false }}
          useResizeHandler
          style={{ width: "100%", height: "100%" }}
        />
      )}

      <p className="mt-3 text-sm text-slate-400">
        {activeMode === "set_and_sensation"
          ? "Instantaneous ASHRAE-55 two-node SET* (left axis) and Gagge thermal sensation TSENS / discomfort DISC (right axis, -5 cold to +5 intolerable heat)."
          : "Piecewise-linear running integral of skin temperature above 35.0 °C (left axis) and core temperature above 38.0 °C (right axis) in degree-hours."}
      </p>
    </div>
  );
}
