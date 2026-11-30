# Frontend Source Bundle (`frontend/` - excluding node_modules, .next, tests, stories, public assets)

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
frontend/src/app/benchmarks/gagge/page.tsx
frontend/src/app/global-analysis/[batchId]/page.tsx
frontend/src/app/global-analysis/batches/page.tsx
frontend/src/app/global-analysis/compare/page.tsx
frontend/src/app/global-analysis/page.tsx
frontend/src/app/globals.css
frontend/src/app/layout.tsx
frontend/src/app/materials/[materialId]/page.tsx
frontend/src/app/materials/[materialId]/versions/new/page.tsx
frontend/src/app/materials/new/page.tsx
frontend/src/app/materials/page.tsx
frontend/src/app/ops/page.tsx
frontend/src/app/optimizations/[optimizationId]/page.tsx
frontend/src/app/optimizations/new/page.tsx
frontend/src/app/optimizations/page.tsx
frontend/src/app/page.tsx
frontend/src/app/simulations/[jobId]/page.tsx
frontend/src/app/simulations/new/page.tsx
frontend/src/app/simulations/page.tsx
frontend/src/app/simulations/weather/page.tsx
frontend/src/app/surrogate/page.tsx
frontend/src/app/surrogate/screenings/[screeningId]/page.tsx
frontend/src/app/surrogate/screenings/new/page.tsx
frontend/src/app/surrogate/screenings/page.tsx
frontend/src/app/surrogate/sweep/page.tsx
frontend/src/components/charts/benchmark-chart.tsx
frontend/src/components/charts/heat-flux-chart.tsx
frontend/src/components/charts/physiology-chart.tsx
frontend/src/components/charts/radiant-environment-chart.tsx
frontend/src/components/charts/temperature-chart.tsx
frontend/src/components/charts/weather-chart.tsx
frontend/src/components/forms/number-field.tsx
frontend/src/components/forms/select-field.tsx
frontend/src/components/global-adaptation-map.tsx
frontend/src/components/global/batch-reliability-panel.tsx
frontend/src/components/global/checkpoint-timeline.tsx
frontend/src/components/global/city-checkpoint-list.tsx
frontend/src/components/global/data-quality-panel.tsx
frontend/src/components/global/heat-stress-panel.tsx
frontend/src/components/global/lease-badge.tsx
frontend/src/components/layout/NavBar.tsx
frontend/src/components/materials/material-header.tsx
frontend/src/components/materials/material-version-fields.tsx
frontend/src/components/materials/provenance-editor.tsx
frontend/src/components/materials/spectrum-band-panel.tsx
frontend/src/components/optimization/convergence-chart.tsx
frontend/src/components/optimization/requirement-map-chart.tsx
frontend/src/components/simulation/environment-assumptions-fields.tsx
frontend/src/components/simulation/environment-input-fields.tsx
frontend/src/components/simulation/material-input-fields.tsx
frontend/src/components/simulation/material-version-picker.tsx
frontend/src/components/simulation/model-provenance-panel.tsx
frontend/src/components/simulation/model-quality-panel.tsx
frontend/src/components/simulation/person-input-fields.tsx
frontend/src/components/simulation/weather-quality-panel.tsx
frontend/src/config/navigation.ts
frontend/src/lib/activity-presets.ts
frontend/src/lib/api-client.ts
frontend/src/lib/checkpoint-cells.ts
frontend/src/lib/comparison-labels.ts
frontend/src/lib/date-defaults.ts
frontend/src/lib/environment-assumptions.ts
frontend/src/lib/format.ts
frontend/src/lib/global-batch-progress.ts
frontend/src/lib/optimization-labels.ts
frontend/src/lib/planck.ts
frontend/src/lib/relative-time.ts
frontend/src/lib/screening.ts
frontend/src/lib/time-series.ts
frontend/src/lib/use-global-batch.ts
frontend/src/lib/use-simulation-job.ts
frontend/src/locales/en.ts
frontend/src/types/benchmark.ts
frontend/src/types/comparison.ts
frontend/src/types/global-batch.ts
frontend/src/types/material.ts
frontend/src/types/ops.ts
frontend/src/types/optimization.ts
frontend/src/types/simulation.ts
frontend/src/types/surrogate.ts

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
    "build": "next build",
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

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` before writing any code. Heed deprecation notices.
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
```

### File: `frontend/.env.example`
```text
# Base URL of the FastAPI backend (no trailing slash)
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

### File: `frontend/src/app/benchmarks/gagge/page.tsx`
```tsx
"use client";

import { type FormEvent, useState } from "react";

import { BenchmarkChart } from "@/components/charts/benchmark-chart";
import { NumberField } from "@/components/forms/number-field";
import { EnvironmentInputFields } from "@/components/simulation/environment-input-fields";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import { compareWithGagge } from "@/lib/api-client";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import type {
  BenchmarkMetric,
  GaggeBenchmarkRequest,
  GaggeBenchmarkResponse,
} from "@/types/benchmark";

/**
 * Defaults describe a warm, still, indoor-like scene where the Gagge two-node
 * model is defined. Raise solar radiation to probe the outdoor extension; the
 * backend reports how it aligned the inputs under "Alignment applied".
 */
const initialRequest: GaggeBenchmarkRequest = {
  duration_minutes: 60,

  environment: {
    air_temperature_c: 34,
    mean_radiant_temperature_c: 34,
    sky_temperature_c: null,
    relative_humidity_percent: 40,
    wind_speed_m_s: 0.5,
    solar_radiation_w_m2: 0,
    sky_view_factor: 0.5,
    direct_normal_irradiance_w_m2: null, 
    diffuse_horizontal_irradiance_w_m2: null, 
    ground_albedo: 0.2
  },

  person: {
    met: 1.2,
    body_mass_kg: 70,
    body_surface_area_m2: 1.8,
    initial_core_temperature_c: 36.8,
    initial_skin_temperature_c: 33.7,
    position: "standing",
  },

  material: {
    name: "Ordinary clothing",
    clothing_insulation_clo: 0.5,
    clothing_area_factor: null,
    solar_reflectance: 0.4,
    solar_transmittance: 0,
    infrared_emissivity: 0.9,
    projected_solar_area_factor: 0.25,
  },

  tolerances: {
    core_temperature_c: 0.31,
    skin_temperature_c: 1.01,
  },
};

export default function GaggeBenchmarkPage() {
  const [request, setRequest] = useState<GaggeBenchmarkRequest>(initialRequest);
  const [result, setResult] = useState<GaggeBenchmarkResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    setLoading(true);
    setError("");

    try {
      setResult(await compareWithGagge(request));
    } catch (caughtError) {
      setError(
        caughtError instanceof Error
          ? caughtError.message
          : "Gagge benchmark failed",
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header>
          <p className="text-sm font-medium text-cyan-400">Model Verification</p>

          <h1 className="mt-2 text-3xl font-bold">Gagge Two-Node Benchmark</h1>

          <p className="mt-3 max-w-3xl text-slate-400">
            Run the platform prototype and the reference Gagge two-node model
            on the same scenario, then compare the full core and skin
            temperature trajectories against the acceptance tolerances.
          </p>
        </header>

        <form onSubmit={handleSubmit} className="mt-10 space-y-8">
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Benchmark Settings</h2>

            <div className="mt-5 grid gap-5 md:grid-cols-3">
              <NumberField
                label="Duration"
                suffix="min"
                value={request.duration_minutes}
                min={1}
                max={240}
                step={1}
                hint="The reference library itself only runs 60 minutes; longer runs use the ported model."
                onChange={(value) =>
                  setRequest({ ...request, duration_minutes: value })
                }
              />

              <NumberField
                label="Core Temperature Tolerance"
                suffix="°C"
                value={request.tolerances.core_temperature_c}
                min={0.01}
                max={5}
                step={0.05}
                onChange={(value) =>
                  setRequest({
                    ...request,
                    tolerances: { ...request.tolerances, core_temperature_c: value },
                  })
                }
              />

              <NumberField
                label="Skin Temperature Tolerance"
                suffix="°C"
                value={request.tolerances.skin_temperature_c}
                min={0.01}
                max={10}
                step={0.1}
                onChange={(value) =>
                  setRequest({
                    ...request,
                    tolerances: { ...request.tolerances, skin_temperature_c: value },
                  })
                }
              />
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Environment</h2>

            <div className="mt-5">
              <EnvironmentInputFields
                environment={request.environment}
                onChange={(environment) =>
                  setRequest({ ...request, environment })
                }
              />
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Person</h2>

            <div className="mt-5">
              <PersonInputFields
                person={request.person}
                onChange={(person) => setRequest({ ...request, person })}
              />
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Clothing</h2>

            <div className="mt-5">
              <MaterialInputFields
                material={request.material}
                showName
                enableLibrary
                onChange={(material) => setRequest({ ...request, material })}
              />
            </div>
          </section>

          <button
            type="submit"
            disabled={loading}
            className="rounded-xl bg-cyan-400 px-8 py-3 font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? "Running benchmark..." : "Run Benchmark"}
          </button>

          {error && (
            <div
              role="alert"
              className="rounded-xl border border-red-900 bg-red-950 p-4 text-red-300"
            >
              {error}
            </div>
          )}
        </form>

        {result && (
          <section className="mt-12 space-y-8">
            <VerdictBanner result={result} />

            <div className="grid gap-4 lg:grid-cols-2">
              <MetricCard title="Core Temperature" metric={result.core_temperature} />
              <MetricCard title="Skin Temperature" metric={result.skin_temperature} />
            </div>

            <BenchmarkChart
              points={result.time_series}
              referenceLabel={result.reference_model}
            />

            <FinalStateTable result={result} />

            <div className="grid gap-8 lg:grid-cols-2">
              <AlignmentList items={result.alignment_applied} />
              <PortParityPanel result={result} />
            </div>

            <div className="rounded-xl border border-amber-800 bg-amber-950/50 p-4 text-sm text-amber-200">
              <p>{result.warning}</p>
              <p className="mt-2">{result.environment_note}</p>
            </div>
          </section>
        )}
      </div>
    </main>
  );
}

function PassBadge({ passed }: { passed: boolean }) {
  return (
    <span
      className={[
        "inline-flex rounded-full border px-2.5 py-1 text-xs font-medium",
        passed
          ? "border-emerald-800 bg-emerald-950 text-emerald-300"
          : "border-red-800 bg-red-950 text-red-300",
      ].join(" ")}
    >
      {passed ? "Within tolerance" : "Outside tolerance"}
    </span>
  );
}

function VerdictBanner({ result }: { result: GaggeBenchmarkResponse }) {
  const { passed } = result;

  return (
    <div
      className={[
        "rounded-2xl border p-5",
        passed
          ? "border-emerald-800 bg-emerald-950/40"
          : "border-red-800 bg-red-950/40",
      ].join(" ")}
    >
      <div className="flex flex-wrap items-center justify-between gap-6">
        <div>
          <p className="text-sm text-slate-400">Benchmark verdict</p>

          <p
            className={`mt-1 text-3xl font-bold ${
              passed ? "text-emerald-300" : "text-red-300"
            }`}
          >
            {passed ? "PASSED" : "FAILED"}
          </p>
        </div>

        <dl className="grid gap-x-10 gap-y-2 text-sm sm:grid-cols-3">
          <div>
            <dt className="text-slate-500">Reference model</dt>
            <dd className="mt-1 text-slate-200">{result.reference_model}</dd>
          </div>

          <div>
            <dt className="text-slate-500">Reference library</dt>
            <dd className="mt-1 text-slate-200">
              {result.reference_library}{" "}
              <span className="font-mono text-slate-400">
                {result.reference_library_version}
              </span>
            </dd>
          </div>

          <div>
            <dt className="text-slate-500">Port parity (60 min)</dt>
            <dd className="mt-1 font-mono text-slate-200">
              {formatNumber(
                result.reference_port_parity.maximum_absolute_difference_c,
                4,
                " °C",
              )}
            </dd>
          </div>
        </dl>
      </div>
    </div>
  );
}

function MetricCard({
  title,
  metric,
}: {
  title: string;
  metric: BenchmarkMetric;
}) {
  return (
    <article
      className={[
        "rounded-2xl border p-5",
        metric.passed
          ? "border-slate-800 bg-slate-900"
          : "border-red-900 bg-red-950/30",
      ].join(" ")}
    >
      <div className="flex items-center justify-between gap-4">
        <h3 className="text-lg font-semibold">{title}</h3>
        <PassBadge passed={metric.passed} />
      </div>

      <p className="mt-4 text-3xl font-bold text-cyan-300">
        {formatNumber(metric.maximum_absolute_difference_c, 3)}
        <span className="ml-1 text-base font-normal">°C</span>
      </p>

      <p className="mt-1 text-sm text-slate-400">
        maximum absolute difference · tolerance{" "}
        {formatNumber(metric.tolerance_c, 2, " °C")}
      </p>

      <dl className="mt-4 grid grid-cols-2 gap-4 text-sm">
        <div>
          <dt className="text-slate-500">Final difference</dt>
          <dd className="mt-1 text-slate-200">
            {formatSignedNumber(metric.final_difference_c, 3, " °C")}
          </dd>
        </div>

        <div>
          <dt className="text-slate-500">RMS difference</dt>
          <dd className="mt-1 text-slate-200">
            {formatNumber(metric.root_mean_square_difference_c, 3, " °C")}
          </dd>
        </div>
      </dl>
    </article>
  );
}

function FinalStateTable({ result }: { result: GaggeBenchmarkResponse }) {
  const rows = [
    {
      label: "Core temperature",
      unit: " °C",
      digits: 3,
      prototype: result.prototype.core_temperature_c,
      reference: result.gagge.core_temperature_c,
    },
    {
      label: "Skin temperature",
      unit: " °C",
      digits: 3,
      prototype: result.prototype.skin_temperature_c,
      reference: result.gagge.skin_temperature_c,
    },
    {
      label: "Skin evaporative heat loss",
      unit: " W/m²",
      digits: 1,
      prototype: result.prototype.evaporation_w_m2,
      reference: result.gagge.skin_evaporation_w_m2,
    },
    {
      label: "Skin wettedness",
      unit: "",
      digits: 3,
      prototype: result.prototype.skin_wettedness,
      reference: result.gagge.skin_wettedness,
    },
    {
      label: "Skin blood flow",
      unit: " kg/(h·m²)",
      digits: 2,
      prototype: result.prototype.skin_blood_flow_kg_h_m2,
      reference: result.gagge.skin_blood_flow_kg_h_m2,
    },
  ];

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Final State Comparison</h2>

      <p className="mt-2 text-sm text-slate-400">
        Values at the end of the {result.time_series.at(-1)?.minute ?? "—"}
        -minute run. Difference is prototype minus reference.
      </p>

      <div className="mt-5 overflow-x-auto">
        <table className="w-full min-w-160 text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-3">Quantity</th>
              <th className="px-3 py-3">Prototype</th>
              <th className="px-3 py-3">{result.reference_model}</th>
              <th className="px-3 py-3">Difference</th>
            </tr>
          </thead>

          <tbody>
            {rows.map((row) => (
              <tr key={row.label} className="border-b border-slate-800">
                <td className="px-3 py-3 text-slate-300">{row.label}</td>
                <td className="px-3 py-3">
                  {formatNumber(row.prototype, row.digits, row.unit)}
                </td>
                <td className="px-3 py-3">
                  {formatNumber(row.reference, row.digits, row.unit)}
                </td>
                <td className="px-3 py-3 font-mono text-cyan-300">
                  {formatSignedNumber(
                    row.prototype - row.reference,
                    row.digits,
                    row.unit,
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
        <div>
          <dt className="text-slate-500">Prototype energy residual</dt>
          <dd className="mt-1 text-slate-200">
            {formatNumber(result.prototype.energy_residual_percent, 4, " %")}
          </dd>
        </div>

        <div>
          <dt className="text-slate-500">Reference skin heat loss</dt>
          <dd className="mt-1 text-slate-200">
            {formatNumber(result.gagge.skin_heat_loss_w_m2, 1, " W/m²")}
          </dd>
        </div>

        <div>
          <dt className="text-slate-500">Reference respiratory loss</dt>
          <dd className="mt-1 text-slate-200">
            {formatNumber(result.gagge.respiratory_heat_loss_w_m2, 1, " W/m²")}
          </dd>
        </div>

        <div>
          <dt className="text-slate-500">Reference SET</dt>
          <dd className="mt-1 text-slate-200">
            {formatNumber(
              result.gagge.standard_effective_temperature_c,
              2,
              " °C",
            )}
          </dd>
        </div>
      </dl>
    </section>
  );
}

function AlignmentList({ items }: { items: string[] }) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Alignment Applied</h2>

      <p className="mt-2 text-sm text-slate-400">
        Adjustments the backend made so both models see an equivalent scenario.
      </p>

      {items.length === 0 ? (
        <p className="mt-4 text-sm text-slate-500">
          No alignment adjustments were needed.
        </p>
      ) : (
        <ul className="mt-4 list-inside list-disc space-y-2 text-sm text-slate-300">
          {items.map((item) => (
            <li key={item}>{item}</li>
          ))}
        </ul>
      )}
    </section>
  );
}

function PortParityPanel({ result }: { result: GaggeBenchmarkResponse }) {
  const parity = result.reference_port_parity;

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Reference Port Parity</h2>

      <p className="mt-2 text-sm text-slate-400">
        The in-house port of the reference model versus the published library
        after 60 minutes. This guards the port itself, independent of the
        prototype.
      </p>

      <table className="mt-4 w-full text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Quantity</th>
            <th className="px-3 py-2">Library</th>
            <th className="px-3 py-2">Port</th>
          </tr>
        </thead>

        <tbody>
          <tr className="border-b border-slate-800">
            <td className="px-3 py-2 text-slate-300">Core temperature</td>
            <td className="px-3 py-2">
              {formatNumber(parity.library_core_temperature_c, 4, " °C")}
            </td>
            <td className="px-3 py-2">
              {formatNumber(parity.port_core_temperature_c, 4, " °C")}
            </td>
          </tr>

          <tr className="border-b border-slate-800">
            <td className="px-3 py-2 text-slate-300">Skin temperature</td>
            <td className="px-3 py-2">
              {formatNumber(parity.library_skin_temperature_c, 4, " °C")}
            </td>
            <td className="px-3 py-2">
              {formatNumber(parity.port_skin_temperature_c, 4, " °C")}
            </td>
          </tr>
        </tbody>
      </table>

      <p className="mt-4 text-sm text-slate-400">
        Maximum absolute difference:{" "}
        <span className="font-mono text-cyan-300">
          {formatNumber(parity.maximum_absolute_difference_c, 4, " °C")}
        </span>
      </p>
    </section>
  );
}
```

### File: `frontend/src/app/global-analysis/[batchId]/page.tsx`
```tsx
"use client";

import Link from "next/link";
import dynamic from "next/dynamic";
import { useParams } from "next/navigation";
import { useEffect, useMemo, useState } from "react";

import { BatchReliabilityPanel } from "@/components/global/batch-reliability-panel";
import { CheckpointTimeline } from "@/components/global/checkpoint-timeline";
import { CityCheckpointList } from "@/components/global/city-checkpoint-list";
import { DataQualityPanel } from "@/components/global/data-quality-panel";
import { HeatStressPanel } from "@/components/global/heat-stress-panel";
import { LeaseBadge } from "@/components/global/lease-badge";
import {
  cancelGlobalBatch,
  getGlobalBatchExportUrl,
  getGlobalBatchGeoJson,
  retryFailedGlobalBatchCities,
} from "@/lib/api-client";
import { isTerminalBatchStatus } from "@/lib/global-batch-progress";
import { useGlobalBatch } from "@/lib/use-global-batch";
import type {
  GeoJsonFeatureCollection,
  GlobalCityResult,
  HeatwaveEvent,
} from "@/types/global-batch";


const GlobalAdaptationMap = dynamic(
  () =>
    import(
      "@/components/global-adaptation-map"
    ),
  {
    ssr: false,

    loading: () => (
      <div className="flex h-[35rem] items-center justify-center rounded-2xl bg-slate-950 text-slate-400">
        Loading global map...
      </div>
    ),
  },
);

export default function GlobalBatchPage() {
  const parameters = useParams<{ batchId: string }>();
  const batchId = parameters.batchId;

  const { batch, error, setError, transport, refresh, resubscribe } = useGlobalBatch(batchId);

  const [geoJson, setGeoJson] = useState<GeoJsonFeatureCollection | null>(null);
  const [selectedCityId, setSelectedCityId] = useState<string | null>(null);
  const [isCancelling, setIsCancelling] = useState(false);
  const [isRetrying, setIsRetrying] = useState(false);

  const completedCityCount = batch?.completed_city_count ?? 0;

  // Synchronise with the GeoJSON endpoint. Re-runs only when a city completes
  // (keyed on the count, not on every heartbeat). The only setState here is in
  // the fetch callback, i.e. after the external system answered.
  useEffect(() => {
    if (completedCityCount === 0) {
      return;
    }

    let disposed = false;

    getGlobalBatchGeoJson(batchId)
      .then((data) => {
        if (!disposed) setGeoJson(data);
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(getErrorMessage(caught, "Unable to load global map data."));
      });

    return () => {
      disposed = true;
    };
  }, [batchId, completedCityCount, setError]);

  const mapData = completedCityCount > 0 ? geoJson : null;

  const selectedCity = useMemo(
    () => batch?.city_results.find((result) => result.id === selectedCityId) ?? null,
    [batch, selectedCityId],
  );

  const completedResults = useMemo(
    () => batch?.city_results.filter((result) => result.status === "completed") ?? [],
    [batch],
  );

  const aggregateMetrics = useMemo(
    () => ({
      meanExposureCoverage: calculateMean(completedResults.map((r) => r.exposure_coverage_percent)),
      meanAdaptationRate: calculateMean(completedResults.map((r) => r.climate_adaptation_rate_percent)),
      meanSkinCooling: calculateMean(completedResults.map((r) => r.annual_average_skin_improvement_c)),
      meanSkinP90: calculateMean(completedResults.map((r) => r.skin_improvement_p90_c)),
      totalHeatwaveEvents: completedResults.reduce((t, r) => t + (r.heatwave_event_count ?? 0), 0),
    }),
    [completedResults],
  );

  async function cancelBatch() {
    if (isCancelling) return;
    try {
      setIsCancelling(true);
      setError("");
      await cancelGlobalBatch(batchId);
      await refresh();
    } catch (caught) {
      setError(getErrorMessage(caught, "Unable to cancel the analysis batch."));
    } finally {
      setIsCancelling(false);
    }
  }

  async function retryFailedCities() {
    if (isRetrying) return;
    try {
      setIsRetrying(true);
      setError("");
      await retryFailedGlobalBatchCities(batchId);
      await refresh();
      resubscribe(); // batch left its terminal state; reopen the stream
    } catch (caught) {
      setError(getErrorMessage(caught, "Unable to retry failed cities."));
    } finally {
      setIsRetrying(false);
    }
  }

  if (!batch) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        <div className="mx-auto max-w-7xl">
          {error ? (
            <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
          ) : (
            <p className="text-slate-400">Loading global analysis...</p>
          )}
        </div>
      </main>
    );
  }

  const isTerminal = isTerminalBatchStatus(batch.status);
  const canRetry =
    isTerminal &&
    batch.failed_city_count > 0 &&
    (batch.status === "partial_completed" || batch.status === "failed");

  const analysisResolution = batch.request.analysis_resolution ?? "representative";
  const analysisResolutionLabel = analysisResolution === "daily" ? "Daily" : "Representative Days";
  const samplingLabel =
    analysisResolution === "daily"
      ? `Every ${batch.request.daily_stride_days ?? 1} day(s)`
      : `${batch.request.sample_days_per_month ?? 1} day(s) per month`;
  const heatwaveAvailable =
    batch.request.enable_heatwave_analysis &&
    analysisResolution === "daily" &&
    (batch.request.daily_stride_days ?? 1) === 1;

  const startMonth = batch.request.start_month ?? 1;
  const endMonth = batch.request.end_month ?? 12;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-[95rem] px-6 py-10">
        <nav className="mb-4 flex items-center gap-2 text-sm text-slate-400">
          <Link href="/global-analysis" className="hover:text-slate-100">Global Analysis</Link>
          <span>/</span>
          <Link href="/global-analysis/batches" className="hover:text-slate-100">Batches</Link>
          <span>/</span>
          <span className="text-slate-200">Batch Result</span>
        </nav>

        <header className="flex flex-wrap items-start justify-between gap-5">
          <div>
            <p className="text-sm font-medium text-cyan-400">Global Analysis</p>
            <h1 className="mt-2 text-3xl font-bold">{batch.request.name}</h1>
            <p className="mt-3 text-sm text-slate-400">
              Batch ID: <span className="font-mono text-slate-300">{batch.id}</span>
            </p>
            <p className="mt-1 text-sm text-slate-500">Created {formatDateTime(batch.created_at)}</p>
          </div>

          <div className="flex flex-wrap gap-3">
            <Link
              href={`/global-analysis?from=${batch.id}`}
              className="rounded-lg border border-slate-700 px-5 py-2 text-slate-200 hover:bg-slate-800"
            >
              Duplicate &amp; edit
            </Link>

            {canRetry && (
              <button
                type="button"
                onClick={retryFailedCities}
                disabled={isRetrying}
                className="rounded-lg border border-amber-700 px-5 py-2 text-amber-300 transition-colors hover:bg-amber-950 disabled:cursor-not-allowed disabled:opacity-50"
              >
                {isRetrying ? "Submitting Retry..." : "Retry Failed Cities"}
              </button>
            )}

            <a
              href={getGlobalBatchExportUrl(batch.id)}
              className="rounded-lg border border-cyan-700 px-5 py-2 text-cyan-300 transition-colors hover:bg-cyan-950"
            >
              Download Export
            </a>

            {!isTerminal && (
              <button
                type="button"
                onClick={cancelBatch}
                disabled={isCancelling || Boolean(batch.cancel_requested_at)}
                className="rounded-lg border border-red-800 px-5 py-2 text-red-300 transition-colors hover:bg-red-950 disabled:cursor-not-allowed disabled:opacity-50"
              >
                {batch.cancel_requested_at
                  ? "Cancel requested – finishing current month"
                  : isCancelling
                    ? "Cancelling..."
                    : "Cancel Batch"}
              </button>
            )}
          </div>
        </header>

        <section className="mt-8 grid gap-4 md:grid-cols-2 lg:grid-cols-4 xl:grid-cols-8">
          <Metric label="Status" value={formatLabel(batch.status)} />
          <Metric label="Overall Progress" value={`${batch.progress}%`} />
          <Metric label="Completed Cities" value={`${batch.completed_city_count} / ${batch.total_city_count}`} />
          <Metric label="Failed Cities" value={String(batch.failed_city_count)} />
          <Metric label="Cancelled Cities" value={String(batch.cancelled_city_count)} />
          <Metric label="Resolution" value={analysisResolutionLabel} />
          <Metric label="Sampling" value={samplingLabel} />
          <Metric label="Execution Profile" value={formatLabel(batch.request.execution_profile ?? "auto")} />
        </section>

        <div className="mt-5 h-3 overflow-hidden rounded-full bg-slate-800">
          <div
            className="h-full bg-cyan-400 transition-all duration-500"
            style={{ width: `${clampProgress(batch.progress)}%` }}
          />
        </div>

        <BatchReliabilityPanel batch={batch} transport={transport} />

        <section className="mt-6 grid gap-4 md:grid-cols-2 lg:grid-cols-5">
          <Metric label="Mean Exposure Coverage" value={formatNumber(aggregateMetrics.meanExposureCoverage, "%")} />
          <Metric label="Mean Adaptation Rate" value={formatNumber(aggregateMetrics.meanAdaptationRate, "%")} />
          <Metric label="Mean Skin Cooling" value={formatNumber(aggregateMetrics.meanSkinCooling, " °C")} />
          <Metric label="Mean P90 Skin Cooling" value={formatNumber(aggregateMetrics.meanSkinP90, " °C")} />
          <Metric
            label="Detected Heatwaves"
            value={heatwaveAvailable ? String(aggregateMetrics.totalHeatwaveEvents) : "Unavailable"}
          />
        </section>

        {batch.error_message && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            <p className="font-semibold">Batch Error</p>
            <p className="mt-2 text-sm">{batch.error_message}</p>
          </div>
        )}

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
        )}

        <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-5">
          <div className="mb-5">
            <h2 className="text-xl font-semibold">Global Adaptation Map</h2>
            <p className="mt-2 text-sm text-slate-400">Completed cities are colored by climate adaptation rate.</p>
          </div>

          {mapData && mapData.features.length > 0 ? (
            <GlobalAdaptationMap data={mapData} />
          ) : (
            <div className="flex h-80 items-center justify-center rounded-xl bg-slate-950 text-slate-500">
              Map data will appear after at least one city completes.
            </div>
          )}
        </section>

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800 bg-slate-900">
          <div className="border-b border-slate-800 p-5">
            <h2 className="text-xl font-semibold">City Results</h2>
            <p className="mt-2 text-sm text-slate-400">
              Select a city to inspect monthly, percentile, checkpoint, data-quality and heatwave results.
            </p>
          </div>

          <div className="overflow-x-auto">
            <table className="min-w-[100rem] w-full text-left text-sm">
              <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
                <tr>
                  <th className="px-4 py-4">City</th>
                  <th className="px-4 py-4">Status</th>
                  <th className="px-4 py-4">Lease</th>
                  <th className="px-4 py-4">Checkpoints</th>
                  <th className="px-4 py-4">Attempts</th>
                  <th className="px-4 py-4">Exposure</th>
                  <th className="px-4 py-4">Adaptation</th>
                  <th className="px-4 py-4">Mean Skin</th>
                  <th className="px-4 py-4">P90 Skin</th>
                  <th className="px-4 py-4">P95 Skin</th>
                  <th className="px-4 py-4">Skin °C·h avoided</th>
                  <th className="px-4 py-4">Heatwaves</th>
                  <th className="px-4 py-4">Samples</th>
                </tr>
              </thead>

              <tbody>
                {batch.city_results.map((result) => (
                  <CityResultRow
                    key={result.id}
                    result={result}
                    startMonth={startMonth}
                    endMonth={endMonth}
                    selected={selectedCityId === result.id}
                    onSelect={() => setSelectedCityId(result.id)}
                  />
                ))}
              </tbody>
            </table>
          </div>
        </section>

        {selectedCity && (
          <CityDetailPanel
            batchId={batch.id}
            result={selectedCity}
            startMonth={startMonth}
            endMonth={endMonth}
            heatwaveAvailable={heatwaveAvailable}
            onClose={() => setSelectedCityId(null)}
          />
        )}
      </div>
    </main>
  );
}

function CityResultRow({
  result,
  startMonth,
  endMonth,
  selected,
  onSelect,
}: {
  result: GlobalCityResult;
  startMonth: number;
  endMonth: number;
  selected: boolean;
  onSelect: () => void;
}) {
  const checkpointMonths = result.checkpoint_months ?? [];

  return (
    <tr
      className={[
        "cursor-pointer border-t border-slate-800 align-top transition",
        selected ? "bg-cyan-950/50" : "hover:bg-slate-800/50",
      ].join(" ")}
      onClick={onSelect}
    >
      <td className="px-4 py-4">
        <p className="font-medium">{result.city_name}</p>
        <p className="text-xs text-slate-500">{result.country}</p>
        {result.error_message && (
          <p className="mt-2 max-w-xs text-xs leading-5 text-red-400">{result.error_message}</p>
        )}
      </td>

      <td className="px-4 py-4">
        <StatusBadge status={result.status} />
        <p className="mt-2 text-xs text-slate-500">{result.progress}%</p>
        <p className="mt-1 max-w-44 break-words text-xs text-slate-600">{formatLabel(result.stage)}</p>
      </td>

      <td className="px-4 py-4">
        <LeaseBadge
          leaseState={result.lease_state}
          leaseOwner={result.lease_owner}
          lastHeartbeatAt={result.last_heartbeat_at}
          leaseExpiresAt={result.lease_expires_at}
        />
      </td>

      <td className="px-4 py-4">
        <CheckpointTimeline
          startMonth={startMonth}
          endMonth={endMonth}
          checkpointMonths={checkpointMonths}
          status={result.status}
          compact
        />
        <p className="mt-2 text-xs text-slate-500">
          {result.completed_month_count} / {endMonth - startMonth + 1} month(s)
          {result.last_checkpoint_month ? ` · last ${result.last_checkpoint_month}` : ""}
        </p>
        {result.resumed_from_checkpoint && (
          <span className="mt-2 inline-flex rounded-full border border-violet-800 bg-violet-950 px-2 py-1 text-xs text-violet-300">
            Resumed
          </span>
        )}
      </td>

      <td className="px-4 py-4">
        <p className={result.retry_count > 0 ? "text-amber-300" : ""}>{result.retry_count + 1}</p>
        {result.retry_count > 0 && (
          <p className="mt-1 text-xs text-slate-500">{result.retry_count} retr{result.retry_count === 1 ? "y" : "ies"}</p>
        )}
      </td>

      <td className="px-4 py-4">
        {formatNumber(result.exposure_coverage_percent, "%")}
        {result.evaluated_weighted_days !== null && (
          <p className="mt-1 text-xs text-slate-500">{result.evaluated_weighted_days} weighted days</p>
        )}
      </td>

      <td className="px-4 py-4 text-cyan-300">
        {result.climate_adaptation_rate_percent === null ? (
          <span className="text-slate-500">No qualifying exposure</span>
        ) : (
          formatNumber(result.climate_adaptation_rate_percent, "%")
        )}
      </td>

      <td className="px-4 py-4">{formatNumber(result.annual_average_skin_improvement_c, " °C")}</td>
      <td className="px-4 py-4">{formatNumber(result.skin_improvement_p90_c, " °C")}</td>
      <td className="px-4 py-4">{formatNumber(result.skin_improvement_p95_c, " °C")}</td>

      <td className="px-4 py-4">
        {formatNumber(result.heat_stress?.skin_excess_degree_hours_avoided ?? null, " °C·h")}
      </td>

      <td className="px-4 py-4">
        {result.heatwave_event_count ?? "—"}
        {result.longest_heatwave_days !== null && (
          <p className="mt-1 text-xs text-slate-500">Longest: {result.longest_heatwave_days} days</p>
        )}
      </td>

      <td className="px-4 py-4">
        {result.sampled_day_count ?? "—"}
        {result.eligible_sample_count !== null && (
          <p className="mt-1 text-xs text-slate-500">{result.eligible_sample_count} eligible</p>
        )}
      </td>
    </tr>
  );
}

function CityDetailPanel({
  batchId,
  result,
  startMonth,
  endMonth,
  heatwaveAvailable,
  onClose,
}: {
  batchId: string;
  result: GlobalCityResult;
  startMonth: number;
  endMonth: number;
  heatwaveAvailable: boolean;
  onClose: () => void;
}) {
  return (
    <section className="mt-8 rounded-2xl border border-cyan-900 bg-slate-900 p-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <p className="text-sm font-medium text-cyan-400">City Analytics</p>
          <h2 className="mt-1 text-2xl font-semibold">
            {result.city_name}, {result.country}
          </h2>
          <p className="mt-2 text-sm text-slate-500">
            {result.latitude.toFixed(4)}, {result.longitude.toFixed(4)}
          </p>
        </div>

        <div className="flex flex-col items-end gap-3">
          <LeaseBadge
            leaseState={result.lease_state}
            leaseOwner={result.lease_owner}
            lastHeartbeatAt={result.last_heartbeat_at}
            leaseExpiresAt={result.lease_expires_at}
          />
          <button
            type="button"
            onClick={onClose}
            className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-300 hover:bg-slate-800"
          >
            Close
          </button>
        </div>
      </div>

      <div className="mt-6">
        <CheckpointTimeline
          startMonth={startMonth}
          endMonth={endMonth}
          checkpointMonths={result.checkpoint_months ?? []}
          status={result.status}
        />
      </div>

      <div className="mt-6 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <Metric label="Skin Cooling P50" value={formatNumber(result.skin_improvement_p50_c, " °C")} />
        <Metric label="Skin Cooling P90" value={formatNumber(result.skin_improvement_p90_c, " °C")} />
        <Metric label="Skin Cooling P95" value={formatNumber(result.skin_improvement_p95_c, " °C")} />
        <Metric label="Maximum Skin Cooling" value={formatNumber(result.maximum_skin_improvement_c, " °C")} />
        <Metric label="Core Cooling P50" value={formatNumber(result.core_improvement_p50_c, " °C")} />
        <Metric label="Core Cooling P90" value={formatNumber(result.core_improvement_p90_c, " °C")} />
        <Metric label="Core Cooling P95" value={formatNumber(result.core_improvement_p95_c, " °C")} />
        <Metric label="Effective Cooling" value={formatNumber(result.effective_cooling_hours, " hours")} />
      </div>

      <MonthlyResultsTable result={result} />

      <HeatStressPanel stress={result.heat_stress} />

      <CityCheckpointList
        batchId={batchId}
        cityResultId={result.id}
        version={result.completed_month_count}
      />

      <DataQualityPanel result={result} />

      <HeatwaveResults
        events={result.heatwave_events ?? []}
        available={result.heatwave_analysis_available ?? heatwaveAvailable}
        unavailableReason={result.heatwave_unavailable_reason ?? null}
        basis={result.heatwave_temperature_basis ?? null}
      />
    </section>
  );
}

function MonthlyResultsTable({
  result,
}: {
  result: GlobalCityResult;
}) {
  const monthlyResults =
    result.monthly_results ?? [];

  return (
    <div className="mt-8">
      <h3 className="text-lg font-semibold">
        Monthly Results
      </h3>

      {monthlyResults.length === 0 ? (
        <p className="mt-3 text-sm text-slate-500">
          No monthly results are available.
        </p>
      ) : (
        <div className="mt-4 overflow-x-auto rounded-xl border border-slate-800">
          <table className="min-w-[70rem] w-full text-left text-sm">
            <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-4 py-3">
                  Month
                </th>

                <th className="px-4 py-3">
                  Samples
                </th>

                <th className="px-4 py-3">
                  Eligible
                </th>

                <th className="px-4 py-3">
                  Exposure
                </th>

                <th className="px-4 py-3">
                  Adaptation
                </th>

                <th className="px-4 py-3">
                  Average Skin
                </th>

                <th className="px-4 py-3">
                  Average Core
                </th>

                <th className="px-4 py-3">
                  Maximum Skin
                </th>

                <th className="px-4 py-3">
                  Weighted Days
                </th>
                <th className="px-4 py-3">
                  Skipped
                </th>
              </tr>
            </thead>

            <tbody>
              {monthlyResults.map(
                (month) => (
                  <tr
                    key={month.month}
                    className="border-t border-slate-800"
                  >
                    <td className="px-4 py-3 font-medium">
                      {formatMonth(
                        month.month,
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {
                        month.sampled_day_count
                      }
                    </td>

                    <td className="px-4 py-3">
                      {
                        month.eligible_sample_count
                      }
                    </td>

                    <td className="px-4 py-3">
                      {formatNumber(
                        month
                          .exposure_coverage_percent,
                        "%",
                      )}
                    </td>

                    <td className="px-4 py-3 text-cyan-300">
                      {formatNumber(
                        month
                          .climate_adaptation_rate_percent,
                        "%",
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {formatNumber(
                        month
                          .average_skin_improvement_c,
                        " °C",
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {formatNumber(
                        month
                          .average_core_improvement_c,
                        " °C",
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {formatNumber(
                        month
                          .maximum_skin_improvement_c,
                        " °C",
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {
                        month.evaluated_weighted_days
                      }{" "}
                      /{" "}
                      {
                        month.total_weighted_days
                      }
                    </td>
                    <td className="px-4 py-3">
                      {month.skipped_weighted_days ?? 0}
                    </td>
                  </tr>
                ),
              )}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}


function HeatwaveResults({
  events,
  available,
  unavailableReason,
  basis,
}: {
  events: HeatwaveEvent[];
  available: boolean;
  unavailableReason: string | null;
  basis: string | null;
}) {
  return (
    <div className="mt-8">
      <h3 className="text-lg font-semibold">Heatwave Events</h3>
      {basis && (
        <p className="mt-1 text-xs text-slate-500">
          Temperature basis: <span className="font-mono">{basis}</span>
        </p>
      )}

      {!available ? (
        <p className="mt-3 text-sm text-amber-300">
          Heatwave analysis is unavailable for this result
          {unavailableReason ? `: ${unavailableReason}` : "."}
        </p>
      ) : events.length === 0 ? (
        <p className="mt-3 text-sm text-slate-500">No qualifying heatwave event was detected.</p>
      ) : (
        <div className="mt-4 overflow-x-auto rounded-xl border border-slate-800">
          <table className="min-w-[65rem] w-full text-left text-sm">
            <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-4 py-3">
                  Start
                </th>

                <th className="px-4 py-3">
                  End
                </th>

                <th className="px-4 py-3">
                  Duration
                </th>

                <th className="px-4 py-3">
                  Mean Maximum Air
                </th>

                <th className="px-4 py-3">
                  Peak Air
                </th>

                <th className="px-4 py-3">
                  Mean Skin Cooling
                </th>

                <th className="px-4 py-3">
                  P90 Skin Cooling
                </th>

                <th className="px-4 py-3">
                  Beneficial Days
                </th>
              </tr>
            </thead>

            <tbody>
              {events.map(
                (event, index) => (
                  <tr
                    key={
                      `${event.start_date_local}-` +
                      `${event.end_date_local}-` +
                      index
                    }
                    className="border-t border-slate-800"
                  >
                    <td className="px-4 py-3">
                      {formatDate(
                        event.start_date_local,
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {formatDate(
                        event.end_date_local,
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {event.duration_days} days
                    </td>

                    <td className="px-4 py-3">
                      {formatNumber(
                        event
                          .mean_maximum_air_temperature_c,
                        " °C",
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {formatNumber(
                        event
                          .peak_air_temperature_c,
                        " °C",
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {formatNumber(
                        event
                          .mean_skin_improvement_c,
                        " °C",
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {formatNumber(
                        event
                          .p90_skin_improvement_c,
                        " °C",
                      )}
                    </td>

                    <td className="px-4 py-3">
                      {
                        event.beneficial_day_count
                      }
                    </td>
                  </tr>
                ),
              )}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}


function Metric({
  label,
  value,
}: {
  label: string;
  value: string;
}) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-900 p-5">
      <p className="text-sm text-slate-400">
        {label}
      </p>

      <p className="mt-2 break-words text-xl font-semibold text-cyan-300">
        {value}
      </p>
    </div>
  );
}


function StatusBadge({
  status,
}: {
  status: string;
}) {
  return (
    <span
      className={
        "inline-flex rounded-full border " +
        "px-2.5 py-1 text-xs font-medium " +
        getStatusColorClass(status)
      }
    >
      {formatLabel(status)}
    </span>
  );
}


function getStatusColorClass(
  status: string,
): string {
  switch (status) {
    case "completed":
      return (
        "border-emerald-800 " +
        "bg-emerald-950 " +
        "text-emerald-300"
      );

    case "running":
      return (
        "border-cyan-800 " +
        "bg-cyan-950 " +
        "text-cyan-300"
      );

    case "queued":
      return (
        "border-slate-700 " +
        "bg-slate-900 " +
        "text-slate-300"
      );

    case "failed":
      return (
        "border-red-800 " +
        "bg-red-950 " +
        "text-red-300"
      );

    case "cancelled":
      return (
        "border-slate-700 " +
        "bg-slate-950 " +
        "text-slate-400"
      );

    default:
      return (
        "border-amber-800 " +
        "bg-amber-950 " +
        "text-amber-300"
      );
  }
}


function formatNumber(
  value: number | null | undefined,
  suffix: string,
): string {
  if (
    value === null ||
    value === undefined ||
    !Number.isFinite(value)
  ) {
    return "—";
  }

  return `${value.toFixed(2)}${suffix}`;
}


function formatLabel(
  value: string,
): string {
  if (!value) {
    return "—";
  }

  return value
    .split("_")
    .map(
      (word) =>
        word.charAt(0).toUpperCase() +
        word.slice(1),
    )
    .join(" ");
}


function formatMonth(
  month: number,
): string {
  if (
    !Number.isInteger(month) ||
    month < 1 ||
    month > 12
  ) {
    return String(month);
  }

  return new Intl.DateTimeFormat(
    "en-US",
    {
      month: "long",
      timeZone: "UTC",
    },
  ).format(
    new Date(
      Date.UTC(2023, month - 1, 1),
    ),
  );
}


function formatDate(
  value: string | null,
): string {
  if (!value) {
    return "—";
  }

  const date = new Date(value);

  if (
    Number.isNaN(date.getTime())
  ) {
    return value;
  }

  return new Intl.DateTimeFormat(
    "en-US",
    {
      year: "numeric",
      month: "short",
      day: "numeric",
    },
  ).format(date);
}


function formatDateTime(
  value: string | null,
): string {
  if (!value) {
    return "—";
  }

  const date = new Date(value);

  if (
    Number.isNaN(date.getTime())
  ) {
    return value;
  }

  return new Intl.DateTimeFormat(
    "en-US",
    {
      year: "numeric",
      month: "short",
      day: "numeric",
      hour: "2-digit",
      minute: "2-digit",
      second: "2-digit",
    },
  ).format(date);
}


function calculateMean(
  values: Array<
    number | null | undefined
  >,
): number | null {
  const validValues = values.filter(
    (value): value is number =>
      value !== null &&
      value !== undefined &&
      Number.isFinite(value),
  );

  if (validValues.length === 0) {
    return null;
  }

  return (
    validValues.reduce(
      (total, value) =>
        total + value,
      0,
    ) / validValues.length
  );
}


function clampProgress(
  value: number,
): number {
  if (!Number.isFinite(value)) {
    return 0;
  }

  return Math.max(
    0,
    Math.min(100, value),
  );
}


function getErrorMessage(
  error: unknown,
  fallback: string,
): string {
  return error instanceof Error
    ? error.message
    : fallback;
}
```

### File: `frontend/src/app/global-analysis/batches/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { listGlobalBatches } from "@/lib/api-client";
import { isTerminalBatchStatus } from "@/lib/global-batch-progress";
import { formatRelativeTime } from "@/lib/relative-time";
import type { GlobalBatch } from "@/types/global-batch";

const PAGE_SIZE = 20;
const REFRESH_MS = 10000;

export default function GlobalBatchListPage() {
  const [items, setItems] = useState<GlobalBatch[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [selected, setSelected] = useState<string[]>([]);

  function toggle(id: string) {
    setSelected((current) =>
      current.includes(id)
        ? current.filter((x) => x !== id)
        : current.length >= 6
          ? current
          : [...current, id],
    );
  }

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const response = await listGlobalBatches(PAGE_SIZE, offset);
        if (disposed) return;
        setItems(response.items);
        setTotal(response.total);
        setError("");
        // Keep refreshing while anything on this page is still running.
        if (response.items.some((batch) => !isTerminalBatchStatus(batch.status))) {
          timer = window.setTimeout(load, REFRESH_MS);
        }
      } catch (caught) {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load batches.");
      } finally {
        if (!disposed) setLoading(false);
      }
    }

    void load();

    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [offset]);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Global Analysis</p>
            <h1 className="mt-2 text-3xl font-bold">Analysis Batches</h1>
          </div>
          <div className="flex gap-3">
            {selected.length >= 2 ? (
              <Link
                href={`/global-analysis/compare?ids=${selected.join(",")}`}
                className="rounded-lg border border-cyan-700 px-5 py-2.5 text-cyan-300"
              >
                Compare selected ({selected.length})
              </Link>
            ) : (
              <span className="rounded-lg border border-slate-800 px-5 py-2.5 text-slate-500">
                Select 2–6 batches to compare
              </span>
            )}
            <Link
              href="/global-analysis"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950"
            >
              New Batch
            </Link>
          </div>
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
        )}

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-900 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-4" />
                <th className="px-5 py-4">Batch</th>
                <th className="px-5 py-4">Status</th>
                <th className="px-5 py-4">Progress</th>
                <th className="px-5 py-4">Cities</th>
                <th className="px-5 py-4">Attempt</th>
                <th className="px-5 py-4">Created</th>
                <th className="px-5 py-4">Updated</th>
              </tr>
            </thead>
            <tbody>
              {items.map((batch) => (
                <tr key={batch.id} className="border-t border-slate-800 bg-slate-950">
                  <td className="px-5 py-4">
                    <input
                      type="checkbox"
                      checked={selected.includes(batch.id)}
                      onChange={() => toggle(batch.id)}
                      className="h-4 w-4 accent-cyan-400"
                      aria-label={`Select ${batch.id}`}
                    />
                  </td>
                  <td className="px-5 py-4">
                    <Link
                      href={`/global-analysis/${batch.id}`}
                      className="font-mono text-cyan-300 hover:underline"
                    >
                      {batch.id.slice(0, 8)}
                    </Link>
                    {batch.cancel_requested_at && (
                      <p className="mt-1 text-xs text-amber-300">cancel requested</p>
                    )}
                  </td>
                  <td className="px-5 py-4">
                    <span className={`rounded-full px-3 py-1 text-xs font-medium ${statusClass(batch.status)}`}>
                      {batch.status.replace("_", " ")}
                    </span>
                  </td>
                  <td className="px-5 py-4">
                    <div className="h-2 w-32 overflow-hidden rounded-full bg-slate-800">
                      <div className="h-full bg-cyan-400" style={{ width: `${batch.progress}%` }} />
                    </div>
                    <p className="mt-1 text-xs text-slate-500">{batch.progress}%</p>
                  </td>
                  <td className="px-5 py-4 text-slate-300">
                    {batch.completed_city_count} / {batch.total_city_count}
                    {batch.failed_city_count > 0 && (
                      <span className="ml-2 text-red-300">{batch.failed_city_count} failed</span>
                    )}
                  </td>
                  <td className="px-5 py-4">{batch.attempt ?? 0}</td>
                  <td className="px-5 py-4 text-slate-400">{formatRelativeTime(batch.created_at)}</td>
                  <td className="px-5 py-4 text-slate-400">{formatRelativeTime(batch.updated_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>

          {loading && <div className="p-10 text-center text-slate-400">Loading…</div>}
          {!loading && items.length === 0 && (
            <div className="p-10 text-center text-slate-400">No batches yet.</div>
          )}
        </section>

        <div className="mt-6 flex items-center justify-between text-sm text-slate-400">
          <span>
            {total === 0 ? "0" : `${offset + 1}–${Math.min(offset + PAGE_SIZE, total)}`} of {total}
          </span>
          <div className="flex gap-3">
            <button
              type="button"
              disabled={offset === 0}
              onClick={() => setOffset(Math.max(0, offset - PAGE_SIZE))}
              className="rounded-lg border border-slate-700 px-4 py-2 disabled:cursor-not-allowed disabled:opacity-50"
            >
              Previous
            </button>
            <button
              type="button"
              disabled={offset + PAGE_SIZE >= total}
              onClick={() => setOffset(offset + PAGE_SIZE)}
              className="rounded-lg border border-slate-700 px-4 py-2 disabled:cursor-not-allowed disabled:opacity-50"
            >
              Next
            </button>
          </div>
        </div>
      </div>
    </main>
  );
}

function statusClass(status: string): string {
  switch (status) {
    case "completed":
      return "bg-emerald-950 text-emerald-300";
    case "partial_completed":
      return "bg-amber-950 text-amber-300";
    case "running":
      return "bg-cyan-950 text-cyan-300";
    case "cancelling":
      return "bg-amber-950 text-amber-300";
    case "failed":
      return "bg-red-950 text-red-300";
    case "cancelled":
      return "bg-slate-800 text-slate-300";
    default:
      return "bg-slate-800 text-slate-300";
  }
}
```

### File: `frontend/src/app/global-analysis/compare/page.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useMemo, useState } from "react";
import type { Data } from "plotly.js";

import { SelectField } from "@/components/forms/select-field";
import { compareGlobalBatches, getComparisonExportUrl } from "@/lib/api-client";
import { COMPARISON_METRIC_LABELS, memberLetter } from "@/lib/comparison-labels";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import type { BatchComparison } from "@/types/comparison";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

export default function ComparePage() {
  return (
    <Suspense fallback={<main className="min-h-screen bg-slate-950 p-10 text-slate-400">Loading…</main>}>
      <CompareContent />
    </Suspense>
  );
}

function CompareContent() {
  const params = useSearchParams();
  const idsText = params.get("ids") ?? "";
  const ids = useMemo(() => idsText.split(",").filter(Boolean), [idsText]);
  const [baseline, setBaseline] = useState<string | null>(params.get("baseline"));
  const [metric, setMetric] = useState("annual_average_skin_improvement_c");
  const [result, setResult] = useState<{ key: string; data: BatchComparison } | null>(null);
  const [error, setError] = useState("");
  const key = `${idsText}|${baseline ?? ""}`;

  useEffect(() => {
    if (ids.length < 2) return;
    let disposed = false;
    compareGlobalBatches(ids, baseline)
      .then((data) => { if (!disposed) { setResult({ key, data }); setError(""); } })
      .catch((caught: unknown) => { if (!disposed) setError(caught instanceof Error ? caught.message : "Comparison failed"); });
    return () => { disposed = true; };
  }, [ids, baseline, key]);

  const data = result?.key === key ? result.data : null;
  const baseIndex = data ? data.members.findIndex((m) => m.id === data.baseline_batch_id) : 0;
  const rows = data ? data.rows.filter((r) => r.metric === metric) : [];

  const chart: Data[] = data
    ? data.members.map((member, j) => ({
        type: "bar" as const, name: `${memberLetter(j)} ${member.name}`,
        x: rows.map((r) => r.city_name), y: rows.map((r) => r.values[j]),
      }))
    : [];

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-[95rem] space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/global-analysis/batches" className="hover:text-white">Batches</Link> /{" "}
          <span className="text-slate-200">Compare</span>
        </nav>
        <header className="flex flex-wrap items-center justify-between gap-4">
          <h1 className="text-3xl font-bold">Batch Comparison</h1>
          {ids.length >= 2 && (
            <a href={getComparisonExportUrl(ids, baseline)} className="rounded-lg border border-cyan-700 px-5 py-2 text-cyan-300">
              Download CSV
            </a>
          )}
        </header>

        {ids.length < 2 && <p className="text-amber-300">Select at least two batches on the batch list.</p>}
        {error && <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}
        {data?.warnings.map((w) => (
          <div key={w} className="rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">{w}</div>
        ))}

        {data && (
          <>
            <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <h2 className="mb-3 text-xl font-semibold">Batches</h2>
              <table className="w-full min-w-[60rem] text-left text-sm">
                <thead className="text-xs uppercase text-slate-500">
                  <tr><th className="px-3 py-2">Baseline</th><th className="px-3 py-2">Batch</th>
                    <th className="px-3 py-2">Environment</th><th className="px-3 py-2">Activity</th>
                    <th className="px-3 py-2">RC garment</th><th className="px-3 py-2">Model</th>
                    <th className="px-3 py-2">Completed cities</th></tr>
                </thead>
                <tbody>
                  {data.members.map((m, j) => (
                    <tr key={m.id} className="border-t border-slate-800">
                      <td className="px-3 py-2">
                        <input type="radio" name="baseline" checked={m.id === data.baseline_batch_id}
                          onChange={() => setBaseline(m.id)} className="accent-cyan-400" />
                      </td>
                      <td className="px-3 py-2">
                        <span className="mr-2 font-mono text-cyan-300">{memberLetter(j)}</span>
                        <Link href={`/global-analysis/${m.id}`} className="hover:underline">{m.name}</Link>
                        <p className="text-xs text-slate-500">{m.status}</p>
                      </td>
                      <td className="px-3 py-2 font-mono text-xs">{m.environment_label}</td>
                      <td className="px-3 py-2">{m.met} met · {m.walking_speed_m_s} m/s</td>
                      <td className="px-3 py-2">{m.rc_material_name}</td>
                      <td className="px-3 py-2 font-mono text-xs">{m.model_version ?? "—"}</td>
                      <td className="px-3 py-2">{m.completed_city_count}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </section>

            <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <h2 className="mb-3 text-xl font-semibold">What differs between the requests</h2>
              {data.request_differences.length === 0 ? (
                <p className="text-sm text-slate-500">Identical apart from name, cities and execution profile.</p>
              ) : (
                <table className="w-full text-left text-sm">
                  <tbody>
                    {data.request_differences.map((d) => (
                      <tr key={d.field} className="border-t border-slate-800">
                        <td className="px-3 py-2 font-mono text-xs text-slate-300">{d.field}</td>
                        {d.values.map((v, j) => (
                          <td key={j} className="px-3 py-2 font-mono text-xs">
                            <span className="text-cyan-300">{memberLetter(j)}</span> {String(v)}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </section>

            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <div className="grid gap-5 md:grid-cols-3">
                <SelectField label="Metric" value={metric}
                  options={data.metrics.map((m) => ({ value: m, label: COMPARISON_METRIC_LABELS[m] ?? m }))}
                  onChange={setMetric} />
              </div>
              <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-6">
                {data.members.map((m, j) => {
                  const s = data.summary.find((x) => x.metric === metric && x.batch_id === m.id);
                  const r = data.rank_agreement.find((x) => x.metric === metric && x.batch_id === m.id);
                  return (
                    <div key={m.id} className="rounded-xl border border-slate-800 bg-slate-950 p-4">
                      <dt className="text-xs text-slate-500">{memberLetter(j)} mean ({s?.city_count ?? 0} cities)</dt>
                      <dd className="mt-1 text-lg font-semibold text-cyan-300">{formatNumber(s?.mean, 3)}</dd>
                      {j !== baseIndex && (
                        <dd className="mt-1 text-xs text-slate-400">
                          Δ {formatSignedNumber(s?.mean_delta, 3)} · Spearman {formatNumber(r?.spearman, 2)}
                        </dd>
                      )}
                    </div>
                  );
                })}
              </dl>
            </section>

            <section className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
              <Plot data={chart}
                layout={{ autosize: true, height: 420, barmode: "group", paper_bgcolor: "#0f172a", plot_bgcolor: "#0f172a",
                  font: { color: "#cbd5e1" }, margin: { l: 65, r: 30, t: 20, b: 90 },
                  yaxis: { title: { text: COMPARISON_METRIC_LABELS[metric] ?? metric }, gridcolor: "#334155" },
                  legend: { orientation: "h", y: -0.35 } }}
                config={{ responsive: true, displaylogo: false }} useResizeHandler style={{ width: "100%", height: "100%" }} />
            </section>

            <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900">
              <table className="w-full min-w-[60rem] text-left text-sm">
                <thead className="bg-slate-950 text-xs uppercase text-slate-500">
                  <tr>
                    <th className="px-4 py-3">City</th>
                    {data.members.map((m, j) => <th key={m.id} className="px-4 py-3">{memberLetter(j)}</th>)}
                  </tr>
                </thead>
                <tbody>
                  {rows.map((row) => (
                    <tr key={row.city_id} className="border-t border-slate-800">
                      <td className="px-4 py-3">{row.city_name}<p className="text-xs text-slate-500">{row.country}</p></td>
                      {row.values.map((v, j) => {
                        const delta = row.deltas[j];
                        return (
                          <td key={j} className="px-4 py-3 font-mono">
                            {formatNumber(v, 3)}
                            {j !== baseIndex && delta !== null && (
                              <span className={`ml-2 text-xs ${delta >= 0 ? "text-emerald-300" : "text-red-300"}`}>
                                {formatSignedNumber(delta, 3)}
                              </span>
                            )}
                          </td>
                        );
                      })}
                    </tr>
                  ))}
                </tbody>
              </table>
              {Object.entries(data.missing_city_ids).some(([, cities]) => cities.length > 0) && (
                <p className="p-4 text-xs text-slate-500">
                  Not completed:{" "}
                  {data.members.map((m, j) => `${memberLetter(j)}: ${data.missing_city_ids[m.id]?.join(", ") || "none"}`).join(" · ")}
                </p>
              )}
            </section>
          </>
        )}
      </div>
    </main>
  );
}
```

### File: `frontend/src/app/global-analysis/page.tsx`
```tsx
"use client";

import {
  Suspense,
  useEffect,
  useMemo,
  useState,
} from "react";

import { useRouter, useSearchParams } from "next/navigation";
import Link from "next/link";
import {
  createGlobalBatch,
  estimateGlobalBatch,
  getGlobalBatch,
  getGlobalCities,
} from "@/lib/api-client";

import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import { EnvironmentAssumptionsFields } from "@/components/simulation/environment-assumptions-fields";

import type {
  AnalysisResolution,
  ExecutionProfile,
  ExposureMatchMode,
  GlobalBatchCreate,
  GlobalBatchEstimate,
  GlobalCity,
} from "@/types/global-batch";
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS } from "@/lib/environment-assumptions";

type EstimateState = {
  requestKey: string;
  status: "loading" | "success" | "error";
  data: GlobalBatchEstimate | null;
};

const initialRequest: GlobalBatchCreate = {
  name: "Global climate adaptation analysis",
  city_ids: [],

  year: 2023,
  start_month: 1,
  end_month: 12,

  analysis_resolution: "representative",

  sample_days_per_month: 3,
  daily_stride_days: 1,

  execution_profile: "auto",
  resume_from_checkpoint: true,

  enable_heatwave_analysis: true,
  heatwave_temperature_threshold_c: 35,
  heatwave_minimum_consecutive_days: 3,

  representative_day: null,

  local_start_hour: 12,
  duration_minutes: 120,
  output_interval_minutes: 10,

  minimum_skin_improvement_c: 0.2,

  minimum_air_temperature_c: 30,
  minimum_solar_radiation_w_m2: 300,

  exposure_match_mode: "all",

  skin_threshold_c: 35,
  core_threshold_c: 38,

  environment_assumptions: DEFAULT_ENVIRONMENT_ASSUMPTIONS,

  person: {
    met: 2,
    body_mass_kg: 70,
    body_surface_area_m2: 1.8,
    initial_core_temperature_c: 36.8,
    initial_skin_temperature_c: 33.7,
    position: "standing",
  },

  control_material: {
    name: "Conventional clothing",
    clothing_insulation_clo: 0.5,
    clothing_area_factor: null,
    solar_reflectance: 0.3,
    solar_transmittance: 0,
    infrared_emissivity: 0.9,
    projected_solar_area_factor: 0.25,
  },

  rc_material: {
    name: "Radiative cooling clothing",
    clothing_insulation_clo: 0.4,
    clothing_area_factor: null,
    solar_reflectance: 0.92,
    solar_transmittance: 0,
    infrared_emissivity: 0.95,
    projected_solar_area_factor: 0.25,
  },
};


export default function GlobalAnalysisPage() {
  return (
    <Suspense
      fallback={
        <main className="min-h-screen bg-slate-950 p-10 text-slate-400">
          Loading…
        </main>
      }
    >
      <GlobalAnalysisForm />
    </Suspense>
  );
}


function GlobalAnalysisForm() {
  const router = useRouter();
  const sourceBatchId = useSearchParams().get("from");

  const [
    cities,
    setCities,
  ] = useState<GlobalCity[]>([]);

  const [
    request,
    setRequest,
  ] = useState<GlobalBatchCreate>(
    initialRequest,
  );

  const [
    loadingCities,
    setLoadingCities,
  ] = useState(true);

  const [
    estimateState,
    setEstimateState,
  ] = useState<EstimateState | null>(
    null,
  );

  const [
    submitting,
    setSubmitting,
  ] = useState(false);

  const [
    error,
    setError,
  ] = useState("");

  useEffect(() => {
    let disposed = false;

    async function loadCities() {
      setLoadingCities(true);
      setError("");

      try {
        const response =
          await getGlobalCities();

        if (disposed) {
          return;
        }

        setCities(response);

        if (sourceBatchId) {
          const source = await getGlobalBatch(sourceBatchId);
          if (disposed) return;
          setRequest({
            ...initialRequest,
            ...source.request,
            name: `${source.request.name} (copy)`,
          });
        } else {
          setRequest((current) => ({
            ...current,
            city_ids: response.map(
              (city) => city.id,
            ),
          }));
        }
      } catch (caughtError) {
        if (!disposed) {
          setError(
            getErrorMessage(
              caughtError,
              "Unable to load supported cities.",
            ),
          );
        }
      } finally {
        if (!disposed) {
          setLoadingCities(false);
        }
      }
    }

    void loadCities();

    return () => {
      disposed = true;
    };
  }, [sourceBatchId]);

  const canEstimate =
    request.city_ids.length > 0 &&
    request.start_month <= request.end_month;

  const estimateRequestKey =
    JSON.stringify(request);

  const estimate =
    canEstimate &&
    estimateState?.requestKey ===
      estimateRequestKey &&
    estimateState.status === "success"
      ? estimateState.data
      : null;

  const estimating =
    canEstimate &&
    estimateState?.requestKey ===
      estimateRequestKey &&
    estimateState.status === "loading";

  useEffect(() => {
    if (!canEstimate) {
      return;
    }

    let disposed = false;

    const timer = window.setTimeout(
      () => {
        if (disposed) {
          return;
        }

        setEstimateState({
          requestKey: estimateRequestKey,
          status: "loading",
          data: null,
        });

        void estimateGlobalBatch(request)
          .then((response) => {
            if (disposed) {
              return;
            }

            setEstimateState({
              requestKey: estimateRequestKey,
              status: "success",
              data: response,
            });
          })
          .catch(() => {
            if (disposed) {
              return;
            }

            setEstimateState({
              requestKey: estimateRequestKey,
              status: "error",
              data: null,
            });
          });
      },
      350,
    );

    return () => {
      disposed = true;
      window.clearTimeout(timer);
    };
  }, [
    canEstimate,
    estimateRequestKey,
    request,
  ]);

  const selectedCityCount =
    request.city_ids.length;

  const heatwaveAvailable =
    request.enable_heatwave_analysis &&
    request.analysis_resolution === "daily" &&
    request.daily_stride_days === 1;

  const cityGroups = useMemo(() => {
    const groups = new Map<
      string,
      GlobalCity[]
    >();

    for (const city of cities) {
      const existing =
        groups.get(city.country) ?? [];

      existing.push(city);
      groups.set(city.country, existing);
    }

    return Array.from(groups.entries())
      .sort(([first], [second]) =>
        first.localeCompare(second),
      )
      .map(([country, groupedCities]) => ({
        country,
        cities: groupedCities.sort(
          (first, second) =>
            first.name.localeCompare(
              second.name,
            ),
        ),
      }));
  }, [cities]);

  function updateAnalysisResolution(
    value: AnalysisResolution,
  ) {
    setRequest((current) => ({
      ...current,
      analysis_resolution: value,
    }));
  }

  function toggleCity(cityId: string) {
    setRequest((current) => {
      const selected =
        current.city_ids.includes(cityId);

      return {
        ...current,
        city_ids: selected
          ? current.city_ids.filter(
              (id) => id !== cityId,
            )
          : [
              ...current.city_ids,
              cityId,
            ],
      };
    });
  }

  function selectAllCities() {
    setRequest((current) => ({
      ...current,
      city_ids: cities.map(
        (city) => city.id,
      ),
    }));
  }

  function clearSelectedCities() {
    setRequest((current) => ({
      ...current,
      city_ids: [],
    }));
  }

  async function submitBatch() {
    const validationError =
      validateRequest(request);

    if (validationError) {
      setError(validationError);
      return;
    }

    try {
      setSubmitting(true);
      setError("");

      const batch =
        await createGlobalBatch(request);

      router.push(
        `/global-analysis/${batch.id}`,
      );
    } catch (caughtError) {
      setError(
        getErrorMessage(
          caughtError,
          "Unable to create the analysis batch.",
        ),
      );
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-8">
        <header className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <p className="text-sm font-medium text-cyan-400">
              Global Analysis
            </p>
            <h1 className="mt-2 text-3xl font-bold">
              Global Climate Adaptation Analysis
            </h1>
            <p className="mt-3 max-w-4xl leading-7 text-slate-400">
              Run representative-day or daily
              radiative-cooling analyses across
              multiple cities. Long-running jobs
              support monthly checkpoints,
              cooperative cancellation, queue
              selection, percentile analytics, and
              heatwave event analysis.
            </p>
          </div>
          <Link
            href="/global-analysis/batches"
            className="text-sm text-cyan-300 hover:underline"
          >
            View previous batches →
          </Link>
        </header>

        {error && (
          <div className="mt-6 rounded-xl border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">
            General Settings
          </h2>

          <div className="mt-5 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <TextField
              label="Batch Name"
              value={request.name}
              onChange={(name) =>
                setRequest((current) => ({
                  ...current,
                  name,
                }))
              }
            />

            <NumberField
              label="Historical Weather Year"
              value={request.year}
              min={1940}
              max={2100}
              onChange={(year) =>
                setRequest((current) => ({
                  ...current,
                  year,
                }))
              }
            />

            <NumberField
              label="Start Month"
              value={request.start_month}
              min={1}
              max={12}
              onChange={(startMonth) =>
                setRequest((current) => ({
                  ...current,
                  start_month: startMonth,
                }))
              }
            />

            <NumberField
              label="End Month"
              value={request.end_month}
              min={1}
              max={12}
              onChange={(endMonth) =>
                setRequest((current) => ({
                  ...current,
                  end_month: endMonth,
                }))
              }
            />

            <SelectField
              label="Analysis Resolution"
              value={
                request.analysis_resolution
              }
              options={[
                {
                  value: "representative",
                  label:
                    "Representative Days",
                },
                {
                  value: "daily",
                  label:
                    "Daily / Fixed Day Stride",
                },
              ]}
              onChange={(value) =>
                updateAnalysisResolution(
                  value as AnalysisResolution,
                )
              }
            />

            {request.analysis_resolution ===
            "representative" ? (
              <NumberField
                label="Sample Days per Month"
                value={
                  request.sample_days_per_month
                }
                min={1}
                max={7}
                onChange={(
                  sampleDaysPerMonth,
                ) =>
                  setRequest((current) => ({
                    ...current,
                    sample_days_per_month:
                      sampleDaysPerMonth,
                  }))
                }
              />
            ) : (
              <NumberField
                label="Daily Stride"
                value={
                  request.daily_stride_days
                }
                min={1}
                max={7}
                suffix="days"
                onChange={(dailyStrideDays) =>
                  setRequest((current) => ({
                    ...current,
                    daily_stride_days:
                      dailyStrideDays,
                  }))
                }
              />
            )}

            <SelectField
              label="Execution Profile"
              value={
                request.execution_profile
              }
              options={[
                {
                  value: "auto",
                  label: "Automatic",
                },
                {
                  value: "standard",
                  label: "Standard Queue",
                },
                {
                  value: "large",
                  label: "Large Job Queue",
                },
              ]}
              onChange={(value) =>
                setRequest((current) => ({
                  ...current,
                  execution_profile:
                    value as ExecutionProfile,
                }))
              }
            />

            <NumberField
              label="Local Start Hour"
              value={
                request.local_start_hour
              }
              min={0}
              max={23}
              onChange={(localStartHour) =>
                setRequest((current) => ({
                  ...current,
                  local_start_hour:
                    localStartHour,
                }))
              }
            />

            <NumberField
              label="Duration"
              value={
                request.duration_minutes
              }
              min={30}
              max={1440}
              step={10}
              suffix="minutes"
              onChange={(durationMinutes) =>
                setRequest((current) => ({
                  ...current,
                  duration_minutes:
                    durationMinutes,
                }))
              }
            />

            <NumberField
              label="Output Interval"
              value={
                request
                  .output_interval_minutes
              }
              min={1}
              max={60}
              suffix="minutes"
              onChange={(
                outputIntervalMinutes,
              ) =>
                setRequest((current) => ({
                  ...current,
                  output_interval_minutes:
                    outputIntervalMinutes,
                }))
              }
            />
          </div>

          <div className="mt-6">
            <CheckboxField
              label="Resume failed city tasks from monthly checkpoints"
              description="Previously completed months will not be recalculated when a failed city is retried."
              checked={
                request.resume_from_checkpoint
              }
              onChange={(checked) =>
                setRequest((current) => ({
                  ...current,
                  resume_from_checkpoint:
                    checked,
                }))
              }
            />
          </div>
        </section>

        <section className="mt-6 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">
            Exposure and Cooling Criteria
          </h2>

          <p className="mt-2 text-sm leading-6 text-slate-400">
            Samples that do not satisfy the
            exposure criteria are excluded from
            the climate adaptation rate.
          </p>

          <div className="mt-5 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <NumberField
              label="Minimum Average Cooling"
              value={
                request
                  .minimum_skin_improvement_c
              }
              min={-5}
              max={10}
              step={0.1}
              suffix="°C"
              onChange={(
                minimumSkinImprovementC,
              ) =>
                setRequest((current) => ({
                  ...current,
                  minimum_skin_improvement_c:
                    minimumSkinImprovementC,
                }))
              }
            />

            <NumberField
              label="Minimum Air Temperature"
              value={
                request
                  .minimum_air_temperature_c ??
                30
              }
              min={-50}
              max={70}
              step={0.5}
              suffix="°C"
              onChange={(
                minimumAirTemperatureC,
              ) =>
                setRequest((current) => ({
                  ...current,
                  minimum_air_temperature_c:
                    minimumAirTemperatureC,
                }))
              }
            />

            <NumberField
              label="Minimum Solar Radiation"
              value={
                request
                  .minimum_solar_radiation_w_m2 ??
                300
              }
              min={0}
              max={1500}
              step={10}
              suffix="W/m²"
              onChange={(
                minimumSolarRadiation,
              ) =>
                setRequest((current) => ({
                  ...current,
                  minimum_solar_radiation_w_m2:
                    minimumSolarRadiation,
                }))
              }
            />

            <SelectField
              label="Exposure Match Mode"
              value={
                request.exposure_match_mode
              }
              options={[
                {
                  value: "all",
                  label:
                    "All Criteria Must Match",
                },
                {
                  value: "any",
                  label:
                    "Any Criterion May Match",
                },
              ]}
              onChange={(value) =>
                setRequest((current) => ({
                  ...current,
                  exposure_match_mode:
                    value as ExposureMatchMode,
                }))
              }
            />

            <NumberField
              label="Skin Threshold (heat stress)"
              value={request.skin_threshold_c}
              min={30}
              max={42}
              step={0.1}
              suffix="°C"
              onChange={(skin_threshold_c) =>
                setRequest((current) => ({
                  ...current,
                  skin_threshold_c,
                }))
              }
            />

            <NumberField
              label="Core Threshold (heat stress)"
              value={request.core_threshold_c}
              min={36.5}
              max={41}
              step={0.1}
              suffix="°C"
              onChange={(core_threshold_c) =>
                setRequest((current) => ({
                  ...current,
                  core_threshold_c,
                }))
              }
            />
          </div>
        </section>

        <section className="mt-6 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h2 className="text-xl font-semibold">
                Heatwave Analysis
              </h2>

              <p className="mt-2 max-w-3xl text-sm leading-6 text-slate-400">
                Heatwave event detection requires
                daily resolution with a one-day
                stride. The temperature threshold
                is evaluated against each sampled
                day&apos;s maximum air temperature.
              </p>
            </div>

            <CheckboxField
              label="Enable heatwave analysis"
              checked={
                request.enable_heatwave_analysis
              }
              onChange={(checked) =>
                setRequest((current) => ({
                  ...current,
                  enable_heatwave_analysis:
                    checked,
                }))
              }
            />
          </div>

          <div className="mt-5 grid gap-5 md:grid-cols-2">
            <NumberField
              label="Heatwave Temperature Threshold"
              value={
                request
                  .heatwave_temperature_threshold_c
              }
              min={-20}
              max={70}
              step={0.5}
              suffix="°C"
              disabled={
                !request.enable_heatwave_analysis
              }
              onChange={(threshold) =>
                setRequest((current) => ({
                  ...current,
                  heatwave_temperature_threshold_c:
                    threshold,
                }))
              }
            />

            <NumberField
              label="Minimum Consecutive Days"
              value={
                request
                  .heatwave_minimum_consecutive_days
              }
              min={2}
              max={30}
              suffix="days"
              disabled={
                !request.enable_heatwave_analysis
              }
              onChange={(minimumDays) =>
                setRequest((current) => ({
                  ...current,
                  heatwave_minimum_consecutive_days:
                    minimumDays,
                }))
              }
            />
          </div>

          {request.enable_heatwave_analysis &&
            !heatwaveAvailable && (
              <div className="mt-5 rounded-lg border border-amber-800 bg-amber-950 p-4 text-sm text-amber-300">
                Heatwave event analysis will be
                unavailable unless Analysis
                Resolution is Daily and Daily
                Stride is 1.
              </div>
            )}
        </section>

        {/* Person */}
        <section className="mt-6 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">
            Person
          </h2>
          <p className="mt-1 text-sm text-slate-400">
            Applied to every sampled day in every
            city. Body mass sets the core and skin
            heat capacities.
          </p>
          <div className="mt-4">
            <PersonInputFields
              person={request.person}
              disabled={submitting}
              onChange={(person) =>
                setRequest((current) => ({
                  ...current,
                  person,
                }))
              }
            />
          </div>
        </section>

        {/* Environment Assumptions */}
        <div className="mt-6">
          <EnvironmentAssumptionsFields
            value={
              request.environment_assumptions ??
              DEFAULT_ENVIRONMENT_ASSUMPTIONS
            }
            disabled={submitting}
            onChange={(
              environment_assumptions,
            ) =>
              setRequest((current) => ({
                ...current,
                environment_assumptions,
              }))
            }
          />
        </div>

        <div className="mt-8 grid gap-6 lg:grid-cols-2">
          <section className="rounded-xl border border-slate-800 bg-slate-950/50 p-5">
            <h2 className="text-lg font-semibold">
              Control Clothing
            </h2>
            <div className="mt-4">
              <MaterialInputFields
                material={
                  request.control_material
                }
                showName
                enableLibrary
                disabled={submitting}
                onChange={(
                  control_material,
                ) =>
                  setRequest((current) => ({
                    ...current,
                    control_material,
                  }))
                }
              />
            </div>
          </section>

          <section className="rounded-xl border border-slate-800 bg-slate-950/50 p-5">
            <h2 className="text-lg font-semibold">
              Radiative Cooling Clothing
            </h2>
            <div className="mt-4">
              <MaterialInputFields
                material={request.rc_material}
                showName
                enableLibrary
                disabled={submitting}
                onChange={(rc_material) =>
                  setRequest((current) => ({
                    ...current,
                    rc_material,
                  }))
                }
              />
            </div>
          </section>
        </div>

        <section className="mt-6 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <h2 className="text-xl font-semibold">
                Cities
              </h2>

              <p className="mt-1 text-sm text-slate-400">
                {selectedCityCount} of{" "}
                {cities.length} cities selected
              </p>
            </div>

            <div className="flex gap-3">
              <button
                type="button"
                onClick={selectAllCities}
                disabled={
                  loadingCities ||
                  cities.length === 0
                }
                className="rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300 hover:bg-cyan-950 disabled:cursor-not-allowed disabled:opacity-50"
              >
                Select All
              </button>

              <button
                type="button"
                onClick={
                  clearSelectedCities
                }
                disabled={
                  selectedCityCount === 0
                }
                className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-300 hover:bg-slate-800 disabled:cursor-not-allowed disabled:opacity-50"
              >
                Clear
              </button>
            </div>
          </div>

          {loadingCities ? (
            <p className="mt-6 text-slate-400">
              Loading supported cities...
            </p>
          ) : (
            <div className="mt-6 space-y-6">
              {cityGroups.map((group) => (
                <div key={group.country}>
                  <h3 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">
                    {group.country}
                  </h3>

                  <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
                    {group.cities.map(
                      (city) => {
                        const selected =
                          request.city_ids.includes(
                            city.id,
                          );

                        return (
                          <button
                            key={city.id}
                            type="button"
                            aria-pressed={
                              selected
                            }
                            onClick={() =>
                              toggleCity(
                                city.id,
                              )
                            }
                            className={[
                              "rounded-xl border p-4 text-left transition",
                              selected
                                ? "border-cyan-400 bg-cyan-950 shadow-sm shadow-cyan-950"
                                : "border-slate-700 bg-slate-950 hover:border-slate-500",
                            ].join(" ")}
                          >
                            <div className="flex items-start justify-between gap-3">
                              <div>
                                <p className="font-medium">
                                  {city.name}
                                </p>

                                <p className="mt-1 text-xs text-slate-400">
                                  {
                                    city.climate_type
                                  }
                                </p>
                              </div>

                              <span
                                className={[
                                  "mt-1 h-4 w-4 rounded-full border",
                                  selected
                                    ? "border-cyan-300 bg-cyan-400"
                                    : "border-slate-600",
                                ].join(" ")}
                              />
                            </div>

                            <p className="mt-3 text-xs text-slate-500">
                              {city.latitude.toFixed(
                                2,
                              )}
                              ,{" "}
                              {city.longitude.toFixed(
                                2,
                              )}
                            </p>
                          </button>
                        );
                      },
                    )}
                  </div>
                </div>
              ))}
            </div>
          )}
        </section>

        <section className="mt-6 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">
            Workload Estimate
          </h2>
          {!canEstimate ? (
            <p className="mt-4 text-slate-400">
              {request.city_ids.length === 0
                ? "Select at least one city to calculate the workload."
                : "Start month must be less than or equal to end month."}
            </p>
          ) : estimating ? (
            <p className="mt-4 text-slate-400">
              Calculating workload...
            </p>
          ) : estimate ? (
            <div className="mt-5 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
              <EstimateMetric
                label="Cities"
                value={String(
                  estimate.city_count,
                )}
              />

              <EstimateMetric
                label="Samples per City"
                value={String(
                  estimate.samples_per_city,
                )}
              />

              <EstimateMetric
                label="Total Samples"
                value={String(
                  estimate.total_samples,
                )}
              />

              <EstimateMetric
                label="Thermal Simulations"
                value={String(
                  estimate.thermal_simulation_count,
                )}
              />

              <EstimateMetric
                label="Weather Requests"
                value={String(
                  estimate.estimated_weather_requests,
                )}
              />

              <EstimateMetric
                label="Resolved Profile"
                value={formatLabel(
                  estimate.resolved_execution_profile,
                )}
              />

              <EstimateMetric
                label="Celery Queue"
                value={
                  estimate.resolved_queue
                }
              />

              <EstimateMetric
                label="Monthly Checkpoints"
                value={
                  `${estimate.checkpoint_count_per_city}` +
                  " per city"
                }
              />

              <EstimateMetric
                label="Heatwave Analysis"
                value={
                  estimate.heatwave_analysis_available
                    ? "Available"
                    : "Unavailable"
                }
              />
            </div>
          ) : estimateState?.status ===
            "error" ? (
            <p className="mt-4 text-amber-300">
              Unable to calculate the workload
              estimate.
            </p>
          ) : (
            <p className="mt-4 text-slate-400">
              Preparing workload estimate...
            </p>
          )}
        </section>

        <div className="mt-8 flex flex-wrap items-center justify-between gap-4">
          <p className="text-sm text-slate-400">
            Selected cities:{" "}
            <strong className="text-white">
              {selectedCityCount}
            </strong>
          </p>

          <button
            type="button"
            onClick={submitBatch}
            disabled={
              submitting ||
              loadingCities ||
              selectedCityCount === 0
            }
            className="rounded-lg bg-cyan-400 px-6 py-3 font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {submitting
              ? "Submitting Analysis..."
              : "Start Global Analysis"}
          </button>
        </div>
      </div>
    </main>
  );
}


function validateRequest(
  request: GlobalBatchCreate,
): string | null {
  if (!request.name.trim()) {
    return "Enter a batch name.";
  }

  if (request.city_ids.length === 0) {
    return "Select at least one city.";
  }

  if (request.city_ids.length > 100) {
    return "A batch supports at most 100 cities.";
  }

  if (
    request.start_month >
    request.end_month
  ) {
    return (
      "Start month must be less than " +
      "or equal to end month."
    );
  }

  if (
    request.output_interval_minutes >
    request.duration_minutes
  ) {
    return (
      "Output interval cannot exceed " +
      "the simulation duration."
    );
  }

  if (
    request.local_start_hour * 60 +
      request.duration_minutes >
    48 * 60
  ) {
    return "The exposure window must end within the following day.";
  }

  if (
    request.person.initial_skin_temperature_c >
    request.person.initial_core_temperature_c
  ) {
    return "Initial skin temperature should not exceed initial core temperature.";
  }

  if (
    request.enable_heatwave_analysis &&
    request.heatwave_minimum_consecutive_days < 2
  ) {
    return "A heatwave needs at least two consecutive days.";
  }

  return null;
}


function TextField({
  label,
  value,
  onChange,
}: {
  label: string;
  value: string;
  onChange: (value: string) => void;
}) {
  return (
    <label>
      <span className="mb-2 block text-sm text-slate-300">
        {label}
      </span>

      <input
        type="text"
        value={value}
        onChange={(event) =>
          onChange(event.target.value)
        }
        className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 outline-none focus:border-cyan-500"
      />
    </label>
  );
}


function NumberField({
  label,
  value,
  min,
  max,
  step = 1,
  suffix,
  disabled = false,
  onChange,
}: {
  label: string;
  value: number;
  min?: number;
  max?: number;
  step?: number;
  suffix?: string;
  disabled?: boolean;
  onChange: (value: number) => void;
}) {
  return (
    <label>
      <span className="mb-2 block text-sm text-slate-300">
        {label}
      </span>

      <div className="relative">
        <input
          type="number"
          value={value}
          min={min}
          max={max}
          step={step}
          disabled={disabled}
          onChange={(event) => {
            const parsed = Number(
              event.target.value,
            );

            if (Number.isFinite(parsed)) {
              onChange(parsed);
            }
          }}
          className={[
            "w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 outline-none focus:border-cyan-500",
            suffix ? "pr-20" : "",
            disabled
              ? "cursor-not-allowed opacity-50"
              : "",
          ].join(" ")}
        />

        {suffix && (
          <span className="pointer-events-none absolute inset-y-0 right-3 flex items-center text-xs text-slate-500">
            {suffix}
          </span>
        )}
      </div>
    </label>
  );
}


function SelectField({
  label,
  value,
  options,
  onChange,
}: {
  label: string;
  value: string;
  options: Array<{
    value: string;
    label: string;
  }>;
  onChange: (value: string) => void;
}) {
  return (
    <label>
      <span className="mb-2 block text-sm text-slate-300">
        {label}
      </span>

      <select
        value={value}
        onChange={(event) =>
          onChange(event.target.value)
        }
        className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 outline-none focus:border-cyan-500"
      >
        {options.map((option) => (
          <option
            key={option.value}
            value={option.value}
          >
            {option.label}
          </option>
        ))}
      </select>
    </label>
  );
}


function CheckboxField({
  label,
  description,
  checked,
  onChange,
}: {
  label: string;
  description?: string;
  checked: boolean;
  onChange: (checked: boolean) => void;
}) {
  return (
    <label className="flex cursor-pointer items-start gap-3">
      <input
        type="checkbox"
        checked={checked}
        onChange={(event) =>
          onChange(event.target.checked)
        }
        className="mt-1 h-4 w-4 accent-cyan-400"
      />

      <span>
        <span className="block text-sm text-slate-200">
          {label}
        </span>

        {description && (
          <span className="mt-1 block max-w-xl text-xs leading-5 text-slate-500">
            {description}
          </span>
        )}
      </span>
    </label>
  );
}


function EstimateMetric({
  label,
  value,
}: {
  label: string;
  value: string;
}) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
      <p className="text-xs uppercase tracking-wide text-slate-500">
        {label}
      </p>

      <p className="mt-2 wrap-break-word font-semibold text-cyan-300">
        {value}
      </p>
    </div>
  );
}


function formatLabel(value: string): string {
  return value
    .split("_")
    .map(
      (word) =>
        word.charAt(0).toUpperCase() +
        word.slice(1),
    )
    .join(" ");
}


function getErrorMessage(
  error: unknown,
  fallback: string,
): string {
  return error instanceof Error
    ? error.message
    : fallback;
}
```

### File: `frontend/src/app/globals.css`
```css
@import "tailwindcss";

:root {
  --background: #ffffff;
  --foreground: #171717;
}

@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --font-sans: var(--font-geist-sans);
  --font-mono: var(--font-geist-mono);
}

@media (prefers-color-scheme: dark) {
  :root {
    --background: #0a0a0a;
    --foreground: #ededed;
  }
}

body {
  background: var(--background);
  color: var(--foreground);
  font-family: Arial, Helvetica, sans-serif;
}

```

### File: `frontend/src/app/layout.tsx`
```tsx
import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";

import { NavBar } from "@/components/layout/NavBar";

import "./globals.css";
import "maplibre-gl/dist/maplibre-gl.css";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title:
    "Global Radiative Cooling Clothing Climate Adaptation Simulation Platform",
  description:
    "A platform for evaluating radiative cooling clothing under global climate conditions.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${geistSans.variable} ${geistMono.variable} h-full antialiased`}
    >
      <body
        suppressHydrationWarning
        className="flex min-h-full flex-col"
      >
        <NavBar />

        <main className="flex-1">
          {children}
        </main>
      </body>
    </html>
  );
}
```

### File: `frontend/src/app/materials/[materialId]/page.tsx`
```tsx
"use client";

import {
  useEffect,
  useState,
} from "react";
import { useParams } from "next/navigation";

import Link from "next/link";
import { getMaterial, getSimulationJobs, uploadMaterialSpectrum } from "@/lib/api-client";
import type { SimulationJob } from "@/types/simulation";
import type {
  Material,
} from "@/types/material";
import { MaterialHeader } from "@/components/materials/material-header";
import { SpectrumBandPanel } from "@/components/materials/spectrum-band-panel";

type SpectrumType =
  | "solar_reflectance"
  | "solar_transmittance"
  | "mir_emissivity"
  | "mir_transmittance";

export default function MaterialDetailPage() {
  const parameters =
    useParams<{ materialId: string }>();

  const materialId = parameters.materialId;

  return (
    <MaterialDetailContent
      key={materialId}
      materialId={materialId}
    />
  );
}

function MaterialDetailContent({
  materialId,
}: {
  materialId: string;
}) {
  const [material, setMaterial] =
    useState<Material | null>(null);

  const [file, setFile] =
    useState<File | null>(null);

  const [spectrumType, setSpectrumType] =
    useState<SpectrumType>(
      "mir_emissivity",
    );

  const [message, setMessage] =
    useState("");

  const [error, setError] =
    useState("");

  const [loading, setLoading] =
    useState(true);

  const [uploading, setUploading] =
    useState(false);

  useEffect(() => {
    let ignore = false;

    getMaterial(materialId)
      .then((response) => {
        if (!ignore) {
          setMaterial(response);
        }
      })
      .catch((caughtError: unknown) => {
        if (!ignore) {
          setError(
            caughtError instanceof Error
              ? caughtError.message
              : "Loading material failed",
          );
        }
      })
      .finally(() => {
        if (!ignore) {
          setLoading(false);
        }
      });

    return () => {

      ignore = true;
    };
  }, [materialId]);

  async function handleUpload() {
    const latestVersion =
      material?.versions.at(-1);

    if (!file || !latestVersion) {
      return;
    }

    setUploading(true);
    setMessage("");
    setError("");

    try {
      await uploadMaterialSpectrum(
        latestVersion.id,
        spectrumType,
        file,
      );

      const refreshedMaterial =
        await getMaterial(materialId);

      setMaterial(refreshedMaterial);
      setFile(null);
      setMessage("Spectrum uploaded successfully");
    } catch (caughtError) {
      setError(
        caughtError instanceof Error
          ? caughtError.message
          : "Upload failed",
      );
    } finally {
      setUploading(false);
    }
  }

  if (loading) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        Loading material…
      </main>
    );
  }

  if (error && !material) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
          {error}
        </div>
      </main>
    );
  }

  if (!material) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        Material not found
      </main>
    );
  }

  const latestVersion =
    material.versions.at(-1);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl px-6 py-10">
        <MaterialHeader material={material} onUpdated={setMaterial} />

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        {message && (
          <div className="mt-6 rounded-lg border border-emerald-900 bg-emerald-950 p-4 text-emerald-300">
            {message}
          </div>
        )}

        <section className="mt-8 space-y-5">
          {material.versions.map(
            (version) => (
              <article
                key={version.id}
                className="rounded-2xl border border-slate-800 bg-slate-900 p-6"
              >
                <div className="flex flex-wrap items-center justify-between gap-4">
                  <h2 className="text-xl font-semibold">
                    Version{" "}
                    {version.version_number}
                  </h2>

                  <span className="rounded-full bg-slate-800 px-3 py-1 text-xs text-slate-300">
                    {version.mode}
                  </span>
                </div>

                <div className="mt-4 grid gap-4 sm:grid-cols-2 md:grid-cols-5">
                  <Metric
                    label="solar reflectance"
                    value={
                      version.solar_reflectance
                    }
                  />

                  <Metric
                    label="infrared emissivity"
                    value={
                      version.infrared_emissivity
                    }
                  />

                  <Metric
                    label="infrared transmittance"
                    value={
                      version.infrared_transmittance
                    }
                  />

                  <Metric
                    label="clothing insulation"
                    value={
                      version.clothing_insulation_clo
                    }
                    unit="clo"
                  />

                  <Metric
                    label="clothing area factor"
                    value={version.clothing_area_factor}
                    fallback="Derived from clo"
                  />

                  <Metric
                    label="evaporative resistance"
                    value={version.evaporative_resistance_m2pa_w}
                    unit="m²·Pa/W"
                    fallback="Derived from clo"
                    digits={1}
                  />
                  <Metric
                    label="IR emissivity, 8–13 µm"
                    value={version.infrared_emissivity_window}
                    fallback="Gray"
                  />
                  <Metric
                    label="IR emissivity, ground-facing"
                    value={version.infrared_emissivity_ground_facing}
                    fallback="Uniform"
                  />
                </div>

                <div className="mt-5">
                  <p className="text-sm text-slate-400">
                    Spectra uploaded:
                    {version.spectra.length}
                  </p>

                  {version.spectra.length >
                    0 && (
                    <ul className="mt-3 space-y-2">
                      {version.spectra.map(
                        (spectrum) => (
                          <li
                            key={spectrum.id}
                            className="rounded-lg bg-slate-950 px-4 py-3 text-sm text-slate-300"
                          >
                            <span className="font-medium text-cyan-300">
                              {
                                spectrum.spectrum_type
                              }
                            </span>

                            <span className="ml-3 text-slate-500">
                              {
                                spectrum.point_count
                              }{" "}
                              data points
                            </span>

                            <span className="ml-3 text-slate-500">
                              {
                                spectrum.minimum_wavelength_um
                              }
                              –
                              {
                                spectrum.maximum_wavelength_um
                              }{" "}
                              μm
                            </span>
                            {spectrum.spectrum_type === "mir_emissivity" && (
                              <SpectrumBandPanel
                                materialId={material.id}
                                versionId={version.id}
                                versionNumber={version.version_number}
                              />
                            )}
                          </li>
                        ),
                      )}
                    </ul>
                  )}
                </div>
                <ProvenanceTable sources={version.parameter_sources ?? null} />
                <LinkedSimulations versionId={version.id} />
              </article>
            ),
          )}
        </section>

        {latestVersion && (
          <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">
              Upload Version{" "}
              {latestVersion.version_number}{" "}
              Spectra
            </h2>

            <p className="mt-2 text-sm text-slate-400">
              CSV must contain
              wavelength_um and value
              two columns.
            </p>

            <div className="mt-5 flex flex-wrap gap-4">
              <select
                value={spectrumType}
                disabled={uploading}
                onChange={(event) =>
                  setSpectrumType(
                    event.target
                      .value as SpectrumType,
                  )
                }
                className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 disabled:opacity-50"
              >
                <option value="solar_reflectance">
                  Solar Reflectance Spectra
                </option>

                <option value="solar_transmittance">
                  Solar Transmittance Spectra
                </option>

                <option value="mir_emissivity">
                  Infrared Emissivity Spectra
                </option>

                <option value="mir_transmittance">
                  Infrared Transmittance Spectra
                </option>
              </select>

              <input
                key={
                  file?.name ??
                  "empty-file-input"
                }
                type="file"
                accept=".csv,text/csv"
                disabled={uploading}
                onChange={(event) => {
                  setFile(
                    event.target.files?.[0] ??
                      null,
                  );
                  setMessage("");
                  setError("");
                }}
                className="rounded-lg border border-slate-700 p-2 disabled:opacity-50"
              />

              <button
                type="button"
                onClick={handleUpload}
                disabled={!file || uploading}
                className="rounded-lg bg-cyan-400 px-5 py-2 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50"
              >
                {uploading
                  ? "Uploading…"
                  : "Upload"}
              </button>
            </div>

            {file && (
              <p className="mt-4 text-sm text-slate-400">
                File selected: {file.name}
              </p>
            )}
          </section>
        )}
      </div>
    </main>
  );
}

function Metric({
  label,
  value,
  unit,
  fallback = "—",
  digits = 3,
}: {
  label: string;
  value: number | null | undefined;
  unit?: string;
  fallback?: string;
  digits?: number;
}) {
  const hasValue = typeof value === "number" && Number.isFinite(value);

  return (
    <div className="rounded-lg bg-slate-950 p-4">
      <p className="text-sm text-slate-400">{label}</p>

      <p className="mt-1 text-xl font-semibold text-cyan-300">
        {hasValue ? value.toFixed(digits) : fallback}

        {hasValue && unit && (
          <span className="ml-1 text-sm font-normal text-slate-400">{unit}</span>
        )}
      </p>
    </div>
  );
}

function ProvenanceTable({
  sources,
}: {
  sources: Record<string, { source_type: string; reference?: string | null; note?: string | null }> | null;
}) {
  const entries = Object.entries(sources ?? {});

  if (entries.length === 0) {
    return (
      <p className="mt-5 text-sm text-slate-500">
        No per-parameter provenance recorded for this version.
      </p>
    );
  }

  return (
    <div className="mt-5">
      <p className="text-sm text-slate-400">Parameter provenance</p>
      <table className="mt-2 w-full text-left text-sm">
        <tbody>
          {entries.map(([field, source]) => (
            <tr key={field} className="border-t border-slate-800">
              <td className="py-2 pr-4 font-mono text-slate-300">{field}</td>
              <td className="py-2 pr-4 text-cyan-300">{source.source_type}</td>
              <td className="py-2 text-slate-400">{source.reference ?? "—"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

function LinkedSimulations({ versionId }: { versionId: string }) {
  const [jobs, setJobs] = useState<SimulationJob[] | null>(null);

  useEffect(() => {
    let ignore = false;

    getSimulationJobs(10, 0, versionId)
      .then((response) => {
        if (!ignore) setJobs(response.items);
      })
      .catch(() => {
        if (!ignore) setJobs([]);
      });

    return () => {
      ignore = true;
    };
  }, [versionId]);

  if (jobs === null || jobs.length === 0) {
    return null;
  }

  return (
    <div className="mt-5">
      <p className="text-sm text-slate-400">Recent simulations using this version</p>
      <ul className="mt-2 flex flex-wrap gap-2">
        {jobs.map((job) => (
          <li key={job.id}>
            <Link
              href={`/simulations/${job.id}`}
              className="rounded-full border border-slate-700 px-3 py-1 font-mono text-xs text-cyan-300 hover:bg-slate-800"
            >
              {job.id.slice(0, 8)} · {job.city_id} · {job.status}
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
```

### File: `frontend/src/app/materials/[materialId]/versions/new/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import { type FormEvent, useEffect, useState } from "react";

import { MaterialVersionFields } from "@/components/materials/material-version-fields";
import { ProvenanceEditor } from "@/components/materials/provenance-editor";
import { createMaterialVersion, getMaterial } from "@/lib/api-client";
import type { Material, MaterialVersion, MaterialVersionInput } from "@/types/material";

/** Pre-fill from an existing version. Deprecated fields are not copied. */
function versionToInput(version: MaterialVersion): MaterialVersionInput {
  return {
    mode: version.mode,
    clothing_insulation_clo: version.clothing_insulation_clo,
    clothing_area_factor: version.clothing_area_factor ?? null,
    evaporative_resistance_m2pa_w: version.evaporative_resistance_m2pa_w,
    solar_reflectance: version.solar_reflectance,
    solar_transmittance: version.solar_transmittance,
    infrared_emissivity: version.infrared_emissivity,
    infrared_transmittance: version.infrared_transmittance,
    projected_solar_area_factor: version.projected_solar_area_factor,
    areal_density_g_m2: version.areal_density_g_m2,
    specific_heat_j_kgk: version.specific_heat_j_kgk,
    source_type: version.source_type,
    source_reference: version.source_reference,
    notes: null,
    parameter_sources: version.parameter_sources ?? null,
    infrared_emissivity_window: version.infrared_emissivity_window ?? null,
    infrared_emissivity_ground_facing: version.infrared_emissivity_ground_facing ?? null,
  };
}

export default function NewMaterialVersionPage() {
  const { materialId } = useParams<{ materialId: string }>();
  return <NewVersionContent key={materialId} materialId={materialId} />;
}

function NewVersionContent({ materialId }: { materialId: string }) {
  const router = useRouter();
  const [material, setMaterial] = useState<Material | null>(null);
  const [draft, setDraft] = useState<MaterialVersionInput | null>(null);
  const [loadError, setLoadError] = useState("");
  const [error, setError] = useState("");
  const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    let ignore = false;

    getMaterial(materialId)
      .then((response) => {
        if (ignore) return;
        const latest = response.versions.at(-1);
        setMaterial(response);
        if (latest) {
          let next = versionToInput(latest);
          const query = new URLSearchParams(window.location.search);
          const irWindow = Number(query.get("ir_window"));
          const irBroadband = Number(query.get("ir_broadband"));
          if (query.has("ir_window") && Number.isFinite(irWindow) && Number.isFinite(irBroadband)) {
            const reference =
              `Planck-weighted band average of the mir_emissivity spectrum of v${query.get("from_version")} ` +
              `at ${query.get("t")} K`;
            next = {
              ...next,
              infrared_emissivity_window: irWindow,
              infrared_emissivity: irBroadband,
              notes: `Band emissivities derived from the uploaded spectrum (${reference}).`,
              parameter_sources: {
                ...(next.parameter_sources ?? {}),
                infrared_emissivity_window: { source_type: "derived", reference },
                infrared_emissivity: { source_type: "derived", reference },
              },
            };
          }
          setDraft(next);
        }
      })
      .catch((caught: unknown) => {
        if (!ignore) {
          setLoadError(caught instanceof Error ? caught.message : "Failed to load material");
        }
      });

    return () => {
      ignore = true;
    };
  }, [materialId]);

  function update<K extends keyof MaterialVersionInput>(field: K, value: MaterialVersionInput[K]) {
    setDraft((current) => (current ? { ...current, [field]: value } : current));
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!draft || submitting) return;

    setSubmitting(true);
    setError("");

    try {
      await createMaterialVersion(materialId, draft);
      router.push(`/materials/${materialId}`);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Failed to create version");
      setSubmitting(false);
    }
  }

  if (loadError) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{loadError}</div>
      </main>
    );
  }

  if (!material || !draft) {
    return <main className="min-h-screen bg-slate-950 p-10 text-white">Loading material…</main>;
  }

  const base = material.versions.at(-1);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-4xl px-6 py-10">
        <nav className="mb-4 flex items-center gap-2 text-sm text-slate-400">
          <Link href="/materials" className="hover:text-slate-100">Materials</Link>
          <span>/</span>
          <Link href={`/materials/${material.id}`} className="hover:text-slate-100">{material.name}</Link>
          <span>/</span>
          <span className="text-slate-200">New version</span>
        </nav>

        <h1 className="text-3xl font-bold">New Version of {material.name}</h1>
        <p className="mt-3 text-slate-400">
          Pre-filled from v{base?.version_number}. Existing versions are immutable because
          simulations reference them; saving creates v{(base?.version_number ?? 0) + 1}.
          Spectra are not copied.
        </p>

        <form onSubmit={handleSubmit} className="mt-8 space-y-8">
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Physical Parameters</h2>
            <div className="mt-5">
              <MaterialVersionFields value={draft} disabled={submitting} onChange={update} />
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Source</h2>
            <div className="mt-5 grid gap-5 md:grid-cols-2">
              <label className="block">
                <span className="mb-2 block text-sm text-slate-300">Source Type</span>
                <input
                  value={draft.source_type}
                  maxLength={50}
                  disabled={submitting}
                  onChange={(event) => update("source_type", event.target.value)}
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 disabled:opacity-50"
                />
              </label>
              <label className="block">
                <span className="mb-2 block text-sm text-slate-300">Source Reference</span>
                <input
                  value={draft.source_reference ?? ""}
                  disabled={submitting}
                  onChange={(event) => update("source_reference", event.target.value || null)}
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 disabled:opacity-50"
                />
              </label>
              <label className="block md:col-span-2">
                <span className="mb-2 block text-sm text-slate-300">Notes (what changed and why)</span>
                <textarea
                  rows={3}
                  value={draft.notes ?? ""}
                  disabled={submitting}
                  onChange={(event) => update("notes", event.target.value || null)}
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 disabled:opacity-50"
                />
              </label>
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Parameter Provenance</h2>
            <p className="mt-2 text-sm text-slate-400">
              Copied from v{base?.version_number}. Update the entries for values you changed.
            </p>
            <div className="mt-5">
              <ProvenanceEditor
                sources={draft.parameter_sources ?? null}
                values={draft}
                disabled={submitting}
                onChange={(sources) => update("parameter_sources", sources)}
              />
            </div>
          </section>

          {error && (
            <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
              {error}
            </div>
          )}

          <button
            type="submit"
            disabled={submitting}
            className="rounded-lg bg-cyan-400 px-7 py-3 font-semibold text-slate-950 disabled:opacity-50"
          >
            {submitting ? "Creating version…" : "Create Version"}
          </button>
        </form>
      </div>
    </main>
  );
}
```

### File: `frontend/src/app/materials/new/page.tsx`
```tsx
"use client";

import { type FormEvent, useState } from "react";
import { useRouter } from "next/navigation";
import {ProvenanceEditor} from "@/components/materials/provenance-editor";
import { createMaterial } from "@/lib/api-client";
import type { MaterialCreate, MaterialVersionInput } from "@/types/material";
import { MaterialVersionFields } from "@/components/materials/material-version-fields";


const initialMaterial: MaterialCreate = {
  name: "",
  slug: "",
  description: "",
  institution: "",
  initial_version: {
    mode: "opaque_emitter",
    clothing_insulation_clo: 0.4,
    clothing_area_factor: null,
    evaporative_resistance_m2pa_w: 18,
    solar_reflectance: 0.92,
    solar_transmittance: 0,
    infrared_emissivity: 0.95,
    infrared_transmittance: 0,
    projected_solar_area_factor: 0.25,
    areal_density_g_m2: 150,
    specific_heat_j_kgk: 1300,
    source_type: "manual",
    source_reference: "",
    notes: "",
  },
};


export default function NewMaterialPage() {
  const router = useRouter();

  const [material, setMaterial] =
    useState(initialMaterial);

  const [loading, setLoading] =
    useState(false);

  const [error, setError] =
    useState("");

  async function handleSubmit(
    event: FormEvent,
  ) {
    event.preventDefault();
    setLoading(true);
    setError("");

    try {
      const created =
        await createMaterial(material);

      router.push(
        `/materials/${created.id}`,
      );
    } catch (caughtError) {
      setError(
        caughtError instanceof Error
          ? caughtError.message
          : "Failed to load materials.",
      );
    } finally {
      setLoading(false);
    }
  }

  function updateVersion<K extends keyof MaterialVersionInput>(
    field: K,
    value: MaterialVersionInput[K],
  ) {
    setMaterial({
      ...material,
      initial_version: { ...material.initial_version, [field]: value },
    });
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-4xl px-6 py-10">
        <h1 className="text-3xl font-bold">
          New Material
        </h1>

        <form
          onSubmit={handleSubmit}
          className="mt-8 space-y-8"
        >
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">
              Basic Information
            </h2>

            <div className="mt-5 grid gap-5 md:grid-cols-2">
              <TextInput
                label="Material Name"
                value={material.name}
                onChange={(value) =>
                  setMaterial({
                    ...material,
                    name: value,
                  })
                }
              />

              <TextInput
                label="Slug"
                value={material.slug}
                onChange={(value) =>
                  setMaterial({
                    ...material,
                    slug: value
                      .toLowerCase()
                      .replace(
                        /[^a-z0-9]+/g,
                        "-",
                      )
                      .replace(/^-|-$/g, ""),
                  })
                }
              />

              <TextInput
                label="Institution"
                value={
                  material.institution ?? ""
                }
                onChange={(value) =>
                  setMaterial({
                    ...material,
                    institution: value,
                  })
                }
              />

              <TextInput
                label="Source Reference"
                value={
                  material.initial_version
                    .source_reference ?? ""
                }
                onChange={(value) =>
                  updateVersion(
                    "source_reference",
                    value,
                  )
                }
              />
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">
              Initial Physical Parameters
            </h2>
            <div className="mt-5">
              <MaterialVersionFields
                value={material.initial_version}
                disabled={loading}
                onChange={updateVersion}
              />
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Parameter Provenance</h2>
            <p className="mt-2 text-sm text-slate-400">
              Record where each value came from. Provenance travels with the
              version into every simulation that references it.
            </p>
            <div className="mt-5">
              <ProvenanceEditor
                sources={material.initial_version.parameter_sources ?? null}
                values={material.initial_version}
                disabled={loading}
                onChange={(sources) => updateVersion("parameter_sources", sources)}
              />
            </div>
          </section>

          {error && (
            <div className="rounded-lg bg-red-950 p-4 text-red-300">
              {error}
            </div>
          )}

          <button
            type="submit"
            disabled={loading}
            className="rounded-lg bg-cyan-400 px-7 py-3 font-semibold text-slate-950 disabled:opacity-50"
          >
            {loading
              ? "Creating Material…"
              : "Create Material"}
          </button>
        </form>
      </div>
    </main>
  );
}


function TextInput({
  label,
  value,
  onChange,
}: {
  label: string;
  value: string;
  onChange: (value: string) => void;
}) {
  return (
    <label>
      <span className="mb-2 block text-sm text-slate-300">
        {label}
      </span>

      <input
        required
        value={value}
        onChange={(event) =>
          onChange(event.target.value)
        }
        className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2"
      />
    </label>
  );
}

```

### File: `frontend/src/app/materials/page.tsx`
```tsx
"use client";

import Link from "next/link";
import {
  FormEvent,
  useEffect,
  useState,
} from "react";

import { getMaterials } from "@/lib/api-client";
import type {
  MaterialListItem,
} from "@/types/material";

export default function MaterialsPage() {
  const [materials, setMaterials] =
    useState<MaterialListItem[]>([]);

  const [search, setSearch] =
    useState("");

  const [loading, setLoading] =
    useState(true);

  const [error, setError] =
    useState("");

  useEffect(() => {
    let ignore = false;

    getMaterials()
      .then((response) => {
        if (!ignore) {
          setMaterials(response.items);
        }
      })
      .catch((caughtError: unknown) => {
        if (!ignore) {
          setError(
            caughtError instanceof Error
              ? caughtError.message
              : "Failed to load materials.",
          );
        }
      })
      .finally(() => {
        if (!ignore) {
          setLoading(false);
        }
      });

    return () => {
      ignore = true;
    };
  }, []);

  const [includeArchived, setIncludeArchived] = useState(false);

  async function reload(nextSearch: string, nextIncludeArchived: boolean) {
    setLoading(true);
    setError("");

    try {
      const response = await getMaterials(nextSearch, nextIncludeArchived);
      setMaterials(response.items);
    } catch (caughtError) {
      setError(caughtError instanceof Error ? caughtError.message : "Failed to load materials.");
    } finally {
      setLoading(false);
    }
  }

  async function handleSearchSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    await reload(search, includeArchived);
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">
              Material Database
            </p>

            <h1 className="mt-2 text-3xl font-bold">
              Radiative Cooling Materials
            </h1>
          </div>

          <Link
            href="/materials/new"
            className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950"
          >
            New materials
          </Link>
        </header>

        <form
          className="mt-8 flex gap-3"
          onSubmit={handleSearchSubmit}
        >
          <input
            value={search}
            onChange={(event) =>
              setSearch(event.target.value)
            }
            placeholder="Search materials"
            className="max-w-md flex-1 rounded-lg border border-slate-700 bg-slate-900 px-4 py-2"
          />

          <button
            type="submit"
            disabled={loading}
            className="rounded-lg border border-slate-700 px-5 py-2 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? "Loading…" : "Search"}
          </button>
          <label className="flex items-center gap-2 text-sm text-slate-300">
            <input
              type="checkbox"
              checked={includeArchived}
              disabled={loading}
              onChange={(event) => {
                setIncludeArchived(event.target.checked);
                void reload(search, event.target.checked);
              }}
              className="h-4 w-4 accent-cyan-400"
            />
            Show archived
          </label>
        </form>

        {error && (
          <div className="mt-6 rounded-lg bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left">
            <thead className="bg-slate-900 text-sm text-slate-400">
              <tr>
                <th className="px-5 py-4">
                  Material
                </th>
                <th className="px-5 py-4">
                  Institution
                </th>
                <th className="px-5 py-4">
                  Latest Version
                </th>
                <th className="px-5 py-4">
                  Created At
                </th>
              </tr>
            </thead>

            <tbody>
              {materials.map((material) => (
                <tr
                  key={material.id}
                  className="border-t border-slate-800 bg-slate-950"
                >
                  <td className="px-5 py-4">
                    <Link
                      href={`/materials/${material.id}`}
                      className="font-medium text-cyan-300 hover:underline"
                    >
                      {material.name}
                    </Link>
                    {material.is_archived && (
                      <span className="ml-2 rounded-full bg-slate-800 px-2 py-0.5 text-xs text-slate-400">
                        archived
                      </span>
                    )}
                    
                    <p className="mt-1 text-xs text-slate-500">
                      {material.slug}
                    </p>
                  </td>

                  <td className="px-5 py-4 text-slate-300">
                    {material.institution ?? "—"}
                  </td>

                  <td className="px-5 py-4">
                    {material.latest_version_number
                      ? `v${material.latest_version_number}`
                      : "—"}
                  </td>

                  <td className="px-5 py-4 text-sm text-slate-400">
                    {new Date(
                      material.created_at,
                    ).toLocaleString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          {loading && (
            <div className="p-10 text-center text-slate-400">
              Loading…
            </div>
          )}

          {!loading &&
            materials.length === 0 && (
              <div className="p-10 text-center text-slate-400">
                No materials available.
              </div>
            )}
        </section>
      </div>
    </main>
  );
}
```

### File: `frontend/src/app/ops/page.tsx`
```tsx
"use client";

import { useEffect, useState } from "react";

import { getOpsStatus } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import type { OpsStatus } from "@/types/ops";

const REFRESH_MS = 10000;

export default function OperationsPage() {
  const [status, setStatus] = useState<OpsStatus | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;

    async function load() {
      try {
        const response = await getOpsStatus();
        if (!disposed) {
          setStatus(response);
          setError("");
        }
      } catch (caught) {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load status.");
      }
    }

    void load();
    const timer = window.setInterval(load, REFRESH_MS);

    return () => {
      disposed = true;
      window.clearInterval(timer);
    };
  }, []);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl px-6 py-10">
        <header>
          <p className="text-sm text-cyan-400">Operations</p>
          <h1 className="mt-2 text-3xl font-bold">Pipeline Health</h1>
          <p className="mt-3 max-w-3xl text-slate-400">
            Celery workers, lease state and recovery bounds for the global analysis pipeline.
            Refreshes every {REFRESH_MS / 1000} seconds.
          </p>
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
        )}

        {!status ? (
          <p className="mt-8 text-slate-400">Loading…</p>
        ) : (
          <>
            <section className="mt-8 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
              <Card
                label="Broker"
                value={status.broker_reachable ? "Reachable" : "Unreachable"}
                tone={status.broker_reachable ? "emerald" : "red"}
              />
              <Card
                label="Workers"
                value={String(status.worker_count)}
                tone={status.worker_count > 0 ? "emerald" : "red"}
              />
              <Card
                label="Expired leases"
                value={String(status.leases.expired_leases)}
                tone={status.leases.expired_leases > 0 ? "red" : "slate"}
              />
              <Card label="Live leases" value={String(status.leases.live_leases)} tone="cyan" />
              <Card label="Running cities" value={String(status.leases.running_cities)} />
              <Card label="Queued cities" value={String(status.leases.queued_cities)} />
              <Card label="Running batches" value={String(status.leases.running_batches)} />
              <Card
                label="Cancelling batches"
                value={String(status.leases.cancelling_batches)}
                tone={status.leases.cancelling_batches > 0 ? "amber" : "slate"}
              />
            </section>

            <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <h2 className="text-xl font-semibold">Recovery Bounds</h2>
              <dl className="mt-4 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
                <Pair label="Lease TTL" value={`${status.lease_ttl_seconds} s`} />
                <Pair label="Heartbeat interval" value={`${status.heartbeat_interval_seconds} s`} />
                <Pair label="Reaper interval" value={`${status.reaper_interval_seconds} s`} />
                <Pair
                  label="Worst-case recovery after kill -9"
                  value={`${status.worst_case_recovery_seconds} s`}
                />
              </dl>
              <p className="mt-4 text-xs text-slate-500">
                A city whose worker dies is re-queued no later than lease TTL + reaper interval
                after its last heartbeat, and resumes from its last durable monthly checkpoint.
              </p>
            </section>

            <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="flex items-baseline justify-between">
                <h2 className="text-xl font-semibold">Workers</h2>
                <span className="text-xs text-slate-500">checked {formatRelativeTime(status.checked_at)}</span>
              </div>

              {status.workers.length === 0 ? (
                <p className="mt-4 text-sm text-red-300">
                  No worker answered the ping. Jobs will stay queued; expired leases will not be reaped
                  until a worker consuming the <span className="font-mono">default</span> queue is up.
                </p>
              ) : (
                <table className="mt-4 w-full text-left text-sm">
                  <thead className="border-b border-slate-700 text-slate-400">
                    <tr>
                      <th className="px-3 py-2">Worker</th>
                      <th className="px-3 py-2">Active</th>
                      <th className="px-3 py-2">Reserved</th>
                    </tr>
                  </thead>
                  <tbody>
                    {status.workers.map((worker) => (
                      <tr key={worker.name} className="border-b border-slate-800">
                        <td className="px-3 py-2 font-mono text-slate-200">{worker.name}</td>
                        <td className="px-3 py-2">{worker.active_task_count}</td>
                        <td className="px-3 py-2">{worker.reserved_task_count}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </section>
          </>
        )}
      </div>
    </main>
  );
}

function Card({
  label,
  value,
  tone = "slate",
}: {
  label: string;
  value: string;
  tone?: "slate" | "emerald" | "cyan" | "amber" | "red";
}) {
  const color = {
    slate: "text-slate-100",
    emerald: "text-emerald-300",
    cyan: "text-cyan-300",
    amber: "text-amber-300",
    red: "text-red-300",
  }[tone];

  return (
    <div className="rounded-xl border border-slate-800 bg-slate-900 p-5">
      <p className="text-sm text-slate-400">{label}</p>
      <p className={`mt-2 text-2xl font-semibold ${color}`}>{value}</p>
    </div>
  );
}

function Pair({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className="mt-1 font-mono text-slate-200">{value}</dd>
    </div>
  );
}
```

### File: `frontend/src/app/optimizations/[optimizationId]/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { LeaseBadge } from "@/components/global/lease-badge";
import { ConvergenceChart } from "@/components/optimization/convergence-chart";
import { RequirementMapChart } from "@/components/optimization/requirement-map-chart";
import {
  cancelOptimization,
  getOptimization,
  getOptimizationExportUrl,
} from "@/lib/api-client";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import {
  METRIC_LABELS,
  OBJECTIVE_LABELS,
  TERMINAL_OPTIMIZATION,
  TREND_LABELS,
  VARIABLE_LABELS,
  mapMetricFor,
} from "@/lib/optimization-labels";
import type {
  CandidateEvaluation,
  DecisionVariableName,
  InitializationReport,
  MetricName,
  OptimizationCreate,
  OptimizationJobDetail,
  OptimizationResult,
  RequirementMapResult,
} from "@/types/optimization";

export default function OptimizationDetailPage() {
  const { optimizationId } = useParams<{ optimizationId: string }>();
  const [job, setJob] = useState<OptimizationJobDetail | null>(null);
  const [error, setError] = useState("");
  const [revision, setRevision] = useState(0);
  const [cancelling, setCancelling] = useState(false);

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const detail = await getOptimization(optimizationId);
        if (disposed) return;
        setJob(detail);
        setError("");
        if (!TERMINAL_OPTIMIZATION.has(detail.status)) {
          timer = window.setTimeout(load, 3000);
        }
      } catch (caught) {
        if (disposed) return;
        setError(
          caught instanceof Error
            ? caught.message
            : "Unable to load optimization",
        );
        timer = window.setTimeout(load, 5000);
      }
    }

    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [optimizationId, revision]);

  async function handleCancel() {
    setCancelling(true);
    try {
      await cancelOptimization(optimizationId);
      setRevision((r) => r + 1);
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "Unable to cancel",
      );
    } finally {
      setCancelling(false);
    }
  }

  if (!job) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error ? (
          <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        ) : (
          <p className="text-slate-400">Loading…</p>
        )}
      </main>
    );
  }

  const objective = job.request.objective.metric;
  const result = job.result;
  const terminal = TERMINAL_OPTIMIZATION.has(job.status);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/optimizations" className="hover:text-white">
            Inverse Design
          </Link>{" "}
          / <span className="text-slate-200">{job.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{job.name}</h1>
              <p className="mt-1 text-sm text-slate-400">
                {job.city_id} · months {job.request.months.join(", ")} ·{" "}
                {job.request.variables.length} variable(s) · objective:{" "}
                {job.request.objective.sense} {OBJECTIVE_LABELS[objective]}
              </p>
            </div>
            <div className="flex items-center gap-4">
              <LeaseBadge
                leaseState={job.lease_state}
                leaseOwner={job.lease_owner}
                lastHeartbeatAt={job.last_heartbeat_at}
                leaseExpiresAt={job.lease_expires_at}
              />
              {result && (
                <a
                  href={getOptimizationExportUrl(job.id)}
                  className="rounded-lg border border-cyan-700 px-4 py-2 text-cyan-300"
                >
                  Download export
                </a>
              )}
              {!terminal && (
                <button
                  type="button"
                  onClick={handleCancel}
                  disabled={cancelling || job.status === "cancelling"}
                  className="rounded-lg border border-red-800 px-4 py-2 text-red-300 disabled:opacity-50"
                >
                  {job.status === "cancelling"
                    ? "Cancel requested…"
                    : "Cancel"}
                </button>
              )}
            </div>
          </div>
          <div className="mt-5 h-3 overflow-hidden rounded-full bg-slate-800">
            <div
              className="h-full bg-cyan-400 transition-all"
              style={{ width: `${job.progress}%` }}
            />
          </div>
          <p className="mt-2 text-sm text-slate-400">
            {job.status} · {job.stage} · {job.evaluation_count} evaluations ·{" "}
            {job.progress}%
          </p>
          {job.error_message && (
            <p className="mt-3 text-sm text-red-300">{job.error_message}</p>
          )}
          {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
        </section>

        {result && <VerdictCard result={result} />}
        {result && (result.warnings?.length ?? 0) > 0 && (
          <WarningsPanel warnings={result.warnings!} />
        )}
        {job.history.length > 0 && (
          <ConvergenceChart history={job.history} metric={objective} />
        )}
        {result && (
          <CandidateTable result={result} request={job.request} />
        )}
        {result && (result.sensitivities?.length ?? 0) > 0 && (
          <SensitivityTable result={result} request={job.request} />
        )}
        {result?.requirement_map && (
          <RequirementMapChart
            map={result.requirement_map}
            metric={mapMetricFor(job.request).metric}
          />
        )}
        {result?.initialization && (
          <InitializationPanel report={result.initialization} />
        )}
        {result && <RunRecord result={result} />}
      </div>
    </main>
  );
}

function VerdictCard({ result }: { result: OptimizationResult }) {
  const tone =
    result.verdict === "infeasible"
      ? "border-red-800 bg-red-950/40 text-red-200"
      : "border-emerald-800 bg-emerald-950/40 text-emerald-200";
  const map = result.requirement_map;

  return (
    <section className={`rounded-2xl border p-6 ${tone}`}>
      <p className="text-sm uppercase tracking-wide opacity-70">Verdict</p>
      <p className="mt-1 text-3xl font-bold">
        {result.verdict.toUpperCase()}
      </p>
      <p className="mt-3 max-w-4xl">{result.message}</p>
      {map && <RequirementReadings map={map} />}
    </section>
  );
}

function RequirementReadings({ map }: { map: RequirementMapResult }) {
  const step = (values: number[]) =>
    values.length > 1 ? Math.abs(values[1] - values[0]) : 0;
  const rows = [
    {
      variable: map.x_variable,
      value: map.required_x_at_best_y ?? map.minimum_x_at_max_y,
      direction: map.x_demand_direction ?? "increasing",
      trend: map.objective_trend_x,
      step: step(map.x_values),
    },
    {
      variable: map.y_variable,
      value: map.required_y_at_best_x ?? map.minimum_y_at_max_x,
      direction: map.y_demand_direction ?? "increasing",
      trend: map.objective_trend_y,
      step: step(map.y_values),
    },
  ];

  return (
    <div className="mt-5 grid gap-4 sm:grid-cols-2">
      {rows.map((row) => (
        <div
          key={row.variable}
          className="rounded-xl border border-slate-700 bg-slate-950/60 p-4"
        >
          <p className="text-sm text-slate-400">
            Requirement on {VARIABLE_LABELS[row.variable]}
          </p>
          <p className="mt-1 text-2xl font-semibold text-white">
            {row.value === null || row.value === undefined
              ? "not reachable"
              : `${row.direction === "increasing" ? "≥" : "≤"} ${row.value.toFixed(3)}`}
          </p>
          <p className="mt-1 text-xs text-slate-500">
            Least demanding feasible value anywhere on the map (±{" "}
            {row.step.toFixed(3)} grid step).
            {row.trend &&
              ` Metric ${TREND_LABELS[row.trend]} along this axis.`}
          </p>
        </div>
      ))}
    </div>
  );
}

function WarningsPanel({ warnings }: { warnings: string[] }) {
  return (
    <section className="rounded-2xl border border-amber-800 bg-amber-950/30 p-6">
      <h2 className="text-lg font-semibold text-amber-200">
        Interpretation warnings
      </h2>
      <ul className="mt-3 list-inside list-disc space-y-2 text-sm text-amber-100">
        {warnings.map((warning) => (
          <li key={warning}>{warning}</li>
        ))}
      </ul>
    </section>
  );
}

function CandidateTable({
  result,
  request,
}: {
  result: OptimizationResult;
  request: OptimizationCreate;
}) {
  const columns: [string, CandidateEvaluation | null | undefined][] = [
    ["Baseline", result.baseline],
    ["Best found", result.best],
    ["Best corner", result.best_corner],
    ["Most demanding", result.optical_upper_bound],
  ];
  const parameterNames = Object.keys(
    result.best.parameters,
  ) as DecisionVariableName[];
  const metricNames = Object.keys(METRIC_LABELS) as MetricName[];
  const highlighted = new Set<string>([
    request.objective.metric,
    ...request.constraints.map((c) => c.metric),
  ]);
  const constraintLabels = Object.keys(result.best.constraint_excess ?? {});

  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Candidates</h2>
      <table className="mt-4 w-full min-w-[56rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Quantity</th>
            {columns.map(([label]) => (
              <th key={label} className="px-3 py-2">
                {label}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {parameterNames.map((name) => (
            <tr key={name} className="border-b border-slate-800">
              <td className="px-3 py-2 text-slate-300">
                {VARIABLE_LABELS[name]}
              </td>
              {columns.map(([label, c]) => (
                <td key={label} className="px-3 py-2 font-mono">
                  {formatNumber(c?.parameters[name], 3)}
                </td>
              ))}
            </tr>
          ))}
          <tr className="border-b border-slate-800">
            <td className="px-3 py-2 text-slate-300">Material demand</td>
            {columns.map(([label, c]) => (
              <td key={label} className="px-3 py-2">
                {formatNumber(c?.material_demand, 3)}
              </td>
            ))}
          </tr>
          {metricNames.map((name) => (
            <tr
              key={name}
              className={`border-b border-slate-800 ${
                highlighted.has(name) ? "bg-cyan-950/30" : ""
              }`}
            >
              <td className="px-3 py-2 text-slate-300">
                {METRIC_LABELS[name]}
              </td>
              {columns.map(([label, c]) => (
                <td key={label} className="px-3 py-2">
                  {formatNumber(c?.metrics?.[name], 3)}
                </td>
              ))}
            </tr>
          ))}
          {constraintLabels.map((label) => (
            <tr key={label} className="border-b border-slate-800">
              <td className="px-3 py-2 font-mono text-xs text-slate-300">
                excess: {label}
              </td>
              {columns.map(([column, c]) => {
                const value = c?.constraint_excess?.[label];
                return (
                  <td
                    key={column}
                    className={`px-3 py-2 ${
                      value !== undefined && value > 0
                        ? "text-red-300"
                        : "text-emerald-300"
                    }`}
                  >
                    {formatSignedNumber(value, 4)}
                  </td>
                );
              })}
            </tr>
          ))}
          <tr>
            <td className="px-3 py-2 text-slate-300">
              Constraints satisfied
            </td>
            {columns.map(([label, c]) => (
              <td
                key={label}
                className={`px-3 py-2 ${
                  c?.feasible ? "text-emerald-300" : "text-red-300"
                }`}
              >
                {c
                  ? c.metrics
                    ? c.feasible
                      ? "yes"
                      : `no (normalised ${formatNumber(
                          c.constraint_violation,
                          3,
                        )})`
                    : "impossible"
                  : "—"}
              </td>
            ))}
          </tr>
        </tbody>
      </table>
    </section>
  );
}

function SensitivityTable({
  result,
  request,
}: {
  result: OptimizationResult;
  request: OptimizationCreate;
}) {
  const metrics = Array.from(
    new Set<MetricName>([
      ...(request.objective.metric === "material_demand"
        ? []
        : [request.objective.metric as MetricName]),
      ...request.constraints.map((c) => c.metric),
      "mean_skin_temperature_c",
    ]),
  );

  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">
        Sensitivity at the reported optimum
      </h2>
      <p className="mt-1 text-sm text-slate-400">
        Change of each metric if the variable swept its whole search range
        (central difference, linearised). Compare with the constraint excess to
        see whether a target is reachable at all.
      </p>
      <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Variable</th>
            {metrics.map((m) => (
              <th key={m} className="px-3 py-2">
                {METRIC_LABELS[m]}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {result.sensitivities!.map((s) => (
            <tr key={s.name} className="border-b border-slate-800">
              <td className="px-3 py-2 text-slate-300">
                {VARIABLE_LABELS[s.name]}
              </td>
              {metrics.map((m) => (
                <td key={m} className="px-3 py-2 font-mono">
                  {formatSignedNumber(s.full_range_effects[m], 4)}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function InitializationPanel({
  report,
}: {
  report: InitializationReport;
}) {
  const used = report.strategy === "surrogate";
  const predicted = report.predicted_best;

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6 text-sm">
      <h2 className="text-lg font-semibold text-slate-200">Initialization</h2>
      <p className="mt-2 text-slate-400">
        {used
          ? `Surrogate start: ${report.surrogate_members} of ${report.population_size} initial members proposed by model ${report.model_id?.slice(0, 8)} from ${report.valid_candidates} valid candidates (${report.in_domain_samples} in-domain sample day(s)); ${report.lhs_members} Latin hypercube.`
          : "Latin hypercube. A surrogate start was requested but not used; see the interpretation warnings."}
      </p>
      {predicted && (
        <table className="mt-4 w-full max-w-2xl text-left">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-2">Surrogate&apos;s predicted best</th>
              <th className="px-3 py-2">Surrogate</th>
              <th className="px-3 py-2">Physics</th>
            </tr>
          </thead>
          <tbody>
            <tr className="border-b border-slate-800">
              <td className="px-3 py-2 font-mono text-xs" colSpan={3}>
                {Object.entries(predicted.parameters)
                  .map(([k, v]) => `${k} = ${v.toFixed(3)}`)
                  .join(", ")}
              </td>
            </tr>
            {Object.entries(predicted.predicted).map(([metric, value]) => (
              <tr key={metric} className="border-b border-slate-800">
                <td className="px-3 py-2">
                  {METRIC_LABELS[metric as MetricName] ?? metric}
                </td>
                <td className="px-3 py-2 font-mono">
                  {formatNumber(value, 4)}
                </td>
                <td className="px-3 py-2 font-mono">
                  {formatNumber(report.predicted_best_physics?.[metric], 4)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}

function RunRecord({ result }: { result: OptimizationResult }) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6 text-sm text-slate-400">
      <h2 className="text-lg font-semibold text-slate-200">Run record</h2>
      <p className="mt-2">
        {result.sample_count} sample day(s), {result.skipped_samples.length}{" "}
        skipped · {result.evaluation_count} garment evaluations ·{" "}
        {result.simulation_count} thermal simulations · {result.generations}{" "}
        generations · {result.elapsed_seconds.toFixed(1)} s
      </p>
      <p className="mt-1">
        Objective normalised as (value −{" "}
        {formatNumber(result.objective_reference, 4)}) /{" "}
        {formatNumber(result.objective_scale, 3)}.
      </p>
      <p className="mt-1 font-mono text-xs">
        model {result.model_version} · fingerprint{" "}
        {result.parameter_fingerprint.slice(0, 16)}… · {result.algorithm_message}
      </p>
    </section>
  );
}
```

### File: `frontend/src/app/optimizations/new/page.tsx`
```tsx
"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { EnvironmentAssumptionsFields } from "@/components/simulation/environment-assumptions-fields";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import {
  createOptimization,
  estimateOptimization,
  getCities,
  getSurrogateModelContext,
  listSurrogateModels,
} from "@/lib/api-client";
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS } from "@/lib/environment-assumptions";
import {
  DEFAULT_DEMAND_DIRECTION,
  EMISSIVITY_BAND_VARIABLES,
  METRIC_OPTIONS,
  METRIC_SCALES,
  OBJECTIVE_OPTIONS,
  VARIABLE_LABELS,
} from "@/lib/optimization-labels";
import { isUsableModel } from "@/lib/screening";
import type {
  DecisionVariable,
  DecisionVariableName,
  DemandDirection,
  InitializationStrategy,
  MetricConstraint,
  MetricName,
  ObjectiveName,
  OptimizationCreate,
  OptimizationEstimate,
  Sense,
} from "@/types/optimization";
import type { City } from "@/types/simulation";
import type { SurrogateModel } from "@/types/surrogate";

const VARIABLE_DEFAULTS: Record<
  DecisionVariableName,
  { lower: number; upper: number; step: number }
> = {
  solar_reflectance: { lower: 0.3, upper: 0.98, step: 0.01 },
  solar_transmittance: { lower: 0, upper: 0.3, step: 0.01 },
  infrared_emissivity: { lower: 0.5, upper: 0.99, step: 0.01 },
  infrared_emissivity_window: { lower: 0.5, upper: 0.99, step: 0.01 },
  infrared_emissivity_outside_window: { lower: 0.05, upper: 0.99, step: 0.01 },
  infrared_transmittance: { lower: 0, upper: 0.5, step: 0.01 },
  clothing_insulation_clo: { lower: 0.2, upper: 0.8, step: 0.05 },
  evaporative_resistance_m2pa_w: { lower: 5, upper: 30, step: 0.5 },
  infrared_emissivity_ground_facing: { lower: 0.05, upper: 0.99, step: 0.01 },
};

const MONTHS = [
  "Jan",
  "Feb",
  "Mar",
  "Apr",
  "May",
  "Jun",
  "Jul",
  "Aug",
  "Sep",
  "Oct",
  "Nov",
  "Dec",
];
const MAX_VARIABLES = 6;

function newVariable(name: DecisionVariableName): DecisionVariable {
  const { lower, upper } = VARIABLE_DEFAULTS[name];
  return {
    name,
    lower,
    upper,
    demand_direction: DEFAULT_DEMAND_DIRECTION[name],
    demand_weight: 1,
  };
}

const initialRequest: OptimizationCreate = {
  name: "Guangzhou August requirement search",
  city_id: "guangzhou",
  year: 2023,
  months: [8],
  sample_days_per_month: 3,
  local_start_hour: 12,
  duration_minutes: 120,
  output_interval_minutes: 5,
  skin_threshold_c: 35,
  core_threshold_c: 38,
  person: {
    met: 2.6,
    body_mass_kg: 70,
    body_surface_area_m2: 1.8,
    initial_core_temperature_c: 36.8,
    initial_skin_temperature_c: 33.7,
    position: "standing",
  },
  control_material: {
    name: "Conventional clothing",
    clothing_insulation_clo: 0.5,
    clothing_area_factor: null,
    solar_reflectance: 0.3,
    solar_transmittance: 0,
    infrared_emissivity: 0.9,
    projected_solar_area_factor: 0.25,
  },
  base_material: {
    name: "RC candidate",
    clothing_insulation_clo: 0.4,
    clothing_area_factor: null,
    solar_reflectance: 0.9,
    solar_transmittance: 0,
    infrared_emissivity: 0.95,
    projected_solar_area_factor: 0.25,
  },
  environment_assumptions: DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  variables: [
    newVariable("solar_reflectance"),
    newVariable("infrared_emissivity"),
  ],
  objective: { metric: "skin_excess_degree_hours", sense: "minimize" },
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
      threshold: 38,
      scale: null,
    },
  ],
  algorithm: "differential_evolution",
  population_multiplier: 10,
  max_generations: 30,
  seed: 42,
  secondary_demand_weight: 0.001,
  convergence_tolerance: 0.0001,
  requirement_map: {
    x_variable: "solar_reflectance",
    y_variable: "infrared_emissivity",
    resolution: 11,
  },
  initialization: "latinhypercube",
  surrogate_model_id: null,
  surrogate_candidate_count: 1024,
  surrogate_init_fraction: 0.5,
};

function blockedReason(
  name: DecisionVariableName,
  request: OptimizationCreate,
): string | null {
  const names = new Set(request.variables.map((v) => v.name));
  if (names.has(name)) return null;
  if (name === "infrared_emissivity") {
    if ([...EMISSIVITY_BAND_VARIABLES].some((n) => names.has(n))) {
      return "Not combinable with ε_W / ε_N.";
    }
    if (request.base_material.infrared_emissivity_window != null) {
      return "Candidate is selective; use ε_W / ε_N.";
    }
  }
  if (
    EMISSIVITY_BAND_VARIABLES.has(name) &&
    names.has("infrared_emissivity")
  ) {
    return "Not combinable with gray ε.";
  }
  if (request.variables.length >= MAX_VARIABLES) {
    return `At most ${MAX_VARIABLES} variables.`;
  }
  return null;
}

export default function NewOptimizationPage() {
  const router = useRouter();
  const [request, setRequest] = useState<OptimizationCreate>(initialRequest);
  const [cities, setCities] = useState<City[]>([]);
  const [estimate, setEstimate] = useState<{
    key: string;
    data: OptimizationEstimate | null;
    error: string;
  } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [surrogates, setSurrogates] = useState<SurrogateModel[]>([]);

  useEffect(() => {
    let disposed = false;
    getCities()
      .then((list) => {
        if (!disposed) setCities(list);
      })
      .catch((caught: unknown) => {
        if (!disposed) {
          setError(
            caught instanceof Error ? caught.message : "Unable to load cities",
          );
        }
      });
    return () => {
      disposed = true;
    };
  }, []);

  useEffect(() => {
    let disposed = false;
    listSurrogateModels()
      .then((list) => {
        if (!disposed) setSurrogates(list.items.filter((m) => isUsableModel(m)));
      })
      .catch(() => {
        if (!disposed) setSurrogates([]);
      });
    return () => {
      disposed = true;
    };
  }, []);

  const requestKey = JSON.stringify(request);

  useEffect(() => {
    let disposed = false;
    const timer = window.setTimeout(() => {
      estimateOptimization(request)
        .then((data) => {
          if (!disposed) setEstimate({ key: requestKey, data, error: "" });
        })
        .catch((caught: unknown) => {
          if (!disposed) {
            setEstimate({
              key: requestKey,
              data: null,
              error:
                caught instanceof Error ? caught.message : "Estimate failed",
            });
          }
        });
    }, 400);
    return () => {
      disposed = true;
      window.clearTimeout(timer);
    };
  }, [request, requestKey]);

  const currentEstimate = estimate?.key === requestKey ? estimate : null;

  function update<K extends keyof OptimizationCreate>(
    key: K,
    value: OptimizationCreate[K],
  ) {
    setRequest((current) => ({ ...current, [key]: value }));
  }

  function setInitialization(initialization: InitializationStrategy) {
    setRequest((current) => ({
      ...current,
      initialization,
      surrogate_model_id:
        initialization === "surrogate"
          ? current.surrogate_model_id ?? surrogates[0]?.id ?? null
          : current.surrogate_model_id,
    }));
  }

  /** Copy the surrogate's fixed context so the warm start is valid (ADR 0015). */
  async function adoptModelContext() {
    if (!request.surrogate_model_id) return;
    try {
      const context = await getSurrogateModelContext(request.surrogate_model_id);
      setRequest((current) => {
        const ranges = new Map(context.variables.map((v) => [v.name, v]));
        const variables = current.variables
          .filter((v) => ranges.has(v.name))
          .map((v) => {
            const range = ranges.get(v.name)!;
            return {
              ...v,
              lower: Math.max(v.lower, range.lower),
              upper: Math.min(v.upper, range.upper),
            };
          });
        const kept = variables.length > 0 ? variables : current.variables;
        const map = current.requirement_map;
        const valid =
          map &&
          kept.some((v) => v.name === map.x_variable) &&
          kept.some((v) => v.name === map.y_variable);
        return {
          ...current,
          person: context.person,
          control_material: context.control_material,
          base_material: context.base_material,
          environment_assumptions: context.environment_assumptions,
          local_start_hour: context.local_start_hour,
          duration_minutes: context.duration_minutes,
          output_interval_minutes: context.output_interval_minutes,
          skin_threshold_c: context.skin_threshold_c,
          core_threshold_c: context.core_threshold_c,
          variables: kept,
          requirement_map: valid ? map : null,
        };
      });
    } catch (caught) {
      setError(
        caught instanceof Error
          ? caught.message
          : "Unable to load model context",
      );
    }
  }

  function toggleVariable(name: DecisionVariableName) {
    setRequest((current) => {
      const exists = current.variables.some((v) => v.name === name);
      const variables = exists
        ? current.variables.filter((v) => v.name !== name)
        : [...current.variables, newVariable(name)];
      const map = current.requirement_map;
      const valid =
        map &&
        variables.some((v) => v.name === map.x_variable) &&
        variables.some((v) => v.name === map.y_variable);
      return { ...current, variables, requirement_map: valid ? map : null };
    });
  }

  function updateVariable(
    name: DecisionVariableName,
    patch: Partial<DecisionVariable>,
  ) {
    update(
      "variables",
      request.variables.map((v) => (v.name === name ? { ...v, ...patch } : v)),
    );
  }

  function updateConstraint(index: number, patch: Partial<MetricConstraint>) {
    update(
      "constraints",
      request.constraints.map((c, i) => (i === index ? { ...c, ...patch } : c)),
    );
  }

  function toggleMonth(month: number) {
    const months = request.months.includes(month)
      ? request.months.filter((m) => m !== month)
      : [...request.months, month].sort((a, b) => a - b);
    if (months.length > 0) update("months", months);
  }

  function setObjectiveMetric(metric: ObjectiveName) {
    update("objective", {
      metric,
      sense:
        metric === "material_demand" ? "minimize" : request.objective.sense,
    });
  }

  async function submit() {
    setSubmitting(true);
    setError("");
    try {
      const job = await createOptimization(request);
      router.push(`/optimizations/${job.id}`);
    } catch (caught) {
      setError(
        caught instanceof Error
          ? caught.message
          : "Unable to create optimization",
      );
      setSubmitting(false);
    }
  }

  const variableOptions = request.variables.map((v) => ({
    value: v.name,
    label: VARIABLE_LABELS[v.name],
  }));
  const variableNames = request.variables.map((v) => v.name);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-6 px-6 py-10">
        <header>
          <p className="text-sm text-cyan-400">Inverse Design</p>
          <h1 className="mt-2 text-3xl font-bold">
            Derive Material Requirements from a Comfort Target
          </h1>
          <p className="mt-3 max-w-4xl text-slate-400">
            Constraints are satisfied first; among feasible garments the
            objective is optimised and ties go to the least demanding design.
            Choose <em>Material demand</em> as the objective to ask directly for
            the minimum properties that meet the constraints.
          </p>
        </header>

        {error && (
          <div
            role="alert"
            className="rounded-xl border border-red-900 bg-red-950 p-4 text-red-300"
          >
            {error}
          </div>
        )}

        <Section title="Scenario">
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <label className="block md:col-span-2">
              <span className="mb-2 block text-sm text-slate-300">Name</span>
              <input
                value={request.name}
                onChange={(e) => update("name", e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2"
              />
            </label>
            <SelectField
              label="City"
              value={request.city_id}
              options={
                cities.length
                  ? cities.map((c) => ({
                      value: c.id,
                      label: `${c.name} – ${c.climate_type}`,
                    }))
                  : [{ value: request.city_id, label: request.city_id }]
              }
              onChange={(v) => update("city_id", v)}
            />
            <NumberField
              label="Weather year"
              value={request.year}
              min={1940}
              max={2100}
              onChange={(v) => update("year", v)}
            />
            <NumberField
              label="Sample days / month"
              value={request.sample_days_per_month}
              min={1}
              max={31}
              onChange={(v) => update("sample_days_per_month", v)}
            />
            <NumberField
              label="Local start hour"
              value={request.local_start_hour}
              min={0}
              max={23}
              onChange={(v) => update("local_start_hour", v)}
            />
            <NumberField
              label="Exposure duration"
              suffix="min"
              value={request.duration_minutes}
              min={30}
              max={480}
              step={10}
              onChange={(v) => update("duration_minutes", v)}
            />
            <NumberField
              label="Output interval"
              suffix="min"
              value={request.output_interval_minutes}
              min={1}
              max={30}
              onChange={(v) => update("output_interval_minutes", v)}
            />
            <NumberField
              label="Skin threshold"
              suffix="°C"
              value={request.skin_threshold_c}
              min={30}
              max={42}
              step={0.1}
              onChange={(v) => update("skin_threshold_c", v)}
            />
            <NumberField
              label="Core threshold"
              suffix="°C"
              value={request.core_threshold_c}
              min={36.5}
              max={41}
              step={0.1}
              onChange={(v) => update("core_threshold_c", v)}
            />
          </div>
          <div className="mt-5 flex flex-wrap gap-2">
            {MONTHS.map((label, index) => {
              const month = index + 1;
              const active = request.months.includes(month);
              return (
                <button
                  key={label}
                  type="button"
                  aria-pressed={active}
                  onClick={() => toggleMonth(month)}
                  className={`rounded-lg border px-3 py-1.5 text-sm ${
                    active
                      ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                      : "border-slate-700 text-slate-400"
                  }`}
                >
                  {label}
                </button>
              );
            })}
          </div>
        </Section>

        <Section title="Decision variables">
          <p className="mb-4 text-sm text-slate-400">
            Demand direction says which end of a range is harder to
            manufacture; it drives requirement readings and tie-breaking only,
            never the physics.
          </p>
          <div className="space-y-3">
            {(Object.keys(VARIABLE_DEFAULTS) as DecisionVariableName[]).map(
              (name) => {
                const variable = request.variables.find((v) => v.name === name);
                const blocked = blockedReason(name, request);
                const { step } = VARIABLE_DEFAULTS[name];
                return (
                  <div
                    key={name}
                    className="grid items-end gap-4 rounded-xl border border-slate-800 bg-slate-950/50 p-4 md:grid-cols-[16rem_1fr_1fr_10rem_7rem]"
                  >
                    <label
                      className={`flex items-center gap-3 ${
                        blocked ? "opacity-50" : ""
                      }`}
                    >
                      <input
                        type="checkbox"
                        checked={Boolean(variable)}
                        disabled={Boolean(blocked)}
                        onChange={() => toggleVariable(name)}
                        className="h-4 w-4 accent-cyan-400"
                      />
                      <span>{VARIABLE_LABELS[name]}</span>
                    </label>
                    {variable ? (
                      <>
                        <NumberField
                          label="Lower"
                          value={variable.lower}
                          step={step}
                          onChange={(v) =>
                            updateVariable(name, { lower: v })
                          }
                        />
                        <NumberField
                          label="Upper"
                          value={variable.upper}
                          step={step}
                          onChange={(v) =>
                            updateVariable(name, { upper: v })
                          }
                        />
                        <SelectField<DemandDirection>
                          label="Harder when"
                          value={
                            variable.demand_direction ??
                            DEFAULT_DEMAND_DIRECTION[name]
                          }
                          options={[
                            { value: "increasing", label: "Higher" },
                            { value: "decreasing", label: "Lower" },
                          ]}
                          onChange={(v) =>
                            updateVariable(name, { demand_direction: v })
                          }
                        />
                        <NumberField
                          label="Weight"
                          value={variable.demand_weight ?? 1}
                          min={0.1}
                          max={10}
                          step={0.1}
                          onChange={(v) =>
                            updateVariable(name, { demand_weight: v })
                          }
                        />
                      </>
                    ) : (
                      <p className="text-sm text-slate-500 md:col-span-4">
                        {blocked ?? "Fixed at the candidate garment value."}
                      </p>
                    )}
                  </div>
                );
              },
            )}
          </div>
        </Section>

        <Section title="Objective and constraints">
          <div className="grid gap-5 md:grid-cols-2">
            <SelectField<ObjectiveName>
              label="Objective"
              value={request.objective.metric}
              options={OBJECTIVE_OPTIONS}
              onChange={setObjectiveMetric}
            />
            <SelectField<Sense>
              label="Sense"
              value={request.objective.sense}
              disabled={request.objective.metric === "material_demand"}
              options={[
                { value: "minimize", label: "Minimize" },
                { value: "maximize", label: "Maximize" },
              ]}
              onChange={(sense) =>
                update("objective", { ...request.objective, sense })
              }
            />
          </div>
          {request.objective.metric.endsWith("exceedance_fraction") && (
            <p className="mt-3 text-sm text-amber-300">
              Exceedance fractions saturate when the threshold is crossed almost
              everywhere. The degree-hour metrics measure the same thing and
              keep a gradient.
            </p>
          )}
          <div className="mt-5 space-y-3">
            {request.constraints.map((constraint, index) => (
              <div
                key={index}
                className="grid items-end gap-4 md:grid-cols-[1fr_7rem_9rem_9rem_auto]"
              >
                <SelectField<MetricName>
                  label="Metric"
                  value={constraint.metric}
                  options={METRIC_OPTIONS}
                  onChange={(metric) => updateConstraint(index, { metric })}
                />
                <SelectField<"<=" | ">=">
                  label="Operator"
                  value={constraint.operator}
                  options={[
                    { value: "<=", label: "≤" },
                    { value: ">=", label: "≥" },
                  ]}
                  onChange={(operator) =>
                    updateConstraint(index, { operator })
                  }
                />
                <NumberField
                  label="Threshold"
                  value={constraint.threshold}
                  step={0.01}
                  onChange={(threshold) =>
                    updateConstraint(index, { threshold })
                  }
                />
                <OptionalNumberField
                  label="Scale"
                  value={constraint.scale ?? null}
                  placeholder={`default ${METRIC_SCALES[constraint.metric]}`}
                  step={0.01}
                  min={0}
                  hint="Violation is divided by this before summing."
                  onChange={(scale) => updateConstraint(index, { scale })}
                />
                <button
                  type="button"
                  onClick={() =>
                    update(
                      "constraints",
                      request.constraints.filter((_, i) => i !== index),
                    )
                  }
                  className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-300"
                >
                  Remove
                </button>
              </div>
            ))}
            {request.constraints.length < 6 && (
              <button
                type="button"
                onClick={() =>
                  update("constraints", [
                    ...request.constraints,
                    {
                      metric: "mean_skin_cooling_c",
                      operator: ">=",
                      threshold: 1,
                      scale: null,
                    },
                  ])
                }
                className="rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300"
              >
                Add constraint
              </button>
            )}
          </div>
        </Section>

        <Section title="Search settings">
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-3">
            <NumberField
              label="Population multiplier"
              value={request.population_multiplier}
              min={4}
              max={30}
              hint="Population = multiplier × variable count"
              onChange={(v) => update("population_multiplier", v)}
            />
            <NumberField
              label="Max generations"
              value={request.max_generations}
              min={1}
              max={200}
              onChange={(v) => update("max_generations", v)}
            />
            <NumberField
              label="Seed"
              value={request.seed ?? 0}
              min={0}
              onChange={(v) => update("seed", v)}
            />
            <NumberField
              label="Convergence tolerance"
              value={request.convergence_tolerance}
              min={0.000001}
              max={1}
              step={0.00001}
              hint="Absolute, on the normalised objective."
              onChange={(v) => update("convergence_tolerance", v)}
            />
            <NumberField
              label="Secondary demand weight"
              value={request.secondary_demand_weight}
              min={0}
              max={1}
              step={0.001}
              hint="Tie-breaker towards less demanding garments."
              onChange={(v) => update("secondary_demand_weight", v)}
            />
            {request.requirement_map && variableOptions.length >= 2 && (
              <NumberField
                label="Map resolution"
                value={request.requirement_map.resolution}
                min={3}
                max={21}
                onChange={(resolution) =>
                  update("requirement_map", {
                    ...request.requirement_map!,
                    resolution,
                  })
                }
              />
            )}
          </div>
          {variableOptions.length >= 2 && (
            <div className="mt-5 grid gap-5 md:grid-cols-3">
              <label className="flex items-center gap-3 text-sm">
                <input
                  type="checkbox"
                  checked={Boolean(request.requirement_map)}
                  className="h-4 w-4 accent-cyan-400"
                  onChange={(e) =>
                    update(
                      "requirement_map",
                      e.target.checked
                        ? {
                            x_variable: request.variables[0].name,
                            y_variable: request.variables[1].name,
                            resolution: 11,
                          }
                        : null,
                    )
                  }
                />
                Build requirement map
              </label>
              {request.requirement_map && (
                <>
                  <SelectField<DecisionVariableName>
                    label="Map x axis"
                    value={request.requirement_map.x_variable}
                    options={variableOptions}
                    onChange={(x) =>
                      update("requirement_map", {
                        ...request.requirement_map!,
                        x_variable: x,
                      })
                    }
                  />
                  <SelectField<DecisionVariableName>
                    label="Map y axis"
                    value={request.requirement_map.y_variable}
                    options={variableOptions}
                    onChange={(y) =>
                      update("requirement_map", {
                        ...request.requirement_map!,
                        y_variable: y,
                      })
                    }
                  />
                </>
              )}
            </div>
          )}
        </Section>

        <Section title="Initialization">
          <p className="mb-4 max-w-4xl text-sm text-slate-400">
            Differential evolution starts from a Latin hypercube by default.
            With a surrogate start, part of the first population is chosen by an
            accepted surrogate model. Every member is still evaluated by
            physics, so the reported result is a physics result (ADR 0015). The
            model&apos;s context must equal this request.
          </p>
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <SelectField<InitializationStrategy>
              label="Initial population"
              value={request.initialization}
              options={[
                { value: "latinhypercube", label: "Latin hypercube" },
                {
                  value: "surrogate",
                  label: "Surrogate-proposed + Latin hypercube",
                },
              ]}
              onChange={setInitialization}
            />
            {request.initialization === "surrogate" && (
              <>
                <SelectField
                  label="Surrogate model"
                  value={request.surrogate_model_id ?? ""}
                  options={
                    surrogates.length
                      ? surrogates.map((m) => ({
                          value: m.id,
                          label: `${m.name} · ${m.target_mode}`,
                        }))
                      : [{ value: "", label: "No accepted model" }]
                  }
                  onChange={(id) =>
                    update("surrogate_model_id", id || null)
                  }
                />
                <SelectField
                  label="Candidates scored"
                  value={String(request.surrogate_candidate_count)}
                  options={[256, 512, 1024, 2048, 4096].map((n) => ({
                    value: String(n),
                    label: n.toLocaleString(),
                  }))}
                  onChange={(v) =>
                    update("surrogate_candidate_count", Number(v))
                  }
                />
                <NumberField
                  label="Surrogate share of population"
                  value={request.surrogate_init_fraction}
                  min={0.05}
                  max={1}
                  step={0.05}
                  hint="The rest is Latin hypercube for diversity."
                  onChange={(v) => update("surrogate_init_fraction", v)}
                />
              </>
            )}
          </div>
          {request.initialization === "surrogate" &&
            request.surrogate_model_id && (
              <button
                type="button"
                onClick={() => void adoptModelContext()}
                className="mt-4 rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300"
              >
                Adopt model context (person, garments, window, environment,
                ranges)
              </button>
            )}
        </Section>

        <Section title="Person">
          <PersonInputFields
            person={request.person}
            onChange={(person) => update("person", person)}
          />
        </Section>

        <EnvironmentAssumptionsFields
          value={
            request.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS
          }
          onChange={(value) => update("environment_assumptions", value)}
        />

        <div className="grid gap-6 lg:grid-cols-2">
          <Section title="Control clothing">
            <MaterialInputFields
              material={request.control_material}
              showName
              enableLibrary
              onChange={(m) => update("control_material", m)}
            />
          </Section>
          <Section title="Candidate garment (fixed fields)">
            <p className="mb-4 text-sm text-slate-400">
              Overwritten by the search:{" "}
              {variableNames.map((n) => VARIABLE_LABELS[n]).join(", ")}.
            </p>
            <MaterialInputFields
              material={request.base_material}
              showName
              enableLibrary
              onChange={(m) => update("base_material", m)}
            />
          </Section>
        </div>

        <Section title="Workload estimate">
          {currentEstimate?.data ? (
            <dl className="grid gap-4 text-sm sm:grid-cols-3 lg:grid-cols-4">
              <Stat
                label="Population"
                value={currentEstimate.data.population_size}
              />
              <Stat
                label="Optimizer evaluations"
                value={currentEstimate.data.optimizer_evaluation_budget}
              />
              <Stat
                label="Map evaluations"
                value={currentEstimate.data.requirement_map_evaluations}
              />
              <Stat
                label="Corners"
                value={currentEstimate.data.corner_evaluations}
              />
              <Stat
                label="Sensitivity probes"
                value={currentEstimate.data.sensitivity_evaluations}
              />
              <Stat
                label="Sample days"
                value={currentEstimate.data.sample_count}
              />
              <Stat
                label="Thermal simulations (max)"
                value={currentEstimate.data.thermal_simulation_budget}
              />
              <Stat
                label="Weather requests"
                value={currentEstimate.data.weather_requests}
              />
            </dl>
          ) : currentEstimate?.error ? (
            <p className="text-sm text-amber-300">{currentEstimate.error}</p>
          ) : (
            <p className="text-sm text-slate-400">Calculating…</p>
          )}
        </Section>

        <button
          type="button"
          onClick={submit}
          disabled={submitting || Boolean(currentEstimate?.error)}
          className="rounded-xl bg-cyan-400 px-8 py-3 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {submitting ? "Submitting…" : "Start Search"}
        </button>
      </div>
    </main>
  );
}

function Section({
  title,
  children,
}: {
  title: string;
  children: React.ReactNode;
}) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="mb-5 text-xl font-semibold">{title}</h2>
      {children}
    </section>
  );
}

function Stat({ label, value }: { label: string; value: number }) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
      <dt className="text-xs uppercase tracking-wide text-slate-500">
        {label}
      </dt>
      <dd className="mt-2 text-lg font-semibold text-cyan-300">
        {value.toLocaleString()}
      </dd>
    </div>
  );
}
```

### File: `frontend/src/app/optimizations/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { listOptimizations } from "@/lib/api-client";
import { TERMINAL_OPTIMIZATION } from "@/lib/optimization-labels";
import { formatRelativeTime } from "@/lib/relative-time";
import type { OptimizationJob } from "@/types/optimization";

export default function OptimizationListPage() {
  const [items, setItems] = useState<OptimizationJob[]>([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const response = await listOptimizations();
        if (disposed) return;
        setItems(response.items);
        setError("");
        if (response.items.some((job) => !TERMINAL_OPTIMIZATION.has(job.status))) {
          timer = window.setTimeout(load, 5000);
        }
      } catch (caught) {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load optimizations");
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
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Inverse Design</p>
            <h1 className="mt-2 text-3xl font-bold">Material Requirement Searches</h1>
          </div>
          <Link href="/optimizations/new" className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950">
            New Search
          </Link>
        </header>

        {error && <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-900 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-4">Name</th>
                <th className="px-5 py-4">City</th>
                <th className="px-5 py-4">Status</th>
                <th className="px-5 py-4">Progress</th>
                <th className="px-5 py-4">Evaluations</th>
                <th className="px-5 py-4">Created</th>
              </tr>
            </thead>
            <tbody>
              {items.map((job) => (
                <tr key={job.id} className="border-t border-slate-800">
                  <td className="px-5 py-4">
                    <Link href={`/optimizations/${job.id}`} className="text-cyan-300 hover:underline">{job.name}</Link>
                    <p className="font-mono text-xs text-slate-500">{job.id.slice(0, 8)}</p>
                  </td>
                  <td className="px-5 py-4">{job.city_id}</td>
                  <td className="px-5 py-4">{job.status}</td>
                  <td className="px-5 py-4">{job.progress}%</td>
                  <td className="px-5 py-4">{job.evaluation_count}</td>
                  <td className="px-5 py-4 text-slate-400">{formatRelativeTime(job.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {loading && <div className="p-10 text-center text-slate-400">Loading…</div>}
          {!loading && items.length === 0 && <div className="p-10 text-center text-slate-400">No searches yet.</div>}
        </section>
      </div>
    </main>
  );
}
```

### File: `frontend/src/app/page.tsx`
```tsx
import { redirect } from "next/navigation";

export default function HomePage() {
  redirect("/simulations/new");
}
```

### File: `frontend/src/app/simulations/[jobId]/page.tsx`
```tsx
"use client";

import { useParams } from "next/navigation";
import { useState } from "react";

import { HeatFluxChart } from "@/components/charts/heat-flux-chart";
import { PhysiologyChart } from "@/components/charts/physiology-chart";
import { TemperatureChart } from "@/components/charts/temperature-chart";
import { WeatherChart } from "@/components/charts/weather-chart";
import { LeaseBadge } from "@/components/global/lease-badge";
import { ModelProvenancePanel } from "@/components/simulation/model-provenance-panel";
import { ModelQualityPanel } from "@/components/simulation/model-quality-panel";
import { WeatherQualityPanel } from "@/components/simulation/weather-quality-panel";
import { getSimulationExportUrl } from "@/lib/api-client";
import { isTerminalJobStatus, useSimulationJob } from "@/lib/use-simulation-job";
import { RadiantEnvironmentChart } from "@/components/charts/radiant-environment-chart";

const stageLabels: Record<string, string> = {
  queued: "Waiting for computing resources",
  retry_scheduled: "Re-queued after a worker failure",
  initializing: "Initializing model",
  downloading_weather: "Downloading historical weather data",
  running_control_simulation: "Running control simulation",
  running_radiative_cooling_simulation: "Running radiative cooling simulation",
  generating_summary: "Generating summary",
  saving_result: "Saving result",
  completed: "Simulation completed",
  failed: "Simulation failed",
  cancelling: "Cancelling simulation",
  waiting_for_cooperative_cancel: "Waiting for cooperative cancel",
  cancelled: "Cancelled",
};

export default function SimulationJobPage() {
  const { jobId } = useParams<{ jobId: string }>();
  const { job, result, error, resultError, transport, cancel, retryResult } = useSimulationJob(jobId);
  const [cancelling, setCancelling] = useState(false);
  const [cancelError, setCancelError] = useState("");

  async function handleCancel() {
    if (cancelling) return;
    setCancelling(true);
    setCancelError("");
    try {
      await cancel();
    } catch (caught) {
      setCancelError(caught instanceof Error ? caught.message : "Failed to cancel simulation job");
    } finally {
      setCancelling(false);
    }
  }

  if (!job) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        <div className="mx-auto max-w-4xl">
          {error ? (
            <div role="alert" className="rounded-xl border border-red-900 bg-red-950 p-5 text-red-300">{error}</div>
          ) : (
            <p className="text-slate-400">Loading simulation job…</p>
          )}
        </div>
      </main>
    );
  }

  const isTerminal = isTerminalJobStatus(job.status);
  const progress = Math.min(100, Math.max(0, job.progress));

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex flex-wrap items-start justify-between gap-4">
          <div>
            <p className="text-sm font-medium text-cyan-400">Simulation Job</p>
            <h1 className="mt-2 text-3xl font-bold">Simulation Job</h1>
            <p className="mt-2 break-all text-sm text-slate-400">{job.id}</p>
          </div>
          <span className="rounded-full border border-slate-700 px-3 py-1 text-xs text-slate-300">
            Updates via {transport === "sse" ? "server-sent events" : transport === "polling" ? "polling" : "—"}
          </span>
        </header>

        <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <p className="text-sm text-slate-400">Current Stage</p>
              <p className="mt-1 text-xl font-semibold">{stageLabels[job.stage] ?? job.stage}</p>
            </div>

            <div className="flex items-center gap-4">
              <LeaseBadge
                leaseState={job.lease_state}
                leaseOwner={job.lease_owner}
                lastHeartbeatAt={job.last_heartbeat_at}
                leaseExpiresAt={job.lease_expires_at}
              />
              {!isTerminal && (
                <button
                  type="button"
                  onClick={handleCancel}
                  disabled={cancelling || job.status === "cancelling"}
                  className="rounded-lg border border-red-800 px-4 py-2 text-red-300 transition hover:bg-red-950 disabled:cursor-not-allowed disabled:opacity-50"
                >
                  {job.status === "cancelling" ? "Cancel requested…" : cancelling ? "Cancelling…" : "Cancel Job"}
                </button>
              )}
            </div>
          </div>

          <div className="mt-6 h-3 overflow-hidden rounded-full bg-slate-800">
            <div className="h-full bg-cyan-400 transition-all duration-500" style={{ width: `${progress}%` }} />
          </div>
          <div className="mt-2 flex justify-between text-sm text-slate-400">
            <span>{job.status}{(job.attempt ?? 0) > 1 ? ` · attempt ${job.attempt}` : ""}</span>
            <span>{progress}%</span>
          </div>

          <dl className="mt-6 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
            <Field label="City" value={job.city_id} />
            <Field label="Created At" value={new Date(job.created_at).toLocaleString()} />
            <Field label="Started At" value={job.started_at ? new Date(job.started_at).toLocaleString() : "Not started"} />
            <Field label="Completed At" value={job.completed_at ? new Date(job.completed_at).toLocaleString() : "Not completed"} />
          </dl>

          {(job.control_material_version_id || job.rc_material_version_id) && (
            <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2">
              <Field label="Control material version" value={job.control_material_version_id ?? "manual values"} mono />
              <Field label="RC material version" value={job.rc_material_version_id ?? "manual values"} mono />
            </dl>
          )}

          {job.error_message && <Alert>{job.error_message}</Alert>}
          {error && <Alert>{error}</Alert>}
          {cancelError && <Alert>{cancelError}</Alert>}
        </section>

        {job.status === "completed" && !result && (
          <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
            {resultError ? (
              <div className="flex flex-wrap items-center justify-between gap-4">
                <p className="text-red-300">{resultError}</p>
                <button
                  type="button"
                  onClick={() => void retryResult()}
                  className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200 hover:bg-slate-800"
                >
                  Retry loading result
                </button>
              </div>
            ) : (
              <p className="text-slate-400">Loading complete simulation results…</p>
            )}
          </section>
        )}

        {result && (
          <section className="mt-10 space-y-8">
            <div className="grid gap-4 md:grid-cols-3">
              <SummaryCard label="final skin temperature improvement" value={result.summary.final_skin_temperature_improvement_c} />
              <SummaryCard label="average skin temperature improvement" value={result.summary.average_skin_temperature_improvement_c} hint={result.summary.averaging_method ?? undefined} />
              <SummaryCard label="final core temperature improvement" value={result.summary.final_core_temperature_improvement_c} />
            </div>

            <div className="rounded-xl border border-amber-800 bg-amber-950/50 p-4 text-amber-200">
              <p>{result.warning}</p>
              <p className="mt-2 text-sm">{result.environment_model_note}</p>
            </div>

            <WeatherChart weather={result.weather} />
            <WeatherQualityPanel weather={result.weather} />
            <TemperatureChart result={result} />
            <HeatFluxChart result={result} />
            <RadiantEnvironmentChart result={result} />
            <PhysiologyChart result={result} />
            <ModelQualityPanel result={result} />
            <ModelProvenancePanel result={result} />

            <div className="flex flex-wrap gap-3">
              <a href={getSimulationExportUrl(jobId, "csv")} className="rounded-lg bg-cyan-400 px-5 py-2 font-semibold text-slate-950">Export CSV</a>
              <a href={getSimulationExportUrl(jobId, "json")} className="rounded-lg border border-slate-700 px-5 py-2">Export JSON</a>
            </div>
          </section>
        )}
      </div>
    </main>
  );
}

function Field({ label, value, mono = false }: { label: string; value: string; mono?: boolean }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className={`mt-1 ${mono ? "font-mono text-xs text-slate-300" : ""}`}>{value}</dd>
    </div>
  );
}

function Alert({ children }: { children: React.ReactNode }) {
  return (
    <div role="alert" className="mt-5 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{children}</div>
  );
}

function SummaryCard({ label, value, hint }: { label: string; value: number; hint?: string }) {
  return (
    <article className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
      <p className="text-sm text-slate-400">{label}</p>
      <p className="mt-2 text-3xl font-bold text-cyan-300">
        {value.toFixed(3)}<span className="ml-1 text-base font-normal">°C</span>
      </p>
      {hint && <p className="mt-1 font-mono text-xs text-slate-500">{hint}</p>}
    </article>
  );
}
```

### File: `frontend/src/app/simulations/new/page.tsx`
```tsx
"use client";

import { type FormEvent, useState } from "react";

import { HeatFluxChart } from "@/components/charts/heat-flux-chart";
import { PhysiologyChart } from "@/components/charts/physiology-chart";
import { TemperatureChart } from "@/components/charts/temperature-chart";
import { NumberField } from "@/components/forms/number-field";
import { EnvironmentInputFields } from "@/components/simulation/environment-input-fields";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { ModelProvenancePanel } from "@/components/simulation/model-provenance-panel";
import { ModelQualityPanel } from "@/components/simulation/model-quality-panel";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import { runSimulation } from "@/lib/api-client";
import type { SimulationRequest, SimulationResponse } from "@/types/simulation";
import { RadiantEnvironmentChart } from "@/components/charts/radiant-environment-chart";

const initialRequest: SimulationRequest = {
  city: "Dubai",
  duration_minutes: 120,
  output_interval_minutes: 1,

  environment: {
    air_temperature_c: 38,
    mean_radiant_temperature_c: 45,
    sky_temperature_c: 23,
    relative_humidity_percent: 40,
    wind_speed_m_s: 1.5,
    solar_radiation_w_m2: 800,
    sky_view_factor: 0.5,
    direct_normal_irradiance_w_m2: null, 
    diffuse_horizontal_irradiance_w_m2: null, 
    ground_albedo: 0.2
  },

  person: {
    met: 2.6,
    body_mass_kg: 70,
    body_surface_area_m2: 1.8,
    initial_core_temperature_c: 36.8,
    initial_skin_temperature_c: 33.7,
    position: "standing",
  },

  control_material: {
    name: "Ordinary clothing",
    clothing_insulation_clo: 0.5,
    clothing_area_factor: null,
    solar_reflectance: 0.4,
    solar_transmittance: 0,
    infrared_emissivity: 0.8,
    projected_solar_area_factor: 0.25,
  },

  rc_material: {
    name: "Radiative Cooling Clothing",
    clothing_insulation_clo: 0.4,
    clothing_area_factor: null,
    solar_reflectance: 0.92,
    solar_transmittance: 0,
    infrared_emissivity: 0.95,
    projected_solar_area_factor: 0.25,
  },
};

export default function NewSimulationPage() {
  const [request, setRequest] = useState<SimulationRequest>(initialRequest);
  const [result, setResult] = useState<SimulationResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    setLoading(true);
    setError("");

    try {
      const response = await runSimulation(request);
      setResult(response);
    } catch (caughtError) {
      setError(
        caughtError instanceof Error ? caughtError.message : "Simulation failed",
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header>
          <p className="text-sm font-medium text-cyan-400">
            Simulation Engine Prototype
          </p>

          <h1 className="mt-2 text-3xl font-bold">
            Create New Radiative Cooling Clothing Simulation
          </h1>

          <p className="mt-3 max-w-3xl text-slate-400">
            Compare the thermal performance of ordinary clothing and radiative
            cooling clothing under specified environmental conditions. The
            simulation tracks transient core, skin and clothing-surface
            temperature, heat flux components and thermoregulatory response.
          </p>
        </header>

        <form onSubmit={handleSubmit} className="mt-10 space-y-8">
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Basic Scenario</h2>

            <div className="mt-5 grid gap-5 md:grid-cols-3">
              <label className="block">
                <span className="mb-2 block text-sm text-slate-300">City</span>

                <input
                  value={request.city}
                  onChange={(event) =>
                    setRequest({ ...request, city: event.target.value })
                  }
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 outline-none focus:border-cyan-500"
                />
              </label>

              <NumberField
                label="Simulation Duration"
                suffix="min"
                value={request.duration_minutes}
                min={1}
                max={1440}
                step={1}
                onChange={(value) =>
                  setRequest({ ...request, duration_minutes: value })
                }
              />

              <NumberField
                label="Output Interval"
                suffix="min"
                value={request.output_interval_minutes}
                min={1}
                max={60}
                step={1}
                onChange={(value) =>
                  setRequest({ ...request, output_interval_minutes: value })
                }
              />
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Environmental Parameters</h2>

            <div className="mt-5">
              <EnvironmentInputFields
                environment={request.environment}
                onChange={(environment) =>
                  setRequest({ ...request, environment })
                }
              />
            </div>
          </section>

          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Person</h2>

            <div className="mt-5">
              <PersonInputFields
                person={request.person}
                onChange={(person) => setRequest({ ...request, person })}
              />
            </div>
          </section>

          <div className="grid gap-8 lg:grid-cols-2">
            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <h2 className="text-xl font-semibold">Control Clothing</h2>

              <div className="mt-5">
                <MaterialInputFields
                  material={request.control_material}
                  enableLibrary
                  onChange={(material) =>
                    setRequest({ ...request, control_material: material })
                  }
                />
              </div>
            </section>

            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <h2 className="text-xl font-semibold">
                Radiative Cooling Clothing
              </h2>

              <div className="mt-5">
                <MaterialInputFields
                  material={request.rc_material}
                  enableLibrary
                  onChange={(material) =>
                    setRequest({ ...request, rc_material: material })
                  }
                />
              </div>
            </section>
          </div>

          <button
            type="submit"
            disabled={loading}
            className="rounded-xl bg-cyan-400 px-8 py-3 font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {loading ? "Numerical solution in progress..." : "Start simulation"}
          </button>

          {error && (
            <div className="rounded-xl border border-red-900 bg-red-950 p-4 text-red-300">
              {error}
            </div>
          )}
        </form>

        {result && (
          <section className="mt-12 space-y-8">
            <SummaryCards result={result} />

            <div className="rounded-xl border border-amber-800 bg-amber-950/50 p-4 text-sm text-amber-200">
              {result.warning}
            </div>

            <TemperatureChart result={result} />
            <PhysiologyChart result={result} />
            <HeatFluxChart result={result} />
            <RadiantEnvironmentChart result={result} />
            <ModelQualityPanel result={result} />
            <ModelProvenancePanel result={result} />
          </section>
        )}
      </div>
    </main>
  );
}

function SummaryCards({ result }: { result: SimulationResponse }) {
  const cards = [
    {
      label: "Final Skin Temperature Improvement",
      value: result.summary.final_skin_temperature_improvement_c,
    },
    {
      label: "Average Skin Temperature Improvement",
      value: result.summary.average_skin_temperature_improvement_c,
    },
    {
      label: "Final Core Temperature Improvement",
      value: result.summary.final_core_temperature_improvement_c,
    },
    {
      label: "RC Final Skin Temperature",
      value: result.radiative_cooling.final_skin_temperature_c,
    },
  ];

  return (
    <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
      {cards.map((card) => (
        <div
          key={card.label}
          className="rounded-2xl border border-slate-800 bg-slate-900 p-5"
        >
          <p className="text-sm text-slate-400">{card.label}</p>

          <p className="mt-2 text-3xl font-bold text-cyan-300">
            {card.value.toFixed(3)}
            <span className="ml-1 text-base font-normal">°C</span>
          </p>
        </div>
      ))}
    </div>
  );
}
```

### File: `frontend/src/app/simulations/page.tsx`
```tsx
"use client";

import Link from "next/link";
import {
  useEffect,
  useState,
} from "react";

import {
  getSimulationJobs,
} from "@/lib/api-client";
import type {
  SimulationJob,
} from "@/types/simulation";


export default function SimulationJobsPage() {
  const [jobs, setJobs] =
    useState<SimulationJob[]>([]);

  const [loading, setLoading] =
    useState(true);

  useEffect(() => {
    async function loadJobs() {
      try {
        const response =
          await getSimulationJobs();

        setJobs(response.items);
      } finally {
        setLoading(false);
      }
    }

    void loadJobs();

    const timer = window.setInterval(
      loadJobs,
      5000,
    );

    return () => {
      window.clearInterval(timer);
    };
  }, []);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex items-center justify-between">
          <div>
            <p className="text-sm text-cyan-400">
              Simulation Jobs
            </p>

            <h1 className="mt-2 text-3xl font-bold">
              Simulation Jobs
            </h1>
          </div>

          <Link
            href="/simulations/weather"
            className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950"
          >
            New Simulation
          </Link>
        </header>

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left">
            <thead className="bg-slate-900 text-sm text-slate-400">
              <tr>
                <th className="px-5 py-4">
                  Job
                </th>
                <th className="px-5 py-4">
                  City
                </th>
                <th className="px-5 py-4">
                  Status
                </th>
                <th className="px-5 py-4">
                  Progress
                </th>
                <th className="px-5 py-4">
                  Created At
                </th>
              </tr>
            </thead>

            <tbody>
              {jobs.map((job) => (
                <tr
                  key={job.id}
                  className="border-t border-slate-800"
                >
                  <td className="px-5 py-4">
                    <Link
                      href={`/simulations/${job.id}`}
                      className="font-medium text-cyan-300 hover:underline"
                    >
                      {job.id.slice(0, 8)}
                    </Link>
                  </td>

                  <td className="px-5 py-4">
                    {job.city_id}
                  </td>

                  <td className="px-5 py-4">
                    <StatusBadge
                      status={job.status}
                    />
                  </td>

                  <td className="px-5 py-4">
                    {job.progress}%
                  </td>

                  <td className="px-5 py-4 text-sm text-slate-400">
                    {new Date(
                      job.created_at,
                    ).toLocaleString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          {loading && (
            <div className="p-10 text-center text-slate-400">
              Loading…
            </div>
          )}
        </section>
      </div>
    </main>
  );
}


function StatusBadge({
  status,
}: {
  status: string;
}) {
  const colors: Record<string, string> = {
    completed:
      "bg-emerald-950 text-emerald-300",
    running:
      "bg-cyan-950 text-cyan-300",
    queued:
      "bg-amber-950 text-amber-300",
    failed:
      "bg-red-950 text-red-300",
    cancelled:
      "bg-slate-800 text-slate-300",
  };

  return (
    <span
      className={`rounded-full px-3 py-1 text-xs font-medium ${
        colors[status]
        ?? "bg-slate-800 text-slate-300"
      }`}
    >
      {status}
    </span>
  );
}
```

### File: `frontend/src/app/simulations/weather/page.tsx`
```tsx
"use client";

import { PersonInputFields } from "@/components/simulation/person-input-fields";
import {
  type FormEvent,
  useEffect,
  useState,
} from "react";
import { useRouter } from "next/navigation";

import {
  createSimulationJob,
  getCities,
} from "@/lib/api-client";
import type {
  City,
  WeatherSimulationRequest,
} from "@/types/simulation";
import { NumberField } from "@/components/forms/number-field";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { getDefaultSimulationDateTime } from "@/lib/date-defaults";
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS } from "@/lib/environment-assumptions";
import { EnvironmentAssumptionsFields } from "@/components/simulation/environment-assumptions-fields";


const initialRequest: WeatherSimulationRequest = {
  city_id: "dubai",
  start_time_local: getDefaultSimulationDateTime(), 
  duration_minutes: 120,
  output_interval_minutes: 1,
  environment_assumptions: DEFAULT_ENVIRONMENT_ASSUMPTIONS,

  person: {
    met: 2.6,
    body_surface_area_m2: 1.8,
    initial_core_temperature_c: 36.8,
    initial_skin_temperature_c: 33.7,
    body_mass_kg: 70,
    position: "standing",
  },

  control_material: {
    name: "Ordinary clothing",
    clothing_insulation_clo: 0.5,
    solar_reflectance: 0.4,
    solar_transmittance: 0,
    infrared_emissivity: 0.8,
    projected_solar_area_factor: 0.25,
    clothing_area_factor: null,
  },

  rc_material: {
    name: "Radiative Cooling Clothing",
    clothing_insulation_clo: 0.4,
    solar_reflectance: 0.92,
    solar_transmittance: 0,
    infrared_emissivity: 0.95,
    projected_solar_area_factor: 0.25,
    clothing_area_factor: null,
  },
};


export default function WeatherSimulationPage() {
  const router = useRouter();

  const [cities, setCities] =
    useState<City[]>([]);

  const [request, setRequest] =
    useState<WeatherSimulationRequest>(
      initialRequest,
    );

  const [loadingCities, setLoadingCities] =
    useState(true);

  const [submitting, setSubmitting] =
    useState(false);

  const [error, setError] =
    useState("");


  useEffect(() => {
    let cancelled = false;

    async function loadCities() {
      setLoadingCities(true);
      setError("");

      try {
        const cityList = await getCities();

        if (!cancelled) {
          setCities(cityList);
        }
      } catch (caughtError) {
        if (!cancelled) {
          setError(
            caughtError instanceof Error
              ? caughtError.message
              : "Unable to load city list",
          );
        }
      } finally {
        if (!cancelled) {
          setLoadingCities(false);
        }
      }
    }

    void loadCities();

    return () => {
      cancelled = true;
    };
  }, []);


  async function handleSubmit(
    event: FormEvent<HTMLFormElement>,
  ) {
    event.preventDefault();

    if (submitting) {
      return;
    }

    setSubmitting(true);
    setError("");

    try {
      const job =
        await createSimulationJob(request);

      router.push(
        `/simulations/${job.id}`,
      );
    } catch (caughtError) {
      setError(
        caughtError instanceof Error
          ? caughtError.message
          : "Unable to create simulation job",
      );

      setSubmitting(false);
    }
  }


  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header>
          <p className="text-sm font-medium text-cyan-400">
            Historical Weather Simulation
          </p>

          <h1 className="mt-2 text-3xl font-bold">
            Historical Weather-Driven Simulation
          </h1>

          <p className="mt-3 max-w-3xl text-slate-400">
            Using ERA5 historical hourly weather data,
            create asynchronous dynamic simulation tasks for ordinary clothing and radiative cooling clothing.
          </p>
        </header>

        <form
          onSubmit={handleSubmit}
          className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6"
        >
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <label className="block">
              <span className="mb-2 block text-sm text-slate-300">
                City
              </span>

              <select
                value={request.city_id}
                disabled={
                  loadingCities
                  || submitting
                }
                onChange={(event) => {
                  setRequest((current) => ({
                    ...current,
                    city_id: event.target.value,
                  }));
                }}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50"
              >
                {loadingCities && (
                  <option value="">
                    Loading cities…
                  </option>
                )}

                {!loadingCities
                  && cities.length === 0 && (
                    <option value="">
                      No available cities
                    </option>
                  )}

                {cities.map((city) => (
                  <option
                    key={city.id}
                    value={city.id}
                  >
                    {city.name}－
                    {city.climate_type}
                  </option>
                ))}
              </select>
            </label>

            <label className="block">
              <span className="mb-2 block text-sm text-slate-300">
                Local Start Time
              </span>

              <input
                type="datetime-local"
                required
                value={
                  request.start_time_local
                }
                disabled={submitting}
                onChange={(event) => {
                  setRequest((current) => ({
                    ...current,
                    start_time_local:
                      event.target.value,
                  }));
                }}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50"
              />
            </label>

            <label className="block">
              <span className="mb-2 block text-sm text-slate-300">
                Simulation Duration (Minutes)
              </span>

              <input
                type="number"
                required
                min={1}
                max={1440}
                step={1}
                value={
                  request.duration_minutes
                }
                disabled={submitting}
                onChange={(event) => {
                  setRequest((current) => ({
                    ...current,
                    duration_minutes: Number(
                      event.target.value,
                    ),
                  }));
                }}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50"
              />
            </label>
            <NumberField
              label="Output Interval"
              suffix="min"
              value={request.output_interval_minutes}
              min={1} max={60} step={1}
              disabled={submitting}
              onChange={(value) =>
                setRequest((current) => ({ ...current, output_interval_minutes: value }))
              }
            />
          </div>

          <section className="mt-8 rounded-xl border border-slate-800 bg-slate-950/50 p-5">
            <h2 className="text-lg font-semibold">Person</h2>

            <p className="mt-1 text-sm text-slate-400">
              Body mass sets the core and skin heat capacities used by the
              transient solver (Stage 3).
            </p>

            <div className="mt-4">
              <PersonInputFields
                person={request.person}
                disabled={submitting}
                onChange={(person) =>
                  setRequest((current) => ({ ...current, person }))
                }
              />
            </div>
          </section>

          <div className="mt-8">
            <EnvironmentAssumptionsFields
              value={request.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS}
              disabled={submitting}
              onChange={(environment_assumptions) =>
                setRequest((current) => ({ ...current, environment_assumptions }))
              }
            />
          </div>

          <div className="mt-8 grid gap-6 lg:grid-cols-2">
            <section className="rounded-xl border border-slate-800 bg-slate-950/50 p-5">
              <h2 className="text-lg font-semibold">Control Clothing</h2>
              <div className="mt-4">
                <MaterialInputFields
                  material={request.control_material}
                  showName
                  enableLibrary
                  disabled={submitting}
                  onChange={(control_material) =>
                    setRequest((current) => ({ ...current, control_material }))
                  }
                />
              </div>
            </section>

            <section className="rounded-xl border border-slate-800 bg-slate-950/50 p-5">
              <h2 className="text-lg font-semibold">Radiative Cooling Clothing</h2>
              <div className="mt-4">
                <MaterialInputFields
                  material={request.rc_material}
                  showName
                  enableLibrary
                  disabled={submitting}
                  onChange={(rc_material) =>
                    setRequest((current) => ({ ...current, rc_material }))
                  }
                />
              </div>
            </section>
          </div>

          <button
            type="submit"
            disabled={
              submitting
              || loadingCities
              || cities.length === 0
            }
            className="mt-6 rounded-xl bg-cyan-400 px-7 py-3 font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {submitting
              ? "Simulation task being set up..."
              : "Create Historical Weather Simulation Task"}
          </button>

          {error && (
            <div
              role="alert"
              className="mt-5 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300"
            >
              {error}
            </div>
          )}
        </form>

        <section className="mt-8 rounded-xl border border-slate-800 bg-slate-900/50 p-5 text-sm text-slate-400">
          <h2 className="font-semibold text-slate-200">
            Asynchronous Task Flow
          </h2>

          <ol className="mt-3 list-inside list-decimal space-y-2">
            <li>
              The frontend submits the simulation configuration to FastAPI.
            </li>
            <li>
              The backend creates a task record in PostgreSQL.
            </li>
            <li>
              The Celery Worker downloads weather data and executes the numerical simulation.
            </li>
            <li>
              Upon successful creation, the page will automatically redirect to the task progress page.
            </li>
          </ol>
        </section>
      </div>
    </main>
  );
}
```

### File: `frontend/src/app/surrogate/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { SelectField } from "@/components/forms/select-field";
import {
  backfillSurrogateAnchors,
  cancelSurrogateDataset,
  getSurrogateReportUrl,
  listSurrogateDatasets,
  listSurrogateModels,
  trainSurrogateModel,
} from "@/lib/api-client";
import { METRIC_LABELS } from "@/lib/optimization-labels";
import { formatRelativeTime } from "@/lib/relative-time";
import { acceptedUses, isUsableModel } from "@/lib/screening";
import type { MetricName } from "@/types/optimization";
import type {
  FeatureSet,
  SurrogateDataset,
  SurrogateModel,
  TargetMode,
} from "@/types/surrogate";

const ACTIVE_DATASET = new Set(["running", "finalizing"]);
const ACTIVE_MODEL = new Set(["queued", "training"]);
const TARGET_MODE_LABELS: Record<TargetMode, string> = {
  absolute: "Absolute",
  anchored_residual: "Anchored residual",
};

function missingAnchors(dataset: SurrogateDataset): number {
  return Math.max(0, dataset.completed_chunks - dataset.anchored_chunks);
}

export default function SurrogatePage() {
  const [datasets, setDatasets] = useState<SurrogateDataset[]>([]);
  const [models, setModels] = useState<SurrogateModel[]>([]);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState<string | null>(null);
  const [revision, setRevision] = useState(0);
  const [backfilling, setBackfilling] = useState<string[]>([]);
  const [featureSet, setFeatureSet] = useState<FeatureSet>("physics_informed");
  const [targetMode, setTargetMode] = useState<TargetMode>("anchored_residual");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const [d, m] = await Promise.all([
          listSurrogateDatasets(),
          listSurrogateModels(),
        ]);
        if (disposed) return;
        setDatasets(d.items);
        setModels(m.items);
        setError("");
        const pendingBackfill = d.items.some(
          (x) => backfilling.includes(x.id) && missingAnchors(x) > 0,
        );
        if (
          pendingBackfill ||
          d.items.some((x) => ACTIVE_DATASET.has(x.status)) ||
          m.items.some((x) => ACTIVE_MODEL.has(x.status))
        ) {
          timer = window.setTimeout(load, 5000);
        }
      } catch (caught) {
        if (!disposed) {
          setError(
            caught instanceof Error ? caught.message : "Unable to load",
          );
        }
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [revision, backfilling]);

  async function run(id: string, action: () => Promise<unknown>) {
    setBusy(id);
    try {
      await action();
      setRevision((r) => r + 1);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Request failed");
    } finally {
      setBusy(null);
    }
  }

  function train(dataset: SurrogateDataset) {
    const suffix =
      targetMode === "anchored_residual" ? "anchored" : "absolute";
    return run(dataset.id, () =>
      trainSurrogateModel({
        name: `${dataset.name} ${suffix} ${featureSet}`,
        dataset_id: dataset.id,
        feature_set: featureSet,
        target_mode: targetMode,
      }),
    );
  }

  function backfill(dataset: SurrogateDataset) {
    setBackfilling((current) =>
      current.includes(dataset.id) ? current : [...current, dataset.id],
    );
    return run(dataset.id, () => backfillSurrogateAnchors(dataset.id));
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Machine Learning</p>
            <h1 className="mt-2 text-3xl font-bold">
              Physics-trained Surrogate Models
            </h1>
            <p className="mt-3 max-w-4xl text-slate-400">
              Datasets are generated by the physics engine. Anchored-residual
              models learn the difference to the base garment, whose metrics are
              simulated once per sample day (ADR 0014). Models are accepted only
              if leave-one-city and leave-one-season errors meet their
              thresholds; otherwise results come from physics.
            </p>
          </div>
          <div className="flex gap-3">
            <Link
              href="/surrogate/screenings"
              className="rounded-lg border border-cyan-700 px-5 py-2.5 text-cyan-300"
            >
              Screenings
            </Link>
            <Link
              href="/surrogate/sweep"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950"
            >
              Quick sweep
            </Link>
          </div>
        </header>

        {error && (
          <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
          <h2 className="text-lg font-semibold">Training options</h2>
          <div className="mt-4 grid gap-5 md:grid-cols-3">
            <SelectField<TargetMode>
              label="Target"
              value={targetMode}
              options={[
                {
                  value: "anchored_residual",
                  label: "Anchored residual (recommended)",
                },
                { value: "absolute", label: "Absolute (Stage 13/14)" },
              ]}
              hint="Anchored models need physics anchors on every chunk."
              onChange={setTargetMode}
            />
            <SelectField<FeatureSet>
              label="Feature set"
              value={featureSet}
              options={[
                { value: "physics_informed", label: "Physics-informed" },
                { value: "base", label: "Base" },
              ]}
              onChange={setFeatureSet}
            />
          </div>
        </section>

        <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900">
          <h2 className="p-5 text-xl font-semibold">Datasets</h2>
          <table className="w-full min-w-[64rem] text-left text-sm">
            <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-3">Name</th>
                <th className="px-5 py-3">Status</th>
                <th className="px-5 py-3">Chunks</th>
                <th className="px-5 py-3">Anchors</th>
                <th className="px-5 py-3">Rows</th>
                <th className="px-5 py-3">Physics</th>
                <th className="px-5 py-3">Created</th>
                <th className="px-5 py-3" />
              </tr>
            </thead>
            <tbody>
              {datasets.map((d) => {
                const finished =
                  d.status === "completed" || d.status === "partial_completed";
                const missing = missingAnchors(d);
                const anchoredBlocked =
                  targetMode === "anchored_residual" && missing > 0;
                return (
                  <tr key={d.id} className="border-t border-slate-800">
                    <td className="px-5 py-3">
                      {d.name}
                      <p className="font-mono text-xs text-slate-500">
                        {d.id.slice(0, 8)}
                      </p>
                    </td>
                    <td className="px-5 py-3">
                      {d.status}
                      {d.error_message && (
                        <p className="text-xs text-red-300">
                          {d.error_message}
                        </p>
                      )}
                    </td>
                    <td className="px-5 py-3">
                      {d.completed_chunks} / {d.total_chunks}
                      {d.failed_chunks > 0 && (
                        <span className="ml-2 text-red-300">
                          {d.failed_chunks} failed
                        </span>
                      )}
                    </td>
                    <td
                      className={`px-5 py-3 ${
                        missing > 0 ? "text-amber-300" : "text-emerald-300"
                      }`}
                    >
                      {d.anchored_chunks} / {d.completed_chunks}
                    </td>
                    <td className="px-5 py-3">
                      {d.row_count.toLocaleString()}
                    </td>
                    <td className="px-5 py-3 font-mono text-xs">
                      {d.model_version}
                    </td>
                    <td className="px-5 py-3 text-slate-400">
                      {formatRelativeTime(d.created_at)}
                    </td>
                    <td className="space-x-2 px-5 py-3 text-right">
                      {finished && missing > 0 && (
                        <button
                          type="button"
                          disabled={busy === d.id}
                          onClick={() => backfill(d)}
                          className="rounded-lg border border-amber-700 px-3 py-1.5 text-amber-300 disabled:opacity-50"
                        >
                          {backfilling.includes(d.id)
                            ? "Backfilling…"
                            : "Backfill anchors"}
                        </button>
                      )}
                      {finished && (
                        <button
                          type="button"
                          disabled={busy === d.id || anchoredBlocked}
                          title={
                            anchoredBlocked
                              ? "Backfill anchors first"
                              : undefined
                          }
                          onClick={() => train(d)}
                          className="rounded-lg border border-cyan-700 px-3 py-1.5 text-cyan-300 disabled:opacity-50"
                        >
                          Train model
                        </button>
                      )}
                      {d.status === "running" && (
                        <button
                          type="button"
                          disabled={busy === d.id}
                          onClick={() =>
                            run(d.id, () => cancelSurrogateDataset(d.id))
                          }
                          className="rounded-lg border border-red-800 px-3 py-1.5 text-red-300 disabled:opacity-50"
                        >
                          Cancel
                        </button>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
          {datasets.length === 0 && (
            <p className="p-5 text-sm text-slate-500">
              No datasets yet. Create one with{" "}
              <span className="font-mono">
                scripts/run_stage13_experiments.py
              </span>
              .
            </p>
          )}
        </section>

        <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900">
          <h2 className="p-5 text-xl font-semibold">Models</h2>
          <table className="w-full min-w-[64rem] text-left text-sm">
            <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-3">Name</th>
                <th className="px-5 py-3">Status</th>
                <th className="px-5 py-3">Target</th>
                <th className="px-5 py-3">Leave-one-city MAE</th>
                <th className="px-5 py-3">Created</th>
                <th className="px-5 py-3" />
              </tr>
            </thead>
            <tbody>
              {models.map((m) => (
                <tr key={m.id} className="border-t border-slate-800">
                  <td className="px-5 py-3">
                    {m.name}
                    <p className="font-mono text-xs text-slate-500">
                      {m.id.slice(0, 8)}
                    </p>
                  </td>
                  <td className="px-5 py-3">
                    {m.status}
                    {m.status === "completed" && <UseBadges model={m} />}
                    {m.stale && (
                      <span className="ml-2 rounded-full bg-red-950 px-2 py-0.5 text-xs text-red-300">
                        stale
                      </span>
                    )}
                    {m.outdated && (
                      <span className="ml-2 rounded-full bg-red-950 px-2 py-0.5 text-xs text-red-300">
                        outdated – retrain
                      </span>
                    )}
                    {m.error_message && (
                      <p className="text-xs text-red-300">{m.error_message}</p>
                    )}
                  </td>
                  <td className="px-5 py-3 text-xs">
                    {TARGET_MODE_LABELS[m.target_mode] ?? m.target_mode}
                  </td>
                  <td className="px-5 py-3 text-xs text-slate-300">
                    {Object.entries(m.headline_mae).map(([t, v]) => (
                      <p key={t}>
                        {METRIC_LABELS[t as MetricName] ?? t}:{" "}
                        <span className="font-mono">{v?.toFixed(4)}</span>
                      </p>
                    ))}
                  </td>
                  <td className="px-5 py-3 text-slate-400">
                    {formatRelativeTime(m.created_at)}
                  </td>
                  <td className="space-x-3 px-5 py-3 text-right">
                    {m.status === "completed" && (
                      <>
                        <a
                          href={getSurrogateReportUrl(m.id)}
                          className="text-cyan-300 underline"
                        >
                          Report
                        </a>
                        <Link
                          href={`/surrogate/sweep?model=${m.id}`}
                          className="text-cyan-300 underline"
                        >
                          Sweep
                        </Link>
                      </>
                    )}
                    {isUsableModel(m) && (
                      <Link
                        href={`/surrogate/screenings/new?model=${m.id}`}
                        className="text-cyan-300 underline"
                      >
                        Screen
                      </Link>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>
      </div>
    </main>
  );
}

function UseBadges({ model }: { model: SurrogateModel }) {
  const uses = acceptedUses(model);
  if (uses.length === 0) {
    return (
      <span className="ml-2 rounded-full bg-amber-950 px-2 py-0.5 text-xs text-amber-300">
        rejected
      </span>
    );
  }
  return (
    <>
      {uses.map((use) => (
        <span
          key={use}
          title={
            use === "prediction"
              ? "Trusted interactive values"
              : "Screening and warm start (physics-verified)"
          }
          className="ml-2 rounded-full bg-emerald-950 px-2 py-0.5 text-xs text-emerald-300"
        >
          {use}
        </span>
      ))}
    </>
  );
}
```

### File: `frontend/src/app/surrogate/screenings/[screeningId]/page.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";
import type { Data } from "plotly.js";

import { cancelScreening, getScreening } from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { METRIC_LABELS, OBJECTIVE_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { ROLE_LABELS, TERMINAL_SCREENING, simulationBudget } from "@/lib/screening";
import type { DecisionVariableName, MetricName } from "@/types/optimization";
import type {
  CandidateRole, ScreeningCandidate, ScreeningDetail, ScreeningResult, ScreeningTargetError,
} from "@/types/surrogate";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });
const ROLE_COLORS: Record<CandidateRole, string> = { top: "#22d3ee", audit: "#f59e0b", base: "#f8fafc" };

export default function ScreeningDetailPage() {
  const { screeningId } = useParams<{ screeningId: string }>();
  const [detail, setDetail] = useState<ScreeningDetail | null>(null);
  const [error, setError] = useState("");
  const [revision, setRevision] = useState(0);
  const [cancelling, setCancelling] = useState(false);

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const d = await getScreening(screeningId);
        if (disposed) return;
        setDetail(d);
        setError("");
        if (!TERMINAL_SCREENING.has(d.status)) timer = window.setTimeout(load, 3000);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load screening");
        timer = window.setTimeout(load, 5000);
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [screeningId, revision]);

  async function handleCancel() {
    setCancelling(true);
    try {
      await cancelScreening(screeningId);
      setRevision((r) => r + 1);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to cancel");
    } finally {
      setCancelling(false);
    }
  }

  if (!detail) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error ? <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
               : <p className="text-slate-400">Loading…</p>}
      </main>
    );
  }

  const terminal = TERMINAL_SCREENING.has(detail.status);
  const result = detail.result;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate/screenings" className="hover:text-white">Screenings</Link> / <span className="text-slate-200">{detail.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{detail.name}</h1>
              <p className="mt-1 text-sm text-slate-400">
                {detail.request.city_ids.join(", ")} · {detail.request.year} · months {detail.request.months.join(", ")} ·{" "}
                {detail.request.objective.sense} {OBJECTIVE_LABELS[detail.request.objective.metric]}
              </p>
            </div>
            {!terminal && (
              <button type="button" onClick={handleCancel} disabled={cancelling || Boolean(detail.cancel_requested_at)}
                className="rounded-lg border border-red-800 px-4 py-2 text-red-300 disabled:opacity-50">
                {detail.cancel_requested_at ? "Cancel requested…" : "Cancel"}
              </button>
            )}
          </div>
          <div className="mt-5 h-3 overflow-hidden rounded-full bg-slate-800">
            <div className="h-full bg-cyan-400 transition-all" style={{ width: `${detail.progress}%` }} />
          </div>
          <p className="mt-2 text-sm text-slate-400">{detail.status} · {detail.stage} · {detail.progress}%</p>
          {detail.error_message && <p className="mt-3 text-sm text-red-300">{detail.error_message}</p>}
          {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
        </section>

        {result && <Summary result={result} />}
        {result && result.warnings.length > 0 && (
          <section className="rounded-2xl border border-amber-800 bg-amber-950/30 p-6">
            <h2 className="text-lg font-semibold text-amber-200">Warnings</h2>
            <ul className="mt-3 list-inside list-disc space-y-2 text-sm text-amber-100">
              {result.warnings.map((w) => <li key={w}>{w}</li>)}
            </ul>
          </section>
        )}
        {result?.recommended && <Recommended result={result} candidate={result.recommended} />}
        {result && <AgreementPlot result={result} />}
        {result && <CandidateTable result={result} />}
        {result && (result.top_errors.length > 0 || result.audit_errors.length > 0) && (
          <div className="grid gap-6 lg:grid-cols-2">
            <ErrorTable title="Surrogate error on top-k" rows={result.top_errors} />
            <ErrorTable title="Surrogate error on random audit" rows={result.audit_errors} />
          </div>
        )}
        {result && result.skipped_samples.length > 0 && (
          <details className="rounded-2xl border border-slate-800 bg-slate-900 p-6 text-sm">
            <summary className="cursor-pointer font-semibold">Excluded sample days ({result.skipped_samples.length})</summary>
            <ul className="mt-3 space-y-1 text-slate-400">
              {result.skipped_samples.map((s, i) => (
                <li key={i}><span className="font-mono text-amber-300">{s.reason_code}</span> {s.city_id} {s.sample_date_local}: {s.message}</li>
              ))}
            </ul>
          </details>
        )}
      </div>
    </main>
  );
}

function Summary({ result }: { result: ScreeningResult }) {
  const budget = simulationBudget(result);
  const cards: [string, string][] = [
    ["Sample days (in domain / total)", `${result.in_domain_sample_count} / ${result.sample_count}`],
    ["Valid materials", `${result.valid_material_count} (${result.rejected_material_count} impossible)`],
    ["Surrogate-feasible", String(result.surrogate_feasible_count)],
    ["Physics simulations used", budget.used.toLocaleString()],
    ["Full-physics equivalent", budget.full.toLocaleString()],
    ["Saving", budget.ratio === null ? "—" : `${budget.ratio.toFixed(1)}×`],
    ["Top-k rank agreement (Spearman)", formatNumber(result.top_k_spearman, 2)],
    ["Surrogate rank 1 confirmed", result.top1_confirmed === null ? "—" : result.top1_confirmed ? "yes" : "no"],
  ];
  return (
    <section className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
      {cards.map(([label, value]) => (
        <div key={label} className="rounded-xl border border-slate-800 bg-slate-900 p-5">
          <p className="text-sm text-slate-400">{label}</p>
          <p className="mt-2 text-xl font-semibold text-cyan-300">{value}</p>
        </div>
      ))}
      <p className="text-xs text-slate-500 md:col-span-2 lg:col-span-4">
        target mode {result.target_mode} · ranking {result.ranking} · prediction {result.prediction_seconds.toFixed(2)} s ·
        physics {result.physics_seconds.toFixed(1)} s · model {result.model_version} · fingerprint {result.parameter_fingerprint.slice(0, 12)}…
      </p>
    </section>
  );
}

function usedMetrics(result: ScreeningResult): MetricName[] {
  const metrics = new Set<MetricName>(result.constraints.map((c) => c.metric));
  if (result.objective.metric !== "material_demand") metrics.add(result.objective.metric);
  return [...metrics];
}

function Recommended({ result, candidate }: { result: ScreeningResult; candidate: ScreeningCandidate }) {
  return (
    <section className={`rounded-2xl border p-6 ${candidate.physics_feasible ? "border-emerald-800 bg-emerald-950/30" : "border-red-800 bg-red-950/30"}`}>
      <p className="text-sm uppercase tracking-wide opacity-70">Recommended (physics rank 1)</p>
      <p className="mt-1 text-lg">
        {Object.entries(candidate.parameters).map(([k, v]) => `${VARIABLE_LABELS[k as DecisionVariableName] ?? k} = ${v.toFixed(3)}`).join(" · ")}
      </p>
      <p className="mt-2 text-sm text-slate-300">
        {candidate.physics_feasible ? "Satisfies all constraints in physics." : "No verified candidate satisfies the constraints; this one has the smallest violation."}
        {" "}Surrogate rank {candidate.surrogate_rank ?? "—"}.
      </p>
      <dl className="mt-4 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
        {usedMetrics(result).map((m) => (
          <div key={m}>
            <dt className="text-slate-400">{METRIC_LABELS[m]}</dt>
            <dd className="mt-1 font-mono">physics {formatNumber(candidate.physics?.[m], 3)} · surrogate {formatNumber(candidate.surrogate[m]?.value, 3)}</dd>
          </div>
        ))}
      </dl>
    </section>
  );
}

function AgreementPlot({ result }: { result: ScreeningResult }) {
  const metric = result.objective.metric;
  if (metric === "material_demand" || result.candidates.every((c) => c.physics === null)) return null;

  const roles: CandidateRole[] = ["top", "audit", "base"];
  const traces: Data[] = roles.map((role) => {
    const cs = result.candidates.filter((c) => c.role === role && c.physics !== null && c.surrogate[metric]);
    return {
      type: "scatter", mode: "markers", name: ROLE_LABELS[role],
      x: cs.map((c) => c.surrogate[metric].value),
      y: cs.map((c) => c.physics![metric]),
      error_x: {
        type: "data", symmetric: false,
        array: cs.map((c) => c.surrogate[metric].upper - c.surrogate[metric].value),
        arrayminus: cs.map((c) => c.surrogate[metric].value - c.surrogate[metric].lower),
      },
      marker: { color: ROLE_COLORS[role], size: 10 },
    };
  });
  const values = result.candidates.flatMap((c) =>
    c.physics ? [c.physics[metric], c.surrogate[metric]?.lower ?? c.physics[metric], c.surrogate[metric]?.upper ?? c.physics[metric]] : [],
  );
  const low = Math.min(...values);
  const high = Math.max(...values);
  traces.push({ type: "scatter", mode: "lines", name: "y = x", x: [low, high], y: [low, high],
    line: { color: "#64748b", dash: "dash" }, hoverinfo: "skip" });

  return (
    <section className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-4 text-xl font-semibold">Surrogate vs physics: {METRIC_LABELS[metric]}</h2>
      <Plot data={traces}
        layout={{
          autosize: true, height: 440, paper_bgcolor: "#0f172a", plot_bgcolor: "#0f172a",
          font: { color: "#cbd5e1" }, margin: { l: 65, r: 30, t: 20, b: 60 },
          xaxis: { title: { text: "Surrogate (aggregated interval)" }, gridcolor: "#334155" },
          yaxis: { title: { text: "Physics" }, gridcolor: "#334155" },
          legend: { orientation: "h", y: -0.25 },
        }}
        config={{ responsive: true, displaylogo: false }} useResizeHandler style={{ width: "100%", height: "100%" }} />
    </section>
  );
}

function CandidateTable({ result }: { result: ScreeningResult }) {
  const parameterNames = Object.keys(result.candidates[0]?.parameters ?? {});
  const metrics = usedMetrics(result);
  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Verified candidates</h2>
      <table className="mt-4 w-full min-w-[64rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Role</th><th className="px-3 py-2">Surrogate rank</th><th className="px-3 py-2">Physics rank</th>
            {parameterNames.map((p) => <th key={p} className="px-3 py-2">{VARIABLE_LABELS[p as DecisionVariableName] ?? p}</th>)}
            {metrics.map((m) => <th key={m} className="px-3 py-2">{METRIC_LABELS[m]}<span className="block text-xs">surrogate [interval] / physics</span></th>)}
            <th className="px-3 py-2">Feasible (S / P)</th>
          </tr>
        </thead>
        <tbody>
          {result.candidates.map((c) => (
            <tr key={`${c.role}-${c.material_index}`} className={`border-b border-slate-800 ${c.physics_rank === 1 ? "bg-emerald-950/30" : ""}`}>
              <td className="px-3 py-2" style={{ color: ROLE_COLORS[c.role] }}>{ROLE_LABELS[c.role]}</td>
              <td className="px-3 py-2">{c.surrogate_rank ?? "—"}</td>
              <td className="px-3 py-2">{c.physics_rank ?? "—"}</td>
              {parameterNames.map((p) => <td key={p} className="px-3 py-2 font-mono">{c.parameters[p]?.toFixed(3)}</td>)}
              {metrics.map((m) => {
                const s = c.surrogate[m];
                return (
                  <td key={m} className="px-3 py-2 font-mono text-xs">
                    {s ? `${s.value.toFixed(3)} [${s.lower.toFixed(3)}, ${s.upper.toFixed(3)}]` : "—"}
                    <span className={`block ${c.inside_interval?.[m] === false ? "text-amber-300" : "text-emerald-300"}`}>
                      {formatNumber(c.physics?.[m], 3)}
                    </span>
                  </td>
                );
              })}
              <td className="px-3 py-2">
                {c.surrogate_feasible ? "yes" : "no"} / {c.physics_feasible === null ? "—" : c.physics_feasible ? "yes" : "no"}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function ErrorTable({ title, rows }: { title: string; rows: ScreeningTargetError[] }) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-lg font-semibold">{title}</h2>
      {rows.length === 0 ? <p className="mt-3 text-sm text-slate-500">No rows.</p> : (
        <table className="mt-3 w-full text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr><th className="px-3 py-2">Target</th><th className="px-3 py-2">n</th><th className="px-3 py-2">MAE</th>
              <th className="px-3 py-2">Max |error|</th><th className="px-3 py-2">Coverage</th></tr>
          </thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.target} className="border-b border-slate-800">
                <td className="px-3 py-2">{METRIC_LABELS[r.target] ?? r.target}</td>
                <td className="px-3 py-2">{r.count}</td>
                <td className="px-3 py-2 font-mono">{r.mae.toFixed(4)}</td>
                <td className="px-3 py-2 font-mono">{r.max_abs_error.toFixed(4)}</td>
                <td className="px-3 py-2 font-mono">{(r.interval_coverage * 100).toFixed(0)} %</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}
```

### File: `frontend/src/app/surrogate/screenings/new/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import {
  createScreening, estimateScreening, getCities, getSurrogateModel, listSurrogateModels,
} from "@/lib/api-client";
import { METRIC_LABELS, OBJECTIVE_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { MATERIAL_COUNT_OPTIONS, defaultSense, isUsableModel } from "@/lib/screening";
import type { DecisionVariable, MetricConstraint, MetricName, ObjectiveName, Sense } from "@/types/optimization";
import type { City } from "@/types/simulation";
import type {
  RankingRule, ScreeningCreate, ScreeningEstimate, SurrogateModel, SurrogateModelDetail,
} from "@/types/surrogate";

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

function defaultRequest(d: SurrogateModelDetail): ScreeningCreate {
  const metric = d.targets[0];
  return {
    name: `${d.name} screening`,
    model_id: d.id,
    city_ids: d.training_cities.length ? d.training_cities.slice(0, 3) : ["dubai"],
    year: d.year,
    months: d.months.includes(7) ? [7] : [d.months[0]],
    sample_days_per_month: 3,
    variables: d.variables.map((v) => ({ ...v })),
    material_count: 1024,
    seed: 0,
    objective: { metric, sense: defaultSense(metric) },
    constraints: [],
    ranking: "pessimistic",
    top_k: 10,
    audit_count: 8,
    physics_verify: true,
  };
}

export default function NewScreeningPage() {
  return (
    <Suspense fallback={<main className="min-h-screen bg-slate-950 p-10 text-slate-400">Loading…</main>}>
      <NewScreeningContent />
    </Suspense>
  );
}

function NewScreeningContent() {
  const router = useRouter();
  const requested = useSearchParams().get("model");
  const [models, setModels] = useState<SurrogateModel[]>([]);
  const [modelsLoaded, setModelsLoaded] = useState(false);
  const [modelId, setModelId] = useState<string | null>(requested);
  const [detail, setDetail] = useState<SurrogateModelDetail | null>(null);
  const [cities, setCities] = useState<City[]>([]);
  const [request, setRequest] = useState<ScreeningCreate | null>(null);
  const [estimate, setEstimate] = useState<{ key: string; data: ScreeningEstimate | null; error: string } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    Promise.all([listSurrogateModels(), getCities()])
      .then(([modelList, cityList]) => {
        if (disposed) return;
        const usable = modelList.items.filter((m) => isUsableModel(m));
        setModels(usable);
        setCities(cityList);
        setModelId((current) => current ?? usable[0]?.id ?? null);
        setModelsLoaded(true);
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load");
      });
    return () => { disposed = true; };
  }, []);

  useEffect(() => {
    if (!modelId) return;
    let disposed = false;
    getSurrogateModel(modelId)
      .then((d) => {
        if (disposed) return;
        setDetail(d);
        setRequest(defaultRequest(d));
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load model");
      });
    return () => { disposed = true; };
  }, [modelId]);

  const requestKey = request ? JSON.stringify(request) : "";

  useEffect(() => {
    if (!request) return;
    let disposed = false;
    const timer = window.setTimeout(() => {
      estimateScreening(request)
        .then((data) => { if (!disposed) setEstimate({ key: requestKey, data, error: "" }); })
        .catch((caught: unknown) => {
          if (!disposed) {
            setEstimate({ key: requestKey, data: null, error: caught instanceof Error ? caught.message : "Estimate failed" });
          }
        });
    }, 400);
    return () => { disposed = true; window.clearTimeout(timer); };
  }, [request, requestKey]);

  function update<K extends keyof ScreeningCreate>(key: K, value: ScreeningCreate[K]) {
    setRequest((current) => (current ? { ...current, [key]: value } : current));
  }

  if (modelsLoaded && models.length === 0) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        <p className="text-amber-300">
          No accepted, current surrogate model is available. Train one on <Link href="/surrogate" className="underline">Surrogate models</Link>.
        </p>
      </main>
    );
  }

  if (!detail || !request) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error ? <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
               : <p className="text-slate-400">Loading…</p>}
      </main>
    );
  }

  const variables = request.variables ?? detail.variables;
  const modelRange = new Map(detail.variables.map((v) => [v.name, v]));
  const metricOptions = detail.targets.map((t) => ({ value: t, label: METRIC_LABELS[t] }));
  const objectiveOptions: { value: ObjectiveName; label: string }[] = [
    ...metricOptions,
    { value: "material_demand", label: OBJECTIVE_LABELS.material_demand },
  ];
  const currentEstimate = estimate?.key === requestKey ? estimate : null;

  function updateVariable(name: string, patch: Partial<DecisionVariable>) {
    update("variables", variables.map((v) => (v.name === name ? { ...v, ...patch } : v)));
  }

  function updateConstraint(index: number, patch: Partial<MetricConstraint>) {
    update("constraints", request!.constraints.map((c, i) => (i === index ? { ...c, ...patch } : c)));
  }

  function toggleCity(cityId: string) {
    const selected = request!.city_ids.includes(cityId);
    const next = selected ? request!.city_ids.filter((c) => c !== cityId) : [...request!.city_ids, cityId];
    if (next.length > 0 && next.length <= 20) update("city_ids", next);
  }

  function toggleMonth(month: number) {
    const months = request!.months.includes(month)
      ? request!.months.filter((m) => m !== month)
      : [...request!.months, month].sort((a, b) => a - b);
    if (months.length > 0) update("months", months);
  }

  async function submit() {
    if (!request) return;
    setSubmitting(true);
    setError("");
    try {
      const screening = await createScreening(request);
      router.push(`/surrogate/screenings/${screening.id}`);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to create screening");
      setSubmitting(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate/screenings" className="hover:text-white">Screenings</Link> / <span className="text-slate-200">New</span>
        </nav>
        <header>
          <h1 className="text-3xl font-bold">New Surrogate Screening</h1>
          <p className="mt-2 max-w-4xl text-slate-400">
            The context (person, garments, exposure window, environment) is fixed by the model. Sample days outside
            the training domain are excluded. Only physics-verified candidates can be recommended.
          </p>
        </header>

        {error && <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}

        <Section title="Model and scenario">
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <SelectField label="Model" value={modelId ?? ""}
              options={models.map((m) => ({ value: m.id, label: `${m.name} · ${m.target_mode}` }))}
              onChange={setModelId} />
            <label className="block md:col-span-2">
              <span className="mb-2 block text-sm text-slate-300">Name</span>
              <input value={request.name} onChange={(e) => update("name", e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2" />
            </label>
            <NumberField label="Weather year" value={request.year} min={1940} max={2100}
              hint={request.year === detail.year ? "Training year" : `Model trained on ${detail.year}; temporal extrapolation`}
              onChange={(v) => update("year", v)} />
            <NumberField label="Sample days / month" value={request.sample_days_per_month} min={1} max={10}
              onChange={(v) => update("sample_days_per_month", v)} />
          </div>
          <div className="mt-5 flex flex-wrap gap-2">
            {MONTHS.map((label, index) => {
              const month = index + 1;
              const active = request.months.includes(month);
              return (
                <button key={label} type="button" aria-pressed={active} onClick={() => toggleMonth(month)}
                  className={`rounded-lg border px-3 py-1.5 text-sm ${active ? "border-cyan-400 bg-cyan-950 text-cyan-200" : "border-slate-700 text-slate-400"}`}>
                  {label}
                </button>
              );
            })}
          </div>
        </Section>

        <Section title={`Cities (${request.city_ids.length} selected, max 20)`}>
          <div className="grid gap-2 sm:grid-cols-3 lg:grid-cols-6">
            {cities.map((city) => {
              const active = request.city_ids.includes(city.id);
              const trained = detail.training_cities.includes(city.id);
              return (
                <button key={city.id} type="button" aria-pressed={active} onClick={() => toggleCity(city.id)}
                  className={`rounded-lg border px-3 py-2 text-left text-sm ${active ? "border-cyan-400 bg-cyan-950" : "border-slate-700 bg-slate-950"}`}>
                  {city.name}
                  <span className={`block text-xs ${trained ? "text-emerald-400" : "text-amber-400"}`}>
                    {trained ? "trained" : "not in training set"}
                  </span>
                </button>
              );
            })}
          </div>
        </Section>

        <Section title="Material space">
          <div className="grid gap-5 md:grid-cols-3">
            <SelectField label="Materials (Sobol, power of two)" value={String(request.material_count)}
              options={MATERIAL_COUNT_OPTIONS.map((n) => ({ value: String(n), label: n.toLocaleString() }))}
              onChange={(v) => update("material_count", Number(v))} />
            <NumberField label="Seed" value={request.seed} min={0} onChange={(v) => update("seed", v)} />
          </div>
          <div className="mt-5 space-y-3">
            {variables.map((v) => {
              const range = modelRange.get(v.name);
              return (
                <div key={v.name} className="grid items-end gap-4 rounded-xl border border-slate-800 bg-slate-950/50 p-4 md:grid-cols-[16rem_1fr_1fr]">
                  <p className="text-sm">
                    {VARIABLE_LABELS[v.name] ?? v.name}
                    {range && <span className="block text-xs text-slate-500">model range {range.lower}–{range.upper}</span>}
                  </p>
                  <NumberField label="Lower" value={v.lower} step={0.01} min={range?.lower} max={range?.upper}
                    onChange={(lower) => updateVariable(v.name, { lower })} />
                  <NumberField label="Upper" value={v.upper} step={0.01} min={range?.lower} max={range?.upper}
                    onChange={(upper) => updateVariable(v.name, { upper })} />
                </div>
              );
            })}
          </div>
        </Section>

        <Section title="Objective and constraints">
          <div className="grid gap-5 md:grid-cols-2">
            <SelectField<ObjectiveName> label="Objective" value={request.objective.metric} options={objectiveOptions}
              onChange={(metric) => update("objective", {
                metric, sense: metric === "material_demand" ? "minimize" : defaultSense(metric),
              })} />
            <SelectField<Sense> label="Sense" value={request.objective.sense}
              disabled={request.objective.metric === "material_demand"}
              options={[{ value: "minimize", label: "Minimize" }, { value: "maximize", label: "Maximize" }]}
              onChange={(sense) => update("objective", { ...request.objective, sense })} />
          </div>
          <div className="mt-5 space-y-3">
            {request.constraints.map((constraint, index) => (
              <div key={index} className="grid items-end gap-4 md:grid-cols-[1fr_7rem_9rem_auto]">
                <SelectField<MetricName> label="Metric" value={constraint.metric} options={metricOptions}
                  onChange={(metric) => updateConstraint(index, { metric })} />
                <SelectField<"<=" | ">="> label="Operator" value={constraint.operator}
                  options={[{ value: "<=", label: "≤" }, { value: ">=", label: "≥" }]}
                  onChange={(operator) => updateConstraint(index, { operator })} />
                <NumberField label="Threshold" value={constraint.threshold} step={0.01}
                  onChange={(threshold) => updateConstraint(index, { threshold })} />
                <button type="button" onClick={() => update("constraints", request.constraints.filter((_, i) => i !== index))}
                  className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-300">Remove</button>
              </div>
            ))}
            {request.constraints.length < 6 && (
              <button type="button"
                onClick={() => update("constraints", [...request.constraints,
                  { metric: detail.targets[0], operator: "<=", threshold: 1, scale: null }])}
                className="rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300">Add constraint</button>
            )}
          </div>
        </Section>

        <Section title="Ranking and verification">
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <SelectField<RankingRule> label="Ranking" value={request.ranking}
              options={[
                { value: "pessimistic", label: "Pessimistic (unfavourable interval bound)" },
                { value: "point", label: "Point prediction" },
              ]}
              onChange={(ranking) => update("ranking", ranking)} />
            <NumberField label="Top-k verified" value={request.top_k} min={1} max={50}
              onChange={(v) => update("top_k", v)} />
            <NumberField label="Random audit" value={request.audit_count} min={0} max={50}
              hint="Measures surrogate error outside the top-k." onChange={(v) => update("audit_count", v)} />
            <label className="flex items-center gap-3 text-sm">
              <input type="checkbox" checked={request.physics_verify} className="h-4 w-4 accent-cyan-400"
                onChange={(e) => update("physics_verify", e.target.checked)} />
              Verify with physics
            </label>
          </div>
          {!request.physics_verify && (
            <p className="mt-3 text-sm text-amber-300">Without verification the result is surrogate-only and has no recommendation.</p>
          )}
        </Section>

        <Section title="Workload estimate">
          {currentEstimate?.data ? (
            <dl className="grid gap-4 text-sm sm:grid-cols-3 lg:grid-cols-4">
              <Stat label="Sample days" value={currentEstimate.data.sample_count} />
              <Stat label="Valid materials" value={currentEstimate.data.valid_material_count} />
              <Stat label="Surrogate predictions" value={currentEstimate.data.prediction_rows} />
              <Stat label="Context simulations" value={currentEstimate.data.context_simulations} />
              <Stat label="Verification simulations" value={currentEstimate.data.verification_simulations} />
              <Stat label="Full-physics equivalent" value={currentEstimate.data.full_physics_equivalent_simulations} />
            </dl>
          ) : currentEstimate?.error ? (
            <p className="text-sm text-amber-300">{currentEstimate.error}</p>
          ) : (
            <p className="text-sm text-slate-400">Calculating…</p>
          )}
        </Section>

        <button type="button" onClick={submit} disabled={submitting || Boolean(currentEstimate?.error)}
          className="rounded-xl bg-cyan-400 px-8 py-3 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50">
          {submitting ? "Submitting…" : "Start screening"}
        </button>
      </div>
    </main>
  );
}

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="mb-5 text-xl font-semibold">{title}</h2>
      {children}
    </section>
  );
}

function Stat({ label, value }: { label: string; value: number }) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
      <dt className="text-xs uppercase tracking-wide text-slate-500">{label}</dt>
      <dd className="mt-2 text-lg font-semibold text-cyan-300">{value.toLocaleString()}</dd>
    </div>
  );
}
```

### File: `frontend/src/app/surrogate/screenings/page.tsx`
```tsx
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
```

### File: `frontend/src/app/surrogate/sweep/page.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";
import type { Data } from "plotly.js";

import { SelectField } from "@/components/forms/select-field";
import {
  getCities,
  getSurrogateModel,
  listSurrogateModels,
  predictSurrogate,
} from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { METRIC_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { acceptedUses } from "@/lib/screening";
import type { DecisionVariableName, MetricName } from "@/types/optimization";
import type { City } from "@/types/simulation";
import type {
  SurrogateModel,
  SurrogateModelDetail,
  SurrogatePredictResponse,
} from "@/types/surrogate";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });
const SWEEP_POINTS = 41;
const DEBOUNCE_MS = 300;

function linspace(lower: number, upper: number, count: number): number[] {
  return Array.from(
    { length: count },
    (_, i) => lower + ((upper - lower) * i) / (count - 1),
  );
}

export default function SurrogateSweepPage() {
  return (
    <Suspense
      fallback={
        <main className="min-h-screen bg-slate-950 p-10 text-slate-400">
          Loading…
        </main>
      }
    >
      <SweepContent />
    </Suspense>
  );
}

function SweepContent() {
  const requestedModel = useSearchParams().get("model");
  const [models, setModels] = useState<SurrogateModel[]>([]);
  const [selectedId, setSelectedId] = useState<string | null>(requestedModel);
  const [detail, setDetail] = useState<SurrogateModelDetail | null>(null);
  const [cities, setCities] = useState<City[]>([]);
  const [cityId, setCityId] = useState("");
  const [sampleDate, setSampleDate] = useState("");
  const [parameters, setParameters] = useState<Record<string, number>>({});
  const [sweepVariable, setSweepVariable] = useState("");
  const [target, setTarget] = useState<MetricName>("mean_skin_cooling_c");
  const [prediction, setPrediction] = useState<{
    key: string;
    data: SurrogatePredictResponse;
  } | null>(null);
  const [verification, setVerification] = useState<{
    key: string;
    data: SurrogatePredictResponse;
  } | null>(null);
  const [verifying, setVerifying] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    Promise.all([listSurrogateModels(), getCities()])
      .then(([modelList, cityList]) => {
        if (disposed) return;
        const usable = modelList.items.filter(
          (m) => m.status === "completed" && !m.outdated,
        );
        setModels(usable);
        setCities(cityList);
        setSelectedId(
          (current) =>
            current ??
            usable.find((m) => m.accepted)?.id ??
            usable[0]?.id ??
            null,
        );
      })
      .catch((caught: unknown) => {
        if (!disposed) {
          setError(
            caught instanceof Error ? caught.message : "Unable to load",
          );
        }
      });
    return () => {
      disposed = true;
    };
  }, []);

  useEffect(() => {
    if (!selectedId) return;
    let disposed = false;
    getSurrogateModel(selectedId)
      .then((d) => {
        if (disposed) return;
        setDetail(d);
        setParameters(d.base_parameters);
        setCityId(d.training_cities[0] ?? "");
        const month = d.months.includes(7) ? 7 : d.months[0];
        setSampleDate(`${d.year}-${String(month).padStart(2, "0")}-15`);
        setSweepVariable(d.variables[0]?.name ?? "");
        setTarget(d.targets[0]);
      })
      .catch((caught: unknown) => {
        if (!disposed) {
          setError(
            caught instanceof Error
              ? caught.message
              : "Unable to load model",
          );
        }
      });
    return () => {
      disposed = true;
    };
  }, [selectedId]);

  const requestKey =
    detail && cityId && sampleDate
      ? JSON.stringify({
          model: detail.id,
          cityId,
          sampleDate,
          parameters,
          sweepVariable,
        })
      : "";
  const pointKey = detail
    ? JSON.stringify({
        model: detail.id,
        cityId,
        sampleDate,
        parameters,
      })
    : "";

  useEffect(() => {
    if (!detail || !requestKey) return;
    let disposed = false;
    const timer = window.setTimeout(() => {
      const variable = detail.variables.find((v) => v.name === sweepVariable);
      const sweep = variable
        ? linspace(variable.lower, variable.upper, SWEEP_POINTS).map((x) => ({
            ...parameters,
            [variable.name]: x,
          }))
        : [];
      predictSurrogate({
        model_id: detail.id,
        city_id: cityId,
        sample_date: sampleDate,
        materials: [parameters, ...sweep],
        mode: "surrogate",
        physics_fallback: false,
      })
        .then((data) => {
          if (!disposed) {
            setPrediction({ key: requestKey, data });
            setError("");
          }
        })
        .catch((caught: unknown) => {
          if (!disposed) {
            setError(
              caught instanceof Error
                ? caught.message
                : "Prediction failed",
            );
          }
        });
    }, DEBOUNCE_MS);
    return () => {
      disposed = true;
      window.clearTimeout(timer);
    };
  }, [detail, cityId, sampleDate, parameters, sweepVariable, requestKey]);

  async function verify() {
    if (!detail) return;
    setVerifying(true);
    try {
      const data = await predictSurrogate({
        model_id: detail.id,
        city_id: cityId,
        sample_date: sampleDate,
        materials: [parameters],
        mode: "both",
        physics_fallback: true,
      });
      setVerification({ key: pointKey, data });
    } catch (caught) {
      setError(
        caught instanceof Error
          ? caught.message
          : "Physics verification failed",
      );
    } finally {
      setVerifying(false);
    }
  }

  const current = prediction?.key === requestKey ? prediction.data : null;
  const point = current?.predictions[0] ?? null;
  const sweep = current?.predictions.slice(1) ?? [];
  const checked =
    verification?.key === pointKey ? verification.data.predictions[0] : null;
  const quantiles = detail
    ? `${detail.training.lower_quantile * 100}–${detail.training.upper_quantile * 100} %`
    : "";

  const xs = sweep.map((p) => p.parameters[sweepVariable]);
  const value = (i: number) => sweep[i].surrogate?.[target];
  const outside = sweep
    .map((p, i) => ({ p, i }))
    .filter(({ p }) => !p.within_domain);
  const chart: Data[] = [
    {
      x: xs,
      y: sweep.map((_, i) => value(i)?.upper ?? null),
      type: "scatter",
      mode: "lines",
      line: { width: 0 },
      showlegend: false,
      hoverinfo: "skip",
    },
    {
      x: xs,
      y: sweep.map((_, i) => value(i)?.lower ?? null),
      type: "scatter",
      mode: "lines",
      line: { width: 0 },
      fill: "tonexty",
      fillcolor: "rgba(34,211,238,0.2)",
      name: `${quantiles} interval`,
    },
    {
      x: xs,
      y: sweep.map((_, i) => value(i)?.value ?? null),
      type: "scatter",
      mode: "lines",
      name: "Surrogate",
      line: { color: "#22d3ee", width: 3 },
    },
    {
      x: outside.map(({ p }) => p.parameters[sweepVariable]),
      y: outside.map(({ i }) => value(i)?.value ?? null),
      type: "scatter",
      mode: "markers",
      name: "Outside training domain",
      marker: { color: "#f59e0b", symbol: "x", size: 9 },
    },
    ...(point?.surrogate?.[target]
      ? [
          {
            x: [parameters[sweepVariable]],
            y: [point.surrogate[target]!.value],
            type: "scatter" as const,
            mode: "markers" as const,
            name: "Current design",
            marker: { color: "#f8fafc", size: 12 },
          },
        ]
      : []),
    ...(checked?.physics?.[target] !== undefined
      ? [
          {
            x: [parameters[sweepVariable]],
            y: [checked.physics![target]!],
            type: "scatter" as const,
            mode: "markers" as const,
            name: "Physics (verified)",
            marker: {
              color: "#10b981",
              size: 12,
              symbol: "diamond" as const,
            },
          },
        ]
      : []),
  ];

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate" className="hover:text-white">
            Surrogate models
          </Link>{" "}
          / <span className="text-slate-200">Quick sweep</span>
        </nav>
        <h1 className="text-3xl font-bold">Quick Material Sweep</h1>
        <p className="max-w-4xl text-slate-400">
          Surrogate predictions are approximations. Use &quot;Verify with
          physics&quot; before reporting a design; conclusions are based on
          physics results (ADR 0011). Anchored-residual models simulate the
          control and base garments once per day (cached afterwards).
        </p>

        {error && (
          <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}
        {current?.warnings.map((w) => (
          <div
            key={w}
            className="rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200"
          >
            {w}
          </div>
        ))}

        <section className="grid gap-5 rounded-2xl border border-slate-800 bg-slate-900 p-6 md:grid-cols-2 lg:grid-cols-4">
          <SelectField
            label="Model"
            value={selectedId ?? ""}
            options={models.map((m) => {
              const uses = acceptedUses(m).join("+") || "rejected";
              return {
                value: m.id,
                label: `${m.name} · ${m.target_mode} · ${uses}${m.stale ? " (stale)" : ""}`,
              };
            })}
            onChange={setSelectedId}
          />
          <SelectField
            label="City"
            value={cityId}
            options={cities.map((c) => ({
              value: c.id,
              label: `${c.name}${detail?.training_cities.includes(c.id) ? " · trained" : ""}`,
            }))}
            onChange={setCityId}
          />
          <label className="block">
            <span className="mb-2 block text-sm text-slate-300">Date</span>
            <input
              type="date"
              value={sampleDate}
              onChange={(e) => setSampleDate(e.target.value)}
              className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2"
            />
          </label>
          {detail && (
            <SelectField<MetricName>
              label="Target"
              value={target}
              options={detail.targets.map((t) => ({
                value: t,
                label: METRIC_LABELS[t],
              }))}
              onChange={setTarget}
            />
          )}
        </section>

        {detail && (
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Design</h2>
            <p className="mt-1 text-sm text-slate-400">
              Context fixed by the model: start {detail.local_start_hour}:00,{" "}
              {detail.duration_minutes} min exposure.
            </p>
            <div className="mt-5 grid gap-6 md:grid-cols-2">
              {detail.variables.map((v) => (
                <label key={v.name} className="block">
                  <span className="flex justify-between text-sm text-slate-300">
                    <span>
                      {VARIABLE_LABELS[v.name as DecisionVariableName] ??
                        v.name}
                    </span>
                    <span className="font-mono text-cyan-300">
                      {formatNumber(parameters[v.name], 3)}
                    </span>
                  </span>
                  <input
                    type="range"
                    min={v.lower}
                    max={v.upper}
                    step={(v.upper - v.lower) / 200}
                    value={parameters[v.name] ?? v.lower}
                    onChange={(e) =>
                      setParameters((p) => ({
                        ...p,
                        [v.name]: Number(e.target.value),
                      }))
                    }
                    className="mt-2 w-full accent-cyan-400"
                  />
                  <span className="mt-1 flex items-center gap-2 text-xs text-slate-500">
                    <input
                      type="radio"
                      name="sweep"
                      checked={sweepVariable === v.name}
                      onChange={() => setSweepVariable(v.name)}
                      className="accent-cyan-400"
                    />
                    sweep this variable
                  </span>
                </label>
              ))}
            </div>
          </section>
        )}

        {point && detail && (
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <div className="flex flex-wrap items-center justify-between gap-4">
              <h2 className="text-xl font-semibold">Current design</h2>
              <div className="flex items-center gap-3 text-xs">
                <span
                  className={`rounded-full px-2.5 py-1 ${
                    point.within_domain
                      ? "bg-emerald-950 text-emerald-300"
                      : "bg-amber-950 text-amber-300"
                  }`}
                >
                  {point.within_domain
                    ? "inside training domain"
                    : `outside domain: ${point.out_of_domain_features.join(", ")}`}
                </span>
                <span className="rounded-full bg-slate-800 px-2.5 py-1 text-slate-300">
                  source: {point.source}
                </span>
                {current?.context_distance != null &&
                  current.context_distance_threshold != null && (
                    <span
                      className={`rounded-full px-2.5 py-1 ${
                        current.context_distance <=
                        current.context_distance_threshold
                          ? "bg-slate-800 text-slate-300"
                          : "bg-amber-950 text-amber-300"
                      }`}
                    >
                      context {current.context_distance.toFixed(2)} /{" "}
                      {current.context_distance_threshold.toFixed(2)}
                    </span>
                  )}
                <span className="rounded-full bg-slate-800 px-2.5 py-1 text-slate-300">
                  target: {current?.target_mode}
                </span>
                {(current?.context_simulations ?? 0) > 0 && (
                  <span className="rounded-full bg-slate-800 px-2.5 py-1 text-slate-300">
                    {current?.context_simulations} context simulation(s)
                  </span>
                )}
                <span className="text-slate-500">
                  {current?.elapsed_ms.toFixed(0)} ms
                </span>
                <button
                  type="button"
                  onClick={verify}
                  disabled={verifying}
                  className="rounded-lg border border-emerald-700 px-3 py-1.5 text-emerald-300 disabled:opacity-50"
                >
                  {verifying ? "Running physics…" : "Verify with physics"}
                </button>
              </div>
            </div>
            <table className="mt-4 w-full text-left text-sm">
              <thead className="border-b border-slate-700 text-slate-400">
                <tr>
                  <th className="px-3 py-2">Metric</th>
                  <th className="px-3 py-2">Surrogate</th>
                  <th className="px-3 py-2">{quantiles} interval</th>
                  <th className="px-3 py-2">Physics</th>
                </tr>
              </thead>
              <tbody>
                {detail.targets.map((t) => {
                  const s = point.surrogate?.[t];
                  const physics = checked?.physics?.[t];
                  return (
                    <tr key={t} className="border-b border-slate-800">
                      <td className="px-3 py-2 text-slate-300">
                        {METRIC_LABELS[t]}
                      </td>
                      <td className="px-3 py-2 font-mono text-cyan-300">
                        {formatNumber(s?.value, 4)}
                      </td>
                      <td className="px-3 py-2 font-mono text-slate-400">
                        {s
                          ? `${s.lower.toFixed(4)} – ${s.upper.toFixed(4)}`
                          : "—"}
                      </td>
                      <td className="px-3 py-2 font-mono text-emerald-300">
                        {formatNumber(physics, 4)}
                        {s &&
                          physics !== undefined &&
                          (physics < s.lower || physics > s.upper) && (
                            <span className="ml-2 text-amber-300">
                              outside interval
                            </span>
                          )}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </section>
        )}

        {sweep.length > 0 && detail && (
          <section className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
            <h2 className="mb-4 text-xl font-semibold">
              {METRIC_LABELS[target]} vs{" "}
              {VARIABLE_LABELS[sweepVariable as DecisionVariableName] ??
                sweepVariable}
            </h2>
            <Plot
              data={chart}
              layout={{
                autosize: true,
                height: 420,
                paper_bgcolor: "#0f172a",
                plot_bgcolor: "#0f172a",
                font: { color: "#cbd5e1" },
                margin: { l: 65, r: 30, t: 20, b: 55 },
                xaxis: {
                  title: {
                    text:
                      VARIABLE_LABELS[
                        sweepVariable as DecisionVariableName
                      ] ?? sweepVariable,
                  },
                  gridcolor: "#334155",
                },
                yaxis: {
                  title: { text: METRIC_LABELS[target] },
                  gridcolor: "#334155",
                },
                legend: { orientation: "h", y: -0.25 },
                hovermode: "x unified",
              }}
              config={{ responsive: true, displaylogo: false }}
              useResizeHandler
              style={{ width: "100%", height: "100%" }}
            />
          </section>
        )}
      </div>
    </main>
  );
}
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
          Data source:{weather.source.provider} /{" "}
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

        <p className="mt-2">
          Weather data by Open-Meteo.com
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

### File: `frontend/src/components/global-adaptation-map.tsx`
```tsx
"use client";

import {
  useEffect,
  useRef,
} from "react";

import type * as GeoJSON from "geojson";
import * as maplibregl from "maplibre-gl";

import type {
  GeoJsonFeatureCollection,
} from "@/types/global-batch";


type Props = {
  data: GeoJsonFeatureCollection;
};


const ADAPTATION_SOURCE_ID =
  "adaptation";

const ADAPTATION_LAYER_ID =
  "adaptation-circles";


export default function GlobalAdaptationMap({
  data,
}: Props) {
  const containerRef =
    useRef<HTMLDivElement | null>(null);

  const mapRef =
    useRef<maplibregl.Map | null>(null);

  /*
   * useRef 的 initialValue 只會在第一次 render 時使用。
   * 後續資料更新會在下方的 useEffect 中同步。
   */
  const dataRef =
    useRef<GeoJsonFeatureCollection>(data);

  useEffect(() => {
    if (!containerRef.current) {
      return;
    }

    const map = new maplibregl.Map({
      container: containerRef.current,

      style: {
        version: 8,

        sources: {
          openstreetmap: {
            type: "raster",

            tiles: [
              "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
            ],

            tileSize: 256,

            attribution:
              "© OpenStreetMap contributors",
          },
        },

        layers: [
          {
            id: "openstreetmap",
            type: "raster",
            source: "openstreetmap",
          },
        ],
      },

      center: [20, 15],
      zoom: 1.2,
      minZoom: 1,
      maxZoom: 12,
    });

    mapRef.current = map;

    map.addControl(
      new maplibregl.NavigationControl({
        showCompass: true,
        showZoom: true,
        visualizePitch: true,
      }),
      "top-right",
    );

    map.addControl(
      new maplibregl.FullscreenControl(),
      "top-right",
    );

    map.on("load", () => {
      /*
       * load callback 可能延後執行，因此從 dataRef
       * 取得當時最新的 GeoJSON，而不是使用初次 render
       * 捕獲的 data。
       */
      map.addSource(
        ADAPTATION_SOURCE_ID,
        {
          type: "geojson",

          data:
            dataRef.current as GeoJSON.FeatureCollection,
        },
      );

      map.addLayer({
        id: ADAPTATION_LAYER_ID,
        type: "circle",
        source: ADAPTATION_SOURCE_ID,

        paint: {
          /*
           * 沒有 qualifying exposure 時 adaptation rate 為 null。
           * coalesce 將 null 視為 0，只用於決定圓形尺寸。
           */
          "circle-radius": [
            "interpolate",
            ["linear"],

            [
              "coalesce",

              [
                "get",
                "climate_adaptation_rate_percent",
              ],

              0,
            ],

            0,
            7,

            100,
            18,
          ],

          /*
           * null 代表城市沒有符合門檻的熱暴露資料，
           * 使用灰色顯示。
           */
          "circle-color": [
            "case",

            [
              "==",

              [
                "get",
                "climate_adaptation_rate_percent",
              ],

              null,
            ],

            "#64748b",

            [
              "interpolate",
              ["linear"],

              [
                "get",
                "climate_adaptation_rate_percent",
              ],

              0,
              "#ef4444",

              40,
              "#f59e0b",

              70,
              "#22d3ee",

              100,
              "#10b981",
            ],
          ],

          "circle-opacity": 0.85,
          "circle-stroke-color": "#ffffff",
          "circle-stroke-width": 1,
        },
      });

      map.on(
        "click",
        ADAPTATION_LAYER_ID,
        (event) => {
          const feature =
            event.features?.[0];

          if (
            !feature ||
            feature.geometry.type !== "Point"
          ) {
            return;
          }

          const properties =
            (
              feature.properties ?? {}
            ) as Record<string, unknown>;

          const coordinates = (
            feature.geometry as GeoJSON.Point
          ).coordinates.slice() as [
            number,
            number,
          ];

          /*
           * 當地圖跨越日期變更線時，確保 popup 出現在
           * 使用者點擊的世界副本，而不是另一側。
           */
          while (
            Math.abs(
              event.lngLat.lng -
                coordinates[0],
            ) > 180
          ) {
            coordinates[0] +=
              event.lngLat.lng >
              coordinates[0]
                ? 360
                : -360;
          }

          const adaptationRate =
            readNullableNumber(
              properties
                .climate_adaptation_rate_percent,
            );

          const exposureCoverage =
            readNullableNumber(
              properties
                .exposure_coverage_percent,
            );

          const averageSkinCooling =
            readNullableNumber(
              properties
                .annual_average_skin_improvement_c,
            );

          const maximumSkinCooling =
            readNullableNumber(
              properties
                .maximum_skin_improvement_c,
            );

          const effectiveCoolingHours =
            readNullableNumber(
              properties
                .effective_cooling_hours,
            );

          const sampledDayCount =
            readNullableNumber(
              properties.sampled_day_count,
            );

          const eligibleSampleCount =
            readNullableNumber(
              properties.eligible_sample_count,
            );

          const adaptationText =
            adaptationRate === null
              ? "No qualifying exposure"
              : `${adaptationRate.toFixed(1)}%`;

          const coverageText =
            exposureCoverage === null
              ? "—"
              : `${exposureCoverage.toFixed(1)}%`;

          const averageSkinText =
            averageSkinCooling === null
              ? "—"
              : `${averageSkinCooling.toFixed(
                  2,
                )} °C`;

          const maximumSkinText =
            maximumSkinCooling === null
              ? "—"
              : `${maximumSkinCooling.toFixed(
                  2,
                )} °C`;

          const effectiveCoolingHoursText =
            effectiveCoolingHours === null
              ? "—"
              : `${effectiveCoolingHours.toFixed(
                  1,
                )} hours`;

          const sampleCountText =
            sampledDayCount === null
              ? "—"
              : (
                  `${eligibleSampleCount ?? 0}` +
                  ` / ${sampledDayCount}`
                );

          const cityName = escapeHtml(
            readText(
              properties.city_name,
              "Unknown city",
            ),
          );

          const country = escapeHtml(
            readText(
              properties.country,
              "Unknown country",
            ),
          );

          new maplibregl.Popup({
            closeButton: true,
            closeOnClick: true,
            maxWidth: "320px",
          })
            .setLngLat(coordinates)
            .setHTML(`
              <div
                style="
                  color:#0f172a;
                  min-width:250px;
                  line-height:1.5;
                "
              >
                <strong
                  style="
                    display:block;
                    font-size:16px;
                    margin-bottom:2px;
                  "
                >
                  ${cityName}
                </strong>

                <div
                  style="
                    color:#475569;
                    font-size:13px;
                  "
                >
                  ${country}
                </div>

                <hr
                  style="
                    border:0;
                    border-top:1px solid #cbd5e1;
                    margin:10px 0;
                  "
                />

                <div>
                  <strong>
                    Exposure coverage:
                  </strong>
                  ${coverageText}
                </div>

                <div>
                  <strong>
                    Adaptation rate:
                  </strong>
                  ${adaptationText}
                </div>

                <div>
                  <strong>
                    Average skin cooling:
                  </strong>
                  ${averageSkinText}
                </div>

                <div>
                  <strong>
                    Maximum skin cooling:
                  </strong>
                  ${maximumSkinText}
                </div>

                <div>
                  <strong>
                    Effective cooling:
                  </strong>
                  ${effectiveCoolingHoursText}
                </div>

                <div>
                  <strong>
                    Eligible samples:
                  </strong>
                  ${sampleCountText}
                </div>
              </div>
            `)
            .addTo(map);
        },
      );

      map.on(
        "mouseenter",
        ADAPTATION_LAYER_ID,
        () => {
          map.getCanvas().style.cursor =
            "pointer";
        },
      );

      map.on(
        "mouseleave",
        ADAPTATION_LAYER_ID,
        () => {
          map.getCanvas().style.cursor = "";
        },
      );
    });

    return () => {
      map.remove();
      mapRef.current = null;
    };
  }, []);

  /*
   * React refs 不應在 render 階段讀寫。
   *
   * 在 effect 中同步最新的 data，並更新已存在的
   * MapLibre GeoJSON source。
   */
  useEffect(() => {
    dataRef.current = data;

    const map = mapRef.current;

    if (
      !map ||
      !map.isStyleLoaded()
    ) {
      return;
    }

    /*
     * getSource() 的回傳型別是通用 Source，
     * 因此必須明確縮窄為 GeoJSONSource，才能使用 setData()。
     */
    const source =
      map.getSource(
        ADAPTATION_SOURCE_ID,
      ) as
        | maplibregl.GeoJSONSource
        | undefined;

    if (!source) {
      return;
    }

    source.setData(
      data as GeoJSON.FeatureCollection,
    );
  }, [data]);

  return (
    <div className="relative">
      <div
        ref={containerRef}
        className="h-140 w-full overflow-hidden rounded-2xl"
        aria-label="Global climate adaptation map"
      />

      <MapLegend />
    </div>
  );
}


function MapLegend() {
  return (
    <div className="pointer-events-none absolute bottom-4 left-4 z-10 rounded-lg bg-white/95 px-4 py-3 text-xs text-slate-900 shadow-lg">
      <p className="mb-2 font-semibold">
        Climate Adaptation Rate
      </p>

      <div className="space-y-1.5">
        <LegendItem
          color="#64748b"
          label="No qualifying exposure"
        />

        <LegendItem
          color="#ef4444"
          label="0–39%"
        />

        <LegendItem
          color="#f59e0b"
          label="40–69%"
        />

        <LegendItem
          color="#22d3ee"
          label="70–99%"
        />

        <LegendItem
          color="#10b981"
          label="100%"
        />
      </div>
    </div>
  );
}


function LegendItem({
  color,
  label,
}: {
  color: string;
  label: string;
}) {
  return (
    <div className="flex items-center gap-2">
      <span
        className="h-3 w-3 rounded-full border border-white shadow-sm"
        style={{
          backgroundColor: color,
        }}
      />

      <span>{label}</span>
    </div>
  );
}


function readNullableNumber(
  value: unknown,
): number | null {
  if (
    value === null ||
    value === undefined ||
    value === ""
  ) {
    return null;
  }

  const numericValue = Number(value);

  if (!Number.isFinite(numericValue)) {
    return null;
  }

  return numericValue;
}


function readText(
  value: unknown,
  fallback: string,
): string {
  if (
    typeof value !== "string" ||
    value.trim() === ""
  ) {
    return fallback;
  }

  return value;
}


/*
 * MapLibre Popup 使用 setHTML，因此必須先 escape
 * 後端提供的城市名稱及國家名稱。
 */
function escapeHtml(
  value: string,
): string {
  return value.replace(
    /[&<>"']/g,
    (character) => {
      const replacements: Record<
        string,
        string
      > = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;",
      };

      return replacements[character];
    },
  );
}
```

### File: `frontend/src/components/global/batch-reliability-panel.tsx`
```tsx
"use client";

import { LeaseBadge } from "@/components/global/lease-badge";
import type { BatchTransport } from "@/lib/use-global-batch";
import { formatRelativeTime } from "@/lib/relative-time";
import type { GlobalBatchDetail } from "@/types/global-batch";

type Props = {
  batch: GlobalBatchDetail;
  transport: BatchTransport;
};

export function BatchReliabilityPanel({ batch, transport }: Props) {
  const cities = batch.city_results;
  const live = cities.filter((c) => c.lease_state === "live").length;
  const expired = cities.filter((c) => c.lease_state === "expired").length;
  const resumed = cities.filter((c) => c.resumed_from_checkpoint).length;
  const retries = cities.reduce((sum, c) => sum + (c.retry_count ?? 0), 0);
  const checkpoints = cities.reduce((sum, c) => sum + (c.checkpoint_months?.length ?? 0), 0);

  return (
    <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-5">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h2 className="text-xl font-semibold">Reliability</h2>
          <p className="mt-1 text-sm text-slate-400">
            Worker leases, heartbeats and durable monthly checkpoints (Stage 7).
          </p>
        </div>

        <span className="rounded-full border border-slate-700 px-3 py-1 text-xs text-slate-300">
          Updates via {transport === "sse" ? "server-sent events" : transport === "polling" ? "polling" : "—"}
        </span>
      </div>

      <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4 xl:grid-cols-7">
        <Item label="Batch attempt" value={String(batch.attempt ?? 0)} />
        <Item label="Live leases" value={String(live)} tone={live > 0 ? "cyan" : undefined} />
        <Item label="Expired leases" value={String(expired)} tone={expired > 0 ? "red" : undefined} />
        <Item label="Cities resumed" value={String(resumed)} />
        <Item label="City retries" value={String(retries)} tone={retries > 0 ? "amber" : undefined} />
        <Item label="Checkpoints stored" value={String(checkpoints)} />
        <Item
          label="Cancel requested"
          value={batch.cancel_requested_at ? formatRelativeTime(batch.cancel_requested_at) : "No"}
          tone={batch.cancel_requested_at ? "amber" : undefined}
        />
      </dl>

      {expired > 0 && (
        <p className="mt-4 rounded-lg border border-red-900 bg-red-950/50 p-3 text-sm text-red-300">
          {expired} city lease(s) have expired. The lease reaper re-queues them within one
          reaper interval; if this persists, check <a href="/ops" className="underline">Operations</a>.
        </p>
      )}

      {batch.lease_owner && (
        <div className="mt-4">
          <LeaseBadge
            leaseState={batch.lease_expires_at && new Date(batch.lease_expires_at) > new Date() ? "live" : "expired"}
            leaseOwner={batch.lease_owner}
            lastHeartbeatAt={batch.last_heartbeat_at}
            leaseExpiresAt={batch.lease_expires_at}
          />
        </div>
      )}
    </section>
  );
}

function Item({ label, value, tone }: { label: string; value: string; tone?: "cyan" | "amber" | "red" }) {
  const color =
    tone === "red" ? "text-red-300" : tone === "amber" ? "text-amber-300" : tone === "cyan" ? "text-cyan-300" : "text-slate-100";
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
      <dt className="text-xs uppercase tracking-wide text-slate-500">{label}</dt>
      <dd className={`mt-2 text-lg font-semibold ${color}`}>{value}</dd>
    </div>
  );
}
```

### File: `frontend/src/components/global/checkpoint-timeline.tsx`
```tsx
"use client";

import { buildCheckpointCells, type CheckpointCellState } from "@/lib/checkpoint-cells";

type Props = {
  startMonth: number;
  endMonth: number;
  checkpointMonths: readonly number[];
  status: string;
  compact?: boolean;
};

const MONTHS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"];

const cellStyles: Record<CheckpointCellState, string> = {
  checkpointed: "bg-emerald-500 text-slate-950",
  running: "bg-cyan-400 text-slate-950 animate-pulse",
  pending: "bg-slate-800 text-slate-500",
  outside: "bg-transparent text-slate-700 border border-dashed border-slate-800",
};

const cellTitles: Record<CheckpointCellState, string> = {
  checkpointed: "Checkpoint saved",
  running: "In progress",
  pending: "Not started",
  outside: "Outside requested range",
};

export function CheckpointTimeline({
  startMonth,
  endMonth,
  checkpointMonths,
  status,
  compact = false,
}: Props) {
  const cells = buildCheckpointCells(startMonth, endMonth, checkpointMonths, status);
  const size = compact ? "h-4 w-4 text-[10px]" : "h-7 w-7 text-xs";

  return (
    <div
      className="flex gap-0.5"
      role="img"
      aria-label={`${checkpointMonths.length} of ${endMonth - startMonth + 1} months checkpointed`}
    >
      {cells.map((cell) => (
        <span
          key={cell.month}
          title={`${cell.month}: ${cellTitles[cell.state]}`}
          className={`flex items-center justify-center rounded ${size} ${cellStyles[cell.state]}`}
        >
          {compact ? "" : MONTHS[cell.month - 1]}
        </span>
      ))}
    </div>
  );
}
```

### File: `frontend/src/components/global/city-checkpoint-list.tsx`
```tsx
"use client";

import { useEffect, useState } from "react";

import { getGlobalBatchCityCheckpoints } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import type { CityCheckpointList } from "@/types/global-batch";

type Props = {
  batchId: string;
  cityResultId: string;
  /** Re-fetch when this changes (e.g. completed_month_count). */
  version: number;
};

export function CityCheckpointList({ batchId, cityResultId, version }: Props) {
  const [data, setData] = useState<CityCheckpointList | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    getGlobalBatchCityCheckpoints(batchId, cityResultId)
      .then((response) => {
        if (!disposed) {
          setData(response);
          setError("");
        }
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load checkpoints");
      });
    return () => {
      disposed = true;
    };
  }, [batchId, cityResultId, version]);

  if (error) return <p className="mt-3 text-sm text-red-300">{error}</p>;
  if (!data) return <p className="mt-3 text-sm text-slate-500">Loading checkpoints…</p>;

  const complete = data.resume_from_month > data.end_month;

  return (
    <div className="mt-8">
      <div className="flex flex-wrap items-baseline justify-between gap-3">
        <h3 className="text-lg font-semibold">Durable Checkpoints</h3>
        <p className="text-sm text-slate-400">
          {complete
            ? "All requested months checkpointed."
            : `A resumed worker would start at month ${data.resume_from_month}.`}
        </p>
      </div>

      {data.items.length === 0 ? (
        <p className="mt-3 text-sm text-slate-500">No checkpoint has been written yet.</p>
      ) : (
        <div className="mt-4 overflow-x-auto rounded-xl border border-slate-800">
          <table className="w-full min-w-[40rem] text-left text-sm">
            <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-4 py-3">Month</th>
                <th className="px-4 py-3">Attempt</th>
                <th className="px-4 py-3">Samples</th>
                <th className="px-4 py-3">Skipped</th>
                <th className="px-4 py-3">Written</th>
                <th className="px-4 py-3">Payload SHA-256</th>
                <th className="px-4 py-3">Provenance</th>
              </tr>
            </thead>
            <tbody>
              {data.items.map((item) => (
                <tr key={item.id} className="border-t border-slate-800">
                  <td className="px-4 py-3 font-medium">{item.month}</td>
                  <td className="px-4 py-3">{item.attempt}</td>
                  <td className="px-4 py-3">{item.sampled_day_count}</td>
                  <td className={`px-4 py-3 ${item.skipped_sample_count ? "text-amber-300" : ""}`}>
                    {item.skipped_sample_count}
                  </td>
                  <td className="px-4 py-3 text-slate-400" title={new Date(item.created_at).toLocaleString()}>
                    {formatRelativeTime(item.created_at)}
                  </td>
                  <td className="px-4 py-3 font-mono text-xs text-slate-400" title={item.payload_sha256}>
                    {item.payload_sha256.slice(0, 16)}…
                  </td>
                  <td className="px-4 py-3">
                    {item.provenance_matches_batch ? (
                      <span className="rounded-full border border-emerald-800 bg-emerald-950 px-2 py-0.5 text-xs text-emerald-300">
                        {item.model_version}
                      </span>
                    ) : (
                      <span
                        title={item.mismatch_reason ?? undefined}
                        className="rounded-full border border-amber-800 bg-amber-950 px-2 py-0.5 text-xs text-amber-300"
                      >
                        {item.model_version ?? "legacy"} · not resumable
                      </span>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
```

### File: `frontend/src/components/global/data-quality-panel.tsx`
```tsx
"use client";

import type { GlobalCityResult } from "@/types/global-batch";

export function DataQualityPanel({ result }: { result: GlobalCityResult }) {
  const quality = result.data_quality ?? null;
  const definitions = result.metric_definitions ?? {};

  if (!quality) {
    return (
      <p className="text-sm text-slate-500">
        Data-quality metadata is not available for this result.
      </p>
    );
  }

  const reasons = Object.entries(quality?.skip_reasons ?? {});
  const hashes = Object.entries(quality?.monthly_weather_payload_sha256 ?? {});

  return (
    <div className="mt-8 grid gap-6 lg:grid-cols-2">
      {quality && (
        <section className="rounded-xl border border-slate-800 bg-slate-950/60 p-5">
          <h3 className="text-lg font-semibold">Data Quality</h3>

          <dl className="mt-3 grid grid-cols-2 gap-3 text-sm">
            <div>
              <dt className="text-slate-500">Skipped samples</dt>
              <dd className={quality.skipped_sample_count ? "text-amber-300" : "text-slate-200"}>
                {quality.skipped_sample_count ?? 0}
              </dd>
            </div>
            <div>
              <dt className="text-slate-500">Skipped weighted days</dt>
              <dd className="text-slate-200">{quality.skipped_weighted_days ?? 0}</dd>
            </div>
          </dl>

          {reasons.length > 0 && (
            <ul className="mt-3 space-y-1 text-xs text-slate-400">
              {reasons.map(([code, count]) => (
                <li key={code}>
                  <span className="font-mono text-amber-300">{code}</span> × {count}
                </li>
              ))}
            </ul>
          )}

          {hashes.length > 0 && (
            <details className="mt-3 text-xs text-slate-500">
              <summary className="cursor-pointer">Weather payload SHA-256 per month ({hashes.length})</summary>
              <ul className="mt-2 space-y-1 font-mono">
                {hashes.map(([month, digest]) => (
                  <li key={month}>
                    {month}: {digest ? `${digest.slice(0, 16)}…` : "— (restored from checkpoint)"}
                  </li>
                ))}
              </ul>
            </details>
          )}
        </section>
      )}

      {Object.keys(definitions).length > 0 && (
        <section className="rounded-xl border border-slate-800 bg-slate-950/60 p-5">
          <h3 className="text-lg font-semibold">Metric Definitions</h3>
          <dl className="mt-3 space-y-3 text-sm">
            {Object.entries(definitions).map(([key, definition]) => (
              <div key={key}>
                <dt className="font-mono text-cyan-300">{key}</dt>
                <dd className="mt-1 text-slate-300">{definition.display_name}</dd>
                {definition.formula && (
                  <dd className="mt-1 font-mono text-xs text-slate-400">{definition.formula}</dd>
                )}
                {definition.interpretation && (
                  <dd className="mt-1 text-xs leading-5 text-slate-500">{definition.interpretation}</dd>
                )}
              </div>
            ))}
          </dl>
        </section>
      )}
    </div>
  );
}
```

### File: `frontend/src/components/global/heat-stress-panel.tsx`
```tsx
import { formatNumber } from "@/lib/format";
import type { HeatStressSummary } from "@/types/global-batch";

export function HeatStressPanel({ stress }: { stress: HeatStressSummary | null | undefined }) {
  if (!stress) {
    return (
      <p className="mt-8 text-sm text-slate-500">
        Heat-stress metrics are not available for this result (computed before Stage 14).
      </p>
    );
  }
  const cards = [
    ["Skin °C·h, control", formatNumber(stress.control_skin_excess_degree_hours, 1)],
    ["Skin °C·h, RC", formatNumber(stress.rc_skin_excess_degree_hours, 1)],
    ["Skin °C·h avoided", formatNumber(stress.skin_excess_degree_hours_avoided, 1)],
    ["Reduction", formatNumber(stress.skin_excess_reduction_percent, 1, " %")],
    ["Core °C·h avoided", formatNumber(stress.core_excess_degree_hours_avoided, 2)],
    ["Core > threshold, control", `${stress.control_core_exceedance_days} d`],
    ["Core > threshold, RC", `${stress.rc_core_exceedance_days} d`],
    ["Represented days", String(stress.total_weighted_days)],
  ];
  return (
    <div className="mt-8">
      <h3 className="text-lg font-semibold">Heat Stress (ADR 0013)</h3>
      <p className="mt-1 text-sm text-slate-400">
        Degree-hours above {stress.skin_threshold_c} °C skin / {stress.core_threshold_c} °C core during the
        configured daily exposure, summed over all represented days. Thresholds are not clinical limits.
      </p>
      <div className="mt-4 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        {cards.map(([label, value]) => (
          <div key={label} className="rounded-xl border border-slate-800 bg-slate-950 p-4">
            <p className="text-xs uppercase tracking-wide text-slate-500">{label}</p>
            <p className="mt-2 text-lg font-semibold text-cyan-300">{value}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
```

### File: `frontend/src/components/global/lease-badge.tsx`
```tsx
"use client";

import { formatRelativeTime, heartbeatHealth, shortOwner } from "@/lib/relative-time";
import type { LeaseState } from "@/types/global-batch";

type Props = {
  leaseState: LeaseState | undefined;
  leaseOwner: string | null | undefined;
  lastHeartbeatAt: string | null | undefined;
  leaseExpiresAt?: string | null;
  heartbeatIntervalSeconds?: number;
};

const DEFAULT_HEARTBEAT_SECONDS = 30; // mirrors settings.CITY_HEARTBEAT_SECONDS

const styles: Record<string, string> = {
  healthy: "border-emerald-800 bg-emerald-950 text-emerald-300",
  stale: "border-amber-800 bg-amber-950 text-amber-300",
  expired: "border-red-800 bg-red-950 text-red-300",
  none: "border-slate-700 bg-slate-900 text-slate-400",
};

const labels: Record<string, string> = {
  healthy: "Lease live",
  stale: "Heartbeat stale",
  expired: "Lease expired",
  none: "No lease",
};

export function LeaseBadge({
  leaseState,
  leaseOwner,
  lastHeartbeatAt,
  leaseExpiresAt,
  heartbeatIntervalSeconds = DEFAULT_HEARTBEAT_SECONDS,
}: Props) {
  const health = heartbeatHealth(leaseState, lastHeartbeatAt, heartbeatIntervalSeconds);

  const title = [
    leaseOwner ? `Owner: ${leaseOwner}` : null,
    lastHeartbeatAt ? `Heartbeat: ${new Date(lastHeartbeatAt).toLocaleString()}` : null,
    leaseExpiresAt ? `Expires: ${new Date(leaseExpiresAt).toLocaleString()}` : null,
  ]
    .filter(Boolean)
    .join("\n");

  return (
    <div className="space-y-1" title={title}>
      <span
        className={`inline-flex rounded-full border px-2.5 py-1 text-xs font-medium ${styles[health]}`}
      >
        {labels[health]}
      </span>

      {health !== "none" && (
        <p className="text-xs text-slate-500">
          <span className="font-mono">{shortOwner(leaseOwner)}</span>
          {" · "}
          {formatRelativeTime(lastHeartbeatAt)}
        </p>
      )}
    </div>
  );
}
```

### File: `frontend/src/components/layout/NavBar.tsx`
```tsx
"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState } from "react";

import { NAV_LINKS } from "@/config/navigation";

function isActivePath(pathname: string, href: string): boolean {
  return pathname === href || pathname.startsWith(`${href}/`);
}

export function NavBar() {
  const pathname = usePathname();
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);

  return (
    <header className="border-b border-slate-800 bg-slate-950">
      <nav className="mx-auto flex min-h-16 w-full items-center justify-between px-4 sm:px-6 lg:px-8">
        <Link
          href="/simulations/new"
          className="font-semibold text-white"
          onClick={() => setIsMobileMenuOpen(false)}
        >
          Global Radiative Cooling Clothing Climate Adaptation Simulation Platform
        </Link>

        {/* Desktop navigation */}
        <div className="hidden items-center gap-6 md:flex">
          {NAV_LINKS.map((link) => {
            const active = isActivePath(pathname, link.href);

            return (
              <Link
                key={link.href}
                href={link.href}
                aria-current={active ? "page" : undefined}
                className={
                  active
                    ? "text-sm font-semibold text-blue-400"
                    : "text-sm font-medium text-slate-300 transition-colors hover:text-white"
                }
              >
                {link.label}
              </Link>
            );
          })}
        </div>

        {/* Mobile menu button */}
        <button
          type="button"
          className="rounded-md border border-slate-700 px-3 py-2 text-sm text-slate-200 hover:bg-slate-900 md:hidden"
          aria-label="Toggle navigation menu"
          aria-expanded={isMobileMenuOpen}
          onClick={() => {
            setIsMobileMenuOpen((current) => !current);
          }}
        >
          {isMobileMenuOpen ? "Close" : "Menu"}
        </button>
      </nav>

      {/* Mobile navigation */}
      {isMobileMenuOpen && (
        <div className="border-t border-slate-800 bg-slate-950 px-4 py-3 md:hidden">
          <div className="flex flex-col gap-1">
            {NAV_LINKS.map((link) => {
              const active = isActivePath(pathname, link.href);

              return (
                <Link
                  key={link.href}
                  href={link.href}
                  aria-current={active ? "page" : undefined}
                  onClick={() => setIsMobileMenuOpen(false)}
                  className={
                    active
                      ? "rounded-md bg-blue-950/50 px-3 py-2 text-sm font-semibold text-blue-400"
                      : "rounded-md px-3 py-2 text-sm font-medium text-slate-300 hover:bg-slate-900 hover:text-white"
                  }
                >
                  {link.label}
                </Link>
              );
            })}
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

### File: `frontend/src/components/materials/spectrum-band-panel.tsx`
```tsx
"use client";

import Link from "next/link";
import { useState } from "react";

import { getSpectrumBandSummary } from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { broadbandEmissivity } from "@/lib/planck";
import type { SpectrumBandSummary } from "@/types/material";

const MINIMUM_COVERAGE = 0.95;

export function SpectrumBandPanel({
  materialId,
  versionId,
  versionNumber,
}: {
  materialId: string;
  versionId: string;
  versionNumber: number;
}) {
  const [summary, setSummary] = useState<SpectrumBandSummary | null>(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function load() {
    setLoading(true);
    setError("");
    try {
      setSummary(await getSpectrumBandSummary(versionId, "mir_emissivity"));
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to summarise spectrum");
    } finally {
      setLoading(false);
    }
  }

  const windowValue = summary?.window_average ?? null;
  const outside = summary?.outside_window_average ?? null;
  const broadband = windowValue !== null && outside !== null ? broadbandEmissivity(windowValue, outside) : null;
  const usable = summary !== null && windowValue !== null && broadband !== null && summary.window_coverage >= MINIMUM_COVERAGE;

  const href =
    usable && broadband !== null && windowValue !== null
      ? `/materials/${materialId}/versions/new?ir_window=${windowValue.toFixed(4)}` +
        `&ir_broadband=${broadband.toFixed(4)}&from_version=${versionNumber}&t=${summary!.temperature_k}`
      : null;

  return (
    <div className="mt-3 rounded-lg border border-slate-800 bg-slate-950 p-4 text-sm">
      <button type="button" onClick={() => void load()} disabled={loading}
        className="rounded-lg border border-cyan-800 px-3 py-1.5 text-cyan-300 disabled:opacity-50">
        {loading ? "Integrating…" : "Derive band emissivities (Planck-weighted)"}
      </button>

      {error && <p className="mt-2 text-red-300">{error}</p>}

      {summary && (
        <>
          <dl className="mt-3 grid gap-3 sm:grid-cols-4">
            <Pair label={`ε_W (${summary.window_lower_um}–${summary.window_upper_um} µm)`} value={formatNumber(windowValue, 3)} />
            <Pair label="ε_N (measured, outside window)" value={formatNumber(outside, 3)} />
            <Pair label={`Broadband ε (${summary.temperature_k} K)`} value={formatNumber(broadband, 3)} />
            <Pair label="Window / total coverage"
              value={`${(summary.window_coverage * 100).toFixed(1)} % / ${(summary.broadband_coverage * 100).toFixed(1)} %`} />
          </dl>
          {summary.window_coverage < MINIMUM_COVERAGE && (
            <p className="mt-2 text-amber-300">
              The spectrum covers less than {MINIMUM_COVERAGE * 100} % of the window&apos;s blackbody emission; values are not used.
            </p>
          )}
          {summary.broadband_coverage < MINIMUM_COVERAGE && (
            <p className="mt-2 text-xs text-slate-500">
              Broadband ε assumes the measured out-of-window average also holds outside{" "}
              {summary.measured_lower_um}–{summary.measured_upper_um} µm.
            </p>
          )}
          {href && (
            <Link href={href} className="mt-3 inline-block text-cyan-300 underline">
              Create a new version with these values →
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

### File: `frontend/src/components/optimization/convergence-chart.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";

import { OBJECTIVE_LABELS } from "@/lib/optimization-labels";
import type { GenerationRecord, ObjectiveName } from "@/types/optimization";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

export function ConvergenceChart({ history, metric }: { history: GenerationRecord[]; metric: ObjectiveName }) {
  const data: Data[] = [
    {
      x: history.map((r) => r.generation),
      y: history.map((r) => r.best_metric_value),
      type: "scatter",
      mode: "lines+markers",
      name: OBJECTIVE_LABELS[metric],
      line: { color: "#22d3ee", width: 3 },
      marker: { size: 8, color: history.map((r) => (r.best_feasible ? "#10b981" : "#ef4444")) },
    },
    {
      x: history.map((r) => r.generation),
      y: history.map((r) => r.evaluation_count),
      type: "scatter",
      mode: "lines",
      name: "Cumulative evaluations",
      yaxis: "y2",
      line: { color: "#94a3b8", dash: "dot" },
    },
  ];

  return (
    <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-4 text-xl font-semibold">Convergence</h2>
      <Plot
        data={data}
        layout={{
          autosize: true, height: 380, paper_bgcolor: "#0f172a", plot_bgcolor: "#0f172a",
          font: { color: "#cbd5e1" }, margin: { l: 65, r: 70, t: 20, b: 55 },
          xaxis: { title: { text: "Generation" }, gridcolor: "#334155" },
          yaxis: { title: { text: "Best objective value" }, gridcolor: "#334155" },
          yaxis2: { title: { text: "Evaluations" }, overlaying: "y", side: "right", showgrid: false },
          legend: { orientation: "h", y: -0.25 }, hovermode: "x unified",
        }}
        config={{ responsive: true, displaylogo: false }}
        useResizeHandler
        style={{ width: "100%", height: "100%" }}
      />
      <p className="mt-2 text-sm text-slate-400">Green markers: best member satisfies all constraints; red: it does not.</p>
    </div>
  );
}
```

### File: `frontend/src/components/optimization/requirement-map-chart.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";

import { METRIC_LABELS, TREND_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import type { MetricName, RequirementMapResult } from "@/types/optimization";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

export function RequirementMapChart({ map, metric }: { map: RequirementMapResult; metric: MetricName }) {
  const z = map.cells.map((row) => row.map((cell) => (cell ? cell.metric_value : null)));
  const feasible = map.cells.flat().filter((cell): cell is NonNullable<typeof cell> => Boolean(cell?.feasible));
  const frontier = map.frontier
    .map((p) => ({ y: p.y, x: p.required_x ?? p.minimum_x }))
    .filter((p): p is { y: number; x: number } => p.x !== null);

  const data: Data[] = [
    {
      type: "heatmap", x: map.x_values, y: map.y_values, z,
      colorscale: "RdYlBu",
      colorbar: { title: { text: METRIC_LABELS[metric] } },
      hovertemplate: "x=%{x}<br>y=%{y}<br>value=%{z:.4f}<extra></extra>",
    },
    {
      type: "scatter", mode: "markers", name: "Feasible",
      x: feasible.map((c) => c.x), y: feasible.map((c) => c.y),
      marker: { symbol: "circle-open", size: 12, color: "#0f172a", line: { width: 2 } },
    },
    {
      type: "scatter", mode: "lines+markers", name: "Least demanding feasible x per row",
      x: frontier.map((p) => p.x), y: frontier.map((p) => p.y),
      line: { color: "#f8fafc", width: 3, shape: "hv" },
    },
  ];

  return (
    <div className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
      <h2 className="mb-1 text-xl font-semibold">Requirement Map</h2>
      <p className="mb-4 text-sm text-slate-400">
        Metric {METRIC_LABELS[metric]}
        {map.objective_trend_x && ` · along ${VARIABLE_LABELS[map.x_variable]}: ${TREND_LABELS[map.objective_trend_x]}`}
        {map.objective_trend_y && ` · along ${VARIABLE_LABELS[map.y_variable]}: ${TREND_LABELS[map.objective_trend_y]}`}
        {typeof map.plateau_fraction === "number" && ` · plateau ${(map.plateau_fraction * 100).toFixed(0)} %`}
      </p>
      <Plot
        data={data}
        layout={{
          autosize: true, height: 520, paper_bgcolor: "#0f172a", plot_bgcolor: "#0f172a",
          font: { color: "#cbd5e1" }, margin: { l: 70, r: 30, t: 20, b: 60 },
          xaxis: { title: { text: `${VARIABLE_LABELS[map.x_variable]} (more demanding → ${map.x_demand_direction === "decreasing" ? "left" : "right"})` } },
          yaxis: { title: { text: VARIABLE_LABELS[map.y_variable] } },
          legend: { orientation: "h", y: -0.2 },
        }}
        config={{ responsive: true, displaylogo: false, toImageButtonOptions: { format: "png", filename: "requirement-map", scale: 2 } }}
        useResizeHandler
        style={{ width: "100%", height: "100%" }}
      />
      <p className="mt-2 text-sm text-slate-400">
        Other variables fixed at the reported optimum:{" "}
        {Object.entries(map.fixed_parameters).map(([k, v]) => `${k} = ${v.toFixed(3)}`).join(", ") || "none"}.
        Blank cells are physically impossible garments.
      </p>
    </div>
  );
}
```

### File: `frontend/src/components/simulation/environment-assumptions-fields.tsx`
```tsx
"use client";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import type { EnvironmentAssumptions } from "@/types/simulation";
import {
  ENVIRONMENT_PRESETS,
  type EnvironmentPresetName,
  matchPreset,
  presetAssumptions,
} from "@/lib/environment-assumptions";

type Props = {
  value: EnvironmentAssumptions;
  disabled?: boolean;
  onChange: (value: EnvironmentAssumptions) => void;
};

/** Rules that turn ERA5 variables into model boundary conditions (Stage 2, 5, 11). */
export function EnvironmentAssumptionsFields({ value, disabled = false, onChange }: Props) {
  function update<K extends keyof EnvironmentAssumptions>(key: K, next: EnvironmentAssumptions[K]) {
    onChange({ ...value, [key]: next });
  }

  const mrt = value.mean_radiant_temperature_method;
  const sky = value.sky_temperature_method;

  return (
    <details className="rounded-xl border border-slate-800 bg-slate-950/50 p-5">
      <summary className="cursor-pointer text-lg font-semibold">Environment assumptions</summary>

      <p className="mt-2 text-sm text-slate-400">
        How ERA5 variables become the longwave temperatures of the sky and of the non-sky
        surroundings, and body-height wind. The default is the open-ground physical environment
        (ADR 0009); choose the legacy preset only to reproduce results stored before Stage 12.
      </p>

      {mrt === "air_plus_solar_linear" && (
        <p className="mt-2 text-sm text-amber-300">
          The legacy surroundings rule adds a GHI term although body shortwave is computed
          explicitly, so the sun is counted twice (ADR 0008). Prefer the ground energy balance
          for infrared material studies.
        </p>
      )}

      <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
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
            if (name !== "custom") onChange(presetAssumptions(name));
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
            <NumberField label="Ground emissivity" value={value.ground_emissivity}
              min={0.8} max={1} step={0.01} disabled={disabled}
              onChange={(v) => update("ground_emissivity", v)} />
            <NumberField label="Surface–soil conductance" suffix="W/(m²·K)"
              value={value.ground_soil_conductance_w_m2k} min={2} max={200} step={1} disabled={disabled}
              hint="Couples the surface to ERA5 0–7 cm soil temperature. Assumed, not measured."
              onChange={(v) => update("ground_soil_conductance_w_m2k", v)} />
          </>
        )}

        <SelectField
          label="Sky temperature"
          value={sky}
          disabled={disabled}
          options={[
            { value: "humidity_offset", label: "Humidity-dependent offset" },
            { value: "fixed_offset", label: "Fixed offset" },
            { value: "swinbank", label: "Swinbank clear sky" },
            { value: "brutsaert_cloud", label: "Brutsaert + ERA5 cloud cover" },
          ]}
          onChange={(v) => update("sky_temperature_method", v)}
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
          hint="Open-Meteo stamps each hourly value as the mean over the preceding hour."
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
    </div>
  );
}
```

### File: `frontend/src/components/simulation/material-input-fields.tsx`
```tsx
"use client";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { MaterialVersionPicker } from "@/components/simulation/material-version-picker";
import { EMISSIVITY_REFERENCE_K, checkSpectralEmissivity } from "@/lib/planck";
import type { MaterialInput, ParameterSource } from "@/types/simulation";

type PhysicalKey = Exclude<
  keyof MaterialInput,
  | "name"
  | "material_version_id"
  | "parameter_sources"
  | "source_type"
  | "source_reference"
  | "absorbed_solar_to_body_fraction"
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

  const windowValue = material.infrared_emissivity_window ?? null;
  const spectral =
    windowValue === null
      ? null
      : checkSpectralEmissivity(material.infrared_emissivity, windowValue, material.infrared_transmittance ?? 0);

  return (
    <div className="space-y-5">
      {enableLibrary && (
        <MaterialVersionPicker material={material} disabled={disabled} onChange={onChange} />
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
          label="Clothing Insulation" suffix="clo"
          value={material.clothing_insulation_clo} min={0} max={5} step={0.05} disabled={disabled}
          onChange={(value) => updatePhysical("clothing_insulation_clo", value)}
        />
        <OptionalNumberField
          label="Evaporative Resistance (Re,cl)" suffix="m²·Pa/W"
          value={material.evaporative_resistance_m2pa_w ?? null} placeholder="Derived from clo"
          min={0} max={1000} step={0.5} disabled={disabled}
          hint="Leave empty to derive R_cl / (LR · i_cl)."
          onChange={(value) => updatePhysical("evaporative_resistance_m2pa_w", value)}
        />
        <OptionalNumberField
          label="Clothing Area Factor (f_cl)"
          value={material.clothing_area_factor} placeholder="Derived from clo"
          min={1} max={2} step={0.01} disabled={disabled}
          hint="Leave empty to derive 1 + 0.15 · clo."
          onChange={(value) => updatePhysical("clothing_area_factor", value)}
        />
        <NumberField
          label="Solar Reflectance" value={material.solar_reflectance}
          min={0} max={1} step={0.01} disabled={disabled}
          onChange={(value) => updatePhysical("solar_reflectance", value)}
        />
        <NumberField
          label="Solar Transmittance" value={material.solar_transmittance}
          min={0} max={1} step={0.01} disabled={disabled}
          onChange={(value) => updatePhysical("solar_transmittance", value)}
        />
        <NumberField
          label="Infrared Emissivity (broadband ε)" value={material.infrared_emissivity}
          min={0} max={1} step={0.01} disabled={disabled}
          hint={`Planck-weighted at ${EMISSIVITY_REFERENCE_K} K.`}
          onChange={(value) => updatePhysical("infrared_emissivity", value)}
        />
        <OptionalNumberField
          label="IR Emissivity, 8–13 µm window (ε_W)"
          value={windowValue} placeholder="Gray emitter (= ε)"
          min={0} max={1} step={0.01} disabled={disabled}
          hint="Leave empty for a gray textile. Set it for a selective emitter (ADR 0007)."
          onChange={(value) => updatePhysical("infrared_emissivity_window", value)}
        />
        <OptionalNumberField
          label="Ground-facing IR emissivity (ε_g)"
          value={material.infrared_emissivity_ground_facing ?? null}
          placeholder="Uniform garment"
          min={0} max={1} step={0.01} disabled={disabled}
          hint="Gray emissivity of the zone facing the ground. Empty = same optics everywhere (ADR 0010)."
          onChange={(value) => updatePhysical("infrared_emissivity_ground_facing", value)}
        />
        <NumberField
          label="Infrared Transmittance" value={material.infrared_transmittance ?? 0}
          min={0} max={1} step={0.01} disabled={disabled}
          hint="Emissivity + transmittance must not exceed 1."
          onChange={(value) => updatePhysical("infrared_transmittance", value)}
        />
        <NumberField
          label="Projected Solar Area Factor" value={material.projected_solar_area_factor}
          min={0} max={1} step={0.01} disabled={disabled}
          onChange={(value) => updatePhysical("projected_solar_area_factor", value)}
        />
      </div>

      {spectral && (
        <p role={spectral.error ? "alert" : undefined}
           className={`text-sm ${spectral.error ? "text-amber-300" : "text-slate-400"}`}>
          {spectral.error ?? `Derived out-of-window emissivity ε_N = ${spectral.outside.toFixed(3)}.`}
        </p>
      )}

      <ProvenanceBadges sources={material.parameter_sources} />
    </div>
  );
}

function ProvenanceBadges({ sources }: { sources: Record<string, ParameterSource> | null | undefined }) {
  const entries = Object.entries(sources ?? {});
  if (entries.length === 0) return null;

  return (
    <div>
      <p className="text-xs font-semibold uppercase tracking-wide text-slate-500">Parameter provenance</p>
      <ul className="mt-2 flex flex-wrap gap-2">
        {entries.map(([field, source]) => (
          <li key={field} title={source.reference ?? undefined}
              className="rounded-full border border-slate-700 bg-slate-950 px-2.5 py-1 text-xs text-slate-300">
            <span className="font-mono">{field}</span>
            <span className="ml-1 text-cyan-300">{source.source_type}</span>
            {source.reference && <span className="ml-1 text-slate-500">— {source.reference}</span>}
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
import type { PersonInput } from "@/types/simulation";
import { ACTIVITY_PRESETS, type ActivityPresetName, matchActivity } from "@/lib/activity-presets";

type PersonInputFieldsProps = {
  person: PersonInput;
  disabled?: boolean;
  onChange: (person: PersonInput) => void;
};

export function PersonInputFields({
  person,
  disabled = false,
  onChange,
}: PersonInputFieldsProps) {
  function update<K extends keyof PersonInput>(key: K, value: PersonInput[K]) {
    onChange({ ...person, [key]: value });
  }

  return (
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
          onChange({ ...person, met: preset.met, walking_speed_m_s: preset.walking_speed_m_s });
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
  );
}
```

### File: `frontend/src/components/simulation/weather-quality-panel.tsx`
```tsx
import { formatRelativeTime } from "@/lib/relative-time";
import type { WeatherTimeSeries } from "@/types/simulation";

export function WeatherQualityPanel({ weather }: { weather: WeatherTimeSeries }) {
  const quality = weather.source.quality ?? null;

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Weather Data Quality</h2>
      <p className="mt-2 text-sm text-slate-400">
        Provenance and timeline audit of the ERA5 series that drove this run.
      </p>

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
```

### File: `frontend/src/config/navigation.ts`
```typescript
export type NavLink = {
  href: string;
  label: string;
};

export const NAV_LINKS: NavLink[] = [
  { href: "/simulations", label: "Simulations" },
  { href: "/materials", label: "Materials" },
  { href: "/global-analysis", label: "Global Analysis" },
  { href: "/benchmarks/gagge", label: "Gagge Benchmark" },
  { href: "/ops", label: "Operations" },
  { href: "/optimizations", label: "Inverse Design" },
  { href: "/surrogate", label: "Surrogate" },
];
```

### File: `frontend/src/lib/activity-presets.ts`
```typescript
import type { PersonInput } from "@/types/simulation";

export type ActivityPresetName = "standing" | "slow_walk" | "moderate_walk" | "brisk_walk";

/** Mirrors ACTIVITY_PRESETS in app/schemas/activity.py (ADR 0012). One preset per line. */
export const ACTIVITY_PRESETS: Record<ActivityPresetName, { label: string; met: number; walking_speed_m_s: number }> = {
  standing: { label: "Standing, light activity", met: 1.4, walking_speed_m_s: 0 },
  slow_walk: { label: "Slow walk, 2 km/h", met: 1.9, walking_speed_m_s: 0.56 },
  moderate_walk: { label: "Moderate walk, 4 km/h", met: 2.8, walking_speed_m_s: 1.11 },
  brisk_walk: { label: "Brisk walk, 5 km/h", met: 3.4, walking_speed_m_s: 1.39 },
};

export function matchActivity(person: PersonInput): ActivityPresetName | "custom" {
  for (const name of Object.keys(ACTIVITY_PRESETS) as ActivityPresetName[]) {
    const preset = ACTIVITY_PRESETS[name];
    if (preset.met === person.met && preset.walking_speed_m_s === (person.walking_speed_m_s ?? 0)) return name;
  }
  return "custom";
}
```

### File: `frontend/src/lib/api-client.ts`
```typescript
import type {
  GaggeBenchmarkRequest,
  GaggeBenchmarkResponse,
} from "@/types/benchmark";
import type { BatchComparison } from "@/types/comparison";
import type {
  GeoJsonFeatureCollection,
  GlobalBatch,
  GlobalBatchCreate,
  GlobalBatchDetail,
  GlobalBatchEstimate,
  GlobalCity,
  CityCheckpointList,
  GlobalBatchListResponse,
} from "@/types/global-batch";
import type {
  Material,
  MaterialCreate,
  MaterialListResponse,
  SpectrumBandSummary,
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
import type { OpsStatus } from "@/types/ops";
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
  Paged,
  Screening,
  ScreeningCreate,
  ScreeningDetail,
  ScreeningEstimate,
  SurrogateDataset,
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
 * 嘗試從後端回應中取得可讀的錯誤訊息。
 *
 * FastAPI 的 detail 可能是：
 * 1. 字串
 * 2. Pydantic 驗證錯誤陣列
 * 3. 其他 JSON 物件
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

  return `${fallbackMessage}：HTTP ${response.status}`;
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
  const response = await fetch(`${API_BASE_URL}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

async function getJson<T>(path: string, fallback: string): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    cache: "no-store",
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

export async function runSimulation(
  request: SimulationRequest,
): Promise<SimulationResponse> {
  const response = await fetch(`${API_BASE_URL}/api/v1/simulations/run`, {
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
  const response = await fetch(`${API_BASE_URL}/api/v1/weather/cities`, {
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
): Promise<WeatherTimeSeries> {
  const parameters = new URLSearchParams({
    city_id: cityId,
    start_time_local: startTimeLocal,
    duration_minutes: String(durationMinutes),
  });

  const response = await fetch(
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

export async function runWeatherSimulation(
  request: WeatherSimulationRequest,
): Promise<WeatherSimulationResponse> {
  const response = await fetch(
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
  const response = await fetch(`${API_BASE_URL}/api/v1/simulations/jobs`, {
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
  const response = await fetch(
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

  const response = await fetch(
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
  const response = await fetch(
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
  const response = await fetch(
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
  return (
    `${API_BASE_URL}/api/v1/simulations/jobs/` +
    `${encodeURIComponent(jobId)}/events`
  );
}

export async function getMaterials(
  search = "",
  includeArchived = false,
): Promise<MaterialListResponse> {
  const parameters = new URLSearchParams();
  if (search) parameters.set("search", search);
  if (includeArchived) parameters.set("include_archived", "true");

  const response = await fetch(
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
  const response = await fetch(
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
  const response = await fetch(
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
  const response = await fetch(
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
  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/${encodeURIComponent(materialId)}`,
    { cache: "no-store" },
  );
  await ensureOk(response, "Failed to fetch material");
  return response.json() as Promise<Material>;
}

export async function createMaterial(
  request: MaterialCreate,
): Promise<Material> {
  const response = await fetch(`${API_BASE_URL}/api/v1/materials`, {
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
  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/versions/${encodeURIComponent(versionId)}/spectra`,
    { method: "POST", body: formData },
  );
  await ensureOk(response, "Failed to upload spectrum");
  return response.json();
}

export async function getMaterialSimulationInput(
  versionId: string,
): Promise<MaterialInput> {
  const response = await fetch(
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
  const response = await fetch(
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
  const response = await fetch(`${API_BASE_URL}/api/v1/model/metadata`);

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch model metadata"),
    );
  }

  return response.json() as Promise<ModelMetadata>;
}

export async function getModelParameters(): Promise<ModelParameterManifest> {
  const response = await fetch(`${API_BASE_URL}/api/v1/model/parameters`);

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch model parameters"),
    );
  }

  return response.json() as Promise<ModelParameterManifest>;
}

export function getSimulationExportUrl(
  jobId: string,
  format: "csv" | "json",
): string {
  return (
    `${API_BASE_URL}/api/v1/simulations/jobs/` +
    `${jobId}/export?format=${format}`
  );
}

export async function getGlobalCities(): Promise<GlobalCity[]> {
  const response = await fetch(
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
  return `${API_BASE_URL}/api/v1/global-batches/${batchId}/export`;
}

export async function compareWithGagge(
  request: GaggeBenchmarkRequest,
): Promise<GaggeBenchmarkResponse> {
  const response = await fetch(`${API_BASE_URL}/api/v1/benchmarks/gagge`, {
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

  const response = await fetch(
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
  return `${API_BASE_URL}/api/v1/global-batches/${encodeURIComponent(batchId)}/events`;
}

export async function listGlobalBatches(
  limit = 20,
  offset = 0,
): Promise<GlobalBatchListResponse> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  const response = await fetch(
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
  const response = await fetch(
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
  const response = await fetch(`${API_BASE_URL}/api/v1/ops/status`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load operations status"),
    );
  }

  return response.json() as Promise<OpsStatus>;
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
  const response = await fetch(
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
  const response = await fetch(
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
  const response = await fetch(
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
  const response = await fetch(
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

export const backfillSurrogateAnchors = (id: string) =>
  postJson<SurrogateDataset>(
    `/api/v1/surrogate/datasets/${encodeURIComponent(id)}/backfill-anchors`,
    {},
    "Unable to start anchor backfill",
  );

export const predictSurrogate = (body: SurrogatePredictRequest) =>
  postJson<SurrogatePredictResponse>(
    "/api/v1/surrogate/predict",
    body,
    "Surrogate prediction failed",
  );

export function getSurrogateReportUrl(id: string): string {
  return `${API_BASE_URL}/api/v1/surrogate/models/${encodeURIComponent(id)}/report.md`;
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
  return `${API_BASE_URL}/api/v1/comparisons/global-batches/export?${comparisonQuery(ids, baseline)}`;
}

export function getOptimizationExportUrl(id: string): string {
  return `${API_BASE_URL}/api/v1/optimizations/${encodeURIComponent(id)}/export`;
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
 * Twelve cells, one per calendar month. Months outside [startMonth, endMonth]
 * are "outside"; months with a durable checkpoint are "checkpointed"; for a
 * running city the first missing month is "running"; the rest are "pending".
 */
export function buildCheckpointCells(
  startMonth: number,
  endMonth: number,
  checkpointMonths: readonly number[],
  status: GlobalCityStatus | string,
): CheckpointCell[] {
  const done = new Set(checkpointMonths);
  let runningAssigned = false;

  return Array.from({ length: 12 }, (_, index) => {
    const month = index + 1;

    if (month < startMonth || month > endMonth) {
      return { month, state: "outside" as const };
    }
    if (done.has(month)) {
      return { month, state: "checkpointed" as const };
    }
    if (status === "running" && !runningAssigned) {
      runningAssigned = true;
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

### File: `frontend/src/lib/comparison-labels.ts`
```typescript
export const COMPARISON_METRIC_LABELS: Record<string, string> = {
  climate_adaptation_rate_percent: "Adaptation rate (%)",
  exposure_coverage_percent: "Exposure coverage (%)",
  annual_average_skin_improvement_c: "Mean skin cooling (°C)",
  annual_average_core_improvement_c: "Mean core cooling (°C)",
  skin_improvement_p90_c: "P90 skin cooling (°C)",
  skin_excess_degree_hours_avoided: "Skin °C·h above threshold avoided",
  core_excess_degree_hours_avoided: "Core °C·h above threshold avoided",
  rc_core_exceedance_days: "Days with RC peak core above threshold",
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
import type { EnvironmentAssumptions } from "@/types/simulation";

/** Mirrors the backend defaults (ADR 0009): open-ground physical environment. */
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

export function matchPreset(value: EnvironmentAssumptions): EnvironmentPresetName | "custom" {
  for (const name of Object.keys(ENVIRONMENT_PRESETS) as EnvironmentPresetName[]) {
    const preset = presetAssumptions(name);
    const keys = Object.keys(preset) as (keyof EnvironmentAssumptions)[];
    if (keys.every((key) => preset[key] === value[key])) return name;
  }
  return "custom";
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

### File: `frontend/src/lib/optimization-labels.ts`
```typescript
import type {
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

### File: `frontend/src/lib/screening.ts`
```typescript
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
    uses.includes(use) || (use === "ranking" && uses.includes("prediction"));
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
  return metric.includes("cooling") ? "maximize" : "minimize";
}
```

### File: `frontend/src/lib/time-series.ts`
```typescript
import type { TimeSeriesPoint } from "@/types/simulation";

/** Series that may be null on the wire or absent on pre-Stage-3 results. */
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
  | "surround_temperature_c";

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

### File: `frontend/src/locales/en.ts`
```typescript
export const en = {
  common: {
    loading: "Loading...",
    noData: "No data available.",
    save: "Save",
    cancel: "Cancel",
    delete: "Delete",
    back: "Back",
  },

  materials: {
    title: "Material Management",
    create: "Create Material",
    edit: "Edit Material",
    loadError: "Failed to load materials.",
  },

  simulations: {
    title: "Simulation Jobs",
    create: "New Simulation",
    loading: "Loading simulation jobs...",
  },

  status: {
    pending: "Pending",
    queued: "Queued",
    running: "Running",
    completed: "Completed",
    failed: "Failed",
    cancelled: "Cancelled",
  },
} as const;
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
```

### File: `frontend/src/types/material.ts`
```typescript
import type { ParameterSource } from "@/types/simulation";

export type MaterialMode =
  | "ordinary"
  | "opaque_emitter"
  | "infrared_transparent"
  | "hybrid";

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
};

export type MaterialCreate = {
  name: string;
  slug: string;
  description: string | null;
  institution: string | null;
  initial_version: MaterialVersionInput;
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
  | "mean_core_cooling_c";

export type ObjectiveName = MetricName | "material_demand";
export type DemandDirection = "increasing" | "decreasing";
export type ObjectiveTrend = "improves" | "worsens" | "flat" | "mixed";
export type Sense = "minimize" | "maximize";

export type InitializationStrategy = "latinhypercube" | "surrogate";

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
  year: number;
  months: number[];
  sample_days_per_month: number;
  local_start_hour: number;
  duration_minutes: number;
  output_interval_minutes: number;
  skin_threshold_c: number;
  core_threshold_c: number;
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
};

export type OptimizationStatus = "queued" | "running" | "cancelling" | "cancelled" | "completed" | "failed";

export type OptimizationJob = {
  id: string;
  celery_task_id: string | null;
  name: string;
  city_id: string;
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
};

export type OptimizationJobDetail = OptimizationJob & {
  request: OptimizationCreate;
  history: GenerationRecord[];
  result: OptimizationResult | null;
};

export type OptimizationJobList = { items: OptimizationJob[]; total: number; limit: number; offset: number };
```

### File: `frontend/src/types/simulation.ts`
```typescript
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
  | "brutsaert_cloud";

export type RadiationTimeConvention =
  | "instantaneous_linear"
  | "preceding_hour_mean_step";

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
};

export type WeatherTimeSeries = {
  city: City;
  requested_start_time: string;
  requested_end_time: string;
  points: WeatherPoint[];
  source: {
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
  };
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
export type FeatureSet = "base" | "physics_informed";
export type TargetMode = "absolute" | "anchored_residual";
export type ScreeningStatus =
  | "queued"
  | "running"
  | "completed"
  | "failed"
  | "cancelled";
export type RankingRule = "point" | "pessimistic";
export type CandidateRole = "top" | "audit" | "base";
export type ModelUse = "prediction" | "ranking";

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
  median_spearman: number | null;
  mean_top1_regret: number | null;
  regret_threshold: number | null;
  passed: boolean;
};

export type ValidationReport = {
  row_count: number;
  feature_columns: string[];
  targets: MetricName[];
  training_cities: string[];
  splits: {
    split: string;
    fold_count: number;
    metrics: TargetMetrics[];
    group_mae: Record<string, Record<string, number>>;
  }[];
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
};

export type SurrogateTrainingCreate = {
  name: string;
  dataset_id: string;
  feature_set?: FeatureSet;
  target_mode?: TargetMode;
  max_rows?: number | null;
  acceptance_basis?: "all" | "in_domain";
  minimum_in_domain_share?: number;
  domain_quantile?: number;
};

export type SurrogateModelDetail = SurrogateModel & {
  training: {
    lower_quantile: number;
    upper_quantile: number;
    targets: MetricName[];
    feature_set?: FeatureSet;
    target_mode?: TargetMode;
  };
  report: ValidationReport | null;
  variables: DecisionVariable[];
  base_parameters: Record<string, number>;
  training_cities: string[];
  year: number;
  months: number[];
  local_start_hour: number;
  duration_minutes: number;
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
  person: PersonInput;
  control_material: MaterialInput;
  base_material: MaterialInput;
  environment_assumptions: EnvironmentAssumptions;
  variables: DecisionVariable[];
  material_count: number;
  seed: number;
};

export type SurrogatePredictRequest = {
  model_id?: string | null;
  city_id: string;
  sample_date: string;
  materials: Record<string, number>[];
  mode?: "surrogate" | "physics" | "both";
  physics_fallback?: boolean;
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
};

// --- Stage 15 screening (ADR 0015) -----------------------------------------

export type ScreeningCreate = {
  name: string;
  model_id: string;
  city_ids: string[];
  year: number;
  months: number[];
  sample_days_per_month: number;
  variables: DecisionVariable[] | null;
  material_count: number;
  seed: number;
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

