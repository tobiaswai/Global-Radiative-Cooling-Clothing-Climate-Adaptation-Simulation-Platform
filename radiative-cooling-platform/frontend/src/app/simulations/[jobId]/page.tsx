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
