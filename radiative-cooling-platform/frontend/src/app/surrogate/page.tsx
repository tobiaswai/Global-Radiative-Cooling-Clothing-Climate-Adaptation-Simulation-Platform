"use client";

import Link from "next/link";
import { Fragment, useCallback, useEffect, useState } from "react";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import { DatasetChunksPanel } from "@/components/surrogate/dataset-chunks-panel";
import { UseBadges } from "@/components/surrogate/use-badges";
import {
  backfillSurrogateAnchors,
  cancelSurrogateDataset,
  getSurrogateModelExportUrl,
  getSurrogateReportUrl,
  listSurrogateDatasets,
  listSurrogateModels,
  trainSurrogateModel,
} from "@/lib/api-client";
import { isAtlasCapable } from "@/lib/atlas";
import { METRIC_LABELS } from "@/lib/optimization-labels";
import { formatRelativeTime } from "@/lib/relative-time";
import { USE_DESCRIPTIONS, isUsableModel } from "@/lib/screening";
import {
  AGGREGATE_DEFAULTS,
  DEFAULT_REGRESSOR_TYPE,
  REGIME_FEATURE_SET,
  REGRESSOR_LABELS,
  REGRESSOR_TYPES,
  aggregateFactorRelaxed,
  featureSetOptionsFor,
  normalizeFeatureSet,
  trainingRequest,
  validateAggregateOptions,
  type AggregateOptions,
} from "@/lib/surrogate-training";
import { formatYears } from "@/lib/temporal";
import type { MetricName } from "@/types/optimization";
import type {
  ExposureMatchRule,
  FeatureSet,
  RegressorType,
  SurrogateDataset,
  SurrogateModel,
  TargetMode,
} from "@/types/surrogate";

const ACTIVE_DATASET = new Set(["running", "finalizing"]);
const ACTIVE_MODEL = new Set(["queued", "training"]);
const TARGET_MODE_LABELS: Record<TargetMode, string> = {
  absolute: "Absolute",
  anchored_residual: "Anchored residual",
};
const SHORT_REGRESSOR_LABELS: Record<RegressorType, string> = {
  gradient_boosting: "GBDT + Conformal",
  mlp_ensemble: "MLP Ensemble + Conformal",
};

function missingAnchors(dataset: SurrogateDataset): number {
  return Math.max(0, dataset.completed_chunks - dataset.anchored_chunks);
}

export default function SurrogatePage() {
  const [datasets, setDatasets] = useState<SurrogateDataset[]>([]);
  const [models, setModels] = useState<SurrogateModel[]>([]);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState<string | null>(null);
  const [revision, setRevision] = useState(0);
  const [backfilling, setBackfilling] = useState<string[]>([]);
  const [stateWatching, setStateWatching] = useState<string[]>([]);
  const [expanded, setExpanded] = useState<string | null>(null);
  const [featureSet, setFeatureSet] = useState<FeatureSet>(REGIME_FEATURE_SET);
  const [targetMode, setTargetMode] = useState<TargetMode>("anchored_residual");
  const [regressorType, setRegressorType] = useState<RegressorType>(DEFAULT_REGRESSOR_TYPE);
  const [aggregate, setAggregate] = useState<AggregateOptions>(AGGREGATE_DEFAULTS);

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const [d, m] = await Promise.all([
          listSurrogateDatasets(),
          listSurrogateModels(),
        ]);
        if (disposed) return;
        setDatasets(d.items);
        setModels(m.items);
        setError("");
        const pendingBackfill = d.items.some(
          (x) => backfilling.includes(x.id) && missingAnchors(x) > 0,
        );
        if (
          pendingBackfill ||
          d.items.some((x) => ACTIVE_DATASET.has(x.status)) ||
          m.items.some((x) => ACTIVE_MODEL.has(x.status))
        ) {
          timer = window.setTimeout(load, 5000);
        }
      } catch (caught) {
        if (!disposed) {
          setError(
            caught instanceof Error ? caught.message : "Unable to load",
          );
        }
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [revision, backfilling]);

  async function run(id: string, action: () => Promise<unknown>) {
    setBusy(id);
    try {
      await action();
      setRevision((r) => r + 1);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Request failed");
    } finally {
      setBusy(null);
    }
  }

  function train(dataset: SurrogateDataset) {
    const problem = validateAggregateOptions(aggregate);
    if (problem) {
      setError(problem);
      return;
    }
    return run(dataset.id, () =>
      trainSurrogateModel(
        trainingRequest(dataset, featureSet, targetMode, aggregate, regressorType),
      ),
    );
  }

  function backfill(dataset: SurrogateDataset) {
    setBackfilling((current) =>
      current.includes(dataset.id) ? current : [...current, dataset.id],
    );
    return run(dataset.id, () => backfillSurrogateAnchors(dataset.id));
  }

  function backfillState(dataset: SurrogateDataset) {
    setStateWatching((current) =>
      current.includes(dataset.id) ? current : [...current, dataset.id],
    );
    setExpanded(dataset.id);
    return run(dataset.id, () => backfillSurrogateAnchors(dataset.id, true));
  }

  const stateReady = useCallback(
    (id: string) =>
      setStateWatching((current) => current.filter((item) => item !== id)),
    [],
  );

  function updateAggregate<K extends keyof AggregateOptions>(
    key: K,
    value: AggregateOptions[K],
  ) {
    setAggregate((current) => ({ ...current, [key]: value }));
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <header className="flex flex-wrap items-center justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Machine Learning</p>
            <h1 className="mt-2 text-3xl font-bold">
              Physics-trained Surrogate Models
            </h1>
            <p className="mt-3 max-w-4xl text-slate-400">
              Datasets are generated by the physics engine. Anchored-residual
              models learn the difference to the base garment, whose metrics are
              simulated once per sample day (ADR 0014). Choose between Gradient
              Boosting with quantile/conformal intervals or a Small Neural
              Network (MLP) Ensemble with spread/conformal intervals (ADR 0025).
            </p>
          </div>
          <div className="flex flex-wrap gap-3">
            <Link
              href="/surrogate/datasets/new"
              className="rounded-lg bg-cyan-400 px-5 py-2.5 font-semibold text-slate-950 hover:bg-cyan-300"
            >
              + New dataset
            </Link>
            <Link
              href="/surrogate/atlases"
              className="rounded-lg border border-cyan-700 px-5 py-2.5 text-cyan-300"
            >
              Climate atlases
            </Link>
            <Link
              href="/surrogate/screenings"
              className="rounded-lg border border-cyan-700 px-5 py-2.5 text-cyan-300"
            >
              Screenings
            </Link>
            <Link
              href="/surrogate/sweep"
              className="rounded-lg border border-cyan-700 px-5 py-2.5 text-cyan-300"
            >
              Quick sweep
            </Link>
          </div>
        </header>

        {error && (
          <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-5">
          <h2 className="text-lg font-semibold">Training options</h2>
          <div className="mt-4 grid gap-5 md:grid-cols-3">
            <SelectField<RegressorType>
              label="Regressor family"
              value={regressorType}
              options={REGRESSOR_TYPES.map((value) => ({
                value,
                label: REGRESSOR_LABELS[value],
              }))}
              hint={
                regressorType === "mlp_ensemble"
                  ? "5x standardized [64, 32] ReLU networks; ensemble spread + conformal calibration."
                  : "HistGradientBoosting point + quantile regressors with split-conformal margin."
              }
              onChange={setRegressorType}
            />
            <SelectField<TargetMode>
              label="Target"
              value={targetMode}
              options={[
                {
                  value: "anchored_residual",
                  label: "Anchored residual (recommended)",
                },
                { value: "absolute", label: "Absolute (Stage 13/14)" },
              ]}
              hint="Anchored models need physics anchors on every chunk."
              onChange={(mode) => {
                setTargetMode(mode);
                setFeatureSet((current) => normalizeFeatureSet(current, mode));
              }}
            />
            <SelectField<FeatureSet>
              label="Feature set"
              value={featureSet}
              options={featureSetOptionsFor(targetMode)}
              hint={
                featureSet === REGIME_FEATURE_SET
                  ? "Adds 8 anchor state features; needs format 2 state anchors."
                  : targetMode === "absolute"
                    ? "Regime-informed requires anchored residual targets."
                    : undefined
              }
              onChange={setFeatureSet}
            />
          </div>

          <details className="mt-5 rounded-xl border border-slate-800 bg-slate-950/50 p-4">
            <summary className="cursor-pointer text-sm font-semibold">
              Aggregate acceptance (city × year × material, used by atlases)
            </summary>
            <p className="mt-2 max-w-4xl text-sm text-slate-400">
              Out-of-fold predictions are averaged per city, year and material.
              Cooling targets use only exposure-eligible days.
            </p>
            <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
              <NumberField
                label="Aggregate MAE factor"
                value={aggregate.aggregate_mae_factor}
                min={0.1}
                max={3}
                step={0.1}
                hint="Default 1.0 (not relaxed)."
                onChange={(value) => updateAggregate("aggregate_mae_factor", value)}
              />
              <OptionalNumberField
                label="Minimum air temperature"
                suffix="°C"
                value={aggregate.aggregate_minimum_air_temperature_c}
                placeholder="No threshold"
                min={-50}
                max={70}
                step={0.5}
                onChange={(value) => updateAggregate("aggregate_minimum_air_temperature_c", value)}
              />
              <OptionalNumberField
                label="Minimum solar radiation"
                suffix="W/m²"
                value={aggregate.aggregate_minimum_solar_radiation_w_m2}
                placeholder="No threshold"
                min={0}
                max={1500}
                step={10}
                onChange={(value) => updateAggregate("aggregate_minimum_solar_radiation_w_m2", value)}
              />
              <SelectField<ExposureMatchRule>
                label="Exposure match mode"
                value={aggregate.aggregate_exposure_match_mode}
                options={[
                  { value: "all", label: "All criteria must match" },
                  { value: "any", label: "Any criterion may match" },
                ]}
                onChange={(value) => updateAggregate("aggregate_exposure_match_mode", value)}
              />
            </div>
            {aggregateFactorRelaxed(aggregate) && (
              <p className="mt-3 text-sm text-amber-300">
                A factor above 1 relaxes the aggregate gate. ADR 0020 requires a recorded justification.
              </p>
            )}
            <button
              type="button"
              onClick={() => setAggregate(AGGREGATE_DEFAULTS)}
              className="mt-3 text-xs text-slate-400 underline hover:text-white"
            >
              Reset to defaults
            </button>
          </details>
        </section>

        <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900">
          <div className="flex items-center justify-between p-5">
            <h2 className="text-xl font-semibold">Datasets</h2>
            <Link
              href="/surrogate/datasets/new"
              className="rounded-lg border border-cyan-700 px-3.5 py-1.5 text-xs font-medium text-cyan-300 hover:bg-cyan-950"
            >
              + Create Sobol Dataset
            </Link>
          </div>
          <table className="w-full min-w-[64rem] text-left text-sm">
            <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-3">Name</th>
                <th className="px-5 py-3">Years</th>
                <th className="px-5 py-3">Status</th>
                <th className="px-5 py-3">Chunks</th>
                <th className="px-5 py-3">Anchors</th>
                <th className="px-5 py-3">Rows</th>
                <th className="px-5 py-3">Physics</th>
                <th className="px-5 py-3">Created</th>
                <th className="px-5 py-3" />
              </tr>
            </thead>
            <tbody>
              {datasets.map((d) => {
                const finished =
                  d.status === "completed" || d.status === "partial_completed";
                const missing = missingAnchors(d);
                const anchoredBlocked =
                  targetMode === "anchored_residual" && missing > 0;
                const open = expanded === d.id;
                return (
                  <Fragment key={d.id}>
                    <tr className="border-t border-slate-800">
                      <td className="px-5 py-3">
                        {d.name}
                        <p className="font-mono text-xs text-slate-500">
                          {d.id.slice(0, 8)}
                        </p>
                      </td>
                      <td className="px-5 py-3 font-mono text-xs">{formatYears(d.years)}</td>
                      <td className="px-5 py-3">
                        {d.status}
                        {d.error_message && (
                          <p className="text-xs text-red-300">
                            {d.error_message}
                          </p>
                        )}
                      </td>
                      <td className="px-5 py-3">
                        {d.completed_chunks} / {d.total_chunks}
                        {d.failed_chunks > 0 && (
                          <span className="ml-2 text-red-300">
                            {d.failed_chunks} failed
                          </span>
                        )}
                      </td>
                      <td
                        className={`px-5 py-3 ${
                          missing > 0 ? "text-amber-300" : "text-emerald-300"
                        }`}
                      >
                        {d.anchored_chunks} / {d.completed_chunks}
                      </td>
                      <td className="px-5 py-3">
                        {d.row_count.toLocaleString()}
                      </td>
                      <td className="px-5 py-3 font-mono text-xs">
                        {d.model_version}
                      </td>
                      <td className="px-5 py-3 text-slate-400">
                        {formatRelativeTime(d.created_at)}
                      </td>
                      <td className="space-x-2 whitespace-nowrap px-5 py-3 text-right">
                        <button
                          type="button"
                          onClick={() => setExpanded(open ? null : d.id)}
                          className="rounded-lg border border-slate-700 px-3 py-1.5 text-slate-300"
                        >
                          {open ? "Hide chunks" : "Chunks"}
                        </button>
                        {finished && missing > 0 && (
                          <button
                            type="button"
                            disabled={busy === d.id}
                            onClick={() => backfill(d)}
                            className="rounded-lg border border-amber-700 px-3 py-1.5 text-amber-300 disabled:opacity-50"
                          >
                            {backfilling.includes(d.id)
                              ? "Backfilling..."
                              : "Backfill anchors"}
                          </button>
                        )}
                        {finished && (
                          <button
                            type="button"
                            disabled={busy === d.id}
                            onClick={() => backfillState(d)}
                            title="Write metrics and state features (format 2)"
                            className="rounded-lg border border-violet-700 px-3 py-1.5 text-violet-300 disabled:opacity-50"
                          >
                            {stateWatching.includes(d.id)
                              ? "State backfill..."
                              : "Backfill state anchors"}
                          </button>
                        )}
                        {finished && (
                          <button
                            type="button"
                            disabled={busy === d.id || anchoredBlocked}
                            title={
                              anchoredBlocked
                                ? "Backfill anchors first"
                                : undefined
                            }
                            onClick={() => train(d)}
                            className="rounded-lg border border-cyan-700 px-3 py-1.5 text-cyan-300 disabled:opacity-50"
                          >
                            Train model
                          </button>
                        )}
                        {d.status === "running" && (
                          <button
                            type="button"
                            disabled={busy === d.id}
                            onClick={() =>
                              run(d.id, () => cancelSurrogateDataset(d.id))
                            }
                            className="rounded-lg border border-red-800 px-3 py-1.5 text-red-300 disabled:opacity-50"
                          >
                            Cancel
                          </button>
                        )}
                      </td>
                    </tr>
                    {open && (
                      <tr className="border-t border-slate-800">
                        <td colSpan={9} className="p-0">
                          <DatasetChunksPanel
                            datasetId={d.id}
                            watching={stateWatching.includes(d.id)}
                            onStateReady={() => stateReady(d.id)}
                          />
                        </td>
                      </tr>
                    )}
                  </Fragment>
                );
              })}
            </tbody>
          </table>
          {datasets.length === 0 && (
            <p className="p-5 text-sm text-slate-500">
              No datasets yet.{" "}
              <Link href="/surrogate/datasets/new" className="text-cyan-300 underline">
                Create a physics-labelled Sobol dataset in the browser
              </Link>
              .
            </p>
          )}
        </section>

        <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900">
          <h2 className="p-5 text-xl font-semibold">Models</h2>
          <table className="w-full min-w-[64rem] text-left text-sm">
            <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
              <tr>
                <th className="px-5 py-3">Name</th>
                <th className="px-5 py-3">Status</th>
                <th className="px-5 py-3">Architecture &amp; Target</th>
                <th className="px-5 py-3">Years</th>
                <th className="px-5 py-3">Leave-one-city MAE</th>
                <th className="px-5 py-3">Created</th>
                <th className="px-5 py-3" />
              </tr>
            </thead>
            <tbody>
              {models.map((m) => {
                const family = m.regressor_type ?? DEFAULT_REGRESSOR_TYPE;
                return (
                  <tr key={m.id} className="border-t border-slate-800">
                    <td className="px-5 py-3">
                      <Link href={`/surrogate/models/${m.id}`} className="text-cyan-300 hover:underline">
                        {m.name}
                      </Link>
                      <p className="font-mono text-xs text-slate-500">
                        {m.id.slice(0, 8)}
                      </p>
                    </td>
                    <td className="px-5 py-3">
                      {m.status}
                      {m.status === "completed" && <UseBadges model={m} />}
                      {m.stale && (
                        <span className="ml-2 rounded-full bg-red-950 px-2 py-0.5 text-xs text-red-300">
                          stale
                        </span>
                      )}
                      {m.outdated && (
                        <span className="ml-2 rounded-full bg-red-950 px-2 py-0.5 text-xs text-red-300">
                          outdated – retrain
                        </span>
                      )}
                      {m.error_message && (
                        <p className="text-xs text-red-300">{m.error_message}</p>
                      )}
                    </td>
                    <td className="px-5 py-3 text-xs">
                      <span className="block font-medium text-slate-200">
                        {SHORT_REGRESSOR_LABELS[family] ?? family}
                      </span>
                      <span className="text-slate-400">
                        {TARGET_MODE_LABELS[m.target_mode] ?? m.target_mode}
                      </span>
                    </td>
                    <td className="px-5 py-3 text-xs">
                      <span className="font-mono">{formatYears(m.training_years)}</span>
                      {m.temporal_validated_uses?.length > 0 ? (
                        <span className="ml-2 rounded-full bg-emerald-950 px-2 py-0.5 text-emerald-300">
                          LOYO: {m.temporal_validated_uses.join("+")}
                        </span>
                      ) : (
                        <span className="ml-2 rounded-full bg-slate-800 px-2 py-0.5 text-slate-400">
                          {m.training_years?.length < 2 ? "single year" : "temporal checks failed"}
                        </span>
                      )}
                    </td>
                    <td className="px-5 py-3 text-xs text-slate-300">
                      {Object.entries(m.headline_mae).map(([t, v]) => (
                        <p key={t}>
                          {METRIC_LABELS[t as MetricName] ?? t}:{" "}
                          <span className="font-mono">{v?.toFixed(4)}</span>
                        </p>
                      ))}
                      {Object.entries(m.temporal_mae ?? {}).map(([t, v]) => (
                        <p key={`loyo-${t}`} className="text-slate-500">
                          LOYO {METRIC_LABELS[t as MetricName] ?? t}:{" "}
                          <span className="font-mono">{v?.toFixed(4)}</span>
                        </p>
                      ))}
                    </td>
                    <td className="px-5 py-3 text-slate-400">
                      {formatRelativeTime(m.created_at)}
                    </td>
                    <td className="space-x-3 whitespace-nowrap px-5 py-3 text-right">
                      <Link href={`/surrogate/models/${m.id}`} className="text-cyan-300 underline">
                        Details
                      </Link>
                      {m.status === "completed" && (
                        <>
                          <a
                            href={getSurrogateReportUrl(m.id)}
                            className="text-cyan-300 underline"
                          >
                            Report
                          </a>
                          <a
                            href={getSurrogateModelExportUrl(m.id, "csv")}
                            className="text-cyan-300 underline"
                          >
                            CSV
                          </a>
                          <Link
                            href={`/surrogate/sweep?model=${m.id}`}
                            className="text-cyan-300 underline"
                          >
                            Sweep
                          </Link>
                        </>
                      )}
                      {isUsableModel(m) && (
                        <Link
                          href={`/surrogate/screenings/new?model=${m.id}`}
                          className="text-cyan-300 underline"
                        >
                          Screen
                        </Link>
                      )}
                      {isAtlasCapable(m) && (
                        <Link
                          href={`/surrogate/atlases/new?model=${m.id}`}
                          className="text-cyan-300 underline"
                        >
                          Atlas
                        </Link>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
          <ul className="space-y-1 p-5 text-xs text-slate-500">
            {(Object.entries(USE_DESCRIPTIONS) as [string, string][]).map(([use, text]) => (
              <li key={use}>
                <span className="font-mono text-slate-400">{use}</span>: {text}
              </li>
            ))}
            <li>Outlined badges are implied by prediction acceptance.</li>
          </ul>
        </section>
      </div>
    </main>
  );
}
