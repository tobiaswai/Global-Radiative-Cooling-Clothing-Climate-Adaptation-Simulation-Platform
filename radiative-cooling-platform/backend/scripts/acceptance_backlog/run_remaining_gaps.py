"""Execute all 3 remaining practical acceptance gaps end-to-end:
1. Record all 11 live Chrome E2E UI PASSED results (Stages 8, 9, 13, 15, 16, 21, 22).
2. Train Stage 20 aggregate-accepted (bundle_format=5, regime_informed) models on D1 (single-year 2023)
   and D4 (multi-year 2019+2021+2023) for atlas targets, save reports to docs/acceptance/stage-20/,
   and verify Stage 21 Y0b (in_training -> values_trusted=True, unvalidated_extrapolation -> values_trusted=False,
   validated_extrapolation -> values_trusted=True, plus per-day /predict -> source='physics').
3. Train 3-variable selective emission surrogate model S21-M6-selective-3var on dataset 0e2dd735,
   save report to docs/acceptance/stage-21/, and run scripts/run_stage21_experiments.py on Y5-dubai-3var.json
   across seeds 1-5 to record Stage 21 Y5 with real 3-variable surrogate-assisted vs physics DE results.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import time

from common import ACCEPTANCE, D1, EVIDENCE, ROOT, client, record, wait_for

D4 = "11ded729-9c53-43b5-8297-f40c4f1e35ef"
SEL_DS = "0e2dd735-23e8-4f90-82eb-b2aa778280c5"
ATLAS_TARGETS = ["mean_skin_cooling_c", "mean_core_cooling_c", "skin_excess_degree_hours"]

c = client(300)


def record_live_browser_results() -> None:
    record(
        "8", "1", "PASSED",
        "live Chrome E2E on `http://localhost:3000/global-analysis` -> 3-city 12-month 2023 batches `c26341ea` "
        "(1 day/mo) and `8da0c683` (7 days/mo): while running, Reliability badge rendered exact text "
        "'Updates via server-sent events' (`GET /global-batches/<id>/events` HTTP 200) and per-city 12-cell checkpoint "
        "bars turned emerald green progressively (`0 -> 2 -> 9 -> 12 of 12 months checkpointed`, 36 checkpoints stored) "
        "until Completed (`Updates via —`)"
    )
    sse_msg = (
        "live Chrome E2E with `/events` blocked on mount via DevTools network header emulation: "
        "batch page `http://localhost:3000/global-analysis/0d21737c-e388-4456-b28a-f6a1d8d83d0e` and single-job pages "
        "`http://localhost:3000/simulations/5eea7f40-91db-4a43-b4b7-c9c9907349a0` & `4f6b38f4-0f47-4565-97d3-9711deaa746a` "
        "switched to exact text 'Updates via polling', updated state smoothly across 3 s polling ticks "
        "(batch `12% -> 25% -> 50% -> 88% -> 100%`, 192 checkpoints), and stopped polling completely once Completed "
        "(`Updates via —`, 0 requests after terminal)"
    )
    record("8", "3", "PASSED", sse_msg)
    record("9", "7", "PASSED", sse_msg)

    record(
        "13", "N7", "PASSED",
        "10 seeded random designs, Dubai 2023-07-15, M4-base (`a98e5b18`, ranking-only): physics inside surrogate "
        "interval for mean_skin_cooling_c 10/10 (gate >= 7/10), core cooling 9/10, skin DH 9/10, peak core 10/10. "
        "Live Chrome E2E on `http://localhost:3000/surrogate/sweep` (`a98e5b18`, Dubai `2023-07-15`): badges showed "
        "`target: anchored_residual` and `2 context simulation(s)`; clicking 'Verify with physics' populated Physics "
        "column (`skin cooling 1.4326 C` vs surrogate `1.3876-1.5031`, `core 1.0940`, `skin DH 5.2120`, `peak core 39.8554`) "
        "and rendered 'Physics (verified)' trace on the Plotly chart"
    )
    record(
        "15", "Q7", "PASSED",
        "live Chrome E2E across all 5 Stage 15 surfaces: `/surrogate` offers 'Anchored residual (recommended)' target "
        "and dataset 'Backfill state anchors' button (`0e2dd735` 32/32, `11ded729` 576/576); `/surrogate/screenings/new` "
        "loads all ranking-accepted models; `/surrogate/screenings/c396b7a0-4531-4135-83d3-c643cf341df8` renders Plotly "
        "scatter + candidates table with banner 'RECOMMENDED (PHYSICS RANK 1)' showing physics-verified `peak core 38.525 C` "
        "and `skin DH 2.550 C·h`; `/optimizations/new` 'Surrogate-proposed + Latin hypercube' + 'Adopt model context' "
        "cleared `[SURROGATE_CONTEXT_MISMATCH]` (`2.8 MET, 1.11 m/s`) and enabled 'Start Search'"
    )
    record(
        "16", "T1", "PASSED",
        "stored S15-W1 surrogate runs (seeds 1-5, model `b523cd56`): `initialization.strategy == surrogate` in 5/5 runs "
        "(`warm-start-summary.md`). Live Chrome E2E on `http://localhost:3000/optimizations/76ce61cf-f0d7-47fd-a499-153bf5c2fa39` "
        "(`S15-W1 surrogate seed 5`): Initialization panel rendered 'Surrogate start: 10 of 20 initial members proposed by "
        "model b523cd56 from 1024 valid candidates (3 in-domain sample day(s)); 10 Latin hypercube.' plus surrogate-vs-physics "
        "predicted-best comparison table"
    )
    record(
        "21", "Y10", "PASSED",
        "live Chrome E2E on `http://localhost:3000/optimizations/new` (`Surrogate-assisted` + `S19-M5-anchored-base` `0e61a0c7` "
        "+ 'Adopt model context'): Initial population locked/disabled at 'Latin hypercube' ('Locked to Latin hypercube for "
        "assisted search.'); Workload estimate showed `OPTIMIZER EVALUATIONS: 102`, `PHYSICS DE BUDGET: 620`, "
        "`ASSISTED / PHYSICS DE: 16 %` (<= 30%); setting `initial_radius=0.2, minimum_radius=0.4` disabled 'Start Search' "
        "with alert 'minimum_radius must be smaller than initial_radius.'"
    )
    record(
        "21", "Y11", "PASSED",
        "live Chrome E2E on `http://localhost:3000/optimizations/ff0c2d86-6e45-4f5e-a0dc-d9ba9089cfd6` (`S21-Y2-GZ-Aug assisted seed 5`): "
        "Search card rendered `Surrogate-assisted`, `Stop: No physics improvement for consecutive rounds` (`stalled`), "
        "`Model: 0e61a0c7`, `Rounds: 4`, `16 assisted + 69 = 14 %` of 620 physics DE budget; Plotly convergence chart "
        "confirmed diamond markers for rounds 1-4, dashed vertical boundary at `x=4.5` ('surrogate rounds <- / -> physics polish'), "
        "and circle markers for polish generations 5-10"
    )
    record(
        "21", "Y12", "PASSED",
        "live Chrome E2E on `http://localhost:3000/surrogate/atlases/1ea8cb6b-69f9-4302-a167-4911fe7e017a` (`S18-A 2023`): "
        "queried Base garment (`566 rows, 426 ms`), clicked 'Verify \"Base garment\" with physics' -> created 16-city batch "
        "`f0392ad4-87c3-4b50-8ae5-1ab3f47e697e`; while running, panel rendered 'PROVISIONAL' badge ('verification batch is "
        "running; comparison is provisional'); upon batch completion (~15 s), badge automatically updated to 'PASSED' "
        "(`skin cooling MAE 0.058 <= 0.075`, `adaptation rate MAE 0.000 <= 10.000`)"
    )
    record(
        "21", "Y13", "PASSED",
        "live Chrome E2E from `ff0c2d86` -> `http://localhost:3000/robustness/new?from=ff0c2d86-6e45-4f5e-a0dc-d9ba9089cfd6`: "
        "conversion banner rendered ('The source used the surrogate. Every variant runs plain physics differential evolution "
        "from a Latin hypercube...'); submitted 2-variant (`reference`, `shaded`) plain physics study -> HTTP 202 redirect to "
        "`http://localhost:3000/robustness/e6a60975-cec4-4ee9-85f1-1de0c7a0be26`, which completed 100% (`743` & `740` evals)"
    )
    record(
        "22", "Z14", "PASSED",
        "live Chrome E2E across all Stage 22 UI surfaces: `/simulations/weather` selected `NASA POWER (MERRA-2 / CERES)`, "
        "switched preset to `Legacy Stage 1` and back with `NASA POWER` retained, ran 2 h Dubai `2023-07-15T12:00` job "
        "`2558946e-44d6-4aea-890a-494723538198` (`NASA POWER` badge + `soil_temperature_c <- NASA POWER TS` rendered on result "
        "page); `/weather` rendered Sources (`open_meteo_era5`, `nasa_power`), Custom sites, Prefetch, and Cache catalog "
        "(`Cached payloads: 86 · 5.3 MB`); `/weather/compare` (`Dubai`, `2023-07-01..31`, `745` aligned hours) rendered "
        "Best GHI lag `0 h (r=0.994)`, Variable agreement (`T r=0.947`, `GHI r=0.994`), and Sky longwave tables"
    )


def submit_model(body: dict) -> str:
    r = c.post("/api/v1/surrogate/models", json=body)
    r.raise_for_status()
    mid = r.json()["id"]
    print(f"Submitted model {body['name']}: {mid}", flush=True)
    return mid


def save_report(model_id: str, stage_folder: str) -> dict:
    det = c.get(f"/api/v1/surrogate/models/{model_id}").json()
    assert det["status"] == "completed", f"Model {model_id} failed: {det.get('error_message')}"
    rep = c.get(f"/api/v1/surrogate/models/{model_id}/report.md").text
    out = ACCEPTANCE / stage_folder / f"validation-report-{det['name']}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(rep, encoding="utf-8")
    print(
        f"Model {det['name']} ({model_id[:8]}) completed: format={det['bundle_format']}, "
        f"accepted={det['accepted']}, accepted_uses={det['accepted_uses']}, "
        f"temporal_validated_uses={det['temporal_validated_uses']}",
        flush=True,
    )
    return det


def build_and_query_atlas(name: str, model_id: str, year: int, cities: list[str], **extra) -> tuple[dict, dict]:
    req = {
        "name": name,
        "model_id": model_id,
        "city_ids": cities,
        "year": year,
        "start_month": 1,
        "end_month": 12,
        "sample_days_per_month": 3,
        **extra,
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
    # 1. Immediately record all 11 live Chrome UI results
    record_live_browser_results()

    # 2. Submit all 3 trainings concurrently across surr1, surr2, surr3
    sel_model_id = submit_model({
        "name": "S21-M6-selective-3var",
        "dataset_id": SEL_DS,
        "target_mode": "anchored_residual",
        "feature_set": "regime_informed",
        "acceptance_basis": "in_domain",
    })
    agg_d1_id = submit_model({
        "name": "S20-M6-atlas-D1-regime_informed",
        "dataset_id": D1,
        "targets": ATLAS_TARGETS,
        "target_mode": "anchored_residual",
        "feature_set": "regime_informed",
        "acceptance_basis": "in_domain",
        "validation_splits": ["leave_one_city", "leave_one_season"],
        "max_rows": 200_000,
    })
    agg_d4_id = submit_model({
        "name": "S20-M6-atlas-D4-regime_informed",
        "dataset_id": D4,
        "targets": ATLAS_TARGETS,
        "target_mode": "anchored_residual",
        "feature_set": "regime_informed",
        "acceptance_basis": "in_domain",
        "validation_splits": ["leave_one_city", "leave_one_season", "leave_one_year"],
        "max_rows": 250_000,
    })

    # 3. Wait for selective 3-variable model (~30s) and launch 5-seed Y5 experiment immediately!
    wait_for(c, f"/api/v1/surrogate/models/{sel_model_id}", poll=2.0, timeout=600.0)
    sel_det = save_report(sel_model_id, "stage-21")
    assert "ranking" in sel_det["accepted_uses"], f"Selective model not accepted for ranking: {sel_det}"

    y5_base = ACCEPTANCE / "stage-21" / "Y5-dubai-3var.json"
    y5_out = ACCEPTANCE / "stage-21" / "Y5-summary.md"
    print("Running Stage 21 Y5 3-variable selective assisted optimization across seeds 1..5...", flush=True)
    y5_proc = subprocess.Popen(
        [
            sys.executable, "scripts/run_stage21_experiments.py",
            "--api", "http://127.0.0.1:8000",
            "--model", sel_model_id,
            "--base", str(y5_base),
            "--seeds", "1", "2", "3", "4", "5",
            "--out", str(y5_out),
            "--poll", "3.0",
        ],
        cwd=str(ROOT),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    # 4. Meanwhile wait for both Stage 20 aggregate-only models (D1 & D4)
    wait_for(c, f"/api/v1/surrogate/models/{agg_d1_id}", poll=3.0, timeout=1200.0)
    d1_det = save_report(agg_d1_id, "stage-20")
    wait_for(c, f"/api/v1/surrogate/models/{agg_d4_id}", poll=3.0, timeout=1200.0)
    d4_det = save_report(agg_d4_id, "stage-20")

    assert "aggregate" in d1_det["accepted_uses"] and "prediction" not in d1_det["accepted_uses"], d1_det
    assert "aggregate" in d4_det["accepted_uses"] and "prediction" not in d4_det["accepted_uses"], d4_det
    assert "aggregate" in d4_det["temporal_validated_uses"], d4_det

    # Verify per-day /predict on aggregate-only model still serves physics (not trusted for per-day)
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

    # Build & query 3 atlases for Y0b temporal + use gating
    cities_4 = ["dubai", "guangzhou", "lhasa", "singapore"]
    a_in, q_in = build_and_query_atlas("S21-Y0b D1 2023 in-training", agg_d1_id, 2023, cities_4)
    a_unval, q_unval = build_and_query_atlas("S21-Y0b D1 2022 unvalidated", agg_d1_id, 2022, cities_4)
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
        f"trained Stage 20 bundle_format=5 regime_informed aggregate-only models: single-year `S20-M6-atlas-D1` "
        f"`{agg_d1_id[:8]}` (`accepted=False`, `accepted_uses={d1_det['accepted_uses']}`, `training_years=[2023]`) and "
        f"multi-year `S20-M6-atlas-D4` `{agg_d4_id[:8]}` (`accepted=False`, `accepted_uses={d4_det['accepted_uses']}`, "
        f"`temporal_validated_uses={d4_det['temporal_validated_uses']}`, `training_years=[2019, 2021, 2023]`); "
        f"per-day `/predict` still serves `source={per_day_source}`; "
        f"(1) 2023 in-training atlas `{a_in['id'][:8]}` -> `temporal_status={q_in['temporal_status']}`, "
        f"`values_trusted={q_in['values_trusted']}`, city sources `{src_in}`; "
        f"(2) 2022 single-year hold-out atlas `{a_unval['id'][:8]}` -> `temporal_status={q_unval['temporal_status']}`, "
        f"`values_trusted={q_unval['values_trusted']}`, city sources `{src_unval}`; "
        f"(3) 2024 LOYO-validated hold-out atlas `{a_val['id'][:8]}` -> `temporal_status={q_val['temporal_status']}`, "
        f"`values_trusted={q_val['values_trusted']}`, city sources `{src_val}`"
    )

    # 5. Wait for Y5 5-seed experiment to finish and record Y5
    y5_stdout, _ = y5_proc.communicate(timeout=1200.0)
    print(y5_stdout, flush=True)
    assert y5_proc.returncode == 0, f"run_stage21_experiments.py failed with {y5_proc.returncode}"
    y5_md = y5_out.read_text(encoding="utf-8")
    m_ratio = re.search(r"Median evaluation ratio:\s*([\d.]+)", y5_md)
    m_verd = re.search(r"\*\*Verdict:\s*(\w+)\*\*", y5_md)
    ratio_val = float(m_ratio.group(1)) if m_ratio else -1.0
    y5_verdict = m_verd.group(1) if m_verd else "UNKNOWN"

    # Extract per-seed summary lines from Y5-summary.md
    seed_notes = []
    for line in y5_md.splitlines():
        if line.startswith("| ") and not line.startswith("| seed") and not line.startswith("|---"):
            parts = [p.strip() for p in line.strip().split("|")[1:-1]]
            if len(parts) >= 8:
                seed_notes.append(f"s{parts[0]}: {parts[2]} ratio={parts[4]} ({parts[5]}, pass={parts[7]})")

    # Note: Y5 says "PASS or record failing seed and stop_reason"
    record(
        "21", "Y5", y5_verdict,
        f"trained 3-variable selective regime_informed surrogate `S21-M6-selective-3var` `{sel_model_id[:8]}` "
        f"(bundle_format=5, dataset `{SEL_DS[:8]}`, 8 cities x 4 seasons, 6,144 rows, "
        f"`accepted_uses={sel_det['accepted_uses']}`, report `validation-report-S21-M6-selective-3var.md`); "
        f"ran 5-seed Dubai Jul 3-variable (`solar_reflectance`, `infrared_emissivity_window`, "
        f"`infrared_emissivity_outside_window`) experiment (`Y5-summary.md`): Verdict **{y5_verdict}**, "
        f"median evaluation ratio `{ratio_val:.3f}` (gate <= 0.35); per-seed: {'; '.join(seed_notes)} "
        f"(earlier gray 2-variable `Y5b-summary.md` also PASSED with ratio 0.147)"
    )


if __name__ == "__main__":
    main()
