"""Evaluate a trained surrogate on an independent dataset (temporal hold-out).

Reports all rows and in-domain rows. In production, rows outside the training
box are routed to physics, so the in-domain numbers are the acceptance basis.

Usage (from backend/):
    python scripts/evaluate_surrogate.py <model_id> <dataset_id> [--out docs/acceptance/stage-14]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from sqlalchemy import select  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk, SurrogateModel  # noqa: E402
from app.schemas.surrogate import SurrogateDatasetCreate  # noqa: E402
from app.services.surrogate.dataset_io import load_frame  # noqa: E402
from app.services.surrogate.inference import in_domain_mask  # noqa: E402
from app.services.surrogate.registry import load_bundle  # noqa: E402
from app.services.surrogate.training import add_feature_set, evaluate_estimators  # noqa: E402

MAE_FACTOR = 1.5
MINIMUM_COVERAGE = 0.70


def table(metrics, thresholds) -> list[str]:
    lines = ["| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |",
             "|---|---|---|---|---|---|---|---|"]
    for m in metrics:
        limit = thresholds.get(m.target)
        ok = limit is not None and m.mae <= MAE_FACTOR * limit and m.interval_coverage >= MINIMUM_COVERAGE
        r2 = "—" if m.r2 is None else f"{m.r2:.4f}"
        lines.append(f"| {m.target} | {m.count} | {m.mae:.4f} | {MAE_FACTOR * limit if limit else '—'} | "
                     f"{m.rmse:.4f} | {r2} | {m.interval_coverage:.3f} | {'yes' if ok else 'NO'} |")
    return lines


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("model_id")
    parser.add_argument("dataset_id")
    parser.add_argument("--out", default="docs/acceptance/stage-14")
    args = parser.parse_args()

    with SessionLocal() as session:
        model = session.get(SurrogateModel, args.model_id)
        dataset = session.get(SurrogateDataset, args.dataset_id)
        if model is None or dataset is None:
            raise SystemExit("model or dataset not found")
        if model.context_sha256 != dataset.context_sha256:
            raise SystemExit("context differs: the hold-out set must use the model's context")
        files = session.scalars(select(SurrogateDatasetChunk.file_path).where(
            SurrogateDatasetChunk.dataset_id == args.dataset_id,
            SurrogateDatasetChunk.status == "completed",
            SurrogateDatasetChunk.file_path.is_not(None))).all()
        holdout_spec = SurrogateDatasetCreate.model_validate(dataset.spec_json)
        artifact, sha, name = model.artifact_path, model.artifact_sha256, model.name

    bundle = load_bundle(artifact, sha)
    frame = add_feature_set(load_frame(files), holdout_spec, bundle.get("feature_set", "base"))
    ranges = bundle["feature_ranges"]
    mask = in_domain_mask(frame, ranges)
    thresholds = bundle["training"]["mae_thresholds"]
    estimators, columns = bundle["estimators"], bundle["feature_columns"]

    lines = [f"# Temporal hold-out – {name} on {holdout_spec.year}", "",
             f"Model `{args.model_id}` (feature set `{bundle.get('feature_set', 'base')}`), "
             f"dataset `{args.dataset_id}`, {len(frame)} rows, "
             f"{int(mask.sum())} in-domain ({mask.mean():.1%}).", "",
             f"Acceptance (P2): in-domain MAE <= {MAE_FACTOR} x threshold and coverage >= {MINIMUM_COVERAGE}.", "",
             "## All rows", "", *table(evaluate_estimators(estimators, columns, frame), thresholds)]
    if mask.any():
        lines += ["", "## In-domain rows (served by the surrogate)", "",
                  *table(evaluate_estimators(estimators, columns, frame[mask]), thresholds)]
    lines += ["", "## Out-of-domain share per feature", "", "| feature | share outside |", "|---|---|"]
    for feature, bounds in sorted(ranges.items()):
        share = float(np.mean(~in_domain_mask(frame, {feature: bounds})))
        if share > 0:
            lines.append(f"| {feature} | {share:.2%} |")

    out = Path(args.out) / f"temporal-holdout-{name.replace(' ', '_')}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()