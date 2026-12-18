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