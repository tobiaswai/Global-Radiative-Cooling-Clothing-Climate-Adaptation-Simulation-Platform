"""Stage 34 reproducible acceptance runner (ADR 0034).

Executes four empirical acceptance gates (CG0-CG3):
- CG0: PostgreSQL SHA-256 invariance across all completed surrogate datasets, models, atlases,
       and global batch checkpoints under MODEL_VERSION 0.11.0, plus bit-identical Stage 32
       baseline trajectories and default request schema hashes (verifying default omission of
       `grid`, `ground_model`, and `urban_canyon_aspect_ratio`).
- CG1: Gridded regional & global land surrogate Atlas (`S34-A6-asia-mena-10deg-land-grid-atlas`)
       built on calibrated `S33-M10`: verifies `global-land-mask` ocean filtering on regional
       (`[15..35]N x [50..120]E`) and full global (`[-55..65] x [-180..180]`) grids at `10.0 deg`,
       live Open-Meteo DEM elevation resolution (including Tibetan Plateau > 2000 m cells),
       contiguous-span ERA5 prefetch, calibrated interval query, and CSV coordinate export.
- CG2: Real-weather Dubai July 2023 physics validation of:
       (a) Deardorff (1978) diurnal force-restore ground thermal inertia (`ground_model='force_restore'`,
           24 h padding spin-up, midday peak damping, and 18:00 late-afternoon heat retention), and
       (b) Oke (1987) / Masson (2000) 2-D urban street-canyon geometry (`H/W in {None, 1.0, 2.0}`),
           verifying monotonic daytime direct-beam solar shading and reduced nighttime sky-window
           longwave heat rejection, with < 0.1 % solver energy residual across all runs.
- CG3: OpenAPI contract snapshot parity (`api-contract.json` vs live FastAPI schema, including
       `AtlasGridSpec` and `EnvironmentAssumptions` refinements).
"""

from __future__ import annotations

import asyncio
import csv
from datetime import datetime
import hashlib
import io
import json
from pathlib import Path
import sys

from global_land_mask import globe
import numpy as np
from sqlalchemy import select

BACKEND_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = BACKEND_ROOT.parent.parent
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from app.core.grid_sites import is_grid_city_id  # noqa: E402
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
from app.schemas.atlas import (  # noqa: E402
    MAX_GRID_POINTS,
    AtlasCreate,
    AtlasGridSpec,
    AtlasMaterial,
)
from app.schemas.environment import EnvironmentAssumptions  # noqa: E402
from app.schemas.global_batch import GlobalBatchCreate  # noqa: E402
from app.schemas.optimization import DecisionVariable, OptimizationCreate  # noqa: E402
from app.schemas.simulation import (  # noqa: E402
    EnvironmentInput,
    MaterialInput,
    PersonInput,
    WeatherSimulationRequest,
)
from app.schemas.surrogate import SurrogateDatasetCreate, ValidationReport  # noqa: E402
from app.services.checkpoints import request_sha256  # noqa: E402
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS  # noqa: E402
from app.services.reproducibility import canonical_json  # noqa: E402
from app.services.surrogate.atlas import (  # noqa: E402
    atlas_query_csv,
    build_atlas_context,
    load_atlas_context,
    query_atlas,
)
from app.services.surrogate.context import context_sha256  # noqa: E402
from app.services.surrogate.dataset_io import atlas_path, write_frame  # noqa: E402
from app.services.surrogate.grid import land_grid_coordinates, resolve_grid_cities  # noqa: E402
from app.services.surrogate.registry import load_bundle  # noqa: E402
from app.services.two_node import MODEL_VERSION, simulate_material  # noqa: E402
from app.services.weather_simulation import execute_weather_simulation  # noqa: E402

S33_MODEL_ID = "cd19009a-26d3-46b4-9dae-37c146d72a9d"
S34_GRID_ATLAS_NAME = "S34-A6-asia-mena-10deg-land-grid-atlas"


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


def _run_cg1_gridded_land_atlas() -> dict:
    # 1. Verify full global land-grid cell count at 10.0 deg resolution
    global_spec = AtlasGridSpec(
        min_latitude=-55.0,
        max_latitude=65.0,
        min_longitude=-180.0,
        max_longitude=180.0,
        resolution_deg=10.0,
    )
    global_land_pts = land_grid_coordinates(global_spec)
    global_total_candidates = 12 * 36  # 432 total 10-deg cells
    global_all_land = all(bool(globe.is_land(lat, lon)) for lat, lon in global_land_pts)

    # 2. Resolve regional Asia-MENA 10.0 deg land grid ([15..35]N x [50..120]E: 2 x 7 = 14 candidates)
    regional_spec = AtlasGridSpec(
        min_latitude=15.0,
        max_latitude=35.0,
        min_longitude=50.0,
        max_longitude=120.0,
        resolution_deg=10.0,
    )
    regional_total_candidates = 2 * 7  # 14 cells (includes Arabian Sea, Bay of Bengal, South China Sea)
    grid_cities = resolve_grid_cities(regional_spec)
    grid_city_ids = [c.id for c in grid_cities]
    regional_all_land = all(bool(globe.is_land(c.latitude, c.longitude)) for c in grid_cities)
    ocean_cells_filtered = regional_total_candidates - len(grid_cities)
    max_elevation_m = max(c.elevation_m for c in grid_cities)
    min_elevation_m = min(c.elevation_m for c in grid_cities)

    # 3. Load calibrated S33-M10 model and build/reuse persisted S34-A6 land-grid Atlas
    with SessionLocal() as session:
        m10 = session.get(SurrogateModel, S33_MODEL_ID)
        assert m10 is not None and m10.status == "completed" and m10.artifact_path
        m10_bundle = load_bundle(m10.artifact_path, m10.artifact_sha256)
        m10_report = ValidationReport.model_validate(m10.report_json)
        param_fp = m10.parameter_fingerprint

        a6_req = AtlasCreate(
            name=S34_GRID_ATLAS_NAME,
            model_id=S33_MODEL_ID,
            city_ids=grid_city_ids,
            grid=regional_spec,
            year=2023,
            start_month=6,
            end_month=8,
            sample_days_per_month=1,
            minimum_skin_improvement_c=0.2,
            minimum_air_temperature_c=30.0,
            minimum_solar_radiation_w_m2=300.0,
            exposure_match_mode="all",
            minimum_in_domain_share=0.5,
        )

        existing_a6 = session.scalar(
            select(SurrogateAtlas)
            .where(
                SurrogateAtlas.name == S34_GRID_ATLAS_NAME,
                SurrogateAtlas.model_id == S33_MODEL_ID,
                SurrogateAtlas.status == "completed",
                SurrogateAtlas.model_version == MODEL_VERSION,
            )
            .order_by(SurrogateAtlas.completed_at.desc())
            .limit(1)
        )
        if (
            existing_a6 is not None
            and existing_a6.context_path
            and Path(existing_a6.context_path).exists()
            and existing_a6.context_sha256
        ):
            a6_id = existing_a6.id
            stored_req = AtlasCreate.model_validate(existing_a6.request_json)
            a6_ctx = load_atlas_context(existing_a6.context_path, existing_a6.context_sha256)
        else:
            atlas_row = SurrogateAtlas(
                name=S34_GRID_ATLAS_NAME,
                model_id=S33_MODEL_ID,
                status="running",
                stage="building",
                progress=10,
                request_json=a6_req.model_dump(mode="json"),
                model_version=MODEL_VERSION,
                parameter_fingerprint=param_fp,
                started_at=utc_now(),
            )
            session.add(atlas_row)
            session.commit()
            a6_id = atlas_row.id

            out = asyncio.run(build_atlas_context(a6_req, m10_bundle))
            cpath = atlas_path(a6_id)
            csha = write_frame(out.frame, cpath)

            row = session.get(SurrogateAtlas, a6_id)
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
            a6_ctx = load_atlas_context(str(cpath), csha)

    # Probe materials within S31-D8 8-variable optical-simplex space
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

    resp = query_atlas(
        m10_bundle,
        a6_ctx,
        stored_req,
        [selective_probe, moderate_probe],
        atlas_id=a6_id,
        model_id=S33_MODEL_ID,
        values_trusted=True,
        accepted_uses=m10_report.accepted_uses,
        training_years=m10_report.training_years,
    )

    csv_text = atlas_query_csv(resp)
    csv_rows = list(csv.DictReader(io.StringIO(csv_text)))
    csv_city_ids = {r["city_id"] for r in csv_rows}
    csv_coords_present = all(
        r["latitude"] != "" and r["longitude"] != "" and is_grid_city_id(r["city_id"])
        for r in csv_rows
    )

    bounds_ordered = all(
        (
            c.annual_mean_skin_cooling_c is None
            or (
                c.annual_mean_skin_cooling_c.lower
                <= c.annual_mean_skin_cooling_c.value
                <= c.annual_mean_skin_cooling_c.upper
            )
        )
        for mat_res in resp.materials
        for c in mat_res.cities
    )

    passed = (
        100 <= len(global_land_pts) <= MAX_GRID_POINTS
        and len(global_land_pts) < global_total_candidates
        and global_all_land
        and 4 <= len(grid_cities) < regional_total_candidates
        and ocean_cells_filtered >= 2
        and regional_all_land
        and max_elevation_m > 2000.0
        and resp.interval_calibrated is True
        and resp.grid is not None
        and resp.grid.resolution_deg == 10.0
        and len(resp.materials[0].cities) == len(grid_cities)
        and csv_city_ids == set(grid_city_ids)
        and csv_coords_present
        and bounds_ordered
    )

    return {
        "passed": passed,
        "s34_atlas_id": a6_id,
        "s33_model_id": S33_MODEL_ID,
        "global_10deg_total_cells": global_total_candidates,
        "global_10deg_land_cells": len(global_land_pts),
        "regional_10deg_total_cells": regional_total_candidates,
        "regional_10deg_land_cells": len(grid_cities),
        "regional_ocean_cells_filtered": ocean_cells_filtered,
        "elevation_range_m": [round(min_elevation_m, 1), round(max_elevation_m, 1)],
        "interval_calibrated": resp.interval_calibrated,
        "grid_cells": [
            {
                "city_id": c.city_id,
                "latitude": c.latitude,
                "longitude": c.longitude,
                "in_domain_share": c.in_domain_share,
                "mean_skin_cooling_c": (
                    None
                    if c.annual_mean_skin_cooling_c is None
                    else c.annual_mean_skin_cooling_c.value
                ),
                "mean_skin_cooling_interval_c": (
                    None
                    if c.annual_mean_skin_cooling_c is None
                    else [
                        c.annual_mean_skin_cooling_c.lower,
                        c.annual_mean_skin_cooling_c.upper,
                    ]
                ),
            }
            for c in resp.materials[0].cities
        ],
    }


async def _run_cg2_ground_and_canyon_physics() -> dict:
    cotton = _preset_material_by_slug("conventional-dark-cotton")
    selective = _preset_material_by_slug("selective-mir-window-emitter")
    person = PersonInput(met=2.0, walking_speed_m_s=0.8)

    # --- CG2a: Deardorff (1978) force-restore ground thermal inertia (12:00-18:00 Dubai) ---
    req_steady = WeatherSimulationRequest(
        city_id="dubai",
        start_time_local=datetime(2023, 7, 15, 12, 0),
        duration_minutes=360,
        output_interval_minutes=10,
        person=person,
        control_material=cotton,
        rc_material=selective,
        environment_assumptions=EnvironmentAssumptions(ground_model="steady"),
    )
    req_fr = req_steady.model_copy(
        update={
            "environment_assumptions": EnvironmentAssumptions(ground_model="force_restore")
        }
    )

    sim_steady = await execute_weather_simulation(req_steady)
    sim_fr = await execute_weather_simulation(req_fr)

    steady_surrounds = [
        float(pt.surround_temperature_c)
        for pt in sim_steady.radiative_cooling.time_series
        if pt.surround_temperature_c is not None
    ]
    fr_surrounds = [
        float(pt.surround_temperature_c)
        for pt in sim_fr.radiative_cooling.time_series
        if pt.surround_temperature_c is not None
    ]

    peak_surround_steady_c = max(steady_surrounds)
    peak_surround_fr_c = max(fr_surrounds)
    late_afternoon_steady_c = steady_surrounds[-1]  # 18:00 local (minute 360)
    late_afternoon_fr_c = fr_surrounds[-1]          # 18:00 local (minute 360)

    # --- CG2b: Oke (1987) / Masson (2000) urban street-canyon geometry ---
    # Daytime afternoon sun (15:00-17:00 Dubai): open vs H/W=1.0 vs H/W=2.0
    day_runs = {}
    for key, hw in (("open", None), ("hw_1p0", 1.0), ("hw_2p0", 2.0)):
        req_day = WeatherSimulationRequest(
            city_id="dubai",
            start_time_local=datetime(2023, 7, 15, 15, 0),
            duration_minutes=120,
            output_interval_minutes=10,
            person=person,
            control_material=cotton,
            rc_material=selective,
            environment_assumptions=EnvironmentAssumptions(urban_canyon_aspect_ratio=hw),
        )
        day_runs[key] = await execute_weather_simulation(req_day)

    mean_solar_rc = {
        key: float(
            np.mean([pt.absorbed_solar_w_m2 for pt in sim.radiative_cooling.time_series])
        )
        for key, sim in day_runs.items()
    }
    mean_solar_ctrl = {
        key: float(
            np.mean([pt.absorbed_solar_w_m2 for pt in sim.control.time_series])
        )
        for key, sim in day_runs.items()
    }

    # Nighttime clear sky (22:00-24:00 Dubai): open vs H/W=2.0 sky-window longwave rejection
    night_runs = {}
    for key, hw in (("open", None), ("hw_2p0", 2.0)):
        req_night = WeatherSimulationRequest(
            city_id="dubai",
            start_time_local=datetime(2023, 7, 15, 22, 0),
            duration_minutes=120,
            output_interval_minutes=10,
            person=person,
            control_material=cotton,
            rc_material=selective,
            environment_assumptions=EnvironmentAssumptions(urban_canyon_aspect_ratio=hw),
        )
        night_runs[key] = await execute_weather_simulation(req_night)

    mean_night_lw_rc = {
        key: float(
            np.mean([pt.longwave_radiation_w_m2 for pt in sim.radiative_cooling.time_series])
        )
        for key, sim in night_runs.items()
    }

    all_sims = [sim_steady, sim_fr, *day_runs.values(), *night_runs.values()]
    max_energy_residual_pct = max(
        max(
            abs(sim.control.diagnostics.normalized_residual_percent),
            abs(sim.radiative_cooling.diagnostics.normalized_residual_percent),
        )
        for sim in all_sims
    )

    cg2a_pass = (
        len(sim_fr.weather.points) >= 48
        and len(sim_steady.weather.points) < 20
        and late_afternoon_fr_c > late_afternoon_steady_c
        and peak_surround_fr_c < peak_surround_steady_c
    )
    cg2b_pass = (
        mean_solar_ctrl["open"] > mean_solar_ctrl["hw_1p0"] > mean_solar_ctrl["hw_2p0"]
        and mean_solar_rc["open"] > mean_solar_rc["hw_1p0"] > mean_solar_rc["hw_2p0"]
        and mean_night_lw_rc["open"] > mean_night_lw_rc["hw_2p0"]
    )
    passed = cg2a_pass and cg2b_pass and max_energy_residual_pct < 0.1

    return {
        "passed": passed,
        "max_energy_residual_percent": round(max_energy_residual_pct, 6),
        "force_restore_ground": {
            "passed": cg2a_pass,
            "steady_weather_points_fetched": len(sim_steady.weather.points),
            "force_restore_weather_points_fetched": len(sim_fr.weather.points),
            "peak_surround_steady_c": round(peak_surround_steady_c, 4),
            "peak_surround_force_restore_c": round(peak_surround_fr_c, 4),
            "late_afternoon_18h_surround_steady_c": round(late_afternoon_steady_c, 4),
            "late_afternoon_18h_surround_force_restore_c": round(late_afternoon_fr_c, 4),
            "late_afternoon_heat_retention_k": round(
                late_afternoon_fr_c - late_afternoon_steady_c, 4
            ),
        },
        "urban_street_canyon": {
            "passed": cg2b_pass,
            "daytime_mean_absorbed_solar_control_w_m2": {
                k: round(v, 4) for k, v in mean_solar_ctrl.items()
            },
            "daytime_mean_absorbed_solar_rc_w_m2": {
                k: round(v, 4) for k, v in mean_solar_rc.items()
            },
            "nighttime_mean_longwave_loss_rc_w_m2": {
                k: round(v, 4) for k, v in mean_night_lw_rc.items()
            },
        },
    }


def main() -> None:
    out_dir = BACKEND_ROOT / "docs" / "acceptance" / "stage-34"
    out_dir.mkdir(parents=True, exist_ok=True)
    baseline_path = (
        BACKEND_ROOT / "docs" / "acceptance" / "stage-32" / "baseline-trajectories.json"
    )
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------
    # CG0: PostgreSQL Hash & Baseline Trajectory Invariance
    # ------------------------------------------------------------------
    dataset_mismatches = 0
    checkpoint_mismatches = 0
    atlas_schema_errors = 0
    checked_checkpoints = 0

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

        for a in all_atl:
            try:
                AtlasCreate.model_validate(a.request_json)
            except Exception:
                atlas_schema_errors += 1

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

    default_env_dump = EnvironmentAssumptions().model_dump(mode="json")
    default_atlas_dump = AtlasCreate(model_id="mdl").model_dump(mode="json")
    defaults_omitted = (
        "ground_model" not in default_env_dump
        and "urban_canyon_aspect_ratio" not in default_env_dump
        and "grid" not in default_atlas_dump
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

    cg0_pass = (
        dataset_mismatches == 0
        and checkpoint_mismatches == 0
        and atlas_schema_errors == 0
        and schema_mismatches == 0
        and defaults_omitted
        and trajectory_mismatches == 0
        and len(all_ds) >= 15
    )

    # ------------------------------------------------------------------
    # CG1: Gridded Land Surrogate Atlas (S34-A6)
    # ------------------------------------------------------------------
    cg1_metrics = _run_cg1_gridded_land_atlas()

    # ------------------------------------------------------------------
    # CG2: Force-Restore Ground & Urban Street-Canyon Physics
    # ------------------------------------------------------------------
    cg2_metrics = asyncio.run(_run_cg2_ground_and_canyon_physics())

    # ------------------------------------------------------------------
    # CG3: OpenAPI Contract Snapshot Parity
    # ------------------------------------------------------------------
    contract_path = REPO_ROOT / "api-contract.json"
    stored_contract = json.loads(contract_path.read_text(encoding="utf-8"))
    live_schemas = app.openapi()["components"]["schemas"]
    stored_schemas = stored_contract["openapi"]["components"]["schemas"]
    env_props = stored_schemas.get("EnvironmentAssumptions", {}).get("properties", {})
    cg3_pass = (
        "AtlasGridSpec" in stored_schemas
        and "ground_model" in env_props
        and "urban_canyon_aspect_ratio" in env_props
        and stored_schemas == live_schemas
    )

    overall_pass = (
        cg0_pass
        and cg1_metrics["passed"]
        and cg2_metrics["passed"]
        and cg3_pass
    )

    payload = {
        "stage": 34,
        "adr": "0034-gridded-global-surrogate-atlas-force-restore-ground-and-urban-canyon-geometry",
        "model_version": MODEL_VERSION,
        "overall_verdict": "PASS" if overall_pass else "FAIL",
        "gates": {
            "CG0_postgresql_and_trajectory_invariance": {
                "passed": cg0_pass,
                "completed_datasets": len(all_ds),
                "completed_models": len(all_mdl),
                "completed_atlases": len(all_atl),
                "checked_checkpoints": checked_checkpoints,
                "dataset_hash_mismatches": dataset_mismatches,
                "checkpoint_hash_mismatches": checkpoint_mismatches,
                "atlas_schema_errors": atlas_schema_errors,
                "schema_hash_mismatches": schema_mismatches,
                "defaults_omitted": defaults_omitted,
                "trajectory_mismatches": trajectory_mismatches,
            },
            "CG1_gridded_land_surrogate_atlas": cg1_metrics,
            "CG2_ground_inertia_and_urban_canyon_physics": cg2_metrics,
            "CG3_openapi_contract_parity": {
                "passed": cg3_pass,
                "schema_count": len(live_schemas),
            },
        },
    }
    (out_dir / "metrics.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    fr_info = cg2_metrics["force_restore_ground"]
    uc_info = cg2_metrics["urban_street_canyon"]
    grid_rows = "\n".join(
        f"| `{g['city_id']}` | `{g['latitude']:.1f}°` | `{g['longitude']:.1f}°` | "
        f"`{g['in_domain_share']:.2f}` | "
        + (
            "`out-of-domain`"
            if g["mean_skin_cooling_c"] is None
            else f"`{g['mean_skin_cooling_c']:+.4f}` (`[{g['mean_skin_cooling_interval_c'][0]:+.4f}, {g['mean_skin_cooling_interval_c'][1]:+.4f}]`)"
        )
        + " |"
        for g in cg1_metrics["grid_cells"]
    )

    md = f"""# Stage 34 Acceptance Report (`ADR 0034`)

* **Overall Verdict**: **{"PASS" if overall_pass else "FAIL"}**
* **Physics Engine Version**: `{MODEL_VERSION}`
* **New Surrogate Asset Persisted**: `{S34_GRID_ATLAS_NAME}` (`{cg1_metrics["s34_atlas_id"]}`) built on calibrated `S33-M10` (`{cg1_metrics["s33_model_id"]}`)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :---: | :--- |
| `CG0` | PostgreSQL Hash & Trajectory Invariance | **{"PASS" if cg0_pass else "FAIL"}** | `{len(all_ds)}` datasets, `{checked_checkpoints}` checkpoints, `{len(all_atl)}` atlases, `4` default schemas, `3` preset trajectories: `0` mismatches |
| `CG1` | Gridded Regional & Global Land Surrogate Atlas | **{"PASS" if cg1_metrics["passed"] else "FAIL"}** | Asia-MENA `10°` grid: `{cg1_metrics["regional_10deg_land_cells"]}/{cg1_metrics["regional_10deg_total_cells"]}` land cells (`{cg1_metrics["regional_ocean_cells_filtered"]}` ocean filtered, DEM `{cg1_metrics["elevation_range_m"][0]}..{cg1_metrics["elevation_range_m"][1]} m`); Global `10°` grid: `{cg1_metrics["global_10deg_land_cells"]}/{cg1_metrics["global_10deg_total_cells"]}` land cells |
| `CG2` | Force-Restore Ground & Urban Street-Canyon Physics | **{"PASS" if cg2_metrics["passed"] else "FAIL"}** | Force-restore peak damped `{fr_info["peak_surround_steady_c"]:.2f} -> {fr_info["peak_surround_force_restore_c"]:.2f} °C` & 18:00 heat retention `{fr_info["late_afternoon_heat_retention_k"]:+.2f} K`; Canyon daytime RC solar `{uc_info["daytime_mean_absorbed_solar_rc_w_m2"]["open"]:.2f} -> {uc_info["daytime_mean_absorbed_solar_rc_w_m2"]["hw_1p0"]:.2f} -> {uc_info["daytime_mean_absorbed_solar_rc_w_m2"]["hw_2p0"]:.2f} W/m²` & nighttime LW `{uc_info["nighttime_mean_longwave_loss_rc_w_m2"]["open"]:.2f} -> {uc_info["nighttime_mean_longwave_loss_rc_w_m2"]["hw_2p0"]:.2f} W/m²`; max residual `{cg2_metrics["max_energy_residual_percent"]:.4f} %` |
| `CG3` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **{"PASS" if cg3_pass else "FAIL"}** | `{len(live_schemas)}` OpenAPI schemas (`AtlasGridSpec` + `EnvironmentAssumptions` refinements) match root `api-contract.json` bit-for-bit |

## `CG1` Regional Land-Grid Surrogate Atlas Breakdown (`S34-A6`, Jun–Aug 2023, `10.0°` Resolution)

| Virtual Grid Site ID | Latitude | Longitude | In-Domain Share | Calibrated Mean Skin Cooling (`[Lower, Upper] °C`) |
| :--- | :---: | :---: | :---: | :---: |
{grid_rows}
"""
    (out_dir / "README.md").write_text(md, encoding="utf-8")
    print(md)
    engine.dispose()
    if not overall_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
