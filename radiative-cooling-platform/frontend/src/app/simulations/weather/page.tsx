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
