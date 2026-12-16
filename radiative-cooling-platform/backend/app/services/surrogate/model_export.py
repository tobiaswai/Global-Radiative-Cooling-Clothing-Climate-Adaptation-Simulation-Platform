"""Raw CSV and JSON export for surrogate model validation reports (Stage 25, ADR 0025)."""

from __future__ import annotations

import csv
import io
import json
from typing import Any

from app.schemas.surrogate import SurrogateModelDetail


def export_model_validation_csv(detail: SurrogateModelDetail) -> str:
    if detail.report is None:
        raise ValueError("Surrogate model has no completed validation report to export")

    report = detail.report
    header = [
        "section",
        "model_id",
        "model_name",
        "regressor_type",
        "feature_set",
        "target_mode",
        "split",
        "use_or_scope",
        "target",
        "count_or_units",
        "mae",
        "rmse_or_bias",
        "r2_or_max_abs_error",
        "interval_coverage",
        "mean_interval_width",
        "median_spearman",
        "mean_top1_regret",
        "in_domain_share",
        "threshold",
        "passed",
    ]

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(header)

    common_prefix = [
        detail.id,
        detail.name,
        detail.regressor_type,
        report.feature_set,
        report.target_mode,
    ]

    for check in report.acceptance:
        row: list[Any] = [
            "acceptance_check",
            *common_prefix,
            check.split,
            f"{check.use} ({check.basis})",
            check.target,
            "" if check.unit_count is None else check.unit_count,
            "" if check.mae is None else check.mae,
            "",
            "",
            "" if check.interval_coverage is None else check.interval_coverage,
            "",
            "" if check.median_spearman is None else check.median_spearman,
            "" if check.mean_top1_regret is None else check.mean_top1_regret,
            "" if check.in_domain_share is None else check.in_domain_share,
            (
                check.mae_threshold
                if check.mae_threshold is not None
                else ("" if check.regret_threshold is None else check.regret_threshold)
            ),
            check.passed,
        ]
        writer.writerow(row)

    for split in report.splits:
        for metric in split.metrics:
            writer.writerow([
                "split_metrics",
                *common_prefix,
                split.split,
                "all_rows",
                metric.target,
                metric.count,
                metric.mae,
                metric.rmse,
                "" if metric.r2 is None else metric.r2,
                metric.interval_coverage,
                metric.mean_interval_width,
                "",
                "",
                "" if split.in_domain_share is None else split.in_domain_share,
                "",
                "",
            ])
        for metric in split.in_domain_metrics:
            writer.writerow([
                "split_metrics",
                *common_prefix,
                split.split,
                "in_domain_rows",
                metric.target,
                metric.count,
                metric.mae,
                metric.rmse,
                "" if metric.r2 is None else metric.r2,
                metric.interval_coverage,
                metric.mean_interval_width,
                "",
                "",
                "" if split.in_domain_share is None else split.in_domain_share,
                "",
                "",
            ])
        for rank in split.ranking:
            writer.writerow([
                "split_ranking",
                *common_prefix,
                split.split,
                "within_day_ranking",
                rank.target,
                rank.day_count,
                "",
                "",
                "",
                "",
                "",
                rank.median_spearman,
                rank.mean_top1_regret,
                "" if split.in_domain_share is None else split.in_domain_share,
                "",
                "",
            ])
        for agg in split.aggregate:
            writer.writerow([
                "split_aggregate",
                *common_prefix,
                split.split,
                f"aggregate_{agg.basis}",
                agg.target,
                agg.unit_count,
                agg.mae,
                agg.bias,
                agg.max_abs_error,
                "",
                "",
                "",
                "",
                "" if split.in_domain_share is None else split.in_domain_share,
                "",
                "",
            ])

    for cal in report.aggregate_interval_calibrations:
        writer.writerow([
            "aggregate_calibration",
            *common_prefix,
            cal.calibration_split,
            f"aggregate_{cal.basis}",
            cal.target,
            cal.unit_count,
            "",
            cal.margin,
            cal.raw_coverage,
            cal.calibrated_coverage,
            cal.calibrated_mean_width,
            "",
            "",
            "",
            cal.nominal_coverage,
            "",
        ])

    if report.context_domain_threshold is not None:
        writer.writerow([
            "domain_metadata",
            *common_prefix,
            "all",
            f"sampling={detail.sampling_strategy}",
            "context_domain",
            len(report.context_domain_columns),
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            report.context_domain_threshold,
            "",
        ])
    if report.material_domain_threshold is not None:
        writer.writerow([
            "domain_metadata",
            *common_prefix,
            "all",
            f"sampling={detail.sampling_strategy}",
            "material_domain",
            len(report.material_domain_columns),
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            "",
            report.material_domain_threshold,
            "",
        ])

    return output.getvalue()


def export_model_validation_json(detail: SurrogateModelDetail) -> str:
    return json.dumps(detail.model_dump(mode="json"), ensure_ascii=False, indent=2)
