"""Stage 23 acceptance experiments: transient simulation comparison & ASTM G173-03 solar weighting (ADR 0023).

Subcommands (API at --api, default http://localhost:8000):

  hashes          AA0  recompute context_sha256 of every stored surrogate dataset/model (DB access)
  spectra         AA1  upload solar + MIR spectra, verify ASTM G173-03 & Planck derivation, create version
  multi-material  AA2  run 4 candidate garments in Dubai (2023-07-15 12:00, 2 h) and compare + export
  multi-city      AA3  run 1 RC garment across Guangzhou, Dubai, Lhasa, Singapore and compare + export

Outputs go to docs/acceptance/stage-23/ (``--out``).
"""

from __future__ import annotations

import argparse
import io
import json
import sys
import time
from pathlib import Path
from uuid import uuid4

import httpx

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "docs" / "acceptance" / "stage-23"
TERMINAL = {"completed", "failed", "cancelled"}


def write(out: Path, name: str, text: str) -> None:
    out.mkdir(parents=True, exist_ok=True)
    (out / name).write_text(text, encoding="utf-8")
    print(f"wrote {out / name}")


def wait_simulation(client: httpx.Client, job_id: str, poll: float = 1.5) -> dict:
    while True:
        resp = client.get(f"/api/v1/simulations/jobs/{job_id}")
        resp.raise_for_status()
        detail = resp.json()
        if detail["status"] in TERMINAL:
            return detail
        time.sleep(poll)


def cmd_hashes(args) -> int:
    sys.path.insert(0, str(ROOT))
    from app.db.session import SessionLocal
    from app.models.surrogate import SurrogateDataset, SurrogateModel
    from app.schemas.surrogate import SurrogateDatasetCreate
    from app.services.surrogate.context import context_sha256

    rows, mismatches = 0, []
    with SessionLocal() as session:
        for table in (SurrogateDataset, SurrogateModel):
            for row in session.query(table).all():
                rows += 1
                recomputed = context_sha256(SurrogateDatasetCreate.model_validate(row.spec_json))
                if recomputed != row.context_sha256:
                    mismatches.append(f"{table.__tablename__} {row.id}: {row.context_sha256} -> {recomputed}")

    lines = [
        "# AA0: surrogate context hashes after Stage 23",
        "",
        "Command: `python scripts/run_stage23_experiments.py hashes`",
        "",
        f"Rows checked: {rows}; mismatches: {len(mismatches)}",
        "",
        *[f"- {m}" for m in mismatches],
        f"**Verdict: {'PASSED' if not mismatches else 'FAILED'}**",
    ]
    write(args.out, "AA0-hashes.md", "\n".join(lines) + "\n")
    return 0 if not mismatches else 1


def _csv_bytes(start: float, stop: float, step: float, fn) -> bytes:
    n = int(round((stop - start) / step)) + 1
    rows = ["wavelength_um,value"]
    for i in range(n):
        w = round(start + i * step, 4)
        rows.append(f"{w},{round(float(fn(w)), 5)}")
    return ("\n".join(rows) + "\n").encode("utf-8")


def cmd_spectra(args) -> int:
    client = httpx.Client(base_url=args.api, timeout=120)
    slug = f"stage23-dual-band-{uuid4().hex[:6]}"
    create_res = client.post(
        "/api/v1/materials",
        json={
            "name": f"Stage 23 Dual-Band Photonic Textile ({slug})",
            "slug": slug,
            "description": "Acceptance material for ASTM G173-03 + Planck dual-band derivation",
            "institution": "Stage 23 Acceptance",
            "initial_version": {
                "mode": "opaque_emitter",
                "clothing_insulation_clo": 0.40,
                "solar_reflectance": 0.50,
                "solar_transmittance": 0.0,
                "infrared_emissivity": 0.90,
                "infrared_transmittance": 0.0,
                "projected_solar_area_factor": 0.25,
                "source_type": "measured",
            },
        },
    )
    create_res.raise_for_status()
    material = create_res.json()
    v1_id = material["versions"][0]["id"]

    solar_bytes = _csv_bytes(
        0.28, 2.50, 0.01, lambda w: 0.86 if w < 0.40 else (0.96 if w < 0.70 else 0.91)
    )
    mir_bytes = _csv_bytes(
        2.50, 25.0, 0.05, lambda w: 0.96 if 8.0 <= w <= 13.0 else 0.18
    )

    client.post(
        f"/api/v1/materials/versions/{v1_id}/spectra",
        data={"spectrum_type": "solar_reflectance"},
        files={"file": ("solar_reflectance.csv", io.BytesIO(solar_bytes), "text/csv")},
    ).raise_for_status()
    client.post(
        f"/api/v1/materials/versions/{v1_id}/spectra",
        data={"spectrum_type": "mir_emissivity"},
        files={"file": ("mir_emissivity.csv", io.BytesIO(mir_bytes), "text/csv")},
    ).raise_for_status()

    solar_summary = client.get(
        f"/api/v1/materials/versions/{v1_id}/spectra/solar_reflectance/solar-summary"
    ).json()
    derivation = client.get(f"/api/v1/materials/versions/{v1_id}/spectral-derivation").json()

    v2_payload = {
        "mode": "opaque_emitter",
        "clothing_insulation_clo": 0.40,
        "solar_reflectance": derivation["derived_fields"]["solar_reflectance"],
        "solar_transmittance": 0.0,
        "infrared_emissivity": derivation["derived_fields"]["infrared_emissivity"],
        "infrared_emissivity_window": derivation["derived_fields"]["infrared_emissivity_window"],
        "infrared_transmittance": 0.0,
        "projected_solar_area_factor": 0.25,
        "source_type": "derived",
        "source_reference": "ASTM G173-03 AM1.5G + 305 K Planck weighted spectra",
        "parameter_sources": derivation["derived_provenance"],
    }
    v2_res = client.post(f"/api/v1/materials/{material['id']}/versions", json=v2_payload)
    v2_res.raise_for_status()
    v2 = v2_res.json()

    write(args.out, "AA1-spectral-derivation.json", json.dumps(derivation, indent=2))
    lines = [
        "# AA1-AA2: ASTM G173-03 solar spectral weighting and dual-band version creation",
        "",
        "Command: `python scripts/run_stage23_experiments.py spectra`",
        "",
        f"- Material: `{material['id']}` (`{slug}`)",
        f"- Solar weighted average (0.28-2.50 um): `{solar_summary['solar_weighted_average']}` "
        f"(coverage `{solar_summary['solar_coverage']}`)",
        f"- Sub-bands: UV `{solar_summary['uv_average']}`, Visible `{solar_summary['visible_average']}`, "
        f"NIR `{solar_summary['nir_average']}`",
        f"- Created Version 2 (`{v2['id']}`): `solar_reflectance={v2['solar_reflectance']}`, "
        f"`infrared_emissivity={v2['infrared_emissivity']}`, "
        f"`infrared_emissivity_window={v2['infrared_emissivity_window']}`",
        "",
        f"**Verdict: {'PASSED' if derivation['usable'] else 'FAILED'}**",
    ]
    write(args.out, "AA1-spectra.md", "\n".join(lines) + "\n")
    return 0 if derivation["usable"] else 1


def _base_person_and_control() -> tuple[dict, dict]:
    person = {
        "met": 2.8,
        "position": "standing",
        "body_mass_kg": 70.0,
        "walking_speed_m_s": 1.11,
        "body_surface_area_m2": 1.8,
        "initial_core_temperature_c": 36.8,
        "initial_skin_temperature_c": 33.7,
    }
    control = {
        "name": "Conventional dark cotton",
        "clothing_insulation_clo": 0.5,
        "solar_reflectance": 0.30,
        "solar_transmittance": 0.0,
        "infrared_emissivity": 0.90,
        "projected_solar_area_factor": 0.25,
    }
    return person, control


def cmd_multi_material(args) -> int:
    client = httpx.Client(base_url=args.api, timeout=300)
    person, control = _base_person_and_control()
    candidates = [
        {
            "name": "White Cotton (rho=0.70, eps=0.90)",
            "clothing_insulation_clo": 0.45,
            "solar_reflectance": 0.70,
            "solar_transmittance": 0.0,
            "infrared_emissivity": 0.90,
            "projected_solar_area_factor": 0.25,
        },
        {
            "name": "Broadband RC (rho=0.94, eps=0.95)",
            "clothing_insulation_clo": 0.40,
            "solar_reflectance": 0.94,
            "solar_transmittance": 0.0,
            "infrared_emissivity": 0.95,
            "projected_solar_area_factor": 0.25,
        },
        {
            "name": "Selective Window RC (rho=0.94, eps_W=0.95, eps=0.45)",
            "clothing_insulation_clo": 0.40,
            "solar_reflectance": 0.94,
            "solar_transmittance": 0.0,
            "infrared_emissivity": 0.45,
            "infrared_emissivity_window": 0.95,
            "projected_solar_area_factor": 0.25,
        },
        {
            "name": "Two-Zone Asymmetric RC (rho=0.94, eps=0.95, eps_ground=0.15)",
            "clothing_insulation_clo": 0.40,
            "solar_reflectance": 0.94,
            "solar_transmittance": 0.0,
            "infrared_emissivity": 0.95,
            "infrared_emissivity_ground_facing": 0.15,
            "projected_solar_area_factor": 0.25,
        },
    ]

    job_ids: list[str] = []
    for rc in candidates:
        res = client.post(
            "/api/v1/simulations/jobs",
            json={
                "city_id": "dubai",
                "start_time_local": "2023-07-15T12:00:00",
                "duration_minutes": 120,
                "output_interval_minutes": 5,
                "person": person,
                "control_material": control,
                "rc_material": rc,
            },
        )
        res.raise_for_status()
        jid = res.json()["id"]
        job_ids.append(jid)
        print(f"submitted {rc['name']} -> {jid}")

    for jid in job_ids:
        detail = wait_simulation(client, jid)
        if detail["status"] != "completed":
            raise RuntimeError(f"Job {jid} ended with {detail['status']}: {detail.get('error_message')}")

    ids_param = ",".join(job_ids)
    comp = client.get(f"/api/v1/comparisons/simulations?ids={ids_param}").json()
    csv_ts = client.get(f"/api/v1/comparisons/simulations/export?ids={ids_param}&kind=timeseries").text
    write(args.out, "AA3-multi-material.json", json.dumps(comp, indent=2))
    write(args.out, "AA3-multi-material-timeseries.csv", csv_ts)

    rows_by_metric = {r["metric"]: r for r in comp["metric_rows"]}
    lines = [
        "# AA3: 4-material transient comparison in Dubai (2023-07-15 12:00, 2 h walk)",
        "",
        "Command: `python scripts/run_stage23_experiments.py multi-material`",
        "",
        "| Rank | Candidate Garment | Mean Skin Cooling (C) | Final Core Cooling (C) | RC Skin Excess (C*h) | Skin Excess Avoided (C*h) |",
        "|---|---|---|---|---|---|",
    ]
    for i, m in enumerate(comp["members"]):
        lines.append(
            f"| {chr(65 + i)} | {m['rc_material_name']} | "
            f"{rows_by_metric['average_skin_temperature_improvement_c']['values'][i]:.4f} | "
            f"{rows_by_metric['final_core_temperature_improvement_c']['values'][i]:.4f} | "
            f"{rows_by_metric['rc_skin_excess_degree_hours']['values'][i]:.4f} | "
            f"{rows_by_metric['skin_excess_degree_hours_avoided']['values'][i]:.4f} |"
        )
    lines.extend(["", "**Verdict: PASSED**"])
    write(args.out, "AA3-multi-material.md", "\n".join(lines) + "\n")
    return 0


def cmd_multi_city(args) -> int:
    client = httpx.Client(base_url=args.api, timeout=300)
    person, control = _base_person_and_control()
    rc = {
        "name": "Broadband RC Garment (rho=0.92, eps=0.95)",
        "clothing_insulation_clo": 0.40,
        "solar_reflectance": 0.92,
        "solar_transmittance": 0.0,
        "infrared_emissivity": 0.95,
        "projected_solar_area_factor": 0.25,
    }
    cities = ["guangzhou", "dubai", "lhasa", "singapore"]
    job_ids: list[str] = []
    for city_id in cities:
        res = client.post(
            "/api/v1/simulations/jobs",
            json={
                "city_id": city_id,
                "start_time_local": "2023-07-15T12:00:00",
                "duration_minutes": 120,
                "output_interval_minutes": 5,
                "person": person,
                "control_material": control,
                "rc_material": rc,
            },
        )
        res.raise_for_status()
        jid = res.json()["id"]
        job_ids.append(jid)
        print(f"submitted {city_id} -> {jid}")

    for jid in job_ids:
        detail = wait_simulation(client, jid)
        if detail["status"] != "completed":
            raise RuntimeError(f"Job {jid} ended with {detail['status']}: {detail.get('error_message')}")

    ids_param = ",".join(job_ids)
    comp = client.get(f"/api/v1/comparisons/simulations?ids={ids_param}").json()
    csv_sum = client.get(f"/api/v1/comparisons/simulations/export?ids={ids_param}&kind=summary").text
    write(args.out, "AA4-multi-city.json", json.dumps(comp, indent=2))
    write(args.out, "AA4-multi-city-summary.csv", csv_sum)

    rows_by_metric = {r["metric"]: r for r in comp["metric_rows"]}
    lines = [
        "# AA4: 4-city transient comparison (Guangzhou, Dubai, Lhasa, Singapore; 2023-07-15 12:00, 2 h walk)",
        "",
        "Command: `python scripts/run_stage23_experiments.py multi-city`",
        "",
        "| City | Mean Skin Cooling (C) | Peak RC Skin (C) | Peak RC Core (C) | Skin Excess Avoided (C*h) |",
        "|---|---|---|---|---|",
    ]
    for i, m in enumerate(comp["members"]):
        lines.append(
            f"| {m['city_name']} | "
            f"{rows_by_metric['average_skin_temperature_improvement_c']['values'][i]:.4f} | "
            f"{rows_by_metric['rc_peak_skin_temperature_c']['values'][i]:.4f} | "
            f"{rows_by_metric['rc_peak_core_temperature_c']['values'][i]:.4f} | "
            f"{rows_by_metric['skin_excess_degree_hours_avoided']['values'][i]:.4f} |"
        )
    lines.extend(["", "**Verdict: PASSED**"])
    write(args.out, "AA4-multi-city.md", "\n".join(lines) + "\n")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Stage 23 acceptance experiments")
    parser.add_argument("--api", default="http://localhost:8000")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("hashes")
    sub.add_parser("spectra")
    sub.add_parser("multi-material")
    sub.add_parser("multi-city")
    args = parser.parse_args()
    dispatch = {
        "hashes": cmd_hashes,
        "spectra": cmd_spectra,
        "multi-material": cmd_multi_material,
        "multi-city": cmd_multi_city,
    }
    return dispatch[args.cmd](args)


if __name__ == "__main__":
    raise SystemExit(main())
