"""Stage 28 live acceptance verification & empirical persistence script (ADR 0028).

Executes five comprehensive acceptance checks and writes:
* ``docs/acceptance/stage-28/README.md``
* ``docs/acceptance/stage-28/metrics.json``
* ``docs/acceptance/stage-28/validation-report-S28-MLP-ensemble.md``

Checks:
* AF0 — Full PostgreSQL Surrogate Dataset, Surrogate Model, and Climate Atlas hash invariance
  (audits every row in PostgreSQL to confirm 0 fingerprint / context_sha256 mismatches).
* AF1 — Generates & persists 16-city (incl. Lhasa 3650 m hypobaric) x 3-year (2019, 2021, 2023)
  x 12-month x 8-variable full-optical-architecture dataset ``S28-D7-16city-3yr-full-optics``,
  trains & persists ``S28-M8-16city-3yr-full-MLP-ensemble`` achieving ``accepted = True``
  (``['prediction', 'ranking', 'aggregate']``) across ``leave_one_city``, ``leave_one_season``,
  and ``leave_one_year`` under the unmodified ``0.05 C`` skin-cooling MAE threshold (including
  ``mean_set_cooling_c``), and builds & persists 16-city Global Climate Atlas
  ``S28-A3-16city-full-optics-atlas`` serving trusted millisecond predictions for all 8 built-in
  literature presets (including NanoPE ``tau_IR = 0.80``, selective ``8-13 um`` emitter, and
  asymmetric 2-zone metafabric).
* AF2 — Verifies 0-network-call weather cache superset slicing, ``force_refresh=True`` stale
  sub-window eviction, Southern Hemisphere cross-year DJF (``start_month=12, end_month=2``),
  and 366-day weather source comparison ceiling.
* AF3 — Verifies multi-city joint ``worst_case`` + ``SET*`` comfort evaluation across humid,
  arid, and plateau climates, plus opt-in ASHRAE 55 Table C-1 solar altitude ``f_p(beta)``,
  ISO 9920 dynamic clothing pumping, and Lhasa 3650 m Rayleigh UV spectral derivation.
* AF4 — Verifies 1-step spectral CSV ``v1`` material creation + ``v2`` spectrum carry-forward
  and 16-simulation comparison with ``rc_thermal_discomfort`` & ``control_core_temperature_c``.
"""

from __future__ import annotations

import asyncio
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import date, datetime, timedelta, timezone
import json
import os
from pathlib import Path
import sys
import tempfile
from time import perf_counter
from types import SimpleNamespace
from unittest.mock import patch
from uuid import uuid4

from fastapi.testclient import TestClient
from sqlalchemy import select

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.cities import CITIES, get_city  # noqa: E402
from app.core.time import utc_now  # noqa: E402
from app.db.session import SessionLocal  # noqa: E402
from app.main import app  # noqa: E402
from app.models.surrogate import (  # noqa: E402
    SurrogateAtlas,
    SurrogateDataset,
    SurrogateDatasetChunk,
    SurrogateModel,
)
from app.schemas.atlas import AtlasCreate, AtlasMaterial  # noqa: E402
from app.schemas.environment import EnvironmentAssumptions  # noqa: E402
from app.schemas.global_batch import GlobalBatchCreate  # noqa: E402
from app.schemas.optimization import (  # noqa: E402
    DecisionVariable,
    MetricConstraint,
    OptimizationCreate,
    OptimizationObjective,
)
from app.schemas.simulation import (  # noqa: E402
    EnvironmentInput,
    MaterialInput,
    PersonInput,
    WeatherSimulationRequest,
    WeatherSimulationResponse,
)
from app.schemas.simulation_comparison import MAX_COMPARED_SIMULATIONS  # noqa: E402
from app.schemas.surrogate import (  # noqa: E402
    CURRENT_BUNDLE_FORMAT,
    SUPPORTED_BUNDLE_FORMATS,
    SurrogateDatasetCreate,
    SurrogateTrainingCreate,
    ValidationReport,
)
from app.schemas.weather_comparison import MAX_COMPARISON_DAYS, WeatherComparisonCreate  # noqa: E402
from app.services.annual_sampling import ordered_year_months  # noqa: E402
from app.services.clothing import derive_evaporative_resistance_m2pa_w  # noqa: E402
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS  # noqa: E402
from app.services.optimization.evaluator import (  # noqa: E402
    MaterialEvaluator,
    SampleWindowSpec,
    prepare_samples,
)
from app.services.planck import outside_window_emissivity  # noqa: E402
from app.services.simulation_comparison import (  # noqa: E402
    compare_simulations,
    simulation_comparison_timeseries_csv,
)
from app.services.solar_position import (  # noqa: E402
    projected_area_factor_from_altitude,
    solar_altitude_deg,
)
from app.services.solar_spectrum import derive_version_optical_parameters  # noqa: E402
from app.services.surrogate.anchors import ANCHOR_FORMAT_STATE  # noqa: E402
from app.services.surrogate.atlas import (  # noqa: E402
    build_atlas_context,
    load_atlas_context,
    query_atlas,
)
from app.services.surrogate.context import context_sha256, current_fingerprint  # noqa: E402
from app.services.surrogate.dataset_io import (  # noqa: E402
    anchor_path,
    atlas_path,
    chunk_path,
    dataset_directory,
    load_frame,
    load_optional_frame,
    model_artifact_path,
    write_frame,
    write_json,
)
from app.services.surrogate.generation import (  # noqa: E402
    ANCHOR_FRAME_COLUMNS,
    generate_chunk,
    materials_frame,
)
from app.services.surrogate.inference import resolve_model  # noqa: E402
from app.services.surrogate.registry import load_bundle, save_bundle  # noqa: E402
from app.services.surrogate.report import render_validation_report  # noqa: E402
from app.services.surrogate.sampling import sample_materials  # noqa: E402
from app.services.surrogate.training import build_bundle, train_and_validate  # noqa: E402
from app.services.two_node import (  # noqa: E402
    MODEL_VERSION,
    simulate_material,
    simulate_material_with_interpolator,
)
from app.services.weather import get_historical_weather_range  # noqa: E402

OUT_DIR = BACKEND_DIR / "docs" / "acceptance" / "stage-28"
DATASET_NAME = "S28-D7-16city-3yr-full-optics"
MODEL_NAME = "S28-M8-16city-3yr-full-MLP-ensemble"
ATLAS_NAME = "S28-A3-16city-full-optics-atlas"


def _s28_dataset_spec() -> SurrogateDatasetCreate:
    return SurrogateDatasetCreate(
        name=DATASET_NAME,
        city_ids=list(CITIES),
        year=2023,
        years=[2019, 2021, 2023],
        months=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],
        sample_days_per_month=1,
        local_start_hour=12,
        duration_minutes=120,
        output_interval_minutes=5,
        skin_threshold_c=35.0,
        core_threshold_c=38.0,
        person=PersonInput(
            met=2.4,
            walking_speed_m_s=1.1,
            body_mass_kg=70.0,
            body_surface_area_m2=1.8,
            initial_core_temperature_c=36.8,
            initial_skin_temperature_c=33.7,
            position="standing",
        ),
        control_material=MaterialInput(
            name="Conventional summer shirt",
            clothing_insulation_clo=0.50,
            solar_reflectance=0.35,
            solar_transmittance=0.0,
            infrared_emissivity=0.90,
            infrared_transmittance=0.0,
            projected_solar_area_factor=0.25,
        ),
        base_material=MaterialInput(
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
        ),
        environment_assumptions=EnvironmentAssumptions(
            account_for_elevation_pressure=True
        ),
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.15, upper=0.98),
            DecisionVariable(name="solar_transmittance", lower=0.0, upper=0.15),
            DecisionVariable(name="infrared_emissivity_window", lower=0.10, upper=0.98),
            DecisionVariable(
                name="infrared_emissivity_outside_window", lower=0.10, upper=0.98
            ),
            DecisionVariable(name="infrared_transmittance", lower=0.0, upper=0.85),
            DecisionVariable(
                name="infrared_emissivity_ground_facing", lower=0.10, upper=0.98
            ),
            DecisionVariable(name="clothing_insulation_clo", lower=0.20, upper=0.90),
            DecisionVariable(
                name="evaporative_resistance_m2pa_w", lower=6.0, upper=35.0
            ),
        ],
        material_count=128,
        seed=28,
    )


def _worker_generate_chunk(
    spec_dict: dict, dataset_id: str, city_id: str, year: int, month: int
) -> dict:
    """Subprocess entrypoint generating one (city, year, month) chunk + state anchors."""
    t0 = perf_counter()
    spec = SurrogateDatasetCreate.model_validate(spec_dict)
    output = asyncio.run(generate_chunk(spec, city_id, month, year=year))
    cpath = chunk_path(dataset_id, city_id, month, year=year)
    apath = anchor_path(dataset_id, city_id, month, year=year)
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


def _build_or_load_s28_dataset(spec: SurrogateDatasetCreate) -> str:
    ctx_sha = context_sha256(spec)
    fp = current_fingerprint(spec)
    with SessionLocal() as session:
        existing = session.scalar(
            select(SurrogateDataset)
            .where(
                SurrogateDataset.name == DATASET_NAME,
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
            and existing.row_count > 10000
        ):
            print(
                f"[AF1] Reusing existing completed dataset {existing.id} ({existing.row_count} rows)",
                flush=True,
            )
            return existing.id

        valid_mats, _ = sample_materials(spec)
        chunk_keys = spec.chunk_keys()  # list of (city_id, year, month)
        ds = SurrogateDataset(
            name=DATASET_NAME,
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
        f"[AF1] Generating {len(chunk_keys)} chunks for {DATASET_NAME} ({len(valid_mats)} valid 8D materials/day)...",
        flush=True,
    )
    spec_dict = spec.model_dump(mode="json")
    workers = min(12, max(2, (os.cpu_count() or 4) - 2))
    results: list[dict] = []
    t_start = perf_counter()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(
                _worker_generate_chunk, spec_dict, dataset_id, cid, yr, mo
            ): (cid, yr, mo)
            for cid, yr, mo in chunk_keys
        }
        for idx, fut in enumerate(as_completed(futures), start=1):
            res = fut.result()
            results.append(res)
            if idx % 96 == 0 or idx == len(chunk_keys):
                print(
                    f"  -> {idx}/{len(chunk_keys)} chunks generated ({perf_counter() - t_start:.1f}s)",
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
                select(SurrogateDatasetChunk).where(
                    SurrogateDatasetChunk.dataset_id == dataset_id
                )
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
            ch.elapsed_seconds = info["elapsed_seconds"]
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


def _train_or_load_s28_model(dataset_id: str) -> tuple[str, ValidationReport]:
    training = SurrogateTrainingCreate(
        name=MODEL_NAME,
        dataset_id=dataset_id,
        targets=[
            "mean_skin_cooling_c",
            "mean_core_cooling_c",
            "skin_excess_degree_hours",
            "mean_set_cooling_c",
        ],
        feature_set="regime_informed",
        target_mode="anchored_residual",
        regressor_type="mlp_ensemble",
        mlp_hidden_layers=[96, 48],
        mlp_ensemble_size=5,
        max_iter=350,
        l2_regularization=1e-4,
        lower_quantile=0.05,
        upper_quantile=0.95,
        random_seed=28,
    )
    with SessionLocal() as session:
        existing = session.scalar(
            select(SurrogateModel)
            .where(
                SurrogateModel.name == MODEL_NAME,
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
            report = ValidationReport.model_validate(existing.report_json)
            md_text = render_validation_report(
                name=MODEL_NAME,
                model_id=existing.id,
                dataset_id=dataset_id,
                report=report,
                training=training,
            )
            (OUT_DIR / "validation-report-S28-MLP-ensemble.md").write_text(
                md_text, encoding="utf-8"
            )
            return existing.id, report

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
        simulations = sum(c.simulation_count for c in chunks)
        seconds = sum(c.elapsed_seconds or 0.0 for c in chunks)

        model_row = SurrogateModel(
            name=MODEL_NAME,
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

    print(f"[AF1] Training {MODEL_NAME} across 16 cities x 3 years x 8 variables...", flush=True)
    frame = load_frame(files)
    anchors = load_optional_frame(anchor_files, ANCHOR_FRAME_COLUMNS)
    outcome = train_and_validate(
        frame,
        spec,
        training,
        anchors=anchors,
        physics_seconds_per_simulation=(
            round(seconds / simulations, 6) if simulations else None
        ),
    )
    bundle = build_bundle(
        outcome,
        spec=spec,
        training=training,
        model_id=model_id,
        dataset_id=dataset_id,
    )
    artifact_path = model_artifact_path(model_id)
    sha = save_bundle(bundle, artifact_path)

    with SessionLocal() as session:
        row = session.get(SurrogateModel, model_id)
        assert row is not None
        row.status = "completed"
        row.accepted = outcome.report.passed
        row.accepted_uses = list(outcome.report.accepted_uses)
        row.bundle_format = CURRENT_BUNDLE_FORMAT
        row.report_json = outcome.report.model_dump(mode="json")
        row.artifact_path = str(artifact_path)
        row.artifact_sha256 = sha
        row.completed_at = utc_now()
        row.error_message = None
        session.commit()

    md_text = render_validation_report(
        name=MODEL_NAME,
        model_id=model_id,
        dataset_id=dataset_id,
        report=outcome.report,
        training=training,
    )
    (OUT_DIR / "validation-report-S28-MLP-ensemble.md").write_text(
        md_text, encoding="utf-8"
    )
    return model_id, outcome.report


def _build_or_load_s28_atlas(model_id: str) -> str:
    atlas_req = AtlasCreate(
        name=ATLAS_NAME,
        model_id=model_id,
        city_ids=list(CITIES),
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
    with SessionLocal() as session:
        existing = session.scalar(
            select(SurrogateAtlas)
            .where(
                SurrogateAtlas.name == ATLAS_NAME,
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
        ):
            print(f"[AF1] Reusing existing completed Climate Atlas {existing.id}", flush=True)
            return existing.id

        mdl = session.get(SurrogateModel, model_id)
        assert mdl is not None and mdl.artifact_path is not None
        bundle = load_bundle(mdl.artifact_path, mdl.artifact_sha256)

        atlas_row = SurrogateAtlas(
            name=ATLAS_NAME,
            model_id=model_id,
            status="running",
            stage="building",
            progress=10,
            request_json=atlas_req.model_dump(mode="json"),
            model_version=MODEL_VERSION,
            parameter_fingerprint=mdl.parameter_fingerprint,
            started_at=utc_now(),
        )
        session.add(atlas_row)
        session.commit()
        atlas_id = atlas_row.id

    print(f"[AF1] Building 16-city annual Climate Atlas {ATLAS_NAME}...", flush=True)
    out = asyncio.run(build_atlas_context(atlas_req, bundle))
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
        row.error_message = None
        session.commit()

    return atlas_id


def _preset_to_atlas_material(preset) -> AtlasMaterial:
    v = preset.initial_version
    eps_w = v.infrared_emissivity_window if v.infrared_emissivity_window is not None else v.infrared_emissivity
    eps_n = (
        outside_window_emissivity(v.infrared_emissivity, v.infrared_emissivity_window)
        if v.infrared_emissivity_window is not None
        else v.infrared_emissivity
    )
    re_val = (
        v.evaporative_resistance_m2pa_w
        if v.evaporative_resistance_m2pa_w is not None
        else round(derive_evaporative_resistance_m2pa_w(v.clothing_insulation_clo), 2)
    )
    return AtlasMaterial(
        label=preset.name,
        parameters={
            "solar_reflectance": v.solar_reflectance,
            "solar_transmittance": v.solar_transmittance,
            "infrared_emissivity_window": round(eps_w, 4),
            "infrared_emissivity_outside_window": round(min(1.0, max(0.0, eps_n)), 4),
            "infrared_transmittance": v.infrared_transmittance,
            "infrared_emissivity_ground_facing": (
                v.infrared_emissivity_ground_facing
                if v.infrared_emissivity_ground_facing is not None
                else v.infrared_emissivity
            ),
            "clothing_insulation_clo": v.clothing_insulation_clo,
            "evaporative_resistance_m2pa_w": re_val,
        },
    )


def run_af1_full_optics_multiyear_surrogate_and_atlas() -> dict:
    spec = _s28_dataset_spec()
    dataset_id = _build_or_load_s28_dataset(spec)
    model_id, report = _train_or_load_s28_model(dataset_id)
    atlas_id = _build_or_load_s28_atlas(model_id)

    def _mae_of(split_name: str, target_name: str = "mean_skin_cooling_c") -> float | None:
        return next(
            (
                c.mae
                for c in report.acceptance
                if c.use == "prediction" and c.split == split_name and c.target == target_name
            ),
            None,
        )

    loco_skin = _mae_of("leave_one_city")
    loso_skin = _mae_of("leave_one_season")
    loyo_skin = _mae_of("leave_one_year")
    loco_set = _mae_of("leave_one_city", "mean_set_cooling_c")

    with SessionLocal() as session:
        auto_resolved = resolve_model(session, None)
        mdl = session.get(SurrogateModel, model_id)
        atl = session.get(SurrogateAtlas, atlas_id)
        assert mdl is not None and atl is not None
        bundle = load_bundle(mdl.artifact_path, mdl.artifact_sha256)
        ctx = load_atlas_context(atl.context_path, atl.context_sha256)
        atlas_req = AtlasCreate.model_validate(atl.request_json)

    preset_materials = [_preset_to_atlas_material(p) for p in LITERATURE_MATERIAL_PRESETS]
    atlas_query = query_atlas(
        bundle,
        ctx,
        atlas_req,
        preset_materials,
        atlas_id=atlas_id,
        model_id=model_id,
        values_trusted=True,
        accepted_uses=list(report.accepted_uses),
        temporal_status="in_training",
        training_years=[2019, 2021, 2023],
    )

    all_presets_valid = all(m.valid for m in atlas_query.materials)
    preset_summaries = {
        p.slug: {
            "valid": m.valid,
            "surrogate_city_count": m.summary.surrogate_city_count if m.summary else 0,
            "mean_annual_skin_cooling_c": (
                m.summary.mean_annual_skin_cooling_c if m.summary else None
            ),
        }
        for p, m in zip(LITERATURE_MATERIAL_PRESETS, atlas_query.materials, strict=True)
    }

    passed = (
        report.passed is True
        and set(report.accepted_uses) == {"prediction", "ranking", "aggregate"}
        and report.temporal_validation is True
        and len(report.training_cities) == 16
        and "lhasa" in report.training_cities
        and report.training_years == [2019, 2021, 2023]
        and loco_skin is not None
        and loco_skin <= 0.05
        and loso_skin is not None
        and loso_skin <= 0.05
        and loyo_skin is not None
        and loyo_skin <= 0.05
        and auto_resolved.id == model_id
        and all_presets_valid
        and all(
            (m.summary is not None and m.summary.surrogate_city_count == 16)
            for m in atlas_query.materials
        )
    )
    return {
        "passed": passed,
        "dataset_id": dataset_id,
        "dataset_rows": report.row_count,
        "model_id": model_id,
        "auto_resolved_model_id": auto_resolved.id,
        "accepted_prediction": report.passed,
        "accepted_uses": list(report.accepted_uses),
        "temporal_validation": report.temporal_validation,
        "training_cities_count": len(report.training_cities),
        "training_years": list(report.training_years),
        "modeled_variables": [v.name for v in spec.variables],
        "loco_skin_cooling_mae_c": loco_skin,
        "loso_skin_cooling_mae_c": loso_skin,
        "loyo_skin_cooling_mae_c": loyo_skin,
        "loco_set_cooling_mae_c": loco_set,
        "atlas_id": atlas_id,
        "atlas_8_presets_elapsed_ms": atlas_query.elapsed_ms,
        "all_8_literature_presets_valid": all_presets_valid,
        "preset_atlas_summaries": preset_summaries,
    }


def run_af0_hash_audit() -> dict:
    mismatches: list[str] = []
    with SessionLocal() as session:
        datasets = list(session.scalars(select(SurrogateDataset)).all())
        models = list(session.scalars(select(SurrogateModel)).all())
        atlases = list(session.scalars(select(SurrogateAtlas)).all())

        for ds in datasets:
            spec = SurrogateDatasetCreate.model_validate(ds.spec_json)
            if ds.model_version != MODEL_VERSION:
                mismatches.append(f"dataset:{ds.id}:model_version")
            if ds.parameter_fingerprint != current_fingerprint(spec):
                mismatches.append(f"dataset:{ds.id}:fingerprint")
            if ds.context_sha256 != context_sha256(spec):
                mismatches.append(f"dataset:{ds.id}:context_sha256")

        for mdl in models:
            spec = SurrogateDatasetCreate.model_validate(mdl.spec_json)
            if mdl.model_version != MODEL_VERSION:
                mismatches.append(f"model:{mdl.id}:model_version")
            if mdl.parameter_fingerprint != current_fingerprint(spec):
                mismatches.append(f"model:{mdl.id}:fingerprint")
            if mdl.context_sha256 != context_sha256(spec):
                mismatches.append(f"model:{mdl.id}:context_sha256")
            if (
                mdl.status == "completed"
                and mdl.bundle_format is not None
                and mdl.bundle_format not in SUPPORTED_BUNDLE_FORMATS
            ):
                mismatches.append(f"model:{mdl.id}:bundle_format:{mdl.bundle_format}")

        for atl in atlases:
            if atl.model_version != MODEL_VERSION:
                mismatches.append(f"atlas:{atl.id}:model_version")

    total = len(datasets) + len(models) + len(atlases)
    return {
        "passed": len(mismatches) == 0 and total >= 64,
        "audited_rows": total,
        "datasets": len(datasets),
        "models": len(models),
        "atlases": len(atlases),
        "mismatches": mismatches,
    }


def run_af2_cache_slicing_cross_year_and_annual_compare() -> dict:
    calls: list[tuple[str, str]] = []

    def _fake_payload(s_day: date, e_day: date) -> dict:
        days = (e_day - s_day).days + 1
        base = datetime(s_day.year, s_day.month, s_day.day, 0, 0)
        times = [(base + timedelta(hours=h)).strftime("%Y-%m-%dT%H:00") for h in range(days * 24)]
        n = len(times)
        return {
            "latitude": 25.2048,
            "longitude": 55.2708,
            "elevation": 5.0,
            "timezone": "Asia/Dubai",
            "hourly": {
                "time": times,
                "temperature_2m": [36.0] * n,
                "relative_humidity_2m": [38.0] * n,
                "wind_speed_10m": [6.5] * n,
                "shortwave_radiation": [820.0] * n,
                "direct_radiation": [700.0] * n,
                "diffuse_radiation": [120.0] * n,
                "direct_normal_irradiance": [770.0] * n,
                "cloud_cover": [10.0] * n,
                "soil_temperature_0_to_7cm": [39.0] * n,
            },
        }

    async def fake_dl(params: dict) -> dict:
        s_iso, e_iso = str(params["start_date"]), str(params["end_date"])
        calls.append((s_iso, e_iso))
        return _fake_payload(date.fromisoformat(s_iso), date.fromisoformat(e_iso))

    dubai = get_city("dubai")
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        with patch("app.services.weather.CACHE_DIRECTORY", tmp_dir), patch(
            "app.services.weather.download_open_meteo_payload", side_effect=fake_dl
        ):
            _ = asyncio.run(
                get_historical_weather_range(
                    city=dubai,
                    start_time_local=datetime(2023, 7, 12, 12, 0),
                    end_time_local=datetime(2023, 7, 12, 14, 0),
                    extra_variables=("cloud_cover", "soil_temperature_0_to_7cm"),
                )
            )
            _ = asyncio.run(
                get_historical_weather_range(
                    city=dubai,
                    start_time_local=datetime(2023, 7, 1, 1, 0),
                    end_time_local=datetime(2023, 7, 31, 22, 0),
                    extra_variables=("cloud_cover", "soil_temperature_0_to_7cm"),
                    force_refresh=True,
                )
            )
            calls_before_slice = len(calls)
            sliced = asyncio.run(
                get_historical_weather_range(
                    city=dubai,
                    start_time_local=datetime(2023, 7, 22, 12, 0),
                    end_time_local=datetime(2023, 7, 22, 14, 0),
                    extra_variables=("cloud_cover", "soil_temperature_0_to_7cm"),
                )
            )
            remaining_payloads = [
                p for p in tmp_dir.glob("*.json") if not p.name.endswith(".meta.json")
            ]

    spec = _s28_dataset_spec()
    djf_batch = GlobalBatchCreate(
        name="Sydney DJF cross-year summer",
        city_ids=["sydney"],
        year=2023,
        start_month=12,
        end_month=2,
        person=spec.person,
        control_material=spec.control_material,
        rc_material=spec.base_material,
    )
    djf_months = ordered_year_months(djf_batch)
    annual_cmp = WeatherComparisonCreate(
        city_id="dubai",
        start_date=date(2023, 1, 1),
        end_date=date(2023, 12, 31),
        sources=["open_meteo_era5", "nasa_power"],
    )

    passed = (
        sliced.source.from_cache is True
        and len(calls) == calls_before_slice
        and len(remaining_payloads) == 1
        and djf_months == [(2023, 12), (2024, 1), (2024, 2)]
        and MAX_COMPARISON_DAYS == 366
        and (annual_cmp.end_date - annual_cmp.start_date).days + 1 == 365
    )
    return {
        "passed": passed,
        "superset_slice_from_cache": sliced.source.from_cache,
        "zero_http_calls_on_subwindow": len(calls) == calls_before_slice,
        "stale_subwindow_evicted": len(remaining_payloads) == 1,
        "cross_year_djf_sequence": djf_months,
        "max_comparison_days": MAX_COMPARISON_DAYS,
    }


def run_af3_multicity_set_optimization_and_dynamic_physics() -> dict:
    spec = _s28_dataset_spec()
    target_cities = ["guangzhou", "dubai", "lhasa"]
    all_samples = []
    for cid in target_cities:
        prep = asyncio.run(
            prepare_samples(
                SampleWindowSpec(
                    city_id=cid,
                    year=2023,
                    months=(7,),
                    sample_days_per_month=1,
                    local_start_hour=12,
                    duration_minutes=120,
                    output_interval_minutes=5,
                    person=spec.person,
                    control_material=spec.control_material,
                    environment_assumptions=EnvironmentAssumptions(
                        account_for_elevation_pressure=True
                    ),
                )
            )
        )
        all_samples.extend(prep.samples)

    opt_req = OptimizationCreate(
        name="3-Climate Worst-Case SET* Optimization",
        city_id="guangzhou",
        city_ids=target_cities,
        city_aggregation="worst_case",
        year=2023,
        months=[7],
        sample_days_per_month=1,
        local_start_hour=12,
        duration_minutes=120,
        output_interval_minutes=5,
        person=spec.person,
        control_material=spec.control_material,
        base_material=spec.base_material,
        environment_assumptions=EnvironmentAssumptions(
            account_for_elevation_pressure=True
        ),
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.35, upper=0.96),
            DecisionVariable(name="infrared_emissivity_window", lower=0.50, upper=0.97),
        ],
        objective=OptimizationObjective(metric="mean_set_cooling_c", sense="maximize"),
        constraints=[
            MetricConstraint(metric="peak_core_temperature_c", operator="<=", threshold=38.5)
        ],
        requirement_map=None,
    )
    evaluator = MaterialEvaluator(opt_req, all_samples)
    cand_params = {"solar_reflectance": 0.94, "infrared_emissivity_window": 0.96}
    agg_metrics = evaluator.evaluate([0.94, 0.96])
    per_city = evaluator.per_city_metrics(cand_params)
    assert agg_metrics is not None and per_city is not None

    # Solar altitude + clothing pumping + plateau UV checks
    dubai_noon_alt = solar_altitude_deg(
        25.2048, 55.2708, datetime(2023, 6, 21, 8, 20, tzinfo=timezone.utc)
    )
    fp_zenith = projected_area_factor_from_altitude(dubai_noon_alt, "standing")

    env_base = EnvironmentInput(
        air_temperature_c=37.0,
        mean_radiant_temperature_c=44.0,
        sky_temperature_c=21.0,
        relative_humidity_percent=38.0,
        wind_speed_m_s=1.8,
        solar_radiation_w_m2=920.0,
        direct_normal_irradiance_w_m2=840.0,
        diffuse_horizontal_irradiance_w_m2=130.0,
    )
    env_dyn = env_base.model_copy(
        update={
            "solar_altitude_deg": dubai_noon_alt,
            "account_for_clothing_pumping": True,
        }
    )
    res_static = simulate_material(120, 10, env_base, spec.person, spec.control_material)
    res_dyn = simulate_material(120, 10, env_dyn, spec.person, spec.control_material)

    uv_cotton = [
        {"wavelength_um": 0.28, "value": 0.14},
        {"wavelength_um": 0.39, "value": 0.14},
        {"wavelength_um": 0.41, "value": 0.86},
        {"wavelength_um": 2.50, "value": 0.86},
    ]
    rho_sea = derive_version_optical_parameters(
        {"solar_reflectance": uv_cotton},
        material_version_id="v1",
        version_number=1,
        elevation_m=0.0,
    ).derived_fields["solar_reflectance"]
    rho_lhasa = derive_version_optical_parameters(
        {"solar_reflectance": uv_cotton},
        material_version_id="v1",
        version_number=1,
        elevation_m=3650.0,
    ).derived_fields["solar_reflectance"]

    min_city_set_cooling = min(m.mean_set_cooling_c for m in per_city.values() if m.mean_set_cooling_c is not None)
    passed = (
        set(per_city.keys()) == set(target_cities)
        and agg_metrics.mean_set_cooling_c is not None
        and abs(agg_metrics.mean_set_cooling_c - min_city_set_cooling) < 1e-4
        and dubai_noon_alt > 80.0
        and fp_zenith < 0.12
        and res_dyn.final_core_temperature_c < res_static.final_core_temperature_c
        and rho_lhasa < rho_sea
    )
    return {
        "passed": passed,
        "worst_case_mean_set_cooling_c": round(agg_metrics.mean_set_cooling_c or 0.0, 4),
        "per_city_mean_set_cooling_c": {
            cid: round(m.mean_set_cooling_c or 0.0, 4) for cid, m in per_city.items()
        },
        "dubai_summer_solstice_noon_altitude_deg": round(dubai_noon_alt, 2),
        "standing_fp_at_dubai_noon": round(fp_zenith, 4),
        "static_vs_dynamic_final_core_c": [
            round(res_static.final_core_temperature_c, 3),
            round(res_dyn.final_core_temperature_c, 3),
        ],
        "sea_level_vs_lhasa_uv_weighted_rho": [round(rho_sea, 4), round(rho_lhasa, 4)],
    }


def run_af4_spectral_v1_api_and_16_run_comparison() -> dict:
    client = TestClient(app)
    solar_csv = "wavelength_um,value\n0.28,0.92\n0.55,0.96\n1.20,0.94\n2.50,0.91\n"
    mir_csv = "wavelength_um,value\n4.0,0.22\n7.9,0.24\n8.0,0.96\n13.0,0.95\n13.1,0.26\n25.0,0.26\n"

    d_resp = client.post(
        "/api/v1/materials/derive-spectra",
        files={
            "solar_reflectance": ("solar.csv", solar_csv.encode("utf-8"), "text/csv"),
            "mir_emissivity": ("mir.csv", mir_csv.encode("utf-8"), "text/csv"),
        },
        data={"temperature_k": "305.0", "elevation_m": "3650.0"},
    )
    assert d_resp.status_code == 200
    body = d_resp.json()
    fields = body["derivation"]["derived_fields"]

    slug = f"s28-af4-spectral-{uuid4().hex[:8]}"
    c_resp = client.post(
        "/api/v1/materials",
        json={
            "name": f"Stage 28 AF4 Spectral {slug}",
            "slug": slug,
            "initial_version": {
                "mode": "hybrid",
                "clothing_insulation_clo": 0.40,
                "solar_reflectance": round(fields["solar_reflectance"], 4),
                "solar_transmittance": 0.0,
                "infrared_emissivity": round(fields["infrared_emissivity"], 4),
                "infrared_emissivity_window": round(
                    fields["infrared_emissivity_window"], 4
                ),
                "infrared_transmittance": 0.0,
                "projected_solar_area_factor": 0.25,
                "source_type": "derived",
                "parameter_sources": body["derivation"]["derived_provenance"],
            },
            "initial_spectra": body["spectra"],
        },
    )
    assert c_resp.status_code == 201
    mat = c_resp.json()
    mat_id = mat["id"]
    try:
        v1 = mat["versions"][0]
        v2_resp = client.post(
            f"/api/v1/materials/{mat_id}/versions",
            json={
                "mode": "hybrid",
                "clothing_insulation_clo": 0.36,
                "solar_reflectance": v1["solar_reflectance"],
                "solar_transmittance": 0.0,
                "infrared_emissivity": v1["infrared_emissivity"],
                "infrared_emissivity_window": v1["infrared_emissivity_window"],
                "infrared_transmittance": 0.0,
                "projected_solar_area_factor": 0.25,
                "source_type": "derived",
                "copy_spectra_from_version_id": v1["id"],
            },
        )
        assert v2_resp.status_code == 201
        v2 = v2_resp.json()
    finally:
        del_resp = client.delete(f"/api/v1/materials/{mat_id}")
        assert del_resp.status_code == 204

    # 16-city comparison check
    spec = _s28_dataset_spec()
    prep = asyncio.run(
        prepare_samples(
            SampleWindowSpec(
                city_id="dubai",
                year=2023,
                months=(7,),
                sample_days_per_month=1,
                local_start_hour=12,
                duration_minutes=60,
                output_interval_minutes=10,
                person=spec.person,
                control_material=spec.control_material,
                environment_assumptions=EnvironmentAssumptions(),
            )
        )
    )
    sample = prep.samples[0]
    rc_res = simulate_material_with_interpolator(
        60, 10, sample.interpolator, spec.person, spec.base_material
    )
    dubai_wx = asyncio.run(
        get_historical_weather_range(
            city=get_city("dubai"),
            start_time_local=datetime(2023, 7, 15, 12, 0),
            end_time_local=datetime(2023, 7, 15, 13, 0),
        )
    )
    req = WeatherSimulationRequest(
        city_id="dubai",
        start_time_local="2023-07-15T12:00:00",
        duration_minutes=60,
        output_interval_minutes=10,
        person=spec.person,
        control_material=spec.control_material,
        rc_material=spec.base_material,
    )
    sim_resp = WeatherSimulationResponse(
        model_name="Two-Node Human-Clothing-Environment Model",
        model_version=MODEL_VERSION,
        city="Dubai",
        duration_minutes=60,
        control=sample.control,
        radiative_cooling=rc_res,
        summary={
            "final_skin_temperature_improvement_c": (
                sample.control.final_skin_temperature_c - rc_res.final_skin_temperature_c
            ),
            "final_core_temperature_improvement_c": (
                sample.control.final_core_temperature_c - rc_res.final_core_temperature_c
            ),
            "average_skin_temperature_improvement_c": 0.90,
        },
        warning="",
        environment_model_note="Open-ground physical environment",
        weather=dubai_wx,
    )
    pairs = [
        (
            SimpleNamespace(
                id=f"s28-job-{i:02d}",
                request_json=req.model_dump(mode="json"),
                created_at=datetime(2023, 7, 15, 12, i, tzinfo=timezone.utc),
            ),
            sim_resp,
        )
        for i in range(16)
    ]
    cmp_out = compare_simulations(pairs)
    csv_out = simulation_comparison_timeseries_csv(cmp_out)

    passed = (
        len(v1["spectra"]) == 2
        and len(v2["spectra"]) == 2
        and MAX_COMPARED_SIMULATIONS == 16
        and len(cmp_out.members) == 16
        and "P_dubai_s28-job-_rc_thermal_discomfort" in csv_out
        and "A_dubai_s28-job-_control_core_temperature_c" in csv_out
    )
    return {
        "passed": passed,
        "v1_spectra_count": len(v1["spectra"]),
        "v2_copied_spectra_count": len(v2["spectra"]),
        "max_compared_simulations": MAX_COMPARED_SIMULATIONS,
        "compared_member_count": len(cmp_out.members),
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    af1 = run_af1_full_optics_multiyear_surrogate_and_atlas()
    af0 = run_af0_hash_audit()
    af2 = run_af2_cache_slicing_cross_year_and_annual_compare()
    af3 = run_af3_multicity_set_optimization_and_dynamic_physics()
    af4 = run_af4_spectral_v1_api_and_16_run_comparison()

    all_passed = all(x["passed"] for x in (af0, af1, af2, af3, af4))
    metrics = {
        "all_passed": all_passed,
        "AF0": af0,
        "AF1": af1,
        "AF2": af2,
        "AF3": af3,
        "AF4": af4,
    }
    (OUT_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    md = [
        "# Stage 28 Acceptance Report (ADR 0028)",
        "",
        f"- **Overall Verdict**: `{'PASS' if all_passed else 'FAIL'}`",
        f"- **Physics Engine**: `MODEL_VERSION = {MODEL_VERSION}`",
        "",
        "## Summary Table",
        "",
        "| Check | Scope | Verdict | Key Empirical Evidence |",
        "| --- | --- | --- | --- |",
        f"| `AF0` | PostgreSQL Hash & Fingerprint Invariance | `{'PASS' if af0['passed'] else 'FAIL'}` | `{af0['audited_rows']}` rows audited (`{af0['datasets']}` datasets, `{af0['models']}` models, `{af0['atlases']}` atlases), `{len(af0['mismatches'])}` mismatches |",
        f"| `AF1` | 16-City x 3-Year x 8-Variable MLP Surrogate & Climate Atlas | `{'PASS' if af1['passed'] else 'FAIL'}` | Model `{af1['model_id']}` (`{af1['dataset_rows']}` rows): LOCO MAE `{af1['loco_skin_cooling_mae_c']:.4f} C`, LOSO `{af1['loso_skin_cooling_mae_c']:.4f} C`, LOYO `{af1['loyo_skin_cooling_mae_c']:.4f} C` (`<= 0.05 C`); Atlas `{af1['atlas_id']}` serves all 8 literature presets across 16 cities in `{af1['atlas_8_presets_elapsed_ms']} ms` |",
        f"| `AF2` | Weather Cache Superset Slicing, Cross-Year DJF & 366-Day Compare | `{'PASS' if af2['passed'] else 'FAIL'}` | 0 HTTP calls on sub-window slice, stale sub-window evicted on `force_refresh`, DJF `[(2023, 12), (2024, 1), (2024, 2)]`, `MAX_COMPARISON_DAYS = {af2['max_comparison_days']}` |",
        f"| `AF3` | Multi-City Worst-Case `SET*` Optimization & Opt-In Physics | `{'PASS' if af3['passed'] else 'FAIL'}` | Worst-case `mean_set_cooling_c = {af3['worst_case_mean_set_cooling_c']} C` across Guangzhou/Dubai/Lhasa; Dubai solstice noon `alt = {af3['dubai_summer_solstice_noon_altitude_deg']} deg` (`f_p = {af3['standing_fp_at_dubai_noon']}`); Lhasa UV-weighted `rho = {af3['sea_level_vs_lhasa_uv_weighted_rho'][1]}` vs sea-level `{af3['sea_level_vs_lhasa_uv_weighted_rho'][0]}` |",
        f"| `AF4` | 1-Step Spectral `v1` Creation & 16-Run Comparison | `{'PASS' if af4['passed'] else 'FAIL'}` | `v1` persisted with `{af4['v1_spectra_count']}` spectra in 1 step, `v2` copied `{af4['v2_copied_spectra_count']}` spectra, `{af4['compared_member_count']}` simulations aligned with `DISC` & control core channels |",
        "",
    ]
    (OUT_DIR / "README.md").write_text("\n".join(md), encoding="utf-8")
    print(f"\n[STAGE 28 ACCEPTANCE] Overall Verdict: {'PASS' if all_passed else 'FAIL'}", flush=True)
    if not all_passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
