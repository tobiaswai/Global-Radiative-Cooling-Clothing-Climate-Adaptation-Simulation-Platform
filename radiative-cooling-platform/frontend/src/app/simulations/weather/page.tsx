"use client";

import { useRouter, useSearchParams } from "next/navigation";
import { type FormEvent, Suspense, useEffect, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { EnvironmentAssumptionsFields } from "@/components/simulation/environment-assumptions-fields";
import { MaterialInputFields } from "@/components/simulation/material-input-fields";
import { PersonInputFields } from "@/components/simulation/person-input-fields";
import {
  createSimulationJob,
  getCities,
  getOptimization,
  getSimulationJob,
} from "@/lib/api-client";
import { getDefaultSimulationDateTime } from "@/lib/date-defaults";
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS } from "@/lib/environment-assumptions";
import {
  optimizationToWeatherSimulationRequest,
  toDateTimeLocalInput,
} from "@/lib/simulation-comparison";
import type { City, WeatherSimulationRequest } from "@/types/simulation";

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
  const fromJobId = searchParams.get("from");
  const fromOptimizationId = searchParams.get("optimization");

  const [cities, setCities] = useState<City[]>([]);
  const [request, setRequest] = useState<WeatherSimulationRequest>(initialRequest);
  const [prefillBanner, setPrefillBanner] = useState("");
  const [loadingCities, setLoadingCities] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    let cancelled = false;

    async function loadInitialData() {
      try {
        const cityList = await getCities();
        if (!cancelled) setCities(cityList);

        if (fromJobId) {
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
            setRequest({
              ...derived,
              environment_assumptions:
                derived.environment_assumptions ?? DEFAULT_ENVIRONMENT_ASSUMPTIONS,
            });
            setPrefillBanner(
              `Pre-filled from inverse-design optimum "${opt.name}" (${opt.city_id}). Submit to verify its 2-hour transient temperature and heat-flux curves.`,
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
  }, [fromJobId, fromOptimizationId]);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (submitting) return;

    setSubmitting(true);
    setError("");

    try {
      const job = await createSimulationJob(request);
      router.push(`/simulations/${job.id}`);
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
          <p className="text-sm font-medium text-cyan-400">Historical Weather Simulation</p>
          <h1 className="mt-2 text-3xl font-bold">Historical Weather-Driven Simulation</h1>
          <p className="mt-3 max-w-3xl text-slate-400">
            Using public historical hourly weather data (ERA5 or NASA POWER), create asynchronous
            dynamic simulation tasks for ordinary clothing and radiative cooling clothing.
          </p>
        </header>

        {prefillBanner && (
          <div className="mt-6 rounded-xl border border-cyan-800 bg-cyan-950/40 p-4 text-sm text-cyan-200">
            {prefillBanner}
          </div>
        )}

        <form
          onSubmit={handleSubmit}
          className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6"
        >
          <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
            <label className="block">
              <span className="mb-2 block text-sm text-slate-300">City</span>
              <select
                value={request.city_id}
                disabled={loadingCities || submitting}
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
              <span className="mb-2 block text-sm text-slate-300">Local Start Time</span>
              <input
                type="datetime-local"
                required
                value={request.start_time_local}
                disabled={submitting}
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
                onChange={(person) => setRequest((current) => ({ ...current, person }))}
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
            disabled={submitting || loadingCities || cities.length === 0}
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
      </div>
    </main>
  );
}
