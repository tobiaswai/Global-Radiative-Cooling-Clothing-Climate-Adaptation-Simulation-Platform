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
