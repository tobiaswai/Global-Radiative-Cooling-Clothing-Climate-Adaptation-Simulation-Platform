"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";

import { formatNumber } from "@/lib/format";
import type { MonthlyAdaptationResult, TwoSidedComfortSummary } from "@/types/global-batch";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

const MONTH_SHORT = [
  "Jan", "Feb", "Mar", "Apr", "May", "Jun",
  "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
];

type Props = {
  comfort: TwoSidedComfortSummary | null | undefined;
  monthlyResults?: MonthlyAdaptationResult[] | null;
};

export function TwoSidedComfortPanel({ comfort, monthlyResults }: Props) {
  if (!comfort) {
    return (
      <p className="mt-8 text-sm text-slate-500">
        Two-sided SET* comfort and overcooling metrics are not available for this result (computed before Stage 32).
      </p>
    );
  }

  const cards: Array<[string, string, string]> = [
    [
      "Net SET* comfort benefit",
      formatNumber(comfort.net_comfort_benefit_degree_hours, 2, " °C·h"),
      comfort.net_comfort_benefit_degree_hours >= 0 ? "text-emerald-300" : "text-amber-300",
    ],
    [
      "Cool-season overcooling penalty",
      formatNumber(comfort.overcooling_degree_hours, 2, " °C·h"),
      comfort.overcooling_degree_hours > 0.1 ? "text-amber-300" : "text-cyan-300",
    ],
    [
      "Overcooling weighted days",
      `${comfort.overcooling_weighted_days} / ${comfort.total_weighted_days} d`,
      "text-slate-200",
    ],
    [
      "Discomfort °C·h (Control → RC)",
      `${formatNumber(comfort.control_discomfort_degree_hours, 1)} → ${formatNumber(comfort.rc_discomfort_degree_hours, 1)}`,
      "text-cyan-300",
    ],
    [
      "Cold deficit °C·h (Control → RC)",
      `${formatNumber(comfort.control_cold_degree_hours, 1)} → ${formatNumber(comfort.rc_cold_degree_hours, 1)}`,
      "text-slate-200",
    ],
    [
      "Mean heat-load reduction",
      comfort.annual_mean_heat_load_reduction_w_m2 != null
        ? formatNumber(comfort.annual_mean_heat_load_reduction_w_m2, 1, " W/m²")
        : "—",
      "text-cyan-300",
    ],
    [
      "Mean sweat loss, control",
      comfort.control_mean_sweat_loss_g != null
        ? formatNumber(comfort.control_mean_sweat_loss_g, 1, " g")
        : "—",
      "text-slate-200",
    ],
    [
      "Mean sweat loss, RC",
      comfort.rc_mean_sweat_loss_g != null
        ? formatNumber(comfort.rc_mean_sweat_loss_g, 1, " g")
        : "—",
      "text-cyan-300",
    ],
  ];

  const monthsWithData = (monthlyResults ?? []).filter(
    (m) =>
      m.net_comfort_benefit_degree_hours != null &&
      m.overcooling_degree_hours != null,
  );

  const monthLabels = monthsWithData.map((m) => MONTH_SHORT[(m.month - 1) % 12] ?? `M${m.month}`);
  const chartData: Data[] =
    monthsWithData.length > 0
      ? [
          {
            x: monthLabels,
            y: monthsWithData.map((m) => m.net_comfort_benefit_degree_hours ?? 0),
            type: "bar",
            name: "Net SET* comfort benefit (°C·h)",
            marker: { color: "#10b981" },
          },
          {
            x: monthLabels,
            y: monthsWithData.map((m) => -(m.overcooling_degree_hours ?? 0)),
            type: "bar",
            name: "Overcooling penalty (−°C·h)",
            marker: { color: "#f59e0b" },
          },
        ]
      : [];

  return (
    <div className="mt-8">
      <h3 className="text-lg font-semibold">
        All-Season Two-Sided SET* Comfort &amp; Overcooling Balance (ADR 0032)
      </h3>
      <p className="mt-1 text-sm text-slate-400">
        Evaluated across all {comfort.total_weighted_days} represented days (independent of hot/sunny eligibility filters)
        using the ASHRAE SET* comfort band [{comfort.comfort_band_lower_set_c.toFixed(1)},{" "}
        {comfort.comfort_band_upper_set_c.toFixed(1)}] °C. Positive net benefit indicates warm-season heat relief
        outweighs cool-season overcooling.
      </p>

      <div className="mt-4 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {cards.map(([label, value, colorClass]) => (
          <div key={label} className="rounded-xl border border-slate-800 bg-slate-950 p-4">
            <p className="text-xs uppercase tracking-wide text-slate-500">{label}</p>
            <p className={`mt-2 text-lg font-semibold ${colorClass}`}>{value}</p>
          </div>
        ))}
      </div>

      {chartData.length > 0 && (
        <div className="mt-4 overflow-hidden rounded-xl border border-slate-800 bg-slate-950 p-4">
          <Plot
            data={chartData}
            layout={{
              autosize: true,
              height: 280,
              barmode: "relative",
              paper_bgcolor: "#020617",
              plot_bgcolor: "#020617",
              font: { color: "#cbd5e1", size: 11 },
              margin: { l: 55, r: 20, t: 20, b: 45 },
              xaxis: { gridcolor: "#1e293b" },
              yaxis: { title: { text: "Degree-Hours (°C·h)" }, gridcolor: "#1e293b", zerolinecolor: "#475569" },
              legend: { orientation: "h", y: -0.25 },
            }}
            config={{ responsive: true, displaylogo: false }}
            useResizeHandler
            style={{ width: "100%", height: "100%" }}
          />
        </div>
      )}
    </div>
  );
}
