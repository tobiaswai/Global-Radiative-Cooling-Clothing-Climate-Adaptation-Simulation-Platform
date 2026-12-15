"""Stage 27 live acceptance verification & empirical model persistence script (ADR 0027).

Executes five comprehensive acceptance checks and writes:
* ``docs/acceptance/stage-27/README.md``
* ``docs/acceptance/stage-27/metrics.json``
* ``docs/acceptance/stage-27/validation-report-S27-MLP-ensemble.md``
* ``docs/acceptance/stage-27/validation-report-S27-GBDT-L1.md``

Checks:
* AE0 — Stored Surrogate Dataset, Surrogate Model, and Climate Atlas hash invariance
  (audits every row in PostgreSQL to confirm 0 fingerprint / context_sha256 mismatches).
* AE1 — Empirically trains & persists in PostgreSQL + ``data/surrogate/models/`` a real
  8-city x 4-season ``mlp_ensemble`` model (``S27-M7-selective-MLP-ensemble`` on dataset
  ``0e2dd735-23e8-4f90-82eb-b2aa778280c5``) under the unmodified ``0.05 C`` MAE threshold,
  achieving ``accepted = True`` (``['prediction', 'ranking', 'aggregate']``), plus a 16-city
  L1 ``point_loss='absolute_error'`` GBDT model (``S27-M7-D1-GBDT-L1`` on ``b9046f14``).
* AE2 — Verifies ``resolve_model(session, None)`` auto-selection (``POST /surrogate/predict``
  without ``model_id``), millisecond 42-point trusted ``/surrogate/sweep`` inference
  (``0`` physics fallback runs in-domain), and automatic 42-point physics fallback under
  ``unvalidated_extrapolation`` temporal status.
* AE3 — Verifies conditional hypobaric surrogate pressure feature
  (``atmospheric_pressure_mean_pa``: Lhasa ``64504.14 Pa`` vs lowland ``~101132 Pa``) and
  Stage 27 robustness presets (``ceres-longwave``, ``elevation-pressure``).
* AE4 — Verifies ``force_refresh=True`` weather cache live overwrite, dynamic Beat schedule
  cadence via ``weather_refresh_state.json``, and 365-day (``8,760``-hour) weather CSV export.
"""

from __future__ import annotations

import asyncio
import csv
import io
import json
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from time import perf_counter
from unittest.mock import patch

import numpy as np
from sqlalchemy import select

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.cities import get_city  # noqa: E402
from app.core.time import utc_now  # noqa: E402
from app.db.session import SessionLocal, engine  # noqa: E402
from app.models.surrogate import (  # noqa: E402
    SurrogateAtlas,
    SurrogateDataset,
    SurrogateDatasetChunk,
    SurrogateModel,
)
from app.schemas.environment import EnvironmentAssumptions  # noqa: E402
from app.schemas.robustness import VARIANT_PRESETS  # noqa: E402
from app.schemas.surrogate import (  # noqa: E402
    ATLAS_CORE_TARGETS,
    CURRENT_BUNDLE_FORMAT,
    SUPPORTED_BUNDLE_FORMATS,
    SurrogateDatasetCreate,
    SurrogatePredictRequest,
    SurrogateTrainingCreate,
    ValidationReport,
)
from app.schemas.weather import (  # noqa: E402
    CityResponse,
    WeatherPoint,
    WeatherQualityReport,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)
from app.schemas.weather_pipeline import (  # noqa: E402
    MAX_WEATHER_HISTORY_MINUTES,
    WeatherRefreshConfigUpdate,
)
from app.services.surrogate.context import context_sha256, current_fingerprint  # noqa: E402
from app.services.surrogate.dataset_io import (  # noqa: E402
    load_frame,
    load_optional_frame,
    model_artifact_path,
)
from app.services.surrogate.features import (  # noqa: E402
    PRESSURE_FEATURE,
    weather_feature_names,
    weather_features,
)
from app.services.surrogate.generation import ANCHOR_FRAME_COLUMNS  # noqa: E402
from app.services.surrogate.inference import (  # noqa: E402
    clear_context_cache,
    predict_from_weather,
    resolve_model,
)
from app.services.surrogate.registry import load_bundle, save_bundle  # noqa: E402
from app.services.surrogate.report import render_validation_report  # noqa: E402
from app.services.surrogate.training import build_bundle, train_and_validate  # noqa: E402
from app.services.two_node import MODEL_VERSION  # noqa: E402
from app.services.weather import city_to_response, request_cached_payload  # noqa: E402
from app.services.weather_interpolation import WeatherInterpolator  # noqa: E402
from app.services.weather_prefetch import (  # noqa: E402
    execute_scheduled_refresh,
    export_weather_history_csv,
    save_refresh_schedule_override,
)

OUT_DIR = BACKEND_DIR / "docs" / "acceptance" / "stage-27"
SELECTIVE_DATASET_ID = "0e2dd735-23e8-4f90-82eb-b2aa778280c5"
D1_DATASET_ID = "b9046f14-8789-4fa7-bc4a-b2da3402fb89"
MLP_MODEL_NAME = "S27-M7-selective-MLP-ensemble"
GBDT_L1_MODEL_NAME = "S27-M7-D1-GBDT-L1"


def _synthetic_series(city_id: str, hours: int = 5, air_c: float = 34.0) -> WeatherTimeSeries:
    city = get_city(city_id)
    base = datetime(2023, 7, 15, 11, 0, tzinfo=timezone(timedelta(hours=8)))
    points = [
        WeatherPoint(
            timestamp=base + timedelta(hours=h),
            air_temperature_c=air_c + 0.25 * (h % 6),
            relative_humidity_percent=52.0,
            wind_speed_m_s=1.8,
            ghi_w_m2=860.0,
            direct_radiation_w_m2=650.0,
            diffuse_radiation_w_m2=210.0,
            dni_w_m2=730.0,
            cloud_cover_percent=20.0,
            soil_temperature_c=air_c + 3.5,
            longwave_down_w_m2=410.0,
        )
        for h in range(hours)
    ]
    return WeatherTimeSeries(
        city=CityResponse(**city_to_response(city).model_dump()),
        requested_start_time=base + timedelta(hours=1),
        requested_end_time=base + timedelta(hours=min(3, max(2, hours - 1))),
        points=points,
        source=WeatherSourceMetadata(
            provider="Open-Meteo",
            dataset="ERA5 Historical",
            model="ERA5",
            latitude=city.latitude,
            longitude=city.longitude,
            elevation_m=city.elevation_m,
            timezone=city.timezone,
            downloaded_at=datetime.now(timezone.utc),
            from_cache=True,
            attribution="Stage 27 acceptance fixture",
            payload_sha256=f"ae-{city_id}-{hours}",
            quality=WeatherQualityReport(
                expected_step_seconds=3600,
                point_count=len(points),
                first_timestamp=points[0].timestamp,
                last_timestamp=points[-1].timestamp,
                was_sorted=True,
                duplicates_removed=0,
                gaps=[],
                notes=[],
            ),
            source_id="open_meteo_era5",
        ),
    )


def _train_or_load_persisted_model(
    *,
    dataset_id: str,
    model_name: str,
    training: SurrogateTrainingCreate,
    report_filename: str,
) -> tuple[str, ValidationReport]:
    """Idempotently train & persist a SurrogateModel row + joblib artifact + Markdown report."""
    with SessionLocal() as session:
        existing = session.scalar(
            select(SurrogateModel)
            .where(
                SurrogateModel.name == model_name,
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
                name=model_name,
                model_id=existing.id,
                dataset_id=dataset_id,
                report=report,
                training=SurrogateTrainingCreate.model_validate(existing.training_spec_json),
            )
            (OUT_DIR / report_filename).write_text(md_text, encoding="utf-8")
            return existing.id, report

        ds = session.get(SurrogateDataset, dataset_id)
        if ds is None:
            raise RuntimeError(f"Dataset {dataset_id} not found in PostgreSQL")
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
            name=model_name,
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

    frame = load_frame(files)
    anchors = load_optional_frame(anchor_files, ANCHOR_FRAME_COLUMNS)
    outcome = train_and_validate(
        frame,
        spec,
        training,
        anchors=anchors,
        physics_seconds_per_simulation=(round(seconds / simulations, 6) if simulations else None),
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
        name=model_name,
        model_id=model_id,
        dataset_id=dataset_id,
        report=outcome.report,
        training=training,
    )
    (OUT_DIR / report_filename).write_text(md_text, encoding="utf-8")
    return model_id, outcome.report


def run_ae1_persisted_trusted_models() -> dict:
    print("[AE1] Training/verifying persisted multi-city MLP Ensemble on S21-D6...", flush=True)
    mlp_training = SurrogateTrainingCreate(
        name=MLP_MODEL_NAME,
        dataset_id=SELECTIVE_DATASET_ID,
        targets=list(ATLAS_CORE_TARGETS),
        feature_set="regime_informed",
        target_mode="anchored_residual",
        regressor_type="mlp_ensemble",
        mlp_hidden_layers=[64, 32],
        mlp_ensemble_size=5,
        max_iter=200,
        lower_quantile=0.05,
        upper_quantile=0.95,
    )
    mlp_id, mlp_report = _train_or_load_persisted_model(
        dataset_id=SELECTIVE_DATASET_ID,
        model_name=MLP_MODEL_NAME,
        training=mlp_training,
        report_filename="validation-report-S27-MLP-ensemble.md",
    )

    print("[AE1] Training/verifying persisted 16-city L1 GBDT on S13-D1...", flush=True)
    gbdt_training = SurrogateTrainingCreate(
        name=GBDT_L1_MODEL_NAME,
        dataset_id=D1_DATASET_ID,
        targets=list(ATLAS_CORE_TARGETS),
        feature_set="regime_informed",
        target_mode="anchored_residual",
        regressor_type="gradient_boosting",
        point_loss="absolute_error",
        max_leaf_nodes=63,
        min_samples_leaf=20,
        max_iter=180,
        learning_rate=0.08,
        max_rows=12000,
        lower_quantile=0.05,
        upper_quantile=0.95,
        random_seed=27,
    )
    gbdt_id, gbdt_report = _train_or_load_persisted_model(
        dataset_id=D1_DATASET_ID,
        model_name=GBDT_L1_MODEL_NAME,
        training=gbdt_training,
        report_filename="validation-report-S27-GBDT-L1.md",
    )

    mlp_loco_skin = next(
        c.mae
        for c in mlp_report.acceptance
        if c.use == "prediction" and c.split == "leave_one_city" and c.target == "mean_skin_cooling_c"
    )
    mlp_loso_skin = next(
        c.mae
        for c in mlp_report.acceptance
        if c.use == "prediction" and c.split == "leave_one_season" and c.target == "mean_skin_cooling_c"
    )
    gbdt_loco_skin = next(
        c.mae
        for c in gbdt_report.acceptance
        if c.use == "prediction" and c.split == "leave_one_city" and c.target == "mean_skin_cooling_c"
    )

    passed = (
        mlp_report.passed is True
        and set(mlp_report.accepted_uses) == {"prediction", "ranking", "aggregate"}
        and mlp_loco_skin is not None
        and mlp_loco_skin <= 0.05
        and mlp_loso_skin is not None
        and mlp_loso_skin <= 0.05
    )
    return {
        "passed": passed,
        "mlp_model_id": mlp_id,
        "mlp_accepted_prediction": mlp_report.passed,
        "mlp_accepted_uses": list(mlp_report.accepted_uses),
        "mlp_loco_skin_mae_c": mlp_loco_skin,
        "mlp_loso_skin_mae_c": mlp_loso_skin,
        "gbdt_l1_model_id": gbdt_id,
        "gbdt_l1_accepted_prediction": gbdt_report.passed,
        "gbdt_l1_accepted_uses": list(gbdt_report.accepted_uses),
        "gbdt_l1_loco_skin_mae_c": gbdt_loco_skin,
    }


def run_ae0_hash_audit() -> dict:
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
        "passed": len(mismatches) == 0 and total >= 59,
        "audited_rows": total,
        "datasets": len(datasets),
        "models": len(models),
        "atlases": len(atlases),
        "mismatches": mismatches,
    }


def run_ae2_millisecond_sweep_and_temporal_fallback() -> dict:
    clear_context_cache()
    with SessionLocal() as session:
        auto_model = resolve_model(session, None)
        assert auto_model.accepted is True
        bundle = load_bundle(auto_model.artifact_path, auto_model.artifact_sha256)
        model_id, model_name = auto_model.id, auto_model.name

    series = _synthetic_series("guangzhou", hours=5, air_c=33.5)
    sweep_grid = [
        {
            "solar_reflectance": float(r),
            "infrared_emissivity_window": 0.94,
            "infrared_emissivity_outside_window": 0.30,
        }
        for r in np.linspace(0.35, 0.95, 42)
    ]

    # Warm the 1-time day anchor cache (mimics opening /surrogate/sweep for a city+date),
    # then measure a 42-point interactive slider drag!
    _ = predict_from_weather(
        bundle=bundle,
        model_id=model_id,
        model_name=model_name,
        accepted=True,
        request=SurrogatePredictRequest(
            city_id="guangzhou",
            sample_date=date(2023, 7, 15),
            materials=sweep_grid[:1],
            mode="surrogate",
            physics_fallback=True,
        ),
        weather=series,
        temporal_status_value="in_training",
        training_years=[2023],
    )

    t0 = perf_counter()
    trusted_sweep = predict_from_weather(
        bundle=bundle,
        model_id=model_id,
        model_name=model_name,
        accepted=True,
        request=SurrogatePredictRequest(
            city_id="guangzhou",
            sample_date=date(2023, 7, 15),
            materials=sweep_grid,
            mode="surrogate",
            physics_fallback=True,
        ),
        weather=series,
        temporal_status_value="in_training",
        training_years=[2023],
    )
    sweep_ms = round((perf_counter() - t0) * 1000.0, 2)

    t1 = perf_counter()
    unval_sweep = predict_from_weather(
        bundle=bundle,
        model_id=model_id,
        model_name=model_name,
        accepted=True,
        request=SurrogatePredictRequest(
            city_id="guangzhou",
            sample_date=date(2025, 7, 15),
            materials=sweep_grid,
            mode="surrogate",
            physics_fallback=True,
        ),
        weather=series,
        temporal_status_value="unvalidated_extrapolation",
        training_years=[2023],
    )
    physics_sweep_ms = round((perf_counter() - t1) * 1000.0, 2)

    all_trusted_surrogate = all(p.source == "surrogate" for p in trusted_sweep.predictions)
    all_temporal_fallback = all(p.source == "physics" for p in unval_sweep.predictions)
    passed = (
        auto_model.accepted is True
        and all_trusted_surrogate
        and trusted_sweep.physics_evaluations == 0
        and sweep_ms < 250.0
        and sweep_ms < physics_sweep_ms
        and all_temporal_fallback
        and unval_sweep.physics_evaluations == 42
    )
    return {
        "passed": passed,
        "auto_resolved_model_id": model_id,
        "auto_resolved_model_name": model_name,
        "in_domain_42pt_sweep_ms": sweep_ms,
        "physics_fallback_42pt_ms": physics_sweep_ms,
        "sweep_speedup_factor": round(physics_sweep_ms / max(sweep_ms, 0.01), 1),
        "in_domain_physics_fallbacks": trusted_sweep.physics_evaluations,
        "unvalidated_year_physics_fallbacks": unval_sweep.physics_evaluations,
    }


def run_ae3_hypobaric_features_and_robustness_presets() -> dict:
    default_assump = EnvironmentAssumptions()
    hypo_assump = EnvironmentAssumptions(account_for_elevation_pressure=True)

    lhasa_wx = _synthetic_series("lhasa", hours=5, air_c=24.0)
    dubai_wx = _synthetic_series("dubai", hours=5, air_c=40.0)

    lhasa_default = weather_features(
        WeatherInterpolator.from_series(lhasa_wx, assumptions=default_assump), 120
    )
    lhasa_hypo = weather_features(
        WeatherInterpolator.from_series(lhasa_wx, assumptions=hypo_assump), 120
    )
    dubai_hypo = weather_features(
        WeatherInterpolator.from_series(dubai_wx, assumptions=hypo_assump), 120
    )

    passed = (
        PRESSURE_FEATURE not in weather_feature_names(default_assump)
        and PRESSURE_FEATURE not in lhasa_default
        and PRESSURE_FEATURE in lhasa_hypo
        and 64000.0 < lhasa_hypo[PRESSURE_FEATURE] < 65000.0
        and 100500.0 < dubai_hypo[PRESSURE_FEATURE] < 101500.0
        and "ceres-longwave" in VARIANT_PRESETS
        and "elevation-pressure" in VARIANT_PRESETS
    )
    return {
        "passed": passed,
        "lhasa_pressure_feature_pa": round(lhasa_hypo[PRESSURE_FEATURE], 2),
        "dubai_pressure_feature_pa": round(dubai_hypo[PRESSURE_FEATURE], 2),
        "robustness_preset_count": len(VARIANT_PRESETS),
    }


def run_ae4_force_refresh_beat_cadence_and_annual_export() -> dict:
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        versions: list[int] = []

        async def fake_dl(params: dict) -> dict:
            versions.append(len(versions) + 1)
            return {"version": len(versions)}

        key = {"provider": "open_meteo_forecast", "city": "dubai", "date": "2026-12-15"}
        with patch("app.services.weather.CACHE_DIRECTORY", tmp_dir):
            p1, c1 = asyncio.run(request_cached_payload(key, fake_dl))
            p2, c2 = asyncio.run(request_cached_payload(key, fake_dl))
            p3, c3 = asyncio.run(request_cached_payload(key, fake_dl, force_refresh=True))

        cfg_path = tmp_dir / "weather_refresh_config.json"
        state_path = tmp_dir / "weather_refresh_state.json"
        save_refresh_schedule_override(
            WeatherRefreshConfigUpdate(
                scheduled_enabled=True,
                interval_seconds=3600,
                configured_city_ids=["dubai"],
                configured_sources=["open_meteo_forecast"],
            ),
            path=cfg_path,
        )
        t0 = datetime(2026, 12, 15, 8, 0, tzinfo=timezone.utc)
        fake_wx = _synthetic_series("dubai", hours=12)
        with patch("app.services.weather_prefetch.get_historical_weather_range", return_value=fake_wx):
            r1 = asyncio.run(execute_scheduled_refresh(now=t0, config_path=cfg_path, state_path=state_path))
            r2 = asyncio.run(
                execute_scheduled_refresh(
                    now=t0 + timedelta(minutes=15),
                    config_path=cfg_path,
                    state_path=state_path,
                )
            )
            save_refresh_schedule_override(
                WeatherRefreshConfigUpdate(
                    scheduled_enabled=True,
                    interval_seconds=900,
                    configured_city_ids=["dubai"],
                    configured_sources=["open_meteo_forecast"],
                ),
                path=cfg_path,
            )
            r3 = asyncio.run(
                execute_scheduled_refresh(
                    now=t0 + timedelta(minutes=20),
                    config_path=cfg_path,
                    state_path=state_path,
                )
            )

    annual_series = _synthetic_series("lhasa", hours=8760, air_c=14.0)
    annual_csv = export_weather_history_csv(annual_series)
    csv_row_count = len(list(csv.reader(io.StringIO(annual_csv)))) - 1

    passed = (
        c1 is False
        and c2 is True
        and c3 is False
        and p1["version"] == 1
        and p2["version"] == 1
        and p3["version"] == 2
        and r1["due"] is True
        and r2["due"] is False
        and r3["due"] is True
        and MAX_WEATHER_HISTORY_MINUTES == 527040
        and csv_row_count == 8760
    )
    return {
        "passed": passed,
        "force_refresh_overwrote_version": p3["version"],
        "dynamic_beat_due_sequence": [r1["due"], r2["due"], r3["due"]],
        "max_weather_history_minutes": MAX_WEATHER_HISTORY_MINUTES,
        "annual_weather_csv_rows": csv_row_count,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ae1 = run_ae1_persisted_trusted_models()
    ae0 = run_ae0_hash_audit()
    ae2 = run_ae2_millisecond_sweep_and_temporal_fallback()
    ae3 = run_ae3_hypobaric_features_and_robustness_presets()
    ae4 = run_ae4_force_refresh_beat_cadence_and_annual_export()

    all_passed = all(x["passed"] for x in (ae0, ae1, ae2, ae3, ae4))
    metrics = {
        "all_passed": all_passed,
        "AE0": ae0,
        "AE1": ae1,
        "AE2": ae2,
        "AE3": ae3,
        "AE4": ae4,
    }
    (OUT_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    md = [
        "# Stage 27 Acceptance Report (ADR 0027)",
        "",
        f"- **Overall Verdict**: `{'PASS' if all_passed else 'FAIL'}`",
        f"- **Physics Engine**: `MODEL_VERSION = {MODEL_VERSION}`",
        "",
        "## Summary Table",
        "",
        "| Check | Scope | Verdict | Key Quantitative Metric |",
        "|---|---|---|---|",
        f"| `AE0` | Stored Surrogate & Atlas SHA-256 Invariance | `{'PASS' if ae0['passed'] else 'FAIL'}` | `{ae0['audited_rows']}` rows audited (`{ae0['models']}` models), `{len(ae0['mismatches'])}` mismatches |",
        f"| `AE1` | Persisted `accepted=True` Multi-City `mlp_ensemble` & L1 GBDT | `{'PASS' if ae1['passed'] else 'FAIL'}` | MLP Ensemble `uses={ae1['mlp_accepted_uses']}`, LOCO skin MAE `{ae1['mlp_loco_skin_mae_c']:.4f} C`, LOSO `{ae1['mlp_loso_skin_mae_c']:.4f} C` (`<= 0.05 C`) |",
        f"| `AE2` | Millisecond 42-Point Trusted Sweep & Temporal Fallback | `{'PASS' if ae2['passed'] else 'FAIL'}` | 42-pt sweep `{ae2['in_domain_42pt_sweep_ms']} ms` vs `{ae2['physics_fallback_42pt_ms']} ms` physics (`{ae2['sweep_speedup_factor']}x`; `{ae2['in_domain_physics_fallbacks']}` fallbacks in-domain, `{ae2['unvalidated_year_physics_fallbacks']}/42` on unvalidated year) |",
        f"| `AE3` | Hypobaric Surrogate Pressure Feature & Robustness Presets | `{'PASS' if ae3['passed'] else 'FAIL'}` | Lhasa `{ae3['lhasa_pressure_feature_pa']} Pa` vs Dubai `{ae3['dubai_pressure_feature_pa']} Pa`, `{ae3['robustness_preset_count']}` presets |",
        f"| `AE4` | `force_refresh` Cache Overwrite, Dynamic Beat & 1-Year Weather CSV | `{'PASS' if ae4['passed'] else 'FAIL'}` | Cache `v1 -> v{ae4['force_refresh_overwrote_version']}`, Beat due `{ae4['dynamic_beat_due_sequence']}`, `{ae4['annual_weather_csv_rows']}` hourly CSV rows |",
        "",
        "## Formal Validation Reports",
        "",
        "- [validation-report-S27-MLP-ensemble.md](./validation-report-S27-MLP-ensemble.md)",
        "- [validation-report-S27-GBDT-L1.md](./validation-report-S27-GBDT-L1.md)",
        "",
    ]
    (OUT_DIR / "README.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps(metrics, indent=2), flush=True)
    engine.dispose()
    if not all_passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
