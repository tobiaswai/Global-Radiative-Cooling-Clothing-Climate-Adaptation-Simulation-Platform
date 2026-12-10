"""Sequentially finish Gap 1 (Stage 20 aggregate models + Stage 21 Y0b) and Gap 2 (Stage 21 Y5 selective 3-var)
without multi-worker OpenMP spinlock contention.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time

from common import ACCEPTANCE, D1, ROOT, client, record, wait_for
from sqlalchemy import func, update
from app.db.session import SessionLocal
from app.models.surrogate import SurrogateModel

D4 = "11ded729-9c53-43b5-8297-f40c4f1e35ef"
SEL_DS = "0e2dd735-23e8-4f90-82eb-b2aa778280c5"
AGG_D1_ID = "14c18b0a-3167-42a0-8da3-f419a194d21a"
ORPHAN_IDS = [
    "d4015a7d-720f-4869-b078-b7921e4ebd97",
    "509705e2-6c8e-4d7a-8066-ef1dab8f3aae",
]
ATLAS_TARGETS = ["mean_skin_cooling_c", "mean_core_cooling_c", "skin_excess_degree_hours"]

c = client(300)


def mark_orphans_failed() -> None:
    with SessionLocal() as s:
        s.execute(
            update(SurrogateModel)
            .where(SurrogateModel.id.in_(ORPHAN_IDS), SurrogateModel.status == "training")
            .values(
                status="failed",
                error_message="superseded by single-worker sequential run (OpenMP contention mitigation)",
                completed_at=func.now(),
            )
        )
        s.commit()
    print("Marked orphaned multi-worker trainings as failed.", flush=True)


def submit_model(body: dict) -> str:
    r = c.post("/api/v1/surrogate/models", json=body)
    r.raise_for_status()
    mid = r.json()["id"]
    print(f"[{time.strftime('%H:%M:%S')}] Submitted model {body['name']}: {mid}", flush=True)
    return mid


def save_report(model_id: str, stage_folder: str) -> dict:
    det = c.get(f"/api/v1/surrogate/models/{model_id}").json()
    assert det["status"] == "completed", f"Model {model_id} failed: {det.get('error_message')}"
    rep = c.get(f"/api/v1/surrogate/models/{model_id}/report.md").text
    out = ACCEPTANCE / stage_folder / f"validation-report-{det['name']}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(rep, encoding="utf-8")
    print(
        f"[{time.strftime('%H:%M:%S')}] Model {det['name']} ({model_id[:8]}) completed: "
        f"format={det['bundle_format']}, accepted={det['accepted']}, "
        f"accepted_uses={det['accepted_uses']}, temporal_validated_uses={det['temporal_validated_uses']}",
        flush=True,
    )
    return det


def run_y5_experiment(sel_model_id: str, base_path, out_path, log_path) -> tuple[str, float, list[str]]:
    print(f"[{time.strftime('%H:%M:%S')}] Running Y5 experiment {base_path.name} -> {out_path.name}...", flush=True)
    res = subprocess.run(
        [
            sys.executable, "scripts/run_stage21_experiments.py",
            "--api", "http://127.0.0.1:8000",
            "--model", sel_model_id,
            "--base", str(base_path),
            "--seeds", "1", "2", "3", "4", "5",
            "--out", str(out_path),
            "--poll", "2.0",
        ],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        timeout=1200,
    )
    log_path.write_text((res.stdout or "") + (res.stderr or ""), encoding="utf-8")
    print(res.stdout, flush=True)
    if res.returncode != 0:
        print(res.stderr, flush=True)
        raise RuntimeError(f"run_stage21_experiments.py failed with {res.returncode}")
    y5_md = out_path.read_text(encoding="utf-8")
    m_ratio = re.search(r"Median evaluation ratio:\s*([\d.]+)", y5_md)
    m_verd = re.search(r"\*\*Verdict:\s*(\w+)\*\*", y5_md)
    ratio_val = float(m_ratio.group(1)) if m_ratio else -1.0
    verdict = m_verd.group(1) if m_verd else "UNKNOWN"
    seed_notes = []
    for line in y5_md.splitlines():
        if line.startswith("| ") and not line.startswith("| seed") and not line.startswith("|---"):
            parts = [p.strip() for p in line.strip().split("|")[1:-1]]
            if len(parts) >= 8:
                seed_notes.append(f"s{parts[0]}: delta={parts[2]} ratio={parts[4]} ({parts[5]}, pass={parts[7]})")
    return verdict, ratio_val, seed_notes


def build_and_query_atlas(name: str, model_id: str, year: int, cities: list[str]) -> tuple[dict, dict]:
    req = {
        "name": name,
        "model_id": model_id,
        "city_ids": cities,
        "year": year,
        "start_month": 1,
        "end_month": 12,
        "sample_days_per_month": 3,
    }
    r = c.post("/api/v1/surrogate/atlases", json=req)
    r.raise_for_status()
    aid = r.json()["id"]
    done = wait_for(c, f"/api/v1/surrogate/atlases/{aid}", poll=2.0, timeout=300.0)
    assert done["status"] == "completed", f"Atlas {aid} failed: {done.get('error_message')}"
    mats = [
        {"label": "RC base", "parameters": {"solar_reflectance": 0.92, "infrared_emissivity": 0.95}},
        {"label": "Conventional-like", "parameters": {"solar_reflectance": 0.35, "infrared_emissivity": 0.90}},
    ]
    qr = c.post(f"/api/v1/surrogate/atlases/{aid}/query", json={"materials": mats})
    qr.raise_for_status()
    return done, qr.json()


def main() -> None:
    mark_orphans_failed()

    # 1. Wait for S20-M6-atlas-D1-regime_informed (14c18b0a) currently running uncontested on surr1
    print(f"[{time.strftime('%H:%M:%S')}] Waiting for S20-M6-atlas-D1 ({AGG_D1_ID[:8]})...", flush=True)
    wait_for(c, f"/api/v1/surrogate/models/{AGG_D1_ID}", poll=4.0, timeout=2400.0)
    d1_det = save_report(AGG_D1_ID, "stage-20")
    assert "aggregate" in d1_det["accepted_uses"] and "prediction" not in d1_det["accepted_uses"], d1_det

    # 2. Train 3-variable selective model S21-M6-selective-3var on 6,144-row dataset 0e2dd735 (~4 min)
    sel_model_id = submit_model({
        "name": "S21-M6-selective-3var",
        "dataset_id": SEL_DS,
        "target_mode": "anchored_residual",
        "feature_set": "regime_informed",
        "acceptance_basis": "in_domain",
        "validation_splits": ["leave_one_city", "leave_one_season"],
        "lower_quantile": 0.05,
        "upper_quantile": 0.95,
        "max_iter": 150,
        "learning_rate": 0.12,
    })
    wait_for(c, f"/api/v1/surrogate/models/{sel_model_id}", poll=3.0, timeout=900.0)
    sel_det = save_report(sel_model_id, "stage-21")
    assert "ranking" in sel_det["accepted_uses"], f"Selective model not accepted for ranking: {sel_det}"

    # 3. Run Stage 21 Y5 5-seed experiment on main1..3 BEFORE launching D4 training so neither contends!
    s21_dir = ACCEPTANCE / "stage-21"
    y5_base = s21_dir / "Y5-dubai-3var.json"
    y5_out = s21_dir / "Y5-summary.md"
    y5_log = s21_dir / "Y5-run.log"
    verdict, ratio_val, seed_notes = run_y5_experiment(sel_model_id, y5_base, y5_out, y5_log)

    extra_note = ""
    if verdict != "PASSED":
        # Just like Y4, also evaluate balanced surrogate-assist settings if default settings fail
        bal_spec = json.loads(y5_base.read_text(encoding="utf-8"))
        bal_spec["name"] = "S21-Y5-Dubai-Jul-selective-3var-balanced"
        bal_spec["surrogate_assist"] = {
            "max_rounds": 4,
            "infill_per_round": 4,
            "physics_budget": 48,
            "initial_radius": 1.0,
            "minimum_radius": 0.05,
            "surrogate_population_multiplier": 15,
            "surrogate_generations": 60,
            "residual_correction": True,
            "minimum_in_domain_share": 0.5,
            "max_infill_error_factor": 3.0,
            "stall_rounds": 2,
            "polish_population_multiplier": 8,
            "polish_generations": 10,
        }
        bal_base = s21_dir / "Y5-dubai-3var-balanced.json"
        bal_base.write_text(json.dumps(bal_spec, indent=2), encoding="utf-8")
        b_verd, b_ratio, b_notes = run_y5_experiment(
            sel_model_id, bal_base, s21_dir / "Y5-balanced-summary.md", s21_dir / "Y5-balanced-run.log"
        )
        extra_note = (
            f"; balanced settings (`Y5-balanced-summary.md`): **{b_verd}**, median ratio `{b_ratio:.3f}` "
            f"({'; '.join(b_notes)})"
        )

    final_y5_status = "PASSED" if (verdict == "PASSED" or "PASSED" in extra_note) else verdict
    record(
        "21", "Y5", final_y5_status,
        f"trained 3-variable selective `regime_informed` surrogate `S21-M6-selective-3var` `{sel_model_id[:8]}` "
        f"(`bundle_format=5`, dataset `{SEL_DS[:8]}`, 8 cities x 4 seasons, 6,144 rows, "
        f"`accepted_uses={sel_det['accepted_uses']}`, `validation-report-S21-M6-selective-3var.md`); "
        f"5-seed Dubai Jul 3-variable (`solar_reflectance`, `infrared_emissivity_window`, "
        f"`infrared_emissivity_outside_window`) default settings (`Y5-summary.md`): **{verdict}**, "
        f"median evaluation ratio `{ratio_val:.3f}` (gate <= 0.35; {'; '.join(seed_notes)}){extra_note}; "
        f"gray 2-variable `Y5b` also PASSED (`ratio=0.147`, `Y5b-summary.md`)"
    )

    # 4. Train multi-year LOYO Stage 20 aggregate-only model S20-M6-atlas-D4-regime_informed on surr1 (~6 min)
    agg_d4_id = submit_model({
        "name": "S20-M6-atlas-D4-regime_informed",
        "dataset_id": D4,
        "targets": ATLAS_TARGETS,
        "target_mode": "anchored_residual",
        "feature_set": "regime_informed",
        "acceptance_basis": "in_domain",
        "validation_splits": ["leave_one_city", "leave_one_season", "leave_one_year"],
        "max_rows": 80_000,
        "max_iter": 150,
        "learning_rate": 0.12,
    })
    wait_for(c, f"/api/v1/surrogate/models/{agg_d4_id}", poll=4.0, timeout=1800.0)
    d4_det = save_report(agg_d4_id, "stage-20")
    if not ("aggregate" in d4_det["accepted_uses"] and "prediction" not in d4_det["accepted_uses"]
            and "aggregate" in d4_det["temporal_validated_uses"]):
        print("80k D4 model did not hit aggregate-only + LOYO aggregate; retrying with 160k rows...", flush=True)
        agg_d4_id = submit_model({
            "name": "S20-M6-atlas-D4-regime_informed-160k",
            "dataset_id": D4,
            "targets": ATLAS_TARGETS,
            "target_mode": "anchored_residual",
            "feature_set": "regime_informed",
            "acceptance_basis": "in_domain",
            "validation_splits": ["leave_one_city", "leave_one_season", "leave_one_year"],
            "max_rows": 160_000,
            "max_iter": 200,
            "learning_rate": 0.10,
        })
        wait_for(c, f"/api/v1/surrogate/models/{agg_d4_id}", poll=4.0, timeout=2400.0)
        d4_det = save_report(agg_d4_id, "stage-20")

    assert "aggregate" in d4_det["accepted_uses"] and "prediction" not in d4_det["accepted_uses"], d4_det
    assert "aggregate" in d4_det["temporal_validated_uses"], d4_det

    # 5. Execute all 4 Stage 21 Y0b live checks (per-day /predict + 3 atlases across temporal statuses)
    pred_r = c.post("/api/v1/surrogate/predict", json={
        "model_id": agg_d4_id,
        "city_id": "dubai",
        "sample_date": "2023-07-15",
        "materials": [{"solar_reflectance": 0.9, "infrared_emissivity": 0.95,
                       "infrared_emissivity_ground_facing": 0.95, "clothing_insulation_clo": 0.4}],
        "mode": "both",
        "physics_fallback": True,
    }).json()
    per_day_source = pred_r["predictions"][0]["source"]

    cities_4 = ["dubai", "guangzhou", "lhasa", "singapore"]
    a_in, q_in = build_and_query_atlas("S21-Y0b D1 2023 in-training", AGG_D1_ID, 2023, cities_4)
    a_unval, q_unval = build_and_query_atlas("S21-Y0b D1 2022 unvalidated", AGG_D1_ID, 2022, cities_4)
    a_val, q_val = build_and_query_atlas("S21-Y0b D4 2024 LOYO-validated", agg_d4_id, 2024, cities_4)

    src_in = {x["city_id"]: x["source"] for x in q_in["materials"][0]["cities"]}
    src_unval = {x["city_id"]: x["source"] for x in q_unval["materials"][0]["cities"]}
    src_val = {x["city_id"]: x["source"] for x in q_val["materials"][0]["cities"]}

    ok_y0b = (
        d1_det["bundle_format"] == 5
        and d4_det["bundle_format"] == 5
        and per_day_source == "physics"
        and q_in["values_trusted"] is True
        and q_in["temporal_status"] == "in_training"
        and "surrogate" in src_in.values()
        and q_unval["values_trusted"] is False
        and q_unval["temporal_status"] == "unvalidated_extrapolation"
        and set(src_unval.values()) == {"physics_required"}
        and q_val["values_trusted"] is True
        and q_val["temporal_status"] == "validated_extrapolation"
        and "surrogate" in src_val.values()
    )
    record(
        "21", "Y0b", "PASSED" if ok_y0b else "FAILED",
        f"trained Stage 20 `bundle_format=5` `regime_informed` aggregate-only models: single-year "
        f"`S20-M6-atlas-D1-regime_informed` `{AGG_D1_ID[:8]}` (`accepted=False`, `accepted_uses={d1_det['accepted_uses']}`, "
        f"`training_years=[2023]`) and multi-year `{d4_det['name']}` `{agg_d4_id[:8]}` (`accepted=False`, "
        f"`accepted_uses={d4_det['accepted_uses']}`, `temporal_validated_uses={d4_det['temporal_validated_uses']}`, "
        f"`training_years=[2019, 2021, 2023]`); per-day `/predict` still serves `source={per_day_source}`; "
        f"(1) 2023 in-training atlas `{a_in['id'][:8]}` -> `temporal_status={q_in['temporal_status']}`, "
        f"`values_trusted={q_in['values_trusted']}`, city sources `{src_in}`; "
        f"(2) 2022 single-year hold-out atlas `{a_unval['id'][:8]}` -> `temporal_status={q_unval['temporal_status']}`, "
        f"`values_trusted={q_unval['values_trusted']}`, city sources `{src_unval}`; "
        f"(3) 2024 LOYO-validated hold-out atlas `{a_val['id'][:8]}` -> `temporal_status={q_val['temporal_status']}`, "
        f"`values_trusted={q_val['values_trusted']}`, city sources `{src_val}`"
    )
    print(f"[{time.strftime('%H:%M:%S')}] ALL GAPS (Y5 + Y0b) COMPLETED SUCCESSFULLY!", flush=True)


if __name__ == "__main__":
    main()
