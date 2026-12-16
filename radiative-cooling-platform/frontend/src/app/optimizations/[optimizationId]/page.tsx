"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { LeaseBadge } from "@/components/global/lease-badge";
import { SaveCandidateButton } from "@/components/materials/save-candidate-button";
import { ConvergenceChart } from "@/components/optimization/convergence-chart";
import { RequirementMapChart } from "@/components/optimization/requirement-map-chart";
import { SurrogateSearchPanel } from "@/components/optimization/surrogate-search-panel";
import {
  cancelOptimization,
  getOptimization,
  getOptimizationExportUrl,
} from "@/lib/api-client";
import { formatNumber, formatSignedNumber } from "@/lib/format";
import { SEARCH_MODE_LABELS, searchModeOf } from "@/lib/surrogate-assist";
import {
  METRIC_LABELS,
  OBJECTIVE_LABELS,
  TERMINAL_OPTIMIZATION,
  TREND_LABELS,
  VARIABLE_LABELS,
  mapMetricFor,
} from "@/lib/optimization-labels";
import type {
  CandidateEvaluation,
  DecisionVariableName,
  EvaluationMetrics,
  InitializationReport,
  MetricName,
  OptimizationCreate,
  OptimizationJobDetail,
  OptimizationResult,
  RequirementMapResult,
} from "@/types/optimization";

export default function OptimizationDetailPage() {
  const { optimizationId } = useParams<{ optimizationId: string }>();
  const [job, setJob] = useState<OptimizationJobDetail | null>(null);
  const [error, setError] = useState("");
  const [revision, setRevision] = useState(0);
  const [cancelling, setCancelling] = useState(false);

  useEffect(() => {
    let disposed = false;
    let timer: number | null = null;

    async function load() {
      try {
        const detail = await getOptimization(optimizationId);
        if (disposed) return;
        setJob(detail);
        setError("");
        if (!TERMINAL_OPTIMIZATION.has(detail.status)) {
          timer = window.setTimeout(load, 3000);
        }
      } catch (caught) {
        if (disposed) return;
        setError(
          caught instanceof Error
            ? caught.message
            : "Unable to load optimization",
        );
        timer = window.setTimeout(load, 5000);
      }
    }

    void load();
    return () => {
      disposed = true;
      if (timer !== null) window.clearTimeout(timer);
    };
  }, [optimizationId, revision]);

  async function handleCancel() {
    setCancelling(true);
    try {
      await cancelOptimization(optimizationId);
      setRevision((r) => r + 1);
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "Unable to cancel",
      );
    } finally {
      setCancelling(false);
    }
  }

  if (!job) {
    return (
      <main className="min-h-screen bg-slate-950 p-10 text-white">
        {error ? (
          <div className="rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        ) : (
          <p className="text-slate-400">Loading…</p>
        )}
      </main>
    );
  }

  const objective = job.request.objective.metric;
  const result = job.result;
  const terminal = TERMINAL_OPTIMIZATION.has(job.status);
  const search = result?.search ?? null;
  const assisted = searchModeOf(job.request) === "surrogate_assisted";

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-7xl space-y-8 px-6 py-10">
        <nav className="text-sm text-slate-400">
          <Link href="/optimizations" className="hover:text-white">
            Inverse Design
          </Link>{" "}
          / <span className="text-slate-200">{job.name}</span>
        </nav>

        <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <h1 className="text-2xl font-bold">{job.name}</h1>
              <p className="mt-1 text-sm text-slate-400">
                {job.city_ids && job.city_ids.length > 1
                  ? `${job.city_ids.join(" + ")} (${job.city_aggregation ?? "mean"})`
                  : job.city_id}{" "}
                · months {job.request.months.join(", ")} ·{" "}
                {job.request.variables.length} variable(s) · objective:{" "}
                {job.request.objective.sense} {OBJECTIVE_LABELS[objective]}
                {" "}· search: {SEARCH_MODE_LABELS[searchModeOf(job.request)]}
                {job.request.assumption_variants && job.request.assumption_variants.length > 1 && (
                  <>
                    {" "}· {job.request.assumption_variants.length} assumption variants (
                    {job.request.assumption_aggregation ?? "worst_case"})
                  </>
                )}
              </p>
            </div>
            <div className="flex flex-wrap items-center gap-3">
              <LeaseBadge
                leaseState={job.lease_state}
                leaseOwner={job.lease_owner}
                lastHeartbeatAt={job.last_heartbeat_at}
                leaseExpiresAt={job.lease_expires_at}
              />
              {result && (
                <>
                  <Link
                    href={`/simulations/weather?optimization=${job.id}`}
                    className="rounded-lg bg-cyan-400 px-4 py-2 text-sm font-semibold text-slate-950 hover:bg-cyan-300"
                  >
                    Simulate best candidate
                  </Link>
                  <Link
                    href={`/global-analysis?optimization=${encodeURIComponent(job.id)}`}
                    className="rounded-lg border border-cyan-700 px-4 py-2 text-sm text-cyan-300 hover:bg-cyan-950"
                  >
                    Global Climate Batch →
                  </Link>
                  <SaveCandidateButton
                    baseMaterial={job.request.base_material}
                    parameters={result.best.parameters}
                    defaultName={`${job.name} (best)`}
                    sourceReference={`optimization job ${job.id}`}
                  />
                </>
              )}
              {terminal && !job.robustness_study_id && (
                <Link
                  href={`/robustness/new?from=${job.id}`}
                  className="rounded-lg border border-slate-700 px-4 py-2 text-slate-200 hover:bg-slate-800"
                >
                  Robustness study
                </Link>
              )}
              {job.robustness_study_id && (
                <Link
                  href={`/robustness/${job.robustness_study_id}`}
                  className="rounded-lg border border-violet-800 px-4 py-2 text-violet-300"
                >
                  Variant {job.variant_key} of a study
                </Link>
              )}
              {result && (
                <a
                  href={getOptimizationExportUrl(job.id)}
                  className="rounded-lg border border-cyan-700 px-4 py-2 text-cyan-300"
                >
                  Download export
                </a>
              )}
              {!terminal && (
                <button
                  type="button"
                  onClick={handleCancel}
                  disabled={cancelling || job.status === "cancelling"}
                  className="rounded-lg border border-red-800 px-4 py-2 text-red-300 disabled:opacity-50"
                >
                  {job.status === "cancelling"
                    ? "Cancel requested…"
                    : "Cancel"}
                </button>
              )}
            </div>
          </div>
          <div className="mt-5 h-3 overflow-hidden rounded-full bg-slate-800">
            <div
              className="h-full bg-cyan-400 transition-all"
              style={{ width: `${job.progress}%` }}
            />
          </div>
          <p className="mt-2 text-sm text-slate-400">
            {job.status} · {job.stage} · {job.evaluation_count} evaluations ·{" "}
            {job.progress}%
          </p>
          {assisted && !terminal && (
            <p className="mt-2 text-xs text-slate-500">
              Surrogate rounds are shown as generations until the final round/polish split is available.
            </p>
          )}
          {job.error_message && (
            <p className="mt-3 text-sm text-red-300">{job.error_message}</p>
          )}
          {error && <p className="mt-3 text-sm text-red-300">{error}</p>}
        </section>

        {result && <VerdictCard result={result} />}
        {result && (result.warnings?.length ?? 0) > 0 && (
          <WarningsPanel warnings={result.warnings!} />
        )}
        {job.history.length > 0 && (
          <ConvergenceChart
            history={job.history}
            metric={objective}
            surrogateRounds={search?.rounds.length ?? 0}
            restLabel={search?.strategy === "physics_fallback" ? "physics DE (fallback)" : "physics polish"}
          />
        )}
        {result && (
          <CandidateTable result={result} request={job.request} />
        )}
        {result?.best.per_city_metrics &&
          Object.keys(result.best.per_city_metrics).length > 1 && (
            <PerCityMetricsTable
              perCity={result.best.per_city_metrics}
              request={job.request}
            />
          )}
        {(result?.variant_breakdown ?? result?.best.per_variant_metrics) &&
          Object.keys(
            (result?.variant_breakdown ?? result?.best.per_variant_metrics)!,
          ).length > 1 && (
            <PerVariantMetricsTable
              perVariant={
                (result?.variant_breakdown ?? result?.best.per_variant_metrics)!
              }
              request={job.request}
            />
          )}
        {result && (result.sensitivities?.length ?? 0) > 0 && (
          <SensitivityTable result={result} request={job.request} />
        )}
        {result?.requirement_map && (
          <RequirementMapChart
            map={result.requirement_map}
            metric={mapMetricFor(job.request).metric}
          />
        )}
        {result?.initialization && (
          <InitializationPanel report={result.initialization} />
        )}
        {result?.search && (
          <SurrogateSearchPanel report={result.search} />
        )}
        {result && <RunRecord result={result} />}
      </div>
    </main>
  );
}

function VerdictCard({ result }: { result: OptimizationResult }) {
  const tone =
    result.verdict === "infeasible"
      ? "border-red-800 bg-red-950/40 text-red-200"
      : "border-emerald-800 bg-emerald-950/40 text-emerald-200";
  const map = result.requirement_map;

  return (
    <section className={`rounded-2xl border p-6 ${tone}`}>
      <p className="text-sm uppercase tracking-wide opacity-70">Verdict</p>
      <p className="mt-1 text-3xl font-bold">
        {result.verdict.toUpperCase()}
      </p>
      <p className="mt-3 max-w-4xl">{result.message}</p>
      {map && <RequirementReadings map={map} />}
    </section>
  );
}

function RequirementReadings({ map }: { map: RequirementMapResult }) {
  const step = (values: number[]) =>
    values.length > 1 ? Math.abs(values[1] - values[0]) : 0;
  const rows = [
    {
      variable: map.x_variable,
      value: map.required_x_at_best_y ?? map.minimum_x_at_max_y,
      direction: map.x_demand_direction ?? "increasing",
      trend: map.objective_trend_x,
      step: step(map.x_values),
    },
    {
      variable: map.y_variable,
      value: map.required_y_at_best_x ?? map.minimum_y_at_max_x,
      direction: map.y_demand_direction ?? "increasing",
      trend: map.objective_trend_y,
      step: step(map.y_values),
    },
  ];

  return (
    <div className="mt-5 grid gap-4 sm:grid-cols-2">
      {rows.map((row) => (
        <div
          key={row.variable}
          className="rounded-xl border border-slate-700 bg-slate-950/60 p-4"
        >
          <p className="text-sm text-slate-400">
            Requirement on {VARIABLE_LABELS[row.variable]}
          </p>
          <p className="mt-1 text-2xl font-semibold text-white">
            {row.value === null || row.value === undefined
              ? "not reachable"
              : `${row.direction === "increasing" ? "≥" : "≤"} ${row.value.toFixed(3)}`}
          </p>
          <p className="mt-1 text-xs text-slate-500">
            Least demanding feasible value anywhere on the map (±{" "}
            {row.step.toFixed(3)} grid step).
            {row.trend &&
              ` Metric ${TREND_LABELS[row.trend]} along this axis.`}
          </p>
        </div>
      ))}
    </div>
  );
}

function WarningsPanel({ warnings }: { warnings: string[] }) {
  return (
    <section className="rounded-2xl border border-amber-800 bg-amber-950/30 p-6">
      <h2 className="text-lg font-semibold text-amber-200">
        Interpretation warnings
      </h2>
      <ul className="mt-3 list-inside list-disc space-y-2 text-sm text-amber-100">
        {warnings.map((warning) => (
          <li key={warning}>{warning}</li>
        ))}
      </ul>
    </section>
  );
}

function CandidateTable({
  result,
  request,
}: {
  result: OptimizationResult;
  request: OptimizationCreate;
}) {
  const columns: [string, CandidateEvaluation | null | undefined][] = [
    ["Baseline", result.baseline],
    ["Best found", result.best],
    ["Best corner", result.best_corner],
    ["Most demanding", result.optical_upper_bound],
  ];
  const parameterNames = Object.keys(
    result.best.parameters,
  ) as DecisionVariableName[];
  const metricNames = Object.keys(METRIC_LABELS) as MetricName[];
  const highlighted = new Set<string>([
    request.objective.metric,
    ...request.constraints.map((c) => c.metric),
  ]);
  const constraintLabels = Object.keys(result.best.constraint_excess ?? {});

  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">Candidates</h2>
      <table className="mt-4 w-full min-w-[56rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Quantity</th>
            {columns.map(([label]) => (
              <th key={label} className="px-3 py-2">
                {label}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {parameterNames.map((name) => (
            <tr key={name} className="border-b border-slate-800">
              <td className="px-3 py-2 text-slate-300">
                {VARIABLE_LABELS[name]}
              </td>
              {columns.map(([label, c]) => (
                <td key={label} className="px-3 py-2 font-mono">
                  {formatNumber(c?.parameters[name], 3)}
                </td>
              ))}
            </tr>
          ))}
          <tr className="border-b border-slate-800">
            <td className="px-3 py-2 text-slate-300">Material demand</td>
            {columns.map(([label, c]) => (
              <td key={label} className="px-3 py-2">
                {formatNumber(c?.material_demand, 3)}
              </td>
            ))}
          </tr>
          {metricNames.map((name) => (
            <tr
              key={name}
              className={`border-b border-slate-800 ${
                highlighted.has(name) ? "bg-cyan-950/30" : ""
              }`}
            >
              <td className="px-3 py-2 text-slate-300">
                {METRIC_LABELS[name]}
              </td>
              {columns.map(([label, c]) => (
                <td key={label} className="px-3 py-2">
                  {formatNumber(c?.metrics?.[name], 3)}
                </td>
              ))}
            </tr>
          ))}
          {constraintLabels.map((label) => (
            <tr key={label} className="border-b border-slate-800">
              <td className="px-3 py-2 font-mono text-xs text-slate-300">
                excess: {label}
              </td>
              {columns.map(([column, c]) => {
                const value = c?.constraint_excess?.[label];
                return (
                  <td
                    key={column}
                    className={`px-3 py-2 ${
                      value !== undefined && value > 0
                        ? "text-red-300"
                        : "text-emerald-300"
                    }`}
                  >
                    {formatSignedNumber(value, 4)}
                  </td>
                );
              })}
            </tr>
          ))}
          <tr>
            <td className="px-3 py-2 text-slate-300">
              Constraints satisfied
            </td>
            {columns.map(([label, c]) => (
              <td
                key={label}
                className={`px-3 py-2 ${
                  c?.feasible ? "text-emerald-300" : "text-red-300"
                }`}
              >
                {c
                  ? c.metrics
                    ? c.feasible
                      ? "yes"
                      : `no (normalised ${formatNumber(
                          c.constraint_violation,
                          3,
                        )})`
                    : "impossible"
                  : "—"}
              </td>
            ))}
          </tr>
        </tbody>
      </table>
    </section>
  );
}

function PerCityMetricsTable({
  perCity,
  request,
}: {
  perCity: Record<string, EvaluationMetrics>;
  request: OptimizationCreate;
}) {
  const cityIds = Object.keys(perCity);
  const metricNames = Object.keys(METRIC_LABELS) as MetricName[];
  const highlighted = new Set<string>([
    request.objective.metric,
    ...request.constraints.map((c) => c.metric),
  ]);

  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <h2 className="text-xl font-semibold">
          Best Candidate — Per-City Climate Breakdown
        </h2>
        <span className="text-xs text-slate-400">
          Aggregation mode: {request.city_aggregation ?? "mean"} across {cityIds.length} cities
        </span>
      </div>
      <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Metric</th>
            {cityIds.map((cid) => (
              <th key={cid} className="px-3 py-2 font-mono">
                {cid}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {metricNames.map((name) => (
            <tr
              key={name}
              className={`border-b border-slate-800 ${
                highlighted.has(name) ? "bg-cyan-950/30" : ""
              }`}
            >
              <td className="px-3 py-2 text-slate-300">{METRIC_LABELS[name]}</td>
              {cityIds.map((cid) => (
                <td key={cid} className="px-3 py-2 font-mono">
                  {formatNumber(perCity[cid]?.[name], 3)}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function PerVariantMetricsTable({
  perVariant,
  request,
}: {
  perVariant: Record<string, EvaluationMetrics>;
  request: OptimizationCreate;
}) {
  const variantKeys = Object.keys(perVariant);
  const labelByKey = new Map(
    (request.assumption_variants ?? []).map((v) => [v.key, v.label]),
  );
  const metricNames = Object.keys(METRIC_LABELS) as MetricName[];
  const highlighted = new Set<string>([
    request.objective.metric,
    ...request.constraints.map((c) => c.metric),
  ]);

  return (
    <section className="overflow-x-auto rounded-2xl border border-violet-900/60 bg-slate-900 p-6">
      <div className="flex flex-wrap items-baseline justify-between gap-2">
        <h2 className="text-xl font-semibold">
          Best Candidate — Per-Assumption Variant Breakdown (Stage 33)
        </h2>
        <span className="text-xs text-violet-300">
          Assumption aggregation: {request.assumption_aggregation ?? "worst_case"} across{" "}
          {variantKeys.length} variants
        </span>
      </div>
      <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Metric</th>
            {variantKeys.map((vkey) => (
              <th key={vkey} className="px-3 py-2">
                <span className="block font-medium text-slate-200">
                  {labelByKey.get(vkey) ?? vkey}
                </span>
                <span className="font-mono text-xs text-slate-500">{vkey}</span>
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {metricNames.map((name) => (
            <tr
              key={name}
              className={`border-b border-slate-800 ${
                highlighted.has(name) ? "bg-violet-950/30" : ""
              }`}
            >
              <td className="px-3 py-2 text-slate-300">{METRIC_LABELS[name]}</td>
              {variantKeys.map((vkey) => (
                <td key={vkey} className="px-3 py-2 font-mono">
                  {formatNumber(perVariant[vkey]?.[name], 3)}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function SensitivityTable({
  result,
  request,
}: {
  result: OptimizationResult;
  request: OptimizationCreate;
}) {
  const metrics = Array.from(
    new Set<MetricName>([
      ...(request.objective.metric === "material_demand"
        ? []
        : [request.objective.metric as MetricName]),
      ...request.constraints.map((c) => c.metric),
      "mean_skin_temperature_c",
    ]),
  );

  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900 p-6">
      <h2 className="text-xl font-semibold">
        Sensitivity at the reported optimum
      </h2>
      <p className="mt-1 text-sm text-slate-400">
        Change of each metric if the variable swept its whole search range
        (central difference, linearised). Compare with the constraint excess to
        see whether a target is reachable at all.
      </p>
      <table className="mt-4 w-full min-w-[48rem] text-left text-sm">
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            <th className="px-3 py-2">Variable</th>
            {metrics.map((m) => (
              <th key={m} className="px-3 py-2">
                {METRIC_LABELS[m]}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {result.sensitivities!.map((s) => (
            <tr key={s.name} className="border-b border-slate-800">
              <td className="px-3 py-2 text-slate-300">
                {VARIABLE_LABELS[s.name]}
              </td>
              {metrics.map((m) => (
                <td key={m} className="px-3 py-2 font-mono">
                  {formatSignedNumber(s.full_range_effects[m], 4)}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function InitializationPanel({
  report,
}: {
  report: InitializationReport;
}) {
  const used = report.strategy === "surrogate";
  const predicted = report.predicted_best;

  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6 text-sm">
      <h2 className="text-lg font-semibold text-slate-200">Initialization</h2>
      <p className="mt-2 text-slate-400">
        {used
          ? `Surrogate start: ${report.surrogate_members} of ${report.population_size} initial members proposed by model ${report.model_id?.slice(0, 8)} from ${report.valid_candidates} valid candidates (${report.in_domain_samples} in-domain sample day(s)); ${report.lhs_members} Latin hypercube.`
          : "Latin hypercube. A surrogate start was requested but not used; see the interpretation warnings."}
      </p>
      {report.warnings.length > 0 && (
        <ul className="mt-3 list-inside list-disc space-y-1 text-amber-200">
          {report.warnings.map((w) => <li key={w}>{w}</li>)}
        </ul>
      )}
      {predicted && (
        <table className="mt-4 w-full max-w-2xl text-left">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-2">Surrogate&apos;s predicted best</th>
              <th className="px-3 py-2">Surrogate</th>
              <th className="px-3 py-2">Physics</th>
            </tr>
          </thead>
          <tbody>
            <tr className="border-b border-slate-800">
              <td className="px-3 py-2 font-mono text-xs" colSpan={3}>
                {Object.entries(predicted.parameters)
                  .map(([k, v]) => `${k} = ${v.toFixed(3)}`)
                  .join(", ")}
              </td>
            </tr>
            {Object.entries(predicted.predicted).map(([metric, value]) => (
              <tr key={metric} className="border-b border-slate-800">
                <td className="px-3 py-2">
                  {METRIC_LABELS[metric as MetricName] ?? metric}
                </td>
                <td className="px-3 py-2 font-mono">
                  {formatNumber(value, 4)}
                </td>
                <td className="px-3 py-2 font-mono">
                  {formatNumber(report.predicted_best_physics?.[metric], 4)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}

function RunRecord({ result }: { result: OptimizationResult }) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900 p-6 text-sm text-slate-400">
      <h2 className="text-lg font-semibold text-slate-200">Run record</h2>
      <p className="mt-2">
        {result.sample_count} sample day(s), {result.skipped_samples.length}{" "}
        skipped · {result.evaluation_count} garment evaluations ·{" "}
        {result.simulation_count} thermal simulations · {result.generations}{" "}
        generations · {result.elapsed_seconds.toFixed(1)} s
      </p>
      <p className="mt-1">
        Objective normalised as (value −{" "}
        {formatNumber(result.objective_reference, 4)}) /{" "}
        {formatNumber(result.objective_scale, 3)}.
      </p>
      <p className="mt-1 font-mono text-xs">
        model {result.model_version} · fingerprint{" "}
        {result.parameter_fingerprint.slice(0, 16)}… · {result.algorithm_message}
      </p>
    </section>
  );
}