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