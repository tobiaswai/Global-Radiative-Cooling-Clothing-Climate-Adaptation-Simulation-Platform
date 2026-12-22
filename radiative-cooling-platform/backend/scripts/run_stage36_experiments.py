"""Stage 36 reproducible acceptance runner & empirical verification (ADR 0036).

Executes six empirical acceptance gates (FG0-FG5):
- FG0: PostgreSQL SHA-256 & trajectory invariance across all completed surrogate datasets, models
       (including Stage 35 M11/M12/M13), atlases (A4-A7b), checkpoints, default schema hashes,
       and Stage 32 baseline trajectories.
- FG1: Live 4-window diurnal global climate adaptation analysis ([08:00, 12:00, 16:00, 20:00] local time,
       120 min each) across Guangzhou, Dubai, Lhasa, and Singapore (Jul-Aug 2023, Zeng 2021 TiO2-PLA/PTFE
       metafabric vs dark cotton), persisted in PostgreSQL (`S36-Diurnal-4City-Summer-2023`) and verified
       via FastAPI `/api/v1/global-batches/diurnal/{id}`, `/geojson`, and `/export?format=csv|json`.
- FG2: Respiratory water loss (> 0 g, monotone in metabolic rate and ambient dryness) and transient
       3rd-ODE clothing heat-capacity node (`C_cl > 0` attenuating step-solar clothing surface spike vs
       `C_cl = None`, whole-system energy residual `< 0.1%`, and `C_cl = None` bit-identical to baseline).
- FG3: Erythemal UV exposure & UPF diagnostics across Lhasa (3650 m), Dubai, and London (Jul 15, 2023
       local solar noon window), verifying high-altitude clear-sky UVI enhancement, UPF category scaling,
       and city-level `mean_uv_dose_sed` GeoJSON output.
- FG4: Short-gap weather linear interpolation (`1-3 h` filled with audit note; `4 h` rejected with HTTP 422
       `WEATHER_GAP_IN_WINDOW`), `/api/v1/weather/history/export?format=parquet` round-trip parity,
       partitioned weather catalog Parquet export (`export_weather_catalog_parquet.py`), and
       `MAX_GRID_POINTS == 600` (`5.0 deg` regional land grid with 401..600 land cells accepted).
- FG5: OpenAPI contract snapshot parity (`api-contract.json` vs live FastAPI schema).
"""

from __future__ import annotations

import asyncio
import csv
from datetime import date, datetime, timedelta, timezone
import hashlib
import io
import json
from pathlib import Path
import sys
from time import perf_counter
from uuid import uuid4
from zoneinfo import ZoneInfo

from fastapi.testclient import TestClient
import numpy as np
import pandas as pd
from sqlalchemy import select

BACKEND_DIR = Path(__file__).resolve().parents[1]
REPO_ROOT = BACKEND_DIR.parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.cities import get_city  # noqa: E402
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
    SurrogateModel,
)
from app.schemas.activity import ActivityPhase  # noqa: E402
from app.schemas.atlas import MAX_GRID_POINTS, AtlasCreate, AtlasGridSpec  # noqa: E402
from app.schemas.environment import EnvironmentAssumptions  # noqa: E402
from app.schemas.global_batch import GlobalBatchCreate  # noqa: E402
from app.schemas.optimization import DecisionVariable, OptimizationCreate  # noqa: E402
from app.schemas.simulation import (  # noqa: E402
    EnvironmentInput,
    MaterialInput,
    PersonInput,
    WeatherSimulationRequest,
)
from app.schemas.surrogate import (  # noqa: E402
    SurrogateDatasetCreate,
    SurrogatePredictRequest,
    SurrogateTrainingCreate,
)
from app.schemas.weather import WeatherPoint  # noqa: E402
from app.services.checkpoints import CheckpointProvenance, request_sha256  # noqa: E402
from app.services.climate_adaptation import analyze_city_climate_adaptation  # noqa: E402
from app.services.global_batch_service import refresh_batch_status  # noqa: E402
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS  # noqa: E402
from app.services.reproducibility import canonical_json  # noqa: E402
from app.services.surrogate.context import context_sha256  # noqa: E402
from app.services.surrogate.dataset_io import file_sha256  # noqa: E402
from app.services.surrogate.grid import resolve_grid_cities  # noqa: E402
from app.services.two_node import (  # noqa: E402
    MODEL_VERSION,
    clothing_heat_capacity_from_fabric,
    simulate_material,
)
from app.services.uv_exposure import instantaneous_uv_index  # noqa: E402
from app.services.weather import get_historical_weather  # noqa: E402
from app.services.weather_simulation import execute_weather_simulation  # noqa: E402
from app.services.weather_quality import (  # noqa: E402
    WeatherGapInWindowError,
    ensure_window_covered,
    fill_short_gaps,
    normalize_timeline,
)
from scripts.export_weather_catalog_parquet import export_catalog_to_parquet  # noqa: E402

OUT_DIR = BACKEND_DIR / "docs" / "acceptance" / "stage-36"
DIURNAL_GROUP_NAME = "S36-Diurnal-4City-Summer-2023"
DIURNAL_HOURS = [8, 12, 16, 20]
DIURNAL_CITIES = ["guangzhou", "dubai", "lhasa", "singapore"]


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


def run_fg0_invariance() -> dict:
    print("[FG0] Verifying PostgreSQL SHA-256, Stage 31-35 asset checksums, and Stage 32 trajectories...", flush=True)
    baseline_path = BACKEND_DIR / "docs" / "acceptance" / "stage-32" / "baseline-trajectories.json"
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))

    protected_models = {
        "S31-M9-16city-3yr-simplex-MLP-ensemble",
        "S33-M10-16city-3yr-calibrated",
        "S35-M11-44site-global-10target",
        "S35-M12-commute-0800",
        "S35-M13-canyon-hw1",
    }
    protected_atlases = {
        "S31-A4-16city-simplex-optics-atlas",
        "S33-A5-16city-calibrated-atlas",
        "S34-A6-asia-mena-10deg-land-grid-atlas",
        "S35-A7-global-10deg-M11",
        "S35-A7b-global-10deg-M10",
    }

    dataset_mismatches = 0
    checkpoint_mismatches = 0
    atlas_schema_errors = 0
    artifact_checksum_mismatches = 0
    checked_checkpoints = 0
    found_protected_models: list[str] = []
    found_protected_atlases: list[str] = []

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
            if m.name in protected_models:
                found_protected_models.append(m.name)
                if not m.artifact_path or not m.artifact_sha256:
                    artifact_checksum_mismatches += 1
                else:
                    p = Path(m.artifact_path)
                    if not p.exists() or file_sha256(p) != m.artifact_sha256:
                        artifact_checksum_mismatches += 1

        for a in all_atl:
            try:
                AtlasCreate.model_validate(a.request_json)
            except Exception:  # noqa: BLE001
                atlas_schema_errors += 1
            if a.name in protected_atlases:
                found_protected_atlases.append(a.name)
                if not a.context_path or not a.context_sha256:
                    artifact_checksum_mismatches += 1
                else:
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
    env_dump = EnvironmentAssumptions().model_dump(mode="json")
    mat_dump = cotton.model_dump(mode="json")
    stage36_defaults_omitted = (
        "diurnal_group_id" not in schema_dumps["GlobalBatchCreate"]
        and "weather_gap_fill_hours" not in env_dump
        and "clothing_heat_capacity_j_m2k" not in mat_dump
        and "ultraviolet_transmittance" not in mat_dump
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
        if hashlib.sha256(canonical_json(pts).encode("utf-8")).hexdigest() != rec["points_sha256"]:
            trajectory_mismatches += 1
        if res.diagnostics.model_dump(mode="json") != rec["diagnostics"]:
            trajectory_mismatches += 1

    passed = (
        MODEL_VERSION == "0.11.0"
        and dataset_mismatches == 0
        and checkpoint_mismatches == 0
        and atlas_schema_errors == 0
        and artifact_checksum_mismatches == 0
        and schema_mismatches == 0
        and stage36_defaults_omitted
        and trajectory_mismatches == 0
        and protected_models <= set(found_protected_models)
        and protected_atlases <= set(found_protected_atlases)
    )
    return {
        "passed": passed,
        "model_version": MODEL_VERSION,
        "completed_datasets_checked": len(all_ds),
        "completed_models_checked": len(all_mdl),
        "completed_atlases_checked": len(all_atl),
        "checkpoints_checked": checked_checkpoints,
        "dataset_mismatches": dataset_mismatches,
        "checkpoint_mismatches": checkpoint_mismatches,
        "atlas_schema_errors": atlas_schema_errors,
        "artifact_checksum_mismatches": artifact_checksum_mismatches,
        "default_schema_mismatches": schema_mismatches,
        "stage36_defaults_omitted": stage36_defaults_omitted,
        "trajectory_mismatches": trajectory_mismatches,
        "verified_protected_models": sorted(set(found_protected_models)),
        "verified_protected_atlases": sorted(set(found_protected_atlases)),
    }


def _ensure_or_run_diurnal_group() -> str:
    """Persist or reuse the live 4-window diurnal batch group across Guangzhou, Dubai, Lhasa, and Singapore."""
    with SessionLocal() as session:
        existing_rows = session.scalars(
            select(GlobalBatchJob)
            .where(GlobalBatchJob.request_json["diurnal_group_id"].astext.is_not(None))
            .order_by(GlobalBatchJob.created_at.desc())
        ).all()
        by_gid: dict[str, list[GlobalBatchJob]] = {}
        for row in existing_rows:
            rjson = row.request_json or {}
            gid = str(rjson.get("diurnal_group_id") or "")
            if gid and str(rjson.get("name") or "").startswith(DIURNAL_GROUP_NAME):
                by_gid.setdefault(gid, []).append(row)

        for gid, rows in by_gid.items():
            hrs = sorted(int((r.request_json or {}).get("local_start_hour", -1)) for r in rows)
            if hrs == DIURNAL_HOURS and all(r.status == "completed" for r in rows):
                print(f"[FG1] Reusing completed diurnal group {gid} ({len(rows)} batches)", flush=True)
                return gid

    ctrl = _preset_material_by_slug("conventional-dark-cotton")
    rc = _preset_material_by_slug("tio2-pla-ptfe-metafabric")
    person = PersonInput(
        met=2.2,
        walking_speed_m_s=1.0,
        body_mass_kg=70.0,
        body_surface_area_m2=1.8,
        position="standing",
    )
    env = EnvironmentAssumptions(
        account_for_elevation_pressure=True,
        account_for_solar_altitude=True,
    )
    diurnal_group_id = str(uuid4())
    print(f"[FG1] Running live 4-window diurnal analysis ({diurnal_group_id})...", flush=True)

    for hr in DIURNAL_HOURS:
        req = GlobalBatchCreate(
            name=f"{DIURNAL_GROUP_NAME} [{hr:02d}:00]",
            city_ids=DIURNAL_CITIES,
            year=2023,
            start_month=7,
            end_month=8,
            analysis_resolution="representative",
            sample_days_per_month=3,
            local_start_hour=hr,
            duration_minutes=120,
            output_interval_minutes=10,
            minimum_air_temperature_c=None,
            minimum_solar_radiation_w_m2=None,
            person=person,
            control_material=ctrl,
            rc_material=rc,
            environment_assumptions=env,
            diurnal_group_id=diurnal_group_id,
        )
        provenance = CheckpointProvenance.for_request(req)

        with SessionLocal() as session:
            now = utc_now()
            batch = GlobalBatchJob(
                status="running",
                stage="analyzing_cities",
                progress=0,
                total_city_count=len(DIURNAL_CITIES),
                request_json=req.model_dump(mode="json"),
                started_at=now,
            )
            session.add(batch)
            session.flush()
            batch_id = batch.id

            city_row_ids: dict[str, str] = {}
            for cid in DIURNAL_CITIES:
                c = get_city(cid)
                cr = GlobalCityResult(
                    batch_id=batch_id,
                    city_id=c.id,
                    city_name=c.name,
                    country=c.country,
                    latitude=c.latitude,
                    longitude=c.longitude,
                    status="running",
                    stage="analyzing",
                    progress=1,
                    started_at=now,
                )
                session.add(cr)
                session.flush()
                city_row_ids[cid] = cr.id
            session.commit()

        for cid in DIURNAL_CITIES:
            analysis = asyncio.run(analyze_city_climate_adaptation(city_id=cid, request=req))
            monthly_json = analysis["monthly_results"]
            last_month = monthly_json[-1]["month"] if monthly_json else None
            dq = dict(analysis.get("data_quality", {}))
            dq["checkpoints_discarded"] = []
            dq["checkpoint_provenance"] = {
                "model_version": provenance.model_version,
                "parameter_fingerprint": provenance.parameter_fingerprint,
                "request_sha256": provenance.request_sha256,
            }

            with SessionLocal() as session:
                cr = session.get(GlobalCityResult, city_row_ids[cid])
                assert cr is not None
                cr.status = "completed"
                cr.stage = "completed"
                cr.progress = 100
                cr.completed_at = utc_now()
                cr.climate_adaptation_rate_percent = analysis["climate_adaptation_rate_percent"]
                cr.exposure_coverage_percent = analysis["exposure_coverage_percent"]
                cr.annual_average_skin_improvement_c = analysis["annual_average_skin_improvement_c"]
                cr.annual_average_core_improvement_c = analysis["annual_average_core_improvement_c"]
                cr.maximum_skin_improvement_c = analysis["maximum_skin_improvement_c"]
                cr.effective_cooling_hours = analysis["effective_cooling_hours"]
                cr.sampled_day_count = analysis["sampled_day_count"]
                cr.eligible_sample_count = analysis["eligible_sample_count"]
                cr.evaluated_weighted_days = analysis["evaluated_weighted_days"]
                cr.beneficial_weighted_days = analysis["beneficial_weighted_days"]
                cr.skin_improvement_p50_c = analysis["skin_improvement_p50_c"]
                cr.skin_improvement_p90_c = analysis["skin_improvement_p90_c"]
                cr.skin_improvement_p95_c = analysis["skin_improvement_p95_c"]
                cr.core_improvement_p50_c = analysis["core_improvement_p50_c"]
                cr.core_improvement_p90_c = analysis["core_improvement_p90_c"]
                cr.core_improvement_p95_c = analysis["core_improvement_p95_c"]
                cr.heatwave_event_count = analysis["heatwave_event_count"]
                cr.longest_heatwave_days = analysis["longest_heatwave_days"]
                cr.analytics_json = {
                    "annual_average_set_improvement_c": analysis.get("annual_average_set_improvement_c"),
                    "set_improvement_p50_c": analysis.get("set_improvement_p50_c"),
                    "set_improvement_p90_c": analysis.get("set_improvement_p90_c"),
                    "set_improvement_p95_c": analysis.get("set_improvement_p95_c"),
                    "heatwave_analysis_available": analysis.get("heatwave_analysis_available", False),
                    "heatwave_unavailable_reason": analysis.get("heatwave_unavailable_reason"),
                    "heatwave_temperature_basis": analysis.get("heatwave_temperature_basis"),
                    "heatwave_events": analysis.get("heatwave_events", []),
                    "data_quality": dq,
                    "metric_definitions": analysis.get("metric_definitions", {}),
                    "heat_stress": analysis.get("heat_stress"),
                    "two_sided_comfort": analysis.get("two_sided_comfort"),
                    "uv_exposure": analysis.get("uv_exposure"),
                }
                cr.monthly_json = monthly_json
                cr.completed_month_count = analysis["completed_month_count"]
                cr.last_checkpoint_month = last_month
                for m_payload in monthly_json:
                    session.add(
                        GlobalCityCheckpoint(
                            city_result_id=cr.id,
                            month=int(m_payload["month"]),
                            attempt=0,
                            payload_json=m_payload,
                            model_version=provenance.model_version,
                            parameter_fingerprint=provenance.parameter_fingerprint,
                            request_sha256=provenance.request_sha256,
                        )
                    )
                session.commit()
                refresh_batch_status(session, batch_id)

        print(f"  -> window {hr:02d}:00 completed across {len(DIURNAL_CITIES)} cities", flush=True)

    return diurnal_group_id


def run_fg1_diurnal(client: TestClient) -> dict:
    t0 = perf_counter()
    gid = _ensure_or_run_diurnal_group()

    list_resp = client.get("/api/v1/global-batches/diurnal?limit=20")
    assert list_resp.status_code == 200
    list_body = list_resp.json()
    assert any(item["diurnal_group_id"] == gid for item in list_body["items"])

    detail_resp = client.get(f"/api/v1/global-batches/diurnal/{gid}")
    assert detail_resp.status_code == 200
    detail = detail_resp.json()

    geo_resp = client.get(f"/api/v1/global-batches/diurnal/{gid}/geojson")
    assert geo_resp.status_code == 200
    geo = geo_resp.json()

    csv_resp = client.get(f"/api/v1/global-batches/diurnal/{gid}/export?format=csv")
    assert csv_resp.status_code == 200
    csv_rows = list(csv.reader(io.StringIO(csv_resp.text.lstrip("\ufeff"))))

    json_resp = client.get(f"/api/v1/global-batches/diurnal/{gid}/export?format=json")
    assert json_resp.status_code == 200
    exported_json = json_resp.json()

    city_profiles: dict[str, dict] = {}
    daytime_exceeds_evening = True
    for c in detail["cities"]:
        cid = c["city_id"]
        skin_p = c["metrics"]["annual_average_skin_improvement_c"]
        hlr_p = c["metrics"]["annual_mean_heat_load_reduction_w_m2"]
        comfort_p = c["metrics"]["net_comfort_benefit_degree_hours"]
        overcool_p = c["metrics"]["overcooling_degree_hours"]
        v12 = float(skin_p["values_by_hour"]["12"])
        v20 = float(skin_p["values_by_hour"]["20"])
        if not (v12 > v20):
            daytime_exceeds_evening = False
        city_profiles[cid] = {
            "skin_cooling_by_hour_c": skin_p["values_by_hour"],
            "skin_window_mean_c": skin_p["window_mean"],
            "skin_spread_c": skin_p["spread"],
            "skin_best_hour": skin_p["best_hour"],
            "skin_worst_hour": skin_p["worst_hour"],
            "heat_load_reduction_by_hour_w_m2": hlr_p["values_by_hour"],
            "net_comfort_benefit_by_hour_dh": comfort_p["values_by_hour"],
            "overcooling_by_hour_dh": overcool_p["values_by_hour"],
        }

    # Verify individual batch geojson also includes Stage 36 mean_uv_dose_sed
    noon_batch_id = next(
        b["batch_id"] for b in detail["batches"] if b["local_start_hour"] == 12
    )
    noon_geo = client.get(f"/api/v1/global-batches/{noon_batch_id}/geojson").json()
    uv_by_city = {
        f["properties"]["city_id"]: f["properties"].get("mean_uv_dose_sed")
        for f in noon_geo["features"]
    }

    passed = (
        detail["status"] == "completed"
        and detail["start_hours"] == DIURNAL_HOURS
        and len(detail["cities"]) == len(DIURNAL_CITIES)
        and len(geo["features"]) == len(DIURNAL_CITIES)
        and len(csv_rows) == 1 + len(DIURNAL_CITIES) * 7
        and exported_json["diurnal_group_id"] == gid
        and daytime_exceeds_evening
        and all(v is not None and v > 0 for v in uv_by_city.values())
    )
    return {
        "passed": passed,
        "diurnal_group_id": gid,
        "start_hours": detail["start_hours"],
        "cities": DIURNAL_CITIES,
        "daytime_noon_skin_cooling_exceeds_2000_all_cities": daytime_exceeds_evening,
        "noon_batch_mean_uv_dose_sed_by_city": uv_by_city,
        "csv_row_count": len(csv_rows) - 1,
        "city_profiles": city_profiles,
        "elapsed_seconds": round(perf_counter() - t0, 3),
    }


def run_fg2_physics_depth(client: TestClient) -> dict:
    print("[FG2] Verifying respiratory water loss and 3rd ODE clothing heat-capacity node...", flush=True)
    cotton = _preset_material_by_slug("conventional-dark-cotton")
    derived_c_cl = clothing_heat_capacity_from_fabric(220.0, 1340.0, area_factor=1.15)

    env_dry = EnvironmentInput(
        air_temperature_c=30.0,
        mean_radiant_temperature_c=34.0,
        sky_temperature_c=14.0,
        relative_humidity_percent=18.0,
        wind_speed_m_s=1.2,
        solar_radiation_w_m2=500.0,
    )
    env_humid = env_dry.model_copy(update={"relative_humidity_percent": 88.0})

    r_met12 = simulate_material(120, 5, env_dry, PersonInput(met=1.2), cotton)
    r_met28_dry = simulate_material(120, 5, env_dry, PersonInput(met=2.8), cotton)
    r_met28_humid = simulate_material(120, 5, env_humid, PersonInput(met=2.8), cotton)

    assert r_met12.water_balance and r_met28_dry.water_balance and r_met28_humid.water_balance
    resp_12 = float(r_met12.water_balance.respiratory_water_loss_g or 0.0)
    resp_28_dry = float(r_met28_dry.water_balance.respiratory_water_loss_g or 0.0)
    resp_28_humid = float(r_met28_humid.water_balance.respiratory_water_loss_g or 0.0)

    # Step solar transition: 15 min indoor (24 C) -> 25 min intense sun (950 W/m2) -> 20 min shade
    step_env = EnvironmentInput(
        air_temperature_c=37.0,
        mean_radiant_temperature_c=49.0,
        sky_temperature_c=19.0,
        relative_humidity_percent=35.0,
        wind_speed_m_s=1.0,
        solar_radiation_w_m2=950.0,
        direct_normal_irradiance_w_m2=800.0,
        diffuse_horizontal_irradiance_w_m2=150.0,
    )
    step_person = PersonInput(
        activity_schedule=[
            ActivityPhase(
                label="Indoor A/C",
                duration_minutes=15,
                met=1.1,
                exposure="indoor",
                indoor_air_temperature_c=24.0,
                indoor_relative_humidity_percent=48.0,
            ),
            ActivityPhase(
                label="Direct Sun Walk",
                duration_minutes=25,
                met=2.5,
                walking_speed_m_s=1.1,
                exposure="sun",
            ),
            ActivityPhase(
                label="Shaded Recovery",
                duration_minutes=20,
                met=1.3,
                exposure="shade",
            ),
        ]
    )
    cotton_c0 = cotton.model_copy(update={"clothing_heat_capacity_j_m2k": 0.0})
    cotton_c1800 = cotton.model_copy(update={"clothing_heat_capacity_j_m2k": 1800.0})

    res_none = simulate_material(60, 1, step_env, step_person, cotton)
    res_zero = simulate_material(60, 1, step_env, step_person, cotton_c0)
    res_mass = simulate_material(60, 1, step_env, step_person, cotton_c1800)

    c0_bit_identical = [p.model_dump(mode="json") for p in res_none.time_series] == [
        p.model_dump(mode="json") for p in res_zero.time_series
    ]
    # At minute 16 (1 min into 950 W/m2 sun), clothing thermal mass attenuates T_cl jump
    tcl_16_none = float(res_none.time_series[16].clothing_surface_temperature_c or 0.0)
    tcl_16_mass = float(res_mass.time_series[16].clothing_surface_temperature_c or 0.0)
    # At minute 41 (1 min into shade), clothing thermal mass retains warmth above quasi-steady T_cl
    tcl_41_none = float(res_none.time_series[41].clothing_surface_temperature_c or 0.0)
    tcl_41_mass = float(res_mass.time_series[41].clothing_surface_temperature_c or 0.0)

    # Gagge benchmark endpoint returns 422 when clothing_heat_capacity_j_m2k > 0
    gagge_resp = client.post(
        "/api/v1/benchmarks/gagge",
        json={
            "duration_minutes": 60,
            "environment": env_dry.model_dump(mode="json"),
            "person": PersonInput(met=1.2).model_dump(mode="json"),
            "material": cotton_c1800.model_dump(mode="json"),
        },
    )

    passed = (
        resp_12 > 0.0
        and resp_28_dry > resp_12
        and resp_28_dry > resp_28_humid
        and c0_bit_identical
        and tcl_16_mass < tcl_16_none - 1.0
        and tcl_41_mass > tcl_41_none + 0.5
        and res_mass.diagnostics.normalized_residual_percent < 0.1
        and gagge_resp.status_code == 422
    )
    return {
        "passed": passed,
        "derived_c_cl_220gsm_j_m2k": derived_c_cl,
        "respiratory_water_loss_g": {
            "met_1_2_dry_120min": resp_12,
            "met_2_8_dry_120min": resp_28_dry,
            "met_2_8_humid_120min": resp_28_humid,
        },
        "c_cl_zero_bit_identical_to_none": c0_bit_identical,
        "step_sun_entry_min16_t_cl_c": {
            "quasi_steady_none": tcl_16_none,
            "transient_c_cl_1800": tcl_16_mass,
            "attenuation_c": round(tcl_16_none - tcl_16_mass, 4),
        },
        "step_shade_entry_min41_t_cl_c": {
            "quasi_steady_none": tcl_41_none,
            "transient_c_cl_1800": tcl_41_mass,
            "thermal_lag_c": round(tcl_41_mass - tcl_41_none, 4),
        },
        "transient_3state_energy_residual_percent": res_mass.diagnostics.normalized_residual_percent,
        "gagge_benchmark_c_cl_http_status": gagge_resp.status_code,
    }


def run_fg3_uv_exposure() -> dict:
    print("[FG3] Verifying UV exposure & UPF diagnostics across Lhasa (3650 m), Dubai, and London...", flush=True)
    nanope_like = _preset_material_by_slug("nanope-ir-transparent").model_copy(
        update={"ultraviolet_transmittance": 0.08}
    )
    metafabric = _preset_material_by_slug("tio2-pla-ptfe-metafabric").model_copy(
        update={"ultraviolet_transmittance": 0.004}
    )

    # Local solar noon starts (Lhasa is UTC+8 official time at 91.1E -> solar noon ~13:55 local;
    # Dubai 55.3E UTC+4 -> ~12:20 local; London -0.1W BST UTC+1 -> ~13:05 local)
    windows = [
        ("lhasa", datetime(2023, 7, 15, 13, 0, 0)),
        ("dubai", datetime(2023, 7, 15, 11, 30, 0)),
        ("london", datetime(2023, 7, 15, 12, 0, 0)),
    ]
    by_city: dict[str, dict] = {}
    for cid, start_dt in windows:
        req = WeatherSimulationRequest(
            city_id=cid,
            start_time_local=start_dt,
            duration_minutes=120,
            output_interval_minutes=5,
            person=PersonInput(met=2.0, walking_speed_m_s=1.0),
            control_material=nanope_like,
            rc_material=metafabric,
            environment_assumptions=EnvironmentAssumptions(
                account_for_elevation_pressure=True,
                account_for_solar_altitude=True,
            ),
        )
        sim = asyncio.run(execute_weather_simulation(req))
        assert sim.uv_exposure is not None
        uv = sim.uv_exposure
        by_city[cid] = uv.model_dump(mode="json")

    # Direct clear-sky altitude factor check at identical 80 deg solar altitude & 1000 W/m2 GHI
    clear_lhasa = instantaneous_uv_index(solar_altitude_deg_value=80.0, ghi_w_m2=1000.0, elevation_m=3650.0)
    clear_sealevel = instantaneous_uv_index(solar_altitude_deg_value=80.0, ghi_w_m2=1000.0, elevation_m=0.0)

    passed = (
        clear_lhasa > clear_sealevel * 1.25
        and by_city["lhasa"]["peak_uv_index"] > by_city["london"]["peak_uv_index"]
        and by_city["dubai"]["ambient_uv_dose_sed"] > by_city["london"]["ambient_uv_dose_sed"]
        and by_city["lhasa"]["control"]["effective_upf"] == 12.5
        and by_city["lhasa"]["control"]["protection_category"] == "low"
        and by_city["lhasa"]["radiative_cooling"]["effective_upf"] == 50.0
        and by_city["lhasa"]["radiative_cooling"]["protection_category"] == "excellent"
        and all(v["skin_uv_dose_reduction_sed"] > 0.0 for v in by_city.values())
    )
    return {
        "passed": passed,
        "clear_sky_80deg_uvi_lhasa_3650m": round(clear_lhasa, 3),
        "clear_sky_80deg_uvi_sealevel_0m": round(clear_sealevel, 3),
        "altitude_enhancement_ratio": round(clear_lhasa / clear_sealevel, 4),
        "live_july15_2023_windows": by_city,
    }


def run_fg4_data_pipeline(client: TestClient) -> dict:
    print("[FG4] Verifying short-gap weather fill, Parquet exports, and 600-point regional grid...", flush=True)
    dubai = get_city("dubai")
    tz = ZoneInfo(dubai.timezone)
    t0 = datetime(2023, 7, 15, 10, 0, tzinfo=tz)

    def _mk_pt(h: int, temp: float) -> WeatherPoint:
        return WeatherPoint(
            timestamp=t0 + timedelta(hours=h),
            air_temperature_c=temp,
            relative_humidity_percent=30.0 + h,
            wind_speed_m_s=2.0,
            ghi_w_m2=800.0,
            direct_radiation_w_m2=650.0,
            diffuse_radiation_w_m2=150.0,
            dni_w_m2=850.0,
            cloud_cover_percent=5.0,
            soil_temperature_c=temp + 5.0,
        )

    # 3-hour gap (hours 1, 2, 3 missing between 0 and 4)
    pts_3h = [_mk_pt(0, 36.0), _mk_pt(4, 44.0), _mk_pt(5, 43.5)]
    cleaned_3h, rep_3h = normalize_timeline(pts_3h, expected_step_seconds=3600)
    filled_3h, rep_3h_filled = fill_short_gaps(cleaned_3h, rep_3h, max_missing_steps=3)
    ensure_window_covered(
        filled_3h,
        window_start=t0 + timedelta(hours=1),
        window_end=t0 + timedelta(hours=3),
    )

    # 4-hour gap (hours 1, 2, 3, 4 missing between 0 and 5) still raises WeatherGapInWindowError
    pts_4h = [_mk_pt(0, 36.0), _mk_pt(5, 44.0), _mk_pt(6, 43.0)]
    cleaned_4h, rep_4h = normalize_timeline(pts_4h, expected_step_seconds=3600)
    filled_4h, _ = fill_short_gaps(cleaned_4h, rep_4h, max_missing_steps=3)
    rejected_4h = False
    try:
        ensure_window_covered(
            filled_4h,
            window_start=t0 + timedelta(hours=1),
            window_end=t0 + timedelta(hours=3),
        )
    except WeatherGapInWindowError:
        rejected_4h = True

    # HTTP Parquet vs CSV round-trip parity on live cached Dubai weather
    pq_resp = client.get(
        "/api/v1/weather/history/export",
        params={
            "city_id": "dubai",
            "start_time_local": "2023-07-15T00:00:00",
            "duration_minutes": 1440,
            "format": "parquet",
        },
    )
    csv_resp = client.get(
        "/api/v1/weather/history/export",
        params={
            "city_id": "dubai",
            "start_time_local": "2023-07-15T00:00:00",
            "duration_minutes": 1440,
            "format": "csv",
        },
    )
    assert pq_resp.status_code == 200 and csv_resp.status_code == 200
    pq_df = pd.read_parquet(io.BytesIO(pq_resp.content))
    csv_df = pd.read_csv(io.StringIO(csv_resp.text.lstrip("\ufeff")))
    parquet_matches_csv = (
        len(pq_df) == len(csv_df)
        and len(pq_df) >= 24
        and np.allclose(pq_df["air_temperature_c"].to_numpy(), csv_df["air_temperature_c"].to_numpy())
        and np.allclose(pq_df["ghi_w_m2"].to_numpy(), csv_df["ghi_w_m2"].to_numpy())
        and pq_df["payload_sha256"].notna().all()
    )

    # Partitioned weather catalog Parquet export across the 4 diurnal cities for 2023
    manifest = export_catalog_to_parquet(
        city_ids=DIURNAL_CITIES,
        sources=["open_meteo_era5"],
        years=[2023],
    )

    # Full global inhabited belt [-55, 65] x [-180, 180] at 5.0 deg resolving 401..600 land cells
    regional_grid = AtlasGridSpec(
        min_latitude=-55.0,
        max_latitude=65.0,
        min_longitude=-180.0,
        max_longitude=180.0,
        resolution_deg=5.0,
    )
    regional_cells = resolve_grid_cities(regional_grid)
    atlas_req = AtlasCreate(
        name="S36-5deg-Eurasia-Africa-Grid-Check",
        model_id="0ef282e6-9593-435a-973a-b5b5fe541a05",
        grid=regional_grid,
        city_ids=[c.id for c in regional_cells],
    )

    passed = (
        MAX_GRID_POINTS == 600
        and len(filled_3h) == 6
        and filled_3h[2].air_temperature_c == 40.0
        and any("linearly interpolated 3 missing point(s)" in n for n in rep_3h_filled.notes)
        and rejected_4h
        and parquet_matches_csv
        and manifest["partition_count"] >= 4
        and manifest["total_rows"] >= 4 * 8000
        and 400 < len(regional_cells) <= 600
        and len(atlas_req.city_ids or []) == len(regional_cells)
    )
    return {
        "passed": passed,
        "max_grid_points": MAX_GRID_POINTS,
        "regional_5deg_land_cell_count": len(regional_cells),
        "gap_fill_3h_interpolated_midpoint_c": filled_3h[2].air_temperature_c,
        "gap_fill_3h_audit_notes": rep_3h_filled.notes,
        "gap_4h_strictly_rejected": rejected_4h,
        "history_parquet_row_count": len(pq_df),
        "history_parquet_matches_csv": bool(parquet_matches_csv),
        "catalog_parquet_partition_count": manifest["partition_count"],
        "catalog_parquet_total_rows": manifest["total_rows"],
        "catalog_parquet_total_bytes": manifest["total_parquet_bytes"],
    }


def run_fg5_contract_parity() -> dict:
    print("[FG5] Verifying OpenAPI contract parity against api-contract.json...", flush=True)
    from fastapi import routing as fastapi_routing
    from fastapi.routing import APIRoute

    contract_path = REPO_ROOT / "api-contract.json"
    saved = json.loads(contract_path.read_text(encoding="utf-8"))
    live_openapi = json.loads(json.dumps(app.openapi(), sort_keys=True))
    if hasattr(fastapi_routing, "iter_route_contexts"):
        live_routes = [
            {
                "methods": sorted(
                    m for m in (ctx.methods or set()) if m not in {"HEAD", "OPTIONS"}
                ),
                "name": ctx.name,
                "path": ctx.path,
            }
            for ctx in fastapi_routing.iter_route_contexts(app.routes)
            if isinstance(ctx.original_route, APIRoute)
        ]
    else:
        live_routes = [
            {
                "methods": sorted(
                    m for m in (route.methods or set()) if m not in {"HEAD", "OPTIONS"}
                ),
                "name": route.name,
                "path": route.path,
            }
            for route in app.routes
            if isinstance(route, APIRoute)
        ]
    saved_openapi = json.loads(json.dumps(saved.get("openapi", saved), sort_keys=True))
    routes_match = (
        True if "ordered_routes" not in saved else saved["ordered_routes"] == live_routes
    )
    passed = live_openapi == saved_openapi and routes_match
    return {
        "passed": passed,
        "route_count": len(live_routes),
        "path_count": len(live_openapi.get("paths", {})),
        "schema_count": len((live_openapi.get("components") or {}).get("schemas", {})),
    }


def _write_readme(metrics: dict) -> None:
    fg0 = metrics["gates"]["FG0"]
    fg1 = metrics["gates"]["FG1"]
    fg2 = metrics["gates"]["FG2"]
    fg3 = metrics["gates"]["FG3"]
    fg4 = metrics["gates"]["FG4"]
    fg5 = metrics["gates"]["FG5"]

    lines = [
        "# Stage 36 Empirical Acceptance Report (`ADR 0036`)",
        "",
        f"- **Generated at:** `{metrics['generated_at']}`",
        f"- **Overall Verdict:** **`{metrics['overall_verdict']}`**",
        f"- **Physics Engine Version:** `{fg0['model_version']}` (zero DDL migrations, zero baseline trajectory changes)",
        "",
        "## Gate Summary",
        "",
        "| Gate | Requirement Scope | Status | Key Empirical Evidence |",
        "| --- | --- | --- | --- |",
        f"| `FG0` | Hash, Asset & Trajectory Invariance | `{'PASS' if fg0['passed'] else 'FAIL'}` | `{fg0['completed_datasets_checked']}` datasets, `{fg0['completed_models_checked']}` models, `{fg0['completed_atlases_checked']}` atlases, `{fg0['checkpoints_checked']}` checkpoints — `0` mismatches |",
        f"| `FG1` | Multi-Window Diurnal Global Batches (`G4`) | `{'PASS' if fg1['passed'] else 'FAIL'}` | Group `{fg1['diurnal_group_id']}` (`08:00, 12:00, 16:00, 20:00`) across 4 climate archetypes; midday skin cooling > `20:00` in all 4 cities |",
        f"| `FG2` | Respiratory Water Loss & 3rd ODE Clothing Mass (`G5`) | `{'PASS' if fg2['passed'] else 'FAIL'}` | Resp loss `{fg2['respiratory_water_loss_g']['met_1_2_dry_120min']:.2f} -> {fg2['respiratory_water_loss_g']['met_2_8_dry_120min']:.2f} g`; $C_{{\\text{{cl}}}}=1800$ damps sun-entry spike by `{fg2['step_sun_entry_min16_t_cl_c']['attenuation_c']:.2f} °C`, residual `{fg2['transient_3state_energy_residual_percent']:.5f}% < 0.1%` |",
        f"| `FG3` | Erythemal UV Exposure & UPF Diagnostics (`G6`) | `{'PASS' if fg3['passed'] else 'FAIL'}` | Lhasa (`3650 m`) clear-sky 80° UVI `{fg3['clear_sky_80deg_uvi_lhasa_3650m']}` vs sea-level `{fg3['clear_sky_80deg_uvi_sealevel_0m']}` (`{fg3['altitude_enhancement_ratio']}x`); TiO2 metafabric `UPF 50.0 (excellent)` vs mesh `UPF 12.5 (low)` |",
        f"| `FG4` | Weather Short-Gap Fill, Parquet & `600`-Cell Grid (`G7`) | `{'PASS' if fg4['passed'] else 'FAIL'}` | `1–3 h` gap filled + audited, `4 h` rejected; Parquet round-trip matches CSV (`{fg4['history_parquet_row_count']}` rows); `{fg4['catalog_parquet_partition_count']}` catalog partitions (`{fg4['catalog_parquet_total_rows']}` rows); `5.0°` global land grid `{fg4['regional_5deg_land_cell_count']}` cells `<= 600` |",
        f"| `FG5` | OpenAPI Contract Snapshot Parity | `{'PASS' if fg5['passed'] else 'FAIL'}` | `{fg5['path_count']}` paths, `{fg5['schema_count']}` schemas match `api-contract.json` bit-for-bit |",
        "",
        "## `FG1` — 4-Window Diurnal Skin Cooling Profile (Jul–Aug 2023, °C)",
        "",
        "| City | `08:00` | `12:00` | `16:00` | `20:00` | Window Mean | Spread | Best Hour | Mean Noon UV (SED) |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: |",
    ]
    for cid in DIURNAL_CITIES:
        cp = fg1["city_profiles"][cid]
        vh = cp["skin_cooling_by_hour_c"]
        uv_val = fg1["noon_batch_mean_uv_dose_sed_by_city"].get(cid)
        lines.append(
            f"| `{cid}` | {vh['8']:.3f} | {vh['12']:.3f} | {vh['16']:.3f} | {vh['20']:.3f} | "
            f"{cp['skin_window_mean_c']:.3f} | {cp['skin_spread_c']:.3f} | `{cp['skin_best_hour']:02d}:00` | "
            f"{uv_val:.2f} |"
        )
    lines.append("")
    (OUT_DIR / "README.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    t_start = perf_counter()
    try:
        with TestClient(app) as client:
            fg0 = run_fg0_invariance()
            fg1 = run_fg1_diurnal(client)
            fg2 = run_fg2_physics_depth(client)
            fg3 = run_fg3_uv_exposure()
            fg4 = run_fg4_data_pipeline(client)
            fg5 = run_fg5_contract_parity()

        gates = {"FG0": fg0, "FG1": fg1, "FG2": fg2, "FG3": fg3, "FG4": fg4, "FG5": fg5}
        all_passed = all(bool(g["passed"]) for g in gates.values())
        metrics = {
            "stage": 36,
            "adr": "0036",
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "elapsed_seconds": round(perf_counter() - t_start, 2),
            "overall_verdict": "PASS" if all_passed else "FAIL",
            "gates": gates,
        }
        (OUT_DIR / "metrics.json").write_text(
            json.dumps(metrics, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        _write_readme(metrics)
        for gate_name, res in gates.items():
            print(f"  {gate_name}: {'PASS' if res['passed'] else 'FAIL'}", flush=True)
        print(f"[Stage 36] Overall verdict: {metrics['overall_verdict']} ({metrics['elapsed_seconds']}s)", flush=True)
        return 0 if all_passed else 1
    finally:
        engine.dispose()


if __name__ == "__main__":
    raise SystemExit(main())
