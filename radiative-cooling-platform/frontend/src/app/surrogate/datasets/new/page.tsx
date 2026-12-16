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
