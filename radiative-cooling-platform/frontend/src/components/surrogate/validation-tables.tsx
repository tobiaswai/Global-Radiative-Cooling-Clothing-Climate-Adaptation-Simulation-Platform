import type { ReactNode } from "react";

import { formatNumber, formatSignedNumber } from "@/lib/format";
import { METRIC_LABELS } from "@/lib/optimization-labels";
import type { MetricName } from "@/types/optimization";
import type {
  AcceptanceCheck,
  AggregateIntervalCalibration,
  AggregateMetrics,
  RankingMetrics,
  RegimeError,
  SplitReport,
  TargetMetrics,
} from "@/types/surrogate";

export const targetLabel = (target: string) =>
  METRIC_LABELS[target as MetricName] ?? target;

const FEATURE_LABELS: Record<string, string> = {
  air_temperature_mean_c: "Window-mean air temperature (°C)",
  ghi_mean_w_m2: "Window-mean GHI (W/m²)",
  anchor_mean_skin_temperature_c: "Anchor mean skin temperature (°C)",
  anchor_state_skin_wettedness_mean: "Anchor skin wettedness (–)",
};

function Table({
  head,
  children,
  minWidth = "min-w-[40rem]",
}: {
  head: string[];
  children: ReactNode;
  minWidth?: string;
}) {
  return (
    <div className="overflow-x-auto">
      <table className={`w-full ${minWidth} text-left text-sm`}>
        <thead className="border-b border-slate-700 text-slate-400">
          <tr>
            {head.map((header) => (
              <th key={header} className="px-3 py-2">{header}</th>
            ))}
          </tr>
        </thead>
        <tbody>{children}</tbody>
      </table>
    </div>
  );
}

const ROW = "border-b border-slate-800";
const CELL = "px-3 py-2";
const MONO = "px-3 py-2 font-mono";

export function MetricsTable({ rows }: { rows: TargetMetrics[] }) {
  return (
    <Table head={["Target", "n", "MAE", "RMSE", "RMSE/MAE", "R²", "Coverage", "Mean width"]}>
      {rows.map((metric) => {
        const ratio = metric.mae > 0 ? metric.rmse / metric.mae : null;
        return (
          <tr key={metric.target} className={ROW}>
            <td className={CELL}>{targetLabel(metric.target)}</td>
            <td className={MONO}>{metric.count.toLocaleString()}</td>
            <td className={MONO}>{formatNumber(metric.mae, 4)}</td>
            <td className={MONO}>{formatNumber(metric.rmse, 4)}</td>
            <td className={`${MONO} ${ratio !== null && ratio > 1.5 ? "text-amber-300" : ""}`}>
              {formatNumber(ratio, 2)}
            </td>
            <td className={MONO}>{formatNumber(metric.r2, 3)}</td>
            <td className={MONO}>{formatNumber(metric.interval_coverage, 3)}</td>
            <td className={MONO}>{formatNumber(metric.mean_interval_width, 4)}</td>
          </tr>
        );
      })}
    </Table>
  );
}

export function RankingTable({ rows }: { rows: RankingMetrics[] }) {
  return (
    <Table head={["Target", "Days", "Median Spearman", "Mean top-1 regret", "P90 top-1 regret"]}>
      {rows.map((row) => (
        <tr key={row.target} className={ROW}>
          <td className={CELL}>{targetLabel(row.target)}</td>
          <td className={MONO}>{row.day_count}</td>
          <td className={MONO}>{formatNumber(row.median_spearman, 3)}</td>
          <td className={MONO}>{formatNumber(row.mean_top1_regret, 4)}</td>
          <td className={MONO}>{formatNumber(row.p90_top1_regret, 4)}</td>
        </tr>
      ))}
    </Table>
  );
}

export function AggregateTable({ rows }: { rows: AggregateMetrics[] }) {
  return (
    <Table head={["Target", "Days used", "Units", "MAE", "Bias", "Max |error|", "Physics spread"]}>
      {rows.map((row) => (
        <tr key={row.target} className={ROW}>
          <td className={CELL}>{targetLabel(row.target)}</td>
          <td className={CELL}>{row.basis === "eligible" ? "exposure-eligible" : "all"}</td>
          <td className={MONO}>{row.unit_count}</td>
          <td className={MONO}>{formatNumber(row.mae, 4)}</td>
          <td className={MONO}>{formatSignedNumber(row.bias, 4)}</td>
          <td className={MONO}>{formatNumber(row.max_abs_error, 4)}</td>
          <td className={MONO}>{formatNumber(row.physics_spread, 4)}</td>
        </tr>
      ))}
    </Table>
  );
}

export function AggregateCalibrationTable({
  rows,
}: {
  rows: AggregateIntervalCalibration[];
}) {
  return (
    <Table
      minWidth="min-w-[60rem]"
      head={[
        "Target",
        "Basis",
        "Split",
        "Units",
        "Nominal",
        "Raw coverage",
        "Calibrated coverage",
        "Raw width",
        "Calibrated width",
        "Signed CQR margin",
      ]}
    >
      {rows.map((row) => (
        <tr key={row.target} className={ROW}>
          <td className={CELL}>{targetLabel(row.target)}</td>
          <td className={CELL}>
            {row.basis === "eligible" ? "exposure-eligible" : "all"}
          </td>
          <td className={MONO}>{row.calibration_split}</td>
          <td className={MONO}>{row.unit_count}</td>
          <td className={MONO}>{formatNumber(row.nominal_coverage, 3)}</td>
          <td className={MONO}>{formatNumber(row.raw_coverage, 3)}</td>
          <td className={`${MONO} text-emerald-300`}>
            {formatNumber(row.calibrated_coverage, 3)}
          </td>
          <td className={MONO}>{formatNumber(row.raw_mean_width, 4)}</td>
          <td className={MONO}>{formatNumber(row.calibrated_mean_width, 4)}</td>
          <td className={MONO}>{formatSignedNumber(row.margin, 4)}</td>
        </tr>
      ))}
    </Table>
  );
}

export function AcceptanceTable({ checks }: { checks: AcceptanceCheck[] }) {
  if (checks.length === 0) {
    return <p className="text-sm text-slate-500">No acceptance check for this use.</p>;
  }
  return (
    <Table minWidth="min-w-[72rem]" head={[
      "Use", "Split", "Target", "Basis", "In-domain", "MAE", "Limit", "Units",
      "Coverage", "Spearman", "Top-1 regret", "Regret limit", "Passed",
    ]}>
      {checks.map((check) => (
        <tr key={`${check.use}-${check.split}-${check.target}`} className={ROW}>
          <td className={CELL}>{check.use}</td>
          <td className={CELL}>{check.split}</td>
          <td className={CELL}>{targetLabel(check.target)}</td>
          <td className={CELL}>{check.basis}</td>
          <td className={MONO}>{formatNumber(check.in_domain_share, 2)}</td>
          <td className={MONO}>{formatNumber(check.mae, 4)}</td>
          <td className={MONO}>{formatNumber(check.mae_threshold, 4)}</td>
          <td className={MONO}>
            {check.unit_count == null ? "—" : `${check.unit_count} / >= ${check.minimum_unit_count ?? "—"}`}
          </td>
          <td className={MONO}>{formatNumber(check.interval_coverage, 3)}</td>
          <td className={MONO}>{formatNumber(check.median_spearman, 3)}</td>
          <td className={MONO}>{formatNumber(check.mean_top1_regret, 4)}</td>
          <td className={MONO}>{formatNumber(check.regret_threshold, 4)}</td>
          <td className={`${CELL} ${check.passed ? "text-emerald-300" : "text-red-300"}`}>
            {check.passed ? "yes" : "NO"}
          </td>
        </tr>
      ))}
    </Table>
  );
}

export function PerDayVsAggregate({ splits, target }: { splits: SplitReport[]; target: string }) {
  const rows = splits.flatMap((split) => {
    const aggregate = split.aggregate?.find((item) => item.target === target);
    if (!aggregate) return [];
    const perDayRows = split.in_domain_metrics?.length
      ? split.in_domain_metrics
      : split.metrics;
    const perDay = perDayRows.find((item) => item.target === target);
    return [{ split: split.split, perDay: perDay?.mae ?? null, aggregate }];
  });
  if (rows.length === 0) {
    return <p className="text-sm text-slate-500">No aggregate metrics in this report (trained before Stage 20).</p>;
  }
  return (
    <Table head={["Split", "Per-day MAE", "Aggregate MAE", "Aggregate / per-day", "|Bias| / aggregate MAE", "Units"]}>
      {rows.map((row) => {
        const ratio = row.perDay ? row.aggregate.mae / row.perDay : null;
        const systematic = row.aggregate.mae > 0
          ? Math.abs(row.aggregate.bias) / row.aggregate.mae
          : null;
        return (
          <tr key={row.split} className={ROW}>
            <td className={CELL}>{row.split}</td>
            <td className={MONO}>{formatNumber(row.perDay, 4)}</td>
            <td className={MONO}>{formatNumber(row.aggregate.mae, 4)}</td>
            <td className={MONO}>{formatNumber(ratio, 2)}</td>
            <td className={`${MONO} ${systematic !== null && systematic > 0.7 ? "text-amber-300" : ""}`}>
              {formatNumber(systematic, 2)}
            </td>
            <td className={MONO}>{row.aggregate.unit_count}</td>
          </tr>
        );
      })}
    </Table>
  );
}

export function RegimeBreakdown({ rows, target }: { rows: RegimeError[]; target: string }) {
  const selected = rows.filter((row) => row.target === target);
  if (selected.length === 0) {
    return <p className="text-sm text-slate-500">No regime breakdown for this split (trained before Stage 20).</p>;
  }
  const contribution = (row: RegimeError) => row.mae * row.count;
  const largest = Math.max(...selected.map(contribution));
  const hotspots = new Set(
    [...selected]
      .sort((a, b) => contribution(b) - contribution(a))
      .slice(0, 3)
      .map((row) => `${row.feature}|${row.bin}`),
  );
  const features = [...new Set(selected.map((row) => row.feature))];
  return (
    <div className="space-y-5">
      {features.map((feature) => (
        <div key={feature}>
          <h4 className="mb-2 text-sm font-semibold text-slate-300">
            {FEATURE_LABELS[feature] ?? feature}
          </h4>
          <Table head={["Bin", "n", "Share", "MAE", "Bias", "P90 |error|", "Error contribution"]}>
            {selected.filter((row) => row.feature === feature).map((row) => (
              <tr
                key={`${row.feature}|${row.bin}`}
                className={`${ROW} ${hotspots.has(`${row.feature}|${row.bin}`) ? "bg-amber-950/30" : ""}`}
              >
                <td className={MONO}>{row.bin}</td>
                <td className={MONO}>{row.count.toLocaleString()}</td>
                <td className={MONO}>{(row.share * 100).toFixed(1)} %</td>
                <td className={MONO}>{formatNumber(row.mae, 4)}</td>
                <td className={MONO}>{formatSignedNumber(row.bias, 4)}</td>
                <td className={MONO}>{formatNumber(row.p90_abs_error, 4)}</td>
                <td className={CELL}>
                  <div className="h-2 w-32 rounded bg-slate-800">
                    <div
                      className="h-2 rounded bg-amber-400"
                      style={{ width: `${largest > 0 ? (100 * contribution(row)) / largest : 0}%` }}
                    />
                  </div>
                </td>
              </tr>
            ))}
          </Table>
        </div>
      ))}
    </div>
  );
}
