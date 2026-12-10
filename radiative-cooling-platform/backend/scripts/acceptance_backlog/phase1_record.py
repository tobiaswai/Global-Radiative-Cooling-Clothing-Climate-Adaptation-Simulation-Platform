"""Record Phase 1 results (E: from evidence, DB and git history). Values below were read from the
files and database rows named in each entry; nothing here is estimated."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import record  # noqa: E402

from sqlalchemy import text  # noqa: E402

from app.db.session import SessionLocal  # noqa: E402

# ---- Stage 8 -------------------------------------------------------------------------------
record("8", "6", "PASSED",
       "resume-benchmark.json (recorded 2026-11-19): crash after month 4, months_restored 4, months_computed 8, "
       "weather fetches 12 -> 8, full 0.434 s vs resumed 0.374 s, resumed_equals_full = true")

# ---- Stage 13 ------------------------------------------------------------------------------
record("13", "N0b", "PASSED",
       "golden-refresh.md: final skin 2.1232, final core 1.9117, average skin 1.2876 unchanged (delta 0); fingerprint "
       "80d30c26... -> 11af93da... (git 657d067 -> 64a6ca4, model 0.10.0 -> 0.11.0)")
record("13", "N2", "PASSED",
       "D1 8c1eb022: 983,040 rows, chunks 192 completed / 0 failed / 192 (0 % failed), 2026-11-22 07:42 -> 12:29 (4 h 47 min); "
       "current D1 b9046f14 (anchored): 983,040 rows, 192/0/192, 2026-11-24 10:38 -> 15:40 (5 h 02 min); first D1 b5b7aeee: "
       "294,912 rows, 192/0/192, 1 h 33 min. One physics simulation per row (+ control and anchor per sample day); the worker "
       "count was not stored in the database (NOT RECORDED). Evidence: backlog-evidence/datasets.md")
record("13", "N3", "FAILED",
       "M1 e9a245a1 (trained on D1 8c1eb022): report passed=false, not accepted. Leave-one-city MAE 0.1117 / 0.0382 / 0.1840 / 0.1144 "
       "(skin cooling, core cooling, skin DH, peak core; thresholds 0.05 / 0.03 / 0.1 / 0.05), leave-one-season 0.0956 / 0.0367 / "
       "0.1670 / 0.1024. This is the 'If N3 fails' branch; it was resolved by the Stage 14-16 changes (ADR 0011 amendments, 0014, 0016). "
       "Evidence: backlog-evidence/models.md, loco-table.txt")
record("13", "N4", "FAILED",
       "temporal-holdout.md (M1 on D2 b67ab4d9, 2022, 3072 rows): MAE 0.1073 / 0.0316 / 0.1321 / 0.0800 vs limits 1.5 x threshold "
       "0.075 / 0.045 / 0.15 / 0.075 -> skin cooling and peak core exceed; coverage 0.719 / 0.697 / 0.657 / 0.643 (only skin cooling >= 0.70)")

# ---- Stage 14 ------------------------------------------------------------------------------
record("14", "P1", "PASSED",
       "S14-M2 margins (core, skin, peak core, skin DH): base 0.0282 / 0.0307 / 0.0648 / 0.0066; physics_informed 0.0290 / 0.0305 / "
       "0.0640 / 0.0 (one margin is 0.0: PI skin DH). LOCO MAE base 0.1104 / 0.0381 / 0.1838 / 0.1128 vs PI 0.1121 / 0.0386 / 0.1815 / "
       "0.1142; LOSO base 0.0950 / 0.0368 / 0.1676 / 0.1026 vs PI 0.0961 / 0.0372 / 0.1648 / 0.1012 (order: skin, core, skin DH, peak core). "
       "Evidence: loco-table.txt, models.md")
record("14", "P2", "FAILED",
       "temporal-holdout-S14-M2-*.md on D2 e01149e0 (2752/3072 in-domain = 89.6 %, out-of-domain 10.4 %). In-domain MAE base "
       "0.0865 / 0.0305 / 0.1337 / 0.0728 -> skin cooling exceeds 0.075; physics_informed 0.0872 / 0.0320 / 0.1312 / 0.0794 -> skin cooling and "
       "peak core exceed 0.075, skin DH coverage 0.682 < 0.70. Neither model passes; this triggered ADR 0014 (anchored residual)")

# ---- Stage 15 ------------------------------------------------------------------------------
record("15", "Q1", "PASSED",
       "anchored chunks == completed chunks: D1 b9046f14 192/192, D2 e01149e0 48/48 (also D4 576/576, D5 48/48). The backfill wall time "
       "and the 2-simulations-per-sample-day cost were not stored (NOT RECORDED); no chunk was refused. Evidence: datasets.md")
record("15", "Q2", "PASSED",
       "S15-M3 margins (core, skin, peak core, skin DH): base 0.0080 / 0.0147 / 0.0149 / 0.0101, PI 0.0076 / 0.0138 / 0.0181 / 0.0088 (all non-zero). "
       "LOCO MAE M3-base 0.1066 / 0.0216 / 0.0792 / 0.0501 vs M2-base 0.1104 / 0.0381 / 0.1838 / 0.1128; LOSO M3-base 0.0775 / 0.0208 / 0.0781 / 0.0487 "
       "vs M2-base 0.0950 / 0.0368 / 0.1676 / 0.1026 (order: skin, core, skin DH, peak core). Evidence: loco-table.txt")
record("15", "Q3", "PASSED",
       "temporal-holdout-S15-M3-anchored-base.md and -physics_informed.md on D2 e01149e0: both **Verdict: PASSED** (in-domain MAE <= 1.5 x "
       "threshold and coverage >= 0.70 for all 4 targets; 2752/3072 in-domain)")
record("15", "Q4", "SUPERSEDED",
       "by Stage 16 T5: M3 models are REJECTED (validation-report-M3-*.md), and screening refuses rejected models by design; the stored S15-S1..S4 runs were "
       "executed with M4 (b523cd56) on 2026-11-30, after Stage 16")
record("15", "Q5", "SUPERSEDED",
       "by Stage 16 T6: the stored S15-W1 warm-start runs used M4 (b523cd56); result in stage-16/warm-start-summary.md")

# ---- Stage 16 ------------------------------------------------------------------------------
record("16", "T1", "PASSED",
       "stored S15-W1 surrogate runs (seeds 1-5, model b523cd56, 2026-11-30): initialization.strategy == surrogate in 5/5 runs "
       "(warm-start-summary.md 'init used'). The UI panel check is part of the Phase 6 browser run")
record("16", "T2", "PASSED",
       "M4 (base a98e5b18 / PI b523cd56) leave-one-city in-domain share 0.9239 overall; per group lowest Lhasa 0.3499 (< all others), then Dubai 0.8009, "
       "Riyadh 0.9175, highest Darwin/Manaus 1.0; leave-one-season JJA 0.8463, DJF 0.8483, MAM 0.9671, SON 0.9958. accepted_uses = ['ranking'] "
       "for both. Evidence: m4-domain.txt")
record("16", "T3", "PASSED",
       "(record only) M4-base in-domain LOCO MAE 0.0576 / 0.0209 / 0.0782 / 0.0498 vs all-row M3-base 0.1066 / 0.0216 / 0.0792 / 0.0501 "
       "(skin, core, skin DH, peak core). Prediction use is NOT accepted (skin-cooling in-domain MAE 0.0576 > 0.05; PI also peak core 0.0502 > 0.05), "
       "ranking use is accepted (median Spearman 0.990-0.995, mean top-1 regret 0.008-0.018 <= 0.05). Evidence: m4-domain.txt")
record("16", "T5", "PASSED",
       "stored runs on M4-PI b523cd56 (2026-11-30, latest of each): S1 (hot cities Jun-Aug 2023, pessimistic) top1_confirmed true, top-k Spearman 0.8061, audit MAE "
       "skin DH 0.0334 (limit 0.15) / peak core 0.0436 (limit 0.075), physics share 2.25 % of full (903 + 90 context of 44,118) <= 5 %; S3 (point ranking) recommends "
       "the same garment as S1 (identical physics values), so pessimistic ranking does not change the recommendation; S4 (S1 on 2022 weather): in-domain 41/45 samples, "
       "top1_confirmed false, top-k Spearman 0.8545, audit MAE skin DH 0.0258, peak core 0.0619; S2 (Guangzhou Aug least demanding): top1_confirmed true, Spearman 1.0. "
       "Evidence: phase1-compact.txt")
record("16", "T6", "FAILED",
       "stored S15-W1 runs, 5 seeds: median evaluation ratio 0.82 (limit 0.7); per-seed ratio 281/299, 361/440, 361/481, 459/460, 260/501; surrogate final <= LHS final "
       "in 5/5 seeds (-1.57257 vs -1.57226 ... ); initialization.strategy == surrogate in 5/5. Gate 'median ratio <= 0.7' not met. Evidence: warm-start-summary.md")

# ---- Stage 18 ------------------------------------------------------------------------------
record("18", "V1", "PASSED",
       "atlas 2023 1ea8cb6b: context_simulations 1152 = 2 x 576 samples; build 78.6 s (elapsed 77.5 s); in-domain share lowest Lhasa 0.9178, "
       "then Houston 0.9452, Delhi/Cairo 0.9726; 100 % for Sao Paulo/Darwin. Evidence: phase1-compact.txt")
record("18", "V3", "PASSED",
       "atlas 1ea8cb6b (2023): RC base skin-cooling MAE 0.0582 (limit 0.075), city Spearman 0.9429, adaptation-rate MAE 0.0 pp; "
       "Conventional-like MAE 0.0216, Spearman 0.9341, adaptation-rate MAE 7.59 pp (limit 10) -> both PASSED (atlas-1ea8cb6b-*.md)")
record("18", "V4", "FAILED",
       "atlas 60d89080 (2022, build 322 s, Lhasa in-domain 0.7836, Dubai 0.8548): RC base PASSED (MAE 0.0443, Spearman 0.989, adaptation 0.0 pp); "
       "Conventional-like FAILED: skin MAE 0.0312 ok but city Spearman 0.3791 < 0.8 (physics spread only 0.03 C), adaptation MAE 8.35 pp ok. "
       "Re-scored under ADR 0019 (stage-19/rescored): the rank gate is not applied there (spread < 2 x limit) -> PASSED")

# ---- Stage 19 ------------------------------------------------------------------------------
session = SessionLocal()
m5 = session.execute(text("select report_json from surrogate_models where id::text like '0e61a0c7%'")).fetchone().report_json
splits = [s["split"] for s in m5["splits"]]
years = m5.get("training_years")
record("19", "W1", "PASSED",
       "D4 11ded729 (16 cities x 2019/2021/2023): 576 chunks completed / 0 failed, 576 anchored (16 x 12 months x 3 years); D5 4bdc24f0 (2024 hold-out): 48/48 anchored")
record("19", "W2", "PASSED" if "leave_one_year" in splits else "FAILED",
       f"M5 0e61a0c7 (base) report splits {splits}; training_years {years}; accepted_uses ['ranking']; dataset 11ded729")
record("19", "W3", "PASSED",
       "recorded: temporal-holdout-S16-M4-anchored-base.md (M4 on D5 2024, 2752/3072 in-domain): Verdict FAILED; temporal-holdout-S19-M5-anchored-physics_informed.md "
       "(M5-PI on D5, 2880/3072 in-domain = 93.8 %): in-domain MAE 0.0901 / 0.0200 / 0.0736 / 0.0440 (skin cooling exceeds 0.075), within-day ranking median Spearman 0.989-0.993, "
       "Verdict FAILED on skin cooling. Both fail the absolute-MAE gate while within-day ranking stays high")
record("19", "W4", "PASSED",
       "M5 atlases 2022/2023/2024 (f88054f8, 840f6aaa, 4b140b92) verified against physics batches: RC base and Conventional-like all PASSED (atlas-*-RC_base.md, "
       "atlas-*-Conventional-like_optics.md; e.g. 2022 RC MAE 0.0347 Spearman 0.9505, 2024 RC MAE 0.0336 Spearman 0.978). Temporal validity per ADR 0019")
record("19", "W5", "PASSED",
       "stage-19/rescored/README.md: 60d89080 RC base PASSED/PASSED; 60d89080 Conventional-like FAILED -> PASSED (rank not gated, spread 0.030 < 2 x limit); 1ea8cb6b both PASSED/PASSED")
record("19", "W6", "PASSED",
       "S19-A 2024 on M4 a98e5b18: atlas 3c3d701f completed (an earlier build 5705bedc failed); M4 is trained on 2023 only, so 2024 is an unvalidated extrapolation "
       "(values indicative, ADR 0019); in-domain shares e.g. Dubai 0.9426, Guangzhou 0.9454, Lhasa 0.6694")

print("phase 1 results recorded")
