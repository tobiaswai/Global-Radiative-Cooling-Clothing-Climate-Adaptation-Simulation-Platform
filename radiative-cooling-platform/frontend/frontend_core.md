# Frontend Core (`frontend/` - config, types, lib, shared components)

## Directory Structure
```text
frontend/package.json
frontend/tsconfig.json
frontend/next.config.ts
frontend/eslint.config.mjs
frontend/AGENTS.md
frontend/CLAUDE.md
frontend/README.md
frontend/.env.example
frontend/src/components/charts/benchmark-chart.tsx
frontend/src/components/charts/heat-flux-chart.tsx
frontend/src/components/charts/physiology-chart.tsx
frontend/src/components/charts/radiant-environment-chart.tsx
frontend/src/components/charts/temperature-chart.tsx
frontend/src/components/charts/thermal-comfort-chart.tsx
frontend/src/components/charts/weather-chart.tsx
frontend/src/components/forms/number-field.tsx
frontend/src/components/forms/select-field.tsx
frontend/src/components/forms/text-field.tsx
frontend/src/components/layout/NavBar.tsx
frontend/src/components/materials/material-header.tsx
frontend/src/components/materials/material-version-fields.tsx
frontend/src/components/materials/provenance-editor.tsx
frontend/src/components/materials/save-candidate-button.tsx
frontend/src/components/materials/solar-spectrum-panel.tsx
frontend/src/components/materials/spectrum-band-panel.tsx
frontend/src/components/simulation/activity-schedule-editor.tsx
frontend/src/components/simulation/environment-assumptions-fields.tsx
frontend/src/components/simulation/environment-input-fields.tsx
frontend/src/components/simulation/experimental-overlay-panel.tsx
frontend/src/components/simulation/material-input-fields.tsx
frontend/src/components/simulation/material-version-picker.tsx
frontend/src/components/simulation/model-provenance-panel.tsx
frontend/src/components/simulation/model-quality-panel.tsx
frontend/src/components/simulation/person-input-fields.tsx
frontend/src/components/simulation/weather-quality-panel.tsx
frontend/src/config/navigation.ts
frontend/src/lib/activity-presets.ts
frontend/src/lib/activity-schedule.ts
frontend/src/lib/api-client.ts
frontend/src/lib/api-fetch.ts
frontend/src/lib/atlas.ts
frontend/src/lib/canonical-cases.ts
frontend/src/lib/checkpoint-cells.ts
frontend/src/lib/client-export.ts
frontend/src/lib/comparison-labels.ts
frontend/src/lib/date-defaults.ts
frontend/src/lib/environment-assumptions.ts
frontend/src/lib/experimental-overlay.ts
frontend/src/lib/format.ts
frontend/src/lib/global-batch-diurnal.ts
frontend/src/lib/global-batch-progress.ts
frontend/src/lib/global-batch-series.ts
frontend/src/lib/optimization-assist.ts
frontend/src/lib/optimization-labels.ts
frontend/src/lib/planck.ts
frontend/src/lib/relative-time.ts
frontend/src/lib/robustness.ts
frontend/src/lib/screening.ts
frontend/src/lib/simulation-comparison.ts
frontend/src/lib/surrogate-assist.ts
frontend/src/lib/surrogate-context.ts
frontend/src/lib/surrogate-training.ts
frontend/src/lib/sweep-2d.ts
frontend/src/lib/temporal.ts
frontend/src/lib/time-series.ts
frontend/src/lib/use-global-batch.ts
frontend/src/lib/use-simulation-job.ts
frontend/src/lib/weather-sources.ts
frontend/src/types/atlas.ts
frontend/src/types/benchmark.ts
frontend/src/types/comparison.ts
frontend/src/types/global-batch.ts
frontend/src/types/material.ts
frontend/src/types/ops.ts
frontend/src/types/optimization.ts
frontend/src/types/robustness.ts
frontend/src/types/simulation.ts
frontend/src/types/surrogate.ts
frontend/src/types/weather.ts

# public/ (names only)
frontend/public/file.svg
frontend/public/globe.svg
frontend/public/next.svg
frontend/public/vercel.svg
frontend/public/window.svg
```

---

## Source Code Files

### File: `frontend/package.json`
```json
{
  "name": "frontend",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build --webpack",
    "start": "next start",
    "lint": "eslint .",
    "test": "vitest run"
  },
  "dependencies": {
    "maplibre-gl": "^6.7.0",
    "next": "^16.3.7",
    "plotly.js": "^4.1.1",
    "react": "19.2.4",
    "react-dom": "19.2.4",
    "react-plotly.js": "^4.1.0"
  },
  "devDependencies": {
    "@tailwindcss/postcss": "^4",
    "@types/geojson": "^7946.0.16",
    "@types/node": "^24.19.0",
    "@types/plotly.js": "^3.0.10",
    "@types/react": "^19",
    "@types/react-dom": "^19",
    "@types/react-plotly.js": "^2.6.4",
    "eslint": "^9",
    "eslint-config-next": "16.2.12",
    "tailwindcss": "^4",
    "typescript": "^5",
    "vitest": "^5.0.2"
  },
  "allowScripts": {
    "maplibre-gl@6.7.0": true,
    "maplibre-gl@4.7.1": true,
    "sharp@0.34.5": true,
    "unrs-resolver@1.12.2": true,
    "es5-ext@0.10.64": true,
    "esbuild@0.28.2": true
  }
}

```

### File: `frontend/tsconfig.json`
```json
{
  "compilerOptions": {
    "target": "ES2017",
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": true,
    "skipLibCheck": true,
    "strict": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "bundler",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "react-jsx",
    "incremental": true,
    "plugins": [
      {
        "name": "next"
      }
    ],
    "paths": {
      "@/*": ["./src/*"]
    }
  },
  "include": [
    "next-env.d.ts",
    "**/*.ts",
    "**/*.tsx",
    ".next/types/**/*.ts",
    ".next/dev/types/**/*.ts",
    "**/*.mts"
  ],
  "exclude": ["node_modules"]
}

```

### File: `frontend/next.config.ts`
```typescript
import type { NextConfig } from 'next'

const nextConfig: NextConfig = {
  output: 'standalone',
  outputFileTracingRoot: process.cwd(),
}

export default nextConfig

```

### File: `frontend/eslint.config.mjs`
```javascript
import { defineConfig, globalIgnores } from "eslint/config";
import nextVitals from "eslint-config-next/core-web-vitals";
import nextTs from "eslint-config-next/typescript";

const eslintConfig = defineConfig([
  ...nextVitals,
  ...nextTs,
  // Override default ignores of eslint-config-next.
  globalIgnores([
    // Default ignores of eslint-config-next:
    ".next/**",
    "out/**",
    "build/**",
    "next-env.d.ts",
  ]),
]);

export default eslintConfig;

```

### File: `frontend/AGENTS.md`
```markdown
<!-- BEGIN:nextjs-agent-rules -->

# This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

```

### File: `frontend/CLAUDE.md`
```markdown
@AGENTS.md

```

### File: `frontend/README.md`
```markdown
# Radiative Cooling Platform Frontend

This directory contains the Next.js frontend for the Global Radiative
Cooling Clothing Climate Adaptation Simulation Platform.

## Requirements

- Node.js
- npm

## Development

npm install
npm run dev

## Build

npm run build

## Lint

npm run lint

## Test

npm test

Unit tests (Vitest) cover pure frontend helpers. Constants mirrored from the backend are additionally checked by `backend/tests/test_frontend_mirrors.py`.
```

### File: `frontend/.env.example`
```text
# Base URL of the FastAPI backend (no trailing slash)
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

### File: `frontend/src/components/charts/benchmark-chart.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";

import type { BenchmarkSeriesPoint } from "@/types/benchmark";

const Plot = dynamic(() => import("react-plotly.js"), {
  ssr: false,
  loading: () => (
    <div className="flex h-96 items-center justify-center text-slate-400">
      Loading chart...
    </div>
  ),
});

type BenchmarkChartProps = {
  points: BenchmarkSeriesPoint[];
  referenceLabel: string;
};

export function BenchmarkChart({ points, referenceLabel }: BenchmarkChartProps) {
  const minutes = points.map((point) => point.minute);

  const data: Data[] = [
    {
      x: minutes,
      y: points.map((point) => point.prototype_core_temperature_c),
      type: "scatter",
      mode: "lines",
      name: "Prototype: Core",
      line: { color: "#ef4444", width: 3 },
    },
    {
      x: minutes,
      y: points.map((point) => point.reference_core_temperature_c),
      type: "scatter",
      mode: "lines",
      name: `${referenceLabel}: Core`,
      line: { color: "#fca5a5", width: 2, dash: "dash" },
    },
    {
      x: minutes,
      y: points.map((point) => point.prototype_skin_temperature_c),
      type: "scatter",
      mode: "lines",
      name: "Prototype: Skin",
      line: { color: "#22d3ee", width: 3 },
    },
    {
      x: minutes,
      y: points.map((point) => point.reference_skin_temperature_c),
      type: "scatter",
      mode: "lines",
      name: `${referenceLabel}: Skin`,
      line: { color: "#a5f3fc", width: 2, dash: "dash" },
    },
    {
      x: minutes,
      y: points.map((point) => point.prototype_evaporation_w_m2),
      type: "scatter",
      mode: "lines",
      name: "Prototype: Evaporation",
      line: { color: "#a3e635", width: 2 },
      yaxis: "y2",
      visible: "legendonly",
    },
    {
      x: minutes,
      y: points.map((point) => point.reference_evaporation_w_m2),
      type: "scatter",
      mode: "lines",
      name: `${referenceLabel}: Evaporation`,
      line: { color: "#d9f99d", width: 2, dash: "dash" },
      yaxis: "y2",
      visible: "legendonly",
    },
  ];

  return (
    <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-4 text-xl font-semibold">Trajectory Comparison</h2>

      <Plot
        data={data}
        layout={{
          autosize: true,
          height: 480,
          paper_bgcolor: "#0f172a",
          plot_bgcolor: "#0f172a",
          font: { color: "#cbd5e1" },
          margin: { l: 65, r: 70, t: 20, b: 60 },
          xaxis: { title: { text: "Time (min)" }, gridcolor: "#334155" },
          yaxis: { title: { text: "Temperature (°C)" }, gridcolor: "#334155" },
          yaxis2: {
            title: { text: "Evaporation (W/m²)" },
            overlaying: "y",
            side: "right",
            showgrid: false,
          },
          legend: { orientation: "h", y: -0.25 },
          hovermode: "x unified",
        }}
        config={{
          responsive: true,
          displaylogo: false,
          toImageButtonOptions: {
            format: "png",
            filename: "gagge-benchmark",
            scale: 2,
          },
        }}
        useResizeHandler
        style={{ width: "100%", height: "100%" }}
      />

      <p className="mt-3 text-sm text-slate-400">
        Solid lines are the platform prototype; dashed lines are the reference
        model. Evaporation is on the right axis and hidden until toggled.
      </p>
    </div>
  );
}
```

### File: `frontend/src/components/charts/heat-flux-chart.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";

import { hasOptionalSeries, pluckOptionalSeries } from "@/lib/time-series";
import type { SimulationResponse } from "@/types/simulation";

const Plot = dynamic(
  () => import("react-plotly.js"),
  { ssr: false },
);

type HeatFluxChartProps = {
  result: SimulationResponse;
};

export function HeatFluxChart({
  result,
}: HeatFluxChartProps) {
  const points =
    result.radiative_cooling.time_series;

  return (
    <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-4 text-xl font-semibold">
        Radiative Cooling Clothing Heat Flux Components
      </h2>

      <Plot
        data={[
          {
            x: points.map((point) => point.minute),
            y: points.map(
              (point) => point.convection_w_m2,
            ),
            type: "scatter",
            mode: "lines",
            name: "Convection",
          },
          {
            x: points.map((point) => point.minute),
            y: points.map(
              (point) =>
                point.longwave_radiation_w_m2,
            ),
            type: "scatter",
            mode: "lines",
            name: "Longwave Radiation",
          },
          {
            x: points.map((point) => point.minute),
            y: points.map(
              (point) => point.evaporation_w_m2,
            ),
            type: "scatter",
            mode: "lines",
            name: "Evaporation",
          },
          {
            x: points.map((point) => point.minute),
            y: points.map(
              (point) => point.absorbed_solar_w_m2,
            ),
            type: "scatter",
            mode: "lines",
            name: "Absorbed Solar Radiation",
          },
          ...(hasOptionalSeries(points, "solar_incident_w_m2")
            ? [
                {
                  x: points.map((point) => point.minute),
                  y: pluckOptionalSeries(points, "solar_incident_w_m2"),
                  type: "scatter" as const,
                  mode: "lines" as const,
                  name: "Incident Solar (per A_D)",
                  visible: "legendonly" as const,
                },
              ]
            : []),
          ...(hasOptionalSeries(points, "longwave_window_w_m2")
            ? [
                {
                  x: points.map((point) => point.minute),
                  y: pluckOptionalSeries(points, "longwave_window_w_m2"),
                  type: "scatter" as const,
                  mode: "lines" as const,
                  name: "Longwave, 8–13 µm window",
                  line: { dash: "dot" as const },
                },
              ]
            : []),
        ]}
        layout={{
          autosize: true,
          height: 450,
          paper_bgcolor: "#0f172a",
          plot_bgcolor: "#0f172a",
          font: {
            color: "#cbd5e1",
          },
          margin: {
            l: 65,
            r: 30,
            t: 20,
            b: 60,
          },
          xaxis: {
            title: {
              text: "Time (min)",
            },
            gridcolor: "#334155",
          },
          yaxis: {
            title: {
              text: "Heat Flux (W/m²)",
            },
            gridcolor: "#334155",
          },
          hovermode: "x unified",
        }}
        config={{
          responsive: true,
          displaylogo: false,
        }}
        useResizeHandler
        style={{
          width: "100%",
          height: "100%",
        }}
      />

      <p className="mt-3 text-sm text-slate-400">
        Positive longwave radiation and convection represent heat loss from the human body.
        Absorbed solar radiation represents heat gained by the clothing–body system from the environment.
      </p>
    </div>
  );
}
```

### File: `frontend/src/components/charts/physiology-chart.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";

import { hasOptionalSeries, pluckOptionalSeries } from "@/lib/time-series";
import type { SimulationResponse } from "@/types/simulation";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

type PhysiologyChartProps = {
  result: SimulationResponse;
};

/**
 * Stage 3 physiological state: skin blood flow (left axis) and skin
 * wettedness (right axis). Renders nothing for results that predate Stage 3.
 */
export function PhysiologyChart({ result }: PhysiologyChartProps) {
  const control = result.control.time_series;
  const rc = result.radiative_cooling.time_series;

  const hasBloodFlow =
    hasOptionalSeries(control, "skin_blood_flow_kg_h_m2") ||
    hasOptionalSeries(rc, "skin_blood_flow_kg_h_m2");

  const hasWettedness =
    hasOptionalSeries(control, "skin_wettedness") ||
    hasOptionalSeries(rc, "skin_wettedness");

  if (!hasBloodFlow && !hasWettedness) {
    return null;
  }

  const controlMinutes = control.map((point) => point.minute);
  const rcMinutes = rc.map((point) => point.minute);

  const data: Data[] = [];

  if (hasBloodFlow) {
    data.push(
      {
        x: controlMinutes,
        y: pluckOptionalSeries(control, "skin_blood_flow_kg_h_m2"),
        type: "scatter",
        mode: "lines",
        name: "Standard Clothing: Skin Blood Flow",
        line: { color: "#f97316", width: 3 },
        yaxis: "y",
      },
      {
        x: rcMinutes,
        y: pluckOptionalSeries(rc, "skin_blood_flow_kg_h_m2"),
        type: "scatter",
        mode: "lines",
        name: "Radiative Cooling: Skin Blood Flow",
        line: { color: "#22d3ee", width: 3 },
        yaxis: "y",
      },
    );
  }

  if (hasWettedness) {
    data.push(
      {
        x: controlMinutes,
        y: pluckOptionalSeries(control, "skin_wettedness"),
        type: "scatter",
        mode: "lines",
        name: "Standard Clothing: Skin Wettedness",
        line: { color: "#fdba74", width: 2, dash: "dot" },
        yaxis: "y2",
        visible: hasBloodFlow ? "legendonly" : true,
      },
      {
        x: rcMinutes,
        y: pluckOptionalSeries(rc, "skin_wettedness"),
        type: "scatter",
        mode: "lines",
        name: "Radiative Cooling: Skin Wettedness",
        line: { color: "#67e8f9", width: 2, dash: "dot" },
        yaxis: "y2",
        visible: hasBloodFlow ? "legendonly" : true,
      },
    );
  }

  return (
    <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-4 text-xl font-semibold">
        Thermoregulatory Response
      </h2>

      <Plot
        data={data}
        layout={{
          autosize: true,
          height: 420,
          paper_bgcolor: "#0f172a",
          plot_bgcolor: "#0f172a",
          font: { color: "#cbd5e1" },
          margin: { l: 65, r: 70, t: 20, b: 60 },
          xaxis: { title: { text: "Time (min)" }, gridcolor: "#334155" },
          yaxis: {
            title: { text: "Skin Blood Flow (kg/(h·m²))" },
            gridcolor: "#334155",
          },
          yaxis2: {
            title: { text: "Skin Wettedness" },
            overlaying: "y",
            side: "right",
            range: [0, 1],
            showgrid: false,
          },
          legend: { orientation: "h", y: -0.25 },
          hovermode: "x unified",
        }}
        config={{ responsive: true, displaylogo: false }}
        useResizeHandler
        style={{ width: "100%", height: "100%" }}
      />

      <p className="mt-3 text-sm text-slate-400">
        Skin blood flow follows the Gagge two-node control law ported in
        Stage 3. Skin wettedness is shown on the right axis; toggle it from the
        legend.
      </p>
    </div>
  );
}
```

### File: `frontend/src/components/charts/radiant-environment-chart.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";

import { hasOptionalSeries, pluckOptionalSeries } from "@/lib/time-series";
import type { SimulationResponse } from "@/types/simulation";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

/** Longwave boundary temperatures actually used, plus clothing surfaces (Stage 11). */
export function RadiantEnvironmentChart({ result }: { result: SimulationResponse }) {
  const rc = result.radiative_cooling.time_series;
  const control = result.control.time_series;
  if (!hasOptionalSeries(rc, "sky_temperature_c")) return null;

  const minutes = rc.map((p) => p.minute);
  const data: Data[] = [
    { x: minutes, y: pluckOptionalSeries(rc, "sky_temperature_c"), type: "scatter", mode: "lines",
      name: "Sky (effective)", line: { color: "#60a5fa", width: 3 } },
    { x: minutes, y: pluckOptionalSeries(rc, "surround_temperature_c"), type: "scatter", mode: "lines",
      name: "Non-sky surroundings", line: { color: "#f97316", width: 3 } },
    { x: control.map((p) => p.minute), y: pluckOptionalSeries(control, "clothing_surface_temperature_c"),
      type: "scatter", mode: "lines", name: "Control clothing surface", line: { color: "#fdba74", dash: "dot" } },
    { x: minutes, y: pluckOptionalSeries(rc, "clothing_surface_temperature_c"),
      type: "scatter", mode: "lines", name: "RC clothing surface", line: { color: "#67e8f9", dash: "dot" } },
  ];

  return (
    <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-4 text-xl font-semibold">Radiant Environment</h2>
      <Plot
        data={data}
        layout={{
          autosize: true, height: 380, paper_bgcolor: "#0f172a", plot_bgcolor: "#0f172a",
          font: { color: "#cbd5e1" }, margin: { l: 65, r: 30, t: 20, b: 55 },
          xaxis: { title: { text: "Time (min)" }, gridcolor: "#334155" },
          yaxis: { title: { text: "Temperature (°C)" }, gridcolor: "#334155" },
          legend: { orientation: "h", y: -0.25 }, hovermode: "x unified",
        }}
        config={{ responsive: true, displaylogo: false }}
        useResizeHandler
        style={{ width: "100%", height: "100%" }}
      />
      <p className="mt-2 text-sm text-slate-400">
        A garment surface below the surroundings temperature gains longwave heat from them; a low
        emissivity then helps. Whether that happens depends on how the surroundings are modelled.
      </p>
    </div>
  );
}
```

### File: `frontend/src/components/charts/temperature-chart.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";

import { buildPlotlyPhaseOverlays, extractActivityPhases } from "@/lib/activity-schedule";
import { hasOptionalSeries, pluckOptionalSeries } from "@/lib/time-series";
import type { SimulationResponse } from "@/types/simulation";

const Plot = dynamic(() => import("react-plotly.js"), {
  ssr: false,
  loading: () => (
    <div className="flex h-96 items-center justify-center text-slate-400">
      Loading charts...
    </div>
  ),
});

type TemperatureChartProps = {
  result: SimulationResponse;
};

export function TemperatureChart({ result }: TemperatureChartProps) {
  const control = result.control.time_series;
  const rc = result.radiative_cooling.time_series;

  const controlMinutes = control.map((point) => point.minute);
  const rcMinutes = rc.map((point) => point.minute);

  const hasClothingSurface =
    hasOptionalSeries(control, "clothing_surface_temperature_c") ||
    hasOptionalSeries(rc, "clothing_surface_temperature_c");
  const phaseOverlays = buildPlotlyPhaseOverlays(
    extractActivityPhases(result.radiative_cooling),
  );

  const data: Data[] = [
    {
      x: controlMinutes,
      y: control.map((point) => point.skin_temperature_c),
      type: "scatter",
      mode: "lines",
      name: "Standard Clothing: Skin Temperature",
      line: { color: "#f97316", width: 3 },
    },
    {
      x: rcMinutes,
      y: rc.map((point) => point.skin_temperature_c),
      type: "scatter",
      mode: "lines",
      name: "Radiative Cooling: Skin Temperature",
      line: { color: "#22d3ee", width: 3 },
    },
    {
      x: controlMinutes,
      y: control.map((point) => point.core_temperature_c),
      type: "scatter",
      mode: "lines",
      name: "Standard Clothing: Core Temperature",
      line: { color: "#ef4444", width: 2, dash: "dot" },
    },
    {
      x: rcMinutes,
      y: rc.map((point) => point.core_temperature_c),
      type: "scatter",
      mode: "lines",
      name: "Radiative Cooling: Core Temperature",
      line: { color: "#3b82f6", width: 2, dash: "dot" },
    },
  ];

  if (hasClothingSurface) {
    data.push(
      {
        x: controlMinutes,
        y: pluckOptionalSeries(control, "clothing_surface_temperature_c"),
        type: "scatter",
        mode: "lines",
        name: "Standard Clothing: Clothing Surface",
        line: { color: "#fdba74", width: 2, dash: "dashdot" },
        visible: "legendonly",
      },
      {
        x: rcMinutes,
        y: pluckOptionalSeries(rc, "clothing_surface_temperature_c"),
        type: "scatter",
        mode: "lines",
        name: "Radiative Cooling: Clothing Surface",
        line: { color: "#67e8f9", width: 2, dash: "dashdot" },
        visible: "legendonly",
      },
    );
  }

  return (
    <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-4 text-xl font-semibold">
        Human Body Temperature Dynamics
      </h2>

      <Plot
        data={data}
        layout={{
          autosize: true,
          height: 480,
          paper_bgcolor: "#0f172a",
          plot_bgcolor: "#0f172a",
          font: { color: "#cbd5e1" },
          margin: { l: 65, r: 30, t: 20, b: 60 },
          xaxis: { title: { text: "Time (min)" }, gridcolor: "#334155" },
          yaxis: { title: { text: "Temperature (°C)" }, gridcolor: "#334155" },
          legend: { orientation: "h", y: -0.25 },
          hovermode: "x unified",
          ...phaseOverlays,
        }}
        config={{
          responsive: true,
          displaylogo: false,
          toImageButtonOptions: {
            format: "png",
            filename: "temperature-comparison",
            scale: 2,
          },
        }}
        useResizeHandler
        style={{ width: "100%", height: "100%" }}
      />

      {hasClothingSurface && (
        <p className="mt-3 text-sm text-slate-400">
          Clothing surface temperature is hidden by default. Click its legend
          entry to overlay it on the skin and core curves.
        </p>
      )}
    </div>
  );
}
```

### File: `frontend/src/components/charts/thermal-comfort-chart.tsx`
```tsx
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

```

### File: `frontend/src/components/charts/weather-chart.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";

import type {
  WeatherTimeSeries,
} from "@/types/simulation";

const Plot = dynamic(
  () => import("react-plotly.js"),
  { ssr: false },
);

export function WeatherChart({
  weather,
}: {
  weather: WeatherTimeSeries;
}) {
  const points = weather.points;

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
      <h2 className="text-xl font-semibold">
        Historical Weather Time Series
      </h2>

      <Plot
        data={[
          {
            x: points.map(
              (point) => point.timestamp,
            ),
            y: points.map(
              (point) =>
                point.air_temperature_c,
            ),
            name: "Air Temperature (°C)",
            type: "scatter",
            mode: "lines+markers",
            yaxis: "y",
          },
          {
            x: points.map(
              (point) => point.timestamp,
            ),
            y: points.map(
              (point) => point.ghi_w_m2,
            ),
            name: "GHI (W/m²)",
            type: "scatter",
            mode: "lines+markers",
            yaxis: "y2",
          },
          {
            x: points.map(
              (point) => point.timestamp,
            ),
            y: points.map(
              (point) =>
                point.relative_humidity_percent,
            ),
            name: "Relative Humidity (%)",
            type: "scatter",
            mode: "lines",
            yaxis: "y3",
            visible: "legendonly",
          },
        ]}
        layout={{
          autosize: true,
          height: 450,
          paper_bgcolor: "#0f172a",
          plot_bgcolor: "#0f172a",
          font: {
            color: "#cbd5e1",
          },
          margin: {
            l: 65,
            r: 70,
            t: 30,
            b: 70,
          },
          xaxis: {
            title: {
              text: "Local Time",
            },
            gridcolor: "#334155",
          },
          yaxis: {
            title: {
              text: "Air Temperature (°C)",
            },
            gridcolor: "#334155",
          },
          yaxis2: {
            title: {
              text: "GHI (W/m²)",
            },
            overlaying: "y",
            side: "right",
            gridcolor: "#334155",
          },
          yaxis3: {
            overlaying: "y",
            side: "right",
            visible: false,
          },
          hovermode: "x unified",
          legend: {
            orientation: "h",
            y: -0.25,
          },
        }}
        config={{
          responsive: true,
          displaylogo: false,
        }}
        useResizeHandler
        style={{
          width: "100%",
          height: "100%",
        }}
      />

      <div className="mt-4 border-t border-slate-800 pt-4 text-sm text-slate-400">
        <p>
          Data source: {weather.source.provider} /{" "}
          {weather.source.model}
        </p>
        <p>
          Grid Location:
          {weather.source.latitude.toFixed(4)},{" "}
          {weather.source.longitude.toFixed(4)}
        </p>
        <p>
          Cache:
          {weather.source.from_cache
            ? "Local Cache"
            : "Current API Download"}
        </p>

        {(weather.source.substitutions ?? []).length > 0 && (
          <ul className="mt-2 list-inside list-disc text-amber-300">
            {(weather.source.substitutions ?? []).map((item) => (
              <li key={item}>Substitution: {item}</li>
            ))}
          </ul>
        )}

        <p className="mt-2">
          {weather.source.attribution || "Weather data by Open-Meteo.com"}
        </p>
      </div>
    </section>
  );
}
```

### File: `frontend/src/components/forms/number-field.tsx`
```tsx
"use client";

const inputClassName =
  "w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50";

type BaseProps = {
  label: string;
  min?: number;
  max?: number;
  step?: number;
  suffix?: string;
  hint?: string;
  disabled?: boolean;
};

type NumberFieldProps = BaseProps & {
  value: number;
  onChange: (value: number) => void;
};

export function NumberField({
  label,
  value,
  min,
  max,
  step = 1,
  suffix,
  hint,
  disabled = false,
  onChange,
}: NumberFieldProps) {
  return (
    <label className="block">
      <span className="mb-2 block text-sm text-slate-300">{label}</span>

      <div className="relative">
        <input
          type="number"
          value={value}
          min={min}
          max={max}
          step={step}
          disabled={disabled}
          onChange={(event) => {
            const parsed = Number(event.target.value);

            if (Number.isFinite(parsed)) {
              onChange(parsed);
            }
          }}
          className={`${inputClassName} ${suffix ? "pr-16" : ""}`}
        />

        {suffix && (
          <span className="pointer-events-none absolute inset-y-0 right-3 flex items-center text-xs text-slate-500">
            {suffix}
          </span>
        )}
      </div>

      {hint && <span className="mt-1 block text-xs text-slate-500">{hint}</span>}
    </label>
  );
}

type OptionalNumberFieldProps = BaseProps & {
  value: number | null;
  placeholder?: string;
  onChange: (value: number | null) => void;
};

/** Empty input means `null`, i.e. "let the backend derive this value". */
export function OptionalNumberField({
  label,
  value,
  min,
  max,
  step = 1,
  suffix,
  hint,
  placeholder,
  disabled = false,
  onChange,
}: OptionalNumberFieldProps) {
  return (
    <label className="block">
      <span className="mb-2 block text-sm text-slate-300">{label}</span>

      <div className="relative">
        <input
          type="number"
          value={value ?? ""}
          placeholder={placeholder}
          min={min}
          max={max}
          step={step}
          disabled={disabled}
          onChange={(event) => {
            const raw = event.target.value;

            if (raw === "") {
              onChange(null);
              return;
            }

            const parsed = Number(raw);

            if (Number.isFinite(parsed)) {
              onChange(parsed);
            }
          }}
          className={`${inputClassName} ${suffix ? "pr-16" : ""}`}
        />

        {suffix && (
          <span className="pointer-events-none absolute inset-y-0 right-3 flex items-center text-xs text-slate-500">
            {suffix}
          </span>
        )}
      </div>

      {hint && <span className="mt-1 block text-xs text-slate-500">{hint}</span>}
    </label>
  );
}
```

### File: `frontend/src/components/forms/select-field.tsx`
```tsx
"use client";

type Option<T extends string> = { value: T; label: string };

type SelectFieldProps<T extends string> = {
  label: string;
  value: T;
  options: Option<T>[];
  hint?: string;
  disabled?: boolean;
  onChange: (value: T) => void;
};

export function SelectField<T extends string>({
  label,
  value,
  options,
  hint,
  disabled = false,
  onChange,
}: SelectFieldProps<T>) {
  return (
    <label className="block">
      <span className="mb-2 block text-sm text-slate-300">{label}</span>

      <select
        value={value}
        disabled={disabled}
        onChange={(event) => onChange(event.target.value as T)}
        className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50"
      >
        {options.map((option) => (
          <option key={option.value} value={option.value}>
            {option.label}
          </option>
        ))}
      </select>

      {hint && <span className="mt-1 block text-xs text-slate-500">{hint}</span>}
    </label>
  );
}
```

### File: `frontend/src/components/forms/text-field.tsx`
```tsx
"use client";

type TextFieldProps = {
  label: string;
  value: string;
  type?: "text" | "number" | "month" | "date";
  placeholder?: string;
  hint?: string;
  error?: string;
  disabled?: boolean;
  min?: string | number;
  max?: string | number;
  step?: string | number;
  onChange: (value: string) => void;
};

/** Plain controlled input that keeps the raw string (validated by the caller). */
export function TextField({
  label,
  value,
  type = "text",
  placeholder,
  hint,
  error,
  disabled = false,
  min,
  max,
  step,
  onChange,
}: TextFieldProps) {
  return (
    <label className="block">
      <span className="mb-2 block text-sm text-slate-300">{label}</span>

      <input
        type={type}
        value={value}
        placeholder={placeholder}
        disabled={disabled}
        min={min}
        max={max}
        step={step}
        aria-invalid={error ? true : undefined}
        onChange={(event) => onChange(event.target.value)}
        className={`w-full rounded-lg border bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50 ${
          error ? "border-red-700" : "border-slate-700"
        }`}
      />

      {error ? (
        <span className="mt-1 block text-xs text-red-300">{error}</span>
      ) : (
        hint && <span className="mt-1 block text-xs text-slate-500">{hint}</span>
      )}
    </label>
  );
}

```

### File: `frontend/src/components/layout/NavBar.tsx`
```tsx
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useMemo, useRef, useState } from "react";

import { ApiTokenControl } from "@/components/auth/api-token-dialog";
import { NAV_GROUPS, resolveActiveNav } from "@/config/navigation";

export function NavBar() {
  const pathname = usePathname();
  const [openGroupId, setOpenGroupId] = useState<string | null>(null);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const headerRef = useRef<HTMLElement | null>(null);

  const active = useMemo(() => resolveActiveNav(pathname), [pathname]);

  useEffect(() => {
    function handlePointerDown(event: MouseEvent) {
      if (headerRef.current && !headerRef.current.contains(event.target as Node)) {
        setOpenGroupId(null);
      }
    }

    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") {
        setOpenGroupId(null);
        setIsMobileMenuOpen(false);
      }
    }

    document.addEventListener("mousedown", handlePointerDown);
    document.addEventListener("keydown", handleKeyDown);
    return () => {
      document.removeEventListener("mousedown", handlePointerDown);
      document.removeEventListener("keydown", handleKeyDown);
    };
  }, []);

  function closeAll() {
    setOpenGroupId(null);
    setIsMobileMenuOpen(false);
  }

  return (
    <header
      ref={headerRef}
      className="sticky top-0 z-40 border-b border-slate-800 bg-slate-950/95 backdrop-blur"
    >
      <nav
        aria-label="Primary navigation"
        className="mx-auto flex min-h-16 max-w-[95rem] items-center justify-between gap-4 px-4 sm:px-6 lg:px-8"
      >
        <Link
          href="/"
          onClick={closeAll}
          className="flex items-center gap-3 text-white transition hover:opacity-90"
        >
          <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg border border-cyan-500/40 bg-cyan-950 font-mono text-xs font-bold text-cyan-300">
            RC
          </span>
          <span className="flex flex-col">
            <span className="text-sm font-semibold leading-tight sm:text-base">
              Radiative Cooling Climate Platform
            </span>
            <span className="hidden text-xs text-slate-400 xl:inline">
              Heat-Transfer Simulation · Inverse Design · ML Surrogate
            </span>
          </span>
        </Link>

        {/* Desktop categorized dropdown navigation */}
        <div className="hidden items-center gap-1.5 lg:flex">
          <Link
            href="/"
            aria-current={pathname === "/" ? "page" : undefined}
            onClick={closeAll}
            className={`rounded-lg px-3 py-2 text-sm font-medium transition ${
              pathname === "/"
                ? "bg-cyan-950/70 text-cyan-300 ring-1 ring-cyan-800/70"
                : "text-slate-300 hover:bg-slate-900 hover:text-white"
            }`}
          >
            Workbench
          </Link>
          {NAV_GROUPS.map((group) => {
            const isOpen = openGroupId === group.id;
            const isGroupActive = active.groupId === group.id;

            return (
              <div
                key={group.id}
                className="relative"
                onMouseEnter={() => {
                  if (openGroupId !== null && openGroupId !== group.id) {
                    setOpenGroupId(group.id);
                  }
                }}
              >
                <button
                  type="button"
                  aria-haspopup="menu"
                  aria-expanded={isOpen}
                  onClick={() =>
                    setOpenGroupId((current) => (current === group.id ? null : group.id))
                  }
                  className={`flex items-center gap-1.5 rounded-lg px-3 py-2 text-sm font-medium transition ${
                    isGroupActive
                      ? "bg-cyan-950/70 text-cyan-300 ring-1 ring-cyan-800/70"
                      : isOpen
                        ? "bg-slate-900 text-white"
                        : "text-slate-300 hover:bg-slate-900 hover:text-white"
                  }`}
                >
                  <span>{group.label}</span>
                  <svg
                    aria-hidden="true"
                    viewBox="0 0 20 20"
                    fill="currentColor"
                    className={`h-4 w-4 text-slate-400 transition-transform ${
                      isOpen ? "rotate-180 text-cyan-300" : ""
                    }`}
                  >
                    <path
                      fillRule="evenodd"
                      d="M5.23 7.21a.75.75 0 011.06.02L10 11.168l3.71-3.938a.75.75 0 111.08 1.04l-4.25 4.5a.75.75 0 01-1.08 0l-4.25-4.5a.75.75 0 01.02-1.06z"
                      clipRule="evenodd"
                    />
                  </svg>
                </button>

                {isOpen && (
                  <div
                    role="menu"
                    aria-label={group.label}
                    className="absolute right-0 mt-2 w-80 rounded-xl border border-slate-800 bg-slate-900/95 p-2 shadow-2xl shadow-black/60 backdrop-blur"
                  >
                    <p className="px-3 py-1.5 text-[11px] font-semibold uppercase tracking-wider text-slate-500">
                      {group.label}
                    </p>
                    <div className="mt-1 space-y-0.5">
                      {group.items.map((item) => {
                        const isItemActive = active.itemHref === item.href;

                        return (
                          <Link
                            key={item.href}
                            href={item.href}
                            role="menuitem"
                            aria-current={isItemActive ? "page" : undefined}
                            onClick={closeAll}
                            className={`block rounded-lg px-3 py-2.5 transition ${
                              isItemActive
                                ? "bg-cyan-950/80 text-cyan-300"
                                : "text-slate-200 hover:bg-slate-800/80 hover:text-white"
                            }`}
                          >
                            <div className="flex items-center justify-between">
                              <span className="text-sm font-medium">{item.label}</span>
                              {isItemActive && (
                                <span className="h-1.5 w-1.5 rounded-full bg-cyan-400" />
                              )}
                            </div>
                            {item.description && (
                              <p className="mt-0.5 text-xs text-slate-400">
                                {item.description}
                              </p>
                            )}
                          </Link>
                        );
                      })}
                    </div>
                  </div>
                )}
              </div>
            );
          })}
          <div className="ml-1.5 border-l border-slate-800 pl-2.5">
            <ApiTokenControl />
          </div>
        </div>

        {/* Mobile / tablet menu button */}
        <div className="flex items-center gap-2 lg:hidden">
          <ApiTokenControl />
          <button
            type="button"
            className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-200 hover:bg-slate-900"
            aria-label="Toggle navigation menu"
            aria-expanded={isMobileMenuOpen}
            onClick={() => {
              setIsMobileMenuOpen((current) => !current);
              setOpenGroupId(null);
            }}
          >
            {isMobileMenuOpen ? "Close" : "Menu"}
          </button>
        </div>
      </nav>

      {/* Mobile / tablet grouped drawer */}
      {isMobileMenuOpen && (
        <div className="max-h-[80vh] overflow-y-auto border-t border-slate-800 bg-slate-950 px-4 py-4 lg:hidden">
          <div className="mb-4">
            <Link
              href="/"
              aria-current={pathname === "/" ? "page" : undefined}
              onClick={closeAll}
              className={`block rounded-lg px-3 py-2 text-sm transition ${
                pathname === "/"
                  ? "bg-cyan-950/70 font-semibold text-cyan-300"
                  : "text-slate-200 hover:bg-slate-900 hover:text-white"
              }`}
            >
              Workbench &amp; Canonical Cases
              <span className="block text-xs font-normal text-slate-500">
                Fast closed-loop garment preview, 4-climate trajectories, and instant Atlas query
              </span>
            </Link>
          </div>
          <div className="grid gap-5 sm:grid-cols-2">
            {NAV_GROUPS.map((group) => (
              <div key={group.id}>
                <p className="px-2 text-xs font-semibold uppercase tracking-wider text-cyan-400/90">
                  {group.label}
                </p>
                <div className="mt-1.5 flex flex-col gap-1">
                  {group.items.map((item) => {
                    const isItemActive = active.itemHref === item.href;

                    return (
                      <Link
                        key={item.href}
                        href={item.href}
                        aria-current={isItemActive ? "page" : undefined}
                        onClick={closeAll}
                        className={`rounded-lg px-3 py-2 transition ${
                          isItemActive
                            ? "bg-cyan-950/70 font-semibold text-cyan-300"
                            : "text-slate-300 hover:bg-slate-900 hover:text-white"
                        }`}
                      >
                        <span className="block text-sm">{item.label}</span>
                        {item.description && (
                          <span className="block text-xs text-slate-500">
                            {item.description}
                          </span>
                        )}
                      </Link>
                    );
                  })}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </header>
  );
}

```

### File: `frontend/src/components/materials/material-header.tsx`
```tsx
"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { type FormEvent, useState } from "react";

import { deleteMaterial, updateMaterial } from "@/lib/api-client";
import type { Material, MaterialUpdate } from "@/types/material";

type Busy = "saving" | "archiving" | "deleting" | null;
type Draft = { name: string; description: string; institution: string };

function toDraft(material: Material): Draft {
  return {
    name: material.name,
    description: material.description ?? "",
    institution: material.institution ?? "",
  };
}

/** PATCH semantics: send only what changed. */
function diff(material: Material, draft: Draft): MaterialUpdate {
  const changes: MaterialUpdate = {};
  const name = draft.name.trim();
  const description = draft.description.trim();
  const institution = draft.institution.trim();

  if (name !== material.name) changes.name = name;
  if (description !== (material.description ?? "")) changes.description = description || null;
  if (institution !== (material.institution ?? "")) changes.institution = institution || null;

  return changes;
}

export function MaterialHeader({
  material,
  onUpdated,
}: {
  material: Material;
  onUpdated: (material: Material) => void;
}) {
  const router = useRouter();
  const [editing, setEditing] = useState(false);
  const [draft, setDraft] = useState<Draft>(() => toDraft(material));
  const [busy, setBusy] = useState<Busy>(null);
  const [error, setError] = useState("");
  const disabled = busy !== null;

  async function run(kind: Exclude<Busy, null>, action: () => Promise<void>) {
    setBusy(kind);
    setError("");
    try {
      await action();
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Request failed");
    } finally {
      setBusy(null);
    }
  }

  function startEditing() {
    setDraft(toDraft(material));
    setError("");
    setEditing(true);
  }

  function handleSave(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (!draft.name.trim()) {
      setError("Material name is required.");
      return;
    }

    const changes = diff(material, draft);

    if (Object.keys(changes).length === 0) {
      setEditing(false);
      return;
    }

    void run("saving", async () => {
      onUpdated(await updateMaterial(material.id, changes));
      setEditing(false);
    });
  }

  function toggleArchived() {
    void run("archiving", async () => {
      onUpdated(await updateMaterial(material.id, { is_archived: !material.is_archived }));
    });
  }

  function handleDelete() {
    const confirmed = window.confirm(
      `Permanently delete "${material.name}" with its ${material.versions.length} ` +
        "version(s) and uploaded spectra? This cannot be undone.",
    );
    if (!confirmed) return;

    void run("deleting", async () => {
      await deleteMaterial(material.id);
      router.push("/materials");
    });
  }

  return (
    <header>
      <p className="text-sm text-cyan-400">Material Detail</p>

      {editing ? (
        <form
          onSubmit={handleSave}
          className="mt-4 space-y-4 rounded-2xl border border-slate-800 bg-slate-900 p-6"
        >
          <div className="grid gap-4 md:grid-cols-2">
            <TextField
              label="Material Name"
              value={draft.name}
              maxLength={200}
              disabled={disabled}
              onChange={(name) => setDraft({ ...draft, name })}
            />
            <TextField
              label="Institution"
              value={draft.institution}
              maxLength={255}
              disabled={disabled}
              onChange={(institution) => setDraft({ ...draft, institution })}
            />
          </div>

          <label className="block">
            <span className="mb-2 block text-sm text-slate-300">Description</span>
            <textarea
              value={draft.description}
              rows={3}
              disabled={disabled}
              onChange={(event) => setDraft({ ...draft, description: event.target.value })}
              className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:opacity-50"
            />
          </label>

          <p className="text-xs text-slate-500">
            Slug <span className="font-mono">{material.slug}</span> cannot be changed.
            Physical parameters are versioned; create a new version to change them.
          </p>

          <div className="flex gap-3">
            <button
              type="submit"
              disabled={disabled}
              className="rounded-lg bg-cyan-400 px-5 py-2 font-semibold text-slate-950 disabled:opacity-50"
            >
              {busy === "saving" ? "Saving…" : "Save"}
            </button>
            <button
              type="button"
              disabled={disabled}
              onClick={() => setEditing(false)}
              className="rounded-lg border border-slate-700 px-5 py-2 text-slate-300 hover:bg-slate-800 disabled:opacity-50"
            >
              Cancel
            </button>
          </div>
        </form>
      ) : (
        <>
          <div className="mt-2 flex flex-wrap items-center gap-3">
            <h1 className="text-3xl font-bold">{material.name}</h1>
            {material.is_archived && (
              <span className="rounded-full border border-slate-700 bg-slate-800 px-3 py-1 text-xs text-slate-300">
                Archived
              </span>
            )}
          </div>

          <p className="mt-2 text-slate-400">
            {material.description || "Material description not available"}
          </p>

          <div className="mt-4 flex flex-wrap gap-4 text-sm text-slate-500">
            <span>Slug: <span className="font-mono">{material.slug}</span></span>
            <span>Institution: {material.institution ?? "—"}</span>
          </div>

          <div className="mt-5 flex flex-wrap gap-3">
            <button
              type="button"
              disabled={disabled}
              onClick={startEditing}
              className="rounded-lg border border-cyan-700 px-4 py-2 text-sm text-cyan-300 hover:bg-cyan-950 disabled:opacity-50"
            >
              Edit details
            </button>

            <Link
              href={`/materials/${material.id}/versions/new`}
              className="rounded-lg border border-cyan-700 px-4 py-2 text-sm text-cyan-300 hover:bg-cyan-950"
            >
              New version
            </Link>

            <button
              type="button"
              disabled={disabled}
              onClick={toggleArchived}
              className="rounded-lg border border-amber-700 px-4 py-2 text-sm text-amber-300 hover:bg-amber-950 disabled:opacity-50"
            >
              {busy === "archiving"
                ? "Updating…"
                : material.is_archived ? "Unarchive" : "Archive"}
            </button>

            <button
              type="button"
              disabled={disabled}
              onClick={handleDelete}
              className="rounded-lg border border-red-800 px-4 py-2 text-sm text-red-300 hover:bg-red-950 disabled:opacity-50"
            >
              {busy === "deleting" ? "Deleting…" : "Delete"}
            </button>
          </div>
        </>
      )}

      {error && (
        <div role="alert" className="mt-4 rounded-lg border border-red-900 bg-red-950 p-4 text-sm text-red-300">
          {error}
        </div>
      )}
    </header>
  );
}

function TextField({
  label,
  value,
  maxLength,
  disabled,
  onChange,
}: {
  label: string;
  value: string;
  maxLength: number;
  disabled: boolean;
  onChange: (value: string) => void;
}) {
  return (
    <label className="block">
      <span className="mb-2 block text-sm text-slate-300">{label}</span>
      <input
        value={value}
        maxLength={maxLength}
        disabled={disabled}
        onChange={(event) => onChange(event.target.value)}
        className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:opacity-50"
      />
    </label>
  );
}
```

### File: `frontend/src/components/materials/material-version-fields.tsx`
```tsx
"use client";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { checkSpectralEmissivity } from "@/lib/planck";
import type { MaterialMode, MaterialVersionInput } from "@/types/material";

const MODE_OPTIONS: { value: MaterialMode; label: string }[] = [
  { value: "ordinary", label: "Ordinary textile" },
  { value: "opaque_emitter", label: "Opaque emitter" },
  { value: "infrared_transparent", label: "Infrared transparent" },
  { value: "hybrid", label: "Hybrid" },
];

type Props = {
  value: MaterialVersionInput;
  disabled?: boolean;
  onChange: <K extends keyof MaterialVersionInput>(
    field: K,
    value: MaterialVersionInput[K],
  ) => void;
};

/** Physical fields of a material version; bounds mirror MaterialVersionCreate. */
export function MaterialVersionFields({ value, disabled = false, onChange }: Props) {
  const solarSumTooHigh = value.solar_reflectance + value.solar_transmittance > 1 + 1e-6;
  const infraredSumTooHigh =
    value.infrared_emissivity + value.infrared_transmittance > 1 + 1e-6;

  const groundSumTooHigh =
    value.infrared_emissivity_ground_facing != null &&
    value.infrared_emissivity_ground_facing + value.infrared_transmittance > 1 + 1e-6;
    
  const spectral =
    value.infrared_emissivity_window == null
      ? null
      : checkSpectralEmissivity(
          value.infrared_emissivity,
          value.infrared_emissivity_window,
          value.infrared_transmittance,
        );


  return (
    <div className="space-y-4">
      <div className="grid gap-5 md:grid-cols-2">
        <SelectField
          label="Mode"
          value={value.mode}
          options={MODE_OPTIONS}
          disabled={disabled}
          onChange={(mode) => onChange("mode", mode)}
        />
        <NumberField
          label="Clothing Insulation"
          suffix="clo"
          value={value.clothing_insulation_clo}
          min={0} max={5} step={0.05}
          disabled={disabled}
          onChange={(v) => onChange("clothing_insulation_clo", v)}
        />
        <OptionalNumberField
          label="Clothing Area Factor (f_cl)"
          value={value.clothing_area_factor}
          placeholder="Derived from clo"
          min={1} max={2} step={0.01}
          disabled={disabled}
          hint="Leave empty to let the backend derive f_cl from clo."
          onChange={(v) => onChange("clothing_area_factor", v)}
        />
        <OptionalNumberField
          label="Evaporative Resistance (Re,cl)"
          suffix="m²·Pa/W"
          value={value.evaporative_resistance_m2pa_w}
          placeholder="Derived from clo"
          min={0} max={1000} step={0.5}
          disabled={disabled}
          onChange={(v) => onChange("evaporative_resistance_m2pa_w", v)}
        />
        <NumberField
          label="Projected Solar Area Factor"
          value={value.projected_solar_area_factor}
          min={0} max={1} step={0.01}
          disabled={disabled}
          onChange={(v) => onChange("projected_solar_area_factor", v)}
        />
        <NumberField
          label="Solar Reflectance"
          value={value.solar_reflectance}
          min={0} max={1} step={0.01}
          disabled={disabled}
          onChange={(v) => onChange("solar_reflectance", v)}
        />
        <NumberField
          label="Solar Transmittance"
          value={value.solar_transmittance}
          min={0} max={1} step={0.01}
          disabled={disabled}
          onChange={(v) => onChange("solar_transmittance", v)}
        />
        <NumberField
          label="Infrared Emissivity (broadband ε)"
          value={value.infrared_emissivity}
          min={0} max={1} step={0.01}
          disabled={disabled}
          onChange={(v) => onChange("infrared_emissivity", v)}
        />
        <OptionalNumberField
          label="IR Emissivity, 8–13 µm window (ε_W)"
          value={value.infrared_emissivity_window ?? null}
          placeholder="Gray emitter (= ε)"
          min={0} max={1} step={0.01}
          disabled={disabled}
          onChange={(v) => onChange("infrared_emissivity_window", v)}
        />
        <OptionalNumberField
          label="Ground-facing IR emissivity (ε_g)"
          value={value.infrared_emissivity_ground_facing ?? null}
          placeholder="Uniform garment"
          min={0} max={1} step={0.01} disabled={disabled}
          hint="Gray emissivity of the zone facing the ground. Empty = same optics everywhere (ADR 0010)."
          onChange={(v) => onChange("infrared_emissivity_ground_facing", v)}
        />
        <NumberField
          label="Infrared Transmittance"
          value={value.infrared_transmittance}
          min={0} max={1} step={0.01}
          disabled={disabled}
          onChange={(v) => onChange("infrared_transmittance", v)}
        />
        <OptionalNumberField
          label="Areal Density"
          suffix="g/m²"
          value={value.areal_density_g_m2}
          placeholder="Not recorded"
          min={0} step={1}
          disabled={disabled}
          onChange={(v) => onChange("areal_density_g_m2", v)}
        />
        <OptionalNumberField
          label="Specific Heat"
          suffix="J/(kg·K)"
          value={value.specific_heat_j_kgk}
          placeholder="Not recorded"
          min={0} step={10}
          disabled={disabled}
          onChange={(v) => onChange("specific_heat_j_kgk", v)}
        />
      </div>

      {(solarSumTooHigh || infraredSumTooHigh || groundSumTooHigh) && (
        <p role="alert" className="text-sm text-amber-300">
          {solarSumTooHigh && "Solar reflectance + transmittance must not exceed 1. "}
          {infraredSumTooHigh && "Infrared emissivity + transmittance must not exceed 1."}
          {groundSumTooHigh && " Ground-facing emissivity + transmittance must not exceed 1."}
        </p>
      )}
      {spectral && (
        <p className={`text-sm ${spectral.error ? "text-amber-300" : "text-slate-400"}`}>
          {spectral.error ?? `Derived ε_N = ${spectral.outside.toFixed(3)}`}
        </p>
      )}
    </div>
  );
}
```

### File: `frontend/src/components/materials/provenance-editor.tsx`
```tsx
"use client";

import { useEffect, useState } from "react";

import { getMaterialFieldManifest } from "@/lib/api-client";
import type {
  MaterialFieldManifest,
  ParameterSource,
  ParameterSourceType,
} from "@/types/simulation";

type ProvenanceEditorProps = {
  sources: Record<string, ParameterSource> | null;
  /** The version being edited; only physical fields are read. */
  values: Record<string, unknown>;
  disabled?: boolean;
  onChange: (sources: Record<string, ParameterSource> | null) => void;
};

export function ProvenanceEditor({
  sources,
  values,
  disabled = false,
  onChange,
}: ProvenanceEditorProps) {
  const [manifest, setManifest] = useState<MaterialFieldManifest | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let ignore = false;

    getMaterialFieldManifest()
      .then((response) => {
        if (!ignore) setManifest(response);
      })
      .catch((caughtError: unknown) => {
        if (!ignore) {
          setError(
            caughtError instanceof Error
              ? caughtError.message
              : "Failed to load field manifest",
          );
        }
      });

    return () => {
      ignore = true;
    };
  }, []);

  function update(field: string, patch: Partial<ParameterSource>) {
    const current = sources?.[field] ?? { source_type: "assumed" as ParameterSourceType };
    onChange({ ...(sources ?? {}), [field]: { ...current, ...patch } });
  }

  function clear(field: string) {
    const next = { ...(sources ?? {}) };
    delete next[field];
    onChange(Object.keys(next).length > 0 ? next : null);
  }

  if (error) {
    return <p className="text-sm text-red-300">{error}</p>;
  }

  if (!manifest) {
    return <p className="text-sm text-slate-500">Loading field manifest…</p>;
  }

  return (
    <div className="overflow-x-auto">
      <table className="w-full min-w-160 text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-3">Parameter</th>
            <th className="px-3 py-3">Value</th>
            <th className="px-3 py-3">Source type</th>
            <th className="px-3 py-3">Reference</th>
            <th className="px-3 py-3" />
          </tr>
        </thead>

        <tbody>
          {manifest.fields.map((field) => {
            const source = sources?.[field.name];
            const value = values[field.name];

            return (
              <tr key={field.name} className="border-b border-slate-800 align-top">
                <td className="px-3 py-3">
                  <p className="font-mono text-slate-200">{field.name}</p>
                  <p className="mt-1 text-xs text-slate-500">
                    {field.description}
                    {field.unit !== "-" ? ` (${field.unit})` : ""}
                  </p>
                </td>

                <td className="px-3 py-3 text-slate-300">
                  {typeof value === "number"
                    ? value
                    : field.derived_when_null
                      ? <span className="text-slate-500">derived: {field.derived_when_null}</span>
                      : "—"}
                </td>

                <td className="px-3 py-3">
                  <select
                    value={source?.source_type ?? ""}
                    disabled={disabled}
                    onChange={(event) =>
                      event.target.value
                        ? update(field.name, {
                            source_type: event.target.value as ParameterSourceType,
                          })
                        : clear(field.name)
                    }
                    className="rounded-lg border border-slate-700 bg-slate-950 px-2 py-1.5 text-white disabled:opacity-50"
                  >
                    <option value="">— not recorded —</option>
                    {manifest.source_types.map((type) => (
                      <option key={type} value={type}>
                        {type}
                      </option>
                    ))}
                  </select>
                </td>

                <td className="px-3 py-3">
                  <input
                    type="text"
                    value={source?.reference ?? ""}
                    disabled={disabled || !source}
                    maxLength={500}
                    placeholder={source ? "Report, DOI, datasheet…" : ""}
                    onChange={(event) =>
                      update(field.name, { reference: event.target.value || null })
                    }
                    className="w-full rounded-lg border border-slate-700 bg-slate-950 px-2 py-1.5 text-white disabled:opacity-50"
                  />
                </td>

                <td className="px-3 py-3">
                  {source && (
                    <button
                      type="button"
                      disabled={disabled}
                      onClick={() => clear(field.name)}
                      className="text-xs text-slate-400 hover:text-white"
                    >
                      Clear
                    </button>
                  )}
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
```

### File: `frontend/src/components/materials/save-candidate-button.tsx`
```tsx
"use client";

import Link from "next/link";
import { useState } from "react";

import { createMaterial } from "@/lib/api-client";
import {
  candidateToMaterialCreate,
  slugifyMaterialName,
} from "@/lib/simulation-comparison";
import type { Material } from "@/types/material";
import type { MaterialInput } from "@/types/simulation";

type SaveCandidateButtonProps = {
  baseMaterial: MaterialInput;
  parameters: Record<string, number>;
  defaultName: string;
  sourceReference: string;
  buttonLabel?: string;
};

/**
 * Stage 24 (ADR 0024): closed-loop persistence of any sweep, screening,
 * optimization, or robustness candidate directly into the Material Library.
 */
export function SaveCandidateButton({
  baseMaterial,
  parameters,
  defaultName,
  sourceReference,
  buttonLabel = "Save to Material Library",
}: SaveCandidateButtonProps) {
  const [open, setOpen] = useState(false);
  const [name, setName] = useState(defaultName);
  const [saving, setSaving] = useState(false);
  const [saved, setSaved] = useState<Material | null>(null);
  const [error, setError] = useState("");

  async function handleSave() {
    if (saving || !name.trim()) return;
    setSaving(true);
    setError("");
    const shortSuffix = Math.random().toString(36).slice(2, 6);
    const slug = slugifyMaterialName(name, shortSuffix);
    try {
      const payload = candidateToMaterialCreate({
        baseMaterial,
        parameters,
        name: name.trim(),
        slug,
        sourceReference,
      });
      const created = await createMaterial(payload);
      setSaved(created);
      setOpen(false);
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "Failed to save candidate material",
      );
    } finally {
      setSaving(false);
    }
  }

  if (saved) {
    return (
      <Link
        href={`/materials/${saved.id}`}
        className="rounded-lg border border-emerald-700 bg-emerald-950/50 px-3.5 py-2 text-xs font-semibold text-emerald-300 hover:bg-emerald-900/60"
      >
        Saved: {saved.name} →
      </Link>
    );
  }

  return (
    <div className="inline-flex flex-col items-start gap-2">
      {!open ? (
        <button
          type="button"
          onClick={() => {
            setName(defaultName);
            setOpen(true);
          }}
          className="rounded-lg border border-slate-700 px-3.5 py-2 text-xs font-medium text-slate-200 hover:bg-slate-800"
        >
          {buttonLabel}
        </button>
      ) : (
        <div className="flex flex-wrap items-center gap-2 rounded-xl border border-slate-700 bg-slate-950 p-2">
          <input
            type="text"
            value={name}
            maxLength={180}
            onChange={(e) => setName(e.target.value)}
            placeholder="Material name"
            className="w-56 rounded-md border border-slate-700 bg-slate-900 px-2.5 py-1.5 text-xs text-white outline-none focus:border-cyan-500"
          />
          <button
            type="button"
            disabled={saving || !name.trim()}
            onClick={() => void handleSave()}
            className="rounded-md bg-cyan-400 px-3 py-1.5 text-xs font-semibold text-slate-950 disabled:opacity-50"
          >
            {saving ? "Saving..." : "Confirm"}
          </button>
          <button
            type="button"
            disabled={saving}
            onClick={() => {
              setOpen(false);
              setError("");
            }}
            className="rounded-md border border-slate-700 px-2.5 py-1.5 text-xs text-slate-400 hover:text-white"
          >
            Cancel
          </button>
        </div>
      )}
      {error && <span className="text-xs text-red-300">{error}</span>}
    </div>
  );
}

```

### File: `frontend/src/components/materials/solar-spectrum-panel.tsx`
```tsx
"use client";

import Link from "next/link";
import { useState } from "react";

import { getSolarSpectrumSummary, getVersionSpectralDerivation } from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { buildNewVersionHrefFromDerivation } from "@/lib/simulation-comparison";
import type {
  SolarSpectrumBandSummary,
  SolarSpectrumType,
  SpectralOpticalDerivation,
} from "@/types/material";

export function SolarSpectrumPanel({
  materialId,
  versionId,
  spectrumType,
}: {
  materialId: string;
  versionId: string;
  spectrumType: SolarSpectrumType;
}) {
  const [summary, setSummary] = useState<SolarSpectrumBandSummary | null>(null);
  const [derivation, setDerivation] = useState<SpectralOpticalDerivation | null>(null);
  const [elevationM, setElevationM] = useState<number>(0);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function load(nextElevation = elevationM) {
    setLoading(true);
    setError("");
    try {
      const [solar, combined] = await Promise.all([
        getSolarSpectrumSummary(versionId, spectrumType, nextElevation),
        getVersionSpectralDerivation(versionId, undefined, nextElevation),
      ]);
      setSummary(solar);
      setDerivation(combined);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to integrate solar spectrum");
    } finally {
      setLoading(false);
    }
  }

  const href = derivation ? buildNewVersionHrefFromDerivation(materialId, derivation) : null;
  const label = spectrumType === "solar_reflectance" ? "Solar reflectance" : "Solar transmittance";

  return (
    <div className="mt-3 rounded-lg border border-slate-800 bg-slate-950 p-4 text-sm">
      <div className="flex flex-wrap items-center gap-3">
        <select
          value={elevationM}
          onChange={(e) => {
            const val = Number(e.target.value);
            setElevationM(val);
            if (summary) void load(val);
          }}
          disabled={loading}
          aria-label="Solar reference elevation"
          className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-xs text-slate-200"
        >
          <option value={0}>Sea Level AM1.5G (0 m)</option>
          <option value={3650}>Lhasa Plateau UV-Enhanced AM1.5G (3650 m)</option>
        </select>
        <button
          type="button"
          onClick={() => void load()}
          disabled={loading}
          className="rounded-lg border border-cyan-800 px-3 py-1.5 text-cyan-300 disabled:opacity-50"
        >
          {loading ? "Integrating..." : `Derive ${label.toLowerCase()} (ASTM G173-03)`}
        </button>
      </div>

      {error && <p className="mt-2 text-red-300">{error}</p>}

      {summary && (
        <>
          <dl className="mt-3 grid gap-3 sm:grid-cols-5">
            <Pair
              label={`Full solar (${summary.solar_lower_um}-${summary.solar_upper_um} um)`}
              value={formatNumber(summary.solar_weighted_average, 4)}
            />
            <Pair label="UV (0.28-0.40 um)" value={formatNumber(summary.uv_average, 4)} />
            <Pair label="Visible (0.40-0.70 um)" value={formatNumber(summary.visible_average, 4)} />
            <Pair label="NIR (0.70-2.50 um)" value={formatNumber(summary.nir_average, 4)} />
            <Pair
              label="AM1.5G energy coverage"
              value={`${(summary.solar_coverage * 100).toFixed(1)} %`}
            />
          </dl>

          {!summary.usable_for_version && (
            <p className="mt-2 text-amber-300">
              Spectrum covers less than 90% of ASTM G173-03 AM1.5G solar irradiance; value is reported
              for diagnostics only and excluded from version creation.
            </p>
          )}

          {derivation && derivation.warnings.length > 0 && (
            <ul className="mt-2 list-inside list-disc text-xs text-amber-300">
              {derivation.warnings.map((w) => (
                <li key={w}>{w}</li>
              ))}
            </ul>
          )}

          {href && (
            <Link href={href} className="mt-3 inline-block text-cyan-300 underline">
              Create a new version from uploaded spectra ({Object.keys(derivation?.derived_fields ?? {}).join(", ")}) -&gt;
            </Link>
          )}
        </>
      )}
    </div>
  );
}

function Pair({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="text-xs text-slate-500">{label}</dt>
      <dd className="mt-1 font-mono text-cyan-300">{value}</dd>
    </div>
  );
}

```

### File: `frontend/src/components/materials/spectrum-band-panel.tsx`
```tsx
"use client";

import Link from "next/link";
import { useState } from "react";

import { getSpectrumBandSummary, getVersionSpectralDerivation } from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { broadbandEmissivity } from "@/lib/planck";
import { buildNewVersionHrefFromDerivation } from "@/lib/simulation-comparison";
import type { SpectralOpticalDerivation, SpectrumBandSummary } from "@/types/material";

const MINIMUM_COVERAGE = 0.95;

export function SpectrumBandPanel({
  materialId,
  versionId,
  versionNumber,
  spectrumType = "mir_emissivity",
}: {
  materialId: string;
  versionId: string;
  versionNumber: number;
  spectrumType?: "mir_emissivity" | "mir_transmittance";
}) {
  const [summary, setSummary] = useState<SpectrumBandSummary | null>(null);
  const [derivation, setDerivation] = useState<SpectralOpticalDerivation | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function load() {
    setLoading(true);
    setError("");
    try {
      const [band, combined] = await Promise.all([
        getSpectrumBandSummary(versionId, spectrumType),
        getVersionSpectralDerivation(versionId),
      ]);
      setSummary(band);
      setDerivation(combined);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to summarise spectrum");
    } finally {
      setLoading(false);
    }
  }

  const windowValue = summary?.window_average ?? null;
  const outside = summary?.outside_window_average ?? null;
  const broadband =
    spectrumType === "mir_emissivity" && windowValue !== null && outside !== null
      ? broadbandEmissivity(windowValue, outside)
      : summary?.broadband_average ?? null;

  const combinedHref = derivation ? buildNewVersionHrefFromDerivation(materialId, derivation) : null;
  const fallbackUsable =
    spectrumType === "mir_emissivity" &&
    summary !== null &&
    windowValue !== null &&
    broadband !== null &&
    summary.window_coverage >= MINIMUM_COVERAGE;
  const fallbackHref =
    fallbackUsable && broadband !== null && windowValue !== null
      ? `/materials/${materialId}/versions/new?ir_window=${windowValue.toFixed(4)}` +
        `&ir_broadband=${broadband.toFixed(4)}&from_version=${versionNumber}&t=${summary!.temperature_k}`
      : null;
  const href = combinedHref ?? fallbackHref;

  return (
    <div className="mt-3 rounded-lg border border-slate-800 bg-slate-950 p-4 text-sm">
      <button
        type="button"
        onClick={() => void load()}
        disabled={loading}
        className="rounded-lg border border-cyan-800 px-3 py-1.5 text-cyan-300 disabled:opacity-50"
      >
        {loading
          ? "Integrating..."
          : spectrumType === "mir_emissivity"
            ? "Derive band emissivities (Planck-weighted)"
            : "Derive IR transmittance (Planck-weighted)"}
      </button>

      {error && <p className="mt-2 text-red-300">{error}</p>}

      {summary && (
        <>
          <dl className="mt-3 grid gap-3 sm:grid-cols-4">
            <Pair
              label={`Window (${summary.window_lower_um}-${summary.window_upper_um} um)`}
              value={formatNumber(windowValue, 3)}
            />
            <Pair label="Outside window (measured)" value={formatNumber(outside, 3)} />
            <Pair
              label={`Broadband (${summary.temperature_k} K)`}
              value={formatNumber(broadband, 3)}
            />
            <Pair
              label="Window / total coverage"
              value={`${(summary.window_coverage * 100).toFixed(1)} % / ${(summary.broadband_coverage * 100).toFixed(1)} %`}
            />
          </dl>
          {summary.window_coverage < MINIMUM_COVERAGE && (
            <p className="mt-2 text-amber-300">
              The spectrum covers less than {MINIMUM_COVERAGE * 100} % of the window&apos;s blackbody
              emission; values are not used.
            </p>
          )}
          {summary.broadband_coverage < MINIMUM_COVERAGE && (
            <p className="mt-2 text-xs text-slate-500">
              Broadband average assumes the measured out-of-window average also holds outside{" "}
              {summary.measured_lower_um}-{summary.measured_upper_um} um.
            </p>
          )}
          {href && (
            <Link href={href} className="mt-3 inline-block text-cyan-300 underline">
              Create a new version with derived spectral values -&gt;
            </Link>
          )}
        </>
      )}
    </div>
  );
}

function Pair({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="text-xs text-slate-500">{label}</dt>
      <dd className="mt-1 font-mono text-cyan-300">{value}</dd>
    </div>
  );
}

```

### File: `frontend/src/components/simulation/activity-schedule-editor.tsx`
```tsx
"use client";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { TextField } from "@/components/forms/text-field";
import { ACTIVITY_PRESETS, type ActivityPresetName } from "@/lib/activity-presets";
import {
  PHASE_EXPOSURE_LABELS,
  PHASE_EXPOSURES,
  SCHEDULE_TEMPLATES,
  type ScheduleTemplateName,
  scheduleTotalMinutes,
  validateScheduleDuration,
} from "@/lib/activity-schedule";
import type { ActivityPhase, BodyPosition, PersonInput, PhaseExposure } from "@/types/simulation";

type Props = {
  person: PersonInput;
  disabled?: boolean;
  durationMinutes?: number;
  onChange: (person: PersonInput) => void;
  onDurationChange?: (minutes: number) => void;
};

function matchPhaseActivity(phase: ActivityPhase): ActivityPresetName | "custom" {
  for (const name of Object.keys(ACTIVITY_PRESETS) as ActivityPresetName[]) {
    const p = ACTIVITY_PRESETS[name];
    if (
      p.met === phase.met &&
      p.walking_speed_m_s === (phase.walking_speed_m_s ?? 0) &&
      p.position === (phase.position ?? "standing")
    ) {
      return name;
    }
  }
  return "custom";
}

export function ActivityScheduleEditor({
  person,
  disabled = false,
  durationMinutes,
  onChange,
  onDurationChange,
}: Props) {
  const phases = person.activity_schedule ?? null;
  const enabled = phases !== null && phases.length > 0;
  const totalMinutes = scheduleTotalMinutes(phases);
  const validationError = validateScheduleDuration(phases, durationMinutes);

  function setSchedule(next: ActivityPhase[] | null, syncDuration = false) {
    const cleaned = next && next.length > 0 ? next : undefined;
    const nextPerson: PersonInput = { ...person };
    if (cleaned) {
      nextPerson.activity_schedule = cleaned;
    } else {
      delete nextPerson.activity_schedule;
    }
    onChange(nextPerson);
    if (syncDuration && cleaned && onDurationChange) {
      onDurationChange(scheduleTotalMinutes(cleaned));
    }
  }

  function applyTemplate(templateKey: ScheduleTemplateName) {
    const tpl = SCHEDULE_TEMPLATES[templateKey];
    const cloned = tpl.phases.map((p) => ({ ...p }));
    setSchedule(cloned, true);
  }

  function toggleEnabled() {
    if (enabled) {
      setSchedule(null);
      return;
    }
    const targetDuration = durationMinutes && durationMinutes >= 2 ? durationMinutes : 120;
    if (targetDuration === 120) {
      applyTemplate("commute_120");
      return;
    }
    const firstHalf = Math.max(1, Math.floor(targetDuration / 2));
    const secondHalf = Math.max(1, targetDuration - firstHalf);
    setSchedule(
      [
        {
          label: "Outdoor walk",
          duration_minutes: firstHalf,
          met: person.met,
          walking_speed_m_s: person.walking_speed_m_s ?? 0,
          position: person.position,
          exposure: "sun",
          indoor_air_temperature_c: 26,
          indoor_relative_humidity_percent: 50,
        },
        {
          label: "Shaded / recovery",
          duration_minutes: secondHalf,
          met: 1.4,
          walking_speed_m_s: 0,
          position: "standing",
          exposure: "shade",
          indoor_air_temperature_c: 26,
          indoor_relative_humidity_percent: 50,
        },
      ],
      true,
    );
  }

  function updatePhase(index: number, patch: Partial<ActivityPhase>) {
    if (!phases) return;
    const next = phases.map((item, idx) => (idx === index ? { ...item, ...patch } : item));
    setSchedule(next, false);
  }

  function addPhase() {
    if (!phases || phases.length >= 12) return;
    const next: ActivityPhase[] = [
      ...phases,
      {
        label: `Phase ${phases.length + 1}`,
        duration_minutes: 15,
        met: 1.4,
        walking_speed_m_s: 0,
        position: "standing",
        exposure: "shade",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
    ];
    setSchedule(next, true);
  }

  function removePhase(index: number) {
    if (!phases) return;
    if (phases.length <= 1) {
      setSchedule(null);
      return;
    }
    const next = phases.filter((_, idx) => idx !== index);
    setSchedule(next, true);
  }

  return (
    <div className="mt-5 rounded-xl border border-slate-800 bg-slate-950/60 p-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <label className="inline-flex cursor-pointer items-center gap-2.5 text-sm font-medium text-slate-200">
            <input
              type="checkbox"
              checked={enabled}
              disabled={disabled}
              onChange={toggleEnabled}
              className="h-4 w-4 rounded border-slate-600 bg-slate-900 text-cyan-400 focus:ring-cyan-400"
            />
            <span>Piecewise Activity &amp; Micro-Environment Schedule (optional, Stage 32)</span>
          </label>
          <p className="mt-1 text-xs text-slate-400">
            Chain outdoor sun, shaded street/rest, and air-conditioned indoor phases within one simulation.
            Leave unchecked for constant metabolic activity.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2 text-xs">
          {(Object.keys(SCHEDULE_TEMPLATES) as ScheduleTemplateName[]).map((key) => (
            <button
              key={key}
              type="button"
              disabled={disabled}
              onClick={() => applyTemplate(key)}
              className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-slate-200 transition hover:border-cyan-400 hover:text-cyan-200 disabled:opacity-50"
            >
              Load {SCHEDULE_TEMPLATES[key].label}
            </button>
          ))}
        </div>
      </div>

      {enabled && phases && (
        <div className="mt-4 space-y-3">
          <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
            <span className="text-slate-300">
              Phases: <strong>{phases.length}</strong> / 12 · Total schedule duration:{" "}
              <strong className={validationError ? "text-amber-300" : "text-cyan-300"}>
                {totalMinutes} min
              </strong>
              {durationMinutes !== undefined ? ` (target duration: ${durationMinutes} min)` : ""}
            </span>

            <div className="flex items-center gap-2">
              {onDurationChange && durationMinutes !== undefined && totalMinutes !== durationMinutes && (
                <button
                  type="button"
                  disabled={disabled}
                  onClick={() => onDurationChange(totalMinutes)}
                  className="rounded-md border border-amber-500/60 bg-amber-950/60 px-2.5 py-1 text-amber-200 hover:bg-amber-900/60"
                >
                  Sync simulation duration to {totalMinutes} min
                </button>
              )}
              <button
                type="button"
                disabled={disabled || phases.length >= 12}
                onClick={addPhase}
                className="rounded-md border border-cyan-500/50 bg-cyan-950/40 px-2.5 py-1 text-cyan-200 hover:bg-cyan-900/50 disabled:opacity-40"
              >
                + Add Phase
              </button>
            </div>
          </div>

          {validationError && (
            <p className="rounded-lg border border-amber-800 bg-amber-950/60 px-3 py-2 text-xs text-amber-200">
              {validationError}
            </p>
          )}

          <div className="space-y-3">
            {phases.map((phase, idx) => {
              const exposure = phase.exposure ?? "sun";
              return (
                <div
                  key={idx}
                  className="rounded-lg border border-slate-800 bg-slate-900/90 p-3"
                >
                  <div className="mb-2 flex items-center justify-between text-xs text-slate-400">
                    <span className="font-semibold text-slate-200">Phase {idx + 1}</span>
                    <button
                      type="button"
                      disabled={disabled}
                      onClick={() => removePhase(idx)}
                      className="text-red-300 hover:text-red-200 disabled:opacity-40"
                    >
                      Remove
                    </button>
                  </div>

                  <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-6">
                    <TextField
                      label="Phase Label"
                      value={phase.label ?? ""}
                      disabled={disabled}
                      onChange={(value) => updatePhase(idx, { label: value })}
                    />

                    <NumberField
                      label="Duration"
                      suffix="min"
                      value={phase.duration_minutes}
                      min={1}
                      max={1440}
                      step={1}
                      disabled={disabled}
                      onChange={(value) =>
                        updatePhase(idx, { duration_minutes: Math.max(1, Math.round(value)) })
                      }
                    />

                    <SelectField<ActivityPresetName | "custom">
                      label="Activity Preset"
                      value={matchPhaseActivity(phase)}
                      disabled={disabled}
                      options={[
                        ...(Object.keys(ACTIVITY_PRESETS) as ActivityPresetName[]).map((name) => ({
                          value: name,
                          label: ACTIVITY_PRESETS[name].label,
                        })),
                        { value: "custom" as const, label: "Custom" },
                      ]}
                      onChange={(name) => {
                        if (name === "custom") return;
                        const preset = ACTIVITY_PRESETS[name];
                        updatePhase(idx, {
                          met: preset.met,
                          walking_speed_m_s: preset.walking_speed_m_s,
                          position: preset.position,
                        });
                      }}
                    />

                    <NumberField
                      label="Metabolic Rate"
                      suffix="MET"
                      value={phase.met}
                      min={0.7}
                      max={10}
                      step={0.1}
                      disabled={disabled}
                      onChange={(value) => updatePhase(idx, { met: value })}
                    />

                    <NumberField
                      label="Walking Speed"
                      suffix="m/s"
                      value={phase.walking_speed_m_s ?? 0}
                      min={0}
                      max={2.5}
                      step={0.05}
                      disabled={disabled}
                      onChange={(value) => updatePhase(idx, { walking_speed_m_s: value })}
                    />

                    <SelectField<PhaseExposure>
                      label="Exposure"
                      value={exposure}
                      disabled={disabled}
                      options={PHASE_EXPOSURES.map((e) => ({
                        value: e,
                        label: PHASE_EXPOSURE_LABELS[e],
                      }))}
                      onChange={(value) => updatePhase(idx, { exposure: value })}
                    />
                  </div>

                  <div className="mt-3 grid gap-3 sm:grid-cols-3">
                    <SelectField<BodyPosition>
                      label="Posture"
                      value={phase.position ?? "standing"}
                      disabled={disabled}
                      options={[
                        { value: "standing", label: "Standing" },
                        { value: "sitting", label: "Sitting" },
                      ]}
                      onChange={(value) => updatePhase(idx, { position: value })}
                    />

                    {exposure === "indoor" && (
                      <>
                        <NumberField
                          label="Indoor Air / MRT Temp"
                          suffix="°C"
                          value={phase.indoor_air_temperature_c ?? 26}
                          min={10}
                          max={40}
                          step={0.5}
                          disabled={disabled}
                          onChange={(value) =>
                            updatePhase(idx, { indoor_air_temperature_c: value })
                          }
                        />
                        <NumberField
                          label="Indoor Relative Humidity"
                          suffix="%"
                          value={phase.indoor_relative_humidity_percent ?? 50}
                          min={5}
                          max={95}
                          step={1}
                          disabled={disabled}
                          onChange={(value) =>
                            updatePhase(idx, { indoor_relative_humidity_percent: value })
                          }
                        />
                      </>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}

```

### File: `frontend/src/components/simulation/environment-assumptions-fields.tsx`
```tsx
"use client";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import type {
  EnvironmentAssumptions,
  GroundModel,
  SkyTemperatureMethod,
} from "@/types/simulation";
import type { WeatherSourceId } from "@/types/weather";
import {
  ENVIRONMENT_PRESETS,
  type EnvironmentPresetName,
  applyPreset,
  matchPreset,
  withClothingPumping,
  withElevationPressure,
  withGroundModel,
  withSolarAltitude,
  withUrbanCanyonAspectRatio,
  withWeatherGapFillHours,
} from "@/lib/environment-assumptions";
import {
  WEATHER_SOURCE_IDS,
  WEATHER_SOURCE_LABELS,
  effectiveWeatherSource,
  withWeatherSource,
} from "@/lib/weather-sources";

type Props = {
  value: EnvironmentAssumptions;
  disabled?: boolean;
  onChange: (value: EnvironmentAssumptions) => void;
};

/** Rules that turn reanalysis variables into model boundary conditions (Stage 2, 5, 11, 22, 25, 26). */
export function EnvironmentAssumptionsFields({ value, disabled = false, onChange }: Props) {
  function update<K extends keyof EnvironmentAssumptions>(key: K, next: EnvironmentAssumptions[K]) {
    onChange({ ...value, [key]: next });
  }

  const mrt = value.mean_radiant_temperature_method;
  const sky = value.sky_temperature_method;
  const weatherSource = effectiveWeatherSource(value);
  const elevationPressure = Boolean(value.account_for_elevation_pressure);
  const solarAltitude = Boolean(value.account_for_solar_altitude);
  const clothingPumping = Boolean(value.account_for_clothing_pumping);

  function handleSkyMethodChange(nextSky: SkyTemperatureMethod) {
    const updated: EnvironmentAssumptions = { ...value, sky_temperature_method: nextSky };
    if (nextSky === "reanalysis_longwave" && weatherSource !== "nasa_power") {
      onChange(withWeatherSource(updated, "nasa_power"));
      return;
    }
    onChange(updated);
  }

  return (
    <details className="rounded-xl border border-slate-800 bg-slate-950/50 p-5">
      <summary className="cursor-pointer text-lg font-semibold">Environment assumptions</summary>

      <p className="mt-2 text-sm text-slate-400">
        Which reanalysis supplies the weather, and how its variables become the longwave
        temperatures of the sky and of the non-sky surroundings, and body-height wind. The default
        is ERA5 with the open-ground physical environment (ADR 0009); choose the legacy preset only
        to reproduce results stored before Stage 12.
      </p>

      {weatherSource === "nasa_power" && (
        <p className="mt-2 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-300">
          NASA POWER has no 0-7 cm soil layer; the ground balance uses the POWER earth skin
          temperature (TS) as a proxy, while CERES provides direct all-sky downwelling longwave
          (ALLSKY_SFC_LW_DWN). Surrogate models trained on ERA5 do not apply to NASA POWER requests.
        </p>
      )}

      {sky === "reanalysis_longwave" && weatherSource !== "nasa_power" && (
        <p className="mt-2 rounded-lg border border-red-800 bg-red-950/50 p-3 text-sm text-red-200">
          Reanalysis downwelling longwave (T_sky = (L_down / sigma)^0.25) requires a weather source
          that supplies all-sky downwelling longwave irradiance (select NASA POWER).
        </p>
      )}

      {mrt === "air_plus_solar_linear" && (
        <p className="mt-2 text-sm text-amber-300">
          The legacy surroundings rule adds a GHI term although body shortwave is computed
          explicitly, so the sun is counted twice (ADR 0008). Prefer the ground energy balance
          for infrared material studies.
        </p>
      )}

      <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
        <SelectField<WeatherSourceId>
          label="Weather data source"
          value={weatherSource}
          disabled={disabled}
          options={WEATHER_SOURCE_IDS.map((id) => ({ value: id, label: WEATHER_SOURCE_LABELS[id] }))}
          hint="Hourly reanalysis behind the run; recorded in the weather provenance."
          onChange={(next) => onChange(withWeatherSource(value, next))}
        />
        <SelectField<EnvironmentPresetName | "custom">
          label="Preset"
          value={matchPreset(value)}
          disabled={disabled}
          options={[
            ...(Object.keys(ENVIRONMENT_PRESETS) as EnvironmentPresetName[]).map((name) => ({
              value: name,
              label: ENVIRONMENT_PRESETS[name].label,
            })),
            { value: "custom" as const, label: "Custom (edited below)" },
          ]}
          onChange={(name) => {
            if (name !== "custom") onChange(applyPreset(name, value));
          }}
        />
        <SelectField
          label="Non-sky surroundings temperature"
          value={mrt}
          disabled={disabled}
          options={[
            { value: "air_plus_solar_linear", label: "Air + linear solar gain (legacy)" },
            { value: "equal_to_air", label: "Equal to air (shaded)" },
            { value: "ground_energy_balance", label: "Ground surface energy balance" },
          ]}
          onChange={(v) => update("mean_radiant_temperature_method", v)}
        />

        {mrt === "air_plus_solar_linear" && (
          <>
            <NumberField label="Solar MRT gain" suffix="K/(W/m²)" value={value.solar_mrt_gain_k_per_w_m2}
              min={0} max={0.05} step={0.001} disabled={disabled}
              onChange={(v) => update("solar_mrt_gain_k_per_w_m2", v)} />
            <NumberField label="Solar MRT cap" suffix="K" value={value.solar_mrt_gain_cap_k}
              min={0} max={40} step={0.5} disabled={disabled}
              onChange={(v) => update("solar_mrt_gain_cap_k", v)} />
          </>
        )}

        {mrt === "ground_energy_balance" && (
          <>
            <SelectField<GroundModel>
              label="Ground thermal model (Stage 34)"
              value={value.ground_model ?? "steady"}
              disabled={disabled}
              options={[
                { value: "steady", label: "Steady surface flux balance (default)" },
                {
                  value: "force_restore",
                  label: "Deardorff force-restore diurnal thermal inertia",
                },
              ]}
              hint="Force-restore pre-integrates a 24 h pavement/soil thermal-inertia slab (afternoon peak lag)."
              onChange={(m) => onChange(withGroundModel(value, m))}
            />
            <NumberField label="Ground emissivity" value={value.ground_emissivity}
              min={0.8} max={1} step={0.01} disabled={disabled}
              onChange={(v) => update("ground_emissivity", v)} />
            <NumberField label="Surface–soil conductance" suffix="W/(m²·K)"
              value={value.ground_soil_conductance_w_m2k} min={2} max={200} step={1} disabled={disabled}
              hint={
                weatherSource === "nasa_power"
                  ? "Couples the surface to the POWER earth skin temperature (TS proxy). Assumed, not measured."
                  : "Couples the surface to ERA5 0–7 cm soil temperature. Assumed, not measured."
              }
              onChange={(v) => update("ground_soil_conductance_w_m2k", v)} />
          </>
        )}

        <SelectField<SkyTemperatureMethod>
          label="Sky temperature"
          value={sky}
          disabled={disabled}
          options={[
            { value: "humidity_offset", label: "Humidity-dependent offset" },
            { value: "fixed_offset", label: "Fixed offset" },
            { value: "swinbank", label: "Swinbank clear sky" },
            { value: "brutsaert_cloud", label: "Brutsaert + reanalysis cloud cover" },
            { value: "reanalysis_longwave", label: "Reanalysis downwelling longwave (CERES)" },
          ]}
          onChange={handleSkyMethodChange}
        />

        {sky === "humidity_offset" && (
          <>
            <NumberField label="Sky offset at 100 % RH" suffix="K" value={value.sky_offset_base_k}
              min={0} max={40} step={0.5} disabled={disabled}
              onChange={(v) => update("sky_offset_base_k", v)} />
            <NumberField label="Extra offset at 0 % RH" suffix="K" value={value.sky_offset_humidity_range_k}
              min={0} max={40} step={0.5} disabled={disabled}
              onChange={(v) => update("sky_offset_humidity_range_k", v)} />
          </>
        )}

        {sky === "fixed_offset" && (
          <NumberField label="Fixed sky offset" suffix="K" value={value.fixed_sky_offset_k}
            min={0} max={50} step={0.5} disabled={disabled}
            onChange={(v) => update("fixed_sky_offset_k", v)} />
        )}

        <NumberField label="Sky view factor" value={value.sky_view_factor}
          min={0} max={1} step={0.05} disabled={disabled}
          onChange={(v) => update("sky_view_factor", v)} />

        <NumberField label="Ground albedo" value={value.ground_albedo}
          min={0} max={1} step={0.05} disabled={disabled}
          hint="Reflected shortwave on the body and, with the ground balance, absorbed shortwave of the ground."
          onChange={(v) => update("ground_albedo", v)} />

        <SelectField
          label="Hourly irradiance convention"
          value={value.radiation_time_convention}
          disabled={disabled}
          options={[
            { value: "preceding_hour_mean_step", label: "Preceding-hour mean (energy-conserving)" },
            { value: "instantaneous_linear", label: "Instantaneous, linear (legacy approximation)" },
          ]}
          hint="Every source is re-stamped so each hourly value is the mean over the preceding hour."
          onChange={(v) => update("radiation_time_convention", v)}
        />

        <NumberField label="Wind scaling (10 m → body)" value={value.wind_speed_scaling_factor}
          min={0.05} max={1.5} step={0.01} disabled={disabled}
          hint="0.67 ≈ logarithmic profile to 1.1 m over open terrain."
          onChange={(v) => update("wind_speed_scaling_factor", v)} />

        <NumberField label="Zone view separation" value={value.zone_view_separation}
          min={0} max={1} step={0.05} disabled={disabled}
          hint="Two-zone garments only: 0 = zones see the same field, 1 = sky zone sees only sky."
          onChange={(v) => update("zone_view_separation", v)} />

        <OptionalNumberField
          label="Urban canyon H/W aspect ratio (Stage 34)"
          value={value.urban_canyon_aspect_ratio ?? null}
          placeholder="Open site (none)"
          min={0.2}
          max={3.0}
          step={0.1}
          disabled={disabled}
          hint="Oke (1987) street canyon (0.2–3.0): scales sky view by √(1+(H/W)²)-(H/W) and shades direct beam."
          onChange={(r) => onChange(withUrbanCanyonAspectRatio(value, r))}
        />
        <NumberField
          label="Short-gap weather fill (Stage 36)"
          suffix="hours"
          value={value.weather_gap_fill_hours ?? 0}
          min={0}
          max={3}
          step={1}
          disabled={disabled}
          hint="0 = strict gap rejection (default). 1–3 linearly interpolates short missing hourly steps with audit note."
          onChange={(hrs) => onChange(withWeatherGapFillHours(value, hrs))}
        />
      </div>

      <div className="mt-5 space-y-3 rounded-xl border border-slate-800 bg-slate-900/60 p-4">
        <label className="flex items-start gap-3 text-sm">
          <input
            type="checkbox"
            checked={elevationPressure}
            disabled={disabled}
            onChange={(e) => onChange(withElevationPressure(value, e.target.checked))}
            className="mt-1 h-4 w-4 accent-cyan-400"
          />
          <span>
            <span className="font-medium text-slate-200">
              Account for elevation barometric pressure (ISA hypobaric correction, ADR 0025)
            </span>
            <span className="mt-1 block text-xs text-slate-400">
              Derives atmospheric pressure P(z) from site elevation (e.g. Lhasa 3650 m -&gt; 64.5 kPa),
              scaling convective heat transfer by (P/P0)^0.55 and evaporative mass transfer via
              LR(P) = LR0 * (P0/P) (Nishi &amp; Gagge 1977). Leave unchecked when matching sea-level-trained
              surrogate contexts.
            </span>
          </span>
        </label>

        <label className="flex items-start gap-3 border-t border-slate-800 pt-3 text-sm">
          <input
            type="checkbox"
            checked={solarAltitude}
            disabled={disabled}
            onChange={(e) => onChange(withSolarAltitude(value, e.target.checked))}
            className="mt-1 h-4 w-4 accent-cyan-400"
          />
          <span>
            <span className="font-medium text-slate-200">
              Account for solar altitude angle in projected body area f_p(beta) (ASHRAE 55 Table C-1, ADR 0028)
            </span>
            <span className="mt-1 block text-xs text-slate-400">
              Replaces constant f_p with dynamic Spencer (1971) solar altitude interpolation for standing/seated
              posture (e.g. standing f_p drops from 0.317 at low sun to 0.082 near overhead zenith).
            </span>
          </span>
        </label>

        <label className="flex items-start gap-3 border-t border-slate-800 pt-3 text-sm">
          <input
            type="checkbox"
            checked={clothingPumping}
            disabled={disabled}
            onChange={(e) => onChange(withClothingPumping(value, e.target.checked))}
            className="mt-1 h-4 w-4 accent-cyan-400"
          />
          <span>
            <span className="font-medium text-slate-200">
              Account for dynamic clothing pumping with walking and wind (ISO 9920:2007, ADR 0028)
            </span>
            <span className="mt-1 block text-xs text-slate-400">
              Applies ISO 9920 dynamic dry insulation and evaporative resistance reduction factors driven by
              walking speed and body-height wind ventilation through the garment microclimate.
            </span>
          </span>
        </label>
      </div>
    </details>
  );
}

```

### File: `frontend/src/components/simulation/environment-input-fields.tsx`
```tsx
"use client";

import {
  NumberField,
  OptionalNumberField,
} from "@/components/forms/number-field";
import type { EnvironmentInput } from "@/types/simulation";

type EnvironmentInputFieldsProps = {
  environment: EnvironmentInput;
  disabled?: boolean;
  onChange: (environment: EnvironmentInput) => void;
};

export function EnvironmentInputFields({
  environment,
  disabled = false,
  onChange,
}: EnvironmentInputFieldsProps) {
  function update<K extends keyof EnvironmentInput>(
    key: K,
    value: EnvironmentInput[K],
  ) {
    onChange({ ...environment, [key]: value });
  }

  return (
    <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
      <NumberField
        label="Air Temperature"
        suffix="°C"
        value={environment.air_temperature_c}
        min={-50}
        max={70}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("air_temperature_c", value)}
      />

      <NumberField
        label="Mean Radiant Temperature"
        suffix="°C"
        value={environment.mean_radiant_temperature_c}
        min={-50}
        max={150}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("mean_radiant_temperature_c", value)}
      />

      <OptionalNumberField
        label="Sky Temperature"
        suffix="°C"
        value={environment.sky_temperature_c}
        placeholder="Derived by backend"
        min={-100}
        max={70}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("sky_temperature_c", value)}
      />

      <NumberField
        label="Relative Humidity"
        suffix="%"
        value={environment.relative_humidity_percent}
        min={0}
        max={100}
        step={1}
        disabled={disabled}
        onChange={(value) => update("relative_humidity_percent", value)}
      />

      <NumberField
        label="Wind Speed"
        suffix="m/s"
        value={environment.wind_speed_m_s}
        min={0}
        max={30}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("wind_speed_m_s", value)}
      />

      <NumberField
        label="Global Horizontal Irradiance"
        suffix="W/m²"
        value={environment.solar_radiation_w_m2}
        min={0}
        max={1500}
        step={10}
        disabled={disabled}
        onChange={(value) => update("solar_radiation_w_m2", value)}
      />

      <OptionalNumberField
        label="Direct Normal Irradiance"
        suffix="W/m²"
        value={environment.direct_normal_irradiance_w_m2}
        placeholder="Not split"
        min={0} max={1500} step={10}
        disabled={disabled}
        hint="Supply DNI and DHI together; leave both empty to treat GHI as beam."
        onChange={(value) => update("direct_normal_irradiance_w_m2", value)}
      />

      <OptionalNumberField
        label="Diffuse Horizontal Irradiance"
        suffix="W/m²"
        value={environment.diffuse_horizontal_irradiance_w_m2}
        placeholder="Not split"
        min={0} max={1500} step={10}
        disabled={disabled}
        onChange={(value) => update("diffuse_horizontal_irradiance_w_m2", value)}
      />

      <NumberField
        label="Ground Albedo"
        value={environment.ground_albedo}
        min={0} max={1} step={0.05}
        disabled={disabled}
        onChange={(value) => update("ground_albedo", value)}
      />

      <NumberField
        label="Sky View Factor"
        value={environment.sky_view_factor}
        min={0}
        max={1}
        step={0.05}
        disabled={disabled}
        onChange={(value) => update("sky_view_factor", value)}
      />

      <NumberField
        label="Zone View Separation"
        value={environment.zone_view_separation ?? 0.5}
        min={0} max={1} step={0.05}
        disabled={disabled}
        hint="Used only when the garment has a ground-facing emissivity (ADR 0010)."
        onChange={(value) => update("zone_view_separation", value)}
      />

      <OptionalNumberField
        label="Atmospheric Pressure"
        suffix="Pa"
        value={environment.atmospheric_pressure_pa ?? null}
        placeholder="101325 (sea level)"
        min={30000}
        max={110000}
        step={100}
        disabled={disabled}
        hint="Optional hypobaric setting (e.g. 64482 Pa for Lhasa 3650 m, ADR 0025)."
        onChange={(value) => update("atmospheric_pressure_pa", value)}
      />

      <OptionalNumberField
        label="Solar Altitude Angle"
        suffix="°"
        value={environment.solar_altitude_deg ?? null}
        placeholder="Fixed f_p (zenith-independent)"
        min={0}
        max={90}
        step={1}
        disabled={disabled}
        hint="Optional ASHRAE 55 Table C-1 posture-projected area f_p(γ) (ADR 0028)."
        onChange={(value) => update("solar_altitude_deg", value)}
      />

      <label className="flex items-start gap-3 rounded-xl border border-slate-800 bg-slate-950/60 p-3.5 md:col-span-2 lg:col-span-3">
        <input
          type="checkbox"
          checked={Boolean(environment.account_for_clothing_pumping)}
          disabled={disabled}
          onChange={(e) => update("account_for_clothing_pumping", e.target.checked)}
          className="mt-0.5 h-4 w-4 accent-cyan-400"
        />
        <span className="text-xs leading-5 text-slate-300">
          <strong className="block text-sm font-medium text-white">
            Account for Dynamic Clothing Pumping (ISO 9920)
          </strong>
          Adjusts intrinsic thermal and evaporative clothing resistances (R_cl, R_ecl) for walking speed and relative air motion (opt-in, ADR 0028).
        </span>
      </label>
    </div>
  );
}
```

### File: `frontend/src/components/simulation/experimental-overlay-panel.tsx`
```tsx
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

```

### File: `frontend/src/components/simulation/material-input-fields.tsx`
```tsx
"use client";

import { useEffect, useState } from "react";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { MaterialVersionPicker } from "@/components/simulation/material-version-picker";
import { getMaterialPresets } from "@/lib/api-client";
import { EMISSIVITY_REFERENCE_K, checkSpectralEmissivity } from "@/lib/planck";
import { materialPresetToInput } from "@/lib/simulation-comparison";
import type { MaterialPresetItem } from "@/types/material";
import type { MaterialInput, ParameterSource } from "@/types/simulation";

type PhysicalKey = Exclude<
  keyof MaterialInput,
  | "name"
  | "material_version_id"
  | "parameter_sources"
  | "source_type"
  | "source_reference"
  | "absorbed_solar_to_body_fraction"
  | "clothing_heat_capacity_j_m2k"
  | "ultraviolet_transmittance"
>;

type MaterialInputFieldsProps = {
  material: MaterialInput;
  showName?: boolean;
  enableLibrary?: boolean;
  disabled?: boolean;
  onChange: (material: MaterialInput) => void;
};

export function MaterialInputFields({
  material,
  showName = false,
  enableLibrary = false,
  disabled = false,
  onChange,
}: MaterialInputFieldsProps) {
  const linked = Boolean(material.material_version_id);
  const [presets, setPresets] = useState<MaterialPresetItem[]>([]);
  const [fabricGsm, setFabricGsm] = useState<number>(180);
  const [fabricCp, setFabricCp] = useState<number>(1300);

  useEffect(() => {
    if (!enableLibrary) return;
    let disposed = false;
    getMaterialPresets()
      .then((items) => {
        if (!disposed) setPresets(items);
      })
      .catch(() => {
        // Optional convenience list; form stays usable offline.
      });
    return () => {
      disposed = true;
    };
  }, [enableLibrary]);

  function updatePhysical<K extends PhysicalKey>(key: K, value: MaterialInput[K]) {
    const next: MaterialInput = { ...material, [key]: value };
    if (linked) {
      next.material_version_id = null;
      next.parameter_sources = null;
      next.source_type = null;
      next.source_reference = null;
    }
    onChange(next);
  }

  function updateOptionalExtension(
    key: "clothing_heat_capacity_j_m2k" | "ultraviolet_transmittance",
    value: number | null,
  ) {
    const next: MaterialInput = { ...material };
    if (value === null || value === undefined) {
      delete next[key];
    } else {
      next[key] = value;
    }
    onChange(next);
  }

  function deriveClothingHeatCapacity() {
    const fCl =
      material.clothing_area_factor ??
      1 + 0.15 * material.clothing_insulation_clo;
    const cCl = Number(((fabricGsm / 1000) * fabricCp * fCl).toFixed(2));
    updateOptionalExtension("clothing_heat_capacity_j_m2k", cCl);
  }

  function applyPreset(slug: string) {
    const chosen = presets.find((p) => p.slug === slug);
    if (!chosen) return;
    onChange(materialPresetToInput(chosen));
  }

  const windowValue = material.infrared_emissivity_window ?? null;
  const spectral =
    windowValue === null
      ? null
      : checkSpectralEmissivity(
          material.infrared_emissivity,
          windowValue,
          material.infrared_transmittance ?? 0,
        );

  return (
    <div className="space-y-5">
      {enableLibrary && (
        <div className="space-y-3">
          <MaterialVersionPicker material={material} disabled={disabled} onChange={onChange} />
          {presets.length > 0 && (
            <label className="block">
              <span className="mb-1.5 block text-xs font-medium text-slate-400">
                Or quick-load a peer-reviewed literature textile preset
              </span>
              <select
                defaultValue=""
                disabled={disabled}
                onChange={(e) => {
                  if (e.target.value) {
                    applyPreset(e.target.value);
                    e.target.value = "";
                  }
                }}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-xs text-slate-200 outline-none focus:border-cyan-500 disabled:opacity-50"
              >
                <option value="">Select literature preset (cotton, NanoPE, P(VdF-HFP), TiO2-PLA/PTFE...)</option>
                {presets.map((p) => (
                  <option key={p.slug} value={p.slug}>
                    [{p.category === "baseline" ? "Baseline" : "RC"}] {p.name} — ρ={p.initial_version.solar_reflectance}, ε={p.initial_version.infrared_emissivity}
                  </option>
                ))}
              </select>
            </label>
          )}
        </div>
      )}

      {linked && (
        <p className="text-xs text-slate-500">
          Values come from the linked library version. Editing any physical value removes the
          link so the result is not attributed to that version.
        </p>
      )}

      <div className="grid gap-5 sm:grid-cols-2">
        {showName && (
          <label className="block sm:col-span-2">
            <span className="mb-2 block text-sm text-slate-300">Material Name</span>
            <input
              type="text"
              value={material.name}
              maxLength={100}
              disabled={disabled}
              onChange={(event) => onChange({ ...material, name: event.target.value })}
              className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50"
            />
          </label>
        )}

        <NumberField
          label="Clothing Insulation"
          suffix="clo"
          value={material.clothing_insulation_clo}
          min={0}
          max={5}
          step={0.05}
          disabled={disabled}
          onChange={(value) => updatePhysical("clothing_insulation_clo", value)}
        />
        <OptionalNumberField
          label="Evaporative Resistance (Re,cl)"
          suffix="m²·Pa/W"
          value={material.evaporative_resistance_m2pa_w ?? null}
          placeholder="Derived from clo"
          min={0}
          max={1000}
          step={0.5}
          disabled={disabled}
          hint="Leave empty to derive R_cl / (LR · i_cl)."
          onChange={(value) => updatePhysical("evaporative_resistance_m2pa_w", value)}
        />
        <OptionalNumberField
          label="Clothing Area Factor (f_cl)"
          value={material.clothing_area_factor}
          placeholder="Derived from clo"
          min={1}
          max={2}
          step={0.01}
          disabled={disabled}
          hint="Leave empty to derive 1 + 0.15 · clo."
          onChange={(value) => updatePhysical("clothing_area_factor", value)}
        />
        <NumberField
          label="Solar Reflectance"
          value={material.solar_reflectance}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          onChange={(value) => updatePhysical("solar_reflectance", value)}
        />
        <NumberField
          label="Solar Transmittance"
          value={material.solar_transmittance}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          onChange={(value) => updatePhysical("solar_transmittance", value)}
        />
        <NumberField
          label="Infrared Emissivity (broadband ε)"
          value={material.infrared_emissivity}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          hint={`Planck-weighted at ${EMISSIVITY_REFERENCE_K} K.`}
          onChange={(value) => updatePhysical("infrared_emissivity", value)}
        />
        <OptionalNumberField
          label="IR Emissivity, 8–13 µm window (ε_W)"
          value={windowValue}
          placeholder="Gray emitter (= ε)"
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          hint="Leave empty for a gray textile. Set it for a selective emitter (ADR 0007)."
          onChange={(value) => updatePhysical("infrared_emissivity_window", value)}
        />
        <OptionalNumberField
          label="Ground-facing IR emissivity (ε_g)"
          value={material.infrared_emissivity_ground_facing ?? null}
          placeholder="Uniform garment"
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          hint="Gray emissivity of the zone facing the ground. Empty = same optics everywhere (ADR 0010)."
          onChange={(value) => updatePhysical("infrared_emissivity_ground_facing", value)}
        />
        <NumberField
          label="Infrared Transmittance"
          value={material.infrared_transmittance ?? 0}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          hint="Emissivity + transmittance must not exceed 1."
          onChange={(value) => updatePhysical("infrared_transmittance", value)}
        />
        <NumberField
          label="Projected Solar Area Factor"
          value={material.projected_solar_area_factor}
          min={0}
          max={1}
          step={0.01}
          disabled={disabled}
          onChange={(value) => updatePhysical("projected_solar_area_factor", value)}
        />
        <OptionalNumberField
          label="Clothing Heat Capacity (C_cl)"
          suffix="J/(m²·K)"
          value={material.clothing_heat_capacity_j_m2k ?? null}
          placeholder="Quasi-steady (0 / empty)"
          min={0}
          max={20000}
          step={10}
          disabled={disabled}
          hint="Optional 3rd ODE state for transient garment thermal inertia (Stage 36)."
          onChange={(value) => updateOptionalExtension("clothing_heat_capacity_j_m2k", value)}
        />
        <OptionalNumberField
          label="UV Transmittance (290–400 nm, τ_UV)"
          value={material.ultraviolet_transmittance ?? null}
          placeholder="Fallback to solar τ"
          min={0}
          max={1}
          step={0.005}
          disabled={disabled}
          hint="Used for UPF and skin SED UV exposure diagnostics (Stage 36)."
          onChange={(value) => updateOptionalExtension("ultraviolet_transmittance", value)}
        />
      </div>

      <div className="rounded-xl border border-slate-800 bg-slate-950/70 p-3 text-xs text-slate-400">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <span>
            Derive <span className="font-mono text-slate-300">C_cl = (gsm / 1000) · c_p · f_cl</span>{" "}
            from fabric areal density and specific heat:
          </span>
          <div className="flex flex-wrap items-center gap-2">
            <label className="inline-flex items-center gap-1">
              <span>gsm</span>
              <input
                type="number"
                min={20}
                max={1000}
                step={10}
                value={fabricGsm}
                disabled={disabled}
                onChange={(e) => setFabricGsm(Math.max(0, Number(e.target.value) || 0))}
                className="w-16 rounded border border-slate-700 bg-slate-900 px-1.5 py-0.5 font-mono text-slate-200"
              />
            </label>
            <label className="inline-flex items-center gap-1">
              <span>c_p [J/(kg·K)]</span>
              <input
                type="number"
                min={500}
                max={3000}
                step={50}
                value={fabricCp}
                disabled={disabled}
                onChange={(e) => setFabricCp(Math.max(0, Number(e.target.value) || 0))}
                className="w-20 rounded border border-slate-700 bg-slate-900 px-1.5 py-0.5 font-mono text-slate-200"
              />
            </label>
            <button
              type="button"
              disabled={disabled}
              onClick={deriveClothingHeatCapacity}
              className="rounded border border-cyan-800 px-2.5 py-1 font-medium text-cyan-300 hover:bg-cyan-950 disabled:opacity-50"
            >
              Apply C_cl
            </button>
          </div>
        </div>
      </div>

      {spectral && (
        <p
          role={spectral.error ? "alert" : undefined}
          className={`text-sm ${spectral.error ? "text-amber-300" : "text-slate-400"}`}
        >
          {spectral.error ?? `Derived out-of-window emissivity ε_N = ${spectral.outside.toFixed(3)}.`}
        </p>
      )}

      <ProvenanceBadges sources={material.parameter_sources} />
    </div>
  );
}

function ProvenanceBadges({
  sources,
}: {
  sources: Record<string, ParameterSource> | null | undefined;
}) {
  const entries = Object.entries(sources ?? {});
  if (entries.length === 0) return null;

  return (
    <div>
      <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">
        Parameter provenance
      </p>
      <ul className="mt-2 flex flex-wrap gap-2">
        {entries.map(([field, source]) => (
          <li
            key={field}
            title={source.reference ?? undefined}
            className="rounded-full border border-slate-700 bg-slate-950 px-2.5 py-1 text-xs text-slate-300"
          >
            <span className="font-mono">{field}</span>
            <span className="ml-1 text-cyan-300">{source.source_type}</span>
            {source.reference && (
              <span className="ml-1 text-slate-500">— {source.reference}</span>
            )}
          </li>
        ))}
      </ul>
    </div>
  );
}

```

### File: `frontend/src/components/simulation/material-version-picker.tsx`
```tsx
"use client";

import { useEffect, useState } from "react";

import {
  getMaterialSimulationInput,
  getMaterialVersions,
} from "@/lib/api-client";
import type { MaterialVersionListItem } from "@/types/material";
import type { MaterialInput } from "@/types/simulation";

type MaterialVersionPickerProps = {
  material: MaterialInput;
  disabled?: boolean;
  onChange: (material: MaterialInput) => void;
};

/**
 * Links a MaterialInput to an immutable material library version. Selecting a
 * version loads the backend's `simulation-input` projection, so the values
 * shown are exactly what the backend will verify against on submit.
 */
export function MaterialVersionPicker({
  material,
  disabled = false,
  onChange,
}: MaterialVersionPickerProps) {
  const [versions, setVersions] = useState<MaterialVersionListItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [applying, setApplying] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let ignore = false;

    getMaterialVersions()
      .then((response) => {
        if (!ignore) setVersions(response.items);
      })
      .catch((caughtError: unknown) => {
        if (!ignore) {
          setError(
            caughtError instanceof Error
              ? caughtError.message
              : "Failed to load material library",
          );
        }
      })
      .finally(() => {
        if (!ignore) setLoading(false);
      });

    return () => {
      ignore = true;
    };
  }, []);

  const linked = material.material_version_id
    ? versions.find((v) => v.id === material.material_version_id) ?? null
    : null;

  async function applyVersion(versionId: string) {
    if (!versionId) {
      unlink();
      return;
    }

    setApplying(true);
    setError("");

    try {
      const input = await getMaterialSimulationInput(versionId);
      onChange(input);
    } catch (caughtError) {
      setError(
        caughtError instanceof Error
          ? caughtError.message
          : "Failed to apply material version",
      );
    } finally {
      setApplying(false);
    }
  }

  function unlink() {
    onChange({
      ...material,
      material_version_id: null,
      parameter_sources: null,
      source_type: null,
      source_reference: null,
    });
  }

  const grouped = new Map<string, MaterialVersionListItem[]>();
  for (const version of versions) {
    const list = grouped.get(version.material_name) ?? [];
    list.push(version);
    grouped.set(version.material_name, list);
  }

  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-4">
      <label className="block">
        <span className="mb-2 block text-sm text-slate-300">
          Material library
        </span>

        <select
          value={material.material_version_id ?? ""}
          disabled={disabled || loading || applying}
          onChange={(event) => void applyVersion(event.target.value)}
          className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50"
        >
          <option value="">
            {loading ? "Loading library…" : "— Manual values (not linked) —"}
          </option>

          {Array.from(grouped.entries()).map(([name, items]) => (
            <optgroup key={name} label={name}>
              {items.map((version) => (
                <option key={version.id} value={version.id}>
                  v{version.version_number} · {version.clothing_insulation_clo} clo · ρ
                  {version.solar_reflectance.toFixed(2)} · ε
                  {version.infrared_emissivity.toFixed(2)}
                  {version.infrared_transmittance > 0
                    ? ` · τ_IR ${version.infrared_transmittance.toFixed(2)}`
                    : ""}
                  {version.infrared_emissivity_window != null
                    ? ` · ε_W ${version.infrared_emissivity_window.toFixed(2)}`
                    : ""}
                  {version.infrared_emissivity_ground_facing != null
                    ? ` · ε_g ${version.infrared_emissivity_ground_facing.toFixed(2)}`
                    : ""}
                </option>
              ))}
            </optgroup>
          ))}
        </select>
      </label>

      {material.material_version_id && (
        <div className="mt-3 flex flex-wrap items-center justify-between gap-3 text-xs">
          <span className="rounded-full border border-emerald-800 bg-emerald-950 px-2.5 py-1 text-emerald-300">
            Linked to{" "}
            {linked
              ? `${linked.material_name} v${linked.version_number}`
              : material.material_version_id}
            {material.source_type ? ` · ${material.source_type}` : ""}
          </span>

          <button
            type="button"
            onClick={unlink}
            disabled={disabled}
            className="text-slate-400 underline-offset-2 hover:text-white hover:underline"
          >
            Unlink
          </button>
        </div>
      )}

      {applying && (
        <p className="mt-2 text-xs text-slate-500">Loading version parameters…</p>
      )}

      {error && (
        <p role="alert" className="mt-2 text-xs text-red-300">
          {error}
        </p>
      )}
    </div>
  );
}
```

### File: `frontend/src/components/simulation/model-provenance-panel.tsx`
```tsx
import { formatNumber } from "@/lib/format";
import type {
  ResolvedParameterSource,
  ScenarioResult,
  SimulationResponse,
} from "@/types/simulation";

type ModelProvenancePanelProps = {
  result: SimulationResponse;
};

type ResolvedRow = {
  label: string;
  render: (scenario: ScenarioResult) => string;
};

function sourceLabel(
  source: ResolvedParameterSource | null | undefined,
): string {
  switch (source) {
    case "material_input":
      return "material input";
    case "derived_from_clo":
      return "derived from clo";
    default:
      return "";
  }
}

function withSource(
  value: string,
  source: ResolvedParameterSource | null | undefined,
): string {
  const label = sourceLabel(source);

  return label && value !== "—" ? `${value} (${label})` : value;
}

const resolvedRows: ResolvedRow[] = [
  {
    label: "Dry resistance",
    render: (scenario) =>
      formatNumber(scenario.clothing?.dry_resistance_m2k_w, 4, " m²·K/W"),
  },
  {
    label: "Evaporative resistance",
    render: (scenario) =>
      withSource(
        formatNumber(
          scenario.clothing?.evaporative_resistance_m2pa_w,
          2,
          " m²·Pa/W",
        ),
        scenario.clothing?.evaporative_resistance_source,
      ),
  },
  {
    label: "Clothing area factor (f_cl)",
    render: (scenario) =>
      withSource(
        formatNumber(scenario.clothing?.clothing_area_factor, 3),
        scenario.clothing?.clothing_area_factor_source,
      ),
  },
  {
    label: "Infrared transmittance",
    render: (scenario) =>
      formatNumber(scenario.clothing?.infrared_transmittance, 3),
  },
  {
    label: "IR emissivity ε_W / ε_N",
    render: (scenario) =>
      scenario.clothing?.infrared_emissivity_window == null
        ? "gray"
        : `${formatNumber(scenario.clothing.infrared_emissivity_window, 3)} / ${formatNumber(
            scenario.clothing.infrared_emissivity_outside_window, 3)}`,
  },
  {
    label: "Ground-facing ε_g",
    render: (scenario) =>
      scenario.clothing?.infrared_emissivity_ground_facing == null
        ? "uniform"
        : formatNumber(scenario.clothing.infrared_emissivity_ground_facing, 3),
  },
  {
    label: "Body mass",
    render: (scenario) => formatNumber(scenario.body?.body_mass_kg, 1, " kg"),
  },
  {
    label: "Body surface area",
    render: (scenario) =>
      formatNumber(scenario.body?.body_surface_area_m2, 2, " m²"),
  },
  {
    label: "Core heat capacity",
    render: (scenario) =>
      formatNumber(scenario.body?.core_heat_capacity_j_m2k, 0, " J/(m²·K)"),
  },
  {
    label: "Skin heat capacity",
    render: (scenario) =>
      formatNumber(scenario.body?.skin_heat_capacity_j_m2k, 0, " J/(m²·K)"),
  },
  {
    label: "Posture / A_r/A_D",
    render: (scenario) =>
      scenario.body?.position
        ? `${scenario.body.position} (${formatNumber(scenario.body.effective_radiation_area_ratio, 2)})`
        : "—",
  },
];

export function ModelProvenancePanel({ result }: ModelProvenancePanelProps) {
  const metadata = result.model_metadata ?? null;
  const scenarios = [result.control, result.radiative_cooling];

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Model Provenance</h2>

      <p className="mt-2 text-sm text-slate-400">
        Model and parameter-set identifiers written into this result, plus the
        clothing and body quantities the solver actually used.
      </p>

      <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
        <div>
          <dt className="text-slate-500">Model</dt>
          <dd className="mt-1 text-slate-200">{result.model_name}</dd>
        </div>

        <div>
          <dt className="text-slate-500">Model version</dt>
          <dd className="mt-1 font-mono text-cyan-300">{result.model_version}</dd>
        </div>

        <div>
          <dt className="text-slate-500">Parameter set version</dt>
          <dd className="mt-1 font-mono text-cyan-300">
            {metadata?.parameter_set_version ?? "—"}
          </dd>
        </div>

        <div>
          <dt className="text-slate-500">Parameter set SHA-256</dt>
          <dd
            className="mt-1 font-mono text-slate-300"
            title={metadata?.parameter_set_sha256}
          >
            {metadata ? `${metadata.parameter_set_sha256.slice(0, 12)}…` : "—"}
          </dd>
        </div>
      </dl>

      <div className="mt-6 overflow-x-auto">
        <table className="w-full min-w-160 text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-3">Resolved quantity</th>
              {scenarios.map((scenario) => (
                <th key={scenario.material_name} className="px-3 py-3">
                  {scenario.material_name}
                </th>
              ))}
            </tr>
          </thead>

          <tbody>
            {resolvedRows.map((row) => (
              <tr key={row.label} className="border-b border-slate-800">
                <td className="px-3 py-3 text-slate-300">{row.label}</td>
                {scenarios.map((scenario) => (
                  <td
                    key={`${row.label}-${scenario.material_name}`}
                    className="px-3 py-3 text-slate-200"
                  >
                    {row.render(scenario)}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="mt-6 grid gap-6 lg:grid-cols-2">
        {scenarios.map((scenario) => {
          const assumptions = scenario.assumptions_applied ?? [];

          return (
            <div key={scenario.material_name}>
              <h3 className="text-sm font-semibold text-slate-300">
                Assumptions applied — {scenario.material_name}
              </h3>

              {assumptions.length === 0 ? (
                <p className="mt-2 text-sm text-slate-500">
                  No assumptions were recorded for this scenario.
                </p>
              ) : (
                <ul className="mt-2 list-inside list-disc space-y-1 text-sm text-slate-400">
                  {assumptions.map((assumption) => (
                    <li key={assumption}>{assumption}</li>
                  ))}
                </ul>
              )}
            </div>
          );
        })}
      </div>
    </section>
  );
}
```

### File: `frontend/src/components/simulation/model-quality-panel.tsx`
```tsx
import type {
  SimulationResponse,
} from "@/types/simulation";

type ModelQualityPanelProps = {
  result: SimulationResponse;
};

function residualColor(value: number): string {
  if (value < 0.5) {
    return "text-emerald-300";
  }

  if (value < 2.0) {
    return "text-amber-300";
  }

  return "text-red-300";
}

export function ModelQualityPanel({
  result,
}: ModelQualityPanelProps) {
  const control =
    result.control.diagnostics;

  const rc =
    result.radiative_cooling.diagnostics;

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">
        Numerical computation quality
      </h2>

      <p className="mt-2 text-sm text-slate-400">
        The closer the energy residual is to 0%, the more consistent the integral heat flux is with the changes in human body energy storage.
      </p>

      <div className="mt-5 overflow-x-auto">
        <table className="w-full min-w-175 text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-3">
                Scenario
              </th>
              <th className="px-3 py-3">
                Energy Residual
              </th>
              <th className="px-3 py-3">
                Stored Energy Change
              </th>
              <th className="px-3 py-3">
                Integrated Net Heat
              </th>
              <th className="px-3 py-3">
                Solver Function Evaluations
              </th>
            </tr>
          </thead>

          <tbody>
            {[
              {
                name: result.control.material_name,
                diagnostics: control,
              },
              {
                name:
                  result.radiative_cooling
                    .material_name,
                diagnostics: rc,
              },
            ].map((item) => (
              <tr
                key={item.name}
                className="border-b border-slate-800"
              >
                <td className="px-3 py-4">
                  {item.name}
                </td>

                <td
                  className={`px-3 py-4 font-semibold ${residualColor(
                    item.diagnostics
                      .normalized_residual_percent,
                  )}`}
                >
                  {item.diagnostics
                    .normalized_residual_percent
                    .toFixed(4)}
                  %
                </td>

                <td className="px-3 py-4">
                  {item.diagnostics
                    .stored_energy_change_j_m2
                    .toFixed(1)}
                  {" J/m²"}
                </td>

                <td className="px-3 py-4">
                  {item.diagnostics
                    .integrated_net_heat_j_m2
                    .toFixed(1)}
                  {" J/m²"}
                </td>

                <td className="px-3 py-4">
                  {
                    item.diagnostics
                      .solver_function_evaluations
                  }
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
```

### File: `frontend/src/components/simulation/person-input-fields.tsx`
```tsx
"use client";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { ActivityScheduleEditor } from "@/components/simulation/activity-schedule-editor";
import type { PersonInput } from "@/types/simulation";
import { ACTIVITY_PRESETS, type ActivityPresetName, matchActivity } from "@/lib/activity-presets";

type PersonInputFieldsProps = {
  person: PersonInput;
  disabled?: boolean;
  hideSchedule?: boolean;
  durationMinutes?: number;
  onChange: (person: PersonInput) => void;
  onDurationChange?: (minutes: number) => void;
};

export function PersonInputFields({
  person,
  disabled = false,
  hideSchedule = false,
  durationMinutes,
  onChange,
  onDurationChange,
}: PersonInputFieldsProps) {
  function update<K extends keyof PersonInput>(key: K, value: PersonInput[K]) {
    onChange({ ...person, [key]: value });
  }

  return (
    <div>
      <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-6">
      <SelectField<ActivityPresetName | "custom">
        label="Activity"
        value={matchActivity(person)}
        disabled={disabled}
        options={[
          ...(Object.keys(ACTIVITY_PRESETS) as ActivityPresetName[]).map((name) => ({
            value: name, label: ACTIVITY_PRESETS[name].label,
          })),
          { value: "custom" as const, label: "Custom" },
        ]}
        hint="Sets metabolic rate and walking speed together (ISO 8996)."
        onChange={(name) => {
          if (name === "custom") return;
          const preset = ACTIVITY_PRESETS[name];
          onChange({
            ...person,
            met: preset.met,
            walking_speed_m_s: preset.walking_speed_m_s,
            position: preset.position,
          });
        }}
      />
      
      <NumberField
        label="Walking Speed"
        suffix="m/s"
        value={person.walking_speed_m_s ?? 0}
        min={0} max={2.5} step={0.05}
        disabled={disabled}
        hint="Combined with wind into the relative air speed (ADR 0012)."
        onChange={(value) => update("walking_speed_m_s", value)}
      />
      <NumberField
        label="Activity Level"
        suffix="MET"
        value={person.met}
        min={0.7}
        max={10}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("met", value)}
      />

      <NumberField
        label="Body Mass"
        suffix="kg"
        value={person.body_mass_kg}
        min={30}
        max={200}
        step={0.5}
        disabled={disabled}
        hint="Sets the core and skin heat capacities (Stage 3)."
        onChange={(value) => update("body_mass_kg", value)}
      />

      <NumberField
        label="Body Surface Area"
        suffix="m²"
        value={person.body_surface_area_m2}
        min={1}
        max={3}
        step={0.01}
        disabled={disabled}
        onChange={(value) => update("body_surface_area_m2", value)}
      />

      <NumberField
        label="Initial Core Temperature"
        suffix="°C"
        value={person.initial_core_temperature_c}
        min={34}
        max={40}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("initial_core_temperature_c", value)}
      />

      <NumberField
        label="Initial Skin Temperature"
        suffix="°C"
        value={person.initial_skin_temperature_c}
        min={20}
        max={40}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("initial_skin_temperature_c", value)}
      />

      <SelectField
        label="Posture"
        value={person.position}
        disabled={disabled}
        options={[
          { value: "standing", label: "Standing (A_r/A_D = 0.73)" },
          { value: "sitting", label: "Sitting (A_r/A_D = 0.70)" },
        ]}
        hint="Effective radiation area for longwave and diffuse solar (Stage 5)."
        onChange={(value) => update("position", value)}
      />
      </div>

      {!hideSchedule && (
        <ActivityScheduleEditor
          person={person}
          disabled={disabled}
          durationMinutes={durationMinutes}
          onChange={onChange}
          onDurationChange={onDurationChange}
        />
      )}
    </div>
  );
}
```

### File: `frontend/src/components/simulation/weather-quality-panel.tsx`
```tsx
import { formatRelativeTime } from "@/lib/relative-time";
import { weatherSourceLabel } from "@/lib/weather-sources";
import type { WeatherTimeSeries } from "@/types/simulation";

export function WeatherQualityPanel({ weather }: { weather: WeatherTimeSeries }) {
  const quality = weather.source.quality ?? null;

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Weather Data Quality</h2>
      <p className="mt-2 text-sm text-slate-400">
        Provenance and timeline audit of the weather series that drove this run.
      </p>

      <WeatherSourceBadge source={weather.source} />

      <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
        <Item label="Payload SHA-256">
          <span className="font-mono" title={weather.source.payload_sha256 ?? undefined}>
            {weather.source.payload_sha256 ? `${weather.source.payload_sha256.slice(0, 16)}…` : "—"}
          </span>
        </Item>
        <Item label="Cache">{weather.source.from_cache ? "Local cache" : "Downloaded"}</Item>
        <Item label="Downloaded">{formatRelativeTime(weather.source.downloaded_at)}</Item>
        <Item label="Points in window">{weather.points.length}</Item>
      </dl>

      {quality ? (
        <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
          <Item label="Expected step">{quality.expected_step_seconds} s</Item>
          <Item label="Sorted on arrival">{quality.was_sorted ? "Yes" : "No (sorted)"}</Item>
          <Item label="Duplicates removed">{quality.duplicates_removed}</Item>
          <Item label="Gaps">
            <span className={quality.gaps.length ? "text-amber-300" : ""}>{quality.gaps.length}</span>
          </Item>
        </dl>
      ) : (
        <p className="mt-5 text-sm text-slate-500">
          No quality report was stored with this result (recorded before Stage 1 PR-1).
        </p>
      )}

      {quality && quality.notes.length > 0 && (
        <ul className="mt-4 list-inside list-disc space-y-1 text-xs text-slate-400">
          {quality.notes.map((note) => <li key={note}>{note}</li>)}
        </ul>
      )}
    </section>
  );
}

function Item({ label, children }: { label: string; children: React.ReactNode }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className="mt-1 text-slate-200">{children}</dd>
    </div>
  );
}

/**
 * Stage 22 (ADR 0022): which reanalysis produced the series, and which variables were
 * replaced by a proxy. Results stored before Stage 22 have no source_id (always ERA5).
 */
export function WeatherSourceBadge({ source }: { source: WeatherTimeSeries["source"] }) {
  const substitutions = source.substitutions ?? [];

  return (
    <div className="mt-4 rounded-lg border border-slate-800 bg-slate-950/50 p-4 text-sm">
      <div className="flex flex-wrap items-center gap-2">
        <span className="rounded-full border border-cyan-800 bg-cyan-950/50 px-2.5 py-0.5 text-xs font-medium text-cyan-300">
          {weatherSourceLabel(source.source_id)}
        </span>
        <span className="text-slate-300">
          {source.provider} / {source.model}
        </span>
        <span className="text-slate-500">{source.dataset}</span>
      </div>

      {source.time_convention && (
        <p className="mt-2 text-xs text-slate-500">Time convention: {source.time_convention}</p>
      )}

      {substitutions.length > 0 && (
        <div className="mt-3 rounded-md border border-amber-800 bg-amber-950/40 p-3">
          <p className="text-xs font-semibold text-amber-300">Substituted variables</p>
          <ul className="mt-1 list-inside list-disc space-y-1 text-xs text-amber-200">
            {substitutions.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}
```

### File: `frontend/src/config/navigation.ts`
```typescript
export type NavLink = {
  href: string;
  label: string;
  description?: string;
  extraPrefixes?: string[];
};

export type NavGroup = {
  id: string;
  label: string;
  items: NavLink[];
};

export const NAV_GROUPS: NavGroup[] = [
  {
    id: "data-materials",
    label: "Data & Materials",
    items: [
      {
        href: "/materials",
        label: "Material Library",
        description: "Garment versions, provenance, and solar/MIR spectra",
      },
      {
        href: "/weather",
        label: "Weather Pipeline",
        description: "ERA5 & NASA POWER catalog, custom sites, and prefetch",
      },
    ],
  },
  {
    id: "simulation-analysis",
    label: "Simulation & Analysis",
    items: [
      {
        href: "/simulations/new",
        label: "Fixed-Scene Simulation",
        description: "Run constant-environment transient scenarios",
      },
      {
        href: "/simulations",
        label: "Transient Jobs",
        description: "Browse runs and compare 2-16 multi-material or multi-city curves",
        extraPrefixes: ["/simulations/compare"],
      },
      {
        href: "/global-analysis/batches",
        label: "Global Batch List",
        description: "Inspect city checkpoints and compare global batches",
        extraPrefixes: ["/global-analysis", "/global-analysis/compare"],
      },
    ],
  },
  {
    id: "design-robustness",
    label: "Design & Robustness",
    items: [
      {
        href: "/optimizations",
        label: "Inverse Design",
        description: "Differential evolution and surrogate-assisted search",
      },
      {
        href: "/robustness",
        label: "Robustness Studies",
        description: "Sensitivity across environment and weather-source variants",
      },
    ],
  },
  {
    id: "ml-surrogate",
    label: "ML Surrogate",
    items: [
      {
        href: "/surrogate",
        label: "Datasets & Models",
        description: "Generate Sobol datasets, train GBDT/MLP models, and validate",
        extraPrefixes: ["/surrogate/models", "/surrogate/datasets"],
      },
      {
        href: "/surrogate/sweep",
        label: "Interactive Sweep",
        description: "Millisecond parameter sweeps with physics fallback",
      },
      {
        href: "/surrogate/screenings",
        label: "Large-Space Screening",
        description: "Sobol screening with top-k physics verification",
      },
      {
        href: "/surrogate/atlases",
        label: "Climate Atlases",
        description: "Instant global city queries and batch verification",
      },
    ],
  },
  {
    id: "validation-ops",
    label: "Validation & Ops",
    items: [
      {
        href: "/benchmarks/gagge",
        label: "Gagge Benchmark",
        description: "ASHRAE 55 two-node reference parity check",
      },
      {
        href: "/ops",
        label: "Operations",
        description: "Workers, queues, leases, cache status, and recovery",
      },
    ],
  },
];

/** Flattened link list kept for backward compatibility. */
export const NAV_LINKS: NavLink[] = NAV_GROUPS.flatMap((group) => group.items);

function prefixScore(pathname: string, prefix: string): number {
  if (pathname === prefix) return prefix.length + 1000;
  if (pathname.startsWith(`${prefix}/`)) return prefix.length;
  return -1;
}

/**
 * Return the active group id and item href using longest-prefix matching so
 * child routes (e.g. `/simulations/new`) do not also highlight `/simulations`.
 */
export function resolveActiveNav(
  pathname: string,
  groups: NavGroup[] = NAV_GROUPS,
): { groupId: string | null; itemHref: string | null } {
  let bestScore = -1;
  let bestGroupId: string | null = null;
  let bestItemHref: string | null = null;

  for (const group of groups) {
    for (const item of group.items) {
      const candidates = [item.href, ...(item.extraPrefixes ?? [])];
      for (const candidate of candidates) {
        const score = prefixScore(pathname, candidate);
        if (score > bestScore) {
          bestScore = score;
          bestGroupId = group.id;
          bestItemHref = item.href;
        }
      }
    }
  }

  return { groupId: bestGroupId, itemHref: bestItemHref };
}

```

### File: `frontend/src/lib/activity-presets.ts`
```typescript
import type { BodyPosition, PersonInput } from "@/types/simulation";

export type ActivityPresetName =
  | "seated_rest"
  | "standing"
  | "slow_walk"
  | "moderate_walk"
  | "brisk_walk"
  | "outdoor_labor"
  | "jogging";

/** Mirrors ACTIVITY_PRESETS in app/schemas/activity.py (ADR 0012, ADR 0032). One preset per line. */
export const ACTIVITY_PRESETS: Record<
  ActivityPresetName,
  { label: string; met: number; walking_speed_m_s: number; position: BodyPosition }
> = {
  seated_rest: { label: "Seated rest", met: 1.0, walking_speed_m_s: 0, position: "sitting" },
  standing: { label: "Standing, light activity", met: 1.4, walking_speed_m_s: 0, position: "standing" },
  slow_walk: { label: "Slow walk, 2 km/h", met: 1.9, walking_speed_m_s: 0.56, position: "standing" },
  moderate_walk: { label: "Moderate walk, 4 km/h", met: 2.8, walking_speed_m_s: 1.11, position: "standing" },
  brisk_walk: { label: "Brisk walk, 5 km/h", met: 3.4, walking_speed_m_s: 1.39, position: "standing" },
  outdoor_labor: { label: "Outdoor manual labor", met: 4.0, walking_speed_m_s: 0.5, position: "standing" },
  jogging: { label: "Jogging, 8 km/h", met: 7.0, walking_speed_m_s: 2.22, position: "standing" },
};

export function matchActivity(person: PersonInput): ActivityPresetName | "custom" {
  for (const name of Object.keys(ACTIVITY_PRESETS) as ActivityPresetName[]) {
    const preset = ACTIVITY_PRESETS[name];
    if (
      preset.met === person.met &&
      preset.walking_speed_m_s === (person.walking_speed_m_s ?? 0)
    ) {
      return name;
    }
  }
  return "custom";
}

```

### File: `frontend/src/lib/activity-schedule.ts`
```typescript
import type { Layout } from "plotly.js";
import type {
  ActivityPhase,
  ActivityPhaseSummary,
  PhaseExposure,
  ScenarioResult,
} from "@/types/simulation";

export type ScheduleTemplateName = "commute_120" | "outdoor_work_120";

export const PHASE_EXPOSURES: readonly PhaseExposure[] = ["sun", "shade", "indoor"] as const;

export const PHASE_EXPOSURE_LABELS: Record<PhaseExposure, string> = {
  sun: "Sun (full outdoor solar)",
  shade: "Shade (DNI blocked, F_sky ≤ 0.2)",
  indoor: "Indoor (setpoint T_air & RH)",
};

/** Mirrors SCHEDULE_TEMPLATES in app/schemas/activity.py (Stage 32, ADR 0032). */
export const SCHEDULE_TEMPLATES: Record<
  ScheduleTemplateName,
  {
    label: string;
    description: string;
    duration_minutes: number;
    phases: ActivityPhase[];
  }
> = {
  commute_120: {
    label: "Urban Commute (120 min)",
    description:
      "20 min sun walk → 10 min shaded transit wait → 30 min indoor transit → 20 min sun walk → 40 min indoor office",
    duration_minutes: 120,
    phases: [
      {
        label: "Walk to transit",
        duration_minutes: 20,
        met: 2.8,
        walking_speed_m_s: 1.11,
        position: "standing",
        exposure: "sun",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Wait in shade",
        duration_minutes: 10,
        met: 1.4,
        walking_speed_m_s: 0,
        position: "standing",
        exposure: "shade",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Indoor transit",
        duration_minutes: 30,
        met: 1.0,
        walking_speed_m_s: 0,
        position: "sitting",
        exposure: "indoor",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Walk outdoors",
        duration_minutes: 20,
        met: 2.8,
        walking_speed_m_s: 1.11,
        position: "standing",
        exposure: "sun",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Indoor office",
        duration_minutes: 40,
        met: 1.0,
        walking_speed_m_s: 0,
        position: "sitting",
        exposure: "indoor",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
    ],
  },
  outdoor_work_120: {
    label: "Outdoor Work-Rest Cycles (120 min)",
    description:
      "Two 60-min occupational cycles: 50 min manual labor in sun + 10 min seated recovery in shade",
    duration_minutes: 120,
    phases: [
      {
        label: "Manual labor (Cycle 1)",
        duration_minutes: 50,
        met: 4.0,
        walking_speed_m_s: 0.5,
        position: "standing",
        exposure: "sun",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Shaded rest (Cycle 1)",
        duration_minutes: 10,
        met: 1.0,
        walking_speed_m_s: 0,
        position: "sitting",
        exposure: "shade",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Manual labor (Cycle 2)",
        duration_minutes: 50,
        met: 4.0,
        walking_speed_m_s: 0.5,
        position: "standing",
        exposure: "sun",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
      {
        label: "Shaded rest (Cycle 2)",
        duration_minutes: 10,
        met: 1.0,
        walking_speed_m_s: 0,
        position: "sitting",
        exposure: "shade",
        indoor_air_temperature_c: 26,
        indoor_relative_humidity_percent: 50,
      },
    ],
  },
};

export function scheduleTotalMinutes(phases: readonly ActivityPhase[] | null | undefined): number {
  if (!phases || phases.length === 0) return 0;
  return phases.reduce((sum, p) => sum + (Number.isFinite(p.duration_minutes) ? Math.trunc(p.duration_minutes) : 0), 0);
}

export function validateScheduleDuration(
  phases: readonly ActivityPhase[] | null | undefined,
  durationMinutes?: number,
): string | null {
  if (!phases || phases.length === 0) return null;
  if (phases.length > 12) return "Activity schedule supports at most 12 phases.";
  for (let i = 0; i < phases.length; i += 1) {
    const p = phases[i];
    if (!Number.isFinite(p.duration_minutes) || p.duration_minutes < 1) {
      return `Phase ${i + 1} duration must be at least 1 minute.`;
    }
  }
  if (durationMinutes !== undefined) {
    const total = scheduleTotalMinutes(phases);
    if (total !== durationMinutes) {
      return `Schedule total (${total} min) must equal simulation duration (${durationMinutes} min).`;
    }
  }
  return null;
}

const EXPOSURE_FILL: Record<PhaseExposure, string> = {
  sun: "rgba(251, 191, 36, 0.08)",
  shade: "rgba(148, 163, 184, 0.12)",
  indoor: "rgba(56, 189, 248, 0.11)",
};

export function extractActivityPhases(scenario: ScenarioResult): ActivityPhaseSummary[] {
  if (scenario.activity_phases && scenario.activity_phases.length > 0) {
    return scenario.activity_phases;
  }
  return [];
}

export function buildPlotlyPhaseOverlays(
  phases: readonly ActivityPhaseSummary[],
): Pick<Partial<Layout>, "shapes" | "annotations"> {
  if (!phases || phases.length === 0) {
    return {};
  }
  const shapes: NonNullable<Layout["shapes"]> = phases.map((phase) => ({
    type: "rect",
    xref: "x",
    yref: "paper",
    x0: phase.start_minute,
    x1: phase.end_minute,
    y0: 0,
    y1: 1,
    fillcolor: EXPOSURE_FILL[phase.exposure] ?? EXPOSURE_FILL.sun,
    line: { color: "rgba(148, 163, 184, 0.25)", width: 1, dash: "dot" },
    layer: "below",
  }));

  const annotations: NonNullable<Layout["annotations"]> = phases.map((phase) => ({
    xref: "x",
    yref: "paper",
    x: 0.5 * (phase.start_minute + phase.end_minute),
    y: 0.99,
    yanchor: "top",
    text: `${phase.label} (${phase.exposure})`,
    showarrow: false,
    font: { size: 10, color: "#94a3b8" },
    bgcolor: "rgba(15, 23, 42, 0.72)",
  }));

  return { shapes, annotations };
}

```

### File: `frontend/src/lib/api-client.ts`
```typescript
import type {
  GaggeBenchmarkRequest,
  GaggeBenchmarkResponse,
} from "@/types/benchmark";
import type { BatchComparison, SimulationComparison } from "@/types/comparison";
import type {
  GeoJsonFeatureCollection,
  GlobalBatch,
  GlobalBatchCreate,
  GlobalBatchDetail,
  GlobalBatchEstimate,
  GlobalCity,
  CityCheckpointList,
  GlobalBatchListResponse,
  GlobalBatchSeriesCreate,
  GlobalBatchSeriesDetail,
  GlobalBatchSeriesListResponse,
  GlobalBatchDiurnalCreate,
  GlobalBatchDiurnalDetail,
  GlobalBatchDiurnalListResponse,
} from "@/types/global-batch";
import type {
  Material,
  MaterialCreate,
  MaterialListResponse,
  SpectrumBandSummary,
  SolarSpectrumBandSummary,
  SolarSpectrumType,
  SpectralOpticalDerivation,
  StandaloneSpectralDerivationResponse,
  SpectrumType,
  MaterialVersionListResponse,
  MaterialUpdate,
  MaterialVersion,
  MaterialVersionInput,
} from "@/types/material";
import type {
  OptimizationCreate,
  OptimizationEstimate,
  OptimizationJob,
  OptimizationJobDetail,
  OptimizationJobList,
} from "@/types/optimization";
import { apiFetch, withAccessToken } from "@/lib/api-fetch";
import type {
  OpsStatus,
  StaleCancellationRecoveryResponse,
} from "@/types/ops";
import type {
  City,
  MaterialInput,
  SimulationJob,
  SimulationJobDetail,
  SimulationJobList,
  SimulationRequest,
  SimulationResponse,
  WeatherSimulationRequest,
  WeatherSimulationResponse,
  WeatherTimeSeries,
  MaterialFieldManifest,
  ModelMetadata,
  ModelParameterManifest,
} from "@/types/simulation";
import type {
  ModelCompatibility,
  Paged,
  Screening,
  ScreeningCreate,
  ScreeningDetail,
  ScreeningEstimate,
  SurrogateDataset,
  SurrogateDatasetCreate,
  SurrogateDatasetDetail,
  SurrogateDatasetEstimate,
  SurrogateModel,
  SurrogateModelContext,
  SurrogateModelDetail,
  SurrogatePredictRequest,
  SurrogatePredictResponse,
  SurrogateTrainingCreate,
} from "@/types/surrogate";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

/**
 * Extract a human-readable error message from a FastAPI error response.
 *
 * FastAPI `detail` may be:
 * 1. A plain string
 * 2. A Pydantic validation error array
 * 3. A structured JSON object (`{code, message}`)
 */
async function getErrorMessage(
  response: Response,
  fallbackMessage: string,
): Promise<string> {
  const errorBody: unknown = await response.json().catch(() => null);

  if (
    typeof errorBody === "object" &&
    errorBody !== null &&
    "detail" in errorBody
  ) {
    const detail = (
      errorBody as {
        detail?: unknown;
      }
    ).detail;

    if (typeof detail === "object" && detail !== null && "message" in detail) {
      const { code, message } = detail as { code?: string; message?: string };
      return code ? `${message} [${code}]` : String(message);
    }

    if (Array.isArray(detail)) {
      return (detail as Array<{ loc?: unknown[]; msg?: string }>)
        .map((item) => {
          const loc = (item.loc ?? [])
            .filter((part) => part !== "body")
            .join(".");
          return loc
            ? `${loc}: ${item.msg}`
            : String(item.msg ?? JSON.stringify(item));
        })
        .join("; ");
    }

    if (typeof detail === "string") {
      return detail;
    }

    if (detail !== undefined) {
      return JSON.stringify(detail);
    }
  }

  return `${fallbackMessage}: HTTP ${response.status}`;
}

async function ensureOk(
  response: Response,
  fallback: string,
): Promise<Response> {
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response;
}

async function postJson<T>(
  path: string,
  body: unknown,
  fallback: string,
): Promise<T> {
  const response = await apiFetch(`${API_BASE_URL}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

async function putJson<T>(
  path: string,
  body: unknown,
  fallback: string,
): Promise<T> {
  const response = await apiFetch(`${API_BASE_URL}${path}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

async function getJson<T>(path: string, fallback: string): Promise<T> {
  const response = await apiFetch(`${API_BASE_URL}${path}`, {
    cache: "no-store",
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

export async function runSimulation(
  request: SimulationRequest,
): Promise<SimulationResponse> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/simulations/run`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Simulation request failed"),
    );
  }

  return response.json() as Promise<SimulationResponse>;
}

export async function getCities(): Promise<City[]> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/weather/cities`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch city list"),
    );
  }

  return response.json() as Promise<City[]>;
}

export async function getWeatherHistory(
  cityId: string,
  startTimeLocal: string,
  durationMinutes: number,
  options?: {
    source?: WeatherSourceId;
    includePhysicalExtras?: boolean;
  },
): Promise<WeatherTimeSeries> {
  const parameters = new URLSearchParams({
    city_id: cityId,
    start_time_local: startTimeLocal,
    duration_minutes: String(durationMinutes),
  });
  if (options?.source) {
    parameters.set("source", options.source);
  }
  if (options?.includePhysicalExtras) {
    parameters.set("include_physical_extras", "true");
  }

  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/weather/history?${parameters.toString()}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch weather history"),
    );
  }

  return response.json() as Promise<WeatherTimeSeries>;
}

export function getWeatherHistoryExportUrl(
  cityId: string,
  startTimeLocal: string,
  durationMinutes: number,
  source: WeatherSourceId = "open_meteo_era5",
  format: "csv" | "json" | "parquet" = "csv",
): string {
  const parameters = new URLSearchParams({
    city_id: cityId,
    start_time_local: startTimeLocal,
    duration_minutes: String(durationMinutes),
    source,
    format,
  });
  return withAccessToken(
    `${API_BASE_URL}/api/v1/weather/history/export?${parameters.toString()}`,
  );
}

export async function runWeatherSimulation(
  request: WeatherSimulationRequest,
): Promise<WeatherSimulationResponse> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/simulations/run-weather`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(request),
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Weather simulation failed"),
    );
  }

  return response.json() as Promise<WeatherSimulationResponse>;
}

export async function createSimulationJob(
  request: WeatherSimulationRequest,
): Promise<SimulationJob> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/simulations/jobs`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to create simulation job"),
    );
  }

  return response.json() as Promise<SimulationJob>;
}

export async function getSimulationJob(
  jobId: string,
): Promise<SimulationJobDetail> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/simulations/jobs/${encodeURIComponent(jobId)}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch simulation job"),
    );
  }

  return response.json() as Promise<SimulationJobDetail>;
}

export async function getSimulationJobs(
  limit = 20,
  offset = 0,
  materialVersionId?: string,
): Promise<SimulationJobList> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });

  if (materialVersionId) {
    parameters.set("material_version_id", materialVersionId);
  }

  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/simulations/jobs?${parameters.toString()}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch simulation job list"),
    );
  }

  return response.json() as Promise<SimulationJobList>;
}

export async function getSimulationResult(
  jobId: string,
): Promise<WeatherSimulationResponse> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/simulations/jobs/${encodeURIComponent(jobId)}/result`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch simulation result"),
    );
  }

  return response.json() as Promise<WeatherSimulationResponse>;
}

export async function cancelSimulationJob(
  jobId: string,
): Promise<SimulationJob> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/simulations/jobs/${encodeURIComponent(jobId)}/cancel`,
    {
      method: "POST",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to cancel simulation job"),
    );
  }

  return response.json() as Promise<SimulationJob>;
}

export function getSimulationEventsUrl(jobId: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/simulations/jobs/` +
      `${encodeURIComponent(jobId)}/events`,
  );
}

export async function getMaterials(
  search = "",
  includeArchived = false,
): Promise<MaterialListResponse> {
  const parameters = new URLSearchParams();
  if (search) parameters.set("search", search);
  if (includeArchived) parameters.set("include_archived", "true");

  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials?${parameters}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch material list"),
    );
  }

  return response.json() as Promise<MaterialListResponse>;
}

export async function updateMaterial(
  materialId: string,
  update: MaterialUpdate,
): Promise<Material> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/${encodeURIComponent(materialId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(update),
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to update material"),
    );
  }

  return response.json() as Promise<Material>;
}

export async function deleteMaterial(materialId: string): Promise<void> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/${encodeURIComponent(materialId)}`,
    { method: "DELETE" },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to delete material"),
    );
  }
}

export async function createMaterialVersion(
  materialId: string,
  version: MaterialVersionInput,
): Promise<MaterialVersion> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/${encodeURIComponent(materialId)}/versions`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(version),
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to create material version"),
    );
  }

  return response.json() as Promise<MaterialVersion>;
}

export async function getMaterial(materialId: string): Promise<Material> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/${encodeURIComponent(materialId)}`,
    { cache: "no-store" },
  );
  await ensureOk(response, "Failed to fetch material");
  return response.json() as Promise<Material>;
}

export async function createMaterial(
  request: MaterialCreate,
): Promise<Material> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/materials`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(request),
  });
  await ensureOk(response, "Failed to create material");
  return response.json() as Promise<Material>;
}

export async function uploadMaterialSpectrum(
  versionId: string,
  spectrumType: string,
  file: File,
) {
  const formData = new FormData();
  formData.append("spectrum_type", spectrumType);
  formData.append("file", file);
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/versions/${encodeURIComponent(versionId)}/spectra`,
    { method: "POST", body: formData },
  );
  await ensureOk(response, "Failed to upload spectrum");
  return response.json();
}

export async function getMaterialSimulationInput(
  versionId: string,
): Promise<MaterialInput> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/versions/${encodeURIComponent(versionId)}/simulation-input`,
    { cache: "no-store" },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(
        response,
        "Failed to fetch material simulation input",
      ),
    );
  }

  return response.json() as Promise<MaterialInput>;
}

export async function getMaterialFieldManifest(): Promise<MaterialFieldManifest> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/model/material-fields`,
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch material field manifest"),
    );
  }

  return response.json() as Promise<MaterialFieldManifest>;
}

export async function getModelMetadata(): Promise<ModelMetadata> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/model/metadata`);

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch model metadata"),
    );
  }

  return response.json() as Promise<ModelMetadata>;
}

export async function getModelParameters(): Promise<ModelParameterManifest> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/model/parameters`);

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch model parameters"),
    );
  }

  return response.json() as Promise<ModelParameterManifest>;
}

export function getSimulationExportUrl(
  jobId: string,
  format: "csv" | "weather_csv" | "json",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/simulations/jobs/` +
      `${jobId}/export?format=${format}`,
  );
}

export async function getGlobalCities(): Promise<GlobalCity[]> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/global-batches/cities`,
    { cache: "no-store" },
  );
  await ensureOk(response, "Unable to load supported cities");
  return (await response.json()).items as GlobalCity[];
}

export async function createGlobalBatch(
  request: GlobalBatchCreate,
): Promise<GlobalBatch> {
  return postJson<GlobalBatch>(
    "/api/v1/global-batches",
    request,
    "Unable to create global batch",
  );
}

export async function estimateGlobalBatch(
  request: GlobalBatchCreate,
): Promise<GlobalBatchEstimate> {
  return postJson<GlobalBatchEstimate>(
    "/api/v1/global-batches/estimate",
    request,
    "Unable to estimate global batch",
  );
}

export async function getGlobalBatch(
  batchId: string,
): Promise<GlobalBatchDetail> {
  return getJson<GlobalBatchDetail>(
    `/api/v1/global-batches/${encodeURIComponent(batchId)}`,
    "Unable to load global batch",
  );
}

export async function getGlobalBatchGeoJson(
  batchId: string,
): Promise<GeoJsonFeatureCollection> {
  return getJson<GeoJsonFeatureCollection>(
    `/api/v1/global-batches/${encodeURIComponent(batchId)}/geojson`,
    "Unable to load global map data",
  );
}

export async function cancelGlobalBatch(
  batchId: string,
): Promise<GlobalBatch> {
  return postJson<GlobalBatch>(
    `/api/v1/global-batches/${encodeURIComponent(batchId)}/cancel`,
    {},
    "Unable to cancel global batch",
  );
}

export async function retryFailedGlobalBatchCities(
  batchId: string,
): Promise<GlobalBatch> {
  return postJson<GlobalBatch>(
    `/api/v1/global-batches/${encodeURIComponent(batchId)}/retry-failed`,
    {},
    "Unable to retry failed cities",
  );
}

export function getGlobalBatchExportUrl(batchId: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/global-batches/${batchId}/export`,
  );
}

export async function createGlobalBatchSeries(
  request: GlobalBatchSeriesCreate,
): Promise<GlobalBatchSeriesDetail> {
  return postJson<GlobalBatchSeriesDetail>(
    "/api/v1/global-batches/series",
    request,
    "Unable to create multi-year global batch series",
  );
}

export async function listGlobalBatchSeries(
  limit = 20,
  offset = 0,
): Promise<GlobalBatchSeriesListResponse> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  return getJson<GlobalBatchSeriesListResponse>(
    `/api/v1/global-batches/series?${parameters.toString()}`,
    "Unable to load multi-year batch series",
  );
}

export async function getGlobalBatchSeries(
  seriesId: string,
): Promise<GlobalBatchSeriesDetail> {
  return getJson<GlobalBatchSeriesDetail>(
    `/api/v1/global-batches/series/${encodeURIComponent(seriesId)}`,
    "Unable to load multi-year batch series detail",
  );
}

export async function getGlobalBatchSeriesGeoJson(
  seriesId: string,
): Promise<GeoJsonFeatureCollection> {
  return getJson<GeoJsonFeatureCollection>(
    `/api/v1/global-batches/series/${encodeURIComponent(seriesId)}/geojson`,
    "Unable to load multi-year series map data",
  );
}

export function getGlobalBatchSeriesExportUrl(
  seriesId: string,
  format: "csv" | "json" = "csv",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/global-batches/series/${encodeURIComponent(seriesId)}/export?format=${format}`,
  );
}

export async function createGlobalBatchDiurnal(
  request: GlobalBatchDiurnalCreate,
): Promise<GlobalBatchDiurnalDetail> {
  return postJson<GlobalBatchDiurnalDetail>(
    "/api/v1/global-batches/diurnal",
    request,
    "Unable to create multi-window diurnal profile group",
  );
}

export async function listGlobalBatchDiurnal(
  limit = 20,
  offset = 0,
): Promise<GlobalBatchDiurnalListResponse> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  return getJson<GlobalBatchDiurnalListResponse>(
    `/api/v1/global-batches/diurnal?${parameters.toString()}`,
    "Unable to load multi-window diurnal profile groups",
  );
}

export async function getGlobalBatchDiurnal(
  groupId: string,
): Promise<GlobalBatchDiurnalDetail> {
  return getJson<GlobalBatchDiurnalDetail>(
    `/api/v1/global-batches/diurnal/${encodeURIComponent(groupId)}`,
    "Unable to load multi-window diurnal profile detail",
  );
}

export async function getGlobalBatchDiurnalGeoJson(
  groupId: string,
): Promise<GeoJsonFeatureCollection> {
  return getJson<GeoJsonFeatureCollection>(
    `/api/v1/global-batches/diurnal/${encodeURIComponent(groupId)}/geojson`,
    "Unable to load diurnal profile map data",
  );
}

export function getGlobalBatchDiurnalExportUrl(
  groupId: string,
  format: "csv" | "json" = "csv",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/global-batches/diurnal/${encodeURIComponent(groupId)}/export?format=${format}`,
  );
}

export async function compareWithGagge(
  request: GaggeBenchmarkRequest,
): Promise<GaggeBenchmarkResponse> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/benchmarks/gagge`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Gagge benchmark request failed"),
    );
  }

  return response.json() as Promise<GaggeBenchmarkResponse>;
}

export async function getMaterialVersions(
  includeArchived = false,
  limit = 200,
): Promise<MaterialVersionListResponse> {
  const parameters = new URLSearchParams({
    include_archived: String(includeArchived),
    limit: String(limit),
  });

  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/versions?${parameters}`,
    { cache: "no-store" },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch material versions"),
    );
  }

  return response.json() as Promise<MaterialVersionListResponse>;
}

export function getGlobalBatchEventsUrl(batchId: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/global-batches/${encodeURIComponent(batchId)}/events`,
  );
}

export async function listGlobalBatches(
  limit = 20,
  offset = 0,
): Promise<GlobalBatchListResponse> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/global-batches?${parameters}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load global batches"),
    );
  }

  return response.json() as Promise<GlobalBatchListResponse>;
}

export async function getGlobalBatchCityCheckpoints(
  batchId: string,
  cityResultId: string,
): Promise<CityCheckpointList> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/global-batches/${encodeURIComponent(batchId)}` +
      `/cities/${encodeURIComponent(cityResultId)}/checkpoints`,
    { cache: "no-store" },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load city checkpoints"),
    );
  }

  return response.json() as Promise<CityCheckpointList>;
}

export async function getOpsStatus(): Promise<OpsStatus> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/ops/status`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load operations status"),
    );
  }

  return response.json() as Promise<OpsStatus>;
}

export function recoverStaleCancellations(
  olderThanMinutes = 30,
  dryRun = false,
): Promise<StaleCancellationRecoveryResponse> {
  const parameters = new URLSearchParams({
    older_than_minutes: String(olderThanMinutes),
    dry_run: dryRun ? "true" : "false",
  });
  return postJson<StaleCancellationRecoveryResponse>(
    `/api/v1/ops/recover-stale-cancellations?${parameters.toString()}`,
    {},
    "Unable to recover stale cancelling jobs",
  );
}

export function estimateOptimization(request: OptimizationCreate) {
  return postJson<OptimizationEstimate>(
    "/api/v1/optimizations/estimate",
    request,
    "Unable to estimate optimization",
  );
}

export function createOptimization(request: OptimizationCreate) {
  return postJson<OptimizationJob>(
    "/api/v1/optimizations",
    request,
    "Unable to create optimization",
  );
}

export async function cancelOptimization(
  id: string,
): Promise<OptimizationJob> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/optimizations/${encodeURIComponent(id)}/cancel`,
    { method: "POST" },
  );
  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to cancel optimization"),
    );
  }
  return response.json() as Promise<OptimizationJob>;
}

export async function listOptimizations(
  limit = 20,
  offset = 0,
): Promise<OptimizationJobList> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/optimizations?${parameters}`,
    { cache: "no-store" },
  );
  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load optimizations"),
    );
  }
  return response.json() as Promise<OptimizationJobList>;
}

export async function getOptimization(
  id: string,
): Promise<OptimizationJobDetail> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/optimizations/${encodeURIComponent(id)}`,
    { cache: "no-store" },
  );
  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load optimization"),
    );
  }
  return response.json() as Promise<OptimizationJobDetail>;
}

export async function getSpectrumBandSummary(
  versionId: string,
  spectrumType: "mir_emissivity" | "mir_transmittance",
): Promise<SpectrumBandSummary> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/versions/${encodeURIComponent(versionId)}` +
      `/spectra/${spectrumType}/band-summary`,
    { cache: "no-store" },
  );
  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to summarise spectrum"),
    );
  }
  return response.json() as Promise<SpectrumBandSummary>;
}

export const getSolarSpectrumSummary = (
  versionId: string,
  spectrumType: SolarSpectrumType,
  elevationM?: number,
) =>
  getJson<SolarSpectrumBandSummary>(
    `/api/v1/materials/versions/${encodeURIComponent(versionId)}/spectra/${spectrumType}/solar-summary` +
      (elevationM != null && elevationM > 0 ? `?elevation_m=${elevationM}` : ""),
    "Unable to summarise solar spectrum",
  );

export const getVersionSpectralDerivation = (
  versionId: string,
  temperatureK?: number,
  elevationM?: number,
) => {
  const params = new URLSearchParams();
  if (temperatureK != null) params.set("temperature_k", String(temperatureK));
  if (elevationM != null && elevationM > 0) params.set("elevation_m", String(elevationM));
  const qs = params.toString();
  return getJson<SpectralOpticalDerivation>(
    `/api/v1/materials/versions/${encodeURIComponent(versionId)}/spectral-derivation` +
      (qs ? `?${qs}` : ""),
    "Unable to derive optical parameters from spectra",
  );
};

export async function deriveStandaloneSpectra(options: {
  files: Partial<Record<SpectrumType, File>>;
  temperatureK?: number;
  elevationM?: number;
  existingSolarReflectance?: number;
  existingSolarTransmittance?: number;
  existingInfraredEmissivity?: number;
  existingInfraredTransmittance?: number;
}): Promise<StandaloneSpectralDerivationResponse> {
  const formData = new FormData();
  for (const [specType, file] of Object.entries(options.files)) {
    if (file) formData.append(specType, file);
  }
  if (options.temperatureK != null) formData.append("temperature_k", String(options.temperatureK));
  if (options.elevationM != null) formData.append("elevation_m", String(options.elevationM));
  if (options.existingSolarReflectance != null) {
    formData.append("existing_solar_reflectance", String(options.existingSolarReflectance));
  }
  if (options.existingSolarTransmittance != null) {
    formData.append("existing_solar_transmittance", String(options.existingSolarTransmittance));
  }
  if (options.existingInfraredEmissivity != null) {
    formData.append("existing_infrared_emissivity", String(options.existingInfraredEmissivity));
  }
  if (options.existingInfraredTransmittance != null) {
    formData.append("existing_infrared_transmittance", String(options.existingInfraredTransmittance));
  }
  const response = await apiFetch(`${API_BASE_URL}/api/v1/materials/derive-spectra`, {
    method: "POST",
    body: formData,
  });
  await ensureOk(response, "Unable to derive optical parameters from uploaded CSV spectra");
  return response.json() as Promise<StandaloneSpectralDerivationResponse>;
}

export const estimateSurrogateDataset = (body: SurrogateDatasetCreate) =>
  postJson<SurrogateDatasetEstimate>(
    "/api/v1/surrogate/datasets/estimate",
    body,
    "Unable to estimate surrogate dataset",
  );

export const createSurrogateDataset = (body: SurrogateDatasetCreate) =>
  postJson<SurrogateDataset>(
    "/api/v1/surrogate/datasets",
    body,
    "Unable to create surrogate dataset",
  );

export const listSurrogateDatasets = () =>
  getJson<Paged<SurrogateDataset>>(
    "/api/v1/surrogate/datasets?limit=50",
    "Unable to load datasets",
  );

export const listSurrogateModels = () =>
  getJson<Paged<SurrogateModel>>(
    "/api/v1/surrogate/models?limit=50",
    "Unable to load models",
  );

export const getSurrogateModel = (id: string) =>
  getJson<SurrogateModelDetail>(
    `/api/v1/surrogate/models/${encodeURIComponent(id)}`,
    "Unable to load model",
  );

export const getSurrogateModelContext = (id: string) =>
  getJson<SurrogateModelContext>(
    `/api/v1/surrogate/models/${encodeURIComponent(id)}/context`,
    "Unable to load model context",
  );

export const listCompatibleSurrogateModels = (body: OptimizationCreate) =>
  postJson<ModelCompatibility[]>(
    "/api/v1/surrogate/models/compatible",
    body,
    "Unable to check surrogate compatibility",
  );

export const trainSurrogateModel = (body: SurrogateTrainingCreate) =>
  postJson<SurrogateModel>(
    "/api/v1/surrogate/models",
    body,
    "Unable to start training",
  );

export const cancelSurrogateDataset = (id: string) =>
  postJson<SurrogateDataset>(
    `/api/v1/surrogate/datasets/${encodeURIComponent(id)}/cancel`,
    {},
    "Unable to cancel",
  );

export const getSurrogateDataset = (id: string) =>
  getJson<SurrogateDatasetDetail>(
    `/api/v1/surrogate/datasets/${encodeURIComponent(id)}`,
    "Unable to load dataset",
  );

export const backfillSurrogateAnchors = (id: string, includeState = false) =>
  postJson<SurrogateDataset>(
    `/api/v1/surrogate/datasets/${encodeURIComponent(id)}/backfill-anchors` +
      (includeState ? "?include_state=true" : ""),
    {},
    includeState ? "Unable to start state anchor backfill" : "Unable to start anchor backfill",
  );

export const predictSurrogate = (body: SurrogatePredictRequest) =>
  postJson<SurrogatePredictResponse>(
    "/api/v1/surrogate/predict",
    body,
    "Surrogate prediction failed",
  );

export function getSurrogateReportUrl(id: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/surrogate/models/${encodeURIComponent(id)}/report.md`,
  );
}

export function getSurrogateModelExportUrl(
  id: string,
  format: "csv" | "json" = "csv",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/surrogate/models/${encodeURIComponent(id)}/export?format=${format}`,
  );
}

export const estimateScreening = (body: ScreeningCreate) =>
  postJson<ScreeningEstimate>(
    "/api/v1/surrogate/screenings/estimate",
    body,
    "Unable to estimate screening",
  );

export const createScreening = (body: ScreeningCreate) =>
  postJson<Screening>(
    "/api/v1/surrogate/screenings",
    body,
    "Unable to create screening",
  );

export const listScreenings = () =>
  getJson<Paged<Screening>>(
    "/api/v1/surrogate/screenings?limit=50",
    "Unable to load screenings",
  );

export const getScreening = (id: string) =>
  getJson<ScreeningDetail>(
    `/api/v1/surrogate/screenings/${encodeURIComponent(id)}`,
    "Unable to load screening",
  );

export const cancelScreening = (id: string) =>
  postJson<Screening>(
    `/api/v1/surrogate/screenings/${encodeURIComponent(id)}/cancel`,
    {},
    "Unable to cancel screening",
  );

function comparisonQuery(ids: string[], baseline?: string | null): string {
  const parameters = new URLSearchParams({ ids: ids.join(",") });
  if (baseline) parameters.set("baseline", baseline);
  return parameters.toString();
}

export const compareGlobalBatches = (
  ids: string[],
  baseline?: string | null,
) =>
  getJson<BatchComparison>(
    `/api/v1/comparisons/global-batches?${comparisonQuery(ids, baseline)}`,
    "Comparison failed",
  );

export function getComparisonExportUrl(
  ids: string[],
  baseline?: string | null,
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/comparisons/global-batches/export?${comparisonQuery(ids, baseline)}`,
  );
}

function simulationComparisonQuery(
  ids: string[],
  options?: {
    baseline?: string | null;
    skinThresholdC?: number;
    coreThresholdC?: number;
    kind?: "timeseries" | "summary" | "json";
  },
): string {
  const parameters = new URLSearchParams({ ids: ids.join(",") });
  if (options?.baseline) parameters.set("baseline", options.baseline);
  if (options?.skinThresholdC != null) {
    parameters.set("skin_threshold_c", String(options.skinThresholdC));
  }
  if (options?.coreThresholdC != null) {
    parameters.set("core_threshold_c", String(options.coreThresholdC));
  }
  if (options?.kind) parameters.set("kind", options.kind);
  return parameters.toString();
}

export const compareSimulations = (
  ids: string[],
  options?: {
    baseline?: string | null;
    skinThresholdC?: number;
    coreThresholdC?: number;
  },
) =>
  getJson<SimulationComparison>(
    `/api/v1/comparisons/simulations?${simulationComparisonQuery(ids, options)}`,
    "Simulation comparison failed",
  );

export function getSimulationComparisonExportUrl(
  ids: string[],
  kind: "timeseries" | "summary" | "json",
  options?: {
    baseline?: string | null;
    skinThresholdC?: number;
    coreThresholdC?: number;
  },
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/comparisons/simulations/export?${simulationComparisonQuery(ids, {
      ...options,
      kind,
    })}`,
  );
}

export function getOptimizationExportUrl(id: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/optimizations/${encodeURIComponent(id)}/export`,
  );
}

import type {
  RobustnessEstimate, RobustnessStudy, RobustnessStudyCreate, RobustnessStudyDetail,
  RobustnessStudyList, VariantPresetCatalog,
} from "@/types/robustness";

export const getVariantPresets = () =>
  getJson<VariantPresetCatalog>("/api/v1/robustness-studies/variant-presets", "Unable to load variant presets");

export const estimateRobustnessStudy = (body: RobustnessStudyCreate) =>
  postJson<RobustnessEstimate>("/api/v1/robustness-studies/estimate", body, "Unable to estimate study");

export const createRobustnessStudy = (body: RobustnessStudyCreate) =>
  postJson<RobustnessStudy>("/api/v1/robustness-studies", body, "Unable to create study");

export const listRobustnessStudies = () =>
  getJson<RobustnessStudyList>("/api/v1/robustness-studies?limit=50", "Unable to load studies");

export const getRobustnessStudy = (id: string) =>
  getJson<RobustnessStudyDetail>(`/api/v1/robustness-studies/${encodeURIComponent(id)}`, "Unable to load study");

export const cancelRobustnessStudy = (id: string) =>
  postJson<RobustnessStudy>(`/api/v1/robustness-studies/${encodeURIComponent(id)}/cancel`, {}, "Unable to cancel study");

export function getRobustnessExportUrl(id: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/robustness-studies/${encodeURIComponent(id)}/export`,
  );
}

import type {
  Atlas,
  AtlasCreate,
  AtlasDetail,
  AtlasEstimate,
  AtlasMaterial,
  AtlasQueryResponse,
  AtlasVerificationComparison,
  AtlasVerificationRecord,
} from "@/types/atlas";

const ATLASES = "/api/v1/surrogate/atlases";
const atlasPath = (id: string, suffix = "") => `${ATLASES}/${encodeURIComponent(id)}${suffix}`;

export const listAtlases = (limit = 50, offset = 0) =>
  getJson<Paged<Atlas>>(`${ATLASES}?limit=${limit}&offset=${offset}`, "Unable to load atlases");

export const getAtlas = (id: string) =>
  getJson<AtlasDetail>(atlasPath(id), "Unable to load atlas");

export const estimateAtlas = (body: AtlasCreate) =>
  postJson<AtlasEstimate>(`${ATLASES}/estimate`, body, "Unable to estimate atlas");

export const createAtlas = (body: AtlasCreate) =>
  postJson<Atlas>(ATLASES, body, "Unable to create atlas");

export const cancelAtlas = (id: string) =>
  postJson<Atlas>(atlasPath(id, "/cancel"), {}, "Unable to cancel atlas");

export const queryAtlas = (id: string, materials: AtlasMaterial[]) =>
  postJson<AtlasQueryResponse>(atlasPath(id, "/query"), { materials }, "Atlas query failed");

/** POST, so it cannot be a plain href like the other exports. */
export async function exportAtlasQuery(
  id: string,
  materials: AtlasMaterial[],
  format: "csv" | "json" = "csv",
): Promise<Blob> {
  const response = await apiFetch(
    `${API_BASE_URL}${atlasPath(id, `/query/export?format=${encodeURIComponent(format)}`)}`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ materials }),
    },
  );
  await ensureOk(response, "Atlas export failed");
  return response.blob();
}

export const verifyAtlasMaterial = (id: string, material: AtlasMaterial, cityIds?: string[]) =>
  postJson<AtlasVerificationRecord>(
    atlasPath(id, "/verify"),
    { material, city_ids: cityIds ?? null },
    "Unable to start physics verification",
  );

export const getAtlasVerification = (id: string, batchId: string) =>
  getJson<AtlasVerificationComparison>(
    atlasPath(id, `/verifications/${encodeURIComponent(batchId)}`),
    "Unable to load verification",
  );

// Stage 22 (ADR 0022): multi-source weather pipeline.
import type {
  CustomSite,
  CustomSiteCreate,
  CustomSiteCreated,
  CustomSiteList,
  WeatherCatalogFilters,
  WeatherCatalogResponse,
  WeatherComparisonCreate,
  WeatherComparisonResponse,
  WeatherPrefetchCreate,
  WeatherPrefetchStatus,
  WeatherPrefetchSubmitted,
  WeatherSourceInfo,
} from "@/types/weather";

const WEATHER = "/api/v1/weather";

export const getWeatherSources = () =>
  getJson<WeatherSourceInfo[]>(`${WEATHER}/sources`, "Unable to load weather sources");

export const getCustomSites = (includeArchived = false) =>
  getJson<CustomSiteList>(
    `${WEATHER}/sites?include_archived=${includeArchived ? "true" : "false"}`,
    "Unable to load custom sites",
  );

export const createCustomSite = (body: CustomSiteCreate) =>
  postJson<CustomSiteCreated>(`${WEATHER}/sites`, body, "Unable to register site");

export async function archiveCustomSite(siteId: string): Promise<CustomSite> {
  const response = await apiFetch(
    `${API_BASE_URL}${WEATHER}/sites/${encodeURIComponent(siteId)}`,
    { method: "DELETE" },
  );
  await ensureOk(response, "Unable to archive site");
  return response.json() as Promise<CustomSite>;
}

export function getWeatherCatalog(filters: WeatherCatalogFilters = {}) {
  const parameters = new URLSearchParams();
  if (filters.cityId) parameters.set("city_id", filters.cityId);
  if (filters.source) parameters.set("source", filters.source);
  const query = parameters.toString();
  return getJson<WeatherCatalogResponse>(
    `${WEATHER}/catalog${query ? `?${query}` : ""}`,
    "Unable to load weather catalog",
  );
}

export const startWeatherPrefetch = (body: WeatherPrefetchCreate) =>
  postJson<WeatherPrefetchSubmitted>(`${WEATHER}/prefetch`, body, "Unable to start prefetch");

export const getWeatherPrefetch = (taskId: string) =>
  getJson<WeatherPrefetchStatus>(
    `${WEATHER}/prefetch/${encodeURIComponent(taskId)}`,
    "Unable to load prefetch status",
  );

export const compareWeatherSources = (body: WeatherComparisonCreate) =>
  postJson<WeatherComparisonResponse>(`${WEATHER}/compare`, body, "Weather source comparison failed");

// Stage 24 (ADR 0024): literature material presets, batch simulation matrix,
// screening raw exports, and on-demand weather refresh.
import type {
  MaterialPresetItem,
  MaterialPresetSeedResponse,
} from "@/types/material";
import type { BatchSimulationSubmitted } from "@/types/simulation";
import type {
  WeatherRefreshConfigResponse,
  WeatherRefreshConfigUpdate,
  WeatherRefreshCreate,
  WeatherRefreshResponse,
  WeatherSourceId,
} from "@/types/weather";

export const getMaterialPresets = () =>
  getJson<MaterialPresetItem[]>(
    "/api/v1/materials/presets",
    "Unable to load literature material presets",
  );

export const seedMaterialPresets = () =>
  postJson<MaterialPresetSeedResponse>(
    "/api/v1/materials/seed-presets",
    {},
    "Unable to seed literature material presets",
  );

export const createSimulationJobBatch = (requests: WeatherSimulationRequest[]) =>
  postJson<BatchSimulationSubmitted>(
    "/api/v1/simulations/jobs/batch",
    { requests },
    "Unable to create batch simulation jobs",
  );

export function getScreeningExportUrl(
  screeningId: string,
  format: "csv" | "json" = "csv",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/surrogate/screenings/${encodeURIComponent(screeningId)}/export?format=${format}`,
  );
}

export const getWeatherRefreshConfig = () =>
  getJson<WeatherRefreshConfigResponse>(
    `${WEATHER}/refresh-config`,
    "Unable to load weather refresh configuration",
  );

export const updateWeatherRefreshConfig = (body: WeatherRefreshConfigUpdate) =>
  putJson<WeatherRefreshConfigResponse>(
    `${WEATHER}/refresh-config`,
    body,
    "Unable to save scheduled weather refresh configuration",
  );

export const triggerWeatherRefresh = (body: WeatherRefreshCreate) =>
  postJson<WeatherRefreshResponse>(
    `${WEATHER}/refresh`,
    body,
    "On-demand weather refresh failed",
  );
```

### File: `frontend/src/lib/api-fetch.ts`
```typescript
/**
 * Centralized optional API access token storage and transport helpers (Stage 37 / ADR 0037).
 *
 * When no token is configured in localStorage or NEXT_PUBLIC_API_ACCESS_TOKEN,
 * `apiFetch` and `withAccessToken` behave as strict pass-throughs with zero
 * header or query-string mutation.
 */

export const API_TOKEN_STORAGE_KEY = "rc_api_access_token";
export const API_TOKEN_CHANGED_EVENT = "rc:api-token-changed";

const listeners = new Set<() => void>();

function readLocalStorageToken(): string {
  if (typeof window === "undefined") {
    return "";
  }
  try {
    return (window.localStorage?.getItem(API_TOKEN_STORAGE_KEY) ?? "").trim();
  } catch {
    return "";
  }
}

export function getStoredApiToken(): string {
  const stored = readLocalStorageToken();
  if (stored) {
    return stored;
  }
  return (process.env.NEXT_PUBLIC_API_ACCESS_TOKEN ?? "").trim();
}

export function hasCustomStoredApiToken(): boolean {
  return readLocalStorageToken().length > 0;
}

export function setStoredApiToken(token: string | null | undefined): void {
  const trimmed = (token ?? "").trim();
  if (typeof window !== "undefined") {
    try {
      if (trimmed) {
        window.localStorage?.setItem(API_TOKEN_STORAGE_KEY, trimmed);
      } else {
        window.localStorage?.removeItem(API_TOKEN_STORAGE_KEY);
      }
      window.dispatchEvent(new CustomEvent(API_TOKEN_CHANGED_EVENT));
    } catch {
      // Ignore storage write failures in restricted environments.
    }
  }
  for (const listener of listeners) {
    listener();
  }
}

export function subscribeApiToken(listener: () => void): () => void {
  listeners.add(listener);
  const onStorage = (event: StorageEvent) => {
    if (event.key === null || event.key === API_TOKEN_STORAGE_KEY) {
      listener();
    }
  };
  if (typeof window !== "undefined") {
    window.addEventListener("storage", onStorage);
  }
  return () => {
    listeners.delete(listener);
    if (typeof window !== "undefined") {
      window.removeEventListener("storage", onStorage);
    }
  };
}

export function withAccessToken(
  url: string,
  explicitToken?: string | null,
): string {
  const token =
    explicitToken !== undefined
      ? (explicitToken ?? "").trim()
      : getStoredApiToken();
  if (!token) {
    return url;
  }

  const hashIndex = url.indexOf("#");
  const base = hashIndex >= 0 ? url.slice(0, hashIndex) : url;
  const hash = hashIndex >= 0 ? url.slice(hashIndex) : "";
  const separator = base.includes("?") ? "&" : "?";
  return `${base}${separator}access_token=${encodeURIComponent(token)}${hash}`;
}

export function mergeAuthHeaders(
  headers?: HeadersInit,
  explicitToken?: string | null,
): Record<string, string> | HeadersInit | undefined {
  const token =
    explicitToken !== undefined
      ? (explicitToken ?? "").trim()
      : getStoredApiToken();
  if (!token) {
    return headers;
  }

  const merged = new Headers(headers ?? undefined);
  if (!merged.has("Authorization")) {
    merged.set("Authorization", `Bearer ${token}`);
  }
  const plain: Record<string, string> = {};
  merged.forEach((value, key) => {
    plain[key] = value;
  });
  return plain;
}

export function apiFetch(
  input: RequestInfo | URL,
  init?: RequestInit,
): Promise<Response> {
  const token = getStoredApiToken();
  if (!token) {
    return init === undefined ? fetch(input) : fetch(input, init);
  }

  const headers = mergeAuthHeaders(init?.headers, token);
  return fetch(input, {
    ...init,
    headers,
  });
}

```

### File: `frontend/src/lib/atlas.ts`
```typescript
import type * as GeoJSON from "geojson";

import { acceptedUses, isUsableModel } from "./screening";
import type {
  AtlasCityPrediction,
  AtlasCreate,
  AtlasMaterial,
  AtlasVerificationComparison,
} from "@/types/atlas";
import type { MetricName } from "@/types/optimization";
import type {
  AggregateRuleFields,
  SurrogateModel,
  TargetPrediction,
} from "@/types/surrogate";

export const MAX_ATLAS_MATERIALS = 8;
export const ATLAS_REQUIRED_TARGET: MetricName = "mean_skin_cooling_c";
export const TERMINAL_ATLAS = new Set<string>(["completed", "failed", "cancelled"]);

export type AtlasMapMetric =
  | "annual_mean_skin_cooling_c"
  | "annual_mean_set_cooling_c"
  | "annual_mean_heat_load_reduction_w_m2"
  | "net_comfort_benefit_degree_hours"
  | "overcooling_degree_hours";

export const ATLAS_METRIC_LABELS: Record<string, string> = {
  annual_mean_skin_cooling_c: "Annual mean skin cooling (°C)",
  annual_mean_set_cooling_c: "Annual mean SET* cooling (°C)",
  adaptation_rate_percent: "Adaptation rate (%)",
  skin_excess_degree_hours_avoided: "Skin °C·h avoided",
  annual_mean_heat_load_reduction_w_m2: "Annual mean heat-load reduction (W/m²)",
  net_comfort_benefit_degree_hours: "All-season net SET* comfort benefit (°C·h)",
  overcooling_degree_hours: "Cool-season overcooling penalty (°C·h)",
};

export const ATLAS_METRIC_UNITS: Record<AtlasMapMetric, string> = {
  annual_mean_skin_cooling_c: "°C",
  annual_mean_set_cooling_c: "°C",
  annual_mean_heat_load_reduction_w_m2: "W/m²",
  net_comfort_benefit_degree_hours: "°C·h",
  overcooling_degree_hours: "°C·h",
};

export function atlasCityMetricPrediction(
  city: AtlasCityPrediction,
  metric: AtlasMapMetric,
): TargetPrediction | null {
  switch (metric) {
    case "annual_mean_set_cooling_c":
      return city.annual_mean_set_cooling_c ?? null;
    case "annual_mean_heat_load_reduction_w_m2":
      return city.annual_mean_heat_load_reduction_w_m2 ?? null;
    case "net_comfort_benefit_degree_hours":
      return city.net_comfort_benefit_degree_hours ?? null;
    case "overcooling_degree_hours":
      return city.overcooling_degree_hours ?? null;
    case "annual_mean_skin_cooling_c":
    default:
      return city.annual_mean_skin_cooling_c ?? null;
  }
}

type ModelLike = Pick<
  SurrogateModel,
  "status" | "accepted" | "accepted_uses" | "stale" | "outdated" | "targets"
>;

/** Same rule as the backend: usable for ranking (or prediction) and predicts skin cooling. */
export function isAtlasCapable(model: ModelLike): boolean {
  const usable = isUsableModel(model, "aggregate") || isUsableModel(model, "ranking");
  return usable && model.targets.includes(ATLAS_REQUIRED_TARGET);
}

export function trustsAggregateValues(
  model: Pick<SurrogateModel, "accepted" | "accepted_uses">,
): boolean {
  const uses = acceptedUses(model);
  return uses.includes("aggregate") || uses.includes("prediction");
}

export type AtlasExposure = Pick<
  AtlasCreate,
  "minimum_air_temperature_c" | "minimum_solar_radiation_w_m2" | "exposure_match_mode"
>;

const AGGREGATE_RULE_FIELDS = [
  ["aggregate_minimum_air_temperature_c", "minimum_air_temperature_c"],
  ["aggregate_minimum_solar_radiation_w_m2", "minimum_solar_radiation_w_m2"],
  ["aggregate_exposure_match_mode", "exposure_match_mode"],
] as const;

export function aggregateRuleMismatch(
  training: AggregateRuleFields | null | undefined,
  request: AtlasExposure,
): (keyof AtlasExposure)[] {
  if (!training) return [];
  return AGGREGATE_RULE_FIELDS
    .filter(([modelField, atlasField]) =>
      modelField in training && training[modelField] !== request[atlasField],
    )
    .map(([, atlasField]) => atlasField);
}

export function exposureFromAggregateRule(
  training: AggregateRuleFields | null | undefined,
  fallback: AtlasExposure,
): AtlasExposure {
  if (!training) return fallback;
  return {
    minimum_air_temperature_c:
      "aggregate_minimum_air_temperature_c" in training
        ? training.aggregate_minimum_air_temperature_c ?? null
        : fallback.minimum_air_temperature_c,
    minimum_solar_radiation_w_m2:
      "aggregate_minimum_solar_radiation_w_m2" in training
        ? training.aggregate_minimum_solar_radiation_w_m2 ?? null
        : fallback.minimum_solar_radiation_w_m2,
    exposure_match_mode:
      training.aggregate_exposure_match_mode ?? fallback.exposure_match_mode,
  };
}

export function describeAggregateRule(
  training: AggregateRuleFields | null | undefined,
): string | null {
  if (!training || !("aggregate_exposure_match_mode" in training)) return null;
  const air = training.aggregate_minimum_air_temperature_c;
  const ghi = training.aggregate_minimum_solar_radiation_w_m2;
  return [
    air == null ? "no air-temperature threshold" : `T_air >= ${air} C`,
    ghi == null ? "no GHI threshold" : `GHI >= ${ghi} W/m2`,
    `match ${training.aggregate_exposure_match_mode}`,
    `limit ${training.aggregate_mae_factor ?? 1} x MAE threshold`,
  ].join(", ");
}

/** Colour domain over non-negative, trusted values. Negative cooling is coloured separately. */
export function coolingDomain(values: Array<number | null | undefined>): [number, number] {
  const finite = values.filter((v): v is number => typeof v === "number" && Number.isFinite(v) && v >= 0);
  if (finite.length === 0) return [0, 1];
  const low = Math.min(...finite);
  const high = Math.max(...finite);
  return high - low < 1e-9 ? [low, low + 1] : [low, high];
}

export function coolingDomainFor(
  cities: AtlasCityPrediction[],
  metric: AtlasMapMetric = "annual_mean_skin_cooling_c",
): [number, number] {
  return coolingDomain(
    cities
      .filter((c) => c.source === "surrogate")
      .map((c) => atlasCityMetricPrediction(c, metric)?.value),
  );
}

export const COOLING_LOW_RGB = [254, 240, 138] as const;
export const COOLING_HIGH_RGB = [30, 64, 175] as const;
export const NEGATIVE_COLOR = "#ef4444";
export const MISSING_COLOR = "#64748b";

export function coolingColor(value: number | null | undefined, domain: [number, number]): string {
  if (typeof value !== "number" || !Number.isFinite(value)) return MISSING_COLOR;
  if (value < 0) return NEGATIVE_COLOR;
  const [low, high] = domain;
  const t = Math.min(1, Math.max(0, (value - low) / (high - low || 1)));
  const rgb = COOLING_LOW_RGB.map((c, i) => Math.round(c + t * (COOLING_HIGH_RGB[i] - c)));
  return `rgb(${rgb[0]}, ${rgb[1]}, ${rgb[2]})`;
}

export function formatInterval(p: TargetPrediction | null | undefined, digits = 2): string {
  if (!p) return "—";
  return `${p.value.toFixed(digits)} [${p.lower.toFixed(digits)}, ${p.upper.toFixed(digits)}]`;
}

export function uniqueLabel(existing: string[], stem: string): string {
  if (!existing.includes(stem)) return stem;
  let n = 2;
  while (existing.includes(`${stem} ${n}`)) n += 1;
  return `${stem} ${n}`;
}

export function duplicateLabels(materials: AtlasMaterial[]): string[] {
  const seen = new Set<string>();
  const duplicates = new Set<string>();
  for (const { label } of materials) {
    const key = label.trim();
    if (seen.has(key)) duplicates.add(key);
    seen.add(key);
  }
  return [...duplicates];
}

/** GeoJSON for MapLibre. Styling is precomputed per feature so the layer needs no domain-dependent expressions. */
export function toFeatureCollection(
  cities: AtlasCityPrediction[],
  metric: AtlasMapMetric = "annual_mean_skin_cooling_c",
): GeoJSON.FeatureCollection<GeoJSON.Point> {
  const domain = coolingDomainFor(cities, metric);
  return {
    type: "FeatureCollection",
    features: cities.map((city) => {
      const trusted = city.source === "surrogate";
      const skin = city.annual_mean_skin_cooling_c;
      const setCool = city.annual_mean_set_cooling_c ?? null;
      const heatLoad = city.annual_mean_heat_load_reduction_w_m2 ?? null;
      const netComfort = city.net_comfort_benefit_degree_hours ?? null;
      const overcool = city.overcooling_degree_hours ?? null;
      const active = atlasCityMetricPrediction(city, metric);
      return {
        type: "Feature",
        geometry: { type: "Point", coordinates: [city.longitude, city.latitude] },
        properties: {
          city_id: city.city_id,
          city_name: city.city_name,
          country: city.country,
          source: city.source,
          value: active?.value ?? null,
          lower: active?.lower ?? null,
          upper: active?.upper ?? null,
          skin_value: skin?.value ?? null,
          skin_lower: skin?.lower ?? null,
          skin_upper: skin?.upper ?? null,
          set_value: setCool?.value ?? null,
          set_lower: setCool?.lower ?? null,
          set_upper: setCool?.upper ?? null,
          heat_load_value: heatLoad?.value ?? null,
          net_comfort_value: netComfort?.value ?? null,
          overcooling_value: overcool?.value ?? null,
          adaptation_rate_percent: city.adaptation_rate_percent,
          in_domain_share: city.in_domain_share,
          rank: city.rank,
          color: trusted ? coolingColor(active?.value, domain) : "#ffffff",
          opacity: trusted ? 0.9 : 0,
          stroke: trusted ? "#ffffff" : "#f59e0b",
          stroke_width: trusted ? 1 : 2.5,
        },
      };
    }),
  };
}

export function isGridCityId(cityId: string): boolean {
  return cityId.trim().toLowerCase().startsWith("grid_");
}

/** Rectangular GeoJSON Polygon cells for Stage 34 Gridded Land Atlases. */
export function toGridCellFeatureCollection(
  cities: AtlasCityPrediction[],
  resolutionDeg: number,
  metric: AtlasMapMetric = "annual_mean_skin_cooling_c",
): GeoJSON.FeatureCollection<GeoJSON.Polygon> {
  const domain = coolingDomainFor(cities, metric);
  const half = Math.max(0.25, resolutionDeg / 2);
  return {
    type: "FeatureCollection",
    features: cities.map((city) => {
      const trusted = city.source === "surrogate";
      const skin = city.annual_mean_skin_cooling_c;
      const setCool = city.annual_mean_set_cooling_c ?? null;
      const heatLoad = city.annual_mean_heat_load_reduction_w_m2 ?? null;
      const netComfort = city.net_comfort_benefit_degree_hours ?? null;
      const overcool = city.overcooling_degree_hours ?? null;
      const active = atlasCityMetricPrediction(city, metric);
      const west = Math.max(-180, city.longitude - half);
      const east = Math.min(180, city.longitude + half);
      const south = Math.max(-85, city.latitude - half);
      const north = Math.min(85, city.latitude + half);
      return {
        type: "Feature",
        geometry: {
          type: "Polygon",
          coordinates: [
            [
              [west, south],
              [east, south],
              [east, north],
              [west, north],
              [west, south],
            ],
          ],
        },
        properties: {
          city_id: city.city_id,
          city_name: city.city_name,
          country: city.country,
          source: city.source,
          center_lng: city.longitude,
          center_lat: city.latitude,
          value: active?.value ?? null,
          lower: active?.lower ?? null,
          upper: active?.upper ?? null,
          skin_value: skin?.value ?? null,
          skin_lower: skin?.lower ?? null,
          skin_upper: skin?.upper ?? null,
          set_value: setCool?.value ?? null,
          set_lower: setCool?.lower ?? null,
          set_upper: setCool?.upper ?? null,
          heat_load_value: heatLoad?.value ?? null,
          net_comfort_value: netComfort?.value ?? null,
          overcooling_value: overcool?.value ?? null,
          adaptation_rate_percent: city.adaptation_rate_percent,
          in_domain_share: city.in_domain_share,
          rank: city.rank,
          color: trusted ? coolingColor(active?.value, domain) : "#64748b",
          fill_opacity: trusted ? 0.72 : 0.28,
          stroke: trusted ? "rgba(255,255,255,0.45)" : "#f59e0b",
          stroke_width: trusted ? 0.8 : 1.8,
          physics_required: !trusted,
        },
      };
    }),
  };
}

export function downloadBlob(blob: Blob, filename: string): void {
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  link.click();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export type VerificationVerdict = "passed" | "failed" | "provisional" | "not_evaluated";

const FINISHED_BATCH = new Set(["completed", "partial_completed"]);

export function verificationVerdict(
  comparison: Pick<AtlasVerificationComparison, "passed" | "batch_status">,
): VerificationVerdict {
  if (comparison.passed === true) return "passed";
  if (comparison.passed === false) return "failed";
  return FINISHED_BATCH.has(comparison.batch_status) ? "not_evaluated" : "provisional";
}

export const VERDICT_LABELS: Record<VerificationVerdict, string> = {
  passed: "PASSED",
  failed: "FAILED",
  provisional: "PROVISIONAL",
  not_evaluated: "not evaluated",
};
```

### File: `frontend/src/lib/canonical-cases.ts`
```typescript
/**
 * Stage 25 & 26 (ADR 0025, ADR 0026): Canonical case studies, four-climate benchmark
 * scenes, and full multi-band / two-zone optical URL handoffs defined directly from
 * sysetm_requirement.md sections 2, 3, 4.1, 4.2, 4.4, and 6.
 */
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS, withElevationPressure } from "@/lib/environment-assumptions";
import { checkSpectralEmissivity } from "@/lib/planck";
import type { OptimizationCreate } from "@/types/optimization";
import type {
  EnvironmentInput,
  MaterialInput,
  PersonInput,
  WeatherSimulationRequest,
} from "@/types/simulation";
import type { SurrogateModelContext } from "@/types/surrogate";

export const FOUR_TYPICAL_CLIMATE_CITIES = [
  "guangzhou",
  "singapore",
  "dubai",
  "lhasa",
] as const;

/** Stage 26 (ADR 0026): elevation threshold (m) prompting ISA hypobaric correction. */
export const HIGH_ALTITUDE_PRESSURE_THRESHOLD_M = 1000;

export type WeatherCaseId =
  | "dubai_2h_walk"
  | "four_climates_matrix"
  | "lhasa_plateau_altitude"
  | "custom";

export type OptimizationCaseId = "guangzhou_august";

export type RepresentativeClimateScene = {
  cityId: string;
  cityName: string;
  climateLabel: string;
  elevationM: number;
  /** Representative summer solar noon altitude angle (deg) for opt-in f_p(γ) preview (Stage 29). */
  representativeSolarAltitudeDeg: number;
  environment: EnvironmentInput;
};

export const FOUR_REPRESENTATIVE_CLIMATE_SCENES: readonly RepresentativeClimateScene[] = [
  {
    cityId: "guangzhou",
    cityName: "Guangzhou",
    climateLabel: "Hot-Humid Subtropical",
    elevationM: 21,
    representativeSolarAltitudeDeg: 81,
    environment: {
      air_temperature_c: 35.0,
      mean_radiant_temperature_c: 47.0,
      sky_temperature_c: 24.5,
      relative_humidity_percent: 72,
      wind_speed_m_s: 1.4,
      solar_radiation_w_m2: 860,
      direct_normal_irradiance_w_m2: 620,
      diffuse_horizontal_irradiance_w_m2: 260,
      ground_albedo: 0.2,
      sky_view_factor: 0.5,
      zone_view_separation: 0.5,
      atmospheric_pressure_pa: null,
    },
  },
  {
    cityId: "singapore",
    cityName: "Singapore",
    climateLabel: "Equatorial Humid",
    elevationM: 15,
    representativeSolarAltitudeDeg: 68,
    environment: {
      air_temperature_c: 32.5,
      mean_radiant_temperature_c: 44.5,
      sky_temperature_c: 23.0,
      relative_humidity_percent: 78,
      wind_speed_m_s: 1.6,
      solar_radiation_w_m2: 830,
      direct_normal_irradiance_w_m2: 560,
      diffuse_horizontal_irradiance_w_m2: 290,
      ground_albedo: 0.2,
      sky_view_factor: 0.5,
      zone_view_separation: 0.5,
      atmospheric_pressure_pa: null,
    },
  },
  {
    cityId: "dubai",
    cityName: "Dubai",
    climateLabel: "Hot-Arid High-Radiation",
    elevationM: 16,
    representativeSolarAltitudeDeg: 85,
    environment: {
      air_temperature_c: 41.5,
      mean_radiant_temperature_c: 56.0,
      sky_temperature_c: 22.0,
      relative_humidity_percent: 26,
      wind_speed_m_s: 2.1,
      solar_radiation_w_m2: 980,
      direct_normal_irradiance_w_m2: 840,
      diffuse_horizontal_irradiance_w_m2: 160,
      ground_albedo: 0.25,
      sky_view_factor: 0.5,
      zone_view_separation: 0.5,
      atmospheric_pressure_pa: null,
    },
  },
  {
    cityId: "lhasa",
    cityName: "Lhasa",
    climateLabel: "High-Altitude Plateau (3650 m)",
    elevationM: 3650,
    representativeSolarAltitudeDeg: 80,
    environment: {
      air_temperature_c: 24.5,
      mean_radiant_temperature_c: 41.0,
      sky_temperature_c: -2.0,
      relative_humidity_percent: 32,
      wind_speed_m_s: 2.2,
      solar_radiation_w_m2: 1080,
      direct_normal_irradiance_w_m2: 960,
      diffuse_horizontal_irradiance_w_m2: 140,
      ground_albedo: 0.22,
      sky_view_factor: 0.5,
      zone_view_separation: 0.5,
      atmospheric_pressure_pa: 64504.14,
    },
  },
];

export const DEFAULT_DEMO_PERSON: PersonInput = {
  met: 2.6,
  walking_speed_m_s: 1.1,
  body_mass_kg: 70,
  body_surface_area_m2: 1.8,
  initial_core_temperature_c: 36.8,
  initial_skin_temperature_c: 33.7,
  position: "standing",
};

export const DEFAULT_DEMO_CONTROL_MATERIAL: MaterialInput = {
  name: "Conventional Summer Shirt",
  clothing_insulation_clo: 0.5,
  clothing_area_factor: null,
  evaporative_resistance_m2pa_w: null,
  solar_reflectance: 0.35,
  solar_transmittance: 0.0,
  infrared_emissivity: 0.9,
  infrared_transmittance: 0.0,
  projected_solar_area_factor: 0.25,
};

export const DEFAULT_DEMO_RC_MATERIAL: MaterialInput = {
  name: "TiO2-PLA / PTFE Metafabric",
  clothing_insulation_clo: 0.4,
  clothing_area_factor: null,
  evaporative_resistance_m2pa_w: null,
  solar_reflectance: 0.92,
  solar_transmittance: 0.0,
  infrared_emissivity: 0.95,
  infrared_transmittance: 0.0,
  projected_solar_area_factor: 0.25,
};

export type CanonicalCaseCard = {
  id: string;
  badge: string;
  title: string;
  subtitle: string;
  href: string;
  highlights: string[];
};

export const CANONICAL_CASE_CARDS: readonly CanonicalCaseCard[] = [
  {
    id: "dubai_2h_walk",
    badge: "Forward Transient (§4.2)",
    title: "Dubai Summer Noon 2-Hour Street Walk",
    subtitle: "Hot-arid extreme solar load (met = 2.6, v_walk = 1.1 m/s, 120 min)",
    href: "/simulations/weather?case=dubai_2h_walk",
    highlights: ["ERA5 hourly DNI/DHI + ground balance", "Core/skin/SET* & heat-flux breakdown"],
  },
  {
    id: "guangzhou_august",
    badge: "Inverse Optimization (§4.4)",
    title: "Guangzhou August Minimum Optical Requirement Search",
    subtitle: "Minimum solar reflectance & IR emissivity keeping skin excess <= 0.5 °C·h",
    href: "/optimizations/new?case=guangzhou_august",
    highlights: ["Minimize material demand subject to thermal safety", "2D (rho_sol, eps_LW) requirement map"],
  },
  {
    id: "four_climates_matrix",
    badge: "4-Climate Batch (§4.1)",
    title: "Four Typical Climates Comparative Matrix",
    subtitle: "Guangzhou · Singapore · Dubai · Lhasa synchronized 2-hour batch run",
    href: "/simulations/weather?case=four_climates_matrix",
    highlights: ["Hot-humid vs equatorial vs hot-arid vs 3650 m plateau", "1-click multi-run trajectory overlay"],
  },
  {
    id: "lhasa_plateau_altitude",
    badge: "High-Altitude Physics (§1, §4.1)",
    title: "Lhasa 3650 m Hypobaric Solar Exposure",
    subtitle: "ISA barometric pressure (64.5 kPa) convection & Lewis relation correction",
    href: "/simulations/weather?case=lhasa_plateau_altitude",
    highlights: ["(P/P0)^0.55 reduced air convection", "Enhanced hypobaric sweat evaporation"],
  },
];

export type MaterialQueryOverrides = {
  city?: string | null;
  name?: string | null;
  rho?: string | null;
  eps?: string | null;
  clo?: string | null;
  re?: string | null;
  tau_sol?: string | null;
  tau_ir?: string | null;
  eps_w?: string | null;
  eps_g?: string | null;
};

export function buildCustomMaterialQuery(
  caseId: WeatherCaseId,
  material: Pick<
    MaterialInput,
    | "name"
    | "solar_reflectance"
    | "solar_transmittance"
    | "infrared_emissivity"
    | "infrared_transmittance"
    | "infrared_emissivity_window"
    | "infrared_emissivity_ground_facing"
    | "clothing_insulation_clo"
    | "evaporative_resistance_m2pa_w"
  >,
  cityId?: string,
): string {
  const params = new URLSearchParams({
    case: caseId,
    name: material.name,
    rho: String(material.solar_reflectance),
    eps: String(material.infrared_emissivity),
    clo: String(material.clothing_insulation_clo),
  });
  if (material.evaporative_resistance_m2pa_w != null) {
    params.set("re", String(material.evaporative_resistance_m2pa_w));
  }
  if ((material.solar_transmittance ?? 0) > 0) {
    params.set("tau_sol", String(material.solar_transmittance));
  }
  if ((material.infrared_transmittance ?? 0) > 0) {
    params.set("tau_ir", String(material.infrared_transmittance));
  }
  if (material.infrared_emissivity_window != null) {
    params.set("eps_w", String(material.infrared_emissivity_window));
  }
  if (material.infrared_emissivity_ground_facing != null) {
    params.set("eps_g", String(material.infrared_emissivity_ground_facing));
  }
  if (cityId) {
    params.set("city", cityId);
  }
  return `/simulations/weather?${params.toString()}`;
}

/**
 * Stage 27 (ADR 0027): Closed-loop URL builder handing off a virtual garment from
 * Home `/` (or any material workbench) directly into `/global-analysis` multi-city
 * annual/seasonal climate adaptation evaluation.
 */
export function buildGlobalAnalysisMaterialQuery(
  material: Pick<
    MaterialInput,
    | "name"
    | "solar_reflectance"
    | "solar_transmittance"
    | "infrared_emissivity"
    | "infrared_transmittance"
    | "infrared_emissivity_window"
    | "infrared_emissivity_ground_facing"
    | "clothing_insulation_clo"
    | "evaporative_resistance_m2pa_w"
  >,
  caseMode: "all_cities" | "four_climates" = "all_cities",
): string {
  const params = new URLSearchParams({
    case: caseMode,
    name: material.name,
    rho: String(material.solar_reflectance),
    eps: String(material.infrared_emissivity),
    clo: String(material.clothing_insulation_clo),
  });
  if (material.evaporative_resistance_m2pa_w != null) {
    params.set("re", String(material.evaporative_resistance_m2pa_w));
  }
  if ((material.solar_transmittance ?? 0) > 0) {
    params.set("tau_sol", String(material.solar_transmittance));
  }
  if ((material.infrared_transmittance ?? 0) > 0) {
    params.set("tau_ir", String(material.infrared_transmittance));
  }
  if (material.infrared_emissivity_window != null) {
    params.set("eps_w", String(material.infrared_emissivity_window));
  }
  if (material.infrared_emissivity_ground_facing != null) {
    params.set("eps_g", String(material.infrared_emissivity_ground_facing));
  }
  return `/global-analysis?${params.toString()}`;
}

export type UnmodeledAtlasDiff = {
  field: string;
  label: string;
  candidateValue: string;
  atlasFixedValue: string;
  criticalOptics: boolean;
};

/**
 * Stage 27 (ADR 0027): Detect candidate textile parameters that the selected
 * Climate Atlas surrogate model did NOT vary during training, preventing silent
 * truncation of IR-transparent (NanoPE tau_IR=0.80), selective window, two-zone,
 * or custom thermal/evaporative resistance properties.
 */
export function unmodeledAtlasDifferences(
  candidate: MaterialInput,
  context: Pick<SurrogateModelContext, "base_material" | "variables"> | null,
): UnmodeledAtlasDiff[] {
  if (!context) return [];
  const varied = new Set<string>(context.variables.map((v) => v.name));
  const base = context.base_material;
  const diffs: UnmodeledAtlasDiff[] = [];

  const candTauIr = candidate.infrared_transmittance ?? 0;
  const baseTauIr = base.infrared_transmittance ?? 0;
  if (!varied.has("infrared_transmittance") && Math.abs(candTauIr - baseTauIr) > 0.02) {
    diffs.push({
      field: "infrared_transmittance",
      label: "IR transmittance (τ_IR)",
      candidateValue: candTauIr.toFixed(2),
      atlasFixedValue: baseTauIr.toFixed(2),
      criticalOptics: true,
    });
  }

  const candTauSol = candidate.solar_transmittance ?? 0;
  const baseTauSol = base.solar_transmittance ?? 0;
  if (!varied.has("solar_transmittance") && Math.abs(candTauSol - baseTauSol) > 0.02) {
    diffs.push({
      field: "solar_transmittance",
      label: "Solar transmittance (τ_sol)",
      candidateValue: candTauSol.toFixed(2),
      atlasFixedValue: baseTauSol.toFixed(2),
      criticalOptics: true,
    });
  }

  const candSelective =
    candidate.infrared_emissivity_window != null &&
    Math.abs(candidate.infrared_emissivity_window - candidate.infrared_emissivity) > 0.01;
  const baseSelective =
    base.infrared_emissivity_window != null &&
    Math.abs(base.infrared_emissivity_window - base.infrared_emissivity) > 0.01;
  const modelsSelective =
    varied.has("infrared_emissivity_window") ||
    varied.has("infrared_emissivity_outside_window");
  if (!modelsSelective && (candSelective || baseSelective)) {
    const cWin = candidate.infrared_emissivity_window ?? candidate.infrared_emissivity;
    const bWin = base.infrared_emissivity_window ?? base.infrared_emissivity;
    if (Math.abs(cWin - bWin) > 0.01 || candSelective !== baseSelective) {
      diffs.push({
        field: "infrared_emissivity_window",
        label: "Selective 8–13 µm window (ε_W)",
        candidateValue: candSelective ? `${cWin.toFixed(2)} (selective)` : "gray",
        atlasFixedValue: baseSelective ? `${bWin.toFixed(2)} (selective)` : "gray (= ε)",
        criticalOptics: true,
      });
    }
  }

  const candGround = candidate.infrared_emissivity_ground_facing;
  const baseGround = base.infrared_emissivity_ground_facing;
  if (
    !varied.has("infrared_emissivity_ground_facing") &&
    (candGround != null || baseGround != null) &&
    Math.abs((candGround ?? candidate.infrared_emissivity) - (baseGround ?? base.infrared_emissivity)) > 0.02
  ) {
    diffs.push({
      field: "infrared_emissivity_ground_facing",
      label: "Ground-facing zone (ε_ground)",
      candidateValue: candGround != null ? candGround.toFixed(2) : "uniform",
      atlasFixedValue: baseGround != null ? baseGround.toFixed(2) : "uniform",
      criticalOptics: true,
    });
  }

  if (
    !varied.has("clothing_insulation_clo") &&
    Math.abs(candidate.clothing_insulation_clo - base.clothing_insulation_clo) > 0.02
  ) {
    diffs.push({
      field: "clothing_insulation_clo",
      label: "Thermal insulation (I_cl)",
      candidateValue: `${candidate.clothing_insulation_clo.toFixed(2)} clo`,
      atlasFixedValue: `${base.clothing_insulation_clo.toFixed(2)} clo`,
      criticalOptics: false,
    });
  }

  if (
    !varied.has("evaporative_resistance_m2pa_w") &&
    (candidate.evaporative_resistance_m2pa_w != null || base.evaporative_resistance_m2pa_w != null) &&
    candidate.evaporative_resistance_m2pa_w !== base.evaporative_resistance_m2pa_w
  ) {
    diffs.push({
      field: "evaporative_resistance_m2pa_w",
      label: "Evaporative resistance (Re,cl)",
      candidateValue:
        candidate.evaporative_resistance_m2pa_w != null
          ? `${candidate.evaporative_resistance_m2pa_w.toFixed(1)} m²·Pa/W`
          : "derived from clo",
      atlasFixedValue:
        base.evaporative_resistance_m2pa_w != null
          ? `${base.evaporative_resistance_m2pa_w.toFixed(1)} m²·Pa/W`
          : "derived from clo",
      criticalOptics: false,
    });
  }

  return diffs;
}

function clampFloat(raw: string | null | undefined, min: number, max: number): number | null {
  if (raw == null || raw.trim() === "") return null;
  const parsed = Number(raw);
  if (!Number.isFinite(parsed)) return null;
  return Math.min(max, Math.max(min, parsed));
}

export function applyMaterialOverridesFromParams(
  base: MaterialInput,
  params: MaterialQueryOverrides,
): MaterialInput {
  const tauSolParam = clampFloat(params.tau_sol, 0, 1);
  const tauIrParam = clampFloat(params.tau_ir, 0, 1);
  const tauSol = tauSolParam !== null ? tauSolParam : (base.solar_transmittance ?? 0);
  const tauIr = tauIrParam !== null ? tauIrParam : (base.infrared_transmittance ?? 0);

  const rho = clampFloat(params.rho, 0, 1);
  const eps = clampFloat(params.eps, 0, 1);
  const clo = clampFloat(params.clo, 0, 5);
  const re = clampFloat(params.re, 0, 1000);
  const epsWParam = clampFloat(params.eps_w, 0, 1);
  const epsGParam = clampFloat(params.eps_g, 0, 1);

  const maxRho = Math.max(0, 1 - tauSol);
  const maxEps = Math.max(0, 1 - tauIr);
  const resolvedRho = rho !== null ? Math.min(rho, maxRho) : Math.min(base.solar_reflectance, maxRho);
  const resolvedEps = eps !== null ? Math.min(eps, maxEps) : Math.min(base.infrared_emissivity, maxEps);

  let resolvedEpsW: number | null = null;
  if (epsWParam !== null) {
    const candidateW = Math.min(epsWParam, maxEps);
    if (checkSpectralEmissivity(resolvedEps, candidateW, tauIr).error === null) {
      resolvedEpsW = candidateW;
    }
  }

  const resolvedEpsG =
    epsGParam !== null
      ? Math.min(epsGParam, maxEps)
      : base.infrared_emissivity_ground_facing != null
        ? Math.min(base.infrared_emissivity_ground_facing, maxEps)
        : null;

  return {
    ...base,
    name: params.name?.trim() ? params.name.trim().slice(0, 100) : base.name,
    solar_reflectance: resolvedRho,
    solar_transmittance: tauSol,
    infrared_emissivity: resolvedEps,
    infrared_transmittance: tauIr,
    clothing_insulation_clo: clo !== null ? clo : base.clothing_insulation_clo,
    evaporative_resistance_m2pa_w:
      re !== null ? re : base.evaporative_resistance_m2pa_w ?? null,
    infrared_emissivity_window: resolvedEpsW,
    infrared_emissivity_ground_facing: resolvedEpsG,
    material_version_id: null,
  };
}

export function applyWeatherCanonicalCase(
  base: WeatherSimulationRequest,
  caseId: string,
  overrides?: MaterialQueryOverrides,
): {
  request: WeatherSimulationRequest;
  mode: "single" | "batch_cities";
  batchCities?: string[];
  banner: string;
} | null {
  const rcMaterial = applyMaterialOverridesFromParams(DEFAULT_DEMO_RC_MATERIAL, overrides ?? {});

  if (caseId === "dubai_2h_walk") {
    return {
      mode: "single",
      request: {
        ...base,
        city_id: "dubai",
        start_time_local: "2023-07-15T12:00",
        duration_minutes: 120,
        output_interval_minutes: 1,
        person: { ...DEFAULT_DEMO_PERSON },
        control_material: { ...DEFAULT_DEMO_CONTROL_MATERIAL },
        rc_material: rcMaterial,
        environment_assumptions: { ...DEFAULT_ENVIRONMENT_ASSUMPTIONS },
      },
      banner:
        'Loaded canonical case: "Dubai Summer Noon 2-Hour Street Walk" (met = 2.6, walking_speed = 1.1 m/s). Submit to compute 2-hour transient curves.',
    };
  }

  if (caseId === "four_climates_matrix") {
    return {
      mode: "batch_cities",
      batchCities: [...FOUR_TYPICAL_CLIMATE_CITIES],
      request: {
        ...base,
        city_id: "dubai",
        start_time_local: "2023-07-15T12:00",
        duration_minutes: 120,
        output_interval_minutes: 2,
        person: { ...DEFAULT_DEMO_PERSON },
        control_material: { ...DEFAULT_DEMO_CONTROL_MATERIAL },
        rc_material: rcMaterial,
        environment_assumptions: withElevationPressure(DEFAULT_ENVIRONMENT_ASSUMPTIONS, true),
      },
      banner:
        'Loaded canonical case: "Four Typical Climates Matrix" (Guangzhou, Singapore, Dubai, Lhasa with ISA elevation pressure enabled). Dispatch to compare all four climates.',
    };
  }

  if (caseId === "lhasa_plateau_altitude") {
    return {
      mode: "single",
      request: {
        ...base,
        city_id: "lhasa",
        start_time_local: "2023-07-15T13:00",
        duration_minutes: 120,
        output_interval_minutes: 1,
        person: { ...DEFAULT_DEMO_PERSON },
        control_material: { ...DEFAULT_DEMO_CONTROL_MATERIAL },
        rc_material: rcMaterial,
        environment_assumptions: withElevationPressure(DEFAULT_ENVIRONMENT_ASSUMPTIONS, true),
      },
      banner:
        'Loaded canonical case: "Lhasa 3650 m High-Altitude Plateau Solar Exposure" with ISA barometric pressure correction (P ~= 64.5 kPa).',
    };
  }

  if (caseId === "custom") {
    const cityId = overrides?.city?.trim().toLowerCase() || base.city_id;
    return {
      mode: "single",
      request: {
        ...base,
        city_id: cityId,
        start_time_local: "2023-07-15T12:00",
        duration_minutes: 120,
        person: { ...DEFAULT_DEMO_PERSON },
        control_material: { ...DEFAULT_DEMO_CONTROL_MATERIAL },
        rc_material: rcMaterial,
        environment_assumptions:
          cityId === "lhasa"
            ? withElevationPressure(DEFAULT_ENVIRONMENT_ASSUMPTIONS, true)
            : { ...DEFAULT_ENVIRONMENT_ASSUMPTIONS },
      },
      banner: `Closed-loop handoff from Home Workbench ("${rcMaterial.name}", rho=${rcMaterial.solar_reflectance}, eps=${rcMaterial.infrared_emissivity}, clo=${rcMaterial.clothing_insulation_clo}).`,
    };
  }

  return null;
}

export function applyOptimizationCanonicalCase(
  base: OptimizationCreate,
  caseId: string,
): { request: OptimizationCreate; banner: string } | null {
  if (caseId === "guangzhou_august") {
    return {
      request: {
        ...base,
        name: "Guangzhou August minimum optical requirement search",
        city_id: "guangzhou",
        year: 2023,
        months: [8],
        sample_days_per_month: 3,
        local_start_hour: 12,
        duration_minutes: 120,
        output_interval_minutes: 5,
        skin_threshold_c: 35.0,
        core_threshold_c: 38.0,
        objective: { metric: "material_demand", sense: "minimize" },
        constraints: [
          {
            metric: "skin_excess_degree_hours",
            operator: "<=",
            threshold: 0.5,
            scale: null,
          },
          {
            metric: "peak_core_temperature_c",
            operator: "<=",
            threshold: 38.0,
            scale: null,
          },
        ],
        requirement_map: {
          x_variable: "solar_reflectance",
          y_variable: "infrared_emissivity",
          resolution: 11,
        },
      },
      banner:
        'Loaded canonical inverse-design case (§4.4): "Guangzhou August Minimum Optical Requirement Search" — minimizes material manufacturing demand subject to skin excess <= 0.5 °C·h and peak core <= 38.0 °C.',
    };
  }
  return null;
}

```

### File: `frontend/src/lib/checkpoint-cells.ts`
```typescript
import type { GlobalCityStatus } from "@/types/global-batch";

export type CheckpointCellState = "outside" | "checkpointed" | "running" | "pending";

export type CheckpointCell = {
  month: number;
  state: CheckpointCellState;
};

/**
 * Contiguous execution order of months in [startMonth, endMonth], supporting
 * cross-year Southern Hemisphere seasonal spans when startMonth > endMonth (e.g. 12..2 -> [12, 1, 2]).
 */
export function orderedBatchMonths(startMonth: number, endMonth: number): number[] {
  const s = Math.min(12, Math.max(1, Math.trunc(startMonth)));
  const e = Math.min(12, Math.max(1, Math.trunc(endMonth)));
  if (s <= e) {
    return Array.from({ length: e - s + 1 }, (_, i) => s + i);
  }
  const tail = Array.from({ length: 12 - s + 1 }, (_, i) => s + i);
  const head = Array.from({ length: e }, (_, i) => i + 1);
  return [...tail, ...head];
}

export function isMonthInWindow(month: number, startMonth: number, endMonth: number): boolean {
  if (startMonth <= endMonth) {
    return month >= startMonth && month <= endMonth;
  }
  return month >= startMonth || month <= endMonth;
}

/**
 * Twelve cells, one per calendar month. Months outside [startMonth, endMonth]
 * (including cross-year spans where startMonth > endMonth) are "outside";
 * months with a durable checkpoint are "checkpointed"; for a running city the
 * first missing month in execution order is "running"; the rest are "pending".
 */
export function buildCheckpointCells(
  startMonth: number,
  endMonth: number,
  checkpointMonths: readonly number[],
  status: GlobalCityStatus | string,
): CheckpointCell[] {
  const done = new Set(checkpointMonths);
  const executionOrder = orderedBatchMonths(startMonth, endMonth);
  const runningMonth =
    status === "running" ? (executionOrder.find((m) => !done.has(m)) ?? null) : null;

  return Array.from({ length: 12 }, (_, index) => {
    const month = index + 1;

    if (!isMonthInWindow(month, startMonth, endMonth)) {
      return { month, state: "outside" as const };
    }
    if (done.has(month)) {
      return { month, state: "checkpointed" as const };
    }
    if (runningMonth === month) {
      return { month, state: "running" as const };
    }
    return { month, state: "pending" as const };
  });
}

export function monthsFromCheckpoint(
  checkpointMonths: readonly number[],
  resumedFromCheckpoint: boolean,
  completedMonthCount: number,
): { restored: number; computed: number } {
  if (!resumedFromCheckpoint) return { restored: 0, computed: completedMonthCount };
  const restored = Math.min(checkpointMonths.length, completedMonthCount);
  return { restored, computed: Math.max(0, completedMonthCount - restored) };
}
```

### File: `frontend/src/lib/client-export.ts`
```typescript
/**
 * Stage 24, 25 & 26 (ADR 0024, ADR 0025, ADR 0026): pure client-side CSV and JSON
 * serializers plus browser file-download helper for interactive views without
 * server-persisted job IDs (/, /simulations/new, /surrogate/sweep, /weather,
 * /weather/compare, /benchmarks/gagge).
 */
import type { GaggeBenchmarkResponse } from "@/types/benchmark";
import type { MetricName } from "@/types/optimization";
import type {
  MaterialInput,
  SimulationResponse,
  WeatherTimeSeries,
} from "@/types/simulation";
import type { MaterialPrediction } from "@/types/surrogate";
import type { WeatherComparisonResponse } from "@/types/weather";

export type FourClimatePreviewExportRow = {
  cityId: string;
  cityName: string;
  climateLabel: string;
  elevationM: number;
  meanSkinCoolingC: number;
  finalSkinCoolingC: number;
  finalCoreCoolingC: number;
  setReductionC: number | null;
  excessAvoidedDegHours: number | null;
};

function csvCell(value: unknown): string {
  if (value === null || value === undefined) return "";
  const text = String(value);
  if (/[",\n\r]/.test(text)) {
    return `"${text.replace(/"/g, '""')}"`;
  }
  return text;
}

export function encodeCsv(headers: string[], rows: unknown[][]): string {
  const lines = [headers.map(csvCell).join(",")];
  for (const row of rows) {
    lines.push(row.map(csvCell).join(","));
  }
  return `${lines.join("\n")}\n`;
}

export function triggerTextDownload(
  filename: string,
  content: string,
  mimeType: "text/csv;charset=utf-8" | "application/json;charset=utf-8",
): void {
  if (typeof window === "undefined" || typeof document === "undefined") return;
  const bomPrefixed = mimeType.startsWith("text/csv") ? `\uFEFF${content}` : content;
  const blob = new Blob([bomPrefixed], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const anchor = document.createElement("a");
  anchor.href = url;
  anchor.download = filename;
  document.body.appendChild(anchor);
  anchor.click();
  document.body.removeChild(anchor);
  URL.revokeObjectURL(url);
}

/** Serialize constant-environment SimulationResponse (/simulations/new) to CSV. */
export function simulationResponseToCsv(result: SimulationResponse): string {
  const headers = [
    "minute",
    "control_core_temperature_c",
    "control_skin_temperature_c",
    "rc_core_temperature_c",
    "rc_skin_temperature_c",
    "control_convection_w_m2",
    "rc_convection_w_m2",
    "control_longwave_w_m2",
    "rc_longwave_w_m2",
    "control_evaporation_w_m2",
    "rc_evaporation_w_m2",
    "control_absorbed_solar_w_m2",
    "rc_absorbed_solar_w_m2",
    "control_skin_wettedness",
    "rc_skin_wettedness",
    "control_clothing_surface_temperature_c",
    "rc_clothing_surface_temperature_c",
    "control_set_temperature_c",
    "rc_set_temperature_c",
    "control_thermal_sensation",
    "rc_thermal_sensation",
    "control_thermal_discomfort",
    "rc_thermal_discomfort",
    "control_cumulative_skin_excess_degree_hours",
    "rc_cumulative_skin_excess_degree_hours",
    "control_cumulative_core_excess_degree_hours",
    "rc_cumulative_core_excess_degree_hours",
  ];

  const rows: unknown[][] = [];
  const count = Math.min(
    result.control.time_series.length,
    result.radiative_cooling.time_series.length,
  );
  for (let i = 0; i < count; i += 1) {
    const c = result.control.time_series[i];
    const r = result.radiative_cooling.time_series[i];
    rows.push([
      c.minute,
      c.core_temperature_c,
      c.skin_temperature_c,
      r.core_temperature_c,
      r.skin_temperature_c,
      c.convection_w_m2,
      r.convection_w_m2,
      c.longwave_radiation_w_m2,
      r.longwave_radiation_w_m2,
      c.evaporation_w_m2,
      r.evaporation_w_m2,
      c.absorbed_solar_w_m2,
      r.absorbed_solar_w_m2,
      c.skin_wettedness ?? "",
      r.skin_wettedness ?? "",
      c.clothing_surface_temperature_c ?? "",
      r.clothing_surface_temperature_c ?? "",
      c.set_temperature_c ?? "",
      r.set_temperature_c ?? "",
      c.thermal_sensation ?? "",
      r.thermal_sensation ?? "",
      c.thermal_discomfort ?? "",
      r.thermal_discomfort ?? "",
      c.cumulative_skin_excess_degree_hours ?? "",
      r.cumulative_skin_excess_degree_hours ?? "",
      c.cumulative_core_excess_degree_hours ?? "",
      r.cumulative_core_excess_degree_hours ?? "",
    ]);
  }
  return encodeCsv(headers, rows);
}

/** Serialize Surrogate Quick Sweep curve + current/fallback physics points (/surrogate/sweep) to CSV. */
export function surrogateSweepToCsv(options: {
  sweepVariable: string;
  targets: MetricName[];
  currentPoint: MaterialPrediction | null;
  verifiedPoint: MaterialPrediction | null;
  sweepPoints: MaterialPrediction[];
}): string {
  const paramKeys = Object.keys(
    options.currentPoint?.parameters ?? options.sweepPoints[0]?.parameters ?? {},
  ).sort();

  const headers = [
    "row_type",
    "sweep_variable",
    "source",
    "within_domain",
    ...paramKeys,
    ...options.targets.flatMap((t) => [
      `${t}_surrogate`,
      `${t}_lower`,
      `${t}_upper`,
      `${t}_physics`,
    ]),
  ];

  const buildRow = (
    rowType: "current_design" | "sweep_grid",
    pred: MaterialPrediction,
    physicsOverride?: MaterialPrediction | null,
  ): unknown[] => [
    rowType,
    options.sweepVariable,
    pred.source,
    pred.within_domain,
    ...paramKeys.map((k) => pred.parameters[k] ?? ""),
    ...options.targets.flatMap((t) => {
      const s = pred.surrogate?.[t];
      const p = physicsOverride?.physics?.[t] ?? pred.physics?.[t];
      return [
        s ? s.value : "",
        s ? s.lower : "",
        s ? s.upper : "",
        p !== undefined ? p : "",
      ];
    }),
  ];

  const rows: unknown[][] = [];
  if (options.currentPoint) {
    rows.push(buildRow("current_design", options.currentPoint, options.verifiedPoint));
  }
  for (const pt of options.sweepPoints) {
    rows.push(buildRow("sweep_grid", pt));
  }
  return encodeCsv(headers, rows);
}

/** Serialize Weather Source Comparison tables (/weather/compare) to CSV. */
export function weatherComparisonToCsv(result: WeatherComparisonResponse): string {
  const headers = [
    "section",
    "city_id",
    "start_date",
    "end_date",
    "source_a",
    "source_b",
    "name",
    "unit_or_method",
    "n",
    "mean_a_or_model",
    "mean_b_or_reference",
    "bias",
    "mae",
    "rmse",
    "pearson_r",
    "note",
  ];
  const [sourceA = "", sourceB = ""] = result.sources;
  const rows: unknown[][] = [];

  for (const v of result.variables) {
    rows.push([
      "variable_agreement",
      result.city.id,
      result.start_date,
      result.end_date,
      sourceA,
      sourceB,
      v.variable,
      v.unit,
      v.n,
      v.mean_a,
      v.mean_b,
      v.bias_b_minus_a,
      v.mae,
      v.rmse,
      v.pearson_r,
      v.note ?? "",
    ]);
  }

  for (const lag of result.ghi_lag) {
    rows.push([
      "ghi_lag",
      result.city.id,
      result.start_date,
      result.end_date,
      sourceA,
      sourceB,
      `lag_${lag.lag_hours}h`,
      "hours",
      lag.n,
      "",
      "",
      "",
      "",
      "",
      lag.pearson_r,
      result.ghi_best_lag_hours === lag.lag_hours ? "best_lag" : "",
    ]);
  }

  for (const sky of result.sky_longwave) {
    rows.push([
      "sky_longwave",
      result.city.id,
      result.start_date,
      result.end_date,
      sky.source,
      result.reference_longwave_source ?? "",
      "downwelling_longwave",
      sky.sky_method,
      sky.n,
      sky.mean_model_w_m2,
      sky.mean_reference_w_m2,
      sky.bias_w_m2,
      "",
      sky.rmse_w_m2,
      sky.pearson_r,
      "W/m^2",
    ]);
  }

  return encodeCsv(headers, rows);
}

/** Stage 25 (ADR 0025): Serialize Gagge Two-Node Benchmark trajectory (/benchmarks/gagge) to CSV. */
export function gaggeBenchmarkToCsv(result: GaggeBenchmarkResponse): string {
  const headers = [
    "minute",
    "prototype_core_temperature_c",
    "reference_core_temperature_c",
    "core_difference_c",
    "prototype_skin_temperature_c",
    "reference_skin_temperature_c",
    "skin_difference_c",
    "prototype_evaporation_w_m2",
    "reference_evaporation_w_m2",
    "evaporation_difference_w_m2",
  ];
  const rows: unknown[][] = result.time_series.map((pt) => [
    pt.minute,
    pt.prototype_core_temperature_c,
    pt.reference_core_temperature_c,
    Number((pt.prototype_core_temperature_c - pt.reference_core_temperature_c).toFixed(6)),
    pt.prototype_skin_temperature_c,
    pt.reference_skin_temperature_c,
    Number((pt.prototype_skin_temperature_c - pt.reference_skin_temperature_c).toFixed(6)),
    pt.prototype_evaporation_w_m2,
    pt.reference_evaporation_w_m2,
    Number((pt.prototype_evaporation_w_m2 - pt.reference_evaporation_w_m2).toFixed(6)),
  ]);
  return encodeCsv(headers, rows);
}

/** Stage 26 (ADR 0026): Serialize Home (/) 4-Climate Physics Preview summary table to CSV. */
export function fourClimatePreviewToCsv(
  candidate: MaterialInput,
  rows: FourClimatePreviewExportRow[],
): string {
  const headers = [
    "city_id",
    "city_name",
    "climate_label",
    "elevation_m",
    "material_name",
    "solar_reflectance",
    "solar_transmittance",
    "infrared_emissivity",
    "infrared_emissivity_window",
    "infrared_emissivity_ground_facing",
    "infrared_transmittance",
    "clothing_insulation_clo",
    "evaporative_resistance_m2pa_w",
    "mean_skin_cooling_c",
    "final_skin_cooling_c",
    "final_core_cooling_c",
    "set_reduction_c",
    "skin_excess_degree_hours_avoided",
  ];
  const dataRows: unknown[][] = rows.map((r) => [
    r.cityId,
    r.cityName,
    r.climateLabel,
    r.elevationM,
    candidate.name,
    candidate.solar_reflectance,
    candidate.solar_transmittance ?? 0,
    candidate.infrared_emissivity,
    candidate.infrared_emissivity_window ?? "",
    candidate.infrared_emissivity_ground_facing ?? "",
    candidate.infrared_transmittance ?? 0,
    candidate.clothing_insulation_clo,
    candidate.evaporative_resistance_m2pa_w ?? "",
    r.meanSkinCoolingC,
    r.finalSkinCoolingC,
    r.finalCoreCoolingC,
    r.setReductionC ?? "",
    r.excessAvoidedDegHours ?? "",
  ]);
  return encodeCsv(headers, dataRows);
}

/** Stage 26 (ADR 0026): Serialize cleaned hourly WeatherTimeSeries (/weather) to CSV. */
export function weatherHistoryToCsv(series: WeatherTimeSeries): string {
  const headers = [
    "timestamp",
    "city_id",
    "source_id",
    "air_temperature_c",
    "relative_humidity_percent",
    "wind_speed_m_s",
    "ghi_w_m2",
    "direct_radiation_w_m2",
    "diffuse_radiation_w_m2",
    "dni_w_m2",
    "cloud_cover_percent",
    "soil_temperature_c",
    "longwave_down_w_m2",
  ];
  const sourceId = series.source.source_id ?? "open_meteo_era5";
  const rows: unknown[][] = series.points.map((pt) => [
    pt.timestamp,
    series.city.id,
    sourceId,
    pt.air_temperature_c,
    pt.relative_humidity_percent,
    pt.wind_speed_m_s,
    pt.ghi_w_m2,
    pt.direct_radiation_w_m2,
    pt.diffuse_radiation_w_m2,
    pt.dni_w_m2,
    pt.cloud_cover_percent ?? "",
    pt.soil_temperature_c ?? "",
    pt.longwave_down_w_m2 ?? "",
  ]);
  return encodeCsv(headers, rows);
}

```

### File: `frontend/src/lib/comparison-labels.ts`
```typescript
export const COMPARISON_METRIC_LABELS: Record<string, string> = {
  climate_adaptation_rate_percent: "Adaptation rate (%)",
  exposure_coverage_percent: "Exposure coverage (%)",
  annual_average_skin_improvement_c: "Mean skin cooling (°C)",
  annual_average_core_improvement_c: "Mean core cooling (°C)",
  annual_average_set_improvement_c: "Mean SET* reduction (°C)",
  skin_improvement_p90_c: "P90 skin cooling (°C)",
  skin_excess_degree_hours_avoided: "Skin °C·h above threshold avoided",
  core_excess_degree_hours_avoided: "Core °C·h above threshold avoided",
  rc_core_exceedance_days: "Days with RC peak core above threshold",
  net_comfort_benefit_degree_hours: "All-season net SET* comfort benefit (°C·h)",
  overcooling_degree_hours: "Cool-season overcooling penalty (°C·h)",
};

export const memberLetter = (index: number) => String.fromCharCode(65 + index);
```

### File: `frontend/src/lib/date-defaults.ts`
```typescript
const DEFAULT_SIMULATION_MONTH = 7;
const DEFAULT_SIMULATION_DAY = 15;
const DEFAULT_SIMULATION_HOUR = 10;
const DEFAULT_SIMULATION_MINUTE = 0;

function padTwoDigits(value: number): string {
  return value.toString().padStart(2, "0");
}

export function getPreviousCompleteYear(now: Date = new Date()): number {
  if (Number.isNaN(now.getTime())) {
    throw new Error("A valid date is required.");
  }

  return now.getFullYear() - 1;
}

/** `YYYY-MM-DDTHH:mm`, the value format of an `<input type="datetime-local">`. */
export function getDefaultSimulationDateTime(now: Date = new Date()): string {
  const year = getPreviousCompleteYear(now);

  const date = [
    String(year),
    padTwoDigits(DEFAULT_SIMULATION_MONTH),
    padTwoDigits(DEFAULT_SIMULATION_DAY),
  ].join("-");

  const time = [
    padTwoDigits(DEFAULT_SIMULATION_HOUR),
    padTwoDigits(DEFAULT_SIMULATION_MINUTE),
  ].join(":");

  return `${date}T${time}`;
}
```

### File: `frontend/src/lib/environment-assumptions.ts`
```typescript
import type { EnvironmentAssumptions, GroundModel } from "@/types/simulation";

/**
 * Mirrors the backend defaults (ADR 0009): open-ground physical environment.
 * Deliberately without `weather_source` or `account_for_elevation_pressure`: the
 * backend omits both default values from its schema dump and `test_frontend_mirrors.py`
 * compares these keys with it.
 */
export const DEFAULT_ENVIRONMENT_ASSUMPTIONS: EnvironmentAssumptions = {
  mean_radiant_temperature_method: "ground_energy_balance",
  solar_mrt_gain_k_per_w_m2: 0.012,
  solar_mrt_gain_cap_k: 15,
  sky_temperature_method: "brutsaert_cloud",
  sky_offset_base_k: 5,
  sky_offset_humidity_range_k: 10,
  fixed_sky_offset_k: 15,
  sky_view_factor: 0.5,
  wind_speed_scaling_factor: 1,
  ground_albedo: 0.2,
  radiation_time_convention: "instantaneous_linear",
  ground_emissivity: 0.95,
  ground_soil_conductance_w_m2k: 15,
  zone_view_separation: 0.5,
};

export type EnvironmentPresetName = "open_ground_physical" | "legacy_stage1";

/** Mirrors ENVIRONMENT_PRESETS in app/schemas/environment.py. */
export const ENVIRONMENT_PRESETS: Record<
  EnvironmentPresetName,
  { label: string; overrides: Partial<EnvironmentAssumptions> }
> = {
  open_ground_physical: { label: "Open ground, physical sky and ground (default)", overrides: {} },
  legacy_stage1: {
    label: "Legacy Stage 1 proxies (reproduces stored results)",
    overrides: {
      mean_radiant_temperature_method: "air_plus_solar_linear",
      sky_temperature_method: "humidity_offset",
    },
  },
};

export function presetAssumptions(name: EnvironmentPresetName): EnvironmentAssumptions {
  return { ...DEFAULT_ENVIRONMENT_ASSUMPTIONS, ...ENVIRONMENT_PRESETS[name].overrides };
}

/**
 * Toggle Stage 25 ISA elevation barometric pressure correction while omitting
 * the key when disabled so default payloads remain byte-identical.
 */
export function withElevationPressure(
  current: EnvironmentAssumptions,
  enabled: boolean,
): EnvironmentAssumptions {
  if (enabled) {
    return { ...current, account_for_elevation_pressure: true };
  }
  const rest = { ...current };
  delete rest.account_for_elevation_pressure;
  return rest;
}

/**
 * Toggle Stage 28 ASHRAE 55 Table C-1 solar-altitude projected area f_p(beta) while
 * omitting the key when disabled so default payloads remain byte-identical.
 */
export function withSolarAltitude(
  current: EnvironmentAssumptions,
  enabled: boolean,
): EnvironmentAssumptions {
  if (enabled) {
    return { ...current, account_for_solar_altitude: true };
  }
  const rest = { ...current };
  delete rest.account_for_solar_altitude;
  return rest;
}

/**
 * Toggle Stage 28 ISO 9920 dynamic clothing pumping while omitting the key when disabled.
 */
export function withClothingPumping(
  current: EnvironmentAssumptions,
  enabled: boolean,
): EnvironmentAssumptions {
  if (enabled) {
    return { ...current, account_for_clothing_pumping: true };
  }
  const rest = { ...current };
  delete rest.account_for_clothing_pumping;
  return rest;
}

/**
 * Toggle Stage 34 Deardorff force-restore ground thermal inertia while omitting
 * `ground_model` when equal to the default `"steady"`.
 */
export function withGroundModel(
  current: EnvironmentAssumptions,
  model: GroundModel,
): EnvironmentAssumptions {
  if (model === "force_restore") {
    return { ...current, ground_model: "force_restore" };
  }
  const rest = { ...current };
  delete rest.ground_model;
  return rest;
}

/**
 * Set optional Stage 34 urban street-canyon H/W aspect ratio while omitting the key when null.
 */
export function withUrbanCanyonAspectRatio(
  current: EnvironmentAssumptions,
  aspectRatio: number | null | undefined,
): EnvironmentAssumptions {
  if (typeof aspectRatio === "number" && Number.isFinite(aspectRatio)) {
    return { ...current, urban_canyon_aspect_ratio: aspectRatio };
  }
  const rest = { ...current };
  delete rest.urban_canyon_aspect_ratio;
  return rest;
}

/**
 * Set optional Stage 36 short-gap linear interpolation limit (0..3 hours), omitting key when 0.
 */
export function withWeatherGapFillHours(
  current: EnvironmentAssumptions,
  hours: number | null | undefined,
): EnvironmentAssumptions {
  const n = typeof hours === "number" && Number.isFinite(hours) ? Math.trunc(hours) : 0;
  if (n > 0) {
    return { ...current, weather_gap_fill_hours: Math.min(3, n) };
  }
  const rest = { ...current };
  delete rest.weather_gap_fill_hours;
  return rest;
}

/**
 * Preset values that keep the caller's weather source (Stage 22): a preset describes how
 * weather becomes boundary conditions, not where the weather comes from.
 */
export function applyPreset(
  name: EnvironmentPresetName,
  current: EnvironmentAssumptions,
): EnvironmentAssumptions {
  const next = presetAssumptions(name);
  return current.weather_source ? { ...next, weather_source: current.weather_source } : next;
}

/** Only preset keys are compared, so `weather_source` never makes a preset "custom". */
export function matchPreset(value: EnvironmentAssumptions): EnvironmentPresetName | "custom" {
  if (
    value.account_for_elevation_pressure ||
    value.account_for_solar_altitude ||
    value.account_for_clothing_pumping ||
    (value.ground_model && value.ground_model !== "steady") ||
    value.urban_canyon_aspect_ratio != null ||
    (value.weather_gap_fill_hours != null && value.weather_gap_fill_hours > 0)
  ) {
    return "custom";
  }
  for (const name of Object.keys(ENVIRONMENT_PRESETS) as EnvironmentPresetName[]) {
    const preset = presetAssumptions(name);
    const keys = Object.keys(preset) as (keyof EnvironmentAssumptions)[];
    if (keys.every((key) => preset[key] === value[key])) return name;
  }
  return "custom";
}

```

### File: `frontend/src/lib/experimental-overlay.ts`
```typescript
/**
 * Stage 29–30 (ADR 0029, ADR 0030): Optional External Experimental / Thermal-Manikin CSV
 * Time-Series Overlay, Paired Cooling-Depression (ΔT = Control − RC) Alignment, &
 * Constant Bias-Offset Calibration Evaluator (sysetm_requirement.md §6).
 *
 * Pure client-side mathematics: requires zero proprietary data to operate, while
 * allowing labs with thermal-manikin, climate-chamber, or outdoor paired garment
 * CSV logs to quantify MAE, RMSE, Mean Bias (Sim - Exp), and bias-calibrated curves.
 */

export type OverlayChannel =
  | "skin_temperature_c"
  | "core_temperature_c"
  | "set_temperature_c";

export type OverlayMode = "absolute" | "paired_delta";

export const OVERLAY_CHANNEL_LABELS: Record<OverlayChannel, string> = {
  skin_temperature_c: "Mean Skin Temperature T_sk (°C)",
  core_temperature_c: "Core Temperature T_cr (°C)",
  set_temperature_c: "Standard Effective Temperature SET* (°C)",
};

export const PAIRED_DELTA_CHANNEL_LABELS: Record<OverlayChannel, string> = {
  skin_temperature_c: "Paired Skin Cooling ΔT_sk = T_ctrl − T_rc (°C)",
  core_temperature_c: "Paired Core Cooling ΔT_cr = T_ctrl − T_rc (°C)",
  set_temperature_c: "Paired SET* Reduction ΔSET* = SET*_ctrl − SET*_rc (°C)",
};

export function overlayChannelLabel(
  channel: OverlayChannel,
  mode: OverlayMode = "absolute",
): string {
  return mode === "paired_delta"
    ? PAIRED_DELTA_CHANNEL_LABELS[channel]
    : OVERLAY_CHANNEL_LABELS[channel];
}

export type OverlaySimPoint = {
  minute: number;
  skin_temperature_c: number;
  core_temperature_c: number;
  set_temperature_c?: number | null;
};

export type OverlayScenario = {
  key: string;
  label: string;
  points: OverlaySimPoint[];
  mode?: OverlayMode;
};

export type ExperimentalPoint = {
  minute: number;
  skin_temperature_c: number | null;
  core_temperature_c: number | null;
  set_temperature_c: number | null;
};

export type ParseExperimentalCsvResult = {
  rows: ExperimentalPoint[];
  availableChannels: OverlayChannel[];
  warnings: string[];
  error: string | null;
};

export type CalibrationPair = {
  minute: number;
  experimental: number;
  simulated: number;
  /** simulated - experimental (°C) */
  error: number;
  /** simulated - meanBias (°C) */
  biasCorrected: number;
};

export type ChannelCalibrationSummary = {
  channel: OverlayChannel;
  count: number;
  mae: number;
  rmse: number;
  /** mean(simulated - experimental) in °C */
  meanBias: number;
  maxAbsError: number;
  biasCorrectedRmse: number;
  pearsonR: number | null;
  pairs: CalibrationPair[];
};

const ABSOLUTE_ALIASES: Record<"minute" | OverlayChannel, readonly string[]> = {
  minute: ["minute", "minutes", "time_min", "time_minutes", "t_min", "time"],
  skin_temperature_c: [
    "skin_temperature_c",
    "t_skin_c",
    "tskin_c",
    "t_sk_c",
    "t_sk",
    "skin_c",
    "skin_temp_c",
  ],
  core_temperature_c: [
    "core_temperature_c",
    "t_core_c",
    "tcore_c",
    "t_cr_c",
    "t_cr",
    "core_c",
    "core_temp_c",
  ],
  set_temperature_c: [
    "set_temperature_c",
    "set_c",
    "set_star_c",
    "set*",
    "set_temp_c",
  ],
};

const DELTA_ALIASES: Record<OverlayChannel, readonly string[]> = {
  skin_temperature_c: [
    "delta_skin_temperature_c",
    "delta_t_sk_c",
    "delta_t_sk",
    "delta_skin_c",
    "skin_cooling_c",
    "skin_temperature_improvement_c",
  ],
  core_temperature_c: [
    "delta_core_temperature_c",
    "delta_t_cr_c",
    "delta_t_cr",
    "delta_core_c",
    "core_cooling_c",
    "core_temperature_improvement_c",
  ],
  set_temperature_c: [
    "delta_set_temperature_c",
    "delta_set_c",
    "delta_set_star_c",
    "set_cooling_c",
    "set_temperature_improvement_c",
  ],
};

const PAIRED_TWO_GARMENT_ALIASES: Record<
  OverlayChannel,
  { control: readonly string[]; rc: readonly string[] }
> = {
  skin_temperature_c: {
    control: ["control_skin_temperature_c", "t_sk_control_c", "ctrl_skin_c", "t_sk_ctrl_c"],
    rc: ["rc_skin_temperature_c", "t_sk_rc_c", "rc_skin_c"],
  },
  core_temperature_c: {
    control: ["control_core_temperature_c", "t_cr_control_c", "ctrl_core_c", "t_cr_ctrl_c"],
    rc: ["rc_core_temperature_c", "t_cr_rc_c", "rc_core_c"],
  },
  set_temperature_c: {
    control: ["control_set_temperature_c", "set_control_c", "ctrl_set_c"],
    rc: ["rc_set_temperature_c", "set_rc_c", "rc_set_c"],
  },
};

function detectDelimiter(headerLine: string): string {
  if (headerLine.includes("\t")) return "\t";
  if (headerLine.includes(";") && !headerLine.includes(",")) return ";";
  return ",";
}

function normalizeHeader(raw: string): string {
  return raw.trim().replace(/^["']|["']$/g, "").toLowerCase();
}

function parseOptionalNumber(raw: string | undefined): number | null {
  if (raw === undefined) return null;
  const trimmed = raw.trim().replace(/^["']|["']$/g, "");
  if (!trimmed) return null;
  const n = Number(trimmed);
  return Number.isFinite(n) ? n : null;
}

/**
 * Compute paired cooling-depression trajectories ΔT(t) = T_control(t) - T_rc(t)
 * across skin, core, and SET* channels on the control timeline (Stage 30, ADR 0030).
 */
export function buildPairedCoolingSeries(
  controlPoints: readonly OverlaySimPoint[],
  rcPoints: readonly OverlaySimPoint[],
): OverlaySimPoint[] {
  if (controlPoints.length === 0 || rcPoints.length === 0) return [];
  const out: OverlaySimPoint[] = [];
  for (const ctrl of controlPoints) {
    const rcSkin = interpolateSimSeries(rcPoints, ctrl.minute, "skin_temperature_c");
    const rcCore = interpolateSimSeries(rcPoints, ctrl.minute, "core_temperature_c");
    if (rcSkin === null || rcCore === null) continue;
    const ctrlSet =
      typeof ctrl.set_temperature_c === "number" && Number.isFinite(ctrl.set_temperature_c)
        ? ctrl.set_temperature_c
        : null;
    const rcSet = interpolateSimSeries(rcPoints, ctrl.minute, "set_temperature_c");
    out.push({
      minute: ctrl.minute,
      skin_temperature_c: Number((ctrl.skin_temperature_c - rcSkin).toFixed(5)),
      core_temperature_c: Number((ctrl.core_temperature_c - rcCore).toFixed(5)),
      set_temperature_c:
        ctrlSet !== null && rcSet !== null ? Number((ctrlSet - rcSet).toFixed(5)) : null,
    });
  }
  return out;
}

export function parseExperimentalCsv(
  csvText: string,
  mode: OverlayMode = "absolute",
): ParseExperimentalCsvResult {
  const lines = csvText
    .replace(/^\uFEFF/, "")
    .split(/\r?\n/)
    .map((l) => l.trim())
    .filter((l) => l.length > 0 && !l.startsWith("#"));

  if (lines.length < 2) {
    return {
      rows: [],
      availableChannels: [],
      warnings: [],
      error: "Provide a CSV header row and at least one timestamped measurement row.",
    };
  }

  const delimiter = detectDelimiter(lines[0]);
  const headers = lines[0].split(delimiter).map(normalizeHeader);

  const findColumn = (aliases: readonly string[]): number =>
    headers.findIndex((h) => aliases.includes(h));

  const minuteCol = findColumn(ABSOLUTE_ALIASES.minute);
  if (minuteCol < 0) {
    return {
      rows: [],
      availableChannels: [],
      warnings: [],
      error: "Missing time column. Expected a header named 'minute' (or 'time_min').",
    };
  }

  const channels: OverlayChannel[] = [
    "skin_temperature_c",
    "core_temperature_c",
    "set_temperature_c",
  ];

  type ChannelResolver = (cells: string[]) => number | null;
  const resolvers: Record<OverlayChannel, ChannelResolver | null> = {
    skin_temperature_c: null,
    core_temperature_c: null,
    set_temperature_c: null,
  };

  for (const ch of channels) {
    const deltaCol = findColumn(DELTA_ALIASES[ch]);
    const absCol = findColumn(ABSOLUTE_ALIASES[ch]);
    const ctrlCol = findColumn(PAIRED_TWO_GARMENT_ALIASES[ch].control);
    const rcCol = findColumn(PAIRED_TWO_GARMENT_ALIASES[ch].rc);

    if (mode === "paired_delta") {
      if (deltaCol >= 0) {
        resolvers[ch] = (cells) => parseOptionalNumber(cells[deltaCol]);
      } else if (ctrlCol >= 0 && rcCol >= 0) {
        resolvers[ch] = (cells) => {
          const cVal = parseOptionalNumber(cells[ctrlCol]);
          const rVal = parseOptionalNumber(cells[rcCol]);
          return cVal !== null && rVal !== null ? Number((cVal - rVal).toFixed(5)) : null;
        };
      } else if (absCol >= 0) {
        resolvers[ch] = (cells) => parseOptionalNumber(cells[absCol]);
      }
    } else {
      if (absCol >= 0) {
        resolvers[ch] = (cells) => parseOptionalNumber(cells[absCol]);
      } else if (deltaCol >= 0) {
        resolvers[ch] = (cells) => parseOptionalNumber(cells[deltaCol]);
      }
    }
  }

  if (
    !resolvers.skin_temperature_c &&
    !resolvers.core_temperature_c &&
    !resolvers.set_temperature_c
  ) {
    return {
      rows: [],
      availableChannels: [],
      warnings: [],
      error:
        mode === "paired_delta"
          ? "Missing paired cooling column. Include 'delta_skin_temperature_c' (or 'skin_cooling_c' / 'control_skin_temperature_c,rc_skin_temperature_c')."
          : "Missing measured temperature column. Include at least one of 'skin_temperature_c', 'core_temperature_c', or 'set_temperature_c'.",
    };
  }

  const warnings: string[] = [];
  const rows: ExperimentalPoint[] = [];
  let skippedRows = 0;

  for (let i = 1; i < lines.length; i += 1) {
    const cells = lines[i].split(delimiter);
    const minute = parseOptionalNumber(cells[minuteCol]);
    if (minute === null || minute < 0) {
      skippedRows += 1;
      continue;
    }
    const skin = resolvers.skin_temperature_c ? resolvers.skin_temperature_c(cells) : null;
    const core = resolvers.core_temperature_c ? resolvers.core_temperature_c(cells) : null;
    const setVal = resolvers.set_temperature_c ? resolvers.set_temperature_c(cells) : null;
    if (skin === null && core === null && setVal === null) {
      skippedRows += 1;
      continue;
    }
    rows.push({
      minute,
      skin_temperature_c: skin,
      core_temperature_c: core,
      set_temperature_c: setVal,
    });
  }

  if (skippedRows > 0) {
    warnings.push(`Skipped ${skippedRows} malformed or empty CSV row(s).`);
  }
  if (rows.length === 0) {
    return {
      rows: [],
      availableChannels: [],
      warnings,
      error: "No valid numeric measurement rows were found in the CSV.",
    };
  }

  rows.sort((a, b) => a.minute - b.minute);

  const availableChannels: OverlayChannel[] = [];
  if (rows.some((r) => r.skin_temperature_c !== null)) {
    availableChannels.push("skin_temperature_c");
  }
  if (rows.some((r) => r.core_temperature_c !== null)) {
    availableChannels.push("core_temperature_c");
  }
  if (rows.some((r) => r.set_temperature_c !== null)) {
    availableChannels.push("set_temperature_c");
  }

  return { rows, availableChannels, warnings, error: null };
}

export function interpolateSimSeries(
  points: readonly OverlaySimPoint[],
  minute: number,
  channel: OverlayChannel,
): number | null {
  if (points.length === 0) return null;
  const first = points[0];
  const last = points[points.length - 1];
  const tol = 1e-6;
  if (minute < first.minute - tol || minute > last.minute + tol) {
    return null;
  }

  for (let i = 0; i < points.length; i += 1) {
    const p = points[i];
    if (Math.abs(p.minute - minute) <= tol) {
      const val = p[channel];
      return typeof val === "number" && Number.isFinite(val) ? val : null;
    }
    if (i + 1 < points.length) {
      const next = points[i + 1];
      if (minute >= p.minute && minute <= next.minute) {
        const y0 = p[channel];
        const y1 = next[channel];
        if (
          typeof y0 !== "number" ||
          typeof y1 !== "number" ||
          !Number.isFinite(y0) ||
          !Number.isFinite(y1)
        ) {
          return null;
        }
        const dt = next.minute - p.minute;
        if (dt <= 0) return y0;
        const frac = (minute - p.minute) / dt;
        return y0 + frac * (y1 - y0);
      }
    }
  }
  return null;
}

export function evaluateExperimentalOverlay(
  simPoints: readonly OverlaySimPoint[],
  expRows: readonly ExperimentalPoint[],
  channel: OverlayChannel,
): ChannelCalibrationSummary | null {
  const rawPairs: Array<{ minute: number; experimental: number; simulated: number }> = [];

  for (const row of expRows) {
    const expVal = row[channel];
    if (expVal === null) continue;
    const simVal = interpolateSimSeries(simPoints, row.minute, channel);
    if (simVal === null) continue;
    rawPairs.push({ minute: row.minute, experimental: expVal, simulated: simVal });
  }

  if (rawPairs.length === 0) return null;

  const n = rawPairs.length;
  const errors = rawPairs.map((p) => p.simulated - p.experimental);
  const meanBias = errors.reduce((acc, e) => acc + e, 0) / n;
  const mae = errors.reduce((acc, e) => acc + Math.abs(e), 0) / n;
  const rmse = Math.sqrt(errors.reduce((acc, e) => acc + e * e, 0) / n);
  const maxAbsError = Math.max(...errors.map((e) => Math.abs(e)));

  const pairs: CalibrationPair[] = rawPairs.map((p, idx) => ({
    minute: p.minute,
    experimental: p.experimental,
    simulated: Number(p.simulated.toFixed(5)),
    error: Number(errors[idx].toFixed(5)),
    biasCorrected: Number((p.simulated - meanBias).toFixed(5)),
  }));

  const biasCorrectedRmse = Math.sqrt(
    pairs.reduce((acc, p) => {
      const diff = p.biasCorrected - p.experimental;
      return acc + diff * diff;
    }, 0) / n,
  );

  let pearsonR: number | null = null;
  if (n >= 2) {
    const meanExp = rawPairs.reduce((a, p) => a + p.experimental, 0) / n;
    const meanSim = rawPairs.reduce((a, p) => a + p.simulated, 0) / n;
    let cov = 0;
    let varExp = 0;
    let varSim = 0;
    for (const p of rawPairs) {
      const dx = p.experimental - meanExp;
      const dy = p.simulated - meanSim;
      cov += dx * dy;
      varExp += dx * dx;
      varSim += dy * dy;
    }
    if (varExp > 1e-12 && varSim > 1e-12) {
      pearsonR = Number((cov / Math.sqrt(varExp * varSim)).toFixed(4));
    }
  }

  return {
    channel,
    count: n,
    mae: Number(mae.toFixed(4)),
    rmse: Number(rmse.toFixed(4)),
    meanBias: Number(meanBias.toFixed(4)),
    maxAbsError: Number(maxAbsError.toFixed(4)),
    biasCorrectedRmse: Number(biasCorrectedRmse.toFixed(4)),
    pearsonR,
    pairs,
  };
}

/**
 * Build a deterministic synthetic thermal-manikin / climate-chamber CSV template
 * from the active simulated trajectory (absolute or paired ΔT = Control − RC).
 */
export function buildSyntheticChamberDemoCsv(
  simPoints: readonly OverlaySimPoint[],
  skinBiasOffsetC = 0.14,
  mode: OverlayMode = "absolute",
): string {
  if (simPoints.length === 0) {
    return mode === "paired_delta"
      ? "minute,delta_skin_temperature_c,delta_core_temperature_c\n0,0.00,0.00\n60,0.45,0.08\n"
      : "minute,skin_temperature_c,core_temperature_c\n0,33.70,36.80\n60,34.15,37.12\n";
  }
  const hasSet = simPoints.every((p) => typeof p.set_temperature_c === "number");
  const sampleCount = Math.min(9, simPoints.length);
  const indices = Array.from({ length: sampleCount }, (_, k) =>
    sampleCount === 1
      ? 0
      : Math.round((k * (simPoints.length - 1)) / (sampleCount - 1)),
  );
  const uniqueIndices = [...new Set(indices)];

  const header =
    mode === "paired_delta"
      ? hasSet
        ? "minute,delta_skin_temperature_c,delta_core_temperature_c,delta_set_temperature_c"
        : "minute,delta_skin_temperature_c,delta_core_temperature_c"
      : hasSet
        ? "minute,skin_temperature_c,core_temperature_c,set_temperature_c"
        : "minute,skin_temperature_c,core_temperature_c";

  const comment =
    mode === "paired_delta"
      ? "# Synthetic paired cooling-depression template ΔT(t) = T_control(t) - T_rc(t) (replace with measured lab CSV)"
      : "# Synthetic thermal-manikin / climate-chamber illustration template (replace with measured lab CSV)";
  const lines = [comment, header];

  const offset = mode === "paired_delta" ? skinBiasOffsetC * 0.5 : skinBiasOffsetC;
  uniqueIndices.forEach((idx, j) => {
    const p = simPoints[idx];
    const ripple = ((j % 3) - 1) * (mode === "paired_delta" ? 0.025 : 0.04);
    const expSkin = (p.skin_temperature_c - offset + ripple).toFixed(3);
    const expCore = (p.core_temperature_c - offset * 0.35 + ripple * 0.3).toFixed(3);
    if (hasSet && typeof p.set_temperature_c === "number") {
      const expSet = (p.set_temperature_c - offset * 1.1 + ripple).toFixed(3);
      lines.push(`${p.minute},${expSkin},${expCore},${expSet}`);
    } else {
      lines.push(`${p.minute},${expSkin},${expCore}`);
    }
  });

  return lines.join("\n");
}

export function experimentalCalibrationToCsv(
  scenarioLabel: string,
  summary: ChannelCalibrationSummary,
  mode: OverlayMode = "absolute",
): string {
  const lines = [
    `# Scenario: ${scenarioLabel}`,
    `# Mode: ${mode}`,
    `# Channel: ${summary.channel}`,
    `# Matched_Points: ${summary.count}`,
    `# MAE_C: ${summary.mae}`,
    `# RMSE_C: ${summary.rmse}`,
    `# Mean_Bias_Sim_Minus_Exp_C: ${summary.meanBias}`,
    `# Bias_Corrected_RMSE_C: ${summary.biasCorrectedRmse}`,
    `# Pearson_r: ${summary.pearsonR ?? ""}`,
    "minute,experimental_c,simulated_c,error_sim_minus_exp_c,bias_corrected_sim_c",
    ...summary.pairs.map(
      (p) =>
        `${p.minute},${p.experimental},${p.simulated},${p.error},${p.biasCorrected}`,
    ),
  ];
  return lines.join("\n");
}

```

### File: `frontend/src/lib/format.ts`
```typescript
export function formatNumber(
  value: number | null | undefined,
  digits = 2,
  unit = "",
): string {
  if (typeof value !== "number" || !Number.isFinite(value)) {
    return "—";
  }

  return `${value.toFixed(digits)}${unit}`;
}

export function formatSignedNumber(
  value: number | null | undefined,
  digits = 2,
  unit = "",
): string {
  if (typeof value !== "number" || !Number.isFinite(value)) {
    return "—";
  }

  const sign = value > 0 ? "+" : "";

  return `${sign}${value.toFixed(digits)}${unit}`;
}
```

### File: `frontend/src/lib/global-batch-diurnal.ts`
```typescript
import {
  MAX_DIURNAL_WINDOWS,
  MIN_DIURNAL_WINDOWS,
  type DiurnalMetricKey,
} from "@/types/global-batch";

export const CANDIDATE_DIURNAL_HOURS = [
  0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22,
] as const;

export const DIURNAL_METRIC_LABELS: Record<DiurnalMetricKey, string> = {
  annual_average_skin_improvement_c: "Mean Skin Cooling",
  annual_average_set_improvement_c: "Mean SET* Cooling",
  climate_adaptation_rate_percent: "Climate Adaptation Rate",
  skin_excess_degree_hours_avoided: "Skin Excess Degree-Hours Avoided",
  net_comfort_benefit_degree_hours: "Net SET* Comfort Benefit",
  overcooling_degree_hours: "Cold Overcooling Penalty",
  annual_mean_heat_load_reduction_w_m2: "Mean Heat-Load Reduction",
};

export const DIURNAL_METRIC_UNITS: Record<DiurnalMetricKey, string> = {
  annual_average_skin_improvement_c: "°C",
  annual_average_set_improvement_c: "°C",
  climate_adaptation_rate_percent: "%",
  skin_excess_degree_hours_avoided: "°C·h",
  net_comfort_benefit_degree_hours: "°C·h",
  overcooling_degree_hours: "°C·h",
  annual_mean_heat_load_reduction_w_m2: "W/m²",
};

export function formatLocalHour(hour: number | null | undefined): string {
  if (hour == null || !Number.isFinite(hour)) return "—";
  return `${String(Math.trunc(hour)).padStart(2, "0")}:00`;
}

export function toggleDiurnalHour(hours: number[], hour: number): number[] {
  const exists = hours.includes(hour);
  if (exists) {
    return hours.filter((h) => h !== hour);
  }
  return [...hours, hour].sort((a, b) => a - b);
}

export function validateDiurnalHours(hours: number[]): string | null {
  const unique = Array.from(new Set(hours)).sort((a, b) => a - b);
  if (unique.length !== hours.length) {
    return "Diurnal start hours cannot contain duplicate hours.";
  }
  if (
    unique.length < MIN_DIURNAL_WINDOWS ||
    unique.length > MAX_DIURNAL_WINDOWS
  ) {
    return `Select between ${MIN_DIURNAL_WINDOWS} and ${MAX_DIURNAL_WINDOWS} distinct local start hours.`;
  }
  for (const h of unique) {
    if (!Number.isInteger(h) || h < 0 || h > 23) {
      return `Local start hour ${h} must be between 0 and 23.`;
    }
  }
  return null;
}

```

### File: `frontend/src/lib/global-batch-progress.ts`
```typescript
import type {
  GlobalBatchDetail,
  GlobalBatchProgressEvent,
} from "@/types/global-batch";

export const TERMINAL_BATCH_STATUSES = new Set<string>([
  "completed",
  "partial_completed",
  "failed",
  "cancelled",
]);

export function isTerminalBatchStatus(status: string): boolean {
  return TERMINAL_BATCH_STATUSES.has(status);
}

/** Overlay a lightweight SSE snapshot onto the full detail without touching
 *  monthly results or analytics (those arrive via a detail reload). */
export function mergeBatchProgress(
  detail: GlobalBatchDetail,
  event: GlobalBatchProgressEvent,
): GlobalBatchDetail {
  const byId = new Map(event.cities.map((city) => [city.id, city]));

  return {
    ...detail,
    ...event.batch,
    request: detail.request,
    city_results: detail.city_results.map((city) => {
      const progress = byId.get(city.id);
      return progress ? { ...city, ...progress } : city;
    }),
  };
}

/** A full reload is needed when heavy fields (analytics, monthly results)
 *  may have changed: a city reached a terminal state or the batch did. */
export function progressRequiresDetailReload(
  previous: GlobalBatchDetail | null,
  event: GlobalBatchProgressEvent,
): boolean {
  if (!previous) return true;

  const processedBefore =
    previous.completed_city_count + previous.failed_city_count + previous.cancelled_city_count;
  const processedNow =
    event.batch.completed_city_count +
    event.batch.failed_city_count +
    event.batch.cancelled_city_count;

  return processedNow !== processedBefore || isTerminalBatchStatus(event.batch.status);
}
```

### File: `frontend/src/lib/global-batch-series.ts`
```typescript
import {
  MAX_SERIES_YEARS,
  MIN_SERIES_YEARS,
  type SeriesMetricKey,
} from "@/types/global-batch";

export const CANDIDATE_SERIES_YEARS = [
  2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025,
] as const;

export const SERIES_METRIC_LABELS: Record<SeriesMetricKey, string> = {
  annual_average_skin_improvement_c: "Mean Skin Cooling",
  annual_average_set_improvement_c: "Mean SET* Cooling",
  climate_adaptation_rate_percent: "Climate Adaptation Rate",
  skin_excess_degree_hours_avoided: "Skin Excess Degree-Hours Avoided",
  net_comfort_benefit_degree_hours: "Net SET* Comfort Benefit",
  overcooling_degree_hours: "Cold Overcooling Penalty",
};

export const SERIES_METRIC_UNITS: Record<SeriesMetricKey, string> = {
  annual_average_skin_improvement_c: "°C",
  annual_average_set_improvement_c: "°C",
  climate_adaptation_rate_percent: "%",
  skin_excess_degree_hours_avoided: "°C·h",
  net_comfort_benefit_degree_hours: "°C·h",
  overcooling_degree_hours: "°C·h",
};

export function toggleSeriesYear(years: number[], year: number): number[] {
  const exists = years.includes(year);
  if (exists) {
    return years.filter((y) => y !== year);
  }
  return [...years, year].sort((a, b) => a - b);
}

export function validateSeriesYears(
  years: number[],
  startMonth: number,
  endMonth: number,
): string | null {
  const unique = Array.from(new Set(years)).sort((a, b) => a - b);
  if (unique.length !== years.length) {
    return "Series years cannot contain duplicate calendar years.";
  }
  if (unique.length < MIN_SERIES_YEARS || unique.length > MAX_SERIES_YEARS) {
    return `Select between ${MIN_SERIES_YEARS} and ${MAX_SERIES_YEARS} distinct calendar years.`;
  }
  for (const y of unique) {
    if (!Number.isInteger(y) || y < 1940 || y > 2100) {
      return `Year ${y} must be between 1940 and 2100.`;
    }
  }
  if (startMonth > endMonth && unique[unique.length - 1] >= 2100) {
    return "Cross-year seasonal span requires all years < 2100.";
  }
  return null;
}

```

### File: `frontend/src/lib/optimization-assist.ts`
```typescript
import type { SurrogateAssistSpec } from "@/types/optimization";

export const DEFAULT_SURROGATE_ASSIST: SurrogateAssistSpec = {
  max_rounds: 8,
  infill_per_round: 4,
  physics_budget: 48,
  initial_radius: 0.5,
  minimum_radius: 0.05,
  surrogate_population_multiplier: 15,
  surrogate_generations: 60,
  ranking: "pessimistic",
  residual_correction: true,
  minimum_in_domain_share: 0.5,
  max_infill_error_factor: 3,
  stall_rounds: 2,
  polish_population_multiplier: 5,
  polish_generations: 6,
};

```

### File: `frontend/src/lib/optimization-labels.ts`
```typescript
import type {
  CityAggregationMode,
  DecisionVariableName,
  DemandDirection,
  MetricName,
  ObjectiveName,
  ObjectiveTrend,
  OptimizationCreate,
  Sense,
} from "@/types/optimization";

export const VARIABLE_LABELS: Record<DecisionVariableName, string> = {
  solar_reflectance: "Solar reflectance ρ",
  solar_transmittance: "Solar transmittance τ_sol",
  infrared_emissivity: "IR emissivity ε (gray)",
  infrared_emissivity_window: "IR emissivity ε_W (8–13 µm)",
  infrared_emissivity_outside_window: "IR emissivity ε_N (outside window)",
  infrared_transmittance: "IR transmittance τ_IR",
  clothing_insulation_clo: "Insulation (clo)",
  evaporative_resistance_m2pa_w: "Re,cl (m²·Pa/W)",
  infrared_emissivity_ground_facing: "IR emissivity ε_g (ground-facing)",
};

/** Mirrors DEFAULT_DEMAND_DIRECTION in app/schemas/optimization.py. */
export const DEFAULT_DEMAND_DIRECTION: Record<DecisionVariableName, DemandDirection> = {
  solar_reflectance: "increasing",
  solar_transmittance: "decreasing",
  infrared_emissivity: "increasing",
  infrared_emissivity_window: "increasing",
  infrared_emissivity_outside_window: "decreasing",
  infrared_transmittance: "increasing",
  clothing_insulation_clo: "decreasing",
  evaporative_resistance_m2pa_w: "decreasing",
  infrared_emissivity_ground_facing: "decreasing",
};

export const EMISSIVITY_BAND_VARIABLES = new Set<DecisionVariableName>([
  "infrared_emissivity_window",
  "infrared_emissivity_outside_window",
]);

export const DEFAULT_COMFORT_BAND_LOWER_SET_C = 22.2;
export const DEFAULT_COMFORT_BAND_UPPER_SET_C = 25.6;

export const METRIC_LABELS: Record<MetricName, string> = {
  mean_skin_temperature_c: "Mean skin temperature (°C)",
  peak_skin_temperature_c: "Peak skin temperature (°C)",
  peak_core_temperature_c: "Peak core temperature (°C)",
  skin_exceedance_fraction: "Time fraction T_sk > threshold",
  core_exceedance_fraction: "Time fraction T_core > threshold",
  skin_excess_degree_hours: "Skin excess above threshold (°C·h)",
  core_excess_degree_hours: "Core excess above threshold (°C·h)",
  mean_skin_cooling_c: "Mean skin cooling vs control (°C)",
  mean_core_cooling_c: "Mean core cooling vs control (°C)",
  mean_set_temperature_c: "Mean SET* comfort temperature (°C)",
  peak_set_temperature_c: "Peak SET* comfort temperature (°C)",
  mean_set_cooling_c: "Mean SET* reduction vs control (°C)",
  set_discomfort_degree_hours: "Two-sided SET* discomfort outside band (°C·h)",
  set_cold_degree_hours: "Cool-side SET* deficit below band (°C·h)",
  mean_comfort_benefit_degree_hours: "Net two-sided SET* comfort benefit vs control (°C·h)",
  mean_environmental_heat_load_w_m2: "Mean environmental heat load (W/m²)",
  mean_heat_load_reduction_w_m2: "Mean heat-load reduction vs control (W/m²)",
  mean_sweat_loss_g: "Mean regulatory sweat loss (g)",
  peak_dehydration_percent: "Peak body-mass dehydration (%)",
};

/** Mirrors METRIC_DIRECTIONS in app/schemas/optimization.py (Stage 32, ADR 0032). */
export const METRIC_DIRECTIONS: Record<MetricName, Sense> = {
  mean_skin_temperature_c: "minimize",
  peak_skin_temperature_c: "minimize",
  peak_core_temperature_c: "minimize",
  skin_exceedance_fraction: "minimize",
  core_exceedance_fraction: "minimize",
  skin_excess_degree_hours: "minimize",
  core_excess_degree_hours: "minimize",
  mean_skin_cooling_c: "maximize",
  mean_core_cooling_c: "maximize",
  mean_set_temperature_c: "minimize",
  peak_set_temperature_c: "minimize",
  mean_set_cooling_c: "maximize",
  set_discomfort_degree_hours: "minimize",
  set_cold_degree_hours: "minimize",
  mean_comfort_benefit_degree_hours: "maximize",
  mean_environmental_heat_load_w_m2: "minimize",
  mean_heat_load_reduction_w_m2: "maximize",
  mean_sweat_loss_g: "minimize",
  peak_dehydration_percent: "minimize",
};

export const MAX_AGGREGATED_METRICS = new Set<MetricName>([
  "peak_skin_temperature_c",
  "peak_core_temperature_c",
  "peak_set_temperature_c",
  "peak_dehydration_percent",
]);

export const CITY_AGGREGATION_LABELS: Record<CityAggregationMode, string> = {
  mean: "Mean across selected cities",
  worst_case: "Worst-case city guarantee (minimax / maximin)",
};

export const OBJECTIVE_LABELS: Record<ObjectiveName, string> = {
  ...METRIC_LABELS,
  material_demand: "Material demand (0 = least demanding)",
};

/** Mirrors METRIC_SCALES in app/services/optimization/objective.py. */
export const METRIC_SCALES: Record<ObjectiveName, number> = {
  mean_skin_temperature_c: 1,
  peak_skin_temperature_c: 1,
  peak_core_temperature_c: 1,
  skin_exceedance_fraction: 0.1,
  core_exceedance_fraction: 0.1,
  skin_excess_degree_hours: 0.5,
  core_excess_degree_hours: 0.5,
  mean_skin_cooling_c: 1,
  mean_core_cooling_c: 1,
  mean_set_temperature_c: 1,
  peak_set_temperature_c: 1,
  mean_set_cooling_c: 0.5,
  set_discomfort_degree_hours: 0.5,
  set_cold_degree_hours: 0.5,
  mean_comfort_benefit_degree_hours: 0.5,
  mean_environmental_heat_load_w_m2: 5,
  mean_heat_load_reduction_w_m2: 5,
  mean_sweat_loss_g: 25,
  peak_dehydration_percent: 0.1,
  material_demand: 0.1,
};

export const METRIC_OPTIONS = (Object.keys(METRIC_LABELS) as MetricName[]).map((value) => ({
  value,
  label: METRIC_LABELS[value],
}));

export const OBJECTIVE_OPTIONS = (Object.keys(OBJECTIVE_LABELS) as ObjectiveName[]).map((value) => ({
  value,
  label: OBJECTIVE_LABELS[value],
}));

export const TREND_LABELS: Record<ObjectiveTrend, string> = {
  improves: "improves as it becomes more demanding",
  worsens: "worsens as it becomes more demanding",
  flat: "flat",
  mixed: "non-monotone",
};

/** Same rule as requirement_map.map_metric on the backend. */
export function mapMetricFor(request: OptimizationCreate): { metric: MetricName; sense: Sense } {
  if (request.objective.metric !== "material_demand") {
    return { metric: request.objective.metric, sense: request.objective.sense };
  }
  const first = request.constraints[0];
  if (first) return { metric: first.metric, sense: first.operator === "<=" ? "minimize" : "maximize" };
  return { metric: "skin_excess_degree_hours", sense: "minimize" };
}

export const TERMINAL_OPTIMIZATION = new Set(["completed", "failed", "cancelled"]);
```

### File: `frontend/src/lib/planck.ts`
```typescript
/**
 * Planck band fractions, mirroring app/services/planck.py (Stage 10, ADR 0007).
 * Constants mirror the backend registry; keep them in sync.
 */
export const SECOND_RADIATION_CONSTANT = 14387.768775; // um K
export const WINDOW_LOWER_UM = 8;
export const WINDOW_UPPER_UM = 13;
export const EMISSIVITY_REFERENCE_K = 305;

const NORMALIZATION = 15 / Math.PI ** 4;

function lowerIntegral(z: number): number {
  const z2 = z * z;
  return z ** 3 * (1 / 3 - z / 8 + z2 / 60 - z2 ** 2 / 5040 + z2 ** 3 / 272160 - z2 ** 4 / 13305600);
}

function upperIntegral(z: number): number {
  let total = 0;
  for (let n = 1; n <= 60; n += 1) {
    const term = (Math.exp(-n * z) / n) * (z ** 3 + (3 * z ** 2) / n + (6 * z) / n ** 2 + 6 / n ** 3);
    total += term;
    if (term <= 1e-16 * total) break;
  }
  return total;
}

export function blackbodyFraction(lambdaT: number): number {
  if (lambdaT <= 0) return 0;
  const z = SECOND_RADIATION_CONSTANT / lambdaT;
  if (z < 1) return Math.max(0, 1 - NORMALIZATION * lowerIntegral(z));
  if (z > 700) return 0;
  return Math.min(1, NORMALIZATION * upperIntegral(z));
}

export function bandFraction(temperatureK = EMISSIVITY_REFERENCE_K): number {
  return blackbodyFraction(WINDOW_UPPER_UM * temperatureK) - blackbodyFraction(WINDOW_LOWER_UM * temperatureK);
}

export function outsideWindowEmissivity(broadband: number, windowValue: number): number {
  const fw = bandFraction();
  return (broadband - fw * windowValue) / (1 - fw);
}

export function broadbandEmissivity(windowValue: number, outside: number): number {
  const fw = bandFraction();
  return fw * windowValue + (1 - fw) * outside;
}

export type SpectralCheck = { outside: number; error: string | null };

/** Same rule as the backend validator _check_spectral_emissivity. */
export function checkSpectralEmissivity(
  broadband: number,
  windowValue: number,
  transmittance: number,
): SpectralCheck {
  const outside = outsideWindowEmissivity(broadband, windowValue);
  if (windowValue + transmittance > 1 + 1e-6) {
    return { outside, error: "ε_W + τ_IR must not exceed 1." };
  }
  if (outside < -1e-6 || outside + transmittance > 1 + 1e-6) {
    return {
      outside,
      error: `Broadband ε and ε_W imply an out-of-window emissivity of ${outside.toFixed(3)}, outside [0, 1 − τ_IR].`,
    };
  }
  return { outside, error: null };
}
```

### File: `frontend/src/lib/relative-time.ts`
```typescript
import type { LeaseState } from "@/types/global-batch";

/** "just now", "3 min ago", "2 h ago", "5 d ago". Future values say "in …". */
export function formatRelativeTime(value: string | null | undefined, now = new Date()): string {
  if (!value) return "—";

  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return value;

  const seconds = Math.round((now.getTime() - date.getTime()) / 1000);
  const abs = Math.abs(seconds);
  const suffix = seconds < 0 ? (text: string) => `in ${text}` : (text: string) => `${text} ago`;

  if (abs < 45) return seconds < 0 ? "in a few seconds" : "just now";
  if (abs < 90) return suffix("1 min");
  if (abs < 3600) return suffix(`${Math.round(abs / 60)} min`);
  if (abs < 86400) return suffix(`${Math.round(abs / 3600)} h`);
  return suffix(`${Math.round(abs / 86400)} d`);
}

export type HeartbeatHealth = "none" | "healthy" | "stale" | "expired";

/**
 * Combines the server-derived lease state with the heartbeat age so the UI
 * can warn before the lease actually expires.
 */
export function heartbeatHealth(
  leaseState: LeaseState | undefined,
  lastHeartbeatAt: string | null | undefined,
  heartbeatIntervalSeconds: number,
  now = new Date(),
): HeartbeatHealth {
  if (!leaseState || leaseState === "none") return "none";
  if (leaseState === "expired") return "expired";
  if (!lastHeartbeatAt) return "stale";

  const age = (now.getTime() - new Date(lastHeartbeatAt).getTime()) / 1000;
  return age > heartbeatIntervalSeconds * 2 ? "stale" : "healthy";
}

/** "host:pid:task-id" -> "host · 1a2b3c" for compact display. */
export function shortOwner(owner: string | null | undefined): string {
  if (!owner) return "—";
  const parts = owner.split(":");
  const host = parts[0] ?? owner;
  const tail = parts.at(-1) ?? "";
  return tail && tail !== host ? `${host} · ${tail.slice(0, 6)}` : host;
}
```

### File: `frontend/src/lib/robustness.ts`
```typescript
import type { AssumptionVariant } from "@/types/robustness";

export const TERMINAL_ROBUSTNESS = new Set(["completed", "partial_completed", "failed", "cancelled"]);

/** "key = value, ..." for the overrides of a variant; the reference variant has none. */
export function describeOverrides(variant: AssumptionVariant): string {
  const parts = [...Object.entries(variant.environment_overrides), ...Object.entries(variant.person_overrides)]
    .map(([key, value]) => `${key} = ${String(value)}`);
  return parts.length > 0 ? parts.join(", ") : "no change (reference)";
}

/** Selected presets in catalog order, so child jobs and tables have a stable order. */
export function orderedSelection(presets: AssumptionVariant[], selected: string[]): AssumptionVariant[] {
  return presets.filter((preset) => selected.includes(preset.key));
}

export function signLabel(sign: number): string {
  return sign > 0 ? "↑" : sign < 0 ? "↓" : "·";
}
```

### File: `frontend/src/lib/screening.ts`
```typescript
import { METRIC_DIRECTIONS } from "@/lib/optimization-labels";
import type { MetricName } from "@/types/optimization";
import type {
  CandidateRole,
  ModelUse,
  ScreeningResult,
  SurrogateModel,
} from "@/types/surrogate";

export const TERMINAL_SCREENING = new Set(["completed", "failed", "cancelled"]);

export const MATERIAL_COUNT_OPTIONS = [64, 128, 256, 512, 1024, 2048, 4096];

export const ROLE_LABELS: Record<CandidateRole, string> = {
  top: "Top-ranked",
  audit: "Random audit",
  base: "Base garment",
};

export const MODEL_USES: readonly ModelUse[] = ["prediction", "ranking", "aggregate"];

export const USE_LABELS: Record<ModelUse, string> = {
  prediction: "prediction",
  ranking: "ranking",
  aggregate: "aggregate",
};

export const USE_DESCRIPTIONS: Record<ModelUse, string> = {
  prediction: "Trusted per-day values (/predict, sweep)",
  aggregate: "Trusted city x year means served by climate atlases (ADR 0020)",
  ranking: "Screening and warm start; always followed by physics",
};

export function acceptedUses(
  model: Pick<SurrogateModel, "accepted" | "accepted_uses">,
): ModelUse[] {
  return model.accepted_uses ?? (model.accepted ? ["prediction"] : []);
}

/** Accepted for use, current physics and a loadable bundle (ADR 0016). */
export function isUsableModel(
  model: Pick<
    SurrogateModel,
    "status" | "accepted" | "accepted_uses" | "stale" | "outdated"
  >,
  use: ModelUse = "ranking",
): boolean {
  const uses = acceptedUses(model);
  const allowed =
    uses.includes(use) ||
    (use !== "prediction" && uses.includes("prediction"));
  return (
    model.status === "completed" && allowed && !model.stale && !model.outdated
  );
}

export function simulationBudget(
  result: Pick<
    ScreeningResult,
    | "context_simulations"
    | "verification_simulations"
    | "full_physics_equivalent_simulations"
  >,
): { used: number; full: number; ratio: number | null } {
  const used = result.context_simulations + result.verification_simulations;
  const full = result.full_physics_equivalent_simulations;
  return { used, full, ratio: used > 0 ? full / used : null };
}

export function defaultSense(metric: string): "minimize" | "maximize" {
  const known = METRIC_DIRECTIONS[metric as MetricName];
  if (known) return known;
  return metric.includes("cooling") ? "maximize" : "minimize";
}
```

### File: `frontend/src/lib/simulation-comparison.ts`
```typescript
/**
 * Stage 23–24 (ADR 0023 / ADR 0024): pure helpers and mirrored constants for
 * transient simulation comparison, ASTM G173-03 solar spectral derivation links,
 * literature preset conversion, and closed-loop discovery-to-simulation handoffs.
 */
import { broadbandEmissivity, outsideWindowEmissivity } from "@/lib/planck";
import type { SimulationSeriesChannel } from "@/types/comparison";
import type { GlobalBatchCreate } from "@/types/global-batch";
import type {
  MaterialCreate,
  MaterialMode,
  MaterialPresetItem,
  SpectralOpticalDerivation,
} from "@/types/material";
import type { OptimizationJobDetail } from "@/types/optimization";
import type { RobustnessStudyDetail } from "@/types/robustness";
import type { MaterialInput, TimeSeriesPoint, WeatherSimulationRequest } from "@/types/simulation";
import type { ScreeningDetail, SurrogateModelContext } from "@/types/surrogate";

export const DEFAULT_SKIN_THRESHOLD_C = 35;
export const DEFAULT_CORE_THRESHOLD_C = 38;
export const MIN_COMPARED_SIMULATIONS = 2;
export const MAX_COMPARED_SIMULATIONS = 16;

export const SOLAR_LOWER_UM = 0.28;
export const SOLAR_UPPER_UM = 2.5;
export const MINIMUM_SOLAR_COVERAGE = 0.9;

export const SIMULATION_COMPARISON_METRICS = [
  "average_skin_temperature_improvement_c",
  "final_skin_temperature_improvement_c",
  "final_core_temperature_improvement_c",
  "rc_peak_skin_temperature_c",
  "rc_peak_core_temperature_c",
  "rc_skin_excess_degree_hours",
  "skin_excess_degree_hours_avoided",
  "rc_core_excess_degree_hours",
  "core_excess_degree_hours_avoided",
  "rc_final_set_temperature_c",
  "final_set_temperature_improvement_c",
] as const;

export type SimulationComparisonMetric = (typeof SIMULATION_COMPARISON_METRICS)[number];

export const SIMULATION_METRIC_LABELS: Record<SimulationComparisonMetric, string> = {
  average_skin_temperature_improvement_c: "Mean skin cooling (°C)",
  final_skin_temperature_improvement_c: "Final skin cooling (°C)",
  final_core_temperature_improvement_c: "Final core cooling (°C)",
  rc_peak_skin_temperature_c: "Peak RC skin temperature (°C)",
  rc_peak_core_temperature_c: "Peak RC core temperature (°C)",
  rc_skin_excess_degree_hours: "RC skin excess degree-hours (°C·h)",
  skin_excess_degree_hours_avoided: "Skin excess degree-hours avoided (°C·h)",
  rc_core_excess_degree_hours: "RC core excess degree-hours (°C·h)",
  core_excess_degree_hours_avoided: "Core excess degree-hours avoided (°C·h)",
  rc_final_set_temperature_c: "RC final SET* (°C)",
  final_set_temperature_improvement_c: "Final SET* reduction (°C)",
};

export const SIMULATION_SERIES_OPTIONS: {
  value: SimulationSeriesChannel;
  label: string;
  yAxisTitle: string;
}[] = [
  { value: "rc_skin_temperature_c", label: "RC skin temperature", yAxisTitle: "Skin temperature (°C)" },
  { value: "rc_core_temperature_c", label: "RC core temperature", yAxisTitle: "Core temperature (°C)" },
  { value: "skin_cooling_c", label: "Skin cooling (Control - RC)", yAxisTitle: "Skin cooling (°C)" },
  { value: "core_cooling_c", label: "Core cooling (Control - RC)", yAxisTitle: "Core cooling (°C)" },
  {
    value: "rc_set_temperature_c",
    label: "RC Standard Effective Temperature (SET*)",
    yAxisTitle: "SET* (°C)",
  },
  {
    value: "rc_thermal_sensation",
    label: "RC thermal sensation (TSENS)",
    yAxisTitle: "TSENS (-5 to +5)",
  },
  {
    value: "rc_thermal_discomfort",
    label: "RC thermal discomfort (Gagge DISC)",
    yAxisTitle: "DISC (-5 to +5)",
  },
  {
    value: "rc_cumulative_skin_excess_degree_hours",
    label: "RC cumulative skin excess degree-hours",
    yAxisTitle: "Cumulative skin excess (°C·h)",
  },
  {
    value: "rc_clothing_surface_temperature_c",
    label: "RC clothing surface temperature",
    yAxisTitle: "Clothing surface temperature (°C)",
  },
  {
    value: "rc_longwave_radiation_w_m2",
    label: "RC net longwave heat loss",
    yAxisTitle: "Heat flux (W/m²)",
  },
  {
    value: "rc_evaporation_w_m2",
    label: "RC evaporative heat loss",
    yAxisTitle: "Heat flux (W/m²)",
  },
  {
    value: "rc_absorbed_solar_w_m2",
    label: "RC solar entering system",
    yAxisTitle: "Heat flux (W/m²)",
  },
  {
    value: "control_skin_temperature_c",
    label: "Control skin temperature",
    yAxisTitle: "Skin temperature (°C)",
  },
  {
    value: "control_core_temperature_c",
    label: "Control core temperature",
    yAxisTitle: "Core temperature (°C)",
  },
];

/**
 * Exact piecewise-linear integral of max(0, T(t) - threshold) in degree-hours (°C·h),
 * matching backend app/services/optimization/metrics.py::excess_integral / 60.
 */
export function piecewiseExcessDegreeHours(
  points: Pick<TimeSeriesPoint, "minute" | "skin_temperature_c" | "core_temperature_c">[],
  field: "skin_temperature_c" | "core_temperature_c",
  thresholdC: number,
): number {
  if (points.length < 2) return 0;
  let degreeMinutes = 0;
  for (let i = 0; i < points.length - 1; i += 1) {
    const dt = points[i + 1].minute - points[i].minute;
    if (dt <= 0) continue;
    const y0 = points[i][field] - thresholdC;
    const y1 = points[i + 1][field] - thresholdC;
    if (y0 <= 0 && y1 <= 0) continue;
    if (y0 >= 0 && y1 >= 0) {
      degreeMinutes += 0.5 * (y0 + y1) * dt;
    } else if (y0 > 0 && y1 < 0) {
      const frac = y0 / (y0 - y1);
      degreeMinutes += 0.5 * y0 * (frac * dt);
    } else {
      const frac = -y0 / (y1 - y0);
      degreeMinutes += 0.5 * y1 * ((1 - frac) * dt);
    }
  }
  return degreeMinutes / 60;
}

/** Add or remove a simulation job id while enforcing MAX_COMPARED_SIMULATIONS. */
export function toggleComparedJobId(selected: string[], jobId: string): string[] {
  if (selected.includes(jobId)) {
    return selected.filter((id) => id !== jobId);
  }
  if (selected.length >= MAX_COMPARED_SIMULATIONS) {
    return selected;
  }
  return [...selected, jobId];
}

/** Format "2023-07-15T12:00:00+04:00" or "2023-07-15T12:00:00" for datetime-local input. */
export function toDateTimeLocalInput(iso: string): string {
  const match = /^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2})/.exec(iso);
  return match ? match[1] : iso.slice(0, 16);
}

/** Convert a built-in MaterialPresetItem into a simulation form MaterialInput. */
export function materialPresetToInput(preset: MaterialPresetItem): MaterialInput {
  const v = preset.initial_version;
  return {
    name: preset.name.slice(0, 100),
    clothing_insulation_clo: v.clothing_insulation_clo,
    evaporative_resistance_m2pa_w: v.evaporative_resistance_m2pa_w,
    clothing_area_factor: v.clothing_area_factor,
    solar_reflectance: v.solar_reflectance,
    solar_transmittance: v.solar_transmittance,
    infrared_emissivity: v.infrared_emissivity,
    infrared_emissivity_window: v.infrared_emissivity_window ?? null,
    infrared_emissivity_ground_facing: v.infrared_emissivity_ground_facing ?? null,
    infrared_transmittance: v.infrared_transmittance,
    projected_solar_area_factor: v.projected_solar_area_factor,
    material_version_id: null,
    source_type: v.source_type,
    source_reference: v.source_reference,
    parameter_sources: v.parameter_sources ?? null,
  };
}

/**
 * Stage 29 (ADR 0029): Project a MaterialInput onto the decision-variable space
 * of a surrogate model or Climate Atlas, deriving virtual infrared_emissivity_outside_window
 * via Planck 8-13 um window decomposition when needed.
 */
export function materialToVariableParameters(
  material: MaterialInput,
  variableNames: readonly string[],
): Record<string, number> {
  const windowEps = material.infrared_emissivity_window ?? material.infrared_emissivity;
  const outsideEps =
    material.infrared_emissivity_window != null
      ? outsideWindowEmissivity(material.infrared_emissivity, material.infrared_emissivity_window)
      : material.infrared_emissivity;

  const allValues: Record<string, number> = {
    solar_reflectance: material.solar_reflectance,
    solar_transmittance: material.solar_transmittance,
    infrared_emissivity: material.infrared_emissivity,
    infrared_emissivity_window: Number(windowEps.toFixed(5)),
    infrared_emissivity_outside_window: Number(Math.min(1, Math.max(0, outsideEps)).toFixed(5)),
    infrared_transmittance: material.infrared_transmittance ?? 0,
    clothing_insulation_clo: material.clothing_insulation_clo,
    evaporative_resistance_m2pa_w:
      material.evaporative_resistance_m2pa_w ??
      Number(((0.155 / (0.0165 * 0.34)) * material.clothing_insulation_clo).toFixed(2)),
    infrared_emissivity_ground_facing:
      material.infrared_emissivity_ground_facing ?? material.infrared_emissivity,
  };

  if (variableNames.length === 0) {
    return {
      solar_reflectance: material.solar_reflectance,
      infrared_emissivity: material.infrared_emissivity,
    };
  }
  const out: Record<string, number> = {};
  for (const name of variableNames) {
    if (name in allValues) {
      out[name] = allValues[name];
    }
  }
  return out;
}

/** Effective target city IDs of a single-city or multi-city optimization request (Stage 29). */
export function effectiveOptimizationCityIds(req: {
  city_id: string;
  city_ids?: readonly string[] | null;
}): string[] {
  if (req.city_ids && req.city_ids.length > 0) {
    return [...req.city_ids];
  }
  return [req.city_id];
}

/** Human-readable city label for single-city or multi-city optimization jobs (Stage 29). */
export function formatOptimizationCities(job: {
  city_id: string;
  city_ids?: readonly string[] | null;
  city_aggregation?: string | null;
}): string {
  const ids = effectiveOptimizationCityIds(job);
  if (ids.length <= 1) return ids[0] ?? job.city_id;
  const agg = job.city_aggregation === "worst_case" ? "worst-case" : "mean";
  return `${ids[0]} +${ids.length - 1} cities (${agg})`;
}

/**
 * Infer the tightest contiguous [startMonth, endMonth] span on the 12-month circle,
 * preserving cross-year Southern Hemisphere windows such as [12, 1, 2] -> { startMonth: 12, endMonth: 2 }.
 */
export function inferContiguousMonthSpan(months: readonly number[]): {
  startMonth: number;
  endMonth: number;
} {
  const unique = [...new Set(months.filter((m) => m >= 1 && m <= 12))].sort((a, b) => a - b);
  if (unique.length === 0 || unique.length === 12) {
    return { startMonth: 1, endMonth: 12 };
  }
  if (unique.length === 1) {
    return { startMonth: unique[0], endMonth: unique[0] };
  }
  let bestGap = -1;
  let bestGapIndex = 0;
  for (let i = 0; i < unique.length; i += 1) {
    const current = unique[i];
    const next = i + 1 < unique.length ? unique[i + 1] : unique[0] + 12;
    const gap = next - current;
    // Tie-break in favor of wrap-around index (unique.length - 1) so [1..6] keeps start=1, end=6.
    if (gap > bestGap || (gap === bestGap && i === unique.length - 1)) {
      bestGap = gap;
      bestGapIndex = i;
    }
  }
  const startMonth = unique[(bestGapIndex + 1) % unique.length];
  const endMonth = unique[bestGapIndex];
  return { startMonth, endMonth };
}

/**
 * Mirror of backend resolve_season_year_months validation for cross_year=true (Stage 30):
 * requires a contiguous wrap-around seasonal subset containing both Dec (12) and Jan (1).
 */
export function isValidCrossYearMonths(months: readonly number[]): boolean {
  const unique = [...new Set(months.filter((m) => m >= 1 && m <= 12))].sort((a, b) => a - b);
  if (unique.length >= 12 || !unique.includes(12) || !unique.includes(1)) {
    return false;
  }
  const unselected: number[] = [];
  for (let m = 1; m <= 12; m += 1) {
    if (!unique.includes(m)) unselected.push(m);
  }
  return (
    unselected.length > 0 &&
    unselected.length === unselected[unselected.length - 1] - unselected[0] + 1
  );
}

/** Resolve the chronological first month of a single-year or cross-year seasonal request. */
export function firstChronologicalMonth(
  months: readonly number[],
  crossYear?: boolean | null,
): number {
  if (crossYear && isValidCrossYearMonths(months)) {
    return inferContiguousMonthSpan(months).startMonth;
  }
  return months[0] ?? 7;
}

/**
 * Mirror of backend app/services/optimization/variables.py::candidate_material.
 * Converts virtual infrared_emissivity_outside_window into broadband infrared_emissivity
 * and detaches library version ids so the resolved candidate validates cleanly.
 */
export function applyOptimizationCandidateToMaterial(
  base: MaterialInput,
  parameters: Record<string, number>,
  label = "Optimized RC candidate",
): MaterialInput {
  const copy: MaterialInput = {
    ...base,
    name: label,
    material_version_id: null,
    parameter_sources: null,
    source_type: "derived",
    source_reference: "optimization candidate",
  };

  const hasWindowUpdate = Object.prototype.hasOwnProperty.call(parameters, "infrared_emissivity_window");
  const hasOutsideUpdate = Object.prototype.hasOwnProperty.call(
    parameters,
    "infrared_emissivity_outside_window",
  );

  for (const [key, val] of Object.entries(parameters)) {
    if (key === "infrared_emissivity_outside_window") continue;
    (copy as Record<string, unknown>)[key] = val;
  }

  if (hasWindowUpdate || hasOutsideUpdate) {
    const baseWindow = base.infrared_emissivity_window ?? base.infrared_emissivity;
    const baseOutside =
      base.infrared_emissivity_window != null
        ? outsideWindowEmissivity(base.infrared_emissivity, base.infrared_emissivity_window)
        : base.infrared_emissivity;

    const windowVal = hasWindowUpdate ? parameters.infrared_emissivity_window : baseWindow;
    const outsideVal = hasOutsideUpdate ? parameters.infrared_emissivity_outside_window : baseOutside;
    copy.infrared_emissivity_window = Number(windowVal.toFixed(5));
    copy.infrared_emissivity = Number(broadbandEmissivity(windowVal, outsideVal).toFixed(5));
  }

  return copy;
}

/** Build a ready-to-run WeatherSimulationRequest from a completed OptimizationJobDetail. */
export function optimizationToWeatherSimulationRequest(
  detail: OptimizationJobDetail,
): WeatherSimulationRequest | null {
  if (!detail.result) return null;
  const req = detail.request;
  const month = firstChronologicalMonth(req.months, req.cross_year);
  const pad = (n: number) => String(n).padStart(2, "0");
  const startLocal = `${req.year}-${pad(month)}-15T${pad(req.local_start_hour)}:00`;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    req.base_material,
    detail.result.best.parameters,
    `${detail.name} (best candidate)`.slice(0, 100),
  );
  return {
    city_id: req.city_id,
    start_time_local: startLocal,
    duration_minutes: req.duration_minutes,
    output_interval_minutes: req.output_interval_minutes,
    person: req.person,
    control_material: req.control_material,
    rc_material: rcMaterial,
    environment_assumptions: req.environment_assumptions,
  };
}

/** Build a WeatherSimulationRequest from a Surrogate Sweep selection + SurrogateModelContext (Stage 24). */
export function surrogateSweepToWeatherSimulationRequest(
  context: SurrogateModelContext,
  options: {
    cityId?: string | null;
    sampleDate?: string | null;
    parameters: Record<string, number>;
    label?: string;
  },
): WeatherSimulationRequest {
  const pad = (n: number) => String(n).padStart(2, "0");
  const cityId = options.cityId || context.city_ids[0] || "dubai";
  const month = context.months[0] ?? 7;
  const datePart =
    options.sampleDate && /^\d{4}-\d{2}-\d{2}$/.test(options.sampleDate)
      ? options.sampleDate
      : `${context.year}-${pad(month)}-15`;
  const startLocal = `${datePart}T${pad(context.local_start_hour)}:00`;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    context.base_material,
    options.parameters,
    (options.label ?? `${context.name} (sweep candidate)`).slice(0, 100),
  );
  return {
    city_id: cityId,
    start_time_local: startLocal,
    duration_minutes: context.duration_minutes,
    output_interval_minutes: context.output_interval_minutes,
    person: context.person,
    control_material: context.control_material,
    rc_material: rcMaterial,
    environment_assumptions: context.environment_assumptions,
  };
}

/** Build a WeatherSimulationRequest from a completed ScreeningDetail + SurrogateModelContext (Stage 24). */
export function screeningToWeatherSimulationRequest(
  screening: ScreeningDetail,
  context: SurrogateModelContext,
): WeatherSimulationRequest | null {
  const recommended = screening.result?.recommended;
  if (!recommended) return null;
  const pad = (n: number) => String(n).padStart(2, "0");
  const cityId = screening.request.city_ids[0] ?? context.city_ids[0] ?? "dubai";
  const month = firstChronologicalMonth(
    screening.request.months.length > 0 ? screening.request.months : context.months,
    screening.request.cross_year,
  );
  const sampleDate = `${screening.request.year}-${pad(month)}-15`;
  return surrogateSweepToWeatherSimulationRequest(context, {
    cityId,
    sampleDate,
    parameters: recommended.parameters,
    label: `${screening.name} (rank-1 candidate)`,
  });
}

/** Build a WeatherSimulationRequest from a completed RobustnessStudyDetail (Stage 24). */
export function robustnessToWeatherSimulationRequest(
  study: RobustnessStudyDetail,
): WeatherSimulationRequest | null {
  if (!study.result) return null;
  const cross = study.result.cross_evaluation;
  let chosenParams: Record<string, number> | null = null;
  let tag = "robust candidate";

  if (cross?.robust_design && cross.design_parameters[cross.robust_design]) {
    chosenParams = cross.design_parameters[cross.robust_design];
    tag = `robust: ${cross.robust_design}`;
  } else {
    const firstCompleted = study.result.outcomes.find(
      (o) => Object.keys(o.best_parameters).length > 0,
    );
    if (firstCompleted) {
      chosenParams = firstCompleted.best_parameters;
      tag = `${firstCompleted.key} optimum`;
    }
  }
  if (!chosenParams) return null;

  const base = study.request.base;
  const pad = (n: number) => String(n).padStart(2, "0");
  const month = firstChronologicalMonth(base.months, base.cross_year);
  const startLocal = `${base.year}-${pad(month)}-15T${pad(base.local_start_hour)}:00`;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    base.base_material,
    chosenParams,
    `${study.name} (${tag})`.slice(0, 100),
  );
  return {
    city_id: base.city_id,
    start_time_local: startLocal,
    duration_minutes: base.duration_minutes,
    output_interval_minutes: base.output_interval_minutes,
    person: base.person,
    control_material: base.control_material,
    rc_material: rcMaterial,
    environment_assumptions: base.environment_assumptions,
  };
}

/** Slugify a candidate material name into a valid MaterialCreate slug. */
export function slugifyMaterialName(name: string, suffix?: string): string {
  const base = name
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 160)
    .replace(/-+$/g, "");
  const root = base || "derived-rc-candidate";
  return suffix ? `${root}-${suffix}` : root;
}

/** Build a persistent MaterialCreate payload from a base MaterialInput and candidate parameters (Stage 24). */
export function candidateToMaterialCreate(options: {
  baseMaterial: MaterialInput;
  parameters: Record<string, number>;
  name: string;
  slug: string;
  sourceReference: string;
  description?: string | null;
}): MaterialCreate {
  const resolved = applyOptimizationCandidateToMaterial(
    options.baseMaterial,
    options.parameters,
    options.name.slice(0, 100),
  );
  const irTrans = resolved.infrared_transmittance ?? 0;
  let mode: MaterialMode = "opaque_emitter";
  if (irTrans > 0.2) {
    mode = "infrared_transparent";
  } else if (
    resolved.infrared_emissivity_window != null ||
    resolved.infrared_emissivity_ground_facing != null
  ) {
    mode = "hybrid";
  }

  return {
    name: options.name.trim(),
    slug: options.slug.trim(),
    description: options.description ?? `Derived from ${options.sourceReference}`,
    institution: "Platform Closed-Loop Design",
    initial_version: {
      mode,
      clothing_insulation_clo: resolved.clothing_insulation_clo,
      clothing_area_factor: resolved.clothing_area_factor ?? null,
      evaporative_resistance_m2pa_w: resolved.evaporative_resistance_m2pa_w ?? null,
      solar_reflectance: resolved.solar_reflectance,
      solar_transmittance: resolved.solar_transmittance,
      infrared_emissivity: resolved.infrared_emissivity,
      infrared_emissivity_window: resolved.infrared_emissivity_window ?? null,
      infrared_emissivity_ground_facing: resolved.infrared_emissivity_ground_facing ?? null,
      infrared_transmittance: irTrans,
      projected_solar_area_factor: resolved.projected_solar_area_factor,
      areal_density_g_m2: null,
      specific_heat_j_kgk: null,
      source_type: "derived",
      source_reference: options.sourceReference,
      notes: `Closed-loop candidate parameters: ${Object.entries(options.parameters)
        .map(([k, v]) => `${k}=${v.toFixed(4)}`)
        .join(", ")}`,
      parameter_sources: Object.fromEntries(
        Object.keys(options.parameters)
          .filter((k) => k !== "infrared_emissivity_outside_window")
          .map((k) => [
            k,
            {
              source_type: "derived" as const,
              reference: options.sourceReference,
            },
          ]),
      ),
    },
  };
}

/** Build the query URL for `/materials/[id]/versions/new` from a SpectralOpticalDerivation. */
export function buildNewVersionHrefFromDerivation(
  materialId: string,
  derivation: SpectralOpticalDerivation,
): string | null {
  if (!derivation.usable || Object.keys(derivation.derived_fields).length === 0) {
    return null;
  }
  const params = new URLSearchParams({
    from_version: String(derivation.version_number),
    t: String(derivation.temperature_k),
  });
  if (derivation.material_version_id && derivation.material_version_id !== "preview") {
    params.set("from_version_id", derivation.material_version_id);
  }
  const fields = derivation.derived_fields;
  if (fields.solar_reflectance != null) {
    params.set("solar_reflectance", fields.solar_reflectance.toFixed(4));
  }
  if (fields.solar_transmittance != null) {
    params.set("solar_transmittance", fields.solar_transmittance.toFixed(4));
  }
  if (fields.infrared_emissivity_window != null) {
    params.set("ir_window", fields.infrared_emissivity_window.toFixed(4));
  }
  if (fields.infrared_emissivity != null) {
    params.set("ir_broadband", fields.infrared_emissivity.toFixed(4));
  }
  if (fields.infrared_transmittance != null) {
    params.set("ir_transmittance", fields.infrared_transmittance.toFixed(4));
  }
  return `/materials/${materialId}/versions/new?${params.toString()}`;
}

/**
 * Stage 27 (ADR 0027): Closed-loop converters mapping completed inverse-design
 * optimizations, surrogate screenings, parameter sweeps, and robustness studies
 * directly into ready-to-submit multi-city GlobalBatchCreate requests.
 */
export function optimizationToGlobalBatchCreate(
  base: GlobalBatchCreate,
  detail: OptimizationJobDetail,
  allCityIds: string[],
): GlobalBatchCreate | null {
  if (!detail.result) return null;
  const req = detail.request;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    req.base_material,
    detail.result.best.parameters,
    `${detail.name} (best candidate)`.slice(0, 100),
  );
  const { startMonth, endMonth } = inferContiguousMonthSpan(req.months);
  const targetCities = effectiveOptimizationCityIds(req);
  return {
    ...base,
    name: `Global confirmation: ${detail.name}`.slice(0, 200),
    city_ids: allCityIds.length > 0 ? allCityIds : targetCities,
    year: req.year,
    start_month: startMonth,
    end_month: endMonth,
    local_start_hour: req.local_start_hour,
    duration_minutes: req.duration_minutes,
    skin_threshold_c: req.skin_threshold_c,
    core_threshold_c: req.core_threshold_c,
    person: req.person,
    control_material: req.control_material,
    rc_material: rcMaterial,
    environment_assumptions: req.environment_assumptions,
  };
}

export function surrogateSweepToGlobalBatchCreate(
  base: GlobalBatchCreate,
  context: SurrogateModelContext,
  parameters: Record<string, number>,
  allCityIds: string[],
): GlobalBatchCreate {
  const rcMaterial = applyOptimizationCandidateToMaterial(
    context.base_material,
    parameters,
    `${context.name} (sweep candidate)`.slice(0, 100),
  );
  const { startMonth, endMonth } = inferContiguousMonthSpan(context.months);
  return {
    ...base,
    name: `Global confirmation: ${context.name} sweep`.slice(0, 200),
    city_ids: allCityIds.length > 0 ? allCityIds : context.city_ids,
    year: context.year,
    start_month: startMonth,
    end_month: endMonth,
    local_start_hour: context.local_start_hour,
    duration_minutes: context.duration_minutes,
    skin_threshold_c: context.skin_threshold_c,
    core_threshold_c: context.core_threshold_c,
    person: context.person,
    control_material: context.control_material,
    rc_material: rcMaterial,
    environment_assumptions: context.environment_assumptions,
  };
}

export function screeningToGlobalBatchCreate(
  base: GlobalBatchCreate,
  screening: ScreeningDetail,
  context: SurrogateModelContext,
  allCityIds: string[],
): GlobalBatchCreate | null {
  const recommended = screening.result?.recommended;
  if (!recommended) return null;
  const rcMaterial = applyOptimizationCandidateToMaterial(
    context.base_material,
    recommended.parameters,
    `${screening.name} (rank-1 candidate)`.slice(0, 100),
  );
  const { startMonth, endMonth } = inferContiguousMonthSpan(screening.request.months);
  return {
    ...base,
    name: `Global confirmation: ${screening.name}`.slice(0, 200),
    city_ids: allCityIds.length > 0 ? allCityIds : screening.request.city_ids,
    year: screening.request.year,
    start_month: startMonth,
    end_month: endMonth,
    local_start_hour: context.local_start_hour,
    duration_minutes: context.duration_minutes,
    skin_threshold_c: context.skin_threshold_c,
    core_threshold_c: context.core_threshold_c,
    person: context.person,
    control_material: context.control_material,
    rc_material: rcMaterial,
    environment_assumptions: context.environment_assumptions,
  };
}

export function robustnessToGlobalBatchCreate(
  base: GlobalBatchCreate,
  study: RobustnessStudyDetail,
  allCityIds: string[],
): GlobalBatchCreate | null {
  const simReq = robustnessToWeatherSimulationRequest(study);
  if (!simReq) return null;
  const baseOpt = study.request.base;
  const { startMonth, endMonth } = inferContiguousMonthSpan(baseOpt.months);
  const targetCities = effectiveOptimizationCityIds(baseOpt);
  return {
    ...base,
    name: `Global confirmation: ${study.name}`.slice(0, 200),
    city_ids: allCityIds.length > 0 ? allCityIds : targetCities,
    year: baseOpt.year,
    start_month: startMonth,
    end_month: endMonth,
    local_start_hour: baseOpt.local_start_hour,
    duration_minutes: baseOpt.duration_minutes,
    skin_threshold_c: baseOpt.skin_threshold_c,
    core_threshold_c: baseOpt.core_threshold_c,
    person: simReq.person,
    control_material: simReq.control_material,
    rc_material: simReq.rc_material,
    environment_assumptions: simReq.environment_assumptions ?? base.environment_assumptions,
  };
}

```

### File: `frontend/src/lib/surrogate-assist.ts`
```typescript
import type {
  GenerationRecord,
  OptimizationCreate,
  OptimizationEstimate,
  SearchMode,
  SearchStrategy,
  SurrogateAssistSpec,
  SurrogateSearchReport,
} from "@/types/optimization";

export const DEFAULT_SURROGATE_ASSIST: SurrogateAssistSpec = {
  max_rounds: 8,
  infill_per_round: 4,
  physics_budget: 48,
  initial_radius: 0.5,
  minimum_radius: 0.05,
  surrogate_population_multiplier: 15,
  surrogate_generations: 60,
  ranking: "pessimistic",
  residual_correction: true,
  minimum_in_domain_share: 0.5,
  max_infill_error_factor: 3.0,
  stall_rounds: 2,
  polish_population_multiplier: 5,
  polish_generations: 6,
};

type NumericKey = Exclude<keyof SurrogateAssistSpec, "ranking" | "residual_correction">;

export const ASSIST_BOUNDS: Record<NumericKey, readonly [number, number]> = {
  max_rounds: [1, 30],
  infill_per_round: [1, 20],
  physics_budget: [2, 2000],
  initial_radius: [0, 1],
  minimum_radius: [0, 0.5],
  surrogate_population_multiplier: [4, 50],
  surrogate_generations: [5, 500],
  minimum_in_domain_share: [0, 1],
  max_infill_error_factor: [0, 50],
  stall_rounds: [1, 10],
  polish_population_multiplier: [2, 30],
  polish_generations: [0, 100],
};

const EXCLUSIVE_LOWER = new Set<NumericKey>([
  "initial_radius",
  "minimum_radius",
  "minimum_in_domain_share",
  "max_infill_error_factor",
]);
const FLOAT_FIELDS = new Set<NumericKey>([...EXCLUSIVE_LOWER]);

export const SEARCH_MODE_LABELS: Record<SearchMode, string> = {
  physics: "Physics differential evolution",
  surrogate_assisted: "Surrogate-assisted (trust region, physics infill)",
};

export const STRATEGY_LABELS: Record<SearchStrategy, string> = {
  surrogate_assisted: "Surrogate-assisted",
  physics_fallback: "Physics fallback",
};

export const STOP_REASONS = [
  "max_rounds",
  "physics_budget",
  "no_new_candidate",
  "trust_region_converged",
  "stalled",
  "surrogate_unreliable",
  "no_physics_start_point",
] as const;
export type StopReason = (typeof STOP_REASONS)[number];

export const STOP_REASON_LABELS: Record<StopReason, string> = {
  max_rounds: "Maximum number of rounds reached",
  physics_budget: "Physics evaluation budget used",
  no_new_candidate: "No new distinct candidate inside the trust region",
  trust_region_converged: "Trust region shrank below the minimum radius",
  stalled: "No physics improvement for consecutive rounds",
  surrogate_unreliable: "Surrogate error too large; switched to physics DE",
  no_physics_start_point: "No physics start point; ran physics DE",
};

export function stopReasonLabel(reason: string | null | undefined): string {
  if (!reason) return "—";
  if (reason.startsWith("fallback:")) return `Physics fallback: ${reason.slice("fallback:".length).trim()}`;
  return (STOP_REASON_LABELS as Record<string, string>)[reason] ?? reason;
}

export function searchModeOf(request: Pick<OptimizationCreate, "search_mode">): SearchMode {
  return request.search_mode ?? "physics";
}

export function assistOf(request: Pick<OptimizationCreate, "surrogate_assist">): SurrogateAssistSpec {
  return request.surrogate_assist ?? DEFAULT_SURROGATE_ASSIST;
}

export function withSearchMode(
  request: OptimizationCreate,
  mode: SearchMode,
  fallbackModelId: string | null,
): OptimizationCreate {
  if (mode === "physics") return { ...request, search_mode: "physics" };
  return {
    ...request,
    search_mode: "surrogate_assisted",
    initialization: "latinhypercube",
    surrogate_model_id: request.surrogate_model_id ?? fallbackModelId,
    surrogate_assist: assistOf(request),
  };
}

export function physicsOnlyRequest(request: OptimizationCreate): OptimizationCreate {
  return { ...request, search_mode: "physics", initialization: "latinhypercube", surrogate_model_id: null };
}

export function validateAssist(spec: SurrogateAssistSpec): string | null {
  for (const key of Object.keys(ASSIST_BOUNDS) as NumericKey[]) {
    const [low, high] = ASSIST_BOUNDS[key];
    const value = spec[key];
    if (typeof value !== "number" || !Number.isFinite(value)) return `${key} must be a number.`;
    if ((EXCLUSIVE_LOWER.has(key) ? value <= low : value < low) || value > high) {
      return `${key} must be in ${EXCLUSIVE_LOWER.has(key) ? "(" : "["}${low}, ${high}].`;
    }
    if (!FLOAT_FIELDS.has(key) && !Number.isInteger(value)) return `${key} must be an integer.`;
  }
  if (spec.minimum_radius >= spec.initial_radius) {
    return "minimum_radius must be smaller than initial_radius.";
  }
  return null;
}

export function physicsDeBudget(
  request: Pick<OptimizationCreate, "population_multiplier" | "variables" | "max_generations">,
): number {
  return request.population_multiplier * request.variables.length * (request.max_generations + 1);
}

export function assistedBudgets(request: Pick<OptimizationCreate, "variables" | "surrogate_assist">) {
  const a = assistOf(request);
  const n = request.variables.length;
  const assisted = Math.min(a.physics_budget, a.max_rounds * a.infill_per_round);
  const polish = a.polish_generations === 0
    ? 0
    : Math.max(5, a.polish_population_multiplier * n) * (a.polish_generations + 1);
  return { assisted, polish, total: assisted + polish };
}

export function estimateRatio(
  estimate: Pick<OptimizationEstimate, "search_mode" | "optimizer_evaluation_budget" | "physics_de_evaluation_budget">,
): number | null {
  if (estimate.search_mode !== "surrogate_assisted") return null;
  const reference = estimate.physics_de_evaluation_budget ?? 0;
  return reference > 0 ? estimate.optimizer_evaluation_budget / reference : null;
}

export function searchEvaluationSummary(
  report: Pick<SurrogateSearchReport, "assisted_physics_evaluations" | "polish_physics_evaluations" | "physics_de_equivalent_evaluations">,
) {
  const used = report.assisted_physics_evaluations + report.polish_physics_evaluations;
  const physicsDe = report.physics_de_equivalent_evaluations;
  return { used, physicsDe, ratio: physicsDe > 0 ? used / physicsDe : null };
}

export function splitHistory(
  history: GenerationRecord[],
  report: Pick<SurrogateSearchReport, "rounds" | "strategy"> | null | undefined,
) {
  const count = report ? Math.min(report.rounds.length, history.length) : 0;
  const restLabel =
    report?.strategy === "physics_fallback" ? "Physics DE (fallback)" : count > 0 ? "Physics polish" : "Physics DE";
  return { rounds: history.slice(0, count), rest: history.slice(count), restLabel };
}

```

### File: `frontend/src/lib/surrogate-context.ts`
```typescript
/**
 * Stage 35 (ADR 0035): Helpers for surrogate context labels, canonical-context
 * default model selection, optimization compatibility probing, and physics-only
 * scenario overrides on interactive parameter sweeps.
 */
import type { OptimizationCreate } from "@/types/optimization";
import type { EnvironmentAssumptions, PersonInput } from "@/types/simulation";
import type {
  ModelCompatibility,
  SurrogateModel,
  SurrogateScenarioOverride,
} from "@/types/surrogate";

export type SelectableModel = Pick<
  SurrogateModel,
  "id" | "accepted" | "canonical_context"
>;

/**
 * Prefer the newest model trained on the canonical open-site midday 120-min context
 * so specialized models (e.g., morning commute or street-canyon H/W=1) are not
 * accidentally picked as defaults unless no canonical model is available.
 */
export function pickPreferredSurrogateModel<T extends SelectableModel>(
  models: readonly T[],
  options?: { preferAccepted?: boolean },
): string | null {
  if (models.length === 0) return null;
  const preferAccepted = options?.preferAccepted ?? false;
  if (preferAccepted) {
    const canonicalAccepted = models.find(
      (m) => m.accepted && m.canonical_context !== false,
    );
    if (canonicalAccepted) return canonicalAccepted.id;
    const anyAccepted = models.find((m) => m.accepted);
    if (anyAccepted) return anyAccepted.id;
  }
  const canonical = models.find((m) => m.canonical_context !== false);
  return (canonical ?? models[0])?.id ?? null;
}

export function formatSurrogateModelOptionLabel(
  model: Pick<
    SurrogateModel,
    "name" | "target_mode" | "context_label" | "canonical_context" | "stale"
  >,
  usesLabel?: string,
): string {
  const parts: string[] = [model.name, model.target_mode];
  if (usesLabel) parts.push(usesLabel);
  if (model.context_label) {
    parts.push(`[${model.context_label}]`);
  } else if (model.canonical_context === false) {
    parts.push("[specialized context]");
  }
  return `${parts.join(" · ")}${model.stale ? " (stale)" : ""}`;
}

/**
 * Normalize an in-progress OptimizationCreate before calling POST /surrogate/models/compatible
 * so unfinished surrogate initialization selections never trip request-level model ID checks.
 */
export function buildCompatibilityProbeRequest(
  request: OptimizationCreate,
): OptimizationCreate {
  const probe: OptimizationCreate = {
    ...request,
    initialization: "latinhypercube",
    search_mode: "physics",
    surrogate_model_id: null,
  };
  delete probe.variant_surrogate_model_ids;
  return probe;
}

export function findCompatibleModelForVariant(
  compatList: readonly ModelCompatibility[],
  variantKey: string,
): ModelCompatibility | null {
  return (
    compatList.find((item) => {
      const issues = item.variant_issues?.[variantKey];
      return Array.isArray(issues) && issues.length === 0;
    }) ?? null
  );
}

export function buildScenarioOverridePayload(options: {
  enabled: boolean;
  person: PersonInput;
  localStartHour: number;
  durationMinutes: number;
  environmentAssumptions: EnvironmentAssumptions;
}): SurrogateScenarioOverride | null {
  if (!options.enabled) return null;
  return {
    person: options.person,
    local_start_hour: options.localStartHour,
    duration_minutes: options.durationMinutes,
    environment_assumptions: options.environmentAssumptions,
  };
}

```

### File: `frontend/src/lib/surrogate-training.ts`
```typescript
import type { MetricName } from "@/types/optimization";
import type {
  AggregateRuleFields,
  FeatureSet,
  PointLoss,
  RegressorType,
  SamplingStrategy,
  SurrogateDataset,
  SurrogateDatasetChunk,
  SurrogateTrainingCreate,
  TargetMode,
} from "@/types/surrogate";

export const ANCHORED_TARGET_MODE: TargetMode = "anchored_residual";
export const REGIME_FEATURE_SET: FeatureSet = "regime_informed";
export const ANCHOR_FORMAT_STATE = 2;

export const REGRESSOR_TYPES: readonly RegressorType[] = [
  "gradient_boosting",
  "mlp_ensemble",
] as const;
export const DEFAULT_REGRESSOR_TYPE: RegressorType = "gradient_boosting";

export const POINT_LOSSES: readonly PointLoss[] = [
  "squared_error",
  "absolute_error",
] as const;
export const DEFAULT_POINT_LOSS: PointLoss = "squared_error";

export const POINT_LOSS_LABELS: Record<PointLoss, string> = {
  squared_error: "L2 Squared Error (mean estimator)",
  absolute_error: "L1 Absolute Error (MAE-aligned estimator, Stage 27)",
};

export const SAMPLING_STRATEGIES: readonly SamplingStrategy[] = [
  "sobol",
  "sobol_simplex",
] as const;
export const DEFAULT_SAMPLING_STRATEGY: SamplingStrategy = "sobol";

export const SAMPLING_STRATEGY_LABELS: Record<SamplingStrategy, string> = {
  sobol_simplex:
    "Optical-Simplex Sobol (0% rejection, full opaque + IR-transparent NanoPE coverage; Stage 30)",
  sobol: "Standard Hypercube Sobol (rejection filter on impossible garments)",
};

export const DEFAULT_SURROGATE_TARGETS: readonly MetricName[] = [
  "mean_skin_cooling_c",
  "mean_core_cooling_c",
  "skin_excess_degree_hours",
  "peak_core_temperature_c",
] as const;

export const ATLAS_CORE_TARGETS: readonly MetricName[] = [
  "mean_skin_cooling_c",
  "mean_core_cooling_c",
  "skin_excess_degree_hours",
] as const;

export const ALL_SURROGATE_TARGETS: readonly MetricName[] = [
  "mean_skin_cooling_c",
  "mean_core_cooling_c",
  "skin_excess_degree_hours",
  "core_excess_degree_hours",
  "peak_core_temperature_c",
  "peak_skin_temperature_c",
  "mean_skin_temperature_c",
  "skin_exceedance_fraction",
  "core_exceedance_fraction",
  "mean_set_cooling_c",
  "mean_set_temperature_c",
  "peak_set_temperature_c",
  "set_discomfort_degree_hours",
  "set_cold_degree_hours",
  "mean_comfort_benefit_degree_hours",
  "mean_environmental_heat_load_w_m2",
  "mean_heat_load_reduction_w_m2",
  "mean_sweat_loss_g",
  "peak_dehydration_percent",
] as const;

export type TrainingHyperparameters = {
  targets?: MetricName[];
  point_loss?: PointLoss;
  max_iter?: number;
  max_leaf_nodes?: number;
  learning_rate?: number;
  min_samples_leaf?: number;
  l2_regularization?: number;
  mlp_hidden_layers?: number[];
  mlp_ensemble_size?: number;
  lower_quantile?: number;
  upper_quantile?: number;
  city_holdout_folds?: number | null;
};

export const DEFAULT_TRAINING_HYPERPARAMETERS: Required<TrainingHyperparameters> = {
  targets: [...DEFAULT_SURROGATE_TARGETS],
  point_loss: DEFAULT_POINT_LOSS,
  max_iter: 300,
  max_leaf_nodes: 31,
  learning_rate: 0.08,
  min_samples_leaf: 40,
  l2_regularization: 0.0,
  mlp_hidden_layers: [64, 32],
  mlp_ensemble_size: 5,
  lower_quantile: 0.1,
  upper_quantile: 0.9,
  city_holdout_folds: null,
};

export const REGRESSOR_LABELS: Record<RegressorType, string> = {
  gradient_boosting: "Gradient Boosting + Quantile / Conformal",
  mlp_ensemble: "Small Neural Network (MLP) Ensemble + Spread / Conformal",
};

export const DATASET_MATERIAL_COUNTS = [
  16, 32, 64, 128, 256, 512, 1024, 2048, 4096,
] as const;

export type AggregateOptions = Required<AggregateRuleFields>;

export const AGGREGATE_DEFAULTS: AggregateOptions = {
  aggregate_mae_factor: 1.0,
  aggregate_minimum_air_temperature_c: 30.0,
  aggregate_minimum_solar_radiation_w_m2: 300.0,
  aggregate_exposure_match_mode: "all",
};

export const FEATURE_SET_OPTIONS: { value: FeatureSet; label: string; anchoredOnly: boolean }[] = [
  { value: "regime_informed", label: "Regime-informed (anchor state, Stage 20)", anchoredOnly: true },
  { value: "physics_informed", label: "Physics-informed", anchoredOnly: false },
  { value: "base", label: "Base", anchoredOnly: false },
];

export function featureSetAllowed(featureSet: FeatureSet, targetMode: TargetMode): boolean {
  return featureSet !== REGIME_FEATURE_SET || targetMode === ANCHORED_TARGET_MODE;
}

export function featureSetOptionsFor(targetMode: TargetMode) {
  return FEATURE_SET_OPTIONS
    .filter((option) => !option.anchoredOnly || targetMode === ANCHORED_TARGET_MODE)
    .map(({ value, label }) => ({ value, label }));
}

export function normalizeFeatureSet(featureSet: FeatureSet, targetMode: TargetMode): FeatureSet {
  return featureSetAllowed(featureSet, targetMode) ? featureSet : "physics_informed";
}

export function validateAggregateOptions(options: AggregateOptions): string | null {
  if (!(options.aggregate_mae_factor > 0 && options.aggregate_mae_factor <= 3)) {
    return "Aggregate MAE factor must be in (0, 3].";
  }
  const air = options.aggregate_minimum_air_temperature_c;
  if (air !== null && (air < -50 || air > 70)) {
    return "Aggregate minimum air temperature must be in [-50, 70] °C.";
  }
  const ghi = options.aggregate_minimum_solar_radiation_w_m2;
  if (ghi !== null && (ghi < 0 || ghi > 1500)) {
    return "Aggregate minimum GHI must be in [0, 1500] W/m².";
  }
  return null;
}

export function aggregateFactorRelaxed(
  options: Pick<AggregateOptions, "aggregate_mae_factor">,
): boolean {
  return options.aggregate_mae_factor > 1 + 1e-9;
}

export function trainingRequest(
  dataset: Pick<SurrogateDataset, "id" | "name">,
  featureSet: FeatureSet,
  targetMode: TargetMode,
  aggregate: AggregateOptions,
  regressorType: RegressorType = DEFAULT_REGRESSOR_TYPE,
  hyperparams?: TrainingHyperparameters,
): SurrogateTrainingCreate {
  const resolved = normalizeFeatureSet(featureSet, targetMode);
  const suffix = targetMode === ANCHORED_TARGET_MODE ? "anchored" : "absolute";
  const familySuffix = regressorType === "mlp_ensemble" ? " mlp-ensemble" : "";
  const lossSuffix =
    regressorType === "gradient_boosting" && hyperparams?.point_loss === "absolute_error"
      ? " l1"
      : "";

  const extra: Partial<SurrogateTrainingCreate> = {};
  if (hyperparams) {
    if (hyperparams.targets && hyperparams.targets.length > 0) {
      extra.targets = [...hyperparams.targets];
    }
    if (hyperparams.point_loss && hyperparams.point_loss !== DEFAULT_POINT_LOSS) {
      extra.point_loss = hyperparams.point_loss;
    }
    if (hyperparams.max_iter !== undefined && hyperparams.max_iter !== 300) {
      extra.max_iter = hyperparams.max_iter;
    }
    if (hyperparams.max_leaf_nodes !== undefined && hyperparams.max_leaf_nodes !== 31) {
      extra.max_leaf_nodes = hyperparams.max_leaf_nodes;
    }
    if (hyperparams.learning_rate !== undefined && Math.abs(hyperparams.learning_rate - 0.08) > 1e-9) {
      extra.learning_rate = hyperparams.learning_rate;
    }
    if (hyperparams.min_samples_leaf !== undefined && hyperparams.min_samples_leaf !== 40) {
      extra.min_samples_leaf = hyperparams.min_samples_leaf;
    }
    if (hyperparams.l2_regularization !== undefined && hyperparams.l2_regularization > 0) {
      extra.l2_regularization = hyperparams.l2_regularization;
    }
    if (hyperparams.mlp_hidden_layers && hyperparams.mlp_hidden_layers.length > 0) {
      const isDefault =
        hyperparams.mlp_hidden_layers.length === 2 &&
        hyperparams.mlp_hidden_layers[0] === 64 &&
        hyperparams.mlp_hidden_layers[1] === 32;
      if (!isDefault) extra.mlp_hidden_layers = [...hyperparams.mlp_hidden_layers];
    }
    if (hyperparams.mlp_ensemble_size !== undefined && hyperparams.mlp_ensemble_size !== 5) {
      extra.mlp_ensemble_size = hyperparams.mlp_ensemble_size;
    }
    if (hyperparams.lower_quantile !== undefined && Math.abs(hyperparams.lower_quantile - 0.1) > 1e-9) {
      extra.lower_quantile = hyperparams.lower_quantile;
    }
    if (hyperparams.upper_quantile !== undefined && Math.abs(hyperparams.upper_quantile - 0.9) > 1e-9) {
      extra.upper_quantile = hyperparams.upper_quantile;
    }
    if (hyperparams.city_holdout_folds !== undefined && hyperparams.city_holdout_folds !== null) {
      extra.city_holdout_folds = Math.trunc(hyperparams.city_holdout_folds);
    }
  }

  return {
    name: `${dataset.name} ${suffix} ${resolved}${familySuffix}${lossSuffix}`,
    dataset_id: dataset.id,
    feature_set: resolved,
    target_mode: targetMode,
    regressor_type: regressorType,
    ...extra,
    ...aggregate,
  };
}

export function hasStateAnchors(chunk: Pick<SurrogateDatasetChunk, "anchor_format">): boolean {
  return (chunk.anchor_format ?? 0) >= ANCHOR_FORMAT_STATE;
}

export function anchorFormatLabel(
  chunk: Pick<SurrogateDatasetChunk, "anchor_format" | "anchor_file_path">,
): string {
  if (hasStateAnchors(chunk)) return "metrics + state (v2)";
  if (chunk.anchor_format === 1 || chunk.anchor_file_path) return "metrics only (v1)";
  return "none";
}

export function stateAnchorProgress(
  chunks: SurrogateDatasetChunk[],
): { ready: number; total: number; complete: boolean } {
  const relevant = chunks.filter((chunk) =>
    chunk.status === "completed" && (chunk.row_count ?? 1) > 0,
  );
  const ready = relevant.filter(hasStateAnchors).length;
  return {
    ready,
    total: relevant.length,
    complete: relevant.length > 0 && ready === relevant.length,
  };
}

```

### File: `frontend/src/lib/sweep-2d.ts`
```typescript
/**
 * Stage 29 (ADR 0029): Pure helpers for 2D Contour / Heatmap Surrogate Sweeps,
 * variable-bound clamping when loading Literature Presets or Material Library
 * garments, and 2D CSV grid export.
 */
import type { DecisionVariable, MetricName } from "@/types/optimization";
import type { MaterialPrediction } from "@/types/surrogate";

export const FOUR_LITERATURE_ARCHETYPE_SLUGS = [
  "conventional-white-cotton",
  "nanope-ir-transparent",
  "tio2-pla-ptfe-metafabric",
  "selective-mir-window-emitter",
] as const;

/** 1 + 21*21 = 442 <= MAX_PREDICTION_MATERIALS (500). */
export const SWEEP_2D_FAST_RESOLUTION = 21;

/** 1 + 7*7 = 50 <= PHYSICS_LIMIT_PER_REQUEST (64). */
export const SWEEP_2D_FALLBACK_RESOLUTION = 7;

export function linspace2D(lower: number, upper: number, count: number): number[] {
  if (count <= 1) return [lower];
  return Array.from({ length: count }, (_, i) =>
    Number((lower + ((upper - lower) * i) / (count - 1)).toFixed(6)),
  );
}

/**
 * Clamp projected garment parameters into the surrogate model's [lower, upper]
 * training domain so loaded presets never fail out-of-range checks unintentionally.
 */
export function clampToVariableBounds(
  parameters: Record<string, number>,
  variables: readonly DecisionVariable[],
): { clamped: Record<string, number>; clampedNames: string[] } {
  const clamped: Record<string, number> = { ...parameters };
  const clampedNames: string[] = [];
  for (const v of variables) {
    const raw = parameters[v.name];
    if (typeof raw !== "number" || !Number.isFinite(raw)) continue;
    if (raw < v.lower - 1e-9) {
      clamped[v.name] = v.lower;
      clampedNames.push(v.name);
    } else if (raw > v.upper + 1e-9) {
      clamped[v.name] = v.upper;
      clampedNames.push(v.name);
    }
  }
  return { clamped, clampedNames };
}

export function build2DSweepGrid(options: {
  baseParameters: Record<string, number>;
  xVar: DecisionVariable;
  yVar: DecisionVariable;
  resolution: number;
}): {
  xValues: number[];
  yValues: number[];
  materials: Record<string, number>[];
} {
  const res = Math.max(2, Math.trunc(options.resolution));
  const xValues = linspace2D(options.xVar.lower, options.xVar.upper, res);
  const yValues = linspace2D(options.yVar.lower, options.yVar.upper, res);
  const materials: Record<string, number>[] = [];

  for (const y of yValues) {
    for (const x of xValues) {
      materials.push({
        ...options.baseParameters,
        [options.xVar.name]: x,
        [options.yVar.name]: y,
      });
    }
  }

  return { xValues, yValues, materials };
}

export type Best2DCell = {
  xIndex: number;
  yIndex: number;
  x: number;
  y: number;
  value: number;
  parameters: Record<string, number>;
};

const LOWER_IS_BETTER_TARGETS = new Set<MetricName>([
  "mean_skin_temperature_c",
  "peak_skin_temperature_c",
  "peak_core_temperature_c",
  "skin_exceedance_fraction",
  "core_exceedance_fraction",
  "skin_excess_degree_hours",
  "core_excess_degree_hours",
  "mean_set_temperature_c",
  "peak_set_temperature_c",
  "set_discomfort_degree_hours",
  "set_cold_degree_hours",
  "mean_environmental_heat_load_w_m2",
  "mean_sweat_loss_g",
  "peak_dehydration_percent",
]);

export function extractPredictionMetric(
  prediction: MaterialPrediction | undefined,
  target: MetricName,
): number | null {
  if (!prediction || !prediction.valid) return null;
  if (prediction.source === "physics" && prediction.physics?.[target] !== undefined) {
    const val = prediction.physics[target];
    return typeof val === "number" && Number.isFinite(val) ? val : null;
  }
  const sur = prediction.surrogate?.[target]?.value;
  if (typeof sur === "number" && Number.isFinite(sur)) return sur;
  const phy = prediction.physics?.[target];
  return typeof phy === "number" && Number.isFinite(phy) ? phy : null;
}

export function reshape2DSweepMatrix(options: {
  predictions: readonly MaterialPrediction[];
  xValues: readonly number[];
  yValues: readonly number[];
  target: MetricName;
}): {
  z: (number | null)[][];
  validCount: number;
  invalidCount: number;
  bestCell: Best2DCell | null;
} {
  const { predictions, xValues, yValues, target } = options;
  const nx = xValues.length;
  const ny = yValues.length;
  const z: (number | null)[][] = [];
  const minimize = LOWER_IS_BETTER_TARGETS.has(target);

  let validCount = 0;
  let invalidCount = 0;
  let bestCell: Best2DCell | null = null;

  for (let iy = 0; iy < ny; iy += 1) {
    const row: (number | null)[] = [];
    for (let ix = 0; ix < nx; ix += 1) {
      const idx = iy * nx + ix;
      const pred = predictions[idx];
      if (!pred || !pred.valid) {
        invalidCount += 1;
        row.push(null);
        continue;
      }
      const val = extractPredictionMetric(pred, target);
      if (val === null) {
        row.push(null);
        continue;
      }
      validCount += 1;
      row.push(val);
      if (
        bestCell === null ||
        (minimize ? val < bestCell.value : val > bestCell.value)
      ) {
        bestCell = {
          xIndex: ix,
          yIndex: iy,
          x: xValues[ix],
          y: yValues[iy],
          value: val,
          parameters: pred.parameters,
        };
      }
    }
    z.push(row);
  }

  return { z, validCount, invalidCount, bestCell };
}

function csvCell(v: string | number | boolean | null | undefined): string {
  if (v === null || v === undefined) return "";
  const s = String(v);
  if (/[",\n\r]/.test(s)) {
    return `"${s.replace(/"/g, '""')}"`;
  }
  return s;
}

export function sweep2DToCsv(options: {
  xName: string;
  yName: string;
  target: MetricName;
  xValues: readonly number[];
  yValues: readonly number[];
  predictions: readonly MaterialPrediction[];
}): string {
  const { xName, yName, target, xValues, yValues, predictions } = options;
  const header = [
    xName,
    yName,
    "valid",
    "source",
    "within_domain",
    `${target}_value`,
    `${target}_surrogate_lower`,
    `${target}_surrogate_upper`,
    `${target}_physics`,
    "message",
  ];
  const lines = [header.join(",")];
  const nx = xValues.length;
  for (let iy = 0; iy < yValues.length; iy += 1) {
    for (let ix = 0; ix < nx; ix += 1) {
      const pred = predictions[iy * nx + ix];
      const sur = pred?.surrogate?.[target];
      const phy = pred?.physics?.[target];
      const val = extractPredictionMetric(pred, target);
      lines.push(
        [
          csvCell(xValues[ix]),
          csvCell(yValues[iy]),
          csvCell(pred?.valid ?? false),
          csvCell(pred?.source ?? "none"),
          csvCell(pred?.within_domain ?? false),
          csvCell(val),
          csvCell(sur?.lower ?? null),
          csvCell(sur?.upper ?? null),
          csvCell(phy ?? null),
          csvCell(pred?.message ?? null),
        ].join(","),
      );
    }
  }
  return lines.join("\n");
}

```

### File: `frontend/src/lib/temporal.ts`
```typescript
import type { ModelUse, SurrogateModel, TemporalStatus } from "@/types/surrogate";

export const TEMPORAL_LABELS: Record<TemporalStatus, string> = {
  in_training: "training year",
  validated_extrapolation: "unseen year · leave-one-year validated",
  unvalidated_extrapolation: "unseen year · not validated",
};

export const TEMPORAL_TONE: Record<TemporalStatus, string> = {
  in_training: "bg-emerald-950 text-emerald-300",
  validated_extrapolation: "bg-cyan-950 text-cyan-300",
  unvalidated_extrapolation: "bg-amber-950 text-amber-300",
};

export function temporalStatus(year: number, trainingYears: readonly number[], validated: boolean): TemporalStatus {
  if (trainingYears.includes(year)) return "in_training";
  return validated ? "validated_extrapolation" : "unvalidated_extrapolation";
}

export function modelTemporalStatus(
  model: Pick<SurrogateModel, "training_years" | "temporal_validated_uses">,
  year: number,
  use: ModelUse = "prediction",
): TemporalStatus {
  const uses = model.temporal_validated_uses ?? [];
  const validated =
    uses.includes(use) ||
    (use !== "prediction" && uses.includes("prediction"));
  return temporalStatus(year, model.training_years ?? [], validated);
}

export function formatYears(years: readonly number[] | null | undefined): string {
  const sorted = [...new Set(years ?? [])].sort((a, b) => a - b);
  if (sorted.length === 0) return "—";
  const parts: string[] = [];
  let start = sorted[0];
  let previous = sorted[0];
  for (const year of [...sorted.slice(1), Number.NaN]) {
    if (year === previous + 1) {
      previous = year;
      continue;
    }
    parts.push(start === previous ? String(start) : `${start}–${previous}`);
    start = previous = year;
  }
  return parts.join(", ");
}

```

### File: `frontend/src/lib/time-series.ts`
```typescript
import type { TimeSeriesPoint } from "@/types/simulation";

/** Series that may be null on the wire or absent on pre-Stage-3/Stage-24 results. */
export type OptionalSeriesKey =
  | "maximum_evaporation_w_m2"
  | "skin_wettedness"
  | "clothing_surface_temperature_c"
  | "skin_blood_flow_kg_h_m2"
  | "solar_incident_w_m2"
  | "solar_absorbed_by_textile_w_m2"
  | "solar_transmitted_w_m2"
  | "longwave_window_w_m2"
  | "sky_temperature_c"
  | "surround_temperature_c"
  | "set_temperature_c"
  | "thermal_sensation"
  | "thermal_discomfort"
  | "cumulative_skin_excess_degree_hours"
  | "cumulative_core_excess_degree_hours";

export function hasOptionalSeries(
  points: TimeSeriesPoint[],
  key: OptionalSeriesKey,
): boolean {
  return points.some((point) => typeof point[key] === "number");
}

export function pluckOptionalSeries(
  points: TimeSeriesPoint[],
  key: OptionalSeriesKey,
): Array<number | null> {
  return points.map((point) => {
    const value = point[key];

    return typeof value === "number" && Number.isFinite(value) ? value : null;
  });
}

```

### File: `frontend/src/lib/use-global-batch.ts`
```typescript
"use client";

import { useCallback, useEffect, useRef, useState } from "react";

import { getGlobalBatch, getGlobalBatchEventsUrl } from "@/lib/api-client";
import {
  isTerminalBatchStatus,
  mergeBatchProgress,
  progressRequiresDetailReload,
} from "@/lib/global-batch-progress";
import type { GlobalBatchDetail, GlobalBatchProgressEvent } from "@/types/global-batch";

export type BatchTransport = "sse" | "polling" | "idle";

const POLL_INTERVAL_MS = 3000;
const POLL_INTERVAL_ON_ERROR_MS = 5000;

export function useGlobalBatch(batchId: string) {
  const [batch, setBatch] = useState<GlobalBatchDetail | null>(null);
  const [error, setError] = useState("");
  const [transport, setTransport] = useState<BatchTransport>("idle");
  const [revision, setRevision] = useState(0);
  const batchRef = useRef<GlobalBatchDetail | null>(null);

  useEffect(() => {
    batchRef.current = batch;
  }, [batch]);

  const refresh = useCallback(async () => {
    const detail = await getGlobalBatch(batchId);
    setBatch(detail);
    setError("");
    return detail;
  }, [batchId]);

  /** Restart the subscription (after retry, for example). */
  const resubscribe = useCallback(() => setRevision((current) => current + 1), []);

  useEffect(() => {
    let disposed = false;
    let pollTimer: number | null = null;
    let eventSource: EventSource | null = null;

    function message(caught: unknown, fallback: string) {
      return caught instanceof Error ? caught.message : fallback;
    }

    async function loadDetail(): Promise<GlobalBatchDetail | null> {
      try {
        const detail = await getGlobalBatch(batchId);
        if (!disposed) {
          setBatch(detail);
          setError("");
        }
        return detail;
      } catch (caught) {
        if (!disposed) setError(message(caught, "Unable to load the global analysis."));
        return null;
      }
    }

    function stopPolling() {
      if (pollTimer !== null) {
        window.clearTimeout(pollTimer);
        pollTimer = null;
      }
    }

    function startPolling() {
      setTransport("polling");

      async function tick() {
        const detail = await loadDetail();
        if (disposed) return;
        if (detail && isTerminalBatchStatus(detail.status)) {
          setTransport("idle");
          return;
        }
        pollTimer = window.setTimeout(tick, detail ? POLL_INTERVAL_MS : POLL_INTERVAL_ON_ERROR_MS);
      }

      pollTimer = window.setTimeout(tick, POLL_INTERVAL_MS);
    }

    function startStream() {
      if (typeof EventSource === "undefined") {
        startPolling();
        return;
      }

      try {
        eventSource = new EventSource(getGlobalBatchEventsUrl(batchId));
      } catch {
        startPolling();
        return;
      }

      setTransport("sse");

      eventSource.addEventListener("progress", (event) => {
        if (disposed) return;
        try {
          const parsed = JSON.parse((event as MessageEvent<string>).data) as GlobalBatchProgressEvent;
          const needsReload = progressRequiresDetailReload(batchRef.current, parsed);
          setBatch((current) => (current ? mergeBatchProgress(current, parsed) : current));
          if (needsReload) void loadDetail();
        } catch {
          setError("Failed to parse batch progress data.");
        }
      });

      eventSource.addEventListener("terminal", () => {
        eventSource?.close();
        eventSource = null;
        void loadDetail().then(() => {
          if (!disposed) setTransport("idle");
        });
      });

      eventSource.onerror = () => {
        // Proxy without SSE support, network blip, or server restart: fall back.
        eventSource?.close();
        eventSource = null;
        if (!disposed) startPolling();
      };
    }

    void loadDetail().then((detail) => {
      if (disposed || !detail) {
        if (!disposed) startPolling();
        return;
      }
      if (isTerminalBatchStatus(detail.status)) {
        setTransport("idle");
        return;
      }
      startStream();
    });

    return () => {
      disposed = true;
      stopPolling();
      eventSource?.close();
    };
  }, [batchId, revision]);

  return { batch, error, setError, transport, refresh, resubscribe };
}
```

### File: `frontend/src/lib/use-simulation-job.ts`
```typescript
"use client";

import { useCallback, useEffect, useRef, useState } from "react";

import {
  cancelSimulationJob,
  getSimulationEventsUrl,
  getSimulationJob,
  getSimulationResult,
} from "@/lib/api-client";
import type { SimulationJob, WeatherSimulationResponse } from "@/types/simulation";

export type JobTransport = "sse" | "polling" | "idle";

const TERMINAL = new Set<SimulationJob["status"]>(["completed", "failed", "cancelled"]);
const POLL_MS = 3000;
const POLL_ON_ERROR_MS = 5000;

export function isTerminalJobStatus(status: string): boolean {
  return TERMINAL.has(status as SimulationJob["status"]);
}

/** Same reliability pattern as useGlobalBatch: load, stream, fall back to
 *  polling, stop at a terminal status, ignore stale snapshots. */
export function useSimulationJob(jobId: string) {
  const [job, setJob] = useState<SimulationJob | null>(null);
  const [result, setResult] = useState<WeatherSimulationResponse | null>(null);
  const [error, setError] = useState("");
  const [resultError, setResultError] = useState("");
  const [transport, setTransport] = useState<JobTransport>("idle");
  const [revision, setRevision] = useState(0);
  const updatedAtRef = useRef<number>(0);

  const applyJob = useCallback((next: SimulationJob) => {
    const stamp = new Date(next.updated_at).getTime();
    // SSE and polling race; never let an older snapshot overwrite a newer one.
    if (Number.isFinite(stamp) && stamp < updatedAtRef.current) return;
    if (Number.isFinite(stamp)) updatedAtRef.current = stamp;
    setJob((current) => (current ? { ...current, ...next } : next));
  }, []);

  const loadResult = useCallback(async () => {
    setResultError("");
    try {
      setResult(await getSimulationResult(jobId));
    } catch (caught) {
      setResultError(caught instanceof Error ? caught.message : "Failed to load simulation result");
    }
  }, [jobId]);

  const refresh = useCallback(async () => {
    const detail = await getSimulationJob(jobId);
    applyJob(detail);
    return detail;
  }, [jobId, applyJob]);

  const cancel = useCallback(async () => {
    const updated = await cancelSimulationJob(jobId);
    applyJob(updated);
  }, [jobId, applyJob]);

  const resubscribe = useCallback(() => setRevision((r) => r + 1), []);

  useEffect(() => {
    let disposed = false;
    let pollTimer: number | null = null;
    let eventSource: EventSource | null = null;

    async function load(): Promise<SimulationJob | null> {
      try {
        const detail = await getSimulationJob(jobId);
        if (!disposed) {
          applyJob(detail);
          setError("");
        }
        return detail;
      } catch (caught) {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Failed to load simulation job");
        return null;
      }
    }

    function startPolling() {
      setTransport("polling");
      async function tick() {
        const detail = await load();
        if (disposed) return;
        if (detail && isTerminalJobStatus(detail.status)) {
          setTransport("idle");
          return;
        }
        pollTimer = window.setTimeout(tick, detail ? POLL_MS : POLL_ON_ERROR_MS);
      }
      pollTimer = window.setTimeout(tick, POLL_MS);
    }

    function startStream() {
      if (typeof EventSource === "undefined") return startPolling();
      try {
        eventSource = new EventSource(getSimulationEventsUrl(jobId));
      } catch {
        return startPolling();
      }
      setTransport("sse");

      const onProgress = (event: Event) => {
        if (disposed) return;
        try {
          applyJob(JSON.parse((event as MessageEvent<string>).data) as SimulationJob);
        } catch {
          setError("Failed to parse job progress data");
        }
      };

      eventSource.addEventListener("progress", onProgress);
      eventSource.addEventListener("terminal", (event) => {
        onProgress(event);
        eventSource?.close();
        eventSource = null;
        if (!disposed) setTransport("idle");
      });
      eventSource.onerror = () => {
        eventSource?.close();
        eventSource = null;
        if (!disposed) startPolling();
      };
    }

    void load().then((detail) => {
      if (disposed) return;
      if (!detail) return startPolling();
      if (isTerminalJobStatus(detail.status)) return setTransport("idle");
      startStream();
    });

    return () => {
      disposed = true;
      if (pollTimer !== null) window.clearTimeout(pollTimer);
      eventSource?.close();
    };
  }, [jobId, revision, applyJob]);

    useEffect(() => {
    if (job?.status !== "completed" || result !== null || resultError !== "") return;

    let cancelled = false;
    (async () => {
        try {
        const data = await getSimulationResult(jobId);
        if (!cancelled) setResult(data);
        } catch (caught) {
        if (!cancelled) {
            setResultError(caught instanceof Error ? caught.message : "Failed to load simulation result");
        }
        }
    })();

    return () => {
        cancelled = true;
    };
    }, [job?.status, result, resultError, jobId]);

  return { job, result, error, resultError, transport, refresh, cancel, resubscribe, retryResult: loadResult };
}
```

### File: `frontend/src/lib/weather-sources.ts`
```typescript
/**
 * Stage 22 (ADR 0022): pure helpers for the multi-source weather pipeline.
 * No React and no network access, so everything here is unit-tested.
 */
import type { EnvironmentAssumptions } from "@/types/simulation";
import type { CustomSiteCreate, WeatherPrefetchStatus, WeatherSourceId } from "@/types/weather";

/** Mirrors DEFAULT_WEATHER_SOURCE in the backend. */
export const DEFAULT_WEATHER_SOURCE: WeatherSourceId = "open_meteo_era5";

export const WEATHER_SOURCE_IDS: WeatherSourceId[] = [
  "open_meteo_era5",
  "nasa_power",
  "open_meteo_forecast",
];

export const WEATHER_SOURCE_LABELS: Record<WeatherSourceId, string> = {
  open_meteo_era5: "ERA5 via Open-Meteo (default)",
  nasa_power: "NASA POWER (MERRA-2 / CERES)",
  open_meteo_forecast: "Open-Meteo Forecast (near-real-time NWP)",
};

/** Label for any source id, including ids the frontend does not know yet. */
export function weatherSourceLabel(source: string | null | undefined): string {
  if (!source) return WEATHER_SOURCE_LABELS[DEFAULT_WEATHER_SOURCE];
  return WEATHER_SOURCE_LABELS[source as WeatherSourceId] ?? source;
}

/** The backend omits `weather_source` when it is the default; missing means ERA5. */
export function effectiveWeatherSource(
  assumptions: Partial<EnvironmentAssumptions> | null | undefined,
): WeatherSourceId {
  return assumptions?.weather_source ?? DEFAULT_WEATHER_SOURCE;
}

/**
 * Copy of `assumptions` with the given source. The key is removed for the default source so
 * that requests (and stored defaults) look exactly like those made before Stage 22.
 */
export function withWeatherSource<T extends Partial<EnvironmentAssumptions>>(
  assumptions: T,
  source: WeatherSourceId,
): T {
  const copy = { ...assumptions };
  if (source === DEFAULT_WEATHER_SOURCE) {
    delete copy.weather_source;
  } else {
    copy.weather_source = source;
  }
  return copy;
}

// ---------------------------------------------------------------------------
// Custom sites
// ---------------------------------------------------------------------------

export const SITE_ID_PATTERN = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
export const CLIMATE_TYPE_PATTERN = /^[a-z0-9_]{1,40}$/;
export const SITE_ID_MAX_LENGTH = 40;

/** "São Paulo (Centro)" -> "sao-paulo-centro"; at most 40 characters. */
export function slugifySiteId(name: string): string {
  return name
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, SITE_ID_MAX_LENGTH)
    .replace(/-+$/g, "");
}

/** Form state of the add-site form; numeric inputs are kept as strings while editing. */
export type SiteForm = {
  id: string;
  name: string;
  country: string;
  latitude: string;
  longitude: string;
  elevation_m: string;
  timezone: string;
  climate_type: string;
  note: string;
};

export type SiteFormErrors = Partial<Record<keyof SiteForm, string>>;

export const EMPTY_SITE_FORM: SiteForm = {
  id: "",
  name: "",
  country: "",
  latitude: "",
  longitude: "",
  elevation_m: "0",
  timezone: "",
  climate_type: "unspecified",
  note: "",
};

function parseNumber(raw: string): number | null {
  if (raw.trim() === "") return null;
  const value = Number(raw);
  return Number.isFinite(value) ? value : null;
}

function checkRange(
  raw: string,
  label: string,
  min: number,
  max: number,
): string | undefined {
  if (raw.trim() === "") return `${label} is required.`;
  const value = parseNumber(raw);
  if (value === null) return `${label} must be a number.`;
  if (value < min || value > max) return `${label} must be between ${min} and ${max}.`;
  return undefined;
}

/** Client-side mirror of CustomSiteCreate validation. Empty object = valid. */
export function validateSiteForm(form: SiteForm): SiteFormErrors {
  const errors: SiteFormErrors = {};
  const id = form.id.trim();

  if (!id) errors.id = "Site id is required.";
  else if (id.length < 2 || id.length > SITE_ID_MAX_LENGTH) {
    errors.id = `Site id must be 2–${SITE_ID_MAX_LENGTH} characters.`;
  } else if (!SITE_ID_PATTERN.test(id)) {
    errors.id = "Use lowercase letters and digits separated by single hyphens.";
  }

  if (!form.name.trim()) errors.name = "Name is required.";
  if (!form.country.trim()) errors.country = "Country is required.";

  const latitude = checkRange(form.latitude, "Latitude", -90, 90);
  if (latitude) errors.latitude = latitude;
  const longitude = checkRange(form.longitude, "Longitude", -180, 180);
  if (longitude) errors.longitude = longitude;
  const elevation = checkRange(form.elevation_m, "Elevation", -430, 8850);
  if (elevation) errors.elevation_m = elevation;

  const timezone = form.timezone.trim();
  if (!timezone) errors.timezone = "Timezone is required.";
  else if (!/^[A-Za-z_]+(?:\/[A-Za-z0-9_+-]+)*$/.test(timezone) && timezone !== "UTC") {
    errors.timezone = "Use an IANA timezone such as Europe/Berlin.";
  }

  const climate = form.climate_type.trim();
  if (climate && !CLIMATE_TYPE_PATTERN.test(climate)) {
    errors.climate_type = "Use lowercase letters, digits and underscores (max 40).";
  }

  return errors;
}

/** Converts a valid form into the request body. Call validateSiteForm first. */
export function siteFormToCreate(form: SiteForm): CustomSiteCreate {
  const note = form.note.trim();
  return {
    id: form.id.trim(),
    name: form.name.trim(),
    country: form.country.trim(),
    latitude: Number(form.latitude),
    longitude: Number(form.longitude),
    elevation_m: Number(form.elevation_m),
    timezone: form.timezone.trim(),
    climate_type: form.climate_type.trim() || "unspecified",
    note: note ? note : null,
  };
}

// ---------------------------------------------------------------------------
// Prefetch and catalog
// ---------------------------------------------------------------------------

export const PREFETCH_MAX_MONTHS = 24;
export const PREFETCH_MAX_CITIES = 30;

function parseMonth(value: string): number | null {
  const match = /^(\d{4})-(\d{2})$/.exec(value);
  if (!match) return null;
  const month = Number(match[2]);
  if (month < 1 || month > 12) return null;
  return Number(match[1]) * 12 + (month - 1);
}

/** Number of months in the inclusive range "YYYY-MM".."YYYY-MM"; 0 if invalid or reversed. */
export function monthRange(start: string, end: string): number {
  const a = parseMonth(start);
  const b = parseMonth(end);
  if (a === null || b === null || b < a) return 0;
  return b - a + 1;
}

/** 1536 -> "1.5 KB" (binary units). */
export function formatBytes(bytes: number | null | undefined): string {
  if (bytes == null || !Number.isFinite(bytes) || bytes < 0) return "—";
  const units = ["B", "KB", "MB", "GB", "TB"];
  let value = bytes;
  let unit = 0;
  while (value >= 1024 && unit < units.length - 1) {
    value /= 1024;
    unit += 1;
  }
  return unit === 0 ? `${value} B` : `${value.toFixed(1)} ${units[unit]}`;
}

const TERMINAL_PREFETCH_STATES = new Set(["SUCCESS", "FAILURE", "REVOKED"]);

export function isPrefetchTerminal(state: string | null | undefined): boolean {
  return !!state && TERMINAL_PREFETCH_STATES.has(state.toUpperCase());
}

/** Percent complete, 0–100. A finished task always reports 100. */
export function prefetchProgress(
  status: Pick<WeatherPrefetchStatus, "done" | "total" | "state"> | null | undefined,
): number {
  if (!status) return 0;
  if (isPrefetchTerminal(status.state) && status.state.toUpperCase() === "SUCCESS") return 100;
  if (!status.total || status.total <= 0) return 0;
  const percent = Math.round((status.done / status.total) * 100);
  return Math.min(100, Math.max(0, percent));
}

// ---------------------------------------------------------------------------
// Source comparison
// ---------------------------------------------------------------------------

export type AgreementTone = "good" | "fair" | "poor" | "none";

/** Classify agreement by |r|: ≥ 0.9 good, ≥ 0.7 fair, otherwise poor; no r -> none. */
export function agreementTone(row: { pearson_r: number | null | undefined }): AgreementTone {
  const r = row.pearson_r;
  if (r == null || !Number.isFinite(r)) return "none";
  const magnitude = Math.abs(r);
  if (magnitude >= 0.9) return "good";
  if (magnitude >= 0.7) return "fair";
  return "poor";
}

export const AGREEMENT_TONE_CLASS: Record<AgreementTone, string> = {
  good: "text-emerald-300",
  fair: "text-amber-300",
  poor: "text-red-300",
  none: "text-slate-500",
};

function pad(value: number): string {
  return String(value).padStart(2, "0");
}

/** July 1–31 of the previous calendar year: complete in every reanalysis source. */
export function defaultComparisonWindow(now: Date = new Date()): { start: string; end: string } {
  if (Number.isNaN(now.getTime())) throw new Error("Invalid date");
  const year = now.getFullYear() - 1;
  return { start: `${year}-07-01`, end: `${year}-07-31` };
}

/** Months of the previous calendar year for the prefetch form, e.g. 2025-06..2025-08. */
export function defaultPrefetchMonths(now: Date = new Date()): { start: string; end: string } {
  if (Number.isNaN(now.getTime())) throw new Error("Invalid date");
  const year = now.getFullYear() - 1;
  return { start: `${year}-${pad(6)}`, end: `${year}-${pad(8)}` };
}

/** Inclusive day count between two "YYYY-MM-DD" dates; 0 if invalid or reversed. */
export function daySpan(start: string, end: string): number {
  const a = Date.parse(`${start}T00:00:00Z`);
  const b = Date.parse(`${end}T00:00:00Z`);
  if (!Number.isFinite(a) || !Number.isFinite(b) || b < a) return 0;
  return Math.round((b - a) / 86_400_000) + 1;
}

export const COMPARISON_MAX_DAYS = 366;

```

### File: `frontend/src/types/atlas.ts`
```typescript
import type { ExposureMatchMode } from "@/types/global-batch";
import type { TargetPrediction, TemporalStatus } from "@/types/surrogate";

/** Stage 18 (ADR 0018): surrogate climate atlas. Mirrors the backend atlas schemas. */
export type AtlasStatus = "queued" | "running" | "completed" | "failed" | "cancelled";
export type AtlasCitySource = "surrogate" | "physics_required";

export const ALLOWED_GRID_RESOLUTIONS = [2.5, 5.0, 10.0] as const;
export const MAX_GRID_POINTS = 600;

export type AtlasGridSpec = {
  min_latitude: number;
  max_latitude: number;
  min_longitude: number;
  max_longitude: number;
  resolution_deg: number;
};

export type AtlasCreate = {
  name: string;
  model_id: string;
  /** null = every configured city (or resolved grid cells when `grid` is provided). */
  city_ids: string[] | null;
  year: number;
  start_month: number;
  end_month: number;
  sample_days_per_month: number;
  minimum_skin_improvement_c: number;
  minimum_air_temperature_c: number | null;
  minimum_solar_radiation_w_m2: number | null;
  exposure_match_mode: ExposureMatchMode;
  minimum_in_domain_share: number;
  include_custom_sites?: boolean;
  grid?: AtlasGridSpec | null;
};

export type AtlasEstimate = {
  city_count: number;
  sample_count: number;
  anchored: boolean;
  context_simulations: number;
  untrained_city_ids: string[];
  temporal_status: TemporalStatus;
  training_years: number[];
};

export type Atlas = {
  id: string;
  name: string;
  model_id: string | null;
  status: AtlasStatus;
  stage: string;
  progress: number;
  model_version: string;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  cancel_requested_at: string | null;
};

export type AtlasCityContext = {
  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;
  in_training: boolean;
  sample_count: number;
  skipped_sample_count: number;
  weighted_days: number;
  in_domain_weighted_days: number;
  eligible_weighted_days: number;
  in_domain_share: number;
};

export type AtlasContextSummary = {
  target_mode: string;
  sample_count: number;
  in_domain_sample_count: number;
  skipped_sample_count: number;
  context_simulations: number;
  cities: AtlasCityContext[];
  untrained_city_ids: string[];
  elapsed_seconds: number;
};

export type AtlasVerificationRecord = {
  batch_id: string;
  label: string;
  parameters: Record<string, number>;
  created_at: string;
};

export type AtlasDetail = Atlas & {
  request: AtlasCreate;
  summary: AtlasContextSummary | null;
  verifications: AtlasVerificationRecord[];
};

export type AtlasMaterial = {
  label: string;
  parameters: Record<string, number>;
};

export type AtlasCityPrediction = {
  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;
  source: AtlasCitySource;
  in_domain_share: number;
  weighted_days: number;
  eligible_weighted_days: number;
  annual_mean_skin_cooling_c: TargetPrediction | null;
  annual_mean_core_cooling_c: TargetPrediction | null;
  annual_mean_set_cooling_c?: TargetPrediction | null;
  adaptation_rate_percent: number | null;
  adaptation_rate_lower_percent: number | null;
  adaptation_rate_upper_percent: number | null;
  skin_excess_degree_hours_avoided: TargetPrediction | null;
  degree_hours_extrapolated: boolean;
  rank: number | null;
  annual_mean_heat_load_reduction_w_m2?: TargetPrediction | null;
  net_comfort_benefit_degree_hours?: TargetPrediction | null;
  overcooling_degree_hours?: TargetPrediction | null;
  rc_mean_sweat_loss_g?: TargetPrediction | null;
  peak_dehydration_percent?: TargetPrediction | null;
};

export type AtlasMaterialSummary = {
  surrogate_city_count: number;
  physics_required_city_count: number;
  mean_annual_skin_cooling_c: number | null;
  mean_annual_set_cooling_c?: number | null;
  mean_annual_heat_load_reduction_w_m2?: number | null;
  best_city_id: string | null;
  worst_city_id: string | null;
};

export type AtlasMaterialResult = {
  label: string;
  parameters: Record<string, number>;
  valid: boolean;
  message: string | null;
  out_of_range_variables: string[];
  cities: AtlasCityPrediction[];
  summary: AtlasMaterialSummary | null;
};

export type AtlasQueryResponse = {
  atlas_id: string;
  model_id: string;
  target_mode: string;
  values_trusted: boolean;
  accepted_uses: string[];
  minimum_in_domain_share: number;
  materials: AtlasMaterialResult[];
  prediction_rows: number;
  elapsed_ms: number;
  warnings: string[];
  temporal_status: TemporalStatus;
  training_years: number[];
  interval_calibrated?: boolean;
  grid?: AtlasGridSpec | null;
};

export type AtlasComparisonRow = {
  city_id: string;
  city_name: string;
  metric: string;
  atlas: number | null;
  atlas_lower: number | null;
  atlas_upper: number | null;
  physics: number | null;
  error: number | null;
  inside_interval: boolean | null;
  compared: boolean;
  reason: string | null;
};

export type AtlasMetricSummary = {
  metric: string;
  count: number;
  mae: number | null;
  bias: number | null;
  max_abs_error: number | null;
  interval_coverage: number | null;
  spearman: number | null;
  /** null = reported only, not gated. */
  limit: number | null;
  passed: boolean | null;
  physics_spread: number | null;
  rank_gated: boolean | null;
};

export type AtlasVerificationComparison = {
  atlas_id: string;
  batch_id: string;
  batch_status: string;
  label: string;
  parameters: Record<string, number>;
  rows: AtlasComparisonRow[];
  metrics: AtlasMetricSummary[];
  passed: boolean | null;
  warnings: string[];
};
```

### File: `frontend/src/types/benchmark.ts`
```typescript
import type {
  EnvironmentInput,
  MaterialInput,
  PersonInput,
} from "@/types/simulation";

/** Acceptance thresholds on the maximum absolute trajectory difference. */
export type BenchmarkTolerances = {
  core_temperature_c: number;
  skin_temperature_c: number;
};

export type GaggeBenchmarkRequest = {
  duration_minutes: number;
  environment: EnvironmentInput;
  person: PersonInput;
  material: MaterialInput;
  tolerances: BenchmarkTolerances;
};

export type BenchmarkMetric = {
  final_difference_c: number;
  maximum_absolute_difference_c: number;
  root_mean_square_difference_c: number;
  tolerance_c: number;
  passed: boolean;
};

export type BenchmarkSeriesPoint = {
  minute: number;
  prototype_core_temperature_c: number;
  prototype_skin_temperature_c: number;
  prototype_evaporation_w_m2: number;
  reference_core_temperature_c: number;
  reference_skin_temperature_c: number;
  reference_evaporation_w_m2: number;
};

export type PrototypeBenchmarkOutput = {
  core_temperature_c: number;
  skin_temperature_c: number;
  evaporation_w_m2: number;
  skin_wettedness: number;
  skin_blood_flow_kg_h_m2: number;
  energy_residual_percent: number;
};

export type GaggeModelOutput = {
  core_temperature_c: number;
  skin_temperature_c: number;
  skin_evaporation_w_m2: number;
  skin_heat_loss_w_m2: number;
  respiratory_heat_loss_w_m2: number;
  skin_blood_flow_kg_h_m2: number;
  skin_wettedness: number;
  standard_effective_temperature_c: number;
};

/** Port vs. library after 60 minutes (the only duration the library runs). */
export type ReferencePortParity = {
  library_core_temperature_c: number;
  port_core_temperature_c: number;
  library_skin_temperature_c: number;
  port_skin_temperature_c: number;
  maximum_absolute_difference_c: number;
};

export type GaggeBenchmarkResponse = {
  reference_model: string;
  reference_library: string;
  reference_library_version: string;
  environment_note: string;
  alignment_applied: string[];
  prototype: PrototypeBenchmarkOutput;
  gagge: GaggeModelOutput;
  difference_core_temperature_c: number;
  difference_skin_temperature_c: number;
  core_temperature: BenchmarkMetric;
  skin_temperature: BenchmarkMetric;
  passed: boolean;
  time_series: BenchmarkSeriesPoint[];
  reference_port_parity: ReferencePortParity;
  warning: string;
};
```

### File: `frontend/src/types/comparison.ts`
```typescript
export type BatchComparisonMember = {
  id: string; name: string; status: string; created_at: string; completed_city_count: number;
  environment_label: string; model_version: string | null; rc_material_name: string;
  met: number; walking_speed_m_s: number;
};

export type ComparisonRow = {
  city_id: string; city_name: string; country: string; metric: string;
  values: (number | null)[]; deltas: (number | null)[];
};

export type BatchComparison = {
  baseline_batch_id: string;
  members: BatchComparisonMember[];
  metrics: string[];
  common_city_ids: string[];
  missing_city_ids: Record<string, string[]>;
  rows: ComparisonRow[];
  summary: { metric: string; batch_id: string; city_count: number; mean: number | null; mean_delta: number | null }[];
  rank_agreement: { metric: string; batch_id: string; city_count: number; spearman: number | null }[];
  request_differences: { field: string; values: unknown[] }[];
  warnings: string[];
};

export type SimulationComparisonMember = {
  id: string;
  city_id: string;
  city_name: string;
  start_time_local: string;
  duration_minutes: number;
  output_interval_minutes: number;
  weather_source: string;
  environment_label: string;
  model_version: string | null;
  control_material_name: string;
  rc_material_name: string;
  rc_solar_reflectance: number;
  rc_infrared_emissivity: number;
  rc_infrared_emissivity_window: number | null;
  rc_infrared_emissivity_ground_facing: number | null;
  rc_clothing_insulation_clo: number;
  met: number;
  walking_speed_m_s: number;
  created_at: string;
};

export type SimulationMetricComparisonRow = {
  metric: string;
  values: (number | null)[];
  deltas: (number | null)[];
};

export type SimulationSeriesChannel =
  | "rc_skin_temperature_c"
  | "rc_core_temperature_c"
  | "control_skin_temperature_c"
  | "skin_cooling_c"
  | "core_cooling_c"
  | "rc_clothing_surface_temperature_c"
  | "rc_longwave_radiation_w_m2"
  | "rc_evaporation_w_m2"
  | "rc_absorbed_solar_w_m2"
  | "rc_set_temperature_c"
  | "rc_thermal_sensation"
  | "rc_cumulative_skin_excess_degree_hours"
  | "control_core_temperature_c"
  | "rc_thermal_discomfort";

export type SimulationSeriesPointComparison = {
  minute: number;
} & Record<SimulationSeriesChannel, (number | null)[]>;

export type SimulationComparison = {
  baseline_job_id: string;
  skin_threshold_c: number;
  core_threshold_c: number;
  members: SimulationComparisonMember[];
  metrics: string[];
  metric_rows: SimulationMetricComparisonRow[];
  aligned_minutes: number[];
  time_series: SimulationSeriesPointComparison[];
  request_differences: { field: string; values: unknown[] }[];
  warnings: string[];
};

```

### File: `frontend/src/types/global-batch.ts`
```typescript
import type {
  MaterialInput,
  PersonInput,
  EnvironmentAssumptions,
} from "@/types/simulation";


export type GlobalBatchStatus =
  | "queued"
  | "running"
  | "cancelling"
  | "cancelled"
  | "completed"
  | "partial_completed"
  | "failed";


export type GlobalCityStatus =
  | "queued"
  | "running"
  | "cancelled"
  | "completed"
  | "failed";


export type ExposureMatchMode =
  | "all"
  | "any";


export type AnalysisResolution =
  | "representative"
  | "daily";


export type ExecutionProfile =
  | "auto"
  | "standard"
  | "large";


export type GlobalCity = {
  id: string;
  name: string;
  country: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  climate_type: string;
};


export type HeatStressSummary = {
  skin_threshold_c: number;
  core_threshold_c: number;
  total_weighted_days: number;
  control_skin_excess_degree_hours: number;
  rc_skin_excess_degree_hours: number;
  skin_excess_degree_hours_avoided: number;
  skin_excess_reduction_percent: number | null;
  control_core_excess_degree_hours: number;
  rc_core_excess_degree_hours: number;
  core_excess_degree_hours_avoided: number;
  control_core_exceedance_days: number;
  rc_core_exceedance_days: number;
};

export type TwoSidedComfortSummary = {
  comfort_band_lower_set_c: number;
  comfort_band_upper_set_c: number;
  total_weighted_days: number;
  control_discomfort_degree_hours: number;
  rc_discomfort_degree_hours: number;
  net_comfort_benefit_degree_hours: number;
  control_cold_degree_hours: number;
  rc_cold_degree_hours: number;
  overcooling_degree_hours: number;
  overcooling_weighted_days: number;
  annual_mean_heat_load_reduction_w_m2?: number | null;
  control_mean_sweat_loss_g?: number | null;
  rc_mean_sweat_loss_g?: number | null;
};


export type GlobalBatchCreate = {
  name: string;
  city_ids: string[];

  year: number;
  start_month: number;
  end_month: number;

  analysis_resolution: AnalysisResolution;

  sample_days_per_month: number;
  daily_stride_days: number;

  execution_profile: ExecutionProfile;
  resume_from_checkpoint: boolean;

  enable_heatwave_analysis: boolean;
  heatwave_temperature_threshold_c: number;
  heatwave_minimum_consecutive_days: number;

  representative_day?: number | null;

  local_start_hour: number;
  duration_minutes: number;
  output_interval_minutes: number;

  minimum_skin_improvement_c: number;

  minimum_air_temperature_c:
    | number
    | null;

  minimum_solar_radiation_w_m2:
    | number
    | null;

  exposure_match_mode: ExposureMatchMode;

  skin_threshold_c: number;
  core_threshold_c: number;
  comfort_band_lower_set_c?: number;
  comfort_band_upper_set_c?: number;
  series_id?: string | null;
  diurnal_group_id?: string | null;

  person: PersonInput;
  control_material: MaterialInput;
  rc_material: MaterialInput;
  environment_assumptions?: EnvironmentAssumptions;
};


export type DailyAdaptationResult = {
  sample_date_local: string;
  weight_days: number;

  mean_air_temperature_c: number;
  maximum_air_temperature_c: number;

  mean_solar_radiation_w_m2: number;
  maximum_solar_radiation_w_m2: number;

  exposure_eligible: boolean;
  beneficial: boolean;

  average_skin_improvement_c: number;
  final_skin_improvement_c: number;
  average_core_improvement_c: number;
  maximum_skin_improvement_c: number;
  average_set_improvement_c?: number | null;

  weather_from_cache: boolean;
  mean_sky_temperature_c?: number | null;
  mean_surround_temperature_c?: number | null;

  // Heat-stress sample fields (Step 3.1 / SAMPLE_FIELDS)
  control_skin_excess_degree_hours?: number | null;
  rc_skin_excess_degree_hours?: number | null;
  skin_excess_degree_hours_avoided?: number | null;
  control_core_excess_degree_hours?: number | null;
  rc_core_excess_degree_hours?: number | null;
  control_core_exceeded?: number | null;
  // Stage 32 (ADR 0032)
  control_set_discomfort_degree_hours?: number | null;
  rc_set_discomfort_degree_hours?: number | null;
  control_set_cold_degree_hours?: number | null;
  rc_set_cold_degree_hours?: number | null;
  average_heat_load_reduction_w_m2?: number | null;
  control_sweat_loss_g?: number | null;
  rc_sweat_loss_g?: number | null;
  // Stage 36 (ADR 0036)
  ambient_uv_dose_sed?: number | null;
  rc_skin_uv_dose_sed?: number | null;
  peak_uv_index?: number | null;
};


export type MonthlyAdaptationResult = {
  month: number;

  sampled_day_count: number;
  eligible_sample_count: number;

  total_weighted_days: number;
  evaluated_weighted_days: number;
  beneficial_weighted_days: number;

  exposure_coverage_percent: number;
  skipped_weighted_days?: number;

  climate_adaptation_rate_percent:
    | number
    | null;

  average_skin_improvement_c:
    | number
    | null;

  average_core_improvement_c:
    | number
    | null;

  average_set_improvement_c?:
    | number
    | null;

  maximum_skin_improvement_c:
    | number
    | null;

  samples: DailyAdaptationResult[];

  representative_date_local?:
    | string
    | null;

  weight_days?:
    | number
    | null;

  final_skin_improvement_c?:
    | number
    | null;

  beneficial?:
    | boolean
    | null;

  // Heat-stress monthly fields (Step 3.1 / MONTHLY_FIELDS)
  control_skin_excess_degree_hours?: number | null;
  rc_skin_excess_degree_hours?: number | null;
  skin_excess_degree_hours_avoided?: number | null;
  control_core_excess_degree_hours?: number | null;
  rc_core_excess_degree_hours?: number | null;
  control_core_exceedance_days?: number | null;
  // Stage 32 (ADR 0032)
  control_set_discomfort_degree_hours?: number | null;
  rc_set_discomfort_degree_hours?: number | null;
  net_comfort_benefit_degree_hours?: number | null;
  control_set_cold_degree_hours?: number | null;
  rc_set_cold_degree_hours?: number | null;
  overcooling_degree_hours?: number | null;
  overcooling_weighted_days?: number | null;
};


export type HeatwaveEvent = {
  start_date_local: string;
  end_date_local: string;

  duration_days: number;

  mean_maximum_air_temperature_c: number;
  peak_air_temperature_c: number;

  mean_skin_improvement_c: number;
  p90_skin_improvement_c: number;

  beneficial_day_count: number;
};

export type LeaseState = "none" | "live" | "expired";

export type DataQualityInfo = {
  skipped_sample_count: number;
  skipped_weighted_days: number;
  skip_reasons: Record<string, number>;
  monthly_weather_payload_sha256: Record<string, string | null>;
  /** Stage 9 */
  checkpoints_discarded?: Array<{ month: number; reason: string }>;
  checkpoint_provenance?: {
    model_version: string;
    parameter_fingerprint: string;
    request_sha256: string;
  };
};

export type MetricDefinition = {
  display_name: string;
  formula?: string | null;
  interpretation?: string | null;
  inputs?: Record<string, unknown>;
  statistics_window?: string | null;
};

export type CityUvExposureSummary = {
  total_weighted_days: number;
  mean_uv_dose_sed: number;
  mean_rc_skin_uv_dose_sed: number;
  annual_ambient_uv_dose_sed: number;
  annual_rc_skin_uv_dose_sed: number;
  max_peak_uv_index: number;
  control_effective_upf: number;
  rc_effective_upf: number;
  rc_protection_category: "excellent" | "very_good" | "good" | "low";
};

export type GlobalCityResult = {
  id: string;
  batch_id: string;
  celery_task_id: string | null;

  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;

  status: GlobalCityStatus;
  stage: string;
  progress: number;

  climate_adaptation_rate_percent:
    | number
    | null;

  exposure_coverage_percent:
    | number
    | null;

  annual_average_skin_improvement_c:
    | number
    | null;

  annual_average_core_improvement_c:
    | number
    | null;

  annual_average_set_improvement_c?:
    | number
    | null;

  maximum_skin_improvement_c:
    | number
    | null;

  effective_cooling_hours:
    | number
    | null;

  sampled_day_count:
    | number
    | null;

  eligible_sample_count:
    | number
    | null;

  evaluated_weighted_days:
    | number
    | null;

  beneficial_weighted_days:
    | number
    | null;

  completed_month_count: number;

  last_checkpoint_month:
    | number
    | null;

  resumed_from_checkpoint: boolean;

  last_heartbeat_at:
    | string
    | null;

  skin_improvement_p50_c:
    | number
    | null;

  skin_improvement_p90_c:
    | number
    | null;

  skin_improvement_p95_c:
    | number
    | null;

  core_improvement_p50_c:
    | number
    | null;

  core_improvement_p90_c:
    | number
    | null;

  core_improvement_p95_c:
    | number
    | null;

  set_improvement_p50_c?:
    | number
    | null;

  set_improvement_p90_c?:
    | number
    | null;

  set_improvement_p95_c?:
    | number
    | null;

  heatwave_event_count:
    | number
    | null;

  longest_heatwave_days:
    | number
    | null;

  heatwave_events:
    | HeatwaveEvent[]
    | null;

  retry_count: number;

  monthly_results:
    | MonthlyAdaptationResult[]
    | null;

  error_message: string | null;
  started_at: string | null;
  completed_at: string | null;

  // Stage 8
  lease_owner?: string | null;
  lease_expires_at?: string | null;
  lease_state?: LeaseState;
  checkpoint_months?: number[];
  data_quality?: DataQualityInfo | null;
  metric_definitions?: Record<string, MetricDefinition> | null;

  // Stage 9
  heatwave_analysis_available?: boolean | null;
  heatwave_unavailable_reason?: string | null;
  heatwave_temperature_basis?: string | null;

  // Heat-stress summary (Stage 6.1)
  heat_stress?: HeatStressSummary | null;
  // Stage 32 (ADR 0032): two-sided comfort & overcooling summary
  two_sided_comfort?: TwoSidedComfortSummary | null;
  net_comfort_benefit_degree_hours?: number | null;
  overcooling_degree_hours?: number | null;
  overcooling_weighted_days?: number | null;
  annual_mean_heat_load_reduction_w_m2?: number | null;
  uv_exposure?: CityUvExposureSummary | null;
  mean_uv_dose_sed?: number | null;
};


export type GlobalBatch = {
  id: string;
  celery_group_id: string | null;

  status: GlobalBatchStatus;
  stage: string;
  progress: number;

  total_city_count: number;
  completed_city_count: number;
  failed_city_count: number;
  cancelled_city_count: number;

  summary: Record<string, unknown> | null;
  error_message: string | null;

  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  control_material_version_id?: string | null;
  rc_material_version_id?: string | null;

  // Stage 8
  attempt?: number;
  lease_owner?: string | null;
  lease_expires_at?: string | null;
  last_heartbeat_at?: string | null;
  cancel_requested_at?: string | null;
  series_id?: string | null;
  diurnal_group_id?: string | null;
};

export type GlobalCityProgress = {
  id: string;
  city_id: string;
  status: GlobalCityStatus;
  stage: string;
  progress: number;
  retry_count: number;
  completed_month_count: number;
  last_checkpoint_month: number | null;
  last_heartbeat_at: string | null;
  lease_owner: string | null;
  lease_expires_at: string | null;
  lease_state: LeaseState;
  checkpoint_months: number[];
  error_message: string | null;
};


export type GlobalBatchProgressEvent = {
  batch: GlobalBatch;
  cities: GlobalCityProgress[];
};

export type CityCheckpoint = {
  id: string;
  month: number;
  attempt: number;
  created_at: string;
  payload_sha256: string;
  sampled_day_count: number;
  skipped_sample_count: number;
  model_version?: string | null;
  parameter_fingerprint?: string | null;
  provenance_matches_batch?: boolean;
  mismatch_reason?: string | null;
};

export type CityCheckpointList = {
  batch_id: string;
  city_result_id: string;
  city_id: string;
  start_month: number;
  end_month: number;
  items: CityCheckpoint[];
  resume_from_month: number;
};

export type GlobalBatchDetail =
  GlobalBatch & {
    request: GlobalBatchCreate;
    city_results: GlobalCityResult[];
  };


export type GlobalBatchListResponse = {
  items: GlobalBatch[];
  total: number;
  limit: number;
  offset: number;
};


export type GlobalBatchEstimate = {
  city_count: number;
  month_count: number;

  samples_per_city: number;
  total_samples: number;

  thermal_simulation_count: number;
  estimated_weather_requests: number;

  analysis_resolution: AnalysisResolution;

  resolved_execution_profile:
    ExecutionProfile;

  resolved_queue: string;

  checkpoint_count_per_city: number;

  heatwave_analysis_available: boolean;
};


export type GeoJsonFeatureProperties = {
  city_id: string;
  city_name: string;
  country: string;

  status: string;

  climate_adaptation_rate_percent:
    | number
    | null;

  exposure_coverage_percent:
    | number
    | null;

  annual_average_skin_improvement_c:
    | number
    | null;

  annual_average_core_improvement_c:
    | number
    | null;

  annual_average_set_improvement_c?:
    | number
    | null;

  maximum_skin_improvement_c:
    | number
    | null;

  effective_cooling_hours:
    | number
    | null;

  sampled_day_count:
    | number
    | null;

  eligible_sample_count:
    | number
    | null;

  evaluated_weighted_days:
    | number
    | null;

  beneficial_weighted_days:
    | number
    | null;

  skin_improvement_p50_c:
    | number
    | null;

  skin_improvement_p90_c:
    | number
    | null;

  skin_improvement_p95_c:
    | number
    | null;

  core_improvement_p50_c:
    | number
    | null;

  core_improvement_p90_c:
    | number
    | null;

  core_improvement_p95_c:
    | number
    | null;

  set_improvement_p50_c?:
    | number
    | null;

  set_improvement_p90_c?:
    | number
    | null;

  set_improvement_p95_c?:
    | number
    | null;

  heatwave_event_count:
    | number
    | null;

  longest_heatwave_days:
    | number
    | null;

  skin_excess_degree_hours_avoided?:
    | number
    | null;

  skin_excess_reduction_percent?:
    | number
    | null;

  net_comfort_benefit_degree_hours?:
    | number
    | null;

  overcooling_degree_hours?:
    | number
    | null;

  overcooling_weighted_days?:
    | number
    | null;

  annual_mean_heat_load_reduction_w_m2?:
    | number
    | null;

  mean_uv_dose_sed?:
    | number
    | null;
};


export type GeoJsonFeatureCollection = {
  type: "FeatureCollection";

  metadata: {
    batch_id?: string;
    status?: string;
    year?: number;
    method?: string;

    analysis_resolution?:
      AnalysisResolution;

    sample_days_per_month?: number;
    daily_stride_days?: number;

    execution_profile?:
      ExecutionProfile;

    heatwave_analysis_available?:
      boolean;

    [key: string]: unknown;
  };

  features: Array<{
    type: "Feature";

    geometry: {
      type: "Point";
      coordinates: [number, number];
    };

    properties: GeoJsonFeatureProperties;
  }>;
};

// Stage 33 (ADR 0033): Multi-year global climate adaptation series & climatology.
export const MIN_SERIES_YEARS = 2;
export const MAX_SERIES_YEARS = 10;

export const SERIES_METRIC_KEYS = [
  "annual_average_skin_improvement_c",
  "annual_average_set_improvement_c",
  "climate_adaptation_rate_percent",
  "skin_excess_degree_hours_avoided",
  "net_comfort_benefit_degree_hours",
  "overcooling_degree_hours",
] as const;

export type SeriesMetricKey = (typeof SERIES_METRIC_KEYS)[number];

export type GlobalBatchSeriesCreate = {
  name: string;
  base: GlobalBatchCreate;
  years: number[];
};

export type MetricClimatology = {
  metric: string;
  n_years: number;
  mean: number | null;
  std: number | null;
  minimum: number | null;
  maximum: number | null;
  trend_per_year: number | null;
  values_by_year: Record<string, number | null>;
};

export type SeriesCityClimatology = {
  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;
  completed_years: number[];
  missing_years: number[];
  metrics: Record<string, MetricClimatology>;
};

export type GlobalBatchSeriesMember = {
  batch_id: string;
  year: number;
  name: string;
  status: GlobalBatchStatus;
  progress: number;
  completed_city_count: number;
  total_city_count: number;
  created_at: string;
  completed_at: string | null;
};

export type GlobalBatchSeriesSummaryItem = {
  series_id: string;
  name: string;
  years: number[];
  batch_count: number;
  completed_batch_count: number;
  status: GlobalBatchStatus;
  created_at: string;
};

export type GlobalBatchSeriesListResponse = {
  items: GlobalBatchSeriesSummaryItem[];
  total: number;
};

export type GlobalBatchSeriesDetail = {
  series_id: string;
  name: string;
  years: number[];
  status: GlobalBatchStatus;
  progress: number;
  completed_years: number[];
  missing_years: number[];
  batches: GlobalBatchSeriesMember[];
  cities: SeriesCityClimatology[];
  warnings: string[];
};

// Stage 36 (ADR 0036): Multi-window diurnal global climate adaptation profile.
export const MIN_DIURNAL_WINDOWS = 2;
export const MAX_DIURNAL_WINDOWS = 6;

export const DIURNAL_METRIC_KEYS = [
  ...SERIES_METRIC_KEYS,
  "annual_mean_heat_load_reduction_w_m2",
] as const;

export type DiurnalMetricKey = (typeof DIURNAL_METRIC_KEYS)[number];

export type GlobalBatchDiurnalCreate = {
  name: string;
  base: GlobalBatchCreate;
  start_hours: number[];
};

export type DiurnalMetricProfile = {
  metric: string;
  n_windows: number;
  window_mean: number | null;
  minimum: number | null;
  maximum: number | null;
  spread: number | null;
  best_hour: number | null;
  worst_hour: number | null;
  values_by_hour: Record<string, number | null>;
};

export type DiurnalCityProfile = {
  city_id: string;
  city_name: string;
  country: string;
  latitude: number;
  longitude: number;
  completed_hours: number[];
  missing_hours: number[];
  metrics: Record<string, DiurnalMetricProfile>;
};

export type GlobalBatchDiurnalMember = {
  batch_id: string;
  local_start_hour: number;
  duration_minutes: number;
  name: string;
  status: GlobalBatchStatus;
  progress: number;
  completed_city_count: number;
  total_city_count: number;
  created_at: string;
  completed_at: string | null;
};

export type GlobalBatchDiurnalSummaryItem = {
  diurnal_group_id: string;
  name: string;
  year: number;
  duration_minutes: number;
  start_hours: number[];
  batch_count: number;
  completed_batch_count: number;
  status: GlobalBatchStatus;
  created_at: string;
};

export type GlobalBatchDiurnalListResponse = {
  items: GlobalBatchDiurnalSummaryItem[];
  total: number;
};

export type GlobalBatchDiurnalDetail = {
  diurnal_group_id: string;
  name: string;
  year: number;
  duration_minutes: number;
  start_hours: number[];
  status: GlobalBatchStatus;
  progress: number;
  completed_hours: number[];
  missing_hours: number[];
  batches: GlobalBatchDiurnalMember[];
  cities: DiurnalCityProfile[];
  warnings: string[];
};
```

### File: `frontend/src/types/material.ts`
```typescript
import type { ParameterSource } from "@/types/simulation";

export type MaterialMode =
  | "ordinary"
  | "opaque_emitter"
  | "infrared_transparent"
  | "hybrid";

export type SpectrumType =
  | "solar_reflectance"
  | "solar_transmittance"
  | "mir_emissivity"
  | "mir_transmittance";

export type SpectrumPoint = {
  wavelength_um: number;
  value: number;
};

export type InitialSpectrumPayload = {
  spectrum_type: SpectrumType;
  points: SpectrumPoint[];
  minimum_wavelength_um: number;
  maximum_wavelength_um: number;
  original_filename: string;
  file_checksum_sha256: string;
};

export type MaterialVersionInput = {
  mode: MaterialMode;
  clothing_insulation_clo: number;
  /** Stage 3: f_cl in [1, 2]; `null` = derived from clo by the backend. */
  clothing_area_factor: number | null;
  evaporative_resistance_m2pa_w: number | null;
  solar_reflectance: number;
  solar_transmittance: number;
  infrared_emissivity: number;
  infrared_transmittance: number;
  projected_solar_area_factor: number;
  absorbed_solar_to_body_fraction?: number;
  areal_density_g_m2: number | null;
  specific_heat_j_kgk: number | null;
  source_type: string;
  source_reference: string | null;
  notes: string | null;
  parameter_sources?: Record<string, ParameterSource> | null;
  infrared_emissivity_window?: number | null;
  infrared_emissivity_ground_facing?: number | null;
  copy_spectra_from_version_id?: string | null;
};

export type MaterialCreate = {
  name: string;
  slug: string;
  description: string | null;
  institution: string | null;
  initial_version: MaterialVersionInput;
  initial_spectra?: InitialSpectrumPayload[] | null;
};

export type SpectrumSummary = {
  id: string;
  spectrum_type: string;
  wavelength_unit: string;
  point_count: number;
  minimum_wavelength_um: number;
  maximum_wavelength_um: number;
  original_filename: string;
  file_checksum_sha256: string;
  created_at: string;
};

export type MaterialVersion = MaterialVersionInput & {
  id: string;
  material_id: string;
  version_number: number;
  created_at: string;
  spectra: SpectrumSummary[];
};

export type Material = {
  id: string;
  name: string;
  slug: string;
  description: string | null;
  institution: string | null;
  is_archived: boolean;
  created_at: string;
  updated_at: string;
  versions: MaterialVersion[];
};

export type MaterialListItem = {
  id: string;
  name: string;
  slug: string;
  institution: string | null;
  is_archived: boolean;
  latest_version_number: number | null;
  created_at: string;
  latest_mode?: string | null;
  clothing_insulation_clo?: number | null;
  solar_reflectance?: number | null;
  infrared_emissivity?: number | null;
  infrared_emissivity_window?: number | null;
  infrared_transmittance?: number | null;
};

export type MaterialListResponse = {
  items: MaterialListItem[];
  total: number;
  limit: number;
  offset: number;
};

export type MaterialVersionListItem = {
  id: string;
  material_id: string;
  material_name: string;
  material_slug: string;
  version_number: number;
  mode: string;
  clothing_insulation_clo: number;
  evaporative_resistance_m2pa_w: number | null;
  clothing_area_factor: number | null;
  solar_reflectance: number;
  solar_transmittance: number;
  infrared_emissivity: number;
  infrared_transmittance: number;
  source_type: string;
  is_archived: boolean;
  created_at: string;
  infrared_emissivity_window?: number | null;
  infrared_emissivity_ground_facing?: number | null;
};

export type MaterialVersionListResponse = {
  items: MaterialVersionListItem[];
  total: number;
  limit: number;
  offset: number;
};

/** PATCH /materials/{id}. Omit a key to keep it; null clears optional text. */
export type MaterialUpdate = {
  name?: string;
  description?: string | null;
  institution?: string | null;
  is_archived?: boolean;
};

export type SpectrumBandSummary = {
  spectrum_type: string;
  temperature_k: number;
  window_lower_um: number;
  window_upper_um: number;
  measured_lower_um: number;
  measured_upper_um: number;
  window_average: number | null;
  window_coverage: number;
  broadband_average: number | null;
  broadband_coverage: number;
  outside_window_average: number | null;
};

export type SolarSpectrumType = "solar_reflectance" | "solar_transmittance";

export type SolarSpectrumBandSummary = {
  spectrum_type: SolarSpectrumType;
  reference_spectrum: string;
  solar_lower_um: number;
  solar_upper_um: number;
  measured_lower_um: number;
  measured_upper_um: number;
  solar_weighted_average: number | null;
  solar_coverage: number;
  uv_average: number | null;
  uv_coverage: number;
  visible_average: number | null;
  visible_coverage: number;
  nir_average: number | null;
  nir_coverage: number;
  usable_for_version: boolean;
};

export type SpectralOpticalDerivation = {
  material_version_id: string;
  version_number: number;
  temperature_k: number;
  minimum_solar_coverage: number;
  minimum_ir_window_coverage: number;
  solar_reflectance_summary: SolarSpectrumBandSummary | null;
  solar_transmittance_summary: SolarSpectrumBandSummary | null;
  mir_emissivity_summary: SpectrumBandSummary | null;
  mir_transmittance_summary: SpectrumBandSummary | null;
  derived_fields: Record<string, number>;
  derived_provenance: Record<string, ParameterSource>;
  usable: boolean;
  warnings: string[];
};

export type StandaloneSpectralDerivationResponse = {
  derivation: SpectralOpticalDerivation;
  spectra: InitialSpectrumPayload[];
};

export type MaterialPresetCategory = "baseline" | "radiative_cooling";

export type MaterialPresetItem = {
  slug: string;
  name: string;
  category: MaterialPresetCategory;
  institution: string;
  citation: string;
  description: string;
  initial_version: MaterialVersionInput;
};

export type MaterialPresetSeedResponse = {
  created_count: number;
  existing_count: number;
  created_slugs: string[];
  existing_slugs: string[];
  items: MaterialListItem[];
};
```

### File: `frontend/src/types/ops.ts`
```typescript
export type WorkerStatus = {
  name: string;
  active_task_count: number;
  reserved_task_count: number;
};

export type LeaseSummary = {
  running_cities: number;
  queued_cities: number;
  live_leases: number;
  expired_leases: number;
  running_batches: number;
  cancelling_batches: number;
};

export type OpsStatus = {
  checked_at: string;
  broker_reachable: boolean;
  worker_count: number;
  workers: WorkerStatus[];
  leases: LeaseSummary;
  lease_ttl_seconds: number;
  heartbeat_interval_seconds: number;
  reaper_interval_seconds: number;
  worst_case_recovery_seconds: number;
  auth_enabled?: boolean;
};

export type StaleCancellationRecoveryItem = {
  kind: "global_batch" | "simulation_job";
  id: string;
  previous_status: string;
  target_status: string;
  age_minutes: number;
  transitioned_city_count: number;
};

export type StaleCancellationRecoveryResponse = {
  checked_at: string;
  older_than_minutes: number;
  dry_run: boolean;
  recovered_batch_ids: string[];
  recovered_job_ids: string[];
  transitioned_city_count: number;
  skipped_live_lease_batch_ids: string[];
  skipped_live_lease_job_ids: string[];
  items: StaleCancellationRecoveryItem[];
};

```

### File: `frontend/src/types/optimization.ts`
```typescript
import type { EnvironmentAssumptions, LeaseState, MaterialInput, PersonInput } from "@/types/simulation";

export type DecisionVariableName =
  | "solar_reflectance"
  | "solar_transmittance"
  | "infrared_emissivity"
  | "infrared_emissivity_window"
  | "infrared_emissivity_outside_window"
  | "infrared_transmittance"
  | "clothing_insulation_clo"
  | "evaporative_resistance_m2pa_w"
  | "infrared_emissivity_ground_facing";

export type MetricName =
  | "mean_skin_temperature_c"
  | "peak_skin_temperature_c"
  | "peak_core_temperature_c"
  | "skin_exceedance_fraction"
  | "core_exceedance_fraction"
  | "skin_excess_degree_hours"
  | "core_excess_degree_hours"
  | "mean_skin_cooling_c"
  | "mean_core_cooling_c"
  | "mean_set_temperature_c"
  | "peak_set_temperature_c"
  | "mean_set_cooling_c"
  | "set_discomfort_degree_hours"
  | "set_cold_degree_hours"
  | "mean_comfort_benefit_degree_hours"
  | "mean_environmental_heat_load_w_m2"
  | "mean_heat_load_reduction_w_m2"
  | "mean_sweat_loss_g"
  | "peak_dehydration_percent";

export type CityAggregationMode = "mean" | "worst_case";
export const MAX_OPTIMIZATION_VARIABLES = 8;

export type AssumptionVariant = {
  key: string;
  label: string;
  environment_overrides: Record<string, unknown>;
  person_overrides: Record<string, unknown>;
};

export type ObjectiveName = MetricName | "material_demand";
export type DemandDirection = "increasing" | "decreasing";
export type ObjectiveTrend = "improves" | "worsens" | "flat" | "mixed";
export type Sense = "minimize" | "maximize";

export type InitializationStrategy = "latinhypercube" | "surrogate";
export type SearchMode = "physics" | "surrogate_assisted";
export type SurrogateRule = "point" | "pessimistic";
export type SearchStrategy = "surrogate_assisted" | "physics_fallback";

export type SurrogateAssistSpec = {
  max_rounds: number;
  infill_per_round: number;
  physics_budget: number;
  initial_radius: number;
  minimum_radius: number;
  surrogate_population_multiplier: number;
  surrogate_generations: number;
  ranking: SurrogateRule;
  residual_correction: boolean;
  minimum_in_domain_share: number;
  max_infill_error_factor: number;
  stall_rounds: number;
  polish_population_multiplier: number;
  polish_generations: number;
};

export type DecisionVariable = {
  name: DecisionVariableName;
  lower: number;
  upper: number;
  demand_direction?: DemandDirection | null;
  demand_weight?: number;
};

export type MetricConstraint = {
  metric: MetricName;
  operator: "<=" | ">=";
  threshold: number;
  scale?: number | null;
};

export type OptimizationObjective = { metric: ObjectiveName; sense: Sense };

export type RequirementMapSpec = {
  x_variable: DecisionVariableName;
  y_variable: DecisionVariableName;
  resolution: number;
};

export type OptimizationCreate = {
  name: string;
  city_id: string;
  city_ids?: string[] | null;
  city_aggregation?: CityAggregationMode;
  year: number;
  months: number[];
  cross_year?: boolean;
  sample_days_per_month: number;
  local_start_hour: number;
  duration_minutes: number;
  output_interval_minutes: number;
  skin_threshold_c: number;
  core_threshold_c: number;
  comfort_band_lower_set_c?: number;
  comfort_band_upper_set_c?: number;
  person: PersonInput;
  control_material: MaterialInput;
  base_material: MaterialInput;
  environment_assumptions?: EnvironmentAssumptions;
  variables: DecisionVariable[];
  objective: OptimizationObjective;
  constraints: MetricConstraint[];
  algorithm: "differential_evolution";
  population_multiplier: number;
  max_generations: number;
  seed: number | null;
  secondary_demand_weight: number;
  convergence_tolerance: number;
  requirement_map: RequirementMapSpec | null;
  initialization: InitializationStrategy;
  surrogate_model_id: string | null;
  surrogate_candidate_count: number;
  surrogate_init_fraction: number;
  search_mode?: SearchMode;
  surrogate_assist?: SurrogateAssistSpec;
  assumption_variants?: AssumptionVariant[] | null;
  assumption_aggregation?: CityAggregationMode;
  variant_surrogate_model_ids?: Record<string, string> | null;
};

export type OptimizationEstimate = {
  variable_count: number;
  population_size: number;
  optimizer_evaluation_budget: number;
  requirement_map_evaluations: number;
  sample_count: number;
  thermal_simulation_budget: number;
  weather_requests: number;
  corner_evaluations: number;
  sensitivity_evaluations: number;
  search_mode?: SearchMode;
  physics_de_evaluation_budget?: number | null;
  surrogate_context_simulations?: number;
};

export type EvaluationMetrics = { sample_count: number } & Record<MetricName, number | null>;

export type CandidateEvaluation = {
  parameters: Record<string, number>;
  metrics: EvaluationMetrics | null;
  objective_value: number | null;
  constraint_violation: number | null;
  feasible: boolean;
  constraint_excess: Record<string, number>;
  material_demand: number | null;
  per_city_metrics?: Record<string, EvaluationMetrics> | null;
  per_variant_metrics?: Record<string, EvaluationMetrics> | null;
};

export type GenerationRecord = {
  generation: number;
  penalised_objective: number;
  best_parameters: Record<string, number>;
  best_metric_value: number | null;
  best_feasible: boolean;
  evaluation_count: number;
};

export type RequirementCell = {
  x: number;
  y: number;
  metric_value: number;
  constraint_violation: number;
  feasible: boolean;
};

export type FrontierPoint = { y: number; minimum_x: number | null; required_x?: number | null };

export type RequirementMapResult = {
  x_variable: DecisionVariableName;
  y_variable: DecisionVariableName;
  x_values: number[];
  y_values: number[];
  cells: (RequirementCell | null)[][];
  frontier: FrontierPoint[];
  minimum_x_at_max_y: number | null;
  minimum_y_at_max_x: number | null;
  fixed_parameters: Record<string, number>;
  x_demand_direction?: DemandDirection;
  y_demand_direction?: DemandDirection;
  required_x_at_best_y?: number | null;
  required_y_at_best_x?: number | null;
  objective_trend_x?: ObjectiveTrend | null;
  objective_trend_y?: ObjectiveTrend | null;
  plateau_fraction?: number | null;
  metric_min?: number | null;
  metric_max?: number | null;
};

export type ParameterSensitivity = {
  name: DecisionVariableName;
  probe_low: number;
  probe_high: number;
  full_range_effects: Partial<Record<MetricName, number>>;
};

export type InitializationReport = {
  strategy: InitializationStrategy;
  requested: InitializationStrategy;
  model_id: string | null;
  warnings: string[];
  candidates_scored?: number;
  valid_candidates?: number;
  in_domain_samples?: number;
  out_of_domain_samples?: number;
  anchor_simulations?: number;
  population_size?: number;
  surrogate_members?: number;
  lhs_members?: number;
  predicted_best?: { parameters: Record<string, number>; predicted: Record<string, number> } | null;
  predicted_best_physics?: Record<string, number | null> | null;
  variant_model_ids?: Record<string, string>;
  per_variant?: Record<
    string,
    {
      model_id: string;
      in_domain_samples: number;
      out_of_domain_samples: number;
      anchor_simulations: number;
    }
  >;
};

export type SurrogateRoundRecord = {
  round: number;
  radius: number;
  surrogate_candidates: number;
  infill_count: number;
  predicted_best_score: number | null;
  physics_best_score: number | null;
  incumbent_score: number;
  improvement_ratio: number | null;
  improved: boolean;
  monitored_metric?: string | null;
  monitored_mae?: number | null;
};

export type SurrogateSearchReport = {
  requested: SearchMode;
  strategy: SearchStrategy;
  model_id: string | null;
  target_mode: string | null;
  ranking: SurrogateRule | null;
  in_domain_weight_share: number | null;
  in_domain_samples: number;
  out_of_domain_samples: number;
  anchor_simulations: number;
  rounds: SurrogateRoundRecord[];
  assisted_physics_evaluations: number;
  polish_physics_evaluations: number;
  surrogate_predictions: number;
  final_radius: number | null;
  stop_reason: string;
  physics_de_equivalent_evaluations: number;
  warnings: string[];
};

export type OptimizationResult = {
  verdict: "feasible" | "infeasible" | "unconstrained";
  message: string;
  objective: OptimizationObjective;
  constraints: MetricConstraint[];
  best: CandidateEvaluation;
  baseline: CandidateEvaluation;
  optical_upper_bound: CandidateEvaluation | null;
  best_corner?: CandidateEvaluation | null;
  requirement_map: RequirementMapResult | null;
  sample_count: number;
  skipped_samples: { sample_date_local: string; reason_code: string; message: string }[];
  weather_payload_sha256: Record<string, string | null>;
  evaluation_count: number;
  simulation_count: number;
  generations: number;
  algorithm: string;
  algorithm_message: string;
  elapsed_seconds: number;
  model_version: string;
  parameter_fingerprint: string;
  warnings?: string[];
  sensitivities?: ParameterSensitivity[];
  objective_reference?: number | null;
  objective_scale?: number | null;
  initialization?: InitializationReport | null;
  search?: SurrogateSearchReport | null;
  variant_breakdown?: Record<string, EvaluationMetrics> | null;
};

export type OptimizationStatus = "queued" | "running" | "cancelling" | "cancelled" | "completed" | "failed";

export type OptimizationJob = {
  id: string;
  celery_task_id: string | null;
  name: string;
  city_id: string;
  city_ids?: string[];
  city_aggregation?: CityAggregationMode;
  status: OptimizationStatus;
  stage: string;
  progress: number;
  evaluation_count: number;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  attempt: number;
  lease_owner: string | null;
  lease_expires_at: string | null;
  last_heartbeat_at: string | null;
  lease_state: LeaseState;
  cancel_requested_at: string | null;
  control_material_version_id?: string | null;
  base_material_version_id?: string | null;
  robustness_study_id?: string | null;
  variant_key?: string | null;
};

export type OptimizationJobDetail = OptimizationJob & {
  request: OptimizationCreate;
  history: GenerationRecord[];
  result: OptimizationResult | null;
};

export type OptimizationJobList = { items: OptimizationJob[]; total: number; limit: number; offset: number };
```

### File: `frontend/src/types/robustness.ts`
```typescript
import type {
  AssumptionVariant,
  DemandDirection,
  EvaluationMetrics,
  OptimizationCreate,
} from "@/types/optimization";

export type { AssumptionVariant };

export type RobustnessStatus =
  | "running" | "cancelling" | "finalizing" | "completed" | "partial_completed" | "failed" | "cancelled";

export type VariantPresetCatalog = { presets: AssumptionVariant[]; default_keys: string[] };

export type RobustnessStudyCreate = {
  name: string;
  base: OptimizationCreate;
  variants: AssumptionVariant[];
  stability_tolerance_fraction: number;
  cross_evaluate: boolean;
};

export type RobustnessEstimate = {
  variant_count: number;
  optimizer_simulation_budget: number;
  cross_evaluation_simulations: number;
  total_simulation_budget: number;
  weather_requests: number;
};

export type VariantOutcome = {
  key: string; label: string; optimization_id: string; status: string;
  verdict: string | null; best_parameters: Record<string, number>;
  best_objective: number | null; best_feasible: boolean | null; best_material_demand: number | null;
  best_metrics: EvaluationMetrics | null; required_x: number | null; required_y: number | null;
  warning_count: number; environment_label: string; parameter_fingerprint: string | null;
};

export type ParameterStability = {
  name: string; lower: number; upper: number; values: Record<string, number>;
  minimum: number; maximum: number; relative_spread: number; stable: boolean;
  effect_metric: string; effect_signs: Record<string, number>; direction: "consistent" | "mixed" | "flat";
};

export type RequirementEnvelope = {
  axis: "x" | "y"; variable: string; demand_direction: DemandDirection;
  per_variant: Record<string, number | null>; envelope: number | null; unreachable_in: string[];
};

export type CrossEvaluationCell = {
  design: string; variant: string; feasible: boolean; objective_value: number | null;
  regret: number | null; constraint_violation: number | null; metrics: EvaluationMetrics | null;
};

export type CrossEvaluation = {
  objective_metric: string; objective_scale: number; designs: string[]; variants: string[];
  design_parameters: Record<string, Record<string, number>>; cells: CrossEvaluationCell[];
  max_regret: Record<string, number | null>; feasible_everywhere: Record<string, boolean>;
  worst_violation: Record<string, number | null>; robust_design: string | null;
  robust_basis: "feasible_everywhere" | "least_violation" | null; simulation_count: number;
};

export type RobustnessResult = {
  objective_metric: string; objective_sense: string; outcomes: VariantOutcome[];
  completed_variant_count: number; verdicts: Record<string, string>; verdict_consistent: boolean;
  parameters: ParameterStability[]; requirements: RequirementEnvelope[];
  cross_evaluation: CrossEvaluation | null; conclusions: string[]; warnings: string[];
  model_version: string; elapsed_seconds: number;
};

export type RobustnessChild = {
  optimization_id: string; variant_key: string | null; label: string; status: string;
  stage: string; progress: number; evaluation_count: number; verdict: string | null;
};

export type RobustnessStudy = {
  id: string; name: string; status: RobustnessStatus; stage: string; progress: number;
  variant_count: number; error_message: string | null; created_at: string; updated_at: string;
  started_at: string | null; completed_at: string | null; cancel_requested_at: string | null;
};

export type RobustnessStudyDetail = RobustnessStudy & {
  request: RobustnessStudyCreate;
  children: RobustnessChild[];
  result: RobustnessResult | null;
};

export type RobustnessStudyList = { items: RobustnessStudy[]; total: number; limit: number; offset: number };
```

### File: `frontend/src/types/simulation.ts`
```typescript
import type { WeatherSourceId } from "@/types/weather";

export type ParameterSourceType =
  | "measured"
  | "manufacturer"
  | "literature"
  | "standard"
  | "derived"
  | "assumed"
  | "manual";

export type ParameterSource = {
  source_type: ParameterSourceType;
  reference?: string | null;
  note?: string | null;
};

/** How the solver obtained a resolved clothing quantity. */
export type ResolvedParameterSource = "material_input" | "derived_from_clo";
export type MeanRadiantTemperatureMethod =
  | "air_plus_solar_linear"
  | "equal_to_air"
  | "ground_energy_balance";
  
export type SkyTemperatureMethod =
  | "humidity_offset"
  | "fixed_offset"
  | "swinbank"
  | "brutsaert_cloud"
  | "reanalysis_longwave";

export type RadiationTimeConvention =
  | "instantaneous_linear"
  | "preceding_hour_mean_step";

export type GroundModel = "steady" | "force_restore";

export type EnvironmentAssumptions = {
  mean_radiant_temperature_method: MeanRadiantTemperatureMethod;
  solar_mrt_gain_k_per_w_m2: number;
  solar_mrt_gain_cap_k: number;
  sky_temperature_method: SkyTemperatureMethod;
  sky_offset_base_k: number;
  sky_offset_humidity_range_k: number;
  fixed_sky_offset_k: number;
  sky_view_factor: number;
  wind_speed_scaling_factor: number;
  ground_albedo: number;
  radiation_time_convention: RadiationTimeConvention;
  ground_emissivity: number;
  ground_soil_conductance_w_m2k: number;
  zone_view_separation: number;
  /**
   * Stage 22 (ADR 0022). The backend omits the key when it equals the default
   * "open_meteo_era5"; treat a missing value as the default.
   */
  weather_source?: WeatherSourceId;
  /**
   * Stage 25 (ADR 0025). Optional ISA elevation barometric pressure correction.
   * Omitted when false so default context hashes stay byte-identical.
   */
  account_for_elevation_pressure?: boolean;
  /**
   * Stage 28 (ADR 0028). Optional ASHRAE 55 Table C-1 solar-altitude projected area f_p(beta)
   * and ISO 9920 dynamic clothing pumping. Omitted when false.
   */
  account_for_solar_altitude?: boolean;
  account_for_clothing_pumping?: boolean;
  /**
   * Stage 34 (ADR 0034). Optional Deardorff (1978) diurnal force-restore ground thermal inertia
   * and Oke (1987) 2-D urban street-canyon H/W aspect ratio. Omitted when equal to defaults.
   */
  ground_model?: GroundModel;
  urban_canyon_aspect_ratio?: number | null;
  /**
   * Stage 36 (ADR 0036). Optional linear gap-fill threshold (0..3 missing hourly steps).
   * Omitted when 0.
   */
  weather_gap_fill_hours?: number;
};

export type WeatherGap = { start: string; end: string; missing_steps: number };

export type WeatherQualityReport = {
  expected_step_seconds: number;
  point_count: number;
  first_timestamp: string | null;
  last_timestamp: string | null;
  was_sorted: boolean;
  duplicates_removed: number;
  gaps: WeatherGap[];
  notes: string[];
};

export type BodyPosition = "standing" | "sitting";

export type PhaseExposure = "sun" | "shade" | "indoor";

export type ActivityPhase = {
  label?: string | null;
  duration_minutes: number;
  met: number;
  walking_speed_m_s?: number;
  position?: BodyPosition;
  exposure?: PhaseExposure;
  indoor_air_temperature_c?: number;
  indoor_relative_humidity_percent?: number;
};

export type ActivityPhaseSummary = {
  phase_index: number;
  label: string;
  start_minute: number;
  end_minute: number;
  met: number;
  walking_speed_m_s: number;
  position: BodyPosition;
  exposure: PhaseExposure;
};

export type WaterBalanceSummary = {
  total_sweat_loss_g: number;
  dehydration_percent_body_mass: number;
  respiratory_water_loss_g?: number | null;
  total_water_loss_g?: number | null;
  total_dehydration_percent_body_mass?: number | null;
};

export type EnvironmentInput = {
  air_temperature_c: number;
  mean_radiant_temperature_c: number;
  sky_temperature_c: number | null;
  relative_humidity_percent: number;
  wind_speed_m_s: number;
  /** Global horizontal irradiance. */
  solar_radiation_w_m2: number;
  sky_view_factor: number;
  /** Stage 5: supply both DNI and DHI or neither. */
  direct_normal_irradiance_w_m2: number | null;
  diffuse_horizontal_irradiance_w_m2: number | null;
  ground_albedo: number;
  zone_view_separation?: number;
  /** Stage 25 (ADR 0025): optional barometric pressure in Pa (null/absent = 101325 Pa). */
  atmospheric_pressure_pa?: number | null;
  /** Stage 28 (ADR 0028): optional solar altitude angle (deg) and clothing pumping switch. */
  solar_altitude_deg?: number | null;
  account_for_clothing_pumping?: boolean;
};

export type PersonInput = {
  met: number;
  body_mass_kg: number;
  body_surface_area_m2: number;
  initial_core_temperature_c: number;
  initial_skin_temperature_c: number;
  /** Stage 5 (ADR 0006). */
  position: BodyPosition;
  /** Stage 13 (ADR 0012): walking speed over the ground, m/s. */
  walking_speed_m_s?: number;
  /** Stage 32 (ADR 0032): optional piecewise activity & exposure schedule. */
  activity_schedule?: ActivityPhase[] | null;
};

export type MaterialInput = {
  name: string;
  clothing_insulation_clo: number;
  /** Stage 3: f_cl in [1, 2]. `null` lets the backend derive it from clo. */
  clothing_area_factor: number | null;
  evaporative_resistance_m2pa_w?: number | null;
  solar_reflectance: number;
  solar_transmittance: number;
  infrared_emissivity: number;
  infrared_transmittance?: number;
  projected_solar_area_factor: number;
  /** @deprecated Stage 5, ignored by the backend. */ 
  absorbed_solar_to_body_fraction?: number | null;
  material_version_id?: string | null;
  parameter_sources?: Record<string, ParameterSource> | null;
  source_type?: string | null;
  source_reference?: string | null;
  /** Stage 10: emissivity in 8–13 µm. null/absent = gray emitter. */
  infrared_emissivity_window?: number | null;
  /** Stage 12 (ADR 0010): gray emissivity of the ground-facing zone. null = uniform. */
  infrared_emissivity_ground_facing?: number | null;
  /** Stage 36 (ADR 0036): optional lumped clothing heat capacity [J/(m^2 K)] and UV transmittance. */
  clothing_heat_capacity_j_m2k?: number | null;
  ultraviolet_transmittance?: number | null;
};

export type SimulationRequest = {
  city: string;
  duration_minutes: number;
  output_interval_minutes: number;
  environment: EnvironmentInput;
  person: PersonInput;
  control_material: MaterialInput;
  rc_material: MaterialInput;
};

/**
 * Optional members are nullable on the wire and may be absent entirely on
 * results persisted before Stage 3. Always read them defensively.
 */
export type TimeSeriesPoint = {
  minute: number;
  core_temperature_c: number;
  skin_temperature_c: number;
  convection_w_m2: number;
  longwave_radiation_w_m2: number;
  evaporation_w_m2: number;
  absorbed_solar_w_m2: number;
  core_to_skin_w_m2: number;
  maximum_evaporation_w_m2?: number | null;
  skin_wettedness?: number | null;
  /** Stage 3 */
  clothing_surface_temperature_c?: number | null;
  /** Stage 3 */
  skin_blood_flow_kg_h_m2?: number | null;
  solar_incident_w_m2?: number | null; 
  solar_absorbed_by_textile_w_m2?: number | null; 
  solar_transmitted_w_m2?: number | null;
  longwave_window_w_m2?: number | null;
  sky_temperature_c?: number | null;
  surround_temperature_c?: number | null;
  /** Stage 24 (ADR 0024): transient thermal comfort & cumulative exceedance. */
  set_temperature_c?: number | null;
  thermal_sensation?: number | null;
  thermal_discomfort?: number | null;
  cumulative_skin_excess_degree_hours?: number | null;
  cumulative_core_excess_degree_hours?: number | null;
  /** Stage 32 (ADR 0032): phase index, sweat rate, and net environmental heat load. */
  phase_index?: number | null;
  sweat_rate_g_h_m2?: number | null;
  net_environmental_heat_load_w_m2?: number | null;
};

export type EnergyDiagnostics = {
  stored_energy_change_j_m2: number;
  integrated_net_heat_j_m2: number;
  energy_residual_j_m2: number;
  normalized_residual_percent: number;
  maximum_core_step_c: number;
  maximum_skin_step_c: number;
  solver_function_evaluations: number;
};

export type ClothingSummary = {
  dry_resistance_m2k_w: number;
  evaporative_resistance_m2pa_w: number;
  evaporative_resistance_source: ResolvedParameterSource;
  infrared_transmittance: number;
  /** Stage 3 */
  clothing_area_factor?: number | null;
  /** Stage 3 */
  clothing_area_factor_source?: ResolvedParameterSource | null;
  infrared_emissivity_window?: number | null;
  infrared_emissivity_outside_window?: number | null;
  infrared_emissivity_ground_facing?: number | null;
  clothing_heat_capacity_j_m2k?: number | null;
};

/** Stage 3 (ADR 0001): heat capacities derived from PersonInput. */
export type BodyThermalSummary = {
  body_mass_kg: number;
  body_surface_area_m2: number;
  core_heat_capacity_j_m2k: number;
  skin_heat_capacity_j_m2k: number;
  position?: BodyPosition | null;
  effective_radiation_area_ratio?: number | null;
};

export type ScenarioResult = {
  material_name: string;
  time_series: TimeSeriesPoint[];
  final_core_temperature_c: number;
  final_skin_temperature_c: number;
  peak_core_temperature_c: number;
  peak_skin_temperature_c: number;
  diagnostics: EnergyDiagnostics;
  assumptions_applied?: string[];
  clothing?: ClothingSummary | null;
  /** Stage 3 */
  body?: BodyThermalSummary | null;
  /** Stage 32 (ADR 0032) */
  water_balance?: WaterBalanceSummary | null;
  activity_phases?: ActivityPhaseSummary[] | null;
};

export type ModelMetadata = {
  parameter_set_version: string;
  parameter_set_sha256: string;
};

export type SimulationSummary = {
  final_skin_temperature_improvement_c: number;
  final_core_temperature_improvement_c: number;
  average_skin_temperature_improvement_c: number;
  averaging_method?: string | null;
  /** Stage 32 (ADR 0032) */
  average_set_temperature_improvement_c?: number | null;
  average_heat_load_reduction_w_m2?: number | null;
  control_sweat_loss_g?: number | null;
  rc_sweat_loss_g?: number | null;
  sweat_loss_reduction_g?: number | null;
  control_dehydration_percent?: number | null;
  rc_dehydration_percent?: number | null;
  control_set_cold_degree_hours?: number | null;
  rc_set_cold_degree_hours?: number | null;
  net_comfort_benefit_degree_hours?: number | null;
};

export type UvProtectionCategory = "excellent" | "very_good" | "good" | "low";

export type GarmentUvSummary = {
  ultraviolet_transmittance: number;
  transmittance_source: "material_input" | "solar_transmittance_fallback";
  skin_uv_dose_sed: number;
  effective_upf: number;
  protection_category: UvProtectionCategory;
};

export type UvExposureSummary = {
  peak_uv_index: number;
  mean_uv_index: number;
  ambient_erythemal_dose_j_m2: number;
  ambient_uv_dose_sed: number;
  elevation_m: number;
  control: GarmentUvSummary;
  radiative_cooling: GarmentUvSummary;
  skin_uv_dose_reduction_sed: number;
};

export type SimulationResponse = {
  model_name: string;
  model_version: string;
  model_metadata?: ModelMetadata | null;
  city: string;
  duration_minutes: number;
  control: ScenarioResult;
  radiative_cooling: ScenarioResult;
  summary: SimulationSummary;
  warning: string;
  uv_exposure?: UvExposureSummary | null;
};

export type City = {
  id: string;
  name: string;
  country: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  climate_type: string;
  /** Stage 22: true for user-registered sites. */
  custom?: boolean;
};

export type WeatherPoint = {
  timestamp: string;
  air_temperature_c: number;
  relative_humidity_percent: number;
  wind_speed_m_s: number;
  ghi_w_m2: number;
  direct_radiation_w_m2: number;
  diffuse_radiation_w_m2: number;
  dni_w_m2: number;
  cloud_cover_percent?: number | null;
  soil_temperature_c?: number | null;
  /** Stage 22: downwelling longwave, only from sources that provide it. */
  longwave_down_w_m2?: number | null;
};

export type WeatherSourceMetadata = {
  provider: string;
  dataset: string;
  model: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  downloaded_at: string;
  from_cache: boolean;
  attribution: string;
  payload_sha256?: string | null;
  quality?: WeatherQualityReport | null;
  /** Stage 22 (ADR 0022). Absent on results stored before Stage 22. */
  source_id?: string | null;
  time_convention?: string | null;
  /** Variables replaced by a proxy, e.g. soil temperature by earth skin temperature. */
  substitutions?: string[];
};

export type WeatherTimeSeries = {
  city: City;
  requested_start_time: string;
  requested_end_time: string;
  points: WeatherPoint[];
  source: WeatherSourceMetadata;
};

export type LeaseState = "none" | "live" | "expired";

export type WeatherSimulationRequest = {
  city_id: string;
  start_time_local: string;
  duration_minutes: number;
  output_interval_minutes: number;
  person: PersonInput;
  control_material: MaterialInput;
  rc_material: MaterialInput;
  environment_assumptions?: EnvironmentAssumptions;
};

export type WeatherSimulationResponse = SimulationResponse & {
  weather: WeatherTimeSeries;
  environment_model_note: string;
  environment_assumptions?: EnvironmentAssumptions | null;
};

export type SimulationJobStatus =
  | "queued"
  | "running"
  | "cancelling"
  | "cancelled"
  | "completed"
  | "failed";

export type SimulationJob = {
  id: string;
  celery_task_id: string | null;
  status: SimulationJobStatus;
  stage: string;
  progress: number;
  city_id: string;
  summary: Record<string, number> | null;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  control_material_version_id?: string | null;
  rc_material_version_id?: string | null;
  attempt?: number;
  lease_owner?: string | null;
  lease_expires_at?: string | null;
  last_heartbeat_at?: string | null;
  lease_state?: LeaseState;
  /** Stage 23 (ADR 0023): hydrated from request_json for list and comparison UI. */
  start_time_local?: string | null;
  duration_minutes?: number | null;
  control_material_name?: string | null;
  rc_material_name?: string | null;
  weather_source?: string;
};

export type SimulationJobDetail = SimulationJob & {
  request: WeatherSimulationRequest;
};

export type SimulationJobList = {
  items: SimulationJob[];
  total: number;
  limit: number;
  offset: number;
};

export type BatchSimulationSubmitted = {
  jobs: SimulationJob[];
  compare_ids: string[];
};

export type MaterialFieldDescriptor = {
  name: string;
  unit: string;
  description: string;
  minimum: number | null;
  maximum: number | null;
  default: number | null;
  nullable: boolean;
  derived_when_null: string | null;
};

export type MaterialFieldManifest = ModelMetadata & {
  source_types: ParameterSourceType[];
  fields: MaterialFieldDescriptor[];
};

export type ModelParameter = {
  name: string;
  value: number;
  unit: string;
  description: string;
  source_type: ParameterSourceType;
  reference: string;
  note: string | null;
};

export type ModelParameterManifest = ModelMetadata & {
  parameters: ModelParameter[];
};
```

### File: `frontend/src/types/surrogate.ts`
```typescript
import type {
  CityAggregationMode,
  DecisionVariable,
  MetricConstraint,
  MetricName,
  ObjectiveName,
  Sense,
} from "@/types/optimization";
import type {
  EnvironmentAssumptions,
  MaterialInput,
  PersonInput,
} from "@/types/simulation";

export type SurrogateDatasetStatus =
  | "running"
  | "finalizing"
  | "completed"
  | "partial_completed"
  | "failed"
  | "cancelled";
export type SurrogateModelStatus = "queued" | "training" | "completed" | "failed";
export type PredictionSource = "surrogate" | "physics" | "none";
export type FeatureSet = "base" | "physics_informed" | "regime_informed";
export type TargetMode = "absolute" | "anchored_residual";
export type RegressorType = "gradient_boosting" | "mlp_ensemble";
export type PointLoss = "squared_error" | "absolute_error";
export type SamplingStrategy = "sobol" | "sobol_simplex";
export type ScreeningStatus =
  | "queued"
  | "running"
  | "completed"
  | "failed"
  | "cancelled";
export type RankingRule = "point" | "pessimistic";
export type CandidateRole = "top" | "audit" | "base";
export type ModelUse = "prediction" | "ranking" | "aggregate";
export type ExposureMatchRule = "all" | "any";

export type AggregateRuleFields = {
  aggregate_mae_factor?: number;
  aggregate_minimum_air_temperature_c?: number | null;
  aggregate_minimum_solar_radiation_w_m2?: number | null;
  aggregate_exposure_match_mode?: ExposureMatchRule;
};
export type TemporalStatus = "in_training" | "validated_extrapolation" | "unvalidated_extrapolation";

export type SurrogateDatasetCreate = {
  name: string;
  city_ids: string[];
  year: number;
  years?: number[] | null;
  months: number[];
  sample_days_per_month: number;
  local_start_hour: number;
  duration_minutes: number;
  output_interval_minutes: number;
  skin_threshold_c: number;
  core_threshold_c: number;
  comfort_band_lower_set_c?: number;
  comfort_band_upper_set_c?: number;
  person: PersonInput;
  control_material: MaterialInput;
  base_material: MaterialInput;
  environment_assumptions: EnvironmentAssumptions;
  variables: DecisionVariable[];
  material_count: number;
  seed: number;
  sampling_strategy?: SamplingStrategy;
};

export type SurrogateDatasetEstimate = {
  chunk_count: number;
  weather_sample_count: number;
  material_count: number;
  valid_material_count: number;
  rejected_material_count: number;
  thermal_simulation_count: number;
};

export type SurrogateDataset = {
  id: string;
  name: string;
  status: SurrogateDatasetStatus;
  total_chunks: number;
  completed_chunks: number;
  failed_chunks: number;
  anchored_chunks: number;
  row_count: number;
  valid_material_count: number;
  model_version: string;
  parameter_fingerprint: string;
  context_sha256: string;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  completed_at: string | null;
  years: number[];
};

export type SurrogateDatasetChunk = {
  id: string;
  city_id: string;
  year: number;
  month: number;
  status: string;
  attempt?: number;
  row_count?: number;
  anchor_file_path?: string | null;
  anchor_format?: number | null;
  weather_payload_sha256?: string | null;
  error_message?: string | null;
};

export type SurrogateDatasetDetail = SurrogateDataset & {
  spec?: SurrogateDatasetCreate;
  chunks: SurrogateDatasetChunk[];
};

export type SurrogateModel = {
  id: string;
  name: string;
  dataset_id: string | null;
  status: SurrogateModelStatus;
  accepted: boolean;
  accepted_uses: ModelUse[];
  targets: MetricName[];
  model_version: string;
  parameter_fingerprint: string;
  stale: boolean;
  headline_mae: Partial<Record<MetricName, number>>;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  completed_at: string | null;
  bundle_format: number | null;
  outdated: boolean;
  target_mode: TargetMode;
  regressor_type?: RegressorType;
  training_years: number[];
  temporal_validated_uses: ModelUse[];
  temporal_mae: Partial<Record<MetricName, number>>;
  context_label?: string;
  canonical_context?: boolean;
};

export type TargetMetrics = {
  target: MetricName;
  count: number;
  mae: number;
  rmse: number;
  r2: number | null;
  interval_coverage: number;
  mean_interval_width: number;
};

export type AcceptanceCheck = {
  split: string;
  target: string;
  use: ModelUse;
  basis: "all" | "in_domain";
  mae: number | null;
  mae_threshold: number | null;
  interval_coverage: number | null;
  minimum_coverage: number | null;
  in_domain_share: number | null;
  minimum_in_domain_share?: number | null;
  median_spearman: number | null;
  minimum_spearman?: number | null;
  mean_top1_regret: number | null;
  regret_threshold: number | null;
  unit_count?: number | null;
  minimum_unit_count?: number | null;
  passed: boolean;
};

export type RankingMetrics = {
  target: string;
  day_count: number;
  median_spearman: number;
  mean_top1_regret: number;
  p90_top1_regret: number;
};

export type AggregateMetrics = {
  target: string;
  basis: "eligible" | "all";
  unit_count: number;
  mae: number;
  bias: number;
  max_abs_error: number;
  physics_spread: number | null;
};

export type AggregateIntervalCalibration = {
  target: string;
  basis: "eligible" | "all";
  calibration_split: string;
  unit_count: number;
  nominal_coverage: number;
  raw_coverage: number;
  calibrated_coverage: number;
  raw_mean_width: number;
  calibrated_mean_width: number;
  margin: number;
};

export type RegimeError = {
  target: string;
  feature: string;
  bin: string;
  count: number;
  share: number;
  mae: number;
  bias: number;
  p90_abs_error: number;
};

export type SplitReport = {
  split: string;
  fold_count: number;
  metrics: TargetMetrics[];
  group_mae: Record<string, Record<string, number>>;
  in_domain_share?: number | null;
  group_in_domain_share?: Record<string, number>;
  in_domain_metrics?: TargetMetrics[];
  ranking?: RankingMetrics[];
  aggregate?: AggregateMetrics[];
  error_breakdown?: RegimeError[];
};

export type ValidationReport = {
  row_count: number;
  feature_columns: string[];
  targets: MetricName[];
  training_cities: string[];
  splits: SplitReport[];
  acceptance: AcceptanceCheck[];
  accepted_uses: ModelUse[];
  passed: boolean;
  nominal_interval_coverage: number;
  training_seconds: number;
  prediction_microseconds_per_row: number;
  physics_seconds_per_simulation: number | null;
  sklearn_version: string;
  feature_set: string;
  conformal_margins: Record<string, number>;
  target_mode: TargetMode;
  regressor_type?: RegressorType;
  training_years: number[];
  temporal_validation: boolean;
  acceptance_basis?: "all" | "in_domain";
  context_domain_columns?: string[];
  context_domain_threshold?: number | null;
  material_domain_columns?: string[];
  material_domain_threshold?: number | null;
  aggregate_interval_calibrations?: AggregateIntervalCalibration[];
};

export type SurrogateTrainingCreate = {
  name: string;
  dataset_id: string;
  targets?: MetricName[];
  lower_quantile?: number;
  upper_quantile?: number;
  max_iter?: number;
  learning_rate?: number;
  max_leaf_nodes?: number;
  min_samples_leaf?: number;
  l2_regularization?: number;
  feature_set?: FeatureSet;
  target_mode?: TargetMode;
  regressor_type?: RegressorType;
  point_loss?: PointLoss;
  mlp_hidden_layers?: number[];
  mlp_ensemble_size?: number;
  max_rows?: number | null;
  acceptance_basis?: "all" | "in_domain";
  minimum_in_domain_share?: number;
  domain_quantile?: number;
  calibrate_aggregate_intervals?: boolean;
  city_holdout_folds?: number | null;
} & AggregateRuleFields;

export type SurrogateModelDetail = SurrogateModel & {
  training: {
    lower_quantile: number;
    upper_quantile: number;
    targets: MetricName[];
    feature_set?: FeatureSet;
    target_mode?: TargetMode;
    regressor_type?: RegressorType;
    point_loss?: PointLoss;
    mlp_hidden_layers?: number[];
    mlp_ensemble_size?: number;
    calibrate_aggregate_intervals?: boolean;
    city_holdout_folds?: number | null;
  } & AggregateRuleFields;
  report: ValidationReport | null;
  variables: DecisionVariable[];
  base_parameters: Record<string, number>;
  training_cities: string[];
  year: number;
  years: number[];
  months: number[];
  local_start_hour: number;
  duration_minutes: number;
  sampling_strategy?: SamplingStrategy;
};

/** GET /surrogate/models/{id}/context: the fixed context the model is valid in. */
export type SurrogateModelContext = {
  name: string;
  city_ids: string[];
  year: number;
  months: number[];
  sample_days_per_month: number;
  local_start_hour: number;
  duration_minutes: number;
  output_interval_minutes: number;
  skin_threshold_c: number;
  core_threshold_c: number;
  comfort_band_lower_set_c?: number;
  comfort_band_upper_set_c?: number;
  person: PersonInput;
  control_material: MaterialInput;
  base_material: MaterialInput;
  environment_assumptions: EnvironmentAssumptions;
  variables: DecisionVariable[];
  material_count: number;
  seed: number;
  sampling_strategy?: SamplingStrategy;
};

export type SurrogateScenarioOverride = {
  person?: PersonInput | null;
  local_start_hour?: number | null;
  duration_minutes?: number | null;
  environment_assumptions?: EnvironmentAssumptions | null;
};

export type ModelCompatibility = {
  model_id: string;
  name: string;
  accepted_uses: ModelUse[];
  context_label: string;
  canonical_context: boolean;
  compatible: boolean;
  issues: string[];
  variant_issues?: Record<string, string[]> | null;
};

export type SurrogatePredictRequest = {
  model_id?: string | null;
  city_id: string;
  sample_date: string;
  materials: Record<string, number>[];
  mode?: "surrogate" | "physics" | "both";
  physics_fallback?: boolean;
  scenario_override?: SurrogateScenarioOverride | null;
};

export type TargetPrediction = { value: number; lower: number; upper: number };

export type MaterialPrediction = {
  parameters: Record<string, number>;
  valid: boolean;
  within_domain: boolean;
  out_of_domain_features: string[];
  source: PredictionSource;
  surrogate: Partial<Record<MetricName, TargetPrediction>> | null;
  physics: Partial<Record<MetricName, number>> | null;
  message: string | null;
  material_distance?: number | null;
};

export type SurrogatePredictResponse = {
  model_id: string;
  model_name: string;
  accepted: boolean;
  stale: boolean;
  city_id: string;
  sample_date: string;
  city_in_training: boolean;
  start_time_local: string;
  duration_minutes: number;
  weather_features: Record<string, number | null>;
  weather_payload_sha256: string | null;
  predictions: MaterialPrediction[];
  physics_evaluations: number;
  physics_limit: number;
  elapsed_ms: number;
  warnings: string[];
  target_mode: TargetMode;
  context_simulations: number;
  context_distance: number | null;
  context_distance_threshold: number | null;
  material_distance_threshold?: number | null;
  temporal_status: TemporalStatus | null;
  scenario_overridden?: boolean;
};

// --- Stage 15 screening (ADR 0015) -----------------------------------------

export type ScreeningCreate = {
  name: string;
  model_id: string;
  city_ids: string[];
  city_aggregation?: CityAggregationMode;
  year: number;
  months: number[];
  cross_year?: boolean;
  sample_days_per_month: number;
  variables: DecisionVariable[] | null;
  material_count: number;
  seed: number;
  sampling_strategy?: SamplingStrategy | null;
  objective: { metric: ObjectiveName; sense: Sense };
  constraints: MetricConstraint[];
  ranking: RankingRule;
  top_k: number;
  audit_count: number;
  physics_verify: boolean;
};

export type ScreeningEstimate = {
  sample_count: number;
  valid_material_count: number;
  rejected_material_count: number;
  prediction_rows: number;
  context_simulations: number;
  verification_simulations: number;
  full_physics_equivalent_simulations: number;
};

export type ScreeningCandidate = {
  material_index: number;
  role: CandidateRole;
  parameters: Record<string, number>;
  surrogate_rank: number | null;
  surrogate: Record<string, TargetPrediction>;
  surrogate_feasible: boolean;
  surrogate_objective: number;
  physics: Record<string, number> | null;
  physics_feasible: boolean | null;
  physics_rank: number | null;
  inside_interval: Record<string, boolean> | null;
  per_city_surrogate?: Record<string, Record<string, number>> | null;
  per_city_physics?: Record<string, Record<string, number>> | null;
};

export type ScreeningTargetError = {
  target: MetricName;
  count: number;
  mae: number;
  max_abs_error: number;
  interval_coverage: number;
};

export type ScreeningResult = {
  model_id: string;
  model_version: string;
  parameter_fingerprint: string;
  target_mode: TargetMode;
  ranking: RankingRule;
  objective: { metric: ObjectiveName; sense: Sense };
  constraints: MetricConstraint[];
  sample_count: number;
  in_domain_sample_count: number;
  skipped_samples: {
    city_id: string;
    sample_date_local: string;
    reason_code: string;
    message: string;
  }[];
  material_count: number;
  valid_material_count: number;
  rejected_material_count: number;
  surrogate_feasible_count: number;
  prediction_seconds: number;
  physics_seconds: number;
  context_simulations: number;
  verification_simulations: number;
  full_physics_equivalent_simulations: number;
  candidates: ScreeningCandidate[];
  top_k_spearman: number | null;
  top1_confirmed: boolean | null;
  recommended: ScreeningCandidate | null;
  top_errors: ScreeningTargetError[];
  audit_errors: ScreeningTargetError[];
  weather_payload_sha256: Record<string, string | null>;
  warnings: string[];
  elapsed_seconds: number;
  temporal_status: TemporalStatus | null;
  city_aggregation?: CityAggregationMode;
  sampling_strategy?: SamplingStrategy;
  interval_calibrated?: boolean;
};

export type Screening = {
  id: string;
  name: string;
  model_id: string | null;
  status: ScreeningStatus;
  stage: string;
  progress: number;
  error_message: string | null;
  created_at: string;
  updated_at: string;
  started_at: string | null;
  completed_at: string | null;
  cancel_requested_at: string | null;
};

export type ScreeningDetail = Screening & {
  request: ScreeningCreate;
  result: ScreeningResult | null;
};

export type Paged<T> = {
  items: T[];
  total: number;
  limit: number;
  offset: number;
};
```

### File: `frontend/src/types/weather.ts`
```typescript
/**
 * Stage 22 (ADR 0022): multi-source weather pipeline.
 * Mirrors app/schemas/weather_pipeline.py, site.py and weather_comparison.py.
 */
import type { City, EnvironmentAssumptions } from "@/types/simulation";

export type WeatherSourceId = "open_meteo_era5" | "nasa_power" | "open_meteo_forecast";

export type WeatherSourceInfo = {
  id: WeatherSourceId;
  label: string;
  short_label: string;
  provider: string;
  dataset: string;
  model: string;
  attribution: string;
  first_date: string | null;
  latency_days: number;
  native_resolution: string;
  time_convention: string;
  provides_longwave: boolean;
  notes: string[];
  default: boolean;
};

export type CustomSite = {
  id: string;
  name: string;
  country: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  climate_type: string;
  note: string | null;
  created_at: string;
  archived_at: string | null;
};

export type CustomSiteCreate = {
  id: string;
  name: string;
  country: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  climate_type: string;
  note?: string | null;
};

export type CustomSiteCreated = CustomSite & { warnings: string[] };

export type CustomSiteList = { sites: CustomSite[] };

export type WeatherCatalogEntry = {
  cache_file: string;
  source: string;
  city_id: string;
  start_date: string | null;
  end_date: string | null;
  variables: string[];
  payload_sha256: string | null;
  point_count: number;
  gap_count: number;
  missing_steps: number;
  first_timestamp: string | null;
  last_timestamp: string | null;
  byte_size: number;
  recorded_at: string;
};

export type WeatherCatalogResponse = {
  entries: WeatherCatalogEntry[];
  total_bytes: number;
  unindexed_payloads: number;
};

export type WeatherCatalogFilters = {
  cityId?: string;
  source?: string;
};

export type PrefetchEnvironmentPreset = "open_ground_physical" | "legacy_stage1";

export type WeatherPrefetchCreate = {
  city_ids: string[];
  source: WeatherSourceId;
  /** "YYYY-MM" */
  start_month: string;
  /** "YYYY-MM" */
  end_month: string;
  environment_preset?: PrefetchEnvironmentPreset;
  local_start_hour?: number;
  duration_minutes?: number;
};

export type WeatherPrefetchSubmitted = {
  task_id: string;
  total_items: number;
};

export type WeatherPrefetchItemStatus = "downloaded" | "cached" | "failed";

export type WeatherPrefetchItem = {
  city_id: string;
  source: string;
  year: number;
  month: number;
  status: WeatherPrefetchItemStatus;
  point_count: number | null;
  gap_count: number | null;
  payload_sha256: string | null;
  error: string | null;
};

export type WeatherPrefetchSummary = {
  total?: number;
  downloaded?: number;
  cached?: number;
  failed?: number;
};

export type WeatherPrefetchStatus = {
  task_id: string;
  /** Celery state: PENDING, STARTED, PROGRESS, SUCCESS, FAILURE, REVOKED, ... */
  state: string;
  done: number;
  total: number;
  items: WeatherPrefetchItem[];
  summary: WeatherPrefetchSummary;
  error: string | null;
};

export type WeatherComparisonCreate = {
  city_id: string;
  /** "YYYY-MM-DD" */
  start_date: string;
  /** "YYYY-MM-DD", at most 62 days after start_date. */
  end_date: string;
  sources?: [WeatherSourceId, WeatherSourceId];
  environment_assumptions?: EnvironmentAssumptions;
};

export type VariableAgreement = {
  variable: string;
  unit: string;
  n: number;
  mean_a: number | null;
  mean_b: number | null;
  bias_b_minus_a: number | null;
  mae: number | null;
  rmse: number | null;
  pearson_r: number | null;
  note: string | null;
};

export type LagCorrelation = {
  lag_hours: number;
  n: number;
  pearson_r: number | null;
};

export type SkyLongwaveCheck = {
  source: string;
  sky_method: string;
  n: number;
  mean_model_w_m2: number | null;
  mean_reference_w_m2: number | null;
  bias_w_m2: number | null;
  rmse_w_m2: number | null;
  pearson_r: number | null;
};

export type WeatherComparisonResponse = {
  city: City;
  start_date: string;
  end_date: string;
  sources: string[];
  aligned_hours: number;
  variables: VariableAgreement[];
  ghi_lag: LagCorrelation[];
  ghi_best_lag_hours: number | null;
  reference_longwave_source: string | null;
  sky_longwave: SkyLongwaveCheck[];
  payload_sha256: Record<string, string | null>;
  substitutions: Record<string, string[]>;
  warnings: string[];
};

export const MAX_WEATHER_HISTORY_MINUTES = 527040;
export const WEATHER_BEAT_POLL_SECONDS = 300;
export type WeatherRefreshMode = "latest_complete_month" | "recent_7d";

export type WeatherRefreshConfigResponse = {
  scheduled_enabled: boolean;
  interval_seconds: number;
  configured_city_ids: string[];
  configured_sources: string[];
  default_on_demand_city_ids: string[];
  latest_complete_month_by_source: Record<string, string>;
  recent_window_days: number;
  override_active?: boolean;
  last_scheduled_refresh_at?: string | null;
  beat_poll_seconds?: number;
};

export type WeatherRefreshConfigUpdate = {
  scheduled_enabled: boolean;
  interval_seconds: number;
  configured_city_ids: string[];
  configured_sources: WeatherSourceId[];
};

export type WeatherRefreshCreate = {
  city_ids?: string[] | null;
  sources: WeatherSourceId[];
  mode?: WeatherRefreshMode;
  environment_preset?: PrefetchEnvironmentPreset;
  force_overwrite?: boolean;
};

export type WeatherRefreshResponse = {
  mode: WeatherRefreshMode;
  refreshed_at: string;
  items: WeatherPrefetchItem[];
  summary: WeatherPrefetchSummary;
};

```

