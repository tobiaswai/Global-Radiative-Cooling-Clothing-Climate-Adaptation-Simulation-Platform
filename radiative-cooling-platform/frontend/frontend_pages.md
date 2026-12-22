# Frontend Pages (`frontend/` - app pages + feature components)

## Directory Structure
```text
frontend/src/app/benchmarks/gagge/page.tsx
frontend/src/app/global-analysis/[batchId]/page.tsx
frontend/src/app/global-analysis/batches/page.tsx
frontend/src/app/global-analysis/compare/page.tsx
frontend/src/app/global-analysis/diurnal/[groupId]/page.tsx
frontend/src/app/global-analysis/diurnal/page.tsx
frontend/src/app/global-analysis/page.tsx
frontend/src/app/global-analysis/series/[seriesId]/page.tsx
frontend/src/app/global-analysis/series/page.tsx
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
frontend/src/app/robustness/[studyId]/page.tsx
frontend/src/app/robustness/new/page.tsx
frontend/src/app/robustness/page.tsx
frontend/src/app/simulations/[jobId]/page.tsx
frontend/src/app/simulations/compare/page.tsx
frontend/src/app/simulations/new/page.tsx
frontend/src/app/simulations/page.tsx
frontend/src/app/simulations/weather/page.tsx
frontend/src/app/surrogate/atlases/[atlasId]/page.tsx
frontend/src/app/surrogate/atlases/new/page.tsx
frontend/src/app/surrogate/atlases/page.tsx
frontend/src/app/surrogate/datasets/new/page.tsx
frontend/src/app/surrogate/models/[modelId]/page.tsx
frontend/src/app/surrogate/page.tsx
frontend/src/app/surrogate/screenings/[screeningId]/page.tsx
frontend/src/app/surrogate/screenings/new/page.tsx
frontend/src/app/surrogate/screenings/page.tsx
frontend/src/app/surrogate/sweep/page.tsx
frontend/src/app/weather/compare/page.tsx
frontend/src/app/weather/page.tsx
frontend/src/components/atlas/atlas-map.tsx
frontend/src/components/atlas/atlas-material-editor.tsx
frontend/src/components/atlas/atlas-results-table.tsx
frontend/src/components/atlas/atlas-verification-panel.tsx
frontend/src/components/auth/api-token-dialog.tsx
frontend/src/components/global-adaptation-map.tsx
frontend/src/components/global/batch-reliability-panel.tsx
frontend/src/components/global/checkpoint-timeline.tsx
frontend/src/components/global/city-checkpoint-list.tsx
frontend/src/components/global/data-quality-panel.tsx
frontend/src/components/global/heat-stress-panel.tsx
frontend/src/components/global/lease-badge.tsx
frontend/src/components/global/two-sided-comfort-panel.tsx
frontend/src/components/optimization/convergence-chart.tsx
frontend/src/components/optimization/requirement-map-chart.tsx
frontend/src/components/optimization/search-mode-fields.tsx
frontend/src/components/optimization/surrogate-search-panel.tsx
frontend/src/components/robustness/cross-evaluation-chart.tsx
frontend/src/components/surrogate/dataset-chunks-panel.tsx
frontend/src/components/surrogate/temporal-badge.tsx
frontend/src/components/surrogate/use-badges.tsx
frontend/src/components/surrogate/validation-tables.tsx
frontend/src/components/weather/custom-sites-panel.tsx
frontend/src/components/weather/weather-catalog-panel.tsx
frontend/src/components/weather/weather-history-panel.tsx
frontend/src/components/weather/weather-prefetch-panel.tsx
frontend/src/components/weather/weather-refresh-panel.tsx
frontend/src/components/weather/weather-sources-table.tsx
```

---

## Source Code Files

### File: `frontend/src/app/benchmarks/gagge/page.tsx`
```tsx
"use client";

import { type FormEvent, useState } from "react";

import { BenchmarkChart } from "@/components/charts/benchmark-chart";
import { NumberField } from "@/components/forms/number-field";
import { EnvironmentInputFields } from "@/components/simulation/environment-input-fields";
import { ExperimentalOverlayPanel } from "@/components/simulation/experimental-overlay-panel";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import { compareWithGagge } from "@/lib/api-client";
import { gaggeBenchmarkToCsv, triggerTextDownload } from "@/lib/client-export";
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

  function handleExportCsv() {
    if (!result) return;
    triggerTextDownload(
      "gagge-benchmark-trajectory.csv",
      gaggeBenchmarkToCsv(result),
      "text/csv;charset=utf-8",
    );
  }

  function handleExportJson() {
    if (!result) return;
    triggerTextDownload(
      "gagge-benchmark-result.json",
      JSON.stringify(result, null, 2),
      "application/json;charset=utf-8",
    );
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
                hideSchedule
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
            <div className="flex flex-wrap items-center justify-between gap-4">
              <h2 className="text-2xl font-bold">Benchmark Results</h2>
              <div className="flex flex-wrap gap-2 text-sm">
                <button
                  type="button"
                  onClick={handleExportCsv}
                  className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:border-cyan-700"
                >
                  Export Trajectory CSV
                </button>
                <button
                  type="button"
                  onClick={handleExportJson}
                  className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:border-cyan-700"
                >
                  Export Full JSON
                </button>
              </div>
            </div>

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

            <ExperimentalOverlayPanel
              defaultScenarioKey="prototype"
              scenarios={[
                {
                  key: "prototype",
                  label: "Platform 2-Node Solver",
                  points: result.time_series.map((p) => ({
                    minute: p.minute,
                    skin_temperature_c: p.prototype_skin_temperature_c,
                    core_temperature_c: p.prototype_core_temperature_c,
                  })),
                },
                {
                  key: "reference",
                  label: `Reference (${result.reference_model})`,
                  points: result.time_series.map((p) => ({
                    minute: p.minute,
                    skin_temperature_c: p.reference_skin_temperature_c,
                    core_temperature_c: p.reference_core_temperature_c,
                  })),
                },
                {
                  key: "paired_delta",
                  label: `Solver Difference Δ (Reference − Platform 2-Node)`,
                  points: result.time_series.map((p) => ({
                    minute: p.minute,
                    skin_temperature_c: Number(
                      (p.reference_skin_temperature_c - p.prototype_skin_temperature_c).toFixed(5),
                    ),
                    core_temperature_c: Number(
                      (p.reference_core_temperature_c - p.prototype_core_temperature_c).toFixed(5),
                    ),
                  })),
                  mode: "paired_delta",
                },
              ]}
            />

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
import { TwoSidedComfortPanel } from "@/components/global/two-sided-comfort-panel";
import {
  cancelGlobalBatch,
  getGlobalBatchExportUrl,
  getGlobalBatchGeoJson,
  retryFailedGlobalBatchCities,
} from "@/lib/api-client";
import { orderedBatchMonths } from "@/lib/checkpoint-cells";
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
      meanSetCooling: calculateMean(completedResults.map((r) => r.annual_average_set_improvement_c ?? null)),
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
              {batch.series_id && (
                <>
                  {" "}
                  ·{" "}
                  <Link
                    href={`/global-analysis/series/${batch.series_id}`}
                    className="text-cyan-300 hover:underline"
                  >
                    Multi-Year Series ({batch.series_id.slice(0, 8)}) →
                  </Link>
                </>
              )}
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

        <section className="mt-6 grid gap-4 md:grid-cols-2 lg:grid-cols-6">
          <Metric label="Mean Exposure Coverage" value={formatNumber(aggregateMetrics.meanExposureCoverage, "%")} />
          <Metric label="Mean Adaptation Rate" value={formatNumber(aggregateMetrics.meanAdaptationRate, "%")} />
          <Metric label="Mean Skin Cooling" value={formatNumber(aggregateMetrics.meanSkinCooling, " °C")} />
          <Metric label="Mean SET* Reduction" value={formatNumber(aggregateMetrics.meanSetCooling, " °C")} />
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
                  <th className="px-4 py-4">Mean SET*</th>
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
          {result.completed_month_count} / {orderedBatchMonths(startMonth, endMonth).length} month(s)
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
      <td className="px-4 py-4">{formatNumber(result.annual_average_set_improvement_c ?? null, " °C")}</td>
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
        <Metric label="Mean SET* Reduction" value={formatNumber(result.annual_average_set_improvement_c ?? null, " °C")} />
        <Metric label="SET* Reduction P50" value={formatNumber(result.set_improvement_p50_c ?? null, " °C")} />
        <Metric label="SET* Reduction P90" value={formatNumber(result.set_improvement_p90_c ?? null, " °C")} />
        <Metric label="SET* Reduction P95" value={formatNumber(result.set_improvement_p95_c ?? null, " °C")} />
      </div>

      <MonthlyResultsTable result={result} />

      <HeatStressPanel stress={result.heat_stress} />

      <TwoSidedComfortPanel
        comfort={result.two_sided_comfort}
        monthlyResults={result.monthly_results}
      />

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
                  Average SET*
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
                        month.average_set_improvement_c ?? null,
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
              href="/global-analysis/diurnal"
              className="rounded-lg border border-slate-700 px-5 py-2.5 text-slate-200 hover:bg-slate-800"
            >
              Diurnal Profiles
            </Link>
            <Link
              href="/global-analysis/series"
              className="rounded-lg border border-slate-700 px-5 py-2.5 text-slate-200 hover:bg-slate-800"
            >
              Multi-Year Series
            </Link>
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
                    {batch.series_id && (
                      <p className="mt-1 text-xs">
                        <Link
                          href={`/global-analysis/series/${batch.series_id}`}
                          className="text-violet-300 hover:underline"
                        >
                          series {batch.series_id.slice(0, 8)}
                        </Link>
                      </p>
                    )}
                    {batch.diurnal_group_id && (
                      <p className="mt-1 text-xs">
                        <Link
                          href={`/global-analysis/diurnal/${batch.diurnal_group_id}`}
                          className="text-emerald-300 hover:underline"
                        >
                          diurnal {batch.diurnal_group_id.slice(0, 8)}
                        </Link>
                      </p>
                    )}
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

### File: `frontend/src/app/global-analysis/diurnal/[groupId]/page.tsx`
```tsx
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

```

### File: `frontend/src/app/global-analysis/diurnal/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { listGlobalBatchDiurnal } from "@/lib/api-client";
import { formatLocalHour } from "@/lib/global-batch-diurnal";
import { isTerminalBatchStatus } from "@/lib/global-batch-progress";
import { formatRelativeTime } from "@/lib/relative-time";
import type { GlobalBatchDiurnalSummaryItem } from "@/types/global-batch";

const PAGE_SIZE = 20;
const REFRESH_MS = 10000;

export default function GlobalBatchDiurnalListPage() {
  const [items, setItems] = useState<GlobalBatchDiurnalSummaryItem[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const response = await listGlobalBatchDiurnal(PAGE_SIZE, offset);
        if (disposed) return;
        setItems(response.items);
        setTotal(response.total);
        setError("");
        if (response.items.some((s) => !isTerminalBatchStatus(s.status))) {
          timer = window.setTimeout(load, REFRESH_MS);
        }
      } catch (caught) {
        if (!disposed) {
          setError(
            caught instanceof Error
              ? caught.message
              : "Unable to load diurnal profile groups.",
          );
        }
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
            <p className="text-sm text-cyan-400">Global Analysis · Stage 36</p>
            <h1 className="mt-2 text-3xl font-bold">Multi-Window Diurnal Profiles</h1>
            <p className="mt-2 max-w-3xl text-sm text-slate-400">
              Grouped multi-hour global adaptation batches comparing morning, midday, afternoon,
              and evening local exposure windows across cities.
            </p>
          </div>
          <div className="flex flex-wrap gap-3">
            <Link
              href="/global-analysis/series"
              className="rounded-lg border border-slate-700 px-5 py-2.5 text-slate-200 hover:bg-slate-800"
            >
              Multi-Year Series
            </Link>
            <Link
              href="/global-analysis/batches"
              className="rounded-lg border border-slate-700 px-5 py-2.5 text-slate-200 hover:bg-slate-800"
            >
              Single-Year Batches
            </Link>
            <Link
              href="/global-analysis"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950 hover:bg-cyan-300"
            >
              New Analysis / Diurnal
            </Link>
          </div>
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-900 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-4">Group</th>
                <th className="px-5 py-4">Name</th>
                <th className="px-5 py-4">Year</th>
                <th className="px-5 py-4">Local Start Hours</th>
                <th className="px-5 py-4">Duration</th>
                <th className="px-5 py-4">Status</th>
                <th className="px-5 py-4">Completed Windows</th>
                <th className="px-5 py-4">Created</th>
              </tr>
            </thead>
            <tbody>
              {items.map((group) => (
                <tr key={group.diurnal_group_id} className="border-t border-slate-800 bg-slate-950">
                  <td className="px-5 py-4">
                    <Link
                      href={`/global-analysis/diurnal/${group.diurnal_group_id}`}
                      className="font-mono text-cyan-300 hover:underline"
                    >
                      {group.diurnal_group_id.slice(0, 8)}
                    </Link>
                  </td>
                  <td className="px-5 py-4 text-slate-200">{group.name}</td>
                  <td className="px-5 py-4 font-mono text-slate-300">{group.year}</td>
                  <td className="px-5 py-4 font-mono text-xs text-slate-300">
                    {group.start_hours.map((h) => formatLocalHour(h)).join(", ")}
                  </td>
                  <td className="px-5 py-4 font-mono text-xs text-slate-300">
                    {group.duration_minutes} min
                  </td>
                  <td className="px-5 py-4">
                    <span
                      className={`rounded-full px-3 py-1 text-xs font-medium ${statusClass(group.status)}`}
                    >
                      {group.status.replace("_", " ")}
                    </span>
                  </td>
                  <td className="px-5 py-4 text-slate-300">
                    {group.completed_batch_count} / {group.batch_count}
                  </td>
                  <td className="px-5 py-4 text-slate-400">
                    {formatRelativeTime(group.created_at)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          {loading && <div className="p-10 text-center text-slate-400">Loading…</div>}
          {!loading && items.length === 0 && (
            <div className="p-10 text-center text-slate-400">
              No multi-window diurnal profile groups yet. Switch to &quot;Multi-Window Diurnal
              Profile&quot; on the Global Analysis form to launch one.
            </div>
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
    case "failed":
      return "bg-red-950 text-red-300";
    default:
      return "bg-slate-800 text-slate-300";
  }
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
  createGlobalBatchDiurnal,
  createGlobalBatchSeries,
  estimateGlobalBatch,
  getGlobalBatch,
  getGlobalCities,
  getOptimization,
  getRobustnessStudy,
  getScreening,
  getSurrogateModelContext,
} from "@/lib/api-client";
import {
  CANDIDATE_SERIES_YEARS,
  toggleSeriesYear,
  validateSeriesYears,
} from "@/lib/global-batch-series";
import {
  CANDIDATE_DIURNAL_HOURS,
  formatLocalHour,
  toggleDiurnalHour,
  validateDiurnalHours,
} from "@/lib/global-batch-diurnal";

import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import { EnvironmentAssumptionsFields } from "@/components/simulation/environment-assumptions-fields";
import {
  DEFAULT_DEMO_CONTROL_MATERIAL,
  DEFAULT_DEMO_PERSON,
  FOUR_TYPICAL_CLIMATE_CITIES,
  HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
  applyMaterialOverridesFromParams,
} from "@/lib/canonical-cases";
import {
  optimizationToGlobalBatchCreate,
  robustnessToGlobalBatchCreate,
  screeningToGlobalBatchCreate,
  surrogateSweepToGlobalBatchCreate,
} from "@/lib/simulation-comparison";

import type {
  AnalysisResolution,
  ExecutionProfile,
  ExposureMatchMode,
  GlobalBatchCreate,
  GlobalBatchEstimate,
  GlobalCity,
} from "@/types/global-batch";
import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  withElevationPressure,
} from "@/lib/environment-assumptions";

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
  const searchParams = useSearchParams();
  const sourceBatchId = searchParams.get("from");
  const fromOptimizationId = searchParams.get("optimization");
  const fromScreeningId = searchParams.get("screening");
  const fromRobustnessId = searchParams.get("robustness");
  const fromSurrogateModelId = searchParams.get("surrogate_model");
  const paramCase = searchParams.get("case");
  const paramJson = searchParams.get("params");
  const paramName = searchParams.get("name");
  const paramRho = searchParams.get("rho");
  const paramEps = searchParams.get("eps");
  const paramClo = searchParams.get("clo");
  const paramRe = searchParams.get("re");
  const paramTauSol = searchParams.get("tau_sol");
  const paramTauIr = searchParams.get("tau_ir");
  const paramEpsW = searchParams.get("eps_w");
  const paramEpsG = searchParams.get("eps_g");

  const [prefillBanner, setPrefillBanner] = useState("");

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

  const [analysisMode, setAnalysisMode] = useState<"single" | "series" | "diurnal">("single");
  const [seriesYears, setSeriesYears] = useState<number[]>([2021, 2022, 2023]);
  const [diurnalHours, setDiurnalHours] = useState<number[]>([8, 12, 16, 20]);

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
        const allIds = response.map((city) => city.id);

        if (sourceBatchId) {
          const source = await getGlobalBatch(sourceBatchId);
          if (disposed) return;
          setRequest({
            ...initialRequest,
            ...source.request,
            name: `${source.request.name} (copy)`,
          });
          setPrefillBanner(`Cloned configuration from batch "${source.request.name}".`);
        } else if (fromOptimizationId) {
          const opt = await getOptimization(fromOptimizationId);
          const derived = optimizationToGlobalBatchCreate(initialRequest, opt, allIds);
          if (!disposed && derived) {
            setRequest(derived);
            setPrefillBanner(
              `Closed-loop handoff from Inverse Optimization "${opt.name}" (${opt.city_id} best candidate). Submit to evaluate global multi-city climate adaptation.`,
            );
          }
        } else if (fromScreeningId) {
          const scr = await getScreening(fromScreeningId);
          if (scr.model_id) {
            const ctx = await getSurrogateModelContext(scr.model_id);
            const derived = screeningToGlobalBatchCreate(initialRequest, scr, ctx, allIds);
            if (!disposed && derived) {
              setRequest(derived);
              setPrefillBanner(
                `Closed-loop handoff from Surrogate Screening "${scr.name}" (physics rank-1 recommended garment).`,
              );
            }
          }
        } else if (fromRobustnessId) {
          const study = await getRobustnessStudy(fromRobustnessId);
          const derived = robustnessToGlobalBatchCreate(initialRequest, study, allIds);
          if (!disposed && derived) {
            setRequest(derived);
            setPrefillBanner(
              `Closed-loop handoff from Robustness Study "${study.name}" (${derived.rc_material.name}).`,
            );
          }
        } else if (fromSurrogateModelId) {
          const ctx = await getSurrogateModelContext(fromSurrogateModelId);
          let parsedParams: Record<string, number> = {};
          if (paramJson) {
            try {
              parsedParams = JSON.parse(paramJson) as Record<string, number>;
            } catch {
              parsedParams = {};
            }
          }
          const derived = surrogateSweepToGlobalBatchCreate(
            initialRequest,
            ctx,
            parsedParams,
            allIds,
          );
          if (!disposed) {
            setRequest(derived);
            setPrefillBanner(
              `Closed-loop handoff from ML Quick Sweep (${ctx.name}). Submit to confirm annual/seasonal multi-city physics performance.`,
            );
          }
        } else if (paramCase || paramRho || paramEps || paramClo || paramName) {
          const rcMaterial = applyMaterialOverridesFromParams(initialRequest.rc_material, {
            name: paramName,
            rho: paramRho,
            eps: paramEps,
            clo: paramClo,
            re: paramRe,
            tau_sol: paramTauSol,
            tau_ir: paramTauIr,
            eps_w: paramEpsW,
            eps_g: paramEpsG,
          });
          const targetCities =
            paramCase === "four_climates"
              ? allIds.filter((id) =>
                  (FOUR_TYPICAL_CLIMATE_CITIES as readonly string[]).includes(id),
                )
              : allIds;
          setRequest((current) => ({
            ...current,
            name: `Global climate adaptation: ${rcMaterial.name}`.slice(0, 200),
            city_ids: targetCities.length > 0 ? targetCities : allIds,
            person: { ...DEFAULT_DEMO_PERSON },
            control_material: { ...DEFAULT_DEMO_CONTROL_MATERIAL },
            rc_material: rcMaterial,
            environment_assumptions: withElevationPressure(
              DEFAULT_ENVIRONMENT_ASSUMPTIONS,
              true,
            ),
          }));
          setPrefillBanner(
            `Closed-loop handoff from Home Workbench ("${rcMaterial.name}", ρ=${rcMaterial.solar_reflectance.toFixed(2)}, ε=${rcMaterial.infrared_emissivity.toFixed(2)}, clo=${rcMaterial.clothing_insulation_clo.toFixed(2)}, ISA plateau pressure enabled).`,
          );
        } else {
          setRequest((current) => ({
            ...current,
            city_ids: allIds,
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
  }, [
    sourceBatchId,
    fromOptimizationId,
    fromScreeningId,
    fromRobustnessId,
    fromSurrogateModelId,
    paramCase,
    paramJson,
    paramName,
    paramRho,
    paramEps,
    paramClo,
    paramRe,
    paramTauSol,
    paramTauIr,
    paramEpsW,
    paramEpsG,
  ]);

  const canEstimate =
    request.city_ids.length > 0 &&
    request.start_month >= 1 &&
    request.start_month <= 12 &&
    request.end_month >= 1 &&
    request.end_month <= 12;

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

  const highAltitudeSelectedCities = useMemo(
    () =>
      cities.filter(
        (c) =>
          request.city_ids.includes(c.id) &&
          c.elevation_m >= HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
      ),
    [cities, request.city_ids],
  );
  const elevationPressureEnabled = Boolean(
    request.environment_assumptions?.account_for_elevation_pressure,
  );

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

    if (analysisMode === "series") {
      const seriesErr = validateSeriesYears(
        seriesYears,
        request.start_month,
        request.end_month,
      );
      if (seriesErr) {
        setError(seriesErr);
        return;
      }
    } else if (analysisMode === "diurnal") {
      const diurnalErr = validateDiurnalHours(diurnalHours);
      if (diurnalErr) {
        setError(diurnalErr);
        return;
      }
    }

    try {
      setSubmitting(true);
      setError("");

      if (analysisMode === "series") {
        const series = await createGlobalBatchSeries({
          name: request.name,
          base: request,
          years: seriesYears,
        });
        router.push(`/global-analysis/series/${series.series_id}`);
      } else if (analysisMode === "diurnal") {
        const diurnal = await createGlobalBatchDiurnal({
          name: request.name,
          base: request,
          start_hours: diurnalHours,
        });
        router.push(`/global-analysis/diurnal/${diurnal.diurnal_group_id}`);
      } else {
        const batch =
          await createGlobalBatch(request);

        router.push(
          `/global-analysis/${batch.id}`,
        );
      }
    } catch (caughtError) {
      setError(
        getErrorMessage(
          caughtError,
          analysisMode === "series"
            ? "Unable to create the multi-year analysis series."
            : analysisMode === "diurnal"
              ? "Unable to create the multi-window diurnal profile."
              : "Unable to create the analysis batch.",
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
          <div className="flex flex-wrap gap-4">
            <Link
              href="/global-analysis/diurnal"
              className="text-sm text-cyan-300 hover:underline"
            >
              Diurnal profiles →
            </Link>
            <Link
              href="/global-analysis/series"
              className="text-sm text-cyan-300 hover:underline"
            >
              Multi-year series →
            </Link>
            <Link
              href="/global-analysis/batches"
              className="text-sm text-cyan-300 hover:underline"
            >
              View previous batches →
            </Link>
          </div>
        </header>

        {error && (
          <div className="mt-6 rounded-xl border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        {prefillBanner && (
          <div className="mt-6 rounded-xl border border-cyan-800 bg-cyan-950/40 p-4 text-sm text-cyan-200">
            {prefillBanner}
          </div>
        )}

        {highAltitudeSelectedCities.length > 0 && !elevationPressureEnabled && (
          <div className="mt-6 flex flex-wrap items-center justify-between gap-3 rounded-xl border border-amber-800 bg-amber-950/40 p-4 text-xs text-amber-200">
            <span>
              Selected cities include high-altitude plateau site(s) (
              {highAltitudeSelectedCities
                .map((c) => `${c.name} ${c.elevation_m} m`)
                .join(", ")}
              ), while ISA barometric pressure correction is currently disabled.
            </span>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({
                  ...current,
                  environment_assumptions: withElevationPressure(
                    current.environment_assumptions ??
                      DEFAULT_ENVIRONMENT_ASSUMPTIONS,
                    true,
                  ),
                }))
              }
              className="rounded-lg bg-amber-400 px-3 py-1.5 font-semibold text-slate-950 hover:bg-amber-300"
            >
              Enable ISA Elevation Pressure
            </button>
          </div>
        )}

        <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <h2 className="text-xl font-semibold">
              General Settings
            </h2>
            <div className="inline-flex rounded-xl border border-slate-700 bg-slate-950 p-1 text-xs">
              <button
                type="button"
                onClick={() => setAnalysisMode("single")}
                className={`rounded-lg px-3 py-1.5 font-medium ${
                  analysisMode === "single"
                    ? "bg-cyan-400 text-slate-950"
                    : "text-slate-300 hover:text-white"
                }`}
              >
                Single Year Batch
              </button>
              <button
                type="button"
                onClick={() => setAnalysisMode("series")}
                className={`rounded-lg px-3 py-1.5 font-medium ${
                  analysisMode === "series"
                    ? "bg-cyan-400 text-slate-950"
                    : "text-slate-300 hover:text-white"
                }`}
              >
                Multi-Year Climatology Series (2–10 yrs)
              </button>
              <button
                type="button"
                onClick={() => setAnalysisMode("diurnal")}
                className={`rounded-lg px-3 py-1.5 font-medium ${
                  analysisMode === "diurnal"
                    ? "bg-cyan-400 text-slate-950"
                    : "text-slate-300 hover:text-white"
                }`}
              >
                Multi-Window Diurnal Profile (2–6 hrs)
              </button>
            </div>
          </div>

          {analysisMode === "diurnal" && (
            <div className="mt-4 rounded-xl border border-cyan-900/70 bg-cyan-950/30 p-4">
              <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                <span className="font-medium text-cyan-200">
                  Diurnal Local Start Hours ({diurnalHours.length} selected, 2–6 required; Stage 36):
                </span>
                <div className="flex flex-wrap gap-2">
                  <button
                    type="button"
                    onClick={() => setDiurnalHours([8, 12, 16, 20])}
                    className="rounded-lg border border-cyan-800 px-2.5 py-1 text-cyan-300 hover:bg-cyan-950"
                  >
                    4-Window Day/Evening (08, 12, 16, 20)
                  </button>
                  <button
                    type="button"
                    onClick={() => setDiurnalHours([8, 12, 16])}
                    className="rounded-lg border border-cyan-800 px-2.5 py-1 text-cyan-300 hover:bg-cyan-950"
                  >
                    Daytime 3-Window (08, 12, 16)
                  </button>
                  <button
                    type="button"
                    onClick={() => setDiurnalHours([6, 10, 14, 18, 22])}
                    className="rounded-lg border border-cyan-800 px-2.5 py-1 text-cyan-300 hover:bg-cyan-950"
                  >
                    5-Window Full Cycle
                  </button>
                </div>
              </div>
              <div className="mt-3 flex flex-wrap gap-2">
                {CANDIDATE_DIURNAL_HOURS.map((hr) => {
                  const active = diurnalHours.includes(hr);
                  return (
                    <button
                      key={hr}
                      type="button"
                      onClick={() => setDiurnalHours((curr) => toggleDiurnalHour(curr, hr))}
                      className={`rounded-lg border px-3 py-1 font-mono text-xs ${
                        active
                          ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                          : "border-slate-700 bg-slate-950 text-slate-400 hover:border-slate-500"
                      }`}
                    >
                      {formatLocalHour(hr)}
                    </button>
                  );
                })}
              </div>
              {(request.minimum_solar_radiation_w_m2 !== null ||
                request.minimum_air_temperature_c !== null) && (
                <div className="mt-3 flex flex-wrap items-center justify-between gap-2 rounded-lg border border-amber-800/70 bg-amber-950/30 px-3 py-2 text-xs text-amber-200">
                  <span>
                    Evening/early-morning windows may have solar irradiance below 300 W/m². Disable
                    the daytime solar/air eligibility filter to compare all windows uniformly.
                  </span>
                  <button
                    type="button"
                    onClick={() =>
                      setRequest((current) => ({
                        ...current,
                        minimum_air_temperature_c: null,
                        minimum_solar_radiation_w_m2: null,
                      }))
                    }
                    className="rounded-md bg-amber-400 px-2.5 py-1 font-semibold text-slate-950 hover:bg-amber-300"
                  >
                    Use All-Window Eligibility
                  </button>
                </div>
              )}
              <p className="mt-2 text-xs text-slate-400">
                Submits {diurnalHours.length} linked batches across local start hours and computes
                diurnal window mean, min–max spread, best hour, and worst hour per city.
              </p>
            </div>
          )}

          {analysisMode === "series" && (
            <div className="mt-4 rounded-xl border border-cyan-900/70 bg-cyan-950/30 p-4">
              <div className="flex flex-wrap items-center justify-between gap-2 text-xs">
                <span className="font-medium text-cyan-200">
                  Climatology Calendar Years ({seriesYears.length} selected, 2–10 required; Stage 33):
                </span>
                <div className="flex flex-wrap gap-2">
                  <button
                    type="button"
                    onClick={() => setSeriesYears([2021, 2022, 2023])}
                    className="rounded-lg border border-cyan-800 px-2.5 py-1 text-cyan-300 hover:bg-cyan-950"
                  >
                    3-Year (2021–2023)
                  </button>
                  <button
                    type="button"
                    onClick={() => setSeriesYears([2019, 2020, 2021, 2022, 2023])}
                    className="rounded-lg border border-cyan-800 px-2.5 py-1 text-cyan-300 hover:bg-cyan-950"
                  >
                    5-Year (2019–2023)
                  </button>
                </div>
              </div>
              <div className="mt-3 flex flex-wrap gap-2">
                {CANDIDATE_SERIES_YEARS.map((yr) => {
                  const active = seriesYears.includes(yr);
                  return (
                    <button
                      key={yr}
                      type="button"
                      onClick={() => setSeriesYears((curr) => toggleSeriesYear(curr, yr))}
                      className={`rounded-lg border px-3 py-1 font-mono text-xs ${
                        active
                          ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                          : "border-slate-700 bg-slate-950 text-slate-400 hover:border-slate-500"
                      }`}
                    >
                      {yr}
                    </button>
                  );
                })}
              </div>
              <p className="mt-2 text-xs text-slate-400">
                Submits {seriesYears.length} linked annual batches and computes multi-year mean,
                sample standard deviation (ddof = 1), min–max range, and OLS annual trend per city.
              </p>
            </div>
          )}

          <div className="mt-4 flex flex-wrap items-center gap-2 text-xs">
            <span className="text-slate-400">Seasonal window presets:</span>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({ ...current, start_month: 1, end_month: 12 }))
              }
              className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-600"
            >
              Full Year (Jan–Dec)
            </button>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({ ...current, start_month: 6, end_month: 8 }))
              }
              className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-600"
            >
              NH Summer (Jun–Aug)
            </button>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({ ...current, start_month: 12, end_month: 2 }))
              }
              className="rounded-lg border border-cyan-800 bg-cyan-950/50 px-3 py-1 text-cyan-300 hover:border-cyan-500"
            >
              SH Cross-Year Summer (Dec–Feb, {request.year}→{request.year + 1})
            </button>
          </div>

          {request.start_month > request.end_month && (
            <p className="mt-3 rounded-lg border border-cyan-900 bg-cyan-950/40 px-3.5 py-2 text-xs text-cyan-200">
              Cross-year seasonal span enabled (Stage 28): months {request.start_month}–12 use{" "}
              {request.year} weather and months 1–{request.end_month} wrap seamlessly into{" "}
              {request.year + 1}.
            </p>
          )}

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
              disabled={analysisMode === "series"}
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
              disabled={analysisMode === "diurnal"}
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

          <div className="mt-4 flex flex-wrap items-center gap-2 text-xs">
            <span className="text-slate-400">Seasonal window presets:</span>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({ ...current, start_month: 1, end_month: 12 }))
              }
              className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-600"
            >
              Full Year (Jan–Dec)
            </button>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({ ...current, start_month: 6, end_month: 8 }))
              }
              className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-600"
            >
              NH Summer (Jun–Aug)
            </button>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({ ...current, start_month: 12, end_month: 2 }))
              }
              className="rounded-lg border border-cyan-800 bg-cyan-950/50 px-3 py-1 text-cyan-300 hover:border-cyan-500"
            >
              SH Cross-Year Summer (Dec–Feb, {request.year}→{request.year + 1})
            </button>
          </div>

          {request.start_month > request.end_month && (
            <p className="mt-3 rounded-lg border border-cyan-900 bg-cyan-950/40 px-3.5 py-2 text-xs text-cyan-200">
              Cross-year seasonal span enabled (Stage 28): months {request.start_month}–12 use{" "}
              {request.year} weather and months 1–{request.end_month} wrap seamlessly into{" "}
              {request.year + 1}.
            </p>
          )}

          <div className="mt-5 flex flex-wrap items-center gap-2 text-xs">
            <span className="text-slate-400">Exposure filter mode (Stage 32):</span>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({
                  ...current,
                  minimum_air_temperature_c: 30,
                  minimum_solar_radiation_w_m2: 300,
                }))
              }
              className={`rounded-lg border px-3 py-1.5 transition ${
                request.minimum_air_temperature_c !== null ||
                request.minimum_solar_radiation_w_m2 !== null
                  ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                  : "border-slate-700 text-slate-300 hover:border-slate-500"
              }`}
            >
              Hot sunny windows (default: ≥ 30 °C &amp; ≥ 300 W/m²)
            </button>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({
                  ...current,
                  minimum_air_temperature_c: null,
                  minimum_solar_radiation_w_m2: null,
                }))
              }
              className={`rounded-lg border px-3 py-1.5 transition ${
                request.minimum_air_temperature_c === null &&
                request.minimum_solar_radiation_w_m2 === null
                  ? "border-emerald-400 bg-emerald-950 text-emerald-200"
                  : "border-slate-700 text-slate-300 hover:border-slate-500"
              }`}
            >
              All-season (no air/solar eligibility filter)
            </button>
          </div>

          <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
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

            {request.minimum_air_temperature_c !== null && (
              <NumberField
                label="Minimum Air Temperature"
                value={request.minimum_air_temperature_c}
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
            )}

            {request.minimum_solar_radiation_w_m2 !== null && (
              <NumberField
                label="Minimum Solar Radiation"
                value={request.minimum_solar_radiation_w_m2}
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
            )}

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

            <NumberField
              label="SET* Comfort Band Lower"
              value={request.comfort_band_lower_set_c ?? 22.2}
              min={-10}
              max={45}
              step={0.2}
              suffix="°C"
              onChange={(val) =>
                setRequest((current) => {
                  const next = { ...current };
                  if (Math.abs(val - 22.2) < 1e-6) {
                    delete next.comfort_band_lower_set_c;
                  } else {
                    next.comfort_band_lower_set_c = val;
                  }
                  return next;
                })
              }
            />

            <NumberField
              label="SET* Comfort Band Upper"
              value={request.comfort_band_upper_set_c ?? 25.6}
              min={-10}
              max={45}
              step={0.2}
              suffix="°C"
              onChange={(val) =>
                setRequest((current) => {
                  const next = { ...current };
                  if (Math.abs(val - 25.6) < 1e-6) {
                    delete next.comfort_band_upper_set_c;
                  } else {
                    next.comfort_band_upper_set_c = val;
                  }
                  return next;
                })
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
              durationMinutes={request.duration_minutes}
              onChange={(person) =>
                setRequest((current) => ({
                  ...current,
                  person,
                }))
              }
              onDurationChange={(duration_minutes) =>
                setRequest((current) => ({
                  ...current,
                  duration_minutes,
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
              : analysisMode === "series"
                ? `Start Multi-Year Series (${seriesYears.length} yrs)`
                : analysisMode === "diurnal"
                  ? `Start Diurnal Profile (${diurnalHours.length} windows)`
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
    request.start_month < 1 ||
    request.start_month > 12 ||
    request.end_month < 1 ||
    request.end_month > 12
  ) {
    return "Start month and end month must be between 1 and 12.";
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

### File: `frontend/src/app/global-analysis/series/[seriesId]/page.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useMemo, useState } from "react";
import type { Data } from "plotly.js";

import {
  getGlobalBatchSeries,
  getGlobalBatchSeriesExportUrl,
  getGlobalBatchSeriesGeoJson,
} from "@/lib/api-client";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import { isTerminalBatchStatus } from "@/lib/global-batch-progress";
import {
  SERIES_METRIC_LABELS,
  SERIES_METRIC_UNITS,
} from "@/lib/global-batch-series";
import {
  SERIES_METRIC_KEYS,
  type GeoJsonFeatureCollection,
  type GlobalBatchSeriesDetail,
  type SeriesMetricKey,
} from "@/types/global-batch";

const GlobalAdaptationMap = dynamic(
  () => import("@/components/global-adaptation-map"),
  {
    ssr: false,
    loading: () => (
      <div className="flex h-[32rem] items-center justify-center rounded-2xl bg-slate-950 text-slate-400">
        Loading multi-year climatology map…
      </div>
    ),
  },
);

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

export default function GlobalBatchSeriesDetailPage() {
  const { seriesId } = useParams<{ seriesId: string }>();
  const [detail, setDetail] = useState<GlobalBatchSeriesDetail | null>(null);
  const [geoJson, setGeoJson] = useState<GeoJsonFeatureCollection | null>(null);
  const [metric, setMetric] = useState<SeriesMetricKey>("annual_average_skin_improvement_c");
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const next = await getGlobalBatchSeries(seriesId);
        if (disposed) return;
        setDetail(next);
        setError("");
        if (next.completed_years.length > 0) {
          getGlobalBatchSeriesGeoJson(seriesId)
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
            caught instanceof Error ? caught.message : "Unable to load multi-year series.",
          );
        }
      }
    }

    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [seriesId]);

  const chartTraces = useMemo<Data[]>(() => {
    if (!detail || detail.cities.length === 0) return [];
    const citiesWithMetric = detail.cities.filter(
      (c) => c.metrics[metric]?.mean != null,
    );
    if (citiesWithMetric.length === 0) return [];

    return [
      {
        type: "bar",
        name: "Multi-year mean ± std",
        x: citiesWithMetric.map((c) => c.city_name),
        y: citiesWithMetric.map((c) => c.metrics[metric]?.mean ?? 0),
        error_y: {
          type: "data",
          array: citiesWithMetric.map((c) => c.metrics[metric]?.std ?? 0),
          visible: true,
          color: "#94a3b8",
        },
        marker: { color: "#22d3ee" },
      },
      {
        type: "scatter",
        mode: "markers",
        name: "Multi-year maximum",
        x: citiesWithMetric.map((c) => c.city_name),
        y: citiesWithMetric.map((c) => c.metrics[metric]?.maximum ?? null),
        marker: { color: "#34d399", size: 8, symbol: "triangle-up" },
      },
      {
        type: "scatter",
        mode: "markers",
        name: "Multi-year minimum",
        x: citiesWithMetric.map((c) => c.city_name),
        y: citiesWithMetric.map((c) => c.metrics[metric]?.minimum ?? null),
        marker: { color: "#fbbf24", size: 8, symbol: "triangle-down" },
      },
    ];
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
            <p className="text-slate-400">Loading multi-year climatology series…</p>
          )}
        </div>
      </main>
    );
  }

  const unit = SERIES_METRIC_UNITS[metric];
  const label = SERIES_METRIC_LABELS[metric];

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-[95rem] space-y-8 px-6 py-10">
        <nav className="flex items-center gap-2 text-sm text-slate-400">
          <Link href="/global-analysis" className="hover:text-white">
            Global Analysis
          </Link>
          <span>/</span>
          <Link href="/global-analysis/series" className="hover:text-white">
            Multi-Year Series
          </Link>
          <span>/</span>
          <span className="text-slate-200">{detail.name}</span>
        </nav>

        <header className="flex flex-wrap items-start justify-between gap-4 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div>
            <p className="text-xs uppercase tracking-wide text-cyan-400">
              Multi-Year Climate Adaptation Climatology (Stage 33)
            </p>
            <h1 className="mt-2 text-3xl font-bold">{detail.name}</h1>
            <p className="mt-2 text-sm text-slate-400">
              Series ID: <span className="font-mono text-slate-300">{detail.series_id}</span> · Years:{" "}
              <span className="font-mono text-slate-200">{detail.years.join(", ")}</span> · Status:{" "}
              <span className="font-semibold text-cyan-300">{detail.status}</span> ({detail.progress}%)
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
                Compare Child Years
              </Link>
            )}
            <a
              href={getGlobalBatchSeriesExportUrl(detail.series_id, "csv")}
              className="rounded-lg bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
            >
              Export Climatology CSV
            </a>
            <a
              href={getGlobalBatchSeriesExportUrl(detail.series_id, "json")}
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
          <h2 className="text-xl font-semibold">Member Year Batches</h2>
          <div className="mt-4 overflow-x-auto">
            <table className="w-full min-w-[44rem] text-left text-sm">
              <thead className="border-b border-slate-700 text-slate-400">
                <tr>
                  <th className="px-3 py-2">Calendar Year</th>
                  <th className="px-3 py-2">Batch</th>
                  <th className="px-3 py-2">Status</th>
                  <th className="px-3 py-2">Progress</th>
                  <th className="px-3 py-2">Cities Completed</th>
                </tr>
              </thead>
              <tbody>
                {detail.batches.map((b) => (
                  <tr key={b.batch_id} className="border-b border-slate-800">
                    <td className="px-3 py-2 font-mono font-semibold text-cyan-300">{b.year}</td>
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
              Multi-Year Climatology Mean Map ({detail.completed_years.join(", ")})
            </h2>
            <GlobalAdaptationMap data={geoJson} />
          </section>
        )}

        <section className="space-y-5 rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-center justify-between gap-4">
            <div>
              <h2 className="text-xl font-semibold">
                Interannual Variability &amp; OLS Linear Trend — {label} ({unit})
              </h2>
              <p className="mt-1 text-xs text-slate-400">
                Sample standard deviation uses Bessel correction (ddof = 1 when n ≥ 2); trend is
                ordinary least-squares slope per calendar year.
              </p>
            </div>
            <div className="flex flex-wrap gap-2 text-xs">
              {SERIES_METRIC_KEYS.map((key) => (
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
                  {SERIES_METRIC_LABELS[key]}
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
                  margin: { l: 55, r: 20, t: 20, b: 60 },
                  yaxis: { title: { text: `${label} (${unit})` }, gridcolor: "#1e293b" },
                  xaxis: { gridcolor: "#1e293b" },
                  legend: { orientation: "h", y: 1.12 },
                }}
                config={{ displayModeBar: false, responsive: true }}
                style={{ width: "100%", height: "100%" }}
              />
            </div>
          )}

          <div className="overflow-x-auto">
            <table className="w-full min-w-[64rem] text-left text-sm">
              <thead className="border-b border-slate-700 text-slate-400">
                <tr>
                  <th className="px-3 py-2">City</th>
                  <th className="px-3 py-2">Years (n)</th>
                  <th className="px-3 py-2">Mean ({unit})</th>
                  <th className="px-3 py-2">Std ({unit})</th>
                  <th className="px-3 py-2">Min .. Max</th>
                  <th className="px-3 py-2">Trend ({unit}/yr)</th>
                  {detail.years.map((y) => (
                    <th key={y} className="px-3 py-2 font-mono">
                      {y}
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
                        <span className="font-medium text-slate-200">{city.city_name}</span>
                        <span className="ml-2 text-xs text-slate-500">{city.country}</span>
                      </td>
                      <td className="px-3 py-2 font-mono">{stat?.n_years ?? 0}</td>
                      <td className="px-3 py-2 font-mono font-semibold text-cyan-300">
                        {formatNumber(stat?.mean ?? null, 3)}
                      </td>
                      <td className="px-3 py-2 font-mono text-slate-300">
                        {formatNumber(stat?.std ?? null, 3)}
                      </td>
                      <td className="px-3 py-2 font-mono text-xs text-slate-300">
                        {stat?.minimum != null && stat?.maximum != null
                          ? `${formatNumber(stat.minimum, 3)} .. ${formatNumber(stat.maximum, 3)}`
                          : "—"}
                      </td>
                      <td className="px-3 py-2 font-mono text-slate-200">
                        {formatSignedNumber(stat?.trend_per_year ?? null, 4)}
                      </td>
                      {detail.years.map((y) => (
                        <td key={y} className="px-3 py-2 font-mono text-xs text-slate-400">
                          {formatNumber(stat?.values_by_year?.[String(y)] ?? null, 3)}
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

```

### File: `frontend/src/app/global-analysis/series/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { listGlobalBatchSeries } from "@/lib/api-client";
import { isTerminalBatchStatus } from "@/lib/global-batch-progress";
import { formatRelativeTime } from "@/lib/relative-time";
import type { GlobalBatchSeriesSummaryItem } from "@/types/global-batch";

const PAGE_SIZE = 20;
const REFRESH_MS = 10000;

export default function GlobalBatchSeriesListPage() {
  const [items, setItems] = useState<GlobalBatchSeriesSummaryItem[]>([]);
  const [total, setTotal] = useState(0);
  const [offset, setOffset] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const response = await listGlobalBatchSeries(PAGE_SIZE, offset);
        if (disposed) return;
        setItems(response.items);
        setTotal(response.total);
        setError("");
        if (response.items.some((s) => !isTerminalBatchStatus(s.status))) {
          timer = window.setTimeout(load, REFRESH_MS);
        }
      } catch (caught) {
        if (!disposed) {
          setError(
            caught instanceof Error ? caught.message : "Unable to load multi-year series.",
          );
        }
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
            <p className="text-sm text-cyan-400">Global Analysis · Stage 33</p>
            <h1 className="mt-2 text-3xl font-bold">Multi-Year Climatology Series</h1>
            <p className="mt-2 max-w-3xl text-sm text-slate-400">
              Grouped multi-year global adaptation batches reporting interannual mean, standard
              deviation, min–max range, and OLS annual trend across cities.
            </p>
          </div>
          <div className="flex flex-wrap gap-3">
            <Link
              href="/global-analysis/diurnal"
              className="rounded-lg border border-slate-700 px-5 py-2.5 text-slate-200 hover:bg-slate-800"
            >
              Diurnal Profiles
            </Link>
            <Link
              href="/global-analysis/batches"
              className="rounded-lg border border-slate-700 px-5 py-2.5 text-slate-200 hover:bg-slate-800"
            >
              Single-Year Batches
            </Link>
            <Link
              href="/global-analysis"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950 hover:bg-cyan-300"
            >
              New Analysis / Series
            </Link>
          </div>
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-900 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-4">Series</th>
                <th className="px-5 py-4">Name</th>
                <th className="px-5 py-4">Years</th>
                <th className="px-5 py-4">Status</th>
                <th className="px-5 py-4">Completed Batches</th>
                <th className="px-5 py-4">Created</th>
              </tr>
            </thead>
            <tbody>
              {items.map((series) => (
                <tr key={series.series_id} className="border-t border-slate-800 bg-slate-950">
                  <td className="px-5 py-4">
                    <Link
                      href={`/global-analysis/series/${series.series_id}`}
                      className="font-mono text-cyan-300 hover:underline"
                    >
                      {series.series_id.slice(0, 8)}
                    </Link>
                  </td>
                  <td className="px-5 py-4 text-slate-200">{series.name}</td>
                  <td className="px-5 py-4 font-mono text-xs text-slate-300">
                    {series.years.join(", ")}
                  </td>
                  <td className="px-5 py-4">
                    <span
                      className={`rounded-full px-3 py-1 text-xs font-medium ${statusClass(series.status)}`}
                    >
                      {series.status.replace("_", " ")}
                    </span>
                  </td>
                  <td className="px-5 py-4 text-slate-300">
                    {series.completed_batch_count} / {series.batch_count}
                  </td>
                  <td className="px-5 py-4 text-slate-400">
                    {formatRelativeTime(series.created_at)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          {loading && <div className="p-10 text-center text-slate-400">Loading…</div>}
          {!loading && items.length === 0 && (
            <div className="p-10 text-center text-slate-400">
              No multi-year climatology series yet. Switch to &quot;Multi-Year Climatology Series&quot; on
              the Global Analysis form to launch one.
            </div>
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
    case "failed":
      return "bg-red-950 text-red-300";
    default:
      return "bg-slate-800 text-slate-300";
  }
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

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { MaterialHeader } from "@/components/materials/material-header";
import { SolarSpectrumPanel } from "@/components/materials/solar-spectrum-panel";
import { SpectrumBandPanel } from "@/components/materials/spectrum-band-panel";
import { getMaterial, getSimulationJobs, uploadMaterialSpectrum } from "@/lib/api-client";
import type { Material } from "@/types/material";
import type { SimulationJob } from "@/types/simulation";

type SpectrumType =
  | "solar_reflectance"
  | "solar_transmittance"
  | "mir_emissivity"
  | "mir_transmittance";

export default function MaterialDetailPage() {
  const parameters = useParams<{ materialId: string }>();
  const materialId = parameters.materialId;

  return <MaterialDetailContent key={materialId} materialId={materialId} />;
}

function MaterialDetailContent({ materialId }: { materialId: string }) {
  const [material, setMaterial] = useState<Material | null>(null);
  const [file, setFile] = useState<File | null>(null);
  const [spectrumType, setSpectrumType] = useState<SpectrumType>("mir_emissivity");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);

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
            caughtError instanceof Error ? caughtError.message : "Loading material failed",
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
    const latestVersion = material?.versions.at(-1);
    if (!file || !latestVersion) return;

    setUploading(true);
    setMessage("");
    setError("");

    try {
      await uploadMaterialSpectrum(latestVersion.id, spectrumType, file);
      const refreshedMaterial = await getMaterial(materialId);
      setMaterial(refreshedMaterial);
      setFile(null);
      setMessage("Spectrum uploaded successfully");
    } catch (caughtError) {
      setError(caughtError instanceof Error ? caughtError.message : "Upload failed");
    } finally {
      setUploading(false);
    }
  }

  if (loading) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        Loading material...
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

  const latestVersion = material.versions.at(-1);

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
          {material.versions.map((version) => (
            <article
              key={version.id}
              className="rounded-2xl border border-slate-800 bg-slate-900 p-6"
            >
              <div className="flex flex-wrap items-center justify-between gap-4">
                <h2 className="text-xl font-semibold">Version {version.version_number}</h2>
                <span className="rounded-full bg-slate-800 px-3 py-1 text-xs text-slate-300">
                  {version.mode}
                </span>
              </div>

              <div className="mt-4 grid gap-4 sm:grid-cols-2 md:grid-cols-5">
                <Metric label="solar reflectance" value={version.solar_reflectance} />
                <Metric label="solar transmittance" value={version.solar_transmittance} />
                <Metric label="infrared emissivity" value={version.infrared_emissivity} />
                <Metric label="infrared transmittance" value={version.infrared_transmittance} />
                <Metric
                  label="clothing insulation"
                  value={version.clothing_insulation_clo}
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
                  unit="m2*Pa/W"
                  fallback="Derived from clo"
                  digits={1}
                />
                <Metric
                  label="IR emissivity, 8-13 um"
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
                  Spectra uploaded: {version.spectra.length}
                </p>

                {version.spectra.length > 0 && (
                  <ul className="mt-3 space-y-2">
                    {version.spectra.map((spectrum) => (
                      <li
                        key={spectrum.id}
                        className="rounded-lg bg-slate-950 px-4 py-3 text-sm text-slate-300"
                      >
                        <span className="font-medium text-cyan-300">
                          {spectrum.spectrum_type}
                        </span>
                        <span className="ml-3 text-slate-500">
                          {spectrum.point_count} data points
                        </span>
                        <span className="ml-3 text-slate-500">
                          {spectrum.minimum_wavelength_um}-{spectrum.maximum_wavelength_um} um
                        </span>

                        {(spectrum.spectrum_type === "mir_emissivity" ||
                          spectrum.spectrum_type === "mir_transmittance") && (
                          <SpectrumBandPanel
                            materialId={material.id}
                            versionId={version.id}
                            versionNumber={version.version_number}
                            spectrumType={spectrum.spectrum_type}
                          />
                        )}

                        {(spectrum.spectrum_type === "solar_reflectance" ||
                          spectrum.spectrum_type === "solar_transmittance") && (
                          <SolarSpectrumPanel
                            materialId={material.id}
                            versionId={version.id}
                            spectrumType={spectrum.spectrum_type}
                          />
                        )}
                      </li>
                    ))}
                  </ul>
                )}
              </div>
              <ProvenanceTable sources={version.parameter_sources ?? null} />
              <LinkedSimulations versionId={version.id} />
            </article>
          ))}
        </section>

        {latestVersion && (
          <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">
              Upload Version {latestVersion.version_number} Spectra
            </h2>

            <p className="mt-2 text-sm text-slate-400">
              CSV must contain wavelength_um and value columns. Solar spectra (0.28-2.50 um) are
              weighted against ASTM G173-03 AM1.5G; MIR spectra are Planck-weighted at 305 K.
            </p>

            <div className="mt-5 flex flex-wrap gap-4">
              <select
                value={spectrumType}
                disabled={uploading}
                onChange={(event) => setSpectrumType(event.target.value as SpectrumType)}
                className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 disabled:opacity-50"
              >
                <option value="solar_reflectance">Solar Reflectance Spectra</option>
                <option value="solar_transmittance">Solar Transmittance Spectra</option>
                <option value="mir_emissivity">Infrared Emissivity Spectra</option>
                <option value="mir_transmittance">Infrared Transmittance Spectra</option>
              </select>

              <input
                key={file?.name ?? "empty-file-input"}
                type="file"
                accept=".csv,text/csv"
                disabled={uploading}
                onChange={(event) => {
                  setFile(event.target.files?.[0] ?? null);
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
                {uploading ? "Uploading..." : "Upload"}
              </button>
            </div>

            {file && (
              <p className="mt-4 text-sm text-slate-400">File selected: {file.name}</p>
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
  fallback = "-",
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
              <td className="py-2 text-slate-400">{source.reference ?? "-"}</td>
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
import type { ParameterSource } from "@/types/simulation";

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

function applySpectralQueryOverrides(
  base: MaterialVersionInput,
  query: URLSearchParams,
): MaterialVersionInput {
  const fromVer = query.get("from_version") ?? "previous";
  const fromVerId = query.get("from_version_id");
  const tempK = query.get("t") ?? "305";
  let next = {
    ...base,
    ...(fromVerId ? { copy_spectra_from_version_id: fromVerId } : {}),
  };
  const sources: Record<string, ParameterSource> = { ...(next.parameter_sources ?? {}) };
  const notes: string[] = [];

  const solarRefl = Number(query.get("solar_reflectance"));
  if (query.has("solar_reflectance") && Number.isFinite(solarRefl)) {
    const ref = `ASTM G173-03 AM1.5 Global Tilt weighted average of v${fromVer} solar_reflectance (0.28-2.50 um)`;
    next = { ...next, solar_reflectance: solarRefl };
    sources.solar_reflectance = { source_type: "derived", reference: ref };
    notes.push(`solar_reflectance derived via ASTM G173-03 AM1.5G (v${fromVer})`);
  }

  const solarTrans = Number(query.get("solar_transmittance"));
  if (query.has("solar_transmittance") && Number.isFinite(solarTrans)) {
    const ref = `ASTM G173-03 AM1.5 Global Tilt weighted average of v${fromVer} solar_transmittance (0.28-2.50 um)`;
    next = { ...next, solar_transmittance: solarTrans };
    sources.solar_transmittance = { source_type: "derived", reference: ref };
    notes.push(`solar_transmittance derived via ASTM G173-03 AM1.5G (v${fromVer})`);
  }

  const irWindow = Number(query.get("ir_window"));
  const irBroadband = Number(query.get("ir_broadband"));
  if (query.has("ir_window") && Number.isFinite(irWindow) && Number.isFinite(irBroadband)) {
    const ref = `Planck-weighted band average of the mir_emissivity spectrum of v${fromVer} at ${tempK} K`;
    next = {
      ...next,
      infrared_emissivity_window: irWindow,
      infrared_emissivity: irBroadband,
    };
    sources.infrared_emissivity_window = { source_type: "derived", reference: ref };
    sources.infrared_emissivity = { source_type: "derived", reference: ref };
    notes.push(`IR emissivities derived via ${tempK} K Planck weighting (v${fromVer})`);
  }

  const irTrans = Number(query.get("ir_transmittance"));
  if (query.has("ir_transmittance") && Number.isFinite(irTrans)) {
    const ref = `Planck-weighted 8-13 um average of v${fromVer} mir_transmittance at ${tempK} K`;
    next = { ...next, infrared_transmittance: irTrans };
    sources.infrared_transmittance = { source_type: "derived", reference: ref };
    notes.push(`infrared_transmittance derived via ${tempK} K Planck weighting (v${fromVer})`);
  }

  if (notes.length > 0) {
    next = {
      ...next,
      source_type: "derived",
      notes: notes.join("; ") + ".",
      parameter_sources: sources,
    };
  }
  return next;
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
          const query = new URLSearchParams(window.location.search);
          setDraft(applySpectralQueryOverrides(versionToInput(latest), query));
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
    return <main className="min-h-screen bg-slate-950 p-10 text-white">Loading material...</main>;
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
        </p>
        {base && base.spectra.length > 0 && (
          <label className="mt-4 flex items-center gap-2.5 rounded-xl border border-slate-800 bg-slate-900/70 px-4 py-3 text-sm text-slate-200">
            <input
              type="checkbox"
              checked={Boolean(draft.copy_spectra_from_version_id)}
              disabled={submitting}
              onChange={(e) =>
                update("copy_spectra_from_version_id", e.target.checked ? base.id : null)
              }
              className="h-4 w-4 accent-cyan-400"
            />
            <span>
              Carry forward {base.spectra.length} uploaded spectrum curve(s) from v{base.version_number} onto v
              {base.version_number + 1}
            </span>
          </label>
        )}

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
            {submitting ? "Creating version..." : "Create Version"}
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
import { ProvenanceEditor } from "@/components/materials/provenance-editor";
import { createMaterial, deriveStandaloneSpectra } from "@/lib/api-client";
import type {
  MaterialCreate,
  MaterialMode,
  MaterialVersionInput,
  SpectralOpticalDerivation,
  SpectrumType,
} from "@/types/material";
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

  const [spectrumFiles, setSpectrumFiles] = useState<Partial<Record<SpectrumType, File>>>({});
  const [spectrumElevationM, setSpectrumElevationM] = useState<number>(0);
  const [derivingSpectra, setDerivingSpectra] = useState(false);
  const [spectralPreview, setSpectralPreview] = useState<SpectralOpticalDerivation | null>(null);
  const [spectralError, setSpectralError] = useState("");

  async function handleDeriveSpectra() {
    if (Object.values(spectrumFiles).filter(Boolean).length === 0) {
      setSpectralError("Select at least one CSV spectrum file before deriving.");
      return;
    }
    setDerivingSpectra(true);
    setSpectralError("");
    try {
      const res = await deriveStandaloneSpectra({
        files: spectrumFiles,
        elevationM: spectrumElevationM,
        existingSolarReflectance: material.initial_version.solar_reflectance,
        existingSolarTransmittance: material.initial_version.solar_transmittance,
        existingInfraredEmissivity: material.initial_version.infrared_emissivity,
        existingInfraredTransmittance: material.initial_version.infrared_transmittance,
      });
      setSpectralPreview(res.derivation);
      const d = res.derivation.derived_fields;
      const nextVersion: MaterialVersionInput = {
        ...material.initial_version,
        ...(d.solar_reflectance != null ? { solar_reflectance: Number(d.solar_reflectance.toFixed(4)) } : {}),
        ...(d.solar_transmittance != null ? { solar_transmittance: Number(d.solar_transmittance.toFixed(4)) } : {}),
        ...(d.infrared_emissivity != null ? { infrared_emissivity: Number(d.infrared_emissivity.toFixed(4)) } : {}),
        ...(d.infrared_emissivity_window != null
          ? { infrared_emissivity_window: Number(d.infrared_emissivity_window.toFixed(4)) }
          : {}),
        ...(d.infrared_transmittance != null
          ? { infrared_transmittance: Number(d.infrared_transmittance.toFixed(4)) }
          : {}),
        source_type: "derived",
        parameter_sources: {
          ...(material.initial_version.parameter_sources ?? {}),
          ...res.derivation.derived_provenance,
        },
      };
      let nextMode: MaterialMode = nextVersion.mode;
      if (nextVersion.infrared_transmittance > 0.2) {
        nextMode = "infrared_transparent";
      } else if (nextVersion.infrared_emissivity_window != null) {
        nextMode = "hybrid";
      }
      nextVersion.mode = nextMode;
      setMaterial({
        ...material,
        initial_version: nextVersion,
        initial_spectra: res.spectra,
      });
    } catch (caught) {
      setSpectralError(caught instanceof Error ? caught.message : "Spectral derivation failed.");
    } finally {
      setDerivingSpectra(false);
    }
  }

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
                required={false}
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
                required={false}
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

          <section className="rounded-2xl border border-cyan-900/60 bg-slate-900 p-6">
            <div className="flex flex-wrap items-start justify-between gap-4">
              <div>
                <h2 className="text-xl font-semibold">
                  1-Step Spectral CSV Upload &amp; Auto-Derive (Optional, Stage 28)
                </h2>
                <p className="mt-1 text-sm text-slate-400">
                  Upload UV–Vis–NIR (0.28–2.5 µm) and/or MIR (4–25 µm) CSV curves to automatically
                  integrate ASTM G173-03 AM1.5G and 305 K Planck band parameters and attach the raw
                  spectra directly to Version 1 in a single save.
                </p>
              </div>
              <select
                value={spectrumElevationM}
                onChange={(e) => setSpectrumElevationM(Number(e.target.value))}
                disabled={loading || derivingSpectra}
                aria-label="Solar spectrum elevation"
                className="rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-xs text-slate-200"
              >
                <option value={0}>Sea Level AM1.5G (0 m)</option>
                <option value={3650}>Lhasa Plateau UV-Enhanced AM1.5G (3650 m)</option>
              </select>
            </div>

            <div className="mt-4 grid gap-4 md:grid-cols-2">
              {(
                [
                  ["solar_reflectance", "Solar reflectance R(λ) CSV (0.28–2.5 µm)"],
                  ["solar_transmittance", "Solar transmittance τ_sol(λ) CSV (0.28–2.5 µm)"],
                  ["mir_emissivity", "MIR emissivity ε(λ) CSV (4–25 µm)"],
                  ["mir_transmittance", "MIR transmittance τ_IR(λ) CSV (4–25 µm)"],
                ] as const
              ).map(([specType, specLabel]) => (
                <label key={specType} className="block rounded-lg border border-slate-800 bg-slate-950/70 p-3 text-xs">
                  <span className="mb-1.5 block font-medium text-slate-300">{specLabel}</span>
                  <input
                    type="file"
                    accept=".csv,text/csv"
                    disabled={loading || derivingSpectra}
                    onChange={(e) => {
                      const file = e.target.files?.[0];
                      setSpectrumFiles((prev) => ({ ...prev, [specType]: file }));
                    }}
                    className="w-full text-slate-400 file:mr-3 file:rounded file:border-0 file:bg-slate-800 file:px-2.5 file:py-1 file:text-xs file:text-cyan-300"
                  />
                </label>
              ))}
            </div>

            <div className="mt-4 flex flex-wrap items-center gap-3">
              <button
                type="button"
                onClick={() => void handleDeriveSpectra()}
                disabled={loading || derivingSpectra}
                className="rounded-lg border border-cyan-700 bg-cyan-950/50 px-4 py-2 text-sm font-medium text-cyan-200 hover:border-cyan-500 disabled:opacity-50"
              >
                {derivingSpectra
                  ? "Integrating spectra…"
                  : "Parse CSVs & Auto-Fill Version 1 Parameters"}
              </button>
              {material.initial_spectra && material.initial_spectra.length > 0 && (
                <span className="text-xs text-emerald-300">
                  {material.initial_spectra.length} spectrum curve(s) staged for Version 1 (
                  {material.initial_spectra.map((s) => s.spectrum_type).join(", ")})
                </span>
              )}
            </div>

            {spectralError && (
              <p className="mt-3 text-sm text-red-300">{spectralError}</p>
            )}

            {spectralPreview && (
              <div className="mt-3 rounded-lg border border-slate-800 bg-slate-950 p-3 text-xs text-slate-300">
                <p className="font-medium text-cyan-300">
                  Derived optical fields applied to Version 1:{" "}
                  {Object.entries(spectralPreview.derived_fields)
                    .map(([k, v]) => `${k} = ${v.toFixed(4)}`)
                    .join(" · ") || "none (check coverage warnings)"}
                </p>
                {spectralPreview.warnings.length > 0 && (
                  <ul className="mt-1.5 list-inside list-disc text-amber-300">
                    {spectralPreview.warnings.map((w) => (
                      <li key={w}>{w}</li>
                    ))}
                  </ul>
                )}
              </div>
            )}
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
  required = true,
  onChange,
}: {
  label: string;
  value: string;
  required?: boolean;
  onChange: (value: string) => void;
}) {
  return (
    <label>
      <span className="mb-2 block text-sm text-slate-300">
        {label}
      </span>

      <input
        required={required}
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
import { FormEvent, useEffect, useState } from "react";

import { getMaterials, seedMaterialPresets } from "@/lib/api-client";
import type { MaterialListItem } from "@/types/material";

export default function MaterialsPage() {
  const [materials, setMaterials] = useState<MaterialListItem[]>([]);
  const [search, setSearch] = useState("");
  const [includeArchived, setIncludeArchived] = useState(false);
  const [loading, setLoading] = useState(true);
  const [seeding, setSeeding] = useState(false);
  const [seedMessage, setSeedMessage] = useState("");
  const [error, setError] = useState("");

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

  async function reload(nextSearch: string, nextIncludeArchived: boolean) {
    setLoading(true);
    setError("");

    try {
      const response = await getMaterials(nextSearch, nextIncludeArchived);
      setMaterials(response.items);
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

  async function handleSearchSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    await reload(search, includeArchived);
  }

  async function handleSeedPresets() {
    if (seeding) return;
    setSeeding(true);
    setError("");
    setSeedMessage("");
    try {
      const outcome = await seedMaterialPresets();
      setSeedMessage(
        `Literature presets ready: ${outcome.created_count} newly added, ${outcome.existing_count} already in library.`,
      );
      await reload(search, includeArchived);
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "Failed to seed literature presets.",
      );
    } finally {
      setSeeding(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Material Database</p>
            <h1 className="mt-2 text-3xl font-bold">
              Radiative Cooling Materials
            </h1>
            <p className="mt-2 max-w-3xl text-sm text-slate-400">
              Immutable versioned optical and thermal textile records with peer-reviewed
              literature presets and spectral band derivations.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <button
              type="button"
              onClick={() => void handleSeedPresets()}
              disabled={seeding || loading}
              className="rounded-lg border border-cyan-700 px-4 py-2.5 text-sm font-semibold text-cyan-300 transition hover:bg-cyan-950 disabled:opacity-50"
            >
              {seeding ? "Seeding presets..." : "Seed Literature Presets (8)"}
            </button>
            <Link
              href="/materials/new"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
            >
              New material
            </Link>
          </div>
        </header>

        {seedMessage && (
          <div className="mt-6 rounded-lg border border-emerald-800 bg-emerald-950/40 p-3.5 text-sm text-emerald-200">
            {seedMessage}
          </div>
        )}

        <form className="mt-8 flex flex-wrap gap-3" onSubmit={handleSearchSubmit}>
          <input
            value={search}
            onChange={(event) => setSearch(event.target.value)}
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

        <section className="mt-8 overflow-x-auto rounded-2xl border border-slate-800">
          <table className="w-full min-w-[60rem] text-left">
            <thead className="bg-slate-900 text-sm text-slate-400">
              <tr>
                <th className="px-5 py-4">Material</th>
                <th className="px-4 py-4">Mode</th>
                <th className="px-4 py-4">Optics (ρ_sol / ε_IR / ε_W / τ_IR)</th>
                <th className="px-4 py-4">clo</th>
                <th className="px-4 py-4">Institution</th>
                <th className="px-4 py-4">Version</th>
                <th className="px-5 py-4">Created At</th>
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
                    <p className="mt-1 font-mono text-xs text-slate-500">
                      {material.slug}
                    </p>
                  </td>

                  <td className="px-4 py-4 font-mono text-xs text-slate-300">
                    {material.latest_mode ?? "—"}
                  </td>

                  <td className="px-4 py-4 font-mono text-xs text-cyan-300">
                    {material.solar_reflectance != null
                      ? `${material.solar_reflectance.toFixed(2)} / ${(material.infrared_emissivity ?? 0).toFixed(2)} / ${
                          material.infrared_emissivity_window != null
                            ? material.infrared_emissivity_window.toFixed(2)
                            : "gray"
                        } / ${(material.infrared_transmittance ?? 0).toFixed(2)}`
                      : "—"}
                  </td>

                  <td className="px-4 py-4 font-mono text-xs text-slate-300">
                    {material.clothing_insulation_clo != null
                      ? material.clothing_insulation_clo.toFixed(2)
                      : "—"}
                  </td>

                  <td className="px-4 py-4 text-sm text-slate-300">
                    {material.institution ?? "—"}
                  </td>

                  <td className="px-4 py-4 text-sm">
                    {material.latest_version_number
                      ? `v${material.latest_version_number}`
                      : "—"}
                  </td>

                  <td className="px-5 py-4 text-sm text-slate-400">
                    {new Date(material.created_at).toLocaleDateString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>

          {loading && (
            <div className="p-10 text-center text-slate-400">Loading…</div>
          )}

          {!loading && materials.length === 0 && (
            <div className="p-10 text-center text-slate-400">
              No materials available. Click &quot;Seed Literature Presets (8)&quot; to populate
              peer-reviewed baseline and radiative-cooling textiles.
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

import { useCallback, useEffect, useState } from "react";

import { getOpsStatus, recoverStaleCancellations } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import type {
  OpsStatus,
  StaleCancellationRecoveryResponse,
} from "@/types/ops";

const REFRESH_MS = 10000;

export default function OperationsPage() {
  const [status, setStatus] = useState<OpsStatus | null>(null);
  const [error, setError] = useState("");
  const [olderThanMinutes, setOlderThanMinutes] = useState(30);
  const [recoveryLoading, setRecoveryLoading] = useState(false);
  const [recoveryResult, setRecoveryResult] =
    useState<StaleCancellationRecoveryResponse | null>(null);
  const [recoveryError, setRecoveryError] = useState("");

  const loadStatus = useCallback(async () => {
    const response = await getOpsStatus();
    setStatus(response);
    setError("");
  }, []);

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
        if (!disposed)
          setError(
            caught instanceof Error ? caught.message : "Unable to load status.",
          );
      }
    }

    void load();
    const timer = window.setInterval(load, REFRESH_MS);

    return () => {
      disposed = true;
      window.clearInterval(timer);
    };
  }, []);

  async function handleRecover(dryRun: boolean) {
    setRecoveryLoading(true);
    setRecoveryError("");
    try {
      const result = await recoverStaleCancellations(olderThanMinutes, dryRun);
      setRecoveryResult(result);
      if (!dryRun) {
        await loadStatus();
      }
    } catch (caught) {
      setRecoveryError(
        caught instanceof Error
          ? caught.message
          : "Stale cancellation recovery failed.",
      );
    } finally {
      setRecoveryLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl px-6 py-10">
        <header className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Operations</p>
            <h1 className="mt-2 text-3xl font-bold">Pipeline Health</h1>
            <p className="mt-3 max-w-3xl text-slate-400">
              Celery workers, lease state, authentication enforcement, and
              non-destructive recovery for the global analysis pipeline.
              Refreshes every {REFRESH_MS / 1000} seconds.
            </p>
          </div>
          {status && (
            <div
              className={`rounded-full border px-3.5 py-1.5 text-xs font-medium ${
                status.auth_enabled
                  ? "border-emerald-800 bg-emerald-950/70 text-emerald-300"
                  : "border-slate-800 bg-slate-900 text-slate-400"
              }`}
            >
              API Token Enforcement:{" "}
              <span className="font-semibold text-white">
                {status.auth_enabled ? "Enabled" : "Disabled (Local Dev)"}
              </span>
            </div>
          )}
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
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
              <Card
                label="Live leases"
                value={String(status.leases.live_leases)}
                tone="cyan"
              />
              <Card
                label="Running cities"
                value={String(status.leases.running_cities)}
              />
              <Card
                label="Queued cities"
                value={String(status.leases.queued_cities)}
              />
              <Card
                label="Running batches"
                value={String(status.leases.running_batches)}
              />
              <Card
                label="Cancelling batches"
                value={String(status.leases.cancelling_batches)}
                tone={status.leases.cancelling_batches > 0 ? "amber" : "slate"}
              />
            </section>

            <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <h2 className="text-xl font-semibold">
                    Stale Cancellation Recovery
                  </h2>
                  <p className="mt-1 text-xs text-slate-400">
                    Transition orphaned{" "}
                    <span className="font-mono text-amber-300">cancelling</span>{" "}
                    batches and simulation jobs (with no active worker lease) to
                    terminal{" "}
                    <span className="font-mono text-slate-200">cancelled</span>{" "}
                    /{" "}
                    <span className="font-mono text-slate-200">
                      partial_completed
                    </span>{" "}
                    without deleting any historical database rows.
                  </p>
                </div>

                <div className="flex flex-wrap items-center gap-2.5">
                  <label className="flex items-center gap-2 text-xs text-slate-300">
                    <span>Older than (min):</span>
                    <input
                      type="number"
                      min={1}
                      max={43200}
                      value={olderThanMinutes}
                      onChange={(event) =>
                        setOlderThanMinutes(
                          Math.max(1, Number(event.target.value) || 30),
                        )
                      }
                      className="w-20 rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1.5 font-mono text-xs text-white"
                    />
                  </label>
                  <button
                    type="button"
                    disabled={recoveryLoading}
                    onClick={() => void handleRecover(true)}
                    className="rounded-lg border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-medium text-slate-200 hover:bg-slate-700 disabled:opacity-50"
                  >
                    Dry-Run Preview
                  </button>
                  <button
                    type="button"
                    disabled={recoveryLoading}
                    onClick={() => void handleRecover(false)}
                    className="rounded-lg bg-amber-600 px-3.5 py-1.5 text-xs font-semibold text-white hover:bg-amber-500 disabled:opacity-50"
                  >
                    Recover Stale Cancelling Jobs
                  </button>
                </div>
              </div>

              {recoveryError && (
                <div className="mt-4 rounded-lg border border-red-900 bg-red-950/80 p-3 text-xs text-red-300">
                  {recoveryError}
                </div>
              )}

              {recoveryResult && (
                <div className="mt-4 rounded-xl border border-slate-800 bg-slate-950/80 p-4 text-xs">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="font-semibold text-cyan-300">
                      {recoveryResult.dry_run
                        ? "Dry-Run Preview Result"
                        : "Recovery Executed"}
                    </span>
                    <span className="text-slate-400">
                      Batches: {recoveryResult.recovered_batch_ids.length} ·
                      Jobs: {recoveryResult.recovered_job_ids.length} ·
                      Transitioned cities:{" "}
                      {recoveryResult.transitioned_city_count}
                    </span>
                  </div>
                  {recoveryResult.items.length === 0 ? (
                    <p className="mt-2 text-slate-400">
                      No stale cancelling batches or simulation jobs older than{" "}
                      {recoveryResult.older_than_minutes} minutes were found.
                    </p>
                  ) : (
                    <ul className="mt-2 space-y-1 font-mono text-slate-300">
                      {recoveryResult.items.map((item) => (
                        <li key={`${item.kind}-${item.id}`}>
                          [{item.kind}] {item.id}: {item.previous_status} →{" "}
                          {item.target_status} ({item.age_minutes} min old,{" "}
                          {item.transitioned_city_count} cities)
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
              )}
            </section>

            <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <h2 className="text-xl font-semibold">Recovery Bounds</h2>
              <dl className="mt-4 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
                <Pair
                  label="Lease TTL"
                  value={`${status.lease_ttl_seconds} s`}
                />
                <Pair
                  label="Heartbeat interval"
                  value={`${status.heartbeat_interval_seconds} s`}
                />
                <Pair
                  label="Reaper interval"
                  value={`${status.reaper_interval_seconds} s`}
                />
                <Pair
                  label="Worst-case recovery after kill -9"
                  value={`${status.worst_case_recovery_seconds} s`}
                />
              </dl>
              <p className="mt-4 text-xs text-slate-500">
                A city whose worker dies is re-queued no later than lease TTL +
                reaper interval after its last heartbeat, and resumes from its
                last durable monthly checkpoint.
              </p>
            </section>

            <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="flex items-baseline justify-between">
                <h2 className="text-xl font-semibold">Workers</h2>
                <span className="text-xs text-slate-500">
                  checked {formatRelativeTime(status.checked_at)}
                </span>
              </div>

              {status.workers.length === 0 ? (
                <p className="mt-4 text-sm text-red-300">
                  No worker answered the ping. Jobs will stay queued; expired
                  leases will not be reaped until a worker consuming the{" "}
                  <span className="font-mono">default</span> queue is up.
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
                      <tr
                        key={worker.name}
                        className="border-b border-slate-800"
                      >
                        <td className="px-3 py-2 font-mono text-slate-200">
                          {worker.name}
                        </td>
                        <td className="px-3 py-2">
                          {worker.active_task_count}
                        </td>
                        <td className="px-3 py-2">
                          {worker.reserved_task_count}
                        </td>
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
import { SaveCandidateButton } from "@/components/materials/save-candidate-button";
import { ConvergenceChart } from "@/components/optimization/convergence-chart";
import { RequirementMapChart } from "@/components/optimization/requirement-map-chart";
import { SurrogateSearchPanel } from "@/components/optimization/surrogate-search-panel";
import {
  cancelOptimization,
  getOptimization,
  getOptimizationExportUrl,
} from "@/lib/api-client";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import { SEARCH_MODE_LABELS, searchModeOf } from "@/lib/surrogate-assist";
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
  EvaluationMetrics,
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
  const search = result?.search ?? null;
  const assisted = searchModeOf(job.request) === "surrogate_assisted";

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
                {job.city_ids && job.city_ids.length > 1
                  ? `${job.city_ids.join(" + ")} (${job.city_aggregation ?? "mean"})`
                  : job.city_id}{" "}
                · months {job.request.months.join(", ")} ·{" "}
                {job.request.variables.length} variable(s) · objective:{" "}
                {job.request.objective.sense} {OBJECTIVE_LABELS[objective]}
                {" "}· search: {SEARCH_MODE_LABELS[searchModeOf(job.request)]}
                {job.request.assumption_variants && job.request.assumption_variants.length > 1 && (
                  <>
                    {" "}· {job.request.assumption_variants.length} assumption variants (
                    {job.request.assumption_aggregation ?? "worst_case"})
                  </>
                )}
              </p>
            </div>
            <div className="flex flex-wrap items-center gap-3">
              <LeaseBadge
                leaseState={job.lease_state}
                leaseOwner={job.lease_owner}
                lastHeartbeatAt={job.last_heartbeat_at}
                leaseExpiresAt={job.lease_expires_at}
              />
              {result && (
                <>
                  <Link
                    href={`/simulations/weather?optimization=${job.id}`}
                    className="rounded-lg bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
                  >
                    Simulate best candidate
                  </Link>
                  <Link
                    href={`/global-analysis?optimization=${encodeURIComponent(job.id)}`}
                    className="rounded-lg border border-cyan-700 px-4 py-2 text-sm text-cyan-300 hover:bg-cyan-950"
                  >
                    Global Climate Batch →
                  </Link>
                  <SaveCandidateButton
                    baseMaterial={job.request.base_material}
                    parameters={result.best.parameters}
                    defaultName={`${job.name} (best)`}
                    sourceReference={`optimization job ${job.id}`}
                  />
                </>
              )}
              {terminal && !job.robustness_study_id && (
                <Link
                  href={`/robustness/new?from=${job.id}`}
                  className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:bg-slate-800"
                >
                  Robustness study
                </Link>
              )}
              {job.robustness_study_id && (
                <Link
                  href={`/robustness/${job.robustness_study_id}`}
                  className="rounded-lg border border-violet-800 px-4 py-2 text-violet-300"
                >
                  Variant {job.variant_key} of a study
                </Link>
              )}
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
          {assisted && !terminal && (
            <p className="mt-2 text-xs text-slate-500">
              Surrogate rounds are shown as generations until the final round/polish split is available.
            </p>
          )}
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
          <ConvergenceChart
            history={job.history}
            metric={objective}
            surrogateRounds={search?.rounds.length ?? 0}
            restLabel={search?.strategy === "physics_fallback" ? "physics DE (fallback)" : "physics polish"}
          />
        )}
        {result && (
          <CandidateTable result={result} request={job.request} />
        )}
        {result?.best.per_city_metrics &&
          Object.keys(result.best.per_city_metrics).length > 1 && (
            <PerCityMetricsTable
              perCity={result.best.per_city_metrics}
              request={job.request}
            />
          )}
        {(result?.variant_breakdown ?? result?.best.per_variant_metrics) &&
          Object.keys(
            (result?.variant_breakdown ?? result?.best.per_variant_metrics)!,
          ).length > 1 && (
            <PerVariantMetricsTable
              perVariant={
                (result?.variant_breakdown ?? result?.best.per_variant_metrics)!
              }
              request={job.request}
            />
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
        {result?.search && (
          <SurrogateSearchPanel report={result.search} />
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

function PerCityMetricsTable({
  perCity,
  request,
}: {
  perCity: Record<string, EvaluationMetrics>;
  request: OptimizationCreate;
}) {
  const cityIds = Object.keys(perCity);
  const metricNames = Object.keys(METRIC_LABELS) as MetricName[];
  const highlighted = new Set<string>([
    request.objective.metric,
    ...request.constraints.map((c) => c.metric),
  ]);

  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <h2 className="text-xl font-semibold">
          Best Candidate — Per-City Climate Breakdown
        </h2>
        <span className="text-xs text-slate-400">
          Aggregation mode: {request.city_aggregation ?? "mean"} across {cityIds.length} cities
        </span>
      </div>
      <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Metric</th>
            {cityIds.map((cid) => (
              <th key={cid} className="px-3 py-2 font-mono">
                {cid}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {metricNames.map((name) => (
            <tr
              key={name}
              className={`border-b border-slate-800 ${
                highlighted.has(name) ? "bg-cyan-950/30" : ""
              }`}
            >
              <td className="px-3 py-2 text-slate-300">{METRIC_LABELS[name]}</td>
              {cityIds.map((cid) => (
                <td key={cid} className="px-3 py-2 font-mono">
                  {formatNumber(perCity[cid]?.[name], 3)}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function PerVariantMetricsTable({
  perVariant,
  request,
}: {
  perVariant: Record<string, EvaluationMetrics>;
  request: OptimizationCreate;
}) {
  const variantKeys = Object.keys(perVariant);
  const labelByKey = new Map(
    (request.assumption_variants ?? []).map((v) => [v.key, v.label]),
  );
  const metricNames = Object.keys(METRIC_LABELS) as MetricName[];
  const highlighted = new Set<string>([
    request.objective.metric,
    ...request.constraints.map((c) => c.metric),
  ]);

  return (
    <section className="overflow-x-auto rounded-2xl border border-violet-900/60 bg-slate-900 p-6">
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <h2 className="text-xl font-semibold">
          Best Candidate — Per-Assumption Variant Breakdown (Stage 33)
        </h2>
        <span className="text-xs text-violet-300">
          Assumption aggregation: {request.assumption_aggregation ?? "worst_case"} across{" "}
          {variantKeys.length} variants
        </span>
      </div>
      <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Metric</th>
            {variantKeys.map((vkey) => (
              <th key={vkey} className="px-3 py-2">
                <span className="block font-medium text-slate-200">
                  {labelByKey.get(vkey) ?? vkey}
                </span>
                <span className="font-mono text-xs text-slate-500">{vkey}</span>
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {metricNames.map((name) => (
            <tr
              key={name}
              className={`border-b border-slate-800 ${
                highlighted.has(name) ? "bg-violet-950/30" : ""
              }`}
            >
              <td className="px-3 py-2 text-slate-300">{METRIC_LABELS[name]}</td>
              {variantKeys.map((vkey) => (
                <td key={vkey} className="px-3 py-2 font-mono">
                  {formatNumber(perVariant[vkey]?.[name], 3)}
                </td>
              ))}
            </tr>
          ))}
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
      {report.warnings.length > 0 && (
        <ul className="mt-3 list-inside list-disc space-y-1 text-amber-200">
          {report.warnings.map((w) => <li key={w}>{w}</li>)}
        </ul>
      )}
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

import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { EnvironmentAssumptionsFields } from "@/components/simulation/environment-assumptions-fields";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import { SearchModeFields } from "@/components/optimization/search-mode-fields";
import {
  createOptimization,
  estimateOptimization,
  getCities,
  getRobustnessStudy,
  getSurrogateModelContext,
  getVariantPresets,
  listCompatibleSurrogateModels,
  listSurrogateModels,
} from "@/lib/api-client";
import {
  FOUR_TYPICAL_CLIMATE_CITIES,
  HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
  applyOptimizationCanonicalCase,
} from "@/lib/canonical-cases";
import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  withElevationPressure,
} from "@/lib/environment-assumptions";
import { DEFAULT_SURROGATE_ASSIST } from "@/lib/optimization-assist";
import {
  CITY_AGGREGATION_LABELS,
  DEFAULT_DEMAND_DIRECTION,
  EMISSIVITY_BAND_VARIABLES,
  METRIC_OPTIONS,
  METRIC_SCALES,
  OBJECTIVE_OPTIONS,
  VARIABLE_LABELS,
} from "@/lib/optimization-labels";
import { isUsableModel } from "@/lib/screening";
import {
  assistOf,
  estimateRatio,
  searchModeOf,
  validateAssist,
  withSearchMode,
} from "@/lib/surrogate-assist";
import {
  buildCompatibilityProbeRequest,
  findCompatibleModelForVariant,
  formatSurrogateModelOptionLabel,
  pickPreferredSurrogateModel,
} from "@/lib/surrogate-context";
import { isValidCrossYearMonths } from "@/lib/simulation-comparison";
import {
  MAX_OPTIMIZATION_VARIABLES,
  type AssumptionVariant,
  type CityAggregationMode,
  DecisionVariable,
  DecisionVariableName,
  DemandDirection,
  InitializationStrategy,
  MetricConstraint,
  MetricName,
  ObjectiveName,
  OptimizationCreate,
  OptimizationEstimate,
  SearchMode,
  Sense,
} from "@/types/optimization";
import type { City } from "@/types/simulation";
import type { ModelCompatibility, SurrogateModel } from "@/types/surrogate";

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
const MAX_VARIABLES = MAX_OPTIMIZATION_VARIABLES;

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
  search_mode: "physics",
  surrogate_assist: { ...DEFAULT_SURROGATE_ASSIST },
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
  return (
    <Suspense
      fallback={
        <main className="min-h-screen bg-slate-950 p-10 text-slate-400">
          Loading optimization form...
        </main>
      }
    >
      <NewOptimizationContent />
    </Suspense>
  );
}

function NewOptimizationContent() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const canonicalCase = searchParams.get("case");
  const fromRobustnessId = searchParams.get("from_robustness");
  const robustMinmaxFlag = searchParams.get("robust_minmax");
  const initialCase = canonicalCase
    ? applyOptimizationCanonicalCase(initialRequest, canonicalCase)
    : null;
  const [request, setRequest] = useState<OptimizationCreate>(
    () => initialCase?.request ?? initialRequest,
  );
  const [handoffBanner, setHandoffBanner] = useState("");
  const prefillBanner = handoffBanner || (initialCase?.banner ?? "");
  const [cities, setCities] = useState<City[]>([]);
  const [variantPresets, setVariantPresets] = useState<AssumptionVariant[]>([]);
  const [defaultVariantKeys, setDefaultVariantKeys] = useState<string[]>([
    "reference",
    "shaded",
    "windy",
  ]);
  const [estimate, setEstimate] = useState<{
    key: string;
    data: OptimizationEstimate | null;
    error: string;
  } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [surrogates, setSurrogates] = useState<SurrogateModel[]>([]);
  const [compatibilities, setCompatibilities] = useState<ModelCompatibility[]>([]);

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
    getVariantPresets()
      .then((catalog) => {
        if (disposed) return;
        setVariantPresets(catalog.presets);
        if (catalog.default_keys.length >= 2) {
          setDefaultVariantKeys(catalog.default_keys.slice(0, 6));
        }
      })
      .catch(() => {
        // Optional preset catalog
      });
    return () => {
      disposed = true;
    };
  }, []);

  useEffect(() => {
    if (!fromRobustnessId) return;
    let disposed = false;
    getRobustnessStudy(fromRobustnessId)
      .then((study) => {
        if (disposed) return;
        const variants = study.request.variants.slice(0, 6);
        const enableRobust = robustMinmaxFlag === "1" && variants.length >= 2;
        setRequest({
          ...initialRequest,
          ...study.request.base,
          name: `${study.name} (min-max robust)`.slice(0, 200),
          search_mode: "physics",
          initialization: "latinhypercube",
          assumption_variants: enableRobust ? variants : undefined,
          assumption_aggregation: enableRobust ? "worst_case" : undefined,
        });
        setHandoffBanner(
          `Closed-loop handoff from Robustness Study "${study.name}" (${variants.length} assumption variants, worst-case min-max objective).`,
        );
      })
      .catch((caught: unknown) => {
        if (!disposed) {
          setError(
            caught instanceof Error ? caught.message : "Unable to prefill from robustness study",
          );
        }
      });
    return () => {
      disposed = true;
    };
  }, [fromRobustnessId, robustMinmaxFlag]);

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

  const compatProbeKey = JSON.stringify(buildCompatibilityProbeRequest(request));

  useEffect(() => {
    let disposed = false;
    const timer = window.setTimeout(() => {
      listCompatibleSurrogateModels(buildCompatibilityProbeRequest(request))
        .then((items) => {
          if (disposed) return;
          setCompatibilities(items);
          setRequest((current) => {
            if (current.assumption_variants && current.assumption_variants.length >= 2) {
              if (current.initialization !== "surrogate") return current;
              const existingMap = { ...(current.variant_surrogate_model_ids ?? {}) };
              let changed = false;
              for (const v of current.assumption_variants) {
                const curId = existingMap[v.key];
                const curOk = items.some(
                  (c) => c.model_id === curId && (c.variant_issues?.[v.key]?.length ?? 1) === 0,
                );
                if (!curId || !curOk) {
                  const match = findCompatibleModelForVariant(items, v.key);
                  if (match && match.model_id !== curId) {
                    existingMap[v.key] = match.model_id;
                    changed = true;
                  }
                }
              }
              return changed
                ? { ...current, variant_surrogate_model_ids: existingMap }
                : current;
            }
            const usesSurrogate =
              current.initialization === "surrogate" ||
              searchModeOf(current) === "surrogate_assisted";
            if (!usesSurrogate) return current;
            const curOk = items.some(
              (c) => c.model_id === current.surrogate_model_id && c.compatible,
            );
            if (curOk) return current;
            const best =
              items.find((c) => c.compatible && c.canonical_context) ??
              items.find((c) => c.compatible);
            if (best && best.model_id !== current.surrogate_model_id) {
              return { ...current, surrogate_model_id: best.model_id };
            }
            return current;
          });
        })
        .catch(() => {
          if (!disposed) setCompatibilities([]);
        });
    }, 500);
    return () => {
      disposed = true;
      window.clearTimeout(timer);
    };
  }, [compatProbeKey]); // eslint-disable-line react-hooks/exhaustive-deps

  const currentEstimate = estimate?.key === requestKey ? estimate : null;
  const robustVariants = request.assumption_variants ?? null;
  const robustEnabled = Boolean(robustVariants && robustVariants.length >= 2);
  const assisted = searchModeOf(request) === "surrogate_assisted";
  const assistProblem = assisted ? validateAssist(assistOf(request)) : null;
  const activeCityIds =
    request.city_ids && request.city_ids.length > 0
      ? request.city_ids
      : [request.city_id];
  const highAltitudeCities = cities.filter(
    (c) =>
      activeCityIds.includes(c.id) &&
      c.elevation_m >= HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
  );
  const elevationPressureEnabled = Boolean(
    request.environment_assumptions?.account_for_elevation_pressure,
  );

  function setSelectedCities(nextIds: string[]) {
    const deduped = Array.from(new Set(nextIds)).slice(0, 8);
    if (deduped.length === 0) return;
    setRequest((current) => {
      const next: OptimizationCreate = {
        ...current,
        city_id: deduped[0],
      };
      if (deduped.length === 1) {
        delete next.city_ids;
        delete next.city_aggregation;
      } else {
        next.city_ids = deduped;
        next.city_aggregation = current.city_aggregation ?? "mean";
      }
      return next;
    });
  }

  function toggleMultiCity(cityId: string) {
    if (activeCityIds.includes(cityId)) {
      if (activeCityIds.length <= 1) return;
      setSelectedCities(activeCityIds.filter((id) => id !== cityId));
    } else {
      setSelectedCities([...activeCityIds, cityId]);
    }
  }

  function update<K extends keyof OptimizationCreate>(
    key: K,
    value: OptimizationCreate[K],
  ) {
    setRequest((current) => ({ ...current, [key]: value }));
  }

  function setInitialization(initialization: InitializationStrategy) {
    setRequest((current) => {
      if (current.assumption_variants && current.assumption_variants.length >= 2) {
        if (initialization === "latinhypercube") {
          const next = { ...current, initialization: "latinhypercube" as const };
          delete next.variant_surrogate_model_ids;
          return next;
        }
        const fallbackId = pickPreferredSurrogateModel(surrogates) ?? "";
        const mapping: Record<string, string> = {};
        for (const v of current.assumption_variants) {
          mapping[v.key] =
            current.variant_surrogate_model_ids?.[v.key] ??
            findCompatibleModelForVariant(compatibilities, v.key)?.model_id ??
            fallbackId;
        }
        return {
          ...current,
          search_mode: "physics",
          initialization: "surrogate",
          surrogate_model_id: null,
          variant_surrogate_model_ids: mapping,
        };
      }
      if (initialization === "surrogate" && searchModeOf(current) === "surrogate_assisted") {
        return current;
      }
      const preferred =
        compatibilities.find((c) => c.compatible && c.canonical_context)?.model_id ??
        compatibilities.find((c) => c.compatible)?.model_id ??
        pickPreferredSurrogateModel(surrogates);
      return {
        ...current,
        initialization,
        surrogate_model_id:
          initialization === "surrogate"
            ? current.surrogate_model_id ?? preferred
            : current.surrogate_model_id,
      };
    });
  }

  function setVariantModelId(variantKey: string, modelId: string) {
    setRequest((current) => ({
      ...current,
      variant_surrogate_model_ids: {
        ...(current.variant_surrogate_model_ids ?? {}),
        [variantKey]: modelId,
      },
    }));
  }

  function setSearchMode(searchMode: SearchMode) {
    setRequest((current) => {
      if (current.assumption_variants && current.assumption_variants.length >= 2) {
        return { ...current, search_mode: "physics" };
      }
      return withSearchMode(
        current,
        searchMode,
        compatibilities.find((c) => c.compatible)?.model_id ??
          pickPreferredSurrogateModel(surrogates),
      );
    });
  }

  function toggleRobustMode(enabled: boolean) {
    setRequest((current) => {
      if (!enabled) {
        const next = { ...current };
        delete next.assumption_variants;
        delete next.assumption_aggregation;
        delete next.variant_surrogate_model_ids;
        return next;
      }
      const chosen = variantPresets.filter((p) => defaultVariantKeys.includes(p.key)).slice(0, 6);
      const fallback: AssumptionVariant[] =
        chosen.length >= 2
          ? chosen
          : [
              {
                key: "reference",
                label: "Reference assumptions",
                environment_overrides: {},
                person_overrides: {},
              },
              {
                key: "shaded",
                label: "Shaded pedestrian (SVF 0.5)",
                environment_overrides: { sky_view_factor: 0.5 },
                person_overrides: {},
              },
            ];
      const next: OptimizationCreate = {
        ...current,
        search_mode: "physics",
        initialization: "latinhypercube",
        assumption_variants: fallback,
        assumption_aggregation: current.assumption_aggregation ?? "worst_case",
      };
      delete next.variant_surrogate_model_ids;
      return next;
    });
  }

  function toggleVariantPreset(preset: AssumptionVariant) {
    setRequest((current) => {
      const existing = current.assumption_variants ?? [];
      const has = existing.some((v) => v.key === preset.key);
      if (has) {
        if (existing.length <= 2) return current;
        const remaining = existing.filter((v) => v.key !== preset.key);
        const nextMap = current.variant_surrogate_model_ids
          ? Object.fromEntries(
              remaining.map((v) => [
                v.key,
                current.variant_surrogate_model_ids?.[v.key] ??
                  findCompatibleModelForVariant(compatibilities, v.key)?.model_id ??
                  pickPreferredSurrogateModel(surrogates) ??
                  "",
              ]),
            )
          : undefined;
        return {
          ...current,
          assumption_variants: remaining,
          ...(nextMap ? { variant_surrogate_model_ids: nextMap } : {}),
        };
      }
      if (existing.length >= 6) return current;
      const updated = [...existing, preset];
      const nextMap =
        current.initialization === "surrogate"
          ? Object.fromEntries(
              updated.map((v) => [
                v.key,
                current.variant_surrogate_model_ids?.[v.key] ??
                  findCompatibleModelForVariant(compatibilities, v.key)?.model_id ??
                  pickPreferredSurrogateModel(surrogates) ??
                  "",
              ]),
            )
          : undefined;
      return {
        ...current,
        search_mode: "physics",
        assumption_variants: updated,
        assumption_aggregation: current.assumption_aggregation ?? "worst_case",
        ...(nextMap ? { variant_surrogate_model_ids: nextMap } : {}),
      };
    });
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
    if (months.length > 0) {
      setRequest((current) => ({
        ...current,
        months,
        cross_year: current.cross_year && isValidCrossYearMonths(months) ? true : false,
      }));
    }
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

        {prefillBanner && (
          <div className="rounded-xl border border-cyan-800 bg-cyan-950/40 p-4 text-sm text-cyan-200">
            {prefillBanner}
          </div>
        )}

        {error && (
          <div
            role="alert"
            className="rounded-xl border border-red-900 bg-red-950 p-4 text-red-300"
          >
            {error}
          </div>
        )}

        <Section title="Scenario">
          {highAltitudeCities.length > 0 && !elevationPressureEnabled && (
            <div className="mb-5 flex flex-wrap items-center justify-between gap-3 rounded-xl border border-amber-800 bg-amber-950/40 p-3.5 text-xs text-amber-200">
              <span>
                Selected target site(s) include high-altitude plateau location(s) (
                {highAltitudeCities
                  .map((c) => `${c.name} ${c.elevation_m} m`)
                  .join(", ")}
                ), while ISA barometric pressure correction is currently disabled.
              </span>
              <button
                type="button"
                onClick={() =>
                  update(
                    "environment_assumptions",
                    withElevationPressure(
                      request.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS,
                      true,
                    ),
                  )
                }
                className="rounded-lg bg-amber-400 px-3 py-1.5 font-semibold text-slate-950 hover:bg-amber-300"
              >
                Enable ISA Elevation Pressure
              </button>
            </div>
          )}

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
              label="Primary city"
              value={request.city_id}
              options={
                cities.length
                  ? cities.map((c) => ({
                      value: c.id,
                      label: `${c.name} – ${c.climate_type}`,
                    }))
                  : [{ value: request.city_id, label: request.city_id }]
              }
              onChange={(v) => {
                if (activeCityIds.length <= 1) {
                  setSelectedCities([v]);
                } else {
                  setSelectedCities([v, ...activeCityIds.filter((id) => id !== v)]);
                }
              }}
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
          <div className="mt-5 rounded-xl border border-slate-800 bg-slate-950/50 p-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <p className="text-sm text-slate-300">
                Multi-city joint inverse design ({activeCityIds.length} city/cities selected, max 8; Stage 28)
              </p>
              <div className="flex flex-wrap gap-2 text-xs">
                <button
                  type="button"
                  onClick={() => setSelectedCities([...FOUR_TYPICAL_CLIMATE_CITIES])}
                  className="rounded-lg border border-cyan-800 px-3 py-1 text-cyan-300 hover:bg-cyan-950"
                >
                  4 Typical Climates (Joint Trade-Off)
                </button>
                {activeCityIds.length > 1 && (
                  <button
                    type="button"
                    onClick={() => setSelectedCities([request.city_id])}
                    className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-slate-500"
                  >
                    Single City ({request.city_id})
                  </button>
                )}
              </div>
            </div>
            {cities.length > 0 && (
              <div className="mt-3 flex flex-wrap gap-1.5">
                {cities.map((c) => {
                  const selected = activeCityIds.includes(c.id);
                  return (
                    <button
                      key={c.id}
                      type="button"
                      aria-pressed={selected}
                      onClick={() => toggleMultiCity(c.id)}
                      className={`rounded-lg border px-2.5 py-1 text-xs ${
                        selected
                          ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                          : "border-slate-800 bg-slate-900 text-slate-400 hover:border-slate-600"
                      }`}
                    >
                      {c.name}
                    </button>
                  );
                })}
              </div>
            )}
            {activeCityIds.length > 1 && (
              <div className="mt-4 max-w-md">
                <SelectField<CityAggregationMode>
                  label="Multi-city aggregation rule"
                  value={request.city_aggregation ?? "mean"}
                  options={(Object.keys(CITY_AGGREGATION_LABELS) as CityAggregationMode[]).map(
                    (mode) => ({ value: mode, label: CITY_AGGREGATION_LABELS[mode] }),
                  )}
                  hint="Equal-weight mean averages city scores equally; worst-case guarantees every selected city satisfies constraints and optimizes the hardest climate (compatible with both physics DE and surrogate-assisted search, Stage 31)."
                  onChange={(mode) =>
                    setRequest((current) => ({ ...current, city_aggregation: mode }))
                  }
                />
              </div>
            )}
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
          {isValidCrossYearMonths(request.months) && request.year < 2100 && (
            <label className="mt-4 flex items-center gap-3 text-sm text-slate-300">
              <input
                type="checkbox"
                checked={Boolean(request.cross_year)}
                onChange={(e) => update("cross_year", e.target.checked)}
                className="h-4 w-4 accent-cyan-400"
              />
              <span>
                Contiguous cross-year Austral season ({request.year} late-year months →{" "}
                {request.year + 1} early-year months; Stage 30)
              </span>
            </label>
          )}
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

        <Section title="Robust across assumptions (Stage 33)">
          <div className="space-y-4">
            <label className="flex cursor-pointer items-start gap-3 text-sm text-slate-200">
              <input
                type="checkbox"
                checked={robustEnabled}
                onChange={(e) => toggleRobustMode(e.target.checked)}
                className="mt-1 h-4 w-4 accent-cyan-400"
              />
              <span>
                <span className="font-medium">
                  Enable joint min-max / mean robust inverse design across environmental &amp; activity variants (2–6 variants)
                </span>
                <span className="mt-1 block text-xs text-slate-400">
                  Evaluates every candidate garment across multiple assumption variants inside a single differential-evolution run (forces direct physics search; supports either Latin hypercube or per-variant surrogate warm-start initialization).
                </span>
              </span>
            </label>

            {robustEnabled && robustVariants && (
              <div className="space-y-4 rounded-xl border border-violet-900/60 bg-violet-950/20 p-4">
                <div className="max-w-md">
                  <SelectField<CityAggregationMode>
                    label="Assumption aggregation rule"
                    value={request.assumption_aggregation ?? "worst_case"}
                    options={[
                      {
                        value: "worst_case",
                        label: "Worst-case across variants (Min-Max robust)",
                      },
                      {
                        value: "mean",
                        label: "Equal-weight mean across variants",
                      },
                    ]}
                    onChange={(mode) => update("assumption_aggregation", mode)}
                  />
                </div>
                <div>
                  <p className="mb-2 text-xs text-slate-300">
                    Selected variants ({robustVariants.length} / 6, minimum 2):
                  </p>
                  <div className="flex flex-wrap gap-2">
                    {(variantPresets.length > 0 ? variantPresets : robustVariants).map((preset) => {
                      const selected = robustVariants.some((v) => v.key === preset.key);
                      return (
                        <button
                          key={preset.key}
                          type="button"
                          onClick={() => toggleVariantPreset(preset)}
                          className={`rounded-lg border px-3 py-1.5 text-xs ${
                            selected
                              ? "border-violet-400 bg-violet-950 text-violet-200"
                              : "border-slate-700 bg-slate-950 text-slate-400 hover:border-slate-500"
                          }`}
                        >
                          {preset.label} ({preset.key})
                        </button>
                      );
                    })}
                  </div>
                </div>
              </div>
            )}
          </div>
        </Section>

        <Section title="Search strategy">
          {robustEnabled && (
            <p className="mb-3 rounded-lg border border-violet-900 bg-violet-950/30 px-3 py-2 text-xs text-violet-200">
              Joint assumption-robust search is active: direct physics DE evaluation is enforced across all variants, while per-variant surrogate population warm-start can be configured under Initialization below (Stage 35).
            </p>
          )}
          <SearchModeFields
            request={request}
            surrogates={surrogates}
            disabled={submitting || robustEnabled}
            onModeChange={setSearchMode}
            onModelChange={(id) => update("surrogate_model_id", id)}
            onAssistChange={(spec) => update("surrogate_assist", spec)}
            onAdoptContext={() => void adoptModelContext()}
          />
        </Section>

        <Section title="Initialization">
          <p className="mb-4 max-w-4xl text-sm text-slate-400">
            Surrogate-assisted search keeps a Latin hypercube start. Physics warm start remains available only for physics search.
          </p>
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <SelectField<InitializationStrategy>
              label="Initial population"
              value={request.initialization}
              disabled={assisted}
              hint={assisted ? "Locked to Latin hypercube for assisted search." : undefined}
              options={[
                { value: "latinhypercube", label: "Latin hypercube" },
                ...(request.search_mode === "physics"
                  ? [{
                      value: "surrogate" as InitializationStrategy,
                      label: "Surrogate-proposed + Latin hypercube",
                    }]
                  : []),
              ]}
              onChange={setInitialization}
            />
            {request.initialization === "surrogate" && (
              <>
                {!robustEnabled && (
                  <SelectField
                    label="Surrogate model"
                    value={request.surrogate_model_id ?? ""}
                    options={
                      surrogates.length
                        ? surrogates.map((m) => {
                            const compat = compatibilities.find((c) => c.model_id === m.id);
                            const tag =
                              compat === undefined
                                ? ""
                                : compat.compatible
                                  ? "✓ "
                                  : "✗ ";
                            return {
                              value: m.id,
                              label: `${tag}${formatSurrogateModelOptionLabel(m)}`,
                            };
                          })
                        : [{ value: "", label: "No accepted model" }]
                    }
                    onChange={(id) =>
                      update("surrogate_model_id", id || null)
                    }
                  />
                )}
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
          {request.initialization === "surrogate" && robustEnabled && robustVariants && (
            <div className="mt-4 space-y-3 rounded-xl border border-violet-900/60 bg-violet-950/20 p-4">
              <p className="text-xs font-semibold text-violet-200">
                Per-variant surrogate warm-start models (each variant requires a context-matching surrogate):
              </p>
              <div className="grid gap-4 md:grid-cols-2">
                {robustVariants.map((variant) => {
                  const chosenId = request.variant_surrogate_model_ids?.[variant.key] ?? "";
                  const chosenCompat = compatibilities.find((c) => c.model_id === chosenId);
                  const vIssues = chosenCompat?.variant_issues?.[variant.key] ?? [];
                  return (
                    <div key={variant.key} className="space-y-1.5">
                      <SelectField
                        label={`${variant.label} (${variant.key})`}
                        value={chosenId}
                        options={
                          surrogates.length
                            ? surrogates.map((m) => {
                                const c = compatibilities.find((item) => item.model_id === m.id);
                                const ok = c?.variant_issues?.[variant.key]?.length === 0;
                                const prefix = c === undefined ? "" : ok ? "✓ " : "✗ ";
                                return {
                                  value: m.id,
                                  label: `${prefix}${formatSurrogateModelOptionLabel(m)}`,
                                };
                              })
                            : [{ value: "", label: "No accepted model" }]
                        }
                        onChange={(id) => setVariantModelId(variant.key, id)}
                      />
                      {chosenCompat && vIssues.length > 0 && (
                        <p className="text-xs text-amber-300">
                          Mismatch: {vIssues.join("; ")}
                        </p>
                      )}
                      {chosenCompat && vIssues.length === 0 && (
                        <p className="text-xs text-emerald-300">
                          Context compatible with variant &quot;{variant.key}&quot;.
                        </p>
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
          )}
          {!robustEnabled &&
            (request.initialization === "surrogate" || request.search_mode === "surrogate_assisted") &&
            request.surrogate_model_id && (() => {
              const chosenCompat = compatibilities.find(
                (c) => c.model_id === request.surrogate_model_id,
              );
              return (
                <div className="mt-4 space-y-2">
                  {chosenCompat && !chosenCompat.compatible && (
                    <p className="rounded-lg border border-amber-800 bg-amber-950/40 px-3 py-2 text-xs text-amber-200">
                      Context mismatch ({chosenCompat.name}): {chosenCompat.issues.join("; ")}
                    </p>
                  )}
                  {chosenCompat && chosenCompat.compatible && (
                    <p className="text-xs text-emerald-300">
                      Selected model &quot;{chosenCompat.name}&quot; matches the current optimization context.
                    </p>
                  )}
                  <button
                    type="button"
                    onClick={() => void adoptModelContext()}
                    className="rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300"
                  >
                    Adopt model context (person, garments, window, environment,
                    ranges)
                  </button>
                </div>
              );
            })()}
        </Section>

        <Section title="Person">
          <PersonInputFields
            person={request.person}
            durationMinutes={request.duration_minutes}
            onChange={(person) => update("person", person)}
            onDurationChange={(duration_minutes) => update("duration_minutes", duration_minutes)}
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
              {currentEstimate.data.physics_de_evaluation_budget != null && (
                <Stat
                  label="Physics DE budget"
                  value={currentEstimate.data.physics_de_evaluation_budget}
                />
              )}
              {assisted && (() => {
                const ratio = estimateRatio(currentEstimate.data);
                return (
                  <>
                    <Stat
                      label="Assisted / physics DE"
                      value={ratio === null ? "—" : `${(ratio * 100).toFixed(0)} %`}
                    />
                    <Stat
                      label="Surrogate context simulations"
                      value={currentEstimate.data.surrogate_context_simulations ?? 0}
                    />
                  </>
                );
              })()}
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
          disabled={submitting || Boolean(currentEstimate?.error) || Boolean(assistProblem)}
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

function Stat({ label, value }: { label: string; value: number | string }) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
      <dt className="text-xs uppercase tracking-wide text-slate-500">
        {label}
      </dt>
      <dd className="mt-2 text-lg font-semibold text-cyan-300">
        {typeof value === "number" ? value.toLocaleString() : value}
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
import { formatOptimizationCities } from "@/lib/simulation-comparison";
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
          <Link
            href="/optimizations/new"
            className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950"
          >
            New Search
          </Link>
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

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
                    <Link
                      href={`/optimizations/${job.id}`}
                      className="text-cyan-300 hover:underline"
                    >
                      {job.name}
                    </Link>
                    {job.variant_key && (
                      <span className="ml-2 rounded-full bg-violet-950 px-2 py-0.5 text-xs text-violet-300">
                        {job.variant_key}
                      </span>
                    )}
                    <p className="font-mono text-xs text-slate-500">
                      {job.id.slice(0, 8)}
                    </p>
                  </td>
                  <td className="px-5 py-4">{formatOptimizationCities(job)}</td>
                  <td className="px-5 py-4">{job.status}</td>
                  <td className="px-5 py-4">{job.progress}%</td>
                  <td className="px-5 py-4">{job.evaluation_count}</td>
                  <td className="px-5 py-4 text-slate-400">
                    {formatRelativeTime(job.created_at)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {loading && (
            <div className="p-10 text-center text-slate-400">Loading…</div>
          )}
          {!loading && items.length === 0 && (
            <div className="p-10 text-center text-slate-400">No searches yet.</div>
          )}
        </section>
      </div>
    </main>
  );
}
```

### File: `frontend/src/app/page.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import type { Data } from "plotly.js";
import { useEffect, useState } from "react";

import { OptionalNumberField } from "@/components/forms/number-field";
import { SaveCandidateButton } from "@/components/materials/save-candidate-button";
import {
  getAtlas,
  getMaterialPresets,
  getSurrogateModelContext,
  listAtlases,
  queryAtlas,
  runSimulation,
} from "@/lib/api-client";
import {
  CANONICAL_CASE_CARDS,
  DEFAULT_DEMO_CONTROL_MATERIAL,
  DEFAULT_DEMO_PERSON,
  DEFAULT_DEMO_RC_MATERIAL,
  FOUR_REPRESENTATIVE_CLIMATE_SCENES,
  buildCustomMaterialQuery,
  buildGlobalAnalysisMaterialQuery,
  unmodeledAtlasDifferences,
  type RepresentativeClimateScene,
} from "@/lib/canonical-cases";
import {
  type FourClimatePreviewExportRow,
  fourClimatePreviewToCsv,
  triggerTextDownload,
} from "@/lib/client-export";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import {
  bandFraction,
  broadbandEmissivity,
  checkSpectralEmissivity,
  outsideWindowEmissivity,
} from "@/lib/planck";
import { materialPresetToInput } from "@/lib/simulation-comparison";
import type { Atlas, AtlasQueryResponse } from "@/types/atlas";
import type { MaterialPresetItem } from "@/types/material";
import type { MaterialInput, SimulationResponse } from "@/types/simulation";
import type { SurrogateModelContext } from "@/types/surrogate";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

type PreviewTrajectoryMetric =
  | "skin_cooling_c"
  | "rc_skin_temperature_c"
  | "rc_core_temperature_c"
  | "rc_set_temperature_c";

const PREVIEW_TRAJECTORY_OPTIONS: {
  value: PreviewTrajectoryMetric;
  label: string;
  yTitle: string;
}[] = [
  { value: "skin_cooling_c", label: "Skin Cooling ΔT (°C)", yTitle: "Skin cooling vs control (°C)" },
  { value: "rc_skin_temperature_c", label: "RC Skin Temp (°C)", yTitle: "Skin temperature (°C)" },
  { value: "rc_core_temperature_c", label: "RC Core Temp (°C)", yTitle: "Core temperature (°C)" },
  { value: "rc_set_temperature_c", label: "RC SET* (°C)", yTitle: "SET* comfort temperature (°C)" },
];

const CLIMATE_LINE_COLORS: Record<string, string> = {
  guangzhou: "#22d3ee",
  singapore: "#34d399",
  dubai: "#fbbf24",
  lhasa: "#c084fc",
};

type PhysicsPreviewRow = {
  scene: RepresentativeClimateScene;
  response: SimulationResponse;
  setReductionC: number | null;
  excessAvoidedDegHours: number | null;
};

const ARCHITECTURE_PILLARS = [
  {
    step: "01",
    title: "Material Library & Spectral Derivation",
    detail:
      "Literature presets, versioned textile parameters, ASTM G173 AM1.5G solar weighting, and 8-13 um Planck window integration.",
    href: "/materials",
    cta: "Open Material Library",
  },
  {
    step: "02",
    title: "Multi-Source Global Climate Pipeline",
    detail:
      "ERA5 reanalysis, NASA POWER, and 0-day-latency Open-Meteo Forecast NWP with hourly explorer, custom sites, and scheduled refresh.",
    href: "/weather",
    cta: "Open Weather Pipeline",
  },
  {
    step: "03",
    title: "2-Node Transient Physics & Plateau Hypobarics",
    detail:
      "Coupled core-skin-clothing solver with solar/MIR optics, reanalysis longwave sky option, SET*/TSENS/DISC, and ISA elevation pressure.",
    href: "/simulations/weather",
    cta: "Run Weather Simulation",
  },
  {
    step: "04",
    title: "Global Adaptation & Inverse Optimization",
    detail:
      "Multi-city climate maps, heatwave stress analytics, Differential Evolution inverse design, and robustness studies.",
    href: "/global-analysis",
    cta: "Open Global Analysis",
  },
  {
    step: "05",
    title: "Physics-Trained GBDT & MLP Surrogates",
    detail:
      "Browser Sobol dataset builder, anchored-residual GBDT or MLP ensemble training, threshold-enforced fallback, and Climate Atlases.",
    href: "/surrogate",
    cta: "Open ML Surrogate Hub",
  },
] as const;

function buildAtlasParameters(
  material: MaterialInput,
  variableNames: string[],
): Record<string, number> {
  const windowEps =
    material.infrared_emissivity_window ?? material.infrared_emissivity;
  const outsideEps =
    material.infrared_emissivity_window != null
      ? outsideWindowEmissivity(
          material.infrared_emissivity,
          material.infrared_emissivity_window,
        )
      : material.infrared_emissivity;

  const values: Record<string, number> = {
    solar_reflectance: material.solar_reflectance,
    solar_transmittance: material.solar_transmittance,
    infrared_emissivity: material.infrared_emissivity,
    infrared_emissivity_window: windowEps,
    infrared_emissivity_outside_window: Math.min(1, Math.max(0, outsideEps)),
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
    if (name in values) out[name] = values[name];
  }
  return out;
}

function toExportRows(rows: PhysicsPreviewRow[]): FourClimatePreviewExportRow[] {
  return rows.map((row) => ({
    cityId: row.scene.cityId,
    cityName: row.scene.cityName,
    climateLabel: row.scene.climateLabel,
    elevationM: row.scene.elevationM,
    meanSkinCoolingC: row.response.summary.average_skin_temperature_improvement_c,
    finalSkinCoolingC: row.response.summary.final_skin_temperature_improvement_c,
    finalCoreCoolingC: row.response.summary.final_core_temperature_improvement_c,
    setReductionC: row.setReductionC,
    excessAvoidedDegHours: row.excessAvoidedDegHours,
  }));
}

export default function HomePage() {
  const [presets, setPresets] = useState<MaterialPresetItem[]>([]);
  const [selectedPresetSlug, setSelectedPresetSlug] = useState(
    "tio2-pla-ptfe-metafabric",
  );
  const [candidate, setCandidate] = useState<MaterialInput>(
    DEFAULT_DEMO_RC_MATERIAL,
  );

  const [physicsRows, setPhysicsRows] = useState<PhysicsPreviewRow[] | null>(
    null,
  );
  const [previewMetric, setPreviewMetric] =
    useState<PreviewTrajectoryMetric>("skin_cooling_c");
  const [previewSolarAltitude, setPreviewSolarAltitude] = useState(false);
  const [previewClothingPumping, setPreviewClothingPumping] = useState(false);
  const [physicsElapsedMs, setPhysicsElapsedMs] = useState<number | null>(null);
  const [runningPhysics, setRunningPhysics] = useState(false);

  const [atlases, setAtlases] = useState<Atlas[]>([]);
  const [selectedAtlasId, setSelectedAtlasId] = useState<string>("");
  const [atlasModelContext, setAtlasModelContext] =
    useState<SurrogateModelContext | null>(null);
  const [atlasVariableNames, setAtlasVariableNames] = useState<string[]>([]);
  const [atlasResult, setAtlasResult] = useState<AtlasQueryResponse | null>(
    null,
  );
  const [acknowledgeAtlasTruncation, setAcknowledgeAtlasTruncation] =
    useState(false);
  const [queryingAtlas, setQueryingAtlas] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    Promise.all([
      getMaterialPresets().catch(() => [] as MaterialPresetItem[]),
      listAtlases(20, 0).catch(() => ({
        items: [] as Atlas[],
        total: 0,
        limit: 20,
        offset: 0,
      })),
    ]).then(([presetList, atlasPage]) => {
      if (disposed) return;
      setPresets(presetList);
      const match = presetList.find((p) => p.slug === "tio2-pla-ptfe-metafabric");
      if (match) {
        setCandidate(materialPresetToInput(match));
      }
      const completed = atlasPage.items.filter((a) => a.status === "completed");
      setAtlases(completed);
      if (completed.length > 0) {
        setSelectedAtlasId(completed[0].id);
      }
    });
    return () => {
      disposed = true;
    };
  }, []);

  useEffect(() => {
    if (!selectedAtlasId) return;
    let disposed = false;
    getAtlas(selectedAtlasId)
      .then(async (detail) => {
        if (!detail.model_id) return null;
        return await getSurrogateModelContext(detail.model_id);
      })
      .then((ctx) => {
        if (disposed) return;
        setAtlasModelContext(ctx);
        setAtlasVariableNames(ctx ? ctx.variables.map((v) => v.name) : []);
      })
      .catch(() => {
        if (!disposed) {
          setAtlasModelContext(null);
          setAtlasVariableNames([]);
        }
      });
    return () => {
      disposed = true;
    };
  }, [selectedAtlasId]);

  /** Stage 26 (ADR 0026): Preserve full multi-band & two-zone optical parameters of presets. */
  function handleSelectPreset(slug: string) {
    setSelectedPresetSlug(slug);
    setAtlasResult(null);
    setAcknowledgeAtlasTruncation(false);
    const match = presets.find((p) => p.slug === slug);
    if (!match) return;
    setCandidate(materialPresetToInput(match));
  }

  function handleResetAdvancedOptics() {
    setCandidate((prev) => ({
      ...prev,
      solar_transmittance: 0,
      infrared_transmittance: 0,
      infrared_emissivity_window: null,
      infrared_emissivity_ground_facing: null,
    }));
  }

  const tauSol = candidate.solar_transmittance ?? 0;
  const tauIr = candidate.infrared_transmittance ?? 0;
  const isSelectiveWindow =
    candidate.infrared_emissivity_window != null &&
    Math.abs(candidate.infrared_emissivity_window - candidate.infrared_emissivity) >
      1e-4;
  const fw = bandFraction();
  const minEpsSlider = isSelectiveWindow
    ? Number(
        Math.max(
          0.05,
          Math.ceil(fw * (candidate.infrared_emissivity_window ?? 0) * 100) / 100,
        ).toFixed(2),
      )
    : 0.05;
  const maxEpsSlider = isSelectiveWindow
    ? Number(
        Math.min(
          0.99,
          Math.floor(
            (fw * (candidate.infrared_emissivity_window ?? 0) +
              (1 - fw) * (1 - tauIr)) *
              100,
          ) / 100,
        ).toFixed(2),
      )
    : Number(Math.min(0.99, Math.max(0.05, 1 - tauIr)).toFixed(2));
  const maxRhoSlider = Number(Math.min(0.99, Math.max(0.05, 1 - tauSol)).toFixed(2));

  const hasAdvancedOptics =
    tauSol > 0 ||
    tauIr > 0 ||
    isSelectiveWindow ||
    candidate.infrared_emissivity_ground_facing != null;

  function handleBroadbandEmissivityChange(nextEps: number) {
    setCandidate((prev) => {
      const currentTauIr = prev.infrared_transmittance ?? 0;
      const clamped = Math.min(Math.max(0, 1 - currentTauIr), nextEps);
      if (prev.infrared_emissivity_window == null) {
        return { ...prev, infrared_emissivity: clamped };
      }
      const wasGray =
        Math.abs(prev.infrared_emissivity_window - prev.infrared_emissivity) <= 1e-4;
      if (wasGray) {
        return {
          ...prev,
          infrared_emissivity: clamped,
          infrared_emissivity_window: clamped,
        };
      }
      const spectral = checkSpectralEmissivity(
        clamped,
        prev.infrared_emissivity_window,
        currentTauIr,
      );
      return {
        ...prev,
        infrared_emissivity: clamped,
        infrared_emissivity_window:
          spectral.error === null ? prev.infrared_emissivity_window : null,
      };
    });
  }

  function handleInfraredTransmittanceChange(nextTauIr: number) {
    setCandidate((prev) => {
      const clampedTau = Number(Math.min(0.9, Math.max(0, nextTauIr)).toFixed(2));
      const maxE = Number(Math.max(0.01, 1 - clampedTau).toFixed(4));
      const nextBroadband = Math.min(prev.infrared_emissivity, maxE);
      let nextWindow =
        prev.infrared_emissivity_window != null
          ? Math.min(prev.infrared_emissivity_window, maxE)
          : null;
      if (nextWindow != null) {
        const check = checkSpectralEmissivity(nextBroadband, nextWindow, clampedTau);
        if (check.error !== null) nextWindow = null;
      }
      const nextGround =
        prev.infrared_emissivity_ground_facing != null
          ? Math.min(prev.infrared_emissivity_ground_facing, maxE)
          : null;
      return {
        ...prev,
        infrared_transmittance: clampedTau,
        infrared_emissivity: nextBroadband,
        infrared_emissivity_window: nextWindow,
        infrared_emissivity_ground_facing: nextGround,
      };
    });
  }

  function handleSolarTransmittanceChange(nextTauSol: number) {
    setCandidate((prev) => {
      const clampedTau = Number(Math.min(0.5, Math.max(0, nextTauSol)).toFixed(2));
      const maxR = Number(Math.max(0.05, 1 - clampedTau).toFixed(4));
      return {
        ...prev,
        solar_transmittance: clampedTau,
        solar_reflectance: Math.min(prev.solar_reflectance, maxR),
      };
    });
  }

  function handleSelectiveWindowChange(nextWindowEps: number | null) {
    setCandidate((prev) => {
      if (nextWindowEps == null) {
        return { ...prev, infrared_emissivity_window: null };
      }
      const currentTau = prev.infrared_transmittance ?? 0;
      const maxE = Math.max(0.01, 1 - currentTau);
      const win = Number(Math.min(maxE, Math.max(0.05, nextWindowEps)).toFixed(2));
      const currentOutside =
        prev.infrared_emissivity_window != null
          ? Math.min(
              maxE,
              Math.max(0, outsideWindowEmissivity(prev.infrared_emissivity, prev.infrared_emissivity_window)),
            )
          : Math.min(maxE, Math.max(0, Math.min(prev.infrared_emissivity, 0.35)));
      const nextBroadband = Number(
        Math.min(maxE, broadbandEmissivity(win, currentOutside)).toFixed(4),
      );
      return {
        ...prev,
        infrared_emissivity_window: win,
        infrared_emissivity: nextBroadband,
      };
    });
  }

  async function handleRunPhysicsPreview() {
    if (runningPhysics) return;
    setRunningPhysics(true);
    setError("");
    const started = performance.now();
    try {
      const responses = await Promise.all(
        FOUR_REPRESENTATIVE_CLIMATE_SCENES.map(async (scene) => {
          const response = await runSimulation({
            city: scene.cityName,
            duration_minutes: 120,
            output_interval_minutes: 5,
            environment: {
              ...scene.environment,
              solar_altitude_deg: previewSolarAltitude
                ? scene.representativeSolarAltitudeDeg
                : null,
              account_for_clothing_pumping: previewClothingPumping,
            },
            person: DEFAULT_DEMO_PERSON,
            control_material: DEFAULT_DEMO_CONTROL_MATERIAL,
            rc_material: candidate,
          });
          const cLast = response.control.time_series.at(-1);
          const rLast = response.radiative_cooling.time_series.at(-1);
          const setReductionC =
            cLast?.set_temperature_c != null && rLast?.set_temperature_c != null
              ? cLast.set_temperature_c - rLast.set_temperature_c
              : null;
          const excessAvoidedDegHours =
            cLast?.cumulative_skin_excess_degree_hours != null &&
            rLast?.cumulative_skin_excess_degree_hours != null
              ? cLast.cumulative_skin_excess_degree_hours -
                rLast.cumulative_skin_excess_degree_hours
              : null;
          return {
            scene,
            response,
            setReductionC,
            excessAvoidedDegHours,
          };
        }),
      );
      setPhysicsRows(responses);
      setPhysicsElapsedMs(Math.round(performance.now() - started));
    } catch (caught) {
      setError(
        caught instanceof Error
          ? caught.message
          : "Four-climate physics evaluation failed",
      );
    } finally {
      setRunningPhysics(false);
    }
  }

  async function handleQueryAtlas() {
    if (!selectedAtlasId || queryingAtlas) return;
    setQueryingAtlas(true);
    setError("");
    try {
      const parameters = buildAtlasParameters(candidate, atlasVariableNames);
      const res = await queryAtlas(selectedAtlasId, [
        { label: candidate.name, parameters },
      ]);
      setAtlasResult(res);
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "Climate Atlas query failed",
      );
    } finally {
      setQueryingAtlas(false);
    }
  }

  const currentParams: Record<string, number> = {
    solar_reflectance: candidate.solar_reflectance,
    solar_transmittance: candidate.solar_transmittance,
    infrared_emissivity: candidate.infrared_emissivity,
    infrared_transmittance: candidate.infrared_transmittance ?? 0,
    clothing_insulation_clo: candidate.clothing_insulation_clo,
    ...(candidate.infrared_emissivity_window != null
      ? { infrared_emissivity_window: candidate.infrared_emissivity_window }
      : {}),
    ...(candidate.infrared_emissivity_ground_facing != null
      ? {
          infrared_emissivity_ground_facing:
            candidate.infrared_emissivity_ground_facing,
        }
      : {}),
    ...(candidate.evaporative_resistance_m2pa_w != null
      ? { evaporative_resistance_m2pa_w: candidate.evaporative_resistance_m2pa_w }
      : {}),
  };

  const atlasDiffs = unmodeledAtlasDifferences(candidate, atlasModelContext);
  const hasCriticalAtlasOpticsDiff = atlasDiffs.some((d) => d.criticalOptics);
  const atlasBlockedByOptics =
    hasCriticalAtlasOpticsDiff && !acknowledgeAtlasTruncation;

  const atlasMaterial = atlasResult?.materials[0] ?? null;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-10 px-6 py-10">
        <header className="rounded-3xl border border-slate-800 bg-gradient-to-br from-slate-900 via-slate-900 to-cyan-950/40 p-8">
          <p className="text-xs font-semibold uppercase tracking-widest text-cyan-400">
            Virtual Climate Adaptation Testing Platform
          </p>
          <h1 className="mt-3 max-w-4xl text-3xl font-bold leading-tight sm:text-4xl">
            Global Radiative-Cooling Clothing Simulation, Inverse Design &amp;
            ML Surrogate Workbench
          </h1>
          <p className="mt-4 max-w-4xl text-sm leading-relaxed text-slate-300 sm:text-base">
            Enter key textile optical and thermal parameters—solar reflectance,
            mid-infrared emissivity, selective window / IR-transparent optics,
            thermal insulation, and evaporative resistance—to predict human
            thermoregulation and global climate adaptation across hot-humid,
            equatorial, hot-arid, and high-altitude plateau environments before
            physical prototyping.
          </p>
          <div className="mt-6 flex flex-wrap gap-3 text-sm">
            <Link
              href="/simulations/weather?case=dubai_2h_walk"
              className="rounded-xl bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950 hover:bg-cyan-300"
            >
              Launch Dubai 2h Walk Case →
            </Link>
            <Link
              href="/optimizations/new?case=guangzhou_august"
              className="rounded-xl border border-cyan-700 px-5 py-2.5 font-medium text-cyan-300 hover:bg-cyan-950"
            >
              Guangzhou Aug Inverse Design →
            </Link>
            <Link
              href="/surrogate"
              className="rounded-xl border border-slate-700 px-5 py-2.5 font-medium text-slate-200 hover:border-slate-500"
            >
              Surrogate Models &amp; Atlases
            </Link>
            <Link
              href="/benchmarks/gagge"
              className="rounded-xl border border-slate-700 px-5 py-2.5 font-medium text-slate-200 hover:border-slate-500"
            >
              ASHRAE 55 Gagge Benchmark
            </Link>
          </div>
        </header>

        {error && (
          <div
            role="alert"
            className="rounded-xl border border-red-900 bg-red-950 p-4 text-sm text-red-300"
          >
            {error}
          </div>
        )}

        <section className="rounded-2xl border border-cyan-900/60 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <p className="text-xs font-semibold uppercase tracking-wider text-cyan-400">
                Fast Material-to-Climate Closed-Loop Demo
              </p>
              <h2 className="mt-1 text-2xl font-bold">
                1. Tune Virtual Textile → 2. Predict Global Cooling → 3. Verify
                or Persist
              </h2>
              <p className="mt-1 text-sm text-slate-400">
                Evaluate your virtual garment instantly across the four
                canonical climate zones (2-node physics solver, including Lhasa
                3650 m hypobaric pressure) or query a trained Global Climate
                Atlas in milliseconds.
              </p>
            </div>
            <SaveCandidateButton
              baseMaterial={candidate}
              parameters={currentParams}
              defaultName={candidate.name}
              sourceReference="Home closed-loop workbench"
            />
          </div>

          <div className="mt-6 grid gap-6 lg:grid-cols-12">
            <div className="space-y-4 rounded-xl border border-slate-800 bg-slate-950/70 p-5 lg:col-span-5">
              <div className="grid gap-3 sm:grid-cols-2">
                <label className="block text-xs text-slate-300">
                  <span className="mb-1 block">Literature preset quick-load</span>
                  <select
                    value={selectedPresetSlug}
                    onChange={(e) => handleSelectPreset(e.target.value)}
                    className="w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-xs text-white"
                  >
                    {presets.length === 0 && (
                      <option value="tio2-pla-ptfe-metafabric">
                        TiO2-PLA / PTFE Metafabric (default)
                      </option>
                    )}
                    {presets.map((p) => (
                      <option key={p.slug} value={p.slug}>
                        {p.name}
                      </option>
                    ))}
                  </select>
                </label>
                <label className="block text-xs text-slate-300">
                  <span className="mb-1 block">Virtual garment label</span>
                  <input
                    value={candidate.name}
                    maxLength={100}
                    onChange={(e) =>
                      setCandidate({ ...candidate, name: e.target.value })
                    }
                    className="w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-xs text-white"
                  />
                </label>
              </div>

              {hasAdvancedOptics && (
                <div className="rounded-lg border border-cyan-900/70 bg-cyan-950/30 p-3 text-xs">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="font-medium text-cyan-200">
                      Active preset optical architecture
                    </span>
                    <button
                      type="button"
                      onClick={handleResetAdvancedOptics}
                      className="text-[11px] text-slate-400 underline hover:text-white"
                    >
                      Reset to opaque gray
                    </button>
                  </div>
                  <div className="mt-2 flex flex-wrap gap-1.5 font-mono text-[11px] text-cyan-300">
                    {tauIr > 0 && (
                      <span className="rounded bg-slate-900 px-2 py-0.5">
                        τ_IR = {tauIr.toFixed(2)}
                      </span>
                    )}
                    {tauSol > 0 && (
                      <span className="rounded bg-slate-900 px-2 py-0.5">
                        τ_sol = {tauSol.toFixed(2)}
                      </span>
                    )}
                    {isSelectiveWindow && (
                      <span className="rounded bg-slate-900 px-2 py-0.5">
                        ε_W(8–13 µm) ={" "}
                        {candidate.infrared_emissivity_window?.toFixed(2)}
                      </span>
                    )}
                    {candidate.infrared_emissivity_ground_facing != null && (
                      <span className="rounded bg-slate-900 px-2 py-0.5">
                        ε_ground ={" "}
                        {candidate.infrared_emissivity_ground_facing.toFixed(2)}
                      </span>
                    )}
                  </div>
                </div>
              )}

              <SliderControl
                label="Solar reflectance (0.3-2.5 um)"
                symbol="rho_sol"
                value={candidate.solar_reflectance}
                min={0.05}
                max={maxRhoSlider}
                step={0.01}
                onChange={(solar_reflectance) =>
                  setCandidate({
                    ...candidate,
                    solar_reflectance: Math.min(maxRhoSlider, solar_reflectance),
                  })
                }
              />

              <SliderControl
                label="Broadband mid-IR emissivity"
                symbol="eps_LW"
                value={candidate.infrared_emissivity}
                min={minEpsSlider}
                max={maxEpsSlider}
                step={0.01}
                onChange={handleBroadbandEmissivityChange}
              />

              <SliderControl
                label="Thermal insulation (clo)"
                symbol="I_cl"
                value={candidate.clothing_insulation_clo}
                min={0.15}
                max={1.2}
                step={0.05}
                unit=" clo"
                onChange={(clothing_insulation_clo) =>
                  setCandidate({ ...candidate, clothing_insulation_clo })
                }
              />

              <OptionalNumberField
                label="Intrinsic evaporative resistance Re,cl"
                suffix="m²·Pa/W"
                value={candidate.evaporative_resistance_m2pa_w ?? null}
                placeholder="Derived from clo"
                min={2}
                max={100}
                step={0.5}
                onChange={(evaporative_resistance_m2pa_w) =>
                  setCandidate({ ...candidate, evaporative_resistance_m2pa_w })
                }
              />

              <details className="rounded-xl border border-slate-800 bg-slate-900/60 p-3.5 text-xs">
                <summary className="cursor-pointer font-medium text-cyan-300">
                  Advanced Optical Architecture (Selective 8–13 µm · IR-Transparent · 2-Zone)
                </summary>
                <div className="mt-3 space-y-3">
                  <SliderControl
                    label="Mid-IR transmittance (NanoPE)"
                    symbol="tau_IR"
                    value={tauIr}
                    min={0}
                    max={0.9}
                    step={0.01}
                    onChange={handleInfraredTransmittanceChange}
                  />
                  <SliderControl
                    label="Solar transmittance"
                    symbol="tau_sol"
                    value={tauSol}
                    min={0}
                    max={0.5}
                    step={0.01}
                    onChange={handleSolarTransmittanceChange}
                  />
                  <div className="border-t border-slate-800 pt-2.5">
                    <label className="flex items-center gap-2 text-slate-300">
                      <input
                        type="checkbox"
                        checked={candidate.infrared_emissivity_window != null}
                        onChange={(e) =>
                          handleSelectiveWindowChange(
                            e.target.checked
                              ? Math.min(1 - tauIr, Math.max(0.85, candidate.infrared_emissivity))
                              : null,
                          )
                        }
                        className="h-3.5 w-3.5 accent-cyan-400"
                      />
                      <span>Enable selective atmospheric window emissivity (8–13 µm)</span>
                    </label>
                    {candidate.infrared_emissivity_window != null && (
                      <div className="mt-2">
                        <SliderControl
                          label="Window emissivity (8-13 um)"
                          symbol="eps_W"
                          value={candidate.infrared_emissivity_window}
                          min={0.05}
                          max={Number(Math.max(0.05, 1 - tauIr).toFixed(2))}
                          step={0.01}
                          onChange={(v) => handleSelectiveWindowChange(v)}
                        />
                      </div>
                    )}
                  </div>
                  <div className="border-t border-slate-800 pt-2.5">
                    <label className="flex items-center gap-2 text-slate-300">
                      <input
                        type="checkbox"
                        checked={candidate.infrared_emissivity_ground_facing != null}
                        onChange={(e) =>
                          setCandidate((prev) => ({
                            ...prev,
                            infrared_emissivity_ground_facing: e.target.checked
                              ? Math.min(1 - tauIr, 0.25)
                              : null,
                          }))
                        }
                        className="h-3.5 w-3.5 accent-cyan-400"
                      />
                      <span>Enable asymmetric ground-facing IR shielding (2-zone)</span>
                    </label>
                    {candidate.infrared_emissivity_ground_facing != null && (
                      <div className="mt-2">
                        <SliderControl
                          label="Ground-facing emissivity"
                          symbol="eps_g"
                          value={candidate.infrared_emissivity_ground_facing}
                          min={0.05}
                          max={Number(Math.max(0.05, 1 - tauIr).toFixed(2))}
                          step={0.01}
                          onChange={(v) =>
                            setCandidate((prev) => ({
                              ...prev,
                              infrared_emissivity_ground_facing: Math.min(1 - tauIr, v),
                            }))
                          }
                        />
                      </div>
                    )}
                  </div>
                </div>
              </details>

              <div className="rounded-xl border border-slate-800 bg-slate-950/60 p-3 text-xs text-slate-300">
                <span className="block font-medium text-slate-200">
                  4-Climate ODE Preview Dynamic Physics Switches (opt-in, ADR 0028 / 0029):
                </span>
                <div className="mt-2 flex flex-wrap gap-4">
                  <label className="flex items-center gap-2">
                    <input
                      type="checkbox"
                      checked={previewSolarAltitude}
                      onChange={(e) => setPreviewSolarAltitude(e.target.checked)}
                      className="h-3.5 w-3.5 accent-cyan-400"
                    />
                    <span>Dynamic Solar Altitude f_p(γ) (midday 68°–85°)</span>
                  </label>
                  <label className="flex items-center gap-2">
                    <input
                      type="checkbox"
                      checked={previewClothingPumping}
                      onChange={(e) => setPreviewClothingPumping(e.target.checked)}
                      className="h-3.5 w-3.5 accent-cyan-400"
                    />
                    <span>ISO 9920 Clothing Pumping (walking 1.1 m/s)</span>
                  </label>
                </div>
                {(previewSolarAltitude || previewClothingPumping) && (
                  <p className="mt-1.5 text-[11px] text-amber-300/90">
                    Note: Precomputed Climate Atlases evaluate under standard baseline assumptions (fixed f_p, intrinsic clo).
                  </p>
                )}
              </div>

              <div className="flex flex-wrap gap-2 pt-2">
                <button
                  type="button"
                  disabled={runningPhysics}
                  onClick={() => void handleRunPhysicsPreview()}
                  className="rounded-xl bg-cyan-400 px-4 py-2.5 text-xs font-semibold text-slate-950 hover:bg-cyan-300 disabled:opacity-50"
                >
                  {runningPhysics
                    ? "Simulating 4 climates..."
                    : "Run 4-Climate Physics Preview (2h ODE)"}
                </button>
                {atlases.length > 0 && (
                  <button
                    type="button"
                    disabled={queryingAtlas || atlasBlockedByOptics}
                    onClick={() => void handleQueryAtlas()}
                    title={
                      atlasBlockedByOptics
                        ? "Selected Atlas does not model IR-transparent / selective / two-zone optics of this textile"
                        : undefined
                    }
                    className="rounded-xl border border-cyan-700 px-4 py-2.5 text-xs font-semibold text-cyan-300 hover:bg-cyan-950 disabled:cursor-not-allowed disabled:opacity-50"
                  >
                    {queryingAtlas
                      ? "Querying Atlas..."
                      : "Query Global ML Atlas"}
                  </button>
                )}
              </div>

              {atlases.length > 0 && atlasDiffs.length > 0 && (
                <div
                  className={`rounded-xl border p-3 text-xs ${
                    hasCriticalAtlasOpticsDiff
                      ? "border-amber-700 bg-amber-950/40 text-amber-200"
                      : "border-slate-700 bg-slate-900/80 text-slate-300"
                  }`}
                >
                  <p className="font-semibold">
                    {hasCriticalAtlasOpticsDiff
                      ? "Atlas optical architecture mismatch detected"
                      : "Note: selected Atlas fixes unmodeled thermal properties"}
                  </p>
                  <p className="mt-1 text-[11px] opacity-90">
                    The active Climate Atlas only varies{" "}
                    <span className="font-mono">
                      {atlasVariableNames.join(", ") || "solar_reflectance, infrared_emissivity"}
                    </span>
                    . The following garment parameters remain pinned to the Atlas base garment:
                  </p>
                  <ul className="mt-1.5 space-y-0.5 font-mono text-[11px]">
                    {atlasDiffs.map((d) => (
                      <li key={d.field}>
                        • {d.label}: {d.candidateValue} → fixed {d.atlasFixedValue}
                      </li>
                    ))}
                  </ul>
                  {hasCriticalAtlasOpticsDiff && (
                    <label className="mt-2 flex items-center gap-2 text-[11px] text-amber-100">
                      <input
                        type="checkbox"
                        checked={acknowledgeAtlasTruncation}
                        onChange={(e) =>
                          setAcknowledgeAtlasTruncation(e.target.checked)
                        }
                        className="h-3.5 w-3.5 accent-amber-400"
                      />
                      <span>
                        Query truncated gray/opaque approximation anyway (use{" "}
                        <strong>4-Climate Physics Preview</strong> or{" "}
                        <strong>Global Climate Batch</strong> for full{" "}
                        {tauIr > 0 ? "IR-transparent" : "multi-band"} physics)
                      </span>
                    </label>
                  )}
                </div>
              )}

              {atlases.length > 1 && (
                <label className="block pt-1 text-xs text-slate-400">
                  <span className="mb-1 block">Active Climate Atlas</span>
                  <select
                    value={selectedAtlasId}
                    onChange={(e) => setSelectedAtlasId(e.target.value)}
                    className="w-full rounded-lg border border-slate-800 bg-slate-900 px-2.5 py-1.5 text-xs text-slate-200"
                  >
                    {atlases.map((a) => (
                      <option key={a.id} value={a.id}>
                        {a.name}
                      </option>
                    ))}
                  </select>
                </label>
              )}

              <div className="flex flex-wrap gap-2 border-t border-slate-800 pt-3 text-xs">
                <Link
                  href={buildCustomMaterialQuery("custom", candidate, "dubai")}
                  className="rounded-lg border border-slate-700 px-3 py-1.5 text-slate-200 hover:border-cyan-600"
                >
                  2h Historical Weather Run →
                </Link>
                <Link
                  href={buildCustomMaterialQuery(
                    "four_climates_matrix",
                    candidate,
                  )}
                  className="rounded-lg border border-slate-700 px-3 py-1.5 text-slate-200 hover:border-cyan-600"
                >
                  4-Climate ERA5 Batch Matrix →
                </Link>
                <Link
                  href={buildGlobalAnalysisMaterialQuery(candidate, "all_cities")}
                  className="rounded-lg border border-cyan-800 px-3 py-1.5 text-cyan-300 hover:bg-cyan-950"
                >
                  Global Multi-City Climate Batch →
                </Link>
              </div>
            </div>

            <div className="space-y-5 lg:col-span-7">
              {!physicsRows && !atlasResult && (
                <div className="flex h-full min-h-64 flex-col items-center justify-center rounded-xl border border-dashed border-slate-800 bg-slate-950/40 p-8 text-center">
                  <p className="text-base font-medium text-slate-200">
                    Ready for Instant Closed-Loop Evaluation
                  </p>
                  <p className="mt-2 max-w-md text-xs leading-relaxed text-slate-400">
                    Click{" "}
                    <strong className="text-cyan-300">
                      Run 4-Climate Physics Preview (2h ODE)
                    </strong>{" "}
                    to solve the transient two-node differential equations across
                    Guangzhou, Singapore, Dubai, and Lhasa (3650 m) against a
                    conventional summer shirt (rho = 0.35, eps = 0.90, clo =
                    0.50).
                  </p>
                </div>
              )}

              {physicsRows && (
                <div className="rounded-xl border border-slate-800 bg-slate-950/70 p-5">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <h3 className="text-sm font-semibold text-cyan-300">
                      Four Typical Climates — 2-Hour Transient Physics Results (vs
                      Conventional Shirt)
                    </h3>
                    <div className="flex flex-wrap items-center gap-2">
                      {physicsElapsedMs !== null && (
                        <span className="font-mono text-xs text-slate-400">
                          4x RK45 ODE solved in {physicsElapsedMs} ms
                        </span>
                      )}
                      <button
                        type="button"
                        onClick={() =>
                          triggerTextDownload(
                            `four-climate-preview-${selectedPresetSlug}.csv`,
                            fourClimatePreviewToCsv(
                              candidate,
                              toExportRows(physicsRows),
                            ),
                            "text/csv;charset=utf-8",
                          )
                        }
                        className="rounded-lg border border-cyan-800 px-2.5 py-1 text-[11px] text-cyan-300 hover:bg-cyan-950"
                      >
                        Export CSV
                      </button>
                      <button
                        type="button"
                        onClick={() =>
                          triggerTextDownload(
                            `four-climate-preview-${selectedPresetSlug}.json`,
                            JSON.stringify(
                              {
                                candidate,
                                rows: toExportRows(physicsRows),
                              },
                              null,
                              2,
                            ),
                            "application/json;charset=utf-8",
                          )
                        }
                        className="rounded-lg border border-slate-700 px-2.5 py-1 text-[11px] text-slate-300 hover:bg-slate-800"
                      >
                        Export JSON
                      </button>
                    </div>
                  </div>
                  <div className="mt-3 overflow-x-auto">
                    <table className="w-full text-left text-xs">
                      <thead className="border-b border-slate-800 text-slate-400">
                        <tr>
                          <th className="py-2 pr-3">City &amp; Climate</th>
                          <th className="px-3 py-2">Mean Skin Cooling</th>
                          <th className="px-3 py-2">Final Core Cooling</th>
                          <th className="px-3 py-2">SET* Drop</th>
                          <th className="px-3 py-2">EDH Avoided</th>
                          <th className="py-2 pl-3 text-right">ERA5 Handoff</th>
                        </tr>
                      </thead>
                      <tbody>
                        {physicsRows.map((row) => (
                          <tr
                            key={row.scene.cityId}
                            className="border-b border-slate-800/70"
                          >
                            <td className="py-2.5 pr-3">
                              <span className="font-semibold text-slate-100">
                                {row.scene.cityName}
                              </span>
                              <span className="block text-[11px] text-slate-400">
                                {row.scene.climateLabel}
                              </span>
                            </td>
                            <td className="px-3 py-2.5 font-mono text-emerald-300">
                              {formatSignedNumber(
                                row.response.summary
                                  .average_skin_temperature_improvement_c,
                                2,
                                " °C",
                              )}
                            </td>
                            <td className="px-3 py-2.5 font-mono text-cyan-300">
                              {formatSignedNumber(
                                row.response.summary
                                  .final_core_temperature_improvement_c,
                                2,
                                " °C",
                              )}
                            </td>
                            <td className="px-3 py-2.5 font-mono text-slate-200">
                              {row.setReductionC != null
                                ? formatSignedNumber(row.setReductionC, 2, " °C")
                                : "—"}
                            </td>
                            <td className="px-3 py-2.5 font-mono text-slate-200">
                              {row.excessAvoidedDegHours != null
                                ? formatSignedNumber(
                                    row.excessAvoidedDegHours,
                                    2,
                                    " °C·h",
                                  )
                                : "—"}
                            </td>
                            <td className="py-2.5 pl-3 text-right">
                              <Link
                                href={buildCustomMaterialQuery(
                                  "custom",
                                  candidate,
                                  row.scene.cityId,
                                )}
                                className="text-cyan-300 underline hover:text-cyan-200"
                              >
                                Simulate →
                              </Link>
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>

                  <div className="mt-4 rounded-xl border border-slate-800 bg-slate-900/70 p-3.5">
                    <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
                      <span className="text-xs font-medium text-slate-300">
                        2-Hour Transient Thermoregulatory Trajectories Across 4 Climates
                      </span>
                      <div className="flex flex-wrap gap-1.5">
                        {PREVIEW_TRAJECTORY_OPTIONS.map((opt) => (
                          <button
                            key={opt.value}
                            type="button"
                            onClick={() => setPreviewMetric(opt.value)}
                            className={`rounded-lg border px-2.5 py-1 text-[11px] ${
                              previewMetric === opt.value
                                ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                                : "border-slate-700 text-slate-400 hover:border-slate-500"
                            }`}
                          >
                            {opt.label}
                          </button>
                        ))}
                      </div>
                    </div>
                    <div className="h-60 w-full">
                      <Plot
                        data={physicsRows.map((row): Data => {
                          const rcPts = row.response.radiative_cooling.time_series;
                          const ctrlPts = row.response.control.time_series;
                          const x = rcPts.map((pt) => pt.minute);
                          const y = rcPts.map((pt, idx) => {
                            if (previewMetric === "skin_cooling_c") {
                              return (ctrlPts[idx]?.skin_temperature_c ?? pt.skin_temperature_c) - pt.skin_temperature_c;
                            }
                            if (previewMetric === "rc_skin_temperature_c") return pt.skin_temperature_c;
                            if (previewMetric === "rc_core_temperature_c") return pt.core_temperature_c;
                            return pt.set_temperature_c ?? null;
                          });
                          return {
                            x,
                            y,
                            type: "scatter",
                            mode: "lines",
                            name: row.scene.cityName,
                            line: {
                              color: CLIMATE_LINE_COLORS[row.scene.cityId] ?? "#22d3ee",
                              width: 2.5,
                            },
                          };
                        })}
                        layout={{
                          autosize: true,
                          height: 230,
                          paper_bgcolor: "rgba(0,0,0,0)",
                          plot_bgcolor: "rgba(15,23,42,0.5)",
                          font: { color: "#cbd5e1", size: 11 },
                          margin: { l: 48, r: 16, t: 10, b: 38 },
                          xaxis: {
                            title: { text: "Exposure time (min)" },
                            gridcolor: "#1e293b",
                          },
                          yaxis: {
                            title: {
                              text:
                                PREVIEW_TRAJECTORY_OPTIONS.find((o) => o.value === previewMetric)
                                  ?.yTitle ?? "",
                            },
                            gridcolor: "#1e293b",
                          },
                          legend: { orientation: "h", y: 1.15, x: 0 },
                          hovermode: "x unified",
                        }}
                        config={{ responsive: true, displaylogo: false }}
                        useResizeHandler
                        style={{ width: "100%", height: "100%" }}
                      />
                    </div>
                  </div>
                </div>
              )}

              {atlasResult && atlasMaterial && (
                <div className="rounded-xl border border-slate-800 bg-slate-950/70 p-5">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <h3 className="text-sm font-semibold text-cyan-300">
                      Global Surrogate Climate Atlas Prediction (
                      {atlasMaterial.summary?.surrogate_city_count ?? 0} cities
                      in-domain
                      {(atlasMaterial.summary?.physics_required_city_count ?? 0) > 0
                        ? ` · ${atlasMaterial.summary?.physics_required_city_count} physics-required`
                        : ""}
                      )
                    </h3>
                    <span className="font-mono text-xs text-slate-400">
                      {formatNumber(atlasResult.elapsed_ms, 1)} ms ·{" "}
                      {atlasResult.values_trusted
                        ? "aggregate-accepted"
                        : "ranking-accepted"}
                    </span>
                  </div>
                  {!atlasMaterial.valid ? (
                    <p className="mt-3 text-xs text-amber-300">
                      {atlasMaterial.message ??
                        `Parameters outside training range: ${atlasMaterial.out_of_range_variables.join(", ")}`}
                    </p>
                  ) : (
                    <>
                      {atlasMaterial.message && (
                        <p className="mt-3 rounded-lg border border-amber-800 bg-amber-950/40 px-3 py-2 text-xs text-amber-200">
                          {atlasMaterial.message}
                        </p>
                      )}
                      <dl className="mt-3 grid grid-cols-2 gap-3 text-xs sm:grid-cols-4">
                        <div className="rounded-lg border border-slate-800 bg-slate-900 p-3">
                          <dt className="text-slate-500">Global mean skin cooling</dt>
                          <dd className="mt-1 font-mono text-base font-semibold text-emerald-300">
                            {formatNumber(
                              atlasMaterial.summary?.mean_annual_skin_cooling_c,
                              2,
                              " °C",
                            )}
                          </dd>
                        </div>
                        <div className="rounded-lg border border-slate-800 bg-slate-900 p-3">
                          <dt className="text-slate-500">Global mean SET* cooling</dt>
                          <dd className="mt-1 font-mono text-base font-semibold text-cyan-300">
                            {formatNumber(
                              atlasMaterial.summary?.mean_annual_set_cooling_c ?? null,
                              2,
                              " °C",
                            )}
                          </dd>
                        </div>
                        <div className="rounded-lg border border-slate-800 bg-slate-900 p-3">
                          <dt className="text-slate-500">Best city</dt>
                          <dd className="mt-1 font-semibold text-slate-200">
                            {atlasMaterial.summary?.best_city_id ?? "—"}
                          </dd>
                        </div>
                        <div className="rounded-lg border border-slate-800 bg-slate-900 p-3">
                          <dt className="text-slate-500">Full Atlas view</dt>
                          <dd className="mt-1">
                            <Link
                              href={`/surrogate/atlases/${atlasResult.atlas_id}`}
                              className="text-cyan-300 underline"
                            >
                              Inspect map &amp; verify →
                            </Link>
                          </dd>
                        </div>
                      </dl>
                      <div className="mt-3 max-h-56 overflow-y-auto">
                        <table className="w-full text-left text-xs">
                          <thead className="border-b border-slate-800 text-slate-400">
                            <tr>
                              <th className="py-1.5 pr-2">City</th>
                              <th className="px-2 py-1.5">Annual Skin Cooling</th>
                              <th className="px-2 py-1.5">Annual SET* Cooling</th>
                              <th className="px-2 py-1.5">Conformal Interval</th>
                              <th className="py-1.5 pl-2">Adaptation Rate</th>
                            </tr>
                          </thead>
                          <tbody>
                            {atlasMaterial.cities.slice(0, 10).map((city) => (
                              <tr
                                key={city.city_id}
                                className="border-b border-slate-800/60"
                              >
                                <td className="py-1.5 pr-2 text-slate-200">
                                  {city.city_name}
                                </td>
                                <td className="px-2 py-1.5 font-mono text-emerald-300">
                                  {city.annual_mean_skin_cooling_c
                                    ? `${formatNumber(city.annual_mean_skin_cooling_c.value, 2)} °C`
                                    : city.source}
                                </td>
                                <td className="px-2 py-1.5 font-mono text-cyan-200">
                                  {city.annual_mean_set_cooling_c
                                    ? `${formatNumber(city.annual_mean_set_cooling_c.value, 2)} °C`
                                    : "—"}
                                </td>
                                <td className="px-2 py-1.5 font-mono text-slate-400">
                                  {city.annual_mean_skin_cooling_c
                                    ? `[${formatNumber(city.annual_mean_skin_cooling_c.lower, 2)}, ${formatNumber(city.annual_mean_skin_cooling_c.upper, 2)}]`
                                    : "—"}
                                </td>
                                <td className="py-1.5 pl-2 font-mono text-cyan-300">
                                  {city.adaptation_rate_percent != null
                                    ? `${formatNumber(city.adaptation_rate_percent, 1)} %`
                                    : "—"}
                                </td>
                              </tr>
                            ))}
                          </tbody>
                        </table>
                      </div>
                    </>
                  )}
                </div>
              )}
            </div>
          </div>
        </section>

        <section className="space-y-4">
          <div>
            <p className="text-xs font-semibold uppercase tracking-wider text-cyan-400">
              Built-In Benchmark Scenarios
            </p>
            <h2 className="mt-1 text-2xl font-bold">
              Canonical Forward, Multi-Climate &amp; Inverse-Design Case Studies
            </h2>
          </div>
          <div className="grid gap-5 md:grid-cols-2">
            {CANONICAL_CASE_CARDS.map((card) => (
              <Link
                key={card.id}
                href={card.href}
                className="group rounded-2xl border border-slate-800 bg-slate-900 p-6 transition hover:border-cyan-600"
              >
                <span className="inline-block rounded-full border border-cyan-800 bg-cyan-950/60 px-3 py-0.5 text-xs font-medium text-cyan-300">
                  {card.badge}
                </span>
                <h3 className="mt-3 text-lg font-semibold text-white group-hover:text-cyan-300">
                  {card.title} →
                </h3>
                <p className="mt-1 text-sm text-slate-400">{card.subtitle}</p>
                <ul className="mt-3 space-y-1 text-xs text-slate-300">
                  {card.highlights.map((item) => (
                    <li key={item}>• {item}</li>
                  ))}
                </ul>
              </Link>
            ))}
          </div>
        </section>

        <section className="space-y-4">
          <div>
            <p className="text-xs font-semibold uppercase tracking-wider text-cyan-400">
              Five-Module Architecture
            </p>
            <h2 className="mt-1 text-2xl font-bold">
              End-to-End Research Workflow
            </h2>
          </div>
          <div className="grid gap-4 md:grid-cols-3 lg:grid-cols-5">
            {ARCHITECTURE_PILLARS.map((pillar) => (
              <div
                key={pillar.step}
                className="flex flex-col justify-between rounded-2xl border border-slate-800 bg-slate-900 p-5"
              >
                <div>
                  <span className="font-mono text-xs text-cyan-400">
                    Module {pillar.step}
                  </span>
                  <h3 className="mt-2 text-base font-semibold text-slate-100">
                    {pillar.title}
                  </h3>
                  <p className="mt-2 text-xs leading-relaxed text-slate-400">
                    {pillar.detail}
                  </p>
                </div>
                <Link
                  href={pillar.href}
                  className="mt-4 inline-block text-xs font-medium text-cyan-300 underline hover:text-cyan-200"
                >
                  {pillar.cta} →
                </Link>
              </div>
            ))}
          </div>
        </section>
      </div>
    </main>
  );
}

function SliderControl({
  label,
  symbol,
  value,
  min,
  max,
  step,
  unit = "",
  onChange,
}: {
  label: string;
  symbol: string;
  value: number;
  min: number;
  max: number;
  step: number;
  unit?: string;
  onChange: (next: number) => void;
}) {
  return (
    <label className="block">
      <div className="flex items-center justify-between text-xs">
        <span className="text-slate-300">
          {label} <span className="font-mono text-slate-500">({symbol})</span>
        </span>
        <span className="font-mono font-semibold text-cyan-300">
          {value.toFixed(2)}
          {unit}
        </span>
      </div>
      <input
        type="range"
        min={min}
        max={max}
        step={step}
        value={value}
        onChange={(e) => onChange(Number(e.target.value))}
        className="mt-1.5 w-full accent-cyan-400"
      />
    </label>
  );
}

```

### File: `frontend/src/app/robustness/[studyId]/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { SaveCandidateButton } from "@/components/materials/save-candidate-button";
import { CrossEvaluationChart } from "@/components/robustness/cross-evaluation-chart";
import { cancelRobustnessStudy, getRobustnessExportUrl, getRobustnessStudy } from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { METRIC_LABELS, OBJECTIVE_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { TERMINAL_ROBUSTNESS, signLabel } from "@/lib/robustness";
import type { DecisionVariableName, MetricName, ObjectiveName } from "@/types/optimization";
import type { RobustnessResult, RobustnessStudyDetail } from "@/types/robustness";

const variableLabel = (name: string) => VARIABLE_LABELS[name as DecisionVariableName] ?? name;

export default function RobustnessDetailPage() {
  const { studyId } = useParams<{ studyId: string }>();
  const [detail, setDetail] = useState<RobustnessStudyDetail | null>(null);
  const [error, setError] = useState("");
  const [revision, setRevision] = useState(0);
  const [cancelling, setCancelling] = useState(false);

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const d = await getRobustnessStudy(studyId);
        if (disposed) return;
        setDetail(d);
        setError("");
        if (!TERMINAL_ROBUSTNESS.has(d.status)) timer = window.setTimeout(load, 4000);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load study");
        timer = window.setTimeout(load, 6000);
      }
    }
    void load();
    return () => { disposed = true; if (timer !== null) window.clearTimeout(timer); };
  }, [studyId, revision]);

  async function handleCancel() {
    setCancelling(true);
    try {
      await cancelRobustnessStudy(studyId);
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

  const base = detail.request.base;
  const result = detail.result;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/robustness" className="hover:text-white">Robustness studies</Link> / <span className="text-slate-200">{detail.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{detail.name}</h1>
              <p className="mt-1 text-sm text-slate-400">
                {base.city_id} · months {base.months.join(", ")} · {base.objective.sense}{" "}
                {OBJECTIVE_LABELS[base.objective.metric as ObjectiveName]} · {detail.variant_count} variants
              </p>
            </div>
            <div className="flex flex-wrap gap-3">
              <Link
                href={`/optimizations/new?from_robustness=${encodeURIComponent(detail.id)}&robust_minmax=1`}
                className="rounded-lg border border-violet-700 bg-violet-950/40 px-4 py-2 text-sm text-violet-200 hover:bg-violet-900/50"
              >
                Run min-max robust design →
              </Link>
              {result && (
                <>
                  <Link
                    href={`/simulations/weather?robustness=${encodeURIComponent(detail.id)}`}
                    className="rounded-lg bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
                  >
                    Simulate robust design
                  </Link>
                  <Link
                    href={`/global-analysis?robustness=${encodeURIComponent(detail.id)}`}
                    className="rounded-lg border border-cyan-700 px-4 py-2 text-sm text-cyan-300 hover:bg-cyan-950"
                  >
                    Global Climate Batch →
                  </Link>
                  <a href={getRobustnessExportUrl(detail.id)} className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:bg-slate-800">
                    Download export
                  </a>
                </>
              )}
              {detail.status === "running" && (
                <button type="button" onClick={handleCancel} disabled={cancelling}
                  className="rounded-lg border border-red-800 px-4 py-2 text-red-300 disabled:opacity-50">Cancel</button>
              )}
            </div>
          </div>
          <div className="mt-5 h-3 overflow-hidden rounded-full bg-slate-800">
            <div className="h-full bg-cyan-400 transition-all" style={{ width: `${detail.progress}%` }} />
          </div>
          <p className="mt-2 text-sm text-slate-400">{detail.status} · {detail.stage} · {detail.progress}%</p>
          {detail.error_message && <p className="mt-3 text-sm text-red-300">{detail.error_message}</p>}
          {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
        </section>

        <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Variant optimizations</h2>
          <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr><th className="px-3 py-2">Variant</th><th className="px-3 py-2">Status</th>
                <th className="px-3 py-2">Progress</th><th className="px-3 py-2">Evaluations</th><th className="px-3 py-2">Verdict</th></tr>
            </thead>
            <tbody>
              {detail.children.map((c) => (
                <tr key={c.optimization_id} className="border-b border-slate-800">
                  <td className="px-3 py-2">
                    <Link href={`/optimizations/${c.optimization_id}`} className="text-cyan-300 hover:underline">{c.label}</Link>
                    <p className="font-mono text-xs text-slate-500">{c.variant_key}</p>
                  </td>
                  <td className="px-3 py-2">{c.status}<p className="text-xs text-slate-500">{c.stage}</p></td>
                  <td className="px-3 py-2">{c.progress}%</td>
                  <td className="px-3 py-2">{c.evaluation_count}</td>
                  <td className="px-3 py-2">{c.verdict ?? "—"}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </section>

        {result && <ResultSections study={detail} result={result} />}
      </div>
    </main>
  );
}

function ResultSections({ study, result }: { study: RobustnessStudyDetail; result: RobustnessResult }) {
  const keys = result.outcomes.filter((o) => o.verdict).map((o) => o.key);
  const cross = result.cross_evaluation;
  return (
    <>
      <section className={`rounded-2xl border p-6 ${result.verdict_consistent ? "border-emerald-800 bg-emerald-950/30" : "border-amber-800 bg-amber-950/30"}`}>
        <p className="text-sm uppercase tracking-wide opacity-70">Conclusions</p>
        <ul className="mt-3 list-inside list-disc space-y-2">
          {result.conclusions.map((c) => <li key={c}>{c}</li>)}
        </ul>
      </section>

      {result.warnings.length > 0 && (
        <section className="rounded-2xl border border-amber-800 bg-amber-950/30 p-6">
          <h2 className="text-lg font-semibold text-amber-200">Warnings</h2>
          <ul className="mt-3 list-inside list-disc space-y-2 text-sm text-amber-100">
            {result.warnings.map((w) => <li key={w}>{w}</li>)}
          </ul>
        </section>
      )}

      <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
        <h2 className="text-xl font-semibold">Best parameters per variant</h2>
        <p className="mt-1 text-sm text-slate-400">
          Arrows: sign of the effect of increasing the variable on the map metric at each optimum (· = flat).
        </p>
        <table className="mt-4 w-full min-w-[56rem] text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-2">Variable</th>
              {keys.map((k) => <th key={k} className="px-3 py-2">{k}</th>)}
              <th className="px-3 py-2">Spread</th><th className="px-3 py-2">Effect direction</th>
            </tr>
          </thead>
          <tbody>
            {result.parameters.map((p) => (
              <tr key={p.name} className="border-b border-slate-800">
                <td className="px-3 py-2 text-slate-300">{variableLabel(p.name)}</td>
                {keys.map((k) => (
                  <td key={k} className="px-3 py-2 font-mono">
                    {formatNumber(p.values[k], 3)} <span className="text-slate-500">{signLabel(p.effect_signs[k] ?? 0)}</span>
                  </td>
                ))}
                <td className={`px-3 py-2 ${p.stable ? "text-emerald-300" : "text-amber-300"}`}>
                  {(p.relative_spread * 100).toFixed(0)} % {p.stable ? "stable" : "assumption-dependent"}
                </td>
                <td className={`px-3 py-2 ${p.direction === "mixed" ? "text-red-300" : "text-slate-300"}`}>{p.direction}</td>
              </tr>
            ))}
            <tr className="border-b border-slate-800">
              <td className="px-3 py-2 text-slate-300">Verdict</td>
              {keys.map((k) => <td key={k} className="px-3 py-2">{result.verdicts[k]}</td>)}
              <td className="px-3 py-2" colSpan={2}>{result.verdict_consistent ? "consistent" : "differs"}</td>
            </tr>
          </tbody>
        </table>
      </section>

      {result.requirements.length > 0 && (
        <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Requirement envelope</h2>
          <table className="mt-4 w-full text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr><th className="px-3 py-2">Variable</th>
                {keys.map((k) => <th key={k} className="px-3 py-2">{k}</th>)}
                <th className="px-3 py-2">All variants</th></tr>
            </thead>
            <tbody>
              {result.requirements.map((e) => {
                const symbol = e.demand_direction === "increasing" ? "≥" : "≤";
                return (
                  <tr key={e.variable} className="border-b border-slate-800">
                    <td className="px-3 py-2 text-slate-300">{variableLabel(e.variable)}</td>
                    {keys.map((k) => (
                      <td key={k} className="px-3 py-2 font-mono">
                        {e.per_variant[k] == null ? "not reachable" : `${symbol} ${e.per_variant[k]!.toFixed(3)}`}
                      </td>
                    ))}
                    <td className="px-3 py-2 font-mono text-cyan-300">
                      {e.envelope == null ? "—" : `${symbol} ${e.envelope.toFixed(3)}`}
                      {e.unreachable_in.length > 0 && <span className="block text-xs text-amber-300">not reachable in {e.unreachable_in.join(", ")}</span>}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </section>
      )}

      {cross && (
        <>
          <CrossEvaluationChart cross={cross} />
          {cross.robust_design && (
            <section className="rounded-2xl border border-cyan-900 bg-slate-900 p-6">
              <div className="flex flex-wrap items-start justify-between gap-4">
                <div>
                  <p className="text-sm uppercase tracking-wide text-cyan-400">
                    Robust design ({cross.robust_basis === "feasible_everywhere" ? "feasible in every variant" : "least worst-case violation"})
                  </p>
                  <p className="mt-2 text-lg">
                    {cross.robust_design}: {Object.entries(cross.design_parameters[cross.robust_design])
                      .map(([k, v]) => `${variableLabel(k)} = ${v.toFixed(3)}`).join(" · ")}
                  </p>
                  <p className="mt-1 text-sm text-slate-400">
                    worst-case regret {formatNumber(cross.max_regret[cross.robust_design], 4)} ·
                    worst violation {formatNumber(cross.worst_violation[cross.robust_design], 4)} ·
                    metric {METRIC_LABELS[cross.objective_metric as MetricName] ?? cross.objective_metric}
                  </p>
                </div>
                <div className="flex flex-wrap items-center gap-3">
                  <Link
                    href={`/simulations/weather?robustness=${encodeURIComponent(study.id)}`}
                    className="rounded-lg bg-cyan-400 px-4 py-2 text-xs font-semibold text-slate-950 hover:bg-cyan-300"
                  >
                    Simulate 2h trajectory →
                  </Link>
                  <Link
                    href={`/global-analysis?robustness=${encodeURIComponent(study.id)}`}
                    className="rounded-lg border border-cyan-700 px-4 py-2 text-xs font-medium text-cyan-300 hover:bg-cyan-950"
                  >
                    Global Climate Batch →
                  </Link>
                  <SaveCandidateButton
                    baseMaterial={study.request.base.base_material}
                    parameters={cross.design_parameters[cross.robust_design]}
                    defaultName={`${study.name} (${cross.robust_design} robust)`}
                    sourceReference={`robustness study ${study.id}`}
                    buttonLabel="Save robust design"
                  />
                </div>
              </div>
            </section>
          )}
        </>
      )}
    </>
  );
}
```

### File: `frontend/src/app/robustness/new/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useMemo, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import {
  createRobustnessStudy, estimateRobustnessStudy, getCities, getOptimization, getVariantPresets, listOptimizations,
} from "@/lib/api-client";
import { HIGH_ALTITUDE_PRESSURE_THRESHOLD_M } from "@/lib/canonical-cases";
import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  withElevationPressure,
} from "@/lib/environment-assumptions";
import { OBJECTIVE_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { formatOptimizationCities } from "@/lib/simulation-comparison";
import { describeOverrides, orderedSelection } from "@/lib/robustness";
import { physicsOnlyRequest, searchModeOf } from "@/lib/surrogate-assist";
import type { OptimizationCreate, OptimizationJob } from "@/types/optimization";
import type {
  AssumptionVariant,
  RobustnessEstimate,
  RobustnessStudyCreate,
  VariantPresetCatalog,
} from "@/types/robustness";
import type { City, SkyTemperatureMethod } from "@/types/simulation";
import type { WeatherSourceId } from "@/types/weather";

export default function NewRobustnessPage() {
  return (
    <Suspense fallback={<main className="min-h-screen bg-slate-950 p-10 text-slate-400">Loading…</main>}>
      <NewRobustnessContent />
    </Suspense>
  );
}

function NewRobustnessContent() {
  const router = useRouter();
  const requested = useSearchParams().get("from");
  const [jobs, setJobs] = useState<OptimizationJob[]>([]);
  const [cities, setCities] = useState<City[]>([]);
  const [catalog, setCatalog] = useState<VariantPresetCatalog | null>(null);
  const [sourceId, setSourceId] = useState<string | null>(requested);
  const [base, setBase] = useState<OptimizationCreate | null>(null);
  const [name, setName] = useState("");
  const [selected, setSelected] = useState<string[]>([]);
  const [customVariants, setCustomVariants] = useState<AssumptionVariant[]>([]);
  const [customKey, setCustomKey] = useState("custom-variant");
  const [customLabel, setCustomLabel] = useState("Custom environmental boundary");
  const [customWeatherSource, setCustomWeatherSource] = useState<"" | WeatherSourceId>("");
  const [customSkyMethod, setCustomSkyMethod] = useState<"" | SkyTemperatureMethod>("");
  const [customMrtMethod, setCustomMrtMethod] = useState<string>("");
  const [customElevationPressure, setCustomElevationPressure] = useState<"" | "true" | "false">("");
  const [tolerance, setTolerance] = useState(0.1);
  const [crossEvaluate, setCrossEvaluate] = useState(true);
  const [estimate, setEstimate] = useState<{ key: string; data: RobustnessEstimate | null; error: string } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [convertedFromAssisted, setConvertedFromAssisted] = useState(false);

  useEffect(() => {
    let disposed = false;
    Promise.all([listOptimizations(50, 0), getVariantPresets(), getCities()])
      .then(([list, presets, cityList]) => {
        if (disposed) return;
        const standalone = list.items.filter((job) => !job.robustness_study_id);
        setJobs(standalone);
        setCities(cityList);
        setCatalog(presets);
        setSelected(presets.default_keys);
        setSourceId((current) => current ?? standalone[0]?.id ?? null);
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load");
      });
    return () => { disposed = true; };
  }, []);

  useEffect(() => {
    if (!sourceId) return;
    let disposed = false;
    getOptimization(sourceId)
      .then((detail) => {
        if (disposed) return;
        setBase(physicsOnlyRequest(detail.request));
        setConvertedFromAssisted(
          searchModeOf(detail.request) !== "physics" || detail.request.initialization === "surrogate",
        );
        setName(`${detail.name} – robustness`);
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load optimization");
      });
    return () => { disposed = true; };
  }, [sourceId]);

  const request: RobustnessStudyCreate | null = useMemo(
    () =>
      base && catalog
        ? {
            name,
            base,
            variants: [
              ...orderedSelection(catalog.presets, selected),
              ...customVariants,
            ].slice(0, 8),
            stability_tolerance_fraction: tolerance,
            cross_evaluate: crossEvaluate,
          }
        : null,
    [base, catalog, name, selected, customVariants, tolerance, crossEvaluate],
  );
  const requestKey = request ? JSON.stringify(request) : "";
  const enough = (request?.variants.length ?? 0) >= 2;

  useEffect(() => {
    if (!request || request.variants.length < 2) return;
    let disposed = false;
    const timer = window.setTimeout(() => {
      estimateRobustnessStudy(request)
        .then((data) => { if (!disposed) setEstimate({ key: requestKey, data, error: "" }); })
        .catch((caught: unknown) => {
          if (!disposed) setEstimate({ key: requestKey, data: null, error: caught instanceof Error ? caught.message : "Estimate failed" });
        });
    }, 400);
    return () => { disposed = true; window.clearTimeout(timer); };
  }, [request, requestKey]);

  const current = estimate?.key === requestKey ? estimate : null;

  function toggle(key: string) {
    setSelected((list) =>
      list.includes(key)
        ? list.filter((k) => k !== key)
        : list.length + customVariants.length >= 8
          ? list
          : [...list, key],
    );
  }

  function addCustomVariant() {
    const cleanedKey = customKey
      .trim()
      .toLowerCase()
      .replace(/[^a-z0-9\-_]+/g, "-")
      .replace(/^-+|-+$/g, "")
      .slice(0, 40);
    if (!cleanedKey || cleanedKey === "baseline") {
      setError("Custom variant key must be alphanumeric (not 'baseline').");
      return;
    }
    const existingKeys = new Set([
      ...(catalog?.presets.map((p) => p.key) ?? []),
      ...customVariants.map((v) => v.key),
    ]);
    if (existingKeys.has(cleanedKey)) {
      setError(`Variant key "${cleanedKey}" already exists.`);
      return;
    }
    if (selected.length + customVariants.length >= 8) {
      setError("A robustness study supports at most 8 variants.");
      return;
    }
    const envOverrides: Record<string, unknown> = {};
    if (customWeatherSource) envOverrides.weather_source = customWeatherSource;
    if (customSkyMethod) envOverrides.sky_temperature_method = customSkyMethod;
    if (customMrtMethod) envOverrides.mean_radiant_temperature_method = customMrtMethod;
    if (customElevationPressure) {
      envOverrides.account_for_elevation_pressure = customElevationPressure === "true";
    }
    if (Object.keys(envOverrides).length === 0) {
      setError("Select at least one environment assumption override for a custom variant.");
      return;
    }
    setError("");
    setCustomVariants((prev) => [
      ...prev,
      {
        key: cleanedKey,
        label: customLabel.trim() || cleanedKey,
        environment_overrides: envOverrides,
        person_overrides: {},
      },
    ]);
    setCustomKey(`custom-${customVariants.length + 2}`);
  }

  function removeCustomVariant(key: string) {
    setCustomVariants((prev) => prev.filter((v) => v.key !== key));
  }

  async function submit() {
    if (!request) return;
    setSubmitting(true);
    setError("");
    try {
      const study = await createRobustnessStudy(request);
      router.push(`/robustness/${study.id}`);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to create study");
      setSubmitting(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/robustness" className="hover:text-white">Robustness studies</Link> / <span className="text-slate-200">New</span>
        </nav>
        <header>
          <h1 className="text-3xl font-bold">New Assumption Robustness Study</h1>
          <p className="mt-2 max-w-4xl text-slate-400">
            The selected optimization is repeated once per variant. Variants change only environment
            assumptions or the wearer&apos;s activity; city, months, garments, variables, objective and
            constraints stay fixed. Initialization is Latin hypercube in every variant.
          </p>
        </header>

        {error && <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">Base search</h2>
          <div className="grid gap-5 md:grid-cols-2">
            <SelectField label="Optimization to repeat" value={sourceId ?? ""}
              options={jobs.length ? jobs.map((j) => ({ value: j.id, label: `${j.name} · ${formatOptimizationCities(j)} · ${j.status}` }))
                                   : [{ value: "", label: "No optimization available" }]}
              onChange={(id) => setSourceId(id || null)} />
            <label className="block">
              <span className="mb-2 block text-sm text-slate-300">Study name</span>
              <input value={name} onChange={(e) => setName(e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2" />
            </label>
          </div>
          {base && (
            <p className="mt-4 text-sm text-slate-400">
              {formatOptimizationCities(base)} · {base.year} · months {base.months.join(", ")} · {base.objective.sense}{" "}
              {OBJECTIVE_LABELS[base.objective.metric]} · variables{" "}
              {base.variables.map((v) => VARIABLE_LABELS[v.name]).join(", ")} · {base.constraints.length} constraint(s)
            </p>
          )}
          {base &&
            (() => {
              const targetIds =
                base.city_ids && base.city_ids.length > 0 ? base.city_ids : [base.city_id];
              const plateau = cities.filter(
                (c) =>
                  targetIds.includes(c.id) &&
                  c.elevation_m >= HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
              );
              const enabled = Boolean(
                base.environment_assumptions?.account_for_elevation_pressure,
              );
              if (plateau.length === 0 || enabled) return null;
              return (
                <div className="mt-3 flex flex-wrap items-center justify-between gap-3 rounded-xl border border-amber-800 bg-amber-950/40 p-3.5 text-xs text-amber-200">
                  <span>
                    Base optimization targets high-altitude plateau site(s) (
                    {plateau.map((c) => `${c.name} ${c.elevation_m} m`).join(", ")}
                    ), while baseline ISA barometric pressure correction is disabled.
                  </span>
                  <button
                    type="button"
                    onClick={() =>
                      setBase((curr) =>
                        curr
                          ? {
                              ...curr,
                              environment_assumptions: withElevationPressure(
                                curr.environment_assumptions ??
                                  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
                                true,
                              ),
                            }
                          : curr,
                      )
                    }
                    className="rounded-lg bg-amber-400 px-3 py-1.5 font-semibold text-slate-950 hover:bg-amber-300"
                  >
                    Enable Baseline ISA Elevation Pressure
                  </button>
                </div>
              );
            })()}
          {convertedFromAssisted && (
            <p className="mt-3 text-sm text-amber-300">
              The source used the surrogate. Every variant runs plain physics differential evolution from a Latin
              hypercube, because a surrogate is only valid in its own environment context (ADR 0017, ADR 0021).
            </p>
          )}
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-2 text-xl font-semibold">
            Variants ({selected.length + customVariants.length} active, 2–8)
          </h2>
          <p className="mb-4 text-sm text-slate-400">Overrides are applied on top of the base request.</p>
          <div className="space-y-2">
            {catalog?.presets.map((preset) => (
              <label key={preset.key} className="flex cursor-pointer items-start gap-3 rounded-lg border border-slate-800 bg-slate-950/50 p-3">
                <input type="checkbox" checked={selected.includes(preset.key)} onChange={() => toggle(preset.key)}
                  className="mt-1 h-4 w-4 accent-cyan-400" />
                <span>
                  <span className="block text-sm text-slate-200">{preset.label}
                    <span className="ml-2 font-mono text-xs text-slate-500">{preset.key}</span></span>
                  <span className="block font-mono text-xs text-slate-500">{describeOverrides(preset)}</span>
                </span>
              </label>
            ))}
            {customVariants.map((variant) => (
              <div
                key={variant.key}
                className="flex items-start justify-between gap-3 rounded-lg border border-cyan-800 bg-cyan-950/30 p-3"
              >
                <div>
                  <span className="block text-sm text-cyan-200">
                    {variant.label}
                    <span className="ml-2 font-mono text-xs text-cyan-400">{variant.key} (custom)</span>
                  </span>
                  <span className="block font-mono text-xs text-slate-400">
                    {describeOverrides(variant)}
                  </span>
                </div>
                <button
                  type="button"
                  onClick={() => removeCustomVariant(variant.key)}
                  className="text-xs text-red-300 underline hover:text-red-200"
                >
                  Remove
                </button>
              </div>
            ))}
          </div>

          <details className="mt-5 rounded-xl border border-slate-800 bg-slate-950/60 p-4 text-xs">
            <summary className="cursor-pointer text-sm font-semibold text-cyan-300">
              + Add custom environment assumption variant
            </summary>
            <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
              <label className="block">
                <span className="mb-1 block text-slate-300">Variant key</span>
                <input
                  value={customKey}
                  onChange={(e) => setCustomKey(e.target.value)}
                  className="w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-white"
                />
              </label>
              <label className="block sm:col-span-2">
                <span className="mb-1 block text-slate-300">Display label</span>
                <input
                  value={customLabel}
                  onChange={(e) => setCustomLabel(e.target.value)}
                  className="w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-white"
                />
              </label>
              <SelectField
                label="Weather source override"
                value={customWeatherSource}
                options={[
                  { value: "", label: "(Keep base request source)" },
                  { value: "open_meteo_era5", label: "ERA5 via Open-Meteo" },
                  { value: "nasa_power", label: "NASA POWER (MERRA-2 / CERES)" },
                  { value: "open_meteo_forecast", label: "Open-Meteo NWP Forecast" },
                ]}
                onChange={(val) => setCustomWeatherSource(val as "" | WeatherSourceId)}
              />
              <SelectField
                label="Sky longwave override"
                value={customSkyMethod}
                options={[
                  { value: "", label: "(Keep base sky model)" },
                  { value: "brutsaert_cloud", label: "Brutsaert + cloud cover" },
                  { value: "reanalysis_longwave", label: "CERES downwelling longwave (NASA POWER)" },
                  { value: "swinbank", label: "Swinbank clear sky" },
                  { value: "humidity_offset", label: "Humidity offset" },
                  { value: "fixed_offset", label: "Fixed offset" },
                ]}
                onChange={(val) => {
                  const next = val as "" | SkyTemperatureMethod;
                  setCustomSkyMethod(next);
                  if (next === "reanalysis_longwave" && !customWeatherSource) {
                    setCustomWeatherSource("nasa_power");
                  }
                }}
              />
              <SelectField
                label="Ground / MRT override"
                value={customMrtMethod}
                options={[
                  { value: "", label: "(Keep base MRT model)" },
                  { value: "ground_energy_balance", label: "Physical ground surface balance" },
                  { value: "equal_to_air", label: "Shaded (T_surround = T_air)" },
                  { value: "air_plus_solar_linear", label: "Legacy linear GHI proxy" },
                ]}
                onChange={setCustomMrtMethod}
              />
              <SelectField
                label="ISA elevation barometric pressure"
                value={customElevationPressure}
                options={[
                  { value: "", label: "(Keep base setting)" },
                  { value: "true", label: "Enabled (hypobaric scaling)" },
                  { value: "false", label: "Disabled (sea-level 101.3 kPa)" },
                ]}
                onChange={(val) => setCustomElevationPressure(val as "" | "true" | "false")}
              />
            </div>
            <button
              type="button"
              onClick={addCustomVariant}
              className="mt-4 rounded-lg border border-cyan-700 px-4 py-2 font-semibold text-cyan-300 hover:bg-cyan-950"
            >
              Append Custom Variant
            </button>
          </details>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">Analysis</h2>
          <div className="grid gap-5 md:grid-cols-2">
            <NumberField label="Stability tolerance (fraction of range)" value={tolerance} min={0.01} max={1} step={0.01}
              hint="A best parameter is stable when its spread across variants is at most this share of its range."
              onChange={setTolerance} />
            <label className="flex items-center gap-3 text-sm">
              <input type="checkbox" checked={crossEvaluate} onChange={(e) => setCrossEvaluate(e.target.checked)}
                className="h-4 w-4 accent-cyan-400" />
              Cross-evaluate every optimum under every variant (physics)
            </label>
          </div>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">Workload estimate</h2>
          {!enough ? <p className="text-sm text-amber-300">Select at least two variants.</p>
            : current?.data ? (
              <dl className="grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
                <Stat label="Variants" value={current.data.variant_count} />
                <Stat label="Optimizer simulations (max)" value={current.data.optimizer_simulation_budget} />
                <Stat label="Cross-evaluation simulations" value={current.data.cross_evaluation_simulations} />
                <Stat label="Total (max)" value={current.data.total_simulation_budget} />
              </dl>
            ) : current?.error ? <p className="text-sm text-amber-300">{current.error}</p>
            : <p className="text-sm text-slate-400">Calculating…</p>}
        </section>

        <button type="button" onClick={submit} disabled={submitting || !enough || !request || Boolean(current?.error)}
          className="rounded-xl bg-cyan-400 px-8 py-3 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50">
          {submitting ? "Submitting…" : "Start study"}
        </button>
      </div>
    </main>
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

### File: `frontend/src/app/robustness/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { listRobustnessStudies } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import { TERMINAL_ROBUSTNESS } from "@/lib/robustness";
import type { RobustnessStudy } from "@/types/robustness";

export default function RobustnessListPage() {
  const [items, setItems] = useState<RobustnessStudy[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const response = await listRobustnessStudies();
        if (disposed) return;
        setItems(response.items);
        setError("");
        if (response.items.some((s) => !TERMINAL_ROBUSTNESS.has(s.status))) timer = window.setTimeout(load, 5000);
      } catch (caught) {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load studies");
      } finally {
        if (!disposed) setLoading(false);
      }
    }
    void load();
    return () => { disposed = true; if (timer !== null) window.clearTimeout(timer); };
  }, []);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Inverse Design</p>
            <h1 className="mt-2 text-3xl font-bold">Assumption Robustness Studies</h1>
            <p className="mt-2 max-w-3xl text-slate-400">
              One material requirement search repeated under several environment and activity assumptions,
              followed by a physics cross-evaluation of every optimum under every assumption (ADR 0017).
            </p>
          </div>
          <Link href="/robustness/new" className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950">
            New study
          </Link>
        </header>

        {error && <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}

        <section className="mt-8 overflow-hidden rounded-2xl border border-slate-800">
          <table className="w-full text-left text-sm">
            <thead className="bg-slate-900 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-4">Name</th><th className="px-5 py-4">Status</th>
                <th className="px-5 py-4">Variants</th><th className="px-5 py-4">Progress</th>
                <th className="px-5 py-4">Created</th>
              </tr>
            </thead>
            <tbody>
              {items.map((s) => (
                <tr key={s.id} className="border-t border-slate-800">
                  <td className="px-5 py-4">
                    <Link href={`/robustness/${s.id}`} className="text-cyan-300 hover:underline">{s.name}</Link>
                    <p className="font-mono text-xs text-slate-500">{s.id.slice(0, 8)}</p>
                  </td>
                  <td className="px-5 py-4">{s.status}<p className="text-xs text-slate-500">{s.stage}</p></td>
                  <td className="px-5 py-4">{s.variant_count}</td>
                  <td className="px-5 py-4">{s.progress}%</td>
                  <td className="px-5 py-4 text-slate-400">{formatRelativeTime(s.created_at)}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {loading && <div className="p-10 text-center text-slate-400">Loading…</div>}
          {!loading && items.length === 0 && <div className="p-10 text-center text-slate-400">No studies yet.</div>}
        </section>
      </div>
    </main>
  );
}
```

### File: `frontend/src/app/simulations/[jobId]/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useMemo, useState } from "react";

import { HeatFluxChart } from "@/components/charts/heat-flux-chart";
import { PhysiologyChart } from "@/components/charts/physiology-chart";
import { RadiantEnvironmentChart } from "@/components/charts/radiant-environment-chart";
import { TemperatureChart } from "@/components/charts/temperature-chart";
import { ThermalComfortChart } from "@/components/charts/thermal-comfort-chart";
import { WeatherChart } from "@/components/charts/weather-chart";
import { LeaseBadge } from "@/components/global/lease-badge";
import { ExperimentalOverlayPanel } from "@/components/simulation/experimental-overlay-panel";
import { buildPairedCoolingSeries } from "@/lib/experimental-overlay";
import { ModelProvenancePanel } from "@/components/simulation/model-provenance-panel";
import { ModelQualityPanel } from "@/components/simulation/model-quality-panel";
import { WeatherQualityPanel } from "@/components/simulation/weather-quality-panel";
import { getSimulationExportUrl } from "@/lib/api-client";
import {
  DEFAULT_CORE_THRESHOLD_C,
  DEFAULT_SKIN_THRESHOLD_C,
  piecewiseExcessDegreeHours,
} from "@/lib/simulation-comparison";
import { isTerminalJobStatus, useSimulationJob } from "@/lib/use-simulation-job";
import { weatherSourceLabel } from "@/lib/weather-sources";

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

  const heatStress = useMemo(() => {
    if (!result) return null;
    const ctrlSkin = piecewiseExcessDegreeHours(
      result.control.time_series,
      "skin_temperature_c",
      DEFAULT_SKIN_THRESHOLD_C,
    );
    const rcSkin = piecewiseExcessDegreeHours(
      result.radiative_cooling.time_series,
      "skin_temperature_c",
      DEFAULT_SKIN_THRESHOLD_C,
    );
    const ctrlCore = piecewiseExcessDegreeHours(
      result.control.time_series,
      "core_temperature_c",
      DEFAULT_CORE_THRESHOLD_C,
    );
    const rcCore = piecewiseExcessDegreeHours(
      result.radiative_cooling.time_series,
      "core_temperature_c",
      DEFAULT_CORE_THRESHOLD_C,
    );
    return {
      rcSkin,
      skinAvoided: ctrlSkin - rcSkin,
      rcCore,
      coreAvoided: ctrlCore - rcCore,
    };
  }, [result]);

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
            <div role="alert" className="rounded-xl border border-red-900 bg-red-950 p-5 text-red-300">
              {error}
            </div>
          ) : (
            <p className="text-slate-400">Loading simulation job...</p>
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
          <div className="flex flex-wrap items-center gap-3">
            <Link
              href={`/simulations/weather?from=${job.id}`}
              className="rounded-lg border border-slate-700 px-4 py-2 text-sm text-slate-200 hover:bg-slate-800"
            >
              Duplicate &amp; edit
            </Link>
            <Link
              href="/simulations"
              className="rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300 hover:bg-cyan-950"
            >
              Compare in job list
            </Link>
            <span className="rounded-full border border-slate-700 px-3 py-1 text-xs text-slate-300">
              Updates via {transport === "sse" ? "server-sent events" : transport === "polling" ? "polling" : "-"}
            </span>
          </div>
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
                  {job.status === "cancelling" ? "Cancel requested..." : cancelling ? "Cancelling..." : "Cancel Job"}
                </button>
              )}
            </div>
          </div>

          <div className="mt-6 h-3 overflow-hidden rounded-full bg-slate-800">
            <div className="h-full bg-cyan-400 transition-all duration-500" style={{ width: `${progress}%` }} />
          </div>
          <div className="mt-2 flex justify-between text-sm text-slate-400">
            <span>
              {job.status}
              {(job.attempt ?? 0) > 1 ? ` · attempt ${job.attempt}` : ""}
            </span>
            <span>{progress}%</span>
          </div>

          <dl className="mt-6 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-5">
            <Field label="City" value={job.city_id} />
            <Field label="Weather Source" value={weatherSourceLabel(job.weather_source)} />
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
              <p className="text-slate-400">Loading complete simulation results...</p>
            )}
          </section>
        )}

        {result && (
          <section className="mt-10 space-y-8">
            <div className="grid gap-4 md:grid-cols-3">
              <SummaryCard
                label="final skin temperature improvement"
                value={result.summary.final_skin_temperature_improvement_c}
                unit="°C"
              />
              <SummaryCard
                label="average skin temperature improvement"
                value={result.summary.average_skin_temperature_improvement_c}
                unit="°C"
                hint={result.summary.averaging_method ?? undefined}
              />
              <SummaryCard
                label="final core temperature improvement"
                value={result.summary.final_core_temperature_improvement_c}
                unit="°C"
              />
            </div>

            {heatStress && (
              <div className="grid gap-4 md:grid-cols-4">
                <SummaryCard
                  label={`RC skin excess (> ${DEFAULT_SKIN_THRESHOLD_C} °C)`}
                  value={heatStress.rcSkin}
                  unit="°C·h"
                  hint="piecewise-linear integral"
                />
                <SummaryCard
                  label="skin excess avoided"
                  value={heatStress.skinAvoided}
                  unit="°C·h"
                  hint="control minus RC"
                />
                <SummaryCard
                  label={`RC core excess (> ${DEFAULT_CORE_THRESHOLD_C} °C)`}
                  value={heatStress.rcCore}
                  unit="°C·h"
                  hint="piecewise-linear integral"
                />
                <SummaryCard
                  label="core excess avoided"
                  value={heatStress.coreAvoided}
                  unit="°C·h"
                  hint="control minus RC"
                />
              </div>
            )}

            {result.summary.average_heat_load_reduction_w_m2 != null && (
              <div className="grid gap-4 md:grid-cols-4">
                <SummaryCard
                  label="heat-load reduction"
                  value={result.summary.average_heat_load_reduction_w_m2}
                  unit="W/m²"
                  hint="control minus RC (sensible + solar)"
                />
                {result.summary.rc_sweat_loss_g != null && (
                  <SummaryCard
                    label="RC sweat loss"
                    value={result.summary.rc_sweat_loss_g}
                    unit="g"
                    hint={
                      result.summary.sweat_loss_reduction_g != null
                        ? `${result.summary.sweat_loss_reduction_g >= 0 ? "−" : "+"}${Math.abs(result.summary.sweat_loss_reduction_g).toFixed(1)} g vs control`
                        : undefined
                    }
                  />
                )}
                {result.summary.rc_dehydration_percent != null && (
                  <SummaryCard
                    label="RC dehydration"
                    value={result.summary.rc_dehydration_percent}
                    unit="% BM"
                    hint={
                      result.summary.control_dehydration_percent != null
                        ? `control: ${result.summary.control_dehydration_percent.toFixed(2)} % BM`
                        : undefined
                    }
                  />
                )}
                {result.summary.net_comfort_benefit_degree_hours != null && (
                  <SummaryCard
                    label="net SET* comfort benefit"
                    value={result.summary.net_comfort_benefit_degree_hours}
                    unit="°C·h"
                    hint={
                      result.summary.rc_set_cold_degree_hours != null
                        ? `RC cold deficit: ${result.summary.rc_set_cold_degree_hours.toFixed(2)} °C·h`
                        : "ASHRAE [22.2, 25.6] °C band"
                    }
                  />
                )}
              </div>
            )}

            {(result.radiative_cooling.water_balance?.respiratory_water_loss_g != null ||
              result.uv_exposure != null) && (
              <div className="grid gap-4 md:grid-cols-4">
                {result.radiative_cooling.water_balance?.respiratory_water_loss_g != null && (
                  <SummaryCard
                    label="respiratory water loss"
                    value={result.radiative_cooling.water_balance.respiratory_water_loss_g}
                    unit="g"
                    hint={
                      result.radiative_cooling.water_balance.total_water_loss_g != null
                        ? `RC total water loss: ${result.radiative_cooling.water_balance.total_water_loss_g.toFixed(1)} g (${(result.radiative_cooling.water_balance.total_dehydration_percent_body_mass ?? 0).toFixed(2)} % BM)`
                        : "metabolic respiratory latent loss"
                    }
                  />
                )}
                {result.uv_exposure && (
                  <>
                    <SummaryCard
                      label="peak outdoor UV index"
                      value={result.uv_exposure.peak_uv_index}
                      unit="UVI"
                      hint={`mean ${result.uv_exposure.mean_uv_index.toFixed(2)} UVI · elev ${result.uv_exposure.elevation_m.toFixed(0)} m`}
                    />
                    <SummaryCard
                      label="ambient UV dose"
                      value={result.uv_exposure.ambient_uv_dose_sed}
                      unit="SED"
                      hint={`${result.uv_exposure.ambient_erythemal_dose_j_m2.toFixed(0)} J/m² erythemal`}
                    />
                    <SummaryCard
                      label="RC beneath-garment UV"
                      value={result.uv_exposure.radiative_cooling.skin_uv_dose_sed}
                      unit="SED"
                      hint={`UPF ${result.uv_exposure.radiative_cooling.effective_upf.toFixed(1)} (${result.uv_exposure.radiative_cooling.protection_category.replace("_", " ")})`}
                    />
                  </>
                )}
              </div>
            )}

            <div className="rounded-xl border border-amber-800 bg-amber-950/50 p-4 text-amber-200">
              <p>{result.warning}</p>
              <p className="mt-2 text-sm">{result.environment_model_note}</p>
            </div>

            <WeatherChart weather={result.weather} />
            <WeatherQualityPanel weather={result.weather} />
            <TemperatureChart result={result} />
            <ThermalComfortChart result={result} />
            <HeatFluxChart result={result} />
            <RadiantEnvironmentChart result={result} />
            <PhysiologyChart result={result} />
            <ModelQualityPanel result={result} />
            <ModelProvenancePanel result={result} />
            <ExperimentalOverlayPanel
              defaultScenarioKey="rc"
              scenarios={[
                {
                  key: "rc",
                  label: `Radiative Cooling (${result.radiative_cooling.material_name})`,
                  points: result.radiative_cooling.time_series,
                },
                {
                  key: "control",
                  label: `Control (${result.control.material_name})`,
                  points: result.control.time_series,
                },
                {
                  key: "paired_delta",
                  label: `Paired Cooling Δ (Control − RC: ${result.control.material_name} − ${result.radiative_cooling.material_name})`,
                  points: buildPairedCoolingSeries(
                    result.control.time_series,
                    result.radiative_cooling.time_series,
                  ),
                  mode: "paired_delta",
                },
              ]}
            />

            <div className="flex flex-wrap gap-3">
              <a
                href={getSimulationExportUrl(jobId, "csv")}
                className="rounded-lg bg-cyan-400 px-5 py-2 font-semibold text-slate-950 hover:bg-cyan-300"
              >
                Export Trajectory CSV
              </a>
              <a
                href={getSimulationExportUrl(jobId, "weather_csv")}
                className="rounded-lg border border-cyan-700 px-5 py-2 text-cyan-300 hover:bg-cyan-950"
              >
                Export Weather CSV
              </a>
              <a
                href={getSimulationExportUrl(jobId, "json")}
                className="rounded-lg border border-slate-700 px-5 py-2 hover:bg-slate-800"
              >
                Export Full JSON
              </a>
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
    <div role="alert" className="mt-5 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
      {children}
    </div>
  );
}

function SummaryCard({
  label,
  value,
  unit,
  hint,
}: {
  label: string;
  value: number;
  unit: string;
  hint?: string;
}) {
  return (
    <article className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
      <p className="text-sm text-slate-400">{label}</p>
      <p className="mt-2 text-3xl font-bold text-cyan-300">
        {value.toFixed(3)}
        <span className="ml-1 text-base font-normal">{unit}</span>
      </p>
      {hint && <p className="mt-1 font-mono text-xs text-slate-500">{hint}</p>}
    </article>
  );
}

```

### File: `frontend/src/app/simulations/compare/page.tsx`
```tsx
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

```

### File: `frontend/src/app/simulations/new/page.tsx`
```tsx
"use client";

import { type FormEvent, useState } from "react";

import { HeatFluxChart } from "@/components/charts/heat-flux-chart";
import { PhysiologyChart } from "@/components/charts/physiology-chart";
import { RadiantEnvironmentChart } from "@/components/charts/radiant-environment-chart";
import { TemperatureChart } from "@/components/charts/temperature-chart";
import { ThermalComfortChart } from "@/components/charts/thermal-comfort-chart";
import { NumberField } from "@/components/forms/number-field";
import { EnvironmentInputFields } from "@/components/simulation/environment-input-fields";
import { ExperimentalOverlayPanel } from "@/components/simulation/experimental-overlay-panel";
import { buildPairedCoolingSeries } from "@/lib/experimental-overlay";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { ModelProvenancePanel } from "@/components/simulation/model-provenance-panel";
import { ModelQualityPanel } from "@/components/simulation/model-quality-panel";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import { runSimulation } from "@/lib/api-client";
import {
  simulationResponseToCsv,
  triggerTextDownload,
} from "@/lib/client-export";
import type { SimulationRequest, SimulationResponse } from "@/types/simulation";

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
    ground_albedo: 0.2,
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
            temperature, SET* thermal comfort, cumulative exceedance, heat flux
            components and thermoregulatory response.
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
                durationMinutes={request.duration_minutes}
                onChange={(person) => setRequest({ ...request, person })}
                onDurationChange={(duration_minutes) =>
                  setRequest((prev) => ({ ...prev, duration_minutes }))
                }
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
            <ThermalComfortChart result={result} />
            <PhysiologyChart result={result} />
            <HeatFluxChart result={result} />
            <RadiantEnvironmentChart result={result} />
            <ModelQualityPanel result={result} />
            <ModelProvenancePanel result={result} />
            <ExperimentalOverlayPanel
              defaultScenarioKey="rc"
              scenarios={[
                {
                  key: "rc",
                  label: `Radiative Cooling (${result.radiative_cooling.material_name})`,
                  points: result.radiative_cooling.time_series,
                },
                {
                  key: "control",
                  label: `Control (${result.control.material_name})`,
                  points: result.control.time_series,
                },
                {
                  key: "paired_delta",
                  label: `Paired Cooling Δ (Control − RC: ${result.control.material_name} − ${result.radiative_cooling.material_name})`,
                  points: buildPairedCoolingSeries(
                    result.control.time_series,
                    result.radiative_cooling.time_series,
                  ),
                  mode: "paired_delta",
                },
              ]}
            />

            <div className="flex flex-wrap gap-3">
              <button
                type="button"
                onClick={() =>
                  triggerTextDownload(
                    `constant-simulation-${result.city.toLowerCase()}.csv`,
                    simulationResponseToCsv(result),
                    "text/csv;charset=utf-8",
                  )
                }
                className="rounded-lg bg-cyan-400 px-5 py-2 font-semibold text-slate-950"
              >
                Export CSV
              </button>
              <button
                type="button"
                onClick={() =>
                  triggerTextDownload(
                    `constant-simulation-${result.city.toLowerCase()}.json`,
                    JSON.stringify(result, null, 2),
                    "application/json;charset=utf-8",
                  )
                }
                className="rounded-lg border border-slate-700 px-5 py-2 text-slate-200 hover:bg-slate-800"
              >
                Export JSON
              </button>
            </div>
          </section>
        )}
      </div>
    </main>
  );
}

function SummaryCards({ result }: { result: SimulationResponse }) {
  const rcLast =
    result.radiative_cooling.time_series[
      result.radiative_cooling.time_series.length - 1
    ];
  const ctrlLast =
    result.control.time_series[result.control.time_series.length - 1];
  const setImprovement =
    rcLast?.set_temperature_c != null && ctrlLast?.set_temperature_c != null
      ? ctrlLast.set_temperature_c - rcLast.set_temperature_c
      : null;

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
      label:
        setImprovement != null
          ? "Final SET* Comfort Improvement"
          : "RC Final Skin Temperature",
      value:
        setImprovement ?? result.radiative_cooling.final_skin_temperature_c,
    },
  ];

  const stage32Cards =
    result.summary.average_heat_load_reduction_w_m2 != null
      ? [
          {
            label: "Mean Heat-Load Reduction",
            value: result.summary.average_heat_load_reduction_w_m2,
            unit: "W/m²",
            digits: 1,
          },
          ...(result.summary.rc_sweat_loss_g != null
            ? [
                {
                  label: "RC Regulatory Sweat Loss",
                  value: result.summary.rc_sweat_loss_g,
                  unit: "g",
                  digits: 1,
                },
              ]
            : []),
          ...(result.summary.rc_dehydration_percent != null
            ? [
                {
                  label: "RC Body-Mass Dehydration",
                  value: result.summary.rc_dehydration_percent,
                  unit: "% BM",
                  digits: 2,
                },
              ]
            : []),
          ...(result.summary.net_comfort_benefit_degree_hours != null
            ? [
                {
                  label: "Net SET* Comfort Benefit",
                  value: result.summary.net_comfort_benefit_degree_hours,
                  unit: "°C·h",
                  digits: 2,
                },
              ]
            : []),
        ]
      : [];

  return (
    <div className="space-y-4">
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

      {stage32Cards.length > 0 && (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {stage32Cards.map((card) => (
            <div
              key={card.label}
              className="rounded-2xl border border-slate-800 bg-slate-900 p-5"
            >
              <p className="text-sm text-slate-400">{card.label}</p>
              <p className="mt-2 text-2xl font-bold text-emerald-300">
                {card.value.toFixed(card.digits)}
                <span className="ml-1 text-sm font-normal text-slate-300">
                  {card.unit}
                </span>
              </p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

```

### File: `frontend/src/app/simulations/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";

import { getSimulationJobs } from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import {
  MAX_COMPARED_SIMULATIONS,
  MIN_COMPARED_SIMULATIONS,
  toggleComparedJobId,
} from "@/lib/simulation-comparison";
import { weatherSourceLabel } from "@/lib/weather-sources";
import type { SimulationJob } from "@/types/simulation";

export default function SimulationJobsPage() {
  const [jobs, setJobs] = useState<SimulationJob[]>([]);
  const [selectedIds, setSelectedIds] = useState<string[]>([]);
  const [cityFilter, setCityFilter] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;

    async function loadJobs() {
      try {
        const response = await getSimulationJobs(50, 0);
        if (!disposed) {
          setJobs(response.items);
          setError("");
        }
      } catch (caught) {
        if (!disposed) {
          setError(caught instanceof Error ? caught.message : "Unable to load jobs");
        }
      } finally {
        if (!disposed) setLoading(false);
      }
    }

    void loadJobs();
    const timer = window.setInterval(loadJobs, 5000);
    return () => {
      disposed = true;
      window.clearInterval(timer);
    };
  }, []);

  const cities = useMemo(
    () => Array.from(new Set(jobs.map((j) => j.city_id))).sort(),
    [jobs],
  );

  const visibleJobs = useMemo(
    () => (cityFilter ? jobs.filter((j) => j.city_id === cityFilter) : jobs),
    [jobs, cityFilter],
  );

  const canCompare = selectedIds.length >= MIN_COMPARED_SIMULATIONS;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Simulation Jobs</p>
            <h1 className="mt-2 text-3xl font-bold">Transient Simulation Jobs</h1>
            <p className="mt-1 text-sm text-slate-400">
              Select {MIN_COMPARED_SIMULATIONS}-{MAX_COMPARED_SIMULATIONS} completed runs to compare
              multiple materials, cities, seasons, or weather sources side by side.
            </p>
          </div>

          <div className="flex flex-wrap items-center gap-3">
            <select
              value={cityFilter}
              onChange={(e) => setCityFilter(e.target.value)}
              className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-slate-200"
            >
              <option value="">All cities</option>
              {cities.map((c) => (
                <option key={c} value={c}>
                  {c}
                </option>
              ))}
            </select>

            {selectedIds.length > 0 && (
              <button
                type="button"
                onClick={() => setSelectedIds([])}
                className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-300 hover:bg-slate-800"
              >
                Clear ({selectedIds.length})
              </button>
            )}

            {canCompare ? (
              <Link
                href={`/simulations/compare?ids=${selectedIds.join(",")}`}
                className="rounded-lg border border-cyan-600 bg-cyan-950 px-5 py-2.5 font-semibold text-cyan-300 hover:bg-cyan-900"
              >
                Compare Selected ({selectedIds.length})
              </Link>
            ) : (
              <span className="rounded-lg border border-slate-800 px-4 py-2.5 text-sm text-slate-500">
                Compare ({selectedIds.length}/{MIN_COMPARED_SIMULATIONS}+)
              </span>
            )}

            <Link
              href="/simulations/weather"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950"
            >
              New Simulation
            </Link>
          </div>
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="mt-8 overflow-x-auto rounded-2xl border border-slate-800">
          <table className="w-full min-w-[64rem] text-left text-sm">
            <thead className="bg-slate-900 text-slate-400">
              <tr>
                <th className="px-4 py-4">Compare</th>
                <th className="px-4 py-4">Job</th>
                <th className="px-4 py-4">City &amp; Window</th>
                <th className="px-4 py-4">RC Garment</th>
                <th className="px-4 py-4">Weather Source</th>
                <th className="px-4 py-4">Mean Skin Cooling</th>
                <th className="px-4 py-4">Status</th>
                <th className="px-4 py-4">Actions</th>
              </tr>
            </thead>

            <tbody>
              {visibleJobs.map((job) => {
                const checked = selectedIds.includes(job.id);
                const disabled =
                  job.status !== "completed" ||
                  (!checked && selectedIds.length >= MAX_COMPARED_SIMULATIONS);
                const meanCooling = job.summary?.average_skin_temperature_improvement_c;

                return (
                  <tr key={job.id} className="border-t border-slate-800">
                    <td className="px-4 py-4">
                      <input
                        type="checkbox"
                        aria-label={`Select job ${job.id}`}
                        checked={checked}
                        disabled={disabled}
                        onChange={() =>
                          setSelectedIds((prev) => toggleComparedJobId(prev, job.id))
                        }
                        className="h-4 w-4 accent-cyan-400 disabled:opacity-40"
                      />
                    </td>

                    <td className="px-4 py-4">
                      <Link
                        href={`/simulations/${job.id}`}
                        className="font-mono font-medium text-cyan-300 hover:underline"
                      >
                        {job.id.slice(0, 8)}
                      </Link>
                      <p className="mt-0.5 text-xs text-slate-500">
                        {new Date(job.created_at).toLocaleString()}
                      </p>
                    </td>

                    <td className="px-4 py-4">
                      <span className="font-medium text-slate-200">{job.city_id}</span>
                      {job.start_time_local && (
                        <p className="mt-0.5 font-mono text-xs text-slate-400">
                          {job.start_time_local.slice(0, 16).replace("T", " ")}
                          {job.duration_minutes ? ` · ${job.duration_minutes} min` : ""}
                        </p>
                      )}
                    </td>

                    <td className="px-4 py-4 text-slate-200">
                      {job.rc_material_name ?? "-"}
                    </td>

                    <td className="px-4 py-4">
                      <span className="rounded-full border border-slate-700 px-2.5 py-0.5 text-xs text-slate-300">
                        {job.weather_source === "nasa_power"
                          ? "NASA POWER"
                          : weatherSourceLabel(job.weather_source).split(" ")[0]}
                      </span>
                    </td>

                    <td className="px-4 py-4 font-mono text-cyan-300">
                      {meanCooling != null ? `${formatNumber(meanCooling, 3)} °C` : "-"}
                    </td>

                    <td className="px-4 py-4">
                      <StatusBadge status={job.status} />
                    </td>

                    <td className="px-4 py-4">
                      <Link
                        href={`/simulations/weather?from=${job.id}`}
                        className="text-xs text-slate-300 underline hover:text-cyan-300"
                      >
                        Duplicate &amp; edit
                      </Link>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>

          {loading && (
            <div className="p-10 text-center text-slate-400">Loading...</div>
          )}
        </section>
      </div>
    </main>
  );
}

function StatusBadge({ status }: { status: string }) {
  const colors: Record<string, string> = {
    completed: "bg-emerald-950 text-emerald-300",
    running: "bg-cyan-950 text-cyan-300",
    queued: "bg-amber-950 text-amber-300",
    failed: "bg-red-950 text-red-300",
    cancelled: "bg-slate-800 text-slate-300",
  };

  return (
    <span
      className={`rounded-full px-3 py-1 text-xs font-medium ${
        colors[status] ?? "bg-slate-800 text-slate-300"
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

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { type FormEvent, Suspense, useEffect, useMemo, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { EnvironmentAssumptionsFields } from "@/components/simulation/environment-assumptions-fields";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import {
  createSimulationJob,
  createSimulationJobBatch,
  getCities,
  getMaterialPresets,
  getOptimization,
  getRobustnessStudy,
  getScreening,
  getSimulationJob,
  getSurrogateModelContext,
} from "@/lib/api-client";
import {
  HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
  applyWeatherCanonicalCase,
} from "@/lib/canonical-cases";
import { getDefaultSimulationDateTime } from "@/lib/date-defaults";
import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  withElevationPressure,
} from "@/lib/environment-assumptions";
import {
  MAX_COMPARED_SIMULATIONS,
  MIN_COMPARED_SIMULATIONS,
  effectiveOptimizationCityIds,
  formatOptimizationCities,
  materialPresetToInput,
  optimizationToWeatherSimulationRequest,
  robustnessToWeatherSimulationRequest,
  screeningToWeatherSimulationRequest,
  surrogateSweepToWeatherSimulationRequest,
  toDateTimeLocalInput,
} from "@/lib/simulation-comparison";
import { isTerminalJobStatus } from "@/lib/use-simulation-job";
import type { MaterialPresetItem } from "@/types/material";
import type {
  City,
  SimulationJob,
  WeatherSimulationRequest,
} from "@/types/simulation";

type SubmissionMode = "single" | "batch_cities" | "batch_seasons" | "batch_materials";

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

function buildFourSeasons(baseStartTime: string): string[] {
  const yearMatch = /^(\d{4})/.exec(baseStartTime);
  const timeMatch = /T(\d{2}:\d{2})/.exec(baseStartTime);
  const year = yearMatch ? yearMatch[1] : "2025";
  const hhmm = timeMatch ? timeMatch[1] : "12:00";
  return [
    `${year}-01-15T${hhmm}`,
    `${year}-04-15T${hhmm}`,
    `${year}-07-15T${hhmm}`,
    `${year}-10-15T${hhmm}`,
  ];
}

export default function WeatherSimulationPage() {
  return (
    <Suspense
      fallback={
        <main className="min-h-screen bg-slate-950 p-10 text-slate-400">
          Loading simulation form...
        </main>
      }
    >
      <WeatherSimulationForm />
    </Suspense>
  );
}

function WeatherSimulationForm() {
  const router = useRouter();
  const searchParams = useSearchParams();
  const canonicalCase = searchParams.get("case");
  const fromJobId = searchParams.get("from");
  const fromOptimizationId = searchParams.get("optimization");
  const fromSurrogateModelId = searchParams.get("surrogate_model");
  const fromScreeningId = searchParams.get("screening");
  const fromRobustnessId = searchParams.get("robustness");
  const paramCity = searchParams.get("city");
  const paramDate = searchParams.get("date");
  const paramJson = searchParams.get("params");
  const paramName = searchParams.get("name");
  const paramRho = searchParams.get("rho");
  const paramEps = searchParams.get("eps");
  const paramClo = searchParams.get("clo");
  const paramRe = searchParams.get("re");
  const paramTauSol = searchParams.get("tau_sol");
  const paramTauIr = searchParams.get("tau_ir");
  const paramEpsW = searchParams.get("eps_w");
  const paramEpsG = searchParams.get("eps_g");

  const [mode, setMode] = useState<SubmissionMode>("single");
  const [cities, setCities] = useState<City[]>([]);
  const [presets, setPresets] = useState<MaterialPresetItem[]>([]);
  const [request, setRequest] = useState<WeatherSimulationRequest>(initialRequest);

  const [batchCities, setBatchCities] = useState<string[]>([
    "dubai",
    "guangzhou",
    "phoenix",
    "singapore",
  ]);
  const [batchSeasons, setBatchSeasons] = useState<string[]>(() =>
    buildFourSeasons(initialRequest.start_time_local),
  );
  const [batchPresetSlugs, setBatchPresetSlugs] = useState<string[]>([
    "conventional-white-cotton",
    "nanope-ir-transparent",
    "tio2-pla-ptfe-metafabric",
    "selective-mir-window-emitter",
  ]);
  const [batchJobs, setBatchJobs] = useState<SimulationJob[] | null>(null);

  const [prefillBanner, setPrefillBanner] = useState("");
  const [loadingCities, setLoadingCities] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let cancelled = false;

    async function loadInitialData() {
      try {
        const [cityList, presetList] = await Promise.all([
          getCities(),
          getMaterialPresets().catch(() => [] as MaterialPresetItem[]),
        ]);
        if (!cancelled) {
          setCities(cityList);
          setPresets(presetList);
        }

        if (canonicalCase) {
          const applied = applyWeatherCanonicalCase(initialRequest, canonicalCase, {
            city: paramCity,
            name: paramName,
            rho: paramRho,
            eps: paramEps,
            clo: paramClo,
            re: paramRe,
            tau_sol: paramTauSol,
            tau_ir: paramTauIr,
            eps_w: paramEpsW,
            eps_g: paramEpsG,
          });
          if (!cancelled && applied) {
            setMode(applied.mode);
            if (applied.batchCities) setBatchCities(applied.batchCities);
            setRequest(applied.request);
            setPrefillBanner(applied.banner);
          }
        } else if (fromJobId) {
          const sourceJob = await getSimulationJob(fromJobId);
          if (!cancelled) {
            setRequest({
              ...sourceJob.request,
              start_time_local: toDateTimeLocalInput(sourceJob.request.start_time_local),
              environment_assumptions:
                sourceJob.request.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS,
            });
            setPrefillBanner(
              `Pre-filled from simulation job ${fromJobId.slice(0, 8)} (${sourceJob.city_id}). Adjust any material, city, or date to compare.`,
            );
          }
        } else if (fromOptimizationId) {
          const opt = await getOptimization(fromOptimizationId);
          const derived = optimizationToWeatherSimulationRequest(opt);
          if (!cancelled && derived) {
            const targetCities = effectiveOptimizationCityIds(opt.request);
            if (targetCities.length >= MIN_COMPARED_SIMULATIONS) {
              setMode("batch_cities");
              setBatchCities(targetCities.slice(0, MAX_COMPARED_SIMULATIONS));
            }
            setRequest({
              ...derived,
              environment_assumptions:
                derived.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS,
            });
            setPrefillBanner(
              `Pre-filled from inverse-design optimum "${opt.name}" (${formatOptimizationCities(opt.request)}). Submit to verify its 2-hour transient curves.`,
            );
          }
        } else if (fromSurrogateModelId) {
          const ctx = await getSurrogateModelContext(fromSurrogateModelId);
          let parsedParams: Record<string, number> = {};
          if (paramJson) {
            try {
              parsedParams = JSON.parse(paramJson) as Record<string, number>;
            } catch {
              parsedParams = {};
            }
          }
          const derived = surrogateSweepToWeatherSimulationRequest(ctx, {
            cityId: paramCity,
            sampleDate: paramDate,
            parameters: parsedParams,
          });
          if (!cancelled) {
            setRequest({
              ...derived,
              environment_assumptions:
                derived.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS,
            });
            setPrefillBanner(
              `Closed-loop handoff from ML Quick Sweep (${ctx.name}, ${derived.city_id}). Submit to confirm full 2-hour transient physics trajectories.`,
            );
          }
        } else if (fromScreeningId) {
          const scr = await getScreening(fromScreeningId);
          if (scr.model_id) {
            const ctx = await getSurrogateModelContext(scr.model_id);
            const derived = screeningToWeatherSimulationRequest(scr, ctx);
            if (!cancelled && derived) {
              setRequest({
                ...derived,
                environment_assumptions:
                  derived.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS,
              });
              setPrefillBanner(
                `Closed-loop handoff from Screening "${scr.name}" (physics rank-1 recommended candidate).`,
              );
            }
          }
        } else if (fromRobustnessId) {
          const study = await getRobustnessStudy(fromRobustnessId);
          const derived = robustnessToWeatherSimulationRequest(study);
          if (!cancelled && derived) {
            const targetCities = effectiveOptimizationCityIds(study.request.base);
            if (targetCities.length >= MIN_COMPARED_SIMULATIONS) {
              setMode("batch_cities");
              setBatchCities(targetCities.slice(0, MAX_COMPARED_SIMULATIONS));
            }
            setRequest({
              ...derived,
              environment_assumptions:
                derived.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS,
            });
            setPrefillBanner(
              `Closed-loop handoff from Robustness Study "${study.name}" (${formatOptimizationCities(study.request.base)} · ${derived.rc_material.name}).`,
            );
          }
        }
      } catch (caughtError) {
        if (!cancelled) {
          setError(
            caughtError instanceof Error
              ? caughtError.message
              : "Unable to load initial configuration",
          );
        }
      } finally {
        if (!cancelled) setLoadingCities(false);
      }
    }

    void loadInitialData();
    return () => {
      cancelled = true;
    };
  }, [
    canonicalCase,
    fromJobId,
    fromOptimizationId,
    fromSurrogateModelId,
    fromScreeningId,
    fromRobustnessId,
    paramCity,
    paramDate,
    paramJson,
    paramName,
    paramRho,
    paramEps,
    paramClo,
    paramRe,
    paramTauSol,
    paramTauIr,
    paramEpsW,
    paramEpsG,
  ]);

  useEffect(() => {
    if (!batchJobs || batchJobs.every((j) => isTerminalJobStatus(j.status))) {
      return;
    }
    let disposed = false;
    const timer = window.setTimeout(() => {
      Promise.all(batchJobs.map((j) => getSimulationJob(j.id)))
        .then((updated) => {
          if (!disposed) setBatchJobs(updated);
        })
        .catch(() => {
          // Keep existing snapshot on transient poll hiccup
        });
    }, 1500);
    return () => {
      disposed = true;
      window.clearTimeout(timer);
    };
  }, [batchJobs]);

  const highAltitudeCities = useMemo(() => {
    const activeIds = mode === "batch_cities" ? batchCities : [request.city_id];
    return cities.filter(
      (c) =>
        activeIds.includes(c.id) &&
        c.elevation_m >= HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
    );
  }, [cities, mode, batchCities, request.city_id]);

  const elevationPressureEnabled = Boolean(
    request.environment_assumptions?.account_for_elevation_pressure,
  );

  function toggleBatchItem(list: string[], item: string, setter: (v: string[]) => void) {
    if (list.includes(item)) {
      setter(list.filter((x) => x !== item));
      return;
    }
    if (list.length >= MAX_COMPARED_SIMULATIONS) return;
    setter([...list, item]);
  }

  function buildBatchRequests(): WeatherSimulationRequest[] {
    if (mode === "batch_cities") {
      return batchCities.map((cityId) => ({ ...request, city_id: cityId }));
    }
    if (mode === "batch_seasons") {
      return batchSeasons.filter(Boolean).map((dt) => ({ ...request, start_time_local: dt }));
    }
    const chosenPresets = batchPresetSlugs
      .map((slug) => presets.find((p) => p.slug === slug))
      .filter((p): p is MaterialPresetItem => p !== undefined);
    return chosenPresets.map((preset) => ({
      ...request,
      rc_material: materialPresetToInput(preset),
    }));
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (submitting) return;

    setSubmitting(true);
    setError("");

    try {
      if (mode === "single") {
        const job = await createSimulationJob(request);
        router.push(`/simulations/${job.id}`);
        return;
      }

      const requests = buildBatchRequests();
      if (
        requests.length < MIN_COMPARED_SIMULATIONS ||
        requests.length > MAX_COMPARED_SIMULATIONS
      ) {
        throw new Error(
          `Select between ${MIN_COMPARED_SIMULATIONS} and ${MAX_COMPARED_SIMULATIONS} variations for batch comparison.`,
        );
      }
      const submitted = await createSimulationJobBatch(requests);
      setBatchJobs(submitted.jobs);
      setSubmitting(false);
    } catch (caughtError) {
      setError(
        caughtError instanceof Error
          ? caughtError.message
          : "Unable to create simulation job",
      );
      setSubmitting(false);
    }
  }

  const allBatchCompleted =
    batchJobs !== null &&
    batchJobs.length >= MIN_COMPARED_SIMULATIONS &&
    batchJobs.every((j) => j.status === "completed");

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl px-6 py-10">
        <header>
          <p className="text-sm font-medium text-cyan-400">
            Weather-Driven Transient Simulation
          </p>
          <h1 className="mt-2 text-3xl font-bold">
            Historical &amp; Near-Real-Time Weather Simulation
          </h1>
          <p className="mt-3 max-w-3xl text-slate-400">
            Run a single exposure or dispatch a coordinated 2–6 run comparison matrix
            across cities, seasons, or literature radiative-cooling materials using ERA5,
            NASA POWER, or near-real-time Open-Meteo Forecast data.
          </p>
        </header>

        {prefillBanner && (
          <div className="mt-6 rounded-xl border border-cyan-800 bg-cyan-950/40 p-4 text-sm text-cyan-200">
            {prefillBanner}
          </div>
        )}

        {highAltitudeCities.length > 0 && !elevationPressureEnabled && (
          <div className="mt-4 flex flex-wrap items-center justify-between gap-3 rounded-xl border border-amber-800 bg-amber-950/40 p-4 text-sm text-amber-200">
            <span>
              High-altitude site selected (
              {highAltitudeCities
                .map((c) => `${c.name} ${c.elevation_m} m`)
                .join(", ")}
              ): ISA barometric pressure correction is currently unchecked (sea-level
              101.3 kPa).
            </span>
            <button
              type="button"
              onClick={() =>
                setRequest((current) => ({
                  ...current,
                  environment_assumptions: withElevationPressure(
                    current.environment_assumptions ??
                      DEFAULT_ENVIRONMENT_ASSUMPTIONS,
                    true,
                  ),
                }))
              }
              className="rounded-lg bg-amber-400 px-3.5 py-1.5 text-xs font-semibold text-slate-950 hover:bg-amber-300"
            >
              Enable ISA Elevation Pressure
            </button>
          </div>
        )}

        <div className="mt-6 flex flex-wrap gap-2 rounded-xl border border-slate-800 bg-slate-900 p-2 text-sm">
          {(
            [
              ["single", "Single Run"],
              ["batch_cities", "Batch: Multi-City (2–6)"],
              ["batch_seasons", "Batch: Multi-Season (2–6)"],
              ["batch_materials", "Batch: Multi-Material (2–6)"],
            ] as [SubmissionMode, string][]
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => {
                setMode(key);
                setBatchJobs(null);
              }}
              className={`rounded-lg px-4 py-2 font-medium transition ${
                mode === key
                  ? "bg-cyan-400 text-slate-950"
                  : "text-slate-300 hover:bg-slate-800"
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {batchJobs && (
          <section className="mt-6 rounded-2xl border border-cyan-800 bg-slate-900 p-6">
            <div className="flex flex-wrap items-center justify-between gap-4">
              <div>
                <h2 className="text-lg font-semibold text-cyan-300">
                  Batch Matrix Dispatched ({batchJobs.length} simulation jobs)
                </h2>
                <p className="mt-1 text-xs text-slate-400">
                  {allBatchCompleted
                    ? "All runs completed. Open the side-by-side overlay dashboard to compare trajectories and export tables."
                    : "Executing physics runs asynchronously via Celery..."}
                </p>
              </div>
              {allBatchCompleted && (
                <Link
                  href={`/simulations/compare?ids=${batchJobs.map((j) => j.id).join(",")}`}
                  className="rounded-xl bg-cyan-400 px-5 py-2.5 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
                >
                  Open Multi-Run Overlay Comparison →
                </Link>
              )}
            </div>
            <div className="mt-4 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
              {batchJobs.map((j) => (
                <Link
                  key={j.id}
                  href={`/simulations/${j.id}`}
                  className="rounded-xl border border-slate-800 bg-slate-950 p-3 text-xs hover:border-slate-700"
                >
                  <div className="flex justify-between font-medium">
                    <span className="text-slate-200">{j.city_id}</span>
                    <span
                      className={
                        j.status === "completed"
                          ? "text-emerald-300"
                          : j.status === "failed"
                            ? "text-red-300"
                            : "text-cyan-300"
                      }
                    >
                      {j.status} ({j.progress}%)
                    </span>
                  </div>
                  <p className="mt-1 truncate text-slate-400">
                    {j.rc_material_name ?? "RC Garment"} ·{" "}
                    {j.start_time_local?.slice(0, 16).replace("T", " ") ?? ""}
                  </p>
                </Link>
              ))}
            </div>
          </section>
        )}

        <form
          onSubmit={handleSubmit}
          className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6"
        >
          {mode === "batch_cities" && (
            <section className="mb-6 rounded-xl border border-cyan-900/60 bg-slate-950/70 p-4">
              <p className="text-sm font-semibold text-cyan-300">
                Select 2 to 6 cities ({batchCities.length} selected)
              </p>
              <div className="mt-3 flex flex-wrap gap-2">
                {cities.map((c) => {
                  const active = batchCities.includes(c.id);
                  return (
                    <button
                      key={c.id}
                      type="button"
                      onClick={() => toggleBatchItem(batchCities, c.id, setBatchCities)}
                      className={`rounded-full border px-3 py-1 text-xs transition ${
                        active
                          ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                          : "border-slate-700 text-slate-400 hover:border-slate-500"
                      }`}
                    >
                      {c.name} ({c.climate_type})
                    </button>
                  );
                })}
              </div>
            </section>
          )}

          {mode === "batch_seasons" && (
            <section className="mb-6 rounded-xl border border-cyan-900/60 bg-slate-950/70 p-4">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <p className="text-sm font-semibold text-cyan-300">
                  Configure 2 to 6 seasonal start times ({batchSeasons.length} configured)
                </p>
                <div className="flex gap-2">
                  <button
                    type="button"
                    onClick={() =>
                      setBatchSeasons(buildFourSeasons(request.start_time_local))
                    }
                    className="rounded-lg border border-cyan-800 px-3 py-1 text-xs text-cyan-300 hover:bg-cyan-950"
                  >
                    Fill 4 Seasons (Jan / Apr / Jul / Oct)
                  </button>
                  {batchSeasons.length < MAX_COMPARED_SIMULATIONS && (
                    <button
                      type="button"
                      onClick={() =>
                        setBatchSeasons([...batchSeasons, request.start_time_local])
                      }
                      className="rounded-lg border border-slate-700 px-3 py-1 text-xs text-slate-300"
                    >
                      + Add slot
                    </button>
                  )}
                </div>
              </div>
              <div className="mt-3 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                {batchSeasons.map((dt, idx) => (
                  <div key={idx} className="flex items-center gap-2">
                    <input
                      type="datetime-local"
                      value={dt}
                      onChange={(e) => {
                        const copy = [...batchSeasons];
                        copy[idx] = e.target.value;
                        setBatchSeasons(copy);
                      }}
                      className="flex-1 rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-xs"
                    />
                    {batchSeasons.length > MIN_COMPARED_SIMULATIONS && (
                      <button
                        type="button"
                        onClick={() =>
                          setBatchSeasons(batchSeasons.filter((_, i) => i !== idx))
                        }
                        className="text-xs text-red-300 hover:underline"
                      >
                        Remove
                      </button>
                    )}
                  </div>
                ))}
              </div>
            </section>
          )}

          {mode === "batch_materials" && (
            <section className="mb-6 rounded-xl border border-cyan-900/60 bg-slate-950/70 p-4">
              <p className="text-sm font-semibold text-cyan-300">
                Select 2 to 6 literature candidate textiles ({batchPresetSlugs.length} selected)
              </p>
              <div className="mt-3 grid gap-2 sm:grid-cols-2">
                {presets.map((p) => {
                  const active = batchPresetSlugs.includes(p.slug);
                  return (
                    <button
                      key={p.slug}
                      type="button"
                      onClick={() =>
                        toggleBatchItem(batchPresetSlugs, p.slug, setBatchPresetSlugs)
                      }
                      className={`rounded-xl border p-3 text-left text-xs transition ${
                        active
                          ? "border-cyan-400 bg-cyan-950/60 text-cyan-100"
                          : "border-slate-800 bg-slate-900 text-slate-400 hover:border-slate-700"
                      }`}
                    >
                      <span className="font-semibold">{p.name}</span>
                      <span className="mt-1 block font-mono text-[11px] text-slate-400">
                        ρ={p.initial_version.solar_reflectance} · ε=
                        {p.initial_version.infrared_emissivity} · clo=
                        {p.initial_version.clothing_insulation_clo}
                      </span>
                    </button>
                  );
                })}
              </div>
            </section>
          )}

          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <label className="block">
              <span className="mb-2 block text-sm text-slate-300">
                {mode === "batch_cities" ? "Reference City" : "City"}
              </span>
              <select
                value={request.city_id}
                disabled={loadingCities || submitting || mode === "batch_cities"}
                onChange={(event) => {
                  setRequest((current) => ({
                    ...current,
                    city_id: event.target.value,
                  }));
                }}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50"
              >
                {loadingCities && <option value="">Loading cities...</option>}
                {!loadingCities && cities.length === 0 && (
                  <option value="">No available cities</option>
                )}
                {cities.map((city) => (
                  <option key={city.id} value={city.id}>
                    {city.name} · {city.climate_type}
                  </option>
                ))}
              </select>
            </label>

            <label className="block">
              <span className="mb-2 block text-sm text-slate-300">
                {mode === "batch_seasons" ? "Reference Start Time" : "Local Start Time"}
              </span>
              <input
                type="datetime-local"
                required
                value={request.start_time_local}
                disabled={submitting || mode === "batch_seasons"}
                onChange={(event) => {
                  setRequest((current) => ({
                    ...current,
                    start_time_local: event.target.value,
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
                value={request.duration_minutes}
                disabled={submitting}
                onChange={(event) => {
                  setRequest((current) => ({
                    ...current,
                    duration_minutes: Number(event.target.value),
                  }));
                }}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 outline-none focus:border-cyan-500 disabled:cursor-not-allowed disabled:opacity-50"
              />
            </label>

            <NumberField
              label="Output Interval"
              suffix="min"
              value={request.output_interval_minutes}
              min={1}
              max={60}
              step={1}
              disabled={submitting}
              onChange={(value) =>
                setRequest((current) => ({ ...current, output_interval_minutes: value }))
              }
            />
          </div>

          <section className="mt-8 rounded-xl border border-slate-800 bg-slate-950/50 p-5">
            <h2 className="text-lg font-semibold">Person</h2>
            <p className="mt-1 text-sm text-slate-400">
              Body mass sets the core and skin heat capacities used by the transient solver (Stage 3).
            </p>
            <div className="mt-4">
              <PersonInputFields
                person={request.person}
                disabled={submitting}
                durationMinutes={request.duration_minutes}
                onChange={(person) => setRequest((current) => ({ ...current, person }))}
                onDurationChange={(duration_minutes) =>
                  setRequest((current) => ({ ...current, duration_minutes }))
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

            {mode !== "batch_materials" && (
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
            )}
          </div>

          <button
            type="submit"
            disabled={submitting || loadingCities || cities.length === 0}
            className="mt-6 rounded-xl bg-cyan-400 px-7 py-3 font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {submitting
              ? "Submitting simulation task(s)..."
              : mode === "single"
                ? "Create Weather Simulation Task"
                : "Dispatch Batch Matrix & Track Comparison"}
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
      </div>
    </main>
  );
}

```

### File: `frontend/src/app/surrogate/atlases/[atlasId]/page.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { AtlasMaterialEditor } from "@/components/atlas/atlas-material-editor";
import { AtlasResultsTable } from "@/components/atlas/atlas-results-table";
import { AtlasVerificationPanel } from "@/components/atlas/atlas-verification-panel";
import { TemporalBadge } from "@/components/surrogate/temporal-badge";
import {
  cancelAtlas,
  exportAtlasQuery,
  getAtlas,
  getMaterial,
  getMaterialPresets,
  getMaterialSimulationInput,
  getMaterials,
  getSurrogateModel,
  queryAtlas,
  verifyAtlasMaterial,
} from "@/lib/api-client";
import {
  type AtlasMapMetric,
  TERMINAL_ATLAS,
  aggregateRuleMismatch,
  describeAggregateRule,
  downloadBlob,
  duplicateLabels,
} from "@/lib/atlas";
import { formatNumber } from "@/lib/format";
import type { AtlasDetail, AtlasMaterial, AtlasQueryResponse } from "@/types/atlas";
import type { MaterialListItem, MaterialPresetItem } from "@/types/material";
import type { MaterialInput } from "@/types/simulation";
import type { SurrogateModelDetail } from "@/types/surrogate";

const AtlasMap = dynamic(() => import("@/components/atlas/atlas-map"), {
  ssr: false,
  loading: () => (
    <div className="flex h-[32rem] items-center justify-center rounded-2xl bg-slate-950 text-slate-400">
      Loading map…
    </div>
  ),
});

export default function AtlasDetailPage() {
  const { atlasId } = useParams<{ atlasId: string }>();
  const [detail, setDetail] = useState<AtlasDetail | null>(null);
  const [model, setModel] = useState<SurrogateModelDetail | null>(null);
  const [materials, setMaterials] = useState<AtlasMaterial[]>([]);
  const [presets, setPresets] = useState<MaterialPresetItem[]>([]);
  const [libraryMaterials, setLibraryMaterials] = useState<MaterialListItem[]>([]);
  const [mapMetric, setMapMetric] = useState<AtlasMapMetric>("annual_mean_skin_cooling_c");
  const [result, setResult] = useState<AtlasQueryResponse | null>(null);
  const [shown, setShown] = useState(0);
  const [busy, setBusy] = useState<string | null>(null);
  const [error, setError] = useState("");
  const [revision, setRevision] = useState(0);

  useEffect(() => {
    let disposed = false;
    Promise.all([
      getMaterialPresets().catch(() => [] as MaterialPresetItem[]),
      getMaterials("", false)
        .then((r) => r.items)
        .catch(() => [] as MaterialListItem[]),
    ]).then(([presetItems, libItems]) => {
      if (disposed) return;
      setPresets(presetItems);
      setLibraryMaterials(libItems);
    });
    return () => {
      disposed = true;
    };
  }, []);

  async function resolveLibraryMaterial(
    materialId: string,
  ): Promise<{ label: string; material: MaterialInput } | null> {
    const mat = await getMaterial(materialId);
    const latest = [...mat.versions].sort((a, b) => b.version_number - a.version_number)[0];
    if (!latest) return null;
    const simInput = await getMaterialSimulationInput(latest.id);
    return {
      label: `${mat.name} (v${latest.version_number})`,
      material: simInput,
    };
  }

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const d = await getAtlas(atlasId);
        if (disposed) return;
        setDetail(d);
        if (!TERMINAL_ATLAS.has(d.status)) timer = window.setTimeout(load, 3000);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load atlas");
        timer = window.setTimeout(load, 5000);
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [atlasId, revision]);

  const modelId = detail?.model_id ?? null;
  useEffect(() => {
    if (!modelId) return;
    let disposed = false;
    getSurrogateModel(modelId)
      .then((d) => {
        if (disposed) return;
        setModel(d);
        setMaterials((current) =>
          current.length > 0 ? current : [{ label: "Base garment", parameters: { ...d.base_parameters } }],
        );
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load model");
      });
    return () => { disposed = true; };
  }, [modelId]);

  async function run(key: string, action: () => Promise<void>) {
    setBusy(key);
    setError("");
    try {
      await action();
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Request failed");
    } finally {
      setBusy(null);
    }
  }

  function checkLabels(): boolean {
    const duplicates = duplicateLabels(materials);
    if (duplicates.length > 0) {
      setError(`Material labels must be unique: ${duplicates.join(", ")}`);
      return false;
    }
    return true;
  }

  const runQuery = () => checkLabels() && run("query", async () => {
    setResult(await queryAtlas(atlasId, materials));
    setShown(0);
  });
  const runExport = (format: "csv" | "json" = "csv") =>
    checkLabels() &&
    run(`export:${format}`, async () => {
      downloadBlob(
        await exportAtlasQuery(atlasId, materials, format),
        `atlas-${atlasId.slice(0, 8)}.${format}`,
      );
    });
  const runVerify = (material: AtlasMaterial) => run(`verify:${material.label}`, async () => {
    const reqCities = detail?.request.city_ids ?? null;
    const subset = reqCities && reqCities.length > 100 ? reqCities.slice(0, 100) : undefined;
    await verifyAtlasMaterial(atlasId, material, subset);
    setRevision((r) => r + 1);
  });
  const runCancel = () => run("cancel", async () => {
    await cancelAtlas(atlasId);
    setRevision((r) => r + 1);
  });

  if (!detail) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error ? <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
               : <p className="text-slate-400">Loading…</p>}
      </main>
    );
  }

  const terminal = TERMINAL_ATLAS.has(detail.status);
  const ready = detail.status === "completed";
  const current = result?.materials[Math.min(shown, result.materials.length - 1)] ?? null;
  const cityName = (id: string | null) => current?.cities.find((c) => c.city_id === id)?.city_name ?? id ?? "—";
  const minimumShare = detail.request.minimum_in_domain_share;
  const mismatch = aggregateRuleMismatch(model?.training, detail.request);
  const rule = describeAggregateRule(model?.training);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-[95rem] space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate/atlases" className="hover:text-white">Climate atlases</Link> /{" "}
          <span className="text-slate-200">{detail.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{detail.name}</h1>
              <p className="mt-1 text-sm text-slate-400">
                {detail.request.start_month > detail.request.end_month
                  ? `${detail.request.year} (month ${detail.request.start_month}) – ${detail.request.year + 1} (month ${detail.request.end_month})`
                  : `${detail.request.year} · months ${detail.request.start_month}–${detail.request.end_month}`}{" "}
                · {detail.request.sample_days_per_month} day(s)/month · model {model?.name ?? detail.model_id?.slice(0, 8) ?? "deleted"} ·{" "}
                <span className="font-mono">{detail.model_version}</span>
                {detail.request.grid && (
                  <span className="ml-2 rounded-full bg-cyan-950 px-2.5 py-0.5 text-xs text-cyan-300">
                    {detail.request.grid.resolution_deg}° land grid
                  </span>
                )}
              </p>
            </div>
            {!terminal && (
              <button type="button" onClick={runCancel}
                disabled={busy !== null || Boolean(detail.cancel_requested_at)}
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
          {error && <p role="alert" className="mt-3 text-sm text-red-300">{error}</p>}
        </section>

        {detail.summary && (
          <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="text-xl font-semibold">Domain coverage</h2>
            <p className="mt-1 text-sm text-slate-400">
              {detail.summary.sample_count} sample days, {detail.summary.in_domain_sample_count} inside the training domain,{" "}
              {detail.summary.skipped_sample_count} skipped · {detail.summary.context_simulations.toLocaleString()} physics
              simulations in {formatNumber(detail.summary.elapsed_seconds, 0)} s · target {detail.summary.target_mode}.
              Cities below {(minimumShare * 100).toFixed(0)} % in-domain weight are reported as physics required.
            </p>
            <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
              <thead className="border-b border-slate-700 text-slate-400">
                <tr>
                  <th className="px-3 py-2">City</th><th className="px-3 py-2">Training</th>
                  <th className="px-3 py-2">Samples</th><th className="px-3 py-2">Skipped</th>
                  <th className="px-3 py-2">In-domain weight</th><th className="px-3 py-2">Eligible days</th>
                </tr>
              </thead>
              <tbody>
                {detail.summary.cities.map((c) => (
                  <tr key={c.city_id} className="border-b border-slate-800">
                    <td className="px-3 py-2">{c.city_name}<span className="ml-2 text-xs text-slate-500">{c.country}</span></td>
                    <td className={`px-3 py-2 ${c.in_training ? "text-emerald-300" : "text-amber-300"}`}>
                      {c.in_training ? "trained" : "extrapolated"}
                    </td>
                    <td className="px-3 py-2">{c.sample_count}</td>
                    <td className={`px-3 py-2 ${c.skipped_sample_count ? "text-amber-300" : ""}`}>{c.skipped_sample_count}</td>
                    <td className={`px-3 py-2 ${c.in_domain_share < minimumShare ? "text-amber-300" : ""}`}>
                      {(c.in_domain_share * 100).toFixed(0)} %
                    </td>
                    <td className="px-3 py-2">{formatNumber(c.eligible_weighted_days, 0)} / {formatNumber(c.weighted_days, 0)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </section>
        )}

        {ready && !detail.model_id && (
          <p className="text-sm text-amber-300">The model of this atlas has been deleted; it can no longer be queried.</p>
        )}

        {ready && model && (
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <h2 className="mb-5 text-xl font-semibold">Materials</h2>
            {mismatch.length > 0 && (
              <p className="mb-4 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">
                Aggregate acceptance used {rule}; this atlas differs in{" "}
                <span className="font-mono">{mismatch.join(", ")}</span>. Query results will carry a warning.
              </p>
            )}
            <AtlasMaterialEditor
              variables={model.variables}
              base={model.base_parameters}
              materials={materials}
              presets={presets}
              libraryMaterials={libraryMaterials}
              onResolveLibraryMaterial={resolveLibraryMaterial}
              disabled={busy !== null}
              onChange={setMaterials}
            />
            <div className="mt-6 flex flex-wrap gap-3">
              <button type="button" onClick={runQuery} disabled={busy !== null || materials.length === 0}
                className="rounded-xl bg-cyan-400 px-6 py-2.5 font-semibold text-slate-950 disabled:opacity-50">
                {busy === "query" ? "Querying…" : "Query atlas"}
              </button>
              <button type="button" onClick={() => runExport("csv")} disabled={busy !== null || materials.length === 0}
                className="rounded-xl border border-cyan-700 px-6 py-2.5 text-cyan-300 disabled:opacity-50">
                {busy === "export:csv" ? "Exporting CSV…" : "Export CSV"}
              </button>
              <button type="button" onClick={() => runExport("json")} disabled={busy !== null || materials.length === 0}
                className="rounded-xl border border-slate-700 px-6 py-2.5 text-slate-200 hover:bg-slate-800 disabled:opacity-50">
                {busy === "export:json" ? "Exporting JSON…" : "Export JSON"}
              </button>
            </div>
          </section>
        )}

        {result && (
          <>
            <div className="flex flex-wrap items-center gap-3 text-xs">
              <span
                title="ADR 0020: Atlas values are trusted under aggregate or prediction use with temporal validity"
                className={`rounded-full px-2.5 py-1 ${result.values_trusted ? "bg-emerald-950 text-emerald-300" : "bg-amber-950 text-amber-300"}`}
              >
                {result.values_trusted ? "values trusted (aggregate use)" : "values indicative (ranking only)"}
              </span>
              <TemporalBadge status={result.temporal_status} />
              {result.interval_calibrated && (
                <span className="rounded-full bg-emerald-950 px-2.5 py-1 text-emerald-300">
                  calibrated aggregate intervals
                </span>
              )}
              <span className="rounded-full bg-slate-800 px-2.5 py-1 text-slate-300">target: {result.target_mode}</span>
              <span className="rounded-full bg-slate-800 px-2.5 py-1 text-slate-300">
                {result.prediction_rows.toLocaleString()} surrogate rows
              </span>
              <span className="text-slate-500">{result.elapsed_ms.toFixed(0)} ms</span>
            </div>
            <p className="text-xs text-slate-500">
              Accepted uses: {result.accepted_uses.join(", ") || "none"}.
              City values are trusted under the aggregate use (ADR 0020).
            </p>
            {result.warnings.map((w) => (
              <div key={w} className="rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">{w}</div>
            ))}

            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
              <div className="mb-5 flex flex-wrap gap-2">
                {result.materials.map((m, i) => (
                  <button key={m.label} type="button" aria-pressed={m === current} onClick={() => setShown(i)}
                    className={`rounded-lg border px-3 py-1.5 text-sm ${
                      m === current ? "border-cyan-400 bg-cyan-950 text-cyan-200" : "border-slate-700 text-slate-400"}`}>
                    {m.label}{!m.valid && " ✗"}
                  </button>
                ))}
              </div>

              {current && current.cities.length === 0 && (
                <p className="text-sm text-red-300">
                  {current.message ?? "No prediction for this material."}
                  {current.out_of_range_variables.length > 0 && ` Out of range: ${current.out_of_range_variables.join(", ")}.`}
                </p>
              )}

              {current && current.cities.length > 0 && (
                <>
                  {current.message && <p className="mb-3 text-sm text-amber-300">{current.message}</p>}
                  {(() => {
                    const metricOptions: { key: AtlasMapMetric; label: string; available: boolean }[] = [
                      {
                        key: "annual_mean_skin_cooling_c",
                        label: "Skin cooling (°C)",
                        available: true,
                      },
                      {
                        key: "annual_mean_set_cooling_c",
                        label: "SET* cooling (°C)",
                        available: current.cities.some((c) => c.annual_mean_set_cooling_c != null),
                      },
                      {
                        key: "annual_mean_heat_load_reduction_w_m2",
                        label: "Heat-load reduction (W/m²)",
                        available: current.cities.some((c) => c.annual_mean_heat_load_reduction_w_m2 != null),
                      },
                      {
                        key: "net_comfort_benefit_degree_hours",
                        label: "Net comfort benefit (°C·h)",
                        available: current.cities.some((c) => c.net_comfort_benefit_degree_hours != null),
                      },
                      {
                        key: "overcooling_degree_hours",
                        label: "Overcooling penalty (°C·h)",
                        available: current.cities.some((c) => c.overcooling_degree_hours != null),
                      },
                    ];
                    const availableOptions = metricOptions.filter((opt) => opt.available);
                    const activeMetric = availableOptions.some((opt) => opt.key === mapMetric)
                      ? mapMetric
                      : "annual_mean_skin_cooling_c";
                    return (
                      <>
                        {availableOptions.length > 1 && (
                          <div className="mb-3 flex flex-wrap items-center gap-2 text-xs">
                            <span className="text-slate-400">Map metric:</span>
                            {availableOptions.map((opt) => (
                              <button
                                key={opt.key}
                                type="button"
                                aria-pressed={activeMetric === opt.key}
                                onClick={() => setMapMetric(opt.key)}
                                className={`rounded-lg border px-3 py-1 ${
                                  activeMetric === opt.key
                                    ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                                    : "border-slate-700 text-slate-400"
                                }`}
                              >
                                {opt.label}
                              </button>
                            ))}
                          </div>
                        )}
                        <AtlasMap
                          cities={current.cities}
                          gridResolutionDeg={
                            result.grid?.resolution_deg ??
                            detail.request.grid?.resolution_deg ??
                            null
                          }
                          metric={activeMetric}
                        />
                      </>
                    );
                  })()}
                  <div className="mt-5 flex flex-wrap items-center justify-between gap-4">
                    {current.summary && (
                      <dl className="grid flex-1 gap-4 text-sm sm:grid-cols-2 lg:grid-cols-6">
                        <Stat label="Cities predicted" value={String(current.summary.surrogate_city_count)} />
                        <Stat label="Physics required" value={String(current.summary.physics_required_city_count)} />
                        <Stat label="Mean skin cooling" value={formatNumber(current.summary.mean_annual_skin_cooling_c, 2, " °C")} />
                        <Stat
                          label="Mean SET* cooling"
                          value={formatNumber(current.summary.mean_annual_set_cooling_c ?? null, 2, " °C")}
                        />
                        <Stat
                          label="Mean heat-load red."
                          value={formatNumber(current.summary.mean_annual_heat_load_reduction_w_m2 ?? null, 1, " W/m²")}
                        />
                        <Stat label="Best / worst"
                          value={`${cityName(current.summary.best_city_id)} / ${cityName(current.summary.worst_city_id)}`} />
                      </dl>
                    )}
                    <button type="button" disabled={busy !== null}
                      onClick={() => runVerify({ label: current.label, parameters: current.parameters })}
                      className="rounded-lg border border-emerald-700 px-4 py-2 text-emerald-300 disabled:opacity-50">
                      {busy === `verify:${current.label}` ? "Submitting…" : `Verify "${current.label}" with physics`}
                    </button>
                  </div>
                </>
              )}
            </section>

            <AtlasResultsTable materials={result.materials} />
          </>
        )}

        {detail.verifications.length > 0 && (
          <section className="space-y-4">
            <div>
              <h2 className="text-xl font-semibold">Physics verification</h2>
              <p className="mt-1 max-w-4xl text-sm text-slate-400">
                Each verification is a global batch with exactly the atlas context (same days, thresholds, person,
                garments and environment). The verdict combines the gated metrics; metrics with limit
                &quot;reported&quot; are informative only (ADR 0018).
              </p>
            </div>
            {[...detail.verifications].reverse().map((v) => (
              <AtlasVerificationPanel key={v.batch_id} atlasId={detail.id} record={v} />
            ))}
          </section>
        )}
      </div>
    </main>
  );
}

function Stat({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
      <dt className="text-xs uppercase tracking-wide text-slate-500">{label}</dt>
      <dd className="mt-2 break-words text-lg font-semibold text-cyan-300">{value}</dd>
    </div>
  );
}
```

### File: `frontend/src/app/surrogate/atlases/new/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useState } from "react";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { createAtlas, estimateAtlas, getCities, getSurrogateModel, listSurrogateModels } from "@/lib/api-client";
import {
  aggregateRuleMismatch,
  describeAggregateRule,
  exposureFromAggregateRule,
  isAtlasCapable,
  trustsAggregateValues,
} from "@/lib/atlas";
import { acceptedUses } from "@/lib/screening";
import {
  formatSurrogateModelOptionLabel,
  pickPreferredSurrogateModel,
} from "@/lib/surrogate-context";
import { TemporalBadge } from "@/components/surrogate/temporal-badge";
import { TEMPORAL_LABELS, formatYears, modelTemporalStatus } from "@/lib/temporal";
import {
  ALLOWED_GRID_RESOLUTIONS,
  MAX_GRID_POINTS,
  type AtlasCreate,
  type AtlasEstimate,
  type AtlasGridSpec,
} from "@/types/atlas";
import type { ExposureMatchMode } from "@/types/global-batch";
import type { City } from "@/types/simulation";
import type { SurrogateModel, SurrogateModelDetail } from "@/types/surrogate";

const FALLBACK_EXPOSURE = {
  minimum_air_temperature_c: 30,
  minimum_solar_radiation_w_m2: 300,
  exposure_match_mode: "all" as const,
};

function defaultRequest(d: SurrogateModelDetail): AtlasCreate {
  return {
    name: `${d.name} climate atlas`,
    model_id: d.id,
    city_ids: null,
    year: d.year,
    start_month: 1,
    end_month: 12,
    sample_days_per_month: 3,
    minimum_skin_improvement_c: 0.2,
    ...exposureFromAggregateRule(d.training, FALLBACK_EXPOSURE),
    minimum_in_domain_share: 0.8,
  };
}

export default function NewAtlasPage() {
  return (
    <Suspense fallback={<main className="min-h-screen bg-slate-950 p-10 text-slate-400">Loading…</main>}>
      <NewAtlasContent />
    </Suspense>
  );
}

function NewAtlasContent() {
  const router = useRouter();
  const requested = useSearchParams().get("model");
  const [models, setModels] = useState<SurrogateModel[]>([]);
  const [modelsLoaded, setModelsLoaded] = useState(false);
  const [modelId, setModelId] = useState<string | null>(requested);
  const [detail, setDetail] = useState<SurrogateModelDetail | null>(null);
  const [cities, setCities] = useState<City[]>([]);
  const [request, setRequest] = useState<AtlasCreate | null>(null);
  const [estimate, setEstimate] = useState<{ key: string; data: AtlasEstimate | null; error: string } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    Promise.all([listSurrogateModels(), getCities()])
      .then(([modelList, cityList]) => {
        if (disposed) return;
        const capable = modelList.items.filter(isAtlasCapable);
        setModels(capable);
        setCities(cityList);
        setModelId(
          (current) =>
            current ??
            pickPreferredSurrogateModel(capable, { preferAccepted: true }),
        );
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

  const valid =
    request !== null &&
    !(request.start_month > request.end_month && request.year >= 2100) &&
    (request.grid != null
      ? request.grid.min_latitude < request.grid.max_latitude &&
        request.grid.min_longitude < request.grid.max_longitude
      : request.city_ids === null || request.city_ids.length > 0);
  const requestKey = request ? JSON.stringify(request) : "";

  useEffect(() => {
    if (!request || !valid) return;
    let disposed = false;
    const timer = window.setTimeout(() => {
      estimateAtlas(request)
        .then((data) => { if (!disposed) setEstimate({ key: requestKey, data, error: "" }); })
        .catch((caught: unknown) => {
          if (!disposed) {
            setEstimate({ key: requestKey, data: null, error: caught instanceof Error ? caught.message : "Estimate failed" });
          }
        });
    }, 400);
    return () => { disposed = true; window.clearTimeout(timer); };
  }, [request, requestKey, valid]);

  function update<K extends keyof AtlasCreate>(key: K, value: AtlasCreate[K]) {
    setRequest((current) => (current ? { ...current, [key]: value } : current));
  }

  if (modelsLoaded && models.length === 0) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        <p className="text-amber-300">
          No current surrogate model is accepted for aggregate prediction or ranking and predicts mean skin cooling. Train one on{" "}
          <Link href="/surrogate" className="underline">Surrogate models</Link>.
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

  const currentEstimate = estimate?.key === requestKey ? estimate : null;
  const mismatch = aggregateRuleMismatch(detail.training, request);
  const rule = describeAggregateRule(detail.training);
  const allCities = request.grid == null && request.city_ids === null;
  const gridSpec = request.grid ?? null;
  const selected = request.city_ids ?? [];

  function setSpatialMode(mode: "cities" | "grid") {
    setRequest((current) => {
      if (!current) return current;
      if (mode === "grid") {
        const next: AtlasCreate = {
          ...current,
          city_ids: null,
          sample_days_per_month: 1,
          grid: current.grid ?? {
            min_latitude: -55,
            max_latitude: 65,
            min_longitude: -180,
            max_longitude: 180,
            resolution_deg: 10,
          },
        };
        delete next.include_custom_sites;
        return next;
      }
      const next: AtlasCreate = {
        ...current,
        city_ids: null,
      };
      delete next.grid;
      return next;
    });
  }

  function updateGrid(patch: Partial<AtlasGridSpec>) {
    setRequest((current) => {
      if (!current || !current.grid) return current;
      return {
        ...current,
        grid: { ...current.grid, ...patch },
      };
    });
  }

  function toggleCity(cityId: string) {
    const next = selected.includes(cityId) ? selected.filter((c) => c !== cityId) : [...selected, cityId];
    update("city_ids", next);
  }

  async function submit() {
    if (!request) return;
    setSubmitting(true);
    setError("");
    try {
      const atlas = await createAtlas(request);
      router.push(`/surrogate/atlases/${atlas.id}`);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to create atlas");
      setSubmitting(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate/atlases" className="hover:text-white">Climate atlases</Link> /{" "}
          <span className="text-slate-200">New</span>
        </nav>
        <header>
          <h1 className="text-3xl font-bold">New Climate Atlas</h1>
          <p className="mt-2 max-w-4xl text-slate-400">
            Person, garments, exposure window and environment assumptions are fixed by the model. Building the atlas
            runs the control (and, for anchored models, the base garment) once per city and sample day; queries
            afterwards need no physics.
          </p>
        </header>

        {error && <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}

        <Section title="Model and period">
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <SelectField
              label="Model"
              value={modelId ?? ""}
              options={models.map((m) => ({
                value: m.id,
                label: formatSurrogateModelOptionLabel(m, acceptedUses(m).join("+")),
              }))}
              onChange={setModelId}
            />
            <label className="block md:col-span-2">
              <span className="mb-2 block text-sm text-slate-300">Name</span>
              <input value={request.name} maxLength={200} onChange={(e) => update("name", e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2" />
            </label>
            <NumberField label="Weather year" value={request.year} min={1940} max={2100}
              hint={`${TEMPORAL_LABELS[modelTemporalStatus(detail, request.year, "aggregate")]} · trained on ${formatYears(detail.training_years)}`}
              onChange={(v) => update("year", v)} />
            <NumberField label="Start month" value={request.start_month} min={1} max={12}
              onChange={(v) => update("start_month", v)} />
            <NumberField label="End month" value={request.end_month} min={1} max={12}
              hint={`Model trained on months ${detail.months.join(", ")}; other months often fall outside the domain.`}
              onChange={(v) => update("end_month", v)} />
            <NumberField label="Sample days / month" value={request.sample_days_per_month} min={1} max={7}
              onChange={(v) => update("sample_days_per_month", v)} />
            <NumberField label="Minimum in-domain share" value={request.minimum_in_domain_share} min={0} max={1} step={0.05}
              hint="Below this share of weighted days a city is reported as physics required."
              onChange={(v) => update("minimum_in_domain_share", v)} />
          </div>
          {request.start_month > request.end_month && (
            <p className="mt-3 text-sm text-cyan-300">
              Cross-year seasonal window: month {request.start_month} ({request.year}) through month{" "}
              {request.end_month} ({request.year + 1}) — e.g. Southern Hemisphere DJF summer (ADR 0029).
            </p>
          )}
          {!trustsAggregateValues(detail) && (
            <p className="mt-4 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">
              This model is accepted for ranking only. City values will be indicative and every city will be marked
              &quot;physics required&quot;; ranks between materials within a city remain meaningful.
            </p>
          )}
        </Section>

        <Section title="Exposure and cooling criteria">
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <NumberField label="Beneficial if cooling ≥" suffix="°C" value={request.minimum_skin_improvement_c}
              min={-5} max={10} step={0.1} onChange={(v) => update("minimum_skin_improvement_c", v)} />
            <OptionalNumberField label="Minimum air temperature" suffix="°C" value={request.minimum_air_temperature_c}
              placeholder="No threshold" min={-50} max={70} step={0.5}
              onChange={(v) => update("minimum_air_temperature_c", v)} />
            <OptionalNumberField label="Minimum solar radiation" suffix="W/m²" value={request.minimum_solar_radiation_w_m2}
              placeholder="No threshold" min={0} max={1500} step={10}
              onChange={(v) => update("minimum_solar_radiation_w_m2", v)} />
            <SelectField<ExposureMatchMode> label="Exposure match mode" value={request.exposure_match_mode}
              options={[{ value: "all", label: "All criteria must match" }, { value: "any", label: "Any criterion may match" }]}
              onChange={(v) => update("exposure_match_mode", v)} />
          </div>
          {mismatch.length > 0 && (
            <div className="mt-4 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">
              <p>
                The model&apos;s aggregate acceptance used {rule}. This atlas differs in{" "}
                <span className="font-mono">{mismatch.join(", ")}</span>, so the aggregate error may not apply exactly.
              </p>
              <button
                type="button"
                onClick={() => setRequest((current) =>
                  current
                    ? { ...current, ...exposureFromAggregateRule(detail.training, current) }
                    : current,
                )}
                className="mt-2 rounded-lg border border-amber-700 px-3 py-1.5 text-amber-200"
              >
                Use the model&apos;s exposure rules
              </button>
            </div>
          )}
        </Section>

        <Section
          title={
            gridSpec
              ? `Spatial domain: Land Grid (${gridSpec.resolution_deg}° cells, max ${MAX_GRID_POINTS})`
              : allCities
                ? `Cities (all ${cities.length})`
                : `Cities (${selected.length} selected)`
          }
        >
          <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
            <div className="inline-flex rounded-xl border border-slate-700 bg-slate-950 p-1 text-xs">
              <button
                type="button"
                onClick={() => setSpatialMode("cities")}
                className={`rounded-lg px-3 py-1.5 font-medium ${
                  !gridSpec ? "bg-cyan-400 text-slate-950" : "text-slate-300 hover:text-white"
                }`}
              >
                Configured Cities
              </button>
              <button
                type="button"
                onClick={() => setSpatialMode("grid")}
                className={`rounded-lg px-3 py-1.5 font-medium ${
                  gridSpec ? "bg-cyan-400 text-slate-950" : "text-slate-300 hover:text-white"
                }`}
              >
                Global / Regional Land Grid (Stage 34)
              </button>
            </div>
            {gridSpec && (
              <div className="flex flex-wrap gap-2 text-xs">
                <button
                  type="button"
                  onClick={() =>
                    updateGrid({
                      min_latitude: -55,
                      max_latitude: 65,
                      min_longitude: -180,
                      max_longitude: 180,
                      resolution_deg: 10,
                    })
                  }
                  className="rounded-lg border border-cyan-800 px-3 py-1 text-cyan-300 hover:bg-cyan-950"
                >
                  Global Land (10°)
                </button>
                <button
                  type="button"
                  onClick={() =>
                    updateGrid({
                      min_latitude: 5,
                      max_latitude: 45,
                      min_longitude: 70,
                      max_longitude: 135,
                      resolution_deg: 5,
                    })
                  }
                  className="rounded-lg border border-cyan-800 px-3 py-1 text-cyan-300 hover:bg-cyan-950"
                >
                  East &amp; South Asia (5°)
                </button>
                <button
                  type="button"
                  onClick={() =>
                    updateGrid({
                      min_latitude: 15,
                      max_latitude: 45,
                      min_longitude: -10,
                      max_longitude: 60,
                      resolution_deg: 5,
                    })
                  }
                  className="rounded-lg border border-cyan-800 px-3 py-1 text-cyan-300 hover:bg-cyan-950"
                >
                  MENA &amp; Mediterranean (5°)
                </button>
              </div>
            )}
          </div>

          {gridSpec ? (
            <div className="space-y-4">
              <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-5">
                <NumberField
                  label="Min latitude"
                  suffix="°"
                  value={gridSpec.min_latitude}
                  min={-65}
                  max={75}
                  step={2.5}
                  onChange={(v) => updateGrid({ min_latitude: v })}
                />
                <NumberField
                  label="Max latitude"
                  suffix="°"
                  value={gridSpec.max_latitude}
                  min={-65}
                  max={75}
                  step={2.5}
                  onChange={(v) => updateGrid({ max_latitude: v })}
                />
                <NumberField
                  label="Min longitude"
                  suffix="°"
                  value={gridSpec.min_longitude}
                  min={-180}
                  max={180}
                  step={2.5}
                  onChange={(v) => updateGrid({ min_longitude: v })}
                />
                <NumberField
                  label="Max longitude"
                  suffix="°"
                  value={gridSpec.max_longitude}
                  min={-180}
                  max={180}
                  step={2.5}
                  onChange={(v) => updateGrid({ max_longitude: v })}
                />
                <SelectField
                  label="Grid resolution"
                  value={String(gridSpec.resolution_deg)}
                  options={ALLOWED_GRID_RESOLUTIONS.map((r) => ({
                    value: String(r),
                    label: `${r}° × ${r}°`,
                  }))}
                  onChange={(v) => updateGrid({ resolution_deg: Number(v) })}
                />
              </div>
              <p className="text-xs text-slate-400">
                Ocean cells are automatically excluded using the 1 km GLOBE land mask, and DEM elevations are batch-resolved from Open-Meteo for ISA hypobaric &amp; ERA5 weather queries (up to {MAX_GRID_POINTS} land cells).
              </p>
            </div>
          ) : (
            <>
              <div className="mb-4 flex flex-wrap items-center gap-6 text-sm">
                <label className="flex items-center gap-3">
                  <input type="checkbox" checked={allCities} className="h-4 w-4 accent-cyan-400"
                    onChange={(e) => update("city_ids", e.target.checked ? null : [...detail.training_cities])} />
                  All configured built-in cities
                </label>
                {allCities && (
                  <label className="flex items-center gap-2.5 text-slate-300">
                    <input
                      type="checkbox"
                      checked={Boolean(request.include_custom_sites)}
                      className="h-4 w-4 accent-cyan-400"
                      onChange={(e) =>
                        setRequest((current) => {
                          if (!current) return current;
                          const next = { ...current };
                          if (e.target.checked) next.include_custom_sites = true;
                          else delete next.include_custom_sites;
                          return next;
                        })
                      }
                    />
                    Include active custom registered sites (Stage 28)
                  </label>
                )}
              </div>
              <div className="grid gap-2 sm:grid-cols-3 lg:grid-cols-6">
                {cities.map((city) => {
                  const active = allCities || selected.includes(city.id);
                  const trained = detail.training_cities.includes(city.id);
                  return (
                    <button key={city.id} type="button" aria-pressed={active} disabled={allCities}
                      onClick={() => toggleCity(city.id)}
                      className={`rounded-lg border px-3 py-2 text-left text-sm disabled:cursor-default ${
                        active ? "border-cyan-400 bg-cyan-950" : "border-slate-700 bg-slate-950"}`}>
                      {city.name}
                      <span className={`block text-xs ${trained ? "text-emerald-400" : "text-amber-400"}`}>
                        {trained ? "trained" : "not in training set"}
                      </span>
                    </button>
                  );
                })}
              </div>
            </>
          )}
        </Section>

        <Section title="Workload estimate">
          {!valid ? (
            <p className="text-sm text-amber-300">Fix the period or select at least one city.</p>
          ) : currentEstimate?.data ? (
            <>
              <dl className="grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
                <Stat label="Cities" value={currentEstimate.data.city_count} />
                <Stat label="Sample days" value={currentEstimate.data.sample_count} />
                <Stat label="Context simulations" value={currentEstimate.data.context_simulations} />
                <div className="rounded-xl border border-slate-800 bg-slate-950 p-4">
                  <dt className="text-xs uppercase tracking-wide text-slate-500">Per sample day</dt>
                  <dd className="mt-2 text-lg font-semibold text-cyan-300">
                    {currentEstimate.data.anchored ? "control + anchor" : "control"}
                  </dd>
                </div>
              </dl>
              {currentEstimate.data.untrained_city_ids.length > 0 && (
                <p className="mt-3 text-sm text-amber-300">
                  Not in the training set (spatial extrapolation): {currentEstimate.data.untrained_city_ids.join(", ")}
                </p>
              )}
              <div className="mt-3 flex items-center gap-3 text-sm">
                <TemporalBadge status={currentEstimate.data.temporal_status} />
                {currentEstimate.data.temporal_status === "unvalidated_extrapolation" && (
                  <span className="text-amber-300">
                    City values will be indicative (ADR 0019); only within-city ranks of materials are supported.
                  </span>
                )}
              </div>
            </>
          ) : currentEstimate?.error ? (
            <p className="text-sm text-amber-300">{currentEstimate.error}</p>
          ) : (
            <p className="text-sm text-slate-400">Calculating…</p>
          )}
        </Section>

        <button type="button" onClick={submit}
          disabled={submitting || !valid || !request.name.trim() || Boolean(currentEstimate?.error)}
          className="rounded-xl bg-cyan-400 px-8 py-3 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50">
          {submitting ? "Submitting…" : "Build atlas"}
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

### File: `frontend/src/app/surrogate/atlases/page.tsx`
```tsx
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
```

### File: `frontend/src/app/surrogate/datasets/new/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { EnvironmentAssumptionsFields } from "@/components/simulation/environment-assumptions-fields";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import {
  createSurrogateDataset,
  estimateSurrogateDataset,
  getCities,
} from "@/lib/api-client";
import {
  FOUR_TYPICAL_CLIMATE_CITIES,
  HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
} from "@/lib/canonical-cases";
import {
  DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  withElevationPressure,
} from "@/lib/environment-assumptions";
import {
  DEFAULT_DEMAND_DIRECTION,
  EMISSIVITY_BAND_VARIABLES,
  VARIABLE_LABELS,
} from "@/lib/optimization-labels";
import {
  DATASET_MATERIAL_COUNTS,
  SAMPLING_STRATEGIES,
  SAMPLING_STRATEGY_LABELS,
} from "@/lib/surrogate-training";
import type { DecisionVariable, DecisionVariableName } from "@/types/optimization";
import type { City } from "@/types/simulation";
import type {
  SamplingStrategy,
  SurrogateDatasetCreate,
  SurrogateDatasetEstimate,
} from "@/types/surrogate";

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

function buildCandidateYears(): number[] {
  const maxCompleteYear = Math.max(2025, new Date().getFullYear() - 1);
  const years: number[] = [];
  for (let yr = 2016; yr <= maxCompleteYear; yr += 1) {
    years.push(yr);
  }
  return years;
}

const CANDIDATE_YEARS = buildCandidateYears();
const MAX_DATASET_YEARS = 6;
const MAX_VARIABLES = 8;

const VARIABLE_DEFAULTS: Record<
  DecisionVariableName,
  { lower: number; upper: number; step: number }
> = {
  solar_reflectance: { lower: 0.2, upper: 0.98, step: 0.01 },
  solar_transmittance: { lower: 0, upper: 0.3, step: 0.01 },
  infrared_emissivity: { lower: 0.3, upper: 0.99, step: 0.01 },
  infrared_emissivity_window: { lower: 0.4, upper: 0.99, step: 0.01 },
  infrared_emissivity_outside_window: { lower: 0.05, upper: 0.99, step: 0.01 },
  infrared_transmittance: { lower: 0, upper: 0.5, step: 0.01 },
  clothing_insulation_clo: { lower: 0.2, upper: 0.9, step: 0.05 },
  evaporative_resistance_m2pa_w: { lower: 5, upper: 35, step: 0.5 },
  infrared_emissivity_ground_facing: { lower: 0.05, upper: 0.99, step: 0.01 },
};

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

const initialSpec: SurrogateDatasetCreate = {
  name: "Global multi-climate Sobol dataset",
  city_ids: [...FOUR_TYPICAL_CLIMATE_CITIES],
  year: 2023,
  years: [2022, 2023],
  months: [6, 7, 8],
  sample_days_per_month: 3,
  local_start_hour: 12,
  duration_minutes: 120,
  output_interval_minutes: 5,
  skin_threshold_c: 35.0,
  core_threshold_c: 38.0,
  person: {
    met: 2.6,
    walking_speed_m_s: 1.1,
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
    name: "RC anchor garment",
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
    newVariable("clothing_insulation_clo"),
  ],
  material_count: 256,
  seed: 0,
};

function blockedReason(
  name: DecisionVariableName,
  spec: SurrogateDatasetCreate,
): string | null {
  const names = new Set(spec.variables.map((v) => v.name));
  if (names.has(name)) return null;
  if (name === "infrared_emissivity") {
    if ([...EMISSIVITY_BAND_VARIABLES].some((n) => names.has(n))) {
      return "Not combinable with band emissivities.";
    }
    if (spec.base_material.infrared_emissivity_window != null) {
      return "Anchor garment is selective; use band emissivity variables.";
    }
  }
  if (EMISSIVITY_BAND_VARIABLES.has(name) && names.has("infrared_emissivity")) {
    return "Not combinable with broadband gray emissivity.";
  }
  if (spec.variables.length >= MAX_VARIABLES) {
    return `At most ${MAX_VARIABLES} decision variables.`;
  }
  return null;
}

export default function NewSurrogateDatasetPage() {
  const router = useRouter();
  const [cities, setCities] = useState<City[]>([]);
  const [spec, setSpec] = useState<SurrogateDatasetCreate>(initialSpec);
  const [estimate, setEstimate] = useState<{
    key: string;
    data: SurrogateDatasetEstimate | null;
    error: string;
  } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [customYearInput, setCustomYearInput] = useState("");

  useEffect(() => {
    let disposed = false;
    getCities()
      .then((list) => {
        if (!disposed) setCities(list);
      })
      .catch((caught: unknown) => {
        if (!disposed) {
          setError(caught instanceof Error ? caught.message : "Unable to load cities");
        }
      });
    return () => {
      disposed = true;
    };
  }, []);

  const specKey = JSON.stringify(spec);

  useEffect(() => {
    let disposed = false;
    const timer = window.setTimeout(() => {
      estimateSurrogateDataset(spec)
        .then((data) => {
          if (!disposed) setEstimate({ key: specKey, data, error: "" });
        })
        .catch((caught: unknown) => {
          if (!disposed) {
            setEstimate({
              key: specKey,
              data: null,
              error: caught instanceof Error ? caught.message : "Estimate failed",
            });
          }
        });
    }, 400);
    return () => {
      disposed = true;
      window.clearTimeout(timer);
    };
  }, [spec, specKey]);

  const currentEstimate = estimate?.key === specKey ? estimate : null;
  const activeYears = spec.years && spec.years.length > 0 ? spec.years : [spec.year];
  const displayYears = Array.from(new Set([...CANDIDATE_YEARS, ...activeYears])).sort(
    (a, b) => a - b,
  );
  const highAltitudeSelectedCities = cities.filter(
    (c) =>
      spec.city_ids.includes(c.id) &&
      c.elevation_m >= HIGH_ALTITUDE_PRESSURE_THRESHOLD_M,
  );
  const elevationPressureEnabled = Boolean(
    spec.environment_assumptions?.account_for_elevation_pressure,
  );

  function update<K extends keyof SurrogateDatasetCreate>(
    key: K,
    value: SurrogateDatasetCreate[K],
  ) {
    setSpec((current) => ({ ...current, [key]: value }));
  }

  function toggleCity(cityId: string) {
    const selected = spec.city_ids.includes(cityId);
    const next = selected
      ? spec.city_ids.filter((id) => id !== cityId)
      : [...spec.city_ids, cityId];
    if (next.length > 0) update("city_ids", next);
  }

  function toggleYear(year: number) {
    const selected = activeYears.includes(year);
    if (selected && activeYears.length <= 1) return;
    if (!selected && activeYears.length >= MAX_DATASET_YEARS) return;
    const next = selected
      ? activeYears.filter((y) => y !== year)
      : [...activeYears, year].sort((a, b) => a - b);
    setSpec((current) => ({
      ...current,
      years: next,
      year: next[next.length - 1],
    }));
  }

  function toggleMonth(month: number) {
    const selected = spec.months.includes(month);
    const next = selected
      ? spec.months.filter((m) => m !== month)
      : [...spec.months, month].sort((a, b) => a - b);
    if (next.length > 0) update("months", next);
  }

  function toggleVariable(name: DecisionVariableName) {
    setSpec((current) => {
      const exists = current.variables.some((v) => v.name === name);
      if (exists && current.variables.length <= 1) return current;
      const variables = exists
        ? current.variables.filter((v) => v.name !== name)
        : [...current.variables, newVariable(name)];
      return { ...current, variables };
    });
  }

  function updateVariable(
    name: DecisionVariableName,
    patch: Partial<DecisionVariable>,
  ) {
    update(
      "variables",
      spec.variables.map((v) => (v.name === name ? { ...v, ...patch } : v)),
    );
  }

  async function submit() {
    if (submitting) return;
    setSubmitting(true);
    setError("");
    try {
      await createSurrogateDataset(spec);
      router.push("/surrogate");
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "Unable to create dataset",
      );
      setSubmitting(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate" className="hover:text-white">
            Surrogate models
          </Link>{" "}
          / <span className="text-slate-200">New dataset</span>
        </nav>

        <header>
          <p className="text-sm text-cyan-400">Machine Learning Pipeline</p>
          <h1 className="mt-2 text-3xl font-bold">
            New Physics-Labelled Surrogate Dataset
          </h1>
          <p className="mt-2 max-w-4xl text-slate-400">
            Generate balanced Sobol garment samples across selected cities, weather
            years, and months using the two-node physics engine. Every sample day
            records both control and anchor garment runs so downstream Gradient
            Boosting or MLP Ensemble models can train on anchored residuals.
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

        <Section title="Dataset scope and exposure window">
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <label className="block md:col-span-2">
              <span className="mb-2 block text-sm text-slate-300">Dataset name</span>
              <input
                value={spec.name}
                onChange={(e) => update("name", e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2"
              />
            </label>
            <NumberField
              label="Sample days / month"
              value={spec.sample_days_per_month}
              min={1}
              max={10}
              onChange={(v) => update("sample_days_per_month", v)}
            />
            <NumberField
              label="Local start hour"
              value={spec.local_start_hour}
              min={0}
              max={23}
              onChange={(v) => update("local_start_hour", v)}
            />
            <NumberField
              label="Exposure duration"
              suffix="min"
              value={spec.duration_minutes}
              min={30}
              max={480}
              step={10}
              onChange={(v) => update("duration_minutes", v)}
            />
            <NumberField
              label="Output interval"
              suffix="min"
              value={spec.output_interval_minutes}
              min={1}
              max={30}
              onChange={(v) => update("output_interval_minutes", v)}
            />
            <NumberField
              label="Skin threshold"
              suffix="°C"
              value={spec.skin_threshold_c}
              min={30}
              max={42}
              step={0.1}
              onChange={(v) => update("skin_threshold_c", v)}
            />
            <NumberField
              label="Core threshold"
              suffix="°C"
              value={spec.core_threshold_c}
              min={36.5}
              max={41}
              step={0.1}
              onChange={(v) => update("core_threshold_c", v)}
            />
          </div>

          <div className="mt-5">
            <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
              <p className="text-sm text-slate-300">
                Weather years ({activeYears.length} selected, max {MAX_DATASET_YEARS}; 2+ enables leave-one-year temporal validation)
              </p>
              <div className="flex items-center gap-2 text-xs">
                <input
                  type="number"
                  min={1940}
                  max={2100}
                  placeholder="Add year (e.g. 2015)"
                  value={customYearInput}
                  onChange={(e) => setCustomYearInput(e.target.value)}
                  className="w-40 rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1 font-mono text-slate-200"
                />
                <button
                  type="button"
                  onClick={() => {
                    const yr = Math.trunc(Number(customYearInput));
                    if (Number.isFinite(yr) && yr >= 1940 && yr <= 2100 && !activeYears.includes(yr)) {
                      toggleYear(yr);
                      setCustomYearInput("");
                    }
                  }}
                  disabled={activeYears.length >= MAX_DATASET_YEARS}
                  className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-600 disabled:opacity-40"
                >
                  + Add year
                </button>
              </div>
            </div>
            <div className="flex flex-wrap gap-2">
              {displayYears.map((year) => {
                const active = activeYears.includes(year);
                return (
                  <button
                    key={year}
                    type="button"
                    aria-pressed={active}
                    onClick={() => toggleYear(year)}
                    className={`rounded-lg border px-3.5 py-1.5 font-mono text-sm ${
                      active
                        ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                        : "border-slate-700 text-slate-400"
                    }`}
                  >
                    {year}
                  </button>
                );
              })}
            </div>
          </div>

          <div className="mt-5">
            <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
              <p className="text-sm text-slate-300">
                Months ({spec.months.length} selected)
              </p>
              <div className="flex gap-2 text-xs">
                <button
                  type="button"
                  onClick={() => update("months", [6, 7, 8])}
                  className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-700"
                >
                  NH Summer (Jun-Aug)
                </button>
                <button
                  type="button"
                  onClick={() => update("months", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])}
                  className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-700"
                >
                  All 12 Months
                </button>
              </div>
            </div>
            <div className="flex flex-wrap gap-2">
              {MONTHS.map((label, idx) => {
                const month = idx + 1;
                const active = spec.months.includes(month);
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
          </div>
        </Section>

        <Section title={`Cities (${spec.city_ids.length} selected)`}>
          {highAltitudeSelectedCities.length > 0 && !elevationPressureEnabled && (
            <div className="mb-4 flex flex-wrap items-center justify-between gap-3 rounded-xl border border-amber-800 bg-amber-950/40 p-3.5 text-xs text-amber-200">
              <span>
                Selected cities include high-altitude plateau site(s) (
                {highAltitudeSelectedCities
                  .map((c) => `${c.name} ${c.elevation_m} m`)
                  .join(", ")}
                ), while ISA barometric pressure correction is currently disabled.
              </span>
              <button
                type="button"
                onClick={() =>
                  update(
                    "environment_assumptions",
                    withElevationPressure(
                      spec.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS,
                      true,
                    ),
                  )
                }
                className="rounded-lg bg-amber-400 px-3 py-1.5 font-semibold text-slate-950 hover:bg-amber-300"
              >
                Enable ISA Elevation Pressure
              </button>
            </div>
          )}
          <div className="mb-4 flex flex-wrap gap-2 text-xs">
            <button
              type="button"
              onClick={() => update("city_ids", [...FOUR_TYPICAL_CLIMATE_CITIES])}
              className="rounded-lg border border-cyan-800 px-3 py-1.5 text-cyan-300 hover:bg-cyan-950"
            >
              4 Typical Climates (Guangzhou · Singapore · Dubai · Lhasa)
            </button>
            {cities.length > 0 && (
              <button
                type="button"
                onClick={() => update("city_ids", cities.map((c) => c.id))}
                className="rounded-lg border border-slate-700 px-3 py-1.5 text-slate-300 hover:border-slate-500"
              >
                Select All ({cities.length})
              </button>
            )}
          </div>
          <div className="grid gap-2 sm:grid-cols-3 lg:grid-cols-4">
            {cities.map((city) => {
              const active = spec.city_ids.includes(city.id);
              return (
                <button
                  key={city.id}
                  type="button"
                  aria-pressed={active}
                  onClick={() => toggleCity(city.id)}
                  className={`rounded-lg border px-3 py-2 text-left text-sm ${
                    active
                      ? "border-cyan-400 bg-cyan-950 text-cyan-100"
                      : "border-slate-700 bg-slate-950 text-slate-300"
                  }`}
                >
                  <span className="font-medium">{city.name}</span>
                  <span className="block text-xs text-slate-400">
                    {city.climate_type} · {city.elevation_m} m
                  </span>
                </button>
              );
            })}
          </div>
        </Section>

        <Section title="Sobol material space">
          <div className="grid gap-5 md:grid-cols-3">
            <SelectField
              label="Sampled materials (Sobol, power of two)"
              value={String(spec.material_count)}
              options={DATASET_MATERIAL_COUNTS.map((n) => ({
                value: String(n),
                label: n.toLocaleString(),
              }))}
              onChange={(v) => update("material_count", Number(v))}
            />
            <SelectField<SamplingStrategy>
              label="Sampling strategy"
              value={spec.sampling_strategy ?? "sobol"}
              options={SAMPLING_STRATEGIES.map((s) => ({
                value: s,
                label: SAMPLING_STRATEGY_LABELS[s],
              }))}
              onChange={(v) => update("sampling_strategy", v)}
            />
            <NumberField
              label="Random seed"
              value={spec.seed}
              min={0}
              onChange={(v) => update("seed", v)}
            />
          </div>

          <div className="mt-5 space-y-3">
            {(Object.keys(VARIABLE_DEFAULTS) as DecisionVariableName[]).map(
              (name) => {
                const variable = spec.variables.find((v) => v.name === name);
                const blocked = blockedReason(name, spec);
                const { step } = VARIABLE_DEFAULTS[name];
                return (
                  <div
                    key={name}
                    className="grid items-end gap-4 rounded-xl border border-slate-800 bg-slate-950/50 p-4 md:grid-cols-[18rem_1fr_1fr]"
                  >
                    <label
                      className={`flex items-center gap-3 ${
                        blocked ? "opacity-50" : ""
                      }`}
                    >
                      <input
                        type="checkbox"
                        checked={Boolean(variable)}
                        disabled={
                          Boolean(blocked) ||
                          (Boolean(variable) && spec.variables.length <= 1)
                        }
                        onChange={() => toggleVariable(name)}
                        className="h-4 w-4 accent-cyan-400"
                      />
                      <span className="text-sm">{VARIABLE_LABELS[name]}</span>
                    </label>
                    {variable ? (
                      <>
                        <NumberField
                          label="Lower bound"
                          value={variable.lower}
                          step={step}
                          onChange={(lower) => updateVariable(name, { lower })}
                        />
                        <NumberField
                          label="Upper bound"
                          value={variable.upper}
                          step={step}
                          onChange={(upper) => updateVariable(name, { upper })}
                        />
                      </>
                    ) : (
                      <p className="text-sm text-slate-500 md:col-span-2">
                        {blocked ?? "Held fixed at the anchor garment value."}
                      </p>
                    )}
                  </div>
                );
              },
            )}
          </div>
        </Section>

        <Section title="Person and metabolic activity">
          <PersonInputFields
            person={spec.person}
            disabled={submitting}
            durationMinutes={spec.duration_minutes}
            onChange={(person) => update("person", person)}
            onDurationChange={(duration_minutes) => update("duration_minutes", duration_minutes)}
          />
        </Section>

        <EnvironmentAssumptionsFields
          value={spec.environment_assumptions}
          disabled={submitting}
          onChange={(environment_assumptions) =>
            update("environment_assumptions", environment_assumptions)
          }
        />

        <div className="grid gap-6 lg:grid-cols-2">
          <Section title="Control clothing">
            <MaterialInputFields
              material={spec.control_material}
              showName
              enableLibrary
              disabled={submitting}
              onChange={(control_material) =>
                update("control_material", control_material)
              }
            />
          </Section>
          <Section title="Anchor / base garment (fixed fields)">
            <MaterialInputFields
              material={spec.base_material}
              showName
              enableLibrary
              disabled={submitting}
              onChange={(base_material) =>
                update("base_material", base_material)
              }
            />
          </Section>
        </div>

        <Section title="Physics simulation cost estimate">
          {currentEstimate?.data ? (
            <dl className="grid gap-4 text-sm sm:grid-cols-3 lg:grid-cols-6">
              <Stat label="Chunks (city×yr×mo)" value={currentEstimate.data.chunk_count} />
              <Stat label="Weather sample days" value={currentEstimate.data.weather_sample_count} />
              <Stat label="Sobol draws" value={currentEstimate.data.material_count} />
              <Stat label="Valid garments" value={currentEstimate.data.valid_material_count} />
              <Stat label="Rejected (optical)" value={currentEstimate.data.rejected_material_count} />
              <Stat label="Thermal simulations" value={currentEstimate.data.thermal_simulation_count} />
            </dl>
          ) : currentEstimate?.error ? (
            <p className="text-sm text-amber-300">{currentEstimate.error}</p>
          ) : (
            <p className="text-sm text-slate-400">Estimating physics workload...</p>
          )}
        </Section>

        <button
          type="button"
          onClick={() => void submit()}
          disabled={submitting || Boolean(currentEstimate?.error)}
          className="rounded-xl bg-cyan-400 px-8 py-3 font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {submitting ? "Dispatching dataset chunks..." : "Generate Surrogate Dataset"}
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
      <dt className="text-xs uppercase tracking-wide text-slate-500">{label}</dt>
      <dd className="mt-2 text-lg font-semibold text-cyan-300">
        {value.toLocaleString()}
      </dd>
    </div>
  );
}

```

### File: `frontend/src/app/surrogate/models/[modelId]/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { UseBadges } from "@/components/surrogate/use-badges";
import {
  AcceptanceTable,
  AggregateCalibrationTable,
  AggregateTable,
  MetricsTable,
  PerDayVsAggregate,
  RankingTable,
  RegimeBreakdown,
  targetLabel,
} from "@/components/surrogate/validation-tables";
import {
  getSurrogateModel,
  getSurrogateModelExportUrl,
  getSurrogateReportUrl,
} from "@/lib/api-client";
import { describeAggregateRule } from "@/lib/atlas";
import { formatNumber } from "@/lib/format";
import { MODEL_USES } from "@/lib/screening";
import {
  DEFAULT_REGRESSOR_TYPE,
  DEFAULT_SAMPLING_STRATEGY,
  REGRESSOR_LABELS,
  SAMPLING_STRATEGY_LABELS,
} from "@/lib/surrogate-training";
import { formatYears } from "@/lib/temporal";
import type { ModelUse, SurrogateModelDetail } from "@/types/surrogate";

const ACTIVE = new Set(["queued", "training"]);

export default function SurrogateModelPage() {
  const { modelId } = useParams<{ modelId: string }>();
  const [detail, setDetail] = useState<SurrogateModelDetail | null>(null);
  const [error, setError] = useState("");
  const [splitName, setSplitName] = useState<string | null>(null);
  const [target, setTarget] = useState<string | null>(null);
  const [use, setUse] = useState<ModelUse | "all">("all");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const next = await getSurrogateModel(modelId);
        if (disposed) return;
        setDetail(next);
        setError("");
        if (ACTIVE.has(next.status)) timer = window.setTimeout(load, 10000);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load model");
        timer = window.setTimeout(load, 15000);
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [modelId]);

  if (!detail) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error
          ? <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
          : <p className="text-slate-400">Loading…</p>}
      </main>
    );
  }

  const report = detail.report;
  const splits = report?.splits ?? [];
  const split = splits.find((item) => item.split === splitName) ?? splits[0] ?? null;
  const focus = target ?? report?.targets[0] ?? null;
  const checks = (report?.acceptance ?? []).filter((item) => use === "all" || item.use === use);
  const rule = describeAggregateRule(detail.training);
  const regressorKey =
    detail.regressor_type ??
    detail.training.regressor_type ??
    report?.regressor_type ??
    DEFAULT_REGRESSOR_TYPE;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate" className="hover:text-white">Surrogate models</Link> /{" "}
          <span className="text-slate-200">{detail.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{detail.name}</h1>
              <p className="mt-2 text-sm text-slate-400">
                {detail.status}
                {detail.status === "completed" && <UseBadges model={detail} />}
                {detail.stale && <span className="ml-2 text-red-300">stale</span>}
                {detail.outdated && <span className="ml-2 text-red-300">outdated</span>}
              </p>
            </div>
            {detail.status === "completed" && (
              <div className="flex flex-wrap gap-2 text-sm">
                <a
                  href={getSurrogateReportUrl(detail.id)}
                  className="rounded-lg border border-cyan-700 px-4 py-2 text-cyan-300 hover:bg-cyan-950"
                >
                  report.md
                </a>
                <a
                  href={getSurrogateModelExportUrl(detail.id, "csv")}
                  className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:border-cyan-700"
                >
                  Export CSV
                </a>
                <a
                  href={getSurrogateModelExportUrl(detail.id, "json")}
                  className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:border-cyan-700"
                >
                  Export JSON
                </a>
              </div>
            )}
          </div>
          {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
          {detail.error_message && <p className="mt-3 text-sm text-red-300">{detail.error_message}</p>}
          <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
            <Item label="Regressor family" value={REGRESSOR_LABELS[regressorKey] ?? regressorKey} />
            <Item label="Feature set" value={detail.training.feature_set ?? report?.feature_set ?? "—"} />
            <Item label="Target mode" value={detail.target_mode} />
            <Item label="Rows" value={report ? report.row_count.toLocaleString() : "—"} />
            <Item label="Training years" value={formatYears(detail.training_years)} />
            <Item label="Temporal validation" value={report?.temporal_validation ? "leave-one-year" : "not evaluated"} />
            <Item label="Acceptance basis" value={report?.acceptance_basis ?? "—"} />
            <Item label="Context radius" value={formatNumber(report?.context_domain_threshold, 3)} />
            <Item
              label="Material simplex radius"
              value={
                report?.material_domain_threshold != null
                  ? `${formatNumber(report.material_domain_threshold, 3)} (${report.material_domain_columns?.length ?? 0} vars)`
                  : "not recorded (pre-Stage 30)"
              }
            />
            <Item
              label="Dataset sampling"
              value={
                SAMPLING_STRATEGY_LABELS[detail.sampling_strategy ?? DEFAULT_SAMPLING_STRATEGY] ??
                detail.sampling_strategy ??
                DEFAULT_SAMPLING_STRATEGY
              }
            />
            <Item label="Aggregate rule" value={rule ?? "not recorded (trained before Stage 20)"} />
            <Item
              label="Inference latency"
              value={
                report
                  ? `${formatNumber(report.prediction_microseconds_per_row, 1)} µs / row`
                  : "—"
              }
            />
            <Item
              label="Single-core ODE speedup"
              value={
                report?.physics_seconds_per_simulation &&
                report.prediction_microseconds_per_row > 0
                  ? `~${Math.round(
                      (report.physics_seconds_per_simulation * 1_000_000) /
                        report.prediction_microseconds_per_row,
                    ).toLocaleString()}× (vs ${(
                      report.physics_seconds_per_simulation * 1000
                    ).toFixed(1)} ms ODE)`
                  : "—"
              }
            />
          </dl>
        </section>

        {!report && (
          <p className="text-slate-400">
            {ACTIVE.has(detail.status)
              ? "Training… the report appears when the model completes."
              : "No validation report."}
          </p>
        )}

        {report && focus && (
          <>
            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="mb-4 flex flex-wrap items-center justify-between gap-4">
                <h2 className="text-xl font-semibold">Per-day vs aggregate error</h2>
                <Tabs
                  options={report.targets.map((item) => ({ value: item, label: targetLabel(item) }))}
                  value={focus}
                  onChange={setTarget}
                />
              </div>
              <PerDayVsAggregate splits={splits} target={focus} />
            </section>

            {(report.aggregate_interval_calibrations?.length ?? 0) > 0 && (
              <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
                <h2 className="text-xl font-semibold">
                  Aggregate interval calibration (split-conformal, Stage 33)
                </h2>
                <p className="mb-4 mt-1 text-xs text-slate-400">
                  Signed split-conformal quantile/ensemble margins calibrated on out-of-fold
                  city × year × material aggregates (two-half honest city cross-calibration).
                </p>
                <AggregateCalibrationTable rows={report.aggregate_interval_calibrations!} />
              </section>
            )}

            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="mb-4 flex flex-wrap items-center justify-between gap-4">
                <h2 className="text-xl font-semibold">Acceptance checks</h2>
                <Tabs
                  options={[
                    { value: "all", label: "all" },
                    ...MODEL_USES.map((item) => ({ value: item, label: item })),
                  ]}
                  value={use}
                  onChange={(value) => setUse(value as ModelUse | "all")}
                />
              </div>
              <AcceptanceTable checks={checks} />
            </section>

            {split && (
              <section className="space-y-6 rounded-2xl border border-slate-800 bg-slate-900 p-6">
                <div className="flex flex-wrap items-center justify-between gap-4">
                  <h2 className="text-xl font-semibold">{split.split} ({split.fold_count} folds)</h2>
                  <Tabs
                    options={splits.map((item) => ({ value: item.split, label: item.split }))}
                    value={split.split}
                    onChange={setSplitName}
                  />
                </div>
                <Block title="All rows"><MetricsTable rows={split.metrics} /></Block>
                {(split.in_domain_metrics?.length ?? 0) > 0 && (
                  <Block title={`In-domain rows (${formatNumber((split.in_domain_share ?? 0) * 100, 1)} % of all)`}>
                    <MetricsTable rows={split.in_domain_metrics!} />
                  </Block>
                )}
                {(split.ranking?.length ?? 0) > 0 && (
                  <Block title="Within-day ranking"><RankingTable rows={split.ranking!} /></Block>
                )}
                {(split.aggregate?.length ?? 0) > 0 && (
                  <Block title="City × year × material aggregates (out-of-fold)">
                    <AggregateTable rows={split.aggregate!} />
                  </Block>
                )}
                <Block title={`Error by regime – ${targetLabel(focus)}`}>
                  <RegimeBreakdown rows={split.error_breakdown ?? []} target={focus} />
                </Block>
              </section>
            )}
          </>
        )}
      </div>
    </main>
  );
}

function Item({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className="mt-1 break-words font-mono text-xs text-slate-200">{value}</dd>
    </div>
  );
}

function Block({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div>
      <h3 className="mb-2 text-sm font-semibold text-slate-300">{title}</h3>
      {children}
    </div>
  );
}

function Tabs({
  options,
  value,
  onChange,
}: {
  options: { value: string; label: string }[];
  value: string;
  onChange: (value: string) => void;
}) {
  return (
    <div className="flex flex-wrap gap-2">
      {options.map((option) => (
        <button
          key={option.value}
          type="button"
          aria-pressed={option.value === value}
          onClick={() => onChange(option.value)}
          className={`rounded-lg border px-3 py-1.5 text-xs ${
            option.value === value
              ? "border-cyan-400 bg-cyan-950 text-cyan-200"
              : "border-slate-700 text-slate-400"
          }`}
        >
          {option.label}
        </button>
      ))}
    </div>
  );
}

```

### File: `frontend/src/app/surrogate/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { Fragment, useCallback, useEffect, useState } from "react";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { DatasetChunksPanel } from "@/components/surrogate/dataset-chunks-panel";
import { UseBadges } from "@/components/surrogate/use-badges";
import {
  backfillSurrogateAnchors,
  cancelSurrogateDataset,
  getSurrogateModelExportUrl,
  getSurrogateReportUrl,
  listSurrogateDatasets,
  listSurrogateModels,
  trainSurrogateModel,
} from "@/lib/api-client";
import { isAtlasCapable } from "@/lib/atlas";
import { METRIC_LABELS } from "@/lib/optimization-labels";
import { formatRelativeTime } from "@/lib/relative-time";
import { USE_DESCRIPTIONS, isUsableModel } from "@/lib/screening";
import {
  AGGREGATE_DEFAULTS,
  ALL_SURROGATE_TARGETS,
  ATLAS_CORE_TARGETS,
  DEFAULT_REGRESSOR_TYPE,
  DEFAULT_SURROGATE_TARGETS,
  DEFAULT_TRAINING_HYPERPARAMETERS,
  POINT_LOSSES,
  POINT_LOSS_LABELS,
  REGIME_FEATURE_SET,
  REGRESSOR_LABELS,
  REGRESSOR_TYPES,
  aggregateFactorRelaxed,
  featureSetOptionsFor,
  normalizeFeatureSet,
  trainingRequest,
  validateAggregateOptions,
  type AggregateOptions,
  type TrainingHyperparameters,
} from "@/lib/surrogate-training";
import { formatYears } from "@/lib/temporal";
import type { MetricName } from "@/types/optimization";
import type {
  ExposureMatchRule,
  FeatureSet,
  PointLoss,
  RegressorType,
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
const SHORT_REGRESSOR_LABELS: Record<RegressorType, string> = {
  gradient_boosting: "GBDT + Conformal",
  mlp_ensemble: "MLP Ensemble + Conformal",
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
  const [stateWatching, setStateWatching] = useState<string[]>([]);
  const [expanded, setExpanded] = useState<string | null>(null);
  const [featureSet, setFeatureSet] = useState<FeatureSet>(REGIME_FEATURE_SET);
  const [targetMode, setTargetMode] = useState<TargetMode>("anchored_residual");
  const [regressorType, setRegressorType] = useState<RegressorType>(DEFAULT_REGRESSOR_TYPE);
  const [aggregate, setAggregate] = useState<AggregateOptions>(AGGREGATE_DEFAULTS);
  const [hyperparams, setHyperparams] = useState<Required<TrainingHyperparameters>>(
    DEFAULT_TRAINING_HYPERPARAMETERS,
  );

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
    const problem = validateAggregateOptions(aggregate);
    if (problem) {
      setError(problem);
      return;
    }
    if (hyperparams.targets.length === 0) {
      setError("Select at least one target metric to train.");
      return;
    }
    if (hyperparams.lower_quantile >= hyperparams.upper_quantile) {
      setError("Lower quantile must be strictly smaller than upper quantile.");
      return;
    }
    return run(dataset.id, () =>
      trainSurrogateModel(
        trainingRequest(
          dataset,
          featureSet,
          targetMode,
          aggregate,
          regressorType,
          hyperparams,
        ),
      ),
    );
  }

  function toggleTarget(metric: MetricName) {
    setHyperparams((prev) => {
      const exists = prev.targets.includes(metric);
      if (exists && prev.targets.length <= 1) return prev;
      return {
        ...prev,
        targets: exists
          ? prev.targets.filter((t) => t !== metric)
          : [...prev.targets, metric],
      };
    });
  }

  function backfill(dataset: SurrogateDataset) {
    setBackfilling((current) =>
      current.includes(dataset.id) ? current : [...current, dataset.id],
    );
    return run(dataset.id, () => backfillSurrogateAnchors(dataset.id));
  }

  function backfillState(dataset: SurrogateDataset) {
    setStateWatching((current) =>
      current.includes(dataset.id) ? current : [...current, dataset.id],
    );
    setExpanded(dataset.id);
    return run(dataset.id, () => backfillSurrogateAnchors(dataset.id, true));
  }

  const stateReady = useCallback(
    (id: string) =>
      setStateWatching((current) => current.filter((item) => item !== id)),
    [],
  );

  function updateAggregate<K extends keyof AggregateOptions>(
    key: K,
    value: AggregateOptions[K],
  ) {
    setAggregate((current) => ({ ...current, [key]: value }));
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
              simulated once per sample day (ADR 0014). Choose between Gradient
              Boosting with quantile/conformal intervals or a Small Neural
              Network (MLP) Ensemble with spread/conformal intervals (ADR 0025).
            </p>
          </div>
          <div className="flex flex-wrap gap-3">
            <Link
              href="/surrogate/datasets/new"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950 hover:bg-cyan-300"
            >
              + New dataset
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
            <SelectField<RegressorType>
              label="Regressor family"
              value={regressorType}
              options={REGRESSOR_TYPES.map((value) => ({
                value,
                label: REGRESSOR_LABELS[value],
              }))}
              hint={
                regressorType === "mlp_ensemble"
                  ? "5x standardized [64, 32] ReLU networks; ensemble spread + conformal calibration."
                  : "HistGradientBoosting point + quantile regressors with split-conformal margin."
              }
              onChange={setRegressorType}
            />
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
              onChange={(mode) => {
                setTargetMode(mode);
                setFeatureSet((current) => normalizeFeatureSet(current, mode));
              }}
            />
            <SelectField<FeatureSet>
              label="Feature set"
              value={featureSet}
              options={featureSetOptionsFor(targetMode)}
              hint={
                featureSet === REGIME_FEATURE_SET
                  ? "Adds 8 anchor state features; needs format 2 state anchors."
                  : targetMode === "absolute"
                    ? "Regime-informed requires anchored residual targets."
                    : undefined
              }
              onChange={setFeatureSet}
            />
          </div>

          <div className="mt-5 rounded-xl border border-slate-800 bg-slate-950/50 p-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div>
                <h3 className="text-sm font-semibold text-slate-100">
                  Target metrics ({hyperparams.targets.length} selected)
                </h3>
                <p className="mt-0.5 text-xs text-slate-400">
                  Use the 3 Climate Atlas Targets preset to exclude max-aggregated{" "}
                  <span className="font-mono">peak_core_temperature_c</span> when training
                  aggregate-trusted Global Climate Atlas surrogates (ADR 0020, ADR 0027).
                </p>
              </div>
              <div className="flex flex-wrap gap-2 text-xs">
                <button
                  type="button"
                  onClick={() =>
                    setHyperparams((prev) => ({
                      ...prev,
                      targets: [...DEFAULT_SURROGATE_TARGETS],
                    }))
                  }
                  className="rounded-lg border border-slate-700 px-2.5 py-1 text-slate-200 hover:border-cyan-600"
                >
                  4 Default Targets
                </button>
                <button
                  type="button"
                  onClick={() =>
                    setHyperparams((prev) => ({
                      ...prev,
                      targets: [...ATLAS_CORE_TARGETS],
                    }))
                  }
                  className="rounded-lg border border-cyan-700 px-2.5 py-1 text-cyan-300 hover:bg-cyan-950"
                >
                  3 Climate Atlas Targets
                </button>
              </div>
            </div>
            <div className="mt-3 flex flex-wrap gap-2">
              {ALL_SURROGATE_TARGETS.map((metric) => {
                const active = hyperparams.targets.includes(metric);
                return (
                  <button
                    key={metric}
                    type="button"
                    onClick={() => toggleTarget(metric)}
                    className={`rounded-full border px-3 py-1 text-xs transition ${
                      active
                        ? "border-cyan-500 bg-cyan-950/70 text-cyan-200"
                        : "border-slate-800 bg-slate-900 text-slate-400 hover:border-slate-600"
                    }`}
                  >
                    {METRIC_LABELS[metric] ?? metric}
                  </button>
                );
              })}
            </div>
          </div>

          <details className="mt-4 rounded-xl border border-slate-800 bg-slate-950/50 p-4">
            <summary className="cursor-pointer text-sm font-semibold">
              Estimator hyperparameters &amp; loss ({SHORT_REGRESSOR_LABELS[regressorType]})
            </summary>
            <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
              {regressorType === "gradient_boosting" ? (
                <>
                  <SelectField<PointLoss>
                    label="Point estimator loss"
                    value={hyperparams.point_loss}
                    options={POINT_LOSSES.map((loss) => ({
                      value: loss,
                      label: POINT_LOSS_LABELS[loss],
                    }))}
                    hint="L1 aligns point trees directly with the 0.05 °C MAE gate."
                    onChange={(point_loss) =>
                      setHyperparams((prev) => ({ ...prev, point_loss }))
                    }
                  />
                  <NumberField
                    label="Max boosting iterations"
                    value={hyperparams.max_iter}
                    min={20}
                    max={2000}
                    step={50}
                    onChange={(max_iter) =>
                      setHyperparams((prev) => ({ ...prev, max_iter }))
                    }
                  />
                  <NumberField
                    label="Max leaf nodes"
                    value={hyperparams.max_leaf_nodes}
                    min={8}
                    max={255}
                    step={8}
                    onChange={(max_leaf_nodes) =>
                      setHyperparams((prev) => ({ ...prev, max_leaf_nodes }))
                    }
                  />
                  <NumberField
                    label="Learning rate"
                    value={hyperparams.learning_rate}
                    min={0.01}
                    max={0.5}
                    step={0.01}
                    onChange={(learning_rate) =>
                      setHyperparams((prev) => ({ ...prev, learning_rate }))
                    }
                  />
                  <NumberField
                    label="Min samples per leaf"
                    value={hyperparams.min_samples_leaf}
                    min={1}
                    max={1000}
                    step={5}
                    onChange={(min_samples_leaf) =>
                      setHyperparams((prev) => ({ ...prev, min_samples_leaf }))
                    }
                  />
                </>
              ) : (
                <>
                  <NumberField
                    label="MLP ensemble size"
                    value={hyperparams.mlp_ensemble_size}
                    min={3}
                    max={15}
                    step={1}
                    onChange={(mlp_ensemble_size) =>
                      setHyperparams((prev) => ({ ...prev, mlp_ensemble_size }))
                    }
                  />
                  <SelectField
                    label="MLP hidden layer architecture"
                    value={hyperparams.mlp_hidden_layers.join(",")}
                    options={[
                      { value: "64,32", label: "[64, 32] (default compact)" },
                      { value: "128,64", label: "[128, 64] (medium capacity)" },
                      { value: "128,64,32", label: "[128, 64, 32] (3-layer deep)" },
                    ]}
                    onChange={(val) =>
                      setHyperparams((prev) => ({
                        ...prev,
                        mlp_hidden_layers: val.split(",").map(Number),
                      }))
                    }
                  />
                  <NumberField
                    label="Max epochs"
                    value={hyperparams.max_iter}
                    min={50}
                    max={1000}
                    step={50}
                    onChange={(max_iter) =>
                      setHyperparams((prev) => ({ ...prev, max_iter }))
                    }
                  />
                  <NumberField
                    label="L2 regularization (alpha)"
                    value={hyperparams.l2_regularization}
                    min={0}
                    max={1}
                    step={0.01}
                    onChange={(l2_regularization) =>
                      setHyperparams((prev) => ({ ...prev, l2_regularization }))
                    }
                  />
                </>
              )}
              <NumberField
                label="Lower interval quantile"
                value={hyperparams.lower_quantile}
                min={0.02}
                max={0.45}
                step={0.05}
                onChange={(lower_quantile) =>
                  setHyperparams((prev) => ({ ...prev, lower_quantile }))
                }
              />
              <NumberField
                label="Upper interval quantile"
                value={hyperparams.upper_quantile}
                min={0.55}
                max={0.98}
                step={0.05}
                onChange={(upper_quantile) =>
                  setHyperparams((prev) => ({ ...prev, upper_quantile }))
                }
              />
              <OptionalNumberField
                label="City hold-out folds"
                value={hyperparams.city_holdout_folds}
                placeholder="Exact leave-one-city"
                min={3}
                max={50}
                step={1}
                onChange={(city_holdout_folds) =>
                  setHyperparams((prev) => ({ ...prev, city_holdout_folds }))
                }
              />
            </div>
            <button
              type="button"
              onClick={() => setHyperparams(DEFAULT_TRAINING_HYPERPARAMETERS)}
              className="mt-3 text-xs text-slate-400 underline hover:text-white"
            >
              Reset hyperparameters &amp; targets
            </button>
          </details>

          <details className="mt-4 rounded-xl border border-slate-800 bg-slate-950/50 p-4">
            <summary className="cursor-pointer text-sm font-semibold">
              Aggregate acceptance (city × year × material, used by atlases)
            </summary>
            <p className="mt-2 max-w-4xl text-sm text-slate-400">
              Out-of-fold predictions are averaged per city, year and material.
              Cooling targets use only exposure-eligible days.
            </p>
            <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
              <NumberField
                label="Aggregate MAE factor"
                value={aggregate.aggregate_mae_factor}
                min={0.1}
                max={3}
                step={0.1}
                hint="Default 1.0 (not relaxed)."
                onChange={(value) => updateAggregate("aggregate_mae_factor", value)}
              />
              <OptionalNumberField
                label="Minimum air temperature"
                suffix="°C"
                value={aggregate.aggregate_minimum_air_temperature_c}
                placeholder="No threshold"
                min={-50}
                max={70}
                step={0.5}
                onChange={(value) => updateAggregate("aggregate_minimum_air_temperature_c", value)}
              />
              <OptionalNumberField
                label="Minimum solar radiation"
                suffix="W/m²"
                value={aggregate.aggregate_minimum_solar_radiation_w_m2}
                placeholder="No threshold"
                min={0}
                max={1500}
                step={10}
                onChange={(value) => updateAggregate("aggregate_minimum_solar_radiation_w_m2", value)}
              />
              <SelectField<ExposureMatchRule>
                label="Exposure match mode"
                value={aggregate.aggregate_exposure_match_mode}
                options={[
                  { value: "all", label: "All criteria must match" },
                  { value: "any", label: "Any criterion may match" },
                ]}
                onChange={(value) => updateAggregate("aggregate_exposure_match_mode", value)}
              />
            </div>
            {aggregateFactorRelaxed(aggregate) && (
              <p className="mt-3 text-sm text-amber-300">
                A factor above 1 relaxes the aggregate gate. ADR 0020 requires a recorded justification.
              </p>
            )}
            <button
              type="button"
              onClick={() => setAggregate(AGGREGATE_DEFAULTS)}
              className="mt-3 text-xs text-slate-400 underline hover:text-white"
            >
              Reset to defaults
            </button>
          </details>
        </section>

        <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900">
          <div className="flex items-center justify-between p-5">
            <h2 className="text-xl font-semibold">Datasets</h2>
            <Link
              href="/surrogate/datasets/new"
              className="rounded-lg border border-cyan-700 px-3.5 py-1.5 text-xs font-medium text-cyan-300 hover:bg-cyan-950"
            >
              + Create Sobol Dataset
            </Link>
          </div>
          <table className="w-full min-w-[64rem] text-left text-sm">
            <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-3">Name</th>
                <th className="px-5 py-3">Years</th>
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
                const open = expanded === d.id;
                return (
                  <Fragment key={d.id}>
                    <tr className="border-t border-slate-800">
                      <td className="px-5 py-3">
                        {d.name}
                        <p className="font-mono text-xs text-slate-500">
                          {d.id.slice(0, 8)}
                        </p>
                      </td>
                      <td className="px-5 py-3 font-mono text-xs">{formatYears(d.years)}</td>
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
                      <td className="space-x-2 whitespace-nowrap px-5 py-3 text-right">
                        <button
                          type="button"
                          onClick={() => setExpanded(open ? null : d.id)}
                          className="rounded-lg border border-slate-700 px-3 py-1.5 text-slate-300"
                        >
                          {open ? "Hide chunks" : "Chunks"}
                        </button>
                        {finished && missing > 0 && (
                          <button
                            type="button"
                            disabled={busy === d.id}
                            onClick={() => backfill(d)}
                            className="rounded-lg border border-amber-700 px-3 py-1.5 text-amber-300 disabled:opacity-50"
                          >
                            {backfilling.includes(d.id)
                              ? "Backfilling..."
                              : "Backfill anchors"}
                          </button>
                        )}
                        {finished && (
                          <button
                            type="button"
                            disabled={busy === d.id}
                            onClick={() => backfillState(d)}
                            title="Write metrics and state features (format 2)"
                            className="rounded-lg border border-violet-700 px-3 py-1.5 text-violet-300 disabled:opacity-50"
                          >
                            {stateWatching.includes(d.id)
                              ? "State backfill..."
                              : "Backfill state anchors"}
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
                    {open && (
                      <tr className="border-t border-slate-800">
                        <td colSpan={9} className="p-0">
                          <DatasetChunksPanel
                            datasetId={d.id}
                            watching={stateWatching.includes(d.id)}
                            onStateReady={() => stateReady(d.id)}
                          />
                        </td>
                      </tr>
                    )}
                  </Fragment>
                );
              })}
            </tbody>
          </table>
          {datasets.length === 0 && (
            <p className="p-5 text-sm text-slate-500">
              No datasets yet.{" "}
              <Link href="/surrogate/datasets/new" className="text-cyan-300 underline">
                Create a physics-labelled Sobol dataset in the browser
              </Link>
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
                <th className="px-5 py-3">Architecture &amp; Target</th>
                <th className="px-5 py-3">Years</th>
                <th className="px-5 py-3">Leave-one-city MAE</th>
                <th className="px-5 py-3">Created</th>
                <th className="px-5 py-3" />
              </tr>
            </thead>
            <tbody>
              {models.map((m) => {
                const family = m.regressor_type ?? DEFAULT_REGRESSOR_TYPE;
                return (
                  <tr key={m.id} className="border-t border-slate-800">
                    <td className="px-5 py-3">
                      <Link href={`/surrogate/models/${m.id}`} className="text-cyan-300 hover:underline">
                        {m.name}
                      </Link>
                      <p className="font-mono text-xs text-slate-500">
                        {m.id.slice(0, 8)}
                      </p>
                      {m.context_label && (
                        <p className="mt-0.5 text-xs text-slate-400">
                          {m.canonical_context === false && (
                            <span className="mr-1.5 rounded-full bg-violet-950 px-1.5 py-0.5 text-[10px] text-violet-300">
                              specialized
                            </span>
                          )}
                          {m.context_label}
                        </p>
                      )}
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
                      <span className="block font-medium text-slate-200">
                        {SHORT_REGRESSOR_LABELS[family] ?? family}
                      </span>
                      <span className="text-slate-400">
                        {TARGET_MODE_LABELS[m.target_mode] ?? m.target_mode}
                      </span>
                    </td>
                    <td className="px-5 py-3 text-xs">
                      <span className="font-mono">{formatYears(m.training_years)}</span>
                      {m.temporal_validated_uses?.length > 0 ? (
                        <span className="ml-2 rounded-full bg-emerald-950 px-2 py-0.5 text-emerald-300">
                          LOYO: {m.temporal_validated_uses.join("+")}
                        </span>
                      ) : (
                        <span className="ml-2 rounded-full bg-slate-800 px-2 py-0.5 text-slate-400">
                          {m.training_years?.length < 2 ? "single year" : "temporal checks failed"}
                        </span>
                      )}
                    </td>
                    <td className="px-5 py-3 text-xs text-slate-300">
                      {Object.entries(m.headline_mae).map(([t, v]) => (
                        <p key={t}>
                          {METRIC_LABELS[t as MetricName] ?? t}:{" "}
                          <span className="font-mono">{v?.toFixed(4)}</span>
                        </p>
                      ))}
                      {Object.entries(m.temporal_mae ?? {}).map(([t, v]) => (
                        <p key={`loyo-${t}`} className="text-slate-500">
                          LOYO {METRIC_LABELS[t as MetricName] ?? t}:{" "}
                          <span className="font-mono">{v?.toFixed(4)}</span>
                        </p>
                      ))}
                    </td>
                    <td className="px-5 py-3 text-slate-400">
                      {formatRelativeTime(m.created_at)}
                    </td>
                    <td className="space-x-3 whitespace-nowrap px-5 py-3 text-right">
                      <Link href={`/surrogate/models/${m.id}`} className="text-cyan-300 underline">
                        Details
                      </Link>
                      {m.status === "completed" && (
                        <>
                          <a
                            href={getSurrogateReportUrl(m.id)}
                            className="text-cyan-300 underline"
                          >
                            Report
                          </a>
                          <a
                            href={getSurrogateModelExportUrl(m.id, "csv")}
                            className="text-cyan-300 underline"
                          >
                            CSV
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
                      {isAtlasCapable(m) && (
                        <Link
                          href={`/surrogate/atlases/new?model=${m.id}`}
                          className="text-cyan-300 underline"
                        >
                          Atlas
                        </Link>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
          <ul className="space-y-1 p-5 text-xs text-slate-500">
            {(Object.entries(USE_DESCRIPTIONS) as [string, string][]).map(([use, text]) => (
              <li key={use}>
                <span className="font-mono text-slate-400">{use}</span>: {text}
              </li>
            ))}
            <li>Outlined badges are implied by prediction acceptance.</li>
          </ul>
        </section>
      </div>
    </main>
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

import { SaveCandidateButton } from "@/components/materials/save-candidate-button";
import {
  cancelScreening,
  getScreening,
  getScreeningExportUrl,
  getSurrogateModelContext,
} from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { METRIC_LABELS, OBJECTIVE_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { ROLE_LABELS, TERMINAL_SCREENING, simulationBudget } from "@/lib/screening";
import { TemporalBadge } from "@/components/surrogate/temporal-badge";
import type { DecisionVariableName, MetricName } from "@/types/optimization";
import type {
  CandidateRole,
  ScreeningCandidate,
  ScreeningDetail,
  ScreeningResult,
  ScreeningTargetError,
  SurrogateModelContext,
} from "@/types/surrogate";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });
const ROLE_COLORS: Record<CandidateRole, string> = { top: "#22d3ee", audit: "#f59e0b", base: "#f8fafc" };

export default function ScreeningDetailPage() {
  const { screeningId } = useParams<{ screeningId: string }>();
  const [detail, setDetail] = useState<ScreeningDetail | null>(null);
  const [modelContext, setModelContext] = useState<SurrogateModelContext | null>(null);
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

  useEffect(() => {
    const modelId = detail?.model_id;
    if (!modelId) return;
    let disposed = false;
    getSurrogateModelContext(modelId)
      .then((ctx) => {
        if (!disposed) setModelContext(ctx);
      })
      .catch(() => {
        // Optional context for material library persistence
      });
    return () => {
      disposed = true;
    };
  }, [detail?.model_id]);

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
                {detail.request.city_ids.join(", ")}
                {detail.request.city_ids.length > 1 && ` (${detail.request.city_aggregation ?? "mean"})`} ·{" "}
                {detail.request.cross_year ? `${detail.request.year}–${detail.request.year + 1}` : detail.request.year} ·{" "}
                months {detail.request.months.join(", ")} ·{" "}
                {detail.request.objective.sense} {OBJECTIVE_LABELS[detail.request.objective.metric]}
              </p>
            </div>
            <div className="flex flex-wrap items-center gap-3">
              {result && (
                <>
                  <a
                    href={getScreeningExportUrl(detail.id, "csv")}
                    className="rounded-lg bg-cyan-400 px-4 py-2 text-xs font-semibold text-slate-950"
                  >
                    Export CSV
                  </a>
                  <a
                    href={getScreeningExportUrl(detail.id, "json")}
                    className="rounded-lg border border-slate-700 px-4 py-2 text-xs text-slate-200 hover:bg-slate-800"
                  >
                    Export JSON
                  </a>
                </>
              )}
              {!terminal && (
                <button type="button" onClick={handleCancel} disabled={cancelling || Boolean(detail.cancel_requested_at)}
                  className="rounded-lg border border-red-800 px-4 py-2 text-red-300 disabled:opacity-50">
                  {detail.cancel_requested_at ? "Cancel requested…" : "Cancel"}
                </button>
              )}
            </div>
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
        {result?.recommended && (
          <Recommended
            screeningId={detail.id}
            screeningName={detail.name}
            modelContext={modelContext}
            result={result}
            candidate={result.recommended}
          />
        )}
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
      <div className="flex flex-wrap items-center gap-2 md:col-span-2 lg:col-span-4">
        <TemporalBadge status={result.temporal_status} />
        {result.interval_calibrated && (
          <span className="rounded-full bg-emerald-950 px-2.5 py-1 text-xs text-emerald-300">
            calibrated aggregate intervals
          </span>
        )}
      </div>
      {cards.map(([label, value]) => (
        <div key={label} className="rounded-xl border border-slate-800 bg-slate-900 p-5">
          <p className="text-sm text-slate-400">{label}</p>
          <p className="mt-2 text-xl font-semibold text-cyan-300">{value}</p>
        </div>
      ))}
      <p className="text-xs text-slate-500 md:col-span-2 lg:col-span-4">
        target mode {result.target_mode} · ranking {result.ranking} ·{" "}
        {result.city_aggregation ? `city aggregation ${result.city_aggregation} · ` : ""}
        {result.sampling_strategy ? `sampling ${result.sampling_strategy} · ` : ""}
        prediction {result.prediction_seconds.toFixed(2)} s ·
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

function Recommended({
  screeningId,
  screeningName,
  modelContext,
  result,
  candidate,
}: {
  screeningId: string;
  screeningName: string;
  modelContext: SurrogateModelContext | null;
  result: ScreeningResult;
  candidate: ScreeningCandidate;
}) {
  return (
    <section className={`rounded-2xl border p-6 ${candidate.physics_feasible ? "border-emerald-800 bg-emerald-950/30" : "border-red-800 bg-red-950/30"}`}>
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <p className="text-sm uppercase tracking-wide opacity-70">Recommended (physics rank 1)</p>
          <p className="mt-1 text-lg">
            {Object.entries(candidate.parameters).map(([k, v]) => `${VARIABLE_LABELS[k as DecisionVariableName] ?? k} = ${v.toFixed(3)}`).join(" · ")}
          </p>
        </div>
        <div className="flex flex-wrap items-center gap-3">
          <Link
            href={`/simulations/weather?screening=${encodeURIComponent(screeningId)}`}
            className="rounded-lg bg-cyan-400 px-4 py-2 text-xs font-semibold text-slate-950 hover:bg-cyan-300"
          >
            Simulate 2h trajectory →
          </Link>
          <Link
            href={`/global-analysis?screening=${encodeURIComponent(screeningId)}`}
            className="rounded-lg border border-cyan-700 px-4 py-2 text-xs font-medium text-cyan-300 hover:bg-cyan-950"
          >
            Global Climate Batch →
          </Link>
          {modelContext && (
            <SaveCandidateButton
              baseMaterial={modelContext.base_material}
              parameters={candidate.parameters}
              defaultName={`${screeningName} (rank-1)`}
              sourceReference={`surrogate screening ${screeningId}`}
            />
          )}
        </div>
      </div>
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
      {candidate.per_city_surrogate && Object.keys(candidate.per_city_surrogate).length > 1 && (
        <details className="mt-4 rounded-xl border border-slate-800 bg-slate-950/60 p-4 text-xs">
          <summary className="cursor-pointer font-semibold text-slate-300">
            Per-city breakdown ({Object.keys(candidate.per_city_surrogate).length} cities ·{" "}
            {result.city_aggregation ?? "mean"} rule)
          </summary>
          <div className="mt-3 overflow-x-auto">
            <table className="w-full text-left">
              <thead className="border-b border-slate-800 text-slate-400">
                <tr>
                  <th className="px-2 py-1.5">City</th>
                  {usedMetrics(result).map((m) => (
                    <th key={m} className="px-2 py-1.5">
                      {METRIC_LABELS[m]} (S / P)
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {Object.keys(candidate.per_city_surrogate).map((cid) => (
                  <tr key={cid} className="border-b border-slate-900 font-mono">
                    <td className="px-2 py-1.5 text-slate-300">{cid}</td>
                    {usedMetrics(result).map((m) => (
                      <td key={m} className="px-2 py-1.5 text-cyan-200">
                        {formatNumber(candidate.per_city_surrogate?.[cid]?.[m], 3)} /{" "}
                        {formatNumber(candidate.per_city_physics?.[cid]?.[m], 3)}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </details>
      )}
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
import {
  CITY_AGGREGATION_LABELS,
  METRIC_LABELS,
  OBJECTIVE_LABELS,
  VARIABLE_LABELS,
} from "@/lib/optimization-labels";
import { MATERIAL_COUNT_OPTIONS, acceptedUses, defaultSense, isUsableModel } from "@/lib/screening";
import { isValidCrossYearMonths } from "@/lib/simulation-comparison";
import {
  formatSurrogateModelOptionLabel,
  pickPreferredSurrogateModel,
} from "@/lib/surrogate-context";
import { SAMPLING_STRATEGY_LABELS } from "@/lib/surrogate-training";
import { TEMPORAL_LABELS, formatYears, modelTemporalStatus } from "@/lib/temporal";
import type {
  CityAggregationMode,
  DecisionVariable,
  MetricConstraint,
  MetricName,
  ObjectiveName,
  Sense,
} from "@/types/optimization";
import type { City } from "@/types/simulation";
import type {
  RankingRule,
  SamplingStrategy,
  ScreeningCreate,
  ScreeningEstimate,
  SurrogateModel,
  SurrogateModelDetail,
} from "@/types/surrogate";

const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

function defaultRequest(d: SurrogateModelDetail): ScreeningCreate {
  const metric = d.targets[0];
  return {
    name: `${d.name} screening`,
    model_id: d.id,
    city_ids: d.training_cities.length ? d.training_cities.slice(0, 3) : ["dubai"],
    city_aggregation: "mean",
    year: d.year,
    months: d.months.includes(7) ? [7] : [d.months[0]],
    cross_year: false,
    sample_days_per_month: 3,
    variables: d.variables.map((v) => ({ ...v })),
    material_count: 1024,
    seed: 0,
    sampling_strategy: null,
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
        setModelId(
          (current) =>
            current ??
            pickPreferredSurrogateModel(usable, { preferAccepted: true }),
        );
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
    if (months.length > 0) {
      setRequest((current) =>
        current
          ? {
              ...current,
              months,
              cross_year: current.cross_year && isValidCrossYearMonths(months) ? true : false,
            }
          : current,
      );
    }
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
              options={models.map((m) => ({
                value: m.id,
                label: formatSurrogateModelOptionLabel(m, acceptedUses(m).join("+")),
              }))}
              onChange={setModelId} />
            <label className="block md:col-span-2">
              <span className="mb-2 block text-sm text-slate-300">Name</span>
              <input value={request.name} onChange={(e) => update("name", e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2" />
            </label>
            <NumberField label="Weather year" value={request.year} min={1940} max={2100}
              hint={`${TEMPORAL_LABELS[modelTemporalStatus(detail, request.year, "ranking")]} · trained on ${formatYears(detail.training_years)}`}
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
          {isValidCrossYearMonths(request.months) && request.year < 2100 && (
            <label className="mt-4 flex items-center gap-3 text-sm text-slate-300">
              <input
                type="checkbox"
                checked={Boolean(request.cross_year)}
                onChange={(e) => update("cross_year", e.target.checked)}
                className="h-4 w-4 accent-cyan-400"
              />
              <span>
                Contiguous cross-year Austral season ({request.year} late-year months →{" "}
                {request.year + 1} early-year months; Stage 30)
              </span>
            </label>
          )}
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
          {request.city_ids.length > 1 && (
            <div className="mt-5 max-w-md">
              <SelectField<CityAggregationMode>
                label="Multi-city aggregation rule"
                value={request.city_aggregation ?? "mean"}
                options={(Object.keys(CITY_AGGREGATION_LABELS) as CityAggregationMode[]).map(
                  (mode) => ({ value: mode, label: CITY_AGGREGATION_LABELS[mode] }),
                )}
                hint="Equal-weight mean averages city scores equally; worst-case optimizes and verifies the hardest selected city."
                onChange={(mode) => update("city_aggregation", mode)}
              />
            </div>
          )}
        </Section>

        <Section title="Material space">
          <div className="grid gap-5 md:grid-cols-3">
            <SelectField label="Materials (Sobol, power of two)" value={String(request.material_count)}
              options={MATERIAL_COUNT_OPTIONS.map((n) => ({ value: String(n), label: n.toLocaleString() }))}
              onChange={(v) => update("material_count", Number(v))} />
            <SelectField<string>
              label="Candidate sampling strategy"
              value={request.sampling_strategy ?? "model_default"}
              options={[
                { value: "model_default", label: "Inherit model dataset default" },
                { value: "sobol_simplex", label: SAMPLING_STRATEGY_LABELS.sobol_simplex },
                { value: "sobol", label: SAMPLING_STRATEGY_LABELS.sobol },
              ]}
              onChange={(v) =>
                update(
                  "sampling_strategy",
                  v === "model_default" ? null : (v as SamplingStrategy),
                )
              }
            />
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
import { Suspense, useEffect, useMemo, useState } from "react";
import type { Data, PlotMouseEvent } from "plotly.js";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { SaveCandidateButton } from "@/components/materials/save-candidate-button";
import { EnvironmentAssumptionsFields } from "@/components/simulation/environment-assumptions-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import { TemporalBadge } from "@/components/surrogate/temporal-badge";
import {
  getCities,
  getMaterial,
  getMaterialPresets,
  getMaterialSimulationInput,
  getMaterials,
  getSurrogateModel,
  getSurrogateModelContext,
  listSurrogateModels,
  predictSurrogate,
} from "@/lib/api-client";
import {
  surrogateSweepToCsv,
  triggerTextDownload,
} from "@/lib/client-export";
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS } from "@/lib/environment-assumptions";
import { formatNumber } from "@/lib/format";
import { METRIC_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { acceptedUses } from "@/lib/screening";
import {
  buildScenarioOverridePayload,
  formatSurrogateModelOptionLabel,
  pickPreferredSurrogateModel,
} from "@/lib/surrogate-context";
import { modelTemporalStatus } from "@/lib/temporal";
import {
  materialPresetToInput,
  materialToVariableParameters,
} from "@/lib/simulation-comparison";
import {
  SWEEP_2D_FALLBACK_RESOLUTION,
  SWEEP_2D_FAST_RESOLUTION,
  build2DSweepGrid,
  clampToVariableBounds,
  reshape2DSweepMatrix,
  sweep2DToCsv,
} from "@/lib/sweep-2d";
import type { MaterialListItem, MaterialPresetItem } from "@/types/material";
import type { DecisionVariableName, MetricName } from "@/types/optimization";
import type {
  City,
  EnvironmentAssumptions,
  MaterialInput,
  PersonInput,
} from "@/types/simulation";
import type {
  SurrogateModel,
  SurrogateModelContext,
  SurrogateModelDetail,
  SurrogatePredictResponse,
} from "@/types/surrogate";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });
const SWEEP_POINTS = 41;
const DEBOUNCE_MS = 300;

type SweepDimension = "1d" | "2d";
type Resolution2DChoice = "auto" | "21" | "7";
type SurfacePlotStyle = "contour" | "heatmap";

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
  const [modelContext, setModelContext] = useState<SurrogateModelContext | null>(null);
  const [cities, setCities] = useState<City[]>([]);
  const [presets, setPresets] = useState<MaterialPresetItem[]>([]);
  const [libraryMaterials, setLibraryMaterials] = useState<MaterialListItem[]>([]);
  const [quickLoadNote, setQuickLoadNote] = useState("");
  const [loadingLibrary, setLoadingLibrary] = useState(false);

  const [cityId, setCityId] = useState("");
  const [sampleDate, setSampleDate] = useState("");
  const [parameters, setParameters] = useState<Record<string, number>>({});

  const [sweepDimension, setSweepDimension] = useState<SweepDimension>("1d");
  const [sweepVariable, setSweepVariable] = useState("");
  const [xVariable2D, setXVariable2D] = useState("");
  const [yVariable2D, setYVariable2D] = useState("");
  const [resolution2D, setResolution2D] = useState<Resolution2DChoice>("auto");
  const [surfaceStyle, setSurfaceStyle] = useState<SurfacePlotStyle>("contour");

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
  const [scenarioOverrideEnabled, setScenarioOverrideEnabled] = useState(false);
  const [overridePerson, setOverridePerson] = useState<PersonInput>({
    met: 2.4,
    walking_speed_m_s: 1.1,
    body_mass_kg: 70,
    body_surface_area_m2: 1.8,
    initial_core_temperature_c: 36.8,
    initial_skin_temperature_c: 33.7,
    position: "standing",
  });
  const [overrideStartHour, setOverrideStartHour] = useState(12);
  const [overrideDurationMinutes, setOverrideDurationMinutes] = useState(120);
  const [overrideEnv, setOverrideEnv] = useState<EnvironmentAssumptions>(
    DEFAULT_ENVIRONMENT_ASSUMPTIONS,
  );

  useEffect(() => {
    let disposed = false;
    Promise.all([
      listSurrogateModels(),
      getCities(),
      getMaterialPresets().catch(() => [] as MaterialPresetItem[]),
      getMaterials("", false)
        .then((r) => r.items)
        .catch(() => [] as MaterialListItem[]),
    ])
      .then(([modelList, cityList, presetList, libList]) => {
        if (disposed) return;
        const usable = modelList.items.filter(
          (m) => m.status === "completed" && !m.outdated,
        );
        setModels(usable);
        setCities(cityList);
        setPresets(presetList);
        setLibraryMaterials(libList);
        setSelectedId(
          (current) =>
            current ??
            pickPreferredSurrogateModel(usable, { preferAccepted: true }),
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
    Promise.all([
      getSurrogateModel(selectedId),
      getSurrogateModelContext(selectedId).catch(() => null),
    ])
      .then(([d, ctx]) => {
        if (disposed) return;
        setDetail(d);
        setModelContext(ctx);
        setParameters(d.base_parameters);
        setCityId(d.training_cities[0] ?? "");
        const month = d.months.includes(7) ? 7 : d.months[0];
        setSampleDate(`${d.year}-${String(month).padStart(2, "0")}-15`);
        setSweepVariable(d.variables[0]?.name ?? "");
        setXVariable2D(d.variables[0]?.name ?? "");
        setYVariable2D(d.variables[1]?.name ?? d.variables[0]?.name ?? "");
        if (d.variables.length < 2) {
          setSweepDimension("1d");
        }
        setTarget(d.targets[0]);
        setQuickLoadNote("");
        if (ctx) {
          setOverridePerson(ctx.person);
          setOverrideStartHour(ctx.local_start_hour);
          setOverrideDurationMinutes(ctx.duration_minutes);
          setOverrideEnv(ctx.environment_assumptions);
        }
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

  const effective2DResolution = useMemo(() => {
    if (scenarioOverrideEnabled) return SWEEP_2D_FALLBACK_RESOLUTION;
    if (resolution2D === "21") return SWEEP_2D_FAST_RESOLUTION;
    if (resolution2D === "7") return SWEEP_2D_FALLBACK_RESOLUTION;
    if (!detail) return SWEEP_2D_FAST_RESOLUTION;
    const yearNum = Number(sampleDate.slice(0, 4));
    const temporalTrusted =
      Number.isFinite(yearNum) &&
      modelTemporalStatus(detail, yearNum, "prediction") !==
        "unvalidated_extrapolation";
    const surrogateTrusted = detail.accepted && !detail.stale && temporalTrusted;
    return surrogateTrusted ? SWEEP_2D_FAST_RESOLUTION : SWEEP_2D_FALLBACK_RESOLUTION;
  }, [detail, resolution2D, sampleDate, scenarioOverrideEnabled]);

  const grid2D = useMemo(() => {
    if (!detail || sweepDimension !== "2d") return null;
    const xVar = detail.variables.find((v) => v.name === xVariable2D);
    const yVar = detail.variables.find((v) => v.name === yVariable2D);
    if (!xVar || !yVar || xVar.name === yVar.name) return null;
    return build2DSweepGrid({
      baseParameters: parameters,
      xVar,
      yVar,
      resolution: effective2DResolution,
    });
  }, [detail, sweepDimension, xVariable2D, yVariable2D, parameters, effective2DResolution]);

  const scenarioOverridePayload = useMemo(
    () =>
      buildScenarioOverridePayload({
        enabled: scenarioOverrideEnabled,
        person: overridePerson,
        localStartHour: overrideStartHour,
        durationMinutes: overrideDurationMinutes,
        environmentAssumptions: overrideEnv,
      }),
    [
      scenarioOverrideEnabled,
      overridePerson,
      overrideStartHour,
      overrideDurationMinutes,
      overrideEnv,
    ],
  );

  const requestKey =
    detail && cityId && sampleDate
      ? JSON.stringify({
          model: detail.id,
          cityId,
          sampleDate,
          parameters,
          sweepDimension,
          sweepVariable,
          xVariable2D,
          yVariable2D,
          effective2DResolution,
          scenarioOverridePayload,
        })
      : "";
  const pointKey = detail
    ? JSON.stringify({
        model: detail.id,
        cityId,
        sampleDate,
        parameters,
        scenarioOverridePayload,
      })
    : "";

  useEffect(() => {
    if (!detail || !requestKey) return;
    if (sweepDimension === "2d" && !grid2D) return;
    let disposed = false;
    const timer = window.setTimeout(() => {
      let sweepMaterials: Record<string, number>[] = [];
      if (sweepDimension === "2d" && grid2D) {
        sweepMaterials = grid2D.materials;
      } else {
        const variable = detail.variables.find((v) => v.name === sweepVariable);
        sweepMaterials = variable
          ? linspace(variable.lower, variable.upper, SWEEP_POINTS).map((x) => ({
              ...parameters,
              [variable.name]: x,
            }))
          : [];
      }
      // Stage 26 / 29: physics_fallback: true enforces authoritative ODE
      // physics evaluation whenever a model fails validation thresholds or a
      // queried weather window / material vector lies outside the training domain.
      predictSurrogate({
        model_id: detail.id,
        city_id: cityId,
        sample_date: sampleDate,
        materials: [parameters, ...sweepMaterials],
        mode: scenarioOverridePayload ? "physics" : "surrogate",
        physics_fallback: true,
        ...(scenarioOverridePayload ? { scenario_override: scenarioOverridePayload } : {}),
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
  }, [detail, cityId, sampleDate, parameters, sweepDimension, sweepVariable, grid2D, requestKey, scenarioOverridePayload]);

  function applyLoadedGarment(label: string, garment: MaterialInput) {
    if (!detail) return;
    const varNames = detail.variables.map((v) => v.name);
    const projected = materialToVariableParameters(garment, varNames);
    const merged = { ...detail.base_parameters, ...projected };
    const { clamped, clampedNames } = clampToVariableBounds(merged, detail.variables);
    setParameters(clamped);
    setQuickLoadNote(
      clampedNames.length > 0
        ? `Loaded "${label}" (${clampedNames.join(", ")} clamped to model domain).`
        : `Loaded "${label}" into baseline parameters.`,
    );
  }

  function handleLoadPreset(slug: string) {
    if (!slug) return;
    const preset = presets.find((p) => p.slug === slug);
    if (!preset) return;
    applyLoadedGarment(preset.name, materialPresetToInput(preset));
  }

  async function handleLoadLibraryMaterial(materialId: string) {
    if (!materialId) return;
    setLoadingLibrary(true);
    try {
      const mat = await getMaterial(materialId);
      const latest = [...mat.versions].sort((a, b) => b.version_number - a.version_number)[0];
      if (!latest) return;
      const simInput = await getMaterialSimulationInput(latest.id);
      applyLoadedGarment(`${mat.name} (v${latest.version_number})`, simInput);
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "Unable to load library material",
      );
    } finally {
      setLoadingLibrary(false);
    }
  }

  async function verify() {
    if (!detail) return;
    setVerifying(true);
    try {
      const data = await predictSurrogate({
        model_id: detail.id,
        city_id: cityId,
        sample_date: sampleDate,
        materials: [parameters],
        mode: scenarioOverridePayload ? "physics" : "both",
        physics_fallback: true,
        ...(scenarioOverridePayload ? { scenario_override: scenarioOverridePayload } : {}),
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
  const sweep = useMemo(() => current?.predictions.slice(1) ?? [], [current]);
  const checked =
    verification?.key === pointKey ? verification.data.predictions[0] : null;
  const quantiles = detail
    ? `${detail.training.lower_quantile * 100}–${detail.training.upper_quantile * 100} %`
    : "";

  const matrix2D = useMemo(() => {
    if (sweepDimension !== "2d" || !grid2D || sweep.length !== grid2D.materials.length) {
      return null;
    }
    return reshape2DSweepMatrix({
      predictions: sweep,
      xValues: grid2D.xValues,
      yValues: grid2D.yValues,
      target,
    });
  }, [sweepDimension, grid2D, sweep, target]);

  const xs = sweepDimension === "1d" ? sweep.map((p) => p.parameters[sweepVariable]) : [];
  const value = (i: number) =>
    sweep[i]?.source === "surrogate" ? sweep[i]?.surrogate?.[target] : undefined;
  const hasSurrogateValues = sweep.some(
    (p) => p.source === "surrogate" && p.surrogate?.[target] != null,
  );
  const hasPhysicsFallback = sweep.some((p) => p.source === "physics");
  const allPhysicsFallback =
    sweep.length > 0 && sweep.every((p) => p.source === "physics");
  const verifiedPhysicsCurrent =
    checked?.physics?.[target] ?? point?.physics?.[target];

  const chart1D: Data[] =
    sweepDimension === "1d"
      ? [
          ...(hasSurrogateValues
            ? [
                {
                  x: xs,
                  y: sweep.map((_, i) => value(i)?.upper ?? null),
                  type: "scatter" as const,
                  mode: "lines" as const,
                  line: { width: 0 },
                  showlegend: false,
                  hoverinfo: "skip" as const,
                },
                {
                  x: xs,
                  y: sweep.map((_, i) => value(i)?.lower ?? null),
                  type: "scatter" as const,
                  mode: "lines" as const,
                  line: { width: 0 },
                  fill: "tonexty" as const,
                  fillcolor: "rgba(34,211,238,0.16)",
                  name: `${quantiles} surrogate interval`,
                },
                {
                  x: xs,
                  y: sweep.map((_, i) => value(i)?.value ?? null),
                  type: "scatter" as const,
                  mode: "lines" as const,
                  name: allPhysicsFallback ? "Surrogate (untrusted reference)" : "Surrogate (trusted)",
                  line: {
                    color: "#22d3ee",
                    width: allPhysicsFallback ? 2 : 3,
                    dash: (allPhysicsFallback ? "dot" : "solid") as "dot" | "solid",
                  },
                },
              ]
            : []),
          ...(hasPhysicsFallback
            ? [
                {
                  x: xs,
                  y: sweep.map((p) => p.physics?.[target] ?? null),
                  type: "scatter" as const,
                  mode: (allPhysicsFallback ? "lines" : "lines+markers") as
                    | "lines"
                    | "lines+markers",
                  name: current?.scenario_overridden
                    ? "Physics (scenario override)"
                    : "Physics (fallback enforced)",
                  line: { color: "#10b981", width: 3 },
                  marker: { color: "#10b981", size: 7 },
                },
              ]
            : []),
          ...(point?.surrogate?.[target] && point.source === "surrogate"
            ? [
                {
                  x: [parameters[sweepVariable]],
                  y: [point.surrogate[target]!.value],
                  type: "scatter" as const,
                  mode: "markers" as const,
                  name: "Current design (surrogate)",
                  marker: { color: "#f8fafc", size: 12 },
                },
              ]
            : []),
          ...(verifiedPhysicsCurrent !== undefined
            ? [
                {
                  x: [parameters[sweepVariable]],
                  y: [verifiedPhysicsCurrent],
                  type: "scatter" as const,
                  mode: "markers" as const,
                  name: "Current design (physics)",
                  marker: {
                    color: "#10b981",
                    size: 12,
                    symbol: "diamond" as const,
                  },
                },
              ]
            : []),
        ]
      : [];

  const chart2D: Data[] =
    sweepDimension === "2d" && grid2D && matrix2D
      ? [
          (surfaceStyle === "contour"
            ? {
                type: "contour" as const,
                x: grid2D.xValues,
                y: grid2D.yValues,
                z: matrix2D.z,
                colorscale: "Viridis",
                contours: { coloring: "heatmap", showlabels: true },
                colorbar: { title: { text: METRIC_LABELS[target] } },
                name: METRIC_LABELS[target],
              }
            : {
                type: "heatmap" as const,
                x: grid2D.xValues,
                y: grid2D.yValues,
                z: matrix2D.z,
                colorscale: "Viridis",
                colorbar: { title: { text: METRIC_LABELS[target] } },
                name: METRIC_LABELS[target],
              }) as Data,
          {
            type: "scatter" as const,
            mode: "markers" as const,
            x: [parameters[xVariable2D]],
            y: [parameters[yVariable2D]],
            name: "Selected design",
            marker: {
              color: "#f8fafc",
              size: 12,
              line: { color: "#0f172a", width: 2 },
            },
          },
          ...(matrix2D.bestCell
            ? [
                {
                  type: "scatter" as const,
                  mode: "markers" as const,
                  x: [matrix2D.bestCell.x],
                  y: [matrix2D.bestCell.y],
                  name: `Grid optimum (${formatNumber(matrix2D.bestCell.value, 3)})`,
                  marker: {
                    color: "#fbbf24",
                    size: 14,
                    symbol: "star" as const,
                    line: { color: "#0f172a", width: 1.5 },
                  },
                },
              ]
            : []),
        ]
      : [];

  function handle2DPlotClick(event: Readonly<PlotMouseEvent>) {
    const pt = event.points?.[0];
    const xVal = pt?.x;
    const yVal = pt?.y;
    if (typeof xVal !== "number" || typeof yVal !== "number") return;
    setParameters((prev) => ({
      ...prev,
      [xVariable2D]: Number(xVal.toFixed(5)),
      [yVariable2D]: Number(yVal.toFixed(5)),
    }));
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate" className="hover:text-white">
            Surrogate models
          </Link>{" "}
          / <span className="text-slate-200">Quick sweep</span>
        </nav>
        <h1 className="text-3xl font-bold">Quick Material Sweep (1D &amp; 2D Contour)</h1>
        <p className="max-w-4xl text-slate-400">
          Millisecond surrogate predictions are served across 1D sensitivity curves or 2D
          contour/heatmap grids when the selected model passes per-day prediction thresholds
          and the queried window lies inside the training domain. Whenever thresholds are
          exceeded or a point falls out of domain, the solver automatically enforces
          authoritative physics evaluation (ADR 0011, ADR 0026, ADR 0029).
        </p>

        {error && (
          <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}
        {current && current.physics_evaluations > 0 && (
          <div className="rounded-lg border border-emerald-800 bg-emerald-950/40 p-3 text-sm text-emerald-200">
            Mandatory physics fallback active: {current.physics_evaluations} point(s)
            evaluated directly by the two-node ODE physics solver (threshold / domain gate).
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
                label: formatSurrogateModelOptionLabel(m, uses),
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
          <details className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <summary className="cursor-pointer text-sm font-semibold text-slate-200">
              Scenario override (physics only) — activity schedule, start hour, duration &amp; environment
              {scenarioOverrideEnabled && (
                <span className="ml-2 rounded-full bg-emerald-950 px-2.5 py-0.5 text-xs text-emerald-300">
                  active (direct ODE physics)
                </span>
              )}
            </summary>
            <p className="mt-2 max-w-4xl text-xs text-slate-400">
              Surrogate models are bound to their training context ({detail.context_label || `start ${detail.local_start_hour}:00, ${detail.duration_minutes} min`}).
              Enabling scenario override evaluates the 1D ({SWEEP_POINTS} pts) or 2D ({SWEEP_2D_FALLBACK_RESOLUTION}×{SWEEP_2D_FALLBACK_RESOLUTION} pts) sweep directly with the two-node ODE physics solver under custom activity/schedule, time-of-day, or microclimate assumptions.
            </p>
            <label className="mt-4 flex cursor-pointer items-center gap-2.5 text-sm text-slate-200">
              <input
                type="checkbox"
                checked={scenarioOverrideEnabled}
                onChange={(e) => setScenarioOverrideEnabled(e.target.checked)}
                className="h-4 w-4 accent-emerald-400"
              />
              <span>Enable custom scenario override (enforces mode=&quot;physics&quot;)</span>
            </label>
            {scenarioOverrideEnabled && (
              <div className="mt-5 space-y-6 border-t border-slate-800 pt-5">
                <div className="grid gap-5 sm:grid-cols-2 max-w-xl">
                  <NumberField
                    label="Local start hour"
                    value={overrideStartHour}
                    min={0}
                    max={23}
                    step={1}
                    onChange={(v) => setOverrideStartHour(Math.trunc(v))}
                  />
                  <NumberField
                    label="Exposure duration (min)"
                    value={overrideDurationMinutes}
                    min={30}
                    max={480}
                    step={10}
                    onChange={(v) => setOverrideDurationMinutes(Math.trunc(v))}
                  />
                </div>
                <div className="rounded-xl border border-slate-800 bg-slate-950/50 p-4">
                  <h3 className="mb-3 text-sm font-semibold text-slate-200">Person &amp; Activity Schedule</h3>
                  <PersonInputFields
                    person={overridePerson}
                    durationMinutes={overrideDurationMinutes}
                    onChange={setOverridePerson}
                    onDurationChange={(mins) => setOverrideDurationMinutes(Math.trunc(mins))}
                  />
                </div>
                <EnvironmentAssumptionsFields
                  value={overrideEnv}
                  onChange={setOverrideEnv}
                />
              </div>
            )}
          </details>
        )}

        {detail && (
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <div className="flex flex-wrap items-center justify-between gap-4">
              <div>
                <h2 className="text-xl font-semibold">Design &amp; Sweep Mode</h2>
                <p className="mt-1 text-sm text-slate-400">
                  Context fixed by the model: start {detail.local_start_hour}:00,{" "}
                  {detail.duration_minutes} min exposure.
                </p>
              </div>

              <div className="flex flex-wrap items-center gap-2 text-xs">
                <button
                  type="button"
                  aria-pressed={sweepDimension === "1d"}
                  onClick={() => setSweepDimension("1d")}
                  className={`rounded-lg border px-3.5 py-1.5 font-medium ${
                    sweepDimension === "1d"
                      ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                      : "border-slate-700 text-slate-300 hover:bg-slate-800"
                  }`}
                >
                  1D Curve ({SWEEP_POINTS} pts)
                </button>
                <button
                  type="button"
                  disabled={detail.variables.length < 2}
                  aria-pressed={sweepDimension === "2d"}
                  onClick={() => setSweepDimension("2d")}
                  className={`rounded-lg border px-3.5 py-1.5 font-medium disabled:opacity-40 ${
                    sweepDimension === "2d"
                      ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                      : "border-slate-700 text-slate-300 hover:bg-slate-800"
                  }`}
                >
                  2D Contour / Heatmap
                </button>
              </div>
            </div>

            {(presets.length > 0 || libraryMaterials.length > 0) && (
              <div className="mt-4 flex flex-wrap items-center gap-3 rounded-xl border border-slate-800 bg-slate-950/70 p-3.5 text-xs">
                <span className="font-medium text-slate-300">Quick-load baseline garment:</span>
                {presets.length > 0 && (
                  <select
                    aria-label="Load literature preset into sweep"
                    value=""
                    onChange={(e) => handleLoadPreset(e.target.value)}
                    className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-slate-200"
                  >
                    <option value="">Load Literature Preset…</option>
                    {presets.map((p) => (
                      <option key={p.slug} value={p.slug}>
                        {p.name}
                      </option>
                    ))}
                  </select>
                )}
                {libraryMaterials.length > 0 && (
                  <select
                    aria-label="Load library material into sweep"
                    value=""
                    disabled={loadingLibrary}
                    onChange={(e) => void handleLoadLibraryMaterial(e.target.value)}
                    className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-slate-200 disabled:opacity-50"
                  >
                    <option value="">
                      {loadingLibrary ? "Loading version…" : "Load Material Library Garment…"}
                    </option>
                    {libraryMaterials.map((m) => (
                      <option key={m.id} value={m.id}>
                        {m.name} {m.latest_version_number ? `(v${m.latest_version_number})` : ""}
                      </option>
                    ))}
                  </select>
                )}
                <button
                  type="button"
                  onClick={() => {
                    setParameters(detail.base_parameters);
                    setQuickLoadNote("Reset to model base garment parameters.");
                  }}
                  className="rounded-lg border border-slate-700 px-3 py-1.5 text-slate-300 hover:bg-slate-800"
                >
                  Reset to model base
                </button>
                {quickLoadNote && <span className="text-cyan-300/90">{quickLoadNote}</span>}
              </div>
            )}

            {sweepDimension === "2d" && detail.variables.length >= 2 && (
              <div className="mt-4 grid gap-4 rounded-xl border border-cyan-900/50 bg-slate-950/60 p-4 md:grid-cols-2 lg:grid-cols-4">
                <SelectField
                  label="2D X-Axis Variable"
                  value={xVariable2D}
                  options={detail.variables.map((v) => ({
                    value: v.name,
                    label: VARIABLE_LABELS[v.name as DecisionVariableName] ?? v.name,
                  }))}
                  onChange={(nextX) => {
                    setXVariable2D(nextX);
                    if (nextX === yVariable2D) {
                      const fallbackY = detail.variables.find((v) => v.name !== nextX)?.name;
                      if (fallbackY) setYVariable2D(fallbackY);
                    }
                  }}
                />
                <SelectField
                  label="2D Y-Axis Variable"
                  value={yVariable2D}
                  options={detail.variables
                    .filter((v) => v.name !== xVariable2D)
                    .map((v) => ({
                      value: v.name,
                      label: VARIABLE_LABELS[v.name as DecisionVariableName] ?? v.name,
                    }))}
                  onChange={setYVariable2D}
                />
                <SelectField<Resolution2DChoice>
                  label="2D Grid Resolution"
                  value={resolution2D}
                  options={[
                    {
                      value: "auto",
                      label: `Auto (${effective2DResolution}×${effective2DResolution} = ${effective2DResolution ** 2} pts)`,
                    },
                    { value: "21", label: "21 × 21 (441 pts · fast surrogate)" },
                    { value: "7", label: "7 × 7 (49 pts · full physics fallback)" },
                  ]}
                  onChange={setResolution2D}
                />
                <SelectField<SurfacePlotStyle>
                  label="Surface Rendering"
                  value={surfaceStyle}
                  options={[
                    { value: "contour", label: "Iso-contour map" },
                    { value: "heatmap", label: "Discrete cell heatmap" },
                  ]}
                  onChange={setSurfaceStyle}
                />
              </div>
            )}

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
                  {sweepDimension === "1d" ? (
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
                  ) : (
                    <span className="mt-1 block text-xs text-slate-500">
                      {v.name === xVariable2D
                        ? "2D X-axis sweep variable"
                        : v.name === yVariable2D
                          ? "2D Y-axis sweep variable"
                          : "Fixed slice value across 2D surface"}
                    </span>
                  )}
                </label>
              ))}
            </div>
          </section>
        )}

        {point && detail && (
          <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
            <div className="flex flex-wrap items-center justify-between gap-4">
              <h2 className="text-xl font-semibold">Current design</h2>
              <div className="flex flex-wrap items-center gap-3 text-xs">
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
                <span
                  className={`rounded-full px-2.5 py-1 ${
                    point.source === "physics"
                      ? "bg-emerald-950 text-emerald-300"
                      : "bg-slate-800 text-slate-300"
                  }`}
                >
                  source: {point.source}
                </span>
                <TemporalBadge status={current?.temporal_status} />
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
                  onClick={() => void verify()}
                  disabled={verifying || point.source === "physics"}
                  className="rounded-lg border border-emerald-700 px-3 py-1.5 text-emerald-300 disabled:opacity-50"
                >
                  {point.source === "physics"
                    ? "Physics active"
                    : verifying
                      ? "Running physics…"
                      : "Verify with physics"}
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
                  const s =
                    point.source === "surrogate"
                      ? point.surrogate?.[t]
                      : checked?.surrogate?.[t] ?? point.surrogate?.[t];
                  const surrogateUntrusted = point.source !== "surrogate" && s != null;
                  const physics = checked?.physics?.[t] ?? point.physics?.[t];
                  return (
                    <tr key={t} className="border-b border-slate-800">
                      <td className="px-3 py-2 text-slate-300">
                        {METRIC_LABELS[t]}
                      </td>
                      <td className="px-3 py-2 font-mono text-cyan-300">
                        {formatNumber(s?.value, 4)}
                        {surrogateUntrusted && (
                          <span className="ml-2 rounded bg-amber-950 px-1.5 py-0.5 font-sans text-[11px] text-amber-300">
                            untrusted
                          </span>
                        )}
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
            <div className="mt-5 flex flex-wrap items-center gap-3 border-t border-slate-800 pt-4">
              <Link
                href={`/simulations/weather?surrogate_model=${encodeURIComponent(detail.id)}&city=${encodeURIComponent(cityId)}&date=${encodeURIComponent(sampleDate)}&params=${encodeURIComponent(JSON.stringify(parameters))}`}
                className="rounded-lg bg-cyan-400 px-4 py-2 text-xs font-semibold text-slate-950 hover:bg-cyan-300"
              >
                Simulate 2h transient trajectory →
              </Link>
              <Link
                href={`/global-analysis?surrogate_model=${encodeURIComponent(detail.id)}&params=${encodeURIComponent(JSON.stringify(parameters))}`}
                className="rounded-lg border border-cyan-700 px-3.5 py-2 text-xs font-medium text-cyan-300 hover:bg-cyan-950"
              >
                Global Climate Batch →
              </Link>
              {modelContext && (
                <SaveCandidateButton
                  baseMaterial={modelContext.base_material}
                  parameters={parameters}
                  defaultName={`${detail.name} (${cityId} ${sampleDate})`}
                  sourceReference={`surrogate sweep model ${detail.id}`}
                />
              )}
              {sweepDimension === "1d" && sweep.length > 0 && (
                <button
                  type="button"
                  onClick={() =>
                    triggerTextDownload(
                      `surrogate-sweep-${cityId}-${sweepVariable}.csv`,
                      surrogateSweepToCsv({
                        sweepVariable,
                        targets: detail.targets,
                        currentPoint: point,
                        verifiedPoint: checked,
                        sweepPoints: sweep,
                      }),
                      "text/csv;charset=utf-8",
                    )
                  }
                  className="rounded-lg border border-cyan-800 px-3.5 py-2 text-xs text-cyan-300 hover:bg-cyan-950"
                >
                  Export 1D Sweep CSV
                </button>
              )}
              {sweepDimension === "2d" && grid2D && sweep.length === grid2D.materials.length && (
                <button
                  type="button"
                  onClick={() =>
                    triggerTextDownload(
                      `surrogate-sweep-2d-${cityId}-${xVariable2D}-vs-${yVariable2D}.csv`,
                      sweep2DToCsv({
                        xName: xVariable2D,
                        yName: yVariable2D,
                        target,
                        xValues: grid2D.xValues,
                        yValues: grid2D.yValues,
                        predictions: sweep,
                      }),
                      "text/csv;charset=utf-8",
                    )
                  }
                  className="rounded-lg border border-cyan-800 px-3.5 py-2 text-xs text-cyan-300 hover:bg-cyan-950"
                >
                  Export 2D Grid CSV
                </button>
              )}
              {sweep.length > 0 && (
                <button
                  type="button"
                  onClick={() =>
                    triggerTextDownload(
                      `surrogate-sweep-${sweepDimension}-${cityId}.json`,
                      JSON.stringify(
                        {
                          model_id: detail.id,
                          city_id: cityId,
                          sample_date: sampleDate,
                          dimension: sweepDimension,
                          sweep_variable: sweepDimension === "1d" ? sweepVariable : undefined,
                          x_variable_2d: sweepDimension === "2d" ? xVariable2D : undefined,
                          y_variable_2d: sweepDimension === "2d" ? yVariable2D : undefined,
                          current_parameters: parameters,
                          prediction: current,
                          verification:
                            verification?.key === pointKey ? verification.data : null,
                        },
                        null,
                        2,
                      ),
                      "application/json;charset=utf-8",
                    )
                  }
                  className="rounded-lg border border-slate-700 px-3.5 py-2 text-xs text-slate-300 hover:bg-slate-800"
                >
                  Export Sweep JSON
                </button>
              )}
            </div>
          </section>
        )}

        {sweepDimension === "1d" && sweep.length > 0 && detail && (
          <section className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
            <h2 className="mb-4 text-xl font-semibold">
              {METRIC_LABELS[target]} vs{" "}
              {VARIABLE_LABELS[sweepVariable as DecisionVariableName] ??
                sweepVariable}
            </h2>
            <Plot
              data={chart1D}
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

        {sweepDimension === "2d" && grid2D && matrix2D && detail && (
          <section className="overflow-hidden rounded-2xl border border-slate-800 bg-slate-900 p-4">
            <div className="mb-3 flex flex-wrap items-center justify-between gap-3 px-2">
              <div>
                <h2 className="text-xl font-semibold">
                  2D {surfaceStyle === "contour" ? "Contour" : "Heatmap"}: {METRIC_LABELS[target]}
                </h2>
                <p className="mt-1 text-xs text-slate-400">
                  {grid2D.xValues.length} × {grid2D.yValues.length} grid ({matrix2D.validCount} valid cells
                  {matrix2D.invalidCount > 0
                    ? `, ${matrix2D.invalidCount} physically impossible optical combinations masked`
                    : ""}
                  ). Click any point on the surface to load its coordinates into Current Design.
                </p>
              </div>
              {matrix2D.bestCell && (
                <button
                  type="button"
                  onClick={() => setParameters(matrix2D.bestCell!.parameters)}
                  className="rounded-lg border border-amber-700 bg-amber-950/50 px-3.5 py-1.5 text-xs font-medium text-amber-200 hover:bg-amber-950"
                >
                  Jump to grid optimum ({formatNumber(matrix2D.bestCell.value, 3)})
                </button>
              )}
            </div>
            <Plot
              data={chart2D}
              onClick={handle2DPlotClick}
              layout={{
                autosize: true,
                height: 480,
                paper_bgcolor: "#0f172a",
                plot_bgcolor: "#0f172a",
                font: { color: "#cbd5e1" },
                margin: { l: 75, r: 40, t: 20, b: 65 },
                xaxis: {
                  title: {
                    text:
                      VARIABLE_LABELS[xVariable2D as DecisionVariableName] ??
                      xVariable2D,
                  },
                  gridcolor: "#334155",
                },
                yaxis: {
                  title: {
                    text:
                      VARIABLE_LABELS[yVariable2D as DecisionVariableName] ??
                      yVariable2D,
                  },
                  gridcolor: "#334155",
                },
                legend: { orientation: "h", y: -0.2 },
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

### File: `frontend/src/app/weather/compare/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";

import { SelectField } from "@/components/forms/select-field";
import { TextField } from "@/components/forms/text-field";
import { compareWeatherSources, getCities } from "@/lib/api-client";
import {
  triggerTextDownload,
  weatherComparisonToCsv,
} from "@/lib/client-export";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import {
  AGREEMENT_TONE_CLASS,
  COMPARISON_MAX_DAYS,
  WEATHER_SOURCE_IDS,
  agreementTone,
  daySpan,
  defaultComparisonWindow,
  weatherSourceLabel,
} from "@/lib/weather-sources";
import type { City } from "@/types/simulation";
import type {
  SkyLongwaveCheck,
  WeatherComparisonResponse,
  WeatherSourceId,
} from "@/types/weather";

/** Stage 22 (ADR 0022): hour-by-hour agreement of two reanalysis sources at one site. */
export default function WeatherComparePage() {
  const window0 = useMemo(() => defaultComparisonWindow(), []);
  const [cities, setCities] = useState<City[]>([]);
  const [cityId, setCityId] = useState("");
  const [startDate, setStartDate] = useState(window0.start);
  const [endDate, setEndDate] = useState(window0.end);
  const [sourceA, setSourceA] = useState<WeatherSourceId>("open_meteo_era5");
  const [sourceB, setSourceB] = useState<WeatherSourceId>("nasa_power");
  const [result, setResult] = useState<WeatherComparisonResponse | null>(null);
  const [running, setRunning] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    getCities()
      .then((response) => {
        if (disposed) return;
        setCities(response);
        setCityId((current) => current || response[0]?.id || "");
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load cities");
      });
    return () => {
      disposed = true;
    };
  }, []);

  const span = daySpan(startDate, endDate);
  const problems: string[] = [];
  if (!cityId) problems.push("Select a city.");
  if (span === 0) problems.push("End date must not be before start date.");
  if (span > COMPARISON_MAX_DAYS) problems.push(`A comparison covers at most ${COMPARISON_MAX_DAYS} days.`);
  if (sourceA === sourceB) problems.push("Choose two different sources.");

  async function submit() {
    if (problems.length > 0) return;
    setRunning(true);
    setError("");
    try {
      setResult(
        await compareWeatherSources({
          city_id: cityId,
          start_date: startDate,
          end_date: endDate,
          sources: [sourceA, sourceB],
        }),
      );
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Comparison failed");
    } finally {
      setRunning(false);
    }
  }

  const sourceOptions = WEATHER_SOURCE_IDS.map((id) => ({ value: id, label: weatherSourceLabel(id) }));

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/weather" className="hover:text-white">Weather data</Link> /{" "}
          <span className="text-slate-200">Compare sources</span>
        </nav>
        <header>
          <h1 className="text-3xl font-bold">Compare Weather Sources</h1>
          <p className="mt-2 max-w-4xl text-slate-400">
            Aligns two sources hour by hour at one site and reports bias, error and correlation per
            variable, the GHI timing lag, and how well the model sky longwave matches a source that
            provides measured-style downwelling longwave.
          </p>
        </header>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="mb-4 flex flex-wrap items-center gap-2 text-xs">
            <span className="text-slate-400">Quick window presets:</span>
            <button
              type="button"
              onClick={() => {
                setStartDate(window0.start);
                setEndDate(window0.end);
              }}
              className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-600"
            >
              NH Summer Month ({window0.start.slice(0, 4)}-07)
            </button>
            <button
              type="button"
              onClick={() => {
                const yr = window0.start.slice(0, 4);
                setStartDate(`${yr}-01-01`);
                setEndDate(`${yr}-01-31`);
              }}
              className="rounded-lg border border-slate-700 px-3 py-1 text-slate-300 hover:border-cyan-600"
            >
              SH Summer / NH Winter ({window0.start.slice(0, 4)}-01)
            </button>
            <button
              type="button"
              onClick={() => {
                const yr = window0.start.slice(0, 4);
                setStartDate(`${yr}-01-01`);
                setEndDate(`${yr}-12-31`);
              }}
              className="rounded-lg border border-cyan-800 bg-cyan-950/50 px-3 py-1 text-cyan-300 hover:border-cyan-500"
            >
              Full Annual Reanalysis ({window0.start.slice(0, 4)}-01-01 → {window0.start.slice(0, 4)}-12-31)
            </button>
          </div>

          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-5">
            <SelectField
              label="City"
              value={cityId}
              options={
                cities.length
                  ? cities.map((city) => ({
                      value: city.id,
                      label: `${city.name}${city.custom ? " (custom)" : ""}`,
                    }))
                  : [{ value: "", label: "Loading…" }]
              }
              onChange={setCityId}
            />
            <TextField label="Start date" type="date" value={startDate} onChange={setStartDate} />
            <TextField label="End date" type="date" value={endDate}
              hint={span > 0 ? `${span} day(s), max ${COMPARISON_MAX_DAYS}` : undefined}
              onChange={setEndDate} />
            <SelectField<WeatherSourceId> label="Source A" value={sourceA} options={sourceOptions} onChange={setSourceA} />
            <SelectField<WeatherSourceId> label="Source B" value={sourceB} options={sourceOptions} onChange={setSourceB} />
          </div>

          {problems.length > 0 && cities.length > 0 && (
            <ul className="mt-4 list-inside list-disc text-sm text-amber-300">
              {problems.map((problem) => <li key={problem}>{problem}</li>)}
            </ul>
          )}

          <button
            type="button"
            onClick={() => void submit()}
            disabled={running || problems.length > 0}
            className="mt-5 rounded-xl bg-cyan-400 px-6 py-2.5 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {running ? "Comparing…" : "Compare"}
          </button>
          {running && (
            <p className="mt-2 text-xs text-slate-500">
              Uncached months are downloaded from both providers first; this can take a while.
            </p>
          )}
        </section>

        {error && (
          <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        {result && <ComparisonResult result={result} />}
      </div>
    </main>
  );
}

function ComparisonResult({ result }: { result: WeatherComparisonResponse }) {
  const [a, b] = result.sources;
  const best = result.ghi_best_lag_hours;
  const substitutionEntries = Object.entries(result.substitutions).filter(([, items]) => items.length > 0);
  const skyGroups = groupBySource(result.sky_longwave);

  return (
    <>
      <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
        <div className="flex flex-wrap items-center justify-between gap-4">
          <h2 className="text-xl font-semibold">
            {result.city.name} · {result.start_date} → {result.end_date}
          </h2>
          <div className="flex gap-2">
            <button
              type="button"
              onClick={() =>
                triggerTextDownload(
                  `weather-compare-${result.city.id}-${result.start_date}.csv`,
                  weatherComparisonToCsv(result),
                  "text/csv;charset=utf-8",
                )
              }
              className="rounded-lg bg-cyan-400 px-4 py-1.5 text-xs font-semibold text-slate-950"
            >
              Export CSV
            </button>
            <button
              type="button"
              onClick={() =>
                triggerTextDownload(
                  `weather-compare-${result.city.id}-${result.start_date}.json`,
                  JSON.stringify(result, null, 2),
                  "application/json;charset=utf-8",
                )
              }
              className="rounded-lg border border-slate-700 px-4 py-1.5 text-xs text-slate-200 hover:bg-slate-800"
            >
              Export JSON
            </button>
          </div>
        </div>
        <dl className="mt-4 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
          <Pair label="Aligned hours" value={String(result.aligned_hours)} />
          <Pair label="Source A" value={weatherSourceLabel(a)} />
          <Pair label="Source B" value={weatherSourceLabel(b)} />
          <Pair
            label="Best GHI lag"
            value={best == null ? "—" : `${best > 0 ? "+" : ""}${best} h`}
            tone={best == null ? undefined : best === 0 ? "text-emerald-300" : "text-amber-300"}
          />
        </dl>

        <dl className="mt-4 grid gap-2 text-xs sm:grid-cols-2">
          {Object.entries(result.payload_sha256).map(([source, sha]) => (
            <div key={source}>
              <dt className="inline text-slate-500">{weatherSourceLabel(source)} payload: </dt>
              <dd className="inline font-mono text-slate-400" title={sha ?? undefined}>
                {sha ? `${sha.slice(0, 16)}…` : "—"}
              </dd>
            </div>
          ))}
        </dl>

        {result.warnings.length > 0 && (
          <ul className="mt-4 list-inside list-disc space-y-1 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-300">
            {result.warnings.map((warning) => <li key={warning}>{warning}</li>)}
          </ul>
        )}

        {substitutionEntries.length > 0 && (
          <div className="mt-4 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm">
            <p className="font-semibold text-amber-300">Substituted variables</p>
            {substitutionEntries.map(([source, items]) => (
              <div key={source} className="mt-2">
                <p className="text-xs text-amber-200">{weatherSourceLabel(source)}</p>
                <ul className="list-inside list-disc text-xs text-amber-300">
                  {items.map((item) => <li key={item}>{item}</li>)}
                </ul>
              </div>
            ))}
          </div>
        )}
      </section>

      <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
        <h2 className="text-xl font-semibold">Variable agreement</h2>
        <p className="mt-1 text-sm text-slate-400">
          Bias is B − A. Correlation colour: |r| ≥ 0.9 good, ≥ 0.7 fair, otherwise poor.
        </p>
        <div className="mt-4 overflow-x-auto">
          <table className="w-full min-w-200 text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr>
                <th className="px-3 py-2">Variable</th>
                <th className="px-3 py-2">n</th>
                <th className="px-3 py-2">Mean A</th>
                <th className="px-3 py-2">Mean B</th>
                <th className="px-3 py-2">Bias (B − A)</th>
                <th className="px-3 py-2">MAE</th>
                <th className="px-3 py-2">RMSE</th>
                <th className="px-3 py-2">r</th>
              </tr>
            </thead>
            <tbody>
              {result.variables.map((row) => (
                <tr key={row.variable} className="border-b border-slate-800 align-top">
                  <td className="px-3 py-2">
                    <span className="block text-slate-200">
                      {row.variable} <span className="text-xs text-slate-500">[{row.unit}]</span>
                    </span>
                    {row.note && <span className="block text-xs text-slate-500">{row.note}</span>}
                  </td>
                  <td className="px-3 py-2 text-slate-300">{row.n}</td>
                  <td className="px-3 py-2 text-slate-300">{formatNumber(row.mean_a, 2)}</td>
                  <td className="px-3 py-2 text-slate-300">{formatNumber(row.mean_b, 2)}</td>
                  <td className="px-3 py-2 text-slate-300">{formatSignedNumber(row.bias_b_minus_a, 2)}</td>
                  <td className="px-3 py-2 text-slate-300">{formatNumber(row.mae, 2)}</td>
                  <td className="px-3 py-2 text-slate-300">{formatNumber(row.rmse, 2)}</td>
                  <td className={`px-3 py-2 font-semibold ${AGREEMENT_TONE_CLASS[agreementTone(row)]}`}>
                    {formatNumber(row.pearson_r, 3)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <div className="grid gap-6 lg:grid-cols-[2fr_3fr]">
        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">GHI timing lag</h2>
          <p className="mt-1 text-sm text-slate-400">
            Correlation r(GHI_A(t), GHI_B(t + lag)). A best lag other than 0 h points to a
            time-stamp convention mismatch.
          </p>
          <table className="mt-4 w-full text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr>
                <th className="px-3 py-2">Lag</th>
                <th className="px-3 py-2">n</th>
                <th className="px-3 py-2">r</th>
              </tr>
            </thead>
            <tbody>
              {result.ghi_lag.map((row) => {
                const isBest = best != null && row.lag_hours === best;
                const highlight = isBest
                  ? best === 0
                    ? "bg-emerald-950/50 text-emerald-300"
                    : "bg-amber-950/50 text-amber-300"
                  : "text-slate-300";
                return (
                  <tr key={row.lag_hours} className={`border-b border-slate-800 ${highlight}`}>
                    <td className="px-3 py-2 font-mono">
                      {row.lag_hours > 0 ? "+" : ""}
                      {row.lag_hours} h{isBest && " (best)"}
                    </td>
                    <td className="px-3 py-2">{row.n}</td>
                    <td className="px-3 py-2">{formatNumber(row.pearson_r, 3)}</td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Sky longwave check</h2>
          <p className="mt-1 text-sm text-slate-400">
            {result.reference_longwave_source
              ? `Model downwelling longwave from each source's weather, per sky method, against the longwave reported by ${weatherSourceLabel(result.reference_longwave_source)}.`
              : "Neither source provides downwelling longwave, so there is no reference."}
          </p>
          {skyGroups.length > 0 && (
            <div className="mt-4 overflow-x-auto">
              <table className="w-full min-w-160 text-left text-sm">
                <thead className="border-b border-slate-700 text-slate-400">
                  <tr>
                    <th className="px-3 py-2">Sky method</th>
                    <th className="px-3 py-2">n</th>
                    <th className="px-3 py-2">Model</th>
                    <th className="px-3 py-2">Reference</th>
                    <th className="px-3 py-2">Bias</th>
                    <th className="px-3 py-2">RMSE</th>
                    <th className="px-3 py-2">r</th>
                  </tr>
                </thead>
                <tbody>
                  {skyGroups.map(([source, rows]) => (
                    <SkyGroup key={source} source={source} rows={rows} />
                  ))}
                </tbody>
              </table>
              <p className="mt-2 text-xs text-slate-500">Fluxes in W/m².</p>
            </div>
          )}
        </section>
      </div>
    </>
  );
}

function SkyGroup({ source, rows }: { source: string; rows: SkyLongwaveCheck[] }) {
  return (
    <>
      <tr className="border-b border-slate-800 bg-slate-950/60">
        <td colSpan={7} className="px-3 py-2 text-xs font-semibold text-cyan-300">
          Weather from {weatherSourceLabel(source)}
        </td>
      </tr>
      {rows.map((row) => (
        <tr key={`${source}-${row.sky_method}`} className="border-b border-slate-800 text-slate-300">
          <td className="px-3 py-2 font-mono text-xs">{row.sky_method}</td>
          <td className="px-3 py-2">{row.n}</td>
          <td className="px-3 py-2">{formatNumber(row.mean_model_w_m2, 1)}</td>
          <td className="px-3 py-2">{formatNumber(row.mean_reference_w_m2, 1)}</td>
          <td className="px-3 py-2">{formatSignedNumber(row.bias_w_m2, 1)}</td>
          <td className="px-3 py-2">{formatNumber(row.rmse_w_m2, 1)}</td>
          <td className={`px-3 py-2 font-semibold ${AGREEMENT_TONE_CLASS[agreementTone(row)]}`}>
            {formatNumber(row.pearson_r, 3)}
          </td>
        </tr>
      ))}
    </>
  );
}

function groupBySource(rows: SkyLongwaveCheck[]): [string, SkyLongwaveCheck[]][] {
  const groups = new Map<string, SkyLongwaveCheck[]>();
  for (const row of rows) {
    const list = groups.get(row.source) ?? [];
    list.push(row);
    groups.set(row.source, list);
  }
  return [...groups.entries()];
}

function Pair({ label, value, tone }: { label: string; value: string; tone?: string }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className={`mt-1 ${tone ?? "text-slate-200"}`}>{value}</dd>
    </div>
  );
}

```

### File: `frontend/src/app/weather/page.tsx`
```tsx
"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";

import { CustomSitesPanel } from "@/components/weather/custom-sites-panel";
import { WeatherCatalogPanel } from "@/components/weather/weather-catalog-panel";
import { WeatherHistoryPanel } from "@/components/weather/weather-history-panel";
import { WeatherPrefetchPanel } from "@/components/weather/weather-prefetch-panel";
import { WeatherRefreshPanel } from "@/components/weather/weather-refresh-panel";
import { WeatherSourcesTable } from "@/components/weather/weather-sources-table";
import { getCities, getWeatherSources } from "@/lib/api-client";
import type { City } from "@/types/simulation";
import type { WeatherSourceInfo } from "@/types/weather";

/** Stage 22, 24 & 26 (ADR 0022/0024/0026): weather sources, hourly explorer, schedule & refresh, custom sites, prefetch and catalog. */
export default function WeatherDataPage() {
  const [sources, setSources] = useState<WeatherSourceInfo[] | null>(null);
  const [cities, setCities] = useState<City[]>([]);
  const [citiesVersion, setCitiesVersion] = useState(0);
  const [catalogVersion, setCatalogVersion] = useState(0);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    getWeatherSources()
      .then((response) => {
        if (!disposed) setSources(response);
      })
      .catch((caught: unknown) => {
        if (!disposed)
          setError(caught instanceof Error ? caught.message : "Unable to load sources");
      });
    return () => {
      disposed = true;
    };
  }, []);

  useEffect(() => {
    let disposed = false;
    getCities()
      .then((response) => {
        if (!disposed) setCities(response);
      })
      .catch((caught: unknown) => {
        if (!disposed)
          setError(caught instanceof Error ? caught.message : "Unable to load cities");
      });
    return () => {
      disposed = true;
    };
  }, [citiesVersion]);

  const refreshCities = useCallback(() => setCitiesVersion((value) => value + 1), []);
  const refreshCatalog = useCallback(() => setCatalogVersion((value) => value + 1), []);

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl space-y-8 px-6 py-10">
        <header className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">
              Stage 22, 24 &amp; 26 · ADR 0022 / ADR 0024 / ADR 0026
            </p>
            <h1 className="mt-2 text-3xl font-bold">Weather Data</h1>
            <p className="mt-3 max-w-3xl text-slate-400">
              Historical reanalysis and near-real-time NWP sources, interactive
              hourly series inspection and CSV/JSON export, live scheduled and
              on-demand updates, user-registered sites, bulk prefetch, and cache
              catalog.
            </p>
          </div>
          <Link
            href="/weather/compare"
            className="rounded-xl border border-cyan-700 px-5 py-2.5 text-sm font-semibold text-cyan-300 hover:bg-cyan-950"
          >
            Compare sources →
          </Link>
        </header>

        {error && (
          <div
            role="alert"
            className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300"
          >
            {error}
          </div>
        )}

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-4 text-xl font-semibold">Sources</h2>
          {sources === null ? (
            <p className="text-sm text-slate-400">Loading…</p>
          ) : (
            <WeatherSourcesTable sources={sources} />
          )}
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">
            Hourly Meteorological Time-Series Explorer &amp; Export
          </h2>
          <p className="mb-5 mt-1 text-sm text-slate-400">
            Inspect cleaned hourly temperature, humidity, wind, shortwave
            (GHI/DNI/DHI), cloud cover, soil temperature, and CERES downwelling
            longwave for any city and export raw CSV, JSON, or Apache Parquet tables.
          </p>
          <WeatherHistoryPanel cities={cities} onFetched={refreshCatalog} />
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">
            Scheduled &amp; On-Demand Recent Weather Refresh
          </h2>
          <p className="mb-5 mt-1 text-sm text-slate-400">
            Configure background Celery Beat schedules or update trailing 7-day
            near-real-time weather (Open-Meteo Forecast, 0-day latency) and the
            latest complete reanalysis month on demand.
          </p>
          <WeatherRefreshPanel cities={cities} onFinished={refreshCatalog} />
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-4 text-xl font-semibold">Custom sites</h2>
          <CustomSitesPanel onSitesChanged={refreshCities} />
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="text-xl font-semibold">Bulk Historical Prefetch</h2>
          <p className="mb-5 mt-1 text-sm text-slate-400">
            Downloads whole months per city into the local cache so later batches,
            optimizations and screenings start without network access. Already
            cached months are skipped.
          </p>
          <WeatherPrefetchPanel cities={cities} onFinished={refreshCatalog} />
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-4 text-xl font-semibold">Cache catalog</h2>
          <WeatherCatalogPanel cities={cities} version={catalogVersion} />
        </section>
      </div>
    </main>
  );
}

```

### File: `frontend/src/components/atlas/atlas-map.tsx`
```tsx
"use client";

import { useEffect, useMemo, useRef } from "react";
import type * as GeoJSON from "geojson";
import * as maplibregl from "maplibre-gl";

import {
  type AtlasMapMetric,
  ATLAS_METRIC_LABELS,
  ATLAS_METRIC_UNITS,
  COOLING_HIGH_RGB,
  COOLING_LOW_RGB,
  NEGATIVE_COLOR,
  coolingDomainFor,
  isGridCityId,
  toFeatureCollection,
  toGridCellFeatureCollection,
} from "@/lib/atlas";
import { formatNumber } from "@/lib/format";
import type { AtlasCityPrediction } from "@/types/atlas";

const POINT_SOURCE_ID = "atlas-cities";
const CIRCLE_LAYER_ID = "atlas-city-circles";
const GRID_SOURCE_ID = "atlas-grid-cells";
const GRID_FILL_LAYER_ID = "atlas-grid-fill";
const GRID_LINE_LAYER_ID = "atlas-grid-line";

const EMPTY_POINTS: GeoJSON.FeatureCollection<GeoJSON.Point> = {
  type: "FeatureCollection",
  features: [],
};
const EMPTY_POLYGONS: GeoJSON.FeatureCollection<GeoJSON.Polygon> = {
  type: "FeatureCollection",
  features: [],
};

export default function AtlasMap({
  cities,
  metric = "annual_mean_skin_cooling_c",
  gridResolutionDeg = null,
}: {
  cities: AtlasCityPrediction[];
  metric?: AtlasMapMetric;
  gridResolutionDeg?: number | null;
}) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);

  const isGrid = useMemo(
    () =>
      (gridResolutionDeg != null && gridResolutionDeg > 0) ||
      (cities.length > 0 && cities.every((c) => isGridCityId(c.city_id))),
    [cities, gridResolutionDeg],
  );
  const effectiveRes = gridResolutionDeg && gridResolutionDeg > 0 ? gridResolutionDeg : 5.0;

  const pointData = useMemo(
    () => (isGrid ? EMPTY_POINTS : toFeatureCollection(cities, metric)),
    [cities, isGrid, metric],
  );
  const gridData = useMemo(
    () => (isGrid ? toGridCellFeatureCollection(cities, effectiveRes, metric) : EMPTY_POLYGONS),
    [cities, effectiveRes, isGrid, metric],
  );
  const domain = useMemo(() => coolingDomainFor(cities, metric), [cities, metric]);
  const pointRef = useRef<GeoJSON.FeatureCollection>(pointData);
  const gridRef = useRef<GeoJSON.FeatureCollection>(gridData);

  useEffect(() => {
    if (!containerRef.current) return;

    const map = new maplibregl.Map({
      container: containerRef.current,
      style: {
        version: 8,
        sources: {
          openstreetmap: {
            type: "raster",
            tiles: ["https://tile.openstreetmap.org/{z}/{x}/{y}.png"],
            tileSize: 256,
            attribution: "© OpenStreetMap contributors",
          },
        },
        layers: [{ id: "openstreetmap", type: "raster", source: "openstreetmap" }],
      },
      center: [20, 15],
      zoom: 1.2,
      minZoom: 1,
      maxZoom: 12,
    });
    mapRef.current = map;
    map.addControl(new maplibregl.NavigationControl(), "top-right");
    map.addControl(new maplibregl.FullscreenControl(), "top-right");

    const openPopup = (
      p: Record<string, unknown>,
      coordinates: [number, number],
      clickLng: number,
    ) => {
      const target = coordinates.slice() as [number, number];
      while (Math.abs(clickLng - target[0]) > 180) {
        target[0] += clickLng > target[0] ? 360 : -360;
      }
      const trusted = p.source === "surrogate";
      const share = num(p.in_domain_share);
      new maplibregl.Popup({ closeButton: true, closeOnClick: true, maxWidth: "320px" })
        .setLngLat(target)
        .setHTML(`
          <div style="color:#0f172a;min-width:240px;line-height:1.5">
            <strong style="display:block;font-size:16px">${escapeHtml(String(p.city_name ?? ""))}</strong>
            <div style="color:#475569;font-size:13px">${escapeHtml(String(p.country ?? ""))}</div>
            <hr style="border:0;border-top:1px solid #cbd5e1;margin:8px 0" />
            <div><strong>Skin cooling:</strong> ${formatNumber(num(p.skin_value ?? p.value), 2, " °C")}
              [${formatNumber(num(p.skin_lower ?? p.lower), 2)}, ${formatNumber(num(p.skin_upper ?? p.upper), 2)}]</div>
            ${
              num(p.set_value) !== null
                ? `<div><strong>SET* cooling:</strong> ${formatNumber(num(p.set_value), 2, " °C")}
                    [${formatNumber(num(p.set_lower), 2)}, ${formatNumber(num(p.set_upper), 2)}]</div>`
                : ""
            }
            ${
              num(p.heat_load_value) !== null
                ? `<div><strong>Heat-load red.:</strong> ${formatNumber(num(p.heat_load_value), 1, " W/m²")}</div>`
                : ""
            }
            ${
              num(p.net_comfort_value) !== null
                ? `<div><strong>Net comfort:</strong> ${formatNumber(num(p.net_comfort_value), 1, " °C·h")}</div>`
                : ""
            }
            ${
              num(p.overcooling_value) !== null
                ? `<div><strong>Overcooling:</strong> ${formatNumber(num(p.overcooling_value), 1, " °C·h")}</div>`
                : ""
            }
            <div><strong>Adaptation rate:</strong> ${formatNumber(num(p.adaptation_rate_percent), 0, " %")}</div>
            <div><strong>In-domain weight:</strong> ${share === null ? "—" : `${(share * 100).toFixed(0)} %`}</div>
            <div><strong>Rank:</strong> ${num(p.rank) ?? "—"}</div>
            <div style="margin-top:4px;color:${trusted ? "#047857" : "#b45309"}">
              ${trusted ? "Surrogate value" : "Physics required (out of domain / indicative)"}
            </div>
          </div>`)
        .addTo(map);
    };

    map.on("load", () => {
      map.addSource(GRID_SOURCE_ID, { type: "geojson", data: gridRef.current });
      map.addLayer({
        id: GRID_FILL_LAYER_ID,
        type: "fill",
        source: GRID_SOURCE_ID,
        paint: {
          "fill-color": ["get", "color"],
          "fill-opacity": ["get", "fill_opacity"],
        },
      });
      map.addLayer({
        id: GRID_LINE_LAYER_ID,
        type: "line",
        source: GRID_SOURCE_ID,
        paint: {
          "line-color": ["get", "stroke"],
          "line-width": ["get", "stroke_width"],
        },
      });

      map.addSource(POINT_SOURCE_ID, { type: "geojson", data: pointRef.current });
      map.addLayer({
        id: CIRCLE_LAYER_ID,
        type: "circle",
        source: POINT_SOURCE_ID,
        paint: {
          "circle-radius": 8,
          "circle-color": ["get", "color"],
          "circle-opacity": ["get", "opacity"],
          "circle-stroke-color": ["get", "stroke"],
          "circle-stroke-width": ["get", "stroke_width"],
        },
      });

      map.on("click", CIRCLE_LAYER_ID, (event) => {
        const feature = event.features?.[0];
        if (!feature || feature.geometry.type !== "Point") return;
        const p = (feature.properties ?? {}) as Record<string, unknown>;
        openPopup(p, (feature.geometry as GeoJSON.Point).coordinates as [number, number], event.lngLat.lng);
      });

      map.on("click", GRID_FILL_LAYER_ID, (event) => {
        const feature = event.features?.[0];
        if (!feature) return;
        const p = (feature.properties ?? {}) as Record<string, unknown>;
        const lng = num(p.center_lng) ?? event.lngLat.lng;
        const lat = num(p.center_lat) ?? event.lngLat.lat;
        openPopup(p, [lng, lat], event.lngLat.lng);
      });

      for (const layerId of [CIRCLE_LAYER_ID, GRID_FILL_LAYER_ID]) {
        map.on("mouseenter", layerId, () => { map.getCanvas().style.cursor = "pointer"; });
        map.on("mouseleave", layerId, () => { map.getCanvas().style.cursor = ""; });
      }
    });

    return () => {
      map.remove();
      mapRef.current = null;
    };
  }, []);

  useEffect(() => {
    pointRef.current = pointData;
    gridRef.current = gridData;
    const map = mapRef.current;
    if (!map || !map.isStyleLoaded()) return;
    (map.getSource(POINT_SOURCE_ID) as maplibregl.GeoJSONSource | undefined)?.setData(pointData);
    (map.getSource(GRID_SOURCE_ID) as maplibregl.GeoJSONSource | undefined)?.setData(gridData);
  }, [pointData, gridData]);

  const gradient = `linear-gradient(to right, rgb(${COOLING_LOW_RGB.join(",")}), rgb(${COOLING_HIGH_RGB.join(",")}))`;

  return (
    <div className="relative">
      <div ref={containerRef} className="h-[32rem] w-full overflow-hidden rounded-2xl" aria-label="Climate atlas map" />
      <div className="pointer-events-none absolute bottom-4 left-4 z-10 space-y-2 rounded-lg bg-white/95 px-4 py-3 text-xs text-slate-900 shadow-lg">
        <p className="font-semibold">
          {ATLAS_METRIC_LABELS[metric] ?? "Annual mean skin cooling"}
          {isGrid ? ` · ${effectiveRes}° Land Grid` : ""}
        </p>
        <div className="flex items-center gap-2">
          <span>{formatNumber(domain[0], 2)}</span>
          <span className="h-2 w-32 rounded" style={{ background: gradient }} />
          <span>{formatNumber(domain[1], 2)} {ATLAS_METRIC_UNITS[metric] ?? "°C"}</span>
        </div>
        {metric !== "overcooling_degree_hours" && (
          <p className="flex items-center gap-2">
            <span
              className={`h-3 w-3 ${isGrid ? "rounded-xs" : "rounded-full"}`}
              style={{ backgroundColor: NEGATIVE_COLOR }}
            />{" "}
            {metric === "net_comfort_benefit_degree_hours"
              ? "net comfort loss (overcooling exceeds relief)"
              : "warmer / higher load than control"}
          </p>
        )}
        <p className="flex items-center gap-2">
          <span
            className={`h-3 w-3 border-2 border-amber-500 ${
              isGrid ? "rounded-xs bg-slate-400/40" : "rounded-full bg-transparent"
            }`}
          />{" "}
          physics required (out of domain)
        </p>
      </div>
    </div>
  );
}

function num(value: unknown): number | null {
  if (value === null || value === undefined || value === "" || value === "null") return null;
  const n = Number(value);
  return Number.isFinite(n) ? n : null;
}

function escapeHtml(value: string): string {
  return value.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;" })[c]!);
}

```

### File: `frontend/src/components/atlas/atlas-material-editor.tsx`
```tsx
"use client";

import { useState } from "react";

import { formatNumber } from "@/lib/format";
import { MAX_ATLAS_MATERIALS, uniqueLabel } from "@/lib/atlas";
import { VARIABLE_LABELS } from "@/lib/optimization-labels";
import {
  materialPresetToInput,
  materialToVariableParameters,
} from "@/lib/simulation-comparison";
import {
  FOUR_LITERATURE_ARCHETYPE_SLUGS,
  clampToVariableBounds,
} from "@/lib/sweep-2d";
import type { AtlasMaterial } from "@/types/atlas";
import type { MaterialListItem, MaterialPresetItem } from "@/types/material";
import type { DecisionVariable, DecisionVariableName } from "@/types/optimization";
import type { MaterialInput } from "@/types/simulation";

type Props = {
  variables: DecisionVariable[];
  base: Record<string, number>;
  materials: AtlasMaterial[];
  presets?: MaterialPresetItem[];
  libraryMaterials?: MaterialListItem[];
  onResolveLibraryMaterial?: (materialId: string) => Promise<{
    label: string;
    material: MaterialInput;
  } | null>;
  disabled?: boolean;
  onChange: (materials: AtlasMaterial[]) => void;
};

export function AtlasMaterialEditor({
  variables,
  base,
  materials,
  presets = [],
  libraryMaterials = [],
  onResolveLibraryMaterial,
  disabled = false,
  onChange,
}: Props) {
  const [presetNote, setPresetNote] = useState("");
  const [loadingLibrary, setLoadingLibrary] = useState(false);

  const variableNames = variables.map((v) => v.name);

  const update = (index: number, next: AtlasMaterial) =>
    onChange(materials.map((m, i) => (i === index ? next : m)));

  function projectGarment(label: string, garment: MaterialInput, existingLabels: string[]): {
    entry: AtlasMaterial;
    clampedNames: string[];
  } {
    const projected = materialToVariableParameters(garment, variableNames);
    const merged = { ...base, ...projected };
    const { clamped, clampedNames } = clampToVariableBounds(merged, variables);
    return {
      entry: {
        label: uniqueLabel(existingLabels, label.slice(0, 80)),
        parameters: clamped,
      },
      clampedNames,
    };
  }

  function add() {
    const source = materials.at(-1)?.parameters ?? base;
    onChange([
      ...materials,
      { label: uniqueLabel(materials.map((m) => m.label), "Candidate"), parameters: { ...source } },
    ]);
  }

  function handleAddPreset(slug: string) {
    if (!slug || materials.length >= MAX_ATLAS_MATERIALS) return;
    const preset = presets.find((p) => p.slug === slug);
    if (!preset) return;
    const { entry, clampedNames } = projectGarment(
      preset.name,
      materialPresetToInput(preset),
      materials.map((m) => m.label),
    );
    onChange([...materials, entry]);
    setPresetNote(
      clampedNames.length > 0
        ? `Loaded "${entry.label}" (${clampedNames.join(", ")} clamped to model bounds).`
        : `Loaded literature preset "${entry.label}".`,
    );
  }

  function handleLoadFourArchetypes() {
    const chosen = FOUR_LITERATURE_ARCHETYPE_SLUGS.map((slug) =>
      presets.find((p) => p.slug === slug),
    ).filter((p): p is MaterialPresetItem => Boolean(p));
    if (chosen.length === 0) return;

    const built: AtlasMaterial[] = [];
    const clampedUnion = new Set<string>();
    for (const preset of chosen.slice(0, MAX_ATLAS_MATERIALS)) {
      const { entry, clampedNames } = projectGarment(
        preset.name,
        materialPresetToInput(preset),
        built.map((m) => m.label),
      );
      built.push(entry);
      for (const name of clampedNames) clampedUnion.add(name);
    }
    onChange(built);
    setPresetNote(
      clampedUnion.size > 0
        ? `Loaded ${built.length} literature archetypes (${[...clampedUnion].join(", ")} clamped to model domain).`
        : `Loaded ${built.length} literature archetypes for side-by-side climate query.`,
    );
  }

  async function handleAddLibraryMaterial(materialId: string) {
    if (!materialId || !onResolveLibraryMaterial || materials.length >= MAX_ATLAS_MATERIALS) return;
    setLoadingLibrary(true);
    try {
      const resolved = await onResolveLibraryMaterial(materialId);
      if (!resolved) return;
      const { entry, clampedNames } = projectGarment(
        resolved.label,
        resolved.material,
        materials.map((m) => m.label),
      );
      onChange([...materials, entry]);
      setPresetNote(
        clampedNames.length > 0
          ? `Loaded library material "${entry.label}" (${clampedNames.join(", ")} clamped to model bounds).`
          : `Loaded library material "${entry.label}".`,
      );
    } finally {
      setLoadingLibrary(false);
    }
  }

  return (
    <div className="space-y-4">
      {(presets.length > 0 || libraryMaterials.length > 0) && (
        <div className="flex flex-wrap items-center gap-3 rounded-xl border border-slate-800 bg-slate-950/70 p-3.5 text-xs">
          <span className="font-medium text-slate-300">Quick-load garments:</span>
          {presets.length > 0 && (
            <>
              <select
                aria-label="Add literature preset to atlas query"
                value=""
                disabled={disabled || materials.length >= MAX_ATLAS_MATERIALS}
                onChange={(e) => handleAddPreset(e.target.value)}
                className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-slate-200 disabled:opacity-50"
              >
                <option value="">+ Add Literature Preset…</option>
                {presets.map((p) => (
                  <option key={p.slug} value={p.slug}>
                    {p.name}
                  </option>
                ))}
              </select>
              <button
                type="button"
                disabled={disabled}
                onClick={handleLoadFourArchetypes}
                className="rounded-lg border border-cyan-800 bg-cyan-950/50 px-3 py-1.5 font-medium text-cyan-300 hover:bg-cyan-950 disabled:opacity-40"
              >
                Load 4 Literature Archetypes
              </button>
            </>
          )}
          {libraryMaterials.length > 0 && onResolveLibraryMaterial && (
            <select
              aria-label="Add library material to atlas query"
              value=""
              disabled={disabled || loadingLibrary || materials.length >= MAX_ATLAS_MATERIALS}
              onChange={(e) => void handleAddLibraryMaterial(e.target.value)}
              className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-slate-200 disabled:opacity-50"
            >
              <option value="">
                {loadingLibrary ? "Loading library version…" : "+ Add Library Material…"}
              </option>
              {libraryMaterials.map((m) => (
                <option key={m.id} value={m.id}>
                  {m.name} {m.latest_version_number ? `(v${m.latest_version_number})` : ""}
                </option>
              ))}
            </select>
          )}
          {presetNote && <span className="text-cyan-300/90">{presetNote}</span>}
        </div>
      )}

      {materials.map((material, index) => (
        <div key={index} className="rounded-xl border border-slate-800 bg-slate-950/50 p-4">
          <div className="mb-4 flex items-center gap-3">
            <input
              value={material.label}
              maxLength={100}
              disabled={disabled}
              onChange={(e) => update(index, { ...material, label: e.target.value })}
              className="flex-1 rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-white outline-none focus:border-cyan-500 disabled:opacity-50"
            />
            <button
              type="button"
              disabled={disabled || materials.length <= 1}
              onClick={() => onChange(materials.filter((_, i) => i !== index))}
              className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-300 hover:bg-slate-800 disabled:opacity-40"
            >
              Remove
            </button>
          </div>

          <div className="grid gap-5 md:grid-cols-2">
            {variables.map((v) => {
              const value = material.parameters[v.name] ?? base[v.name] ?? v.lower;
              return (
                <label key={v.name} className="block">
                  <span className="flex justify-between text-sm text-slate-300">
                    <span>{VARIABLE_LABELS[v.name as DecisionVariableName] ?? v.name}</span>
                    <span className="font-mono text-cyan-300">{formatNumber(value, 3)}</span>
                  </span>
                  <input
                    type="range"
                    min={v.lower}
                    max={v.upper}
                    step={(v.upper - v.lower) / 200}
                    value={value}
                    disabled={disabled}
                    onChange={(e) =>
                      update(index, {
                        ...material,
                        parameters: { ...material.parameters, [v.name]: Number(e.target.value) },
                      })
                    }
                    className="mt-2 w-full accent-cyan-400"
                  />
                  <span className="mt-1 flex justify-between text-xs text-slate-500">
                    <span>{v.lower}</span>
                    <span>model range</span>
                    <span>{v.upper}</span>
                  </span>
                </label>
              );
            })}
          </div>
        </div>
      ))}

      <button
        type="button"
        disabled={disabled || materials.length >= MAX_ATLAS_MATERIALS}
        onClick={add}
        className="rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300 disabled:opacity-40"
      >
        Add material ({materials.length}/{MAX_ATLAS_MATERIALS})
      </button>
    </div>
  );
}
```

### File: `frontend/src/components/atlas/atlas-results-table.tsx`
```tsx
import { formatInterval } from "@/lib/atlas";
import { formatNumber } from "@/lib/format";
import type { AtlasCityPrediction, AtlasMaterialResult } from "@/types/atlas";

export function AtlasResultsTable({ materials }: { materials: AtlasMaterialResult[] }) {
  const withCities = materials.filter((m) => m.cities.length > 0);
  if (withCities.length === 0) return null;

  const lookups = withCities.map((m) => new Map(m.cities.map((c) => [c.city_id, c])));
  const rows = withCities[0].cities;

  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900">
      <div className="p-5">
        <h2 className="text-xl font-semibold">City × material</h2>
        <p className="mt-1 text-sm text-slate-400">
          Intervals are weighted means of per-day surrogate intervals, not calibrated annual intervals.
          * = degree-hours scaled up from in-domain days.
        </p>
      </div>
      <table className="w-full min-w-[60rem] text-left text-sm">
        <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
          <tr>
            <th className="px-4 py-3">City</th>
            <th className="px-4 py-3">In-domain</th>
            {withCities.map((m) => <th key={m.label} className="px-4 py-3">{m.label}</th>)}
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.city_id} className="border-t border-slate-800 align-top">
              <td className="px-4 py-3">
                {row.city_name}
                <p className="text-xs text-slate-500">{row.country}</p>
              </td>
              <td className="px-4 py-3">
                {(row.in_domain_share * 100).toFixed(0)} %
                {row.source === "physics_required" && <p className="text-xs text-amber-300">physics required</p>}
              </td>
              {lookups.map((lookup, j) => (
                <Cell key={withCities[j].label} city={lookup.get(row.city_id)} />
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function Cell({ city }: { city: AtlasCityPrediction | undefined }) {
  if (!city) return <td className="px-4 py-3 text-slate-600">—</td>;
  const trusted = city.source === "surrogate";
  return (
    <td className={`px-4 py-3 font-mono text-xs ${trusted ? "text-slate-200" : "text-slate-500"}`}>
      <p>ΔT_sk {formatInterval(city.annual_mean_skin_cooling_c)} °C</p>
      {city.annual_mean_set_cooling_c && (
        <p className="text-emerald-300/90">ΔSET* {formatInterval(city.annual_mean_set_cooling_c)} °C</p>
      )}
      <p>
        rate {formatNumber(city.adaptation_rate_percent, 0)} % [{formatNumber(city.adaptation_rate_lower_percent, 0)},{" "}
        {formatNumber(city.adaptation_rate_upper_percent, 0)}]
      </p>
      <p>
        °C·h avoided {formatNumber(city.skin_excess_degree_hours_avoided?.value, 1)}
        {city.degree_hours_extrapolated && " *"}
      </p>
      {city.annual_mean_heat_load_reduction_w_m2 && (
        <p className="text-sky-300/90">
          ΔQ_load {formatInterval(city.annual_mean_heat_load_reduction_w_m2, 1)} W/m²
        </p>
      )}
      {city.net_comfort_benefit_degree_hours && (
        <p className="text-teal-300/90">
          net SET* {formatInterval(city.net_comfort_benefit_degree_hours, 1)} °C·h
        </p>
      )}
      {city.overcooling_degree_hours && (
        <p className="text-amber-300/90">
          overcool {formatInterval(city.overcooling_degree_hours, 1)} °C·h
        </p>
      )}
      {(city.rc_mean_sweat_loss_g || city.peak_dehydration_percent) && (
        <p className="text-slate-400">
          {city.rc_mean_sweat_loss_g ? `sweat ${formatNumber(city.rc_mean_sweat_loss_g.value, 0)} g` : ""}
          {city.rc_mean_sweat_loss_g && city.peak_dehydration_percent ? " · " : ""}
          {city.peak_dehydration_percent
            ? `peak dehyd. ${formatNumber(city.peak_dehydration_percent.value, 2)} %`
            : ""}
        </p>
      )}
      {city.rank !== null && <p className="mt-1 font-semibold text-cyan-300">rank {city.rank}</p>}
    </td>
  );
}
```

### File: `frontend/src/components/atlas/atlas-verification-panel.tsx`
```tsx
"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { getAtlasVerification } from "@/lib/api-client";
import {
  ATLAS_METRIC_LABELS,
  VERDICT_LABELS,
  verificationVerdict,
  type VerificationVerdict,
} from "@/lib/atlas";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import { isTerminalBatchStatus } from "@/lib/global-batch-progress";
import { VARIABLE_LABELS } from "@/lib/optimization-labels";
import type { AtlasVerificationComparison, AtlasVerificationRecord } from "@/types/atlas";
import type { DecisionVariableName } from "@/types/optimization";

const POLL_MS = 10000;
const VERDICT_STYLES: Record<VerificationVerdict, string> = {
  passed: "border-emerald-800 bg-emerald-950 text-emerald-300",
  failed: "border-red-800 bg-red-950 text-red-300",
  provisional: "border-amber-800 bg-amber-950 text-amber-300",
  not_evaluated: "border-slate-700 bg-slate-950 text-slate-400",
};

export function AtlasVerificationPanel({ atlasId, record }: { atlasId: string; record: AtlasVerificationRecord }) {
  const [comparison, setComparison] = useState<AtlasVerificationComparison | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const next = await getAtlasVerification(atlasId, record.batch_id);
        if (disposed) return;
        setComparison(next);
        setError("");
        if (!isTerminalBatchStatus(next.batch_status)) timer = window.setTimeout(load, POLL_MS);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load verification");
        timer = window.setTimeout(load, POLL_MS * 2);
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [atlasId, record.batch_id]);

  const verdict = comparison ? verificationVerdict(comparison) : null;

  return (
    <article className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h3 className="text-lg font-semibold">{record.label}</h3>
          <p className="mt-1 font-mono text-xs text-slate-500">
            {Object.entries(record.parameters)
              .map(([k, v]) => `${VARIABLE_LABELS[k as DecisionVariableName] ?? k} = ${v.toFixed(3)}`)
              .join(" · ")}
          </p>
        </div>
        <div className="flex items-center gap-3 text-sm">
          <Link href={`/global-analysis/${record.batch_id}`} className="font-mono text-cyan-300 hover:underline">
            batch {record.batch_id.slice(0, 8)}
          </Link>
          <span className="text-slate-400">{comparison?.batch_status ?? "loading…"}</span>
          {verdict && (
            <span
              title={verdict === "provisional" ? "The batch is still running; no verdict yet" : undefined}
              className={`rounded-full border px-2.5 py-1 text-xs font-medium ${VERDICT_STYLES[verdict]}`}
            >
              {VERDICT_LABELS[verdict]}
            </span>
          )}
        </div>
      </div>

      {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
      {verdict === "provisional" && (
        <p className="mt-3 text-sm text-amber-200">
          Provisional comparison over the cities completed so far; it becomes a verdict when the batch finishes.
        </p>
      )}

      {comparison && comparison.metrics.length > 0 && (
        <table className="mt-4 w-full text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-2">Metric</th><th className="px-3 py-2">n</th>
              <th className="px-3 py-2">MAE</th><th className="px-3 py-2">Bias</th>
              <th className="px-3 py-2">Max |error|</th><th className="px-3 py-2">Coverage</th>
              <th className="px-3 py-2">Spearman</th><th className="px-3 py-2">Spread</th><th className="px-3 py-2">Limit</th>
              <th className="px-3 py-2">Pass</th>
            </tr>
          </thead>
          <tbody>
            {comparison.metrics.map((m) => (
              <tr key={m.metric} className="border-b border-slate-800">
                <td className="px-3 py-2 text-slate-300">{ATLAS_METRIC_LABELS[m.metric] ?? m.metric}</td>
                <td className="px-3 py-2">{m.count}</td>
                <td className="px-3 py-2 font-mono">{formatNumber(m.mae, 3)}</td>
                <td className="px-3 py-2 font-mono">{formatSignedNumber(m.bias, 3)}</td>
                <td className="px-3 py-2 font-mono">{formatNumber(m.max_abs_error, 3)}</td>
                <td className="px-3 py-2 font-mono">
                  {m.interval_coverage === null ? "—" : `${(m.interval_coverage * 100).toFixed(0)} %`}
                </td>
                <td className="px-3 py-2 font-mono">
                  {formatNumber(m.spearman, 2)}
                  {m.rank_gated === false && <span className="ml-1 text-xs text-slate-500">(not gated)</span>}
                </td>
                <td className="px-3 py-2 font-mono">{formatNumber(m.physics_spread, 3)}</td>
                <td className="px-3 py-2 font-mono">{m.limit === null ? "reported" : formatNumber(m.limit, 3)}</td>
                <td className={`px-3 py-2 ${m.passed === false ? "text-red-300" : m.passed ? "text-emerald-300" : "text-slate-500"}`}>
                  {m.passed === null ? "—" : m.passed ? "yes" : "no"}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}

      {comparison && comparison.rows.length > 0 && (
        <details className="mt-4 text-sm">
          <summary className="cursor-pointer text-slate-400">Per-city rows ({comparison.rows.length})</summary>
          <table className="mt-3 w-full text-left text-xs">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr>
                <th className="px-3 py-2">City</th><th className="px-3 py-2">Metric</th>
                <th className="px-3 py-2">Atlas [interval]</th><th className="px-3 py-2">Physics</th>
                <th className="px-3 py-2">Error</th>
              </tr>
            </thead>
            <tbody>
              {comparison.rows.map((r) => (
                <tr key={`${r.city_id}-${r.metric}`} className="border-b border-slate-800">
                  <td className="px-3 py-2">{r.city_name}</td>
                  <td className="px-3 py-2 font-mono">{r.metric}</td>
                  <td className="px-3 py-2 font-mono">
                    {formatNumber(r.atlas, 3)}
                    {r.atlas_lower !== null && ` [${formatNumber(r.atlas_lower, 3)}, ${formatNumber(r.atlas_upper, 3)}]`}
                  </td>
                  <td className={`px-3 py-2 font-mono ${r.inside_interval === false ? "text-amber-300" : "text-emerald-300"}`}>
                    {formatNumber(r.physics, 3)}
                  </td>
                  <td className="px-3 py-2 font-mono">
                    {r.compared ? formatSignedNumber(r.error, 3) : <span className="text-slate-500">{r.reason}</span>}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </details>
      )}

      {comparison?.warnings.map((w) => (
        <p key={w} className="mt-3 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-200">{w}</p>
      ))}
    </article>
  );
}
```

### File: `frontend/src/components/auth/api-token-dialog.tsx`
```tsx
"use client";

import { useEffect, useId, useRef, useState } from "react";

import {
  getStoredApiToken,
  setStoredApiToken,
  subscribeApiToken,
} from "@/lib/api-fetch";

export function ApiTokenControl({
  compact = false,
  variant = "standalone",
}: {
  compact?: boolean;
  variant?: "standalone" | "menu";
}) {
  const [isOpen, setIsOpen] = useState(false);
  const [activeToken, setActiveToken] = useState("");
  const [draft, setDraft] = useState("");
  const [showSecret, setShowSecret] = useState(false);
  const containerRef = useRef<HTMLDivElement | null>(null);
  const inputId = useId();

  useEffect(() => {
    const sync = () => {
      const current = getStoredApiToken();
      setActiveToken(current);
      setDraft(current);
    };
    sync();
    return subscribeApiToken(sync);
  }, []);

  useEffect(() => {
    if (!isOpen || variant === "menu") return;

    function onPointerDown(event: MouseEvent) {
      if (
        containerRef.current &&
        !containerRef.current.contains(event.target as Node)
      ) {
        setIsOpen(false);
      }
    }

    function onKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") {
        setIsOpen(false);
      }
    }

    document.addEventListener("mousedown", onPointerDown);
    document.addEventListener("keydown", onKeyDown);
    return () => {
      document.removeEventListener("mousedown", onPointerDown);
      document.removeEventListener("keydown", onKeyDown);
    };
  }, [isOpen, variant]);

  const hasToken = activeToken.length > 0;

  function handleSave(event: React.FormEvent) {
    event.preventDefault();
    setStoredApiToken(draft);
    setIsOpen(false);
  }

  function handleClear() {
    setDraft("");
    setStoredApiToken(null);
    setIsOpen(false);
  }

  if (variant === "menu") {
    return (
      <div ref={containerRef}>
        <button
          type="button"
          onClick={() => {
            setDraft(getStoredApiToken());
            setIsOpen((prev) => !prev);
          }}
          aria-expanded={isOpen}
          title={
            hasToken
              ? "Optional API access token is configured in this browser"
              : "Configure optional shared API access token (API_ACCESS_TOKEN)"
          }
          className={`block w-full rounded-lg px-3 py-2.5 text-left transition ${
            isOpen
              ? "bg-slate-800/90 text-white"
              : "text-slate-200 hover:bg-slate-800/80 hover:text-white"
          }`}
        >
          <div className="flex items-center justify-between gap-2">
            <span className="flex items-center gap-2 text-sm font-medium">
              <span
                className={`h-1.5 w-1.5 rounded-full ${
                  hasToken ? "bg-emerald-400" : "bg-slate-500"
                }`}
              />
              <span>API Token</span>
            </span>
            <span className="flex items-center gap-1.5">
              <span
                className={`rounded px-1.5 py-0.5 text-[10px] font-semibold uppercase ${
                  hasToken
                    ? "bg-emerald-950 text-emerald-300 ring-1 ring-emerald-800"
                    : "bg-slate-800 text-slate-400"
                }`}
              >
                {hasToken ? "Token Active" : "Optional"}
              </span>
              <svg
                aria-hidden="true"
                viewBox="0 0 20 20"
                fill="currentColor"
                className={`h-3.5 w-3.5 text-slate-400 transition-transform ${
                  isOpen ? "rotate-180 text-cyan-300" : ""
                }`}
              >
                <path
                  fillRule="evenodd"
                  d="M5.23 7.21a.75.75 0 011.06.02L10 11.168l3.71-3.938a.75.75 0 111.08 1.04l-4.25 4.5a.75.75 0 01-1.08 0l-4.25-4.5a.75.75 0 01.02-1.06z"
                  clipRule="evenodd"
                />
              </svg>
            </span>
          </div>
          <p className="mt-0.5 text-xs text-slate-400">
            {hasToken
              ? "Shared API_ACCESS_TOKEN configured in this browser"
              : "Configure optional shared API_ACCESS_TOKEN"}
          </p>
        </button>

        {isOpen && (
          <div
            role="region"
            aria-label="API Access Token Configuration"
            className="mt-1.5 rounded-lg border border-slate-800 bg-slate-950/90 p-3 text-left"
          >
            <div className="flex items-center justify-between">
              <h3 className="text-xs font-semibold text-white">
                Optional API Access Token
              </h3>
              <span
                className={`rounded px-1.5 py-0.5 text-[10px] font-semibold uppercase ${
                  hasToken
                    ? "bg-emerald-950 text-emerald-300 ring-1 ring-emerald-800"
                    : "bg-slate-800 text-slate-400"
                }`}
              >
                {hasToken ? "Configured" : "Not set"}
              </span>
            </div>
            <p className="mt-1 text-[11px] leading-relaxed text-slate-400">
              Leave empty in default local development. Set this only when the
              FastAPI server enforces{" "}
              <code className="rounded bg-slate-800 px-1 py-0.5 font-mono text-[10px] text-cyan-300">
                API_ACCESS_TOKEN
              </code>
              .
            </p>

            <form onSubmit={handleSave} className="mt-2.5 space-y-2.5">
              <div>
                <label
                  htmlFor={inputId}
                  className="block text-[11px] font-medium text-slate-300"
                >
                  Shared Bearer / Access Token
                </label>
                <div className="mt-1 flex gap-1.5">
                  <input
                    id={inputId}
                    type={showSecret ? "text" : "password"}
                    value={draft}
                    onChange={(event) => setDraft(event.target.value)}
                    placeholder="Paste API_ACCESS_TOKEN…"
                    autoComplete="off"
                    className="w-full rounded-lg border border-slate-700 bg-slate-900 px-2.5 py-1.5 font-mono text-xs text-slate-100 placeholder:text-slate-600 focus:border-cyan-500 focus:outline-none"
                  />
                  <button
                    type="button"
                    onClick={() => setShowSecret((prev) => !prev)}
                    className="rounded-lg border border-slate-700 bg-slate-800 px-2 py-1 text-[11px] text-slate-300 hover:bg-slate-700"
                  >
                    {showSecret ? "Hide" : "Show"}
                  </button>
                </div>
              </div>

              <div className="flex items-center justify-between gap-2 pt-0.5">
                <button
                  type="button"
                  onClick={handleClear}
                  className="rounded-lg border border-slate-700 px-2.5 py-1 text-xs text-slate-300 hover:bg-slate-800"
                >
                  Clear
                </button>
                <div className="flex gap-1.5">
                  <button
                    type="button"
                    onClick={() => setIsOpen(false)}
                    className="rounded-lg px-2 py-1 text-xs text-slate-400 hover:text-slate-200"
                  >
                    Cancel
                  </button>
                  <button
                    type="submit"
                    className="rounded-lg bg-cyan-600 px-2.5 py-1 text-xs font-semibold text-white hover:bg-cyan-500"
                  >
                    Save
                  </button>
                </div>
              </div>
            </form>
          </div>
        )}
      </div>
    );
  }

  return (
    <div ref={containerRef} className="relative">
      <button
        type="button"
        onClick={() => {
          setDraft(getStoredApiToken());
          setIsOpen((prev) => !prev);
        }}
        aria-haspopup="dialog"
        aria-expanded={isOpen}
        title={
          hasToken
            ? "Optional API access token is configured in this browser"
            : "Configure optional shared API access token (API_ACCESS_TOKEN)"
        }
        className={`flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
          hasToken
            ? "border-emerald-700/70 bg-emerald-950/60 text-emerald-300 hover:bg-emerald-950"
            : "border-slate-800 bg-slate-900/80 text-slate-300 hover:border-slate-700 hover:text-white"
        } ${compact ? "w-full justify-center py-2" : ""}`}
      >
        <span
          className={`h-1.5 w-1.5 rounded-full ${
            hasToken ? "bg-emerald-400" : "bg-slate-500"
          }`}
        />
        <span>{hasToken ? "Token Active" : "API Token"}</span>
      </button>

      {isOpen && (
        <div
          role="dialog"
          aria-label="API Access Token Configuration"
          className="absolute right-0 z-50 mt-2 w-80 rounded-xl border border-slate-800 bg-slate-900/95 p-4 text-left shadow-2xl shadow-black/70 backdrop-blur"
        >
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-semibold text-white">
              Optional API Access Token
            </h3>
            <span
              className={`rounded px-1.5 py-0.5 text-[10px] font-semibold uppercase ${
                hasToken
                  ? "bg-emerald-950 text-emerald-300 ring-1 ring-emerald-800"
                  : "bg-slate-800 text-slate-400"
              }`}
            >
              {hasToken ? "Configured" : "Not set"}
            </span>
          </div>
          <p className="mt-1.5 text-xs leading-relaxed text-slate-400">
            Leave empty in default local development. Set this only when the
            FastAPI server enforces{" "}
            <code className="rounded bg-slate-800 px-1 py-0.5 font-mono text-[11px] text-cyan-300">
              API_ACCESS_TOKEN
            </code>
            .
          </p>

          <form onSubmit={handleSave} className="mt-3 space-y-3">
            <div>
              <label
                htmlFor={inputId}
                className="block text-[11px] font-medium text-slate-300"
              >
                Shared Bearer / Access Token
              </label>
              <div className="mt-1 flex gap-1.5">
                <input
                  id={inputId}
                  type={showSecret ? "text" : "password"}
                  value={draft}
                  onChange={(event) => setDraft(event.target.value)}
                  placeholder="Paste API_ACCESS_TOKEN…"
                  autoComplete="off"
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1.5 font-mono text-xs text-slate-100 placeholder:text-slate-600 focus:border-cyan-500 focus:outline-none"
                />
                <button
                  type="button"
                  onClick={() => setShowSecret((prev) => !prev)}
                  className="rounded-lg border border-slate-700 bg-slate-800 px-2 py-1 text-[11px] text-slate-300 hover:bg-slate-700"
                >
                  {showSecret ? "Hide" : "Show"}
                </button>
              </div>
            </div>

            <div className="flex items-center justify-between gap-2 pt-1">
              <button
                type="button"
                onClick={handleClear}
                className="rounded-lg border border-slate-700 px-2.5 py-1.5 text-xs text-slate-300 hover:bg-slate-800"
              >
                Clear
              </button>
              <div className="flex gap-1.5">
                <button
                  type="button"
                  onClick={() => setIsOpen(false)}
                  className="rounded-lg px-2.5 py-1.5 text-xs text-slate-400 hover:text-slate-200"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="rounded-lg bg-cyan-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-cyan-500"
                >
                  Save
                </button>
              </div>
            </div>
          </form>
        </div>
      )}
    </div>
  );
}

```

### File: `frontend/src/components/global-adaptation-map.tsx`
```tsx
"use client";

import { useEffect, useMemo, useRef, useState } from "react";

import type * as GeoJSON from "geojson";
import * as maplibregl from "maplibre-gl";

import type { GeoJsonFeatureCollection } from "@/types/global-batch";

export type GlobalMapMetric =
  | "climate_adaptation_rate_percent"
  | "annual_average_skin_improvement_c"
  | "annual_average_set_improvement_c"
  | "skin_excess_degree_hours_avoided"
  | "effective_cooling_hours"
  | "net_comfort_benefit_degree_hours"
  | "overcooling_degree_hours"
  | "mean_uv_dose_sed";

export type GlobalMapMetricSpec = {
  key: GlobalMapMetric;
  shortLabel: string;
  legendTitle: string;
  unit: string;
  radiusStops: [number, number, number, number];
  colorStops: [number, string, number, string, number, string, number, string];
  legendItems: { color: string; label: string }[];
};

export const GLOBAL_MAP_METRICS: readonly GlobalMapMetricSpec[] = [
  {
    key: "climate_adaptation_rate_percent",
    shortLabel: "Adaptation rate (%)",
    legendTitle: "Climate Adaptation Rate (%)",
    unit: "%",
    radiusStops: [0, 7, 100, 18],
    colorStops: [0, "#ef4444", 40, "#f59e0b", 70, "#22d3ee", 100, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "No qualifying exposure" },
      { color: "#ef4444", label: "0–39%" },
      { color: "#f59e0b", label: "40–69%" },
      { color: "#22d3ee", label: "70–99%" },
      { color: "#10b981", label: "100%" },
    ],
  },
  {
    key: "annual_average_skin_improvement_c",
    shortLabel: "Mean skin cooling (°C)",
    legendTitle: "Annual Mean Skin Cooling (°C)",
    unit: "°C",
    radiusStops: [-0.2, 7, 1.2, 18],
    colorStops: [-0.2, "#ef4444", 0.0, "#f59e0b", 0.4, "#22d3ee", 1.0, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "No qualifying exposure" },
      { color: "#ef4444", label: "< 0.0 °C (net warming)" },
      { color: "#f59e0b", label: "0.0–0.39 °C" },
      { color: "#22d3ee", label: "0.40–0.99 °C" },
      { color: "#10b981", label: "≥ 1.00 °C" },
    ],
  },
  {
    key: "annual_average_set_improvement_c",
    shortLabel: "Mean SET* reduction (°C)",
    legendTitle: "Annual Mean SET* Reduction (°C)",
    unit: "°C",
    radiusStops: [-0.5, 7, 2.5, 18],
    colorStops: [-0.5, "#ef4444", 0.0, "#f59e0b", 1.0, "#22d3ee", 2.5, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "No qualifying exposure / N/A" },
      { color: "#ef4444", label: "< 0.0 °C (net warming)" },
      { color: "#f59e0b", label: "0.0–0.99 °C" },
      { color: "#22d3ee", label: "1.00–2.49 °C" },
      { color: "#10b981", label: "≥ 2.50 °C" },
    ],
  },
  {
    key: "skin_excess_degree_hours_avoided",
    shortLabel: "Skin °C·h avoided",
    legendTitle: "Skin Excess Degree-Hours Avoided (°C·h)",
    unit: "°C·h",
    radiusStops: [0, 7, 80, 18],
    colorStops: [-5, "#ef4444", 0, "#f59e0b", 20, "#22d3ee", 60, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#ef4444", label: "< 0 °C·h" },
      { color: "#f59e0b", label: "0–19 °C·h" },
      { color: "#22d3ee", label: "20–59 °C·h" },
      { color: "#10b981", label: "≥ 60 °C·h" },
    ],
  },
  {
    key: "effective_cooling_hours",
    shortLabel: "Effective cooling hours (h)",
    legendTitle: "Estimated Beneficial Exposure Hours (h)",
    unit: "h",
    radiusStops: [0, 7, 500, 18],
    colorStops: [0, "#ef4444", 50, "#f59e0b", 200, "#22d3ee", 450, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#ef4444", label: "0–49 h" },
      { color: "#f59e0b", label: "50–199 h" },
      { color: "#22d3ee", label: "200–449 h" },
      { color: "#10b981", label: "≥ 450 h" },
    ],
  },
  {
    key: "net_comfort_benefit_degree_hours",
    shortLabel: "Net comfort benefit (°C·h)",
    legendTitle: "All-Season Net SET* Comfort Benefit (°C·h)",
    unit: "°C·h",
    radiusStops: [-20, 7, 120, 18],
    colorStops: [-30, "#ef4444", 0, "#f59e0b", 30, "#22d3ee", 90, "#10b981"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#ef4444", label: "< 0 °C·h (net overcooling loss)" },
      { color: "#f59e0b", label: "0–29 °C·h" },
      { color: "#22d3ee", label: "30–89 °C·h" },
      { color: "#10b981", label: "≥ 90 °C·h" },
    ],
  },
  {
    key: "overcooling_degree_hours",
    shortLabel: "Overcooling penalty (°C·h)",
    legendTitle: "Cool-Season Overcooling Penalty (°C·h, lower is better)",
    unit: "°C·h",
    radiusStops: [0, 7, 60, 18],
    colorStops: [0, "#10b981", 5, "#22d3ee", 20, "#f59e0b", 60, "#ef4444"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#10b981", label: "0–4.9 °C·h (minimal)" },
      { color: "#22d3ee", label: "5–19.9 °C·h" },
      { color: "#f59e0b", label: "20–59.9 °C·h" },
      { color: "#ef4444", label: "≥ 60 °C·h (severe cool-season penalty)" },
    ],
  },
  {
    key: "mean_uv_dose_sed",
    shortLabel: "Mean UV dose (SED)",
    legendTitle: "Mean Window Ambient UV Dose (SED, 1 SED = 100 J/m²)",
    unit: "SED",
    radiusStops: [0, 7, 15, 18],
    colorStops: [0, "#10b981", 3, "#22d3ee", 7, "#f59e0b", 12, "#ef4444"],
    legendItems: [
      { color: "#64748b", label: "Not available" },
      { color: "#10b981", label: "0–2.9 SED (low)" },
      { color: "#22d3ee", label: "3.0–6.9 SED (moderate)" },
      { color: "#f59e0b", label: "7.0–11.9 SED (high)" },
      { color: "#ef4444", label: "≥ 12.0 SED (extreme / high-altitude)" },
    ],
  },
] as const;

export function getGlobalMapMetricSpec(metric: GlobalMapMetric): GlobalMapMetricSpec {
  return GLOBAL_MAP_METRICS.find((m) => m.key === metric) ?? GLOBAL_MAP_METRICS[0];
}

export function buildGlobalMapRadiusExpression(
  spec: GlobalMapMetricSpec,
): maplibregl.ExpressionSpecification {
  const [v0, r0, v1, r1] = spec.radiusStops;
  return [
    "interpolate",
    ["linear"],
    ["max", v0, ["min", v1, ["coalesce", ["get", spec.key], v0]]],
    v0,
    r0,
    v1,
    r1,
  ];
}

export function buildGlobalMapColorExpression(
  spec: GlobalMapMetricSpec,
): maplibregl.ExpressionSpecification {
  const [s0, c0, s1, c1, s2, c2, s3, c3] = spec.colorStops;
  return [
    "case",
    ["==", ["get", spec.key], null],
    "#64748b",
    [
      "interpolate",
      ["linear"],
      ["max", s0, ["min", s3, ["to-number", ["get", spec.key], s0]]],
      s0,
      c0,
      s1,
      c1,
      s2,
      c2,
      s3,
      c3,
    ],
  ];
}

type Props = {
  data: GeoJsonFeatureCollection;
  defaultMetric?: GlobalMapMetric;
};

const ADAPTATION_SOURCE_ID = "adaptation";
const ADAPTATION_LAYER_ID = "adaptation-circles";

export default function GlobalAdaptationMap({
  data,
  defaultMetric = "climate_adaptation_rate_percent",
}: Props) {
  const containerRef = useRef<HTMLDivElement | null>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);
  const dataRef = useRef<GeoJsonFeatureCollection>(data);
  const [metric, setMetric] = useState<GlobalMapMetric>(defaultMetric);
  const metricRef = useRef<GlobalMapMetric>(metric);

  const availableMetrics = useMemo(() => {
    const hasSet = data.features.some(
      (f) => f.properties?.annual_average_set_improvement_c != null,
    );
    const hasTwoSided = data.features.some(
      (f) => f.properties?.net_comfort_benefit_degree_hours != null,
    );
    const hasUv = data.features.some(
      (f) => f.properties?.mean_uv_dose_sed != null,
    );
    return GLOBAL_MAP_METRICS.filter((m) => {
      if (m.key === "annual_average_set_improvement_c") return hasSet;
      if (
        m.key === "net_comfort_benefit_degree_hours" ||
        m.key === "overcooling_degree_hours"
      ) {
        return hasTwoSided;
      }
      if (m.key === "mean_uv_dose_sed") return hasUv;
      return true;
    });
  }, [data]);

  const activeMetric: GlobalMapMetric = availableMetrics.some((m) => m.key === metric)
    ? metric
    : "climate_adaptation_rate_percent";
  const activeSpec = getGlobalMapMetricSpec(activeMetric);

  useEffect(() => {
    metricRef.current = activeMetric;
    const map = mapRef.current;
    if (!map || !map.isStyleLoaded() || !map.getLayer(ADAPTATION_LAYER_ID)) {
      return;
    }
    const spec = getGlobalMapMetricSpec(activeMetric);
    map.setPaintProperty(
      ADAPTATION_LAYER_ID,
      "circle-radius",
      buildGlobalMapRadiusExpression(spec),
    );
    map.setPaintProperty(
      ADAPTATION_LAYER_ID,
      "circle-color",
      buildGlobalMapColorExpression(spec),
    );
  }, [activeMetric]);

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
            tiles: ["https://tile.openstreetmap.org/{z}/{x}/{y}.png"],
            tileSize: 256,
            attribution: "© OpenStreetMap contributors",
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

    map.addControl(new maplibregl.FullscreenControl(), "top-right");

    map.on("load", () => {
      const initialSpec = getGlobalMapMetricSpec(metricRef.current);
      map.addSource(ADAPTATION_SOURCE_ID, {
        type: "geojson",
        data: dataRef.current as GeoJSON.FeatureCollection,
      });

      map.addLayer({
        id: ADAPTATION_LAYER_ID,
        type: "circle",
        source: ADAPTATION_SOURCE_ID,
        paint: {
          "circle-radius": buildGlobalMapRadiusExpression(initialSpec),
          "circle-color": buildGlobalMapColorExpression(initialSpec),
          "circle-opacity": 0.85,
          "circle-stroke-color": "#ffffff",
          "circle-stroke-width": 1,
        },
      });

      map.on("click", ADAPTATION_LAYER_ID, (event) => {
        const feature = event.features?.[0];
        if (!feature || feature.geometry.type !== "Point") {
          return;
        }

        const properties = (feature.properties ?? {}) as Record<string, unknown>;
        const coordinates = (feature.geometry as GeoJSON.Point).coordinates.slice() as [
          number,
          number,
        ];

        while (Math.abs(event.lngLat.lng - coordinates[0]) > 180) {
          coordinates[0] += event.lngLat.lng > coordinates[0] ? 360 : -360;
        }

        const adaptationRate = readNullableNumber(properties.climate_adaptation_rate_percent);
        const exposureCoverage = readNullableNumber(properties.exposure_coverage_percent);
        const averageSkinCooling = readNullableNumber(
          properties.annual_average_skin_improvement_c,
        );
        const averageSetCooling = readNullableNumber(
          properties.annual_average_set_improvement_c,
        );
        const skinDegreeHoursAvoided = readNullableNumber(
          properties.skin_excess_degree_hours_avoided,
        );
        const maximumSkinCooling = readNullableNumber(properties.maximum_skin_improvement_c);
        const effectiveCoolingHours = readNullableNumber(properties.effective_cooling_hours);
        const netComfortBenefit = readNullableNumber(properties.net_comfort_benefit_degree_hours);
        const overcoolingPenalty = readNullableNumber(properties.overcooling_degree_hours);
        const meanUvDose = readNullableNumber(properties.mean_uv_dose_sed);
        const sampledDayCount = readNullableNumber(properties.sampled_day_count);
        const eligibleSampleCount = readNullableNumber(properties.eligible_sample_count);

        const adaptationText =
          adaptationRate === null ? "No qualifying exposure" : `${adaptationRate.toFixed(1)}%`;
        const coverageText =
          exposureCoverage === null ? "—" : `${exposureCoverage.toFixed(1)}%`;
        const averageSkinText =
          averageSkinCooling === null ? "—" : `${averageSkinCooling.toFixed(2)} °C`;
        const averageSetText =
          averageSetCooling === null ? "—" : `${averageSetCooling.toFixed(2)} °C`;
        const degreeHoursText =
          skinDegreeHoursAvoided === null
            ? "—"
            : `${skinDegreeHoursAvoided.toFixed(1)} °C·h`;
        const maximumSkinText =
          maximumSkinCooling === null ? "—" : `${maximumSkinCooling.toFixed(2)} °C`;
        const effectiveCoolingHoursText =
          effectiveCoolingHours === null ? "—" : `${effectiveCoolingHours.toFixed(1)} hours`;
        const netComfortText =
          netComfortBenefit === null ? "—" : `${netComfortBenefit.toFixed(1)} °C·h`;
        const overcoolingText =
          overcoolingPenalty === null ? "—" : `${overcoolingPenalty.toFixed(1)} °C·h`;
        const uvDoseText =
          meanUvDose === null ? "—" : `${meanUvDose.toFixed(2)} SED`;
        const sampleCountText =
          sampledDayCount === null ? "—" : `${eligibleSampleCount ?? 0} / ${sampledDayCount}`;

        const cityName = escapeHtml(readText(properties.city_name, "Unknown city"));
        const country = escapeHtml(readText(properties.country, "Unknown country"));

        new maplibregl.Popup({
          closeButton: true,
          closeOnClick: true,
          maxWidth: "340px",
        })
          .setLngLat(coordinates)
          .setHTML(`
            <div style="color:#0f172a; min-width:255px; line-height:1.5;">
              <strong style="display:block; font-size:16px; margin-bottom:2px;">
                ${cityName}
              </strong>
              <div style="color:#475569; font-size:13px;">
                ${country}
              </div>
              <hr style="border:0; border-top:1px solid #cbd5e1; margin:10px 0;" />
              <div><strong>Exposure coverage:</strong> ${coverageText}</div>
              <div><strong>Adaptation rate:</strong> ${adaptationText}</div>
              <div><strong>Average skin cooling:</strong> ${averageSkinText}</div>
              <div><strong>Average SET* reduction:</strong> ${averageSetText}</div>
              <div><strong>Skin °C·h avoided:</strong> ${degreeHoursText}</div>
              <div><strong>Maximum skin cooling:</strong> ${maximumSkinText}</div>
              <div><strong>Effective cooling:</strong> ${effectiveCoolingHoursText}</div>
              <div><strong>Net SET* comfort benefit:</strong> ${netComfortText}</div>
              <div><strong>Overcooling penalty:</strong> ${overcoolingText}</div>
              <div><strong>Mean window UV dose:</strong> ${uvDoseText}</div>
              <div><strong>Eligible samples:</strong> ${sampleCountText}</div>
            </div>
          `)
          .addTo(map);
      });

      map.on("mouseenter", ADAPTATION_LAYER_ID, () => {
        map.getCanvas().style.cursor = "pointer";
      });

      map.on("mouseleave", ADAPTATION_LAYER_ID, () => {
        map.getCanvas().style.cursor = "";
      });
    });

    return () => {
      map.remove();
      mapRef.current = null;
    };
  }, []);

  useEffect(() => {
    dataRef.current = data;
    const map = mapRef.current;
    if (!map || !map.isStyleLoaded()) {
      return;
    }
    const source = map.getSource(ADAPTATION_SOURCE_ID) as
      | maplibregl.GeoJSONSource
      | undefined;
    if (!source) {
      return;
    }
    source.setData(data as GeoJSON.FeatureCollection);
  }, [data]);

  return (
    <div className="space-y-3">
      <div className="flex flex-wrap items-center gap-2 text-xs">
        <span className="text-slate-400">Map metric:</span>
        {availableMetrics.map((item) => (
          <button
            key={item.key}
            type="button"
            aria-pressed={activeMetric === item.key}
            onClick={() => setMetric(item.key)}
            className={`rounded-lg border px-3 py-1.5 transition ${
              activeMetric === item.key
                ? "border-cyan-400 bg-cyan-950 text-cyan-200"
                : "border-slate-700 text-slate-400 hover:border-slate-500 hover:text-slate-200"
            }`}
          >
            {item.shortLabel}
          </button>
        ))}
      </div>

      <div className="relative">
        <div
          ref={containerRef}
          className="h-140 w-full overflow-hidden rounded-2xl"
          aria-label="Global climate adaptation map"
        />
        <MapLegend spec={activeSpec} />
      </div>
    </div>
  );
}

function MapLegend({ spec }: { spec: GlobalMapMetricSpec }) {
  return (
    <div className="pointer-events-none absolute bottom-4 left-4 z-10 rounded-lg bg-white/95 px-4 py-3 text-xs text-slate-900 shadow-lg">
      <p className="mb-2 font-semibold">{spec.legendTitle}</p>
      <div className="space-y-1.5">
        {spec.legendItems.map((item) => (
          <LegendItem key={item.label} color={item.color} label={item.label} />
        ))}
      </div>
    </div>
  );
}

function LegendItem({ color, label }: { color: string; label: string }) {
  return (
    <div className="flex items-center gap-2">
      <span
        className="h-3 w-3 rounded-full border border-white shadow-sm"
        style={{ backgroundColor: color }}
      />
      <span>{label}</span>
    </div>
  );
}

function readNullableNumber(value: unknown): number | null {
  if (value === null || value === undefined || value === "") {
    return null;
  }
  const numericValue = Number(value);
  if (!Number.isFinite(numericValue)) {
    return null;
  }
  return numericValue;
}

function readText(value: unknown, fallback: string): string {
  if (typeof value !== "string" || value.trim() === "") {
    return fallback;
  }
  return value;
}

function escapeHtml(value: string): string {
  return value.replace(/[&<>"']/g, (character) => {
    const replacements: Record<string, string> = {
      "&": "&amp;",
      "<": "&lt;",
      ">": "&gt;",
      '"': "&quot;",
      "'": "&#039;",
    };
    return replacements[character];
  });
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

### File: `frontend/src/components/global/two-sided-comfort-panel.tsx`
```tsx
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

```

### File: `frontend/src/components/optimization/convergence-chart.tsx`
```tsx
"use client";

import dynamic from "next/dynamic";
import type { Data } from "plotly.js";

import { OBJECTIVE_LABELS } from "@/lib/optimization-labels";
import type { GenerationRecord, ObjectiveName } from "@/types/optimization";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });

export function ConvergenceChart({
  history,
  metric,
  surrogateRounds = 0,
  restLabel = "physics polish",
}: {
  history: GenerationRecord[];
  metric: ObjectiveName;
  surrogateRounds?: number;
  restLabel?: string;
}) {
  const rounds = Math.min(Math.max(0, surrogateRounds), history.length);
  const x = history.map((r) => r.generation);
  const symbol = history.map((_, i): "diamond" | "circle" => (i < rounds ? "diamond" : "circle"));
  const data: Data[] = [
    {
      x,
      y: history.map((r) => r.best_metric_value),
      type: "scatter",
      mode: "lines+markers",
      name: OBJECTIVE_LABELS[metric],
      line: { color: "#22d3ee", width: 3 },
      marker: {
        size: history.map((_, i) => (i < rounds ? 11 : 8)),
        symbol,
        color: history.map((r) => (r.best_feasible ? "#10b981" : "#ef4444")),
      },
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
  const boundary =
    rounds > 0 && rounds < history.length
      ? (history[rounds - 1].generation + history[rounds].generation) / 2
      : null;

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
          shapes: boundary === null ? [] : [{
            type: "line", xref: "x", yref: "paper",
            x0: boundary, x1: boundary, y0: 0, y1: 1,
            line: { color: "#a78bfa", dash: "dash", width: 2 },
          }],
          annotations: boundary === null ? [] : [{
            x: boundary, y: 1, xref: "x", yref: "paper", yanchor: "bottom",
            showarrow: false, text: `surrogate rounds <- | -> ${restLabel}`,
            font: { color: "#c4b5fd", size: 11 },
          }],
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

### File: `frontend/src/components/optimization/search-mode-fields.tsx`
```tsx
"use client";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import {
  ASSIST_BOUNDS,
  DEFAULT_SURROGATE_ASSIST,
  SEARCH_MODE_LABELS,
  assistOf,
  searchModeOf,
  validateAssist,
} from "@/lib/surrogate-assist";
import { formatSurrogateModelOptionLabel } from "@/lib/surrogate-context";
import type { OptimizationCreate, SearchMode, SurrogateAssistSpec, SurrogateRule } from "@/types/optimization";
import type { SurrogateModel } from "@/types/surrogate";

type Props = {
  request: OptimizationCreate;
  surrogates: SurrogateModel[];
  disabled?: boolean;
  onModeChange: (mode: SearchMode) => void;
  onModelChange: (id: string | null) => void;
  onAssistChange: (spec: SurrogateAssistSpec) => void;
  onAdoptContext: () => void;
};

type NumericField = {
  key: keyof typeof ASSIST_BOUNDS;
  label: string;
  step: number;
  hint?: string;
};

const ROUND_FIELDS: NumericField[] = [
  { key: "max_rounds", label: "Maximum rounds", step: 1 },
  { key: "infill_per_round", label: "Physics infill per round", step: 1 },
  { key: "physics_budget", label: "Physics budget (assisted rounds)", step: 1, hint: "Polish excluded." },
  { key: "stall_rounds", label: "Stop after rounds without improvement", step: 1 },
];

const TRUST_REGION_FIELDS: NumericField[] = [
  { key: "initial_radius", label: "Initial radius", step: 0.05 },
  { key: "minimum_radius", label: "Minimum radius", step: 0.01 },
  { key: "surrogate_population_multiplier", label: "Surrogate DE population multiplier", step: 1 },
  { key: "surrogate_generations", label: "Surrogate DE generations", step: 5 },
];

const SAFETY_FIELDS: NumericField[] = [
  { key: "minimum_in_domain_share", label: "Minimum in-domain weight share", step: 0.05 },
  { key: "max_infill_error_factor", label: "Infill error limit (x MAE threshold)", step: 0.5 },
  { key: "polish_population_multiplier", label: "Polish population multiplier", step: 1 },
  { key: "polish_generations", label: "Polish generations", step: 1, hint: "0 = no physics polish." },
];

export function SearchModeFields({
  request,
  surrogates,
  disabled = false,
  onModeChange,
  onModelChange,
  onAssistChange,
  onAdoptContext,
}: Props) {
  const mode = searchModeOf(request);
  const assisted = mode === "surrogate_assisted";
  const assist = assistOf(request);
  const problem = assisted ? validateAssist(assist) : null;

  function set<K extends keyof SurrogateAssistSpec>(key: K, value: SurrogateAssistSpec[K]) {
    onAssistChange({ ...assist, [key]: value });
  }

  function renderFields(fields: NumericField[]) {
    return fields.map(({ key, label, step, hint }) => (
      <NumberField
        key={key}
        label={label}
        value={assist[key]}
        min={ASSIST_BOUNDS[key][0]}
        max={ASSIST_BOUNDS[key][1]}
        step={step}
        hint={hint}
        disabled={disabled}
        onChange={(value) => set(key, value)}
      />
    ));
  }

  return (
    <div className="space-y-5">
      <p className="max-w-4xl text-sm text-slate-400">
        Surrogate-assisted search replaces inner differential evolution inside a trust region.
        Every reported candidate is evaluated with physics (ADR 0021).
      </p>
      <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
        <SelectField<SearchMode>
          label="Search mode"
          value={mode}
          disabled={disabled}
          options={(Object.keys(SEARCH_MODE_LABELS) as SearchMode[]).map((value) => ({
            value,
            label: SEARCH_MODE_LABELS[value],
          }))}
          onChange={onModeChange}
        />
        {assisted && (
          <SelectField
            label="Surrogate model (accepted for ranking)"
            value={request.surrogate_model_id ?? ""}
            disabled={disabled}
            options={surrogates.length
              ? surrogates.map((m) => ({ value: m.id, label: formatSurrogateModelOptionLabel(m) }))
              : [{ value: "", label: "No model accepted for ranking" }]}
            onChange={(id) => onModelChange(id || null)}
          />
        )}
        {assisted && (
          <SelectField<SurrogateRule>
            label="Surrogate constraint rule"
            value={assist.ranking}
            disabled={disabled}
            options={[
              { value: "pessimistic", label: "Pessimistic (unfavourable interval bound)" },
              { value: "point", label: "Point prediction" },
            ]}
            onChange={(value) => set("ranking", value)}
          />
        )}
        {assisted && (
          <label className="flex items-center gap-3 self-end pb-2 text-sm">
            <input
              type="checkbox"
              checked={assist.residual_correction}
              disabled={disabled}
              onChange={(event) => set("residual_correction", event.target.checked)}
              className="h-4 w-4 accent-cyan-400"
            />
            Residual correction from physics points
          </label>
        )}
      </div>
      {assisted && surrogates.length === 0 && (
        <p className="text-sm text-amber-300">
          No current surrogate is accepted for ranking. Use physics search or train a ranking model.
        </p>
      )}
      {assisted && request.surrogate_model_id && (
        <button type="button" disabled={disabled} onClick={onAdoptContext}
          className="rounded-lg border border-cyan-800 px-4 py-2 text-sm text-cyan-300 disabled:opacity-50">
          Adopt model context
        </button>
      )}
      {assisted && (
        <details className="rounded-xl border border-slate-800 bg-slate-950/50 p-4">
          <summary className="cursor-pointer text-sm font-semibold">Advanced trust-region settings</summary>
          <div className="mt-4 space-y-5">
            <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">{renderFields(ROUND_FIELDS)}</div>
            <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">{renderFields(TRUST_REGION_FIELDS)}</div>
            <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">{renderFields(SAFETY_FIELDS)}</div>
            <button type="button" disabled={disabled} onClick={() => onAssistChange(DEFAULT_SURROGATE_ASSIST)}
              className="text-xs text-slate-400 underline hover:text-white">
              Reset to defaults
            </button>
          </div>
        </details>
      )}
      {problem && <p role="alert" className="text-sm text-amber-300">{problem}</p>}
    </div>
  );
}

```

### File: `frontend/src/components/optimization/surrogate-search-panel.tsx`
```tsx
import { formatNumber } from "@/lib/format";
import { METRIC_LABELS } from "@/lib/optimization-labels";
import { STRATEGY_LABELS, searchEvaluationSummary, stopReasonLabel } from "@/lib/surrogate-assist";
import type { MetricName, SurrogateSearchReport } from "@/types/optimization";

const SHRINK_RATIO = 0.25;
const EXPAND_RATIO = 0.75;

export function SurrogateSearchPanel({ report }: { report: SurrogateSearchReport }) {
  const fallback = report.strategy === "physics_fallback";
  const summary = searchEvaluationSummary(report);
  const share = report.in_domain_weight_share;
  const width = (value: number) =>
    summary.physicsDe > 0 ? `${Math.min(100, (100 * value) / summary.physicsDe)}%` : "0%";

  return (
    <section className={`rounded-2xl border p-6 ${fallback ? "border-amber-800 bg-amber-950/20" : "border-slate-800 bg-slate-900"}`}>
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <h2 className="text-xl font-semibold">Search</h2>
          <p className="mt-1 text-sm text-slate-400">Surrogate inside the search; physics on every reported point.</p>
        </div>
        <span className={`rounded-full px-3 py-1 text-xs font-medium ${fallback ? "bg-amber-950 text-amber-300" : "bg-violet-950 text-violet-300"}`}>
          {STRATEGY_LABELS[report.strategy]}
        </span>
      </div>
      <p className={`mt-4 text-sm ${fallback ? "text-amber-200" : "text-slate-300"}`}>
        Stop: {stopReasonLabel(report.stop_reason)}
      </p>
      <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
        <Item label="Model" value={report.model_id ? report.model_id.slice(0, 8) : "—"} mono />
        <Item label="Target / rule" value={`${report.target_mode ?? "—"} · ${report.ranking ?? "—"}`} />
        <Item label="In-domain weight share" value={share == null ? "—" : `${(share * 100).toFixed(0)} %`} />
        <Item label="Sample days in / out" value={`${report.in_domain_samples} / ${report.out_of_domain_samples}`} />
        <Item label="Anchor simulations" value={String(report.anchor_simulations)} />
        <Item label="Surrogate predictions" value={report.surrogate_predictions.toLocaleString()} />
        <Item label="Final radius" value={formatNumber(report.final_radius, 3)} />
        <Item label="Rounds" value={String(report.rounds.length)} />
      </dl>
      <div className="mt-6 space-y-2 text-sm">
        <p className="text-slate-400">Physics evaluations of the optimizer</p>
        <div className="flex items-center gap-3">
          <div className="h-3 w-full overflow-hidden rounded-full bg-slate-800">
            <div className="flex h-full">
              <div className="h-full bg-violet-400" style={{ width: width(report.assisted_physics_evaluations) }} />
              <div className="h-full bg-cyan-400" style={{ width: width(report.polish_physics_evaluations) }} />
            </div>
          </div>
          <span className="whitespace-nowrap font-mono text-xs text-slate-300">
            {report.assisted_physics_evaluations} assisted + {report.polish_physics_evaluations} =
            {" "}{summary.ratio === null ? "—" : `${(summary.ratio * 100).toFixed(0)} %`}
          </span>
        </div>
      </div>
      {report.rounds.length > 0 && (
        <div className="mt-6 overflow-x-auto">
          <table className="w-full min-w-[60rem] text-left text-sm">
            <thead className="border-b border-slate-700 text-slate-400">
              <tr>
                <th className="px-3 py-2">Round</th><th className="px-3 py-2">Radius</th>
                <th className="px-3 py-2">Candidates</th><th className="px-3 py-2">Infill</th>
                <th className="px-3 py-2">Predicted</th><th className="px-3 py-2">Physics</th>
                <th className="px-3 py-2">Incumbent</th><th className="px-3 py-2">Ratio</th>
                <th className="px-3 py-2">Improved</th><th className="px-3 py-2">Infill MAE</th>
              </tr>
            </thead>
            <tbody>
              {report.rounds.map((r) => (
                <tr key={r.round} className="border-b border-slate-800">
                  <td className="px-3 py-2">{r.round}</td>
                  <td className="px-3 py-2 font-mono">{formatNumber(r.radius, 3)}</td>
                  <td className="px-3 py-2">{r.surrogate_candidates.toLocaleString()}</td>
                  <td className="px-3 py-2">{r.infill_count}</td>
                  <td className="px-3 py-2 font-mono">{formatNumber(r.predicted_best_score, 4)}</td>
                  <td className="px-3 py-2 font-mono">{formatNumber(r.physics_best_score, 4)}</td>
                  <td className="px-3 py-2 font-mono">{formatNumber(r.incumbent_score, 4)}</td>
                  <td className={`px-3 py-2 font-mono ${(r.improvement_ratio ?? 0) < SHRINK_RATIO ? "text-amber-300" : (r.improvement_ratio ?? 0) > EXPAND_RATIO ? "text-emerald-300" : "text-slate-200"}`}>
                    {formatNumber(r.improvement_ratio, 2)}
                  </td>
                  <td className={r.improved ? "px-3 py-2 text-emerald-300" : "px-3 py-2 text-slate-500"}>
                    {r.improved ? "yes" : "no"}
                  </td>
                  <td className="px-3 py-2 font-mono text-xs">
                    {r.monitored_metric
                      ? `${formatNumber(r.monitored_mae, 4)} (${METRIC_LABELS[r.monitored_metric as MetricName] ?? r.monitored_metric})`
                      : "—"}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}

function Item({ label, value, mono = false }: { label: string; value: string; mono?: boolean }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className={`mt-1 text-slate-200 ${mono ? "font-mono text-xs" : ""}`}>{value}</dd>
    </div>
  );
}

```

### File: `frontend/src/components/robustness/cross-evaluation-chart.tsx`
```tsx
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
```

### File: `frontend/src/components/surrogate/dataset-chunks-panel.tsx`
```tsx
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

```

### File: `frontend/src/components/surrogate/temporal-badge.tsx`
```tsx
import { TEMPORAL_LABELS, TEMPORAL_TONE } from "@/lib/temporal";
import type { TemporalStatus } from "@/types/surrogate";

export function TemporalBadge({ status }: { status: TemporalStatus | null | undefined }) {
  if (!status) return null;
  return (
    <span
      title="ADR 0019: requested weather year vs the model's training years"
      className={`rounded-full px-2.5 py-1 text-xs ${TEMPORAL_TONE[status]}`}
    >
      {TEMPORAL_LABELS[status]}
    </span>
  );
}

```

### File: `frontend/src/components/surrogate/use-badges.tsx`
```tsx
import {
  MODEL_USES,
  USE_DESCRIPTIONS,
  USE_LABELS,
  acceptedUses,
} from "@/lib/screening";
import type { ModelUse, SurrogateModel } from "@/types/surrogate";

const TONE: Record<ModelUse, string> = {
  prediction: "bg-emerald-950 text-emerald-300",
  aggregate: "bg-cyan-950 text-cyan-300",
  ranking: "bg-violet-950 text-violet-300",
};

export function UseBadges({
  model,
}: {
  model: Pick<SurrogateModel, "accepted" | "accepted_uses">;
}) {
  const uses = acceptedUses(model);
  if (uses.length === 0) {
    return (
      <span className="ml-2 rounded-full bg-amber-950 px-2 py-0.5 text-xs text-amber-300">
        rejected
      </span>
    );
  }
  const implied = uses.includes("prediction")
    ? MODEL_USES.filter((use) => !uses.includes(use))
    : [];
  return (
    <>
      {MODEL_USES.filter((use) => uses.includes(use)).map((use) => (
        <span
          key={use}
          title={USE_DESCRIPTIONS[use]}
          className={`ml-2 rounded-full px-2 py-0.5 text-xs ${TONE[use]}`}
        >
          {USE_LABELS[use]}
        </span>
      ))}
      {implied.map((use) => (
        <span
          key={use}
          title={`${USE_DESCRIPTIONS[use]} (implied by prediction)`}
          className="ml-2 rounded-full border border-slate-700 px-2 py-0.5 text-xs text-slate-400"
        >
          {USE_LABELS[use]}
        </span>
      ))}
    </>
  );
}

```

### File: `frontend/src/components/surrogate/validation-tables.tsx`
```tsx
import type { ReactNode } from "react";

import { formatNumber, formatSignedNumber } from "@/lib/format";
import { METRIC_LABELS } from "@/lib/optimization-labels";
import type { MetricName } from "@/types/optimization";
import type {
  AcceptanceCheck,
  AggregateIntervalCalibration,
  AggregateMetrics,
  RankingMetrics,
  RegimeError,
  SplitReport,
  TargetMetrics,
} from "@/types/surrogate";

export const targetLabel = (target: string) =>
  METRIC_LABELS[target as MetricName] ?? target;

const FEATURE_LABELS: Record<string, string> = {
  air_temperature_mean_c: "Window-mean air temperature (°C)",
  ghi_mean_w_m2: "Window-mean GHI (W/m²)",
  anchor_mean_skin_temperature_c: "Anchor mean skin temperature (°C)",
  anchor_state_skin_wettedness_mean: "Anchor skin wettedness (–)",
};

function Table({
  head,
  children,
  minWidth = "min-w-[40rem]",
}: {
  head: string[];
  children: ReactNode;
  minWidth?: string;
}) {
  return (
    <div className="overflow-x-auto">
      <table className={`w-full ${minWidth} text-left text-sm`}>
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            {head.map((header) => (
              <th key={header} className="px-3 py-2">{header}</th>
            ))}
          </tr>
        </thead>
        <tbody>{children}</tbody>
      </table>
    </div>
  );
}

const ROW = "border-b border-slate-800";
const CELL = "px-3 py-2";
const MONO = "px-3 py-2 font-mono";

export function MetricsTable({ rows }: { rows: TargetMetrics[] }) {
  return (
    <Table head={["Target", "n", "MAE", "RMSE", "RMSE/MAE", "R²", "Coverage", "Mean width"]}>
      {rows.map((metric) => {
        const ratio = metric.mae > 0 ? metric.rmse / metric.mae : null;
        return (
          <tr key={metric.target} className={ROW}>
            <td className={CELL}>{targetLabel(metric.target)}</td>
            <td className={MONO}>{metric.count.toLocaleString()}</td>
            <td className={MONO}>{formatNumber(metric.mae, 4)}</td>
            <td className={MONO}>{formatNumber(metric.rmse, 4)}</td>
            <td className={`${MONO} ${ratio !== null && ratio > 1.5 ? "text-amber-300" : ""}`}>
              {formatNumber(ratio, 2)}
            </td>
            <td className={MONO}>{formatNumber(metric.r2, 3)}</td>
            <td className={MONO}>{formatNumber(metric.interval_coverage, 3)}</td>
            <td className={MONO}>{formatNumber(metric.mean_interval_width, 4)}</td>
          </tr>
        );
      })}
    </Table>
  );
}

export function RankingTable({ rows }: { rows: RankingMetrics[] }) {
  return (
    <Table head={["Target", "Days", "Median Spearman", "Mean top-1 regret", "P90 top-1 regret"]}>
      {rows.map((row) => (
        <tr key={row.target} className={ROW}>
          <td className={CELL}>{targetLabel(row.target)}</td>
          <td className={MONO}>{row.day_count}</td>
          <td className={MONO}>{formatNumber(row.median_spearman, 3)}</td>
          <td className={MONO}>{formatNumber(row.mean_top1_regret, 4)}</td>
          <td className={MONO}>{formatNumber(row.p90_top1_regret, 4)}</td>
        </tr>
      ))}
    </Table>
  );
}

export function AggregateTable({ rows }: { rows: AggregateMetrics[] }) {
  return (
    <Table head={["Target", "Days used", "Units", "MAE", "Bias", "Max |error|", "Physics spread"]}>
      {rows.map((row) => (
        <tr key={row.target} className={ROW}>
          <td className={CELL}>{targetLabel(row.target)}</td>
          <td className={CELL}>{row.basis === "eligible" ? "exposure-eligible" : "all"}</td>
          <td className={MONO}>{row.unit_count}</td>
          <td className={MONO}>{formatNumber(row.mae, 4)}</td>
          <td className={MONO}>{formatSignedNumber(row.bias, 4)}</td>
          <td className={MONO}>{formatNumber(row.max_abs_error, 4)}</td>
          <td className={MONO}>{formatNumber(row.physics_spread, 4)}</td>
        </tr>
      ))}
    </Table>
  );
}

export function AggregateCalibrationTable({
  rows,
}: {
  rows: AggregateIntervalCalibration[];
}) {
  return (
    <Table
      minWidth="min-w-[60rem]"
      head={[
        "Target",
        "Basis",
        "Split",
        "Units",
        "Nominal",
        "Raw coverage",
        "Calibrated coverage",
        "Raw width",
        "Calibrated width",
        "Signed CQR margin",
      ]}
    >
      {rows.map((row) => (
        <tr key={row.target} className={ROW}>
          <td className={CELL}>{targetLabel(row.target)}</td>
          <td className={CELL}>
            {row.basis === "eligible" ? "exposure-eligible" : "all"}
          </td>
          <td className={MONO}>{row.calibration_split}</td>
          <td className={MONO}>{row.unit_count}</td>
          <td className={MONO}>{formatNumber(row.nominal_coverage, 3)}</td>
          <td className={MONO}>{formatNumber(row.raw_coverage, 3)}</td>
          <td className={`${MONO} text-emerald-300`}>
            {formatNumber(row.calibrated_coverage, 3)}
          </td>
          <td className={MONO}>{formatNumber(row.raw_mean_width, 4)}</td>
          <td className={MONO}>{formatNumber(row.calibrated_mean_width, 4)}</td>
          <td className={MONO}>{formatSignedNumber(row.margin, 4)}</td>
        </tr>
      ))}
    </Table>
  );
}

export function AcceptanceTable({ checks }: { checks: AcceptanceCheck[] }) {
  if (checks.length === 0) {
    return <p className="text-sm text-slate-500">No acceptance check for this use.</p>;
  }
  return (
    <Table minWidth="min-w-[72rem]" head={[
      "Use", "Split", "Target", "Basis", "In-domain", "MAE", "Limit", "Units",
      "Coverage", "Spearman", "Top-1 regret", "Regret limit", "Passed",
    ]}>
      {checks.map((check) => (
        <tr key={`${check.use}-${check.split}-${check.target}`} className={ROW}>
          <td className={CELL}>{check.use}</td>
          <td className={CELL}>{check.split}</td>
          <td className={CELL}>{targetLabel(check.target)}</td>
          <td className={CELL}>{check.basis}</td>
          <td className={MONO}>{formatNumber(check.in_domain_share, 2)}</td>
          <td className={MONO}>{formatNumber(check.mae, 4)}</td>
          <td className={MONO}>{formatNumber(check.mae_threshold, 4)}</td>
          <td className={MONO}>
            {check.unit_count == null ? "—" : `${check.unit_count} / >= ${check.minimum_unit_count ?? "—"}`}
          </td>
          <td className={MONO}>{formatNumber(check.interval_coverage, 3)}</td>
          <td className={MONO}>{formatNumber(check.median_spearman, 3)}</td>
          <td className={MONO}>{formatNumber(check.mean_top1_regret, 4)}</td>
          <td className={MONO}>{formatNumber(check.regret_threshold, 4)}</td>
          <td className={`${CELL} ${check.passed ? "text-emerald-300" : "text-red-300"}`}>
            {check.passed ? "yes" : "NO"}
          </td>
        </tr>
      ))}
    </Table>
  );
}

export function PerDayVsAggregate({ splits, target }: { splits: SplitReport[]; target: string }) {
  const rows = splits.flatMap((split) => {
    const aggregate = split.aggregate?.find((item) => item.target === target);
    if (!aggregate) return [];
    const perDayRows = split.in_domain_metrics?.length
      ? split.in_domain_metrics
      : split.metrics;
    const perDay = perDayRows.find((item) => item.target === target);
    return [{ split: split.split, perDay: perDay?.mae ?? null, aggregate }];
  });
  if (rows.length === 0) {
    return <p className="text-sm text-slate-500">No aggregate metrics in this report (trained before Stage 20).</p>;
  }
  return (
    <Table head={["Split", "Per-day MAE", "Aggregate MAE", "Aggregate / per-day", "|Bias| / aggregate MAE", "Units"]}>
      {rows.map((row) => {
        const ratio = row.perDay ? row.aggregate.mae / row.perDay : null;
        const systematic = row.aggregate.mae > 0
          ? Math.abs(row.aggregate.bias) / row.aggregate.mae
          : null;
        return (
          <tr key={row.split} className={ROW}>
            <td className={CELL}>{row.split}</td>
            <td className={MONO}>{formatNumber(row.perDay, 4)}</td>
            <td className={MONO}>{formatNumber(row.aggregate.mae, 4)}</td>
            <td className={MONO}>{formatNumber(ratio, 2)}</td>
            <td className={`${MONO} ${systematic !== null && systematic > 0.7 ? "text-amber-300" : ""}`}>
              {formatNumber(systematic, 2)}
            </td>
            <td className={MONO}>{row.aggregate.unit_count}</td>
          </tr>
        );
      })}
    </Table>
  );
}

export function RegimeBreakdown({ rows, target }: { rows: RegimeError[]; target: string }) {
  const selected = rows.filter((row) => row.target === target);
  if (selected.length === 0) {
    return <p className="text-sm text-slate-500">No regime breakdown for this split (trained before Stage 20).</p>;
  }
  const contribution = (row: RegimeError) => row.mae * row.count;
  const largest = Math.max(...selected.map(contribution));
  const hotspots = new Set(
    [...selected]
      .sort((a, b) => contribution(b) - contribution(a))
      .slice(0, 3)
      .map((row) => `${row.feature}|${row.bin}`),
  );
  const features = [...new Set(selected.map((row) => row.feature))];
  return (
    <div className="space-y-5">
      {features.map((feature) => (
        <div key={feature}>
          <h4 className="mb-2 text-sm font-semibold text-slate-300">
            {FEATURE_LABELS[feature] ?? feature}
          </h4>
          <Table head={["Bin", "n", "Share", "MAE", "Bias", "P90 |error|", "Error contribution"]}>
            {selected.filter((row) => row.feature === feature).map((row) => (
              <tr
                key={`${row.feature}|${row.bin}`}
                className={`${ROW} ${hotspots.has(`${row.feature}|${row.bin}`) ? "bg-amber-950/30" : ""}`}
              >
                <td className={MONO}>{row.bin}</td>
                <td className={MONO}>{row.count.toLocaleString()}</td>
                <td className={MONO}>{(row.share * 100).toFixed(1)} %</td>
                <td className={MONO}>{formatNumber(row.mae, 4)}</td>
                <td className={MONO}>{formatSignedNumber(row.bias, 4)}</td>
                <td className={MONO}>{formatNumber(row.p90_abs_error, 4)}</td>
                <td className={CELL}>
                  <div className="h-2 w-32 rounded bg-slate-800">
                    <div
                      className="h-2 rounded bg-amber-400"
                      style={{ width: `${largest > 0 ? (100 * contribution(row)) / largest : 0}%` }}
                    />
                  </div>
                </td>
              </tr>
            ))}
          </Table>
        </div>
      ))}
    </div>
  );
}

```

### File: `frontend/src/components/weather/custom-sites-panel.tsx`
```tsx
"use client";

import { useEffect, useState } from "react";

import { TextField } from "@/components/forms/text-field";
import { archiveCustomSite, createCustomSite, getCustomSites } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import {
  EMPTY_SITE_FORM,
  siteFormToCreate,
  slugifySiteId,
  validateSiteForm,
  type SiteForm,
} from "@/lib/weather-sources";
import type { CustomSite } from "@/types/weather";

type Props = {
  /** Called after a site was registered or archived, so city lists can be refreshed. */
  onSitesChanged: () => void;
};

/** Stage 22: user-registered sites (list, register, archive). */
export function CustomSitesPanel({ onSitesChanged }: Props) {
  const [includeArchived, setIncludeArchived] = useState(false);
  const [version, setVersion] = useState(0);
  const [sites, setSites] = useState<CustomSite[] | null>(null);
  const [listError, setListError] = useState("");

  const [form, setForm] = useState<SiteForm>(EMPTY_SITE_FORM);
  const [idEdited, setIdEdited] = useState(false);
  const [showErrors, setShowErrors] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState("");
  const [created, setCreated] = useState<{ id: string; warnings: string[] } | null>(null);
  const [archiving, setArchiving] = useState<string | null>(null);

  useEffect(() => {
    let disposed = false;
    getCustomSites(includeArchived)
      .then((response) => {
        if (disposed) return;
        setSites(response.sites);
        setListError("");
      })
      .catch((caught: unknown) => {
        if (!disposed) setListError(caught instanceof Error ? caught.message : "Unable to load sites");
      });
    return () => {
      disposed = true;
    };
  }, [includeArchived, version]);

  const errors = validateSiteForm(form);
  const valid = Object.keys(errors).length === 0;
  const visibleErrors = showErrors ? errors : {};

  function update<K extends keyof SiteForm>(key: K, value: SiteForm[K]) {
    setForm((current) => {
      const next = { ...current, [key]: value };
      if (key === "name" && !idEdited) next.id = slugifySiteId(String(value));
      return next;
    });
  }

  async function submit() {
    setShowErrors(true);
    setSubmitError("");
    setCreated(null);
    if (!valid) return;
    setSubmitting(true);
    try {
      const response = await createCustomSite(siteFormToCreate(form));
      setCreated({ id: response.id, warnings: response.warnings ?? [] });
      setForm(EMPTY_SITE_FORM);
      setIdEdited(false);
      setShowErrors(false);
      setVersion((value) => value + 1);
      onSitesChanged();
    } catch (caught) {
      setSubmitError(caught instanceof Error ? caught.message : "Unable to register site");
    } finally {
      setSubmitting(false);
    }
  }

  async function archive(site: CustomSite) {
    const confirmed = window.confirm(
      `Archive site "${site.name}" (${site.id})? It disappears from lists, but stored jobs that ` +
        "reference it keep resolving.",
    );
    if (!confirmed) return;
    setArchiving(site.id);
    setListError("");
    try {
      await archiveCustomSite(site.id);
      setVersion((value) => value + 1);
      onSitesChanged();
    } catch (caught) {
      setListError(caught instanceof Error ? caught.message : "Unable to archive site");
    } finally {
      setArchiving(null);
    }
  }

  return (
    <div className="space-y-6">
      <div>
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h3 className="text-lg font-semibold">Registered sites</h3>
          <label className="flex items-center gap-2 text-sm text-slate-300">
            <input
              type="checkbox"
              checked={includeArchived}
              onChange={(event) => setIncludeArchived(event.target.checked)}
              className="h-4 w-4 accent-cyan-400"
            />
            Show archived
          </label>
        </div>

        {listError && (
          <div role="alert" className="mt-3 rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
            {listError}
          </div>
        )}

        {sites === null ? (
          <p className="mt-3 text-sm text-slate-400">Loading…</p>
        ) : sites.length === 0 ? (
          <p className="mt-3 text-sm text-slate-400">No custom sites registered yet.</p>
        ) : (
          <div className="mt-3 overflow-x-auto">
            <table className="w-full min-w-200 text-left text-sm">
              <thead className="border-b border-slate-700 text-slate-400">
                <tr>
                  <th className="px-3 py-2">Site</th>
                  <th className="px-3 py-2">Country</th>
                  <th className="px-3 py-2">Lat / lon</th>
                  <th className="px-3 py-2">Elevation</th>
                  <th className="px-3 py-2">Timezone</th>
                  <th className="px-3 py-2">Climate</th>
                  <th className="px-3 py-2">Created</th>
                  <th className="px-3 py-2" />
                </tr>
              </thead>
              <tbody>
                {sites.map((site) => (
                  <tr key={site.id} className="border-b border-slate-800 align-top">
                    <td className="px-3 py-2">
                      <span className="block text-slate-200">{site.name}</span>
                      <span className="block font-mono text-xs text-slate-500">{site.id}</span>
                      {site.note && <span className="block text-xs text-slate-500">{site.note}</span>}
                    </td>
                    <td className="px-3 py-2 text-slate-300">{site.country}</td>
                    <td className="px-3 py-2 font-mono text-slate-300">
                      {site.latitude.toFixed(4)}, {site.longitude.toFixed(4)}
                    </td>
                    <td className="px-3 py-2 text-slate-300">{site.elevation_m} m</td>
                    <td className="px-3 py-2 text-slate-300">{site.timezone}</td>
                    <td className="px-3 py-2 text-slate-300">{site.climate_type}</td>
                    <td className="px-3 py-2 text-slate-400">{formatRelativeTime(site.created_at)}</td>
                    <td className="px-3 py-2 text-right">
                      {site.archived_at ? (
                        <span className="text-xs text-slate-500">
                          archived {formatRelativeTime(site.archived_at)}
                        </span>
                      ) : (
                        <button
                          type="button"
                          onClick={() => void archive(site)}
                          disabled={archiving === site.id}
                          className="rounded-lg border border-slate-700 px-3 py-1 text-xs text-slate-300 hover:border-red-700 hover:text-red-300 disabled:opacity-50"
                        >
                          {archiving === site.id ? "Archiving…" : "Archive"}
                        </button>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      <form
        className="rounded-xl border border-slate-800 bg-slate-950/50 p-5"
        onSubmit={(event) => {
          event.preventDefault();
          void submit();
        }}
      >
        <h3 className="text-lg font-semibold">Register a site</h3>
        <p className="mt-1 text-sm text-slate-400">
          A custom site can be used wherever a built-in city id is accepted. Ids cannot collide with
          built-in cities or existing sites.
        </p>

        <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-3">
          <TextField label="Name" value={form.name} error={visibleErrors.name}
            placeholder="Rooftop test site" onChange={(v) => update("name", v)} />
          <TextField label="Site id" value={form.id} error={visibleErrors.id}
            hint={idEdited ? "Edited manually." : "Derived from the name until you edit it."}
            onChange={(v) => {
              setIdEdited(true);
              update("id", v);
            }} />
          <TextField label="Country" value={form.country} error={visibleErrors.country}
            onChange={(v) => update("country", v)} />
          <TextField label="Latitude (°)" type="number" value={form.latitude} step="any"
            min={-90} max={90} error={visibleErrors.latitude} onChange={(v) => update("latitude", v)} />
          <TextField label="Longitude (°)" type="number" value={form.longitude} step="any"
            min={-180} max={180} error={visibleErrors.longitude} onChange={(v) => update("longitude", v)} />
          <TextField label="Elevation (m)" type="number" value={form.elevation_m} step="any"
            min={-430} max={8850} error={visibleErrors.elevation_m} onChange={(v) => update("elevation_m", v)} />
          <TextField label="Timezone (IANA)" value={form.timezone} error={visibleErrors.timezone}
            placeholder="Europe/Berlin" onChange={(v) => update("timezone", v)} />
          <TextField label="Climate type" value={form.climate_type} error={visibleErrors.climate_type}
            hint="Free tag, e.g. hot_arid. Defaults to unspecified." onChange={(v) => update("climate_type", v)} />
          <TextField label="Note (optional)" value={form.note} onChange={(v) => update("note", v)} />
        </div>

        {submitError && (
          <div role="alert" className="mt-4 rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
            {submitError}
          </div>
        )}

        {created && (
          <div className="mt-4 rounded-lg border border-emerald-900 bg-emerald-950/40 p-3 text-sm text-emerald-300">
            Registered site <span className="font-mono">{created.id}</span>.
            {created.warnings.length > 0 && (
              <ul className="mt-2 list-inside list-disc space-y-1 text-amber-300">
                {created.warnings.map((warning) => (
                  <li key={warning}>{warning}</li>
                ))}
              </ul>
            )}
          </div>
        )}

        <button
          type="submit"
          disabled={submitting || (showErrors && !valid)}
          className="mt-5 rounded-xl bg-cyan-400 px-6 py-2.5 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {submitting ? "Registering…" : "Register site"}
        </button>
      </form>
    </div>
  );
}

```

### File: `frontend/src/components/weather/weather-catalog-panel.tsx`
```tsx
"use client";

import { useEffect, useMemo, useState } from "react";

import { SelectField } from "@/components/forms/select-field";
import { getWeatherCatalog } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import { WEATHER_SOURCE_IDS, formatBytes, weatherSourceLabel } from "@/lib/weather-sources";
import type { City } from "@/types/simulation";
import type { WeatherCatalogResponse } from "@/types/weather";

type Props = {
  cities: City[];
  /** Bump to reload, e.g. after a prefetch finished. */
  version: number;
};

/** Stage 22: index of cached weather payloads (one row per cache file). */
export function WeatherCatalogPanel({ cities, version }: Props) {
  const [cityId, setCityId] = useState("");
  const [source, setSource] = useState("");
  const [catalog, setCatalog] = useState<WeatherCatalogResponse | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    let disposed = false;
    getWeatherCatalog({ cityId: cityId || undefined, source: source || undefined })
      .then((response) => {
        if (disposed) return;
        setCatalog(response);
        setError("");
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load catalog");
      });
    return () => {
      disposed = true;
    };
  }, [cityId, source, version]);

  const cityOptions = useMemo(
    () => [
      { value: "", label: "All cities" },
      ...cities.map((city) => ({ value: city.id, label: `${city.name} (${city.id})` })),
    ],
    [cities],
  );

  const entries = catalog?.entries ?? [];

  return (
    <div className="space-y-4">
      <div className="grid gap-5 md:grid-cols-3">
        <SelectField label="City" value={cityId} options={cityOptions} onChange={setCityId} />
        <SelectField
          label="Source"
          value={source}
          options={[
            { value: "", label: "All sources" },
            ...WEATHER_SOURCE_IDS.map((id) => ({ value: id, label: weatherSourceLabel(id) })),
          ]}
          onChange={setSource}
        />
        <div className="rounded-lg border border-slate-800 bg-slate-950/50 p-3 text-sm">
          <p className="text-slate-500">Cached payloads</p>
          <p className="mt-1 text-lg font-semibold text-cyan-300">
            {entries.length} · {formatBytes(catalog?.total_bytes)}
          </p>
        </div>
      </div>

      {error && (
        <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
          {error}
        </div>
      )}

      {catalog && catalog.unindexed_payloads > 0 && (
        <p className="text-sm text-amber-300">
          {catalog.unindexed_payloads} cached payload file(s) have no catalog entry (for example,
          cached before Stage 22) and are not listed or counted in the total size.
        </p>
      )}

      {!catalog ? (
        <p className="text-sm text-slate-400">Loading…</p>
      ) : entries.length === 0 ? (
        <p className="text-sm text-slate-400">No cached payloads match the filters.</p>
      ) : (
        <div className="max-h-120 overflow-auto">
          <table className="w-full min-w-200 text-left text-sm">
            <thead className="sticky top-0 border-b border-slate-700 bg-slate-900 text-slate-400">
              <tr>
                <th className="px-3 py-2">City</th>
                <th className="px-3 py-2">Source</th>
                <th className="px-3 py-2">Dates</th>
                <th className="px-3 py-2">Points</th>
                <th className="px-3 py-2">Gaps</th>
                <th className="px-3 py-2">Variables</th>
                <th className="px-3 py-2">Size</th>
                <th className="px-3 py-2">Payload</th>
                <th className="px-3 py-2">Recorded</th>
              </tr>
            </thead>
            <tbody>
              {entries.map((entry) => (
                <tr key={entry.cache_file} className="border-b border-slate-800 align-top">
                  <td className="px-3 py-2 font-mono text-slate-200">{entry.city_id}</td>
                  <td className="px-3 py-2 text-slate-300">{weatherSourceLabel(entry.source)}</td>
                  <td className="px-3 py-2 font-mono text-xs text-slate-300">
                    {entry.start_date ?? "?"} → {entry.end_date ?? "?"}
                  </td>
                  <td className="px-3 py-2 text-slate-300">{entry.point_count}</td>
                  <td className={`px-3 py-2 ${entry.gap_count > 0 ? "text-amber-300" : "text-slate-300"}`}
                    title={entry.missing_steps > 0 ? `${entry.missing_steps} missing step(s)` : undefined}>
                    {entry.gap_count}
                  </td>
                  <td className="px-3 py-2 text-slate-300" title={entry.variables.join(", ")}>
                    {entry.variables.length}
                  </td>
                  <td className="px-3 py-2 text-slate-300">{formatBytes(entry.byte_size)}</td>
                  <td className="px-3 py-2 font-mono text-xs text-slate-500" title={entry.payload_sha256 ?? entry.cache_file}>
                    {entry.payload_sha256 ? `${entry.payload_sha256.slice(0, 12)}…` : "—"}
                  </td>
                  <td className="px-3 py-2 text-slate-400">{formatRelativeTime(entry.recorded_at)}</td>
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

### File: `frontend/src/components/weather/weather-history-panel.tsx`
```tsx
"use client";

import { useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import {
  getWeatherHistory,
  getWeatherHistoryExportUrl,
} from "@/lib/api-client";
import { triggerTextDownload, weatherHistoryToCsv } from "@/lib/client-export";
import { formatNumber } from "@/lib/format";
import {
  WEATHER_SOURCE_IDS,
  weatherSourceLabel,
} from "@/lib/weather-sources";
import type { City, WeatherTimeSeries } from "@/types/simulation";
import {
  MAX_WEATHER_HISTORY_MINUTES,
  type WeatherSourceId,
} from "@/types/weather";

const PREVIEW_ROW_LIMIT = 200;

const WINDOW_DURATION_PRESETS: readonly { label: string; minutes: number }[] = [
  { label: "24 Hours", minutes: 1440 },
  { label: "7 Days", minutes: 7 * 1440 },
  { label: "30 Days (1 Month)", minutes: 30 * 1440 },
  { label: "365 Days (1 Year)", minutes: 365 * 1440 },
];

type Props = {
  cities: City[];
  onFetched?: () => void;
};

/**
 * Stage 26 (ADR 0026): interactive inspection and raw CSV/JSON download of
 * cleaned hourly meteorological boundary series (§4.1, §4.3).
 */
export function WeatherHistoryPanel({ cities, onFetched }: Props) {
  const [cityId, setCityId] = useState("dubai");
  const [source, setSource] = useState<WeatherSourceId>("open_meteo_era5");
  const [startTimeLocal, setStartTimeLocal] = useState("2023-07-15T00:00");
  const [durationMinutes, setDurationMinutes] = useState(1440);
  const [series, setSeries] = useState<WeatherTimeSeries | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleInspect() {
    if (loading || !cityId || !startTimeLocal) return;
    setLoading(true);
    setError("");
    try {
      const data = await getWeatherHistory(
        cityId,
        startTimeLocal,
        durationMinutes,
        {
          source,
          includePhysicalExtras: true,
        },
      );
      setSeries(data);
      onFetched?.();
    } catch (caught) {
      setError(
        caught instanceof Error
          ? caught.message
          : "Unable to load hourly weather series",
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-5">
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <SelectField
          label="City"
          value={cityId}
          options={cities.map((c) => ({
            value: c.id,
            label: `${c.name} (${c.elevation_m} m)`,
          }))}
          onChange={setCityId}
        />
        <SelectField<WeatherSourceId>
          label="Weather source"
          value={source}
          options={WEATHER_SOURCE_IDS.map((id) => ({
            value: id,
            label: weatherSourceLabel(id),
          }))}
          onChange={setSource}
        />
        <label className="block">
          <span className="mb-2 block text-sm text-slate-300">
            Local start time
          </span>
          <input
            type="datetime-local"
            value={startTimeLocal}
            onChange={(e) => setStartTimeLocal(e.target.value)}
            className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm"
          />
        </label>
        <NumberField
          label="Window duration"
          suffix="min"
          value={durationMinutes}
          min={60}
          max={MAX_WEATHER_HISTORY_MINUTES}
          step={60}
          onChange={setDurationMinutes}
        />
      </div>

      <div className="flex flex-wrap items-center gap-2 text-xs">
        <span className="text-slate-400">Quick range presets:</span>
        {WINDOW_DURATION_PRESETS.map((preset) => {
          const active = durationMinutes === preset.minutes;
          return (
            <button
              key={preset.minutes}
              type="button"
              onClick={() => setDurationMinutes(preset.minutes)}
              className={`rounded-full border px-3 py-1 transition ${
                active
                  ? "border-cyan-500 bg-cyan-950/70 text-cyan-200"
                  : "border-slate-700 bg-slate-900 text-slate-300 hover:border-slate-500"
              }`}
            >
              {preset.label}
            </button>
          );
        })}
      </div>

      <div className="flex flex-wrap items-center gap-3">
        <button
          type="button"
          onClick={() => void handleInspect()}
          disabled={loading || cities.length === 0}
          className="rounded-xl bg-cyan-400 px-5 py-2.5 text-sm font-semibold text-slate-950 hover:bg-cyan-300 disabled:opacity-50"
        >
          {loading ? "Loading hourly series..." : "Load Hourly Weather Series"}
        </button>
        {series && (
          <>
            <button
              type="button"
              onClick={() =>
                triggerTextDownload(
                  `weather-${series.city.id}-${source}.csv`,
                  weatherHistoryToCsv(series),
                  "text/csv;charset=utf-8",
                )
              }
              className="rounded-xl border border-cyan-700 px-4 py-2 text-xs font-semibold text-cyan-300 hover:bg-cyan-950"
            >
              Export Loaded CSV
            </button>
            <a
              href={getWeatherHistoryExportUrl(
                cityId,
                startTimeLocal,
                durationMinutes,
                source,
                "json",
              )}
              className="rounded-xl border border-slate-700 px-4 py-2 text-xs text-slate-200 hover:bg-slate-800"
            >
              Download Raw JSON
            </a>
            <a
              href={getWeatherHistoryExportUrl(
                cityId,
                startTimeLocal,
                durationMinutes,
                source,
                "parquet",
              )}
              className="rounded-xl border border-emerald-700 px-4 py-2 text-xs font-semibold text-emerald-300 hover:bg-emerald-950"
            >
              Download Parquet
            </a>
            <span className="font-mono text-xs text-slate-400">
              {series.points.length} hourly point(s) ·{" "}
              {series.source.from_cache ? "from cache" : "downloaded"} · SHA-256{" "}
              {series.source.payload_sha256?.slice(0, 12) ?? "—"}…
            </span>
          </>
        )}
      </div>

      {error && (
        <div
          role="alert"
          className="rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300"
        >
          {error}
        </div>
      )}

      {series && series.points.length > PREVIEW_ROW_LIMIT && (
        <p className="rounded-lg border border-cyan-900/60 bg-cyan-950/30 px-3 py-2 text-xs text-cyan-200">
          Showing first {PREVIEW_ROW_LIMIT} of {series.points.length.toLocaleString()} cleaned hourly
          points in the browser preview — click{" "}
          <strong>Export Loaded CSV</strong> or <strong>Download Raw JSON</strong> above to download
          all {series.points.length.toLocaleString()} hourly rows.
        </p>
      )}

      {series && series.points.length > 0 && (
        <div className="max-h-80 overflow-auto rounded-xl border border-slate-800 bg-slate-950 p-3">
          <table className="w-full text-left text-xs">
            <thead className="sticky top-0 border-b border-slate-800 bg-slate-950 text-slate-400">
              <tr>
                <th className="px-2 py-1.5">Local Timestamp</th>
                <th className="px-2 py-1.5">T_air (°C)</th>
                <th className="px-2 py-1.5">RH (%)</th>
                <th className="px-2 py-1.5">Wind (m/s)</th>
                <th className="px-2 py-1.5">GHI (W/m²)</th>
                <th className="px-2 py-1.5">DNI (W/m²)</th>
                <th className="px-2 py-1.5">DHI (W/m²)</th>
                <th className="px-2 py-1.5">Cloud (%)</th>
                <th className="px-2 py-1.5">T_soil (°C)</th>
                <th className="px-2 py-1.5">LW↓ (W/m²)</th>
              </tr>
            </thead>
            <tbody>
              {series.points.slice(0, PREVIEW_ROW_LIMIT).map((pt) => (
                <tr key={pt.timestamp} className="border-b border-slate-900 font-mono">
                  <td className="px-2 py-1.5 text-slate-200">
                    {pt.timestamp.slice(0, 19).replace("T", " ")}
                  </td>
                  <td className="px-2 py-1.5 text-cyan-300">
                    {formatNumber(pt.air_temperature_c, 1)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-300">
                    {formatNumber(pt.relative_humidity_percent, 0)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-300">
                    {formatNumber(pt.wind_speed_m_s, 2)}
                  </td>
                  <td className="px-2 py-1.5 text-amber-300">
                    {formatNumber(pt.ghi_w_m2, 0)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-300">
                    {formatNumber(pt.dni_w_m2, 0)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-300">
                    {formatNumber(pt.diffuse_radiation_w_m2, 0)}
                  </td>
                  <td className="px-2 py-1.5 text-slate-400">
                    {pt.cloud_cover_percent != null
                      ? formatNumber(pt.cloud_cover_percent, 0)
                      : "—"}
                  </td>
                  <td className="px-2 py-1.5 text-slate-400">
                    {pt.soil_temperature_c != null
                      ? formatNumber(pt.soil_temperature_c, 1)
                      : "—"}
                  </td>
                  <td className="px-2 py-1.5 text-emerald-300">
                    {pt.longwave_down_w_m2 != null
                      ? formatNumber(pt.longwave_down_w_m2, 1)
                      : "—"}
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

### File: `frontend/src/components/weather/weather-prefetch-panel.tsx`
```tsx
"use client";

import { useEffect, useMemo, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { TextField } from "@/components/forms/text-field";
import { getWeatherPrefetch, startWeatherPrefetch } from "@/lib/api-client";
import { ENVIRONMENT_PRESETS } from "@/lib/environment-assumptions";
import {
  DEFAULT_WEATHER_SOURCE,
  PREFETCH_MAX_CITIES,
  PREFETCH_MAX_MONTHS,
  WEATHER_SOURCE_IDS,
  defaultPrefetchMonths,
  isPrefetchTerminal,
  monthRange,
  prefetchProgress,
  weatherSourceLabel,
} from "@/lib/weather-sources";
import type { City } from "@/types/simulation";
import type {
  PrefetchEnvironmentPreset,
  WeatherPrefetchStatus,
  WeatherSourceId,
} from "@/types/weather";

const POLL_MS = 2000;

const ITEM_STATUS_CLASS: Record<string, string> = {
  downloaded: "text-cyan-300",
  cached: "text-emerald-300",
  failed: "text-red-300",
};

type Props = {
  cities: City[];
  /** Called once when a prefetch task reaches a terminal state. */
  onFinished: () => void;
};

/** Stage 22: warm the monthly weather cache for many cities in one Celery task. */
export function WeatherPrefetchPanel({ cities, onFinished }: Props) {
  const defaults = useMemo(() => defaultPrefetchMonths(), []);
  const [selected, setSelected] = useState<string[]>([]);
  const [filter, setFilter] = useState("");
  const [source, setSource] = useState<WeatherSourceId>(DEFAULT_WEATHER_SOURCE);
  const [startMonth, setStartMonth] = useState(defaults.start);
  const [endMonth, setEndMonth] = useState(defaults.end);
  const [preset, setPreset] = useState<PrefetchEnvironmentPreset>("open_ground_physical");
  const [startHour, setStartHour] = useState(12);
  const [durationMinutes, setDurationMinutes] = useState(120);

  const [submitting, setSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState("");
  const [taskId, setTaskId] = useState<string | null>(null);
  const [status, setStatus] = useState<WeatherPrefetchStatus | null>(null);
  const [pollError, setPollError] = useState("");

  const months = monthRange(startMonth, endMonth);
  const running = taskId !== null && !isPrefetchTerminal(status?.state);

  const problems: string[] = [];
  if (selected.length === 0) problems.push("Select at least one city.");
  if (selected.length > PREFETCH_MAX_CITIES) problems.push(`Select at most ${PREFETCH_MAX_CITIES} cities.`);
  if (months === 0) problems.push("End month must not be before start month.");
  if (months > PREFETCH_MAX_MONTHS) problems.push(`A prefetch covers at most ${PREFETCH_MAX_MONTHS} months.`);

  const visibleCities = useMemo(() => {
    const needle = filter.trim().toLowerCase();
    if (!needle) return cities;
    return cities.filter((city) =>
      `${city.id} ${city.name} ${city.country}`.toLowerCase().includes(needle),
    );
  }, [cities, filter]);

  useEffect(() => {
    if (!taskId) return;
    let disposed = false;
    let timer: number | undefined;

    async function poll(id: string) {
      try {
        const next = await getWeatherPrefetch(id);
        if (disposed) return;
        setStatus(next);
        setPollError("");
        if (isPrefetchTerminal(next.state)) {
          onFinished();
          return;
        }
      } catch (caught) {
        if (disposed) return;
        setPollError(caught instanceof Error ? caught.message : "Unable to load prefetch status");
      }
      timer = window.setTimeout(() => void poll(id), POLL_MS);
    }

    void poll(taskId);
    return () => {
      disposed = true;
      window.clearTimeout(timer);
    };
  }, [taskId, onFinished]);

  function toggle(cityId: string) {
    setSelected((list) =>
      list.includes(cityId) ? list.filter((id) => id !== cityId) : [...list, cityId],
    );
  }

  async function submit() {
    if (problems.length > 0) return;
    setSubmitting(true);
    setSubmitError("");
    setPollError("");
    try {
      const response = await startWeatherPrefetch({
        city_ids: selected,
        source,
        start_month: startMonth,
        end_month: endMonth,
        environment_preset: preset,
        local_start_hour: startHour,
        duration_minutes: durationMinutes,
      });
      setStatus({
        task_id: response.task_id,
        state: "PENDING",
        done: 0,
        total: response.total_items,
        items: [],
        summary: {},
        error: null,
      });
      setTaskId(response.task_id);
    } catch (caught) {
      setSubmitError(caught instanceof Error ? caught.message : "Unable to start prefetch");
    } finally {
      setSubmitting(false);
    }
  }

  const progress = prefetchProgress(status);
  const failed = status?.state?.toUpperCase() === "FAILURE";

  return (
    <div className="space-y-5">
      <div className="grid gap-5 lg:grid-cols-[2fr_3fr]">
        <div>
          <div className="mb-2 flex items-center justify-between text-sm text-slate-300">
            <span>
              Cities ({selected.length} selected, max {PREFETCH_MAX_CITIES})
            </span>
            {selected.length > 0 && (
              <button type="button" onClick={() => setSelected([])}
                className="text-xs text-slate-400 hover:text-white">
                Clear
              </button>
            )}
          </div>
          <input
            value={filter}
            placeholder="Filter cities…"
            onChange={(event) => setFilter(event.target.value)}
            className="mb-2 w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2 text-sm text-white outline-none focus:border-cyan-500"
          />
          <div className="max-h-64 space-y-1 overflow-y-auto rounded-lg border border-slate-800 bg-slate-950/50 p-2">
            {visibleCities.length === 0 ? (
              <p className="p-2 text-sm text-slate-500">No matching cities.</p>
            ) : (
              visibleCities.map((city) => (
                <label key={city.id}
                  className="flex cursor-pointer items-center gap-2 rounded px-2 py-1 text-sm hover:bg-slate-900">
                  <input type="checkbox" checked={selected.includes(city.id)}
                    onChange={() => toggle(city.id)} className="h-4 w-4 accent-cyan-400" />
                  <span className="text-slate-200">{city.name}</span>
                  <span className="text-xs text-slate-500">{city.country}</span>
                  {city.custom && (
                    <span className="rounded-full border border-violet-800 px-1.5 text-[10px] text-violet-300">
                      custom
                    </span>
                  )}
                  <span className="ml-auto font-mono text-xs text-slate-600">{city.id}</span>
                </label>
              ))
            )}
          </div>
        </div>

        <div className="grid content-start gap-5 md:grid-cols-2">
          <SelectField<WeatherSourceId>
            label="Weather data source"
            value={source}
            options={WEATHER_SOURCE_IDS.map((id) => ({ value: id, label: weatherSourceLabel(id) }))}
            onChange={setSource}
          />
          <SelectField<PrefetchEnvironmentPreset>
            label="Environment preset"
            value={preset}
            options={(Object.keys(ENVIRONMENT_PRESETS) as PrefetchEnvironmentPreset[]).map((name) => ({
              value: name,
              label: ENVIRONMENT_PRESETS[name].label,
            }))}
            hint="Determines the variables requested, hence the cache key."
            onChange={setPreset}
          />
          <TextField label="Start month" type="month" value={startMonth} onChange={setStartMonth} />
          <TextField label="End month" type="month" value={endMonth}
            hint={months > 0 ? `${months} month(s) per city` : undefined} onChange={setEndMonth} />
          <NumberField label="Local start hour" value={startHour} min={0} max={23} step={1}
            hint="Same exposure window as batches and optimizations, so their cache is warmed."
            onChange={setStartHour} />
          <NumberField label="Exposure duration" suffix="min" value={durationMinutes}
            min={10} max={1440} step={10} onChange={setDurationMinutes} />
        </div>
      </div>

      {problems.length > 0 && selected.length > 0 && (
        <ul className="list-inside list-disc text-sm text-amber-300">
          {problems.map((problem) => <li key={problem}>{problem}</li>)}
        </ul>
      )}

      {submitError && (
        <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
          {submitError}
        </div>
      )}

      <button
        type="button"
        onClick={() => void submit()}
        disabled={submitting || running || problems.length > 0}
        className="rounded-xl bg-cyan-400 px-6 py-2.5 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50"
      >
        {submitting ? "Submitting…" : running ? "Prefetch running…" : `Prefetch ${selected.length * months} month(s)`}
      </button>

      {status && (
        <div className="rounded-xl border border-slate-800 bg-slate-950/50 p-5">
          <div className="flex flex-wrap items-baseline justify-between gap-2 text-sm">
            <span className="text-slate-300">
              Task <span className="font-mono text-slate-400">{status.task_id}</span> ·{" "}
              <span className={failed ? "text-red-300" : "text-cyan-300"}>{status.state}</span>
            </span>
            <span className="text-slate-400">
              {status.done} / {status.total} · {progress}%
            </span>
          </div>
          <div className="mt-3 h-2 w-full overflow-hidden rounded-full bg-slate-800">
            <div
              className={`h-full rounded-full transition-all ${failed ? "bg-red-500" : "bg-cyan-400"}`}
              style={{ width: `${progress}%` }}
            />
          </div>

          {(status.summary.total ?? 0) > 0 && (
            <p className="mt-3 text-sm text-slate-400">
              {status.summary.downloaded ?? 0} downloaded · {status.summary.cached ?? 0} cached ·{" "}
              <span className={(status.summary.failed ?? 0) > 0 ? "text-red-300" : ""}>
                {status.summary.failed ?? 0} failed
              </span>
            </p>
          )}

          {status.error && <p className="mt-3 text-sm text-red-300">{status.error}</p>}
          {pollError && <p className="mt-3 text-sm text-amber-300">{pollError}</p>}

          {status.items.length > 0 && (
            <div className="mt-4 max-h-80 overflow-auto">
              <table className="w-full min-w-160 text-left text-sm">
                <thead className="border-b border-slate-700 text-slate-400">
                  <tr>
                    <th className="px-3 py-2">City</th>
                    <th className="px-3 py-2">Month</th>
                    <th className="px-3 py-2">Status</th>
                    <th className="px-3 py-2">Points</th>
                    <th className="px-3 py-2">Gaps</th>
                    <th className="px-3 py-2">Payload</th>
                  </tr>
                </thead>
                <tbody>
                  {status.items.map((item) => (
                    <tr key={`${item.city_id}-${item.source}-${item.year}-${item.month}`}
                      className="border-b border-slate-800 align-top">
                      <td className="px-3 py-2 font-mono text-slate-200">{item.city_id}</td>
                      <td className="px-3 py-2 font-mono text-slate-300">
                        {item.year}-{String(item.month).padStart(2, "0")}
                      </td>
                      <td className={`px-3 py-2 ${ITEM_STATUS_CLASS[item.status] ?? "text-slate-300"}`}>
                        {item.status}
                        {item.error && <span className="block text-xs text-red-300">{item.error}</span>}
                      </td>
                      <td className="px-3 py-2 text-slate-300">{item.point_count ?? "—"}</td>
                      <td className={`px-3 py-2 ${(item.gap_count ?? 0) > 0 ? "text-amber-300" : "text-slate-300"}`}>
                        {item.gap_count ?? "—"}
                      </td>
                      <td className="px-3 py-2 font-mono text-xs text-slate-500" title={item.payload_sha256 ?? undefined}>
                        {item.payload_sha256 ? `${item.payload_sha256.slice(0, 12)}…` : "—"}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}
    </div>
  );
}

```

### File: `frontend/src/components/weather/weather-refresh-panel.tsx`
```tsx
"use client";

import { useEffect, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import {
  getWeatherRefreshConfig,
  triggerWeatherRefresh,
  updateWeatherRefreshConfig,
} from "@/lib/api-client";
import {
  WEATHER_SOURCE_IDS,
  weatherSourceLabel,
} from "@/lib/weather-sources";
import type { City } from "@/types/simulation";
import type {
  WeatherRefreshConfigResponse,
  WeatherRefreshMode,
  WeatherRefreshResponse,
  WeatherSourceId,
} from "@/types/weather";

type WeatherRefreshPanelProps = {
  cities: City[];
  onFinished?: () => void;
};

/**
 * Stage 24 & 26 (ADR 0024/0026): live scheduled Celery Beat configuration editor
 * plus immediate on-demand refresh across historical reanalysis or near-real-time NWP sources.
 */
export function WeatherRefreshPanel({ cities, onFinished }: WeatherRefreshPanelProps) {
  const [config, setConfig] = useState<WeatherRefreshConfigResponse | null>(null);
  const [selectedCities, setSelectedCities] = useState<string[]>([]);
  const [source, setSource] = useState<WeatherSourceId>("open_meteo_forecast");
  const [mode, setMode] = useState<WeatherRefreshMode>("recent_7d");
  const [forceOverwrite, setForceOverwrite] = useState(true);
  const [running, setRunning] = useState(false);
  const [result, setResult] = useState<WeatherRefreshResponse | null>(null);
  const [error, setError] = useState("");

  // Stage 26 runtime schedule editor state
  const [editingSchedule, setEditingSchedule] = useState(false);
  const [schedEnabled, setSchedEnabled] = useState(false);
  const [schedHours, setSchedHours] = useState(24);
  const [schedCities, setSchedCities] = useState<string[]>([]);
  const [schedSources, setSchedSources] = useState<WeatherSourceId[]>(["open_meteo_era5"]);
  const [savingSchedule, setSavingSchedule] = useState(false);
  const [scheduleSavedMsg, setScheduleSavedMsg] = useState("");

  function hydrateScheduleDraft(cfg: WeatherRefreshConfigResponse) {
    setSchedEnabled(cfg.scheduled_enabled);
    setSchedHours(Math.max(1, Math.round(cfg.interval_seconds / 3600)));
    setSchedCities(
      cfg.configured_city_ids.length > 0
        ? cfg.configured_city_ids
        : cfg.default_on_demand_city_ids.slice(0, 4),
    );
    const validSources = cfg.configured_sources.filter((s): s is WeatherSourceId =>
      (WEATHER_SOURCE_IDS as readonly string[]).includes(s),
    );
    setSchedSources(validSources.length > 0 ? validSources : ["open_meteo_era5"]);
  }

  useEffect(() => {
    let disposed = false;
    getWeatherRefreshConfig()
      .then((cfg) => {
        if (disposed) return;
        setConfig(cfg);
        setSelectedCities(cfg.default_on_demand_city_ids.slice(0, 4));
        hydrateScheduleDraft(cfg);
      })
      .catch((caught: unknown) => {
        if (!disposed) {
          setError(
            caught instanceof Error
              ? caught.message
              : "Unable to load refresh configuration",
          );
        }
      });
    return () => {
      disposed = true;
    };
  }, []);

  function toggleCity(cityId: string) {
    setSelectedCities((current) => {
      if (current.includes(cityId)) {
        return current.filter((id) => id !== cityId);
      }
      if (current.length >= 8) return current;
      return [...current, cityId];
    });
  }

  function toggleSchedCity(cityId: string) {
    setSchedCities((current) => {
      if (current.includes(cityId)) {
        return current.filter((id) => id !== cityId);
      }
      if (current.length >= 20) return current;
      return [...current, cityId];
    });
  }

  function toggleSchedSource(srcId: WeatherSourceId) {
    setSchedSources((current) => {
      if (current.includes(srcId)) {
        return current.length > 1 ? current.filter((s) => s !== srcId) : current;
      }
      return [...current, srcId];
    });
  }

  async function handleSaveSchedule() {
    if (savingSchedule) return;
    setSavingSchedule(true);
    setError("");
    setScheduleSavedMsg("");
    try {
      const updated = await updateWeatherRefreshConfig({
        scheduled_enabled: schedEnabled,
        interval_seconds: Math.max(900, Math.round(schedHours * 3600)),
        configured_city_ids: schedCities,
        configured_sources: schedSources,
      });
      setConfig(updated);
      hydrateScheduleDraft(updated);
      setScheduleSavedMsg(
        updated.scheduled_enabled
          ? `Scheduled Beat refresh enabled (${updated.configured_city_ids.length} cities).`
          : "Scheduled Beat refresh disabled (saved).",
      );
      setEditingSchedule(false);
    } catch (caught) {
      setError(
        caught instanceof Error
          ? caught.message
          : "Unable to save scheduled refresh settings",
      );
    } finally {
      setSavingSchedule(false);
    }
  }

  async function handleRefresh() {
    if (running || selectedCities.length === 0) return;
    setRunning(true);
    setError("");
    try {
      const res = await triggerWeatherRefresh({
        city_ids: selectedCities,
        sources: [source],
        mode,
        force_overwrite: forceOverwrite,
      });
      setResult(res);
      onFinished?.();
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "On-demand weather refresh failed",
      );
    } finally {
      setRunning(false);
    }
  }

  return (
    <div className="space-y-5">
      {config && (
        <div className="grid gap-4 rounded-xl border border-slate-800 bg-slate-950/60 p-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
          <div>
            <p className="text-xs text-slate-500">Scheduled Celery Beat Refresh</p>
            <p
              className={`mt-1 font-semibold ${
                config.scheduled_enabled ? "text-emerald-300" : "text-slate-300"
              }`}
            >
              {config.scheduled_enabled
                ? `Enabled (every ${Math.round(config.interval_seconds / 3600)} h)`
                : "Disabled (on-demand active)"}
            </p>
            {config.last_scheduled_refresh_at && (
              <p className="mt-0.5 font-mono text-[11px] text-slate-400">
                last Beat run:{" "}
                {new Date(config.last_scheduled_refresh_at).toLocaleString()}
              </p>
            )}
            <button
              type="button"
              onClick={() => {
                setEditingSchedule((open) => !open);
                setScheduleSavedMsg("");
              }}
              className="mt-1.5 text-xs text-cyan-300 underline hover:text-cyan-200"
            >
              {editingSchedule ? "Close schedule editor" : "Configure schedule"}
            </button>
          </div>
          {WEATHER_SOURCE_IDS.map((srcId) => (
            <div key={srcId}>
              <p className="text-xs text-slate-500">{weatherSourceLabel(srcId)}</p>
              <p className="mt-1 font-mono text-xs text-cyan-300">
                latest complete month:{" "}
                {config.latest_complete_month_by_source[srcId] ?? "—"}
              </p>
            </div>
          ))}
        </div>
      )}

      {scheduleSavedMsg && (
        <div className="rounded-lg border border-emerald-800 bg-emerald-950/40 p-3 text-xs text-emerald-200">
          {scheduleSavedMsg}
        </div>
      )}

      {editingSchedule && (
        <div className="space-y-4 rounded-xl border border-cyan-900/70 bg-slate-950/80 p-4 text-xs">
          <div className="flex flex-wrap items-center justify-between gap-3">
            <label className="flex items-center gap-2 text-sm font-medium text-slate-200">
              <input
                type="checkbox"
                checked={schedEnabled}
                onChange={(e) => setSchedEnabled(e.target.checked)}
                className="h-4 w-4 accent-cyan-400"
              />
              Enable background Celery Beat refresh
            </label>
            <div className="w-44">
              <NumberField
                label="Interval"
                suffix="hours"
                value={schedHours}
                min={1}
                max={168}
                step={1}
                onChange={setSchedHours}
              />
            </div>
          </div>

          <div>
            <p className="mb-1.5 text-slate-300">Scheduled weather sources</p>
            <div className="flex flex-wrap gap-2">
              {WEATHER_SOURCE_IDS.map((srcId) => {
                const active = schedSources.includes(srcId);
                return (
                  <button
                    key={srcId}
                    type="button"
                    onClick={() => toggleSchedSource(srcId)}
                    className={`rounded-full border px-3 py-1 transition ${
                      active
                        ? "border-cyan-500 bg-cyan-950/70 text-cyan-200"
                        : "border-slate-700 bg-slate-900 text-slate-400"
                    }`}
                  >
                    {weatherSourceLabel(srcId)}
                  </button>
                );
              })}
            </div>
          </div>

          <div>
            <p className="mb-1.5 text-slate-300">
              Scheduled cities ({schedCities.length} selected)
            </p>
            <div className="flex flex-wrap gap-1.5">
              {cities.map((c) => {
                const active = schedCities.includes(c.id);
                return (
                  <button
                    key={c.id}
                    type="button"
                    onClick={() => toggleSchedCity(c.id)}
                    className={`rounded-full border px-2.5 py-1 transition ${
                      active
                        ? "border-cyan-500 bg-cyan-950/70 text-cyan-200"
                        : "border-slate-700 bg-slate-900 text-slate-400"
                    }`}
                  >
                    {c.name}
                  </button>
                );
              })}
            </div>
          </div>

          <div className="flex items-center gap-3 pt-1">
            <button
              type="button"
              disabled={savingSchedule || (schedEnabled && schedCities.length === 0)}
              onClick={() => void handleSaveSchedule()}
              className="rounded-lg bg-cyan-400 px-4 py-2 font-semibold text-slate-950 hover:bg-cyan-300 disabled:opacity-50"
            >
              {savingSchedule ? "Saving..." : "Save Schedule Configuration"}
            </button>
            <span className="text-slate-400">
              Applies immediately on the next Celery Beat tick without restarting workers.
            </span>
          </div>
        </div>
      )}

      <div className="grid gap-5 md:grid-cols-2">
        <SelectField<WeatherSourceId>
          label="Source to refresh"
          value={source}
          options={WEATHER_SOURCE_IDS.map((id) => ({
            value: id,
            label: weatherSourceLabel(id),
          }))}
          onChange={setSource}
        />
        <SelectField<WeatherRefreshMode>
          label="Refresh window"
          value={mode}
          options={[
            {
              value: "recent_7d",
              label: "Recent 7-day rolling window (0-day latency on Open-Meteo Forecast)",
            },
            {
              value: "latest_complete_month",
              label: "Latest complete calendar month (batch & optimizer cache parity)",
            },
          ]}
          onChange={setMode}
        />
      </div>

      <div>
        <p className="mb-2 text-sm text-slate-300">
          Target cities ({selectedCities.length} selected, up to 8 per on-demand call)
        </p>
        <div className="flex flex-wrap gap-2">
          {cities.map((city) => {
            const active = selectedCities.includes(city.id);
            return (
              <button
                key={city.id}
                type="button"
                onClick={() => toggleCity(city.id)}
                className={`rounded-full border px-3 py-1 text-xs transition ${
                  active
                    ? "border-cyan-500 bg-cyan-950/70 text-cyan-200"
                    : "border-slate-700 bg-slate-950 text-slate-400 hover:border-slate-600"
                }`}
              >
                {city.name}
              </button>
            );
          })}
        </div>
      </div>

      <label className="flex items-center gap-2 text-xs text-slate-300">
        <input
          type="checkbox"
          checked={forceOverwrite}
          onChange={(e) => setForceOverwrite(e.target.checked)}
          className="h-4 w-4 accent-cyan-400"
        />
        <span>
          Force overwrite cached files (re-fetches live NWP forecast / updated upstream analysis instead of returning stale disk cache)
        </span>
      </label>

      <div className="flex flex-wrap items-center gap-4">
        <button
          type="button"
          onClick={() => void handleRefresh()}
          disabled={running || selectedCities.length === 0}
          className="rounded-xl bg-cyan-400 px-5 py-2.5 text-sm font-semibold text-slate-950 transition hover:bg-cyan-300 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {running ? "Refreshing weather cache..." : "Refresh Recent Weather Now"}
        </button>
        {result && (
          <span className="text-xs text-slate-300">
            Updated {new Date(result.refreshed_at).toLocaleTimeString()} ·{" "}
            <span className="text-emerald-300">
              {result.summary.downloaded ?? 0} downloaded
            </span>{" "}
            · <span className="text-cyan-300">{result.summary.cached ?? 0} cached</span> ·{" "}
            <span className="text-red-300">{result.summary.failed ?? 0} failed</span>
          </span>
        )}
      </div>

      {error && (
        <div className="rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
          {error}
        </div>
      )}

      {result && result.items.length > 0 && (
        <div className="overflow-x-auto rounded-xl border border-slate-800 bg-slate-950 p-3">
          <table className="w-full text-left text-xs">
            <thead className="border-b border-slate-800 text-slate-400">
              <tr>
                <th className="px-2 py-1.5">City</th>
                <th className="px-2 py-1.5">Source</th>
                <th className="px-2 py-1.5">Period</th>
                <th className="px-2 py-1.5">Status</th>
                <th className="px-2 py-1.5">Hourly points</th>
                <th className="px-2 py-1.5">Payload SHA-256</th>
              </tr>
            </thead>
            <tbody>
              {result.items.map((item) => (
                <tr
                  key={`${item.city_id}-${item.source}-${item.year}-${item.month}`}
                  className="border-b border-slate-900"
                >
                  <td className="px-2 py-1.5 font-medium text-slate-200">{item.city_id}</td>
                  <td className="px-2 py-1.5 text-slate-400">
                    {weatherSourceLabel(item.source)}
                  </td>
                  <td className="px-2 py-1.5 font-mono text-slate-400">
                    {item.year}-{String(item.month).padStart(2, "0")}
                  </td>
                  <td
                    className={`px-2 py-1.5 font-medium ${
                      item.status === "failed"
                        ? "text-red-300"
                        : item.status === "downloaded"
                          ? "text-emerald-300"
                          : "text-cyan-300"
                    }`}
                  >
                    {item.status}
                    {item.error ? `: ${item.error}` : ""}
                  </td>
                  <td className="px-2 py-1.5 font-mono">{item.point_count ?? 0}</td>
                  <td className="px-2 py-1.5 font-mono text-slate-500">
                    {item.payload_sha256 ? `${item.payload_sha256.slice(0, 12)}…` : "—"}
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

### File: `frontend/src/components/weather/weather-sources-table.tsx`
```tsx
import type { WeatherSourceInfo } from "@/types/weather";

/** Stage 22: registered reanalysis sources, as reported by GET /weather/sources. */
export function WeatherSourcesTable({ sources }: { sources: WeatherSourceInfo[] }) {
  if (sources.length === 0) {
    return <p className="text-sm text-slate-400">No weather sources reported.</p>;
  }

  return (
    <div className="space-y-4">
      <div className="overflow-x-auto">
        <table className="w-full min-w-200 text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-2">Source</th>
              <th className="px-3 py-2">Provider / model</th>
              <th className="px-3 py-2">Dataset</th>
              <th className="px-3 py-2">Resolution</th>
              <th className="px-3 py-2">First date</th>
              <th className="px-3 py-2">Latency</th>
              <th className="px-3 py-2">Longwave ↓</th>
            </tr>
          </thead>
          <tbody>
            {sources.map((source) => (
              <tr key={source.id} className="border-b border-slate-800 align-top">
                <td className="px-3 py-2">
                  <span className="block text-slate-200">
                    {source.label}
                    {source.default && (
                      <span className="ml-2 rounded-full border border-cyan-800 px-2 py-0.5 text-xs text-cyan-300">
                        default
                      </span>
                    )}
                  </span>
                  <span className="block font-mono text-xs text-slate-500">{source.id}</span>
                </td>
                <td className="px-3 py-2 text-slate-300">
                  {source.provider} / {source.model}
                </td>
                <td className="px-3 py-2 text-slate-300">{source.dataset}</td>
                <td className="px-3 py-2 text-slate-300">{source.native_resolution}</td>
                <td className="px-3 py-2 font-mono text-slate-300">{source.first_date ?? "—"}</td>
                <td className="px-3 py-2 text-slate-300">{source.latency_days} d</td>
                <td className="px-3 py-2">
                  {source.provides_longwave ? (
                    <span className="text-emerald-300">Provided</span>
                  ) : (
                    <span className="text-slate-500">Not provided</span>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        {sources.map((source) => (
          <div key={source.id} className="rounded-lg border border-slate-800 bg-slate-950/50 p-4 text-xs">
            <p className="font-semibold text-slate-300">{source.short_label}</p>
            <p className="mt-1 text-slate-500">Time convention: {source.time_convention}</p>
            {source.notes.length > 0 && (
              <ul className="mt-2 list-inside list-disc space-y-1 text-slate-400">
                {source.notes.map((note) => (
                  <li key={note}>{note}</li>
                ))}
              </ul>
            )}
            <p className="mt-2 text-slate-500">{source.attribution}</p>
          </div>
        ))}
      </div>
    </div>
  );
}

```

