"""Evaluate a trained surrogate on an independent dataset (temporal hold-out).

Absolute and anchored-residual models are supported. Anchored models need the
hold-out dataset's anchors (POST /surrogate/datasets/{id}/backfill-anchors).
In production, rows outside the training box are routed to physics, so the
in-domain numbers are the acceptance basis (P2 / Q3).

Usage (from backend/):
    python scripts/evaluate_surrogate.py <model_id> <dataset_id> [--out docs/acceptance/stage-16]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import select  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel  # noqa: E402
from app.schemas.surrogate import SurrogateDatasetCreate  # noqa: E402
from app.services.surrogate.dataset_io import load_frame, load_optional_frame  # noqa: E402
from app.services.surrogate.domain import bundle_context_domain, day_keys  # noqa: E402
from app.services.surrogate.generation import ANCHOR_FRAME_COLUMNS  # noqa: E402
from app.services.surrogate.inference import in_domain_mask  # noqa: E402
from app.services.surrogate.predictor import (  # noqa: E402
    bundle_feature_set,
    bundle_target_mode,
    evaluate_bundle,
    is_anchored,
    predict_table,
)
from app.services.surrogate.registry import load_bundle  # noqa: E402
from app.services.surrogate.training import add_feature_set, attach_anchors, ranking_metrics  # noqa: E402
from app.services.surrogate.temporal import report_training_years  # noqa: E402

MAE_FACTOR = 1.5
MINIMUM_COVERAGE = 0.70


def table(metrics, thresholds) -> tuple[list[str], bool]:
    lines = [
        "| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |",
        "|---|---|---|---|---|---|---|---|",
    ]
    all_pass = True
    for m in metrics:
        limit = thresholds.get(m.target)
        ok = (
            limit is not None
            and m.mae <= MAE_FACTOR * limit
            and m.interval_coverage >= MINIMUM_COVERAGE
        )
        all_pass &= ok
        r2 = "—" if m.r2 is None else f"{m.r2:.4f}"
        bound = f"{MAE_FACTOR * limit:.4f}" if limit else "—"
        lines.append(
            f"| {m.target} | {m.count} | {m.mae:.4f} | {bound} | {m.rmse:.4f} | {r2} | "
            f"{m.interval_coverage:.3f} | {'yes' if ok else 'NO'} |"
        )
    return lines, all_pass


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("model_id")
    parser.add_argument("dataset_id")
    parser.add_argument("--out", default="docs/acceptance/stage-19")
    args = parser.parse_args()

    with SessionLocal() as session:
        model = session.get(SurrogateModel, args.model_id)
        dataset = session.get(SurrogateDataset, args.dataset_id)
        if model is None or dataset is None:
            raise SystemExit("model or dataset not found")
        if model.context_sha256 != dataset.context_sha256:
            raise SystemExit(
                "context differs: the hold-out set must use the model's context"
            )
        chunks = session.scalars(
            select(SurrogateDatasetChunk).where(
                SurrogateDatasetChunk.dataset_id == args.dataset_id,
                SurrogateDatasetChunk.status == "completed",
                SurrogateDatasetChunk.file_path.is_not(None),
            )
        ).all()
        files = [c.file_path for c in chunks]
        anchor_files = [c.anchor_file_path for c in chunks if c.anchor_file_path]
        holdout_spec = SurrogateDatasetCreate.model_validate(dataset.spec_json)
        artifact, sha, name = model.artifact_path, model.artifact_sha256, model.name
        training_years = report_training_years(model.report_json, model.spec_json)

    bundle = load_bundle(artifact, sha)
    frame = load_frame(files)
    if is_anchored(bundle):
        if len(anchor_files) < len(files):
            raise SystemExit(
                f"{len(files) - len(anchor_files)} hold-out chunk(s) lack anchors; "
                f"POST /api/v1/surrogate/datasets/{args.dataset_id}/backfill-anchors first"
            )
        frame = attach_anchors(
            frame, load_optional_frame(anchor_files, ANCHOR_FRAME_COLUMNS)
        )
    frame = add_feature_set(frame, holdout_spec, bundle_feature_set(bundle))

    ranges = bundle["feature_ranges"]
    box = in_domain_mask(frame, ranges)
    domain = bundle_context_domain(bundle)
    context = (
        domain.row_mask(frame)
        if domain is not None
        else np.ones(len(frame), dtype=bool)
    )
    mask = box & context
    thresholds = bundle["training"]["mae_thresholds"]

    all_lines, _ = table(evaluate_bundle(bundle, frame), thresholds)
    holdout_years = list(holdout_spec.all_years)
    overlap = sorted(set(holdout_years) & set(training_years))
    year_text = ", ".join(map(str, holdout_years))
    lines = [
        f"# Temporal hold-out – {name} on {year_text}",
        "",
        f"Training years: {', '.join(map(str, training_years))}; hold-out years: {year_text}.",
        *(["**Not a temporal hold-out: training-year overlap detected.**"] if overlap else []),
        "",
        f"Model `{args.model_id}` (feature set `{bundle_feature_set(bundle)}`, target mode "
        f"`{bundle_target_mode(bundle)}`), dataset `{args.dataset_id}`, {len(frame)} rows, "
        f"{int(mask.sum())} in-domain ({mask.mean():.1%}).",
        "",
        f"Acceptance (P2/Q3): in-domain MAE <= {MAE_FACTOR} x threshold and coverage >= {MINIMUM_COVERAGE}.",
        "",
        "## All rows",
        "",
        *all_lines,
    ]
    verdict = False
    if mask.any():
        in_lines, verdict = table(evaluate_bundle(bundle, frame[mask]), thresholds)
        lines += [
            "",
            "## In-domain rows (served by the surrogate)",
            "",
            *in_lines,
        ]

    if mask.any():
        subset = frame[mask].reset_index(drop=True)
        keys = day_keys(subset)
        lines += [
            "",
            "## Within-day ranking (in-domain rows)",
            "",
            "| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |",
            "|---|---|---|---|---|",
        ]
        for target, (point, _, _) in predict_table(bundle, subset).items():
            r = ranking_metrics(
                target,
                keys,
                subset[target].to_numpy(dtype=float),
                point,
            )
            if r is not None:
                lines.append(
                    f"| {target} | {r.day_count} | {r.median_spearman:.3f} | "
                    f"{r.mean_top1_regret:.4f} | {r.p90_top1_regret:.4f} |"
                )

    lines += [
        "",
        f"**Verdict: {'PASSED' if verdict else 'FAILED'}**",
        "",
        "## Out-of-domain share per feature",
        "",
        "| feature | share outside |",
        "|---|---|",
    ]
    shares = {}
    for feature, bounds in sorted(ranges.items()):
        share = float(np.mean(~in_domain_mask(frame, {feature: bounds})))
        if share > 0:
            shares[feature] = share
            lines.append(f"| {feature} | {share:.2%} |")

    if domain is not None:
        shares["context_distance"] = float(np.mean(~context))
        lines.append(
            f"| context_distance (joint, radius {domain.threshold:.3f}) | "
            f"{shares['context_distance']:.2%} |"
        )

    out = Path(args.out) / f"temporal-holdout-{name.replace(' ', '_')}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    out.with_suffix(".json").write_text(
        json.dumps(
            {
                "model_id": args.model_id,
                "dataset_id": args.dataset_id,
                "passed": verdict,
                "in_domain_share": float(mask.mean()),
                "out_of_domain_share": shares,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print("\n".join(lines))


if __name__ == "__main__":
    main()