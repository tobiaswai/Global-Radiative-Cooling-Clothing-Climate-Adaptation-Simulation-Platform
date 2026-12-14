"""Stage 26 live acceptance verification script (ADR 0026).

Executes five non-destructive acceptance checks and writes
``docs/acceptance/stage-26/README.md`` + ``metrics.json``:

* AD0 — Stored Surrogate Dataset, Surrogate Model, and Climate Atlas hash invariance
  (confirms 0 fingerprint / context_sha256 mismatches across PostgreSQL).
* AD1 — Literature preset full-optics closed-loop fidelity: compares true IR-transparent
  NanoPE (eps=0.12, tau_IR=0.80) and Selective 8-13 um Emitter (eps_W=0.94, eps_N=0.25)
  against truncated gray/opaque equivalents across Dubai and Lhasa.
* AD2 — Threshold-enforced 42-point interactive surrogate sweep fallback: verifies that
  an unaccepted model (`accepted=False`) executes all 42 physics evaluations
  (`PHYSICS_LIMIT_PER_REQUEST = 64`) and returns `source == "physics"` on every point.
* AD3 — Reanalysis downwelling longwave sky boundary (`sky_temperature_method =
  "reanalysis_longwave"`) vs `brutsaert_cloud` under tropical cloudiness and desert clear sky.
* AD4 — Weather pipeline hourly CSV export, simulation `weather_csv` export, and
  temporary-file runtime scheduled refresh configuration round-trip.
"""

from __future__ import annotations

import csv
import io
import json
import sys
import tempfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd
from sqlalchemy import select

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.core.cities import get_city  # noqa: E402
from app.db.session import SessionLocal, engine  # noqa: E402
from app.models.surrogate import SurrogateAtlas, SurrogateDataset, SurrogateModel  # noqa: E402
from app.schemas.environment import EnvironmentAssumptions  # noqa: E402
from app.schemas.optimization import DecisionVariable  # noqa: E402
from app.schemas.simulation import (  # noqa: E402
    EnvironmentInput,
    MaterialInput,
    PersonInput,
    WeatherSimulationRequest,
)
from app.schemas.surrogate import (  # noqa: E402
    SUPPORTED_BUNDLE_FORMATS,
    SurrogateDatasetCreate,
    SurrogatePredictRequest,
    SurrogateTrainingCreate,
)
from app.schemas.weather import (  # noqa: E402
    CityResponse,
    WeatherPoint,
    WeatherQualityReport,
    WeatherSourceMetadata,
    WeatherTimeSeries,
)
from app.schemas.weather_pipeline import WeatherRefreshConfigUpdate  # noqa: E402
from app.services.environment_model import barometric_pressure_pa  # noqa: E402
from app.services.material_presets import list_material_presets  # noqa: E402
from app.services.optimization.metrics import compute_metrics  # noqa: E402
from app.services.result_export import export_weather_result_csv  # noqa: E402
from app.services.surrogate.context import context_sha256, current_fingerprint  # noqa: E402
from app.services.surrogate.inference import (  # noqa: E402
    PHYSICS_LIMIT_PER_REQUEST,
    clear_context_cache,
    predict_from_weather,
)
from app.services.surrogate.sampling import sample_materials  # noqa: E402
from app.services.surrogate.training import build_bundle, train_and_validate  # noqa: E402
from app.services.two_node import MODEL_VERSION, simulate_material  # noqa: E402
from app.services.weather import city_to_response  # noqa: E402
from app.services.weather_prefetch import (  # noqa: E402
    build_refresh_config,
    export_weather_history_csv,
    save_refresh_schedule_override,
)
from app.services.weather_simulation import execute_weather_simulation_with_weather  # noqa: E402

OUT_DIR = BACKEND_DIR / "docs" / "acceptance" / "stage-26"


def run_ad0_hash_audit() -> dict:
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
        "passed": len(mismatches) == 0,
        "audited_rows": total,
        "datasets": len(datasets),
        "models": len(models),
        "atlases": len(atlases),
        "mismatches": mismatches,
    }


def _preset_to_material(slug: str) -> MaterialInput:
    preset = next(p for p in list_material_presets() if p.slug == slug)
    v = preset.initial_version
    return MaterialInput(
        name=preset.name,
        clothing_insulation_clo=v.clothing_insulation_clo,
        evaporative_resistance_m2pa_w=v.evaporative_resistance_m2pa_w,
        solar_reflectance=v.solar_reflectance,
        solar_transmittance=v.solar_transmittance,
        infrared_emissivity=v.infrared_emissivity,
        infrared_emissivity_window=v.infrared_emissivity_window,
        infrared_emissivity_ground_facing=v.infrared_emissivity_ground_facing,
        infrared_transmittance=v.infrared_transmittance,
        projected_solar_area_factor=v.projected_solar_area_factor,
    )


def run_ad1_preset_optical_fidelity() -> dict:
    person = PersonInput(met=2.2, walking_speed_m_s=1.0)
    lhasa_p = round(barometric_pressure_pa(get_city("lhasa").elevation_m), 2)
    lhasa_env = EnvironmentInput(
        air_temperature_c=24.5,
        mean_radiant_temperature_c=41.0,
        sky_temperature_c=-2.0,
        relative_humidity_percent=32.0,
        wind_speed_m_s=2.2,
        solar_radiation_w_m2=1080.0,
        direct_normal_irradiance_w_m2=960.0,
        diffuse_horizontal_irradiance_w_m2=140.0,
        atmospheric_pressure_pa=lhasa_p,
    )
    dubai_env = EnvironmentInput(
        air_temperature_c=41.5,
        mean_radiant_temperature_c=56.0,
        sky_temperature_c=22.0,
        relative_humidity_percent=26.0,
        wind_speed_m_s=2.1,
        solar_radiation_w_m2=980.0,
        direct_normal_irradiance_w_m2=840.0,
        diffuse_horizontal_irradiance_w_m2=160.0,
    )

    nanope_true = _preset_to_material("nanope-ir-transparent")
    nanope_truncated = nanope_true.model_copy(
        update={"infrared_transmittance": 0.0, "solar_transmittance": 0.0}
    )

    selective_true = _preset_to_material("selective-mir-window-emitter")
    selective_truncated = selective_true.model_copy(update={"infrared_emissivity_window": None})

    res_nanope_true = simulate_material(120, 5, lhasa_env, person, nanope_true)
    res_nanope_trunc = simulate_material(120, 5, lhasa_env, person, nanope_truncated)
    res_sel_true = simulate_material(120, 5, dubai_env, person, selective_true)
    res_sel_trunc = simulate_material(120, 5, dubai_env, person, selective_truncated)

    nanope_skin_gain_c = round(
        res_nanope_trunc.final_skin_temperature_c - res_nanope_true.final_skin_temperature_c, 4
    )
    selective_skin_diff_c = round(
        abs(res_sel_trunc.final_skin_temperature_c - res_sel_true.final_skin_temperature_c), 4
    )

    passed = (
        nanope_true.infrared_transmittance == 0.80
        and selective_true.infrared_emissivity_window == 0.94
        and nanope_skin_gain_c > 0.25
        and selective_skin_diff_c > 0.02
    )
    return {
        "passed": passed,
        "nanope_tau_ir": nanope_true.infrared_transmittance,
        "nanope_lhasa_true_final_skin_c": res_nanope_true.final_skin_temperature_c,
        "nanope_lhasa_truncated_final_skin_c": res_nanope_trunc.final_skin_temperature_c,
        "nanope_ir_transparency_cooling_benefit_c": nanope_skin_gain_c,
        "selective_dubai_window_vs_gray_abs_diff_c": selective_skin_diff_c,
    }


def _synthetic_power_series(city_id: str, lw_flux_w_m2: float, cloud_pct: float) -> WeatherTimeSeries:
    city = get_city(city_id)
    base = datetime(2023, 7, 15, 11, 0, tzinfo=timezone(timedelta(hours=4)))
    points = [
        WeatherPoint(
            timestamp=base + timedelta(hours=h),
            air_temperature_c=34.0 + 0.4 * h,
            relative_humidity_percent=74.0,
            wind_speed_m_s=1.6,
            ghi_w_m2=840.0,
            direct_radiation_w_m2=560.0,
            diffuse_radiation_w_m2=280.0,
            dni_w_m2=610.0,
            cloud_cover_percent=cloud_pct,
            soil_temperature_c=38.0,
            longwave_down_w_m2=lw_flux_w_m2,
        )
        for h in range(5)
    ]
    return WeatherTimeSeries(
        city=CityResponse(**city_to_response(city).model_dump()),
        requested_start_time=base + timedelta(hours=1),
        requested_end_time=base + timedelta(hours=3),
        points=points,
        source=WeatherSourceMetadata(
            provider="NASA POWER",
            dataset="POWER Hourly API",
            model="MERRA-2 / CERES",
            latitude=city.latitude,
            longitude=city.longitude,
            elevation_m=city.elevation_m,
            timezone=city.timezone,
            downloaded_at=datetime.now(timezone.utc),
            from_cache=True,
            attribution="NASA POWER Stage 26 acceptance fixture",
            payload_sha256=f"ad-{city_id}-{int(lw_flux_w_m2)}",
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
            source_id="nasa_power",
        ),
    )


def run_ad2_enforced_sweep_fallback() -> dict:
    clear_context_cache()
    spec = SurrogateDatasetCreate(
        name="Stage 26 AD2 sweep gate",
        city_ids=["dubai", "guangzhou", "singapore", "lhasa"],
        year=2023,
        months=[6, 7],
        sample_days_per_month=1,
        duration_minutes=60,
        output_interval_minutes=15,
        person=PersonInput(met=2.4, walking_speed_m_s=1.0),
        control_material=MaterialInput(
            name="Ctrl",
            clothing_insulation_clo=0.5,
            solar_reflectance=0.35,
            infrared_emissivity=0.9,
        ),
        base_material=MaterialInput(
            name="Base",
            clothing_insulation_clo=0.4,
            solar_reflectance=0.9,
            infrared_emissivity=0.95,
        ),
        variables=[
            DecisionVariable(name="solar_reflectance", lower=0.2, upper=0.96),
            DecisionVariable(name="infrared_emissivity", lower=0.4, upper=0.98),
        ],
        material_count=16,
        seed=26,
    )
    sampled, _ = sample_materials(spec)
    rows = []
    for city_id, lat, month, air in [
        ("dubai", 25.2, 6, 40.0),
        ("dubai", 25.2, 7, 42.0),
        ("guangzhou", 23.1, 6, 34.0),
        ("guangzhou", 23.1, 7, 35.5),
        ("singapore", 1.35, 6, 32.0),
        ("lhasa", 29.65, 7, 24.0),
    ]:
        env = EnvironmentInput(
            air_temperature_c=air,
            mean_radiant_temperature_c=air + 12.0,
            sky_temperature_c=air - 14.0,
            relative_humidity_percent=40.0,
            wind_speed_m_s=1.8,
            solar_radiation_w_m2=900.0,
            direct_normal_irradiance_w_m2=740.0,
            diffuse_horizontal_irradiance_w_m2=160.0,
        )
        ctrl = simulate_material(60, 15, env, spec.person, spec.control_material)
        for item in sampled:
            cand = simulate_material(60, 15, env, spec.person, item.material)
            m = compute_metrics([(1, ctrl, cand)], skin_threshold_c=35.0, core_threshold_c=38.0)
            rows.append({
                "city_id": city_id,
                "latitude": lat,
                "month": month,
                "sample_date": f"2023-{month:02d}-15",
                "weight_days": 30.0,
                "material_index": item.index,
                "air_temperature_mean_c": air,
                "air_temperature_max_c": air,
                "relative_humidity_mean_percent": 40.0,
                "vapor_pressure_mean_kpa": 2.2,
                "wind_speed_mean_m_s": 1.8,
                "ghi_mean_w_m2": 900.0,
                "ghi_max_w_m2": 900.0,
                "dni_mean_w_m2": 740.0,
                "dhi_mean_w_m2": 160.0,
                "sky_temperature_mean_c": air - 14.0,
                "surround_temperature_mean_c": air + 12.0,
                "surround_temperature_max_c": air + 12.0,
                **item.parameters,
                "mean_skin_cooling_c": m.mean_skin_cooling_c,
                "skin_excess_degree_hours": m.skin_excess_degree_hours,
            })

    train_spec = SurrogateTrainingCreate(
        name="Stage 26 AD2 GBDT",
        dataset_id="ad2",
        targets=["mean_skin_cooling_c", "skin_excess_degree_hours"],
        feature_set="base",
        target_mode="absolute",
        validation_splits=["grouped_kfold"],
        min_samples_leaf=4,
        max_iter=60,
    )
    outcome = train_and_validate(pd.DataFrame(rows), spec, train_spec)
    bundle = build_bundle(
        outcome,
        model_id="ad2-model",
        dataset_id="ad2",
        spec=spec,
        training=train_spec,
    )

    sweep_grid = [
        {"solar_reflectance": float(r), "infrared_emissivity": 0.94}
        for r in np.linspace(0.20, 0.96, 42)
    ]
    series = _synthetic_power_series("guangzhou", 435.0, 80.0)
    resp = predict_from_weather(
        bundle=bundle,
        model_id="ad2-model",
        model_name="Unaccepted ranking-only surrogate",
        accepted=False,
        request=SurrogatePredictRequest(
            city_id="guangzhou",
            sample_date=date(2023, 7, 15),
            materials=sweep_grid,
            mode="surrogate",
            physics_fallback=True,
        ),
        weather=series,
    )
    all_physics = all(p.source == "physics" and p.physics is not None for p in resp.predictions)
    return {
        "passed": PHYSICS_LIMIT_PER_REQUEST >= 64 and resp.physics_evaluations == 42 and all_physics,
        "physics_limit_per_request": PHYSICS_LIMIT_PER_REQUEST,
        "sweep_points_requested": len(sweep_grid),
        "physics_evaluations_executed": resp.physics_evaluations,
        "elapsed_ms": resp.elapsed_ms,
    }


def run_ad3_reanalysis_longwave_sky() -> dict:
    series = _synthetic_power_series("guangzhou", lw_flux_w_m2=420.0, cloud_pct=88.0)
    base_req = WeatherSimulationRequest(
        city_id="guangzhou",
        start_time_local=series.requested_start_time,
        duration_minutes=120,
        output_interval_minutes=10,
        person=PersonInput(met=2.6, walking_speed_m_s=1.1),
        control_material=_preset_to_material("conventional-white-cotton"),
        rc_material=_preset_to_material("tio2-pla-ptfe-metafabric"),
    )
    brut_res = execute_weather_simulation_with_weather(
        request=base_req.model_copy(
            update={
                "environment_assumptions": EnvironmentAssumptions(
                    weather_source="nasa_power",
                    sky_temperature_method="brutsaert_cloud",
                )
            }
        ),
        weather=series,
        city_name="Guangzhou",
    )
    ceres_res = execute_weather_simulation_with_weather(
        request=base_req.model_copy(
            update={
                "environment_assumptions": EnvironmentAssumptions(
                    weather_source="nasa_power",
                    sky_temperature_method="reanalysis_longwave",
                )
            }
        ),
        weather=series,
        city_name="Guangzhou",
    )
    brut_sky_c = brut_res.radiative_cooling.time_series[-1].sky_temperature_c or 0.0
    ceres_sky_c = ceres_res.radiative_cooling.time_series[-1].sky_temperature_c or 0.0
    passed = (
        abs(brut_sky_c - ceres_sky_c) > 1.0
        and ceres_res.radiative_cooling.diagnostics.normalized_residual_percent < 0.05
    )
    return {
        "passed": passed,
        "brutsaert_sky_temperature_c": round(brut_sky_c, 3),
        "ceres_longwave_sky_temperature_c": round(ceres_sky_c, 3),
        "brutsaert_mean_skin_cooling_c": round(
            brut_res.summary.average_skin_temperature_improvement_c, 4
        ),
        "ceres_mean_skin_cooling_c": round(
            ceres_res.summary.average_skin_temperature_improvement_c, 4
        ),
        "energy_residual_percent": round(
            ceres_res.radiative_cooling.diagnostics.normalized_residual_percent, 5
        ),
    }


def run_ad4_exports_and_schedule() -> dict:
    series = _synthetic_power_series("dubai", lw_flux_w_m2=395.0, cloud_pct=5.0)
    wx_hist_csv = export_weather_history_csv(series)
    hist_rows = list(csv.reader(io.StringIO(wx_hist_csv)))

    sim_req = WeatherSimulationRequest(
        city_id="dubai",
        start_time_local=series.requested_start_time,
        duration_minutes=120,
        output_interval_minutes=15,
        person=PersonInput(met=2.6, walking_speed_m_s=1.1),
        control_material=_preset_to_material("conventional-dark-cotton"),
        rc_material=_preset_to_material("tio2-pla-ptfe-metafabric"),
        environment_assumptions=EnvironmentAssumptions(
            weather_source="nasa_power",
            sky_temperature_method="reanalysis_longwave",
        ),
    )
    sim_res = execute_weather_simulation_with_weather(
        request=sim_req,
        weather=series,
        city_name="Dubai",
    )
    sim_wx_csv = export_weather_result_csv(sim_res)
    sim_wx_rows = list(csv.reader(io.StringIO(sim_wx_csv)))

    with tempfile.TemporaryDirectory() as tmp:
        cfg_path = Path(tmp) / "weather_refresh_config.json"
        save_refresh_schedule_override(
            WeatherRefreshConfigUpdate(
                scheduled_enabled=True,
                interval_seconds=43200,
                configured_city_ids=["guangzhou", "singapore", "dubai", "lhasa"],
                configured_sources=["open_meteo_era5", "open_meteo_forecast"],
            ),
            path=cfg_path,
        )
        cfg = build_refresh_config(path=cfg_path)

    passed = (
        len(hist_rows) == 6
        and "longwave_down_w_m2" in hist_rows[0]
        and len(sim_wx_rows) == 6
        and cfg.override_active is True
        and cfg.scheduled_enabled is True
        and cfg.interval_seconds == 43200
    )
    return {
        "passed": passed,
        "weather_history_csv_rows": len(hist_rows) - 1,
        "simulation_weather_csv_rows": len(sim_wx_rows) - 1,
        "schedule_override_active": cfg.override_active,
        "schedule_interval_seconds": cfg.interval_seconds,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    ad0 = run_ad0_hash_audit()
    ad1 = run_ad1_preset_optical_fidelity()
    ad2 = run_ad2_enforced_sweep_fallback()
    ad3 = run_ad3_reanalysis_longwave_sky()
    ad4 = run_ad4_exports_and_schedule()

    all_passed = all(x["passed"] for x in (ad0, ad1, ad2, ad3, ad4))
    metrics = {
        "all_passed": all_passed,
        "AD0": ad0,
        "AD1": ad1,
        "AD2": ad2,
        "AD3": ad3,
        "AD4": ad4,
    }
    (OUT_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    md = [
        "# Stage 26 Acceptance Report (ADR 0026)",
        "",
        f"- **Overall Verdict**: `{'PASS' if all_passed else 'FAIL'}`",
        f"- **Physics Engine**: `MODEL_VERSION = {MODEL_VERSION}`",
        "",
        "## Summary Table",
        "",
        "| Check | Scope | Verdict | Key Quantitative Metric |",
        "|---|---|---|---|",
        f"| `AD0` | Stored Surrogate & Atlas SHA-256 Invariance | `{'PASS' if ad0['passed'] else 'FAIL'}` | `{ad0['audited_rows']}` rows audited, `{len(ad0['mismatches'])}` mismatches |",
        f"| `AD1` | Multi-Band Preset Optical Fidelity (NanoPE & Selective MIR) | `{'PASS' if ad1['passed'] else 'FAIL'}` | NanoPE `tau_IR = {ad1['nanope_tau_ir']:.2f}` cooling gain `{ad1['nanope_ir_transparency_cooling_benefit_c']:+.3f} C` vs truncated opaque; Selective delta `{ad1['selective_dubai_window_vs_gray_abs_diff_c']:.3f} C` |",
        f"| `AD2` | Enforced 42-Point Surrogate Sweep Physics Fallback | `{'PASS' if ad2['passed'] else 'FAIL'}` | `{ad2['physics_evaluations_executed']}/{ad2['sweep_points_requested']}` points physics-evaluated (`limit = {ad2['physics_limit_per_request']}`) in `{ad2['elapsed_ms']} ms` |",
        f"| `AD3` | Reanalysis Downwelling Longwave Sky Model (`reanalysis_longwave`) | `{'PASS' if ad3['passed'] else 'FAIL'}` | `T_sky` Brutsaert `{ad3['brutsaert_sky_temperature_c']:.2f} C` vs CERES `{ad3['ceres_longwave_sky_temperature_c']:.2f} C`, residual `{ad3['energy_residual_percent']:.5f}%` |",
        f"| `AD4` | Hourly Weather CSV Export, Simulation `weather_csv` & Schedule Config | `{'PASS' if ad4['passed'] else 'FAIL'}` | `{ad4['weather_history_csv_rows']}` hourly CSV rows, `{ad4['simulation_weather_csv_rows']}` job weather rows, Beat interval `{ad4['schedule_interval_seconds']} s` |",
        "",
    ]
    (OUT_DIR / "README.md").write_text("\n".join(md), encoding="utf-8")
    print(json.dumps(metrics, indent=2))
    engine.dispose()
    if not all_passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
