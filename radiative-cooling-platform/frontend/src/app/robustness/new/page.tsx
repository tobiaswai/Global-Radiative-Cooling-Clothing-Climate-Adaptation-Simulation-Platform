"use client";

import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useEffect, useMemo, useState } from "react";

import { NumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import {
  createRobustnessStudy, estimateRobustnessStudy, getOptimization, getVariantPresets, listOptimizations,
} from "@/lib/api-client";
import { OBJECTIVE_LABELS, VARIABLE_LABELS } from "@/lib/optimization-labels";
import { describeOverrides, orderedSelection } from "@/lib/robustness";
import { physicsOnlyRequest, searchModeOf } from "@/lib/surrogate-assist";
import type { OptimizationCreate, OptimizationJob } from "@/types/optimization";
import type { RobustnessEstimate, RobustnessStudyCreate, VariantPresetCatalog } from "@/types/robustness";

export default function NewRobustnessPage() {
  return (
    <Suspense fallback={<main className="min-h-screen bg-slate-950 p-10 text-slate-400">Loading…</main>}>
      <NewRobustnessContent />
    </Suspense>
  );
}

function NewRobustnessContent() {
  const router = useRouter();
  const requested = useSearchParams().get("from");
  const [jobs, setJobs] = useState<OptimizationJob[]>([]);
  const [catalog, setCatalog] = useState<VariantPresetCatalog | null>(null);
  const [sourceId, setSourceId] = useState<string | null>(requested);
  const [base, setBase] = useState<OptimizationCreate | null>(null);
  const [name, setName] = useState("");
  const [selected, setSelected] = useState<string[]>([]);
  const [tolerance, setTolerance] = useState(0.1);
  const [crossEvaluate, setCrossEvaluate] = useState(true);
  const [estimate, setEstimate] = useState<{ key: string; data: RobustnessEstimate | null; error: string } | null>(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [convertedFromAssisted, setConvertedFromAssisted] = useState(false);

  useEffect(() => {
    let disposed = false;
    Promise.all([listOptimizations(50, 0), getVariantPresets()])
      .then(([list, presets]) => {
        if (disposed) return;
        const standalone = list.items.filter((job) => !job.robustness_study_id);
        setJobs(standalone);
        setCatalog(presets);
        setSelected(presets.default_keys);
        setSourceId((current) => current ?? standalone[0]?.id ?? null);
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load");
      });
    return () => { disposed = true; };
  }, []);

  useEffect(() => {
    if (!sourceId) return;
    let disposed = false;
    getOptimization(sourceId)
      .then((detail) => {
        if (disposed) return;
        setBase(physicsOnlyRequest(detail.request));
        setConvertedFromAssisted(
          searchModeOf(detail.request) !== "physics" || detail.request.initialization === "surrogate",
        );
        setName(`${detail.name} – robustness`);
      })
      .catch((caught: unknown) => {
        if (!disposed) setError(caught instanceof Error ? caught.message : "Unable to load optimization");
      });
    return () => { disposed = true; };
  }, [sourceId]);

  const request: RobustnessStudyCreate | null = useMemo(
    () => (base && catalog
      ? { name, base, variants: orderedSelection(catalog.presets, selected),
          stability_tolerance_fraction: tolerance, cross_evaluate: crossEvaluate }
      : null),
    [base, catalog, name, selected, tolerance, crossEvaluate],
  );
  const requestKey = request ? JSON.stringify(request) : "";
  const enough = (request?.variants.length ?? 0) >= 2;

  useEffect(() => {
    if (!request || request.variants.length < 2) return;
    let disposed = false;
    const timer = window.setTimeout(() => {
      estimateRobustnessStudy(request)
        .then((data) => { if (!disposed) setEstimate({ key: requestKey, data, error: "" }); })
        .catch((caught: unknown) => {
          if (!disposed) setEstimate({ key: requestKey, data: null, error: caught instanceof Error ? caught.message : "Estimate failed" });
        });
    }, 400);
    return () => { disposed = true; window.clearTimeout(timer); };
  }, [request, requestKey]);

  const current = estimate?.key === requestKey ? estimate : null;

  function toggle(key: string) {
    setSelected((list) => (list.includes(key) ? list.filter((k) => k !== key) : list.length >= 8 ? list : [...list, key]));
  }

  async function submit() {
    if (!request) return;
    setSubmitting(true);
    setError("");
    try {
      const study = await createRobustnessStudy(request);
      router.push(`/robustness/${study.id}`);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to create study");
      setSubmitting(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl space-y-6 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/robustness" className="hover:text-white">Robustness studies</Link> / <span className="text-slate-200">New</span>
        </nav>
        <header>
          <h1 className="text-3xl font-bold">New Assumption Robustness Study</h1>
          <p className="mt-2 max-w-4xl text-slate-400">
            The selected optimization is repeated once per variant. Variants change only environment
            assumptions or the wearer&apos;s activity; city, months, garments, variables, objective and
            constraints stay fixed. Initialization is Latin hypercube in every variant.
          </p>
        </header>

        {error && <div role="alert" className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>}

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">Base search</h2>
          <div className="grid gap-5 md:grid-cols-2">
            <SelectField label="Optimization to repeat" value={sourceId ?? ""}
              options={jobs.length ? jobs.map((j) => ({ value: j.id, label: `${j.name} · ${j.city_id} · ${j.status}` }))
                                   : [{ value: "", label: "No optimization available" }]}
              onChange={(id) => setSourceId(id || null)} />
            <label className="block">
              <span className="mb-2 block text-sm text-slate-300">Study name</span>
              <input value={name} onChange={(e) => setName(e.target.value)}
                className="w-full rounded-lg border border-slate-700 bg-slate-950 px-3 py-2" />
            </label>
          </div>
          {base && (
            <p className="mt-4 text-sm text-slate-400">
              {base.city_id} · {base.year} · months {base.months.join(", ")} · {base.objective.sense}{" "}
              {OBJECTIVE_LABELS[base.objective.metric]} · variables{" "}
              {base.variables.map((v) => VARIABLE_LABELS[v.name]).join(", ")} · {base.constraints.length} constraint(s)
            </p>
          )}
          {convertedFromAssisted && (
            <p className="mt-3 text-sm text-amber-300">
              The source used the surrogate. Every variant runs plain physics differential evolution from a Latin
              hypercube, because a surrogate is only valid in its own environment context (ADR 0017, ADR 0021).
            </p>
          )}
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-2 text-xl font-semibold">Variants ({selected.length} selected, 2–8)</h2>
          <p className="mb-4 text-sm text-slate-400">Overrides are applied on top of the base request.</p>
          <div className="space-y-2">
            {catalog?.presets.map((preset) => (
              <label key={preset.key} className="flex cursor-pointer items-start gap-3 rounded-lg border border-slate-800 bg-slate-950/50 p-3">
                <input type="checkbox" checked={selected.includes(preset.key)} onChange={() => toggle(preset.key)}
                  className="mt-1 h-4 w-4 accent-cyan-400" />
                <span>
                  <span className="block text-sm text-slate-200">{preset.label}
                    <span className="ml-2 font-mono text-xs text-slate-500">{preset.key}</span></span>
                  <span className="block font-mono text-xs text-slate-500">{describeOverrides(preset)}</span>
                </span>
              </label>
            ))}
          </div>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">Analysis</h2>
          <div className="grid gap-5 md:grid-cols-2">
            <NumberField label="Stability tolerance (fraction of range)" value={tolerance} min={0.01} max={1} step={0.01}
              hint="A best parameter is stable when its spread across variants is at most this share of its range."
              onChange={setTolerance} />
            <label className="flex items-center gap-3 text-sm">
              <input type="checkbox" checked={crossEvaluate} onChange={(e) => setCrossEvaluate(e.target.checked)}
                className="h-4 w-4 accent-cyan-400" />
              Cross-evaluate every optimum under every variant (physics)
            </label>
          </div>
        </section>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <h2 className="mb-5 text-xl font-semibold">Workload estimate</h2>
          {!enough ? <p className="text-sm text-amber-300">Select at least two variants.</p>
            : current?.data ? (
              <dl className="grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
                <Stat label="Variants" value={current.data.variant_count} />
                <Stat label="Optimizer simulations (max)" value={current.data.optimizer_simulation_budget} />
                <Stat label="Cross-evaluation simulations" value={current.data.cross_evaluation_simulations} />
                <Stat label="Total (max)" value={current.data.total_simulation_budget} />
              </dl>
            ) : current?.error ? <p className="text-sm text-amber-300">{current.error}</p>
            : <p className="text-sm text-slate-400">Calculating…</p>}
        </section>

        <button type="button" onClick={submit} disabled={submitting || !enough || !request || Boolean(current?.error)}
          className="rounded-xl bg-cyan-400 px-8 py-3 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50">
          {submitting ? "Submitting…" : "Start study"}
        </button>
      </div>
    </main>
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