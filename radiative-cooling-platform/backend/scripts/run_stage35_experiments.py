"""Stage 35 reproducible acceptance runner & live global asset rollout (ADR 0035).

Executes seven empirical acceptance gates (EG0-EG6):
- EG0: PostgreSQL SHA-256 & trajectory invariance across all completed surrogate datasets, models,
       atlases, checkpoints, default schema hashes, and pre-Stage-35 artifacts (S31-M9/A4, S33-M10/A5, S34-A6).
- EG1: 44-site (20 built-in cities + 24 climate-stratified global 10-deg grid medoids) x 3-year x 64-garment
       dataset (`S35-D9-44site-3yr-global`) and 10-target calibrated MLP ensemble (`S35-M11-44site-global-10target`)
       accepted for `prediction`, `ranking`, and `aggregate` across grouped 11-fold LOCO, LOSO, and LOYO.
- EG2: Global 10-deg land-grid Surrogate Climate Atlas (`S35-A7-global-10deg-M11`, 127 land cells) vs
       baseline `S35-A7b-global-10deg-M10` coverage (`>= 0.75` and `>= M10 + 0.10`), exposing Stage-32
       heat-load reduction, net two-sided SET* comfort benefit, and cool-season overcooling layers.
- EG3: Stratified 20-cell hold-out global grid physics verification (skin cooling MAE <= 0.075 C,
       adaptation rate MAE <= 10.0 pp, heat-load reduction MAE <= 3.0 W/m2, plus net comfort & overcooling).
- EG4: Specialized context models (`S35-M12-commute-0800` & `S35-M13-canyon-hw1`), canonical default
       resolver preference (`resolve_model`), `POST /api/v1/surrogate/models/compatible`, and physics-only
       `scenario_override` exact ODE parity (`<= 1e-9`).
- EG5: Multi-variant surrogate population warm-start (`build_variant_warm_start`) on Guangzhou August 2023
       (`open` -> M11, `canyon-hw1` -> M13).
- EG6: OpenAPI contract snapshot parity (`api-contract.json` vs live FastAPI schema).
"""

from __future__ import annotations

import asyncio
from concurrent.futures import ProcessPoolExecutor, as_completed
import csv
from datetime import date, datetime, time as dt_time, timedelta
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import time
from time import perf_counter

from fastapi.testclient import TestClient
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sqlalchemy import select

BACKEND_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = BACKEND_DIR.parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.cities import CITIES, CityConfig, get_city  # noqa: E402
from app.core.time import utc_now  # noqa: E402
from app.db.session import SessionLocal, engine  # noqa: E402
from app.main import app  # noqa: E402
from app.models.global_batch import (  # noqa: E402
    GlobalBatchJob,
    GlobalCityCheckpoint,
    GlobalCityResult,
)
from app.models.surrogate import (  # noqa: E402
    SurrogateAtlas,
    SurrogateDataset,
    SurrogateDatasetChunk,
    SurrogateModel,
)
from app.schemas.activity import SCHEDULE_TEMPLATES  # noqa: E402
from app.schemas.assumption_variant import AssumptionVariant  # noqa: E402
from app.schemas.atlas import AtlasCreate, AtlasGridSpec, AtlasMaterial  # noqa: E402
from app.schemas.environment import EnvironmentAssumptions  # noqa: E402
from app.schemas.global_batch import GlobalBatchCreate  # noqa: E402
from app.schemas.optimization import (  # noqa: E402
    DecisionVariable,
    OptimizationCreate,
    OptimizationObjective,
)
from app.schemas.simulation import (  # noqa: E402
    EnvironmentInput,
    MaterialInput,
    PersonInput,
)
from app.schemas.surrogate import (  # noqa: E402
    CURRENT_BUNDLE_FORMAT,
    SurrogateDatasetCreate,
    SurrogatePredictRequest,
    SurrogateScenarioOverride,
    SurrogateTrainingCreate,
    ValidationReport,
)
from app.services.checkpoints import request_sha256  # noqa: E402
from app.services.climate_adaptation import get_next_month_start, is_exposure_eligible  # noqa: E402
from app.services.environment_model import padding_hours_for, weather_request_options  # noqa: E402
from app.services.heat_stress import excess_degree_hours  # noqa: E402
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS  # noqa: E402
from app.services.optimization.evaluator import (  # noqa: E402
    MaterialEvaluator,
    PreparedSample,
    prepare_samples,
)
from app.services.optimization.warm_start import build_variant_warm_start  # noqa: E402
from app.services.reproducibility import canonical_json  # noqa: E402
from app.services.surrogate.anchors import ANCHOR_FORMAT_STATE  # noqa: E402
from app.services.surrogate.atlas import (  # noqa: E402
    _control_two_sided_fields,
    atlas_query_csv,
    atlas_window,
    build_atlas_context,
    load_atlas_context,
    query_atlas,
    resolve_atlas_material,
    summarize_cities,
    window_exposure,
)
from app.services.surrogate.context import context_sha256, current_fingerprint  # noqa: E402
from app.services.surrogate.dataset_io import (  # noqa: E402
    anchor_path,
    atlas_path,
    chunk_path,
    dataset_directory,
    file_sha256,
    load_frame,
    load_optional_frame,
    model_artifact_path,
    write_frame,
    write_json,
)
from app.services.surrogate.generation import (  # noqa: E402
    ANCHOR_FRAME_COLUMNS,
    evaluate_material,
    generate_chunk,
    materials_frame,
)
from app.services.surrogate.grid import resolve_grid_cities  # noqa: E402
from app.services.surrogate.inference import (  # noqa: E402
    apply_scenario_override,
    clear_context_cache,
    predict_from_weather,
    resolve_model,
)
from app.services.surrogate.registry import load_bundle, save_bundle  # noqa: E402
from app.services.surrogate.report import render_validation_report  # noqa: E402
from app.services.surrogate.sampling import sample_materials  # noqa: E402
from app.services.surrogate.benchmark import (  # noqa: E402
    calibrate_single_core_physics_seconds,
    valid_chunk_physics_rate,
)
from app.services.surrogate.training import build_bundle, train_and_validate  # noqa: E402
from app.services.two_node import (  # noqa: E402
    MODEL_VERSION,
    simulate_material,
    simulate_material_with_interpolator,
)
from app.services.weather import get_historical_weather, get_historical_weather_range  # noqa: E402
from app.services.weather_interpolation import WeatherInterpolator  # noqa: E402

OUT_DIR = BACKEND_DIR / "docs" / "acceptance" / "stage-35"
S33_MODEL_ID = "cd19009a-26d3-46b4-9dae-37c146d72a9d"

D9_NAME = "S35-D9-44site-3yr-global"
M11_NAME = "S35-M11-44site-global-10target"
M11B_NAME = "S35-M11b-44site-global-stage32"
A7_NAME = "S35-A7-global-10deg-M11"
A7B_NAME = "S35-A7b-global-10deg-M10"

D10_NAME = "S35-D10-commute-0800"
M12_NAME = "S35-M12-commute-0800"
M12B_NAME = "S35-M12b-commute-0800"

D11_NAME = "S35-D11-canyon-hw1"
M13_NAME = "S35-M13-canyon-hw1"
M13B_NAME = "S35-M13b-canyon-hw1"

MANDATORY_8_TARGETS: list[str] = [
    "mean_skin_cooling_c",
    "mean_core_cooling_c",
    "skin_excess_degree_hours",
    "peak_core_temperature_c",
    "mean_set_cooling_c",
    "mean_heat_load_reduction_w_m2",
    "mean_comfort_benefit_degree_hours",
    "set_cold_degree_hours",
]
OPTIONAL_2_TARGETS: list[str] = [
    "mean_sweat_loss_g",
    "peak_dehydration_percent",
]
FULL_10_TARGETS: list[str] = [*MANDATORY_8_TARGETS, *OPTIONAL_2_TARGETS]


def _preset_material_by_slug(slug: str) -> MaterialInput:
    for p in LITERATURE_MATERIAL_PRESETS:
        if p.slug == slug:
            v = p.initial_version
            return MaterialInput(
                name=p.name,
                clothing_insulation_clo=v.clothing_insulation_clo,
                evaporative_resistance_m2pa_w=v.evaporative_resistance_m2pa_w,
                clothing_area_factor=v.clothing_area_factor,
                solar_reflectance=v.solar_reflectance,
                solar_transmittance=v.solar_transmittance,
                infrared_emissivity=v.infrared_emissivity,
                infrared_emissivity_window=v.infrared_emissivity_window,
                infrared_emissivity_ground_facing=v.infrared_emissivity_ground_facing,
                infrared_transmittance=v.infrared_transmittance,
                projected_solar_area_factor=v.projected_solar_area_factor,
            )
    raise KeyError(slug)


def _base_8d_variables() -> list[DecisionVariable]:
    return [
        DecisionVariable(name="solar_reflectance", lower=0.15, upper=0.98),
        DecisionVariable(name="solar_transmittance", lower=0.0, upper=0.15),
        DecisionVariable(name="infrared_emissivity_window", lower=0.10, upper=0.98),
        DecisionVariable(name="infrared_emissivity_outside_window", lower=0.10, upper=0.98),
        DecisionVariable(name="infrared_transmittance", lower=0.0, upper=0.85),
        DecisionVariable(name="infrared_emissivity_ground_facing", lower=0.10, upper=0.98),
        DecisionVariable(name="clothing_insulation_clo", lower=0.20, upper=0.90),
        DecisionVariable(name="evaporative_resistance_m2pa_w", lower=6.0, upper=35.0),
    ]


def _standard_control_material() -> MaterialInput:
    return MaterialInput(
        name="Conventional summer shirt",
        clothing_insulation_clo=0.50,
        solar_reflectance=0.35,
        solar_transmittance=0.0,
        infrared_emissivity=0.90,
        infrared_transmittance=0.0,
        projected_solar_area_factor=0.25,
    )


def _standard_base_material() -> MaterialInput:
    return MaterialInput(
        name="Full-optics RC anchor garment",
        clothing_insulation_clo=0.42,
        evaporative_resistance_m2pa_w=16.5,
        solar_reflectance=0.92,
        solar_transmittance=0.01,
        infrared_emissivity=0.945,
        infrared_emissivity_window=0.945,
        infrared_emissivity_ground_facing=0.945,
        infrared_transmittance=0.0,
        projected_solar_area_factor=0.25,
    )


def _standard_person() -> PersonInput:
    return PersonInput(
        met=2.4,
        walking_speed_m_s=1.1,
        body_mass_kg=70.0,
        body_surface_area_m2=1.8,
        initial_core_temperature_c=36.8,
        initial_skin_temperature_c=33.7,
        position="standing",
    )


def _dataset_spec(
    *,
    name: str,
    city_ids: list[str],
    person: PersonInput | None = None,
    local_start_hour: int = 12,
    env: EnvironmentAssumptions | None = None,
) -> SurrogateDatasetCreate:
    return SurrogateDatasetCreate(
        name=name,
        city_ids=city_ids,
        year=2023,
        years=[2019, 2021, 2023],
        months=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
        sample_days_per_month=1,
        local_start_hour=local_start_hour,
        duration_minutes=120,
        output_interval_minutes=5,
        skin_threshold_c=35.0,
        core_threshold_c=38.0,
        person=person or _standard_person(),
        control_material=_standard_control_material(),
        base_material=_standard_base_material(),
        environment_assumptions=env or EnvironmentAssumptions(account_for_elevation_pressure=True),
        variables=_base_8d_variables(),
        material_count=64,
        seed=2,
        sampling_strategy="sobol_simplex",
    )


def _prefetch_site_year(city: CityConfig, year: int, env: EnvironmentAssumptions):
    span_start = datetime(year, 1, 1)
    span_end = get_next_month_start(year=year, month=12) + timedelta(hours=12, minutes=120)
    pad = padding_hours_for(env)
    opts = weather_request_options(env)
    last_exc: Exception | None = None
    for attempt in range(6):
        try:
            series = asyncio.run(
                get_historical_weather_range(
                    city=city,
                    start_time_local=span_start,
                    end_time_local=span_end,
                    padding_hours=pad,
                    require_window_coverage=False,
                    **opts,
                )
            )
            if not series.source.from_cache:
                time.sleep(0.32)
            return series
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            wait_s = (18.0 if "429" in str(exc) else 2.5) * (attempt + 1)
            print(
                f"  [retry {attempt + 1}/6] weather {city.id} {year}: {exc} (sleep {wait_s:.1f}s)",
                flush=True,
            )
            time.sleep(wait_s)
    raise RuntimeError(f"Failed to prefetch {city.id} ({year}): {last_exc}")


def _climate_features_of(city: CityConfig, points: list) -> list[float]:
    temps = np.asarray([float(p.air_temperature_c) for p in points], dtype=float)
    rhs = np.asarray([float(p.relative_humidity_percent) for p in points], dtype=float)
    ghis = np.asarray([float(p.ghi_w_m2) for p in points], dtype=float)
    months = np.asarray([int(p.timestamp.month) for p in points], dtype=int)
    monthly_means = [
        float(np.mean(temps[months == m]))
        for m in range(1, 13)
        if np.any(months == m)
    ]
    return [
        float(np.mean(temps)),
        float(np.std(monthly_means, ddof=0)) if len(monthly_means) >= 2 else 0.0,
        float(np.mean(rhs)),
        float(np.mean(ghis)),
        float(city.elevation_m) / 1000.0,
        abs(float(city.latitude)) / 90.0,
    ]


def _select_stratified_grid_sites(
    grid_cities: list[CityConfig],
    env: EnvironmentAssumptions,
) -> dict:
    cache_path = OUT_DIR / "grid-training-sites.json"
    print(f"[Step A/B] Prefetching 2023 ERA5 weather across {len(grid_cities)} global 10° land cells...", flush=True)
    features_list: list[list[float]] = []
    for idx, city in enumerate(grid_cities, start=1):
        series = _prefetch_site_year(city, 2023, env)
        features_list.append(_climate_features_of(city, series.points))
        if idx % 25 == 0 or idx == len(grid_cities):
            print(f"  -> {idx}/{len(grid_cities)} global cells ready", flush=True)

    if cache_path.exists():
        saved = json.loads(cache_path.read_text(encoding="utf-8"))
        if (
            len(saved.get("medoid_grid_ids", [])) == 24
            and len(saved.get("holdout_grid_ids", [])) == 20
            and len(saved.get("all_grid_ids", [])) == len(grid_cities)
        ):
            print("[Step B/C] Reusing saved grid-training-sites.json", flush=True)
            return saved

    X = np.asarray(features_list, dtype=float)
    X_scaled = StandardScaler().fit_transform(X)
    kmeans = KMeans(n_clusters=24, n_init=10, random_state=35).fit(X_scaled)
    labels = kmeans.labels_

    medoid_indices: list[int] = []
    clusters_detail: list[dict] = []
    for k in range(24):
        members = [i for i in range(len(grid_cities)) if int(labels[i]) == k]
        center = kmeans.cluster_centers_[k]
        best_idx = min(
            members,
            key=lambda i: (round(float(np.linalg.norm(X_scaled[i] - center)), 12), grid_cities[i].id),
        )
        medoid_indices.append(best_idx)
        c = grid_cities[best_idx]
        clusters_detail.append(
            {
                "cluster": k,
                "member_count": len(members),
                "medoid_id": c.id,
                "latitude": c.latitude,
                "longitude": c.longitude,
                "elevation_m": c.elevation_m,
                "annual_mean_temp_c": round(features_list[best_idx][0], 3),
                "monthly_temp_std_c": round(features_list[best_idx][1], 3),
                "annual_mean_rh_pct": round(features_list[best_idx][2], 2),
                "annual_mean_ghi_w_m2": round(features_list[best_idx][3], 2),
            }
        )

    medoid_set = set(medoid_indices)
    medoid_ids = [grid_cities[i].id for i in sorted(medoid_indices, key=lambda i: grid_cities[i].id)]

    # Step C: round-robin 20 hold-out cells across clusters with seed 35
    rng = np.random.default_rng(35)
    pool_by_cluster: dict[int, list[str]] = {}
    for k in range(24):
        non_medoids = sorted(
            grid_cities[i].id
            for i in range(len(grid_cities))
            if int(labels[i]) == k and i not in medoid_set
        )
        if non_medoids:
            perm = rng.permutation(len(non_medoids))
            pool_by_cluster[k] = [non_medoids[int(p)] for p in perm]
        else:
            pool_by_cluster[k] = []

    holdout_ids: list[str] = []
    cursor = 0
    while len(holdout_ids) < 20:
        progressed = False
        for k in range(24):
            if cursor < len(pool_by_cluster[k]):
                holdout_ids.append(pool_by_cluster[k][cursor])
                progressed = True
                if len(holdout_ids) == 20:
                    break
        if not progressed:
            break
        cursor += 1

    payload = {
        "total_global_land_cells": len(grid_cities),
        "cluster_count": 24,
        "random_seed": 35,
        "medoid_grid_ids": medoid_ids,
        "holdout_grid_ids": holdout_ids,
        "all_grid_ids": [c.id for c in grid_cities],
        "clusters": clusters_detail,
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    cache_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return payload


def _worker_generate_chunk(
    spec_dict: dict, dataset_id: str, city_id: str, year: int, month: int
) -> dict:
    t0 = perf_counter()
    cpath = chunk_path(dataset_id, city_id, month, year=year)
    apath = anchor_path(dataset_id, city_id, month, year=year)
    if cpath.exists() and apath.exists():
        try:
            existing_f = pd.read_parquet(cpath)
            existing_a = pd.read_parquet(apath)
            if len(existing_f) > 0 and len(existing_a) > 0:
                return {
                    "city_id": city_id,
                    "year": year,
                    "month": month,
                    "row_count": len(existing_f),
                    "simulation_count": len(existing_f) + 2 * len(existing_a),
                    "file_path": str(cpath),
                    "file_sha256": file_sha256(cpath),
                    "anchor_file_path": str(apath),
                    "anchor_file_sha256": file_sha256(apath),
                    "weather_payload_sha256": None,
                    "skipped": [],
                    "elapsed_seconds": None,
                    "from_disk_cache": True,
                }
        except Exception:  # noqa: BLE001
            pass

    spec = SurrogateDatasetCreate.model_validate(spec_dict)
    output = asyncio.run(generate_chunk(spec, city_id, month, year=year))
    file_sha = write_frame(output.frame, cpath)
    anchor_sha = write_frame(output.anchors, apath)
    return {
        "city_id": city_id,
        "year": year,
        "month": month,
        "row_count": len(output.frame),
        "simulation_count": output.simulation_count,
        "file_path": str(cpath),
        "file_sha256": file_sha,
        "anchor_file_path": str(apath),
        "anchor_file_sha256": anchor_sha,
        "weather_payload_sha256": output.weather_payload_sha256,
        "skipped": output.skipped,
        "elapsed_seconds": round(perf_counter() - t0, 3),
    }


def _build_or_load_dataset(
    spec: SurrogateDatasetCreate,
    *,
    workers: int,
    min_expected_rows: int,
) -> str:
    ctx_sha = context_sha256(spec)
    fp = current_fingerprint(spec)
    with SessionLocal() as session:
        existing = session.scalar(
            select(SurrogateDataset)
            .where(
                SurrogateDataset.name == spec.name,
                SurrogateDataset.status == "completed",
                SurrogateDataset.model_version == MODEL_VERSION,
                SurrogateDataset.context_sha256 == ctx_sha,
            )
            .order_by(SurrogateDataset.completed_at.desc())
            .limit(1)
        )
        if (
            existing is not None
            and existing.manifest_path
            and Path(existing.manifest_path).exists()
            and existing.row_count >= min_expected_rows
        ):
            print(
                f"[Dataset] Reusing completed {spec.name} ({existing.id}, {existing.row_count} rows)",
                flush=True,
            )
            return existing.id

        resumable = session.scalar(
            select(SurrogateDataset)
            .where(
                SurrogateDataset.name == spec.name,
                SurrogateDataset.status == "running",
                SurrogateDataset.model_version == MODEL_VERSION,
                SurrogateDataset.context_sha256 == ctx_sha,
            )
            .order_by(SurrogateDataset.created_at.desc())
            .limit(1)
        )
        valid_mats, rejected_mats = sample_materials(spec)
        assert rejected_mats == 0 and len(valid_mats) == spec.material_count
        chunk_keys = spec.chunk_keys()

        if resumable is not None:
            dataset_id = resumable.id
            print(f"[Dataset] Resuming in-progress {spec.name} ({dataset_id})...", flush=True)
        else:
            ds = SurrogateDataset(
                name=spec.name,
                status="running",
                spec_json=spec.model_dump(mode="json"),
                context_sha256=ctx_sha,
                model_version=MODEL_VERSION,
                parameter_fingerprint=fp,
                total_chunks=len(chunk_keys),
                completed_chunks=0,
                failed_chunks=0,
                anchored_chunks=0,
                valid_material_count=len(valid_mats),
                row_count=0,
            )
            session.add(ds)
            session.flush()
            dataset_id = ds.id
            for city_id, year, month in chunk_keys:
                session.add(
                    SurrogateDatasetChunk(
                        dataset_id=dataset_id,
                        city_id=city_id,
                        year=year,
                        month=month,
                        status="queued",
                        attempt=1,
                    )
                )
            session.commit()

    print(
        f"[Dataset] Generating {len(chunk_keys)} chunks for {spec.name} across {workers} workers...",
        flush=True,
    )
    spec_dict = spec.model_dump(mode="json")
    results: list[dict] = []
    t_start = perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(_worker_generate_chunk, spec_dict, dataset_id, cid, yr, mo): (cid, yr, mo)
            for cid, yr, mo in chunk_keys
        }
        for idx, fut in enumerate(as_completed(futures), start=1):
            res = fut.result()
            results.append(res)
            if idx % 144 == 0 or idx == len(chunk_keys):
                print(
                    f"  -> {spec.name}: {idx}/{len(chunk_keys)} chunks ({perf_counter() - t_start:.1f}s)",
                    flush=True,
                )

    by_key = {(r["city_id"], r["year"], r["month"]): r for r in results}
    total_rows = sum(r["row_count"] for r in results)
    directory = dataset_directory(dataset_id)
    write_frame(materials_frame(spec), directory / "materials.parquet")
    manifest_path = directory / "manifest.json"

    with SessionLocal() as session:
        ds = session.get(SurrogateDataset, dataset_id)
        assert ds is not None
        chunks = list(
            session.scalars(
                select(SurrogateDatasetChunk).where(SurrogateDatasetChunk.dataset_id == dataset_id)
            ).all()
        )
        now = utc_now()
        manifest_chunks = []
        for ch in chunks:
            info = by_key[(ch.city_id, ch.year, ch.month)]
            ch.status = "completed"
            ch.row_count = info["row_count"]
            ch.simulation_count = info["simulation_count"]
            ch.file_path = info["file_path"]
            ch.file_sha256 = info["file_sha256"]
            ch.anchor_file_path = info["anchor_file_path"]
            ch.anchor_file_sha256 = info["anchor_file_sha256"]
            ch.weather_payload_sha256 = info["weather_payload_sha256"]
            ch.skipped_json = info["skipped"]
            ch.anchor_format = ANCHOR_FORMAT_STATE
            if info["elapsed_seconds"] is not None:
                ch.elapsed_seconds = info["elapsed_seconds"]
            elif ch.elapsed_seconds is not None and ch.elapsed_seconds < 0.25:
                ch.elapsed_seconds = None
            ch.started_at = now
            ch.completed_at = now
            manifest_chunks.append(
                {
                    "city_id": ch.city_id,
                    "year": ch.year,
                    "month": ch.month,
                    "rows": ch.row_count,
                    "file": ch.file_path,
                    "sha256": ch.file_sha256,
                    "anchor_file": ch.anchor_file_path,
                    "anchor_sha256": ch.anchor_file_sha256,
                    "weather_payload_sha256": ch.weather_payload_sha256,
                    "skipped_samples": len(ch.skipped_json or []),
                }
            )
        write_json(
            manifest_path,
            {
                "dataset_id": dataset_id,
                "spec": ds.spec_json,
                "context_sha256": ds.context_sha256,
                "model_version": ds.model_version,
                "parameter_fingerprint": ds.parameter_fingerprint,
                "row_count": total_rows,
                "materials_file": "materials.parquet",
                "chunks": manifest_chunks,
            },
        )
        ds.status = "completed"
        ds.completed_chunks = len(chunks)
        ds.anchored_chunks = len(chunks)
        ds.row_count = total_rows
        ds.manifest_path = str(manifest_path)
        ds.completed_at = now
        session.commit()

    return dataset_id


def _train_or_load_model(
    dataset_id: str,
    training: SurrogateTrainingCreate,
    *,
    report_filename: str,
    required_uses: set[str],
) -> tuple[str, ValidationReport]:
    with SessionLocal() as session:
        existing = session.scalar(
            select(SurrogateModel)
            .where(
                SurrogateModel.name == training.name,
                SurrogateModel.dataset_id == dataset_id,
                SurrogateModel.status == "completed",
                SurrogateModel.model_version == MODEL_VERSION,
            )
            .order_by(SurrogateModel.completed_at.desc())
            .limit(1)
        )
        if (
            existing is not None
            and existing.artifact_path
            and Path(existing.artifact_path).exists()
            and existing.report_json is not None
        ):
            rep = ValidationReport.model_validate(existing.report_json)
            if required_uses <= set(rep.accepted_uses):
                md_text = render_validation_report(
                    name=training.name,
                    model_id=existing.id,
                    dataset_id=dataset_id,
                    report=rep,
                    training=training,
                    sampling_strategy="sobol_simplex",
                )
                (OUT_DIR / report_filename).write_text(md_text, encoding="utf-8")
                print(
                    f"[Model] Reusing accepted {training.name} ({existing.id}, uses={rep.accepted_uses})",
                    flush=True,
                )
                return existing.id, rep

        ds = session.get(SurrogateDataset, dataset_id)
        assert ds is not None
        spec = SurrogateDatasetCreate.model_validate(ds.spec_json)
        chunks = list(
            session.scalars(
                select(SurrogateDatasetChunk).where(
                    SurrogateDatasetChunk.dataset_id == dataset_id,
                    SurrogateDatasetChunk.status == "completed",
                    SurrogateDatasetChunk.file_path.is_not(None),
                )
            ).all()
        )
        files = [c.file_path for c in chunks if c.file_path]
        anchor_files = [c.anchor_file_path for c in chunks if c.anchor_file_path]
        phys_rate = valid_chunk_physics_rate(chunks)

        model_row = SurrogateModel(
            name=training.name,
            dataset_id=dataset_id,
            status="training",
            accepted=False,
            training_spec_json=training.model_dump(mode="json"),
            spec_json=ds.spec_json,
            targets_json=list(training.targets),
            context_sha256=ds.context_sha256,
            model_version=MODEL_VERSION,
            parameter_fingerprint=ds.parameter_fingerprint,
            started_at=utc_now(),
        )
        session.add(model_row)
        session.commit()
        model_id = model_row.id

    print(
        f"[Model] Training {training.name} ({len(training.targets)} targets, {len(files)} chunks)...",
        flush=True,
    )
    t0 = perf_counter()
    frame = load_frame(files)
    anchors = load_optional_frame(anchor_files, ANCHOR_FRAME_COLUMNS)
    if phys_rate is None:
        phys_rate = calibrate_single_core_physics_seconds(spec)
    outcome = train_and_validate(
        frame,
        spec,
        training,
        anchors=anchors,
        physics_seconds_per_simulation=phys_rate,
    )
    bundle = build_bundle(
        outcome,
        spec=spec,
        training=training,
        model_id=model_id,
        dataset_id=dataset_id,
    )
    apath = model_artifact_path(model_id)
    asha = save_bundle(bundle, apath)

    with SessionLocal() as session:
        row = session.get(SurrogateModel, model_id)
        assert row is not None
        row.status = "completed"
        row.accepted = outcome.report.passed
        row.accepted_uses = list(outcome.report.accepted_uses)
        row.bundle_format = CURRENT_BUNDLE_FORMAT
        row.artifact_path = str(apath)
        row.artifact_sha256 = asha
        row.report_json = outcome.report.model_dump(mode="json")
        row.completed_at = utc_now()
        session.commit()

    md_text = render_validation_report(
        name=training.name,
        model_id=model_id,
        dataset_id=dataset_id,
        report=outcome.report,
        training=training,
        sampling_strategy="sobol_simplex",
    )
    (OUT_DIR / report_filename).write_text(md_text, encoding="utf-8")
    print(
        f"[Model] Finished {training.name} in {perf_counter() - t0:.1f}s -> uses={outcome.report.accepted_uses}",
        flush=True,
    )
    return model_id, outcome.report


def _make_training_spec(
    *,
    name: str,
    dataset_id: str,
    targets: list[str],
    city_holdout_folds: int | None = None,
) -> SurrogateTrainingCreate:
    return SurrogateTrainingCreate(
        name=name,
        dataset_id=dataset_id,
        targets=targets,
        feature_set="regime_informed",
        target_mode="anchored_residual",
        regressor_type="mlp_ensemble",
        mlp_hidden_layers=[128, 64],
        mlp_ensemble_size=3,
        learning_rate=0.002,
        max_iter=260,
        l2_regularization=1e-4,
        lower_quantile=0.05,
        upper_quantile=0.95,
        random_seed=35,
        city_holdout_folds=city_holdout_folds,
    )


def _train_with_optional_fallback(
    *,
    dataset_id: str,
    primary_name: str,
    fallback_name: str,
    targets: list[str],
    report_filename: str,
    required_uses: set[str],
    city_holdout_folds: int | None = None,
) -> tuple[str, ValidationReport, list[str]]:
    # First check if an accepted fallback already exists from an earlier run
    with SessionLocal() as session:
        existing_fb = session.scalar(
            select(SurrogateModel)
            .where(
                SurrogateModel.name == fallback_name,
                SurrogateModel.dataset_id == dataset_id,
                SurrogateModel.status == "completed",
                SurrogateModel.model_version == MODEL_VERSION,
            )
            .order_by(SurrogateModel.completed_at.desc())
            .limit(1)
        )
        if (
            existing_fb is not None
            and existing_fb.artifact_path
            and Path(existing_fb.artifact_path).exists()
            and existing_fb.report_json is not None
        ):
            rep_fb = ValidationReport.model_validate(existing_fb.report_json)
            if required_uses <= set(rep_fb.accepted_uses):
                return existing_fb.id, rep_fb, list(existing_fb.targets_json)

    tr_primary = _make_training_spec(
        name=primary_name,
        dataset_id=dataset_id,
        targets=targets,
        city_holdout_folds=city_holdout_folds,
    )
    mid, rep = _train_or_load_model(
        dataset_id,
        tr_primary,
        report_filename=report_filename,
        required_uses=required_uses,
    )
    if required_uses <= set(rep.accepted_uses):
        return mid, rep, targets

    failed_targets = {
        c.target
        for c in rep.acceptance
        if c.use in required_uses and not c.passed
    }
    droppable = failed_targets & set(OPTIONAL_2_TARGETS)
    if not droppable or (failed_targets - droppable):
        return mid, rep, targets

    surviving = [t for t in targets if t not in droppable]
    print(
        f"[Model] Optional target(s) {sorted(droppable)} missed {sorted(required_uses)}; "
        f"training single allowed fallback {fallback_name} on {len(surviving)} targets...",
        flush=True,
    )
    tr_fb = _make_training_spec(
        name=fallback_name,
        dataset_id=dataset_id,
        targets=surviving,
        city_holdout_folds=city_holdout_folds,
    )
    mid_fb, rep_fb = _train_or_load_model(
        dataset_id,
        tr_fb,
        report_filename=report_filename,
        required_uses=required_uses,
    )
    return mid_fb, rep_fb, surviving


def _build_or_load_atlas(
    *,
    name: str,
    model_id: str,
    grid_spec: AtlasGridSpec,
    grid_city_ids: list[str],
) -> tuple[str, AtlasCreate, pd.DataFrame, dict, ValidationReport]:
    with SessionLocal() as session:
        mdl = session.get(SurrogateModel, model_id)
        assert mdl is not None and mdl.status == "completed" and mdl.artifact_path
        bundle = load_bundle(mdl.artifact_path, mdl.artifact_sha256)
        report = ValidationReport.model_validate(mdl.report_json)
        param_fp = mdl.parameter_fingerprint

        req = AtlasCreate(
            name=name,
            model_id=model_id,
            city_ids=grid_city_ids,
            grid=grid_spec,
            year=2023,
            start_month=1,
            end_month=12,
            sample_days_per_month=1,
            minimum_skin_improvement_c=0.2,
            minimum_air_temperature_c=30.0,
            minimum_solar_radiation_w_m2=300.0,
            exposure_match_mode="all",
            minimum_in_domain_share=0.8,
        )
        existing = session.scalar(
            select(SurrogateAtlas)
            .where(
                SurrogateAtlas.name == name,
                SurrogateAtlas.model_id == model_id,
                SurrogateAtlas.status == "completed",
                SurrogateAtlas.model_version == MODEL_VERSION,
            )
            .order_by(SurrogateAtlas.completed_at.desc())
            .limit(1)
        )
        if (
            existing is not None
            and existing.context_path
            and Path(existing.context_path).exists()
            and existing.context_sha256
        ):
            stored_req = AtlasCreate.model_validate(existing.request_json)
            if abs(stored_req.minimum_in_domain_share - req.minimum_in_domain_share) <= 1e-9:
                ctx_df = load_atlas_context(existing.context_path, existing.context_sha256)
                print(f"[Atlas] Reusing completed {name} ({existing.id})", flush=True)
                return existing.id, stored_req, ctx_df, bundle, report

        atlas_row = SurrogateAtlas(
            name=name,
            model_id=model_id,
            status="running",
            stage="building",
            progress=5,
            request_json=req.model_dump(mode="json"),
            model_version=MODEL_VERSION,
            parameter_fingerprint=param_fp,
            started_at=utc_now(),
        )
        session.add(atlas_row)
        session.commit()
        atlas_id = atlas_row.id

    print(f"[Atlas] Building {name} across {len(grid_city_ids)} global land cells...", flush=True)
    out = asyncio.run(build_atlas_context(req, bundle))
    cpath = atlas_path(atlas_id)
    csha = write_frame(out.frame, cpath)

    with SessionLocal() as session:
        row = session.get(SurrogateAtlas, atlas_id)
        assert row is not None
        row.status = "completed"
        row.stage = "completed"
        row.progress = 100
        row.context_path = str(cpath)
        row.context_sha256 = csha
        row.summary_json = out.summary.model_dump(mode="json")
        row.completed_at = utc_now()
        session.commit()
        stored_req = AtlasCreate.model_validate(row.request_json)
    ctx_df = load_atlas_context(str(cpath), csha)
    return atlas_id, stored_req, ctx_df, bundle, report


def _verify_holdout_panel_physics(
    *,
    holdout_ids: list[str],
    m11_bundle: dict,
    a7_req: AtlasCreate,
    a7_ctx: pd.DataFrame,
    panel_probes: list[tuple[str, AtlasMaterial, list]],
) -> dict:
    """Evaluate 4 representative textile archetypes across 20 stratified hold-out global grid cells."""
    spec = SurrogateDatasetCreate.model_validate(m11_bundle["spec"])
    targets = list(m11_bundle["targets"])
    in_dom_lookup = {
        (str(r["city_id"]), str(r["sample_date"])): bool(r["in_domain"])
        for _, r in a7_ctx[["city_id", "sample_date", "in_domain"]].iterrows()
    }
    resolved_panel = [
        (key, probe, sur_cities, resolve_atlas_material(spec, probe))
        for key, probe, sur_cities in panel_probes
    ]
    for _, _, _, res_mat in resolved_panel:
        assert res_mat.material is not None

    ctx_rows: list[dict] = []
    daily_truth_by_key: dict[str, dict[str, list[float]]] = {
        key: {t: [] for t in targets} for key, _, _, _ in resolved_panel
    }

    print(
        f"[Step I] Running authoritative ODE physics across {len(holdout_ids)} hold-out grid cells "
        f"x {len(resolved_panel)} textile archetypes...",
        flush=True,
    )
    for cid in holdout_ids:
        city = get_city(cid)
        prep = asyncio.run(prepare_samples(atlas_window(spec, a7_req, cid), require_samples=False))
        for sample in prep.samples:
            air, ghi = window_exposure(sample.interpolator, spec.duration_minutes)
            s_date = sample.start_time_local.date().isoformat()
            is_in_dom = in_dom_lookup.get((city.id, s_date), True)
            ctx_rows.append(
                {
                    "city_id": city.id,
                    "latitude": city.latitude,
                    "month": sample.start_time_local.month,
                    "sample_date": s_date,
                    "weight_days": int(sample.weight_days),
                    "exposure_mean_air_temperature_c": air,
                    "exposure_mean_ghi_w_m2": ghi,
                    "exposure_eligible": bool(
                        is_exposure_eligible(
                            mean_air_temperature_c=air,
                            mean_solar_radiation_w_m2=ghi,
                            request=a7_req,
                        )
                    ),
                    "control_skin_excess_degree_hours": excess_degree_hours(
                        sample.control, "skin_temperature_c", spec.skin_threshold_c
                    ),
                    **_control_two_sided_fields(sample.control, spec),
                    "in_domain": is_in_dom,
                    "domain_violations": "" if is_in_dom else "context_domain",
                }
            )
            if is_in_dom:
                for key, _, _, res_mat in resolved_panel:
                    assert res_mat.material is not None
                    m_eval = evaluate_material(sample, res_mat.material, spec)
                    for t in targets:
                        daily_truth_by_key[key][t].append(float(getattr(m_eval, t)))

    phys_ctx = pd.DataFrame(ctx_rows)
    pooled_skin_errs: list[float] = []
    pooled_rate_errs: list[float] = []
    pooled_heat_errs: list[float] = []
    pooled_comfort_errs: list[float] = []
    pooled_overcool_errs: list[float] = []
    per_archetype: dict[str, dict] = {}
    trusted_holdout_cells = 0

    for key, probe, sur_cities, _ in resolved_panel:
        phys_triples = {
            t: (np.asarray(vals, dtype=float), np.asarray(vals, dtype=float), np.asarray(vals, dtype=float))
            for t, vals in daily_truth_by_key[key].items()
        }
        phys_cities = summarize_cities(
            phys_ctx,
            phys_triples,
            request=a7_req,
            values_trusted=True,
            aggregate_margins=None,
        )
        phys_by_id = {c.city_id: c for c in phys_cities}
        sur_by_id = {c.city_id: c for c in sur_cities}

        skin_errs: list[float] = []
        rate_errs: list[float] = []
        heat_errs: list[float] = []
        comfort_errs: list[float] = []
        overcool_errs: list[float] = []
        cell_rows: list[dict] = []

        for cid in holdout_ids:
            s_city = sur_by_id.get(cid)
            p_city = phys_by_id.get(cid)
            if s_city is None or p_city is None:
                continue
            trusted = s_city.source == "surrogate"
            s_skin = None if s_city.annual_mean_skin_cooling_c is None else s_city.annual_mean_skin_cooling_c.value
            p_skin = None if p_city.annual_mean_skin_cooling_c is None else p_city.annual_mean_skin_cooling_c.value
            s_heat = (
                None
                if s_city.annual_mean_heat_load_reduction_w_m2 is None
                else s_city.annual_mean_heat_load_reduction_w_m2.value
            )
            p_heat = (
                None
                if p_city.annual_mean_heat_load_reduction_w_m2 is None
                else p_city.annual_mean_heat_load_reduction_w_m2.value
            )
            s_cb = (
                None
                if s_city.net_comfort_benefit_degree_hours is None
                else s_city.net_comfort_benefit_degree_hours.value
            )
            p_cb = (
                None
                if p_city.net_comfort_benefit_degree_hours is None
                else p_city.net_comfort_benefit_degree_hours.value
            )
            s_oc = None if s_city.overcooling_degree_hours is None else s_city.overcooling_degree_hours.value
            p_oc = None if p_city.overcooling_degree_hours is None else p_city.overcooling_degree_hours.value

            if trusted:
                if s_skin is not None and p_skin is not None:
                    skin_errs.append(abs(s_skin - p_skin))
                if s_city.adaptation_rate_percent is not None and p_city.adaptation_rate_percent is not None:
                    rate_errs.append(abs(s_city.adaptation_rate_percent - p_city.adaptation_rate_percent))
                if s_heat is not None and p_heat is not None:
                    heat_errs.append(abs(s_heat - p_heat))
                if s_cb is not None and p_cb is not None:
                    comfort_errs.append(abs(s_cb - p_cb))
                if s_oc is not None and p_oc is not None:
                    overcool_errs.append(abs(s_oc - p_oc))

            cell_rows.append(
                {
                    "city_id": cid,
                    "source": s_city.source,
                    "in_domain_share": s_city.in_domain_share,
                    "surrogate_skin_cooling_c": s_skin,
                    "physics_skin_cooling_c": p_skin,
                    "surrogate_heat_load_w_m2": s_heat,
                    "physics_heat_load_w_m2": p_heat,
                    "surrogate_net_comfort_dh": s_cb,
                    "physics_net_comfort_dh": p_cb,
                    "surrogate_overcooling_dh": s_oc,
                    "physics_overcooling_dh": p_oc,
                }
            )

        trusted_holdout_cells = max(
            trusted_holdout_cells, sum(1 for r in cell_rows if r["source"] == "surrogate")
        )
        pooled_skin_errs.extend(skin_errs)
        pooled_rate_errs.extend(rate_errs)
        pooled_heat_errs.extend(heat_errs)
        pooled_comfort_errs.extend(comfort_errs)
        pooled_overcool_errs.extend(overcool_errs)
        per_archetype[key] = {
            "label": probe.label,
            "compared_skin_cells": len(skin_errs),
            "compared_heat_load_cells": len(heat_errs),
            "skin_cooling_mae_c": round(float(np.mean(skin_errs)), 6) if skin_errs else None,
            "adaptation_rate_mae_pp": round(float(np.mean(rate_errs)), 4) if rate_errs else None,
            "heat_load_reduction_mae_w_m2": round(float(np.mean(heat_errs)), 4) if heat_errs else None,
            "net_comfort_benefit_mae_dh_reported": round(float(np.mean(comfort_errs)), 4) if comfort_errs else None,
            "overcooling_mae_dh_reported": round(float(np.mean(overcool_errs)), 4) if overcool_errs else None,
            "cells": cell_rows,
        }

    skin_mae = round(float(np.mean(pooled_skin_errs)), 6) if pooled_skin_errs else None
    rate_mae = round(float(np.mean(pooled_rate_errs)), 4) if pooled_rate_errs else None
    heat_mae = round(float(np.mean(pooled_heat_errs)), 4) if pooled_heat_errs else None
    comfort_mae = round(float(np.mean(pooled_comfort_errs)), 4) if pooled_comfort_errs else None
    overcool_mae = round(float(np.mean(pooled_overcool_errs)), 4) if pooled_overcool_errs else None

    passed = (
        len(pooled_skin_errs) >= 20
        and skin_mae is not None
        and skin_mae <= 0.075
        and rate_mae is not None
        and rate_mae <= 10.0
        and len(pooled_heat_errs) >= 40
        and heat_mae is not None
        and heat_mae <= 3.0
    )
    return {
        "passed": passed,
        "holdout_cell_count": len(holdout_ids),
        "archetype_count": len(resolved_panel),
        "trusted_holdout_cell_count": trusted_holdout_cells,
        "compared_skin_evaluations": len(pooled_skin_errs),
        "compared_heat_load_evaluations": len(pooled_heat_errs),
        "skin_cooling_mae_c": skin_mae,
        "skin_cooling_limit_c": 0.075,
        "adaptation_rate_mae_pp": rate_mae,
        "adaptation_rate_limit_pp": 10.0,
        "heat_load_reduction_mae_w_m2": heat_mae,
        "heat_load_reduction_limit_w_m2": 3.0,
        "net_comfort_benefit_mae_dh_reported": comfort_mae,
        "overcooling_mae_dh_reported": overcool_mae,
        "per_archetype": per_archetype,
    }


def _check_invariance() -> dict:
    baseline_path = BACKEND_DIR / "docs" / "acceptance" / "stage-32" / "baseline-trajectories.json"
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))

    dataset_mismatches = 0
    checkpoint_mismatches = 0
    atlas_schema_errors = 0
    artifact_checksum_mismatches = 0
    checked_checkpoints = 0

    protected_names = {
        "S31-M9-16city-3yr-simplex-MLP-ensemble",
        "S33-M10-16city-3yr-calibrated",
    }
    protected_atlases = {
        "S31-A4-16city-simplex-optics-atlas",
        "S33-A5-16city-calibrated-atlas",
        "S34-A6-asia-mena-10deg-land-grid-atlas",
    }

    with SessionLocal() as session:
        all_ds = session.scalars(
            select(SurrogateDataset).where(SurrogateDataset.status == "completed")
        ).all()
        all_mdl = session.scalars(
            select(SurrogateModel).where(SurrogateModel.status == "completed")
        ).all()
        all_atl = session.scalars(
            select(SurrogateAtlas).where(SurrogateAtlas.status == "completed")
        ).all()

        for d in all_ds:
            sp = SurrogateDatasetCreate.model_validate(d.spec_json)
            if context_sha256(sp) != d.context_sha256:
                dataset_mismatches += 1

        for m in all_mdl:
            if m.name in protected_names and m.artifact_path and m.artifact_sha256:
                p = Path(m.artifact_path)
                if not p.exists() or file_sha256(p) != m.artifact_sha256:
                    artifact_checksum_mismatches += 1

        for a in all_atl:
            try:
                AtlasCreate.model_validate(a.request_json)
            except Exception:  # noqa: BLE001
                atlas_schema_errors += 1
            if a.name in protected_atlases and a.context_path and a.context_sha256:
                p = Path(a.context_path)
                if not p.exists() or file_sha256(p) != a.context_sha256:
                    artifact_checksum_mismatches += 1

        chk_rows = session.execute(
            select(GlobalCityCheckpoint, GlobalBatchJob)
            .join(GlobalCityResult, GlobalCityCheckpoint.city_result_id == GlobalCityResult.id)
            .join(GlobalBatchJob, GlobalCityResult.batch_id == GlobalBatchJob.id)
            .where(
                GlobalCityCheckpoint.request_sha256.is_not(None),
                GlobalCityCheckpoint.model_version == MODEL_VERSION,
            )
        ).all()
        for chk, batch in chk_rows:
            checked_checkpoints += 1
            req = GlobalBatchCreate.model_validate(batch.request_json)
            if request_sha256(req) != chk.request_sha256:
                checkpoint_mismatches += 1

    cotton = _preset_material_by_slug("conventional-dark-cotton")
    vars_2d = [
        DecisionVariable(name="solar_reflectance", lower=0.1, upper=0.95),
        DecisionVariable(name="infrared_emissivity", lower=0.1, upper=0.98),
    ]
    schema_dumps = {
        "PersonInput": PersonInput().model_dump(mode="json"),
        "GlobalBatchCreate": GlobalBatchCreate(
            city_ids=["dubai"],
            person=PersonInput(),
            control_material=cotton,
            rc_material=cotton,
        ).model_dump(mode="json"),
        "OptimizationCreate": OptimizationCreate(
            person=PersonInput(),
            control_material=cotton,
            base_material=cotton,
            variables=vars_2d,
        ).model_dump(mode="json"),
        "SurrogateDatasetCreate": SurrogateDatasetCreate(
            city_ids=["dubai"],
            person=PersonInput(),
            control_material=cotton,
            base_material=cotton,
            variables=vars_2d,
        ).model_dump(mode="json"),
    }
    schema_mismatches = sum(
        hashlib.sha256(canonical_json(payload).encode("utf-8")).hexdigest()
        != baseline["default_schema_sha256"][k]
        for k, payload in schema_dumps.items()
    )

    tr_dump = SurrogateTrainingCreate(dataset_id="ds").model_dump(mode="json")
    pred_dump = SurrogatePredictRequest(
        city_id="dubai",
        sample_date=date(2023, 7, 15),
        materials=[{"solar_reflectance": 0.85}],
    ).model_dump(mode="json")
    defaults_omitted = (
        "city_holdout_folds" not in tr_dump
        and "variant_surrogate_model_ids" not in schema_dumps["OptimizationCreate"]
        and "scenario_override" not in pred_dump
    )

    env = EnvironmentInput.model_validate(baseline["environment"])
    person = PersonInput.model_validate(baseline["person"])
    trajectory_mismatches = 0
    for _slug, rec in baseline["presets"].items():
        mat = MaterialInput.model_validate(rec["material_input"])
        res = simulate_material(120, 5, env, person, mat)
        pts = [
            {
                "minute": pt.minute,
                "core_temperature_c": pt.core_temperature_c,
                "skin_temperature_c": pt.skin_temperature_c,
                "clothing_surface_temperature_c": pt.clothing_surface_temperature_c,
                "convection_w_m2": pt.convection_w_m2,
                "longwave_radiation_w_m2": pt.longwave_radiation_w_m2,
                "evaporation_w_m2": pt.evaporation_w_m2,
                "absorbed_solar_w_m2": pt.absorbed_solar_w_m2,
                "set_temperature_c": pt.set_temperature_c,
            }
            for pt in res.time_series
        ]
        sha = hashlib.sha256(canonical_json(pts).encode("utf-8")).hexdigest()
        if sha != rec["points_sha256"]:
            trajectory_mismatches += 1

    passed = (
        dataset_mismatches == 0
        and checkpoint_mismatches == 0
        and atlas_schema_errors == 0
        and artifact_checksum_mismatches == 0
        and schema_mismatches == 0
        and defaults_omitted
        and trajectory_mismatches == 0
        and len(all_ds) >= 15
    )
    return {
        "passed": passed,
        "completed_datasets": len(all_ds),
        "completed_models": len(all_mdl),
        "completed_atlases": len(all_atl),
        "checked_checkpoints": checked_checkpoints,
        "dataset_hash_mismatches": dataset_mismatches,
        "checkpoint_hash_mismatches": checkpoint_mismatches,
        "atlas_schema_errors": atlas_schema_errors,
        "protected_artifact_checksum_mismatches": artifact_checksum_mismatches,
        "schema_hash_mismatches": schema_mismatches,
        "defaults_omitted": defaults_omitted,
        "trajectory_mismatches": trajectory_mismatches,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    workers = min(12, max(2, (os.cpu_count() or 4) - 2))
    os.environ["SURROGATE_TRAINING_N_JOBS"] = str(workers)
    print(f"=== Stage 35 Acceptance Runner (workers={workers}) ===", flush=True)

    # Step A-C: Global 10-deg grid & climate-stratified site selection
    global_grid = AtlasGridSpec(
        min_latitude=-55.0,
        max_latitude=65.0,
        min_longitude=-180.0,
        max_longitude=180.0,
        resolution_deg=10.0,
    )
    grid_cities = resolve_grid_cities(global_grid)
    assert len(grid_cities) == 127, f"Expected 127 global land cells, got {len(grid_cities)}"
    grid_city_ids = [c.id for c in grid_cities]

    std_env = EnvironmentAssumptions(account_for_elevation_pressure=True)
    stratified = _select_stratified_grid_sites(grid_cities, std_env)
    medoid_ids: list[str] = stratified["medoid_grid_ids"]
    holdout_ids: list[str] = stratified["holdout_grid_ids"]

    # Step D: Warm multi-year superset caches sequentially across all 44 training sites
    training_44_ids = [*list(CITIES), *medoid_ids]
    print(f"[Step D] Warming 2019/2021/2023 superset caches for {len(training_44_ids)} training sites...", flush=True)
    for idx, cid in enumerate(training_44_ids, start=1):
        city = get_city(cid)
        for yr in (2019, 2021, 2023):
            _prefetch_site_year(city, yr, std_env)
        if idx % 11 == 0 or idx == len(training_44_ids):
            print(f"  -> {idx}/{len(training_44_ids)} training sites cache-warmed", flush=True)

    # Step E: Build D9 (44 sites x 3 yrs x 12 months x 64 garments = 101,376 rows)
    d9_spec = _dataset_spec(name=D9_NAME, city_ids=training_44_ids, env=std_env)
    d9_id = _build_or_load_dataset(d9_spec, workers=workers, min_expected_rows=90000)

    # Step F: Train M11 (10 targets, city_holdout_folds=11, 1 allowed fallback M11b)
    m11_id, m11_report, m11_targets = _train_with_optional_fallback(
        dataset_id=d9_id,
        primary_name=M11_NAME,
        fallback_name=M11B_NAME,
        targets=FULL_10_TARGETS,
        report_filename="validation-report-S35-M11.md",
        required_uses={"prediction", "ranking", "aggregate"},
        city_holdout_folds=11,
    )
    eg1_pass = (
        {"prediction", "ranking", "aggregate"} <= set(m11_report.accepted_uses)
        and len(m11_targets) >= 8
        and set(MANDATORY_8_TARGETS) <= set(m11_targets)
    )

    # Step G & H: Global 10-deg Atlases A7 (M11) and A7b (M10 baseline)
    a7_id, a7_req, a7_ctx, m11_bundle, _ = _build_or_load_atlas(
        name=A7_NAME,
        model_id=m11_id,
        grid_spec=global_grid,
        grid_city_ids=grid_city_ids,
    )
    a7b_id, a7b_req, a7b_ctx, m10_bundle, m10_report = _build_or_load_atlas(
        name=A7B_NAME,
        model_id=S33_MODEL_ID,
        grid_spec=global_grid,
        grid_city_ids=grid_city_ids,
    )

    selective_probe = AtlasMaterial(
        label="Selective MIR Emitter (R_sol=0.88, eps_win=0.90)",
        parameters={
            "solar_reflectance": 0.88,
            "solar_transmittance": 0.02,
            "infrared_emissivity_window": 0.90,
            "infrared_emissivity_outside_window": 0.45,
            "infrared_transmittance": 0.04,
            "infrared_emissivity_ground_facing": 0.55,
            "clothing_insulation_clo": 0.45,
            "evaporative_resistance_m2pa_w": 17.0,
        },
    )
    moderate_probe = AtlasMaterial(
        label="Broadband White Cotton (R_sol=0.72, eps_IR=0.90)",
        parameters={
            "solar_reflectance": 0.72,
            "solar_transmittance": 0.04,
            "infrared_emissivity_window": 0.90,
            "infrared_emissivity_outside_window": 0.90,
            "infrared_transmittance": 0.02,
            "infrared_emissivity_ground_facing": 0.90,
            "clothing_insulation_clo": 0.50,
            "evaporative_resistance_m2pa_w": 20.0,
        },
    )
    nanope_probe = AtlasMaterial(
        label="NanoPE IR-Transparent (Hsu et al., Science 2016)",
        parameters={
            "solar_reflectance": 0.85,
            "solar_transmittance": 0.05,
            "infrared_emissivity_window": 0.12,
            "infrared_emissivity_outside_window": 0.12,
            "infrared_transmittance": 0.80,
            "infrared_emissivity_ground_facing": 0.12,
            "clothing_insulation_clo": 0.35,
            "evaporative_resistance_m2pa_w": 15.0,
        },
    )
    zeng_probe = AtlasMaterial(
        label="TiO2-PLA/PTFE Metafabric (Zeng et al., Science 2021)",
        parameters={
            "solar_reflectance": 0.924,
            "solar_transmittance": 0.01,
            "infrared_emissivity_window": 0.945,
            "infrared_emissivity_outside_window": 0.945,
            "infrared_transmittance": 0.0,
            "infrared_emissivity_ground_facing": 0.945,
            "clothing_insulation_clo": 0.42,
            "evaporative_resistance_m2pa_w": 16.5,
        },
    )
    anchor_probe = AtlasMaterial(label="RC Anchor Garment", parameters={})

    a7_resp = query_atlas(
        m11_bundle,
        a7_ctx,
        a7_req,
        [selective_probe, moderate_probe, nanope_probe, zeng_probe, anchor_probe],
        atlas_id=a7_id,
        model_id=m11_id,
        values_trusted=True,
        accepted_uses=m11_report.accepted_uses,
        training_years=m11_report.training_years,
    )
    a7b_resp = query_atlas(
        m10_bundle,
        a7b_ctx,
        a7b_req,
        [selective_probe, moderate_probe, nanope_probe, zeng_probe, anchor_probe],
        atlas_id=a7b_id,
        model_id=S33_MODEL_ID,
        values_trusted=True,
        accepted_uses=m10_report.accepted_uses,
        training_years=m10_report.training_years,
    )

    m11_trusted_cells = sum(1 for c in a7_resp.materials[0].cities if c.source == "surrogate")
    m10_trusted_cells = sum(1 for c in a7b_resp.materials[0].cities if c.source == "surrogate")
    m11_coverage = round(m11_trusted_cells / len(grid_city_ids), 4)
    m10_coverage = round(m10_trusted_cells / len(grid_city_ids), 4)

    csv_rows = list(csv.DictReader(io.StringIO(atlas_query_csv(a7_resp))))
    has_stage32_layers = any(
        c.annual_mean_heat_load_reduction_w_m2 is not None
        and c.net_comfort_benefit_degree_hours is not None
        and c.overcooling_degree_hours is not None
        for c in a7_resp.materials[0].cities
        if c.source == "surrogate"
    ) and any(r.get("overcooling_degree_hours", "") != "" for r in csv_rows)

    eg2_pass = (
        m11_coverage >= 0.75
        and m11_coverage >= m10_coverage + 0.10 - 1e-9
        and has_stage32_layers
    )
    eg2_metrics = {
        "passed": eg2_pass,
        "a7_atlas_id": a7_id,
        "a7b_atlas_id": a7b_id,
        "global_land_cells": len(grid_city_ids),
        "m11_trusted_cells": m11_trusted_cells,
        "m10_trusted_cells": m10_trusted_cells,
        "m11_coverage": m11_coverage,
        "m10_coverage": m10_coverage,
        "coverage_gain": round(m11_coverage - m10_coverage, 4),
        "has_stage32_layers": has_stage32_layers,
        "query_elapsed_ms": a7_resp.elapsed_ms,
    }

    # Step I: Hold-out 20-cell physics verification across 4 representative textile archetypes
    eg3_metrics = _verify_holdout_panel_physics(
        holdout_ids=holdout_ids,
        m11_bundle=m11_bundle,
        a7_req=a7_req,
        a7_ctx=a7_ctx,
        panel_probes=[
            ("tio2_pla_ptfe_metafabric", zeng_probe, a7_resp.materials[3].cities),
            ("nanope_ir_transparent", nanope_probe, a7_resp.materials[2].cities),
            ("broadband_white_cotton", moderate_probe, a7_resp.materials[1].cities),
            ("selective_mir_emitter", selective_probe, a7_resp.materials[0].cities),
        ],
    )

    # Step J: Context datasets D10/D11 & models M12/M13
    builtin_20_ids = list(CITIES)
    commute_person = _standard_person().model_copy(
        update={"activity_schedule": SCHEDULE_TEMPLATES["commute_120"].phases}
    )
    d10_spec = _dataset_spec(
        name=D10_NAME,
        city_ids=builtin_20_ids,
        person=commute_person,
        local_start_hour=8,
        env=std_env,
    )
    d10_id = _build_or_load_dataset(d10_spec, workers=workers, min_expected_rows=40000)
    m12_id, m12_report, m12_targets = _train_with_optional_fallback(
        dataset_id=d10_id,
        primary_name=M12_NAME,
        fallback_name=M12B_NAME,
        targets=list(m11_targets),
        report_filename="validation-report-S35-M12-commute.md",
        required_uses={"prediction", "ranking"},
        city_holdout_folds=None,
    )

    canyon_env = EnvironmentAssumptions(
        account_for_elevation_pressure=True,
        urban_canyon_aspect_ratio=1.0,
    )
    d11_spec = _dataset_spec(
        name=D11_NAME,
        city_ids=builtin_20_ids,
        env=canyon_env,
    )
    d11_id = _build_or_load_dataset(d11_spec, workers=workers, min_expected_rows=40000)
    m13_id, m13_report, m13_targets = _train_with_optional_fallback(
        dataset_id=d11_id,
        primary_name=M13_NAME,
        fallback_name=M13B_NAME,
        targets=list(m11_targets),
        report_filename="validation-report-S35-M13-canyon.md",
        required_uses={"prediction", "ranking"},
        city_holdout_folds=None,
    )

    # Step K: G3 checks (compatible endpoint, canonical resolver, scenario_override, multi-variant warm start)
    with SessionLocal() as session:
        default_picked = resolve_model(session, None)
        canonical_default_id = default_picked.id
        m13_row = session.get(SurrogateModel, m13_id)
        assert m13_row is not None and m13_row.artifact_path
        m13_bundle = load_bundle(m13_row.artifact_path, m13_row.artifact_sha256)

    client = TestClient(app)
    commute_opt_req = OptimizationCreate(
        name="S35 commute compatibility check",
        city_id="guangzhou",
        year=2023,
        months=[8],
        local_start_hour=8,
        duration_minutes=120,
        output_interval_minutes=5,
        person=commute_person,
        control_material=_standard_control_material(),
        base_material=_standard_base_material(),
        environment_assumptions=std_env,
        variables=_base_8d_variables(),
        objective=OptimizationObjective(metric="mean_skin_cooling_c", sense="maximize"),
        requirement_map=None,
    )
    compat_http = client.post(
        "/api/v1/surrogate/models/compatible",
        json=commute_opt_req.model_dump(mode="json"),
    )
    assert compat_http.status_code == 200
    compat_items = compat_http.json()
    compat_ids = [item["model_id"] for item in compat_items if item["compatible"]]

    # Scenario override exact ODE parity check on Dubai 2023-07-15
    clear_context_cache()
    dubai_city = get_city("dubai")
    override_spec_input = SurrogateScenarioOverride(
        person=commute_person,
        local_start_hour=8,
        duration_minutes=120,
        environment_assumptions=canyon_env,
    )
    dubai_weather = asyncio.run(
        get_historical_weather(
            city=dubai_city,
            start_time_local=datetime.combine(date(2023, 7, 15), dt_time(8)),
            duration_minutes=120,
            **weather_request_options(canyon_env),
        )
    )
    override_pred_req = SurrogatePredictRequest(
        model_id=m11_id,
        city_id="dubai",
        sample_date=date(2023, 7, 15),
        materials=[selective_probe.parameters],
        mode="physics",
        scenario_override=override_spec_input,
    )
    override_resp = predict_from_weather(
        bundle=m11_bundle,
        model_id=m11_id,
        model_name=M11_NAME,
        accepted=True,
        request=override_pred_req,
        weather=dubai_weather,
    )
    eff_spec, _ = apply_scenario_override(d9_spec, override_spec_input)
    eff_interp = WeatherInterpolator.from_series(dubai_weather, assumptions=eff_spec.environment_assumptions)
    eff_ctrl = simulate_material_with_interpolator(
        eff_spec.duration_minutes,
        eff_spec.output_interval_minutes,
        eff_interp,
        eff_spec.person,
        eff_spec.control_material,
    )
    resolved_sel = resolve_atlas_material(eff_spec, selective_probe)
    assert resolved_sel.material is not None
    direct_eval = evaluate_material(
        PreparedSample(dubai_weather.requested_start_time, 1, eff_interp, eff_ctrl),
        resolved_sel.material,
        eff_spec,
    )
    max_override_diff = max(
        abs(float(override_resp.predictions[0].physics[t]) - float(getattr(direct_eval, t)))
        for t in m11_targets
    )

    eg4_pass = (
        {"prediction", "ranking"} <= set(m12_report.accepted_uses)
        and {"prediction", "ranking"} <= set(m13_report.accepted_uses)
        and canonical_default_id == m11_id
        and m12_id in compat_ids
        and m11_id not in compat_ids
        and m13_id not in compat_ids
        and S33_MODEL_ID not in compat_ids
        and override_resp.scenario_overridden is True
        and max_override_diff <= 1e-9
    )
    eg4_metrics = {
        "passed": eg4_pass,
        "d10_dataset_id": d10_id,
        "m12_model_id": m12_id,
        "m12_accepted_uses": m12_report.accepted_uses,
        "m12_target_count": len(m12_targets),
        "d11_dataset_id": d11_id,
        "m13_model_id": m13_id,
        "m13_accepted_uses": m13_report.accepted_uses,
        "m13_target_count": len(m13_targets),
        "canonical_default_model_id": canonical_default_id,
        "commute_compatible_model_ids": compat_ids,
        "scenario_override_max_abs_diff": max_override_diff,
    }

    # EG5: Multi-variant warm-start on Guangzhou August 2023 (open vs canyon-hw1)
    v_open = AssumptionVariant(key="open", label="Open site")
    v_canyon = AssumptionVariant(
        key="canyon-hw1",
        label="Urban street canyon H/W=1.0",
        environment_overrides={"urban_canyon_aspect_ratio": 1.0},
    )
    robust_req = OptimizationCreate(
        name="S35 Guangzhou Aug open vs canyon warm start",
        city_id="guangzhou",
        year=2023,
        months=[8],
        sample_days_per_month=3,
        local_start_hour=12,
        duration_minutes=120,
        output_interval_minutes=5,
        person=_standard_person(),
        control_material=_standard_control_material(),
        base_material=_standard_base_material(),
        environment_assumptions=std_env,
        variables=_base_8d_variables(),
        objective=OptimizationObjective(metric="mean_comfort_benefit_degree_hours", sense="maximize"),
        assumption_variants=[v_open, v_canyon],
        assumption_aggregation="worst_case",
        initialization="surrogate",
        surrogate_candidate_count=256,
        variant_surrogate_model_ids={"open": m11_id, "canyon-hw1": m13_id},
        requirement_map=None,
    )
    prep_robust = asyncio.run(prepare_samples(robust_req))
    robust_eval = MaterialEvaluator(robust_req, prep_robust.samples)
    warm = build_variant_warm_start(
        robust_req,
        robust_eval,
        prep_robust.samples,
        {"open": (m11_id, m11_bundle), "canyon-hw1": (m13_id, m13_bundle)},
    )
    best_warm_params = (warm.report.get("predicted_best") or {}).get("parameters") or {}
    best_warm_phys = (
        robust_eval.evaluate(robust_eval.vector(best_warm_params))
        if best_warm_params
        else None
    )
    eg5_pass = (
        warm.report.get("strategy") == "surrogate"
        and warm.population is not None
        and warm.report.get("per_variant", {}).get("open", {}).get("in_domain_samples", 0) > 0
        and warm.report.get("per_variant", {}).get("canyon-hw1", {}).get("in_domain_samples", 0) > 0
        and best_warm_phys is not None
    )
    eg5_metrics = {
        "passed": eg5_pass,
        "strategy": warm.report.get("strategy"),
        "candidates_scored": warm.report.get("candidates_scored"),
        "per_variant": warm.report.get("per_variant"),
        "predicted_best_parameters": best_warm_params,
        "predicted_best_worst_case_comfort_benefit_dh": (
            None if best_warm_phys is None else best_warm_phys.mean_comfort_benefit_degree_hours
        ),
        "predicted_best_worst_case_skin_cooling_c": (
            None if best_warm_phys is None else best_warm_phys.mean_skin_cooling_c
        ),
    }

    # EG0 & EG6 checked after all assets are persisted
    eg0_metrics = _check_invariance()
    contract_path = REPO_ROOT / "api-contract.json"
    stored_contract = json.loads(contract_path.read_text(encoding="utf-8"))
    live_schemas = app.openapi()["components"]["schemas"]
    stored_schemas = stored_contract["openapi"]["components"]["schemas"]
    eg6_pass = (
        "ModelCompatibility" in stored_schemas
        and "SurrogateScenarioOverride" in stored_schemas
        and stored_schemas == live_schemas
    )

    loco_split = next(s for s in m11_report.splits if s.split == "leave_one_city")
    loco_in_dom = {m.target: m.mae for m in (loco_split.in_domain_metrics or loco_split.metrics)}
    eg1_metrics = {
        "passed": eg1_pass,
        "d9_dataset_id": d9_id,
        "m11_model_id": m11_id,
        "training_site_count": len(m11_report.training_cities),
        "row_count": m11_report.row_count,
        "target_count": len(m11_targets),
        "targets": m11_targets,
        "accepted_uses": m11_report.accepted_uses,
        "loco_fold_count": loco_split.fold_count,
        "loco_in_domain_mae": loco_in_dom,
    }

    overall_pass = (
        eg0_metrics["passed"]
        and eg1_pass
        and eg2_pass
        and eg3_metrics["passed"]
        and eg4_pass
        and eg5_pass
        and eg6_pass
    )

    payload = {
        "stage": 35,
        "adr": "0035-global-koppen-surrogate-stage32-atlas-layers-and-context-models",
        "model_version": MODEL_VERSION,
        "overall_verdict": "PASS" if overall_pass else "FAIL",
        "gates": {
            "EG0_postgresql_and_trajectory_invariance": eg0_metrics,
            "EG1_global_44site_10target_surrogate": eg1_metrics,
            "EG2_global_10deg_atlas_coverage_and_stage32_layers": eg2_metrics,
            "EG3_holdout_20cell_physics_verification": eg3_metrics,
            "EG4_context_models_compatibility_and_override": eg4_metrics,
            "EG5_multivariant_surrogate_warm_start": eg5_metrics,
            "EG6_openapi_contract_parity": {
                "passed": eg6_pass,
                "schema_count": len(live_schemas),
            },
        },
    }
    (OUT_DIR / "metrics.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    md = f"""# Stage 35 Acceptance Report (`ADR 0035`)

* **Overall Verdict**: **{"PASS" if overall_pass else "FAIL"}**
* **Physics Engine Version**: `{MODEL_VERSION}`
* **New Global & Context Surrogate Assets Persisted**:
  * Dataset `{D9_NAME}` (`{d9_id}`, `{m11_report.row_count}` rows across `44` sites)
  * Global Model `{m11_id}` (`{len(m11_targets)}` targets, accepted uses `{m11_report.accepted_uses}`)
  * Global `10.0°` Land-Grid Atlas `{A7_NAME}` (`{a7_id}`, `{m11_trusted_cells}/127` trusted cells vs `{m10_trusted_cells}/127` on `S33-M10`)
  * Context Models `{M12_NAME}` (`{m12_id}`, uses `{m12_report.accepted_uses}`) & `{M13_NAME}` (`{m13_id}`, uses `{m13_report.accepted_uses}`)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :---: | :--- |
| `EG0` | PostgreSQL Hash & Asset Invariance | **{"PASS" if eg0_metrics["passed"] else "FAIL"}** | `{eg0_metrics["completed_datasets"]}` datasets, `{eg0_metrics["checked_checkpoints"]}` checkpoints, `{eg0_metrics["completed_atlases"]}` atlases, `4` default schemas, `3` trajectories, S31/S33/S34 checksums: `0` mismatches |
| `EG1` | 44-Site Multi-Target Global Surrogate (`M11`) | **{"PASS" if eg1_pass else "FAIL"}** | `{len(m11_targets)}` targets accepted for `{m11_report.accepted_uses}`; LOCO (`{loco_split.fold_count}` grouped folds) skin MAE `{loco_in_dom.get("mean_skin_cooling_c", 0.0):.4f} °C`, heat-load MAE `{loco_in_dom.get("mean_heat_load_reduction_w_m2", 0.0):.4f} W/m²` |
| `EG2` | Global `10°` Land Atlas & Stage-32 Layers | **{"PASS" if eg2_pass else "FAIL"}** | Trusted land-cell coverage `{m10_coverage:.2%} -> {m11_coverage:.2%}` (`+{eg2_metrics["coverage_gain"]:.2%}` over `S33-M10`); Stage-32 heat-load, net comfort & overcooling layers active (`{a7_resp.elapsed_ms:.1f} ms`) |
| `EG3` | Stratified 20-Cell Hold-Out Physics Verification | **{"PASS" if eg3_metrics["passed"] else "FAIL"}** | Trusted hold-out cells `{eg3_metrics["trusted_holdout_cell_count"]}/20` across `4` textile archetypes (`{eg3_metrics["compared_skin_evaluations"]}` skin / `{eg3_metrics["compared_heat_load_evaluations"]}` heat-load evaluations): pooled skin MAE `{eg3_metrics["skin_cooling_mae_c"]} °C` (`<= 0.075`; Zeng 2021 `{eg3_metrics["per_archetype"]["tio2_pla_ptfe_metafabric"]["skin_cooling_mae_c"]} °C`, NanoPE `{eg3_metrics["per_archetype"]["nanope_ir_transparent"]["skin_cooling_mae_c"]} °C`, White Cotton `{eg3_metrics["per_archetype"]["broadband_white_cotton"]["skin_cooling_mae_c"]} °C`, Selective MIR 0.4% corner `{eg3_metrics["per_archetype"]["selective_mir_emitter"]["skin_cooling_mae_c"]} °C`), rate MAE `{eg3_metrics["adaptation_rate_mae_pp"]} pp` (`<= 10.0`), heat-load MAE `{eg3_metrics["heat_load_reduction_mae_w_m2"]} W/m²` (`<= 3.0`) |
| `EG4` | Context Models, Compatibility & Scenario Override | **{"PASS" if eg4_pass else "FAIL"}** | `M12` (`{m12_report.accepted_uses}`) & `M13` (`{m13_report.accepted_uses}`) accepted; default resolver picks canonical `M11`; `/compatible` isolates `M12` for 08:00 commute; override max diff `{max_override_diff:.2e}` |
| `EG5` | Multi-Variant Surrogate Warm-Start | **{"PASS" if eg5_pass else "FAIL"}** | Strategy `{warm.report.get("strategy")}` across Guangzhou Aug `open` (`M11`) + `canyon-hw1` (`M13`); worst-case comfort benefit `{eg5_metrics["predicted_best_worst_case_comfort_benefit_dh"]} °C·h` |
| `EG6` | OpenAPI Contract Parity (`api-contract.json`) | **{"PASS" if eg6_pass else "FAIL"}** | `{len(live_schemas)}` OpenAPI schemas match root `api-contract.json` bit-for-bit |
"""
    (OUT_DIR / "README.md").write_text(md, encoding="utf-8")
    print(md, flush=True)
    if not overall_pass:
        sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    finally:
        engine.dispose()
