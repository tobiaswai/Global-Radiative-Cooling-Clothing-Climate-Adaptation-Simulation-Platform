"""Markdown rendering of a validation report (Stage 16: uses, domain, ranking)."""

from __future__ import annotations

from app.schemas.surrogate import RankingMetrics, SurrogateTrainingCreate, TargetMetrics, ValidationReport

GROUP_SPLITS = ("leave_one_city", "leave_one_season", "leave_one_year")


def _f(value: float | None, spec: str = ".4f") -> str:
    return "—" if value is None else format(value, spec)


def _metrics_table(metrics: list[TargetMetrics]) -> list[str]:
    lines = ["| target | n | MAE | RMSE | R² | coverage | mean width |", "|---|---|---|---|---|---|---|"]
    for m in metrics:
        lines.append(f"| {m.target} | {m.count} | {m.mae:.4f} | {m.rmse:.4f} | {_f(m.r2)} | "
                     f"{m.interval_coverage:.3f} | {m.mean_interval_width:.4f} |")
    return lines


def _ranking_table(rows: list[RankingMetrics]) -> list[str]:
    lines = ["| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |", "|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r.target} | {r.day_count} | {r.median_spearman:.3f} | "
                     f"{r.mean_top1_regret:.4f} | {r.p90_top1_regret:.4f} |")
    return lines


def render_validation_report(*, name: str, model_id: str, dataset_id: str | None,
                             report: ValidationReport, training: SurrogateTrainingCreate,
                             sampling_strategy: str | None = None) -> str:
    uses = ", ".join(report.accepted_uses) or "none"
    years = ", ".join(str(y) for y in report.training_years) or "—"
    temporal = ("leave-one-year evaluated (part of acceptance)" if report.temporal_validation
                else "not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)")
    regressor_note = f"`{report.regressor_type}`"
    if training.regressor_type == "mlp_ensemble":
        layers = "x".join(str(w) for w in training.mlp_hidden_layers)
        regressor_note = (
            f"`mlp_ensemble` ({training.mlp_ensemble_size} x MLP [{layers}], "
            "Gaussian spread + split-conformal calibration)"
        )
    mat_domain_note = (
        f"; material simplex radius {_f(report.material_domain_threshold, '.3f')} "
        f"({len(report.material_domain_columns)} variables)"
        if report.material_domain_threshold is not None
        else ""
    )
    sampling_line = (
        [f"- Dataset sampling strategy: `{sampling_strategy}`"]
        if sampling_strategy
        else []
    )
    lines = [
        f"# Surrogate validation report – {name}", "",
        f"- Model: `{model_id}`  Dataset: `{dataset_id}`",
        f"- Regressor family: {regressor_note}",
        *sampling_line,
        f"- Rows: {report.row_count}; training cities: {', '.join(report.training_cities)}",
        f"- Weather years: {years}; temporal validation: {temporal}",
        f"- Interval: quantiles {training.lower_quantile:g}–{training.upper_quantile:g} "
        f"(nominal coverage {report.nominal_interval_coverage:.0%})",
        f"- Acceptance basis: `{report.acceptance_basis}`; minimum in-domain share "
        f"{training.minimum_in_domain_share:g}; context radius {_f(report.context_domain_threshold, '.3f')} "
        f"(q = {training.domain_quantile:g}, {len(report.context_domain_columns)} features){mat_domain_note}",
        f"- Aggregate rule: T_air >= {training.aggregate_minimum_air_temperature_c} C; "
        f"GHI >= {training.aggregate_minimum_solar_radiation_w_m2} W/m² "
        f"(mode `{training.aggregate_exposure_match_mode}`); factor "
        f"{training.aggregate_mae_factor:g} x MAE threshold",
        f"- Feature set: `{report.feature_set}`; target mode: `{report.target_mode}`",
        f"- Accepted for: **{uses}** (prediction = trusted per-day values; aggregate = trusted Atlas "
        "city-year means; ranking = screening and warm start, always followed by physics)",
        f"- Verdict (prediction): **{'ACCEPTED' if report.passed else 'REJECTED'}**", "",
        "## Acceptance checks", "",
        "| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | "
        "top-1 regret | regret limit | passed |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for c in report.acceptance:
        lines.append(
            f"| {c.use} | {c.split} | {c.target} | {c.basis} | {_f(c.in_domain_share, '.2f')} | {_f(c.mae)} | "
            f"{_f(c.mae_threshold, 'g')} | {_f(c.interval_coverage, '.3f')} | {_f(c.median_spearman, '.3f')} | "
            f"{_f(c.mean_top1_regret)} | {_f(c.regret_threshold, 'g')} | {'yes' if c.passed else 'NO'} |"
        )
    if not report.acceptance:
        lines.append("| — | — | no acceptance split could be evaluated | | | | | | | | | NO |")

    if report.aggregate_interval_calibrations:
        lines += [
            "",
            "## Aggregate interval calibration",
            "",
            "| target | basis | split | units | nominal | raw coverage | calibrated coverage | "
            "raw width | calibrated width | CQR margin |",
            "|---|---|---|---|---|---|---|---|---|---|",
        ]
        for cal in report.aggregate_interval_calibrations:
            lines.append(
                f"| {cal.target} | {cal.basis} | {cal.calibration_split} | {cal.unit_count} | "
                f"{cal.nominal_coverage:.3f} | {cal.raw_coverage:.3f} | {cal.calibrated_coverage:.3f} | "
                f"{cal.raw_mean_width:.4f} | {cal.calibrated_mean_width:.4f} | {cal.margin:+.4f} |"
            )

    for split in report.splits:
        fold_label = (
            f"{split.fold_count} grouped city folds"
            if split.split == "leave_one_city" and training.city_holdout_folds is not None
            else f"{split.fold_count} folds"
        )
        lines += ["", f"## {split.split} ({fold_label})", "", "All rows:", "",
                  *_metrics_table(split.metrics)]
        if split.in_domain_metrics:
            lines += ["", f"In-domain rows ({split.in_domain_share:.1%} of all):", "",
                      *_metrics_table(split.in_domain_metrics)]
        if split.ranking:
            lines += ["", "Within-day ranking:", "", *_ranking_table(split.ranking)]
        if split.aggregate:
            lines += [
                "", "City x year x material aggregates (out-of-fold):", "",
                "| target | basis | units | MAE | bias | max abs error |",
                "|---|---|---|---|---|---|",
            ]
            for aggregate in split.aggregate:
                lines.append(
                    f"| {aggregate.target} | {aggregate.basis} | {aggregate.unit_count} | "
                    f"{aggregate.mae:.4f} | {aggregate.bias:+.4f} | {aggregate.max_abs_error:.4f} |"
                )
        if split.error_breakdown:
            lines += [
                "", "Error by regime (acceptance-basis rows):", "",
                "| target | feature | bin | count | share | MAE | bias | p90 abs |",
                "|---|---|---|---|---|---|---|---|",
            ]
            for row in split.error_breakdown:
                lines.append(
                    f"| {row.target} | {row.feature} | {row.bin} | {row.count} | "
                    f"{row.share:.1%} | {row.mae:.4f} | {row.bias:+.4f} | "
                    f"{row.p90_abs_error:.4f} |"
                )
        if split.split in GROUP_SPLITS:
            targets = [m.target for m in split.metrics]
            lines += ["", "| held-out group | in-domain share | " + " | ".join(targets) + " |",
                      "|---|---|" + "---|" * len(targets)]
            for group, values in sorted(split.group_mae.items()):
                share = _f(split.group_in_domain_share.get(group), ".2f")
                lines.append(f"| {group} | {share} | " + " | ".join(f"{values[t]:.4f}" for t in targets) + " |")

    lines += ["", "## Cost", "",
              f"- Surrogate: {report.prediction_microseconds_per_row:.1f} µs per material (all targets)"]
    if report.physics_seconds_per_simulation:
        speedup = report.physics_seconds_per_simulation * 1e6 / max(report.prediction_microseconds_per_row, 1e-9)
        lines += [f"- Physics: {report.physics_seconds_per_simulation:.4f} s per simulation",
                  f"- Speed-up: ~{speedup:,.0f}x"]
    lines += [f"- Training time: {report.training_seconds:.1f} s; scikit-learn {report.sklearn_version}"]
    return "\n".join(lines) + "\n"