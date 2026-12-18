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