"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";

import type { CrossEvaluation } from "@/types/robustness";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

export function CrossEvaluationChart({ cross }: { cross: CrossEvaluation }) {
  const cell = (design: string, variant: string) =>
    cross.cells.find((c) => c.design === design && c.variant === variant);

  const z = cross.designs.map((d) => cross.variants.map((v) => cell(d, v)?.regret ?? null));
  const text = cross.designs.map((d) =>
    cross.variants.map((v) => {
      const c = cell(d, v);
      if (!c || c.regret === null) return "n/a";
      return `${c.regret.toFixed(3)}${c.feasible ? "" : " ✗"}`;
    }),
  );

  const data: Data[] = [{
    type: "heatmap", x: cross.variants, y: cross.designs, z, text,
    texttemplate: "%{text}", colorscale: "YlOrRd", zmin: 0,
    colorbar: { title: { text: "regret" } },
    hovertemplate: "design %{y}<br>variant %{x}<br>regret %{z:.4f}<extra></extra>",
  }];

  return (
    <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-1 text-xl font-semibold">Cross-evaluation (physics)</h2>
      <p className="mb-4 text-sm text-slate-400">
        Each row is a design (every variant&apos;s optimum and the baseline garment), each column a variant.
        Regret = (objective − best feasible objective under that variant) / {cross.objective_scale} ({cross.objective_metric}).
        ✗ = violates the constraints under that variant. {cross.simulation_count.toLocaleString()} simulations.
      </p>
      <Plot data={data}
        layout={{
          autosize: true, height: 120 + 60 * cross.designs.length, paper_bgcolor: "#0f172a", plot_bgcolor: "#0f172a",
          font: { color: "#cbd5e1" }, margin: { l: 110, r: 30, t: 20, b: 60 },
          xaxis: { title: { text: "Evaluated under variant" } }, yaxis: { title: { text: "Design" } },
        }}
        config={{ responsive: true, displaylogo: false }} useResizeHandler style={{ width: "100%", height: "100%" }} />
    </div>
  );
}