"""Quick read-only benchmark to pick optimal dataset/training parameters for Gap 1 (Stage 20 aggregate) and Gap 2 (Stage 21 Y5 selective)."""

from __future__ import annotations

import time
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sqlalchemy import select

from common import D1, ROOT
from app.db.session import SessionLocal
from app.models.surrogate import SurrogateDataset, SurrogateDatasetChunk
from app.services.surrogate.aggregate import MIN_UNIT_DAYS, aggregation_units, exposure_mask
from app.services.surrogate.dataset_io import load_frame

D4 = "11ded729-9c53-43b5-8297-f40c4f1e35ef"


def inspect_ds(label: str, ds_id: str) -> None:
    with SessionLocal() as s:
        ds = s.get(SurrogateDataset, ds_id)
        chunks = s.scalars(
            select(SurrogateDatasetChunk).where(
                SurrogateDatasetChunk.dataset_id == ds_id,
                SurrogateDatasetChunk.status == "completed",
            )
        ).all()
        files = [c.file_path for c in chunks if c.file_path]
        state_ready = sum(1 for c in chunks if (c.anchor_format or 0) >= 2)
    t0 = time.perf_counter()
    df = load_frame(files)
    load_s = time.perf_counter() - t0
    n_mats = df["material_index"].nunique()
    n_days = df[["city_id", "sample_date"]].drop_duplicates().shape[0]
    print(f"=== {label} ({ds_id[:8]}) rows={len(df)} chunks={len(chunks)} state_anchors={state_ready}/{len(chunks)} "
          f"days={n_days} mats={n_mats} load={load_s:.2f}s")
    for max_rows in (80_000, 120_000, 180_000, 250_000, len(df)):
        sub = df.sample(n=min(max_rows, len(df)), random_state=0) if max_rows < len(df) else df
        elig = exposure_mask(sub, 30.0, 300.0, "all")
        units_all = pd.Series(aggregation_units(sub)).value_counts()
        units_elig = pd.Series(aggregation_units(sub[elig])).value_counts()
        print(f"  max_rows={max_rows:7d}: all_units(>={MIN_UNIT_DAYS}d)={(units_all >= MIN_UNIT_DAYS).sum():5d}, "
              f"elig_units(>={MIN_UNIT_DAYS}d)={(units_elig >= MIN_UNIT_DAYS).sum():5d}, "
              f"mean_elig_days={(units_elig[units_elig >= MIN_UNIT_DAYS].mean() if (units_elig >= MIN_UNIT_DAYS).any() else 0):.1f}")

    # Benchmark 1 HistGradientBoostingRegressor fit on 100k rows
    sample_n = min(100_000, len(df))
    X = np.random.default_rng(0).normal(size=(sample_n, 24))
    y = X[:, 0] * 0.5 + X[:, 1] * 0.2
    t1 = time.perf_counter()
    HistGradientBoostingRegressor(max_iter=300, learning_rate=0.08, max_leaf_nodes=31, min_samples_leaf=40, random_state=0).fit(X, y)
    fit_s = time.perf_counter() - t1
    print(f"  1 HGBR fit on {sample_n}x24 took {fit_s:.2f}s (~{fit_s * 3 * 4 * 21:.0f}s for 21 CV folds x 4 targets x 3 quantiles)")


if __name__ == "__main__":
    inspect_ds("D1 (2023)", D1)
    inspect_ds("D4 (2019+2021+2023)", D4)
    devtools_port = Path(r"C:\Users\lenovo\AppData\Local\Google\Chrome\User Data\DevToolsActivePort")
    print("Chrome DevToolsActivePort exists:", devtools_port.exists())
