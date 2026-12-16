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
