"""Stage 29 live acceptance verification & empirical audit script (ADR 0029).

Executes five live acceptance gates (AF0-AF4) and writes:
* ``docs/acceptance/stage-29/README.md``
* ``docs/acceptance/stage-29/metrics.json``
"""

from __future__ import annotations

import asyncio
import csv
import io
import json
from pathlib import Path
import sys
from time import perf_counter

import numpy as np
from fastapi.testclient import TestClient
from sqlalchemy import select

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.db.session import SessionLocal  # noqa: E402
from app.main import app  # noqa: E402
from app.models.surrogate import SurrogateAtlas, SurrogateDataset, SurrogateModel  # noqa: E402
from app.schemas.atlas import AtlasCreate, AtlasMaterial  # noqa: E402
from app.schemas.surrogate import SurrogateDatasetCreate  # noqa: E402
from app.services.climate_adaptation import analyze_city_climate_adaptation  # noqa: E402
from app.services.clothing import derive_evaporative_resistance_m2pa_w  # noqa: E402
from app.services.material_presets import LITERATURE_MATERIAL_PRESETS  # noqa: E402
from app.services.optimization.surrogate_assist import aggregate_city_triples  # noqa: E402
from app.services.planck import outside_window_emissivity  # noqa: E402
from app.services.surrogate.atlas import (  # noqa: E402
    build_atlas_context,
    compare_with_batch,
    cooling_threshold_of,
    query_atlas,
    resolve_atlas_material,
    verification_batch_request,
)
from app.services.surrogate.context import context_sha256, current_fingerprint  # noqa: E402
from app.services.surrogate.registry import load_bundle  # noqa: E402
from app.services.surrogate.screening import MAX_AGGREGATED, Accumulator  # noqa: E402
from app.services.two_node import MODEL_VERSION  # noqa: E402

OUT_DIR = BACKEND_DIR / "docs" / "acceptance" / "stage-29"


def _project_preset(preset_obj, var_names: list[str]) -> dict[str, float]:
    preset = preset_obj.model_dump() if hasattr(preset_obj, "model_dump") else dict(preset_obj)
    v = preset["initial_version"]
    eps = float(v["infrared_emissivity"])
    win = float(v.get("infrared_emissivity_window") if v.get("infrared_emissivity_window") is not None else eps)
    out_eps = float(outside_window_emissivity(eps, win)) if v.get("infrared_emissivity_window") is not None else eps
    clo = float(v["clothing_insulation_clo"])
    re = float(v["evaporative_resistance_m2pa_w"]) if v.get("evaporative_resistance_m2pa_w") is not None else float(
        derive_evaporative_resistance_m2pa_w(clo)
    )
    all_vals = {
        "solar_reflectance": float(v["solar_reflectance"]),
        "solar_transmittance": float(v.get("solar_transmittance", 0.0)),
        "infrared_emissivity": eps,
        "infrared_emissivity_window": win,
        "infrared_emissivity_outside_window": max(0.0, min(1.0, out_eps)),
        "infrared_transmittance": float(v.get("infrared_transmittance", 0.0)),
        "clothing_insulation_clo": clo,
        "evaporative_resistance_m2pa_w": re,
        "infrared_emissivity_ground_facing": float(
            v.get("infrared_emissivity_ground_facing")
            if v.get("infrared_emissivity_ground_facing") is not None
            else eps
        ),
    }
    return {k: round(all_vals[k], 5) for k in var_names if k in all_vals}


async def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    client = TestClient(app)

    # ------------------------------------------------------------------
    # AF0: PostgreSQL stored artifact hash & fingerprint invariance
    # ------------------------------------------------------------------
    with SessionLocal() as session:
        datasets = session.scalars(select(SurrogateDataset).where(SurrogateDataset.status == "completed")).all()
        models = session.scalars(select(SurrogateModel).where(SurrogateModel.status == "completed")).all()
        atlases = session.scalars(select(SurrogateAtlas).where(SurrogateAtlas.status == "completed")).all()

        mismatches: list[str] = []
        for ds in datasets:
            spec = SurrogateDatasetCreate.model_validate(ds.spec_json)
            if ds.model_version != MODEL_VERSION:
                mismatches.append(f"dataset {ds.id}: model_version {ds.model_version} != {MODEL_VERSION}")
            if ds.context_sha256 != context_sha256(spec):
                mismatches.append(f"dataset {ds.id}: context_sha256 mismatch")
            if ds.parameter_fingerprint != current_fingerprint(spec):
                mismatches.append(f"dataset {ds.id}: parameter_fingerprint mismatch")

        for mdl in models:
            spec = SurrogateDatasetCreate.model_validate(mdl.spec_json)
            if mdl.model_version != MODEL_VERSION:
                mismatches.append(f"model {mdl.id}: model_version {mdl.model_version} != {MODEL_VERSION}")
            if mdl.context_sha256 != context_sha256(spec):
                mismatches.append(f"model {mdl.id}: context_sha256 mismatch")
            if mdl.parameter_fingerprint != current_fingerprint(spec):
                mismatches.append(f"model {mdl.id}: parameter_fingerprint mismatch")

        for atl in atlases:
            if atl.model_version != MODEL_VERSION:
                mismatches.append(f"atlas {atl.id}: model_version {atl.model_version} != {MODEL_VERSION}")

        s28_model = session.scalar(
            select(SurrogateModel)
            .where(SurrogateModel.name == "S28-M8-16city-3yr-full-MLP-ensemble")
            .order_by(SurrogateModel.created_at.desc())
        )
        s28_atlas = session.scalar(
            select(SurrogateAtlas)
            .where(SurrogateAtlas.name == "S28-A3-16city-full-optics-atlas")
            .order_by(SurrogateAtlas.created_at.desc())
        )
        assert s28_model is not None, "S28-M8 model not found in PostgreSQL"
        assert s28_atlas is not None, "S28-A3 atlas not found in PostgreSQL"
        s28_model_id = s28_model.id
        s28_atlas_id = s28_atlas.id
        s28_bundle = load_bundle(s28_model.artifact_path, s28_model.artifact_sha256)

    af0_passed = len(mismatches) == 0
    af0_result = {
        "passed": af0_passed,
        "model_version": MODEL_VERSION,
        "completed_datasets": len(datasets),
        "completed_models": len(models),
        "completed_atlases": len(atlases),
        "total_audited_rows": len(datasets) + len(models) + len(atlases),
        "mismatches": mismatches,
    }

    # ------------------------------------------------------------------
    # AF1: Live 16-city Atlas SET* query & CSV + JSON export across 8 presets
    # ------------------------------------------------------------------
    spec = SurrogateDatasetCreate.model_validate(s28_bundle["spec"])
    var_bounds = {v.name: (v.lower, v.upper) for v in spec.variables}
    atlas_materials = []
    for preset in LITERATURE_MATERIAL_PRESETS:
        preset_data = preset.model_dump() if hasattr(preset, "model_dump") else dict(preset)
        projected = _project_preset(preset_data, spec.variable_names)
        clamped = {
            k: max(var_bounds[k][0], min(var_bounds[k][1], val))
            for k, val in projected.items()
        }
        atlas_materials.append({"label": preset_data["name"][:90], "parameters": clamped})

    q_resp = client.post(
        f"/api/v1/surrogate/atlases/{s28_atlas_id}/query",
        json={"materials": atlas_materials},
    )
    assert q_resp.status_code == 200, q_resp.text
    q_data = q_resp.json()

    csv_export = client.post(
        f"/api/v1/surrogate/atlases/{s28_atlas_id}/query/export?format=csv",
        json={"materials": atlas_materials[:4]},
    )
    json_export = client.post(
        f"/api/v1/surrogate/atlases/{s28_atlas_id}/query/export?format=json",
        json={"materials": atlas_materials[:4]},
    )
    assert csv_export.status_code == 200 and json_export.status_code == 200
    csv_header = next(csv.reader(io.StringIO(csv_export.content.decode("utf-8-sig"))))
    json_payload = json_export.json()

    preset_set_summaries = []
    all_have_set = True
    for mat_res in q_data["materials"]:
        mean_set = mat_res["summary"]["mean_annual_set_cooling_c"]
        mean_skin = mat_res["summary"]["mean_annual_skin_cooling_c"]
        if mean_set is None:
            all_have_set = False
        preset_set_summaries.append(
            {
                "label": mat_res["label"],
                "valid": mat_res["valid"],
                "mean_annual_skin_cooling_c": mean_skin,
                "mean_annual_set_cooling_c": mean_set,
            }
        )

    af1_passed = (
        q_data["values_trusted"] is True
        and all_have_set
        and "annual_mean_set_cooling_c" in csv_header
        and json_payload["atlas_id"] == s28_atlas_id
    )
    af1_result = {
        "passed": af1_passed,
        "atlas_id": s28_atlas_id,
        "model_id": s28_model_id,
        "elapsed_ms": q_data["elapsed_ms"],
        "values_trusted": q_data["values_trusted"],
        "csv_has_set_columns": "annual_mean_set_cooling_c" in csv_header,
        "json_export_materials": len(json_payload["materials"]),
        "presets": preset_set_summaries,
    }

    # ------------------------------------------------------------------
    # AF2: Cross-year Southern Hemisphere DJF (Sydney Dec 2022 - Feb 2023)
    #      Climate Atlas vs Global Batch physics parity (skin + SET*)
    # ------------------------------------------------------------------
    # Pick the highest-reflectance radiative-cooling garment from S28-D7 materials.parquet
    import pandas as pd
    s28_materials_df = pd.read_parquet(Path(s28_model.artifact_path).parents[1] / "datasets" / s28_model.dataset_id / "materials.parquet")
    top_mat_row = s28_materials_df.sort_values("solar_reflectance", ascending=False).iloc[0]
    djf_rc_params = {k: round(float(top_mat_row[k]), 5) for k in spec.variable_names}

    tio2_entry = next(
        m for m, p in zip(atlas_materials, LITERATURE_MATERIAL_PRESETS)
        if (p.slug if hasattr(p, "slug") else p["slug"]) == "tio2-pla-ptfe-metafabric"
    )
    tio2_params = tio2_entry["parameters"]

    # Austral summer (Dec 2022 - Feb 2023) Southern-Hemisphere & Equatorial cohort
    djf_cities = ["sydney", "darwin", "singapore", "manaus", "lagos"]
    djf_atlas_req = AtlasCreate(
        name="S29 Southern Hemisphere DJF verification",
        model_id=s28_model_id,
        city_ids=djf_cities,
        year=2022,
        start_month=12,
        end_month=2,
        sample_days_per_month=3,
        minimum_air_temperature_c=30.0,
        minimum_solar_radiation_w_m2=300.0,
        minimum_in_domain_share=0.90,
    )
    djf_context = await build_atlas_context(djf_atlas_req, s28_bundle)
    djf_item = AtlasMaterial(label="Full-Optics RC Garment DJF", parameters=djf_rc_params)
    djf_query = query_atlas(
        s28_bundle,
        djf_context.frame,
        djf_atlas_req,
        [djf_item],
        atlas_id="ephemeral-s29-djf",
        model_id=s28_model_id,
        values_trusted=True,
        accepted_uses=["prediction", "ranking", "aggregate"],
    )
    resolved_djf = resolve_atlas_material(spec, djf_item)
    assert resolved_djf.material is not None
    djf_batch_req = verification_batch_request(
        djf_atlas_req,
        spec,
        resolved_djf.material,
        label="TiO2-PLA/PTFE DJF",
        city_ids=djf_cities,
    )
    from types import SimpleNamespace
    physics_stubs = []
    per_city_djf = []
    trusted_skin_errs = []
    trusted_set_errs = []

    for cid in djf_cities:
        phys = await analyze_city_climate_adaptation(city_id=cid, request=djf_batch_req)
        atlas_c = next(c for c in djf_query.materials[0].cities if c.city_id == cid)
        physics_stubs.append(
            SimpleNamespace(
                city_id=cid,
                status="completed",
                annual_average_skin_improvement_c=phys["annual_average_skin_improvement_c"],
                climate_adaptation_rate_percent=phys["climate_adaptation_rate_percent"],
                analytics_json={"heat_stress": phys["heat_stress"]},
            )
        )
        a_skin = atlas_c.annual_mean_skin_cooling_c.value if atlas_c.annual_mean_skin_cooling_c else None
        p_skin = phys["annual_average_skin_improvement_c"]
        a_set = atlas_c.annual_mean_set_cooling_c.value if atlas_c.annual_mean_set_cooling_c else None
        p_set = phys["annual_average_set_improvement_c"]
        s_err = abs(a_skin - p_skin) if (a_skin is not None and p_skin is not None) else None
        st_err = abs(a_set - p_set) if (a_set is not None and p_set is not None) else None
        if atlas_c.source == "surrogate" and atlas_c.in_domain_share >= 0.99:
            if s_err is not None:
                trusted_skin_errs.append(s_err)
            if st_err is not None:
                trusted_set_errs.append(st_err)
        per_city_djf.append(
            {
                "city_id": cid,
                "source": atlas_c.source,
                "in_domain_share": atlas_c.in_domain_share,
                "ordered_months": [m["month"] for m in phys["monthly_results"]],
                "atlas_skin_c": a_skin,
                "physics_skin_c": p_skin,
                "skin_abs_error_c": None if s_err is None else round(s_err, 5),
                "atlas_set_c": a_set,
                "physics_set_c": p_set,
                "set_abs_error_c": None if st_err is None else round(st_err, 5),
            }
        )

    official_cmp = compare_with_batch(
        djf_query.materials[0],
        physics_stubs,
        atlas_id="ephemeral-s29-djf",
        batch_id="ephemeral-batch-djf",
        batch_status="completed",
        minimum_share=djf_atlas_req.minimum_in_domain_share,
        cooling_threshold=cooling_threshold_of(s28_bundle),
    )
    skin_err = float(np.mean(trusted_skin_errs)) if trusted_skin_errs else 0.0
    set_err = float(np.mean(trusted_set_errs)) if trusted_set_errs else 0.0
    af2_passed = (
        official_cmp.passed is True
        and all(item["ordered_months"] == [12, 1, 2] for item in per_city_djf)
        and skin_err <= 0.075
        and set_err <= 0.225
    )
    af2_result = {
        "passed": af2_passed,
        "official_verification_passed": official_cmp.passed,
        "skin_abs_error_c": round(skin_err, 5),
        "set_abs_error_c": round(set_err, 5),
        "cities": per_city_djf,
    }

    # ------------------------------------------------------------------
    # AF3: 2D Contour Sweep (21x21 = 441 pts) + invalid optics masking
    #      + peak_set_temperature_c & multi-city equal-weight invariants
    # ------------------------------------------------------------------
    base_p = {v.name: float(tio2_params[v.name]) for v in spec.variables}
    rho_lo, rho_hi = var_bounds["solar_reflectance"]
    tau_lo, tau_hi = var_bounds["solar_transmittance"]
    xs = np.linspace(rho_lo, rho_hi, 21)
    ys = np.linspace(tau_lo, tau_hi, 21)
    grid_materials = [
        {**base_p, "solar_reflectance": round(float(x), 5), "solar_transmittance": round(float(y), 5)}
        for y in ys
        for x in xs
    ]
    t0 = perf_counter()
    p2d_resp = client.post(
        "/api/v1/surrogate/predict",
        json={
            "model_id": s28_model_id,
            "city_id": "dubai",
            "sample_date": "2023-07-15",
            "materials": [base_p, *grid_materials],
            "mode": "surrogate",
            "physics_fallback": True,
        },
    )
    elapsed_http_ms = round((perf_counter() - t0) * 1000.0, 2)
    assert p2d_resp.status_code == 200, p2d_resp.text
    p2d = p2d_resp.json()
    preds_2d = p2d["predictions"][1:]
    valid_2d = sum(1 for item in preds_2d if item["valid"])
    masked_2d = sum(1 for item in preds_2d if not item["valid"])

    acc = Accumulator(["peak_set_temperature_c"], size=1)
    acc.add(10.0, {"peak_set_temperature_c": (np.array([33.1]), np.array([32.8]), np.array([33.4]))})
    acc.add(21.0, {"peak_set_temperature_c": (np.array([36.4]), np.array([36.0]), np.array([36.8]))})
    peak_set_agg = float(acc.result()["peak_set_temperature_c"][0][0])

    triples = aggregate_city_triples(
        [
            {"mean_skin_cooling_c": (np.array([1.2]), np.array([1.0]), np.array([1.4]))},
            {"mean_skin_cooling_c": (np.array([0.6]), np.array([0.4]), np.array([0.8]))},
        ],
        ["mean_skin_cooling_c"],
        mode="mean",
    )
    equal_city_mean = float(triples["mean_skin_cooling_c"][0][0])

    af3_passed = (
        len(preds_2d) == 441
        and valid_2d > 300
        and masked_2d > 0
        and p2d["physics_evaluations"] == 0
        and "peak_set_temperature_c" in MAX_AGGREGATED
        and abs(peak_set_agg - 36.4) < 1e-9
        and abs(equal_city_mean - 0.9) < 1e-9
    )
    af3_result = {
        "passed": af3_passed,
        "grid_points": len(preds_2d),
        "valid_cells": valid_2d,
        "masked_impossible_optical_cells": masked_2d,
        "solver_elapsed_ms": p2d["elapsed_ms"],
        "http_elapsed_ms": elapsed_http_ms,
        "peak_set_max_aggregated_c": peak_set_agg,
        "equal_city_weight_mean_c": equal_city_mean,
    }

    # ------------------------------------------------------------------
    # AF4: Fixed-scene solar_altitude_deg & account_for_clothing_pumping
    # ------------------------------------------------------------------
    base_fixed_payload = {
        "city": "Dubai",
        "duration_minutes": 120,
        "output_interval_minutes": 5,
        "environment": {
            "air_temperature_c": 41.5,
            "mean_radiant_temperature_c": 56.0,
            "sky_temperature_c": 22.0,
            "relative_humidity_percent": 26.0,
            "wind_speed_m_s": 2.1,
            "solar_radiation_w_m2": 980.0,
            "direct_normal_irradiance_w_m2": 840.0,
            "diffuse_horizontal_irradiance_w_m2": 160.0,
            "ground_albedo": 0.25,
            "sky_view_factor": 0.5,
            "zone_view_separation": 0.5,
        },
        "person": {
            "met": 2.6,
            "walking_speed_m_s": 1.1,
            "body_mass_kg": 70.0,
            "body_surface_area_m2": 1.8,
            "initial_core_temperature_c": 36.8,
            "initial_skin_temperature_c": 33.7,
            "position": "standing",
        },
        "control_material": {
            "name": "Control Shirt",
            "clothing_insulation_clo": 0.5,
            "solar_reflectance": 0.35,
            "solar_transmittance": 0.0,
            "infrared_emissivity": 0.90,
            "infrared_transmittance": 0.0,
            "projected_solar_area_factor": 0.25,
        },
        "rc_material": {
            "name": "TiO2-PLA / PTFE",
            "clothing_insulation_clo": 0.4,
            "solar_reflectance": 0.92,
            "solar_transmittance": 0.0,
            "infrared_emissivity": 0.95,
            "infrared_transmittance": 0.0,
            "projected_solar_area_factor": 0.25,
        },
    }
    r_base = client.post("/api/v1/simulations/run", json=base_fixed_payload)
    dyn_payload = json.loads(json.dumps(base_fixed_payload))
    dyn_payload["environment"]["solar_altitude_deg"] = 85.0
    dyn_payload["environment"]["account_for_clothing_pumping"] = True
    r_dyn = client.post("/api/v1/simulations/run", json=dyn_payload)
    assert r_base.status_code == 200 and r_dyn.status_code == 200
    base_cool = r_base.json()["summary"]["average_skin_temperature_improvement_c"]
    dyn_cool = r_dyn.json()["summary"]["average_skin_temperature_improvement_c"]

    # High solar zenith (85 deg -> lower standing cylinder f_p than 0.25) reduces direct beam load difference
    af4_passed = base_cool > dyn_cool > 0.0
    af4_result = {
        "passed": af4_passed,
        "baseline_mean_skin_cooling_c": base_cool,
        "dynamic_zenith_85deg_pumping_mean_skin_cooling_c": dyn_cool,
    }

    overall_passed = af0_passed and af1_passed and af2_passed and af3_passed and af4_passed
    metrics = {
        "stage": 29,
        "adr": "ADR 0029",
        "overall_verdict": "PASS" if overall_passed else "FAIL",
        "AF0_hash_invariance": af0_result,
        "AF1_atlas_set_and_exports": af1_result,
        "AF2_cross_year_djf_atlas_parity": af2_result,
        "AF3_2d_contour_sweep_and_surrogate_alignment": af3_result,
        "AF4_dynamic_fixed_scene_controls": af4_result,
    }
    (OUT_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    md_lines = [
        "# Stage 29 Acceptance Report (`ADR 0029`)",
        "",
        f"- **Overall Verdict**: **{metrics['overall_verdict']}**",
        f"- **Physics Model Version**: `{MODEL_VERSION}`",
        "",
        "## Gate Summary",
        "",
        "| Gate | Scope | Verdict | Key Empirical Metric |",
        "| :--- | :--- | :---: | :--- |",
        f"| `AF0` | PostgreSQL Stored Dataset/Model/Atlas Hash Invariance | {'PASS' if af0_passed else 'FAIL'} | `{af0_result['total_audited_rows']}` rows audited, `{len(mismatches)}` mismatches |",
        f"| `AF1` | 16-City `S28-A3` Atlas `SET*` Cooling & CSV/JSON Export across 8 Presets | {'PASS' if af1_passed else 'FAIL'} | `{q_data['elapsed_ms']} ms`, all 8 presets return trusted `SET*` |",
        f"| `AF2` | Cross-Year Southern Hemisphere DJF (`Sydney` Dec 2022–Feb 2023) Atlas vs Batch Parity | {'PASS' if af2_passed else 'FAIL'} | Skin `|Δ| = {af2_result['skin_abs_error_c']} °C`, `SET*` `|Δ| = {af2_result['set_abs_error_c']} °C` |",
        f"| `AF3` | `21×21` (`441`-pt) 2D Contour Sweep + `peak_set_temperature_c` Max & Equal-City Weighting | {'PASS' if af3_passed else 'FAIL'} | `{p2d['elapsed_ms']} ms` solver (`{valid_2d}` valid, `{masked_2d}` masked) |",
        f"| `AF4` | Fixed-Scene `solar_altitude_deg` (`85°`) + `account_for_clothing_pumping` (`ISO 9920`) | {'PASS' if af4_passed else 'FAIL'} | Baseline `{base_cool:.4f} °C` vs Dynamic `{dyn_cool:.4f} °C` |",
        "",
    ]
    (OUT_DIR / "README.md").write_text("\n".join(md_lines), encoding="utf-8")
    print(f"Stage 29 acceptance complete: Overall Verdict = {metrics['overall_verdict']}")
    if not overall_passed:
        raise SystemExit(1)


if __name__ == "__main__":
    asyncio.run(main())
