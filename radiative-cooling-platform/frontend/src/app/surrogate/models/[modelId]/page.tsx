"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { UseBadges } from "@/components/surrogate/use-badges";
import {
  AcceptanceTable,
  AggregateCalibrationTable,
  AggregateTable,
  MetricsTable,
  PerDayVsAggregate,
  RankingTable,
  RegimeBreakdown,
  targetLabel,
} from "@/components/surrogate/validation-tables";
import {
  getSurrogateModel,
  getSurrogateModelExportUrl,
  getSurrogateReportUrl,
} from "@/lib/api-client";
import { describeAggregateRule } from "@/lib/atlas";
import { formatNumber } from "@/lib/format";
import { MODEL_USES } from "@/lib/screening";
import {
  DEFAULT_REGRESSOR_TYPE,
  DEFAULT_SAMPLING_STRATEGY,
  REGRESSOR_LABELS,
  SAMPLING_STRATEGY_LABELS,
} from "@/lib/surrogate-training";
import { formatYears } from "@/lib/temporal";
import type { ModelUse, SurrogateModelDetail } from "@/types/surrogate";

const ACTIVE = new Set(["queued", "training"]);

export default function SurrogateModelPage() {
  const { modelId } = useParams<{ modelId: string }>();
  const [detail, setDetail] = useState<SurrogateModelDetail | null>(null);
  const [error, setError] = useState("");
  const [splitName, setSplitName] = useState<string | null>(null);
  const [target, setTarget] = useState<string | null>(null);
  const [use, setUse] = useState<ModelUse | "all">("all");

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;
    async function load() {
      try {
        const next = await getSurrogateModel(modelId);
        if (disposed) return;
        setDetail(next);
        setError("");
        if (ACTIVE.has(next.status)) timer = window.setTimeout(load, 10000);
      } catch (caught) {
        if (disposed) return;
        setError(caught instanceof Error ? caught.message : "Unable to load model");
        timer = window.setTimeout(load, 15000);
      }
    }
    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [modelId]);

  if (!detail) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error
          ? <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">{error}</div>
          : <p className="text-slate-400">Loading…</p>}
      </main>
    );
  }

  const report = detail.report;
  const splits = report?.splits ?? [];
  const split = splits.find((item) => item.split === splitName) ?? splits[0] ?? null;
  const focus = target ?? report?.targets[0] ?? null;
  const checks = (report?.acceptance ?? []).filter((item) => use === "all" || item.use === use);
  const rule = describeAggregateRule(detail.training);
  const regressorKey =
    detail.regressor_type ??
    detail.training.regressor_type ??
    report?.regressor_type ??
    DEFAULT_REGRESSOR_TYPE;

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/surrogate" className="hover:text-white">Surrogate models</Link> /{" "}
          <span className="text-slate-200">{detail.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{detail.name}</h1>
              <p className="mt-2 text-sm text-slate-400">
                {detail.status}
                {detail.status === "completed" && <UseBadges model={detail} />}
                {detail.stale && <span className="ml-2 text-red-300">stale</span>}
                {detail.outdated && <span className="ml-2 text-red-300">outdated</span>}
              </p>
            </div>
            {detail.status === "completed" && (
              <div className="flex flex-wrap gap-2 text-sm">
                <a
                  href={getSurrogateReportUrl(detail.id)}
                  className="rounded-lg border border-cyan-700 px-4 py-2 text-cyan-300 hover:bg-cyan-950"
                >
                  report.md
                </a>
                <a
                  href={getSurrogateModelExportUrl(detail.id, "csv")}
                  className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:border-cyan-700"
                >
                  Export CSV
                </a>
                <a
                  href={getSurrogateModelExportUrl(detail.id, "json")}
                  className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:border-cyan-700"
                >
                  Export JSON
                </a>
              </div>
            )}
          </div>
          {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
          {detail.error_message && <p className="mt-3 text-sm text-red-300">{detail.error_message}</p>}
          <dl className="mt-5 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
            <Item label="Regressor family" value={REGRESSOR_LABELS[regressorKey] ?? regressorKey} />
            <Item label="Feature set" value={detail.training.feature_set ?? report?.feature_set ?? "—"} />
            <Item label="Target mode" value={detail.target_mode} />
            <Item label="Rows" value={report ? report.row_count.toLocaleString() : "—"} />
            <Item label="Training years" value={formatYears(detail.training_years)} />
            <Item label="Temporal validation" value={report?.temporal_validation ? "leave-one-year" : "not evaluated"} />
            <Item label="Acceptance basis" value={report?.acceptance_basis ?? "—"} />
            <Item label="Context radius" value={formatNumber(report?.context_domain_threshold, 3)} />
            <Item
              label="Material simplex radius"
              value={
                report?.material_domain_threshold != null
                  ? `${formatNumber(report.material_domain_threshold, 3)} (${report.material_domain_columns?.length ?? 0} vars)`
                  : "not recorded (pre-Stage 30)"
              }
            />
            <Item
              label="Dataset sampling"
              value={
                SAMPLING_STRATEGY_LABELS[detail.sampling_strategy ?? DEFAULT_SAMPLING_STRATEGY] ??
                detail.sampling_strategy ??
                DEFAULT_SAMPLING_STRATEGY
              }
            />
            <Item label="Aggregate rule" value={rule ?? "not recorded (trained before Stage 20)"} />
            <Item
              label="Inference latency"
              value={
                report
                  ? `${formatNumber(report.prediction_microseconds_per_row, 1)} µs / row`
                  : "—"
              }
            />
            <Item
              label="Single-core ODE speedup"
              value={
                report?.physics_seconds_per_simulation &&
                report.prediction_microseconds_per_row > 0
                  ? `~${Math.round(
                      (report.physics_seconds_per_simulation * 1_000_000) /
                        report.prediction_microseconds_per_row,
                    ).toLocaleString()}× (vs ${(
                      report.physics_seconds_per_simulation * 1000
                    ).toFixed(1)} ms ODE)`
                  : "—"
              }
            />
          </dl>
        </section>

        {!report && (
          <p className="text-slate-400">
            {ACTIVE.has(detail.status)
              ? "Training… the report appears when the model completes."
              : "No validation report."}
          </p>
        )}

        {report && focus && (
          <>
            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="mb-4 flex flex-wrap items-center justify-between gap-4">
                <h2 className="text-xl font-semibold">Per-day vs aggregate error</h2>
                <Tabs
                  options={report.targets.map((item) => ({ value: item, label: targetLabel(item) }))}
                  value={focus}
                  onChange={setTarget}
                />
              </div>
              <PerDayVsAggregate splits={splits} target={focus} />
            </section>

            {(report.aggregate_interval_calibrations?.length ?? 0) > 0 && (
              <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
                <h2 className="text-xl font-semibold">
                  Aggregate interval calibration (split-conformal, Stage 33)
                </h2>
                <p className="mb-4 mt-1 text-xs text-slate-400">
                  Signed split-conformal quantile/ensemble margins calibrated on out-of-fold
                  city × year × material aggregates (two-half honest city cross-calibration).
                </p>
                <AggregateCalibrationTable rows={report.aggregate_interval_calibrations!} />
              </section>
            )}

            <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="mb-4 flex flex-wrap items-center justify-between gap-4">
                <h2 className="text-xl font-semibold">Acceptance checks</h2>
                <Tabs
                  options={[
                    { value: "all", label: "all" },
                    ...MODEL_USES.map((item) => ({ value: item, label: item })),
                  ]}
                  value={use}
                  onChange={(value) => setUse(value as ModelUse | "all")}
                />
              </div>
              <AcceptanceTable checks={checks} />
            </section>

            {split && (
              <section className="space-y-6 rounded-2xl border border-slate-800 bg-slate-900 p-6">
                <div className="flex flex-wrap items-center justify-between gap-4">
                  <h2 className="text-xl font-semibold">{split.split} ({split.fold_count} folds)</h2>
                  <Tabs
                    options={splits.map((item) => ({ value: item.split, label: item.split }))}
                    value={split.split}
                    onChange={setSplitName}
                  />
                </div>
                <Block title="All rows"><MetricsTable rows={split.metrics} /></Block>
                {(split.in_domain_metrics?.length ?? 0) > 0 && (
                  <Block title={`In-domain rows (${formatNumber((split.in_domain_share ?? 0) * 100, 1)} % of all)`}>
                    <MetricsTable rows={split.in_domain_metrics!} />
                  </Block>
                )}
                {(split.ranking?.length ?? 0) > 0 && (
                  <Block title="Within-day ranking"><RankingTable rows={split.ranking!} /></Block>
                )}
                {(split.aggregate?.length ?? 0) > 0 && (
                  <Block title="City × year × material aggregates (out-of-fold)">
                    <AggregateTable rows={split.aggregate!} />
                  </Block>
                )}
                <Block title={`Error by regime – ${targetLabel(focus)}`}>
                  <RegimeBreakdown rows={split.error_breakdown ?? []} target={focus} />
                </Block>
              </section>
            )}
          </>
        )}
      </div>
    </main>
  );
}

function Item({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className="mt-1 break-words font-mono text-xs text-slate-200">{value}</dd>
    </div>
  );
}

function Block({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div>
      <h3 className="mb-2 text-sm font-semibold text-slate-300">{title}</h3>
      {children}
    </div>
  );
}

function Tabs({
  options,
  value,
  onChange,
}: {
  options: { value: string; label: string }[];
  value: string;
  onChange: (value: string) => void;
}) {
  return (
    <div className="flex flex-wrap gap-2">
      {options.map((option) => (
        <button
          key={option.value}
          type="button"
          aria-pressed={option.value === value}
          onClick={() => onChange(option.value)}
          className={`rounded-lg border px-3 py-1.5 text-xs ${
            option.value === value
              ? "border-cyan-400 bg-cyan-950 text-cyan-200"
              : "border-slate-700 text-slate-400"
          }`}
        >
          {option.label}
        </button>
      ))}
    </div>
  );
}
