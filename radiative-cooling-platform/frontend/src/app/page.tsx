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
