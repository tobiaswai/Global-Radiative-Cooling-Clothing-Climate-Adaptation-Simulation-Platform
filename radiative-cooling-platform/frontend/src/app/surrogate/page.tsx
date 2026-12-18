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
  ALL_SURROGATE_TARGETS,
  ATLAS_CORE_TARGETS,
  DEFAULT_REGRESSOR_TYPE,
  DEFAULT_SURROGATE_TARGETS,
  DEFAULT_TRAINING_HYPERPARAMETERS,
  POINT_LOSSES,
  POINT_LOSS_LABELS,
  REGIME_FEATURE_SET,
  REGRESSOR_LABELS,
  REGRESSOR_TYPES,
  aggregateFactorRelaxed,
  featureSetOptionsFor,
  normalizeFeatureSet,
  trainingRequest,
  validateAggregateOptions,
  type AggregateOptions,
  type TrainingHyperparameters,
} from "@/lib/surrogate-training";
import { formatYears } from "@/lib/temporal";
import type { MetricName } from "@/types/optimization";
import type {
  ExposureMatchRule,
  FeatureSet,
  PointLoss,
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
  const [hyperparams, setHyperparams] = useState<Required<TrainingHyperparameters>>(
    DEFAULT_TRAINING_HYPERPARAMETERS,
  );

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
    if (hyperparams.targets.length === 0) {
      setError("Select at least one target metric to train.");
      return;
    }
    if (hyperparams.lower_quantile >= hyperparams.upper_quantile) {
      setError("Lower quantile must be strictly smaller than upper quantile.");
      return;
    }
    return run(dataset.id, () =>
      trainSurrogateModel(
        trainingRequest(
          dataset,
          featureSet,
          targetMode,
          aggregate,
          regressorType,
          hyperparams,
        ),
      ),
    );
  }

  function toggleTarget(metric: MetricName) {
    setHyperparams((prev) => {
      const exists = prev.targets.includes(metric);
      if (exists && prev.targets.length <= 1) return prev;
      return {
        ...prev,
        targets: exists
          ? prev.targets.filter((t) => t !== metric)
          : [...prev.targets, metric],
      };
    });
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

          <div className="mt-5 rounded-xl border border-slate-800 bg-slate-950/50 p-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div>
                <h3 className="text-sm font-semibold text-slate-100">
                  Target metrics ({hyperparams.targets.length} selected)
                </h3>
                <p className="mt-0.5 text-xs text-slate-400">
                  Use the 3 Climate Atlas Targets preset to exclude max-aggregated{" "}
                  <span className="font-mono">peak_core_temperature_c</span> when training
                  aggregate-trusted Global Climate Atlas surrogates (ADR 0020, ADR 0027).
                </p>
              </div>
              <div className="flex flex-wrap gap-2 text-xs">
                <button
                  type="button"
                  onClick={() =>
                    setHyperparams((prev) => ({
                      ...prev,
                      targets: [...DEFAULT_SURROGATE_TARGETS],
                    }))
                  }
                  className="rounded-lg border border-slate-700 px-2.5 py-1 text-slate-200 hover:border-cyan-600"
                >
                  4 Default Targets
                </button>
                <button
                  type="button"
                  onClick={() =>
                    setHyperparams((prev) => ({
                      ...prev,
                      targets: [...ATLAS_CORE_TARGETS],
                    }))
                  }
                  className="rounded-lg border border-cyan-700 px-2.5 py-1 text-cyan-300 hover:bg-cyan-950"
                >
                  3 Climate Atlas Targets
                </button>
              </div>
            </div>
            <div className="mt-3 flex flex-wrap gap-2">
              {ALL_SURROGATE_TARGETS.map((metric) => {
                const active = hyperparams.targets.includes(metric);
                return (
                  <button
                    key={metric}
                    type="button"
                    onClick={() => toggleTarget(metric)}
                    className={`rounded-full border px-3 py-1 text-xs transition ${
                      active
                        ? "border-cyan-500 bg-cyan-950/70 text-cyan-200"
                        : "border-slate-800 bg-slate-900 text-slate-400 hover:border-slate-600"
                    }`}
                  >
                    {METRIC_LABELS[metric] ?? metric}
                  </button>
                );
              })}
            </div>
          </div>

          <details className="mt-4 rounded-xl border border-slate-800 bg-slate-950/50 p-4">
            <summary className="cursor-pointer text-sm font-semibold">
              Estimator hyperparameters &amp; loss ({SHORT_REGRESSOR_LABELS[regressorType]})
            </summary>
            <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
              {regressorType === "gradient_boosting" ? (
                <>
                  <SelectField<PointLoss>
                    label="Point estimator loss"
                    value={hyperparams.point_loss}
                    options={POINT_LOSSES.map((loss) => ({
                      value: loss,
                      label: POINT_LOSS_LABELS[loss],
                    }))}
                    hint="L1 aligns point trees directly with the 0.05 °C MAE gate."
                    onChange={(point_loss) =>
                      setHyperparams((prev) => ({ ...prev, point_loss }))
                    }
                  />
                  <NumberField
                    label="Max boosting iterations"
                    value={hyperparams.max_iter}
                    min={20}
                    max={2000}
                    step={50}
                    onChange={(max_iter) =>
                      setHyperparams((prev) => ({ ...prev, max_iter }))
                    }
                  />
                  <NumberField
                    label="Max leaf nodes"
                    value={hyperparams.max_leaf_nodes}
                    min={8}
                    max={255}
                    step={8}
                    onChange={(max_leaf_nodes) =>
                      setHyperparams((prev) => ({ ...prev, max_leaf_nodes }))
                    }
                  />
                  <NumberField
                    label="Learning rate"
                    value={hyperparams.learning_rate}
                    min={0.01}
                    max={0.5}
                    step={0.01}
                    onChange={(learning_rate) =>
                      setHyperparams((prev) => ({ ...prev, learning_rate }))
                    }
                  />
                  <NumberField
                    label="Min samples per leaf"
                    value={hyperparams.min_samples_leaf}
                    min={1}
                    max={1000}
                    step={5}
                    onChange={(min_samples_leaf) =>
                      setHyperparams((prev) => ({ ...prev, min_samples_leaf }))
                    }
                  />
                </>
              ) : (
                <>
                  <NumberField
                    label="MLP ensemble size"
                    value={hyperparams.mlp_ensemble_size}
                    min={3}
                    max={15}
                    step={1}
                    onChange={(mlp_ensemble_size) =>
                      setHyperparams((prev) => ({ ...prev, mlp_ensemble_size }))
                    }
                  />
                  <SelectField
                    label="MLP hidden layer architecture"
                    value={hyperparams.mlp_hidden_layers.join(",")}
                    options={[
                      { value: "64,32", label: "[64, 32] (default compact)" },
                      { value: "128,64", label: "[128, 64] (medium capacity)" },
                      { value: "128,64,32", label: "[128, 64, 32] (3-layer deep)" },
                    ]}
                    onChange={(val) =>
                      setHyperparams((prev) => ({
                        ...prev,
                        mlp_hidden_layers: val.split(",").map(Number),
                      }))
                    }
                  />
                  <NumberField
                    label="Max epochs"
                    value={hyperparams.max_iter}
                    min={50}
                    max={1000}
                    step={50}
                    onChange={(max_iter) =>
                      setHyperparams((prev) => ({ ...prev, max_iter }))
                    }
                  />
                  <NumberField
                    label="L2 regularization (alpha)"
                    value={hyperparams.l2_regularization}
                    min={0}
                    max={1}
                    step={0.01}
                    onChange={(l2_regularization) =>
                      setHyperparams((prev) => ({ ...prev, l2_regularization }))
                    }
                  />
                </>
              )}
              <NumberField
                label="Lower interval quantile"
                value={hyperparams.lower_quantile}
                min={0.02}
                max={0.45}
                step={0.05}
                onChange={(lower_quantile) =>
                  setHyperparams((prev) => ({ ...prev, lower_quantile }))
                }
              />
              <NumberField
                label="Upper interval quantile"
                value={hyperparams.upper_quantile}
                min={0.55}
                max={0.98}
                step={0.05}
                onChange={(upper_quantile) =>
                  setHyperparams((prev) => ({ ...prev, upper_quantile }))
                }
              />
              <OptionalNumberField
                label="City hold-out folds"
                value={hyperparams.city_holdout_folds}
                placeholder="Exact leave-one-city"
                min={3}
                max={50}
                step={1}
                onChange={(city_holdout_folds) =>
                  setHyperparams((prev) => ({ ...prev, city_holdout_folds }))
                }
              />
            </div>
            <button
              type="button"
              onClick={() => setHyperparams(DEFAULT_TRAINING_HYPERPARAMETERS)}
              className="mt-3 text-xs text-slate-400 underline hover:text-white"
            >
              Reset hyperparameters &amp; targets
            </button>
          </details>

          <details className="mt-4 rounded-xl border border-slate-800 bg-slate-950/50 p-4">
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
                      {m.context_label && (
                        <p className="mt-0.5 text-xs text-slate-400">
                          {m.canonical_context === false && (
                            <span className="mr-1.5 rounded-full bg-violet-950 px-1.5 py-0.5 text-[10px] text-violet-300">
                              specialized
                            </span>
                          )}
                          {m.context_label}
                        </p>
                      )}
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
