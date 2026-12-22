"""Apples-to-apples timing helpers and chunk-timing guards for surrogate models (Stage 38, ADR 0038).

Ensures surrogate inference latency (us/row) and numerical physics latency (s/sim)
can be measured under identical single-core, in-memory, warmed-up conditions, and
prevents disk-cached Parquet chunk resumes from polluting ODE timing estimates.
"""

from __future__ import annotations

import asyncio
from collections.abc import Mapping, Sequence
import statistics
from time import perf_counter
from typing import Any

import numpy as np

from app.schemas.surrogate import SurrogateDatasetCreate
from app.services.optimization.evaluator import PreparedSample, prepare_samples
from app.services.surrogate.generation import evaluate_material, window_spec
from app.services.surrogate.sampling import sample_materials

MIN_VALID_CHUNK_SECONDS = 0.25


def valid_chunk_physics_rate(
    chunks: Sequence[Any],
    *,
    min_chunk_seconds: float = MIN_VALID_CHUNK_SECONDS,
) -> float | None:
    """Compute seconds/simulation strictly across chunks that executed live ODE runs.

    Chunks resumed from pre-existing on-disk Parquet files have ``elapsed_seconds=None``
    or sub-100 ms disk-read timings and must be excluded so they do not corrupt the
    denominator with non-ODE I/O times.
    """
    total_seconds = 0.0
    total_simulations = 0
    for chunk in chunks:
        elapsed = getattr(chunk, "elapsed_seconds", None)
        sims = int(getattr(chunk, "simulation_count", 0) or 0)
        if elapsed is None or float(elapsed) < min_chunk_seconds or sims <= 0:
            continue
        total_seconds += float(elapsed)
        total_simulations += sims
    if total_simulations <= 0:
        return None
    return round(total_seconds / total_simulations, 6)


def _predict_all_estimators(est_list: Sequence[Any], timing: np.ndarray) -> None:
    from app.services.surrogate.training import preproject_anchor_features

    cached_proj = None
    cached_preprojected = None
    for estimator in est_list:
        proj = getattr(estimator, "anchor_projector", None)
        if proj is not None:
            if cached_proj != proj:
                cached_proj = proj
                cached_preprojected = preproject_anchor_features(proj, timing)
            estimator.predict(timing, _preprojected=cached_preprojected)
        else:
            estimator.predict(timing)


def measure_surrogate_microseconds_per_row(
    estimators: Mapping[str, Any],
    features: np.ndarray,
    *,
    max_rows: int = 10_000,
    warmup: int = 1,
    repeats: int = 3,
) -> float:
    """Measure warmed-up single-thread per-row latency (us) across all target estimators."""
    timing = np.ascontiguousarray(features[:max_rows], dtype=float)
    n_rows = max(1, len(timing))
    est_list = list(estimators.values())
    if not est_list:
        return 0.0
    for _ in range(max(0, warmup)):
        _predict_all_estimators(est_list, timing)
    samples_us: list[float] = []
    for _ in range(max(1, repeats)):
        t0 = perf_counter()
        _predict_all_estimators(est_list, timing)
        samples_us.append((perf_counter() - t0) / n_rows * 1e6)
    return round(float(statistics.median(samples_us)), 3)


def measure_single_core_physics_seconds(
    spec: SurrogateDatasetCreate,
    samples: Sequence[PreparedSample],
    *,
    n_materials: int = 24,
    warmup: int = 2,
) -> float:
    """Measure warmed-up single-core in-memory 2-node ODE evaluation time (s/sim)."""
    if not samples:
        raise ValueError("measure_single_core_physics_seconds requires at least one PreparedSample")
    pool_count = max(8, n_materials + warmup)
    sampled, _ = sample_materials(spec.model_copy(update={"material_count": pool_count}))
    if not sampled:
        raise ValueError("no valid materials sampled for physics timing calibration")

    for idx in range(max(0, warmup)):
        mat = sampled[idx % len(sampled)].material
        sample = samples[idx % len(samples)]
        evaluate_material(sample, mat, spec)

    runs = max(1, n_materials)
    t0 = perf_counter()
    for idx in range(runs):
        mat = sampled[(idx + warmup) % len(sampled)].material
        sample = samples[idx % len(samples)]
        evaluate_material(sample, mat, spec)
    elapsed = perf_counter() - t0
    return round(elapsed / runs, 6)


def calibrate_single_core_physics_seconds(
    spec: SurrogateDatasetCreate,
    *,
    sample_city_id: str | None = None,
    n_materials: int = 16,
    warmup: int = 2,
) -> float | None:
    """Prepare one cached sample window from ``spec`` and measure single-core ODE s/sim."""
    city_ids = [sample_city_id] if sample_city_id else list(spec.city_ids)
    years = list(spec.effective_years)
    months = list(spec.months)
    if not city_ids or not years or not months:
        return None
    for cid in city_ids[:4]:
        try:
            wspec = window_spec(spec, cid, months[0], year=years[-1])
            prep = asyncio.run(prepare_samples(wspec, require_samples=False))
            if prep.samples:
                return measure_single_core_physics_seconds(
                    spec,
                    prep.samples[: min(3, len(prep.samples))],
                    n_materials=n_materials,
                    warmup=warmup,
                )
        except Exception:  # noqa: BLE001
            continue
    return None
