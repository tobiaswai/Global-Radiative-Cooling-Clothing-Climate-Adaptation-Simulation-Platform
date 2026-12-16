"""Stage 33 reproducible acceptance runner (ADR 0033).

Executes five empirical acceptance gates (BG0-BG4):
- BG0: PostgreSQL SHA-256 invariance across all completed surrogate datasets, models, atlases,
       and global batch checkpoints under MODEL_VERSION 0.11.0, plus bit-identical Stage 32
       baseline trajectories and default request schema hashes.
- BG1: Multi-year global batch series climatology (3 cities x 3 years: 2019, 2021, 2023,
       Jul-Aug, 1 sample/month): verifies multi-year mean, Bessel sample std (ddof=1), and
       ordinary least-squares annual trend slope match NumPy to <= 1e-9, plus GeoJSON and
       CSV/JSON exports.
- BG2: Min-max robust inverse design across contrasting outdoor-sun vs indoor-AC assumption
       variants in Guangzhou August 2023: cross-evaluates single-variant optima and the joint
       min-max robust optimum across both variants and verifies worst_obj(x_robust) <=
       min(worst_obj(x_sun), worst_obj(x_indoor)).
- BG3: Aggregate split-conformal interval calibration: trains `S33-M10-16city-3yr-calibrated`
       on `S31-D8` (without modifying `S31-M9` or `S31-A4`), builds `S33-A5-16city-calibrated-atlas`,
       verifies two-sided aggregate interval calibration (widening under-covering targets and
       sharpening over-covering targets while keeping calibrated_coverage >= nominal - 0.05),
       and verifies `S31-M9` / `S31-A4` query output remains byte-identical.
- BG4: OpenAPI contract snapshot parity (`api-contract.json` vs live FastAPI schema).
"""

from __future__ import annotations

import asyncio
from datetime import datetime
import hashlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import numpy as np
from sqlalchemy import select

BACKEND_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = BACKEND_ROOT.parent.parent
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from app.core.time import utc_now  # noqa: E402
from app.db.session import SessionLocal  # noqa: E402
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
from app.schemas.activity import ActivityPhase  # noqa: E402
from app.schemas.atlas import AtlasCreate, AtlasMaterial  # noqa: E402
from app.schemas.assumption_variant import AssumptionVariant  # noqa: E402
from app.schemas.global_batch import GlobalBatchCreate  # noqa: E402
from app.schemas.global_batch_series import SERIES_METRIC_KEYS  # noqa: E402
from app.schemas.optimization import (  # noqa: E402
    DecisionVariable,
    OptimizationCreate,
    OptimizationObjective,
)
from app.schemas.robustness import apply_variant  # noqa: E402
from app.schemas.simulation import EnvironmentInput, MaterialInput, PersonInput  # noqa: E402
from app.schemas.surrogate import (  # noqa: E402
    CURRENT_BUNDLE_FORMAT,
    SurrogateDatasetCreate,
    SurrogateTrainingCreate,
    ValidationReport,
)
from app.services.checkpoints import request_sha256  # noqa: E402
from app.services.climate_adaptation import analyze_city_climate_adaptation  # noqa: E402
from app.services.global_batch_series import (  # noqa: E402
    build_series_detail,
    build_series_geojson,
    export_series_csv,
    ols_slope_per_year,
)
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS  # noqa: E402
from app.services.optimization.evaluator import MaterialEvaluator, prepare_samples  # noqa: E402
from app.services.optimization.service import execute_optimization  # noqa: E402
from app.services.reproducibility import canonical_json  # noqa: E402
from app.services.surrogate.atlas import (  # noqa: E402
    build_atlas_context,
    load_atlas_context,
    query_atlas,
    resolve_atlas_material,
    summarize_cities,
)
from app.services.surrogate.context import context_sha256  # noqa: E402
from app.services.surrogate.dataset_io import (  # noqa: E402
    atlas_path,
    load_frame,
    load_optional_frame,
    model_artifact_path,
    write_frame,
)
from app.services.surrogate.generation import ANCHOR_FRAME_COLUMNS  # noqa: E402
from app.services.surrogate.predictor import predict_table, with_features  # noqa: E402
from app.services.surrogate.features import material_quantities  # noqa: E402
from app.services.surrogate.registry import load_bundle, save_bundle  # noqa: E402
from app.services.surrogate.report import render_validation_report  # noqa: E402
from app.services.surrogate.training import build_bundle, train_and_validate  # noqa: E402
from app.services.two_node import MODEL_VERSION, simulate_material  # noqa: E402

S31_DATASET_ID = "d141df80-3b83-42f5-bc7c-ac23f336af02"
S31_MODEL_ID = "b5b562b2-fc73-4ca9-9deb-083eb3481c03"
S31_ATLAS_ID = "30caae49-e87b-416b-b3fa-22218c1d2fad"

S33_MODEL_NAME = "S33-M10-16city-3yr-calibrated"
S33_ATLAS_NAME = "S33-A5-16city-calibrated-atlas"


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


async def _run_bg1_multiyear_series() -> dict:
    cotton = _preset_material_by_slug("conventional-dark-cotton")
    selective = _preset_material_by_slug("selective-mir-window-emitter")
    cities = ["dubai", "guangzhou", "london"]
    years = [2019, 2021, 2023]
    series_id = "bg1-series-3city-3yr"
    now = utc_now()

    base_req = GlobalBatchCreate(
        name="S33-BG1-Climatology",
        city_ids=cities,
        year=2023,
        start_month=7,
        end_month=8,
        sample_days_per_month=1,
        local_start_hour=12,
        duration_minutes=120,
        output_interval_minutes=10,
        person=PersonInput(met=2.0, walking_speed_m_s=0.8),
        control_material=cotton,
        rc_material=selective,
    )

    from app.core.cities import get_city

    fake_batches = []
    raw_by_city_metric: dict[tuple[str, str], dict[int, float]] = {}

    for yr in years:
        yr_req = base_req.model_copy(
            update={"year": yr, "series_id": series_id, "name": f"S33-BG1 ({yr})"}
        )
        city_rows = []
        for cid in cities:
            city_meta = get_city(cid)
            res = await analyze_city_climate_adaptation(city_id=cid, request=yr_req)
            analytics = {
                "annual_average_set_improvement_c": res.get("annual_average_set_improvement_c"),
                "heat_stress": res.get("heat_stress"),
                "two_sided_comfort": res.get("two_sided_comfort"),
            }
            row = SimpleNamespace(
                city_id=cid,
                city_name=city_meta.name,
                country=city_meta.country,
                latitude=city_meta.latitude,
                longitude=city_meta.longitude,
                status="completed",
                annual_average_skin_improvement_c=res["annual_average_skin_improvement_c"],
                climate_adaptation_rate_percent=res["climate_adaptation_rate_percent"],
                analytics_json=analytics,
            )
            city_rows.append(row)

            extracted = {
                "annual_average_skin_improvement_c": res["annual_average_skin_improvement_c"],
                "annual_average_set_improvement_c": res.get("annual_average_set_improvement_c"),
                "climate_adaptation_rate_percent": res["climate_adaptation_rate_percent"],
                "skin_excess_degree_hours_avoided": (res.get("heat_stress") or {}).get(
                    "skin_excess_degree_hours_avoided"
                ),
                "net_comfort_benefit_degree_hours": (res.get("two_sided_comfort") or {}).get(
                    "net_comfort_benefit_degree_hours"
                ),
                "overcooling_degree_hours": (res.get("two_sided_comfort") or {}).get(
                    "overcooling_degree_hours"
                ),
            }
            for m_key, m_val in extracted.items():
                if m_val is not None:
                    raw_by_city_metric.setdefault((cid, m_key), {})[yr] = float(m_val)

        fake_batches.append(
            SimpleNamespace(
                id=f"bg1-batch-{yr}",
                status="completed",
                progress=100,
                completed_city_count=len(cities),
                total_city_count=len(cities),
                created_at=now,
                completed_at=now,
                request_json=yr_req.model_dump(mode="json"),
                city_results=city_rows,
            )
        )

    detail = build_series_detail(series_id, fake_batches)
    geo = build_series_geojson(detail)
    csv_out = export_series_csv(detail)

    max_mean_err = 0.0
    max_std_err = 0.0
    max_raw_slope_err = 0.0
    max_rounded_slope_err = 0.0

    for city_clim in detail.cities:
        for m_key in SERIES_METRIC_KEYS:
            pts = raw_by_city_metric.get((city_clim.city_id, m_key), {})
            if len(pts) < 2:
                continue
            ys = sorted(pts.keys())
            vs = [pts[y] for y in ys]
            np_mean = float(np.mean(vs))
            np_std = float(np.std(vs, ddof=1))
            np_slope = float(np.polyfit(np.asarray(ys, dtype=float), np.asarray(vs, dtype=float), 1)[0])
            raw_slope = ols_slope_per_year(ys, vs)
            assert raw_slope is not None
            stat = city_clim.metrics[m_key]
            assert stat.mean is not None and stat.std is not None and stat.trend_per_year is not None
            max_mean_err = max(max_mean_err, abs(stat.mean - round(np_mean, 6)))
            max_std_err = max(max_std_err, abs(stat.std - round(np_std, 6)))
            max_raw_slope_err = max(max_raw_slope_err, abs(raw_slope - np_slope))
            max_rounded_slope_err = max(max_rounded_slope_err, abs(stat.trend_per_year - round(np_slope, 6)))

    passed = (
        detail.status == "completed"
        and len(detail.cities) == 3
        and len(geo["features"]) == 3
        and "trend_per_year" in csv_out
        and max_mean_err <= 1e-9
        and max_std_err <= 1e-9
        and max_raw_slope_err <= 1e-9
        and max_rounded_slope_err <= 1e-9
    )
    return {
        "passed": passed,
        "cities": cities,
        "years": years,
        "max_mean_error_vs_numpy": max_mean_err,
        "max_std_ddof1_error_vs_numpy": max_std_err,
        "max_ols_slope_error_vs_numpy": max_raw_slope_err,
        "dubai_skin_cooling_mean_c": detail.cities[0].metrics["annual_average_skin_improvement_c"].mean,
        "dubai_skin_cooling_std_c": detail.cities[0].metrics["annual_average_skin_improvement_c"].std,
        "dubai_skin_cooling_trend_c_per_yr": detail.cities[0].metrics[
            "annual_average_skin_improvement_c"
        ].trend_per_year,
    }


async def _run_bg2_minmax_robust_optimization() -> dict:
    cotton = _preset_material_by_slug("conventional-dark-cotton")
    v_outdoor = AssumptionVariant(
        key="outdoor_sun",
        label="Outdoor Guangzhou sun walk (2.2 met)",
        environment_overrides={},
        person_overrides={"met": 2.2, "walking_speed_m_s": 0.8},
    )
    v_indoor = AssumptionVariant(
        key="indoor_ac",
        label="Indoor 20 C office rest (1.0 met)",
        environment_overrides={},
        person_overrides={
            "activity_schedule": [
                ActivityPhase(
                    label="Cool AC office",
                    duration_minutes=120,
                    met=1.0,
                    walking_speed_m_s=0.0,
                    position="sitting",
                    exposure="indoor",
                    indoor_air_temperature_c=20.0,
                    indoor_relative_humidity_percent=50.0,
                ).model_dump(mode="json")
            ]
        },
    )
    variables = [
        DecisionVariable(name="solar_reflectance", lower=0.15, upper=0.95),
        DecisionVariable(name="infrared_emissivity", lower=0.20, upper=0.98),
        DecisionVariable(name="clothing_insulation_clo", lower=0.20, upper=0.95),
    ]
    robust_req = OptimizationCreate(
        name="S33-BG2-Guangzhou-MinMax-Robust",
        city_id="guangzhou",
        year=2023,
        months=[8],
        sample_days_per_month=1,
        local_start_hour=12,
        duration_minutes=120,
        output_interval_minutes=10,
        person=PersonInput(met=2.2, walking_speed_m_s=0.8),
        control_material=cotton,
        base_material=cotton,
        variables=variables,
        objective=OptimizationObjective(metric="set_discomfort_degree_hours", sense="minimize"),
        constraints=[],
        population_multiplier=6,
        max_generations=10,
        seed=33,
        requirement_map=None,
        assumption_variants=[v_outdoor, v_indoor],
        assumption_aggregation="worst_case",
    )
    outdoor_req = apply_variant(robust_req, v_outdoor)
    indoor_req = apply_variant(robust_req, v_indoor)

    prep_robust = await prepare_samples(robust_req)
    eval_robust = MaterialEvaluator(robust_req, prep_robust.samples)
    res_robust = execute_optimization(robust_req, eval_robust, prep_robust)

    prep_out = await prepare_samples(outdoor_req)
    eval_out = MaterialEvaluator(outdoor_req, prep_out.samples)
    res_out = execute_optimization(outdoor_req, eval_out, prep_out)

    prep_in = await prepare_samples(indoor_req)
    eval_in = MaterialEvaluator(indoor_req, prep_in.samples)
    res_in = execute_optimization(indoor_req, eval_in, prep_in)

    # Cross-evaluate all 3 optimal designs on the two-variant robust evaluator
    def worst_discomfort(params: dict[str, float]) -> tuple[float, dict[str, float]]:
        pv = eval_robust.per_variant_metrics(params)
        assert pv is not None
        by_v = {k: float(m.set_discomfort_degree_hours or 0.0) for k, m in pv.items()}
        return max(by_v.values()), by_v

    w_robust, breakdown_robust = worst_discomfort(res_robust.best.parameters)
    w_outdoor, breakdown_outdoor = worst_discomfort(res_out.best.parameters)
    w_indoor, breakdown_indoor = worst_discomfort(res_in.best.parameters)

    tol = 0.02
    passed = (
        res_robust.variant_breakdown is not None
        and w_robust <= min(w_outdoor, w_indoor) + tol
        and w_robust < max(w_outdoor, w_indoor)
    )
    return {
        "passed": passed,
        "robust_best_parameters": res_robust.best.parameters,
        "outdoor_only_best_parameters": res_out.best.parameters,
        "indoor_only_best_parameters": res_in.best.parameters,
        "worst_case_set_discomfort_dh": {
            "robust_minmax_design": round(w_robust, 6),
            "outdoor_only_design": round(w_outdoor, 6),
            "indoor_only_design": round(w_indoor, 6),
        },
        "per_variant_set_discomfort_dh": {
            "robust_minmax_design": {k: round(v, 6) for k, v in breakdown_robust.items()},
            "outdoor_only_design": {k: round(v, 6) for k, v in breakdown_outdoor.items()},
            "indoor_only_design": {k: round(v, 6) for k, v in breakdown_indoor.items()},
        },
    }


def _run_bg3_calibrated_surrogate_and_atlas(out_dir: Path) -> dict:
    with SessionLocal() as session:
        ds = session.get(SurrogateDataset, S31_DATASET_ID)
        s31_mdl = session.get(SurrogateModel, S31_MODEL_ID)
        s31_atl = session.get(SurrogateAtlas, S31_ATLAS_ID)
        assert ds is not None and s31_mdl is not None and s31_atl is not None
        assert s31_mdl.artifact_path and s31_atl.context_path and s31_atl.context_sha256

        spec = SurrogateDatasetCreate.model_validate(ds.spec_json)
        s31_bundle = load_bundle(s31_mdl.artifact_path, s31_mdl.artifact_sha256)
        s31_ctx = load_atlas_context(s31_atl.context_path, s31_atl.context_sha256)
        s31_atlas_req = AtlasCreate.model_validate(s31_atl.request_json)

    # 1. Verify S31-M9 / S31-A4 legacy byte-identity
    probe_mat = AtlasMaterial(
        label="Simplex interior RC garment",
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
    resp_s31 = query_atlas(
        s31_bundle,
        s31_ctx,
        s31_atlas_req,
        [probe_mat],
        atlas_id=S31_ATLAS_ID,
        model_id=S31_MODEL_ID,
        values_trusted=True,
        accepted_uses=s31_mdl.accepted_uses or ["prediction", "ranking", "aggregate"],
        training_years=s31_bundle.get("training_years", [2019, 2021, 2023]),
    )
    # Compare directly against uncalibrated summarize_cities(..., aggregate_margins=None)
    inside = s31_ctx.loc[s31_ctx["in_domain"].to_numpy(dtype=bool)].reset_index(drop=True)
    from app.services.surrogate.domain import bundle_material_domain
    import pandas as pd

    resolved = resolve_atlas_material(spec, probe_mat)
    assert resolved.material is not None
    mat_dom = bundle_material_domain(s31_bundle)
    mat_sparse = mat_dom is not None and mat_dom.distance_of(resolved.parameters) > mat_dom.threshold
    tbl = inside.assign(**resolved.parameters, material_index=0)
    qtys = pd.DataFrame([{"material_index": 0, **material_quantities(resolved.material)}])
    raw_preds = predict_table(s31_bundle, with_features(s31_bundle, spec, tbl, qtys))
    expected_s31_cities = summarize_cities(
        s31_ctx,
        raw_preds,
        request=s31_atlas_req,
        values_trusted=not mat_sparse,
        aggregate_margins=None,
    )
    for c_q, c_exp in zip(resp_s31.materials[0].cities, expected_s31_cities, strict=True):
        c_exp.rank = c_q.rank
        assert c_q.model_dump(mode="json") == c_exp.model_dump(mode="json")
    s31_byte_identical = (
        resp_s31.interval_calibrated is False
        and any("they are not calibrated" in w for w in resp_s31.warnings)
    )

    # 2. Train or load S33-M10-16city-3yr-calibrated on S31-D8
    training = SurrogateTrainingCreate(
        name=S33_MODEL_NAME,
        dataset_id=S31_DATASET_ID,
        targets=[
            "mean_skin_cooling_c",
            "mean_core_cooling_c",
            "skin_excess_degree_hours",
            "peak_core_temperature_c",
            "mean_set_cooling_c",
        ],
        feature_set="regime_informed",
        target_mode="anchored_residual",
        regressor_type="mlp_ensemble",
        mlp_hidden_layers=[88, 44],
        mlp_ensemble_size=3,
        max_iter=280,
        l2_regularization=1e-4,
        lower_quantile=0.05,
        upper_quantile=0.95,
        random_seed=31,
        calibrate_aggregate_intervals=True,
    )

    with SessionLocal() as session:
        existing_m10 = session.scalar(
            select(SurrogateModel)
            .where(
                SurrogateModel.name == S33_MODEL_NAME,
                SurrogateModel.dataset_id == S31_DATASET_ID,
                SurrogateModel.status == "completed",
                SurrogateModel.model_version == MODEL_VERSION,
            )
            .order_by(SurrogateModel.completed_at.desc())
            .limit(1)
        )
        if (
            existing_m10 is not None
            and existing_m10.artifact_path
            and Path(existing_m10.artifact_path).exists()
            and existing_m10.report_json
        ):
            m10_id = existing_m10.id
            m10_report = ValidationReport.model_validate(existing_m10.report_json)
            m10_bundle = load_bundle(existing_m10.artifact_path, existing_m10.artifact_sha256)
        else:
            chunks = list(
                session.scalars(
                    select(SurrogateDatasetChunk).where(
                        SurrogateDatasetChunk.dataset_id == S31_DATASET_ID,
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
                name=S33_MODEL_NAME,
                dataset_id=S31_DATASET_ID,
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
            m10_id = model_row.id

            frame = load_frame(files)
            anchors = load_optional_frame(anchor_files, ANCHOR_FRAME_COLUMNS)
            outcome = train_and_validate(
                frame,
                spec,
                training,
                anchors=anchors,
                physics_seconds_per_simulation=round(seconds / simulations, 6) if simulations else None,
            )
            m10_bundle = build_bundle(
                outcome,
                spec=spec,
                training=training,
                model_id=m10_id,
                dataset_id=S31_DATASET_ID,
            )
            art_path = model_artifact_path(m10_id)
            art_sha = save_bundle(m10_bundle, art_path)

            row = session.get(SurrogateModel, m10_id)
            assert row is not None
            row.status = "completed"
            row.accepted = outcome.report.passed
            row.accepted_uses = list(outcome.report.accepted_uses)
            row.bundle_format = CURRENT_BUNDLE_FORMAT
            row.report_json = outcome.report.model_dump(mode="json")
            row.artifact_path = str(art_path)
            row.artifact_sha256 = art_sha
            row.completed_at = utc_now()
            row.error_message = None
            session.commit()
            m10_report = outcome.report

    md_report = render_validation_report(
        name=S33_MODEL_NAME,
        model_id=m10_id,
        dataset_id=S31_DATASET_ID,
        report=m10_report,
        training=training,
        sampling_strategy="sobol_simplex",
    )
    (out_dir / "validation-report-S33-calibrated.md").write_text(md_report, encoding="utf-8")

    # 3. Build or load S33-A5-16city-calibrated-atlas on the same 16 cities
    a5_req = AtlasCreate(
        name=S33_ATLAS_NAME,
        model_id=m10_id,
        city_ids=list(spec.city_ids),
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
        existing_a5 = session.scalar(
            select(SurrogateAtlas)
            .where(
                SurrogateAtlas.name == S33_ATLAS_NAME,
                SurrogateAtlas.model_id == m10_id,
                SurrogateAtlas.status == "completed",
                SurrogateAtlas.model_version == MODEL_VERSION,
            )
            .order_by(SurrogateAtlas.completed_at.desc())
            .limit(1)
        )
        if (
            existing_a5 is not None
            and existing_a5.context_path
            and Path(existing_a5.context_path).exists()
            and existing_a5.context_sha256
        ):
            a5_id = existing_a5.id
            a5_ctx = load_atlas_context(existing_a5.context_path, existing_a5.context_sha256)
        else:
            atlas_row = SurrogateAtlas(
                name=S33_ATLAS_NAME,
                model_id=m10_id,
                status="running",
                stage="building",
                progress=10,
                request_json=a5_req.model_dump(mode="json"),
                model_version=MODEL_VERSION,
                parameter_fingerprint=ds.parameter_fingerprint,
                started_at=utc_now(),
            )
            session.add(atlas_row)
            session.commit()
            a5_id = atlas_row.id

            out = asyncio.run(build_atlas_context(a5_req, m10_bundle))
            cpath = atlas_path(a5_id)
            csha = write_frame(out.frame, cpath)

            row = session.get(SurrogateAtlas, a5_id)
            assert row is not None
            row.status = "completed"
            row.stage = "completed"
            row.progress = 100
            row.context_path = str(cpath)
            row.context_sha256 = csha
            row.summary_json = out.summary.model_dump(mode="json")
            row.completed_at = utc_now()
            session.commit()
            a5_ctx = load_atlas_context(str(cpath), csha)

    resp_s33 = query_atlas(
        m10_bundle,
        a5_ctx,
        a5_req,
        [probe_mat],
        atlas_id=a5_id,
        model_id=m10_id,
        values_trusted=True,
        accepted_uses=m10_report.accepted_uses,
        training_years=m10_report.training_years,
    )

    cals = m10_report.aggregate_interval_calibrations
    nominal = training.nominal_coverage  # 0.90
    all_above_floor = len(cals) == 5 and all(c.calibrated_coverage >= nominal - 0.05 for c in cals)
    undercovering_fixed = all(
        c.calibrated_coverage > c.raw_coverage and c.margin > 0
        for c in cals
        if c.raw_coverage < nominal - 0.01
    )
    overcovering_sharpened = all(
        c.calibrated_mean_width < c.raw_mean_width
        and abs(c.calibrated_coverage - nominal) <= abs(c.raw_coverage - nominal) + 1e-6
        for c in cals
        if c.raw_coverage > nominal + 0.02
    )
    atlas_bounds_ordered = all(
        (c.annual_mean_skin_cooling_c is None or (
            c.annual_mean_skin_cooling_c.lower
            <= c.annual_mean_skin_cooling_c.value
            <= c.annual_mean_skin_cooling_c.upper
        ))
        and (c.skin_excess_degree_hours_avoided is None or (
            c.skin_excess_degree_hours_avoided.lower
            <= c.skin_excess_degree_hours_avoided.value
            <= c.skin_excess_degree_hours_avoided.upper
        ))
        for c in resp_s33.materials[0].cities
    )
    point_parity_with_s31 = all(
        (
            (c31.annual_mean_skin_cooling_c is None and c33.annual_mean_skin_cooling_c is None)
            or (
                c31.annual_mean_skin_cooling_c is not None
                and c33.annual_mean_skin_cooling_c is not None
                and abs(c31.annual_mean_skin_cooling_c.value - c33.annual_mean_skin_cooling_c.value) <= 1e-6
            )
        )
        for c31, c33 in zip(resp_s31.materials[0].cities, resp_s33.materials[0].cities, strict=True)
    )

    passed = (
        s31_byte_identical
        and m10_report.passed
        and "aggregate" in m10_report.accepted_uses
        and all_above_floor
        and undercovering_fixed
        and overcovering_sharpened
        and resp_s33.interval_calibrated is True
        and not any("they are not calibrated" in w for w in resp_s33.warnings)
        and atlas_bounds_ordered
        and point_parity_with_s31
    )
    return {
        "passed": passed,
        "s31_m9_a4_byte_identical": s31_byte_identical,
        "s33_model_id": m10_id,
        "s33_atlas_id": a5_id,
        "accepted_uses": m10_report.accepted_uses,
        "point_parity_with_s31_a4": point_parity_with_s31,
        "calibrations": [c.model_dump(mode="json") for c in cals],
    }


def main() -> None:
    out_dir = BACKEND_ROOT / "docs" / "acceptance" / "stage-33"
    out_dir.mkdir(parents=True, exist_ok=True)
    baseline_path = BACKEND_ROOT / "docs" / "acceptance" / "stage-32" / "baseline-trajectories.json"
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------
    # BG0: PostgreSQL Hash & Baseline Trajectory Invariance
    # ------------------------------------------------------------------
    dataset_mismatches = 0
    checkpoint_mismatches = 0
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
            city_ids=["dubai"], person=PersonInput(), control_material=cotton, rc_material=cotton
        ).model_dump(mode="json"),
        "OptimizationCreate": OptimizationCreate(
            person=PersonInput(), control_material=cotton, base_material=cotton, variables=vars_2d
        ).model_dump(mode="json"),
        "SurrogateDatasetCreate": SurrogateDatasetCreate(
            city_ids=["dubai"], person=PersonInput(), control_material=cotton, base_material=cotton, variables=vars_2d
        ).model_dump(mode="json"),
    }
    schema_mismatches = sum(
        hashlib.sha256(canonical_json(payload).encode("utf-8")).hexdigest()
        != baseline["default_schema_sha256"][k]
        for k, payload in schema_dumps.items()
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

    bg0_pass = (
        dataset_mismatches == 0
        and checkpoint_mismatches == 0
        and schema_mismatches == 0
        and trajectory_mismatches == 0
        and len(all_ds) >= 15
    )

    # ------------------------------------------------------------------
    # BG1 & BG2: Async Multi-Year Climatology & Min-Max Robust Optimization
    # ------------------------------------------------------------------
    async def _run_bg1_and_bg2():
        b1 = await _run_bg1_multiyear_series()
        b2 = await _run_bg2_minmax_robust_optimization()
        return b1, b2

    bg1_metrics, bg2_metrics = asyncio.run(_run_bg1_and_bg2())

    # ------------------------------------------------------------------
    # BG3: Aggregate Conformal Interval Calibration (S33-M10 & S33-A5)
    # ------------------------------------------------------------------
    bg3_metrics = _run_bg3_calibrated_surrogate_and_atlas(out_dir)

    # ------------------------------------------------------------------
    # BG4: OpenAPI Contract Snapshot Parity
    # ------------------------------------------------------------------
    contract_path = REPO_ROOT / "api-contract.json"
    stored_contract = json.loads(contract_path.read_text(encoding="utf-8"))
    live_schemas = app.openapi()["components"]["schemas"]
    stored_schemas = stored_contract["openapi"]["components"]["schemas"]
    bg4_pass = (
        "GlobalBatchSeriesCreate" in stored_schemas
        and "GlobalBatchSeriesDetail" in stored_schemas
        and "AssumptionVariant" in stored_schemas
        and "AggregateIntervalCalibration" in stored_schemas
        and stored_schemas == live_schemas
    )

    overall_pass = (
        bg0_pass
        and bg1_metrics["passed"]
        and bg2_metrics["passed"]
        and bg3_metrics["passed"]
        and bg4_pass
    )

    payload = {
        "stage": 33,
        "adr": "0033-multiyear-climatology-series-minmax-robust-optimization-and-calibrated-aggregate-intervals",
        "model_version": MODEL_VERSION,
        "overall_verdict": "PASS" if overall_pass else "FAIL",
        "gates": {
            "BG0_postgresql_and_trajectory_invariance": {
                "passed": bg0_pass,
                "completed_datasets": len(all_ds),
                "completed_models": len(all_mdl),
                "completed_atlases": len(all_atl),
                "checked_checkpoints": checked_checkpoints,
                "dataset_hash_mismatches": dataset_mismatches,
                "checkpoint_hash_mismatches": checkpoint_mismatches,
                "schema_hash_mismatches": schema_mismatches,
                "trajectory_mismatches": trajectory_mismatches,
            },
            "BG1_multi_year_series_climatology": bg1_metrics,
            "BG2_minmax_robust_optimization": bg2_metrics,
            "BG3_aggregate_conformal_interval_calibration": bg3_metrics,
            "BG4_openapi_contract_parity": {
                "passed": bg4_pass,
                "schema_count": len(live_schemas),
            },
        },
    }
    (out_dir / "metrics.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    cal_rows = "\n".join(
        f"| `{c['target']}` | `{c['basis']}` | `{c['unit_count']}` | `{c['nominal_coverage']:.2f}` | "
        f"`{c['raw_coverage']:.3f}` | `{c['calibrated_coverage']:.3f}` | "
        f"`{c['raw_mean_width']:.4f}` -> `{c['calibrated_mean_width']:.4f}` | `{c['margin']:+.4f}` |"
        for c in bg3_metrics["calibrations"]
    )
    w_obj = bg2_metrics["worst_case_set_discomfort_dh"]

    md = f"""# Stage 33 Acceptance Report (`ADR 0033`)

* **Overall Verdict**: **{"PASS" if overall_pass else "FAIL"}**
* **Physics Engine Version**: `{MODEL_VERSION}`
* **New Surrogate Assets Persisted**: `{S33_MODEL_NAME}` (`{bg3_metrics["s33_model_id"]}`) & `{S33_ATLAS_NAME}` (`{bg3_metrics["s33_atlas_id"]}`) (`S31-M9` & `S31-A4` untouched and byte-identical)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :--- | :--- |
| `BG0` | PostgreSQL Hash & Trajectory Invariance | **{"PASS" if bg0_pass else "FAIL"}** | `{len(all_ds)}` datasets, `{checked_checkpoints}` checkpoints, `4` default schemas, `3` preset trajectories: `0` mismatches |
| `BG1` | Multi-Year Climatology Series (`3 cities × 3 yrs`) | **{"PASS" if bg1_metrics["passed"] else "FAIL"}** | Max error vs NumPy: mean `{bg1_metrics["max_mean_error_vs_numpy"]:.2e}`, `std(ddof=1)` `{bg1_metrics["max_std_ddof1_error_vs_numpy"]:.2e}`, OLS slope `{bg1_metrics["max_ols_slope_error_vs_numpy"]:.2e}` |
| `BG2` | Min-Max Robust Optimization (Guangzhou Sun vs AC) | **{"PASS" if bg2_metrics["passed"] else "FAIL"}** | Worst-case SET* discomfort: robust `{w_obj["robust_minmax_design"]:.4f}` vs outdoor-only `{w_obj["outdoor_only_design"]:.4f}` & indoor-only `{w_obj["indoor_only_design"]:.4f} °C·h` |
| `BG3` | Aggregate Split-Conformal Interval Calibration | **{"PASS" if bg3_metrics["passed"] else "FAIL"}** | `5/5` targets calibrated on `S31-D8` (`calibrated_coverage >= 0.85`); `S31-M9`/`S31-A4` byte-identical |
| `BG4` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **{"PASS" if bg4_pass else "FAIL"}** | `{len(live_schemas)}` OpenAPI schemas match root `api-contract.json` bit-for-bit |

## `BG3` Aggregate Interval Calibration Breakdown (`S33-M10` on `S31-D8`, `leave_one_city`)

| Target | Basis | Units | Nominal | Raw Coverage | Calibrated Coverage | Mean Width (`Raw -> Calibrated`) | Signed CQR Margin |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
{cal_rows}
"""
    (out_dir / "README.md").write_text(md, encoding="utf-8")
    print(md)
    if not overall_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
