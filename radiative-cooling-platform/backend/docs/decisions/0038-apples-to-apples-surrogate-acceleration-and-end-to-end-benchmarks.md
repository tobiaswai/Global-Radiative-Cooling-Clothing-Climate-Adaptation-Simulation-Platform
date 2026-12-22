# ADR 0038: Apples-to-Apples Surrogate Timing Calibration, Bit-Identical Inference Vectorization, and End-to-End `§4.5` Acceleration Benchmarks

- **Status:** Accepted
- **Date:** 2026-12-22
- **Release:** `v0.5.0` (`MODEL_VERSION = "0.11.0"`)

## Context

A whole-project audit against `sysetm_requirement.md` (`§4.5`, `§5.5`) identified that the consolidated technical report (`docs/final-report/final-report.md`) reported only a **`4x` per-evaluation speedup** (`114.53 µs/row` vs `0.0005 s/sim`) for the canonical 44-site 10-target global surrogate `S35-M11`, insufficiently motivating surrogate modeling over direct numerical ODE integration.

Root-cause analysis uncovered three technical issues:

1. **Parquet-Cache Resume Timing Corruption (`0.000492 s/sim`)**: During Stage 35 dataset generation (`S35-D9`, `1,584` chunks), `1,563` chunks resumed from pre-existing `.parquet` files on disk. `_worker_generate_chunk` in `scripts/run_stage35_experiments.py` recorded `pd.read_parquet` disk I/O time (`0.013–0.050 s`) into `SurrogateDatasetChunk.elapsed_seconds` while setting full `simulation_count`, causing `sum(elapsed_seconds) / sum(simulation_count)` to measure Parquet row read latency (`0.000492 s`) rather than 2-node Gagge ODE integration (`~0.0866 s` single-core uncontended; `0.245–0.319 s` under multi-worker contention).
2. **Mismatched Timing Basis & Python/Pandas Wrapper Overhead**:
   - `prediction_microseconds_per_row` measured single-threaded in-memory inference without warmup, whereas `physics_seconds_per_simulation` divided multi-worker chunk wall-clock time (including weather loading and Parquet serialization) by simulation count.
   - `MlpEnsembleEstimator.raw_bounds` invoked `sklearn`'s `MLPRegressor.predict()` `60` separate times per batch across `10` targets × `3` members × `2` (`scaled_x` and `scaled_ax`), re-evaluating identical day-context `anchor_x` rows `N` times per day (`1,024x` redundant anchor forward passes in screening) and repeating `AnchorBoundaryProjector.project` + `np.unique` across all `10` targets.
   - `summarize_cities` in `app/services/surrogate/atlas.py` executed `127 × 3` Pandas DataFrame boolean filters per queried garment (`~511 ms` per garment on the `127`-cell global `10.0°` atlas).
3. **Missing End-to-End `§4.5` Workload Benchmarks**: `final-report.md` lacked a same-hardware end-to-end comparison across the three canonical `§4.5` workflows: (1) interactive millisecond 1D/2D parameter sweeps, (2) multi-city `1,024`-candidate coarse screening + Top-K ODE verification and global land-grid Climate Atlas queries, and (3) trust-region surrogate-assisted Differential Evolution inverse design.

## Decision

### 1. Chunk-Timing Guards & Same-Basis Single-Core Calibration (`app/services/surrogate/benchmark.py`)
- Added `valid_chunk_physics_rate(chunks, min_chunk_seconds=0.25)` to exclude `None` or sub-`0.25 s` disk-cache resume chunks when estimating chunk-level ODE rates in `app/worker/surrogate_tasks.py` and `scripts/run_stage35_experiments.py`, falling back to `calibrate_single_core_physics_seconds(spec)` when chunk timings are absent.
- Fixed `_worker_generate_chunk` in `scripts/run_stage35_experiments.py` to return `elapsed_seconds=None` on Parquet disk-cache hits instead of overwriting database ODE timings.
- Added `measure_single_core_physics_seconds` and `measure_surrogate_microseconds_per_row` to measure warmed-up, single-threaded, in-memory 2-node ODE integration (`evaluate_material`) and 10-target interval inference on the exact same CPU thread.

### 2. Bit-Identical MLP, Atlas & Screening Vectorization (`max_abs_diff = 0.0`)
- Replaced per-member `sklearn` validation wrappers in `MlpEnsembleEstimator.raw_bounds` (`app/services/surrogate/training.py`) with `_mlp_member_predict_unscaled` (direct NumPy BLAS `matmul` + activation + scalar `StandardScaler` inverse transform, with automatic fallback for custom estimators) and shared `preproject_anchor_features` across targets in `predict_table` (`app/services/surrogate/predictor.py`), collapsing identical single-day `anchor_x` matrices to a `1`-row forward pass and multi-day matrices to unique day-context rows.
- Pre-indexed city row slices and control arrays in `app/services/surrogate/atlas.py` (`_preindex_atlas_context`) and batched multi-material `query_atlas` evaluations into a single `predict_table` pass.
- Eliminated repeated per-day `MATERIAL_QUANTITIES` DataFrame `.merge()` calls across `training.py`, `screening.py`, `inference.py`, and `surrogate_assist.py`.
- All optimizations operate purely on runtime inference code; pickled `.joblib` model artifacts (`S35-M11`, `S35-M12`, `S35-M13`, `S33-M10`, `S31-M9`) remain **100% untouched on disk (zero retraining, zero SHA-256 changes, `0.000e+00` numerical parity)**.

### 3. Reproducible `§4.5` End-to-End Benchmark Suite & Final Report Section 6.3 (`scripts/run_stage38_experiments.py`)
- Added `scripts/run_stage38_experiments.py` executing Gates `HG0`–`HG5` (`docs/acceptance/stage-38/metrics.json` and `README.md`), reporting both **pure/marginal surrogate speedup** and **honest end-to-end hybrid wall-clock speedup (explicitly including context/anchor ODEs and Top-K physics verification)** plus **Climate Atlas amortization break-even garment count**.
- Extended `scripts/build_final_report.py` with Section `6.3` and 300-DPI `fig7_surrogate_end_to_end_speedup_benchmarks.png`, aligned Section 3 weather-source terminology (`3` public sources: ERA5, NASA POWER MERRA-2, and Open-Meteo NWP forecast), surfaced model latency/speedup on `/surrogate/models/[modelId]`, and registered `stage38_verify` in `scripts/reproduce_all.py`.

## Consequences

- `MODEL_VERSION` (`"0.11.0"`), physical constants, OpenAPI contract (`api-contract.json`), and all protected Stage 31–37 on-disk SHA-256 checksums remain 100% invariant.
- Every `§4.5` surrogate acceleration claim in `docs/final-report/final-report.md` is backed by reproducible, same-hardware, apples-to-apples empirical benchmarks.
