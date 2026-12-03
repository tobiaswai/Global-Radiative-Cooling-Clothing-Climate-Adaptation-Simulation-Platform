#!/usr/bin/env python
"""Offline hold-out evaluation for a Stage 20 surrogate model."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))

import numpy as np
from sqlalchemy import select

from app.core.config import settings
from app.core.runtime import configure_runtime

configure_runtime(numba_cache_dir=settings.numba_cache_dir)

from app.db.session import SessionLocal
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel
from app.schemas.surrogate import DEFAULT_MAE_THRESHOLDS, SurrogateDatasetCreate, SurrogateTrainingCreate
from app.services.surrogate.aggregate import aggregate_metrics, error_breakdown
from app.services.surrogate.dataset_io import load_frame, load_optional_frame
from app.services.surrogate.domain import box_mask, bundle_context_domain
from app.services.surrogate.generation import ANCHOR_FRAME_COLUMNS
from app.services.surrogate.predictor import bundle_feature_set, is_anchored, predict_table, with_features
from app.services.surrogate.registry import load_bundle
from app.services.surrogate.training import (
    anchor_columns_for, attach_anchors, material_quantity_frame,
    ranking_metrics, target_metrics, training_years_of,
)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("model_id")
    parser.add_argument("dataset_id")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    with SessionLocal() as session:
        model = session.get(SurrogateModel, args.model_id)
        dataset = session.get(SurrogateDataset, args.dataset_id)
        if model is None or model.artifact_path is None:
            raise SystemExit("model not found or not trained")
        if dataset is None:
            raise SystemExit("dataset not found")
        chunks = session.scalars(select(SurrogateDatasetChunk).where(
            SurrogateDatasetChunk.dataset_id == dataset.id,
            SurrogateDatasetChunk.status == "completed",
            SurrogateDatasetChunk.file_path.is_not(None),
        )).all()
        files = [c.file_path for c in chunks]
        anchor_files = [c.anchor_file_path for c in chunks if c.anchor_file_path]
        holdout_spec = SurrogateDatasetCreate.model_validate(dataset.spec_json)

    bundle = load_bundle(model.artifact_path, model.artifact_sha256)
    spec = SurrogateDatasetCreate.model_validate(bundle["spec"])
    training = SurrogateTrainingCreate.model_validate(bundle["training"])
    targets = list(bundle["targets"])
    thresholds = {**DEFAULT_MAE_THRESHOLDS, **training.mae_thresholds}

    frame = load_frame(files)
    if is_anchored(bundle):
        anchors = load_optional_frame(anchor_files, ANCHOR_FRAME_COLUMNS)
        frame = attach_anchors(
            frame, anchors, anchor_columns_for(bundle_feature_set(bundle)),
        )
    frame = frame.dropna(subset=targets).reset_index(drop=True)
    frame = with_features(bundle, spec, frame, material_quantity_frame(holdout_spec))
    predicted = predict_table(bundle, frame)
    observed = {t: frame[t].to_numpy(dtype=float) for t in targets}
    points = {t: predicted[t][0] for t in targets}

    in_domain = box_mask(frame, bundle["feature_ranges"])
    domain = bundle_context_domain(bundle)
    if domain is not None:
        in_domain &= domain.row_mask(frame)

    lines = [
        f"# Hold-out evaluation - {model.name}",
        "",
        f"Model `{args.model_id}`; dataset `{args.dataset_id}`.",
        f"Feature set `{bundle_feature_set(bundle)}`.",
        f"Rows: {len(frame)}; in-domain: {int(in_domain.sum())} ({in_domain.mean():.1%}).",
        "",
        "## In-domain metrics",
        "",
        "| target | MAE | limit | pass |",
        "|---|---|---|---|",
    ]
    passed = True
    for target in targets:
        mask = in_domain & np.isfinite(observed[target])
        metric = target_metrics(
            target,
            observed[target][mask],
            points[target][mask],
            predicted[target][1][mask],
            predicted[target][2][mask],
        )
        limit = 1.5 * thresholds[target]
        ok = metric.mae <= limit
        passed = passed and ok
        lines.append(f"| {target} | {metric.mae:.4f} | {limit:.4f} | {'yes' if ok else 'NO'} |")

    aggregates = aggregate_metrics(frame, targets, observed, points, in_domain, training)
    breakdown = error_breakdown(frame, targets, observed, points, in_domain)
    aggregate_passed = bool(aggregates)
    lines += ["", "## Aggregate metrics", "", "| target | basis | units | MAE | bias |", "|---|---|---|---|---|"]
    for aggregate in aggregates:
        limit = 1.5 * training.aggregate_mae_factor * thresholds[aggregate.target]
        ok = aggregate.mae <= limit
        aggregate_passed = aggregate_passed and ok
        lines.append(
            f"| {aggregate.target} | {aggregate.basis} | {aggregate.unit_count} | "
            f"{aggregate.mae:.4f} | {aggregate.bias:+.4f} |",
        )

    lines += ["", f"**Per-day verdict: {'PASSED' if passed else 'FAILED'}**",
              f"**Aggregate verdict: {'PASSED' if aggregate_passed else 'FAILED'}**",
              "", "## Error by regime", "",
              "| target | feature | bin | count | share | MAE | bias |",
              "|---|---|---|---|---|---|---|"]
    for row in breakdown:
        lines.append(
            f"| {row.target} | {row.feature} | {row.bin} | {row.count} | "
            f"{row.share:.1%} | {row.mae:.4f} | {row.bias:+.4f} |",
        )

    text = "\n".join(lines) + "\n"
    out = Path(args.out) if args.out else (
        BACKEND / "docs" / "acceptance" / "stage-20" /
        f"holdout-{args.model_id}-{','.join(map(str, training_years_of(frame)))}.md"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)
    print(f"\nwritten to {out}")


if __name__ == "__main__":
    main()
