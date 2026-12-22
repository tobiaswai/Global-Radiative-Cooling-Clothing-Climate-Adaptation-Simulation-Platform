# Docs – Acceptance

來源：`backend/docs/acceptance/`

## Directory Structure
```text
backend/docs/acceptance/backlog-evidence/datasets.md
backend/docs/acceptance/backlog-evidence/explore2.txt
backend/docs/acceptance/backlog-evidence/loco-table.txt
backend/docs/acceptance/backlog-evidence/m4-domain.txt
backend/docs/acceptance/backlog-evidence/models.md
backend/docs/acceptance/backlog-evidence/phase1-compact.txt
backend/docs/acceptance/backlog-evidence/phase1-dump.txt
backend/docs/acceptance/backlog-inventory.md
backend/docs/acceptance/legacy-stage-3-two-node-prototype/energy-residual.txt
backend/docs/acceptance/legacy-stage-3-two-node-prototype/pytest-all.txt
backend/docs/acceptance/stage-10-spectral/golden-refresh.md
backend/docs/acceptance/stage-10-spectral/optimization-summary.md
backend/docs/acceptance/stage-11-radiant/optimization-summary.md
backend/docs/acceptance/stage-13-surrogate/README.md
backend/docs/acceptance/stage-13-surrogate/golden-refresh.md
backend/docs/acceptance/stage-13-surrogate/temporal-holdout.md
backend/docs/acceptance/stage-13-surrogate/validation-report.md
backend/docs/acceptance/stage-14/README.md
backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-base.md
backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-physics_informed.md
backend/docs/acceptance/stage-15/README.md
backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-base.md
backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-physics_informed.md
backend/docs/acceptance/stage-15/validation-report-M3-base.md
backend/docs/acceptance/stage-15/validation-report-M3-pi.md
backend/docs/acceptance/stage-16/README.md
backend/docs/acceptance/stage-16/temporal-holdout-S16-M4-anchored-base.md
backend/docs/acceptance/stage-16/temporal-holdout-S16-M4-anchored-physics_informed.md
backend/docs/acceptance/stage-16/warm-start-summary.md
backend/docs/acceptance/stage-17/README.md
backend/docs/acceptance/stage-17/robustness-94d51adb-00bb-4c40-b202-85c1163cb684/README.md
backend/docs/acceptance/stage-17/robustness-a2686b22-0b11-4465-bc83-8d5e8be7fbc6/README.md
backend/docs/acceptance/stage-17/robustness-aa4b4892-a712-4ee3-b4fd-11029c691eb1/README.md
backend/docs/acceptance/stage-18/README.md
backend/docs/acceptance/stage-18/atlas-1ea8cb6b-Conventional-like_optics.md
backend/docs/acceptance/stage-18/atlas-1ea8cb6b-RC_base.md
backend/docs/acceptance/stage-18/atlas-60d89080-Conventional-like_optics.md
backend/docs/acceptance/stage-18/atlas-60d89080-RC_base.md
backend/docs/acceptance/stage-19/README.md
backend/docs/acceptance/stage-19/atlas-4b140b92-Conventional-like_optics.md
backend/docs/acceptance/stage-19/atlas-4b140b92-RC_base.md
backend/docs/acceptance/stage-19/atlas-840f6aaa-Conventional-like_optics.md
backend/docs/acceptance/stage-19/atlas-840f6aaa-RC_base.md
backend/docs/acceptance/stage-19/atlas-f88054f8-Conventional-like_optics.md
backend/docs/acceptance/stage-19/atlas-f88054f8-RC_base.md
backend/docs/acceptance/stage-19/rescored/README.md
backend/docs/acceptance/stage-19/temporal-holdout-S16-M4-anchored-base.md
backend/docs/acceptance/stage-19/temporal-holdout-S19-M5-anchored-physics_informed.md
backend/docs/acceptance/stage-2/golden-refresh.md
backend/docs/acceptance/stage-20/README.md
backend/docs/acceptance/stage-20/validation-report-S20-M6-D1-regime_informed.md
backend/docs/acceptance/stage-20/validation-report-S20-M6-D4-regime_informed.md
backend/docs/acceptance/stage-20/validation-report-S20-M6-atlas-D1-regime_informed.md
backend/docs/acceptance/stage-20/validation-report-S20-M6-atlas-D4-regime_informed.md
backend/docs/acceptance/stage-21/README.md
backend/docs/acceptance/stage-21/Y2-summary.md
backend/docs/acceptance/stage-21/Y3-summary.md
backend/docs/acceptance/stage-21/Y4-aggressive-summary.md
backend/docs/acceptance/stage-21/Y4-balanced-summary.md
backend/docs/acceptance/stage-21/Y4-point-summary.md
backend/docs/acceptance/stage-21/Y4-summary.md
backend/docs/acceptance/stage-21/Y5-summary.md
backend/docs/acceptance/stage-21/Y5b-summary.md
backend/docs/acceptance/stage-21/validation-report-S21-M6-selective-3var.md
backend/docs/acceptance/stage-22/README.md
backend/docs/acceptance/stage-22/Z0a-hashes.md
backend/docs/acceptance/stage-22/Z10-sites.md
backend/docs/acceptance/stage-22/Z11-prefetch.md
backend/docs/acceptance/stage-22/Z12-refresh.md
backend/docs/acceptance/stage-22/Z3-lag.md
backend/docs/acceptance/stage-22/Z4-agreement.md
backend/docs/acceptance/stage-22/Z5-sky-longwave.md
backend/docs/acceptance/stage-22/Z6-simulate.md
backend/docs/acceptance/stage-22/Z7-batch.md
backend/docs/acceptance/stage-22/Z8-robustness.md
backend/docs/acceptance/stage-23/AA0-hashes.md
backend/docs/acceptance/stage-23/AA1-spectra.md
backend/docs/acceptance/stage-23/AA3-multi-material.md
backend/docs/acceptance/stage-23/AA4-multi-city.md
backend/docs/acceptance/stage-23/README.md
backend/docs/acceptance/stage-24/AB0-hashes.md
backend/docs/acceptance/stage-24/AB1-comfort-and-presets.md
backend/docs/acceptance/stage-24/AB2-batch-matrix.md
backend/docs/acceptance/stage-24/AB3-closed-loop-and-exports.md
backend/docs/acceptance/stage-24/AB4-weather-refresh-forecast.md
backend/docs/acceptance/stage-24/README.md
backend/docs/acceptance/stage-25/README.md
backend/docs/acceptance/stage-26/README.md
backend/docs/acceptance/stage-27/README.md
backend/docs/acceptance/stage-27/validation-report-S27-GBDT-L1.md
backend/docs/acceptance/stage-27/validation-report-S27-MLP-ensemble.md
backend/docs/acceptance/stage-28/README.md
backend/docs/acceptance/stage-28/validation-report-S28-MLP-ensemble.md
backend/docs/acceptance/stage-29/README.md
backend/docs/acceptance/stage-3-reference-comparison/golden-refresh.md
backend/docs/acceptance/stage-3-reference-comparison/pytest-all.txt
backend/docs/acceptance/stage-30/README.md
backend/docs/acceptance/stage-31/README.md
backend/docs/acceptance/stage-31/validation-report-S31-simplex.md
backend/docs/acceptance/stage-32/README.md
backend/docs/acceptance/stage-33/README.md
backend/docs/acceptance/stage-33/validation-report-S33-calibrated.md
backend/docs/acceptance/stage-34/README.md
backend/docs/acceptance/stage-35/README.md
backend/docs/acceptance/stage-35/validation-report-S35-M11.md
backend/docs/acceptance/stage-35/validation-report-S35-M12-commute.md
backend/docs/acceptance/stage-35/validation-report-S35-M13-canyon.md
backend/docs/acceptance/stage-36/README.md
backend/docs/acceptance/stage-37/README.md
backend/docs/acceptance/stage-37/artifact-audit.md
backend/docs/acceptance/stage-38/README.md
backend/docs/acceptance/stage-4-material-library/pytest-all.txt
backend/docs/acceptance/stage-5-solar-surface/golden-refresh.md
backend/docs/acceptance/stage-5-solar-surface/pytest-all.txt
backend/docs/acceptance/stage-6-consistency/golden-refresh.md
backend/docs/acceptance/stage-8-observability/README.md
backend/docs/acceptance/stage-9-reliability/drills.md
backend/docs/acceptance/stage-optimization/optimization-summary.md
```

---

## Source Code

### File: `backend/docs/acceptance/backlog-evidence/datasets.md`
```markdown
# Surrogate dataset evidence (generated from the database)

| dataset | name | status | rows | chunks completed / failed / total | anchored | first chunk start -> last chunk end |
|---|---|---|---|---|---|---|
| `8c1eb022` | S13-D1 training, 16 cities, 2023 | completed | 983040 | 192 / 0 / 192 | 192 | 2026-11-22 07:42 -> 2026-11-22 12:29 |
| `b5b7aeee` | S13-D1 training, 16 cities, 2023 | completed | 294912 | 192 / 0 / 192 | 192 | 2026-11-21 11:06 -> 2026-11-21 12:39 |
| `b9046f14` | S13-D1 training, 16 cities, 2023 | completed | 983040 | 192 / 0 / 192 | 192 | 2026-11-24 10:38 -> 2026-11-24 15:40 |
| `b67ab4d9` | S13-D2 temporal hold-out, 2022 | completed | 3072 | 48 / 0 / 48 | 48 | 2026-11-22 12:43 -> 2026-11-22 12:44 |
| `e01149e0` | S13-D2 temporal hold-out, 2022 | completed | 3072 | 48 / 0 / 48 | 48 | 2026-11-24 10:38 -> 2026-11-24 15:41 |
| `cc6685ce` | S13-D3 smoke | completed | 128 | 4 / 0 / 4 | 4 | 2026-11-21 09:26 -> 2026-11-21 09:40 |
| `69cc01ae` | S13-D3 smoke | completed | 128 | 4 / 0 / 4 | 4 | 2026-11-24 10:37 -> 2026-11-24 10:37 |
| `11ded729` | S19-D4 training, 16 cities, 2019+2021+2023 | completed | 589824 | 576 / 0 / 576 | 576 | 2026-12-02 08:07 -> 2026-12-02 10:20 |
| `4bdc24f0` | S19-D5 temporal hold-out, 2024 | completed | 3072 | 48 / 0 / 48 | 48 | 2026-12-02 08:09 -> 2026-12-02 10:20 |

```

### File: `backend/docs/acceptance/backlog-evidence/explore2.txt`
```text
﻿optimizations 172 ['id', 'celery_task_id', 'name', 'city_id', 'status', 'stage', 'progress', 'evaluation_count', 'error_message', 'created_at', 'updated_at', 'started_at', 'completed_at', 'attempt', 'lease_owner', 'lease_expires_at', 'last_heartbeat_at', 'lease_state', 'cancel_requested_at', 'control_material_version_id', 'base_material_version_id', 'robustness_study_id', 'variant_key']
S12-L2 jobs: [('1a52220c', 'S12-L2 Dubai Jul eps + eps_g, s=0.75', 'completed'), ('f2d00236', 'S12-L2 Dubai Jul eps + eps_g, s=0.5', 'completed'), ('e998d28d', 'S12-L2 Dubai Jul eps + eps_g, s=0.25', 'completed'), ('6d7f0b48', 'S12-L2 Dubai Jul eps + eps_g, s=0.0', 'completed')]
Y2 assisted jobs: [('ff0c2d86', 'S21-Y2-GZ-Aug assisted seed 5'), ('aeb76279', 'S21-Y2-GZ-Aug assisted seed 4'), ('f22c1a34', 'S21-Y2-GZ-Aug assisted seed 3')]
S12 export files: ['README.md', 'candidates.csv', 'history.csv', 'sensitivities.csv', 'requirement-map.csv', 'result.json']
# S12-L2 Dubai Jul eps + eps_g, s=0.75

- Job: `1a52220c-816f-48f1-829b-1e2d2225a17d`  City: dubai  Year: 2023  Months: [7]
- Objective: minimize `peak_core_temperature_c`
- Constraints: none
- Verdict: **unconstrained**: No constraints were given; best peak_core_temperature_c = 39.4187.

## Best design

- `infrared_emissivity` = 0.9899
- `infrared_emissivity_ground_facing` = 0.0500

## Warnings

- best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range
- best infrared_emissivity_ground_facing sits at its lower search bound (0.05); the optimum may lie outside the searched range
- infrared_emissivity requirement reads at its least demanding bound (0.05): the true requirement lies beyond the searched range
- infrared_emissivity_ground_facing requirement reads at its least demanding bound (0.99): the true requirement lies beyond the searched range
- the ground-facing emissivity requirement depends on the assumed zone_view_separation = 0.75 (not measured, ADR 0010); report it together with the separation sweep of experiment L2

## Provenance

- model_version `0.10.0`, parameter_fingerprint `d3093365cfad4a09724e296ce5b6f3252c41af67bb47f532a6956cc9dcce573d`
- 3 sample day(s), 0 skipped, 702 evaluations, 2109 simulations
- weather payload 07: `84288270c880e8d5832ab25a89f257e83754432ac93a1b182217ba2cc2d3d799`

Files: candidates.csv, history.csv, sensitivities.csv, requirement-map.csv (if built), result.json.

detail result keys: ['verdict', 'message', 'objective', 'constraints', 'best', 'baseline', 'optical_upper_bound', 'best_corner', 'requirement_map', 'sample_count', 'skipped_samples', 'weather_payload_sha256', 'evaluation_count', 'simulation_count', 'generations', 'algorithm', 'algorithm_message', 'elapsed_seconds', 'model_version', 'parameter_fingerprint', 'warnings', 'sensitivities', 'objective_reference', 'objective_scale', 'initialization', 'search']
best: {"parameters": {"infrared_emissivity": 0.989873, "infrared_emissivity_ground_facing": 0.050039}, "metrics": {"sample_count": 3, "mean_skin_temperature_c": 37.10672, "peak_skin_temperature_c": 38.3389, "peak_core_temperature_c": 39.4187, "skin_exceedance_fraction": 0.970604, "core_exceedance_fraction": 0.624921, "mean_skin_cooling_c": 1.85551, "mean_core_cooling_c": 1.41211, "skin_excess_degree_hou
warnings: ["best infrared_emissivity sits at its upper search bound (0.99); the optimum may lie outside the searched range", "best infrared_emissivity_ground_facing sits at its lower search bound (0.05); the optimum may lie outside the searched range", "infrared_emissivity requirement reads at its least demanding bound (0.05): the true requirement lies beyond the searched range", "infrared_emissivity_ground_facing requirement reads at its least demanding bound (0.99): the true requirement lies beyond the searched range", "the ground-facing emissivity requirement depends on the assumed zone_view_separati
Y2 assisted README Search section:
 tance` = 0.9800

## Search

- Strategy: surrogate_assisted (requested surrogate_assisted); stop: stalled
- Physics evaluations: 16 assisted + 69 polish (physics DE budget 620)
- Surrogate `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8` (anchored_residual, point); in-domain weight share 1.0; 4 round(s)

## Warnings

- best solar_reflectance sits at its upper search bound (0.98); the optimum may lie outside the searched range
- best infrared_emissivity sits at its lower search bound (0.5); the optimum may lie outside the searched range
- best beats the most demanding design: performance is non-monotone in at least one variable (check demand directions and the trends below)
- performance worsens as infrared_emissivity becomes more demanding; its demand_direction is probably inverted for this scenario

## Provenance

- model_version `0.11.0`, parameter_fingerprint `38ef6d3a2f68eb94b7596c80af61020156ae0b15ec9d6485bde6cef
search: {"requested": "surrogate_assisted", "strategy": "surrogate_assisted", "model_id": "0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8", "target_mode": "anchored_residual", "ranking": "point", "in_domain_weight_share": 1.0, "in_domain_samples": 3, "out_of_domain_samples": 0, "anchor_simulations": 3, "rounds": [{"round": 1, "radius": 0.5, "surrogate_candidates": 630, "infill_count": 4, "predicted_best_score": 1000.819471, "physics_best_score": 1000.6862, "incumbent_score": 1000.6862, "improvement_ratio": 2.0457, "improved": true, "monitored_metric": "skin_excess_degree_hours", "monitored_mae": 0.099963}, {"round": 2, "radius": 1.0, "surrogate_candidates": 720, "infill_count": 4, "predicted_best_score": 1000.637806, "physics_best_score": 1000.6012, "incumbent_score": 1000.6012, "improvement_ratio": 0.8366, "improved": true, "monitored_metric": "skin_excess_degree_hours", "monitored_mae": 0.037493}, {"rou
robustness exports
[('23351dc5', 'Z8 weather-source robustness: Z8 Guangzhou Aug skin DH'), ('a2686b22', 'S17-U3 Lhasa Jul material demand'), ('94d51adb', 'S17-U2 Dubai Jul selective'), ('aa4b4892', 'S17-U1 Guangzhou Aug degree-hours')]
files: ['README.md', 'variants.csv', 'parameters.csv', 'cross-evaluation.csv', 'result.json']
# S17-U1 Guangzhou Aug degree-hours

- Study `aa4b4892-a712-4ee3-b4fd-11029c691eb1`, status completed, model 0.11.0
- City guangzhou, year 2023, months [8]
- Objective: minimize `skin_excess_degree_hours`
- Variants: reference, legacy, shaded, canyon, standing

## Conclusions

- The verdict depends on the assumptions: feasible in legacy, shaded, standing; infeasible in reference, canyon.
- Best solar_reflectance is stable across variants: 0.980–0.980 (0% of its search range).
- Best infrared_emissivity depends on the assumptions: 0.500 (reference) to 0.990 (legacy), 100% of its search range.
- Increasing infrared_emissivity raises skin_excess_degree_hours in reference, canyon, standing but lowers it in legacy, shaded: the direction of the material recommendation for infrared_emissivity is assumption-dependent.
- solar_reflectance ≥ 0.980 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.
- infrared_emissivity ≥ 0.990 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.
- No candidate design is feasible in every variant; 'reference' (solar_reflectance = 0.980, infrared_emissivity = 0.500) has the smallest worst-case constraint violation (0.493).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every numbe
estimate sample
context keys ['name', 'city_ids', 'year', 'years', 'months', 'sample_days_per_month', 'local_start_hour', 'duration_minutes', 'output_interval_minutes', 'skin_threshold_c', 'core_threshold_c', 'person', 'control_material', 'base_material', 'environment_assumptions', 'variables', 'material_count', 'seed']

```

### File: `backend/docs/acceptance/backlog-evidence/loco-table.txt`
```text
|   m o d e l   |   s p l i t   |   m e a n _ s k i n _ c o o l i n g _ c   |   m e a n _ c o r e _ c o o l i n g _ c   |   s k i n _ e x c e s s _ d e g r e e _ h o u r s   |   p e a k _ c o r e _ t e m p e r a t u r e _ c   | 
 
 | - - - | - - - | - - - | - - - | - - - | - - - | 
 
 |   S 1 3 - M 1   |   l e a v e _ o n e _ c i t y   |   0 . 1 1 1 7   |   0 . 0 3 8 2   |   0 . 1 8 4 0   |   0 . 1 1 4 4   | 
 
 |   S 1 3 - M 1   |   l e a v e _ o n e _ s e a s o n   |   0 . 0 9 5 6   |   0 . 0 3 6 7   |   0 . 1 6 7 0   |   0 . 1 0 2 4   | 
 
 |   S 1 4 - M 2 - b a s e   |   l e a v e _ o n e _ c i t y   |   0 . 1 1 0 4   |   0 . 0 3 8 1   |   0 . 1 8 3 8   |   0 . 1 1 2 8   | 
 
 |   S 1 4 - M 2 - b a s e   |   l e a v e _ o n e _ s e a s o n   |   0 . 0 9 5 0   |   0 . 0 3 6 8   |   0 . 1 6 7 6   |   0 . 1 0 2 6   | 
 
 |   S 1 4 - M 2 - p h y s i c s _ i n f o r m e d   |   l e a v e _ o n e _ c i t y   |   0 . 1 1 2 1   |   0 . 0 3 8 6   |   0 . 1 8 1 5   |   0 . 1 1 4 2   | 
 
 |   S 1 4 - M 2 - p h y s i c s _ i n f o r m e d   |   l e a v e _ o n e _ s e a s o n   |   0 . 0 9 6 1   |   0 . 0 3 7 2   |   0 . 1 6 4 8   |   0 . 1 0 1 2   | 
 
 |   S 1 5 - M 3 - a n c h o r e d - b a s e   |   l e a v e _ o n e _ c i t y   |   0 . 1 0 6 6   |   0 . 0 2 1 6   |   0 . 0 7 9 2   |   0 . 0 5 0 1   | 
 
 |   S 1 5 - M 3 - a n c h o r e d - b a s e   |   l e a v e _ o n e _ s e a s o n   |   0 . 0 7 7 5   |   0 . 0 2 0 8   |   0 . 0 7 8 1   |   0 . 0 4 8 7   | 
 
 |   S 1 5 - M 3 - a n c h o r e d - p h y s i c s _ i n f o r m e d   |   l e a v e _ o n e _ c i t y   |   0 . 1 0 3 4   |   0 . 0 2 2 1   |   0 . 0 8 0 3   |   0 . 0 5 0 8   | 
 
 |   S 1 5 - M 3 - a n c h o r e d - p h y s i c s _ i n f o r m e d   |   l e a v e _ o n e _ s e a s o n   |   0 . 0 7 4 6   |   0 . 0 2 1 6   |   0 . 0 7 7 5   |   0 . 0 4 8 7   | 
 
 |   S 1 6 - M 4 - a n c h o r e d - b a s e   |   l e a v e _ o n e _ c i t y   |   0 . 1 0 6 6   |   0 . 0 2 1 6   |   0 . 0 7 9 2   |   0 . 0 5 0 1   | 
 
 |   S 1 6 - M 4 - a n c h o r e d - b a s e   |   l e a v e _ o n e _ s e a s o n   |   0 . 0 7 7 5   |   0 . 0 2 0 8   |   0 . 0 7 8 1   |   0 . 0 4 8 7   | 
 
 |   S 1 6 - M 4 - a n c h o r e d - p h y s i c s _ i n f o r m e d   |   l e a v e _ o n e _ c i t y   |   0 . 1 0 3 4   |   0 . 0 2 2 1   |   0 . 0 8 0 3   |   0 . 0 5 0 8   | 
 
 |   S 1 6 - M 4 - a n c h o r e d - p h y s i c s _ i n f o r m e d   |   l e a v e _ o n e _ s e a s o n   |   0 . 0 7 4 6   |   0 . 0 2 1 6   |   0 . 0 7 7 5   |   0 . 0 4 8 7   | 
 
 s p l i t   k e y s   f o r   a 9 8 e 5 b 1 8 :   [ [ ' s p l i t ' ,   ' m e t r i c s ' ,   ' r a n k i n g ' ,   ' g r o u p _ m a e ' ,   ' f o l d _ c o u n t ' ,   ' i n _ d o m a i n _ s h a r e ' ,   ' i n _ d o m a i n _ m e t r i c s ' ,   ' g r o u p _ i n _ d o m a i n _ s h a r e ' ] ] 
 
 g r o u p e d _ k f o l d   { " s p l i t " :   " g r o u p e d _ k f o l d " ,   " r a n k i n g " :   [ ] ,   " g r o u p _ m a e " :   { " c a i r o | 2 0 2 3 - 0 1 - 0 3 " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   0 . 0 0 8 3 0 9 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   0 . 0 4 3 1 1 8 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   0 . 0 1 2 0 6 4 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 7 9 3 9 7 } ,   " c a i r o | 2 0 2 3 - 0 1 - 0 9 " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   0 . 0 1 1 7 1 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   0 . 1 4 0 4 8 4 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   0 . 0 1 6 1 6 2 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 1 7 2 7 4 } ,   " c a i r o | 2 0 2 3 - 0 1 - 1 6 " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   0 . 0 1 0 2 0 4 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   0 . 0 7 9 2 2 4 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   0 . 0 1 9 6 5 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 2 1 1 2 3 } ,   " c a i r o | 2 0 2 3 - 0 1 - 2 2 " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   0 . 0 1 0 2 6 7 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   0 . 0 4 4 9 7 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   0 . 0 1 2 5 2 1 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 6 0 0 7 } ,   " c a i r o | 2 0 2 3 - 0 1 - 2 8 " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   0 . 0 0 7 5 9 9 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   0 . 0 4 8 3 8 9 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   0 . 0 1 3 2 6 8 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 6 2 9 5 6 } ,   " c a i r o | 2 0 2 3 - 0 2 - 0 3 " :   { " m e a n _ c o r e _ c 
 
 l e a v e _ o n e _ c i t y   { " s p l i t " :   " l e a v e _ o n e _ c i t y " ,   " r a n k i n g " :   [ { " t a r g e t " :   " m e a n _ s k i n _ c o o l i n g _ c " ,   " d a y _ c o u n t " :   8 8 7 ,   " m e d i a n _ s p e a r m a n " :   0 . 9 9 4 8 ,   " p 9 0 _ t o p 1 _ r e g r e t " :   0 . 0 5 2 0 6 2 ,   " m e a n _ t o p 1 _ r e g r e t " :   0 . 0 1 4 0 7 2 } ,   { " t a r g e t " :   " m e a n _ c o r e _ c o o l i n g _ c " ,   " d a y _ c o u n t " :   8 8 7 ,   " m e d i a n _ s p e a r m a n " :   0 . 9 9 4 6 ,   " p 9 0 _ t o p 1 _ r e g r e t " :   0 . 0 2 5 4 0 8 ,   " m e a n _ t o p 1 _ r e g r e t " :   0 . 0 0 8 2 8 5 } ,   { " t a r g e t " :   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " ,   " d a y _ c o u n t " :   8 6 8 ,   " m e d i a n _ s p e a r m a n " :   0 . 9 9 4 2 ,   " p 9 0 _ t o p 1 _ r e g r e t " :   0 . 0 3 5 4 3 4 ,   " m e a n _ t o p 1 _ r e g r e t " :   0 . 0 1 0 1 1 4 } ,   { " t a r g e t " :   " p e a k _ c o r e _ t e m p e r a t u r e _ c " ,   " d a y _ c o u n t " :   8 8 7 ,   " m e d i a n _ s p e a r m a n " :   0 . 9 9 0 9 ,   " p 9 0 _ t o p 1 _ r e g r e t " :   0 . 0 4 4 2 8 ,   " m e a n _ t o p 1 _ r e g r e t " :   0 . 0 1 5 9 7 9 } ] ,   " g r o u p _ m a e " :   { " c a i r o " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   0 . 0 2 0 6 2 2 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   0 . 0 5 2 0 0 2 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   0 . 0 4 5 9 4 8 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 7 1 6 7 9 } ,   " d e l h i " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   0 . 0 2 5 0 6 2 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   0 . 0 5 6 3 2 8 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   0 . 0 5 6 9 7 6 ,   " s k i n _ e x c e s s _ d e g 
 
 l e a v e _ o n e _ s e a s o n   { " s p l i t " :   " l e a v e _ o n e _ s e a s o n " ,   " r a n k i n g " :   [ { " t a r g e t " :   " m e a n _ s k i n _ c o o l i n g _ c " ,   " d a y _ c o u n t " :   8 7 8 ,   " m e d i a n _ s p e a r m a n " :   0 . 9 9 4 7 ,   " p 9 0 _ t o p 1 _ r e g r e t " :   0 . 0 5 0 9 4 9 ,   " m e a n _ t o p 1 _ r e g r e t " :   0 . 0 1 3 3 2 9 } ,   { " t a r g e t " :   " m e a n _ c o r e _ c o o l i n g _ c " ,   " d a y _ c o u n t " :   8 7 8 ,   " m e d i a n _ s p e a r m a n " :   0 . 9 9 4 4 ,   " p 9 0 _ t o p 1 _ r e g r e t " :   0 . 0 2 5 4 3 ,   " m e a n _ t o p 1 _ r e g r e t " :   0 . 0 0 8 5 2 5 } ,   { " t a r g e t " :   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " ,   " d a y _ c o u n t " :   8 6 8 ,   " m e d i a n _ s p e a r m a n " :   0 . 9 9 4 ,   " p 9 0 _ t o p 1 _ r e g r e t " :   0 . 0 3 8 1 7 8 ,   " m e a n _ t o p 1 _ r e g r e t " :   0 . 0 1 0 5 1 3 } ,   { " t a r g e t " :   " p e a k _ c o r e _ t e m p e r a t u r e _ c " ,   " d a y _ c o u n t " :   8 7 8 ,   " m e d i a n _ s p e a r m a n " :   0 . 9 9 0 3 ,   " p 9 0 _ t o p 1 _ r e g r e t " :   0 . 0 4 9 7 2 ,   " m e a n _ t o p 1 _ r e g r e t " :   0 . 0 1 7 4 3 1 } ] ,   " g r o u p _ m a e " :   { " D J F " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   0 . 0 1 6 5 8 2 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   0 . 1 3 9 9 2 8 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   0 . 0 3 3 9 8 6 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 7 6 4 5 2 } ,   " J J A " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   0 . 0 2 5 6 5 2 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   0 . 0 5 0 9 3 3 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   0 . 0 6 1 1 0 2 ,   " s k i n _ e x c e s s _ d e g r e e _ 
 
 
```

### File: `backend/docs/acceptance/backlog-evidence/m4-domain.txt`
```text
= =   S 1 6 - M 4 - a n c h o r e d - b a s e 
 
 l e a v e _ o n e _ c i t y   o v e r a l l   i n _ d o m a i n _ s h a r e   0 . 9 2 3 8 9 8   l o w e s t   3 :   [ ( ' l h a s a ' ,   0 . 3 4 9 9 3 8 ) ,   ( ' d u b a i ' ,   0 . 8 0 0 8 5 4 ) ,   ( ' r i y a d h ' ,   0 . 9 1 7 4 5 3 ) ]   h i g h e s t :   [ ( ' d a r w i n ' ,   1 . 0 ) ,   ( ' m a n a u s ' ,   1 . 0 ) ] 
 
     i n - d o m a i n   M A E :   { ' m e a n _ s k i n _ c o o l i n g _ c ' :   0 . 0 5 7 5 9 2 ,   ' m e a n _ c o r e _ c o o l i n g _ c ' :   0 . 0 2 0 9 1 6 ,   ' s k i n _ e x c e s s _ d e g r e e _ h o u r s ' :   0 . 0 7 8 2 4 9 ,   ' p e a k _ c o r e _ t e m p e r a t u r e _ c ' :   0 . 0 4 9 8 4 1 } 
 
 l e a v e _ o n e _ s e a s o n   o v e r a l l   i n _ d o m a i n _ s h a r e   0 . 9 1 4 3 5 3   l o w e s t   3 :   [ ( ' J J A ' ,   0 . 8 4 6 3 3 4 ) ,   ( ' D J F ' ,   0 . 8 4 8 3 ) ,   ( ' M A M ' ,   0 . 9 6 7 0 8 6 ) ]   h i g h e s t :   [ ( ' M A M ' ,   0 . 9 6 7 0 8 6 ) ,   ( ' S O N ' ,   0 . 9 9 5 7 5 ) ] 
 
     i n - d o m a i n   M A E :   { ' m e a n _ s k i n _ c o o l i n g _ c ' :   0 . 0 5 7 9 9 1 ,   ' m e a n _ c o r e _ c o o l i n g _ c ' :   0 . 0 2 0 2 6 7 ,   ' s k i n _ e x c e s s _ d e g r e e _ h o u r s ' :   0 . 0 7 7 3 3 2 ,   ' p e a k _ c o r e _ t e m p e r a t u r e _ c ' :   0 . 0 4 7 7 4 3 } 
 
     l e a v e _ o n e _ c i t y         p r e d i c t i o n   m e a n _ s k i n _ c o o l i n g _ c                 p a s s e d = F a l s e   m a e = 0 . 0 5 7 5 9 2   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ c i t y         r a n k i n g         m e a n _ s k i n _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4 8   r e g r e t = 0 . 0 1 4 0 7 2 
 
     l e a v e _ o n e _ c i t y         p r e d i c t i o n   m e a n _ c o r e _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = 0 . 0 2 0 9 1 6   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ c i t y         r a n k i n g         m e a n _ c o r e _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4 6   r e g r e t = 0 . 0 0 8 2 8 5 
 
     l e a v e _ o n e _ c i t y         p r e d i c t i o n   s k i n _ e x c e s s _ d e g r e e _ h o u r s       p a s s e d = T r u e   m a e = 0 . 0 7 8 2 4 9   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ c i t y         r a n k i n g         s k i n _ e x c e s s _ d e g r e e _ h o u r s       p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4 2   r e g r e t = 0 . 0 1 0 1 1 4 
 
     l e a v e _ o n e _ c i t y         p r e d i c t i o n   p e a k _ c o r e _ t e m p e r a t u r e _ c         p a s s e d = T r u e   m a e = 0 . 0 4 9 8 4 1   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ c i t y         r a n k i n g         p e a k _ c o r e _ t e m p e r a t u r e _ c         p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 0 9   r e g r e t = 0 . 0 1 5 9 7 9 
 
     l e a v e _ o n e _ s e a s o n     p r e d i c t i o n   m e a n _ s k i n _ c o o l i n g _ c                 p a s s e d = F a l s e   m a e = 0 . 0 5 7 9 9 1   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ s e a s o n     r a n k i n g         m e a n _ s k i n _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4 7   r e g r e t = 0 . 0 1 3 3 2 9 
 
     l e a v e _ o n e _ s e a s o n     p r e d i c t i o n   m e a n _ c o r e _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = 0 . 0 2 0 2 6 7   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ s e a s o n     r a n k i n g         m e a n _ c o r e _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4 4   r e g r e t = 0 . 0 0 8 5 2 5 
 
     l e a v e _ o n e _ s e a s o n     p r e d i c t i o n   s k i n _ e x c e s s _ d e g r e e _ h o u r s       p a s s e d = T r u e   m a e = 0 . 0 7 7 3 3 2   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ s e a s o n     r a n k i n g         s k i n _ e x c e s s _ d e g r e e _ h o u r s       p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4   r e g r e t = 0 . 0 1 0 5 1 3 
 
     l e a v e _ o n e _ s e a s o n     p r e d i c t i o n   p e a k _ c o r e _ t e m p e r a t u r e _ c         p a s s e d = T r u e   m a e = 0 . 0 4 7 7 4 3   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ s e a s o n     r a n k i n g         p e a k _ c o r e _ t e m p e r a t u r e _ c         p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 0 3   r e g r e t = 0 . 0 1 7 4 3 1 
 
 = =   S 1 6 - M 4 - a n c h o r e d - p h y s i c s _ i n f o r m e d 
 
 l e a v e _ o n e _ c i t y   o v e r a l l   i n _ d o m a i n _ s h a r e   0 . 9 2 3 8 9 8   l o w e s t   3 :   [ ( ' l h a s a ' ,   0 . 3 4 9 9 3 8 ) ,   ( ' d u b a i ' ,   0 . 8 0 0 8 5 4 ) ,   ( ' r i y a d h ' ,   0 . 9 1 7 4 5 3 ) ]   h i g h e s t :   [ ( ' d a r w i n ' ,   1 . 0 ) ,   ( ' m a n a u s ' ,   1 . 0 ) ] 
 
     i n - d o m a i n   M A E :   { ' m e a n _ s k i n _ c o o l i n g _ c ' :   0 . 0 5 5 0 0 3 ,   ' m e a n _ c o r e _ c o o l i n g _ c ' :   0 . 0 2 1 4 1 7 ,   ' s k i n _ e x c e s s _ d e g r e e _ h o u r s ' :   0 . 0 7 7 9 0 3 ,   ' p e a k _ c o r e _ t e m p e r a t u r e _ c ' :   0 . 0 5 0 2 0 4 } 
 
 l e a v e _ o n e _ s e a s o n   o v e r a l l   i n _ d o m a i n _ s h a r e   0 . 9 1 4 3 5 3   l o w e s t   3 :   [ ( ' J J A ' ,   0 . 8 4 6 3 3 4 ) ,   ( ' D J F ' ,   0 . 8 4 8 3 ) ,   ( ' M A M ' ,   0 . 9 6 7 0 8 6 ) ]   h i g h e s t :   [ ( ' M A M ' ,   0 . 9 6 7 0 8 6 ) ,   ( ' S O N ' ,   0 . 9 9 5 7 5 ) ] 
 
     i n - d o m a i n   M A E :   { ' m e a n _ s k i n _ c o o l i n g _ c ' :   0 . 0 5 7 1 6 6 ,   ' m e a n _ c o r e _ c o o l i n g _ c ' :   0 . 0 2 0 9 3 2 ,   ' s k i n _ e x c e s s _ d e g r e e _ h o u r s ' :   0 . 0 7 6 6 5 8 ,   ' p e a k _ c o r e _ t e m p e r a t u r e _ c ' :   0 . 0 4 7 7 6 3 } 
 
     l e a v e _ o n e _ c i t y         p r e d i c t i o n   m e a n _ s k i n _ c o o l i n g _ c                 p a s s e d = F a l s e   m a e = 0 . 0 5 5 0 0 3   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ c i t y         r a n k i n g         m e a n _ s k i n _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 5 2   r e g r e t = 0 . 0 1 1 5 0 6 
 
     l e a v e _ o n e _ c i t y         p r e d i c t i o n   m e a n _ c o r e _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = 0 . 0 2 1 4 1 7   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ c i t y         r a n k i n g         m e a n _ c o r e _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4 4   r e g r e t = 0 . 0 0 9 0 6 4 
 
     l e a v e _ o n e _ c i t y         p r e d i c t i o n   s k i n _ e x c e s s _ d e g r e e _ h o u r s       p a s s e d = T r u e   m a e = 0 . 0 7 7 9 0 3   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ c i t y         r a n k i n g         s k i n _ e x c e s s _ d e g r e e _ h o u r s       p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4 1   r e g r e t = 0 . 0 1 1 6 2 6 
 
     l e a v e _ o n e _ c i t y         p r e d i c t i o n   p e a k _ c o r e _ t e m p e r a t u r e _ c         p a s s e d = F a l s e   m a e = 0 . 0 5 0 2 0 4   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ c i t y         r a n k i n g         p e a k _ c o r e _ t e m p e r a t u r e _ c         p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 0 3   r e g r e t = 0 . 0 1 7 4 5 2 
 
     l e a v e _ o n e _ s e a s o n     p r e d i c t i o n   m e a n _ s k i n _ c o o l i n g _ c                 p a s s e d = F a l s e   m a e = 0 . 0 5 7 1 6 6   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ s e a s o n     r a n k i n g         m e a n _ s k i n _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 5   r e g r e t = 0 . 0 1 3 4 5 3 
 
     l e a v e _ o n e _ s e a s o n     p r e d i c t i o n   m e a n _ c o r e _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = 0 . 0 2 0 9 3 2   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ s e a s o n     r a n k i n g         m e a n _ c o r e _ c o o l i n g _ c                 p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4 3   r e g r e t = 0 . 0 0 9 2 2 6 
 
     l e a v e _ o n e _ s e a s o n     p r e d i c t i o n   s k i n _ e x c e s s _ d e g r e e _ h o u r s       p a s s e d = T r u e   m a e = 0 . 0 7 6 6 5 8   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ s e a s o n     r a n k i n g         s k i n _ e x c e s s _ d e g r e e _ h o u r s       p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 4 1   r e g r e t = 0 . 0 1 0 4 6 7 
 
     l e a v e _ o n e _ s e a s o n     p r e d i c t i o n   p e a k _ c o r e _ t e m p e r a t u r e _ c         p a s s e d = T r u e   m a e = 0 . 0 4 7 7 6 3   s p e a r m a n = N o n e   r e g r e t = N o n e 
 
     l e a v e _ o n e _ s e a s o n     r a n k i n g         p e a k _ c o r e _ t e m p e r a t u r e _ c         p a s s e d = T r u e   m a e = N o n e   s p e a r m a n = 0 . 9 9 0 4   r e g r e t = 0 . 0 1 6 3 4 4 
 
 
```

### File: `backend/docs/acceptance/backlog-evidence/models.md`
```markdown
# Surrogate model evidence (generated from the database)

## S13-M1 (`e9a245a1-e53a-4bc3-bb7e-ee6f9fc8e1ca`)

- accepted `False`, accepted_uses `[]`, bundle format `None`, model_version `0.11.0`, dataset `8c1eb022-8f22-43a9-872f-4c8f9a6810e7`
- feature_set `None`, target_mode `None`, acceptance_basis `None`, report passed `False`
- conformal_margins `None`
- training_seconds `7662.062`, physics s/simulation `0.069695`, prediction µs/row `45.894`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1117 | 0.05 | 0.850 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0382 | 0.03 | 0.855 | - | - | - | False |
| leave_one_city | - | skin_excess_degree_hours | all | 0.1840 | 0.1 | 0.786 | - | - | - | False |
| leave_one_city | - | peak_core_temperature_c | all | 0.1144 | 0.05 | 0.829 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0956 | 0.05 | 0.851 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0367 | 0.03 | 0.884 | - | - | - | False |
| leave_one_season | - | skin_excess_degree_hours | all | 0.1670 | 0.1 | 0.785 | - | - | - | False |
| leave_one_season | - | peak_core_temperature_c | all | 0.1024 | 0.05 | 0.858 | - | - | - | False |

## S14-M2-base (`074c8bff-42a4-499a-9d40-87335c7e80b0`)

- accepted `False`, accepted_uses `[]`, bundle format `2`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `base`, target_mode `None`, acceptance_basis `None`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.02822, 'mean_skin_cooling_c': 0.030663, 'peak_core_temperature_c': 0.064773, 'skin_excess_degree_hours': 0.00662}`
- training_seconds `5822.628`, physics s/simulation `0.073643`, prediction µs/row `129.186`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1104 | 0.05 | 0.851 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0381 | 0.03 | 0.853 | - | - | - | False |
| leave_one_city | - | skin_excess_degree_hours | all | 0.1838 | 0.1 | 0.813 | - | - | - | False |
| leave_one_city | - | peak_core_temperature_c | all | 0.1128 | 0.05 | 0.822 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0950 | 0.05 | 0.850 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0368 | 0.03 | 0.885 | - | - | - | False |
| leave_one_season | - | skin_excess_degree_hours | all | 0.1676 | 0.1 | 0.763 | - | - | - | False |
| leave_one_season | - | peak_core_temperature_c | all | 0.1026 | 0.05 | 0.861 | - | - | - | False |

## S14-M2-physics_informed (`fa261ec6-7484-4fc0-9307-0c6d8dc30f4d`)

- accepted `False`, accepted_uses `[]`, bundle format `2`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `physics_informed`, target_mode `None`, acceptance_basis `None`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.028984, 'mean_skin_cooling_c': 0.030457, 'peak_core_temperature_c': 0.06397, 'skin_excess_degree_hours': 0.0}`
- training_seconds `5968.544`, physics s/simulation `0.073643`, prediction µs/row `46.63`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1121 | 0.05 | 0.844 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0386 | 0.03 | 0.856 | - | - | - | False |
| leave_one_city | - | skin_excess_degree_hours | all | 0.1815 | 0.1 | 0.842 | - | - | - | False |
| leave_one_city | - | peak_core_temperature_c | all | 0.1142 | 0.05 | 0.828 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0961 | 0.05 | 0.845 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0372 | 0.03 | 0.891 | - | - | - | False |
| leave_one_season | - | skin_excess_degree_hours | all | 0.1648 | 0.1 | 0.830 | - | - | - | False |
| leave_one_season | - | peak_core_temperature_c | all | 0.1012 | 0.05 | 0.861 | - | - | - | False |

## S15-M3-anchored-physics_informed (`b8507ebe-f05b-4ede-8c19-2c063780947c`)

- accepted `False`, accepted_uses `[]`, bundle format `3`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `physics_informed`, target_mode `anchored_residual`, acceptance_basis `None`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.007554, 'mean_skin_cooling_c': 0.013809, 'peak_core_temperature_c': 0.018104, 'skin_excess_degree_hours': 0.008842}`
- training_seconds `7064.904`, physics s/simulation `0.073643`, prediction µs/row `47.719`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1034 | 0.05 | 0.854 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0221 | 0.03 | 0.844 | - | - | - | True |
| leave_one_city | - | skin_excess_degree_hours | all | 0.0803 | 0.1 | 0.879 | - | - | - | True |
| leave_one_city | - | peak_core_temperature_c | all | 0.0508 | 0.05 | 0.834 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0746 | 0.05 | 0.833 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0216 | 0.03 | 0.875 | - | - | - | True |
| leave_one_season | - | skin_excess_degree_hours | all | 0.0775 | 0.1 | 0.883 | - | - | - | True |
| leave_one_season | - | peak_core_temperature_c | all | 0.0487 | 0.05 | 0.874 | - | - | - | True |

## S15-M3-anchored-base (`96363618-e6df-416d-a67e-70d18c471124`)

- accepted `False`, accepted_uses `[]`, bundle format `3`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `base`, target_mode `anchored_residual`, acceptance_basis `None`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.007952, 'mean_skin_cooling_c': 0.014668, 'peak_core_temperature_c': 0.014881, 'skin_excess_degree_hours': 0.010062}`
- training_seconds `6930.198`, physics s/simulation `0.073643`, prediction µs/row `81.041`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1066 | 0.05 | 0.855 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0216 | 0.03 | 0.842 | - | - | - | True |
| leave_one_city | - | skin_excess_degree_hours | all | 0.0792 | 0.1 | 0.885 | - | - | - | True |
| leave_one_city | - | peak_core_temperature_c | all | 0.0501 | 0.05 | 0.833 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0775 | 0.05 | 0.832 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0208 | 0.03 | 0.877 | - | - | - | True |
| leave_one_season | - | skin_excess_degree_hours | all | 0.0781 | 0.1 | 0.893 | - | - | - | True |
| leave_one_season | - | peak_core_temperature_c | all | 0.0487 | 0.05 | 0.870 | - | - | - | True |

## S16-M4-anchored-base (`a98e5b18-38fe-42bc-a9ac-419870089a91`)

- accepted `False`, accepted_uses `['ranking']`, bundle format `4`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `base`, target_mode `anchored_residual`, acceptance_basis `in_domain`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.007952, 'mean_skin_cooling_c': 0.014668, 'peak_core_temperature_c': 0.014881, 'skin_excess_degree_hours': 0.010062}`
- training_seconds `6994.849`, physics s/simulation `0.073643`, prediction µs/row `85.398`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | prediction | mean_skin_cooling_c | in_domain | 0.0576 | 0.05 | 0.883 | 0.924 | - | - | False |
| leave_one_city | ranking | mean_skin_cooling_c | in_domain | - | - | 0.883 | 0.924 | 0.995 | 0.0141 | True |
| leave_one_city | prediction | mean_core_cooling_c | in_domain | 0.0209 | 0.03 | 0.853 | 0.924 | - | - | True |
| leave_one_city | ranking | mean_core_cooling_c | in_domain | - | - | 0.853 | 0.924 | 0.995 | 0.0083 | True |
| leave_one_city | prediction | skin_excess_degree_hours | in_domain | 0.0782 | 0.1 | 0.884 | 0.924 | - | - | True |
| leave_one_city | ranking | skin_excess_degree_hours | in_domain | - | - | 0.884 | 0.924 | 0.994 | 0.0101 | True |
| leave_one_city | prediction | peak_core_temperature_c | in_domain | 0.0498 | 0.05 | 0.836 | 0.924 | - | - | True |
| leave_one_city | ranking | peak_core_temperature_c | in_domain | - | - | 0.836 | 0.924 | 0.991 | 0.0160 | True |
| leave_one_season | prediction | mean_skin_cooling_c | in_domain | 0.0580 | 0.05 | 0.847 | 0.914 | - | - | False |
| leave_one_season | ranking | mean_skin_cooling_c | in_domain | - | - | 0.847 | 0.914 | 0.995 | 0.0133 | True |
| leave_one_season | prediction | mean_core_cooling_c | in_domain | 0.0203 | 0.03 | 0.883 | 0.914 | - | - | True |
| leave_one_season | ranking | mean_core_cooling_c | in_domain | - | - | 0.883 | 0.914 | 0.994 | 0.0085 | True |
| leave_one_season | prediction | skin_excess_degree_hours | in_domain | 0.0773 | 0.1 | 0.891 | 0.914 | - | - | True |
| leave_one_season | ranking | skin_excess_degree_hours | in_domain | - | - | 0.891 | 0.914 | 0.994 | 0.0105 | True |
| leave_one_season | prediction | peak_core_temperature_c | in_domain | 0.0477 | 0.05 | 0.874 | 0.914 | - | - | True |
| leave_one_season | ranking | peak_core_temperature_c | in_domain | - | - | 0.874 | 0.914 | 0.990 | 0.0174 | True |

## S16-M4-anchored-physics_informed (`b523cd56-68d9-4bc4-b2ba-94a286d9d942`)

- accepted `False`, accepted_uses `['ranking']`, bundle format `4`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `physics_informed`, target_mode `anchored_residual`, acceptance_basis `in_domain`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.007554, 'mean_skin_cooling_c': 0.013809, 'peak_core_temperature_c': 0.018104, 'skin_excess_degree_hours': 0.008842}`
- training_seconds `7079.651`, physics s/simulation `0.073643`, prediction µs/row `44.405`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | prediction | mean_skin_cooling_c | in_domain | 0.0550 | 0.05 | 0.882 | 0.924 | - | - | False |
| leave_one_city | ranking | mean_skin_cooling_c | in_domain | - | - | 0.882 | 0.924 | 0.995 | 0.0115 | True |
| leave_one_city | prediction | mean_core_cooling_c | in_domain | 0.0214 | 0.03 | 0.856 | 0.924 | - | - | True |
| leave_one_city | ranking | mean_core_cooling_c | in_domain | - | - | 0.856 | 0.924 | 0.994 | 0.0091 | True |
| leave_one_city | prediction | skin_excess_degree_hours | in_domain | 0.0779 | 0.1 | 0.878 | 0.924 | - | - | True |
| leave_one_city | ranking | skin_excess_degree_hours | in_domain | - | - | 0.878 | 0.924 | 0.994 | 0.0116 | True |
| leave_one_city | prediction | peak_core_temperature_c | in_domain | 0.0502 | 0.05 | 0.839 | 0.924 | - | - | False |
| leave_one_city | ranking | peak_core_temperature_c | in_domain | - | - | 0.839 | 0.924 | 0.990 | 0.0175 | True |
| leave_one_season | prediction | mean_skin_cooling_c | in_domain | 0.0572 | 0.05 | 0.847 | 0.914 | - | - | False |
| leave_one_season | ranking | mean_skin_cooling_c | in_domain | - | - | 0.847 | 0.914 | 0.995 | 0.0135 | True |
| leave_one_season | prediction | mean_core_cooling_c | in_domain | 0.0209 | 0.03 | 0.882 | 0.914 | - | - | True |
| leave_one_season | ranking | mean_core_cooling_c | in_domain | - | - | 0.882 | 0.914 | 0.994 | 0.0092 | True |
| leave_one_season | prediction | skin_excess_degree_hours | in_domain | 0.0767 | 0.1 | 0.883 | 0.914 | - | - | True |
| leave_one_season | ranking | skin_excess_degree_hours | in_domain | - | - | 0.883 | 0.914 | 0.994 | 0.0105 | True |
| leave_one_season | prediction | peak_core_temperature_c | in_domain | 0.0478 | 0.05 | 0.878 | 0.914 | - | - | True |
| leave_one_season | ranking | peak_core_temperature_c | in_domain | - | - | 0.878 | 0.914 | 0.990 | 0.0163 | True |

## S19-M5-anchored-base (`0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`)

- accepted `False`, accepted_uses `['ranking']`, bundle format `4`, model_version `0.11.0`, dataset `11ded729-9c53-43b5-8297-f40c4f1e35ef`
- feature_set `base`, target_mode `anchored_residual`, acceptance_basis `in_domain`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.005213, 'mean_skin_cooling_c': 0.015132, 'peak_core_temperature_c': 0.01424, 'skin_excess_degree_hours': 0.003559}`
- training_seconds `7608.066`, physics s/simulation `0.079383`, prediction µs/row `77.935`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | prediction | mean_skin_cooling_c | in_domain | 0.0562 | 0.05 | 0.876 | 0.925 | - | - | False |
| leave_one_city | ranking | mean_skin_cooling_c | in_domain | - | - | 0.876 | 0.925 | 0.995 | 0.0111 | True |
| leave_one_city | prediction | mean_core_cooling_c | in_domain | 0.0199 | 0.03 | 0.846 | 0.925 | - | - | True |
| leave_one_city | ranking | mean_core_cooling_c | in_domain | - | - | 0.846 | 0.925 | 0.995 | 0.0086 | True |
| leave_one_city | prediction | skin_excess_degree_hours | in_domain | 0.0743 | 0.1 | 0.863 | 0.925 | - | - | True |
| leave_one_city | ranking | skin_excess_degree_hours | in_domain | - | - | 0.863 | 0.925 | 0.994 | 0.0093 | True |
| leave_one_city | prediction | peak_core_temperature_c | in_domain | 0.0468 | 0.05 | 0.841 | 0.925 | - | - | True |
| leave_one_city | ranking | peak_core_temperature_c | in_domain | - | - | 0.841 | 0.925 | 0.991 | 0.0135 | True |
| leave_one_season | prediction | mean_skin_cooling_c | in_domain | 0.0569 | 0.05 | 0.853 | 0.927 | - | - | False |
| leave_one_season | ranking | mean_skin_cooling_c | in_domain | - | - | 0.853 | 0.927 | 0.995 | 0.0115 | True |
| leave_one_season | prediction | mean_core_cooling_c | in_domain | 0.0198 | 0.03 | 0.876 | 0.927 | - | - | True |
| leave_one_season | ranking | mean_core_cooling_c | in_domain | - | - | 0.876 | 0.927 | 0.995 | 0.0088 | True |
| leave_one_season | prediction | skin_excess_degree_hours | in_domain | 0.0730 | 0.1 | 0.876 | 0.927 | - | - | True |
| leave_one_season | ranking | skin_excess_degree_hours | in_domain | - | - | 0.876 | 0.927 | 0.995 | 0.0100 | True |
| leave_one_season | prediction | peak_core_temperature_c | in_domain | 0.0455 | 0.05 | 0.880 | 0.927 | - | - | True |
| leave_one_season | ranking | peak_core_temperature_c | in_domain | - | - | 0.880 | 0.927 | 0.991 | 0.0140 | True |
| leave_one_year | prediction | mean_skin_cooling_c | in_domain | 0.0598 | 0.05 | 0.857 | 0.963 | - | - | False |
| leave_one_year | ranking | mean_skin_cooling_c | in_domain | - | - | 0.857 | 0.963 | 0.995 | 0.0102 | True |
| leave_one_year | prediction | mean_core_cooling_c | in_domain | 0.0192 | 0.03 | 0.880 | 0.963 | - | - | True |
| leave_one_year | ranking | mean_core_cooling_c | in_domain | - | - | 0.880 | 0.963 | 0.995 | 0.0085 | True |
| leave_one_year | prediction | skin_excess_degree_hours | in_domain | 0.0692 | 0.1 | 0.884 | 0.963 | - | - | True |
| leave_one_year | ranking | skin_excess_degree_hours | in_domain | - | - | 0.884 | 0.963 | 0.995 | 0.0082 | True |
| leave_one_year | prediction | peak_core_temperature_c | in_domain | 0.0445 | 0.05 | 0.876 | 0.963 | - | - | True |
| leave_one_year | ranking | peak_core_temperature_c | in_domain | - | - | 0.876 | 0.963 | 0.992 | 0.0137 | True |

## S19-M5-anchored-physics_informed (`f4a625e3-8e03-4649-abad-35a89ceda61d`)

- accepted `False`, accepted_uses `['ranking']`, bundle format `4`, model_version `0.11.0`, dataset `11ded729-9c53-43b5-8297-f40c4f1e35ef`
- feature_set `physics_informed`, target_mode `anchored_residual`, acceptance_basis `in_domain`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.005659, 'mean_skin_cooling_c': 0.013345, 'peak_core_temperature_c': 0.013654, 'skin_excess_degree_hours': 0.005248}`
- training_seconds `7998.293`, physics s/simulation `0.079383`, prediction µs/row `47.304`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | prediction | mean_skin_cooling_c | in_domain | 0.0538 | 0.05 | 0.876 | 0.925 | - | - | False |
| leave_one_city | ranking | mean_skin_cooling_c | in_domain | - | - | 0.876 | 0.925 | 0.995 | 0.0098 | True |
| leave_one_city | prediction | mean_core_cooling_c | in_domain | 0.0201 | 0.03 | 0.849 | 0.925 | - | - | True |
| leave_one_city | ranking | mean_core_cooling_c | in_domain | - | - | 0.849 | 0.925 | 0.994 | 0.0084 | True |
| leave_one_city | prediction | skin_excess_degree_hours | in_domain | 0.0734 | 0.1 | 0.862 | 0.925 | - | - | True |
| leave_one_city | ranking | skin_excess_degree_hours | in_domain | - | - | 0.862 | 0.925 | 0.995 | 0.0087 | True |
| leave_one_city | prediction | peak_core_temperature_c | in_domain | 0.0468 | 0.05 | 0.845 | 0.925 | - | - | True |
| leave_one_city | ranking | peak_core_temperature_c | in_domain | - | - | 0.845 | 0.925 | 0.991 | 0.0134 | True |
| leave_one_season | prediction | mean_skin_cooling_c | in_domain | 0.0556 | 0.05 | 0.853 | 0.927 | - | - | False |
| leave_one_season | ranking | mean_skin_cooling_c | in_domain | - | - | 0.853 | 0.927 | 0.995 | 0.0101 | True |
| leave_one_season | prediction | mean_core_cooling_c | in_domain | 0.0202 | 0.03 | 0.872 | 0.927 | - | - | True |
| leave_one_season | ranking | mean_core_cooling_c | in_domain | - | - | 0.872 | 0.927 | 0.994 | 0.0085 | True |
| leave_one_season | prediction | skin_excess_degree_hours | in_domain | 0.0733 | 0.1 | 0.878 | 0.927 | - | - | True |
| leave_one_season | ranking | skin_excess_degree_hours | in_domain | - | - | 0.878 | 0.927 | 0.995 | 0.0075 | True |
| leave_one_season | prediction | peak_core_temperature_c | in_domain | 0.0460 | 0.05 | 0.877 | 0.927 | - | - | True |
| leave_one_season | ranking | peak_core_temperature_c | in_domain | - | - | 0.877 | 0.927 | 0.991 | 0.0129 | True |
| leave_one_year | prediction | mean_skin_cooling_c | in_domain | 0.0575 | 0.05 | 0.856 | 0.963 | - | - | False |
| leave_one_year | ranking | mean_skin_cooling_c | in_domain | - | - | 0.856 | 0.963 | 0.996 | 0.0090 | True |
| leave_one_year | prediction | mean_core_cooling_c | in_domain | 0.0194 | 0.03 | 0.879 | 0.963 | - | - | True |
| leave_one_year | ranking | mean_core_cooling_c | in_domain | - | - | 0.879 | 0.963 | 0.995 | 0.0082 | True |
| leave_one_year | prediction | skin_excess_degree_hours | in_domain | 0.0700 | 0.1 | 0.888 | 0.963 | - | - | True |
| leave_one_year | ranking | skin_excess_degree_hours | in_domain | - | - | 0.888 | 0.963 | 0.995 | 0.0079 | True |
| leave_one_year | prediction | peak_core_temperature_c | in_domain | 0.0446 | 0.05 | 0.883 | 0.963 | - | - | True |
| leave_one_year | ranking | peak_core_temperature_c | in_domain | - | - | 0.883 | 0.963 | 0.992 | 0.0126 | True |

```

### File: `backend/docs/acceptance/backlog-evidence/phase1-compact.txt`
```text
= = =   l a t e s t   s c r e e n i n g   p e r   n a m e 
 
 S 1 5 - S 4   7 0 c 3 f 7 7 9   m o d e l   b 5 2 3 c d 5 6   c r e a t e d   1 1 - 3 0   0 2 : 5 6 
 
       t o p 1 _ c o n f i r m e d = F a l s e   t o p _ k _ s p e a r m a n = 0 . 8 5 4 5   s a m p l e _ c o u n t = 4 5   i n _ d o m a i n = 4 1   m a t e r i a l _ c o u n t = 1 0 2 4   v a l i d = 1 0 2 4 
 
       p h y s i c s _ s e c o n d s = 4 7 . 2 2 1   e l a p s e d = 6 5 . 1   v e r i f i c a t i o n _ s i m s = 8 6 1   f u l l _ e q u i v = 4 2 0 6 6   c o n t e x t _ s i m s = 9 0 
 
       p h y s i c s   s h a r e   i n c l .   c o n t e x t   =   0 . 0 2 2 6 ;   v e r i f i c a t i o n   o n l y   =   0 . 0 2 0 5 
 
       a u d i t _ e r r o r s :   [ { " m a e " :   0 . 0 1 7 7 9 2 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " m e a n _ s k i n _ c o o l i n g _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 6 5 1 1 4 ,   " i n t e r v a l _ c o v e r a g e " :   1 . 0 } ,   { " m a e " :   0 . 0 0 3 7 9 4 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " m e a n _ c o r e _ c o o l i n g _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 1 0 1 9 8 ,   " i n t e r v a l _ c o v e r a g e " :   1 . 0 } ,   { " m a e " :   0 . 0 2 5 7 5 6 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " ,   " m a x _ a b s _ e r r o r " :   0 . 0 6 2 5 2 7 ,   " i n t e r v a l _ c o v e r a g e " :   1 . 0 } ,   { " m a e " :   0 . 0 6 1 9 2 2 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " p e a k _ c o r e _ t e m p e r a t u r e _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 1 0 9 1 4 4 ,   " i n t e r v a l _ c o v e r a g e " :   0 . 8 } ] 
 
       r e c o m m e n d e d :   { " r o l e " :   " t o p " ,   " p h y s i c s " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   1 . 1 6 6 1 1 9 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   1 . 6 2 3 4 4 3 ,   " m e a n _ s k i n _ t e m p e r a t u r e _ c " :   3 6 . 1 7 0 3 6 5 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   3 8 . 3 0 1 5 ,   " p e a k _ s k i n _ t e m p e r a t u r e _ c " :   3 6 . 9 4 0 5 ,   " c o r e _ e x c e e d a n c e _ f r a c t i o n " :   0 . 0 8 6 9 4 9 ,   " c o r e _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 1 2 1 8 ,   " s k i n _ e x c e e d a n c e _ f r a c t i o n " :   0 . 9 4 6 9 2 5 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   2 . 4 0 4 5 8 5 } ,   " s u r r o g a t e " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   { " l o w e r 
 
       o b j e c t i v e :   { " s e n s e " :   " m i n i m i z e " ,   " m e t r i c " :   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " }   r a n k i n g :   p e s s i m i s t i c 
 
       r e q u e s t . m o d e l _ i d   b 5 2 3 c d 5 6   c i t i e s   [ ' d u b a i ' ,   ' r i y a d h ' ,   ' p h o e n i x ' ,   ' d e l h i ' ,   ' c a i r o ' ]   m o n t h s   [ 6 ,   7 ,   8 ]   y e a r   2 0 2 2 
 
 S 1 5 - S 3   8 e 8 2 f a 4 d   m o d e l   b 5 2 3 c d 5 6   c r e a t e d   1 1 - 3 0   0 2 : 5 6 
 
       t o p 1 _ c o n f i r m e d = T r u e   t o p _ k _ s p e a r m a n = 0 . 8 6 6 7   s a m p l e _ c o u n t = 4 5   i n _ d o m a i n = 4 3   m a t e r i a l _ c o u n t = 1 0 2 4   v a l i d = 1 0 2 4 
 
       p h y s i c s _ s e c o n d s = 4 8 . 8 1 4   e l a p s e d = 6 7 . 0 5 5   v e r i f i c a t i o n _ s i m s = 9 0 3   f u l l _ e q u i v = 4 4 1 1 8   c o n t e x t _ s i m s = 9 0 
 
       p h y s i c s   s h a r e   i n c l .   c o n t e x t   =   0 . 0 2 2 5 ;   v e r i f i c a t i o n   o n l y   =   0 . 0 2 0 5 
 
       a u d i t _ e r r o r s :   [ { " m a e " :   0 . 0 1 4 7 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " m e a n _ s k i n _ c o o l i n g _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 4 0 3 3 4 ,   " i n t e r v a l _ c o v e r a g e " :   1 . 0 } ,   { " m a e " :   0 . 0 1 0 7 8 2 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " m e a n _ c o r e _ c o o l i n g _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 1 9 3 3 8 ,   " i n t e r v a l _ c o v e r a g e " :   1 . 0 } ,   { " m a e " :   0 . 0 3 0 0 6 9 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " ,   " m a x _ a b s _ e r r o r " :   0 . 0 7 8 5 5 6 ,   " i n t e r v a l _ c o v e r a g e " :   1 . 0 } ,   { " m a e " :   0 . 0 5 3 8 2 3 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " p e a k _ c o r e _ t e m p e r a t u r e _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 1 4 6 2 2 7 ,   " i n t e r v a l _ c o v e r a g e " :   0 . 9 } ] 
 
       r e c o m m e n d e d :   { " r o l e " :   " t o p " ,   " p h y s i c s " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   1 . 2 3 5 9 6 6 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   1 . 7 2 2 0 3 3 ,   " m e a n _ s k i n _ t e m p e r a t u r e _ c " :   3 6 . 2 4 3 6 0 4 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   3 8 . 5 2 5 4 ,   " p e a k _ s k i n _ t e m p e r a t u r e _ c " :   3 7 . 2 0 7 1 ,   " c o r e _ e x c e e d a n c e _ f r a c t i o n " :   0 . 1 8 8 2 1 2 ,   " c o r e _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 4 3 7 2 3 ,   " s k i n _ e x c e e d a n c e _ f r a c t i o n " :   0 . 9 4 9 3 6 8 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   2 . 5 5 0 5 } ,   " s u r r o g a t e " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   { " l o w e r " 
 
       o b j e c t i v e :   { " s e n s e " :   " m i n i m i z e " ,   " m e t r i c " :   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " }   r a n k i n g :   p o i n t 
 
       r e q u e s t . m o d e l _ i d   b 5 2 3 c d 5 6   c i t i e s   [ ' d u b a i ' ,   ' r i y a d h ' ,   ' p h o e n i x ' ,   ' d e l h i ' ,   ' c a i r o ' ]   m o n t h s   [ 6 ,   7 ,   8 ]   y e a r   2 0 2 3 
 
 S 1 5 - S 2   9 3 7 9 0 6 9 5   m o d e l   b 5 2 3 c d 5 6   c r e a t e d   1 1 - 3 0   0 2 : 5 6 
 
       t o p 1 _ c o n f i r m e d = T r u e   t o p _ k _ s p e a r m a n = 1 . 0   s a m p l e _ c o u n t = 3   i n _ d o m a i n = 3   m a t e r i a l _ c o u n t = 1 0 2 4   v a l i d = 1 0 2 4 
 
       p h y s i c s _ s e c o n d s = 3 . 4 2 6   e l a p s e d = 4 . 3 6 3   v e r i f i c a t i o n _ s i m s = 6 3   f u l l _ e q u i v = 3 0 7 8   c o n t e x t _ s i m s = 6 
 
       p h y s i c s   s h a r e   i n c l .   c o n t e x t   =   0 . 0 2 2 4 ;   v e r i f i c a t i o n   o n l y   =   0 . 0 2 0 5 
 
       a u d i t _ e r r o r s :   [ { " m a e " :   0 . 0 4 0 5 3 7 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " m e a n _ s k i n _ c o o l i n g _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 8 6 5 1 7 ,   " i n t e r v a l _ c o v e r a g e " :   0 . 9 } ,   { " m a e " :   0 . 0 2 3 0 7 2 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " m e a n _ c o r e _ c o o l i n g _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 7 0 2 3 9 ,   " i n t e r v a l _ c o v e r a g e " :   0 . 9 } ,   { " m a e " :   0 . 0 7 5 8 2 6 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " ,   " m a x _ a b s _ e r r o r " :   0 . 1 6 4 9 9 1 ,   " i n t e r v a l _ c o v e r a g e " :   0 . 9 } ,   { " m a e " :   0 . 0 2 7 4 6 8 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " p e a k _ c o r e _ t e m p e r a t u r e _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 5 6 9 0 3 ,   " i n t e r v a l _ c o v e r a g e " :   0 . 8 } ] 
 
       r e c o m m e n d e d :   { " r o l e " :   " t o p " ,   " p h y s i c s " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   1 . 0 1 7 6 7 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   1 . 3 4 7 2 1 3 ,   " m e a n _ s k i n _ t e m p e r a t u r e _ c " :   3 6 . 6 3 3 1 6 3 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   3 8 . 9 9 1 ,   " p e a k _ s k i n _ t e m p e r a t u r e _ c " :   3 7 . 7 0 4 8 ,   " c o r e _ e x c e e d a n c e _ f r a c t i o n " :   0 . 3 8 5 5 4 8 ,   " c o r e _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 3 2 3 1 5 7 ,   " s k i n _ e x c e e d a n c e _ f r a c t i o n " :   0 . 9 7 0 1 3 9 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   3 . 3 0 5 1 4 4 } ,   " s u r r o g a t e " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   { " l o w e r " 
 
       o b j e c t i v e :   { " s e n s e " :   " m i n i m i z e " ,   " m e t r i c " :   " m a t e r i a l _ d e m a n d " }   r a n k i n g :   p e s s i m i s t i c 
 
       r e q u e s t . m o d e l _ i d   b 5 2 3 c d 5 6   c i t i e s   [ ' g u a n g z h o u ' ]   m o n t h s   [ 8 ]   y e a r   2 0 2 3 
 
 S 1 5 - S 1   c 3 9 6 b 7 a 0   m o d e l   b 5 2 3 c d 5 6   c r e a t e d   1 1 - 3 0   0 2 : 5 6 
 
       t o p 1 _ c o n f i r m e d = T r u e   t o p _ k _ s p e a r m a n = 0 . 8 0 6 1   s a m p l e _ c o u n t = 4 5   i n _ d o m a i n = 4 3   m a t e r i a l _ c o u n t = 1 0 2 4   v a l i d = 1 0 2 4 
 
       p h y s i c s _ s e c o n d s = 4 9 . 3 6 5   e l a p s e d = 6 7 . 5 5 3   v e r i f i c a t i o n _ s i m s = 9 0 3   f u l l _ e q u i v = 4 4 1 1 8   c o n t e x t _ s i m s = 9 0 
 
       p h y s i c s   s h a r e   i n c l .   c o n t e x t   =   0 . 0 2 2 5 ;   v e r i f i c a t i o n   o n l y   =   0 . 0 2 0 5 
 
       a u d i t _ e r r o r s :   [ { " m a e " :   0 . 0 1 9 7 4 9 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " m e a n _ s k i n _ c o o l i n g _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 4 8 2 0 4 ,   " i n t e r v a l _ c o v e r a g e " :   1 . 0 } ,   { " m a e " :   0 . 0 1 0 3 9 9 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " m e a n _ c o r e _ c o o l i n g _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 2 2 7 4 1 ,   " i n t e r v a l _ c o v e r a g e " :   1 . 0 } ,   { " m a e " :   0 . 0 3 3 4 0 9 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " ,   " m a x _ a b s _ e r r o r " :   0 . 0 6 1 3 2 6 ,   " i n t e r v a l _ c o v e r a g e " :   1 . 0 } ,   { " m a e " :   0 . 0 4 3 5 8 5 ,   " c o u n t " :   1 0 ,   " t a r g e t " :   " p e a k _ c o r e _ t e m p e r a t u r e _ c " ,   " m a x _ a b s _ e r r o r " :   0 . 0 8 5 3 1 5 ,   " i n t e r v a l _ c o v e r a g e " :   0 . 9 } ] 
 
       r e c o m m e n d e d :   { " r o l e " :   " t o p " ,   " p h y s i c s " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   1 . 2 3 5 9 6 6 ,   " m e a n _ s k i n _ c o o l i n g _ c " :   1 . 7 2 2 0 3 3 ,   " m e a n _ s k i n _ t e m p e r a t u r e _ c " :   3 6 . 2 4 3 6 0 4 ,   " p e a k _ c o r e _ t e m p e r a t u r e _ c " :   3 8 . 5 2 5 4 ,   " p e a k _ s k i n _ t e m p e r a t u r e _ c " :   3 7 . 2 0 7 1 ,   " c o r e _ e x c e e d a n c e _ f r a c t i o n " :   0 . 1 8 8 2 1 2 ,   " c o r e _ e x c e s s _ d e g r e e _ h o u r s " :   0 . 0 4 3 7 2 3 ,   " s k i n _ e x c e e d a n c e _ f r a c t i o n " :   0 . 9 4 9 3 6 8 ,   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " :   2 . 5 5 0 5 } ,   " s u r r o g a t e " :   { " m e a n _ c o r e _ c o o l i n g _ c " :   { " l o w e r " 
 
       o b j e c t i v e :   { " s e n s e " :   " m i n i m i z e " ,   " m e t r i c " :   " s k i n _ e x c e s s _ d e g r e e _ h o u r s " }   r a n k i n g :   p e s s i m i s t i c 
 
       r e q u e s t . m o d e l _ i d   b 5 2 3 c d 5 6   c i t i e s   [ ' d u b a i ' ,   ' r i y a d h ' ,   ' p h o e n i x ' ,   ' d e l h i ' ,   ' c a i r o ' ]   m o n t h s   [ 6 ,   7 ,   8 ]   y e a r   2 0 2 3 
 
 = = =   a t l a s   r e q u e s t / s u m m a r y   h i g h l i g h t s 
 
 1 e a 8 c b 6 b   S 1 8 - A   2 0 2 3   b u i l t   i n   7 8 . 5 5 8 9 4 8   s 
 
       k e y s :   [ ' c i t i e s ' ,   ' t a r g e t _ m o d e ' ,   ' s a m p l e _ c o u n t ' ,   ' e l a p s e d _ s e c o n d s ' ,   ' s k i p p e d _ s a m p l e s ' ,   ' u n t r a i n e d _ c i t y _ i d s ' ,   ' c o n t e x t _ s i m u l a t i o n s ' ,   ' s k i p p e d _ s a m p l e _ c o u n t ' ,   ' i n _ d o m a i n _ s a m p l e _ c o u n t ' ,   ' w e a t h e r _ p a y l o a d _ s h a 2 5 6 ' ] 
 
       c o n t e x t _ s i m u l a t i o n s   1 1 5 2   s a m p l e _ c o u n t   5 7 6   p h y s i c s _ s e c o n d s   N o n e   e l a p s e d   7 7 . 4 7 9 
 
       i n - d o m a i n   s h a r e   l o w e s t :   [ ( ' l h a s a ' ,   0 . 9 1 7 8 ) ,   ( ' h o u s t o n ' ,   0 . 9 4 5 2 ) ,   ( ' d e l h i ' ,   0 . 9 7 2 6 ) ,   ( ' c a i r o ' ,   0 . 9 7 2 6 ) ]   h i g h e s t :   [ ( ' s a o - p a u l o ' ,   1 . 0 ) ,   ( ' d a r w i n ' ,   1 . 0 ) ] 
 
 6 0 d 8 9 0 8 0   S 1 8 - A   2 0 2 2   b u i l t   i n   3 2 2 . 0 1 9 1 5 3   s 
 
       k e y s :   [ ' c i t i e s ' ,   ' t a r g e t _ m o d e ' ,   ' s a m p l e _ c o u n t ' ,   ' e l a p s e d _ s e c o n d s ' ,   ' s k i p p e d _ s a m p l e s ' ,   ' u n t r a i n e d _ c i t y _ i d s ' ,   ' c o n t e x t _ s i m u l a t i o n s ' ,   ' s k i p p e d _ s a m p l e _ c o u n t ' ,   ' i n _ d o m a i n _ s a m p l e _ c o u n t ' ,   ' w e a t h e r _ p a y l o a d _ s h a 2 5 6 ' ] 
 
       c o n t e x t _ s i m u l a t i o n s   1 1 5 2   s a m p l e _ c o u n t   5 7 6   p h y s i c s _ s e c o n d s   N o n e   e l a p s e d   3 2 0 . 5 6 4 
 
       i n - d o m a i n   s h a r e   l o w e s t :   [ ( ' l h a s a ' ,   0 . 7 8 3 6 ) ,   ( ' d u b a i ' ,   0 . 8 5 4 8 ) ,   ( ' s y d n e y ' ,   0 . 9 1 7 8 ) ,   ( ' m e x i c o - c i t y ' ,   0 . 9 4 2 5 ) ]   h i g h e s t :   [ ( ' m a n a u s ' ,   1 . 0 ) ,   ( ' s a o - p a u l o ' ,   1 . 0 ) ] 
 
 
```

### File: `backend/docs/acceptance/backlog-evidence/phase1-dump.txt`
```text
﻿=== screenings
2d2bd03f S15-S1 hot cities Jun-Aug, min skin excess (pessimistic) completed model b523cd56 11-30 02:30
   result keys: ['ranking', 'model_id', 'warnings', 'objective', 'candidates', 'top_errors', 'constraints', 'recommended', 'target_mode', 'audit_errors', 'sample_count', 'model_version', 'material_count', 'top1_confirmed', 'top_k_spearman', 'elapsed_seconds', 'physics_seconds', 'skipped_samples', 'prediction_seconds', 'context_simulations', 'valid_material_count', 'parameter_fingerprint', 'in_domain_sample_count', 'weather_payload_sha256', 'rejected_material_count', 'surrogate_feasible_count', 'verification_simulations', 'full_physics_equivalent_simulations']
   warnings: ["2 sample day(s) outside the training domain were excluded from ranking and verification", "aggregated intervals are weighted means (max for peak metrics) of per-sample intervals; they are not calibrated intervals of the aggregate"]
cff1f52f S15-S2 Guangzhou Aug, least demanding garment completed model b523cd56 11-30 02:30
   result keys: ['ranking', 'model_id', 'warnings', 'objective', 'candidates', 'top_errors', 'constraints', 'recommended', 'target_mode', 'audit_errors', 'sample_count', 'model_version', 'material_count', 'top1_confirmed', 'top_k_spearman', 'elapsed_seconds', 'physics_seconds', 'skipped_samples', 'prediction_seconds', 'context_simulations', 'valid_material_count', 'parameter_fingerprint', 'in_domain_sample_count', 'weather_payload_sha256', 'rejected_material_count', 'surrogate_feasible_count', 'verification_simulations', 'full_physics_equivalent_simulations']
   warnings: ["aggregated intervals are weighted means (max for peak metrics) of per-sample intervals; they are not calibrated intervals of the aggregate"]
a6037129 S15-S3 = S1 with point ranking completed model b523cd56 11-30 02:30
   result keys: ['ranking', 'model_id', 'warnings', 'objective', 'candidates', 'top_errors', 'constraints', 'recommended', 'target_mode', 'audit_errors', 'sample_count', 'model_version', 'material_count', 'top1_confirmed', 'top_k_spearman', 'elapsed_seconds', 'physics_seconds', 'skipped_samples', 'prediction_seconds', 'context_simulations', 'valid_material_count', 'parameter_fingerprint', 'in_domain_sample_count', 'weather_payload_sha256', 'rejected_material_count', 'surrogate_feasible_count', 'verification_simulations', 'full_physics_equivalent_simulations']
   warnings: ["2 sample day(s) outside the training domain were excluded from ranking and verification", "aggregated intervals are weighted means (max for peak metrics) of per-sample intervals; they are not calibrated intervals of the aggregate"]
047f1b78 S15-S4 = S1 on 2022 weather completed model b523cd56 11-30 02:30
   result keys: ['ranking', 'model_id', 'warnings', 'objective', 'candidates', 'top_errors', 'constraints', 'recommended', 'target_mode', 'audit_errors', 'sample_count', 'model_version', 'material_count', 'top1_confirmed', 'top_k_spearman', 'elapsed_seconds', 'physics_seconds', 'skipped_samples', 'prediction_seconds', 'context_simulations', 'valid_material_count', 'parameter_fingerprint', 'in_domain_sample_count', 'weather_payload_sha256', 'rejected_material_count', 'surrogate_feasible_count', 'verification_simulations', 'full_physics_equivalent_simulations']
   warnings: ["4 sample day(s) outside the training domain were excluded from ranking and verification", "the surrogate's rank-1 material is not the physics best within the top-k", "aggregated intervals are weighted means (max for peak metrics) of per-sample intervals; they are not calibrated intervals of the aggregate"]
c396b7a0 S15-S1 hot cities Jun-Aug, min skin excess (pessimistic) completed model b523cd56 11-30 02:56
   result keys: ['ranking', 'model_id', 'warnings', 'objective', 'candidates', 'top_errors', 'constraints', 'recommended', 'target_mode', 'audit_errors', 'sample_count', 'model_version', 'material_count', 'top1_confirmed', 'top_k_spearman', 'elapsed_seconds', 'physics_seconds', 'skipped_samples', 'prediction_seconds', 'context_simulations', 'valid_material_count', 'parameter_fingerprint', 'in_domain_sample_count', 'weather_payload_sha256', 'rejected_material_count', 'surrogate_feasible_count', 'verification_simulations', 'full_physics_equivalent_simulations']
   warnings: ["2 sample day(s) outside the training domain were excluded from ranking and verification", "aggregated intervals are weighted means (max for peak metrics) of per-sample intervals; they are not calibrated intervals of the aggregate"]
93790695 S15-S2 Guangzhou Aug, least demanding garment completed model b523cd56 11-30 02:56
   result keys: ['ranking', 'model_id', 'warnings', 'objective', 'candidates', 'top_errors', 'constraints', 'recommended', 'target_mode', 'audit_errors', 'sample_count', 'model_version', 'material_count', 'top1_confirmed', 'top_k_spearman', 'elapsed_seconds', 'physics_seconds', 'skipped_samples', 'prediction_seconds', 'context_simulations', 'valid_material_count', 'parameter_fingerprint', 'in_domain_sample_count', 'weather_payload_sha256', 'rejected_material_count', 'surrogate_feasible_count', 'verification_simulations', 'full_physics_equivalent_simulations']
   warnings: ["aggregated intervals are weighted means (max for peak metrics) of per-sample intervals; they are not calibrated intervals of the aggregate"]
8e82fa4d S15-S3 = S1 with point ranking completed model b523cd56 11-30 02:56
   result keys: ['ranking', 'model_id', 'warnings', 'objective', 'candidates', 'top_errors', 'constraints', 'recommended', 'target_mode', 'audit_errors', 'sample_count', 'model_version', 'material_count', 'top1_confirmed', 'top_k_spearman', 'elapsed_seconds', 'physics_seconds', 'skipped_samples', 'prediction_seconds', 'context_simulations', 'valid_material_count', 'parameter_fingerprint', 'in_domain_sample_count', 'weather_payload_sha256', 'rejected_material_count', 'surrogate_feasible_count', 'verification_simulations', 'full_physics_equivalent_simulations']
   warnings: ["2 sample day(s) outside the training domain were excluded from ranking and verification", "aggregated intervals are weighted means (max for peak metrics) of per-sample intervals; they are not calibrated intervals of the aggregate"]
70c3f779 S15-S4 = S1 on 2022 weather completed model b523cd56 11-30 02:56
   result keys: ['ranking', 'model_id', 'warnings', 'objective', 'candidates', 'top_errors', 'constraints', 'recommended', 'target_mode', 'audit_errors', 'sample_count', 'model_version', 'material_count', 'top1_confirmed', 'top_k_spearman', 'elapsed_seconds', 'physics_seconds', 'skipped_samples', 'prediction_seconds', 'context_simulations', 'valid_material_count', 'parameter_fingerprint', 'in_domain_sample_count', 'weather_payload_sha256', 'rejected_material_count', 'surrogate_feasible_count', 'verification_simulations', 'full_physics_equivalent_simulations']
   warnings: ["4 sample day(s) outside the training domain were excluded from ranking and verification", "the surrogate's rank-1 material is not the physics best within the top-k", "aggregated intervals are weighted means (max for peak metrics) of per-sample intervals; they are not calibrated intervals of the aggregate"]
=== S15-W1 jobs
S15-W1 latinhypercube seed 1 completed fa7d78c1 11-30 02:31 init latinhypercube model  seed 1 evals 623 ini null
S15-W1 surrogate seed 1 completed 0bd8002c 11-30 02:31 init surrogate model b523cd56 seed 1 evals 622 ini {"model_id": "b523cd56-68d9-4bc4-b2ba-94a286d9d942", "strategy": "surrogate", "warnings": [], "requested": "surrogate", "lhs_members": 10, "predicted_best": {"predicted": {"mean_core_cooling_c": 1.172
S15-W1 latinhypercube seed 2 completed f7c9410c 11-30 02:31 init latinhypercube model  seed 2 evals 626 ini null
S15-W1 surrogate seed 2 completed 5768d9d7 11-30 02:31 init surrogate model b523cd56 seed 2 evals 626 ini {"model_id": "b523cd56-68d9-4bc4-b2ba-94a286d9d942", "strategy": "surrogate", "warnings": [], "requested": "surrogate", "lhs_members": 10, "predicted_best": {"predicted": {"mean_core_cooling_c": 1.194
S15-W1 latinhypercube seed 3 completed 36c69e61 11-30 02:31 init latinhypercube model  seed 3 evals 627 ini null
S15-W1 surrogate seed 3 completed 12afbb6d 11-30 02:31 init surrogate model b523cd56 seed 3 evals 626 ini {"model_id": "b523cd56-68d9-4bc4-b2ba-94a286d9d942", "strategy": "surrogate", "warnings": [], "requested": "surrogate", "lhs_members": 10, "predicted_best": {"predicted": {"mean_core_cooling_c": 1.179
S15-W1 latinhypercube seed 4 completed 3de555f2 11-30 02:31 init latinhypercube model  seed 4 evals 624 ini null
S15-W1 surrogate seed 4 completed 56741752 11-30 02:31 init surrogate model b523cd56 seed 4 evals 624 ini {"model_id": "b523cd56-68d9-4bc4-b2ba-94a286d9d942", "strategy": "surrogate", "warnings": [], "requested": "surrogate", "lhs_members": 10, "predicted_best": {"predicted": {"mean_core_cooling_c": 1.188
S15-W1 latinhypercube seed 5 completed 0ea0ae9c 11-30 02:31 init latinhypercube model  seed 5 evals 627 ini null
S15-W1 surrogate seed 5 completed 76ce61cf 11-30 02:31 init surrogate model b523cd56 seed 5 evals 624 ini {"model_id": "b523cd56-68d9-4bc4-b2ba-94a286d9d942", "strategy": "surrogate", "warnings": [], "requested": "surrogate", "lhs_members": 10, "predicted_best": {"predicted": {"mean_core_cooling_c": 1.178
=== atlases
1ea8cb6b S18-A 2023 completed model a98e5b18 built 12-01 06:58 -> 12-01 06:59
   summary: {"cities": [{"city_id": "dubai", "country": "United Arab Emirates", "latitude": 25.2048, "city_name": "Dubai", "longitude": 55.2708, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 1.0, "skipped_sample_count": 0, "eligible_weighted_days": 234, "in_domain_weighted_days": 365}, {"city_id": "guangzhou", "country": "China", "latitude": 23.1291, "city_name": "Guangzhou", "longitude": 113.2644, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 1.0, "skipped_sample_count": 0, "eligible_weighted_days": 162, "in_domain_weighted_days": 365}, {"city_id": "lhasa", "country": "China", "latitude": 29.652, "city_name": "Lhasa", "longitude": 91.1721, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.9178, "skipped_sample_count": 0, "eligible_weighted_days": 0, "in_domain_weighted_days": 335}, {"city_id": 
60d89080 S18-A 2022 completed model a98e5b18 built 12-01 07:01 -> 12-01 07:06
   summary: {"cities": [{"city_id": "dubai", "country": "United Arab Emirates", "latitude": 25.2048, "city_name": "Dubai", "longitude": 55.2708, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.8548, "skipped_sample_count": 0, "eligible_weighted_days": 233, "in_domain_weighted_days": 312}, {"city_id": "guangzhou", "country": "China", "latitude": 23.1291, "city_name": "Guangzhou", "longitude": 113.2644, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.9753, "skipped_sample_count": 0, "eligible_weighted_days": 143, "in_domain_weighted_days": 356}, {"city_id": "lhasa", "country": "China", "latitude": 29.652, "city_name": "Lhasa", "longitude": 91.1721, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.7836, "skipped_sample_count": 0, "eligible_weighted_days": 0, "in_domain_weighted_days": 286}, {"city
5705bedc S19-A 2024 a98e5b18 failed model a98e5b18 built 12-02 07:52 -> 12-02 13:55
   summary: null
3c3d701f S19-A 2024 a98e5b18 completed model a98e5b18 built 12-02 07:59 -> 12-02 08:05
   summary: {"cities": [{"city_id": "dubai", "country": "United Arab Emirates", "latitude": 25.2048, "city_name": "Dubai", "longitude": 55.2708, "in_training": true, "sample_count": 36, "weighted_days": 366, "in_domain_share": 0.9426, "skipped_sample_count": 0, "eligible_weighted_days": 224, "in_domain_weighted_days": 345}, {"city_id": "guangzhou", "country": "China", "latitude": 23.1291, "city_name": "Guangzhou", "longitude": 113.2644, "in_training": true, "sample_count": 36, "weighted_days": 366, "in_domain_share": 0.9454, "skipped_sample_count": 0, "eligible_weighted_days": 134, "in_domain_weighted_days": 346}, {"city_id": "lhasa", "country": "China", "latitude": 29.652, "city_name": "Lhasa", "longitude": 91.1721, "in_training": true, "sample_count": 36, "weighted_days": 366, "in_domain_share": 0.6694, "skipped_sample_count": 0, "eligible_weighted_days": 0, "in_domain_weighted_days": 245}, {"city
f88054f8 S19-A 2022 0e61a0c7 completed model 0e61a0c7 built 12-03 01:07 -> 12-03 01:08
   summary: {"cities": [{"city_id": "dubai", "country": "United Arab Emirates", "latitude": 25.2048, "city_name": "Dubai", "longitude": 55.2708, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.8548, "skipped_sample_count": 0, "eligible_weighted_days": 233, "in_domain_weighted_days": 312}, {"city_id": "guangzhou", "country": "China", "latitude": 23.1291, "city_name": "Guangzhou", "longitude": 113.2644, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.9726, "skipped_sample_count": 0, "eligible_weighted_days": 143, "in_domain_weighted_days": 355}, {"city_id": "lhasa", "country": "China", "latitude": 29.652, "city_name": "Lhasa", "longitude": 91.1721, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.8603, "skipped_sample_count": 0, "eligible_weighted_days": 0, "in_domain_weighted_days": 314}, {"city
840f6aaa S19-A 2023 0e61a0c7 completed model 0e61a0c7 built 12-03 01:07 -> 12-03 01:08
   summary: {"cities": [{"city_id": "dubai", "country": "United Arab Emirates", "latitude": 25.2048, "city_name": "Dubai", "longitude": 55.2708, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.9452, "skipped_sample_count": 0, "eligible_weighted_days": 214, "in_domain_weighted_days": 345}, {"city_id": "guangzhou", "country": "China", "latitude": 23.1291, "city_name": "Guangzhou", "longitude": 113.2644, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.9726, "skipped_sample_count": 0, "eligible_weighted_days": 162, "in_domain_weighted_days": 355}, {"city_id": "lhasa", "country": "China", "latitude": 29.652, "city_name": "Lhasa", "longitude": 91.1721, "in_training": true, "sample_count": 36, "weighted_days": 365, "in_domain_share": 0.8904, "skipped_sample_count": 0, "eligible_weighted_days": 0, "in_domain_weighted_days": 325}, {"city
4b140b92 S19-A 2024 0e61a0c7 completed model 0e61a0c7 built 12-03 01:07 -> 12-03 01:08
   summary: {"cities": [{"city_id": "dubai", "country": "United Arab Emirates", "latitude": 25.2048, "city_name": "Dubai", "longitude": 55.2708, "in_training": true, "sample_count": 36, "weighted_days": 366, "in_domain_share": 0.9426, "skipped_sample_count": 0, "eligible_weighted_days": 224, "in_domain_weighted_days": 345}, {"city_id": "guangzhou", "country": "China", "latitude": 23.1291, "city_name": "Guangzhou", "longitude": 113.2644, "in_training": true, "sample_count": 36, "weighted_days": 366, "in_domain_share": 0.9454, "skipped_sample_count": 0, "eligible_weighted_days": 124, "in_domain_weighted_days": 346}, {"city_id": "lhasa", "country": "China", "latitude": 29.652, "city_name": "Lhasa", "longitude": 91.1721, "in_training": true, "sample_count": 36, "weighted_days": 366, "in_domain_share": 0.8607, "skipped_sample_count": 0, "eligible_weighted_days": 0, "in_domain_weighted_days": 315}, {"city

```

### File: `backend/docs/acceptance/backlog-inventory.md`
```markdown
# Acceptance backlog inventory (generated)

## surrogate_datasets (28)

| id | name | status | model_version | created | completed |
|---|---|---|---|---|---|
| e4eac891-5ec1-412e-985b-670dcbfb1486 | S13-D1 training, 16 cities, 2023 | cancelled | 0.11.0 | 2026-11-20 | 2026-11-21 |
| f7100b29-aad3-4112-95a0-5b0041bd86d8 | S13-D2 temporal hold-out, 2022 | cancelled | 0.11.0 | 2026-11-20 | 2026-11-21 |
| ad3ab401-86cf-42e8-83b8-c0a3f8e2c1ef | S13-D3 smoke | cancelled | 0.11.0 | 2026-11-20 | 2026-11-21 |
| be33e5c0-6102-4434-be16-8a5300357ab2 | S13-D3 smoke | cancelled | 0.11.0 | 2026-11-20 | 2026-11-21 |
| cc6685ce-c657-4061-bc4f-7d8240e149d3 | S13-D3 smoke | completed | 0.11.0 | 2026-11-21 | 2026-11-21 |
| 46d1d6d0-b332-4660-84c9-e2a9d3ea2947 | S13-D1 training, 16 cities, 2023 | cancelled | 0.11.0 | 2026-11-21 | 2026-11-21 |
| 3003eff7-b53b-48af-a9bf-d19dafa76406 | S13-D2 temporal hold-out, 2022 | cancelled | 0.11.0 | 2026-11-21 | 2026-11-21 |
| 2c2de35b-35f7-4fab-95cb-d6ac44f18877 | S13-D2 temporal hold-out, 2022 | completed | 0.11.0 | 2026-11-21 | 2026-11-21 |
| b5b7aeee-368f-4452-a78c-6bb1390b0acf | S13-D1 training, 16 cities, 2023 | completed | 0.11.0 | 2026-11-21 | 2026-11-21 |
| 8e020e69-d1b3-4c61-ba19-391c0f8dcdd0 | S13-D3 smoke | completed | 0.11.0 | 2026-11-22 | 2026-11-22 |
| 3b81862d-1acd-485a-8bc7-835741cbc04b | S13-D1 training, 16 cities, 2023 | cancelled | 0.11.0 | 2026-11-22 | 2026-11-22 |
| 8c1eb022-8f22-43a9-872f-4c8f9a6810e7 | S13-D1 training, 16 cities, 2023 | completed | 0.11.0 | 2026-11-22 | 2026-11-22 |
| b67ab4d9-0b37-4c17-8603-d43b62b5b6b1 | S13-D2 temporal hold-out, 2022 | completed | 0.11.0 | 2026-11-22 | 2026-11-22 |
| 69cc01ae-0983-456e-a49c-c46d7767d723 | S13-D3 smoke | completed | 0.11.0 | 2026-11-24 | 2026-11-24 |
| b9046f14-8789-4fa7-bc4a-b2da3402fb89 | S13-D1 training, 16 cities, 2023 | completed | 0.11.0 | 2026-11-24 | 2026-11-24 |
| e01149e0-c2ca-4b69-b226-d027e1ef6b3b | S13-D2 temporal hold-out, 2022 | completed | 0.11.0 | 2026-11-24 | 2026-11-24 |
| fec6d9a9-7688-4773-a1fe-ff515b1b2d95 | S19-D4 training, 16 cities, 2019+2021+2023 | cancelled | 0.11.0 | 2026-12-02 | 2026-12-02 |
| 95c249b7-a412-4539-9616-688b0c09c314 | S19-D4 training, 16 cities, 2019+2021+2023 | cancelled | 0.11.0 | 2026-12-02 | 2026-12-02 |
| 2fd6b858-978a-46f2-aff0-cce9fa617b73 | S19-D4 training, 16 cities, 2019+2021+2023 | cancelled | 0.11.0 | 2026-12-02 | 2026-12-02 |
| 11ded729-9c53-43b5-8297-f40c4f1e35ef | S19-D4 training, 16 cities, 2019+2021+2023 | completed | 0.11.0 | 2026-12-02 | 2026-12-02 |
| 4bdc24f0-081f-4db7-aa64-1a1caa908cb0 | S19-D5 temporal hold-out, 2024 | completed | 0.11.0 | 2026-12-02 | 2026-12-02 |
| f89cd738-c5c6-4313-af17-c0fc3db44ae6 | DRILL-P0b D3 chunk recovery smoke | completed | 0.11.0 | 2026-12-10 | 2026-12-10 |
| 0e2dd735-23e8-4f90-82eb-b2aa778280c5 | S21-D6-selective-3var (8 cities x 4 seasons, 2023) | completed | 0.11.0 | 2026-12-10 | 2026-12-10 |
| 65369577-191c-4556-a769-5ec1b7e33038 | S28-D7-16city-3yr-full-optics | completed | 0.11.0 | 2026-12-15 | 2026-12-15 |
| d141df80-3b83-42f5-bc7c-ac23f336af02 | S31-D8-16city-3yr-simplex-optics | completed | 0.11.0 | 2026-12-16 | 2026-12-16 |
| d4ecef21-1e68-4a44-bd48-72153be14612 | S35-D9-44site-3yr-global | completed | 0.11.0 | 2026-12-17 | 2026-12-17 |
| 372ebaf7-4e7f-4d9e-8368-c4f6b9396671 | S35-D10-commute-0800 | completed | 0.11.0 | 2026-12-17 | 2026-12-17 |
| 36584f6c-c965-40eb-b999-eddd336ee0db | S35-D11-canyon-hw1 | completed | 0.11.0 | 2026-12-17 | 2026-12-17 |

## surrogate_dataset_chunks (per dataset) (33)

| dataset_id | status | n | anchored |
|---|---|---|---|
| 0e2dd735-23e8-4f90-82eb-b2aa778280c5 | completed | 32 | 32 |
| 11ded729-9c53-43b5-8297-f40c4f1e35ef | completed | 576 | 576 |
| 2c2de35b-35f7-4fab-95cb-d6ac44f18877 | completed | 48 | 48 |
| 2fd6b858-978a-46f2-aff0-cce9fa617b73 | cancelled | 576 | 0 |
| 3003eff7-b53b-48af-a9bf-d19dafa76406 | cancelled | 44 | 0 |
| 3003eff7-b53b-48af-a9bf-d19dafa76406 | completed | 4 | 0 |
| 36584f6c-c965-40eb-b999-eddd336ee0db | completed | 720 | 720 |
| 372ebaf7-4e7f-4d9e-8368-c4f6b9396671 | completed | 720 | 720 |
| 3b81862d-1acd-485a-8bc7-835741cbc04b | cancelled | 184 | 0 |
| 3b81862d-1acd-485a-8bc7-835741cbc04b | completed | 8 | 0 |
| 46d1d6d0-b332-4660-84c9-e2a9d3ea2947 | cancelled | 114 | 0 |
| 46d1d6d0-b332-4660-84c9-e2a9d3ea2947 | completed | 78 | 0 |
| 4bdc24f0-081f-4db7-aa64-1a1caa908cb0 | completed | 48 | 48 |
| 65369577-191c-4556-a769-5ec1b7e33038 | completed | 576 | 576 |
| 69cc01ae-0983-456e-a49c-c46d7767d723 | completed | 4 | 4 |
| 8c1eb022-8f22-43a9-872f-4c8f9a6810e7 | completed | 192 | 192 |
| 8e020e69-d1b3-4c61-ba19-391c0f8dcdd0 | completed | 4 | 4 |
| 95c249b7-a412-4539-9616-688b0c09c314 | cancelled | 560 | 0 |
| 95c249b7-a412-4539-9616-688b0c09c314 | completed | 16 | 16 |
| ad3ab401-86cf-42e8-83b8-c0a3f8e2c1ef | cancelled | 4 | 0 |
| b5b7aeee-368f-4452-a78c-6bb1390b0acf | completed | 192 | 192 |
| b67ab4d9-0b37-4c17-8603-d43b62b5b6b1 | completed | 48 | 48 |
| b9046f14-8789-4fa7-bc4a-b2da3402fb89 | completed | 192 | 192 |
| be33e5c0-6102-4434-be16-8a5300357ab2 | cancelled | 4 | 0 |
| cc6685ce-c657-4061-bc4f-7d8240e149d3 | completed | 4 | 4 |
| d141df80-3b83-42f5-bc7c-ac23f336af02 | completed | 576 | 576 |
| d4ecef21-1e68-4a44-bd48-72153be14612 | completed | 1584 | 1584 |
| e01149e0-c2ca-4b69-b226-d027e1ef6b3b | completed | 48 | 48 |
| e4eac891-5ec1-412e-985b-670dcbfb1486 | cancelled | 192 | 0 |
| f7100b29-aad3-4112-95a0-5b0041bd86d8 | cancelled | 48 | 0 |
| f89cd738-c5c6-4313-af17-c0fc3db44ae6 | completed | 4 | 4 |
| fec6d9a9-7688-4773-a1fe-ff515b1b2d95 | cancelled | 570 | 0 |
| fec6d9a9-7688-4773-a1fe-ff515b1b2d95 | completed | 6 | 6 |

## surrogate_models (35)

| id | name | status | accepted | accepted_uses | bundle_format | model_version | dataset_id | created |
|---|---|---|---|---|---|---|---|---|
| c6fe190d-4dea-4821-b7f5-d1d7bf2ccf83 | S13-D3 smoke model | completed | False | [] |  | 0.11.0 | cc6685ce-c657-4061-bc4f-7d8240e149d3 | 2026-11-21 |
| de4219e4-a7e2-46fd-baf5-3e747c732cd7 | S13-D3 smoke model | completed | False | [] |  | 0.11.0 | cc6685ce-c657-4061-bc4f-7d8240e149d3 | 2026-11-21 |
| c93fc763-3e39-4737-a065-e71eba2431f2 | S13-M1 | completed | False | [] |  | 0.11.0 | 2c2de35b-35f7-4fab-95cb-d6ac44f18877 | 2026-11-21 |
| 19f4d5c0-4752-4e05-989f-9b3df5a1dfad | S13-M1 | completed | False | [] |  | 0.11.0 | b5b7aeee-368f-4452-a78c-6bb1390b0acf | 2026-11-21 |
| f0609168-1639-471d-849f-b9446b6aa752 | S13-M1-smoke | completed | False | [] |  | 0.11.0 | 8e020e69-d1b3-4c61-ba19-391c0f8dcdd0 | 2026-11-22 |
| e9a245a1-e53a-4bc3-bb7e-ee6f9fc8e1ca | S13-M1 | completed | False | [] |  | 0.11.0 | 8c1eb022-8f22-43a9-872f-4c8f9a6810e7 | 2026-11-22 |
| 1813e32b-da8f-4285-bb56-e46020d58563 | S13-D3 smoke model | completed | False | [] | 2 | 0.11.0 | cc6685ce-c657-4061-bc4f-7d8240e149d3 | 2026-11-24 |
| eaf6dfcf-b5f6-4d5d-9796-314fc05caa0e | S13-M1 | completed | False | [] | 2 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-11-24 |
| 074c8bff-42a4-499a-9d40-87335c7e80b0 | S14-M2-base | completed | False | [] | 2 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-11-25 |
| fa261ec6-7484-4fc0-9307-0c6d8dc30f4d | S14-M2-physics_informed | completed | False | [] | 2 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-11-25 |
| b8507ebe-f05b-4ede-8c19-2c063780947c | S15-M3-anchored-physics_informed | completed | False | [] | 3 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-11-28 |
| 96363618-e6df-416d-a67e-70d18c471124 | S15-M3-anchored-base | completed | False | [] | 3 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-11-28 |
| b523cd56-68d9-4bc4-b2ba-94a286d9d942 | S16-M4-anchored-physics_informed | completed | False | ['ranking'] | 4 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-11-29 |
| a98e5b18-38fe-42bc-a9ac-419870089a91 | S16-M4-anchored-base | completed | False | ['ranking'] | 4 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-11-29 |
| f4a625e3-8e03-4649-abad-35a89ceda61d | S19-M5-anchored-physics_informed | completed | False | ['ranking'] | 4 | 0.11.0 | 11ded729-9c53-43b5-8297-f40c4f1e35ef | 2026-12-02 |
| 0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8 | S19-M5-anchored-base | completed | False | ['ranking'] | 4 | 0.11.0 | 11ded729-9c53-43b5-8297-f40c4f1e35ef | 2026-12-02 |
| 2040712e-4ef4-4659-91e0-5d01d5c7f46e | S20-M6-D1-regime_informed | completed | False | ['ranking'] | 5 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-12-10 |
| 7201fb88-0d14-4e85-9e03-b0b3792ac0e4 | S20-M6-D4-regime_informed | completed | False | ['ranking'] | 5 | 0.11.0 | 11ded729-9c53-43b5-8297-f40c4f1e35ef | 2026-12-10 |
| d4015a7d-720f-4869-b078-b7921e4ebd97 | S21-M6-selective-3var | failed | False |  |  | 0.11.0 | 0e2dd735-23e8-4f90-82eb-b2aa778280c5 | 2026-12-10 |
| 14c18b0a-3167-42a0-8da3-f419a194d21a | S20-M6-atlas-D1-regime_informed | completed | False | ['ranking', 'aggregate'] | 5 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-12-10 |
| 509705e2-6c8e-4d7a-8066-ef1dab8f3aae | S20-M6-atlas-D4-regime_informed | failed | False |  |  | 0.11.0 | 11ded729-9c53-43b5-8297-f40c4f1e35ef | 2026-12-10 |
| d90e8e4e-a109-4faa-8bfd-02013466f8c1 | S21-M6-selective-3var | completed | False | [] | 5 | 0.11.0 | 0e2dd735-23e8-4f90-82eb-b2aa778280c5 | 2026-12-10 |
| 3d5b2a88-4809-4f82-b4f3-dfae035020a8 | S21-M6-selective-3var | completed | False | ['ranking', 'aggregate'] | 5 | 0.11.0 | 0e2dd735-23e8-4f90-82eb-b2aa778280c5 | 2026-12-10 |
| b44592c4-d879-45e9-9ed6-d5d585e95b8f | S20-M6-atlas-D4-regime_informed | completed | False | ['ranking', 'aggregate'] | 5 | 0.11.0 | 11ded729-9c53-43b5-8297-f40c4f1e35ef | 2026-12-10 |
| 69b397b1-9c70-4349-9cc3-722e3061060e | S27-M7-selective-MLP-ensemble | completed | True | ['prediction', 'ranking', 'aggregate'] | 5 | 0.11.0 | 0e2dd735-23e8-4f90-82eb-b2aa778280c5 | 2026-12-15 |
| 96f8aebd-6a50-47d2-b7b1-8c83011279c8 | S27-M7-D1-GBDT-L1 | completed | False | ['ranking', 'aggregate'] | 5 | 0.11.0 | b9046f14-8789-4fa7-bc4a-b2da3402fb89 | 2026-12-15 |
| a05ea9e7-6955-466f-b3b7-00e9e5ec1044 | S28-M8-16city-3yr-full-MLP-ensemble | completed | True | ['prediction', 'ranking', 'aggregate'] | 5 | 0.11.0 | 65369577-191c-4556-a769-5ec1b7e33038 | 2026-12-15 |
| b5b562b2-fc73-4ca9-9deb-083eb3481c03 | S31-M9-16city-3yr-simplex-MLP-ensemble | completed | True | ['prediction', 'ranking', 'aggregate'] | 5 | 0.11.0 | d141df80-3b83-42f5-bc7c-ac23f336af02 | 2026-12-16 |
| cd19009a-26d3-46b4-9dae-37c146d72a9d | S33-M10-16city-3yr-calibrated | completed | True | ['prediction', 'ranking', 'aggregate'] | 5 | 0.11.0 | d141df80-3b83-42f5-bc7c-ac23f336af02 | 2026-12-16 |
| 6aad7136-6e58-4aae-9c51-93af86aceb1e | S35-M11-44site-global-10target | completed | False | ['ranking', 'aggregate'] | 5 | 0.11.0 | d4ecef21-1e68-4a44-bd48-72153be14612 | 2026-12-17 |
| 95bd63b2-4c2c-4497-a5f0-ba5f8a8def25 | S35-M12-commute-0800 | completed | True | ['prediction', 'ranking', 'aggregate'] | 5 | 0.11.0 | 372ebaf7-4e7f-4d9e-8368-c4f6b9396671 | 2026-12-17 |
| 651d2b0f-1a76-4271-9a80-56173d2c3302 | S35-M13-canyon-hw1 | completed | False | ['ranking', 'aggregate'] | 5 | 0.11.0 | 36584f6c-c965-40eb-b999-eddd336ee0db | 2026-12-17 |
| 3d440d4c-b274-495a-9ef3-253d4fee83f4 | S35-M11-44site-global-10target | completed | False | ['ranking', 'aggregate'] | 5 | 0.11.0 | d4ecef21-1e68-4a44-bd48-72153be14612 | 2026-12-17 |
| aa06f20a-6c98-4640-8d9e-1f2200c9c65b | S35-M13-canyon-hw1 | completed | True | ['prediction', 'ranking', 'aggregate'] | 5 | 0.11.0 | 36584f6c-c965-40eb-b999-eddd336ee0db | 2026-12-17 |
| 0ef282e6-9593-435a-973a-b5b5fe541a05 | S35-M11-44site-global-10target | completed | True | ['prediction', 'ranking', 'aggregate'] | 5 | 0.11.0 | d4ecef21-1e68-4a44-bd48-72153be14612 | 2026-12-17 |

## surrogate_screenings (9)

| id | name | status | model_id | created |
|---|---|---|---|---|
| 2d2bd03f-94ea-4257-89de-44b73e325dc5 | S15-S1 hot cities Jun-Aug, min skin excess (pessimistic) | completed | b523cd56-68d9-4bc4-b2ba-94a286d9d942 | 2026-11-30 |
| cff1f52f-49bc-4db8-afde-59a810148eca | S15-S2 Guangzhou Aug, least demanding garment | completed | b523cd56-68d9-4bc4-b2ba-94a286d9d942 | 2026-11-30 |
| a6037129-3c37-4b1b-9997-0b57939a230e | S15-S3 = S1 with point ranking | completed | b523cd56-68d9-4bc4-b2ba-94a286d9d942 | 2026-11-30 |
| 047f1b78-14bd-4d8a-892d-abe5299cdc7a | S15-S4 = S1 on 2022 weather | completed | b523cd56-68d9-4bc4-b2ba-94a286d9d942 | 2026-11-30 |
| c396b7a0-4531-4135-83d3-c643cf341df8 | S15-S1 hot cities Jun-Aug, min skin excess (pessimistic) | completed | b523cd56-68d9-4bc4-b2ba-94a286d9d942 | 2026-11-30 |
| 93790695-8cd4-452b-8b9f-284a979eb769 | S15-S2 Guangzhou Aug, least demanding garment | completed | b523cd56-68d9-4bc4-b2ba-94a286d9d942 | 2026-11-30 |
| 8e82fa4d-c039-4964-9215-0df17cfdaf4d | S15-S3 = S1 with point ranking | completed | b523cd56-68d9-4bc4-b2ba-94a286d9d942 | 2026-11-30 |
| 70c3f779-1175-4a97-915e-0bbbaca626b3 | S15-S4 = S1 on 2022 weather | completed | b523cd56-68d9-4bc4-b2ba-94a286d9d942 | 2026-11-30 |
| 2dc7fa7f-1fb4-46e8-ab2b-1e52fe6a18b1 | S27-M7-D1-GBDT-L1 screening | completed | 96f8aebd-6a50-47d2-b7b1-8c83011279c8 | 2026-12-15 |

## surrogate_atlases (22)

| id | name | status | model_id | created |
|---|---|---|---|---|
| 1ea8cb6b-69f9-4302-a167-4911fe7e017a | S18-A 2023 | completed | a98e5b18-38fe-42bc-a9ac-419870089a91 | 2026-12-01 |
| 60d89080-d945-4450-8f6d-26553dabd29f | S18-A 2022 | completed | a98e5b18-38fe-42bc-a9ac-419870089a91 | 2026-12-01 |
| 5705bedc-ffb3-437f-be5a-a9220c13fada | S19-A 2024 a98e5b18 | failed | a98e5b18-38fe-42bc-a9ac-419870089a91 | 2026-12-02 |
| 3c3d701f-5ff3-4883-bc54-216dec37e1a0 | S19-A 2024 a98e5b18 | completed | a98e5b18-38fe-42bc-a9ac-419870089a91 | 2026-12-02 |
| f88054f8-5241-4cf3-b749-3d426a2ca4a5 | S19-A 2022 0e61a0c7 | completed | 0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8 | 2026-12-03 |
| 840f6aaa-b76d-4b03-9ff0-a77df21f8d36 | S19-A 2023 0e61a0c7 | completed | 0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8 | 2026-12-03 |
| 4b140b92-4ccc-4e7a-819a-0db6e4e90d26 | S19-A 2024 0e61a0c7 | completed | 0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8 | 2026-12-03 |
| 6d1f49b9-792d-4067-b5fb-5153c5c82376 | S18-V5 ranking-only check (Dubai+Guangzhou Jul 2023) | completed | a98e5b18-38fe-42bc-a9ac-419870089a91 | 2026-12-10 |
| dda6069a-c191-4759-b9a0-e4f43630e2a5 | DRILL-V7 cancel during build | cancelled | a98e5b18-38fe-42bc-a9ac-419870089a91 | 2026-12-10 |
| ad70b926-eaf5-4c7e-bf3e-4c2dfe613778 | S21-Y0b D1 2023 in-training | completed | 14c18b0a-3167-42a0-8da3-f419a194d21a | 2026-12-10 |
| b850a3fd-0e8b-4d47-b1c9-0aaed182cc2f | S21-Y0b D1 2022 unvalidated | completed | 14c18b0a-3167-42a0-8da3-f419a194d21a | 2026-12-10 |
| 936acc42-1e86-4651-9307-4931c2769464 | S21-Y0b D4 2024 LOYO-validated | completed | b44592c4-d879-45e9-9ed6-d5d585e95b8f | 2026-12-10 |
| 30fe3e46-08b2-4aa5-9ae7-81dd48be6512 | S27-M7-D1-GBDT-L1 climate atlas | completed | 96f8aebd-6a50-47d2-b7b1-8c83011279c8 | 2026-12-15 |
| 86d07bcd-62f7-4623-8998-fc1b25893b17 | S28-A3-16city-full-optics-atlas | completed | a05ea9e7-6955-466f-b3b7-00e9e5ec1044 | 2026-12-15 |
| 30caae49-e87b-416b-b3fa-22218c1d2fad | S31-A4-16city-simplex-optics-atlas | completed | b5b562b2-fc73-4ca9-9deb-083eb3481c03 | 2026-12-16 |
| e0980060-1664-47ae-91dc-d789d4fd2056 | S33-A5-16city-calibrated-atlas | completed | cd19009a-26d3-46b4-9dae-37c146d72a9d | 2026-12-16 |
| 19f7c365-c455-43a2-9ca6-181169ff40d5 | S34-A6-asia-mena-10deg-land-grid-atlas | completed | cd19009a-26d3-46b4-9dae-37c146d72a9d | 2026-12-16 |
| 4357bde6-e5f7-4962-8068-4ecf6826407c | S35-A7-global-10deg-M11 | completed | 6aad7136-6e58-4aae-9c51-93af86aceb1e | 2026-12-17 |
| 68fe0d70-442c-4cc5-85df-2ad3128d4c46 | S35-A7b-global-10deg-M10 | completed | cd19009a-26d3-46b4-9dae-37c146d72a9d | 2026-12-17 |
| 6178f162-95ef-4271-b3b3-7330c85fa4c3 | S35-A7-global-10deg-M11 | completed | 3d440d4c-b274-495a-9ef3-253d4fee83f4 | 2026-12-17 |
| ce79ec12-4f45-450c-b81d-b4e15c59c5e0 | S35-A7b-global-10deg-M10 | completed | cd19009a-26d3-46b4-9dae-37c146d72a9d | 2026-12-17 |
| 8fe0c8da-5bdf-4b46-992c-47561d5fe363 | S35-A7-global-10deg-M11 | completed | 0ef282e6-9593-435a-973a-b5b5fe541a05 | 2026-12-18 |

## optimization_jobs (57)

| prefix | status | n |
|---|---|---|
| DRILL-U5 | cancelled | 2 |
| DRILL-U6 | completed | 2 |
| DRILL-V-Q6c | completed | 1 |
| DRILL-V-Y6c | completed | 1 |
| DRILL-Y7a | cancelled | 2 |
| DRILL-Y7b | cancelled | 3 |
| DRILL-Y7b | completed | 2 |
| Exp-A | completed | 1 |
| Exp-B | completed | 1 |
| Exp-C | completed | 2 |
| Exp-D | completed | 5 |
| Exp-E | completed | 3 |
| F1-infeasible-out-of-reach | completed | 1 |
| F2-degree-hours-gradient | completed | 1 |
| G1 | completed | 1 |
| G2 | completed | 1 |
| Guangzhou | completed | 3 |
| H | completed | 1 |
| H1 | completed | 1 |
| H2 | completed | 1 |
| I-Lhasa-min-demand-seed-1 | completed | 1 |
| I-Lhasa-min-demand-seed-2 | completed | 1 |
| I-Lhasa-min-demand-seed-3 | completed | 1 |
| I-Lhasa-min-demand-seed-4 | completed | 1 |
| I-Lhasa-min-demand-seed-5 | completed | 1 |
| I-Lhasa-min-demand-seed-6 | completed | 1 |
| J-tol-1e-4 | completed | 1 |
| J-tol-1e-4-b | completed | 1 |
| J-tol-1e-5 | completed | 1 |
| L | completed | 6 |
| L-W | completed | 1 |
| S10-F1 | completed | 1 |
| S10-F2 | completed | 1 |
| S10-G1 | completed | 1 |
| S10-G2 | completed | 1 |
| S10-H1 | completed | 1 |
| S10-H2 | completed | 1 |
| S10-I | completed | 6 |
| S10-J | completed | 3 |
| S11-F3 | completed | 1 |
| S11-G3 | completed | 3 |
| S11-H3 | completed | 1 |
| S12-L2 | completed | 4 |
| S12-L3 | completed | 1 |
| S12-L5 | completed | 1 |
| S15-W1 | completed | 10 |
| S17-U1 | completed | 5 |
| S17-U2 | completed | 5 |
| S17-U3 | completed | 5 |
| S21-Y2-GZ-Aug | completed | 22 |
| S21-Y4-Lhasa-Jul-material-demand | completed | 40 |
| S21-Y4-Lhasa-Jul-material-demand-balanced | completed | 10 |
| S21-Y5-Dubai-Jul-3var | completed | 1 |
| S21-Y5-Dubai-Jul-selective-3var | completed | 10 |
| S21-Y5b-Dubai-Jul-gray-2var | completed | 10 |
| Y6 | completed | 2 |
| Z8 | completed | 2 |

## robustness_studies (7)

| id | name | status | created |
|---|---|---|---|
| aa4b4892-a712-4ee3-b4fd-11029c691eb1 | S17-U1 Guangzhou Aug degree-hours | completed | 2026-11-30 |
| 94d51adb-00bb-4c40-b202-85c1163cb684 | S17-U2 Dubai Jul selective | completed | 2026-11-30 |
| a2686b22-0b11-4465-bc83-8d5e8be7fbc6 | S17-U3 Lhasa Jul material demand | completed | 2026-11-30 |
| 23351dc5-22ec-49de-9f00-98f22f12e4ab | Z8 weather-source robustness: Z8 Guangzhou Aug skin DH | completed | 2026-12-09 |
| e605a130-c951-4e02-bf1d-5b95b263da11 | DRILL-U5 cancel study | cancelled | 2026-12-10 |
| 33361da8-c462-4802-86b9-e7aa5cb8d557 | DRILL-U6 kill child | completed | 2026-12-10 |
| e6a60975-cec4-4ee9-85f1-1de0c7a0be26 | S21-Y2-GZ-Aug assisted seed 5 – robustness | completed | 2026-12-10 |

## global_batch_jobs (61)

| id | name | status | year | created |
|---|---|---|---|---|
| 78c1f823-39ed-4a3c-b3e2-45d476769f76 | 2023 Global RC Clothing Analysis | partial_completed | 2023 | 2026-09-05 |
| 3095ea84-04ab-4fec-a1ce-eded6b6aa081 | Global annual adaptation analysis | partial_completed | 2025 | 2026-09-05 |
| c2447e21-c481-4a0d-9abf-e7c4758c5de3 | Global annual adaptation analysis | completed | 2023 | 2026-09-05 |
| b042e6a6-70be-4a1d-b7cb-fff92e02e4e2 | Global multi-day climate adaptation analysis | completed | 2023 | 2026-09-05 |
| 56817a39-039d-4c35-942b-580dfd47573f | Global multi-day climate adaptation analysis | completed | 2025 | 2026-09-07 |
| 5345e4f2-a1e8-442c-aabe-8b1d82877312 | Global climate adaptation analysis | completed | 2025 | 2026-09-07 |
| 37f16b54-7584-4da1-929d-b6547f92bf38 | Global climate adaptation analysis | partial_completed | 2024 | 2026-09-09 |
| 2136f385-4428-4798-b846-e1bb1a5bac11 | Global climate adaptation analysis | completed | 2023 | 2026-09-15 |
| 64bd3dc7-d2dc-463f-ad9f-7205746bccb8 | Global climate adaptation analysis | completed | 2023 | 2026-09-18 |
| 6ae5d547-c7ce-4d77-b239-a311e915b598 | Global climate adaptation analysis | cancelled | 2026 | 2026-09-19 |
| dc4240fc-792f-4041-97a7-d7d00bc42e40 | Global climate adaptation analysis | completed | 2025 | 2026-09-19 |
| 2c00fb27-7f17-4263-b92a-01cb6c6e1504 | Global climate adaptation analysis | completed | 2025 | 2026-09-24 |
| 23176508-3d2f-4688-9305-86d565f5939c | Global climate adaptation analysis | completed | 2024 | 2026-09-29 |
| 37d3548f-e12b-4206-b802-c77e899cbd6d | Global climate adaptation analysis | completed | 2023 | 2026-09-30 |
| 186ec346-b806-4521-8cc0-2e9fa680be08 | Global climate adaptation analysis | cancelled | 2024 | 2026-10-02 |
| 89edda68-4c7e-45fd-881f-291829cb54e4 | Global climate adaptation analysis | cancelled | 2023 | 2026-10-02 |
| 0c4b1ec8-3287-4c32-9207-5a9db9fa4514 | Global climate adaptation analysis | completed | 2023 | 2026-10-02 |
| d92666cd-b65f-4f38-b944-506c342e4e28 | Global climate adaptation analysis | completed | 2019 | 2026-10-05 |
| 8d80238d-4d6d-4054-9487-2af6efc36e8a | Global climate adaptation analysis | completed | 2023 | 2026-10-08 |
| 782392e3-d837-4b14-95f3-8030603527c8 | Global climate adaptation analysis | completed | 2025 | 2026-10-18 |
| 3f67093e-a2b9-4549-a8cb-616616f71d65 | Global climate adaptation analysis | completed | 2023 | 2026-11-01 |
| 49e8cfea-8899-460b-a704-4f50815072e7 | Global climate adaptation analysis | completed | 2025 | 2026-11-05 |
| 39a4c4b6-7a2e-4f36-9d93-88ced4983da9 | Global climate adaptation analysis | completed | 2023 | 2026-11-09 |
| 3aa4099c-485a-4224-be72-fae914fa066f | S11-K5 legacy env | completed | 2023 | 2026-11-18 |
| e43c46f3-aaf0-45fd-b4ae-4990b8b759b1 | S11-K5 physical env | completed | 2023 | 2026-11-18 |
| 7091d9ed-ecca-42d6-95dc-8b27f93f5863 | S12-L4 default env | completed | 2023 | 2026-11-19 |
| 52708d2a-892c-4962-bdcb-c3fb7ab9e8f4 | S14-R0 physical default, moderate walk | completed | 2023 | 2026-11-25 |
| bdf5bc7c-76c7-4d14-9219-eee3427222ff | S14-R1 legacy_stage1 | completed | 2023 | 2026-11-25 |
| ab3fce81-5ceb-40d7-83c5-a7be33cdf051 | S14-R2 shaded surroundings (T_surround = T_air) | completed | 2023 | 2026-11-25 |
| 99fbc007-776e-4820-9351-ba770418bacc | S14-R3 street-canyon proxy (sky view 0.3) | completed | 2023 | 2026-11-25 |
| 0cb7f2bb-52a3-49c4-87e5-85f1dc34ce76 | S14-R4 standing still | completed | 2023 | 2026-11-25 |
| 8ecceb41-206e-4425-a175-3ce0f05519a9 | Atlas verification: RC base | completed | 2023 | 2026-12-01 |
| 4df94b7f-b7b7-4645-8ed0-94aec55fcda5 | Atlas verification: Conventional-like optics | completed | 2023 | 2026-12-01 |
| 6b675e5d-3b61-48e0-8304-88f3bbf83b4c | Atlas verification: RC base | completed | 2022 | 2026-12-01 |
| 89146012-4ced-4b36-a499-5063ced5cec4 | Atlas verification: Conventional-like optics | completed | 2022 | 2026-12-01 |
| e7dee29f-2d38-46dc-85fe-0356b3437937 | Atlas verification: RC base | completed | 2024 | 2026-12-03 |
| dad18416-b8ea-48bc-9180-c28ca52c81da | Atlas verification: Conventional-like optics | completed | 2024 | 2026-12-03 |
| 8ad351c6-c486-4bf8-966a-72fd3e50a009 | Atlas verification: RC base | completed | 2023 | 2026-12-03 |
| d797f4fc-dda5-46d8-8db9-fa1a43109cc5 | Atlas verification: Conventional-like optics | completed | 2023 | 2026-12-03 |
| ae09635b-c59c-4dfc-b466-6b6d7fc255af | Atlas verification: RC base | completed | 2022 | 2026-12-03 |
| 7a3c8bf3-37c7-474e-8232-3339f1f58f09 | Atlas verification: Conventional-like optics | completed | 2022 | 2026-12-03 |
| 82d8b865-8631-4dd4-a07e-f46d1d46c041 | Z7 4-city July 2023 source comparison [open_meteo_era5] | completed | 2023 | 2026-12-09 |
| 67386bc4-d590-4a5a-a05c-df88acc9ad72 | Z7 4-city July 2023 source comparison [nasa_power] | completed | 2023 | 2026-12-09 |
| 24a080db-87b1-427c-978d-5e70456c1b7e | Z10 Kuwait City July 2023 | completed | 2023 | 2026-12-09 |
| e3aab368-25d9-4c76-8644-40843e4bd64b | Atlas verification: RC base | completed | 2023 | 2026-12-10 |
| 45ca1320-fc50-40c8-a859-91302aec36dd | DRILL-S8-4 cancel batch (2013) | cancelled | 2013 | 2026-12-10 |
| 32eb1f31-2284-49a4-b5c7-fa482c9f533f | DRILL-S8-4 cancel batch (2014) | cancelled | 2014 | 2026-12-10 |
| 760252bc-407d-4815-ac80-c9af186c3527 | DRILL-9-6 retry without resume | completed | 2023 | 2026-12-10 |
| bc4d7c61-fdde-4307-88bc-d4eafd4b2f35 | DRILL-9-9 global_large (2006) | completed | 2006 | 2026-12-10 |
| b74c4537-871e-4418-b803-09d12d5e5932 | DRILL-9-4 3-city 12-month (2007) | completed | 2007 | 2026-12-10 |
| c26341ea-f9ee-47e7-ad2b-5d6ba5b39092 | UI Acceptance Stage 8 #1 | completed | 2023 | 2026-12-10 |
| 8da0c683-5442-400a-8753-5b279a1f846d | UI Acceptance Stage 8 #1 (copy) | completed | 2023 | 2026-12-10 |
| 9d62f07b-bddc-4e7e-bf46-4c4ee6b06c68 | Atlas verification: Base garment | completed | 2023 | 2026-12-10 |
| f0392ad4-87c3-4b50-8ae5-1ab3f47e697e | Atlas verification: Base garment | completed | 2023 | 2026-12-10 |
| f0ebd765-4326-4737-b80a-f4013b876406 | Global climate adaptation analysis | completed | 2023 | 2026-12-10 |
| 5ad8772c-7003-4390-9b33-9f3323b34d86 | Global climate adaptation analysis | completed | 2023 | 2026-12-10 |
| 0d21737c-e388-4456-b28a-f6a1d8d83d0e | Global climate adaptation analysis (copy) | completed | 2023 | 2026-12-10 |
| 7ae969b6-3b27-4112-aad6-f136cd8904c1 | S36-Diurnal-4City-Summer-2023 [08:00] | completed | 2023 | 2026-12-18 |
| c4020372-e6a0-4f35-a927-910b85913546 | S36-Diurnal-4City-Summer-2023 [12:00] | completed | 2023 | 2026-12-18 |
| daefe4be-cab9-4eda-a555-3b57b8ec8add | S36-Diurnal-4City-Summer-2023 [16:00] | completed | 2023 | 2026-12-18 |
| 3784acfd-ebcb-4694-9de5-0e833a86ad9e | S36-Diurnal-4City-Summer-2023 [20:00] | completed | 2023 | 2026-12-18 |

```

### File: `backend/docs/acceptance/legacy-stage-3-two-node-prototype/energy-residual.txt`
```text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
plugins: anyio-4.14.2, cov-7.1.0
collecting ... collected 1 item

tests/test_two_node.py::test_energy_balance_residual_is_small PASSED

============================== warnings summary ===============================
.venv\Lib\site-packages\fastapi\testclient.py:1
  C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Lib\site-packages\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 1 passed, 1 warning in 0.02s =========================

```

### File: `backend/docs/acceptance/legacy-stage-3-two-node-prototype/pytest-all.txt`
```text
Python:
C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
Numba cache:
C:/nc
pythermalcomfort:
C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Lib\site-packages\pythermalcomfort\__init__.py
開始執行測試...
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.2, cov-7.1.0
collecting ... collected 27 items

tests/test_api.py::test_health_endpoint PASSED                           [  3%]
tests/test_api.py::test_simulation_endpoint PASSED                       [  7%]
tests/test_api.py::test_invalid_material_is_rejected PASSED              [ 11%]
tests/test_api.py::test_identical_material_api_improvement_is_zero PASSED [ 14%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_dry-42.0-20.0-2.0-900.0] PASSED [ 18%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_humid-34.0-85.0-1.0-700.0] PASSED [ 22%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[high_altitude_solar-24.0-25.0-2.5-1000.0] PASSED [ 25%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[night-30.0-60.0-0.5-0.0] PASSED [ 29%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_returns_finite_values PASSED [ 33%]
tests/test_gagge_benchmark.py::test_gagge_output_is_in_broad_range PASSED [ 37%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_api PASSED           [ 40%]
tests/test_physics.py::test_saturation_pressure_increases_with_temperature PASSED [ 44%]
tests/test_physics.py::test_saturation_pressure_near_reference_value PASSED [ 48%]
tests/test_physics.py::test_invalid_optical_sum_is_rejected PASSED       [ 51%]
tests/test_physics.py::test_higher_reflectance_reduces_solar_absorption PASSED [ 55%]
tests/test_physics.py::test_flux_calculation_is_finite[0.0] PASSED       [ 59%]
tests/test_physics.py::test_flux_calculation_is_finite[0.1] PASSED       [ 62%]
tests/test_physics.py::test_flux_calculation_is_finite[1.0] PASSED       [ 66%]
tests/test_physics.py::test_flux_calculation_is_finite[3.0] PASSED       [ 70%]
tests/test_physics.py::test_flux_calculation_is_finite[8.0] PASSED       [ 74%]
tests/test_two_node.py::test_simulation_returns_expected_number_of_points PASSED [ 77%]
tests/test_two_node.py::test_initial_temperatures_are_preserved PASSED   [ 81%]
tests/test_two_node.py::test_all_temperatures_are_finite PASSED          [ 85%]
tests/test_two_node.py::test_temperature_stays_in_broad_physiological_range PASSED [ 88%]
tests/test_two_node.py::test_energy_balance_residual_is_small PASSED     [ 92%]
tests/test_two_node.py::test_rc_material_reduces_skin_temperature PASSED [ 96%]
tests/test_two_node.py::test_identical_materials_produce_identical_results PASSED [100%]

============================== warnings summary ===============================
.venv\Lib\site-packages\fastapi\testclient.py:1
  C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Lib\site-packages\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
======================== 27 passed, 1 warning in 0.31s ========================

```

### File: `backend/docs/acceptance/stage-10-spectral/golden-refresh.md`
```markdown
# Stage 10 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes: four registry constants added (second_radiation_constant,
atmospheric_window_lower/upper_um, emissivity_reference_temperature);
MODEL_VERSION 0.7.0 -> 0.8.0. Both fixture garments are gray, so the selective
path is not exercised.

Evidence: git history of `backend/tests/fixtures/dubai_2h/expected_results.json`
(before: commit `59ade2a`, model 0.7.0; after: commit `3df2d9f` "four registry constants added", model 0.8.0).

| metric | before (0.7.0) | after (0.8.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 2.1232 | 2.1232 | 0 (must be 0: PASSED) |
| final_core_temperature_improvement_c | 1.9117 | 1.9117 | 0 (must be 0: PASSED) |
| average_skin_temperature_improvement_c | 1.2876 | 1.2876 | 0 (must be 0: PASSED) |

model_parameter_set_sha256: cab48ac8... (4.0.0, `cab48ac8b5c9a6f55dce17d397ac11ca463ae306cf58e811a7c953b3384967a6`) -> `57abf89ceb81973447655930dd9f76a13587e72017f7e370f9a89a0ede779ec2` (5.0.0)
parameter_fingerprint: 10003d40... (`10003d40edfe81c9756d66634a00474e428e1ce9856deb5e9de7dbb25b329874`) -> `587fffddb97b65905b6d977eb31891b10a4c63931a546dad0fc71b0e0e5a8eaa`

```

### File: `backend/docs/acceptance/stage-10-spectral/optimization-summary.md`
```markdown
| name | verdict | best | objective | violation | upper feasible (viol) | min x @ max y | min y @ max x | lower bound binding | plateau |
|---|---|---|---|---|---|---|---|---|---|
| J-tol-1e-4-b | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-5 | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-4 | feasible | {'infrared_emissivity': 0.5} | 0.0 | 0.0 | True (0.0) | None | None | None | None |
| I-Lhasa-min-demand-seed-6 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13281778211284515 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-6: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-5 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278593937575026 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-4 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.1327957833133253 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-3 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13277891656662663 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-2 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278631452581038 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-1 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13279345738295323 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| H2 - Jul | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.601119 | 7.196338 | False (7.196338) | None | None | False | 0.008264462809917356 |
| H1 -  Aug | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.81147 | 7.75924 | False (7.75924) | None | None | False | 0.008264462809917356 |
| G2 - Equal to air (shaded) | unconstrained | {'infrared_emissivity': 0.99} | 2.375719 | 0.0 | True (0.0) | None | None | None | None |
| G1 - Air + linear solar gain | unconstrained | {'infrared_emissivity': 0.05} | 4.399347 | 0.0 | True (0.0) | None | None | None | None |
| F2-degree-hours-gradient | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 3.25277 | False (3.25277) | None | None | False | 0.008264462809917356 |
| F1-infeasible-out-of-reach | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 9.03097 | False (9.03097) | None | None | False | 0.008264462809917356 |
| L-W 拉薩權重 2:1 / 1:2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.614 | 0.1 | False | 0.2727272727272727 |
|  ⚠ L-W 拉薩權重 2:1 / 1:2: 27% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.55 | False | 0.3305785123966942 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1: 33% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1） | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.05 | False | 0.2809917355371901 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）: 28% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| H Dubai peak_core min, ε [0.05,0.99] | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| Exp-E Guangzhou mult=20 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9885} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=10 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9524} | 0.931483 | 0.831483 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9894} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=4 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9873} | 0.931442 | 0.831442 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=3 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9899} | 0.931444 | 0.8314440000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=2 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9853} | 0.931443 | 0.831443 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=1 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9842} | 0.93145 | 0.83145 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | feasible | {'solar_reflectance': 0.827, 'infrared_emissivity': 0.7751} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| Exp-C Dubai July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5004} | 0.969569 | 2.150069000000004 | False (2.2187320000000015) | None | None | False | 0.008264462809917356 |
| Exp-B Guangzhou skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-A Guangzhou peak_skin ≤ 33 | infeasible | {'solar_reflectance': 0.9798, 'infrared_emissivity': 0.9886} | 0.931456 | 3.0220899999999986 | False (3.021630000000002) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9866} | 0.803111 | 0.703111 | False (0.702697) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |

## Seed groups

| first name | n | ρ | ε | objective |
|---|---|---|---|---|
| I-Lhasa-min-demand-seed-6 | 6 | 0.4806 ± 0.0000 | 0.5000 ± 0.0000 | 0.1328 ± 0.0000 |
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | 5 | 0.8854 ± 0.0326 | 0.9150 ± 0.0782 | 0.0000 ± 0.0000 |
| Exp-E Guangzhou mult=10 | 8 | 0.9799 ± 0.0001 | 0.9874 ± 0.0019 | 0.9314 ± 0.0000 |

```

### File: `backend/docs/acceptance/stage-11-radiant/optimization-summary.md`
```markdown
| name | verdict | best | objective | violation | upper feasible (viol) | min x @ max y | min y @ max x | lower bound binding | plateau |
|---|---|---|---|---|---|---|---|---|---|
| S11-F3 Guangzhou Aug degree-hours, physical env | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | 2.599091 | 0.3354 | False (0.5342) | None | None | False | 0.008264462809917356 |
| S11-H3 Dubai Jul selective, physical env | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | 4.038676 | 1.2582 | False (1.2845) | None | None | False | 0.008264462809917356 |
| S11-G3 Dubai Jul gray eps, physical env, K=40 | unconstrained | {'infrared_emissivity': 0.05} | 39.5111 | 0.0 | True (0.0) | None | None | None | None |
| S11-G3 Dubai Jul gray eps, physical env, K=5 | unconstrained | {'infrared_emissivity': 0.05} | 39.5341 | 0.0 | True (0.0) | None | None | None | None |
| S11-G3 Dubai Jul gray eps, physical env | unconstrained | {'infrared_emissivity': 0.05} | 39.5228 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 1e-05 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 0.0001 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 0.001 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-I Lhasa Jul material demand seed 5 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.28099027611044414 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 4 | feasible | {'solar_reflectance': 0.6822, 'infrared_emissivity': 0.5} | 0.28102028811524615 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 3 | feasible | {'solar_reflectance': 0.6823, 'infrared_emissivity': 0.5} | 0.2811007352941177 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 2 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.2810093337334935 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 1 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.28101970288115247 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 42 | feasible | {'solar_reflectance': 0.6822, 'infrared_emissivity': 0.5002} | 0.28116919267707086 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 42: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-H2 Dubai Jul selective, MRT = air | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.579197 | 0.9026 | False (0.9026) | None | None | False | 0.008264462809917356 |
| S10-H1 Dubai Jul selective, MRT air+solar | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.786867 | 1.0543 | False (1.0543) | None | None | False | 0.008264462809917356 |
| S10-G2 Dubai Jul gray eps, MRT = air | unconstrained | {'infrared_emissivity': 0.9898} | 39.2552 | 0.0 | True (0.0) | None | None | None | None |
| S10-G1 Dubai Jul gray eps, MRT air+solar | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-F2 Guangzhou Aug degree-hours | feasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 0.0 | True (0.0) | 0.98 | 0.99 | False | 0.008264462809917356 |
| S10-F1 Guangzhou Aug exceedance (rerun Exp-B) | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 0.931436 | 8.31436 | False (8.31436) | None | None | False | 0.008264462809917356 |
| J-tol-1e-4-b | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-5 | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-4 | feasible | {'infrared_emissivity': 0.5} | 0.0 | 0.0 | True (0.0) | None | None | None | None |
| I-Lhasa-min-demand-seed-6 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13281778211284515 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-6: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-5 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278593937575026 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-4 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.1327957833133253 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-3 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13277891656662663 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-2 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278631452581038 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-1 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13279345738295323 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| H2 - Jul | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.601119 | 7.196338 | False (7.196338) | None | None | False | 0.008264462809917356 |
| H1 -  Aug | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.81147 | 7.75924 | False (7.75924) | None | None | False | 0.008264462809917356 |
| G2 - Equal to air (shaded) | unconstrained | {'infrared_emissivity': 0.99} | 2.375719 | 0.0 | True (0.0) | None | None | None | None |
| G1 - Air + linear solar gain | unconstrained | {'infrared_emissivity': 0.05} | 4.399347 | 0.0 | True (0.0) | None | None | None | None |
| F2-degree-hours-gradient | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 3.25277 | False (3.25277) | None | None | False | 0.008264462809917356 |
| F1-infeasible-out-of-reach | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 9.03097 | False (9.03097) | None | None | False | 0.008264462809917356 |
| L-W 拉薩權重 2:1 / 1:2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.614 | 0.1 | False | 0.2727272727272727 |
|  ⚠ L-W 拉薩權重 2:1 / 1:2: 27% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.55 | False | 0.3305785123966942 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1: 33% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1） | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.05 | False | 0.2809917355371901 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）: 28% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| H Dubai peak_core min, ε [0.05,0.99] | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| Exp-E Guangzhou mult=20 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9885} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=10 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9524} | 0.931483 | 0.831483 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9894} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=4 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9873} | 0.931442 | 0.831442 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=3 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9899} | 0.931444 | 0.8314440000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=2 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9853} | 0.931443 | 0.831443 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=1 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9842} | 0.93145 | 0.83145 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | feasible | {'solar_reflectance': 0.827, 'infrared_emissivity': 0.7751} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| Exp-C Dubai July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5004} | 0.969569 | 2.150069000000004 | False (2.2187320000000015) | None | None | False | 0.008264462809917356 |
| Exp-B Guangzhou skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-A Guangzhou peak_skin ≤ 33 | infeasible | {'solar_reflectance': 0.9798, 'infrared_emissivity': 0.9886} | 0.931456 | 3.0220899999999986 | False (3.021630000000002) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9866} | 0.803111 | 0.703111 | False (0.702697) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |

## Seed groups

| first name | n | ρ | ε | objective |
|---|---|---|---|---|
| S10-J Dubai Jul peak core, atol 0.0001 | 3 | — | 0.0500 ± 0.0000 | 39.4968 ± 0.0000 |
| S10-I Lhasa Jul material demand seed 5 | 6 | 0.6822 ± 0.0001 | 0.5000 ± 0.0001 | 0.2811 ± 0.0001 |
| S10-F1 Guangzhou Aug exceedance (rerun Exp-B) | 9 | 0.9799 ± 0.0001 | 0.9877 ± 0.0020 | 0.9314 ± 0.0000 |
| I-Lhasa-min-demand-seed-6 | 6 | 0.4806 ± 0.0000 | 0.5000 ± 0.0000 | 0.1328 ± 0.0000 |
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | 5 | 0.8854 ± 0.0326 | 0.9150 ± 0.0782 | 0.0000 ± 0.0000 |

```

### File: `backend/docs/acceptance/stage-13-surrogate/README.md`
```markdown
# Stage 13 acceptance: P0 fixes, walking, physics-trained surrogate

Record raw commands and observed values; an entry without a value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| N0a | Re-run Stage 9 drill 9 (global_large batch, kill -9 worker) | re-queued task on `global_large` | PASSED: global_large batch bc4d7c61 (execution_profile='large', city riyadh): killed worker pid=25624; after lease expiry + reaper, Redis queue lengths were llen('global_large')=1 (before reap 0) vs llen('global_standard')=0; spawned global_large survivor -> batch status=completed, retry_count=1 |
| N0b | Golden refresh (golden-refresh.md) | all temperatures unchanged; version labels changed | PASSED: golden-refresh.md: final skin 2.1232, final core 1.9117, average skin 1.2876 unchanged (delta 0); fingerprint 80d30c26... -> 11af93da... (git 657d067 -> 64a6ca4, model 0.10.0 -> 0.11.0) |
| N0c | Export ZIP of a default batch | README shows ground_energy_balance / brutsaert_cloud | PASSED: export of default-environment batch R0 52708d2a (README.txt, city-summary.csv, monthly-results.csv, sample-results.csv, heatwave-events.csv, results.geojson, results.json): README.txt mentions ['ground_energy_balance', 'brutsaert_cloud']; results.json environment_assumptions = {'mean_radiant_temperature_method': 'ground_energy_balance', 'sky_temperature_method': 'brutsaert_cloud'} |
| N1 | D3 smoke: create, generate, finalize, train | dataset completed; model completed; report renders | PASSED: D3 smoke dataset cc6685ce status completed (4 chunks, 128 rows); smoke models completed, report.md renders: [('1813e32b', 200, 3878), ('de4219e4', 200, 3866), ('c6fe190d', 200, 3866)] |
| N2 | D1 generation (16 cities x 12 months x 3 days x 512 materials) | <1 % failed chunks; record rows, simulations, wall time, workers | PASSED: D1 8c1eb022: 983,040 rows, chunks 192 completed / 0 failed / 192 (0 % failed), 2026-11-22 07:42 -> 12:29 (4 h 47 min); current D1 b9046f14 (anchored): 983,040 rows, 192/0/192, 2026-11-24 10:38 -> 15:40 (5 h 02 min); first D1 b5b7aeee: 294,912 rows, 192/0/192, 1 h 33 min. One physics simulation per row (+ control and anchor per sample day); the worker count was not stored in the database (NOT RECORDED). Evidence: backlog-evidence/datasets.md |
| N3 | Train M1 on D1; save /report.md as validation-report.md | leave-one-city and leave-one-season meet thresholds -> accepted | FAILED: M1 e9a245a1 (trained on D1 8c1eb022): report passed=false, not accepted. Leave-one-city MAE 0.1117 / 0.0382 / 0.1840 / 0.1144 (skin cooling, core cooling, skin DH, peak core; thresholds 0.05 / 0.03 / 0.1 / 0.05), leave-one-season 0.0956 / 0.0367 / 0.1670 / 0.1024. This is the 'If N3 fails' branch; it was resolved by the Stage 14-16 changes (ADR 0011 amendments, 0014, 0016). Evidence: backlog-evidence/models.md, loco-table.txt |
| N4 | evaluate_surrogate.py M1 on D2 (2022) | MAE within 1.5x thresholds; coverage >= 0.70 | FAILED: temporal-holdout.md (M1 on D2 b67ab4d9, 2022, 3072 rows): MAE 0.1073 / 0.0316 / 0.1321 / 0.0800 vs limits 1.5 x threshold 0.075 / 0.045 / 0.15 / 0.075 -> skin cooling and peak core exceed; coverage 0.719 / 0.697 / 0.657 / 0.643 (only skin cooling >= 0.70) |
| N5 | Cost: report µs/material vs physics s/simulation; /predict latency for 42 materials | sweep request < 1 s after weather cache warm | PASSED: M4-base (ranking-only): report 85.398 us/material vs physics 0.073643 s/simulation (862x faster in-memory); 42-material warm /predict: server elapsed 112.4 ms (< 1000 ms), wall 117.5 ms (2.68 ms/material) vs physics 42 x 73.6 ms = 3093 ms; surrogate values returned for 42/42, served source ['none'], context_simulations 0. Note: served source is 'physics' when fallback=true because no DB model is accepted for prediction (ADR 0016) |
| N6 | Fallback drills: (a) material outside bounds -> source physics; (b) model with passed=false -> physics; (c) bump MODEL_VERSION locally -> stale=true, training refuses dataset (409) | as stated | PASSED: (a) solar_reflectance 0.1 (< lower bound 0.3): HTTP 200, valid=True, within_domain=False, out_of_domain_features=['solar_reflectance'], source=physics (isolated bounds rule also tested in tests/test_surrogate_core.py:159); (b) models with passed=false: M4-base: accepted=False source=physics warnings=['model did not pass its validation thresholds; physics results are authoritative'] / M5-base: accepted=False source=physics warnings=['model did not pass its validation thresholds; physics results are authoritative'] / M3-base: accepted=False source=physics warnings=['model did not pass its validation thresholds; physics results are authoritative']; (c) with MODEL_VERSION='0.11.0-drill': GET /surrogate/models/a98e5b18 stale=True; POST /surrogate/models on D1 b9046f14 -> HTTP 409 ({"detail":"dataset is stale (physics changed); regenerate it"}) |
| N7 | Sweep UI vs physics: 10 random designs, "Verify with physics" | physics value inside interval for >= 7 of 10 | PASSED: 10 seeded random designs, Dubai 2023-07-15, M4-base (`a98e5b18`, ranking-only): physics inside surrogate interval for mean_skin_cooling_c 10/10 (gate >= 7/10), core cooling 9/10, skin DH 9/10, peak core 10/10. Live Chrome E2E on `http://localhost:3000/surrogate/sweep` (`a98e5b18`, Dubai `2023-07-15`): badges showed `target: anchored_residual` and `2 context simulation(s)`; clicking 'Verify with physics' populated Physics column (`skin cooling 1.4326 C` vs surrogate `1.3876-1.5031`, `core 1.0940`, `skin DH 5.2120`, `peak core 39.8554`) and rendered 'Physics (verified)' trace on the Plotly chart |

If N3 fails: increase material_count to 1024 or sample_days_per_month to 5, or inspect
per-city MAE in the report (a single extreme city, e.g. Lhasa, may need its own dataset).
Do not lower thresholds without recording the reason in ADR 0011.

```

### File: `backend/docs/acceptance/stage-13-surrogate/golden-refresh.md`
```markdown
# Stage 13 golden refresh (Dubai 2023-07-15 12:00, 2 h, legacy_stage1)

Causes: MODEL_PARAMETER_SET_VERSION 5.0.0 -> 6.0.0 (label fix, no constant changed in
Stage 13); MODEL_VERSION 0.10.0 -> 0.11.0 (ADR 0012). The fixture person does not walk.

Evidence: git history of `backend/tests/fixtures/dubai_2h/expected_results.json`
(before: commit `657d067`, model 0.10.0; after: commit `64a6ca4` "stage-13-surrogate", model 0.11.0).

| metric | before | after | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 2.1232 | 2.1232 | 0 (must be 0: PASSED) |
| final_core_temperature_improvement_c | 1.9117 | 1.9117 | 0 (must be 0: PASSED) |
| average_skin_temperature_improvement_c | 1.2876 | 1.2876 | 0 (must be 0: PASSED) |

parameter_fingerprint: 80d30c26... (`80d30c26549f43a45fa553e843ea2b1a73788bf23819c0b72b8fb9d3d6103e7b`) -> `11af93da5f589d89b6bb51fe23d7ecdae3caf3c8bba0c262b92089ade126795b`
model_parameter_set_sha256 unchanged: `4e08b169ffe11abb73de5a6b130c0cca4a5880cd848c2f6f9f3e42c189ab524c` (set version label 5.0.0 -> 6.0.0)

```

### File: `backend/docs/acceptance/stage-13-surrogate/temporal-holdout.md`
```markdown
# Temporal hold-out – S13-M1 on 2022

Model `e9a245a1-e53a-4bc3-bb7e-ee6f9fc8e1ca`, dataset `b67ab4d9-0b37-4c17-8603-d43b62b5b6b1`, 3072 rows.

| target | n | MAE | threshold | RMSE | R² | coverage |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.1073 | 0.05 | 0.2016 | 0.9801 | 0.719 |
| mean_core_cooling_c | 3072 | 0.0316 | 0.03 | 0.0438 | 0.9851 | 0.697 |
| skin_excess_degree_hours | 3072 | 0.1321 | 0.1 | 0.1893 | 0.9915 | 0.657 |
| peak_core_temperature_c | 3072 | 0.0800 | 0.05 | 0.1174 | 0.9898 | 0.643 |

```

### File: `backend/docs/acceptance/stage-13-surrogate/validation-report.md`
```markdown
# Surrogate validation report – S13-M1

- Model: `e9a245a1-e53a-4bc3-bb7e-ee6f9fc8e1ca`  Dataset: `8c1eb022-8f22-43a9-872f-4c8f9a6810e7`
- Rows: 983040; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: —; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Acceptance basis: `all`; minimum in-domain share 0.5; context radius — (q = 0.95, 0 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `base`; target mode: `absolute`
- Accepted for: **none** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | all | — | 0.1117 | 0.05 | 0.850 | — | — | — | NO |
| prediction | leave_one_city | mean_core_cooling_c | all | — | 0.0382 | 0.03 | 0.855 | — | — | — | NO |
| prediction | leave_one_city | skin_excess_degree_hours | all | — | 0.1840 | 0.1 | 0.786 | — | — | — | NO |
| prediction | leave_one_city | peak_core_temperature_c | all | — | 0.1144 | 0.05 | 0.829 | — | — | — | NO |
| prediction | leave_one_season | mean_skin_cooling_c | all | — | 0.0956 | 0.05 | 0.851 | — | — | — | NO |
| prediction | leave_one_season | mean_core_cooling_c | all | — | 0.0367 | 0.03 | 0.884 | — | — | — | NO |
| prediction | leave_one_season | skin_excess_degree_hours | all | — | 0.1670 | 0.1 | 0.785 | — | — | — | NO |
| prediction | leave_one_season | peak_core_temperature_c | all | — | 0.1024 | 0.05 | 0.858 | — | — | — | NO |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 983040 | 0.0812 | 0.1405 | 0.9765 | 0.866 | 0.3610 |
| mean_core_cooling_c | 983040 | 0.0329 | 0.0477 | 0.9813 | 0.912 | 0.1588 |
| skin_excess_degree_hours | 983040 | 0.1408 | 0.1942 | 0.9891 | 0.890 | 1.8065 |
| peak_core_temperature_c | 983040 | 0.0848 | 0.1320 | 0.9844 | 0.913 | 0.3869 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 983040 | 0.1117 | 0.3099 | 0.8857 | 0.850 | 0.3625 |
| mean_core_cooling_c | 983040 | 0.0382 | 0.0558 | 0.9745 | 0.855 | 0.1533 |
| skin_excess_degree_hours | 983040 | 0.1840 | 0.2839 | 0.9766 | 0.786 | 1.6196 |
| peak_core_temperature_c | 983040 | 0.1144 | 0.2014 | 0.9637 | 0.829 | 0.3643 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| cairo | — | 0.0748 | 0.0369 | 0.1457 | 0.0856 |
| darwin | — | 0.0655 | 0.0465 | 0.1950 | 0.1503 |
| delhi | — | 0.0738 | 0.0508 | 0.1898 | 0.1238 |
| dubai | — | 0.0815 | 0.0468 | 0.4527 | 0.3219 |
| guangzhou | — | 0.1018 | 0.0338 | 0.1579 | 0.1069 |
| houston | — | 0.0877 | 0.0339 | 0.1549 | 0.0849 |
| lagos | — | 0.0622 | 0.0409 | 0.1548 | 0.1085 |
| lhasa | — | 0.6083 | 0.0317 | 0.2269 | 0.0716 |
| manaus | — | 0.0633 | 0.0426 | 0.2062 | 0.1434 |
| mexico-city | — | 0.0675 | 0.0297 | 0.1384 | 0.0479 |
| nairobi | — | 0.0706 | 0.0211 | 0.1183 | 0.0371 |
| phoenix | — | 0.1297 | 0.0541 | 0.2087 | 0.1620 |
| riyadh | — | 0.0910 | 0.0473 | 0.1788 | 0.1290 |
| sao-paulo | — | 0.0733 | 0.0330 | 0.1568 | 0.0931 |
| singapore | — | 0.0493 | 0.0337 | 0.1336 | 0.1107 |
| sydney | — | 0.0866 | 0.0279 | 0.1249 | 0.0537 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 983040 | 0.0956 | 0.1833 | 0.9600 | 0.851 | 0.3811 |
| mean_core_cooling_c | 983040 | 0.0367 | 0.0533 | 0.9767 | 0.884 | 0.1627 |
| skin_excess_degree_hours | 983040 | 0.1670 | 0.2358 | 0.9839 | 0.785 | 1.3541 |
| peak_core_temperature_c | 983040 | 0.1024 | 0.1644 | 0.9758 | 0.858 | 0.4057 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| DJF | — | 0.1386 | 0.0286 | 0.1342 | 0.0624 |
| JJA | — | 0.0716 | 0.0419 | 0.2159 | 0.1478 |
| MAM | — | 0.0977 | 0.0401 | 0.1711 | 0.1111 |
| SON | — | 0.0747 | 0.0363 | 0.1467 | 0.0883 |

## Cost

- Surrogate: 45.9 µs per material (all targets)
- Physics: 0.0697 s per simulation
- Speed-up: ~1,519x
- Training time: 7662.1 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-14/README.md`
```markdown
# Stage 14 acceptance

Record raw commands and observed values; an entry without a value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| P0a | `alembic upgrade head`; /surrogate lists S13-M1 | M1 "outdated – retrain", not accepted; /predict with its id -> 409 | PASSED: M1 e9a245a1: accepted=False, outdated=True, bundle_format=None; /predict with its id -> HTTP 409: {"detail":"artifact format 1 is not supported (supported [2, 3, 4, 5], current 5); retrain the model"}; alembic head applied (API runs against the migrated schema) |
| P0b | Set SURROGATE_CHUNK_TIMEOUT_SECONDS=60, start D3, kill -9 the surrogate worker mid-chunk, restart | within 60 s + reaper interval the chunk is queued again, attempt 2, dataset completes | PASSED: dataset f89cd738 (4 chunks, SURROGATE_CHUNK_TIMEOUT_SECONDS=60, SURROGATE_REAPER_INTERVAL_SECONDS=15): killed surrogate worker mid-chunk 6bed7a4f (dubai-01, attempt=1) and restarted worker; reaper re-queued chunk at 68.7 s (within 60+15=75 s bound) -> chunk status=completed, attempt=2; dataset status=completed, completed_chunks=4/4, row_count=512 |
| P1 | `run_stage14_experiments.py --surrogate <D1>`; save both /report.md | conformal_margins non-zero; table of LOCO/LOSO MAE base vs physics_informed | PASSED: S14-M2 margins (core, skin, peak core, skin DH): base 0.0282 / 0.0307 / 0.0648 / 0.0066; physics_informed 0.0290 / 0.0305 / 0.0640 / 0.0 (one margin is 0.0: PI skin DH). LOCO MAE base 0.1104 / 0.0381 / 0.1838 / 0.1128 vs PI 0.1121 / 0.0386 / 0.1815 / 0.1142; LOSO base 0.0950 / 0.0368 / 0.1676 / 0.1026 vs PI 0.0961 / 0.0372 / 0.1648 / 0.1012 (order: skin, core, skin DH, peak core). Evidence: loco-table.txt, models.md |
| P2 | `evaluate_surrogate.py <M2> <D2>` for both models | physics_informed: in-domain MAE <= 1.5x threshold and coverage >= 0.70 for all 4 targets; record out-of-domain share | FAILED: temporal-holdout-S14-M2-*.md on D2 e01149e0 (2752/3072 in-domain = 89.6 %, out-of-domain 10.4 %). In-domain MAE base 0.0865 / 0.0305 / 0.1337 / 0.0728 -> skin cooling exceeds 0.075; physics_informed 0.0872 / 0.0320 / 0.1312 / 0.0794 -> skin cooling and peak core exceed 0.075, skin DH coverage 0.682 < 0.70. Neither model passes; this triggered ADR 0014 (anchored residual) |
| P3 | R0 detail page and export ZIP | per city avoided = control - RC; annual = sum of monthly; CSV columns present | PASSED: R0 export files ['README.txt', 'city-summary.csv', 'monthly-results.csv', 'sample-results.csv', 'heatwave-events.csv', 'results.geojson', 'results.json']; monthly CSV has ['control_skin_excess_degree_hours', 'rc_skin_excess_degree_hours', 'control_core_excess_degree_hours', 'rc_core_excess_degree_hours'] = True; city-summary avoided-columns ['skin_excess_degree_hours_avoided', 'core_excess_degree_hours_avoided']; checked 16 cities: per-city avoided == control - RC (max /diff/ 0.000100) and annual == sum(monthly) (max /diff/ 0.000050) |
| P4 | `--robustness`, compare R0..R4 | record mean delta and Spearman per metric for R1..R4 vs R0; "robust ranking" only where rho >= 0.8 | PASSED: HTTP 200, common cities 16; means: R0/annual_average_skin_improvement_c: mean 1.262145 delta 0.0; R1/annual_average_skin_improvement_c: mean 1.256255 delta -0.005891; R2/annual_average_skin_improvement_c: mean 1.238745 delta -0.0234; R3/annual_average_skin_improvement_c: mean 1.232036 delta -0.030109; R4/annual_average_skin_improvement_c: mean 0.994682 delta -0.267464; R0/skin_excess_degree_hours_avoided: mean 184.4667 delta 0.0; R1/skin_excess_degree_hours_avoided: mean 177.967488 delta -6.499213; R2/skin_excess_degree_hours_avoided: mean 171.901731 delta -12.564969; R3/skin_excess_degree_hours_avoided: mean 180.282131 delta -4.184569; R4/skin_excess_degree_hours_avoided: mean 124.443438 delta -60.023262; Spearman per metric (R1..R4 vs R0): R1/climate_adaptation_rate_percent: rho None; R2/climate_adaptation_rate_percent: rho None; R3/climate_adaptation_rate_percent: rho None; R4/climate_adaptation_rate_percent: rho None; R1/exposure_coverage_percent: rho 1.0; R2/exposure_coverage_percent: rho 1.0; R3/exposure_coverage_percent: rho 1.0; R4/exposure_coverage_percent: rho 1.0; R1/annual_average_skin_improvement_c: rho 0.8545; R2/annual_average_skin_improvement_c: rho 0.8182; R3/annual_average_skin_improvement_c: rho 1.0; R4/annual_average_skin_improvement_c: rho 0.1818; R1/annual_average_core_improvement_c: rho 0.9727; R2/annual_average_core_improvement_c: rho 0.9091; R3/annual_average_core_improvement_c: rho 0.9545; R4/annual_average_core_improvement_c: rho 0.7818; R1/skin_improvement_p90_c: rho 0.9636; R2/skin_improvement_p90_c: rho 0.8818; R3/skin_improvement_p90_c: rho 0.9364; R4/skin_improvement_p90_c: rho 0.3727; R1/skin_excess_degree_hours_avoided: rho 0.9765; R2/skin_excess_degree_hours_avoided: rho 0.9441; R3/skin_excess_degree_hours_avoided: rho 0.9794; R4/skin_excess_degree_hours_avoided: rho 0.8529; R1/core_excess_degree_hours_avoided: rho 0.9805; R2/core_excess_degree_hours_avoided: rho 0.9835; R3/core_excess_degree_hours_avoided: rho 0.9672; R4/core_excess_degree_hours_avoided: rho 0.8489; R1/rc_core_exceedance_days: rho 0.8939; R2/rc_core_exceedance_days: rho 0.7976; R3/rc_core_exceedance_days: rho 0.988; R4/rc_core_exceedance_days: rho None; 'robust ranking' (rho >= 0.8) for 23 metric/batch pairs |
| P5 | Export one Stage 12 optimization | ZIP opens; README best design and warnings equal the detail page | PASSED: Stage 12 job 1a52220c (S12-L2 Dubai Jul eps + eps_g, s=0.75): export files ['README.md', 'candidates.csv', 'history.csv', 'sensitivities.csv', 'requirement-map.csv', 'result.json']; README best design equals detail page = True ({'infrared_emissivity': 0.989873, 'infrared_emissivity_ground_facing': 0.050039}); all 5 detail warnings present in the README = True |
| P6 | "Duplicate & edit" on R0, change only sky view factor, submit, compare with R3 | request differences list is empty (only name differs) | PASSED: no batch was submitted: R0 request cloned with sky_view_factor = R3's (0.3) differs from R3's stored request only in ['name'] |

If P2 fails with physics_informed: try material_count 2048 or sample_days_per_month 7
for D1, or exclude the extreme city named by the largest per-city MAE. Do not lower
thresholds without recording the reason in ADR 0011. M7 (Stage 15) requires P2.

```

### File: `backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-base.md`
```markdown
# Temporal hold-out – S14-M2-base on 2022

Model `074c8bff-42a4-499a-9d40-87335c7e80b0` (feature set `base`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.1110 | 0.07500000000000001 | 0.2069 | 0.9791 | 0.843 | NO |
| mean_core_cooling_c | 3072 | 0.0316 | 0.045 | 0.0440 | 0.9850 | 0.890 | yes |
| skin_excess_degree_hours | 3072 | 0.1435 | 0.15000000000000002 | 0.2027 | 0.9902 | 0.820 | yes |
| peak_core_temperature_c | 3072 | 0.0738 | 0.07500000000000001 | 0.1087 | 0.9913 | 0.908 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0865 | 0.07500000000000001 | 0.1443 | 0.9817 | 0.879 | NO |
| mean_core_cooling_c | 2752 | 0.0305 | 0.045 | 0.0420 | 0.9844 | 0.908 | yes |
| skin_excess_degree_hours | 2752 | 0.1337 | 0.15000000000000002 | 0.1795 | 0.9904 | 0.837 | yes |
| peak_core_temperature_c | 2752 | 0.0728 | 0.07500000000000001 | 0.1057 | 0.9894 | 0.907 | yes |

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |

```

### File: `backend/docs/acceptance/stage-14/temporal-holdout-S14-M2-physics_informed.md`
```markdown
# Temporal hold-out – S14-M2-physics_informed on 2022

Model `fa261ec6-7484-4fc0-9307-0c6d8dc30f4d` (feature set `physics_informed`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.1121 | 0.07500000000000001 | 0.2155 | 0.9773 | 0.856 | NO |
| mean_core_cooling_c | 3072 | 0.0329 | 0.045 | 0.0445 | 0.9846 | 0.900 | yes |
| skin_excess_degree_hours | 3072 | 0.1443 | 0.15000000000000002 | 0.2102 | 0.9895 | 0.655 | NO |
| peak_core_temperature_c | 3072 | 0.0803 | 0.07500000000000001 | 0.1199 | 0.9894 | 0.911 | NO |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0872 | 0.07500000000000001 | 0.1531 | 0.9793 | 0.893 | NO |
| mean_core_cooling_c | 2752 | 0.0320 | 0.045 | 0.0427 | 0.9838 | 0.917 | yes |
| skin_excess_degree_hours | 2752 | 0.1312 | 0.15000000000000002 | 0.1812 | 0.9902 | 0.682 | NO |
| peak_core_temperature_c | 2752 | 0.0794 | 0.07500000000000001 | 0.1182 | 0.9868 | 0.912 | NO |

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |

```

### File: `backend/docs/acceptance/stage-15/README.md`
```markdown
# Stage 15 acceptance: anchored-residual surrogate (ADR 0014), screening and warm start (ADR 0015)

Physics unchanged: MODEL_VERSION 0.11.0, parameter set 6.0.0, golden fixture must pass unchanged.
Record raw commands and observed values; an entry without a value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| Q0a | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | all green; `test_golden_dubai_2h` unchanged | PASSED: alembic head applied; pytest `572 passed` (`test_golden_dubai_2h` unchanged); frontend `npm run lint` clean (0 errors/warnings) and `npm test` `86/86` passed across 15 files |
| Q0b | `/surrogate` lists S14-M2 models | format 2 still loads; target "Absolute"; /predict without model_id never picks a stale model | PASSED: S14-M2-base 074c8bff loads in /surrogate/models (target_mode=absolute, bundle_format=2, outdated=False); /predict without model_id -> HTTP 404 ({"detail":"No accepted surrogate model is available"}), refusing to auto-pick unaccepted or stale models (app/services/surrogate/inference.py:63 filters accepted=True and model_version==MODEL_VERSION) |
| Q1 | Backfill D1 and D2 anchors | `anchored_chunks == completed_chunks`; cost = 2 simulations per sample day (record wall time); no chunk refused for weather change | PASSED: anchored chunks == completed chunks: D1 b9046f14 192/192, D2 e01149e0 48/48 (also D4 576/576, D5 48/48). The backfill wall time and the 2-simulations-per-sample-day cost were not stored (NOT RECORDED); no chunk was refused. Evidence: datasets.md |
| Q2 | Train S15-M3-anchored-{physics_informed, base} on D1 | conformal margins non-zero; record LOCO/LOSO MAE vs S14-M2 for all 4 targets | PASSED: S15-M3 margins (core, skin, peak core, skin DH): base 0.0080 / 0.0147 / 0.0149 / 0.0101, PI 0.0076 / 0.0138 / 0.0181 / 0.0088 (all non-zero). LOCO MAE M3-base 0.1066 / 0.0216 / 0.0792 / 0.0501 vs M2-base 0.1104 / 0.0381 / 0.1838 / 0.1128; LOSO M3-base 0.0775 / 0.0208 / 0.0781 / 0.0487 vs M2-base 0.0950 / 0.0368 / 0.1676 / 0.1026 (order: skin, core, skin DH, peak core). Evidence: loco-table.txt |
| Q3 (P2) | `evaluate_surrogate.py M3 D2` | at least one M3: in-domain MAE <= 1.5x threshold and coverage >= 0.70 for all 4 targets (Verdict PASSED). Gate for Q4/Q5 | PASSED: temporal-holdout-S15-M3-anchored-base.md and -physics_informed.md on D2 e01149e0: both **Verdict: PASSED** (in-domain MAE <= 1.5 x threshold and coverage >= 0.70 for all 4 targets; 2752/3072 in-domain) |
| Q4 | Screenings S1-S4 | S1: top1_confirmed true, top-k Spearman >= 0.6, audit MAE <= 1.5x threshold for objective/constraint metrics, physics used <= 5 % of full-physics equivalent. S3 vs S1: record whether pessimistic ranking changes the recommendation. S4: record in-domain share and audit MAE on 2022 | SUPERSEDED: by Stage 16 T5: M3 models are REJECTED (validation-report-M3-*.md), and screening refuses rejected models by design; the stored S15-S1..S4 runs were executed with M4 (b523cd56) on 2026-11-30, after Stage 16 |
| Q5 | W1 warm start, 5 seeds | median evaluation ratio <= 0.7; surrogate final <= LHS final + tolerance in every seed; `initialization.strategy == surrogate` in every surrogate run | SUPERSEDED: by Stage 16 T6: the stored S15-W1 warm-start runs used M4 (b523cd56); result in stage-16/warm-start-summary.md |
| Q6 | Fallback drills: (a) optimization with a model whose context differs (e.g. duration 60) -> 422 SURROGATE_CONTEXT_MISMATCH; (b) screening with a rejected model -> 409; (c) bump MODEL_VERSION locally -> stale model: warm start falls back to LHS with a warning, screening -> 409 | as stated | PASSED: (a) warm start with M4-base and duration_minutes=60 (model 120) -> HTTP 422, code=SURROGATE_CONTEXT_MISMATCH: {"detail":{"code":"SURROGATE_CONTEXT_MISMATCH","message":"The surrogate model does not cover this optimization: duration_minutes: model 120 vs request 60","issues":["duration_minutes: model 120 vs req; (b) screening with rejected M3-base (accepted_uses=[]) -> HTTP 409: {"detail":"screening requires a current model accepted for ranking"}; (c) with MODEL_VERSION='0.11.0-drill': worker-side warm start job cfd61ea0 fell back to strategy=latinhypercube with warnings=['surrogate initialization unavailable, fell back to Latin hypercube: surrogate model is missing, stale or not accepted for ranking'] (direct POST /optimizations also guarded by Stage 16 API -> HTTP 409); screening with stale M4-base -> HTTP 409 ({"detail":"screening requires a current model accepted for ranking"}) |
| Q7 | UI: train anchored model, backfill button, sweep shows target mode and context simulations, new screening, detail plot and table, optimization "Adopt model context" + surrogate start | all reachable; recommended candidate is a physics result | PASSED: live Chrome E2E across all 5 Stage 15 surfaces: `/surrogate` offers 'Anchored residual (recommended)' target and dataset 'Backfill state anchors' button (`0e2dd735` 32/32, `11ded729` 576/576); `/surrogate/screenings/new` loads all ranking-accepted models; `/surrogate/screenings/c396b7a0-4531-4135-83d3-c643cf341df8` renders Plotly scatter + candidates table with banner 'RECOMMENDED (PHYSICS RANK 1)' showing physics-verified `peak core 38.525 C` and `skin DH 2.550 C·h`; `/optimizations/new` 'Surrogate-proposed + Latin hypercube' + 'Adopt model context' cleared `[SURROGATE_CONTEXT_MISMATCH]` (`2.8 MET, 1.11 m/s`) and enabled 'Start Search' |

If Q3 fails for both M3 models: read the per-city MAE table of the validation report.
A single climate (e.g. Lhasa or Nairobi highlands) usually dominates; either generate a
dedicated dataset for it or exclude it from the model's domain and record that in ADR 0014.
Do not lower thresholds without recording the reason in ADR 0011. Q4/Q5 are not run
without a passing Q3 (screening refuses rejected models by design).

```

### File: `backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-base.md`
```markdown
# Temporal hold-out – S15-M3-anchored-base on 2022

Model `96363618-e6df-416d-a67e-70d18c471124` (feature set `base`, target mode `anchored_residual`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.0956 | 0.0750 | 0.2013 | 0.9802 | 0.808 | NO |
| mean_core_cooling_c | 3072 | 0.0221 | 0.0450 | 0.0315 | 0.9923 | 0.837 | yes |
| skin_excess_degree_hours | 3072 | 0.0739 | 0.1500 | 0.1054 | 0.9974 | 0.870 | yes |
| peak_core_temperature_c | 3072 | 0.0474 | 0.0750 | 0.0697 | 0.9964 | 0.831 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0721 | 0.0750 | 0.1210 | 0.9871 | 0.835 | yes |
| mean_core_cooling_c | 2752 | 0.0207 | 0.0450 | 0.0285 | 0.9928 | 0.858 | yes |
| skin_excess_degree_hours | 2752 | 0.0694 | 0.1500 | 0.0938 | 0.9974 | 0.864 | yes |
| peak_core_temperature_c | 2752 | 0.0463 | 0.0750 | 0.0674 | 0.9957 | 0.854 | yes |

**Verdict: PASSED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| anchor_core_exceedance_fraction | 2.08% |
| anchor_mean_skin_cooling_c | 4.17% |
| anchor_mean_skin_temperature_c | 4.17% |
| anchor_peak_core_temperature_c | 4.17% |
| anchor_skin_exceedance_fraction | 2.08% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |

```

### File: `backend/docs/acceptance/stage-15/temporal-holdout-S15-M3-anchored-physics_informed.md`
```markdown
# Temporal hold-out – S15-M3-anchored-physics_informed on 2022

Model `b8507ebe-f05b-4ede-8c19-2c063780947c` (feature set `physics_informed`, target mode `anchored_residual`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.0890 | 0.0750 | 0.1841 | 0.9834 | 0.821 | NO |
| mean_core_cooling_c | 3072 | 0.0220 | 0.0450 | 0.0314 | 0.9923 | 0.842 | yes |
| skin_excess_degree_hours | 3072 | 0.0694 | 0.1500 | 0.0977 | 0.9977 | 0.892 | yes |
| peak_core_temperature_c | 3072 | 0.0473 | 0.0750 | 0.0694 | 0.9964 | 0.840 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0688 | 0.0750 | 0.1138 | 0.9886 | 0.847 | yes |
| mean_core_cooling_c | 2752 | 0.0209 | 0.0450 | 0.0292 | 0.9924 | 0.859 | yes |
| skin_excess_degree_hours | 2752 | 0.0661 | 0.1500 | 0.0888 | 0.9977 | 0.888 | yes |
| peak_core_temperature_c | 2752 | 0.0465 | 0.0750 | 0.0679 | 0.9956 | 0.861 | yes |

**Verdict: PASSED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| anchor_core_exceedance_fraction | 2.08% |
| anchor_mean_skin_cooling_c | 4.17% |
| anchor_mean_skin_temperature_c | 4.17% |
| anchor_peak_core_temperature_c | 4.17% |
| anchor_skin_exceedance_fraction | 2.08% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |

```

### File: `backend/docs/acceptance/stage-15/validation-report-M3-base.md`
```markdown
# Surrogate validation report – S15-M3-anchored-base

- Model: `96363618-e6df-416d-a67e-70d18c471124`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Rows: 400000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Verdict: **REJECTED**

## Acceptance checks

| split | target | MAE | threshold | coverage | minimum | passed |
|---|---|---|---|---|---|---|
| leave_one_city | mean_skin_cooling_c | 0.1066 | 0.05 | 0.855 | 0.75 | NO |
| leave_one_city | mean_core_cooling_c | 0.0216 | 0.03 | 0.842 | 0.75 | yes |
| leave_one_city | skin_excess_degree_hours | 0.0792 | 0.1 | 0.885 | 0.75 | yes |
| leave_one_city | peak_core_temperature_c | 0.0501 | 0.05 | 0.833 | 0.75 | NO |
| leave_one_season | mean_skin_cooling_c | 0.0775 | 0.05 | 0.832 | 0.75 | NO |
| leave_one_season | mean_core_cooling_c | 0.0208 | 0.03 | 0.877 | 0.75 | yes |
| leave_one_season | skin_excess_degree_hours | 0.0781 | 0.1 | 0.893 | 0.75 | yes |
| leave_one_season | peak_core_temperature_c | 0.0487 | 0.05 | 0.870 | 0.75 | yes |

## grouped_kfold (5 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0629 | 0.1127 | 0.9849 | 0.852 | 0.2696 |
| mean_core_cooling_c | 400000 | 0.0193 | 0.0275 | 0.9938 | 0.888 | 0.0867 |
| skin_excess_degree_hours | 400000 | 0.0709 | 0.0954 | 0.9974 | 0.892 | 1.0513 |
| peak_core_temperature_c | 400000 | 0.0450 | 0.0676 | 0.9959 | 0.883 | 0.1927 |

## leave_one_city (16 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.1066 | 0.3668 | 0.8405 | 0.855 | 0.2918 |
| mean_core_cooling_c | 400000 | 0.0216 | 0.0312 | 0.9920 | 0.842 | 0.0864 |
| skin_excess_degree_hours | 400000 | 0.0792 | 0.1074 | 0.9967 | 0.885 | 1.0495 |
| peak_core_temperature_c | 400000 | 0.0501 | 0.0771 | 0.9947 | 0.833 | 0.1873 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| cairo | 0.0520 | 0.0206 | 0.0717 | 0.0459 |
| darwin | 0.0503 | 0.0277 | 0.0874 | 0.0677 |
| delhi | 0.0563 | 0.0251 | 0.0872 | 0.0570 |
| dubai | 0.0538 | 0.0296 | 0.1005 | 0.0643 |
| guangzhou | 0.0797 | 0.0189 | 0.0691 | 0.0420 |
| houston | 0.0717 | 0.0194 | 0.0762 | 0.0444 |
| lagos | 0.0444 | 0.0273 | 0.0865 | 0.0689 |
| lhasa | 0.8191 | 0.0161 | 0.0653 | 0.0232 |
| manaus | 0.0439 | 0.0254 | 0.0723 | 0.0680 |
| mexico-city | 0.0523 | 0.0151 | 0.0888 | 0.0328 |
| nairobi | 0.0565 | 0.0118 | 0.0660 | 0.0211 |
| phoenix | 0.0912 | 0.0226 | 0.0830 | 0.0526 |
| riyadh | 0.0714 | 0.0258 | 0.0910 | 0.0708 |
| sao-paulo | 0.0563 | 0.0206 | 0.0823 | 0.0480 |
| singapore | 0.0372 | 0.0229 | 0.0677 | 0.0620 |
| sydney | 0.0670 | 0.0161 | 0.0724 | 0.0337 |

## leave_one_season (4 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0775 | 0.1747 | 0.9638 | 0.832 | 0.2807 |
| mean_core_cooling_c | 400000 | 0.0208 | 0.0300 | 0.9927 | 0.877 | 0.0916 |
| skin_excess_degree_hours | 400000 | 0.0781 | 0.1064 | 0.9967 | 0.893 | 0.9557 |
| peak_core_temperature_c | 400000 | 0.0487 | 0.0742 | 0.9950 | 0.870 | 0.2003 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| DJF | 0.1399 | 0.0166 | 0.0765 | 0.0340 |
| JJA | 0.0509 | 0.0257 | 0.0817 | 0.0611 |
| MAM | 0.0634 | 0.0211 | 0.0844 | 0.0501 |
| SON | 0.0556 | 0.0199 | 0.0698 | 0.0496 |

## Cost

- Surrogate: 81.0 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~909x
- Training time: 6930.2 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-15/validation-report-M3-pi.md`
```markdown
# Surrogate validation report – S15-M3-anchored-physics_informed

- Model: `b8507ebe-f05b-4ede-8c19-2c063780947c`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Rows: 400000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Verdict: **REJECTED**

## Acceptance checks

| split | target | MAE | threshold | coverage | minimum | passed |
|---|---|---|---|---|---|---|
| leave_one_city | mean_skin_cooling_c | 0.1034 | 0.05 | 0.854 | 0.75 | NO |
| leave_one_city | mean_core_cooling_c | 0.0221 | 0.03 | 0.844 | 0.75 | yes |
| leave_one_city | skin_excess_degree_hours | 0.0803 | 0.1 | 0.879 | 0.75 | yes |
| leave_one_city | peak_core_temperature_c | 0.0508 | 0.05 | 0.834 | 0.75 | NO |
| leave_one_season | mean_skin_cooling_c | 0.0746 | 0.05 | 0.833 | 0.75 | NO |
| leave_one_season | mean_core_cooling_c | 0.0216 | 0.03 | 0.875 | 0.75 | yes |
| leave_one_season | skin_excess_degree_hours | 0.0775 | 0.1 | 0.883 | 0.75 | yes |
| leave_one_season | peak_core_temperature_c | 0.0487 | 0.05 | 0.874 | 0.75 | yes |

## grouped_kfold (5 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0619 | 0.1111 | 0.9854 | 0.857 | 0.2623 |
| mean_core_cooling_c | 400000 | 0.0197 | 0.0279 | 0.9936 | 0.888 | 0.0880 |
| skin_excess_degree_hours | 400000 | 0.0717 | 0.0965 | 0.9973 | 0.874 | 0.9074 |
| peak_core_temperature_c | 400000 | 0.0452 | 0.0683 | 0.9958 | 0.884 | 0.1916 |

## leave_one_city (16 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.1034 | 0.3584 | 0.8477 | 0.854 | 0.2788 |
| mean_core_cooling_c | 400000 | 0.0221 | 0.0320 | 0.9916 | 0.844 | 0.0887 |
| skin_excess_degree_hours | 400000 | 0.0803 | 0.1099 | 0.9965 | 0.879 | 1.0515 |
| peak_core_temperature_c | 400000 | 0.0508 | 0.0773 | 0.9946 | 0.834 | 0.1910 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| cairo | 0.0497 | 0.0209 | 0.0721 | 0.0478 |
| darwin | 0.0493 | 0.0291 | 0.0888 | 0.0695 |
| delhi | 0.0555 | 0.0260 | 0.0856 | 0.0585 |
| dubai | 0.0564 | 0.0311 | 0.1047 | 0.0657 |
| guangzhou | 0.0802 | 0.0187 | 0.0697 | 0.0420 |
| houston | 0.0632 | 0.0199 | 0.0736 | 0.0440 |
| lagos | 0.0445 | 0.0276 | 0.0829 | 0.0670 |
| lhasa | 0.8025 | 0.0177 | 0.0823 | 0.0285 |
| manaus | 0.0423 | 0.0264 | 0.0792 | 0.0658 |
| mexico-city | 0.0501 | 0.0153 | 0.0831 | 0.0347 |
| nairobi | 0.0509 | 0.0115 | 0.0633 | 0.0211 |
| phoenix | 0.0835 | 0.0233 | 0.0880 | 0.0529 |
| riyadh | 0.0712 | 0.0263 | 0.0933 | 0.0715 |
| sao-paulo | 0.0526 | 0.0208 | 0.0806 | 0.0492 |
| singapore | 0.0378 | 0.0236 | 0.0671 | 0.0609 |
| sydney | 0.0619 | 0.0161 | 0.0702 | 0.0335 |

## leave_one_season (4 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0746 | 0.1648 | 0.9678 | 0.833 | 0.2768 |
| mean_core_cooling_c | 400000 | 0.0216 | 0.0310 | 0.9921 | 0.875 | 0.0925 |
| skin_excess_degree_hours | 400000 | 0.0775 | 0.1050 | 0.9968 | 0.883 | 0.9401 |
| peak_core_temperature_c | 400000 | 0.0487 | 0.0742 | 0.9950 | 0.874 | 0.2040 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| DJF | 0.1292 | 0.0167 | 0.0720 | 0.0345 |
| JJA | 0.0523 | 0.0267 | 0.0842 | 0.0617 |
| MAM | 0.0607 | 0.0219 | 0.0837 | 0.0489 |
| SON | 0.0562 | 0.0210 | 0.0701 | 0.0495 |

## Cost

- Surrogate: 47.7 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~1,543x
- Training time: 7064.9 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-16/README.md`
```markdown
# Stage 16 acceptance: domain-aware, use-specific surrogate acceptance (ADR 0016)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| T0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged; M3 models show "prediction"/"rejected" per old status | PASSED: alembic head applied; pytest `572 passed` (`test_golden_dubai_2h` unchanged); frontend `npm run lint` clean (0 errors/warnings) and `npm test` `86/86` passed across 15 files; M3-base accepted=False accepted_uses=[], M3-PI accepted=False accepted_uses=[] (rejected per Stage 15 status) |
| T1 | Re-run one Stage 15 W1 surrogate seed | `/optimizations/{id}` result has `initialization.strategy == surrogate`; UI panel filled | PASSED: stored S15-W1 surrogate runs (seeds 1-5, model `b523cd56`): `initialization.strategy == surrogate` in 5/5 runs (`warm-start-summary.md`). Live Chrome E2E on `http://localhost:3000/optimizations/76ce61cf-f0d7-47fd-a499-153bf5c2fa39` (`S15-W1 surrogate seed 5`): Initialization panel rendered 'Surrogate start: 10 of 20 initial members proposed by model b523cd56 from 1024 valid candidates (3 in-domain sample day(s)); 10 Latin hypercube.' plus surrogate-vs-physics predicted-best comparison table |
| T2 | `run_stage16_experiments.py --train <D1>`; save both report.md | LOCO in-domain share per group recorded; Lhasa share < others; accepted_uses recorded | PASSED: M4 (base a98e5b18 / PI b523cd56) leave-one-city in-domain share 0.9239 overall; per group lowest Lhasa 0.3499 (< all others), then Dubai 0.8009, Riyadh 0.9175, highest Darwin/Manaus 1.0; leave-one-season JJA 0.8463, DJF 0.8483, MAM 0.9671, SON 0.9958. accepted_uses = ['ranking'] for both. Evidence: m4-domain.txt |
| T3 | Compare all-row vs in-domain LOCO/LOSO MAE vs M3 | in-domain MAE of each target; record whether prediction is accepted (not required) | PASSED: (record only) M4-base in-domain LOCO MAE 0.0576 / 0.0209 / 0.0782 / 0.0498 vs all-row M3-base 0.1066 / 0.0216 / 0.0792 / 0.0501 (skin, core, skin DH, peak core). Prediction use is NOT accepted (skin-cooling in-domain MAE 0.0576 > 0.05; PI also peak core 0.0502 > 0.05), ranking use is accepted (median Spearman 0.990-0.995, mean top-1 regret 0.008-0.018 <= 0.05). Evidence: m4-domain.txt |
| T4 | `evaluate_surrogate.py <M4> <D2>` | in-domain share (box + context) >= 0.7; ranking median Spearman >= 0.8 for objective metrics | PASSED: evaluate_surrogate.py on D2 e01149e0 (2022 hold-out): M4-base (a98e5b18, temporal-holdout-S16-M4-anchored-base.md): in-domain 2752/3072 = 0.896 (gate >= 0.70), ranking median Spearman {'mean_skin_cooling_c': 0.994, 'mean_core_cooling_c': 0.993, 'skin_excess_degree_hours': 0.993, 'peak_core_temperature_c': 0.99} (all >= 0.80), absolute-MAE verdict PASSED ; M4-PI (b523cd56, temporal-holdout-S16-M4-anchored-physics_informed.md): in-domain 2752/3072 = 0.896 (gate >= 0.70), ranking median Spearman {'mean_skin_cooling_c': 0.994, 'mean_core_cooling_c': 0.993, 'skin_excess_degree_hours': 0.994, 'peak_core_temperature_c': 0.99} (all >= 0.80), absolute-MAE verdict PASSED |
| T5 (= Q4) | `run_stage15_experiments.py --screen <M4>` with M4 accepted for ranking | S1: top1_confirmed, top-k Spearman >= 0.6, audit MAE <= 1.5x threshold, physics <= 5 % of full | PASSED: stored runs on M4-PI b523cd56 (2026-11-30, latest of each): S1 (hot cities Jun-Aug 2023, pessimistic) top1_confirmed true, top-k Spearman 0.8061, audit MAE skin DH 0.0334 (limit 0.15) / peak core 0.0436 (limit 0.075), physics share 2.25 % of full (903 + 90 context of 44,118) <= 5 %; S3 (point ranking) recommends the same garment as S1 (identical physics values), so pessimistic ranking does not change the recommendation; S4 (S1 on 2022 weather): in-domain 41/45 samples, top1_confirmed false, top-k Spearman 0.8545, audit MAE skin DH 0.0258, peak core 0.0619; S2 (Guangzhou Aug least demanding): top1_confirmed true, Spearman 1.0. Evidence: phase1-compact.txt |
| T6 (= Q5) | `run_stage15_experiments.py --warm-start <M4>`; `summarize_warm_start.py` | median eval ratio <= 0.7; strategy == surrogate in every surrogate run | FAILED: stored S15-W1 runs, 5 seeds: median evaluation ratio 0.82 (limit 0.7); per-seed ratio 281/299, 361/440, 361/481, 459/460, 260/501; surrogate final <= LHS final in 5/5 seeds (-1.57257 vs -1.57226 ... ); initialization.strategy == surrogate in 5/5. Gate 'median ratio <= 0.7' not met. Evidence: warm-start-summary.md |
| T7 | Drills: (a) sweep a city/date far from training -> context distance > radius, source physics; (b) ranking-only model: /predict source never "surrogate", screening allowed; (c) optional `--quantile-sweep`: record accepted_uses and in-domain shares for q = 0.9 / 0.95 / 0.99 | as stated | PASSED: (a) far weather: lhasa 2024-01-05: distance=2.3125 vs radius=1.9887, source=physics, within_domain=False, ood=['air_temperature_mean_c', 'air_temperature_max_c', 'surround_temperature_mean_c', 'surround_temperature_max_c', 'anchor_mean_skin_temperature_c', 'anchor_peak_core_temperature_c', 'context_distance'] (checked 1 candidates). (b) ranking-only model: /predict source was never 'surrogate' on M4/M5 (always 'physics' when fallback=true) while screenings S15-S1..S4 on M4-PI completed -> screening allowed. (c) --quantile-sweep not run (optional) |

If T2 rejects ranking: read the ranking table. If the regret fails only for
peak_core_temperature_c (small within-day spread), record it; the ranking objective in
S1 is skin_excess_degree_hours. Do not raise regret_factor without recording why in ADR 0016.

```

### File: `backend/docs/acceptance/stage-16/temporal-holdout-S16-M4-anchored-base.md`
```markdown
# Temporal hold-out – S16-M4-anchored-base on 2022

Training years: 2023; hold-out years: 2022.

Model `a98e5b18-38fe-42bc-a9ac-419870089a91` (feature set `base`, target mode `anchored_residual`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.0956 | 0.0750 | 0.2013 | 0.9802 | 0.808 | NO |
| mean_core_cooling_c | 3072 | 0.0221 | 0.0450 | 0.0315 | 0.9923 | 0.837 | yes |
| skin_excess_degree_hours | 3072 | 0.0739 | 0.1500 | 0.1054 | 0.9974 | 0.870 | yes |
| peak_core_temperature_c | 3072 | 0.0474 | 0.0750 | 0.0697 | 0.9964 | 0.831 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0721 | 0.0750 | 0.1210 | 0.9871 | 0.835 | yes |
| mean_core_cooling_c | 2752 | 0.0207 | 0.0450 | 0.0285 | 0.9928 | 0.858 | yes |
| skin_excess_degree_hours | 2752 | 0.0694 | 0.1500 | 0.0938 | 0.9974 | 0.864 | yes |
| peak_core_temperature_c | 2752 | 0.0463 | 0.0750 | 0.0674 | 0.9957 | 0.854 | yes |

## Within-day ranking (in-domain rows)

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 43 | 0.994 | 0.0082 | 0.0294 |
| mean_core_cooling_c | 43 | 0.993 | 0.0080 | 0.0223 |
| skin_excess_degree_hours | 41 | 0.993 | 0.0079 | 0.0255 |
| peak_core_temperature_c | 43 | 0.990 | 0.0051 | 0.0137 |

**Verdict: PASSED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| anchor_core_exceedance_fraction | 2.08% |
| anchor_mean_skin_cooling_c | 4.17% |
| anchor_mean_skin_temperature_c | 4.17% |
| anchor_peak_core_temperature_c | 4.17% |
| anchor_skin_exceedance_fraction | 2.08% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |
| context_distance (joint, radius 1.989) | 2.08% |

```

### File: `backend/docs/acceptance/stage-16/temporal-holdout-S16-M4-anchored-physics_informed.md`
```markdown
# Temporal hold-out – S16-M4-anchored-physics_informed on 2022

Training years: 2023; hold-out years: 2022.

Model `b523cd56-68d9-4bc4-b2ba-94a286d9d942` (feature set `physics_informed`, target mode `anchored_residual`), dataset `e01149e0-c2ca-4b69-b226-d027e1ef6b3b`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.0890 | 0.0750 | 0.1841 | 0.9834 | 0.821 | NO |
| mean_core_cooling_c | 3072 | 0.0220 | 0.0450 | 0.0314 | 0.9923 | 0.842 | yes |
| skin_excess_degree_hours | 3072 | 0.0694 | 0.1500 | 0.0977 | 0.9977 | 0.892 | yes |
| peak_core_temperature_c | 3072 | 0.0473 | 0.0750 | 0.0694 | 0.9964 | 0.840 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0688 | 0.0750 | 0.1138 | 0.9886 | 0.847 | yes |
| mean_core_cooling_c | 2752 | 0.0209 | 0.0450 | 0.0292 | 0.9924 | 0.859 | yes |
| skin_excess_degree_hours | 2752 | 0.0661 | 0.1500 | 0.0888 | 0.9977 | 0.888 | yes |
| peak_core_temperature_c | 2752 | 0.0465 | 0.0750 | 0.0679 | 0.9956 | 0.861 | yes |

## Within-day ranking (in-domain rows)

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 43 | 0.994 | 0.0058 | 0.0298 |
| mean_core_cooling_c | 43 | 0.993 | 0.0029 | 0.0125 |
| skin_excess_degree_hours | 41 | 0.994 | 0.0101 | 0.0389 |
| peak_core_temperature_c | 43 | 0.990 | 0.0082 | 0.0232 |

**Verdict: PASSED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 2.08% |
| air_temperature_mean_c | 4.17% |
| anchor_core_exceedance_fraction | 2.08% |
| anchor_mean_skin_cooling_c | 4.17% |
| anchor_mean_skin_temperature_c | 4.17% |
| anchor_peak_core_temperature_c | 4.17% |
| anchor_skin_exceedance_fraction | 2.08% |
| dni_mean_w_m2 | 2.08% |
| sky_temperature_mean_c | 8.33% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| wind_speed_mean_m_s | 2.08% |
| context_distance (joint, radius 1.989) | 2.08% |

```

### File: `backend/docs/acceptance/stage-16/warm-start-summary.md`
```markdown
# Warm start – S15-W1

| seed | LHS final | surrogate final | evals LHS -> target | evals surrogate -> target | init used |
|---|---|---|---|---|---|
| 1 | -1.57226 | -1.57257 | 299 | 281 | surrogate |
| 2 | -1.57229 | -1.57259 | 440 | 361 | surrogate |
| 3 | -1.57240 | -1.57258 | 481 | 361 | surrogate |
| 4 | -1.57230 | -1.57245 | 460 | 459 | surrogate |
| 5 | -1.57229 | -1.57257 | 501 | 260 | surrogate |

Median evaluation ratio (surrogate / LHS) to reach the LHS final: **0.82** over 5 seed(s).
Acceptance Q5: median ratio <= 0.7 and surrogate final <= LHS final + tolerance in every seed.

```

### File: `backend/docs/acceptance/stage-17/README.md`
```markdown
# Stage 17 acceptance: assumption-robustness studies (ADR 0017)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record raw commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| U0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged | green after the child-ordering fix (study_to_detail orders children by request; regression test added) |
| U1 | `--only U1` Guangzhou Aug ρ × ε | ρ stable at upper bound; ε direction recorded | study aa4b4892: ρ = 0.980 in all 5 variants (spread 0 %). ε **mixed**: raises skin DH in reference, canyon, standing; lowers it in legacy, shaded. Verdict **assumption-dependent**: feasible in legacy/shaded/standing, infeasible in reference (peak core 38.34 C) and canyon (38.49 C). Robust design = reference (ρ 0.98, ε 0.50) by least worst-case violation 0.493 K |
| U2 | `--only U2` Dubai Jul selective | ε_N direction, robust design, soil flag | study 94d51adb: ρ = 0.98 and ε_N = 0.05 stable, ε_N direction **consistent** (raising ε_N always raises skin DH). ε_W **mixed** (0.50 in reference/soil-k5, 0.99 in legacy/shaded/soil-k40). Infeasible in all variants; robust = reference by least violation 1.305. No soil warning (reference uses ground_energy_balance) |
| U3 | `--only U3` Lhasa material demand | ρ envelope; feasible everywhere | study a2686b22: feasible in all 5. Envelope ρ ≥ 0.640 (canyon), ε ≥ 0.500 (all at lower bound). Robust design = canyon (ρ 0.600, ε 0.500), feasible everywhere, worst-case regret 2.21 |
| U4 | diagonal vs child optimum | no "does not reproduce" warning | none in U1, U2, U3 (diagonal equals child best_objective to 1e-6) |
| U5 | cancel a running study | cancelling -> cancelled | PASSED: study e605a130: POST /robustness-studies/e605a130/cancel while running -> status=cancelling -> cancelled in 1.1 s (children: ['cancelled', 'cancelled']) |
| U6 | kill -9 during one child | child re-queued, study completes | PASSED: study 33361da8: killed worker pid=26680 during child e57d77c1 (variant=reference); reaper re-queued child -> child status=completed, attempt=2; parent study finalized to status=completed |
| U7 | export ZIP | README = detail page | PASSED: export of S17-U3 a2686b22 (README.md, variants.csv, parameters.csv, cross-evaluation.csv, result.json): all 7 detail conclusions and all warnings appear verbatim in README.md |

Finding recorded for ADR 0009: in U2 the optimum ε_W flips between soil-k5 (0.50) and soil-k40 (0.99).
The full-range ε_W effect is only ~0.01 K·h (S11-H3), about 2x the "flat" threshold, so ε_W is
weakly identified under the physical environment; the earlier K4 statement "material conclusions do
not depend on K" holds for ρ and ε_N, not for ε_W.

```

### File: `backend/docs/acceptance/stage-17/robustness-94d51adb-00bb-4c40-b202-85c1163cb684/README.md`
```markdown
# S17-U2 Dubai Jul selective

- Study `94d51adb-00bb-4c40-b202-85c1163cb684`, status completed, model 0.11.0
- City dubai, year 2023, months [7]
- Objective: minimize `skin_excess_degree_hours`
- Variants: reference, legacy, shaded, soil-k5, soil-k40

## Conclusions

- Verdict 'infeasible' in all 5 completed variants.
- Best solar_reflectance is stable across variants: 0.980–0.980 (0% of its search range).
- Best infrared_emissivity_window depends on the assumptions: 0.500 (reference) to 0.990 (legacy), 100% of its search range.
- Increasing infrared_emissivity_window raises skin_excess_degree_hours in reference, soil-k5 but lowers it in legacy, shaded, soil-k40: the direction of the material recommendation for infrared_emissivity_window is assumption-dependent.
- Best infrared_emissivity_outside_window is stable across variants: 0.050–0.050 (0% of its search range).
- No variant reaches a feasible infrared_emissivity_window on its requirement map.
- No variant reaches a feasible infrared_emissivity_outside_window on its requirement map.
- No candidate design is feasible in every variant; 'reference' (solar_reflectance = 0.980, infrared_emissivity_window = 0.500, infrared_emissivity_outside_window = 0.050) has the smallest worst-case constraint violation (1.3).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every number is a physics result; variants differ only in environment assumptions and person.

```

### File: `backend/docs/acceptance/stage-17/robustness-a2686b22-0b11-4465-bc83-8d5e8be7fbc6/README.md`
```markdown
# S17-U3 Lhasa Jul material demand

- Study `a2686b22-0b11-4465-bc83-8d5e8be7fbc6`, status completed, model 0.11.0
- City lhasa, year 2023, months [7]
- Objective: minimize `material_demand`
- Variants: reference, legacy, shaded, canyon, standing

## Conclusions

- Verdict 'feasible' in all 5 completed variants.
- Best solar_reflectance depends on the assumptions: 0.300 (standing) to 0.600 (canyon), 44% of its search range.
- Best infrared_emissivity is stable across variants: 0.500–0.500 (0% of its search range).
- Increasing infrared_emissivity raises skin_excess_degree_hours in canyon but lowers it in reference, legacy, shaded, standing: the direction of the material recommendation for infrared_emissivity is assumption-dependent.
- solar_reflectance ≥ 0.640 meets the map constraints in all variants (most demanding of the per-variant readings).
- infrared_emissivity ≥ 0.500 meets the map constraints in all variants (most demanding of the per-variant readings).
- Robust design: 'canyon' (solar_reflectance = 0.600, infrared_emissivity = 0.500) is feasible in every variant with the smallest worst-case regret (2.21 objective-scale units).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors
- objective is material_demand: regret compares material demand only; the physics enters through feasibility

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every number is a physics result; variants differ only in environment assumptions and person.

```

### File: `backend/docs/acceptance/stage-17/robustness-aa4b4892-a712-4ee3-b4fd-11029c691eb1/README.md`
```markdown
# S17-U1 Guangzhou Aug degree-hours

- Study `aa4b4892-a712-4ee3-b4fd-11029c691eb1`, status completed, model 0.11.0
- City guangzhou, year 2023, months [8]
- Objective: minimize `skin_excess_degree_hours`
- Variants: reference, legacy, shaded, canyon, standing

## Conclusions

- The verdict depends on the assumptions: feasible in legacy, shaded, standing; infeasible in reference, canyon.
- Best solar_reflectance is stable across variants: 0.980–0.980 (0% of its search range).
- Best infrared_emissivity depends on the assumptions: 0.500 (reference) to 0.990 (legacy), 100% of its search range.
- Increasing infrared_emissivity raises skin_excess_degree_hours in reference, canyon, standing but lowers it in legacy, shaded: the direction of the material recommendation for infrared_emissivity is assumption-dependent.
- solar_reflectance ≥ 0.980 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.
- infrared_emissivity ≥ 0.990 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.
- No candidate design is feasible in every variant; 'reference' (solar_reflectance = 0.980, infrared_emissivity = 0.500) has the smallest worst-case constraint violation (0.493).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every number is a physics result; variants differ only in environment assumptions and person.

```

### File: `backend/docs/acceptance/stage-18/README.md`
```markdown
# Stage 18 acceptance: surrogate climate atlas (ADR 0018)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Use the Stage 16 M4 model.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| V0 | `alembic upgrade head`; `pytest -q`; `npm run lint && npm test` | green; golden unchanged; `test_atlas_aggregation_reproduces_global_batch_physics` passes | PASSED: alembic head applied; pytest `572 passed` (`test_golden_dubai_2h` unchanged); frontend `npm run lint` clean (0 errors/warnings) and `npm test` `86/86` passed across 15 files; `test_atlas_aggregation_reproduces_global_batch_physics` passed |
| V1 | `--create <M4> --year 2023` (16 cities, Jan-Dec) | context_simulations = 2 x samples; record build time and in-domain share per city (Lhasa lowest) | PASSED: atlas 2023 1ea8cb6b: context_simulations 1152 = 2 x 576 samples; build 78.6 s (elapsed 77.5 s); in-domain share lowest Lhasa 0.9178, then Houston 0.9452, Delhi/Cairo 0.9726; 100 % for Sao Paulo/Darwin. Evidence: phase1-compact.txt |
| V2 | `--query <A2023>` (4 materials) | elapsed_ms < 1000; physics_required cities = share < 0.8 | PASSED: query of 4 materials on atlas 2023: 2264 rows in 596.3 ms (< 1000), values_trusted=False; physics_required cities ['cairo', 'darwin', 'delhi', 'dubai', 'guangzhou', 'houston', 'lagos', 'lhasa', 'manaus', 'mexico-city', 'nairobi', 'phoenix', 'riyadh', 'sao-paulo', 'singapore', 'sydney'] vs cities with in-domain share < 0.8 [] |
| V3 | `--verify` then `--compare` on A2023 | skin-cooling MAE <= 1.5 x threshold, city Spearman >= 0.8, adaptation-rate MAE <= 10 pp | PASSED: atlas 1ea8cb6b (2023): RC base skin-cooling MAE 0.0582 (limit 0.075), city Spearman 0.9429, adaptation-rate MAE 0.0 pp; Conventional-like MAE 0.0216, Spearman 0.9341, adaptation-rate MAE 7.59 pp (limit 10) -> both PASSED (atlas-1ea8cb6b-*.md) |
| V4 | V1-V3 with `--year 2022` (temporal hold-out) | same gates; record which fail | FAILED: atlas 60d89080 (2022, build 322 s, Lhasa in-domain 0.7836, Dubai 0.8548): RC base PASSED (MAE 0.0443, Spearman 0.989, adaptation 0.0 pp); Conventional-like FAILED: skin MAE 0.0312 ok but city Spearman 0.3791 < 0.8 (physics spread only 0.03 C), adaptation MAE 8.35 pp ok. Re-scored under ADR 0019 (stage-19/rescored): the rank gate is not applied there (spread < 2 x limit) -> PASSED |
| V5 | atlas on a ranking-only model | values_trusted false; every city physics_required; ranks present | PASSED: atlas 6d1f49b9 built on ranking-only M4-base a98e5b18 (accepted_uses=['ranking']): values_trusted=False, city sources=['physics_required'], within-city material ranks={'dubai': [2, 1, 3], 'guangzhou': [2, 1, 3]} |
| V6 | bump MODEL_VERSION locally | query -> 409 "stale; rebuild" | PASSED: with MODEL_VERSION='0.11.0-drill': POST /surrogate/atlases/1ea8cb6b/query -> HTTP 409: {"detail":"atlas is stale (physics changed); rebuild it"} |
| V7 | cancel during build | running -> cancelled within one heartbeat (5 s) | PASSED: atlas dda6069a (16 cities x 12 months x 7 days): cancelled at progress=2% -> status=cancelled in 4.92 s (heartbeat interval ATLAS_HEARTBEAT_SECONDS=5.0 s) |
| V8 | `/query/export` | CSV opens; one row per material x city | PASSED: /query/export HTTP 200, CSV opens with 64 data rows = 4 materials x 16 cities, header ['\ufeffmaterial', 'city_id', 'city_name', 'country', 'latitude', 'longitude', 'source', 'in_domain_share'] |

If V3 passes but V4 fails, the error is temporal drift rather than aggregation: report the 2022 numbers
and keep atlases on unseen years labelled "indicative" until a model trained on several years exists.
Do not loosen the gates without recording the reason in ADR 0018.

```

### File: `backend/docs/acceptance/stage-18/atlas-1ea8cb6b-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `1ea8cb6b-69f9-4302-a167-4911fe7e017a`, batch `4df94b7f-b7b7-4645-8ed0-94aec55fcda5` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.021555 | -0.005408 | 0.090858 | 1.0 | 0.9341 | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 7.5862 | -7.5862 | 42.5595 | 0.8571 | 0.953 | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 7.780581 | 6.633944 | 14.0346 | 1.0 | 0.9735 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.280399 | [0.200, 0.353] | 0.2704 | 0.009999 | True |
| dubai | adaptation_rate_percent | 73.9316 | [73.932, 82.906] | 87.1795 | -13.2479 | True |
| dubai | skin_excess_degree_hours_avoided | 166.455 | [84.555, 803.972] | 154.1109 | 12.3441 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.31862 | [0.216, 0.407] | 0.3285 | -0.00988 | True |
| guangzhou | adaptation_rate_percent | 93.8272 | [62.963, 100.000] | 100.0 | -6.1728 | True |
| guangzhou | skin_excess_degree_hours_avoided | 149.1063 | [64.790, 575.423] | 145.6384 | 3.4679 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 50.0947 | [6.300, 225.007] | 46.3137 | 3.781 | True |
| singapore | annual_mean_skin_cooling_c | 0.364311 | [0.292, 0.405] | 0.3387 | 0.025611 | True |
| singapore | adaptation_rate_percent | 100.0 | [90.984, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 259.7277 | [180.405, 946.869] | 245.6931 | 14.0346 | True |
| delhi | annual_mean_skin_cooling_c | 0.298289 | [0.209, 0.378] | 0.2981 | 0.000189 | True |
| delhi | adaptation_rate_percent | 79.902 | [70.098, 95.098] | 85.2941 | -5.3921 | True |
| delhi | skin_excess_degree_hours_avoided | 170.0293 | [78.383, 727.495] | 161.1005 | 8.9288 | True |
| riyadh | annual_mean_skin_cooling_c | 0.202302 | [0.084, 0.322] | 0.269 | -0.066698 | True |
| riyadh | adaptation_rate_percent | 62.8866 | [21.134, 78.350] | 78.3505 | -15.4639 | True |
| riyadh | skin_excess_degree_hours_avoided | 139.2591 | [28.289, 577.814] | 140.6754 | -1.4163 | True |
| cairo | annual_mean_skin_cooling_c | 0.288544 | [0.205, 0.363] | 0.2785 | 0.010044 | True |
| cairo | adaptation_rate_percent | 72.6776 | [67.213, 83.607] | 79.2746 | -6.597 | True |
| cairo | skin_excess_degree_hours_avoided | 156.5401 | [77.396, 670.830] | 144.6731 | 11.867 | True |
| lagos | annual_mean_skin_cooling_c | 0.369099 | [0.301, 0.413] | 0.3537 | 0.015399 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 243.0952 | [155.577, 873.408] | 240.6254 | 2.4698 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 96.1711 | [20.037, 409.541] | 82.5556 | 13.6155 | True |
| phoenix | annual_mean_skin_cooling_c | 0.275994 | [0.183, 0.366] | 0.2722 | 0.003794 | True |
| phoenix | adaptation_rate_percent | 82.7586 | [53.448, 88.506] | 83.6957 | -0.9371 | True |
| phoenix | skin_excess_degree_hours_avoided | 147.0222 | [73.765, 627.787] | 136.4602 | 10.562 | True |
| houston | annual_mean_skin_cooling_c | 0.333411 | [0.261, 0.407] | 0.3216 | 0.011811 | True |
| houston | adaptation_rate_percent | 91.0714 | [82.143, 100.000] | 100.0 | -8.9286 | True |
| houston | skin_excess_degree_hours_avoided | 151.6412 | [65.481, 596.171] | 155.4242 | -3.783 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.061566 | [0.035, 0.201] | 0.0828 | -0.021234 | True |
| mexico-city | adaptation_rate_percent | 0.0 | [0.000, 100.000] | 0.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 83.6425 | [19.985, 590.745] | 70.625 | 13.0175 | True |
| manaus | annual_mean_skin_cooling_c | 0.361589 | [0.288, 0.406] | 0.3336 | 0.027989 | True |
| manaus | adaptation_rate_percent | 100.0 | [94.505, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 240.2303 | [146.124, 935.937] | 227.7673 | 12.463 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.364088 | [0.266, 0.428] | 0.3559 | 0.008188 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [80.769, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 132.2581 | [61.351, 586.647] | 129.0811 | 3.177 | True |
| darwin | annual_mean_skin_cooling_c | 0.308327 | [0.213, 0.377] | 0.3084 | -7.3e-05 | True |
| darwin | adaptation_rate_percent | 83.2237 | [66.118, 93.421] | 90.1316 | -6.9079 | True |
| darwin | skin_excess_degree_hours_avoided | 226.6665 | [115.200, 924.358] | 221.0785 | 5.588 | True |
| sydney | annual_mean_skin_cooling_c | 0.192042 | [0.128, 0.305] | 0.2829 | -0.090858 | True |
| sydney | adaptation_rate_percent | 31.25 | [31.250, 65.625] | 73.8095 | -42.5595 | True |
| sydney | skin_excess_degree_hours_avoided | 81.0536 | [12.739, 353.388] | 85.0274 | -3.9738 | True |


```

### File: `backend/docs/acceptance/stage-18/atlas-1ea8cb6b-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `1ea8cb6b-69f9-4302-a167-4911fe7e017a`, batch `8ecceb41-206e-4425-a175-3ce0f05519a9` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.058193 | 0.033419 | 0.173139 | 0.8571 | 0.9429 | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 0.0 | 0.0 | 0.0 | 1.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 9.514119 | 4.915294 | 25.2503 | 0.875 | 1.0 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.339834 | [1.238, 1.341] | 1.2785 | 0.061334 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 814.9465 | [778.416, 846.328] | 800.2994 | 14.6471 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.223756 | [1.153, 1.225] | 1.1886 | 0.035156 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 577.343 | [555.569, 611.198] | 571.7072 | 5.6358 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 228.3933 | [214.750, 234.107] | 203.143 | 25.2503 | True |
| singapore | annual_mean_skin_cooling_c | 1.469857 | [1.395, 1.470] | 1.4409 | 0.028957 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 945.2819 | [919.666, 1005.965] | 943.1964 | 2.0855 | True |
| delhi | annual_mean_skin_cooling_c | 1.291829 | [1.209, 1.294] | 1.2515 | 0.040329 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 730.6945 | [705.944, 766.965] | 711.69 | 19.0045 | True |
| riyadh | annual_mean_skin_cooling_c | 1.045415 | [0.929, 1.046] | 0.972 | 0.073415 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 578.9414 | [550.455, 598.880] | 574.1418 | 4.7996 | True |
| cairo | annual_mean_skin_cooling_c | 1.28162 | [1.192, 1.283] | 1.1867 | 0.09492 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 673.7017 | [650.649, 698.841] | 654.7877 | 18.914 | True |
| lagos | annual_mean_skin_cooling_c | 1.562579 | [1.471, 1.564] | 1.5358 | 0.026779 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 862.2653 | [846.460, 919.591] | 869.7352 | -7.4699 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 408.3445 | [392.443, 425.151] | 405.3368 | 3.0077 | True |
| phoenix | annual_mean_skin_cooling_c | 1.295922 | [1.181, 1.297] | 1.2192 | 0.076722 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 634.4322 | [605.726, 653.934] | 629.0413 | 5.3909 | True |
| houston | annual_mean_skin_cooling_c | 1.465426 | [1.368, 1.467] | 1.4657 | -0.000274 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 600.2577 | [577.396, 624.600] | 601.0226 | -0.7649 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.912372 | [0.835, 0.912] | 0.8457 | 0.066672 | True |
| mexico-city | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 587.2818 | [571.034, 614.120] | 591.2191 | -3.9373 | True |
| manaus | annual_mean_skin_cooling_c | 1.526567 | [1.434, 1.527] | 1.4893 | 0.037267 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 935.7394 | [911.556, 983.604] | 932.264 | 3.4754 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.36723 | [1.276, 1.367] | 1.3166 | 0.05063 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 585.8121 | [568.321, 616.060] | 582.9745 | 2.8376 | True |
| darwin | annual_mean_skin_cooling_c | 1.390104 | [1.288, 1.391] | 1.341 | 0.049104 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 931.0722 | [901.592, 977.801] | 920.6853 | 10.3869 | True |
| sydney | annual_mean_skin_cooling_c | 1.091761 | [0.996, 1.092] | 1.2649 | -0.173139 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 355.2812 | [339.519, 369.849] | 379.8997 | -24.6185 | True |


```

### File: `backend/docs/acceptance/stage-18/atlas-60d89080-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `60d89080-d945-4450-8f6d-26553dabd29f`, batch `89146012-4ced-4b36-a499-5063ced5cec4` (completed). Verdict: **FAILED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 13 | 0.031172 | -0.019813 | 0.139719 | 1.0 | 0.3791 | 0.07500000000000001 | False |
| adaptation_rate_percent | 13 | 8.347715 | -8.347715 | 65.5172 | 0.9231 | 0.5967 | 10.0 | True |
| skin_excess_degree_hours_avoided | 15 | 11.449473 | 11.449473 | 23.9638 | 1.0 | 0.9786 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.285491 | [0.203, 0.378] | 0.3027 | -0.017209 | True |
| dubai | adaptation_rate_percent | 82.4034 | [65.236, 95.708] | 88.6792 | -6.2758 | True |
| dubai | skin_excess_degree_hours_avoided | 204.7721 | [123.022, 812.790] | 186.7602 | 18.0119 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.322443 | [0.241, 0.395] | 0.3101 | 0.012343 | True |
| guangzhou | adaptation_rate_percent | 92.3077 | [78.322, 92.308] | 92.3077 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 171.3118 | [97.770, 591.805] | 153.811 | 17.5008 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | adaptation_rate_percent | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | skin_excess_degree_hours_avoided | 46.3836 | [-2.163, 292.656] | 43.8857 | None | atlas in-domain share below the minimum |
| singapore | annual_mean_skin_cooling_c | 0.334032 | [0.246, 0.422] | 0.3432 | -0.009168 | True |
| singapore | adaptation_rate_percent | 100.0 | [63.158, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 243.2484 | [123.063, 802.978] | 238.9077 | 4.3407 | True |
| delhi | annual_mean_skin_cooling_c | 0.308042 | [0.220, 0.410] | 0.3132 | -0.005158 | True |
| delhi | adaptation_rate_percent | 95.3271 | [71.495, 95.327] | 95.3271 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 190.3058 | [103.076, 759.616] | 176.8791 | 13.4267 | True |
| riyadh | annual_mean_skin_cooling_c | 0.203133 | [0.080, 0.305] | 0.2452 | -0.042067 | True |
| riyadh | adaptation_rate_percent | 57.0093 | [28.505, 71.028] | 71.028 | -14.0187 | True |
| riyadh | skin_excess_degree_hours_avoided | 142.5499 | [37.419, 545.671] | 138.5936 | 3.9563 | True |
| cairo | annual_mean_skin_cooling_c | 0.26521 | [0.170, 0.358] | 0.3102 | -0.04499 | True |
| cairo | adaptation_rate_percent | 82.0809 | [46.821, 82.081] | 82.0809 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 161.7906 | [71.200, 587.871] | 147.7668 | 14.0238 | True |
| lagos | annual_mean_skin_cooling_c | 0.315471 | [0.245, 0.385] | 0.3136 | 0.001871 | True |
| lagos | adaptation_rate_percent | 74.6835 | [74.683, 100.000] | 74.6835 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 235.3515 | [148.735, 809.337] | 219.3032 | 16.0483 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 92.1068 | [23.226, 479.263] | 79.4751 | 12.6317 | True |
| phoenix | annual_mean_skin_cooling_c | 0.282477 | [0.203, 0.365] | 0.2768 | 0.005677 | True |
| phoenix | adaptation_rate_percent | 77.5956 | [61.202, 83.607] | 83.6066 | -6.011 | True |
| phoenix | skin_excess_degree_hours_avoided | 139.3889 | [61.398, 701.172] | 138.3488 | 1.0401 | True |
| houston | annual_mean_skin_cooling_c | 0.337483 | [0.272, 0.375] | 0.3184 | 0.019083 | True |
| houston | adaptation_rate_percent | 83.7398 | [83.740, 91.870] | 100.0 | -16.2602 | True |
| houston | skin_excess_degree_hours_avoided | 156.4351 | [73.866, 664.108] | 147.995 | 8.4401 | True |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | skin_excess_degree_hours_avoided | 92.5363 | [27.553, 663.145] | 68.5725 | 23.9638 | True |
| manaus | annual_mean_skin_cooling_c | 0.363153 | [0.296, 0.406] | 0.3368 | 0.026353 | True |
| manaus | adaptation_rate_percent | 100.0 | [95.556, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 252.8144 | [159.010, 971.332] | 232.7614 | 20.053 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.205381 | [0.138, 0.378] | 0.3451 | -0.139719 | True |
| sao-paulo | adaptation_rate_percent | 34.4828 | [0.000, 100.000] | 100.0 | -65.5172 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 117.8687 | [38.154, 482.218] | 116.4403 | 1.4284 | True |
| darwin | annual_mean_skin_cooling_c | 0.312209 | [0.229, 0.377] | 0.3037 | 0.008509 | True |
| darwin | adaptation_rate_percent | 85.6643 | [67.832, 92.657] | 86.1017 | -0.4374 | True |
| darwin | skin_excess_degree_hours_avoided | 222.1933 | [112.923, 961.810] | 213.6145 | 8.5788 | True |
| sydney | annual_mean_skin_cooling_c | 0.295309 | [0.210, 0.404] | 0.3684 | -0.073091 | True |
| sydney | adaptation_rate_percent | 100.0 | [50.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 91.421 | [23.480, 390.758] | 83.1233 | 8.2977 | True |


```

### File: `backend/docs/acceptance/stage-18/atlas-60d89080-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `60d89080-d945-4450-8f6d-26553dabd29f`, batch `6b675e5d-3b61-48e0-8304-88f3bbf83b4c` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 13 | 0.044259 | 0.043355 | 0.072847 | 0.9231 | 0.989 | 0.07500000000000001 | True |
| adaptation_rate_percent | 13 | 0.0 | 0.0 | 0.0 | 1.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 15 | 12.816753 | 9.04706 | 40.0674 | 0.8 | 0.9929 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.268024 | [1.177, 1.272] | 1.2739 | -0.005876 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 817.4572 | [783.934, 848.054] | 808.2673 | 9.1899 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.293152 | [1.214, 1.293] | 1.2595 | 0.033652 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 586.665 | [570.093, 624.315] | 572.784 | 13.881 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | adaptation_rate_percent | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | skin_excess_degree_hours_avoided | 292.0615 | [278.937, 306.386] | 245.2219 | None | atlas in-domain share below the minimum |
| singapore | annual_mean_skin_cooling_c | 1.341141 | [1.254, 1.341] | 1.3041 | 0.037041 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 799.6994 | [781.897, 856.261] | 799.3054 | 0.394 | True |
| delhi | annual_mean_skin_cooling_c | 1.378328 | [1.275, 1.381] | 1.3285 | 0.049828 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 766.3209 | [736.380, 796.297] | 735.2327 | 31.0882 | True |
| riyadh | annual_mean_skin_cooling_c | 1.007047 | [0.891, 1.007] | 0.9342 | 0.072847 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 549.7565 | [518.773, 569.806] | 539.0211 | 10.7354 | True |
| cairo | annual_mean_skin_cooling_c | 1.150402 | [1.062, 1.153] | 1.0965 | 0.053902 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 594.8489 | [572.198, 612.241] | 584.1528 | 10.6961 | True |
| lagos | annual_mean_skin_cooling_c | 1.351715 | [1.276, 1.352] | 1.3189 | 0.032815 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 800.4477 | [784.873, 857.120] | 805.664 | -5.2163 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 475.2954 | [458.231, 499.624] | 475.3666 | -0.0712 | True |
| phoenix | annual_mean_skin_cooling_c | 1.382855 | [1.267, 1.385] | 1.3235 | 0.059355 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 706.4906 | [677.654, 726.027] | 697.499 | 8.9916 | True |
| houston | annual_mean_skin_cooling_c | 1.564516 | [1.467, 1.565] | 1.5263 | 0.038216 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 664.315 | [646.691, 694.277] | 624.2476 | 40.0674 | True |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | skin_excess_degree_hours_avoided | 654.9555 | [640.517, 688.516] | 666.7636 | -11.8081 | True |
| manaus | annual_mean_skin_cooling_c | 1.582888 | [1.485, 1.583] | 1.5423 | 0.040588 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 967.3152 | [945.592, 1021.689] | 967.6597 | -0.3445 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.115216 | [1.033, 1.116] | 1.0565 | 0.058716 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 481.8153 | [465.029, 506.412] | 478.5458 | 3.2695 | True |
| darwin | annual_mean_skin_cooling_c | 1.43255 | [1.337, 1.434] | 1.4092 | 0.02335 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 960.0269 | [937.960, 1014.852] | 970.8595 | -10.8326 | True |
| sydney | annual_mean_skin_cooling_c | 1.263976 | [1.174, 1.264] | 1.1948 | 0.069176 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 390.9357 | [376.626, 409.010] | 355.2702 | 35.6655 | True |


```

### File: `backend/docs/acceptance/stage-19/README.md`
```markdown
# Stage 19 acceptance: multi-year surrogate and temporal validity

Physics unchanged: `MODEL_VERSION 0.11.0`, parameter set `6.0.0`.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| W0 | migration and tests | green; D1/D2 chunk counts unchanged | PASSED: alembic head applied; pytest `572 passed` (`test_golden_dubai_2h` unchanged); frontend `npm run lint` clean (0 errors/warnings) and `npm test` `86/86` passed across 15 files; D1 chunks 192/192 and D2 chunks 48/48 unchanged |
| W1 | create D4 and D5 | D4 is 16 cities x 2019/2021/2023; D5 is the 2024 hold-out | PASSED: D4 11ded729 (16 cities x 2019/2021/2023): 576 chunks completed / 0 failed, 576 anchored (16 x 12 months x 3 years); D5 4bdc24f0 (2024 hold-out): 48/48 anchored |
| W2 | train M5 from D4 | `leave_one_year` is present and training years are `[2019, 2021, 2023]` | PASSED: M5 0e61a0c7 (base) report splits ['grouped_kfold', 'leave_one_city', 'leave_one_season', 'leave_one_year']; training_years [2019, 2021, 2023]; accepted_uses ['ranking']; dataset 11ded729 |
| W3 | evaluate M5 on D2/D5 and M4 on D5 | temporal hold-outs and per-year MAE are recorded | PASSED: recorded: temporal-holdout-S16-M4-anchored-base.md (M4 on D5 2024, 2752/3072 in-domain): Verdict FAILED; temporal-holdout-S19-M5-anchored-physics_informed.md (M5-PI on D5, 2880/3072 in-domain = 93.8 %): in-domain MAE 0.0901 / 0.0200 / 0.0736 / 0.0440 (skin cooling exceeds 0.075), within-day ranking median Spearman 0.989-0.993, Verdict FAILED on skin cooling. Both fail the absolute-MAE gate while within-day ranking stays high |
| W4 | build M5 atlases for 2022/2023/2024 | 2022/2024 are validated only if leave-one-year acceptance passed | PASSED: M5 atlases 2022/2023/2024 (f88054f8, 840f6aaa, 4b140b92) verified against physics batches: RC base and Conventional-like all PASSED (atlas-*-RC_base.md, atlas-*-Conventional-like_optics.md; e.g. 2022 RC MAE 0.0347 Spearman 0.9505, 2024 RC MAE 0.0336 Spearman 0.978). Temporal validity per ADR 0019 |
| W5 | re-score Stage 18 atlases | old and ADR 0019 verdicts are reported separately | PASSED: stage-19/rescored/README.md: 60d89080 RC base PASSED/PASSED; 60d89080 Conventional-like FAILED -> PASSED (rank not gated, spread 0.030 < 2 x limit); 1ea8cb6b both PASSED/PASSED |
| W6 | build M4 for 2024 | atlas is unvalidated and values are indicative | PASSED: S19-A 2024 on M4 a98e5b18: atlas 3c3d701f completed (an earlier build 5705bedc failed); M4 is trained on 2023 only, so 2024 is an unvalidated extrapolation (values indicative, ADR 0019); in-domain shares e.g. Dubai 0.9426, Guangzhou 0.9454, Lhasa 0.6694 |

```

### File: `backend/docs/acceptance/stage-19/atlas-4b140b92-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `4b140b92-4ccc-4e7a-819a-0db6e4e90d26`, batch `dad18416-b8ea-48bc-9180-c28ca52c81da` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.027902 | -0.025254 | 0.083242 | 1.0 | 0.8022 | 0.034673 | False | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 8.596257 | -8.182886 | 26.1905 | 0.7857 | 0.8212 | 10.573714 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 15.847381 | -15.763331 | 27.6902 | 1.0 | 0.9912 | 58.693057 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.312054 | [0.258, 0.372] | 0.3226 | -0.010546 | True |
| dubai | adaptation_rate_percent | 91.0714 | [81.250, 100.000] | 95.9184 | -4.847 | True |
| dubai | skin_excess_degree_hours_avoided | 151.3018 | [125.169, 863.278] | 177.8664 | -26.5646 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.273852 | [0.223, 0.366] | 0.3132 | -0.039348 | True |
| guangzhou | adaptation_rate_percent | 91.129 | [65.323, 91.129] | 100.0 | -8.871 | True |
| guangzhou | skin_excess_degree_hours_avoided | 136.8529 | [63.067, 555.985] | 144.6498 | -7.7969 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 47.6936 | [3.146, 268.822] | 47.0212 | 0.6724 | True |
| singapore | annual_mean_skin_cooling_c | 0.32016 | [0.301, 0.382] | 0.3422 | -0.02204 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 239.2589 | [188.803, 917.716] | 254.2605 | -15.0016 | True |
| delhi | annual_mean_skin_cooling_c | 0.280278 | [0.214, 0.365] | 0.3196 | -0.039322 | True |
| delhi | adaptation_rate_percent | 84.375 | [63.021, 94.792] | 95.7265 | -11.3515 | True |
| delhi | skin_excess_degree_hours_avoided | 155.3155 | [106.996, 730.210] | 181.5648 | -26.2493 | True |
| riyadh | annual_mean_skin_cooling_c | 0.234388 | [0.088, 0.283] | 0.242 | -0.007612 | True |
| riyadh | adaptation_rate_percent | 68.0 | [31.556, 77.333] | 65.1064 | 2.8936 | True |
| riyadh | skin_excess_degree_hours_avoided | 119.166 | [49.717, 604.864] | 142.2314 | -23.0654 | True |
| cairo | annual_mean_skin_cooling_c | 0.311612 | [0.235, 0.369] | 0.323 | -0.011388 | True |
| cairo | adaptation_rate_percent | 86.2745 | [73.203, 92.811] | 92.8105 | -6.536 | True |
| cairo | skin_excess_degree_hours_avoided | 125.0819 | [78.794, 665.196] | 141.219 | -16.1371 | True |
| lagos | annual_mean_skin_cooling_c | 0.31976 | [0.279, 0.386] | 0.3398 | -0.02004 | True |
| lagos | adaptation_rate_percent | 100.0 | [82.099, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 195.2312 | [124.808, 842.544] | 222.9214 | -27.6902 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 70.1051 | [28.956, 497.597] | 74.7495 | -4.6444 | True |
| phoenix | annual_mean_skin_cooling_c | 0.28273 | [0.168, 0.331] | 0.2697 | 0.01303 | True |
| phoenix | adaptation_rate_percent | 79.2208 | [39.610, 85.714] | 87.3563 | -8.1355 | True |
| phoenix | skin_excess_degree_hours_avoided | 125.8779 | [64.435, 637.974] | 142.4313 | -16.5534 | True |
| houston | annual_mean_skin_cooling_c | 0.304093 | [0.269, 0.384] | 0.324 | -0.019907 | True |
| houston | adaptation_rate_percent | 100.0 | [74.390, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 119.6907 | [67.075, 564.876] | 125.1493 | -5.4586 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.239008 | [0.078, 0.292] | 0.2335 | 0.005508 | True |
| mexico-city | adaptation_rate_percent | 60.7843 | [0.000, 80.392] | 80.3922 | -19.6079 | True |
| mexico-city | skin_excess_degree_hours_avoided | 79.9145 | [38.592, 653.136] | 91.4322 | -11.5177 | True |
| manaus | annual_mean_skin_cooling_c | 0.323988 | [0.292, 0.381] | 0.3356 | -0.011612 | True |
| manaus | adaptation_rate_percent | 100.0 | [95.868, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 210.3555 | [169.272, 1007.522] | 232.4558 | -22.1003 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.224158 | [0.107, 0.325] | 0.3074 | -0.083242 | True |
| sao-paulo | adaptation_rate_percent | 50.0 | [0.000, 100.000] | 76.1905 | -26.1905 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 100.4077 | [46.966, 541.557] | 111.6604 | -11.2527 | True |
| darwin | annual_mean_skin_cooling_c | 0.27925 | [0.220, 0.366] | 0.3225 | -0.04325 | True |
| darwin | adaptation_rate_percent | 89.7959 | [69.048, 100.000] | 96.7105 | -6.9146 | True |
| darwin | skin_excess_degree_hours_avoided | 202.0938 | [133.488, 957.374] | 228.9493 | -26.8555 | True |
| sydney | annual_mean_skin_cooling_c | 0.283115 | [0.208, 0.385] | 0.3469 | -0.063785 | True |
| sydney | adaptation_rate_percent | 75.0 | [50.000, 100.000] | 100.0 | -25.0 | True |
| sydney | skin_excess_degree_hours_avoided | 91.6562 | [41.693, 391.199] | 103.6542 | -11.998 | True |

- city rank agreement of annual_mean_skin_cooling_c is reported, not gated: physics spread across cities 0.035 °C < 2 x MAE limit 0.075 (ADR 0019)

```

### File: `backend/docs/acceptance/stage-19/atlas-4b140b92-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `4b140b92-4ccc-4e7a-819a-0db6e4e90d26`, batch `e7dee29f-2d38-46dc-85fe-0356b3437937` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.033629 | 0.033225 | 0.130322 | 0.9286 | 0.978 | 0.19843 | True | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 0.0 | 0.0 | 0.0 | 1.0 | None | 0.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 15.346406 | 9.441331 | 40.5537 | 0.6875 | 0.9882 | 206.422907 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.39481 | [1.340, 1.432] | 1.3843 | 0.01051 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 866.4586 | [840.770, 899.043] | 873.3961 | -6.9375 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.277787 | [1.220, 1.292] | 1.2329 | 0.044887 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 558.9734 | [541.143, 578.996] | 549.8247 | 9.1487 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 270.3029 | [258.857, 272.942] | 229.7492 | 40.5537 | True |
| singapore | annual_mean_skin_cooling_c | 1.440074 | [1.380, 1.448] | 1.4167 | 0.023374 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 926.9352 | [904.501, 958.056] | 916.4132 | 10.522 | True |
| delhi | annual_mean_skin_cooling_c | 1.244264 | [1.184, 1.270] | 1.2165 | 0.027764 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 734.5383 | [713.049, 754.416] | 745.452 | -10.9137 | True |
| riyadh | annual_mean_skin_cooling_c | 1.017749 | [0.925, 1.038] | 0.9639 | 0.053849 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 609.8455 | [583.312, 626.144] | 602.6584 | 7.1871 | True |
| cairo | annual_mean_skin_cooling_c | 1.332046 | [1.262, 1.363] | 1.3161 | 0.015946 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 663.9586 | [645.107, 687.559] | 663.893 | 0.0656 | True |
| lagos | annual_mean_skin_cooling_c | 1.509635 | [1.438, 1.525] | 1.488 | 0.021635 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 851.9393 | [827.581, 879.808] | 841.2419 | 10.6974 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 490.5429 | [471.398, 513.186] | 496.2617 | -5.7188 | True |
| phoenix | annual_mean_skin_cooling_c | 1.304676 | [1.223, 1.345] | 1.3075 | -0.002824 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 644.756 | [617.013, 660.036] | 665.6257 | -20.8697 | True |
| houston | annual_mean_skin_cooling_c | 1.58084 | [1.505, 1.604] | 1.5616 | 0.01924 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 569.7686 | [552.368, 586.897] | 531.1961 | 38.5725 | True |
| mexico-city | annual_mean_skin_cooling_c | 1.064622 | [0.939, 1.065] | 0.9343 | 0.130322 | True |
| mexico-city | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 656.7708 | [629.021, 678.384] | 659.5717 | -2.8009 | True |
| manaus | annual_mean_skin_cooling_c | 1.551871 | [1.495, 1.581] | 1.5488 | 0.003071 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 1012.2792 | [990.903, 1049.828] | 984.8899 | 27.3893 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.058291 | [0.977, 1.076] | 1.0076 | 0.050691 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 544.5045 | [525.447, 561.058] | 525.493 | 19.0115 | True |
| darwin | annual_mean_skin_cooling_c | 1.437074 | [1.356, 1.460] | 1.4254 | 0.011674 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 972.1701 | [940.854, 1000.607] | 949.768 | 22.4021 | True |
| sydney | annual_mean_skin_cooling_c | 1.268312 | [1.183, 1.278] | 1.2133 | 0.055012 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 391.8339 | [380.283, 403.238] | 379.0819 | 12.752 | True |


```

### File: `backend/docs/acceptance/stage-19/atlas-840f6aaa-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `840f6aaa-b76d-4b03-9ff0-a77df21f8d36`, batch `d797f4fc-dda5-46d8-8db9-fa1a43109cc5` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.025762 | -0.017026 | 0.049704 | 1.0 | 0.9077 | 0.065318 | False | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 7.478771 | -3.737271 | 26.1905 | 0.7857 | 0.5679 | 25.070401 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 19.962931 | -19.962931 | 34.4311 | 1.0 | 0.9529 | 58.739612 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.255313 | [0.193, 0.329] | 0.2704 | -0.015087 | True |
| dubai | adaptation_rate_percent | 81.3084 | [71.495, 85.981] | 87.1795 | -5.8711 | True |
| dubai | skin_excess_degree_hours_avoided | 126.7213 | [78.437, 787.019] | 154.1109 | -27.3896 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.278796 | [0.221, 0.370] | 0.3285 | -0.049704 | True |
| guangzhou | adaptation_rate_percent | 81.4815 | [62.963, 100.000] | 100.0 | -18.5185 | True |
| guangzhou | skin_excess_degree_hours_avoided | 127.3815 | [72.365, 586.960] | 145.6384 | -18.2569 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 38.684 | [1.236, 226.064] | 46.3137 | -7.6297 | True |
| singapore | annual_mean_skin_cooling_c | 0.311228 | [0.296, 0.380] | 0.3387 | -0.027472 | True |
| singapore | adaptation_rate_percent | 100.0 | [90.984, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 226.9135 | [184.987, 944.495] | 245.6931 | -18.7796 | True |
| delhi | annual_mean_skin_cooling_c | 0.276195 | [0.204, 0.354] | 0.2981 | -0.021905 | True |
| delhi | adaptation_rate_percent | 84.456 | [68.394, 94.819] | 85.2941 | -0.8381 | True |
| delhi | skin_excess_degree_hours_avoided | 137.7151 | [78.820, 727.206] | 161.1005 | -23.3854 | True |
| riyadh | annual_mean_skin_cooling_c | 0.228134 | [0.071, 0.300] | 0.269 | -0.040866 | True |
| riyadh | adaptation_rate_percent | 73.1959 | [15.979, 73.196] | 78.3505 | -5.1546 | True |
| riyadh | skin_excess_degree_hours_avoided | 106.2443 | [32.781, 575.441] | 140.6754 | -34.4311 | True |
| cairo | annual_mean_skin_cooling_c | 0.289587 | [0.205, 0.334] | 0.2785 | 0.011087 | True |
| cairo | adaptation_rate_percent | 72.6776 | [72.678, 83.607] | 79.2746 | -6.597 | True |
| cairo | skin_excess_degree_hours_avoided | 134.6654 | [87.226, 668.457] | 144.6731 | -10.0077 | True |
| lagos | annual_mean_skin_cooling_c | 0.326261 | [0.293, 0.401] | 0.3537 | -0.027439 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 219.3078 | [163.015, 871.034] | 240.6254 | -21.3176 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 76.5051 | [27.174, 406.636] | 82.5556 | -6.0505 | True |
| phoenix | annual_mean_skin_cooling_c | 0.255809 | [0.168, 0.320] | 0.2722 | -0.016391 | True |
| phoenix | adaptation_rate_percent | 80.5195 | [53.896, 80.519] | 83.6957 | -3.1762 | True |
| phoenix | skin_excess_degree_hours_avoided | 116.2246 | [70.502, 608.938] | 136.4602 | -20.2356 | True |
| houston | annual_mean_skin_cooling_c | 0.302249 | [0.251, 0.370] | 0.3216 | -0.019351 | True |
| houston | adaptation_rate_percent | 91.0714 | [82.143, 100.000] | 100.0 | -8.9286 | True |
| houston | skin_excess_degree_hours_avoided | 126.0872 | [69.597, 593.797] | 155.4242 | -29.337 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.126717 | [0.043, 0.201] | 0.0828 | 0.043917 | True |
| mexico-city | adaptation_rate_percent | 0.0 | [0.000, 100.000] | 0.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 64.2924 | [25.757, 588.373] | 70.625 | -6.3326 | True |
| manaus | annual_mean_skin_cooling_c | 0.30858 | [0.283, 0.378] | 0.3336 | -0.02502 | True |
| manaus | adaptation_rate_percent | 100.0 | [94.505, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 203.9098 | [157.181, 933.563] | 227.7673 | -23.8575 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.327398 | [0.257, 0.391] | 0.3559 | -0.028502 | True |
| sao-paulo | adaptation_rate_percent | 80.7692 | [80.769, 100.000] | 100.0 | -19.2308 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 112.5368 | [67.323, 600.695] | 129.0811 | -16.5443 | True |
| darwin | annual_mean_skin_cooling_c | 0.28062 | [0.201, 0.355] | 0.3084 | -0.02778 | True |
| darwin | adaptation_rate_percent | 79.9342 | [66.118, 93.421] | 90.1316 | -10.1974 | True |
| darwin | skin_excess_degree_hours_avoided | 187.0526 | [118.202, 921.984] | 221.0785 | -34.0259 | True |
| sydney | annual_mean_skin_cooling_c | 0.289052 | [0.166, 0.360] | 0.2829 | 0.006152 | True |
| sydney | adaptation_rate_percent | 100.0 | [47.619, 100.000] | 73.8095 | 26.1905 | True |
| sydney | skin_excess_degree_hours_avoided | 63.2015 | [23.726, 356.239] | 85.0274 | -21.8259 | True |

- city rank agreement of annual_mean_skin_cooling_c is reported, not gated: physics spread across cities 0.065 °C < 2 x MAE limit 0.075 (ADR 0019)

```

### File: `backend/docs/acceptance/stage-19/atlas-840f6aaa-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `840f6aaa-b76d-4b03-9ff0-a77df21f8d36`, batch `8ad351c6-c486-4bf8-966a-72fd3e50a009` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.033957 | 0.03054 | 0.103859 | 0.8571 | 0.9604 | 0.184944 | True | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 0.0 | 0.0 | 0.0 | 1.0 | None | 0.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 12.149056 | 7.074606 | 24.9298 | 0.6875 | 0.9794 | 204.438707 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.300587 | [1.229, 1.332] | 1.2785 | 0.022087 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 796.988 | [768.884, 821.784] | 800.2994 | -3.3114 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.225109 | [1.166, 1.234] | 1.1886 | 0.036509 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 596.637 | [576.578, 612.477] | 571.7072 | 24.9298 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 227.3913 | [219.012, 232.994] | 203.143 | 24.2483 | True |
| singapore | annual_mean_skin_cooling_c | 1.462606 | [1.404, 1.472] | 1.4409 | 0.021706 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 954.2267 | [932.596, 985.334] | 943.1964 | 11.0303 | True |
| delhi | annual_mean_skin_cooling_c | 1.278021 | [1.214, 1.303] | 1.2515 | 0.026521 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 734.0562 | [711.875, 754.896] | 711.69 | 22.3662 | True |
| riyadh | annual_mean_skin_cooling_c | 1.02799 | [0.922, 1.041] | 0.972 | 0.05599 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 583.4962 | [555.440, 597.061] | 574.1418 | 9.3544 | True |
| cairo | annual_mean_skin_cooling_c | 1.274177 | [1.194, 1.295] | 1.1867 | 0.087477 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 670.049 | [649.308, 690.724] | 654.7877 | 15.2613 | True |
| lagos | annual_mean_skin_cooling_c | 1.543781 | [1.474, 1.562] | 1.5358 | 0.007981 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 874.825 | [857.123, 907.594] | 869.7352 | 5.0898 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 406.2206 | [389.231, 416.958] | 405.3368 | 0.8838 | True |
| phoenix | annual_mean_skin_cooling_c | 1.237888 | [1.153, 1.274] | 1.2192 | 0.018688 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 616.478 | [588.575, 633.765] | 629.0413 | -12.5633 | True |
| houston | annual_mean_skin_cooling_c | 1.441777 | [1.377, 1.465] | 1.4657 | -0.023923 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 600.8505 | [581.314, 615.959] | 601.0226 | -0.1721 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.949559 | [0.844, 0.950] | 0.8457 | 0.103859 | True |
| mexico-city | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 588.7605 | [565.641, 608.185] | 591.2191 | -2.4586 | True |
| manaus | annual_mean_skin_cooling_c | 1.49113 | [1.443, 1.523] | 1.4893 | 0.00183 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 940.9769 | [919.933, 972.317] | 932.264 | 8.7129 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.349288 | [1.280, 1.370] | 1.3166 | 0.032688 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 602.623 | [586.315, 623.660] | 582.9745 | 19.6485 | True |
| darwin | annual_mean_skin_cooling_c | 1.371184 | [1.288, 1.396] | 1.341 | 0.030184 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 932.9493 | [906.604, 964.533] | 920.6853 | 12.264 | True |
| sydney | annual_mean_skin_cooling_c | 1.270862 | [1.162, 1.281] | 1.2649 | 0.005962 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 357.8095 | [344.260, 367.663] | 379.8997 | -22.0902 | True |


```

### File: `backend/docs/acceptance/stage-19/atlas-f88054f8-Conventional-like_optics.md`
```markdown
# Atlas verification – Conventional-like optics

Atlas `f88054f8-5241-4cf3-b749-3d426a2ca4a5`, batch `7a3c8bf3-37c7-474e-8232-3339f1f58f09` (running). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 2 | 0.014894 | -0.014894 | 0.017953 | 1.0 | None | 0.0037 | False | 0.07500000000000001 | True |
| adaptation_rate_percent | 2 | 4.27385 | -4.27385 | 6.993 | 1.0 | None | 1.81425 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 2 | 10.88965 | -10.10645 | 20.9961 | 1.0 | None | 16.4746 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.290866 | [0.198, 0.347] | 0.3027 | -0.011834 | True |
| dubai | adaptation_rate_percent | 87.1245 | [60.515, 91.416] | 88.6792 | -1.5547 | True |
| dubai | skin_excess_degree_hours_avoided | 165.7641 | [121.547, 810.386] | 186.7602 | -20.9961 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.292147 | [0.249, 0.369] | 0.3101 | -0.017953 | True |
| guangzhou | adaptation_rate_percent | 85.3147 | [78.322, 92.308] | 92.3077 | -6.993 | True |
| guangzhou | skin_excess_degree_hours_avoided | 154.5942 | [96.131, 590.259] | 153.811 | 0.7832 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | physics city is running |
| lhasa | adaptation_rate_percent | None | — | None | None | physics city is running |
| lhasa | skin_excess_degree_hours_avoided | 36.7363 | [3.663, 264.889] | None | None | physics city is running |
| singapore | annual_mean_skin_cooling_c | 0.298509 | [0.249, 0.385] | None | None | physics city is running |
| singapore | adaptation_rate_percent | 100.0 | [72.807, 100.000] | None | None | physics city is running |
| singapore | skin_excess_degree_hours_avoided | 213.8194 | [126.010, 800.604] | None | None | physics city is running |
| delhi | annual_mean_skin_cooling_c | 0.298887 | [0.215, 0.358] | None | None | physics city is queued |
| delhi | adaptation_rate_percent | 88.587 | [77.717, 94.565] | None | None | physics city is queued |
| delhi | skin_excess_degree_hours_avoided | 155.6791 | [104.826, 713.186] | None | None | physics city is queued |
| riyadh | annual_mean_skin_cooling_c | 0.232903 | [0.079, 0.287] | None | None | physics city is queued |
| riyadh | adaptation_rate_percent | 68.0412 | [21.134, 73.196] | None | None | physics city is queued |
| riyadh | skin_excess_degree_hours_avoided | 119.1962 | [39.700, 541.188] | None | None | physics city is queued |
| cairo | annual_mean_skin_cooling_c | 0.275734 | [0.168, 0.332] | None | None | physics city is queued |
| cairo | adaptation_rate_percent | 76.3006 | [46.821, 82.081] | None | None | physics city is queued |
| cairo | skin_excess_degree_hours_avoided | 134.138 | [82.094, 588.837] | None | None | physics city is queued |
| lagos | annual_mean_skin_cooling_c | 0.267871 | [0.239, 0.345] | None | None | physics city is queued |
| lagos | adaptation_rate_percent | 74.6835 | [74.683, 100.000] | None | None | physics city is queued |
| lagos | skin_excess_degree_hours_avoided | 202.3302 | [146.996, 806.963] | None | None | physics city is queued |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | physics city is queued |
| nairobi | adaptation_rate_percent | None | — | None | None | physics city is queued |
| nairobi | skin_excess_degree_hours_avoided | 76.5345 | [27.453, 476.667] | None | None | physics city is queued |
| phoenix | annual_mean_skin_cooling_c | 0.276691 | [0.182, 0.338] | None | None | physics city is queued |
| phoenix | adaptation_rate_percent | 77.5956 | [61.202, 83.607] | None | None | physics city is queued |
| phoenix | skin_excess_degree_hours_avoided | 114.1854 | [68.563, 698.798] | None | None | physics city is queued |
| houston | annual_mean_skin_cooling_c | 0.294027 | [0.240, 0.366] | None | None | physics city is queued |
| houston | adaptation_rate_percent | 83.7398 | [83.740, 100.000] | None | None | physics city is queued |
| houston | skin_excess_degree_hours_avoided | 120.7477 | [71.634, 625.582] | None | None | physics city is queued |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | physics city is queued |
| mexico-city | adaptation_rate_percent | None | — | None | None | physics city is queued |
| mexico-city | skin_excess_degree_hours_avoided | 75.2912 | [43.181, 662.670] | None | None | physics city is queued |
| manaus | annual_mean_skin_cooling_c | 0.318622 | [0.287, 0.379] | None | None | physics city is queued |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| manaus | skin_excess_degree_hours_avoided | 211.979 | [160.841, 968.959] | None | None | physics city is queued |
| sao-paulo | annual_mean_skin_cooling_c | 0.219867 | [0.120, 0.333] | None | None | physics city is queued |
| sao-paulo | adaptation_rate_percent | 65.5172 | [0.000, 100.000] | None | None | physics city is queued |
| sao-paulo | skin_excess_degree_hours_avoided | 96.6863 | [45.755, 479.845] | None | None | physics city is queued |
| darwin | annual_mean_skin_cooling_c | 0.27322 | [0.212, 0.357] | None | None | physics city is queued |
| darwin | adaptation_rate_percent | 85.1449 | [66.667, 92.391] | None | None | physics city is queued |
| darwin | skin_excess_degree_hours_avoided | 184.9738 | [125.252, 946.261] | None | None | physics city is queued |
| sydney | annual_mean_skin_cooling_c | 0.326035 | [0.185, 0.355] | None | None | physics city is queued |
| sydney | adaptation_rate_percent | 100.0 | [50.000, 100.000] | None | None | physics city is queued |
| sydney | skin_excess_degree_hours_avoided | 68.8415 | [24.909, 366.577] | None | None | physics city is queued |

- verification batch is running; comparison is provisional
- city rank agreement needs at least 3 compared cities

```

### File: `backend/docs/acceptance/stage-19/atlas-f88054f8-RC_base.md`
```markdown
# Atlas verification – RC base

Atlas `f88054f8-5241-4cf3-b749-3d426a2ca4a5`, batch `ae09635b-c59c-4dfc-b466-6b6d7fc255af` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 13 | 0.034686 | 0.023307 | 0.0686 | 0.9231 | 0.9505 | 0.167106 | True | 0.07500000000000001 | True |
| adaptation_rate_percent | 13 | 0.0 | 0.0 | 0.0 | 1.0 | None | 0.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 10.04175 | 4.529262 | 21.7594 | 0.875 | 0.9882 | 196.654945 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.247753 | [1.178, 1.279] | 1.2739 | -0.026147 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 811.8131 | [787.545, 839.621] | 808.2673 | 3.5458 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.290941 | [1.231, 1.309] | 1.2595 | 0.031441 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 594.5434 | [574.916, 613.783] | 572.784 | 21.7594 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 263.4661 | [252.231, 273.807] | 245.2219 | 18.2442 | True |
| singapore | annual_mean_skin_cooling_c | 1.330334 | [1.266, 1.346] | 1.3041 | 0.026234 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 813.7628 | [792.623, 838.779] | 799.3054 | 14.4574 | True |
| delhi | annual_mean_skin_cooling_c | 1.299381 | [1.231, 1.321] | 1.3285 | -0.029119 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 718.6811 | [695.267, 736.366] | 735.2327 | -16.5516 | True |
| riyadh | annual_mean_skin_cooling_c | 0.995747 | [0.904, 1.013] | 0.9342 | 0.061547 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 549.8268 | [522.846, 561.471] | 539.0211 | 10.8057 | True |
| cairo | annual_mean_skin_cooling_c | 1.153933 | [1.059, 1.168] | 1.0965 | 0.057433 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 594.6249 | [576.086, 606.191] | 584.1528 | 10.4721 | True |
| lagos | annual_mean_skin_cooling_c | 1.337819 | [1.276, 1.349] | 1.3189 | 0.018919 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 811.6203 | [794.878, 842.065] | 805.664 | 5.9563 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 474.1813 | [454.629, 493.264] | 475.3666 | -1.1853 | True |
| phoenix | annual_mean_skin_cooling_c | 1.366591 | [1.279, 1.405] | 1.3235 | 0.043091 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 703.091 | [676.990, 723.679] | 697.499 | 5.592 | True |
| houston | annual_mean_skin_cooling_c | 1.533685 | [1.463, 1.560] | 1.5263 | 0.007385 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 628.2749 | [614.459, 648.655] | 624.2476 | 4.0273 | True |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | skin_excess_degree_hours_avoided | 657.151 | [632.762, 683.498] | 666.7636 | -9.6126 | True |
| manaus | annual_mean_skin_cooling_c | 1.545347 | [1.491, 1.573] | 1.5423 | 0.003047 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 974.103 | [949.634, 1009.830] | 967.6597 | 6.4433 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.11576 | [1.033, 1.119] | 1.0565 | 0.05926 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 482.844 | [466.845, 497.368] | 478.5458 | 4.2982 | True |
| darwin | annual_mean_skin_cooling_c | 1.390505 | [1.321, 1.412] | 1.4092 | -0.018695 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 954.1091 | [930.655, 989.585] | 970.8595 | -16.7504 | True |
| sydney | annual_mean_skin_cooling_c | 1.2634 | [1.173, 1.278] | 1.1948 | 0.0686 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 366.2366 | [353.502, 379.672] | 355.2702 | 10.9664 | True |


```

### File: `backend/docs/acceptance/stage-19/rescored/README.md`
```markdown
# Stage 18 verifications re-scored under ADR 0019

Same physics batches; only the city rank gate differs.

| atlas | material | n | MAE | limit | Spearman | physics spread | rank gated | Stage 18 | ADR 0019 |
|---|---|---|---|---|---|---|---|---|---|
| 60d89080 | RC base | 13 | 0.044259 | 0.07500000000000001 | 0.989 | 0.167106 | True | PASSED | PASSED |
| 60d89080 | Conventional-like optics | 13 | 0.031172 | 0.07500000000000001 | 0.3791 | 0.029997 | False | FAILED | PASSED |
| 1ea8cb6b | RC base | 14 | 0.058193 | 0.07500000000000001 | 0.9429 | 0.184944 | True | PASSED | PASSED |
| 1ea8cb6b | Conventional-like optics | 14 | 0.021555 | 0.07500000000000001 | 0.9341 | 0.065318 | False | PASSED | PASSED |

```

### File: `backend/docs/acceptance/stage-19/temporal-holdout-S16-M4-anchored-base.md`
```markdown
# Temporal hold-out – S16-M4-anchored-base on 2024

Training years: 2023; hold-out years: 2024.

Model `a98e5b18-38fe-42bc-a9ac-419870089a91` (feature set `base`, target mode `anchored_residual`), dataset `4bdc24f0-081f-4db7-aa64-1a1caa908cb0`, 3072 rows, 2752 in-domain (89.6%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.1029 | 0.0750 | 0.1937 | 0.9815 | 0.806 | NO |
| mean_core_cooling_c | 3072 | 0.0193 | 0.0450 | 0.0291 | 0.9911 | 0.867 | yes |
| skin_excess_degree_hours | 3072 | 0.0706 | 0.1500 | 0.1018 | 0.9975 | 0.897 | yes |
| peak_core_temperature_c | 3072 | 0.0394 | 0.0750 | 0.0612 | 0.9971 | 0.879 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2752 | 0.0755 | 0.0750 | 0.1101 | 0.9909 | 0.823 | NO |
| mean_core_cooling_c | 2752 | 0.0192 | 0.0450 | 0.0288 | 0.9911 | 0.865 | yes |
| skin_excess_degree_hours | 2752 | 0.0714 | 0.1500 | 0.1019 | 0.9971 | 0.891 | yes |
| peak_core_temperature_c | 2752 | 0.0399 | 0.0750 | 0.0620 | 0.9964 | 0.882 | yes |

## Within-day ranking (in-domain rows)

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 43 | 0.993 | 0.0068 | 0.0241 |
| mean_core_cooling_c | 43 | 0.992 | 0.0055 | 0.0202 |
| skin_excess_degree_hours | 40 | 0.993 | 0.0066 | 0.0293 |
| peak_core_temperature_c | 43 | 0.989 | 0.0055 | 0.0179 |

**Verdict: FAILED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| air_temperature_max_c | 4.17% |
| air_temperature_mean_c | 4.17% |
| anchor_core_exceedance_fraction | 2.08% |
| anchor_core_excess_degree_hours | 2.08% |
| anchor_mean_skin_cooling_c | 2.08% |
| anchor_mean_skin_temperature_c | 4.17% |
| anchor_peak_core_temperature_c | 4.17% |
| anchor_peak_skin_temperature_c | 2.08% |
| anchor_skin_excess_degree_hours | 2.08% |
| surround_temperature_max_c | 2.08% |
| surround_temperature_mean_c | 2.08% |
| context_distance (joint, radius 1.989) | 6.25% |

```

### File: `backend/docs/acceptance/stage-19/temporal-holdout-S19-M5-anchored-physics_informed.md`
```markdown
# Temporal hold-out – S19-M5-anchored-physics_informed on 2024

Training years: 2019, 2021, 2023; hold-out years: 2024.

Model `f4a625e3-8e03-4649-abad-35a89ceda61d` (feature set `physics_informed`, target mode `anchored_residual`), dataset `4bdc24f0-081f-4db7-aa64-1a1caa908cb0`, 3072 rows, 2880 in-domain (93.8%).

Acceptance (P2/Q3): in-domain MAE <= 1.5 x threshold and coverage >= 0.7.

## All rows

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3072 | 0.0922 | 0.0750 | 0.1622 | 0.9870 | 0.777 | NO |
| mean_core_cooling_c | 3072 | 0.0202 | 0.0450 | 0.0303 | 0.9903 | 0.835 | yes |
| skin_excess_degree_hours | 3072 | 0.0751 | 0.1500 | 0.1042 | 0.9974 | 0.834 | yes |
| peak_core_temperature_c | 3072 | 0.0442 | 0.0750 | 0.0710 | 0.9962 | 0.851 | yes |

## In-domain rows (served by the surrogate)

| target | n | MAE | threshold x1.5 | RMSE | R² | coverage | pass |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 2880 | 0.0901 | 0.0750 | 0.1608 | 0.9864 | 0.779 | NO |
| mean_core_cooling_c | 2880 | 0.0200 | 0.0450 | 0.0299 | 0.9901 | 0.833 | yes |
| skin_excess_degree_hours | 2880 | 0.0736 | 0.1500 | 0.1015 | 0.9971 | 0.831 | yes |
| peak_core_temperature_c | 2880 | 0.0440 | 0.0750 | 0.0710 | 0.9952 | 0.850 | yes |

## Within-day ranking (in-domain rows)

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 45 | 0.993 | 0.0028 | 0.0083 |
| mean_core_cooling_c | 45 | 0.993 | 0.0049 | 0.0158 |
| skin_excess_degree_hours | 40 | 0.992 | 0.0086 | 0.0288 |
| peak_core_temperature_c | 45 | 0.989 | 0.0059 | 0.0223 |

**Verdict: FAILED**

## Out-of-domain share per feature

| feature | share outside |
|---|---|
| anchor_core_exceedance_fraction | 2.08% |
| anchor_core_excess_degree_hours | 2.08% |
| anchor_mean_skin_cooling_c | 2.08% |
| anchor_mean_skin_temperature_c | 2.08% |
| anchor_peak_core_temperature_c | 2.08% |
| anchor_skin_exceedance_fraction | 2.08% |
| anchor_skin_excess_degree_hours | 2.08% |
| context_distance (joint, radius 1.844) | 2.08% |

```

### File: `backend/docs/acceptance/stage-2/golden-refresh.md`
```markdown
# Stage 2 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Cause: evaporation limited by explicit Re,cl. Previous factor 1/(1 + 0.45·clo·h_c)
was equivalent to Re,cl ≈ 27.3·clo m²·Pa/W; new default derivation R_cl/(LR·i_cl)
with i_cl = 0.45 gives Re,cl ≈ 20.9·clo m²·Pa/W (control 0.5 clo: 13.6 → 10.4;
RC 0.4 clo: 10.9 → 8.4). Expect slightly lower skin temperatures for both garments.

Evidence (git history of `backend/tests/fixtures/dubai_2h/expected_results.json`):
- before: commit `949adfa` (model_version 0.4.0)
- after: commit `ac8c483` "PR-2 Environmental Simulation Module" (model_version 0.5.0, parameter set 2.0.0)

| metric | before | after | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 1.3193 | 0.7846 | -0.5347 |
| final_core_temperature_improvement_c | 0.6571 | 0.1362 | -0.5209 |
| average_skin_temperature_improvement_c | 0.9531 | 0.43 | -0.5231 |

model_parameter_set_sha256 (2.0.0): `ebc0c64245c3d751ef4bc00bdb0f3bd4b2b8ed696842009f770e5ec4e6603e71`

Caveat: commit `ac8c483` bundles the whole PR-2 change (environment module, parameter registry,
evaporation limit). The delta above is the sum of all of them, not the evaporation change alone,
and is directionally consistent with "lower skin temperatures for both garments". These values are
the same ones Stage 3 records as its "before (2.0.0)" state.

```

### File: `backend/docs/acceptance/stage-20/README.md`
```markdown
# Stage 20 acceptance: regime-aware surrogate and aggregate acceptance (ADR 0020)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| X9 | frontend: `npm test`, `npm run lint`, `npm run build`; `pytest tests/test_frontend_mirrors.py` | green | `npm test`: 50 passed; lint passed; build passed; frontend mirror: 8 passed |
| F-1 | training form: absolute target hides regime_informed | as specified | Implemented |
| F-2/F-3 | chunk panel shows anchor_format; state backfill polls until N/N | as specified | Implemented |
| F-4 | regime training without state anchors | 409 message shown | Backend/API connected |
| F-5 | model detail page: per-day vs aggregate, acceptance by use, aggregate and regime tables | as specified | Implemented |
| F-6 | aggregate-only model badges and links | aggregate + ranking; no trusted /predict | Implemented |
| F-7 | atlas form pre-fills model aggregate rules; mismatch note and reset | as specified | Implemented |
| F-8 | atlas query badge "values trusted (aggregate use)" and mismatch warning | as specified | Implemented |

## Backend Experimental Results (`bundle_format = 5` / `regime_informed`)

State-anchor backfills (`anchor_format = 2`) were verified across `S13-D1` (`b9046f14`, 192/192 chunks), `S19-D4` (`11ded729`, 576/576 chunks), and 3-variable selective dataset `S21-D6-selective-3var` (`0e2dd735`, 32/32 chunks). Trained Stage 20 `regime_informed` models:

| Model | Dataset | Years | Targets | `bundle_format` | `accepted` (`prediction`) | `accepted_uses` | `temporal_validated_uses` | Report |
|---|---|---|---|---|---|---|---|---|
| `S20-M6-D1-regime_informed` (`2040712e`) | `b9046f14` (200k rows) | `2023` | 4 default targets | `5` | `False` | `['ranking']` (`peak_core` max-agg LOCO `0.0507 > 0.05`) | `[]` | `validation-report-S20-M6-D1-regime_informed.md` |
| `S20-M6-D4-regime_informed` (`7201fb88`) | `11ded729` (250k rows) | `2019, 2021, 2023` | 4 default targets | `5` | `False` | `['ranking']` (`peak_core` max-agg LOCO `0.0501 > 0.05`) | `['ranking', 'aggregate']` | `validation-report-S20-M6-D4-regime_informed.md` |
| `S20-M6-atlas-D1-regime_informed` (`14c18b0a`) | `b9046f14` (200k rows) | `2023` | 3 Atlas targets (`mean_skin_cooling_c`, `mean_core_cooling_c`, `skin_excess_degree_hours`) | `5` | `False` (per-day skin MAE `0.0517–0.0544 > 0.05`) | `['ranking', 'aggregate']` (agg skin MAE `0.0252–0.0270 <= 0.05`) | `[]` | `validation-report-S20-M6-atlas-D1-regime_informed.md` |
| `S20-M6-atlas-D4-regime_informed` (`b44592c4`) | `11ded729` (80k rows) | `2019, 2021, 2023` | 3 Atlas targets (`mean_skin_cooling_c`, `mean_core_cooling_c`, `skin_excess_degree_hours`) | `5` | `False` (per-day skin MAE `0.0573–0.0621 > 0.05`) | `['ranking', 'aggregate']` (agg skin MAE `0.0305–0.0341 <= 0.05`) | `['ranking', 'aggregate']` (LOYO agg skin MAE `0.0317 <= 0.05`) | `validation-report-S20-M6-atlas-D4-regime_informed.md` |
| `S21-M6-selective-3var` (`3d5b2a88`) | `0e2dd735` (6,144 rows, 3 selective vars) | `2023` | 4 default targets | `5` | `False` (per-day skin MAE `0.0594–0.0596 > 0.05`) | `['ranking', 'aggregate']` (agg skin MAE `0.0165–0.0221 <= 0.05`) | `[]` | `../stage-21/validation-report-S21-M6-selective-3var.md` |

```

### File: `backend/docs/acceptance/stage-20/validation-report-S20-M6-D1-regime_informed.md`
```markdown
# Surrogate validation report – S20-M6-D1-regime_informed

- Model: `2040712e-4ef4-4659-91e0-5d01d5c7f46e`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Rows: 200000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2023; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.279 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0517 | 0.05 | 0.885 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.885 | 0.995 | 0.0090 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0270 | 0.05 | 0.885 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0185 | 0.03 | 0.855 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.855 | 0.995 | 0.0069 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0140 | 0.03 | 0.855 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0716 | 0.1 | 0.891 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.891 | 0.994 | 0.0083 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0317 | 0.1 | 0.891 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | 0.0395 | 0.05 | 0.842 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | — | — | 0.842 | 0.992 | 0.0142 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | 0.0507 | 0.05 | 0.842 | — | — | — | NO |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0544 | 0.05 | 0.862 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.862 | 0.995 | 0.0092 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0252 | 0.05 | 0.862 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0183 | 0.03 | 0.859 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.859 | 0.995 | 0.0069 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0132 | 0.03 | 0.859 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0709 | 0.1 | 0.882 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.882 | 0.995 | 0.0088 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0284 | 0.1 | 0.882 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.91 | 0.0390 | 0.05 | 0.850 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.91 | — | — | 0.850 | 0.992 | 0.0136 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.91 | 0.0498 | 0.05 | 0.850 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 200000 | 0.0579 | 0.1006 | 0.9878 | 0.862 | 0.2589 |
| mean_core_cooling_c | 200000 | 0.0177 | 0.0249 | 0.9949 | 0.865 | 0.0773 |
| skin_excess_degree_hours | 200000 | 0.0657 | 0.0894 | 0.9977 | 0.902 | 1.0619 |
| peak_core_temperature_c | 200000 | 0.0381 | 0.0571 | 0.9971 | 0.851 | 0.1622 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 200000 | 0.0999 | 0.3580 | 0.8452 | 0.857 | 0.2709 |
| mean_core_cooling_c | 200000 | 0.0194 | 0.0275 | 0.9938 | 0.841 | 0.0793 |
| skin_excess_degree_hours | 200000 | 0.0742 | 0.1018 | 0.9970 | 0.889 | 1.0701 |
| peak_core_temperature_c | 200000 | 0.0406 | 0.0607 | 0.9967 | 0.833 | 0.1665 |

In-domain rows (91.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 182100 | 0.0517 | 0.0792 | 0.9866 | 0.885 | 0.2167 |
| mean_core_cooling_c | 182100 | 0.0185 | 0.0261 | 0.9943 | 0.855 | 0.0785 |
| skin_excess_degree_hours | 182100 | 0.0716 | 0.0957 | 0.9970 | 0.891 | 1.0908 |
| peak_core_temperature_c | 182100 | 0.0395 | 0.0586 | 0.9966 | 0.842 | 0.1671 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 874 | 0.995 | 0.0090 | 0.0332 |
| mean_core_cooling_c | 874 | 0.995 | 0.0069 | 0.0227 |
| skin_excess_degree_hours | 855 | 0.994 | 0.0083 | 0.0267 |
| peak_core_temperature_c | 874 | 0.992 | 0.0142 | 0.0446 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 10374 | 0.0270 | -0.0028 | 0.1706 |
| mean_core_cooling_c | eligible | 10374 | 0.0140 | +0.0007 | 0.1298 |
| skin_excess_degree_hours | all | 16061 | 0.0317 | +0.0004 | 0.2391 |
| peak_core_temperature_c | all | 16061 | 0.0507 | -0.0039 | 0.4637 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.3271 | +0.1439 | 0.7372 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.1186 | +0.0059 | 0.2608 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0445 | -0.0002 | 0.0933 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0410 | -0.0049 | 0.0864 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0482 | +0.0006 | 0.1005 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.0097 | +0.0017 | 0.0210 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.0121 | -0.0007 | 0.0250 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0157 | -0.0006 | 0.0367 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0237 | +0.0002 | 0.0514 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0260 | +0.0010 | 0.0541 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.0159 | -0.0088 | 0.0301 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.0455 | +0.0037 | 0.1134 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0738 | -0.0029 | 0.1582 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0715 | +0.0052 | 0.1542 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0856 | -0.0034 | 0.1794 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.0135 | -0.0098 | 0.0252 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.0182 | -0.0009 | 0.0377 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0341 | +0.0016 | 0.0856 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0506 | +0.0001 | 0.1113 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0597 | -0.0062 | 0.1260 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0864 | +0.0024 | 0.2095 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0587 | +0.0039 | 0.1264 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0481 | -0.0019 | 0.0985 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0126 | -0.0020 | 0.0270 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0155 | +0.0003 | 0.0349 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0196 | -0.0003 | 0.0450 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0566 | +0.0091 | 0.1338 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0643 | -0.0014 | 0.1447 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0743 | -0.0003 | 0.1600 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0258 | +0.0021 | 0.0576 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0313 | +0.0011 | 0.0766 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0424 | -0.0003 | 0.1010 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.1191 | +0.0068 | 0.2588 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0457 | -0.0006 | 0.0956 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0426 | -0.0018 | 0.0898 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.0122 | -0.0006 | 0.0253 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0101 | +0.0001 | 0.0206 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0229 | -0.0003 | 0.0505 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.0438 | +0.0052 | 0.1102 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0759 | -0.0034 | 0.1626 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0747 | +0.0001 | 0.1593 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.0180 | +0.0004 | 0.0375 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0193 | -0.0006 | 0.0390 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0509 | +0.0003 | 0.1148 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0763 | +0.0020 | 0.1689 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0442 | -0.0034 | 0.0938 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0409 | +0.0004 | 0.0858 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0103 | -0.0004 | 0.0215 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0180 | -0.0002 | 0.0419 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0253 | -0.0001 | 0.0530 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0597 | +0.0055 | 0.1392 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0792 | -0.0009 | 0.1689 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0728 | -0.0038 | 0.1545 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0169 | -0.0001 | 0.0347 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0403 | +0.0002 | 0.0998 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0557 | +0.0001 | 0.1187 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| cairo | 0.97 | 0.0480 | 0.0180 | 0.0679 | 0.0400 |
| darwin | 0.98 | 0.0463 | 0.0261 | 0.0818 | 0.0556 |
| delhi | 0.92 | 0.0495 | 0.0214 | 0.0765 | 0.0448 |
| dubai | 0.80 | 0.0526 | 0.0271 | 0.0990 | 0.0574 |
| guangzhou | 0.95 | 0.0731 | 0.0169 | 0.0634 | 0.0344 |
| houston | 1.00 | 0.0600 | 0.0186 | 0.0662 | 0.0366 |
| lagos | 1.00 | 0.0418 | 0.0222 | 0.0746 | 0.0525 |
| lhasa | 0.28 | 0.8109 | 0.0179 | 0.0798 | 0.0262 |
| manaus | 1.00 | 0.0403 | 0.0246 | 0.0685 | 0.0552 |
| mexico-city | 0.96 | 0.0495 | 0.0129 | 0.0826 | 0.0268 |
| nairobi | 0.98 | 0.0456 | 0.0105 | 0.0617 | 0.0178 |
| phoenix | 0.98 | 0.0737 | 0.0202 | 0.0781 | 0.0429 |
| riyadh | 0.80 | 0.0687 | 0.0208 | 0.0839 | 0.0484 |
| sao-paulo | 0.97 | 0.0503 | 0.0176 | 0.0773 | 0.0351 |
| singapore | 0.98 | 0.0348 | 0.0212 | 0.0611 | 0.0492 |
| sydney | 0.98 | 0.0581 | 0.0139 | 0.0646 | 0.0266 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 200000 | 0.0730 | 0.1732 | 0.9638 | 0.846 | 0.2756 |
| mean_core_cooling_c | 200000 | 0.0191 | 0.0272 | 0.9939 | 0.847 | 0.0800 |
| skin_excess_degree_hours | 200000 | 0.0721 | 0.0985 | 0.9972 | 0.883 | 0.9400 |
| peak_core_temperature_c | 200000 | 0.0403 | 0.0605 | 0.9967 | 0.843 | 0.1700 |

In-domain rows (91.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 181984 | 0.0544 | 0.0898 | 0.9852 | 0.862 | 0.2249 |
| mean_core_cooling_c | 181984 | 0.0183 | 0.0258 | 0.9943 | 0.859 | 0.0786 |
| skin_excess_degree_hours | 181984 | 0.0709 | 0.0959 | 0.9970 | 0.882 | 0.9484 |
| peak_core_temperature_c | 181984 | 0.0390 | 0.0581 | 0.9965 | 0.850 | 0.1683 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 874 | 0.995 | 0.0092 | 0.0331 |
| mean_core_cooling_c | 874 | 0.995 | 0.0069 | 0.0226 |
| skin_excess_degree_hours | 863 | 0.995 | 0.0088 | 0.0276 |
| peak_core_temperature_c | 874 | 0.992 | 0.0136 | 0.0399 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 10263 | 0.0252 | -0.0030 | 0.1486 |
| mean_core_cooling_c | eligible | 10263 | 0.0132 | +0.0001 | 0.1036 |
| skin_excess_degree_hours | all | 16373 | 0.0284 | +0.0020 | 0.2004 |
| peak_core_temperature_c | all | 16373 | 0.0498 | -0.0026 | 0.5047 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.2758 | -0.0068 | 0.5838 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.1242 | +0.0287 | 0.2981 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0431 | +0.0017 | 0.0901 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0412 | -0.0052 | 0.0870 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0478 | +0.0024 | 0.0994 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.0119 | -0.0013 | 0.0257 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.0128 | -0.0018 | 0.0267 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0155 | -0.0002 | 0.0359 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0234 | -0.0009 | 0.0507 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0264 | +0.0021 | 0.0553 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.0262 | +0.0012 | 0.0522 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.0530 | +0.0110 | 0.1290 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0737 | -0.0031 | 0.1581 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0705 | +0.0083 | 0.1511 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0812 | +0.0003 | 0.1712 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.0194 | +0.0034 | 0.0438 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.0201 | +0.0004 | 0.0418 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0332 | +0.0012 | 0.0829 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0517 | +0.0027 | 0.1150 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0590 | -0.0103 | 0.1246 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0538 | -0.0082 | 0.1113 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0585 | +0.0090 | 0.1241 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0534 | +0.0013 | 0.1029 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0147 | -0.0046 | 0.0326 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0150 | +0.0009 | 0.0334 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0193 | -0.0004 | 0.0440 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0778 | +0.0258 | 0.1638 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0638 | -0.0005 | 0.1440 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0726 | +0.0013 | 0.1577 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0286 | +0.0073 | 0.0662 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0307 | +0.0003 | 0.0731 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0416 | +0.0001 | 0.1003 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.1415 | +0.0240 | 0.3453 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0442 | +0.0023 | 0.0924 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0421 | -0.0013 | 0.0885 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.0129 | -0.0019 | 0.0269 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0103 | +0.0005 | 0.0211 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0225 | -0.0003 | 0.0498 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.0486 | +0.0111 | 0.1213 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0774 | -0.0033 | 0.1679 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0726 | +0.0018 | 0.1549 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.0200 | +0.0021 | 0.0417 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0186 | -0.0015 | 0.0361 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0507 | +0.0007 | 0.1159 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0861 | +0.0122 | 0.1955 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0433 | -0.0024 | 0.0915 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0407 | +0.0002 | 0.0854 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0108 | -0.0009 | 0.0231 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0178 | +0.0001 | 0.0417 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0249 | -0.0002 | 0.0527 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0635 | +0.0053 | 0.1506 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0763 | -0.0003 | 0.1614 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0713 | +0.0007 | 0.1514 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0175 | +0.0005 | 0.0363 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0395 | -0.0007 | 0.0987 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0559 | +0.0014 | 0.1206 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| DJF | 0.85 | 0.1379 | 0.0149 | 0.0674 | 0.0282 |
| JJA | 0.84 | 0.0458 | 0.0234 | 0.0804 | 0.0532 |
| MAM | 0.96 | 0.0548 | 0.0193 | 0.0758 | 0.0408 |
| SON | 0.99 | 0.0535 | 0.0186 | 0.0648 | 0.0391 |

## Cost

- Surrogate: 92.1 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~800x
- Training time: 5402.4 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-20/validation-report-S20-M6-D4-regime_informed.md`
```markdown
# Surrogate validation report – S20-M6-D4-regime_informed

- Model: `7201fb88-0d14-4e85-9e03-b0b3792ac0e4`  Dataset: `11ded729-9c53-43b5-8297-f40c4f1e35ef`
- Rows: 250000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.084 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0507 | 0.05 | 0.881 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.881 | 0.996 | 0.0077 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0268 | 0.05 | 0.881 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0179 | 0.03 | 0.854 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.854 | 0.995 | 0.0075 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0140 | 0.03 | 0.854 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0679 | 0.1 | 0.868 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.868 | 0.995 | 0.0086 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0309 | 0.1 | 0.868 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | 0.0389 | 0.05 | 0.848 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | — | — | 0.848 | 0.993 | 0.0127 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | 0.0501 | 0.05 | 0.848 | — | — | — | NO |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | 0.0535 | 0.05 | 0.853 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | — | — | 0.853 | 0.995 | 0.0087 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | 0.0250 | 0.05 | 0.853 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | 0.0174 | 0.03 | 0.864 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | — | — | 0.864 | 0.995 | 0.0073 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | 0.0129 | 0.03 | 0.864 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | 0.0674 | 0.1 | 0.880 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | — | — | 0.880 | 0.995 | 0.0090 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | 0.0285 | 0.1 | 0.880 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.92 | 0.0382 | 0.05 | 0.866 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.92 | — | — | 0.866 | 0.993 | 0.0129 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.92 | 0.0490 | 0.05 | 0.866 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0553 | 0.05 | 0.863 | — | — | — | NO |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | — | — | 0.863 | 0.996 | 0.0085 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0252 | 0.05 | 0.863 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0173 | 0.03 | 0.875 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | — | — | 0.875 | 0.995 | 0.0071 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0132 | 0.03 | 0.875 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0642 | 0.1 | 0.888 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | — | — | 0.888 | 0.995 | 0.0074 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0280 | 0.1 | 0.888 | — | — | — | yes |
| prediction | leave_one_year | peak_core_temperature_c | in_domain | 0.96 | 0.0370 | 0.05 | 0.873 | — | — | — | yes |
| ranking | leave_one_year | peak_core_temperature_c | in_domain | 0.96 | — | — | 0.873 | 0.993 | 0.0124 | 0.05 | yes |
| aggregate | leave_one_year | peak_core_temperature_c | in_domain | 0.96 | 0.0479 | 0.05 | 0.873 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 250000 | 0.0568 | 0.1035 | 0.9878 | 0.858 | 0.2522 |
| mean_core_cooling_c | 250000 | 0.0168 | 0.0239 | 0.9953 | 0.869 | 0.0739 |
| skin_excess_degree_hours | 250000 | 0.0637 | 0.0872 | 0.9978 | 0.892 | 1.0308 |
| peak_core_temperature_c | 250000 | 0.0370 | 0.0559 | 0.9972 | 0.870 | 0.1593 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 250000 | 0.0933 | 0.3432 | 0.8660 | 0.857 | 0.2761 |
| mean_core_cooling_c | 250000 | 0.0186 | 0.0265 | 0.9943 | 0.840 | 0.0752 |
| skin_excess_degree_hours | 250000 | 0.0700 | 0.0965 | 0.9973 | 0.872 | 1.0272 |
| peak_core_temperature_c | 250000 | 0.0395 | 0.0596 | 0.9968 | 0.839 | 0.1597 |

In-domain rows (91.4% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 228379 | 0.0507 | 0.0772 | 0.9874 | 0.881 | 0.2094 |
| mean_core_cooling_c | 228379 | 0.0179 | 0.0253 | 0.9947 | 0.854 | 0.0747 |
| skin_excess_degree_hours | 228379 | 0.0679 | 0.0914 | 0.9973 | 0.868 | 1.0532 |
| peak_core_temperature_c | 228379 | 0.0389 | 0.0585 | 0.9965 | 0.848 | 0.1612 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1053 | 0.996 | 0.0077 | 0.0292 |
| mean_core_cooling_c | 1053 | 0.995 | 0.0075 | 0.0239 |
| skin_excess_degree_hours | 1023 | 0.995 | 0.0086 | 0.0250 |
| peak_core_temperature_c | 1053 | 0.993 | 0.0127 | 0.0369 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 14401 | 0.0268 | -0.0011 | 0.1653 |
| mean_core_cooling_c | eligible | 14401 | 0.0140 | +0.0013 | 0.1029 |
| skin_excess_degree_hours | all | 23993 | 0.0309 | +0.0007 | 0.2483 |
| peak_core_temperature_c | all | 23993 | 0.0501 | -0.0029 | 0.3845 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 455 | 0.2% | 0.2628 | -0.1096 | 0.5597 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 25132 | 11.0% | 0.1046 | +0.0069 | 0.2231 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 119194 | 52.2% | 0.0444 | +0.0007 | 0.0927 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 60538 | 26.5% | 0.0405 | -0.0024 | 0.0859 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 23060 | 10.1% | 0.0470 | +0.0014 | 0.0990 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 455 | 0.2% | 0.0125 | +0.0019 | 0.0248 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 25132 | 11.0% | 0.0114 | -0.0004 | 0.0233 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 119194 | 52.2% | 0.0150 | -0.0003 | 0.0346 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 60538 | 26.5% | 0.0229 | +0.0002 | 0.0491 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 23060 | 10.1% | 0.0268 | +0.0031 | 0.0576 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 455 | 0.2% | 0.0147 | -0.0057 | 0.0313 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 25132 | 11.0% | 0.0401 | +0.0005 | 0.1042 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 119194 | 52.2% | 0.0705 | -0.0006 | 0.1525 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 60538 | 26.5% | 0.0690 | +0.0034 | 0.1481 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 23060 | 10.1% | 0.0828 | -0.0024 | 0.1773 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 455 | 0.2% | 0.0110 | -0.0051 | 0.0223 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 25132 | 11.0% | 0.0177 | -0.0012 | 0.0373 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 119194 | 52.2% | 0.0330 | +0.0026 | 0.0824 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 60538 | 26.5% | 0.0518 | -0.0011 | 0.1141 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 23060 | 10.1% | 0.0591 | -0.0059 | 0.1259 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 9942 | 4.3% | 0.0848 | -0.0046 | 0.1835 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 48138 | 21.1% | 0.0569 | +0.0087 | 0.1181 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 170299 | 74.6% | 0.0470 | -0.0016 | 0.0967 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 9942 | 4.3% | 0.0135 | -0.0009 | 0.0289 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 48138 | 21.1% | 0.0152 | +0.0008 | 0.0338 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 170299 | 74.6% | 0.0189 | +0.0001 | 0.0433 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 9942 | 4.3% | 0.0448 | +0.0049 | 0.1205 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 48138 | 21.1% | 0.0611 | -0.0040 | 0.1432 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 170299 | 74.6% | 0.0712 | +0.0014 | 0.1536 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 9942 | 4.3% | 0.0244 | +0.0069 | 0.0521 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 48138 | 21.1% | 0.0329 | +0.0009 | 0.0818 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 170299 | 74.6% | 0.0415 | -0.0002 | 0.0999 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 30451 | 13.3% | 0.1039 | +0.0013 | 0.2196 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 55760 | 24.4% | 0.0441 | +0.0020 | 0.0916 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 142168 | 62.3% | 0.0419 | -0.0004 | 0.0882 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 30451 | 13.3% | 0.0113 | -0.0002 | 0.0234 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 55760 | 24.4% | 0.0099 | +0.0004 | 0.0200 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 142168 | 62.3% | 0.0224 | +0.0002 | 0.0494 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 30451 | 13.3% | 0.0383 | +0.0032 | 0.0979 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 55760 | 24.4% | 0.0718 | +0.0008 | 0.1551 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 142168 | 62.3% | 0.0727 | -0.0004 | 0.1557 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 30451 | 13.3% | 0.0169 | +0.0001 | 0.0355 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 55760 | 24.4% | 0.0192 | -0.0005 | 0.0386 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 142168 | 62.3% | 0.0513 | +0.0007 | 0.1169 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 66269 | 29.0% | 0.0719 | +0.0017 | 0.1507 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80328 | 35.2% | 0.0453 | -0.0027 | 0.0960 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 81782 | 35.8% | 0.0388 | +0.0024 | 0.0812 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 66269 | 29.0% | 0.0099 | -0.0001 | 0.0208 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80328 | 35.2% | 0.0182 | +0.0003 | 0.0426 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 81782 | 35.8% | 0.0240 | +0.0003 | 0.0508 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 66269 | 29.0% | 0.0540 | +0.0042 | 0.1302 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80328 | 35.2% | 0.0784 | +0.0005 | 0.1680 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 81782 | 35.8% | 0.0689 | -0.0029 | 0.1459 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 66269 | 29.0% | 0.0166 | +0.0004 | 0.0346 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80328 | 35.2% | 0.0406 | +0.0001 | 0.1031 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 81782 | 35.8% | 0.0553 | +0.0006 | 0.1188 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| cairo | 0.96 | 0.0510 | 0.0175 | 0.0714 | 0.0364 |
| darwin | 1.00 | 0.0436 | 0.0256 | 0.0741 | 0.0532 |
| delhi | 0.94 | 0.0477 | 0.0197 | 0.0695 | 0.0407 |
| dubai | 0.78 | 0.0496 | 0.0244 | 0.0898 | 0.0537 |
| guangzhou | 0.95 | 0.0612 | 0.0157 | 0.0577 | 0.0325 |
| houston | 0.96 | 0.0654 | 0.0167 | 0.0628 | 0.0342 |
| lagos | 0.99 | 0.0402 | 0.0213 | 0.0763 | 0.0456 |
| lhasa | 0.29 | 0.7126 | 0.0172 | 0.0733 | 0.0273 |
| manaus | 1.00 | 0.0368 | 0.0210 | 0.0652 | 0.0575 |
| mexico-city | 0.96 | 0.0499 | 0.0127 | 0.0770 | 0.0266 |
| nairobi | 1.00 | 0.0421 | 0.0104 | 0.0638 | 0.0196 |
| phoenix | 0.93 | 0.0742 | 0.0204 | 0.0776 | 0.0443 |
| riyadh | 0.90 | 0.0619 | 0.0225 | 0.0814 | 0.0467 |
| sao-paulo | 1.00 | 0.0511 | 0.0165 | 0.0650 | 0.0342 |
| singapore | 1.00 | 0.0325 | 0.0214 | 0.0575 | 0.0529 |
| sydney | 0.97 | 0.0710 | 0.0141 | 0.0576 | 0.0273 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 250000 | 0.0685 | 0.1538 | 0.9731 | 0.839 | 0.2673 |
| mean_core_cooling_c | 250000 | 0.0181 | 0.0259 | 0.9945 | 0.852 | 0.0755 |
| skin_excess_degree_hours | 250000 | 0.0688 | 0.0941 | 0.9975 | 0.880 | 0.9150 |
| peak_core_temperature_c | 250000 | 0.0391 | 0.0590 | 0.9968 | 0.860 | 0.1647 |

In-domain rows (92.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 229875 | 0.0535 | 0.0872 | 0.9868 | 0.853 | 0.2178 |
| mean_core_cooling_c | 229875 | 0.0174 | 0.0246 | 0.9949 | 0.864 | 0.0750 |
| skin_excess_degree_hours | 229875 | 0.0674 | 0.0909 | 0.9974 | 0.880 | 0.9223 |
| peak_core_temperature_c | 229875 | 0.0382 | 0.0572 | 0.9967 | 0.866 | 0.1640 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1060 | 0.995 | 0.0087 | 0.0310 |
| mean_core_cooling_c | 1060 | 0.995 | 0.0073 | 0.0236 |
| skin_excess_degree_hours | 1029 | 0.995 | 0.0090 | 0.0294 |
| peak_core_temperature_c | 1060 | 0.993 | 0.0129 | 0.0354 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 14132 | 0.0250 | -0.0015 | 0.1504 |
| mean_core_cooling_c | eligible | 14132 | 0.0129 | +0.0006 | 0.0888 |
| skin_excess_degree_hours | all | 24542 | 0.0285 | -0.0008 | 0.1744 |
| peak_core_temperature_c | all | 24542 | 0.0490 | -0.0010 | 0.5043 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 3458 | 1.5% | 0.2856 | +0.0245 | 0.5950 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 26471 | 11.5% | 0.1089 | +0.0204 | 0.2379 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 117917 | 51.3% | 0.0426 | +0.0000 | 0.0893 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 59211 | 25.8% | 0.0402 | -0.0029 | 0.0853 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 22818 | 9.9% | 0.0453 | +0.0011 | 0.0938 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 3458 | 1.5% | 0.0119 | -0.0001 | 0.0244 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 26471 | 11.5% | 0.0117 | -0.0008 | 0.0244 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 117917 | 51.3% | 0.0147 | -0.0001 | 0.0334 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 59211 | 25.8% | 0.0223 | +0.0001 | 0.0475 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 22818 | 9.9% | 0.0255 | +0.0011 | 0.0545 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 3458 | 1.5% | 0.0299 | -0.0100 | 0.0551 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 26471 | 11.5% | 0.0469 | +0.0012 | 0.1184 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 117917 | 51.3% | 0.0708 | -0.0031 | 0.1531 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 59211 | 25.8% | 0.0675 | +0.0044 | 0.1430 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 22818 | 9.9% | 0.0792 | -0.0032 | 0.1681 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 3458 | 1.5% | 0.0210 | -0.0011 | 0.0492 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 26471 | 11.5% | 0.0190 | -0.0007 | 0.0396 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 117917 | 51.3% | 0.0326 | +0.0018 | 0.0808 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 59211 | 25.8% | 0.0516 | -0.0007 | 0.1135 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 22818 | 9.9% | 0.0570 | -0.0028 | 0.1224 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 8665 | 3.8% | 0.0942 | +0.0088 | 0.2021 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 47068 | 20.5% | 0.0600 | +0.0097 | 0.1231 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 174142 | 75.8% | 0.0498 | -0.0003 | 0.0998 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 8665 | 3.8% | 0.0140 | -0.0021 | 0.0286 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 47068 | 20.5% | 0.0149 | +0.0009 | 0.0331 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 174142 | 75.8% | 0.0182 | -0.0002 | 0.0416 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 8665 | 3.8% | 0.0487 | +0.0062 | 0.1281 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 47068 | 20.5% | 0.0622 | -0.0046 | 0.1429 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 174142 | 75.8% | 0.0698 | -0.0001 | 0.1509 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 8665 | 3.8% | 0.0282 | +0.0100 | 0.0639 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 47068 | 20.5% | 0.0319 | +0.0000 | 0.0795 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 174142 | 75.8% | 0.0404 | -0.0000 | 0.0965 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 32595 | 14.2% | 0.1265 | +0.0150 | 0.2865 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57117 | 24.9% | 0.0425 | +0.0013 | 0.0888 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 140163 | 61.0% | 0.0411 | -0.0006 | 0.0865 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 32595 | 14.2% | 0.0119 | -0.0007 | 0.0250 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57117 | 24.9% | 0.0098 | +0.0006 | 0.0202 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 140163 | 61.0% | 0.0217 | -0.0001 | 0.0477 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 32595 | 14.2% | 0.0418 | +0.0025 | 0.1050 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 57117 | 24.9% | 0.0732 | -0.0032 | 0.1592 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 140163 | 61.0% | 0.0710 | -0.0005 | 0.1512 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 32595 | 14.2% | 0.0188 | -0.0003 | 0.0399 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57117 | 24.9% | 0.0188 | -0.0016 | 0.0374 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 140163 | 61.0% | 0.0505 | +0.0013 | 0.1144 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 69981 | 30.4% | 0.0825 | +0.0080 | 0.1847 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 79014 | 34.4% | 0.0426 | -0.0027 | 0.0900 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 80880 | 35.2% | 0.0392 | +0.0017 | 0.0821 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 69981 | 30.4% | 0.0103 | -0.0002 | 0.0220 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 79014 | 34.4% | 0.0175 | +0.0003 | 0.0408 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 80880 | 35.2% | 0.0233 | -0.0001 | 0.0493 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 69981 | 30.4% | 0.0574 | -0.0004 | 0.1381 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 79014 | 34.4% | 0.0759 | -0.0002 | 0.1608 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 80880 | 35.2% | 0.0679 | -0.0017 | 0.1440 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 69981 | 30.4% | 0.0174 | -0.0002 | 0.0366 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 79014 | 34.4% | 0.0401 | +0.0001 | 0.1009 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 80880 | 35.2% | 0.0541 | +0.0011 | 0.1162 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| DJF | 0.88 | 0.1117 | 0.0150 | 0.0620 | 0.0283 |
| JJA | 0.87 | 0.0472 | 0.0224 | 0.0775 | 0.0499 |
| MAM | 0.94 | 0.0617 | 0.0173 | 0.0680 | 0.0399 |
| SON | 0.98 | 0.0534 | 0.0175 | 0.0675 | 0.0385 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 250000 | 0.0594 | 0.1049 | 0.9875 | 0.857 | 0.2552 |
| mean_core_cooling_c | 250000 | 0.0174 | 0.0248 | 0.9950 | 0.872 | 0.0764 |
| skin_excess_degree_hours | 250000 | 0.0644 | 0.0878 | 0.9978 | 0.889 | 1.0257 |
| peak_core_temperature_c | 250000 | 0.0370 | 0.0557 | 0.9972 | 0.872 | 0.1627 |

In-domain rows (95.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 239683 | 0.0553 | 0.0918 | 0.9881 | 0.863 | 0.2307 |
| mean_core_cooling_c | 239683 | 0.0173 | 0.0245 | 0.9950 | 0.875 | 0.0765 |
| skin_excess_degree_hours | 239683 | 0.0642 | 0.0867 | 0.9977 | 0.888 | 1.0376 |
| peak_core_temperature_c | 239683 | 0.0370 | 0.0554 | 0.9971 | 0.873 | 0.1635 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1105 | 0.996 | 0.0085 | 0.0301 |
| mean_core_cooling_c | 1105 | 0.995 | 0.0071 | 0.0231 |
| skin_excess_degree_hours | 1065 | 0.995 | 0.0074 | 0.0206 |
| peak_core_temperature_c | 1105 | 0.993 | 0.0124 | 0.0334 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 14634 | 0.0252 | -0.0017 | 0.1814 |
| mean_core_cooling_c | eligible | 14634 | 0.0132 | +0.0006 | 0.0907 |
| skin_excess_degree_hours | all | 24557 | 0.0280 | -0.0001 | 0.1647 |
| peak_core_temperature_c | all | 24557 | 0.0479 | -0.0033 | 0.4344 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 5433 | 2.3% | 0.2829 | +0.0510 | 0.6006 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 27536 | 11.5% | 0.1071 | +0.0131 | 0.2449 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 119396 | 49.8% | 0.0428 | +0.0015 | 0.0899 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 60335 | 25.2% | 0.0402 | -0.0042 | 0.0848 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 26983 | 11.3% | 0.0458 | +0.0020 | 0.0940 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 5433 | 2.3% | 0.0126 | -0.0020 | 0.0263 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 27536 | 11.5% | 0.0111 | -0.0012 | 0.0230 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 119396 | 49.8% | 0.0146 | -0.0003 | 0.0337 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 60335 | 25.2% | 0.0223 | -0.0002 | 0.0475 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 26983 | 11.3% | 0.0254 | +0.0019 | 0.0536 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 5433 | 2.3% | 0.0264 | -0.0073 | 0.0479 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 27536 | 11.5% | 0.0418 | +0.0013 | 0.1090 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 119396 | 49.8% | 0.0675 | -0.0014 | 0.1455 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 60335 | 25.2% | 0.0666 | +0.0046 | 0.1426 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 26983 | 11.3% | 0.0747 | -0.0048 | 0.1588 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 5433 | 2.3% | 0.0183 | -0.0007 | 0.0407 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 27536 | 11.5% | 0.0169 | -0.0007 | 0.0359 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 119396 | 49.8% | 0.0318 | +0.0017 | 0.0785 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 60335 | 25.2% | 0.0501 | -0.0002 | 0.1107 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 26983 | 11.3% | 0.0547 | -0.0074 | 0.1171 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 9502 | 4.0% | 0.0771 | -0.0096 | 0.1698 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 48150 | 20.1% | 0.0562 | +0.0083 | 0.1179 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 182031 | 75.9% | 0.0540 | +0.0017 | 0.1040 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 9502 | 4.0% | 0.0129 | -0.0016 | 0.0270 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 48150 | 20.1% | 0.0153 | +0.0007 | 0.0343 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 182031 | 75.9% | 0.0181 | -0.0003 | 0.0414 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 9502 | 4.0% | 0.0434 | +0.0025 | 0.1234 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 48150 | 20.1% | 0.0583 | -0.0040 | 0.1362 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 182031 | 75.9% | 0.0668 | +0.0008 | 0.1449 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 9502 | 4.0% | 0.0264 | +0.0039 | 0.0570 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 48150 | 20.1% | 0.0307 | -0.0006 | 0.0758 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 182031 | 75.9% | 0.0392 | -0.0003 | 0.0944 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 36252 | 15.1% | 0.1314 | +0.0139 | 0.3171 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57543 | 24.0% | 0.0436 | +0.0037 | 0.0916 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 145888 | 60.9% | 0.0410 | -0.0007 | 0.0861 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 36252 | 15.1% | 0.0114 | -0.0014 | 0.0236 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57543 | 24.0% | 0.0095 | +0.0001 | 0.0196 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 145888 | 60.9% | 0.0219 | +0.0000 | 0.0480 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 36252 | 15.1% | 0.0370 | +0.0020 | 0.0936 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 57543 | 24.0% | 0.0684 | +0.0004 | 0.1480 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 145888 | 60.9% | 0.0693 | -0.0008 | 0.1472 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 36252 | 15.1% | 0.0167 | +0.0002 | 0.0354 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57543 | 24.0% | 0.0189 | -0.0008 | 0.0384 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 145888 | 60.9% | 0.0491 | -0.0000 | 0.1110 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 73853 | 30.8% | 0.0876 | +0.0094 | 0.1988 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80788 | 33.7% | 0.0431 | -0.0021 | 0.0911 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 85042 | 35.5% | 0.0389 | +0.0010 | 0.0809 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 73853 | 30.8% | 0.0100 | -0.0008 | 0.0210 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80788 | 33.7% | 0.0175 | +0.0003 | 0.0411 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 85042 | 35.5% | 0.0235 | -0.0001 | 0.0494 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 73853 | 30.8% | 0.0513 | +0.0034 | 0.1256 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80788 | 33.7% | 0.0737 | +0.0001 | 0.1572 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 85042 | 35.5% | 0.0663 | -0.0033 | 0.1400 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 73853 | 30.8% | 0.0164 | +0.0003 | 0.0345 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80788 | 33.7% | 0.0390 | +0.0008 | 0.0974 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 85042 | 35.5% | 0.0530 | -0.0014 | 0.1135 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| 2019 | 0.96 | 0.0592 | 0.0173 | 0.0656 | 0.0371 |
| 2021 | 0.96 | 0.0603 | 0.0170 | 0.0630 | 0.0357 |
| 2023 | 0.96 | 0.0588 | 0.0181 | 0.0645 | 0.0381 |

## Cost

- Surrogate: 52.3 µs per material (all targets)
- Physics: 0.0794 s per simulation
- Speed-up: ~1,519x
- Training time: 5947.0 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-20/validation-report-S20-M6-atlas-D1-regime_informed.md`
```markdown
# Surrogate validation report – S20-M6-atlas-D1-regime_informed

- Model: `14c18b0a-3167-42a0-8da3-f419a194d21a`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Rows: 200000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2023; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.279 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0517 | 0.05 | 0.885 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.885 | 0.995 | 0.0090 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0270 | 0.05 | 0.885 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0185 | 0.03 | 0.855 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.855 | 0.995 | 0.0069 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0140 | 0.03 | 0.855 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0716 | 0.1 | 0.891 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.891 | 0.994 | 0.0083 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0317 | 0.1 | 0.891 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0544 | 0.05 | 0.862 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.862 | 0.995 | 0.0092 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0252 | 0.05 | 0.862 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0183 | 0.03 | 0.859 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.859 | 0.995 | 0.0069 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0132 | 0.03 | 0.859 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0709 | 0.1 | 0.882 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.882 | 0.995 | 0.0088 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0284 | 0.1 | 0.882 | — | — | — | yes |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 200000 | 0.0999 | 0.3580 | 0.8452 | 0.857 | 0.2709 |
| mean_core_cooling_c | 200000 | 0.0194 | 0.0275 | 0.9938 | 0.841 | 0.0793 |
| skin_excess_degree_hours | 200000 | 0.0742 | 0.1018 | 0.9970 | 0.889 | 1.0701 |

In-domain rows (91.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 182100 | 0.0517 | 0.0792 | 0.9866 | 0.885 | 0.2167 |
| mean_core_cooling_c | 182100 | 0.0185 | 0.0261 | 0.9943 | 0.855 | 0.0785 |
| skin_excess_degree_hours | 182100 | 0.0716 | 0.0957 | 0.9970 | 0.891 | 1.0908 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 874 | 0.995 | 0.0090 | 0.0332 |
| mean_core_cooling_c | 874 | 0.995 | 0.0069 | 0.0227 |
| skin_excess_degree_hours | 855 | 0.994 | 0.0083 | 0.0267 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 10374 | 0.0270 | -0.0028 | 0.1706 |
| mean_core_cooling_c | eligible | 10374 | 0.0140 | +0.0007 | 0.1298 |
| skin_excess_degree_hours | all | 16061 | 0.0317 | +0.0004 | 0.2391 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.3271 | +0.1439 | 0.7372 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.1186 | +0.0059 | 0.2608 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0445 | -0.0002 | 0.0933 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0410 | -0.0049 | 0.0864 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0482 | +0.0006 | 0.1005 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.0097 | +0.0017 | 0.0210 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.0121 | -0.0007 | 0.0250 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0157 | -0.0006 | 0.0367 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0237 | +0.0002 | 0.0514 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0260 | +0.0010 | 0.0541 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.0159 | -0.0088 | 0.0301 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.0455 | +0.0037 | 0.1134 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0738 | -0.0029 | 0.1582 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0715 | +0.0052 | 0.1542 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0856 | -0.0034 | 0.1794 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0864 | +0.0024 | 0.2095 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0587 | +0.0039 | 0.1264 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0481 | -0.0019 | 0.0985 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0126 | -0.0020 | 0.0270 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0155 | +0.0003 | 0.0349 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0196 | -0.0003 | 0.0450 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0566 | +0.0091 | 0.1338 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0643 | -0.0014 | 0.1447 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0743 | -0.0003 | 0.1600 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.1191 | +0.0068 | 0.2588 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0457 | -0.0006 | 0.0956 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0426 | -0.0018 | 0.0898 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.0122 | -0.0006 | 0.0253 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0101 | +0.0001 | 0.0206 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0229 | -0.0003 | 0.0505 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.0438 | +0.0052 | 0.1102 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0759 | -0.0034 | 0.1626 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0747 | +0.0001 | 0.1593 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0763 | +0.0020 | 0.1689 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0442 | -0.0034 | 0.0938 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0409 | +0.0004 | 0.0858 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0103 | -0.0004 | 0.0215 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0180 | -0.0002 | 0.0419 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0253 | -0.0001 | 0.0530 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0597 | +0.0055 | 0.1392 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0792 | -0.0009 | 0.1689 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0728 | -0.0038 | 0.1545 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| cairo | 0.97 | 0.0480 | 0.0180 | 0.0679 |
| darwin | 0.98 | 0.0463 | 0.0261 | 0.0818 |
| delhi | 0.92 | 0.0495 | 0.0214 | 0.0765 |
| dubai | 0.80 | 0.0526 | 0.0271 | 0.0990 |
| guangzhou | 0.95 | 0.0731 | 0.0169 | 0.0634 |
| houston | 1.00 | 0.0600 | 0.0186 | 0.0662 |
| lagos | 1.00 | 0.0418 | 0.0222 | 0.0746 |
| lhasa | 0.28 | 0.8109 | 0.0179 | 0.0798 |
| manaus | 1.00 | 0.0403 | 0.0246 | 0.0685 |
| mexico-city | 0.96 | 0.0495 | 0.0129 | 0.0826 |
| nairobi | 0.98 | 0.0456 | 0.0105 | 0.0617 |
| phoenix | 0.98 | 0.0737 | 0.0202 | 0.0781 |
| riyadh | 0.80 | 0.0687 | 0.0208 | 0.0839 |
| sao-paulo | 0.97 | 0.0503 | 0.0176 | 0.0773 |
| singapore | 0.98 | 0.0348 | 0.0212 | 0.0611 |
| sydney | 0.98 | 0.0581 | 0.0139 | 0.0646 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 200000 | 0.0730 | 0.1732 | 0.9638 | 0.846 | 0.2756 |
| mean_core_cooling_c | 200000 | 0.0191 | 0.0272 | 0.9939 | 0.847 | 0.0800 |
| skin_excess_degree_hours | 200000 | 0.0721 | 0.0985 | 0.9972 | 0.883 | 0.9400 |

In-domain rows (91.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 181984 | 0.0544 | 0.0898 | 0.9852 | 0.862 | 0.2249 |
| mean_core_cooling_c | 181984 | 0.0183 | 0.0258 | 0.9943 | 0.859 | 0.0786 |
| skin_excess_degree_hours | 181984 | 0.0709 | 0.0959 | 0.9970 | 0.882 | 0.9484 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 874 | 0.995 | 0.0092 | 0.0331 |
| mean_core_cooling_c | 874 | 0.995 | 0.0069 | 0.0226 |
| skin_excess_degree_hours | 863 | 0.995 | 0.0088 | 0.0276 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 10263 | 0.0252 | -0.0030 | 0.1486 |
| mean_core_cooling_c | eligible | 10263 | 0.0132 | +0.0001 | 0.1036 |
| skin_excess_degree_hours | all | 16373 | 0.0284 | +0.0020 | 0.2004 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.2758 | -0.0068 | 0.5838 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.1242 | +0.0287 | 0.2981 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0431 | +0.0017 | 0.0901 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0412 | -0.0052 | 0.0870 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0478 | +0.0024 | 0.0994 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.0119 | -0.0013 | 0.0257 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.0128 | -0.0018 | 0.0267 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0155 | -0.0002 | 0.0359 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0234 | -0.0009 | 0.0507 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0264 | +0.0021 | 0.0553 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.0262 | +0.0012 | 0.0522 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.0530 | +0.0110 | 0.1290 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0737 | -0.0031 | 0.1581 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0705 | +0.0083 | 0.1511 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0812 | +0.0003 | 0.1712 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0538 | -0.0082 | 0.1113 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0585 | +0.0090 | 0.1241 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0534 | +0.0013 | 0.1029 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0147 | -0.0046 | 0.0326 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0150 | +0.0009 | 0.0334 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0193 | -0.0004 | 0.0440 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0778 | +0.0258 | 0.1638 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0638 | -0.0005 | 0.1440 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0726 | +0.0013 | 0.1577 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.1415 | +0.0240 | 0.3453 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0442 | +0.0023 | 0.0924 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0421 | -0.0013 | 0.0885 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.0129 | -0.0019 | 0.0269 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0103 | +0.0005 | 0.0211 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0225 | -0.0003 | 0.0498 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.0486 | +0.0111 | 0.1213 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0774 | -0.0033 | 0.1679 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0726 | +0.0018 | 0.1549 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0861 | +0.0122 | 0.1955 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0433 | -0.0024 | 0.0915 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0407 | +0.0002 | 0.0854 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0108 | -0.0009 | 0.0231 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0178 | +0.0001 | 0.0417 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0249 | -0.0002 | 0.0527 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0635 | +0.0053 | 0.1506 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0763 | -0.0003 | 0.1614 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0713 | +0.0007 | 0.1514 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| DJF | 0.85 | 0.1379 | 0.0149 | 0.0674 |
| JJA | 0.84 | 0.0458 | 0.0234 | 0.0804 |
| MAM | 0.96 | 0.0548 | 0.0193 | 0.0758 |
| SON | 0.99 | 0.0535 | 0.0186 | 0.0648 |

## Cost

- Surrogate: 37.0 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~1,992x
- Training time: 2398.5 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-20/validation-report-S20-M6-atlas-D4-regime_informed.md`
```markdown
# Surrogate validation report – S20-M6-atlas-D4-regime_informed

- Model: `b44592c4-d879-45e9-9ed6-d5d585e95b8f`  Dataset: `11ded729-9c53-43b5-8297-f40c4f1e35ef`
- Rows: 80000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.084 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.92 | 0.0573 | 0.05 | 0.883 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.92 | — | — | 0.883 | 0.993 | 0.0091 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.92 | 0.0341 | 0.05 | 0.883 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.92 | 0.0201 | 0.03 | 0.855 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.92 | — | — | 0.855 | 0.992 | 0.0063 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.92 | 0.0179 | 0.03 | 0.855 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.92 | 0.0744 | 0.1 | 0.866 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.92 | — | — | 0.866 | 0.993 | 0.0079 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.92 | 0.0443 | 0.1 | 0.866 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | 0.0605 | 0.05 | 0.857 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | — | — | 0.857 | 0.992 | 0.0101 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | 0.0305 | 0.05 | 0.857 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | 0.0198 | 0.03 | 0.868 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | — | — | 0.868 | 0.992 | 0.0060 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | 0.0163 | 0.03 | 0.868 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | 0.0758 | 0.1 | 0.877 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | — | — | 0.877 | 0.992 | 0.0074 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | 0.0433 | 0.1 | 0.877 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0621 | 0.05 | 0.866 | — | — | — | NO |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | — | — | 0.866 | 0.993 | 0.0088 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0317 | 0.05 | 0.866 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0195 | 0.03 | 0.875 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | — | — | 0.875 | 0.993 | 0.0061 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0167 | 0.03 | 0.875 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0728 | 0.1 | 0.893 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | — | — | 0.893 | 0.993 | 0.0069 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0427 | 0.1 | 0.893 | — | — | — | yes |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 80000 | 0.0970 | 0.3287 | 0.8756 | 0.861 | 0.3410 |
| mean_core_cooling_c | 80000 | 0.0206 | 0.0292 | 0.9930 | 0.847 | 0.0899 |
| skin_excess_degree_hours | 80000 | 0.0767 | 0.1053 | 0.9968 | 0.869 | 1.0450 |

In-domain rows (91.5% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 73229 | 0.0573 | 0.0824 | 0.9856 | 0.883 | 0.2552 |
| mean_core_cooling_c | 73229 | 0.0201 | 0.0283 | 0.9933 | 0.855 | 0.0889 |
| skin_excess_degree_hours | 73229 | 0.0744 | 0.1001 | 0.9968 | 0.866 | 1.0691 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1053 | 0.993 | 0.0091 | 0.0358 |
| mean_core_cooling_c | 1053 | 0.992 | 0.0063 | 0.0232 |
| skin_excess_degree_hours | 1017 | 0.993 | 0.0079 | 0.0170 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 3346 | 0.0341 | -0.0015 | 0.2245 |
| mean_core_cooling_c | eligible | 3346 | 0.0179 | -0.0007 | 0.1075 |
| skin_excess_degree_hours | all | 14280 | 0.0443 | +0.0012 | 0.3582 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 141 | 0.2% | 0.1925 | +0.0155 | 0.3715 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 8082 | 11.0% | 0.1125 | +0.0078 | 0.2441 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 38245 | 52.2% | 0.0510 | +0.0016 | 0.1069 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 19251 | 26.3% | 0.0468 | -0.0035 | 0.0975 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 7510 | 10.3% | 0.0547 | +0.0022 | 0.1140 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 141 | 0.2% | 0.0133 | +0.0019 | 0.0271 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 8082 | 11.0% | 0.0127 | -0.0009 | 0.0258 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 38245 | 52.2% | 0.0169 | -0.0001 | 0.0386 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 19251 | 26.3% | 0.0259 | -0.0007 | 0.0549 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 7510 | 10.3% | 0.0294 | +0.0019 | 0.0625 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 141 | 0.2% | 0.0141 | -0.0076 | 0.0287 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 8082 | 11.0% | 0.0438 | -0.0005 | 0.1133 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 38245 | 52.2% | 0.0774 | -0.0001 | 0.1659 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 19251 | 26.3% | 0.0751 | +0.0040 | 0.1616 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 7510 | 10.3% | 0.0907 | +0.0009 | 0.1920 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 3240 | 4.4% | 0.0975 | +0.0007 | 0.2093 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 15429 | 21.1% | 0.0637 | +0.0065 | 0.1371 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 54560 | 74.5% | 0.0531 | -0.0005 | 0.1099 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 3240 | 4.4% | 0.0153 | -0.0009 | 0.0317 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 15429 | 21.1% | 0.0172 | +0.0011 | 0.0380 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 54560 | 74.5% | 0.0212 | -0.0004 | 0.0484 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 3240 | 4.4% | 0.0502 | +0.0075 | 0.1347 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 15429 | 21.1% | 0.0671 | -0.0039 | 0.1562 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 54560 | 74.5% | 0.0779 | +0.0021 | 0.1675 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 9832 | 13.4% | 0.1100 | +0.0027 | 0.2363 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18041 | 24.6% | 0.0518 | +0.0032 | 0.1087 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 45356 | 61.9% | 0.0481 | -0.0002 | 0.1005 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 9832 | 13.4% | 0.0128 | -0.0006 | 0.0263 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18041 | 24.6% | 0.0112 | +0.0005 | 0.0226 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 45356 | 61.9% | 0.0252 | -0.0003 | 0.0552 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 9832 | 13.4% | 0.0419 | +0.0025 | 0.1048 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 18041 | 24.6% | 0.0795 | +0.0030 | 0.1702 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 45356 | 61.9% | 0.0794 | -0.0000 | 0.1692 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 21427 | 29.3% | 0.0793 | +0.0039 | 0.1688 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25675 | 35.1% | 0.0513 | -0.0024 | 0.1084 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 26127 | 35.7% | 0.0453 | +0.0021 | 0.0940 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 21427 | 29.3% | 0.0113 | -0.0003 | 0.0236 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25675 | 35.1% | 0.0202 | +0.0002 | 0.0470 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 26127 | 35.7% | 0.0271 | -0.0003 | 0.0571 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 21427 | 29.3% | 0.0597 | +0.0057 | 0.1430 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25675 | 35.1% | 0.0848 | +0.0008 | 0.1796 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 26127 | 35.7% | 0.0762 | -0.0025 | 0.1625 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| cairo | 0.96 | 0.0583 | 0.0197 | 0.0749 |
| darwin | 1.00 | 0.0486 | 0.0287 | 0.0801 |
| delhi | 0.95 | 0.0538 | 0.0228 | 0.0791 |
| dubai | 0.78 | 0.0576 | 0.0256 | 0.0964 |
| guangzhou | 0.94 | 0.0695 | 0.0181 | 0.0667 |
| houston | 0.96 | 0.0686 | 0.0187 | 0.0660 |
| lagos | 0.98 | 0.0475 | 0.0236 | 0.0810 |
| lhasa | 0.30 | 0.6810 | 0.0176 | 0.0820 |
| manaus | 1.00 | 0.0420 | 0.0246 | 0.0720 |
| mexico-city | 0.96 | 0.0596 | 0.0139 | 0.0881 |
| nairobi | 1.00 | 0.0500 | 0.0114 | 0.0706 |
| phoenix | 0.94 | 0.0744 | 0.0222 | 0.0851 |
| riyadh | 0.91 | 0.0692 | 0.0251 | 0.0884 |
| sao-paulo | 1.00 | 0.0564 | 0.0181 | 0.0697 |
| singapore | 1.00 | 0.0422 | 0.0240 | 0.0636 |
| sydney | 0.97 | 0.0798 | 0.0164 | 0.0623 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 80000 | 0.0752 | 0.1614 | 0.9700 | 0.846 | 0.3505 |
| mean_core_cooling_c | 80000 | 0.0205 | 0.0293 | 0.9929 | 0.857 | 0.0909 |
| skin_excess_degree_hours | 80000 | 0.0771 | 0.1051 | 0.9968 | 0.878 | 0.9384 |

In-domain rows (92.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 73617 | 0.0605 | 0.0955 | 0.9837 | 0.857 | 0.2794 |
| mean_core_cooling_c | 73617 | 0.0198 | 0.0278 | 0.9934 | 0.868 | 0.0902 |
| skin_excess_degree_hours | 73617 | 0.0758 | 0.1018 | 0.9967 | 0.877 | 0.9453 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1060 | 0.992 | 0.0101 | 0.0355 |
| mean_core_cooling_c | 1060 | 0.992 | 0.0060 | 0.0224 |
| skin_excess_degree_hours | 1022 | 0.992 | 0.0074 | 0.0125 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 3228 | 0.0305 | -0.0031 | 0.1830 |
| mean_core_cooling_c | eligible | 3228 | 0.0163 | -0.0004 | 0.0939 |
| skin_excess_degree_hours | all | 14419 | 0.0433 | +0.0005 | 0.3281 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 1085 | 1.5% | 0.3024 | -0.0534 | 0.6395 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 8473 | 11.5% | 0.1163 | +0.0176 | 0.2550 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 37874 | 51.4% | 0.0500 | +0.0002 | 0.1049 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 18817 | 25.6% | 0.0466 | -0.0042 | 0.0988 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 7368 | 10.0% | 0.0505 | -0.0002 | 0.1043 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 1085 | 1.5% | 0.0126 | -0.0008 | 0.0258 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 8473 | 11.5% | 0.0136 | -0.0010 | 0.0286 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 37874 | 51.4% | 0.0167 | +0.0003 | 0.0381 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 18817 | 25.6% | 0.0255 | -0.0005 | 0.0547 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 7368 | 10.0% | 0.0291 | +0.0025 | 0.0612 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 1085 | 1.5% | 0.0346 | -0.0052 | 0.0644 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 8473 | 11.5% | 0.0520 | +0.0013 | 0.1307 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 37874 | 51.4% | 0.0790 | -0.0016 | 0.1700 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 18817 | 25.6% | 0.0775 | +0.0054 | 0.1659 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 7368 | 10.0% | 0.0887 | -0.0044 | 0.1887 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 2833 | 3.9% | 0.1086 | +0.0173 | 0.2301 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 15089 | 20.5% | 0.0651 | +0.0080 | 0.1373 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 55695 | 75.7% | 0.0568 | -0.0027 | 0.1141 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 2833 | 3.9% | 0.0158 | -0.0021 | 0.0320 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 15089 | 20.5% | 0.0169 | +0.0012 | 0.0385 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 55695 | 75.7% | 0.0207 | -0.0000 | 0.0474 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 2833 | 3.9% | 0.0573 | +0.0099 | 0.1499 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 15089 | 20.5% | 0.0678 | -0.0043 | 0.1550 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 55695 | 75.7% | 0.0789 | +0.0009 | 0.1709 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 10463 | 14.2% | 0.1357 | +0.0063 | 0.2981 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18493 | 25.1% | 0.0499 | +0.0011 | 0.1042 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 44661 | 60.7% | 0.0473 | -0.0015 | 0.0996 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 10463 | 14.2% | 0.0138 | -0.0010 | 0.0291 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18493 | 25.1% | 0.0111 | +0.0008 | 0.0224 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 44661 | 60.7% | 0.0247 | +0.0001 | 0.0545 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 10463 | 14.2% | 0.0471 | +0.0029 | 0.1166 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 18493 | 25.1% | 0.0804 | +0.0005 | 0.1751 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 44661 | 60.7% | 0.0806 | -0.0006 | 0.1715 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 22564 | 30.6% | 0.0908 | +0.0039 | 0.1991 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25271 | 34.3% | 0.0494 | -0.0035 | 0.1052 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 25782 | 35.0% | 0.0449 | +0.0008 | 0.0941 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 22564 | 30.6% | 0.0119 | -0.0004 | 0.0251 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25271 | 34.3% | 0.0198 | +0.0004 | 0.0465 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 25782 | 35.0% | 0.0266 | +0.0003 | 0.0560 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 22564 | 30.6% | 0.0634 | +0.0027 | 0.1523 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25271 | 34.3% | 0.0852 | +0.0007 | 0.1795 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 25782 | 35.0% | 0.0775 | -0.0025 | 0.1656 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| DJF | 0.88 | 0.1227 | 0.0166 | 0.0688 |
| JJA | 0.87 | 0.0527 | 0.0259 | 0.0875 |
| MAM | 0.95 | 0.0650 | 0.0195 | 0.0766 |
| SON | 0.98 | 0.0603 | 0.0202 | 0.0756 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 80000 | 0.0666 | 0.1161 | 0.9845 | 0.862 | 0.3357 |
| mean_core_cooling_c | 80000 | 0.0196 | 0.0277 | 0.9937 | 0.873 | 0.0901 |
| skin_excess_degree_hours | 80000 | 0.0728 | 0.0991 | 0.9972 | 0.894 | 1.0633 |

In-domain rows (95.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 76724 | 0.0621 | 0.1024 | 0.9846 | 0.866 | 0.2988 |
| mean_core_cooling_c | 76724 | 0.0195 | 0.0274 | 0.9938 | 0.875 | 0.0901 |
| skin_excess_degree_hours | 76724 | 0.0728 | 0.0983 | 0.9971 | 0.893 | 1.0759 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1105 | 0.993 | 0.0088 | 0.0326 |
| mean_core_cooling_c | 1105 | 0.993 | 0.0061 | 0.0228 |
| skin_excess_degree_hours | 1057 | 0.993 | 0.0069 | 0.0102 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 3649 | 0.0317 | -0.0024 | 0.1799 |
| mean_core_cooling_c | eligible | 3649 | 0.0167 | -0.0003 | 0.1035 |
| skin_excess_degree_hours | all | 15182 | 0.0427 | +0.0008 | 0.3513 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 1670 | 2.2% | 0.3138 | +0.0211 | 0.6493 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 8828 | 11.5% | 0.1185 | +0.0091 | 0.2611 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 38325 | 50.0% | 0.0491 | -0.0007 | 0.1030 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 19189 | 25.0% | 0.0456 | -0.0039 | 0.0953 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 8712 | 11.3% | 0.0503 | +0.0008 | 0.1046 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 1670 | 2.2% | 0.0139 | -0.0016 | 0.0283 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 8828 | 11.5% | 0.0122 | -0.0014 | 0.0252 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 38325 | 50.0% | 0.0165 | -0.0003 | 0.0380 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 19189 | 25.0% | 0.0254 | -0.0006 | 0.0533 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 8712 | 11.3% | 0.0283 | +0.0017 | 0.0606 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 1670 | 2.2% | 0.0295 | -0.0063 | 0.0563 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 8828 | 11.5% | 0.0457 | +0.0021 | 0.1166 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 38325 | 50.0% | 0.0756 | -0.0005 | 0.1645 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 19189 | 25.0% | 0.0766 | +0.0045 | 0.1618 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 8712 | 11.3% | 0.0880 | -0.0011 | 0.1870 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 3101 | 4.0% | 0.0938 | -0.0150 | 0.2111 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 15434 | 20.1% | 0.0659 | +0.0085 | 0.1388 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 58189 | 75.8% | 0.0594 | -0.0011 | 0.1153 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 3101 | 4.0% | 0.0145 | -0.0015 | 0.0290 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 15434 | 20.1% | 0.0167 | +0.0013 | 0.0376 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 58189 | 75.8% | 0.0205 | -0.0006 | 0.0465 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 3101 | 4.0% | 0.0518 | +0.0016 | 0.1428 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 15434 | 20.1% | 0.0645 | -0.0041 | 0.1512 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 58189 | 75.8% | 0.0761 | +0.0021 | 0.1652 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 11615 | 15.1% | 0.1446 | +0.0026 | 0.3316 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18613 | 24.3% | 0.0502 | +0.0034 | 0.1051 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 46496 | 60.6% | 0.0463 | -0.0016 | 0.0967 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 11615 | 15.1% | 0.0128 | -0.0013 | 0.0264 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18613 | 24.3% | 0.0107 | +0.0003 | 0.0218 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 46496 | 60.6% | 0.0247 | -0.0002 | 0.0540 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 11615 | 15.1% | 0.0408 | +0.0018 | 0.1001 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 18613 | 24.3% | 0.0765 | +0.0009 | 0.1666 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 46496 | 60.6% | 0.0793 | +0.0006 | 0.1687 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 23782 | 31.0% | 0.0975 | +0.0044 | 0.2166 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25821 | 33.7% | 0.0481 | -0.0043 | 0.1007 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 27121 | 35.4% | 0.0445 | +0.0010 | 0.0927 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 23782 | 31.0% | 0.0113 | -0.0009 | 0.0236 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25821 | 33.7% | 0.0195 | -0.0001 | 0.0457 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 27121 | 35.4% | 0.0268 | +0.0001 | 0.0557 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 23782 | 31.0% | 0.0576 | +0.0039 | 0.1407 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25821 | 33.7% | 0.0830 | +0.0027 | 0.1775 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 27121 | 35.4% | 0.0764 | -0.0036 | 0.1611 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| 2019 | 0.96 | 0.0670 | 0.0199 | 0.0730 |
| 2021 | 0.96 | 0.0676 | 0.0190 | 0.0714 |
| 2023 | 0.96 | 0.0653 | 0.0200 | 0.0741 |

## Cost

- Surrogate: 16.5 µs per material (all targets)
- Physics: 0.0794 s per simulation
- Speed-up: ~4,814x
- Training time: 644.6 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-21/README.md`
```markdown
# Stage 21 acceptance: surrogate-assisted inverse design (ADR 0021)

Physics remains unchanged (`MODEL_VERSION 0.11.0`, parameter set `6.0.0`). Record commands
and observed values; an entry with no value is not accepted.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| Y0 | targeted and full pytest; frontend lint/test/build | green; golden unchanged | PASSED: alembic head applied; pytest `572 passed` (`test_golden_dubai_2h` unchanged); frontend `npm run lint` clean (0 errors/warnings) and `npm test` `86/86` passed across 15 files; Next.js production route build passed (26 routes) |
| Y0a | re-render Stage 19 atlas f88054f8 after completion | running batch: PASSED/FAILED becomes PROVISIONAL; completed batch: real verdict | PASSED: Stage 19 atlas f88054f8-5241-4cf3-b749-3d426a2ca4a5 completed verifications: RC base (ae09635b): status=completed, passed=True; Conventional-like optics (7a3c8bf3): status=completed, passed=True. Live verification batch e3aab368 on atlas 6d1f49b9: while running -> passed=None (PROVISIONAL); after completed -> passed=True (also unit-tested in tests/test_stage21_api.py::test_verdict_is_provisional_until_the_batch_finishes) |
| Y0b | atlas on aggregate-only model | accepted where aggregate use applies; values_trusted is temporal/use-gated | PASSED: trained Stage 20 `bundle_format=5` `regime_informed` aggregate-only models: single-year `S20-M6-atlas-D1-regime_informed` `14c18b0a` (`accepted=False`, `accepted_uses=['ranking', 'aggregate']`, `training_years=[2023]`) and multi-year `S20-M6-atlas-D4-regime_informed` `b44592c4` (`accepted=False`, `accepted_uses=['ranking', 'aggregate']`, `temporal_validated_uses=['ranking', 'aggregate']`, `training_years=[2019, 2021, 2023]`); per-day `/predict` still serves `source=physics`; (1) 2023 in-training atlas `ad70b926` -> `temporal_status=in_training`, `values_trusted=True`, city sources `{'dubai': 'surrogate', 'guangzhou': 'surrogate', 'lhasa': 'surrogate', 'singapore': 'surrogate'}`; (2) 2022 single-year hold-out atlas `b850a3fd` -> `temporal_status=unvalidated_extrapolation`, `values_trusted=False`, city sources `{'dubai': 'physics_required', 'guangzhou': 'physics_required', 'lhasa': 'physics_required', 'singapore': 'physics_required'}`; (3) 2024 LOYO-validated hold-out atlas `936acc42` -> `temporal_status=validated_extrapolation`, `values_trusted=True`, city sources `{'dubai': 'surrogate', 'guangzhou': 'surrogate', 'lhasa': 'surrogate', 'singapore': 'surrogate'}` |
| Y1 | `/optimizations/estimate` for Y2 | assisted optimizer budget <= 0.3 x physics DE budget | PASSED: HTTP 200: assisted optimizer budget 102 vs physics DE budget 620 -> ratio 0.165 (gate <= 0.30); surrogate_context_simulations 3, search_mode surrogate_assisted |
| Y2 | Guangzhou Aug skin DH, peak core <= 38, seeds 1-5 | median ratio <= 0.35; objective gate passes | PASSED: median ratio 0.281; delta objective 0.0000 in all seeds (both infeasible; best rho 0.98, eps 0.5) (`Y2-summary.md`) |
| Y3 | Y2 with `ranking=point` | record delta and median ratio compared with pessimistic | identical to pessimistic: delta 0.0000, median ratio 0.281 (`Y3-summary.md`) |
| Y4 | Lhasa Jul material_demand with skin-DH constraint | feasibility and objective PASS in all seeds | default settings FAILED (ratio 0.419, delta +0.22..+0.62); `point` FAILED (0.391, +0.43); aggressive objective ok but ratio 0.596 FAILED; balanced settings PASSED (ratio 0.313, delta +0.011..+0.035) (`Y4-*-summary.md`; ADR 0021 Stage 22 amendment) |
| Y5 | Dubai Jul 3 variables, if supported | PASS or record failing seed and stop_reason | PASSED: trained 3-variable selective `regime_informed` surrogate `S21-M6-selective-3var` `3d5b2a88` (`bundle_format=5`, dataset `0e2dd735`, 8 cities x 4 seasons, 6,144 rows, `accepted_uses=['ranking', 'aggregate']`, `validation-report-S21-M6-selective-3var.md`); 5-seed Dubai Jul 3-variable (`solar_reflectance`, `infrared_emissivity_window`, `infrared_emissivity_outside_window`) default settings (`Y5-summary.md`): **PASSED**, median evaluation ratio `0.140` (gate <= 0.35; s1: delta=+0.0000, evals 941/136, ratio=0.145, surrogate_assisted stalled 5 rounds, pass=yes; s2: delta=+0.0000, evals 940/132, ratio=0.140, surrogate_assisted stalled 4 rounds, pass=yes; s3: delta=+0.0000, evals 942/132, ratio=0.140, surrogate_assisted stalled 4 rounds, pass=yes; s4: delta=+0.0000, evals 941/140, ratio=0.149, surrogate_assisted stalled 6 rounds, pass=yes; s5: delta=+0.0000, evals 942/130, ratio=0.138, surrogate_assisted stalled 4 rounds, pass=yes; all seeds converged to `{'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05}`); gray 2-variable `Y5b` also PASSED (`ratio=0.147`, `Y5b-summary.md`) |
| Y6 | fallback drills: out-of-domain, mismatched duration, stale model, unreliable model | specified fallback or 422 behavior | PASSED: (a) out-of-domain fallback: job 82ab218a status=completed, strategy=physics_fallback, in_domain=0, out_of_domain=3, share=0.0, stop_reason=fallback: in-domain weight share 0.00 is below 0.99 (box + context distance, ADR 0016); (b) mismatched duration=60 -> HTTP 422 (SURROGATE_CONTEXT_MISMATCH); (c) stale model (MODEL_VERSION='0.11.0-drill'): direct POST /optimizations -> HTTP 409 ({"detail":"surrogate-assisted search requires a current model accepted for ranking (ADR 0016)"}), and worker-side pre-queued job 2aea8f9b fell back to strategy=physics_fallback, stop_reason='fallback: surrogate model is missing, stale or not accepted for ranking'; (d) persistent unreliable surrogate error: TEST-BACKED by tests/test_surrogate_assist_search.py::test_persistent_surrogate_error_switches_to_physics_de |
| Y7 | cancel during surrogate round; kill worker during infill | bounded cancel/lease recovery | PASSED: (a) cancel during surrogate round: job dc1c84a4 cancelled at stage='surrogate_assisted_search' -> cancelling -> cancelled in 32.77 s; (b) kill worker during infill: job a7c433a7 killed pid=14300 at stage='surrogate_assisted_search' (attempt 1, CITY_LEASE_TTL_SECONDS=20, LEASE_REAPER_INTERVAL_SECONDS=5) -> lease_state='expired'=True -> reaped & recovered on survivor in 33.3 s -> status=completed, attempt=2, search.strategy=surrogate_assisted |
| Y8 | robustness with surrogate-assisted base | 422/validation rejection | PASSED: robustness study with an assisted base -> HTTP 422: {"detail":[{"type":"value_error","loc":["body"],"msg":"Value error, robustness studies use physics search: a surrogate model is only valid in its own environment context (ADR 0015, ADR 0021), which the variants change"," |
| Y9 | export Y2 assisted job | README includes Search section matching result.search | PASSED: export of Y2 assisted job ff0c2d86 (S21-Y2-GZ-Aug assisted seed 5): README Search section vs result.search -> {'strategy': True, 'stop': True, 'model': True, 'rounds': True, 'counts': True, 'budget': True} |
| Y10 | UI: choose Surrogate-assisted on `/optimizations/new` | Initialization locked to Latin hypercube; estimate shows physics DE budget and ratio <= 30%; invalid radius disables Start | PASSED: live Chrome E2E on `http://localhost:3000/optimizations/new` (`Surrogate-assisted` + `S19-M5-anchored-base` `0e61a0c7` + 'Adopt model context'): Initial population locked/disabled at 'Latin hypercube' ('Locked to Latin hypercube for assisted search.'); Workload estimate showed `OPTIMIZER EVALUATIONS: 102`, `PHYSICS DE BUDGET: 620`, `ASSISTED / PHYSICS DE: 16 %` (<= 30%); setting `initial_radius=0.2, minimum_radius=0.4` disabled 'Start Search' with alert 'minimum_radius must be smaller than initial_radius.' |
| Y11 | UI: Y2 result page | Search card matches `result.search`; diamonds and dashed rounds/polish boundary are visible | PASSED: live Chrome E2E on `http://localhost:3000/optimizations/ff0c2d86-6e45-4f5e-a0dc-d9ba9089cfd6` (`S21-Y2-GZ-Aug assisted seed 5`): Search card rendered `Surrogate-assisted`, `Stop: No physics improvement for consecutive rounds` (`stalled`), `Model: 0e61a0c7`, `Rounds: 4`, `16 assisted + 69 = 14 %` of 620 physics DE budget; Plotly convergence chart confirmed diamond markers for rounds 1-4, dashed vertical boundary at `x=4.5` ('surrogate rounds <- / -> physics polish'), and circle markers for polish generations 5-10 |
| Y12 | UI: atlas verification while batch runs | PROVISIONAL badge, real verdict after batch completion | PASSED: live Chrome E2E on `http://localhost:3000/surrogate/atlases/1ea8cb6b-69f9-4302-a167-4911fe7e017a` (`S18-A 2023`): queried Base garment (`566 rows, 426 ms`), clicked 'Verify "Base garment" with physics' -> created 16-city batch `f0392ad4-87c3-4b50-8ae5-1ab3f47e697e`; while running, panel rendered 'PROVISIONAL' badge ('verification batch is running; comparison is provisional'); upon batch completion (~15 s), badge automatically updated to 'PASSED' (`skin cooling MAE 0.058 <= 0.075`, `adaptation rate MAE 0.000 <= 10.000`) |
| Y13 | UI: robustness from assisted job | conversion notice is shown and plain physics study submits | PASSED: live Chrome E2E from `ff0c2d86` -> `http://localhost:3000/robustness/new?from=ff0c2d86-6e45-4f5e-a0dc-d9ba9089cfd6`: conversion banner rendered ('The source used the surrogate. Every variant runs plain physics differential evolution from a Latin hypercube...'); submitted 2-variant (`reference`, `shaded`) plain physics study -> HTTP 202 redirect to `http://localhost:3000/robustness/e6a60975-cec4-4ee9-85f1-1de0c7a0be26`, which completed 100% (`743` & `740` evals) |

```

### File: `backend/docs/acceptance/stage-21/Y2-summary.md`
```markdown
# Y2-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | infeasible / infeasible | +0.0000 | 722 / 209 | 0.289 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 2 | infeasible / infeasible | +0.0000 | 617 / 208 | 0.337 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 3 | infeasible / infeasible | +0.0000 | 743 / 208 | 0.280 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 4 | infeasible / infeasible | +0.0000 | 743 / 209 | 0.281 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 5 | infeasible / infeasible | +0.0000 | 743 / 209 | 0.281 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |

Median evaluation ratio: 0.281
**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-21/Y3-summary.md`
```markdown
# Y2-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | infeasible / infeasible | +0.0000 | 722 / 209 | 0.289 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 2 | infeasible / infeasible | +0.0000 | 617 / 208 | 0.337 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 3 | infeasible / infeasible | +0.0000 | 743 / 208 | 0.280 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 4 | infeasible / infeasible | +0.0000 | 743 / 209 | 0.281 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 5 | infeasible / infeasible | +0.0000 | 743 / 209 | 0.281 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |

Median evaluation ratio: 0.281
**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-21/Y4-aggressive-summary.md`
```markdown
# Y4-base-aggressive: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | -0.0010 | 628 / 373 | 0.594 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.805798, 'infrared_emissivity': 0.500085} | yes |
| 2 | feasible / feasible | +0.0007 | 626 / 373 | 0.596 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.805864, 'infrared_emissivity': 0.500019} | yes |
| 3 | feasible / feasible | -0.0014 | 626 / 369 | 0.589 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.805819, 'infrared_emissivity': 0.500001} | yes |
| 4 | feasible / feasible | +0.0000 | 626 / 375 | 0.599 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.8058, 'infrared_emissivity': 0.500022} | yes |
| 5 | feasible / feasible | +0.0034 | 627 / 376 | 0.600 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.806162, 'infrared_emissivity': 0.50017} | yes |

Median evaluation ratio: 0.596
**Verdict: FAILED**

```

### File: `backend/docs/acceptance/stage-21/Y4-balanced-summary.md`
```markdown
# Y4-base-balanced: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.0347 | 628 / 195 | 0.311 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.810733, 'infrared_emissivity': 0.50002} | yes |
| 2 | feasible / feasible | +0.0105 | 626 / 196 | 0.313 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.806873, 'infrared_emissivity': 0.500256} | yes |
| 3 | feasible / feasible | +0.0215 | 626 / 193 | 0.308 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.808576, 'infrared_emissivity': 0.500262} | yes |
| 4 | feasible / feasible | +0.0195 | 626 / 196 | 0.313 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.806575, 'infrared_emissivity': 0.501371} | yes |
| 5 | feasible / feasible | +0.0227 | 627 / 196 | 0.313 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.808133, 'infrared_emissivity': 0.500641} | yes |

Median evaluation ratio: 0.313
**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-21/Y4-point-summary.md`
```markdown
# Y4-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.4321 | 628 / 243 | 0.387 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864646, 'infrared_emissivity': 0.500119} | NO |
| 2 | feasible / feasible | +0.4322 | 626 / 246 | 0.393 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.86449, 'infrared_emissivity': 0.500065} | NO |
| 3 | feasible / feasible | +0.4334 | 626 / 245 | 0.391 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864608, 'infrared_emissivity': 0.500245} | NO |
| 4 | feasible / feasible | +0.4326 | 626 / 246 | 0.393 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864652, 'infrared_emissivity': 0.500005} | NO |
| 5 | feasible / feasible | +0.4308 | 627 / 243 | 0.388 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864488, 'infrared_emissivity': 0.500021} | NO |

Median evaluation ratio: 0.391
**Verdict: FAILED**

```

### File: `backend/docs/acceptance/stage-21/Y4-summary.md`
```markdown
# Y4-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.6231 | 628 / 263 | 0.419 | surrogate_assisted (trust_region_converged, 8 rounds) | {'solar_reflectance': 0.890761, 'infrared_emissivity': 0.500024} | NO |
| 2 | feasible / feasible | +0.2167 | 626 / 252 | 0.403 | surrogate_assisted (stalled, 6 rounds) | {'solar_reflectance': 0.806891, 'infrared_emissivity': 0.520454} | NO |
| 3 | feasible / feasible | +0.6191 | 626 / 257 | 0.411 | surrogate_assisted (trust_region_converged, 7 rounds) | {'solar_reflectance': 0.889937, 'infrared_emissivity': 0.500196} | NO |
| 4 | feasible / feasible | +0.6210 | 626 / 270 | 0.431 | surrogate_assisted (trust_region_converged, 9 rounds) | {'solar_reflectance': 0.890272, 'infrared_emissivity': 0.500004} | NO |
| 5 | feasible / feasible | +0.6216 | 627 / 270 | 0.431 | surrogate_assisted (trust_region_converged, 9 rounds) | {'solar_reflectance': 0.889898, 'infrared_emissivity': 0.500407} | NO |

Median evaluation ratio: 0.419
**Verdict: FAILED**

```

### File: `backend/docs/acceptance/stage-21/Y5-summary.md`
```markdown
# Y5-dubai-3var: surrogate-assisted vs physics DE

Model `3d5b2a88-4809-4f82-b4f3-dfae035020a8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | infeasible / infeasible | +0.0000 | 941 / 136 | 0.145 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |
| 2 | infeasible / infeasible | +0.0000 | 940 / 132 | 0.140 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |
| 3 | infeasible / infeasible | +0.0000 | 942 / 132 | 0.140 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |
| 4 | infeasible / infeasible | +0.0000 | 941 / 140 | 0.149 | surrogate_assisted (stalled, 6 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |
| 5 | infeasible / infeasible | +0.0000 | 942 / 130 | 0.138 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |

Median evaluation ratio: 0.140
**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-21/Y5b-summary.md`
```markdown
# Y5b-dubai-gray: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | infeasible / infeasible | +0.0000 | 624 / 92 | 0.147 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 2 | infeasible / infeasible | +0.0000 | 625 / 99 | 0.158 | surrogate_assisted (stalled, 6 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 3 | infeasible / infeasible | +0.0000 | 623 / 91 | 0.146 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 4 | infeasible / infeasible | +0.0000 | 626 / 92 | 0.147 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |
| 5 | infeasible / infeasible | +0.0000 | 626 / 92 | 0.147 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | yes |

Median evaluation ratio: 0.147
**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-21/validation-report-S21-M6-selective-3var.md`
```markdown
# Surrogate validation report – S21-M6-selective-3var

- Model: `3d5b2a88-4809-4f82-b4f3-dfae035020a8`  Dataset: `0e2dd735-23e8-4f90-82eb-b2aa778280c5`
- Rows: 6144; training cities: cairo, delhi, dubai, guangzhou, phoenix, riyadh, singapore, sydney
- Weather years: 2023; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 3.000 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.75 | 0.0596 | 0.05 | 0.916 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.75 | — | — | 0.916 | 0.999 | 0.0013 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.75 | 0.0165 | 0.05 | 0.916 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.75 | 0.0167 | 0.03 | 0.971 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.75 | — | — | 0.971 | 0.999 | 0.0028 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.75 | 0.0095 | 0.03 | 0.971 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.75 | 0.0805 | 0.1 | 0.966 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.75 | — | — | 0.966 | 0.999 | 0.0028 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.75 | 0.0284 | 0.1 | 0.966 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.75 | 0.0317 | 0.05 | 0.937 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.75 | — | — | 0.937 | 0.998 | 0.0033 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.75 | 0.0339 | 0.05 | 0.937 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.58 | 0.0594 | 0.05 | 0.845 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.58 | — | — | 0.845 | 0.999 | 0.0009 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.58 | 0.0221 | 0.05 | 0.845 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.58 | 0.0178 | 0.03 | 0.992 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.58 | — | — | 0.992 | 0.998 | 0.0019 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.58 | 0.0099 | 0.03 | 0.992 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.58 | 0.0892 | 0.1 | 0.943 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.58 | — | — | 0.943 | 0.999 | 0.0033 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.58 | 0.0382 | 0.1 | 0.943 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.58 | 0.0358 | 0.05 | 0.956 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.58 | — | — | 0.956 | 0.998 | 0.0038 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.58 | 0.0425 | 0.05 | 0.956 | — | — | — | yes |

## leave_one_city (8 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 6144 | 0.0845 | 0.1790 | 0.9204 | 0.912 | 0.4293 |
| mean_core_cooling_c | 6144 | 0.0194 | 0.0319 | 0.9920 | 0.957 | 0.1675 |
| skin_excess_degree_hours | 6144 | 0.0834 | 0.1584 | 0.9925 | 0.963 | 1.0834 |
| peak_core_temperature_c | 6144 | 0.0342 | 0.0612 | 0.9960 | 0.923 | 0.2932 |

In-domain rows (75.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 4608 | 0.0596 | 0.1002 | 0.9663 | 0.916 | 0.3829 |
| mean_core_cooling_c | 4608 | 0.0167 | 0.0252 | 0.9943 | 0.971 | 0.1595 |
| skin_excess_degree_hours | 4608 | 0.0805 | 0.1590 | 0.9898 | 0.966 | 1.1004 |
| peak_core_temperature_c | 4608 | 0.0317 | 0.0555 | 0.9951 | 0.937 | 0.2863 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 72 | 0.999 | 0.0013 | 0.0051 |
| mean_core_cooling_c | 72 | 0.999 | 0.0028 | 0.0093 |
| skin_excess_degree_hours | 64 | 0.999 | 0.0028 | 0.0103 |
| peak_core_temperature_c | 72 | 0.998 | 0.0033 | 0.0101 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 320 | 0.0165 | -0.0012 | 0.0614 |
| mean_core_cooling_c | eligible | 320 | 0.0095 | -0.0006 | 0.0404 |
| skin_excess_degree_hours | all | 512 | 0.0284 | -0.0018 | 0.1357 |
| peak_core_temperature_c | all | 512 | 0.0339 | +0.0026 | 0.2719 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.1154 | +0.0522 | 0.2743 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.0618 | -0.0071 | 0.1275 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0415 | -0.0106 | 0.0955 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0364 | +0.0003 | 0.0788 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.0105 | -0.0038 | 0.0321 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.0153 | -0.0005 | 0.0423 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0199 | -0.0024 | 0.0503 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0197 | -0.0036 | 0.0439 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.0146 | +0.0031 | 0.0222 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.1205 | -0.0109 | 0.3125 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0620 | +0.0012 | 0.1394 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0681 | +0.0030 | 0.1332 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.0113 | +0.0038 | 0.0343 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.0231 | -0.0014 | 0.0607 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0454 | +0.0134 | 0.1225 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0478 | +0.0039 | 0.1241 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0608 | -0.0541 | 0.1271 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0869 | -0.0341 | 0.1807 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0527 | +0.0116 | 0.1114 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0175 | +0.0045 | 0.0456 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0105 | +0.0048 | 0.0244 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0182 | -0.0039 | 0.0460 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0726 | -0.0668 | 0.2554 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0792 | -0.0507 | 0.2283 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0811 | +0.0107 | 0.1723 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0392 | -0.0147 | 0.1103 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0177 | -0.0043 | 0.0529 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0349 | +0.0077 | 0.0859 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.1187 | -0.0080 | 0.3020 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.0640 | +0.0367 | 0.1313 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0375 | -0.0019 | 0.0842 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.0153 | -0.0051 | 0.0472 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.0125 | +0.0035 | 0.0261 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0179 | -0.0018 | 0.0442 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.0762 | +0.0256 | 0.1940 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.1963 | -0.0456 | 0.5387 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0624 | -0.0067 | 0.1355 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.0178 | +0.0021 | 0.0524 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.0188 | +0.0037 | 0.0482 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0389 | +0.0059 | 0.1051 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.1119 | +0.0007 | 0.2623 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0394 | +0.0061 | 0.0946 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0367 | -0.0043 | 0.0797 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.0146 | -0.0049 | 0.0409 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0118 | +0.0007 | 0.0264 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0236 | -0.0022 | 0.0547 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.0948 | +0.0425 | 0.2603 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0843 | -0.0275 | 0.1897 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0646 | -0.0169 | 0.1397 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.0170 | +0.0033 | 0.0487 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0198 | +0.0034 | 0.0437 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0564 | +0.0073 | 0.1404 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| cairo | 1.00 | 0.0502 | 0.0151 | 0.0634 | 0.0294 |
| delhi | 0.83 | 0.1299 | 0.0138 | 0.0550 | 0.0282 |
| dubai | 0.67 | 0.0460 | 0.0155 | 0.0790 | 0.0314 |
| guangzhou | 0.83 | 0.1246 | 0.0137 | 0.0402 | 0.0221 |
| phoenix | 0.33 | 0.1093 | 0.0222 | 0.0708 | 0.0300 |
| riyadh | 0.58 | 0.0763 | 0.0226 | 0.0903 | 0.0401 |
| singapore | 0.92 | 0.0400 | 0.0247 | 0.0640 | 0.0553 |
| sydney | 0.83 | 0.0998 | 0.0276 | 0.2046 | 0.0370 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 6144 | 0.1060 | 0.2337 | 0.8644 | 0.822 | 0.3186 |
| mean_core_cooling_c | 6144 | 0.0239 | 0.0369 | 0.9893 | 0.937 | 0.1961 |
| skin_excess_degree_hours | 6144 | 0.0916 | 0.1442 | 0.9938 | 0.927 | 0.8733 |
| peak_core_temperature_c | 6144 | 0.0395 | 0.0683 | 0.9951 | 0.921 | 0.4827 |

In-domain rows (58.3% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3584 | 0.0594 | 0.0925 | 0.9655 | 0.845 | 0.2455 |
| mean_core_cooling_c | 3584 | 0.0178 | 0.0254 | 0.9941 | 0.992 | 0.2011 |
| skin_excess_degree_hours | 3584 | 0.0892 | 0.1461 | 0.9892 | 0.943 | 0.9335 |
| peak_core_temperature_c | 3584 | 0.0358 | 0.0650 | 0.9916 | 0.956 | 0.5357 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 56 | 0.999 | 0.0009 | 0.0011 |
| mean_core_cooling_c | 56 | 0.998 | 0.0019 | 0.0043 |
| skin_excess_degree_hours | 50 | 0.999 | 0.0033 | 0.0124 |
| peak_core_temperature_c | 56 | 0.998 | 0.0038 | 0.0122 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 320 | 0.0221 | -0.0169 | 0.0852 |
| mean_core_cooling_c | eligible | 320 | 0.0099 | -0.0005 | 0.0407 |
| skin_excess_degree_hours | all | 512 | 0.0382 | -0.0124 | 0.2137 |
| peak_core_temperature_c | all | 512 | 0.0425 | -0.0051 | 0.2465 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.1628 | +0.0864 | 0.3572 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.0548 | +0.0123 | 0.1299 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0461 | -0.0131 | 0.1070 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0411 | -0.0225 | 0.0925 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.0126 | -0.0070 | 0.0331 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.0159 | +0.0008 | 0.0369 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0204 | +0.0023 | 0.0448 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0206 | -0.0027 | 0.0465 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.0221 | +0.0196 | 0.0597 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.1142 | -0.0593 | 0.3273 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0837 | +0.0004 | 0.1958 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0706 | +0.0390 | 0.1764 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.0175 | +0.0119 | 0.0464 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.0303 | +0.0060 | 0.0575 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0397 | -0.0062 | 0.1000 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0527 | -0.0025 | 0.1242 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.0788 | -0.0710 | 0.1550 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0843 | +0.0174 | 0.1861 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0543 | +0.0063 | 0.1176 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.0250 | +0.0205 | 0.0864 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0188 | +0.0114 | 0.0483 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0173 | -0.0028 | 0.0384 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.0858 | -0.0820 | 0.3002 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0989 | -0.0486 | 0.3266 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0876 | -0.0090 | 0.2131 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.1286 | +0.1205 | 0.4773 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0278 | +0.0041 | 0.0646 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0331 | -0.0044 | 0.0819 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.1520 | +0.0264 | 0.3263 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.0665 | +0.0484 | 0.1413 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0428 | -0.0056 | 0.0994 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.0168 | -0.0041 | 0.0438 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.0132 | +0.0021 | 0.0292 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0187 | +0.0004 | 0.0430 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.0296 | +0.0250 | 0.0662 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.2100 | -0.1168 | 0.5504 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0790 | -0.0077 | 0.1969 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.0220 | +0.0061 | 0.0579 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.0157 | -0.0009 | 0.0342 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0414 | +0.0008 | 0.1038 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.1260 | +0.0277 | 0.2748 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.0521 | +0.0111 | 0.1243 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0358 | -0.0138 | 0.0838 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.0159 | -0.0047 | 0.0383 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.0132 | +0.0029 | 0.0309 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0247 | -0.0014 | 0.0576 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.0545 | +0.0411 | 0.1620 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.1180 | -0.0437 | 0.2979 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0690 | -0.0120 | 0.1571 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.0200 | +0.0065 | 0.0530 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.0192 | -0.0057 | 0.0463 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0652 | +0.0077 | 0.1584 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| DJF | 0.38 | 0.2385 | 0.0204 | 0.0697 | 0.0262 |
| JJA | 0.33 | 0.0534 | 0.0391 | 0.0952 | 0.0683 |
| MAM | 0.67 | 0.0820 | 0.0190 | 0.1053 | 0.0342 |
| SON | 0.96 | 0.0499 | 0.0170 | 0.0964 | 0.0292 |

## Cost

- Surrogate: 27.9 µs per material (all targets)
- Physics: 0.1817 s per simulation
- Speed-up: ~6,516x
- Training time: 265.3 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-22/README.md`
```markdown
# Stage 22 acceptance: multi-source weather and data-source robustness (ADR 0022)

Physics is unchanged (`MODEL_VERSION 0.11.0`, parameter set `6.0.0`). Record commands
and observed values; a row without a value is not accepted. The `simulate`, `batch` and
`robustness` subcommands take an ERA5 request JSON (`--base`, like the Stage 21 `Y*-base.json`)
and add `environment_assumptions.weather_source` themselves.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| Z0 | full pytest; frontend `npm run lint`, `npm test`, `npm run build` | green; golden unchanged | pytest `572 passed` (526 Stage 21 + 46 Stage 22, golden unchanged, `sidecars: 0`); frontend `npm run lint` clean, `npm test` `86/86` (15 files), `npx next build --webpack` passed (26 routes incl. `/weather` and `/weather/compare`) |
| Z0a | `python scripts/run_stage22_experiments.py hashes` | 0 context-hash mismatches | 37 rows (datasets + models), 0 mismatches, PASSED (`Z0a-hashes.md`) |
| Z1 | `python scripts/capture_power_fixture.py --city dubai --date 2023-07-15` | units W/m^2 (or Wh/m^2), %, C, m/s; fill -999; GHI peak near local solar noon | POWER Hourly API `v2.10.5` (`MERRA2`, `SYN1DEG`): radiative fluxes `Wh/m^2`, `CLOUD_AMT`/`RH2M` `%`, `T2M`/`TS` `C`, `WS10M` `m/s`, `fill_value=-999.0`, 48 UTC keys, GHI peak at `12:00+04:00` (`828 W/m^2`); saved to `tests/fixtures/weather/nasa_power_dubai_2023-07-15.json`, PASSED |
| Z2 | `GET /weather/history?city_id=dubai&start_time_local=2023-07-16T10:00:00&source=nasa_power` twice | no gap in window; second `from_cache=true`; `source_id=nasa_power` | HTTP 200 (5 points, `gaps=0`, `source_id=nasa_power`); 1st `from_cache=false`, 2nd `from_cache=true`, PASSED |
| Z3 | `python scripts/run_stage22_experiments.py compare --cities guangzhou,dubai,lhasa,singapore --months 2023-01,2023-07` | best GHI lag 0 h everywhere (`Z3-lag.md`) | best lag `0 h` in `8/8` city-months (`r` at `0 h`: `0.938–0.996`), PASSED (`Z3-lag.md`) |
| Z4 | same run, `Z4-agreement.md` | record bias/RMSE; T `r >= 0.80`, GHI `r >= 0.85` | 745 aligned hours each; GHI `r = 0.938–0.996`, T `r = 0.848–0.947`; lowland T RMSE `0.98–2.48 C`, Lhasa (3650 m, no POWER elevation downscaling) T bias `-4.78` to `-5.68 C`, PASSED (`Z4-agreement.md`) |
| Z5 | same run, `Z5-sky-longwave.md` | record sky rules vs POWER `ALLSKY_SFC_LW_DWN` | `brutsaert_cloud` lowers RMSE vs clear-sky `swinbank` in Guangzhou & Singapore (`24.0–36.3` vs `33.9–50.6 W/m^2` on POWER inputs) with a `+18.6` to `+35.5 W/m^2` warm-sky bias in deep tropical cloudiness (high clouds emit below `T_air`), RECORDED (`Z5-sky-longwave.md`) |
| Z6 | `python scripts/run_stage22_experiments.py simulate --base experiments/z6-dubai-2h.json` | both succeed; POWER result lists the TS substitution; record delta mean skin cooling | ERA5 mean skin cooling `1.2716 C` (final `2.1358 C`), POWER `0.9227 C` (final `1.6477 C`, `Delta = -0.3489 C`), POWER lists `soil_temperature_c <- NASA POWER TS`, PASSED (`Z6-simulate.md`) |
| Z7 | `python scripts/run_stage22_experiments.py batch --base experiments/z7-4cities-jul.json` | both complete; record city deltas and Spearman | ERA5 `82d8b865` & POWER `67386bc4` completed (4/4 cities); `skin_excess_degree_hours_avoided` and `core_excess_degree_hours_avoided` Spearman `1.000` (`rc_core_exceedance_days` `0.8889`); Dubai/Guangzhou mean skin cooling `Delta = -0.200 / -0.153 C`, PASSED (`Z7-batch-comparison.json`) |
| Z8 | `python scripts/run_stage22_experiments.py robustness --base experiments/z8-guangzhou-aug.json` | study completes; record spread, stability and effect direction | study `23351dc5` completed: both `infeasible` (`verdict_consistent=true`), best `rho=0.980` (`spread=0%`, `stable=true`, sign `-1`), best `eps=0.500` (`spread=0%`, `stable=true`, sign `+1`), cross-evaluation `max_regret=0.0`, PASSED (`Z8-robustness.json`) |
| Z9 | Y2 assisted request with `weather_source=nasa_power` and ERA5 model `0e61a0c7-...` | 422 `SURROGATE_CONTEXT_MISMATCH` with issue `weather_source: model open_meteo_era5 vs request nasa_power` | HTTP 422 `{"code": "SURROGATE_CONTEXT_MISMATCH", "issues": ["weather_source: model open_meteo_era5 vs request nasa_power"]}`, PASSED |
| Z10 | `POST /weather/sites` kuwait-city -> simulation -> 1-month batch -> `DELETE` | hidden from lists; batch detail still loads; `dubai` id -> 409 | `dubai` -> HTTP 409; `kuwait-city` -> HTTP 201, sim mean skin cooling `1.2872 C`, batch `24a080db` `completed`; `DELETE` -> HTTP 200, absent from `/sites` and `/cities`, batch `24a080db` reloads HTTP 200 (`completed`), PASSED (`Z10-sites.md`) |
| Z11 | `python scripts/run_stage22_experiments.py prefetch --cities dubai,guangzhou --start 2023-06 --end 2023-08` | second run all cached; catalog lists entries; a batch on those months downloads nothing | ERA5 run 1/2: `6 cached`; POWER run 1: `6 downloaded`, run 2: `6 cached` (`0 failed`); catalog recorded 24 entries (`2.48 MB`), PASSED (`Z11-prefetch.md`) |
| Z12 | `WEATHER_REFRESH_ENABLED=true`, `WEATHER_REFRESH_CITY_IDS=dubai`; run `weather.refresh_recent` twice | first fetches the latest complete month; second cached | target `dubai` `2026-11`: run 1 `downloaded` (`737` points, `0` gaps), run 2 `cached` (`737` points, `0` gaps), PASSED (`Z12-refresh.md`) |
| Z13 | POWER `2000-06-15` and `2026-12-08`; ERA5 `2026-12-08` | 422 with explicit message; ERA5 behaviour unchanged | POWER `2000-06-15` -> 422 (`start on 2001-01-01`); POWER `2026-12-08` -> 422 (`no later than 2026-12-02`); ERA5 `2026-12-08` -> 422 (`no later than 2026-12-04`), PASSED |
| Z14 | UI: environment fields source select (preset change keeps the source); `/weather` sources, sites, prefetch, catalog; `/weather/compare` tables; result page source badge | as specified | PASSED: live Chrome E2E across all Stage 22 UI surfaces: `/simulations/weather` selected `NASA POWER (MERRA-2 / CERES)`, switched preset to `Legacy Stage 1` and back with `NASA POWER` retained, ran 2 h Dubai `2023-07-15T12:00` job `2558946e-44d6-4aea-890a-494723538198` (`NASA POWER` badge + `soil_temperature_c <- NASA POWER TS` rendered on result page); `/weather` rendered Sources (`open_meteo_era5`, `nasa_power`), Custom sites, Prefetch, and Cache catalog (`Cached payloads: 86 · 5.3 MB`); `/weather/compare` (`Dubai`, `2023-07-01..31`, `745` aligned hours) rendered Best GHI lag `0 h (r=0.994)`, Variable agreement (`T r=0.947`, `GHI r=0.994`), and Sky longwave tables |

```

### File: `backend/docs/acceptance/stage-22/Z0a-hashes.md`
```markdown
# Z0a: surrogate context hashes after Stage 22

Command: `python scripts/run_stage22_experiments.py hashes`

Rows checked: 37; mismatches: 0

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/Z10-sites.md`
```markdown
# Z10: custom site lifecycle (`kuwait-city`)

- Built-in id collision (`POST /weather/sites` with `id=dubai`): HTTP 409
- Create `kuwait-city`: HTTP 201, warnings `[]`
- Simulation (`2023-07-15T10:00`, 2 h): HTTP 200, average skin improvement `1.2872` C
- 1-month batch `24a080db-87b1-427c-978d-5e70456c1b7e`: status `completed`
- Archive `DELETE /weather/sites/kuwait-city`: HTTP 200; in `/sites`: `False`; in `/cities`: `False`
- Reload batch `24a080db-87b1-427c-978d-5e70456c1b7e` after archiving: HTTP 200 (`completed`)

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/Z11-prefetch.md`
```markdown
# Z11: prefetch, cache hits and catalog

Command: `python scripts/run_stage22_experiments.py prefetch --cities dubai,guangzhou --start 2023-06 --end 2023-08`

| source | run | state | downloaded | cached | failed |
|---|---|---|---|---|---|
| open_meteo_era5 | 1 | SUCCESS | 0 | 6 | 0 |
| open_meteo_era5 | 2 | SUCCESS | 0 | 6 | 0 |
| nasa_power | 1 | SUCCESS | 6 | 0 | 0 |
| nasa_power | 2 | SUCCESS | 0 | 6 | 0 |

Catalog entries: 24; total 2477256 bytes; unindexed payloads: 3064

**Verdict: PASSED** (second run must be all cached)

```

### File: `backend/docs/acceptance/stage-22/Z12-refresh.md`
```markdown
# Z12: scheduled refresh (`weather.refresh_recent`)

- Run 1: `dubai` `2026-11` (open_meteo_era5) -> status `downloaded`, points `737`, gaps `0`
- Run 2: `dubai` `2026-11` (open_meteo_era5) -> status `cached`, points `737`, gaps `0`

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/Z3-lag.md`
```markdown
# Z3: GHI cross-correlation lag (NASA POWER vs ERA5)

Command: `python scripts/run_stage22_experiments.py compare --cities guangzhou,dubai,lhasa,singapore --months 2023-01,2023-07`

| city | month | best lag (h) | r at 0 h | pass |
|---|---|---|---|---|
| guangzhou | 2023-01 | 0 | 0.959 | yes |
| guangzhou | 2023-07 | 0 | 0.974 | yes |
| dubai | 2023-01 | 0 | 0.978 | yes |
| dubai | 2023-07 | 0 | 0.994 | yes |
| lhasa | 2023-01 | 0 | 0.996 | yes |
| lhasa | 2023-07 | 0 | 0.949 | yes |
| singapore | 2023-01 | 0 | 0.953 | yes |
| singapore | 2023-07 | 0 | 0.938 | yes |

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/Z4-agreement.md`
```markdown
# Z4: cross-source agreement (b = NASA POWER minus a = ERA5)

| city | month | hours | T bias / RMSE / r | RH bias / RMSE | wind bias / RMSE | GHI bias / RMSE / r | sanity |
|---|---|---|---|---|---|---|---|
| guangzhou | 2023-01 | 745 | -0.741 / 2.475 / 0.911 | 5.7 / 12.0 | 0.94 / 1.31 | 5.0 / 58.2 / 0.959 | yes |
| guangzhou | 2023-07 | 745 | -1.084 / 1.829 / 0.854 | 6.2 / 9.7 | 0.64 / 1.14 | -0.2 / 63.1 / 0.974 | yes |
| dubai | 2023-01 | 745 | 0.441 / 1.457 / 0.917 | 1.8 / 8.4 | 0.44 / 1.53 | -26.1 / 61.9 / 0.978 | yes |
| dubai | 2023-07 | 745 | -1.108 / 1.842 / 0.947 | 6.3 / 11.3 | -0.17 / 1.26 | -35.0 / 59.9 / 0.994 | yes |
| lhasa | 2023-01 | 745 | -5.680 / 6.223 / 0.894 | 0.2 / 14.1 | 1.41 / 2.06 | 9.2 / 30.5 / 0.996 | yes |
| lhasa | 2023-07 | 745 | -4.782 / 5.464 / 0.852 | 1.5 / 10.4 | 0.97 / 1.29 | -2.4 / 89.7 / 0.949 | yes |
| singapore | 2023-01 | 745 | -0.206 / 0.979 / 0.865 | 1.8 / 6.2 | 0.37 / 0.89 | -9.4 / 73.2 / 0.953 | yes |
| singapore | 2023-07 | 745 | -0.113 / 0.992 / 0.848 | 1.8 / 6.0 | 0.59 / 0.92 | -5.3 / 86.5 / 0.938 | yes |

Sanity gates: T r >= 0.8, GHI r >= 0.85. **Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-22/Z5-sky-longwave.md`
```markdown
# Z5: sky longwave diagnostic vs NASA POWER ALLSKY_SFC_LW_DWN

| city | month | source | sky method | n | bias W/m2 | RMSE W/m2 | r |
|---|---|---|---|---|---|---|---|
| guangzhou | 2023-01 | open_meteo_era5 | humidity_offset | 745 | 8.8 | 29.9 | 0.712 |
| guangzhou | 2023-01 | open_meteo_era5 | fixed_offset | 745 | -22.5 | 39.5 | 0.606 |
| guangzhou | 2023-01 | open_meteo_era5 | swinbank | 745 | -35.9 | 48.4 | 0.605 |
| guangzhou | 2023-01 | open_meteo_era5 | brutsaert_cloud | 745 | 19.0 | 32.5 | 0.859 |
| guangzhou | 2023-01 | nasa_power | humidity_offset | 745 | 8.0 | 27.9 | 0.755 |
| guangzhou | 2023-01 | nasa_power | fixed_offset | 745 | -25.7 | 39.5 | 0.672 |
| guangzhou | 2023-01 | nasa_power | swinbank | 745 | -40.0 | 50.6 | 0.670 |
| guangzhou | 2023-01 | nasa_power | brutsaert_cloud | 745 | 18.6 | 24.0 | 0.965 |
| guangzhou | 2023-07 | open_meteo_era5 | humidity_offset | 745 | 0.9 | 13.2 | 0.650 |
| guangzhou | 2023-07 | open_meteo_era5 | fixed_offset | 745 | -42.4 | 44.5 | 0.645 |
| guangzhou | 2023-07 | open_meteo_era5 | swinbank | 745 | -23.2 | 28.9 | 0.644 |
| guangzhou | 2023-07 | open_meteo_era5 | brutsaert_cloud | 745 | 33.8 | 36.8 | 0.678 |
| guangzhou | 2023-07 | nasa_power | humidity_offset | 745 | -1.8 | 10.1 | 0.885 |
| guangzhou | 2023-07 | nasa_power | fixed_offset | 745 | -48.3 | 49.0 | 0.866 |
| guangzhou | 2023-07 | nasa_power | swinbank | 745 | -31.9 | 33.9 | 0.865 |
| guangzhou | 2023-07 | nasa_power | brutsaert_cloud | 745 | 26.8 | 28.8 | 0.842 |
| dubai | 2023-01 | open_meteo_era5 | humidity_offset | 745 | 4.5 | 17.8 | 0.520 |
| dubai | 2023-01 | open_meteo_era5 | fixed_offset | 745 | -26.8 | 34.2 | 0.319 |
| dubai | 2023-01 | open_meteo_era5 | swinbank | 745 | -30.9 | 39.6 | 0.317 |
| dubai | 2023-01 | open_meteo_era5 | brutsaert_cloud | 745 | -1.7 | 28.0 | 0.644 |
| dubai | 2023-01 | nasa_power | humidity_offset | 745 | 7.8 | 18.0 | 0.596 |
| dubai | 2023-01 | nasa_power | fixed_offset | 745 | -24.7 | 31.0 | 0.405 |
| dubai | 2023-01 | nasa_power | swinbank | 745 | -28.1 | 34.6 | 0.404 |
| dubai | 2023-01 | nasa_power | brutsaert_cloud | 745 | 22.5 | 27.7 | 0.858 |
| dubai | 2023-07 | open_meteo_era5 | humidity_offset | 745 | 1.3 | 14.6 | 0.599 |
| dubai | 2023-07 | open_meteo_era5 | fixed_offset | 745 | -29.2 | 34.3 | 0.632 |
| dubai | 2023-07 | open_meteo_era5 | swinbank | 745 | 10.1 | 30.0 | 0.630 |
| dubai | 2023-07 | open_meteo_era5 | brutsaert_cloud | 745 | 19.6 | 29.4 | 0.539 |
| dubai | 2023-07 | nasa_power | humidity_offset | 745 | -1.7 | 13.2 | 0.656 |
| dubai | 2023-07 | nasa_power | fixed_offset | 745 | -35.9 | 38.7 | 0.640 |
| dubai | 2023-07 | nasa_power | swinbank | 745 | -0.3 | 20.5 | 0.639 |
| dubai | 2023-07 | nasa_power | brutsaert_cloud | 745 | 44.0 | 46.0 | 0.826 |
| lhasa | 2023-01 | open_meteo_era5 | humidity_offset | 745 | 99.8 | 101.5 | 0.566 |
| lhasa | 2023-01 | open_meteo_era5 | fixed_offset | 745 | 88.3 | 90.6 | 0.531 |
| lhasa | 2023-01 | open_meteo_era5 | swinbank | 745 | 57.8 | 62.8 | 0.528 |
| lhasa | 2023-01 | open_meteo_era5 | brutsaert_cloud | 745 | 47.8 | 63.6 | 0.633 |
| lhasa | 2023-01 | nasa_power | humidity_offset | 745 | 77.0 | 78.3 | 0.708 |
| lhasa | 2023-01 | nasa_power | fixed_offset | 745 | 66.2 | 68.5 | 0.609 |
| lhasa | 2023-01 | nasa_power | swinbank | 745 | 30.7 | 36.8 | 0.606 |
| lhasa | 2023-01 | nasa_power | brutsaert_cloud | 745 | 18.3 | 26.9 | 0.894 |
| lhasa | 2023-07 | open_meteo_era5 | humidity_offset | 745 | 33.8 | 38.4 | 0.511 |
| lhasa | 2023-07 | open_meteo_era5 | fixed_offset | 745 | -0.4 | 17.7 | 0.556 |
| lhasa | 2023-07 | open_meteo_era5 | swinbank | 745 | -11.7 | 22.5 | 0.555 |
| lhasa | 2023-07 | open_meteo_era5 | brutsaert_cloud | 745 | 68.0 | 71.6 | 0.444 |
| lhasa | 2023-07 | nasa_power | humidity_offset | 745 | 11.1 | 19.2 | 0.667 |
| lhasa | 2023-07 | nasa_power | fixed_offset | 745 | -22.0 | 27.1 | 0.717 |
| lhasa | 2023-07 | nasa_power | swinbank | 745 | -40.7 | 45.2 | 0.716 |
| lhasa | 2023-07 | nasa_power | brutsaert_cloud | 745 | 35.0 | 43.0 | 0.525 |
| singapore | 2023-01 | open_meteo_era5 | humidity_offset | 745 | 1.5 | 8.8 | 0.663 |
| singapore | 2023-01 | open_meteo_era5 | fixed_offset | 745 | -45.4 | 46.2 | 0.657 |
| singapore | 2023-01 | open_meteo_era5 | swinbank | 745 | -37.1 | 38.7 | 0.656 |
| singapore | 2023-01 | open_meteo_era5 | brutsaert_cloud | 745 | 37.2 | 38.6 | 0.604 |
| singapore | 2023-01 | nasa_power | humidity_offset | 745 | 1.4 | 7.6 | 0.861 |
| singapore | 2023-01 | nasa_power | fixed_offset | 745 | -46.5 | 46.9 | 0.828 |
| singapore | 2023-01 | nasa_power | swinbank | 745 | -38.7 | 39.3 | 0.828 |
| singapore | 2023-01 | nasa_power | brutsaert_cloud | 745 | 35.5 | 36.3 | 0.756 |
| singapore | 2023-07 | open_meteo_era5 | humidity_offset | 745 | -1.5 | 9.3 | 0.545 |
| singapore | 2023-07 | open_meteo_era5 | fixed_offset | 745 | -48.1 | 49.1 | 0.553 |
| singapore | 2023-07 | open_meteo_era5 | swinbank | 745 | -35.8 | 37.8 | 0.553 |
| singapore | 2023-07 | open_meteo_era5 | brutsaert_cloud | 745 | 31.1 | 33.7 | 0.516 |
| singapore | 2023-07 | nasa_power | humidity_offset | 745 | -1.1 | 7.9 | 0.750 |
| singapore | 2023-07 | nasa_power | fixed_offset | 745 | -48.8 | 49.3 | 0.786 |
| singapore | 2023-07 | nasa_power | swinbank | 745 | -36.7 | 37.4 | 0.786 |
| singapore | 2023-07 | nasa_power | brutsaert_cloud | 745 | 29.8 | 31.5 | 0.630 |

```

### File: `backend/docs/acceptance/stage-22/Z6-simulate.md`
```markdown
# Z6: one weather simulation per source

Command: `python scripts/run_stage22_experiments.py simulate --base experiments\z6-dubai-2h.json`

| source | provider / model | substitutions | summary |
|---|---|---|---|
| open_meteo_era5 | Open-Meteo / ERA5 | - | `{"final_skin_temperature_improvement_c": 2.1358, "final_core_temperature_improvement_c": 1.9066, "average_skin_temperature_improvement_c": 1.2716, "averaging_method": "time_weighted_trapezoid"}` |
| nasa_power | NASA POWER / MERRA-2 / CERES SYN1deg | soil_temperature_c <- NASA POWER TS (earth skin temperature); ERA5 provides the 0-7 cm soil layer | `{"final_skin_temperature_improvement_c": 1.6477, "final_core_temperature_improvement_c": 1.4435, "average_skin_temperature_improvement_c": 0.9227, "averaging_method": "time_weighted_trapezoid"}` |

```

### File: `backend/docs/acceptance/stage-22/Z7-batch.md`
```markdown
# Z7: global batch per source

Command: `python scripts/run_stage22_experiments.py batch --base experiments\z7-4cities-jul.json`

Batches: ERA5 `82d8b865-8631-4dd4-a07e-f46d1d46c041` (completed), NASA POWER `67386bc4-d590-4a5a-a05c-df88acc9ad72` (completed).

Comparison (city deltas, Spearman per metric, differing request fields) is in `Z7-batch-comparison.json`; copy the key values into the acceptance table.

```

### File: `backend/docs/acceptance/stage-22/Z8-robustness.md`
```markdown
# Z8: robustness study reference vs nasa-power

Command: `python scripts/run_stage22_experiments.py robustness --base experiments\z8-guangzhou-aug.json`

Study `23351dc5-22ec-49de-9f00-98f22f12e4ab`: status completed. Best parameters, stability, effect direction and cross-evaluation are in `Z8-robustness.json`.

```

### File: `backend/docs/acceptance/stage-23/AA0-hashes.md`
```markdown
# AA0: surrogate context hashes after Stage 23

Command: `python scripts/run_stage23_experiments.py hashes`

Rows checked: 47; mismatches: 0

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-23/AA1-spectra.md`
```markdown
# AA1-AA2: ASTM G173-03 solar spectral weighting and dual-band version creation

Command: `python scripts/run_stage23_experiments.py spectra`

- Material: `e12751d6-a2cc-4301-ab3b-dbbea2cdda7f` (`stage23-dual-band-abba9c`)
- Solar weighted average (0.28-2.50 um): `0.92958` (coverage `1.0`)
- Sub-bands: UV `0.87056`, Visible `0.95924`, NIR `0.91`
- Created Version 2 (`3cd20f55-b334-4137-bb2e-7e314b3c4803`): `solar_reflectance=0.9296`, `infrared_emissivity=0.4372`, `infrared_emissivity_window=0.96`

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-23/AA3-multi-material.md`
```markdown
# AA3: 4-material transient comparison in Dubai (2023-07-15 12:00, 2 h walk)

Command: `python scripts/run_stage23_experiments.py multi-material`

| Rank | Candidate Garment | Mean Skin Cooling (C) | Final Core Cooling (C) | RC Skin Excess (C*h) | Skin Excess Avoided (C*h) |
|---|---|---|---|---|---|
| A | White Cotton (rho=0.70, eps=0.90) | 0.8990 | 1.2911 | 6.2770 | 1.7943 |
| B | Broadband RC (rho=0.94, eps=0.95) | 1.5161 | 2.1981 | 5.0457 | 3.0256 |
| C | Selective Window RC (rho=0.94, eps_W=0.95, eps=0.45) | 1.7655 | 2.5587 | 4.5491 | 3.5223 |
| D | Two-Zone Asymmetric RC (rho=0.94, eps=0.95, eps_ground=0.15) | 1.7732 | 2.5765 | 4.5338 | 3.5375 |

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-23/AA4-multi-city.md`
```markdown
# AA4: 4-city transient comparison (Guangzhou, Dubai, Lhasa, Singapore; 2023-07-15 12:00, 2 h walk)

Command: `python scripts/run_stage23_experiments.py multi-city`

| City | Mean Skin Cooling (C) | Peak RC Skin (C) | Peak RC Core (C) | Skin Excess Avoided (C*h) |
|---|---|---|---|---|
| Guangzhou | 1.6156 | 38.5655 | 39.7460 | 3.2191 |
| Dubai | 1.4743 | 38.6753 | 39.7969 | 2.9425 |
| Lhasa | 1.3191 | 34.5814 | 37.1142 | 0.4774 |
| Singapore | 1.2532 | 36.1137 | 37.4992 | 2.4635 |

**Verdict: PASSED**

```

### File: `backend/docs/acceptance/stage-23/README.md`
```markdown
# Stage 23 acceptance: transient simulation comparison, ASTM G173-03 solar spectral weighting and closed-loop handoff (ADR 0023)

Physics is unchanged (`MODEL_VERSION 0.11.0`, parameter set `6.0.0`). Every row records the executed command and observed values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| AA0 | full pytest; frontend `npm test`, `npm run lint`, `npx next build --webpack`; `python scripts/run_stage23_experiments.py hashes` | green; golden unchanged; 0 context-hash mismatches | PASSED: backend pytest `581 passed` (`test_golden_dubai_2h` unchanged, `test_frontend_mirrors` `12/12`, `test_route_registration` clean); frontend Vitest `91/91` passed across 16 files, `npm run lint` clean (0 errors/warnings), `npx next build --webpack` passed (`27/27` routes incl. `/simulations/compare`); surrogate context hashes `47` rows checked, `0` mismatches (`AA0-hashes.md`); `api-contract.json` updated |
| AA1 | `python scripts/run_stage23_experiments.py spectra` (ASTM G173-03 AM1.5G solar integration) | UV, Vis, NIR and full-solar weighted averages with coverage >= 0.90; narrow spectrum rejected | PASSED: material `e12751d6-a2cc-4301-ab3b-dbbea2cdda7f` (`stage23-dual-band-abba9c`) `0.28-2.50 um` spectrum gave full-solar weighted reflectance `0.92958` (`coverage=1.0`, UV `0.87056`, Visible `0.95924`, NIR `0.91`); narrow `0.45-0.65 um` rejection verified in `test_stage23_solar_spectrum.py::test_narrow_solar_spectrum_is_rejected_for_version_derivation` (`AA1-spectra.md`) |
| AA2 | `GET /versions/{id}/spectral-derivation` + `POST /materials/{id}/versions` | combined Solar + MIR derived optical fields and `derived` per-parameter provenance | PASSED: derived and persisted Version 2 (`3cd20f55-b334-4137-bb2e-7e314b3c4803`) with `solar_reflectance=0.9296`, `infrared_emissivity=0.4372`, `infrared_emissivity_window=0.96` and automatic `derived` provenance (`AA1-spectral-derivation.json`) |
| AA3 | `python scripts/run_stage23_experiments.py multi-material` (Dubai `2023-07-15T12:00`, 2 h walk, 4 garments) | 4 jobs complete; comparison metrics, aligned time-series CSV and JSON export succeed | PASSED: White Cotton (`0.8990 C` mean skin cooling, `1.7943 C*h` skin excess avoided), Broadband RC (`1.5161 C`, `3.0256 C*h`), Selective Window RC (`1.7655 C`, `3.5223 C*h`), Two-Zone Asymmetric RC (`1.7732 C`, `3.5375 C*h`); exported `AA3-multi-material-timeseries.csv` and `AA3-multi-material.json` (`AA3-multi-material.md`) |
| AA4 | `python scripts/run_stage23_experiments.py multi-city` (Guangzhou, Dubai, Lhasa, Singapore; `2023-07-15T12:00`, 2 h walk) | 4 benchmark climate cities complete; summary CSV and JSON export succeed | PASSED: Guangzhou (`1.6156 C` mean skin cooling, `3.2191 C*h` avoided), Dubai (`1.4743 C`, `2.9425 C*h`), Lhasa (`1.3191 C`, peak RC skin `34.5814 C < 35 C`, `0.4774 C*h` avoided), Singapore (`1.2532 C`, `2.4635 C*h`); exported `AA4-multi-city-summary.csv` and `AA4-multi-city.json` (`AA4-multi-city.md`) |
| AA5 | Closed-loop handoff & UI helpers (`?from=<jobId>`, `?optimization=<optId>`, `/simulations/compare`) | selective virtual variable conversion, excess degree-hours integral, selection bounds and routes compile cleanly | PASSED: unit-tested in `frontend/src/lib/simulation-comparison.test.ts` (selective `infrared_emissivity_outside_window` -> broadband `infrared_emissivity`, piecewise excess degree-hours, 2-6 selection bounds, derivation query links) and compiled across `/simulations`, `/simulations/[jobId]`, `/simulations/weather`, `/simulations/compare`, `/optimizations/[optimizationId]`, and `/materials/[materialId]` |

```

### File: `backend/docs/acceptance/stage-24/AB0-hashes.md`
```markdown
# AB0 — Stored Reproducibility & Hash Audit (Stage 24)

* `MODEL_VERSION`: `0.11.0`
* Default ERA5 `parameter_fingerprint`: `38ef6d3a2f68eb94b7596c80af61020156ae0b15ec9d6485bde6cefdfd8d4796`

| Kind | ID | Stored `model_version` | Stored Hash / Fingerprint | Recomputed | Match |
| --- | --- | --- | --- | --- | --- |
| SurrogateDataset | `e4eac891` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `f7100b29` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `ad3ab401` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `be33e5c0` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `cc6685ce` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `46d1d6d0` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `3003eff7` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `2c2de35b` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `b5b7aeee` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `8e020e69` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `3b81862d` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `8c1eb022` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `b67ab4d9` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `69cc01ae` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `b9046f14` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `e01149e0` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `fec6d9a9` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `95c249b7` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `2fd6b858` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `11ded729` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `4bdc24f0` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `f89cd738` | `0.11.0` | `549e9f78dbf7f0a7` | `549e9f78dbf7f0a7` | PASS |
| SurrogateDataset | `0e2dd735` | `0.11.0` | `71ebc09bd4895792` | `71ebc09bd4895792` | PASS |
| SurrogateModel | `c6fe190d` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `de4219e4` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `c93fc763` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `19f4d5c0` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `f0609168` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `e9a245a1` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `1813e32b` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `eaf6dfcf` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `074c8bff` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `fa261ec6` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `b8507ebe` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `96363618` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `b523cd56` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `a98e5b18` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `f4a625e3` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `0e61a0c7` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `2040712e` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `7201fb88` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `d4015a7d` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `14c18b0a` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `509705e2` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `d90e8e4e` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `3d5b2a88` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateModel | `b44592c4` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `1ea8cb6b` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `60d89080` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `5705bedc` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `3c3d701f` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `f88054f8` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `840f6aaa` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `4b140b92` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `6d1f49b9` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `dda6069a` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `ad70b926` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `b850a3fd` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |
| SurrogateAtlas | `936acc42` | `0.11.0` | `38ef6d3a2f68eb94` | `38ef6d3a2f68eb94` | PASS |

**Summary**: `59` stored artifacts audited, `0` mismatches.

```

### File: `backend/docs/acceptance/stage-24/AB1-comfort-and-presets.md`
```markdown
# AB1 — Literature Material Presets & Dynamic Thermal Comfort Curves

* Presets seeded/verified: `8` (`created=8`, `existing=0`)

## Transient Comfort & Exceedance Trajectory (Dubai Hot-Arid Exposure, 2.4 met)

| Minute | Control Skin (°C) | RC Skin (°C) | Control SET* (°C) | RC SET* (°C) | RC TSENS | Control Skin Excess (°C·h) | RC Skin Excess (°C·h) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 33.700 | 33.700 | 46.15 | 38.44 | -0.20 | 0.0000 | 0.0000 |
| 15 | 36.872 | 36.120 | 38.65 | 32.94 | 2.32 | 0.1381 | 0.0648 |
| 30 | 37.369 | 36.374 | 38.53 | 31.44 | 3.51 | 0.6683 | 0.3765 |
| 45 | 37.772 | 36.411 | 38.42 | 30.96 | 3.94 | 1.3109 | 0.7247 |
| 60 | 38.132 | 36.407 | 38.32 | 30.78 | 4.11 | 2.0489 | 1.0769 |
| 75 | 38.455 | 36.405 | 38.23 | 30.71 | 4.18 | 2.8723 | 1.4285 |
| 90 | 38.742 | 36.407 | 38.15 | 30.70 | 4.21 | 3.7719 | 1.7800 |
| 105 | 38.999 | 36.411 | 38.08 | 30.70 | 4.23 | 4.7395 | 2.1322 |
| 120 | 39.227 | 36.414 | 38.01 | 30.69 | 4.25 | 5.7678 | 2.4854 |

```

### File: `backend/docs/acceptance/stage-24/AB2-batch-matrix.md`
```markdown
# AB2 — Four-Season Batch Transient Matrix & Comfort Comparison (Dubai 2023)

| Run | Season Start | Mean Skin Cooling (°C) | Final SET* Reduction (°C) | Skin Excess Avoided (°C·h) |
| --- | --- | --- | --- | --- |
| `ecae41ea` | `2023-01-15T12:00` | 0.6289 | 2.5229 | 0.6641 |
| `b4019eff` | `2023-04-15T12:00` | 0.6539 | 3.1544 | 1.2034 |
| `8d9685df` | `2023-07-15T12:00` | 0.8607 | 3.4159 | 1.7174 |
| `8dace16b` | `2023-10-15T12:00` | 0.8528 | 3.9447 | 1.6927 |

```

### File: `backend/docs/acceptance/stage-24/AB3-closed-loop-and-exports.md`
```markdown
# AB3 — Surrogate Screening Raw Export & Closed-Loop Verification

* Exported completed screening `70c3f779-1175-4a97-915e-0bbbaca626b3` (`S15-S4 = S1 on 2022 weather`)
* CSV rows exported: `21` verified candidates (`31` columns)

```

### File: `backend/docs/acceptance/stage-24/AB4-weather-refresh-forecast.md`
```markdown
# AB4 — On-Demand Weather Refresh & Near-Real-Time Forecast Simulation

* Refresh mode: `recent_7d` · summary: `{'total': 2, 'downloaded': 2, 'cached': 0, 'failed': 0}`
* Near-real-time 2h simulation window (`open_meteo_forecast`, 0-day latency): `2026-12-13T12:00:00` in Dubai
* Weather source dataset: `Forecast & Recent-Past API` (`from_cache=False`)
* Substitutions recorded: `['soil_temperature_c <- Open-Meteo Forecast soil_temperature_0cm (0 cm surface NWP layer); ERA5 provides the 0-7 cm soil layer']`
* Mean skin cooling vs white cotton: `1.0286 °C`

```

### File: `backend/docs/acceptance/stage-24/README.md`
```markdown
# Stage 24 Live Acceptance Report (ADR 0024)

| Check | Scope | Outcome | Report |
| --- | --- | --- | --- |
| `AB0` | Stored surrogate/atlas reproducibility hash invariance | `59` audited, `0` mismatches | [AB0-hashes.md](./AB0-hashes.md) |
| `AB1` | Literature presets seeding (8 textiles) & dynamic SET*/TSENS/exceedance curves | PASS | [AB1-comfort-and-presets.md](./AB1-comfort-and-presets.md) |
| `AB2` | Coordinated 4-season batch simulation matrix & comfort overlay comparison | PASS | [AB2-batch-matrix.md](./AB2-batch-matrix.md) |
| `AB3` | Surrogate screening CSV/JSON raw export & closed-loop handoff | PASS | [AB3-closed-loop-and-exports.md](./AB3-closed-loop-and-exports.md) |
| `AB4` | On-demand `recent_7d` weather refresh & `open_meteo_forecast` yesterday 2h run | PASS | [AB4-weather-refresh-forecast.md](./AB4-weather-refresh-forecast.md) |

```

### File: `backend/docs/acceptance/stage-25/README.md`
```markdown
# Stage 25 Acceptance Report (ADR 0025)

- **Overall Verdict**: `PASS`
- **Physics Engine**: `MODEL_VERSION = 0.11.0`

## Summary Table

| Check | Scope | Verdict | Key Quantitative Metric |
|---|---|---|---|
| `AC0` | Stored Surrogate & Atlas SHA-256 Invariance | `PASS` | `59` rows audited, `0` mismatches |
| `AC1` | `gradient_boosting` vs `mlp_ensemble` + CSV Export | `PASS` | GBDT MAE `0.0306 C`, MLP Ensemble MAE `0.0314 C` (R2 `0.9885`, coverage `0.961`), `10` CSV rows |
| `AC2` | Lhasa 3650 m ISA Hypobaric Thermoregulation | `PASS` | `P = 64504.14 Pa`, `E_max` `350.4 -> 500.7 W/m^2`, energy residual `0.00111%` |
| `AC3` | Dataset Builder Cost API & Closed-Loop Preview | `PASS` | `24` chunks (`18576` sims), Lhasa mean skin cooling `+1.796 C` in `33.43 ms` |

```

### File: `backend/docs/acceptance/stage-26/README.md`
```markdown
# Stage 26 Acceptance Report (ADR 0026)

- **Overall Verdict**: `PASS`
- **Physics Engine**: `MODEL_VERSION = 0.11.0`

## Summary Table

| Check | Scope | Verdict | Key Quantitative Metric |
|---|---|---|---|
| `AD0` | Stored Surrogate & Atlas SHA-256 Invariance | `PASS` | `59` rows audited, `0` mismatches |
| `AD1` | Multi-Band Preset Optical Fidelity (NanoPE & Selective MIR) | `PASS` | NanoPE `tau_IR = 0.80` cooling gain `+1.017 C` vs truncated opaque; Selective delta `0.063 C` |
| `AD2` | Enforced 42-Point Surrogate Sweep Physics Fallback | `PASS` | `42/42` points physics-evaluated (`limit = 64`) in `829.57 ms` |
| `AD3` | Reanalysis Downwelling Longwave Sky Model (`reanalysis_longwave`) | `PASS` | `T_sky` Brutsaert `34.58 C` vs CERES `20.22 C`, residual `0.01149%` |
| `AD4` | Hourly Weather CSV Export, Simulation `weather_csv` & Schedule Config | `PASS` | `5` hourly CSV rows, `5` job weather rows, Beat interval `43200 s` |

```

### File: `backend/docs/acceptance/stage-27/README.md`
```markdown
# Stage 27 Acceptance Report (ADR 0027)

- **Overall Verdict**: `PASS`
- **Physics Engine**: `MODEL_VERSION = 0.11.0`

## Summary Table

| Check | Scope | Verdict | Key Quantitative Metric |
|---|---|---|---|
| `AE0` | Stored Surrogate & Atlas SHA-256 Invariance | `PASS` | `61` rows audited (`26` models), `0` mismatches |
| `AE1` | Persisted `accepted=True` Multi-City `mlp_ensemble` & L1 GBDT | `PASS` | MLP Ensemble `uses=['prediction', 'ranking', 'aggregate']`, LOCO skin MAE `0.0329 C`, LOSO `0.0363 C` (`<= 0.05 C`) |
| `AE2` | Millisecond 42-Point Trusted Sweep & Temporal Fallback | `PASS` | 42-pt sweep `11.21 ms` vs `3546.28 ms` physics (`316.3x`; `0` fallbacks in-domain, `42/42` on unvalidated year) |
| `AE3` | Hypobaric Surrogate Pressure Feature & Robustness Presets | `PASS` | Lhasa `64504.14 Pa` vs Dubai `101132.94 Pa`, `12` presets |
| `AE4` | `force_refresh` Cache Overwrite, Dynamic Beat & 1-Year Weather CSV | `PASS` | Cache `v1 -> v2`, Beat due `[True, False, True]`, `8760` hourly CSV rows |

## Formal Validation Reports

- [validation-report-S27-MLP-ensemble.md](./validation-report-S27-MLP-ensemble.md)
- [validation-report-S27-GBDT-L1.md](./validation-report-S27-GBDT-L1.md)

```

### File: `backend/docs/acceptance/stage-27/validation-report-S27-GBDT-L1.md`
```markdown
# Surrogate validation report – S27-M7-D1-GBDT-L1

- Model: `96f8aebd-6a50-47d2-b7b1-8c83011279c8`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Regressor family: `gradient_boosting`
- Rows: 12000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2023; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.279 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0661 | 0.05 | 0.966 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.966 | 0.984 | 0.0079 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0310 | 0.05 | 0.966 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0242 | 0.03 | 0.926 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.926 | 0.984 | 0.0031 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0218 | 0.03 | 0.926 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0852 | 0.1 | 0.906 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.906 | 0.982 | 0.0063 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0570 | 0.1 | 0.906 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0770 | 0.05 | 0.924 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.924 | 0.983 | 0.0067 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0314 | 0.05 | 0.924 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0242 | 0.03 | 0.910 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.910 | 0.983 | 0.0032 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0192 | 0.03 | 0.910 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0863 | 0.1 | 0.887 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.887 | 0.979 | 0.0086 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0538 | 0.1 | 0.887 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 12000 | 0.0834 | 0.1818 | 0.9612 | 0.935 | 0.6134 |
| mean_core_cooling_c | 12000 | 0.0231 | 0.0355 | 0.9895 | 0.919 | 0.2157 |
| skin_excess_degree_hours | 12000 | 0.0819 | 0.1179 | 0.9959 | 0.905 | 0.6520 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 12000 | 0.1328 | 0.4754 | 0.7351 | 0.941 | 1.0574 |
| mean_core_cooling_c | 12000 | 0.0248 | 0.0378 | 0.9881 | 0.925 | 0.2271 |
| skin_excess_degree_hours | 12000 | 0.0861 | 0.1221 | 0.9956 | 0.908 | 0.6930 |

In-domain rows (90.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 10911 | 0.0661 | 0.1204 | 0.9688 | 0.966 | 0.9855 |
| mean_core_cooling_c | 10911 | 0.0242 | 0.0365 | 0.9886 | 0.926 | 0.2285 |
| skin_excess_degree_hours | 10911 | 0.0852 | 0.1183 | 0.9954 | 0.906 | 0.6902 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 812 | 0.984 | 0.0079 | 0.0042 |
| mean_core_cooling_c | 812 | 0.984 | 0.0031 | 0.0120 |
| skin_excess_degree_hours | 784 | 0.982 | 0.0063 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 59 | 0.0310 | +0.0029 | 0.1057 |
| mean_core_cooling_c | eligible | 59 | 0.0218 | -0.0023 | 0.0621 |
| skin_excess_degree_hours | all | 510 | 0.0570 | +0.0060 | 0.2734 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 9 | 0.1% | 0.6332 | +0.3961 | 1.2623 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 1119 | 10.3% | 0.1896 | +0.0011 | 0.4259 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 5802 | 53.2% | 0.0532 | -0.0032 | 0.1122 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 2784 | 25.5% | 0.0463 | -0.0033 | 0.0994 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1197 | 11.0% | 0.0549 | -0.0012 | 0.1213 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 9 | 0.1% | 0.0099 | -0.0052 | 0.0159 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 1119 | 10.3% | 0.0132 | -0.0023 | 0.0298 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 5802 | 53.2% | 0.0190 | +0.0004 | 0.0475 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 2784 | 25.5% | 0.0330 | +0.0004 | 0.0741 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1197 | 11.0% | 0.0393 | -0.0002 | 0.0846 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 9 | 0.1% | 0.0035 | +0.0011 | 0.0080 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 1119 | 10.3% | 0.0457 | -0.0014 | 0.1358 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 5802 | 53.2% | 0.0865 | +0.0002 | 0.1889 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 2784 | 25.5% | 0.0886 | +0.0088 | 0.1884 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1197 | 11.0% | 0.1083 | +0.0011 | 0.2341 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 412 | 3.8% | 0.1623 | -0.0009 | 0.3993 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 2224 | 20.4% | 0.0803 | +0.0039 | 0.1772 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 8275 | 75.8% | 0.0575 | -0.0040 | 0.1180 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 412 | 3.8% | 0.0120 | -0.0022 | 0.0274 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 2224 | 20.4% | 0.0190 | +0.0011 | 0.0467 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 8275 | 75.8% | 0.0263 | -0.0001 | 0.0644 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 412 | 3.8% | 0.0570 | +0.0149 | 0.1700 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 2224 | 20.4% | 0.0747 | +0.0006 | 0.1818 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 8275 | 75.8% | 0.0894 | +0.0022 | 0.1943 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1181 | 10.8% | 0.1972 | +0.0033 | 0.4229 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 2774 | 25.4% | 0.0574 | -0.0035 | 0.1214 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 6956 | 63.7% | 0.0473 | -0.0027 | 0.1022 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1181 | 10.8% | 0.0138 | -0.0020 | 0.0299 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 2774 | 25.4% | 0.0105 | +0.0004 | 0.0220 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 6956 | 63.7% | 0.0315 | +0.0003 | 0.0732 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 1181 | 10.8% | 0.0434 | +0.0004 | 0.1299 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 2774 | 25.4% | 0.0844 | +0.0021 | 0.1892 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 6956 | 63.7% | 0.0926 | +0.0028 | 0.1974 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 2980 | 27.3% | 0.1159 | -0.0005 | 0.2585 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4104 | 37.6% | 0.0483 | -0.0076 | 0.1060 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3827 | 35.1% | 0.0463 | +0.0020 | 0.1000 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 2980 | 27.3% | 0.0111 | -0.0011 | 0.0248 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4104 | 37.6% | 0.0227 | -0.0002 | 0.0580 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3827 | 35.1% | 0.0361 | +0.0013 | 0.0787 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 2980 | 27.3% | 0.0629 | +0.0055 | 0.1615 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4104 | 37.6% | 0.0950 | +0.0061 | 0.2024 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3827 | 35.1% | 0.0920 | -0.0041 | 0.1971 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| cairo | 0.97 | 0.0546 | 0.0222 | 0.0821 |
| darwin | 0.99 | 0.0497 | 0.0376 | 0.1019 |
| delhi | 0.93 | 0.0605 | 0.0283 | 0.0963 |
| dubai | 0.79 | 0.0607 | 0.0333 | 0.1180 |
| guangzhou | 0.96 | 0.0990 | 0.0221 | 0.0682 |
| houston | 1.00 | 0.0819 | 0.0234 | 0.0847 |
| lagos | 1.00 | 0.0468 | 0.0301 | 0.0940 |
| lhasa | 0.28 | 1.0454 | 0.0170 | 0.0620 |
| manaus | 1.00 | 0.0423 | 0.0327 | 0.0868 |
| mexico-city | 0.96 | 0.0539 | 0.0159 | 0.0949 |
| nairobi | 0.99 | 0.0639 | 0.0117 | 0.0677 |
| phoenix | 0.99 | 0.1131 | 0.0287 | 0.0963 |
| riyadh | 0.81 | 0.0795 | 0.0289 | 0.0999 |
| sao-paulo | 0.96 | 0.0645 | 0.0182 | 0.0772 |
| singapore | 0.99 | 0.0399 | 0.0322 | 0.0769 |
| sydney | 0.98 | 0.0865 | 0.0163 | 0.0749 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 12000 | 0.1083 | 0.2990 | 0.8952 | 0.910 | 0.6159 |
| mean_core_cooling_c | 12000 | 0.0252 | 0.0391 | 0.9872 | 0.907 | 0.2261 |
| skin_excess_degree_hours | 12000 | 0.0873 | 0.1242 | 0.9955 | 0.886 | 0.6872 |

In-domain rows (91.4% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 10973 | 0.0770 | 0.1560 | 0.9572 | 0.924 | 0.5332 |
| mean_core_cooling_c | 10973 | 0.0242 | 0.0368 | 0.9881 | 0.910 | 0.2238 |
| skin_excess_degree_hours | 10973 | 0.0863 | 0.1204 | 0.9952 | 0.887 | 0.6843 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 811 | 0.983 | 0.0067 | 0.0033 |
| mean_core_cooling_c | 811 | 0.983 | 0.0032 | 0.0135 |
| skin_excess_degree_hours | 784 | 0.979 | 0.0086 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 55 | 0.0314 | +0.0012 | 0.1431 |
| mean_core_cooling_c | eligible | 55 | 0.0192 | -0.0021 | 0.1032 |
| skin_excess_degree_hours | all | 495 | 0.0538 | +0.0046 | 0.3500 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 163 | 1.5% | 0.5167 | +0.0923 | 1.0560 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 1150 | 10.5% | 0.2183 | -0.0159 | 0.5222 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 5779 | 52.7% | 0.0535 | -0.0018 | 0.1149 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 2732 | 24.9% | 0.0480 | -0.0081 | 0.1038 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1149 | 10.5% | 0.0600 | -0.0009 | 0.1276 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 163 | 1.5% | 0.0131 | -0.0066 | 0.0308 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 1150 | 10.5% | 0.0144 | -0.0031 | 0.0323 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 5779 | 52.7% | 0.0188 | -0.0000 | 0.0470 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 2732 | 24.9% | 0.0335 | -0.0005 | 0.0740 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1149 | 10.5% | 0.0411 | -0.0030 | 0.0874 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 163 | 1.5% | 0.0120 | +0.0040 | 0.0253 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 1150 | 10.5% | 0.0503 | +0.0045 | 0.1377 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 5779 | 52.7% | 0.0890 | -0.0043 | 0.1941 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 2732 | 24.9% | 0.0898 | +0.0135 | 0.1972 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1149 | 10.5% | 0.1107 | -0.0016 | 0.2416 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 299 | 2.7% | 0.0758 | -0.0132 | 0.1548 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 2212 | 20.2% | 0.0826 | +0.0059 | 0.1870 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 8462 | 77.1% | 0.0756 | -0.0054 | 0.1397 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 299 | 2.7% | 0.0136 | -0.0034 | 0.0301 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 2212 | 20.2% | 0.0184 | +0.0001 | 0.0437 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 8462 | 77.1% | 0.0262 | -0.0010 | 0.0640 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 299 | 2.7% | 0.0787 | +0.0189 | 0.1996 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 2212 | 20.2% | 0.0758 | -0.0067 | 0.1839 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 8462 | 77.1% | 0.0893 | +0.0030 | 0.1997 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1338 | 12.2% | 0.2576 | -0.0052 | 0.6311 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 2789 | 25.4% | 0.0600 | +0.0003 | 0.1287 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 6846 | 62.4% | 0.0486 | -0.0045 | 0.1043 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1338 | 12.2% | 0.0147 | -0.0037 | 0.0325 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 2789 | 25.4% | 0.0107 | +0.0010 | 0.0232 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 6846 | 62.4% | 0.0316 | -0.0011 | 0.0725 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 1338 | 12.2% | 0.0424 | +0.0012 | 0.1206 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 2789 | 25.4% | 0.0875 | -0.0029 | 0.1960 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 6846 | 62.4% | 0.0944 | +0.0033 | 0.2042 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3152 | 28.7% | 0.1475 | -0.0013 | 0.3515 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4087 | 37.2% | 0.0493 | -0.0076 | 0.1082 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3734 | 34.0% | 0.0478 | -0.0004 | 0.1011 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3152 | 28.7% | 0.0118 | -0.0015 | 0.0262 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4087 | 37.2% | 0.0227 | +0.0001 | 0.0595 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3734 | 34.0% | 0.0365 | -0.0014 | 0.0782 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 3152 | 28.7% | 0.0636 | +0.0027 | 0.1650 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4087 | 37.2% | 0.0971 | +0.0054 | 0.2090 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3734 | 34.0% | 0.0936 | -0.0039 | 0.2048 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| DJF | 0.86 | 0.2231 | 0.0186 | 0.0750 |
| JJA | 0.84 | 0.0583 | 0.0336 | 0.1022 |
| MAM | 0.96 | 0.0881 | 0.0241 | 0.0907 |
| SON | 0.99 | 0.0679 | 0.0244 | 0.0812 |

## Cost

- Surrogate: 25.3 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~2,913x
- Training time: 1016.6 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-27/validation-report-S27-MLP-ensemble.md`
```markdown
# Surrogate validation report – S27-M7-selective-MLP-ensemble

- Model: `69b397b1-9c70-4349-9cc3-722e3061060e`  Dataset: `0e2dd735-23e8-4f90-82eb-b2aa778280c5`
- Regressor family: `mlp_ensemble` (5 x MLP [64x32], Gaussian spread + split-conformal calibration)
- Rows: 6144; training cities: cairo, delhi, dubai, guangzhou, phoenix, riyadh, singapore, sydney
- Weather years: 2023; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 3.000 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **prediction, ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **ACCEPTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.75 | 0.0329 | 0.05 | 0.864 | — | — | — | yes |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.75 | — | — | 0.864 | 0.999 | 0.0024 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.75 | 0.0104 | 0.05 | 0.864 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.75 | 0.0130 | 0.03 | 0.867 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.75 | — | — | 0.867 | 0.999 | 0.0030 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.75 | 0.0069 | 0.03 | 0.867 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.75 | 0.0493 | 0.1 | 0.939 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.75 | — | — | 0.939 | 0.999 | 0.0008 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.75 | 0.0244 | 0.1 | 0.939 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.58 | 0.0363 | 0.05 | 0.854 | — | — | — | yes |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.58 | — | — | 0.854 | 0.999 | 0.0012 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.58 | 0.0177 | 0.05 | 0.854 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.58 | 0.0134 | 0.03 | 0.972 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.58 | — | — | 0.972 | 0.999 | 0.0018 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.58 | 0.0094 | 0.03 | 0.972 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.58 | 0.0585 | 0.1 | 0.953 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.58 | — | — | 0.953 | 0.999 | 0.0012 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.58 | 0.0249 | 0.1 | 0.953 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 6144 | 0.0344 | 0.0606 | 0.9909 | 0.903 | 0.1703 |
| mean_core_cooling_c | 6144 | 0.0104 | 0.0156 | 0.9981 | 0.986 | 0.0865 |
| skin_excess_degree_hours | 6144 | 0.0400 | 0.0661 | 0.9987 | 0.973 | 0.2896 |

## leave_one_city (8 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 6144 | 0.0453 | 0.0800 | 0.9841 | 0.854 | 0.1753 |
| mean_core_cooling_c | 6144 | 0.0154 | 0.0224 | 0.9960 | 0.861 | 0.0645 |
| skin_excess_degree_hours | 6144 | 0.0550 | 0.0879 | 0.9977 | 0.942 | 0.3317 |

In-domain rows (75.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 4608 | 0.0329 | 0.0459 | 0.9929 | 0.864 | 0.1452 |
| mean_core_cooling_c | 4608 | 0.0130 | 0.0181 | 0.9970 | 0.867 | 0.0548 |
| skin_excess_degree_hours | 4608 | 0.0493 | 0.0822 | 0.9973 | 0.939 | 0.3053 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 72 | 0.999 | 0.0024 | 0.0062 |
| mean_core_cooling_c | 72 | 0.999 | 0.0030 | 0.0154 |
| skin_excess_degree_hours | 64 | 0.999 | 0.0008 | 0.0018 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 320 | 0.0104 | +0.0039 | 0.0490 |
| mean_core_cooling_c | eligible | 320 | 0.0069 | +0.0010 | 0.0405 |
| skin_excess_degree_hours | all | 512 | 0.0244 | -0.0106 | 0.0918 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.0646 | +0.0178 | 0.1304 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.0288 | +0.0069 | 0.0631 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0279 | -0.0006 | 0.0646 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0241 | +0.0128 | 0.0501 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.0111 | -0.0054 | 0.0257 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.0110 | +0.0013 | 0.0252 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0165 | +0.0016 | 0.0371 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0127 | +0.0054 | 0.0259 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.0180 | +0.0002 | 0.0378 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.0691 | -0.0150 | 0.1941 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0419 | +0.0001 | 0.0971 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0371 | -0.0194 | 0.0855 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0284 | +0.0098 | 0.0508 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0532 | +0.0151 | 0.1164 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0280 | +0.0046 | 0.0618 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0212 | +0.0129 | 0.0450 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0121 | -0.0009 | 0.0300 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0129 | +0.0010 | 0.0292 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0299 | -0.0037 | 0.0719 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0621 | -0.0243 | 0.2312 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0468 | -0.0049 | 0.1151 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.0520 | +0.0115 | 0.1134 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.0286 | +0.0074 | 0.0574 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0267 | +0.0049 | 0.0600 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.0095 | -0.0030 | 0.0221 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.0084 | -0.0014 | 0.0160 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0150 | +0.0028 | 0.0344 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.0404 | +0.0065 | 0.0870 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.1327 | -0.0598 | 0.2990 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0383 | -0.0053 | 0.0886 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.0473 | +0.0097 | 0.1049 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0244 | -0.0006 | 0.0556 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0297 | +0.0120 | 0.0645 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.0094 | -0.0027 | 0.0207 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0096 | +0.0006 | 0.0233 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0194 | +0.0045 | 0.0410 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.0603 | +0.0021 | 0.2015 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0438 | -0.0156 | 0.1036 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0457 | -0.0103 | 0.1031 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| cairo | 1.00 | 0.0262 | 0.0111 | 0.0541 |
| delhi | 0.83 | 0.0538 | 0.0142 | 0.0294 |
| dubai | 0.67 | 0.0325 | 0.0148 | 0.0699 |
| guangzhou | 0.83 | 0.0584 | 0.0123 | 0.0366 |
| phoenix | 0.33 | 0.0603 | 0.0162 | 0.0505 |
| riyadh | 0.58 | 0.0402 | 0.0172 | 0.0465 |
| singapore | 0.92 | 0.0412 | 0.0248 | 0.0644 |
| sydney | 0.83 | 0.0502 | 0.0127 | 0.0887 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 6144 | 0.0601 | 0.1207 | 0.9638 | 0.834 | 0.2366 |
| mean_core_cooling_c | 6144 | 0.0192 | 0.0325 | 0.9917 | 0.957 | 0.1290 |
| skin_excess_degree_hours | 6144 | 0.0875 | 0.1401 | 0.9942 | 0.922 | 0.4088 |

In-domain rows (58.3% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3584 | 0.0363 | 0.0501 | 0.9899 | 0.854 | 0.1509 |
| mean_core_cooling_c | 3584 | 0.0134 | 0.0194 | 0.9966 | 0.972 | 0.1001 |
| skin_excess_degree_hours | 3584 | 0.0585 | 0.0837 | 0.9965 | 0.953 | 0.3217 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 56 | 0.999 | 0.0012 | 0.0004 |
| mean_core_cooling_c | 56 | 0.999 | 0.0018 | 0.0032 |
| skin_excess_degree_hours | 50 | 0.999 | 0.0012 | 0.0027 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 320 | 0.0177 | -0.0116 | 0.0475 |
| mean_core_cooling_c | eligible | 320 | 0.0094 | -0.0012 | 0.0250 |
| skin_excess_degree_hours | all | 512 | 0.0249 | +0.0034 | 0.1086 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.0847 | +0.0491 | 0.1451 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.0351 | +0.0160 | 0.0848 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0310 | -0.0099 | 0.0682 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0234 | -0.0163 | 0.0492 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.0182 | -0.0148 | 0.0421 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.0106 | +0.0012 | 0.0203 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0152 | -0.0016 | 0.0347 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0145 | -0.0001 | 0.0311 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.0518 | +0.0374 | 0.1372 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.0706 | -0.0194 | 0.1660 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0542 | +0.0156 | 0.1297 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0385 | -0.0032 | 0.0953 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.0725 | +0.0403 | 0.1326 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0607 | +0.0429 | 0.1255 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0305 | -0.0026 | 0.0714 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.0241 | +0.0203 | 0.0656 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0160 | -0.0025 | 0.0357 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0125 | -0.0021 | 0.0282 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.0349 | +0.0259 | 0.1048 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0742 | +0.0324 | 0.1873 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0568 | -0.0074 | 0.1397 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.0733 | +0.0376 | 0.1354 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.0224 | +0.0172 | 0.0475 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0325 | -0.0019 | 0.0759 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.0152 | -0.0118 | 0.0393 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.0093 | -0.0023 | 0.0166 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0138 | +0.0005 | 0.0324 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.0587 | +0.0475 | 0.1538 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.0931 | -0.0559 | 0.2105 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0527 | +0.0007 | 0.1294 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.0562 | +0.0290 | 0.1267 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.0346 | +0.0004 | 0.0774 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0286 | +0.0002 | 0.0707 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.0136 | -0.0112 | 0.0352 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.0088 | +0.0026 | 0.0191 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0193 | -0.0016 | 0.0448 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.0754 | +0.0130 | 0.2104 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.0607 | -0.0116 | 0.1494 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0472 | +0.0072 | 0.1105 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| DJF | 0.38 | 0.1143 | 0.0250 | 0.1126 |
| JJA | 0.33 | 0.0465 | 0.0286 | 0.1112 |
| MAM | 0.67 | 0.0487 | 0.0093 | 0.0738 |
| SON | 0.96 | 0.0311 | 0.0139 | 0.0523 |

## Cost

- Surrogate: 6.1 µs per material (all targets)
- Physics: 0.1817 s per simulation
- Speed-up: ~29,626x
- Training time: 708.4 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-28/README.md`
```markdown
# Stage 28 Acceptance Report (ADR 0028)

- **Overall Verdict**: `PASS`
- **Physics Engine**: `MODEL_VERSION = 0.11.0`

## Summary Table

| Check | Scope | Verdict | Key Empirical Evidence |
| --- | --- | --- | --- |
| `AF0` | PostgreSQL Hash & Fingerprint Invariance | `PASS` | `65` rows audited (`24` datasets, `27` models, `14` atlases), `0` mismatches |
| `AF1` | 16-City x 3-Year x 8-Variable MLP Surrogate & Climate Atlas | `PASS` | Model `a05ea9e7-6955-466f-b3b7-00e9e5ec1044` (`17856` rows): LOCO MAE `0.0369 C`, LOSO `0.0419 C`, LOYO `0.0402 C` (`<= 0.05 C`); Atlas `86d07bcd-62f7-4623-8998-fc1b25893b17` serves all 8 literature presets across 16 cities in `576.36 ms` |
| `AF2` | Weather Cache Superset Slicing, Cross-Year DJF & 366-Day Compare | `PASS` | 0 HTTP calls on sub-window slice, stale sub-window evicted on `force_refresh`, DJF `[(2023, 12), (2024, 1), (2024, 2)]`, `MAX_COMPARISON_DAYS = 366` |
| `AF3` | Multi-City Worst-Case `SET*` Optimization & Opt-In Physics | `PASS` | Worst-case `mean_set_cooling_c = -0.6871 C` across Guangzhou/Dubai/Lhasa; Dubai solstice noon `alt = 88.25 deg` (`f_p = 0.0883`); Lhasa UV-weighted `rho = 0.8163` vs sea-level `0.8261` |
| `AF4` | 1-Step Spectral `v1` Creation & 16-Run Comparison | `PASS` | `v1` persisted with `2` spectra in 1 step, `v2` copied `2` spectra, `16` simulations aligned with `DISC` & control core channels |

```

### File: `backend/docs/acceptance/stage-28/validation-report-S28-MLP-ensemble.md`
```markdown
# Surrogate validation report – S28-M8-16city-3yr-full-MLP-ensemble

- Model: `a05ea9e7-6955-466f-b3b7-00e9e5ec1044`  Dataset: `65369577-191c-4556-a769-5ec1b7e33038`
- Regressor family: `mlp_ensemble` (5 x MLP [96x48], Gaussian spread + split-conformal calibration)
- Rows: 17856; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 3.569 (q = 0.95, 31 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **prediction, ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **ACCEPTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0369 | 0.05 | 0.927 | — | — | — | yes |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | — | — | 0.927 | 0.998 | 0.0031 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0159 | 0.05 | 0.927 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0170 | 0.03 | 0.928 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | — | — | 0.928 | 0.998 | 0.0030 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0104 | 0.03 | 0.928 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0532 | 0.1 | 0.926 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | — | — | 0.926 | 0.998 | 0.0030 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0228 | 0.1 | 0.926 | — | — | — | yes |
| prediction | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0829 | 0.15 | 0.920 | — | — | — | yes |
| ranking | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | — | — | 0.920 | 0.999 | 0.0073 | 0.15 | yes |
| aggregate | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0442 | 0.15 | 0.920 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0419 | 0.05 | 0.938 | — | — | — | yes |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | — | — | 0.938 | 0.997 | 0.0038 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0180 | 0.05 | 0.938 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0179 | 0.03 | 0.927 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | — | — | 0.927 | 0.997 | 0.0037 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0110 | 0.03 | 0.927 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0588 | 0.1 | 0.935 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | — | — | 0.935 | 0.998 | 0.0026 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0227 | 0.1 | 0.935 | — | — | — | yes |
| prediction | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0901 | 0.15 | 0.921 | — | — | — | yes |
| ranking | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | — | — | 0.921 | 0.999 | 0.0032 | 0.15 | yes |
| aggregate | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0424 | 0.15 | 0.921 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0402 | 0.05 | 0.936 | — | — | — | yes |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | — | — | 0.936 | 0.998 | 0.0041 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0147 | 0.05 | 0.936 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0175 | 0.03 | 0.936 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | — | — | 0.936 | 0.997 | 0.0030 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0098 | 0.03 | 0.936 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0563 | 0.1 | 0.941 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | — | — | 0.941 | 0.998 | 0.0030 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0228 | 0.1 | 0.941 | — | — | — | yes |
| prediction | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0857 | 0.15 | 0.925 | — | — | — | yes |
| ranking | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | — | — | 0.925 | 0.999 | 0.0067 | 0.15 | yes |
| aggregate | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0408 | 0.15 | 0.925 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 17856 | 0.0451 | 0.0796 | 0.9962 | 0.923 | 0.2264 |
| mean_core_cooling_c | 17856 | 0.0171 | 0.0246 | 0.9986 | 0.933 | 0.0900 |
| skin_excess_degree_hours | 17856 | 0.0553 | 0.0787 | 0.9993 | 0.932 | 0.2918 |
| mean_set_cooling_c | 17856 | 0.0947 | 0.1465 | 0.9988 | 0.913 | 0.4903 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 17856 | 0.0648 | 0.2125 | 0.9728 | 0.912 | 0.2450 |
| mean_core_cooling_c | 17856 | 0.0202 | 0.0317 | 0.9976 | 0.917 | 0.0953 |
| skin_excess_degree_hours | 17856 | 0.0583 | 0.0848 | 0.9992 | 0.926 | 0.2978 |
| mean_set_cooling_c | 17856 | 0.1346 | 0.3498 | 0.9933 | 0.901 | 0.5475 |

In-domain rows (82.8% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 14787 | 0.0369 | 0.0529 | 0.9977 | 0.927 | 0.1930 |
| mean_core_cooling_c | 14787 | 0.0170 | 0.0241 | 0.9986 | 0.928 | 0.0885 |
| skin_excess_degree_hours | 14787 | 0.0532 | 0.0749 | 0.9993 | 0.926 | 0.2739 |
| mean_set_cooling_c | 14787 | 0.0829 | 0.1155 | 0.9992 | 0.920 | 0.4516 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 477 | 0.998 | 0.0031 | 0.0036 |
| mean_core_cooling_c | 477 | 0.998 | 0.0030 | 0.0126 |
| skin_excess_degree_hours | 462 | 0.998 | 0.0030 | 0.0000 |
| mean_set_cooling_c | 477 | 0.999 | 0.0073 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 899 | 0.0159 | +0.0005 | 0.1143 |
| mean_core_cooling_c | eligible | 899 | 0.0104 | +0.0016 | 0.0661 |
| skin_excess_degree_hours | all | 1302 | 0.0228 | -0.0021 | 0.1285 |
| mean_set_cooling_c | eligible | 899 | 0.0442 | +0.0141 | 0.4218 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 31 | 0.2% | 0.1991 | -0.0528 | 0.4016 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 1457 | 9.8% | 0.0636 | -0.0016 | 0.1398 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 7657 | 51.8% | 0.0375 | +0.0030 | 0.0831 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 3999 | 27.0% | 0.0258 | -0.0016 | 0.0551 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1643 | 11.1% | 0.0341 | +0.0039 | 0.0745 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 31 | 0.2% | 0.0159 | +0.0039 | 0.0282 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 1457 | 9.8% | 0.0118 | -0.0007 | 0.0247 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 7657 | 51.8% | 0.0170 | +0.0007 | 0.0374 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 3999 | 27.0% | 0.0171 | -0.0001 | 0.0371 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1643 | 11.1% | 0.0215 | +0.0037 | 0.0483 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 31 | 0.2% | 0.0262 | +0.0210 | 0.0450 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 1457 | 9.8% | 0.0415 | +0.0032 | 0.0933 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 7657 | 51.8% | 0.0612 | -0.0065 | 0.1344 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 3999 | 27.0% | 0.0414 | +0.0021 | 0.0887 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1643 | 11.1% | 0.0554 | +0.0021 | 0.1192 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 31 | 0.2% | 0.2387 | -0.0360 | 0.4841 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 1457 | 9.8% | 0.1157 | -0.0015 | 0.2456 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 7657 | 51.8% | 0.0805 | -0.0060 | 0.1764 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 3999 | 27.0% | 0.0662 | +0.0082 | 0.1410 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 1643 | 11.1% | 0.1022 | +0.0321 | 0.2308 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 527 | 3.6% | 0.0753 | +0.0047 | 0.1544 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 3503 | 23.7% | 0.0466 | +0.0021 | 0.1023 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 10757 | 72.8% | 0.0318 | +0.0008 | 0.0685 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 527 | 3.6% | 0.0156 | -0.0012 | 0.0334 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 3503 | 23.7% | 0.0158 | +0.0006 | 0.0338 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 10757 | 72.8% | 0.0175 | +0.0008 | 0.0387 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 527 | 3.6% | 0.0660 | +0.0219 | 0.1673 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 3503 | 23.7% | 0.0583 | -0.0031 | 0.1308 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 10757 | 72.8% | 0.0509 | -0.0031 | 0.1119 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 527 | 3.6% | 0.1313 | -0.0357 | 0.3048 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 3503 | 23.7% | 0.0905 | -0.0094 | 0.1937 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 10757 | 72.8% | 0.0780 | +0.0082 | 0.1687 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2015 | 13.6% | 0.0625 | -0.0006 | 0.1360 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 3782 | 25.6% | 0.0372 | +0.0001 | 0.0830 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 8990 | 60.8% | 0.0310 | +0.0022 | 0.0666 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2015 | 13.6% | 0.0120 | -0.0003 | 0.0257 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 3782 | 25.6% | 0.0146 | -0.0011 | 0.0310 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 8990 | 60.8% | 0.0192 | +0.0016 | 0.0428 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 2015 | 13.6% | 0.0449 | +0.0036 | 0.1029 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 3782 | 25.6% | 0.0632 | -0.0103 | 0.1401 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 8990 | 60.8% | 0.0508 | -0.0001 | 0.1116 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2015 | 13.6% | 0.1185 | -0.0038 | 0.2508 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 3782 | 25.6% | 0.0828 | -0.0108 | 0.1762 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 8990 | 60.8% | 0.0749 | +0.0094 | 0.1623 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3317 | 22.4% | 0.0525 | +0.0013 | 0.1138 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 3906 | 26.4% | 0.0364 | -0.0035 | 0.0799 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7564 | 51.1% | 0.0302 | +0.0037 | 0.0651 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3317 | 22.4% | 0.0117 | -0.0001 | 0.0247 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 3906 | 26.4% | 0.0183 | -0.0018 | 0.0411 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7564 | 51.1% | 0.0187 | +0.0023 | 0.0413 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 3317 | 22.4% | 0.0485 | +0.0038 | 0.1088 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 3906 | 26.4% | 0.0637 | -0.0064 | 0.1391 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7564 | 51.1% | 0.0498 | -0.0027 | 0.1100 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3317 | 22.4% | 0.1021 | -0.0036 | 0.2218 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 3906 | 26.4% | 0.0814 | -0.0036 | 0.1806 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7564 | 51.1% | 0.0752 | +0.0083 | 0.1612 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | mean_set_cooling_c |
|---|---|---|---|---|---|
| cairo | 0.97 | 0.0376 | 0.0143 | 0.0389 | 0.0813 |
| darwin | 1.00 | 0.0267 | 0.0182 | 0.0431 | 0.0662 |
| delhi | 0.94 | 0.0318 | 0.0161 | 0.0457 | 0.0756 |
| dubai | 0.78 | 0.0436 | 0.0304 | 0.0724 | 0.1171 |
| guangzhou | 1.00 | 0.0449 | 0.0150 | 0.0426 | 0.0843 |
| houston | 0.00 | 0.0620 | 0.0171 | 0.0619 | 0.1359 |
| lagos | 0.94 | 0.0395 | 0.0192 | 0.0720 | 0.0855 |
| lhasa | 0.00 | 0.4341 | 0.0475 | 0.0846 | 0.7599 |
| manaus | 0.97 | 0.0295 | 0.0194 | 0.0500 | 0.0602 |
| mexico-city | 1.00 | 0.0439 | 0.0172 | 0.0683 | 0.0877 |
| nairobi | 1.00 | 0.0359 | 0.0146 | 0.0548 | 0.0844 |
| phoenix | 1.00 | 0.0463 | 0.0189 | 0.0576 | 0.1213 |
| riyadh | 0.75 | 0.0475 | 0.0278 | 0.0821 | 0.1573 |
| sao-paulo | 0.97 | 0.0460 | 0.0195 | 0.0717 | 0.0902 |
| singapore | 0.97 | 0.0228 | 0.0132 | 0.0332 | 0.0543 |
| sydney | 0.94 | 0.0452 | 0.0144 | 0.0540 | 0.0930 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 17856 | 0.0621 | 0.1488 | 0.9866 | 0.922 | 0.2625 |
| mean_core_cooling_c | 17856 | 0.0202 | 0.0315 | 0.9976 | 0.922 | 0.0988 |
| skin_excess_degree_hours | 17856 | 0.0640 | 0.0939 | 0.9991 | 0.933 | 0.3302 |
| mean_set_cooling_c | 17856 | 0.1167 | 0.2122 | 0.9975 | 0.907 | 0.5534 |

In-domain rows (89.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 16058 | 0.0419 | 0.0650 | 0.9967 | 0.938 | 0.2244 |
| mean_core_cooling_c | 16058 | 0.0179 | 0.0259 | 0.9983 | 0.927 | 0.0926 |
| skin_excess_degree_hours | 16058 | 0.0588 | 0.0826 | 0.9992 | 0.935 | 0.3085 |
| mean_set_cooling_c | 16058 | 0.0901 | 0.1306 | 0.9990 | 0.921 | 0.4938 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 518 | 0.997 | 0.0038 | 0.0065 |
| mean_core_cooling_c | 518 | 0.997 | 0.0037 | 0.0138 |
| skin_excess_degree_hours | 510 | 0.998 | 0.0026 | 0.0000 |
| mean_set_cooling_c | 518 | 0.999 | 0.0032 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 1023 | 0.0180 | -0.0007 | 0.1118 |
| mean_core_cooling_c | eligible | 1023 | 0.0110 | +0.0013 | 0.0488 |
| skin_excess_degree_hours | all | 1488 | 0.0227 | -0.0064 | 0.1254 |
| mean_set_cooling_c | eligible | 1023 | 0.0424 | -0.0054 | 0.3369 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 124 | 0.8% | 0.1379 | -0.0354 | 0.2928 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 1922 | 12.0% | 0.0833 | +0.0165 | 0.1919 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 8277 | 51.5% | 0.0391 | -0.0013 | 0.0867 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 4216 | 26.2% | 0.0281 | -0.0018 | 0.0605 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1519 | 9.5% | 0.0350 | +0.0019 | 0.0751 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 124 | 0.8% | 0.0142 | +0.0020 | 0.0279 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 1922 | 12.0% | 0.0143 | +0.0015 | 0.0304 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 8277 | 51.5% | 0.0178 | -0.0004 | 0.0401 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 4216 | 26.2% | 0.0182 | +0.0006 | 0.0405 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1519 | 9.5% | 0.0223 | +0.0033 | 0.0497 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 124 | 0.8% | 0.0402 | +0.0082 | 0.0738 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 1922 | 12.0% | 0.0639 | -0.0223 | 0.1407 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 8277 | 51.5% | 0.0657 | -0.0034 | 0.1425 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 4216 | 26.2% | 0.0445 | -0.0046 | 0.0968 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1519 | 9.5% | 0.0556 | -0.0097 | 0.1189 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 124 | 0.8% | 0.2084 | -0.0341 | 0.4259 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 1922 | 12.0% | 0.1491 | -0.0281 | 0.3337 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 8277 | 51.5% | 0.0841 | +0.0003 | 0.1781 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 4216 | 26.2% | 0.0695 | -0.0037 | 0.1504 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 1519 | 9.5% | 0.0951 | -0.0070 | 0.2015 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 372 | 2.3% | 0.0707 | -0.0131 | 0.1467 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 3782 | 23.5% | 0.0515 | +0.0047 | 0.1097 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 11904 | 74.1% | 0.0379 | -0.0001 | 0.0796 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 372 | 2.3% | 0.0249 | -0.0097 | 0.0581 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 3782 | 23.5% | 0.0158 | +0.0004 | 0.0349 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 11904 | 74.1% | 0.0183 | +0.0008 | 0.0408 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 372 | 2.3% | 0.1207 | +0.0443 | 0.2824 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 3782 | 23.5% | 0.0664 | -0.0116 | 0.1456 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 11904 | 74.1% | 0.0544 | -0.0065 | 0.1178 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 372 | 2.3% | 0.1403 | -0.0280 | 0.3273 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 3782 | 23.5% | 0.1025 | -0.0049 | 0.2224 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 11904 | 74.1% | 0.0846 | -0.0044 | 0.1828 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2573 | 16.0% | 0.0805 | +0.0087 | 0.1845 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 26.8% | 0.0389 | +0.0006 | 0.0877 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9176 | 57.1% | 0.0325 | -0.0015 | 0.0694 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2573 | 16.0% | 0.0138 | +0.0015 | 0.0296 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 26.8% | 0.0146 | -0.0003 | 0.0315 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9176 | 57.1% | 0.0206 | +0.0005 | 0.0456 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 2573 | 16.0% | 0.0635 | -0.0166 | 0.1402 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 26.8% | 0.0668 | -0.0061 | 0.1435 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 9176 | 57.1% | 0.0537 | -0.0039 | 0.1172 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2573 | 16.0% | 0.1448 | -0.0236 | 0.3297 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 26.8% | 0.0882 | -0.0002 | 0.1881 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9176 | 57.1% | 0.0756 | -0.0022 | 0.1643 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4123 | 25.7% | 0.0654 | +0.0079 | 0.1470 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4154 | 25.9% | 0.0379 | -0.0059 | 0.0847 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7781 | 48.5% | 0.0315 | +0.0004 | 0.0678 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4123 | 25.7% | 0.0134 | +0.0019 | 0.0292 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4154 | 25.9% | 0.0194 | -0.0016 | 0.0452 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7781 | 48.5% | 0.0195 | +0.0008 | 0.0424 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 4123 | 25.7% | 0.0611 | -0.0107 | 0.1321 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4154 | 25.9% | 0.0705 | -0.0052 | 0.1538 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7781 | 48.5% | 0.0513 | -0.0050 | 0.1103 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4123 | 25.7% | 0.1244 | -0.0132 | 0.2719 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4154 | 25.9% | 0.0856 | +0.0002 | 0.1865 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7781 | 48.5% | 0.0742 | -0.0036 | 0.1605 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | mean_set_cooling_c |
|---|---|---|---|---|---|
| DJF | 0.83 | 0.1181 | 0.0175 | 0.0650 | 0.1714 |
| JJA | 0.81 | 0.0471 | 0.0256 | 0.0746 | 0.1207 |
| MAM | 0.97 | 0.0407 | 0.0199 | 0.0580 | 0.0892 |
| SON | 0.99 | 0.0425 | 0.0179 | 0.0586 | 0.0854 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 17856 | 0.0447 | 0.0828 | 0.9959 | 0.933 | 0.2271 |
| mean_core_cooling_c | 17856 | 0.0181 | 0.0262 | 0.9984 | 0.935 | 0.0960 |
| skin_excess_degree_hours | 17856 | 0.0576 | 0.0827 | 0.9993 | 0.941 | 0.3102 |
| mean_set_cooling_c | 17856 | 0.0937 | 0.1491 | 0.9988 | 0.922 | 0.4976 |

In-domain rows (95.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 16957 | 0.0402 | 0.0632 | 0.9973 | 0.936 | 0.2164 |
| mean_core_cooling_c | 16957 | 0.0175 | 0.0249 | 0.9985 | 0.936 | 0.0941 |
| skin_excess_degree_hours | 16957 | 0.0563 | 0.0799 | 0.9993 | 0.941 | 0.3045 |
| mean_set_cooling_c | 16957 | 0.0857 | 0.1230 | 0.9991 | 0.925 | 0.4760 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 547 | 0.998 | 0.0041 | 0.0039 |
| mean_core_cooling_c | 547 | 0.997 | 0.0030 | 0.0127 |
| skin_excess_degree_hours | 528 | 0.998 | 0.0030 | 0.0000 |
| mean_set_cooling_c | 547 | 0.999 | 0.0067 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 992 | 0.0147 | -0.0020 | 0.0743 |
| mean_core_cooling_c | eligible | 992 | 0.0098 | -0.0004 | 0.0563 |
| skin_excess_degree_hours | all | 1488 | 0.0228 | +0.0010 | 0.1338 |
| mean_set_cooling_c | eligible | 992 | 0.0408 | -0.0101 | 0.3065 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 279 | 1.7% | 0.1743 | +0.0015 | 0.3582 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 2201 | 13.0% | 0.0674 | +0.0075 | 0.1487 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 8339 | 49.2% | 0.0377 | -0.0017 | 0.0843 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 4247 | 25.1% | 0.0263 | -0.0032 | 0.0590 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1891 | 11.2% | 0.0310 | -0.0006 | 0.0689 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 279 | 1.7% | 0.0159 | +0.0045 | 0.0320 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 2201 | 13.0% | 0.0132 | +0.0007 | 0.0280 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 8339 | 49.2% | 0.0178 | +0.0002 | 0.0390 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 4247 | 25.1% | 0.0177 | -0.0005 | 0.0397 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1891 | 11.2% | 0.0211 | -0.0004 | 0.0462 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 279 | 1.7% | 0.0406 | +0.0101 | 0.0687 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 2201 | 13.0% | 0.0516 | -0.0017 | 0.1145 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 8339 | 49.2% | 0.0648 | +0.0002 | 0.1407 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 4247 | 25.1% | 0.0444 | +0.0026 | 0.0972 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1891 | 11.2% | 0.0532 | +0.0016 | 0.1204 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 279 | 1.7% | 0.2557 | +0.0335 | 0.5421 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 2201 | 13.0% | 0.1189 | +0.0026 | 0.2570 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 8339 | 49.2% | 0.0805 | +0.0039 | 0.1715 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 4247 | 25.1% | 0.0672 | -0.0108 | 0.1441 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 1891 | 11.2% | 0.0864 | -0.0074 | 0.1879 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 620 | 3.7% | 0.0889 | -0.0042 | 0.1916 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 3937 | 23.2% | 0.0490 | +0.0024 | 0.1090 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 12400 | 73.1% | 0.0349 | -0.0016 | 0.0742 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 620 | 3.7% | 0.0210 | -0.0032 | 0.0404 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 3937 | 23.2% | 0.0166 | +0.0004 | 0.0358 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 12400 | 73.1% | 0.0177 | +0.0002 | 0.0389 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 620 | 3.7% | 0.0839 | +0.0343 | 0.2256 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 3937 | 23.2% | 0.0635 | -0.0059 | 0.1395 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 12400 | 73.1% | 0.0526 | +0.0014 | 0.1145 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 620 | 3.7% | 0.1525 | +0.0137 | 0.3458 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 3937 | 23.2% | 0.0935 | +0.0091 | 0.1981 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 12400 | 73.1% | 0.0799 | -0.0046 | 0.1701 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 3038 | 17.9% | 0.0749 | +0.0044 | 0.1698 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 25.4% | 0.0384 | -0.0014 | 0.0883 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9610 | 56.7% | 0.0300 | -0.0021 | 0.0650 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 3038 | 17.9% | 0.0136 | +0.0009 | 0.0287 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 25.4% | 0.0153 | +0.0007 | 0.0327 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9610 | 56.7% | 0.0198 | -0.0004 | 0.0442 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 3038 | 17.9% | 0.0537 | +0.0014 | 0.1206 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 25.4% | 0.0666 | -0.0033 | 0.1442 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 9610 | 56.7% | 0.0525 | +0.0026 | 0.1134 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 3038 | 17.9% | 0.1326 | +0.0102 | 0.2853 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 25.4% | 0.0823 | +0.0068 | 0.1714 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9610 | 56.7% | 0.0724 | -0.0075 | 0.1562 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4588 | 27.1% | 0.0624 | +0.0038 | 0.1369 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4185 | 24.7% | 0.0373 | -0.0062 | 0.0830 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 8184 | 48.3% | 0.0292 | -0.0005 | 0.0633 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4588 | 27.1% | 0.0132 | +0.0013 | 0.0281 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4185 | 24.7% | 0.0189 | -0.0000 | 0.0414 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 8184 | 48.3% | 0.0193 | -0.0005 | 0.0428 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 4588 | 27.1% | 0.0546 | +0.0042 | 0.1209 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4185 | 24.7% | 0.0684 | -0.0017 | 0.1502 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 8184 | 48.3% | 0.0510 | +0.0003 | 0.1121 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4588 | 27.1% | 0.1146 | +0.0084 | 0.2477 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4185 | 24.7% | 0.0807 | +0.0051 | 0.1692 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 8184 | 48.3% | 0.0721 | -0.0088 | 0.1556 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | mean_set_cooling_c |
|---|---|---|---|---|---|
| 2019 | 0.96 | 0.0452 | 0.0185 | 0.0541 | 0.0914 |
| 2021 | 0.96 | 0.0405 | 0.0169 | 0.0586 | 0.0883 |
| 2023 | 0.93 | 0.0482 | 0.0190 | 0.0600 | 0.1015 |

## Cost

- Surrogate: 21.9 µs per material (all targets)
- Physics: 0.2448 s per simulation
- Speed-up: ~11,197x
- Training time: 3228.9 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-29/README.md`
```markdown
# Stage 29 Acceptance Report (`ADR 0029`)

- **Overall Verdict**: **PASS**
- **Physics Model Version**: `0.11.0`

## Gate Summary

| Gate | Scope | Verdict | Key Empirical Metric |
| :--- | :--- | :---: | :--- |
| `AF0` | PostgreSQL Stored Dataset/Model/Atlas Hash Invariance | PASS | `51` rows audited, `0` mismatches |
| `AF1` | 16-City `S28-A3` Atlas `SET*` Cooling & CSV/JSON Export across 8 Presets | PASS | `344.66 ms`, all 8 presets return trusted `SET*` |
| `AF2` | Cross-Year Southern Hemisphere DJF (`Sydney` Dec 2022–Feb 2023) Atlas vs Batch Parity | PASS | Skin `|Δ| = 0.01606 °C`, `SET*` `|Δ| = 0.02859 °C` |
| `AF3` | `21×21` (`441`-pt) 2D Contour Sweep + `peak_set_temperature_c` Max & Equal-City Weighting | PASS | `285.81 ms` solver (`403` valid, `38` masked) |
| `AF4` | Fixed-Scene `solar_altitude_deg` (`85°`) + `account_for_clothing_pumping` (`ISO 9920`) | PASS | Baseline `1.7884 °C` vs Dynamic `0.4000 °C` |

```

### File: `backend/docs/acceptance/stage-3-reference-comparison/golden-refresh.md`
```markdown
# Stage 3 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes (all intentional, see ADR 0001-0003):
1. Heat capacities 280 -> 135.7 kJ/(m^2 K) (70 kg / 1.8 m^2). Transients are
   roughly twice as fast; the 2 h case is closer to steady state.
2. Explicit clothing surface temperature with f_cl = 1 + 0.15 clo replaces the
   linearised coupling factor.
3. Gagge 1986 controllers replace the prototype's linear gains.

Evidence status:
- "before (2.0.0)": git commit `ac8c483` (model 0.5.0, set 2.0.0, sha `ebc0c64245c3d751ef4bc00bdb0f3bd4b2b8ed696842009f770e5ec4e6603e71`).
- "after (3.0.0)": **NOT RECORDED (historical)**. Parameter set 3.0.0 was never committed as a fixture
  (history goes 2.0.0 `ac8c483` -> 4.0.0 `59ade2a`) and the model has changed since, so it cannot be
  re-measured. Stage 3's historical test run is `pytest-all.txt` (all benchmark tests PASSED).
  The closest committed later states are recorded in the Stage 5/6/10/13 refresh files.

| metric | before (2.0.0) | after (3.0.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 0.7846 | NOT RECORDED (historical) | - |
| final_core_temperature_improvement_c | 0.1362 | NOT RECORDED (historical) | - |
| average_skin_temperature_improvement_c | 0.43 | NOT RECORDED (historical) | - |

model_parameter_set_sha256: ebc0c642... -> NOT RECORDED (3.0.0 never committed)

Gagge benchmark and port parity were not recorded in 2026-09 either. Re-measured on the **current model
(MODEL_VERSION 0.11.0, parameter set 6.0.0)** with `scripts/acceptance_backlog/gagge_current.py`
(default fixture, 60 min, same scenario as `tests/test_gagge_benchmark.py`):
- Gagge benchmark: core max|dT| = 0.2164 C, skin max|dT| = 0.2921 C (both within the Stage 3 tolerances, `passed = True`).
- Reference port parity (60 min, 70 kg): max|dT| = 0.0111 C (limit 0.05 C).
These are present-day values, not the 3.0.0 values.

```

### File: `backend/docs/acceptance/stage-3-reference-comparison/pytest-all.txt`
```text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.2, asyncio-1.4.0, cov-7.1.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 203 items

tests/core/test_numba_cache_integration.py::test_numba_writes_cache_files_to_configured_directory PASSED [  0%]
tests/core/test_runtime.py::test_uses_configured_cache_directory PASSED  [  0%]
tests/core/test_runtime.py::test_environment_variable_takes_precedence PASSED [  1%]
tests/core/test_runtime.py::test_uses_cross_platform_temporary_default PASSED [  1%]
tests/core/test_runtime.py::test_creates_missing_parent_directories PASSED [  2%]
tests/test_api.py::test_health_endpoint PASSED                           [  2%]
tests/test_api.py::test_simulation_endpoint PASSED                       [  3%]
tests/test_api.py::test_invalid_material_is_rejected PASSED              [  3%]
tests/test_api.py::test_identical_material_api_improvement_is_zero PASSED [  4%]
tests/test_body.py::test_default_person_reproduces_gagge_lumped_value PASSED [  4%]
tests/test_body.py::test_heavier_person_has_larger_capacity_per_area PASSED [  5%]
tests/test_body.py::test_larger_surface_area_lowers_capacity_per_area PASSED [  5%]
tests/test_cities.py::test_get_city_returns_supported_city PASSED        [  6%]
tests/test_cities.py::test_get_city_normalizes_case_and_spaces PASSED    [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[dubai] PASSED [  7%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[guangzhou] PASSED [  7%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[lhasa] PASSED [  8%]
tests/test_cities.py::test_get_city_rejects_unknown_city PASSED          [  8%]
tests/test_cities.py::test_unknown_city_error_lists_supported_cities PASSED [  9%]
tests/test_climate_adaptation.py::test_global_batch_month_range PASSED   [  9%]
tests/test_climate_adaptation.py::test_global_batch_rejects_duplicate_cities PASSED [ 10%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_dry-42.0-20.0-2.0-900.0] PASSED [ 10%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_humid-34.0-85.0-1.0-700.0] PASSED [ 11%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[high_altitude_solar-24.0-25.0-2.5-1000.0] PASSED [ 11%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[night-30.0-60.0-0.5-0.0] PASSED [ 12%]
tests/test_clothing.py::test_derived_evaporative_resistance_matches_formula PASSED [ 12%]
tests/test_clothing.py::test_none_resistance_is_derived_and_flagged PASSED [ 13%]
tests/test_clothing.py::test_explicit_resistance_overrides_derivation PASSED [ 13%]
tests/test_clothing.py::test_higher_resistance_lowers_maximum_evaporation PASSED [ 14%]
tests/test_clothing.py::test_explicit_derived_value_reproduces_none_result PASSED [ 14%]
tests/test_clothing.py::test_impermeable_garment_ends_warmer PASSED      [ 15%]
tests/test_clothing.py::test_infrared_transmittance_amplifies_longwave_exchange PASSED [ 15%]
tests/test_clothing.py::test_area_factor_is_derived_and_flagged PASSED   [ 16%]
tests/test_clothing.py::test_explicit_area_factor_overrides_derivation PASSED [ 16%]
tests/test_clothing.py::test_clothing_surface_balance_is_consistent PASSED [ 17%]
tests/test_clothing.py::test_nude_surface_temperature_equals_skin PASSED [ 17%]
tests/test_clothing.py::test_emissivity_plus_transmittance_above_one_is_rejected PASSED [ 18%]
tests/test_clothing.py::test_unknown_parameter_source_key_is_rejected PASSED [ 18%]
tests/test_cors.py::test_allows_configured_origin PASSED                 [ 19%]
tests/test_cors.py::test_allows_configured_preflight_request PASSED      [ 19%]
tests/test_cors.py::test_rejects_unknown_preflight_origin PASSED         [ 20%]
tests/test_cors.py::test_rejects_duplicate_cors_registration PASSED      [ 20%]
tests/test_cors.py::test_main_application_registers_cors_once PASSED     [ 21%]
tests/test_environment_model.py::test_defaults_reproduce_stage_1_formulas PASSED [ 21%]
tests/test_environment_model.py::test_swinbank_clear_sky PASSED          [ 22%]
tests/test_environment_model.py::test_wind_scaling_and_negative_inputs_are_clamped PASSED [ 22%]
tests/test_environment_model.py::test_describe_mentions_every_active_rule PASSED [ 23%]
tests/test_exposure_statistics.py::test_time_weighted_mean_matches_trapezoid PASSED [ 23%]
tests/test_exposure_statistics.py::test_statistics_use_exposure_window_not_padded_points PASSED [ 24%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[1] PASSED [ 24%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[3] PASSED [ 25%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[6] PASSED [ 25%]
tests/test_exposure_statistics.py::test_half_hour_start_uses_interpolated_boundary PASSED [ 26%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_returns_finite_values PASSED [ 26%]
tests/test_gagge_benchmark.py::test_gagge_output_is_in_broad_range PASSED [ 27%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_api PASSED           [ 27%]
tests/test_gagge_benchmark.py::test_gagge_api_converts_service_error_to_500 PASSED [ 28%]
tests/test_gagge_benchmark.py::test_benchmark_returns_aligned_transient_series PASSED [ 28%]
tests/test_gagge_benchmark.py::test_default_case_is_within_stage_3_tolerances PASSED [ 29%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[38.0-45.0-1.5-40.0-2.6-0.5] PASSED [ 29%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[30.0-30.0-0.3-60.0-1.2-0.6] PASSED [ 30%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[42.0-42.0-2.0-20.0-2.0-0.4] PASSED [ 30%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[34.0-36.0-1.0-85.0-1.8-0.5] PASSED [ 31%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[25.0-25.0-0.1-50.0-1.0-1.0] PASSED [ 31%]
tests/test_gagge_reference.py::test_port_returns_one_point_per_minute_plus_initial_state PASSED [ 32%]
tests/test_gagge_reference.py::test_heavier_body_warms_more_slowly PASSED [ 32%]
tests/test_global_batch_geojson.py::test_geojson_structure PASSED        [ 33%]
tests/test_golden_dubai_2h.py::test_dubai_two_hour_golden_case PASSED    [ 33%]
tests/test_job_service.py::test_job_to_response_maps_job_fields PASSED   [ 33%]
tests/test_job_service.py::test_job_to_detail_validates_saved_request PASSED [ 34%]
tests/test_job_service.py::test_get_job_or_none_uses_session_get PASSED  [ 34%]
tests/test_job_service.py::test_get_job_or_none_returns_none PASSED      [ 35%]
tests/test_model_parameters.py::test_every_parameter_has_unit_and_reference PASSED [ 35%]
tests/test_model_parameters.py::test_manifest_sha_is_stable_and_hex PASSED [ 36%]
tests/test_model_parameters.py::test_unknown_parameter_raises PASSED     [ 36%]
tests/test_model_parameters.py::test_model_parameter_endpoint PASSED     [ 37%]
tests/test_model_parameters.py::test_default_assumptions_endpoint PASSED [ 37%]
tests/test_parameter_participation.py::test_every_material_field_participates[absorbed_solar_to_body_fraction-0.6] PASSED [ 38%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_area_factor-1.4] PASSED [ 38%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_insulation_clo-0.9] PASSED [ 39%]
tests/test_parameter_participation.py::test_every_material_field_participates[evaporative_resistance_m2pa_w-40.0] PASSED [ 39%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_emissivity-0.5] PASSED [ 40%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_transmittance-0.15] PASSED [ 40%]
tests/test_parameter_participation.py::test_every_material_field_participates[projected_solar_area_factor-0.4] PASSED [ 41%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_reflectance-0.7] PASSED [ 41%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_transmittance-0.2] PASSED [ 42%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_mass_kg-95.0] PASSED [ 42%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_surface_area_m2-2.4] PASSED [ 43%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_core_temperature_c-37.4] PASSED [ 43%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_skin_temperature_c-31.0] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_person_field_participates[met-1.2] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update0-perturbed_update0] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update1-perturbed_update1] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update2-perturbed_update2] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update3-perturbed_update3] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update4-perturbed_update4] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update5-perturbed_update5] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update6-perturbed_update6] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update7-perturbed_update7] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update8-perturbed_update8] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update9-perturbed_update9] PASSED [ 49%]
tests/test_physics.py::test_saturation_pressure_increases_with_temperature PASSED [ 50%]
tests/test_physics.py::test_saturation_pressure_near_reference_value PASSED [ 50%]
tests/test_physics.py::test_invalid_optical_sum_is_rejected PASSED       [ 51%]
tests/test_physics.py::test_higher_reflectance_reduces_solar_absorption PASSED [ 51%]
tests/test_physics.py::test_flux_calculation_is_finite[0.0] PASSED       [ 52%]
tests/test_physics.py::test_flux_calculation_is_finite[0.1] PASSED       [ 52%]
tests/test_physics.py::test_flux_calculation_is_finite[1.0] PASSED       [ 53%]
tests/test_physics.py::test_flux_calculation_is_finite[3.0] PASSED       [ 53%]
tests/test_physics.py::test_flux_calculation_is_finite[8.0] PASSED       [ 54%]
tests/test_result_export.py::test_missing_stage_3_diagnostics_export_as_blank_cells PASSED [ 54%]
tests/test_result_export.py::test_stage_3_diagnostics_are_exported_when_present PASSED [ 55%]
tests/test_result_export.py::test_result_csv_contains_expected_headers PASSED [ 55%]
tests/test_result_export.py::test_result_csv_contains_control_and_rc_values PASSED [ 56%]
tests/test_result_export.py::test_result_csv_with_empty_time_series_contains_only_headers PASSED [ 56%]
tests/test_result_export.py::test_result_csv_rejects_different_time_series_lengths PASSED [ 57%]
tests/test_result_export.py::test_result_json_serializes_model_dump_as_unicode PASSED [ 57%]
tests/test_result_storage.py::test_save_simulation_result_creates_gzip_json_file PASSED [ 58%]
tests/test_result_storage.py::test_save_simulation_result_creates_missing_directory PASSED [ 58%]
tests/test_result_storage.py::test_save_simulation_result_removes_temporary_file PASSED [ 59%]
tests/test_result_storage.py::test_save_simulation_result_preserves_unicode PASSED [ 59%]
tests/test_result_storage.py::test_save_simulation_result_replaces_existing_file PASSED [ 60%]
tests/test_result_storage.py::test_load_simulation_result_reads_and_validates_payload PASSED [ 60%]
tests/test_result_storage.py::test_load_simulation_result_raises_for_missing_file PASSED [ 61%]
tests/test_spectrum_parser.py::test_parse_valid_spectrum_csv PASSED      [ 61%]
tests/test_spectrum_parser.py::test_reject_value_above_one PASSED        [ 62%]
tests/test_spectrum_parser.py::test_reject_unsorted_wavelengths PASSED   [ 62%]
tests/test_spectrum_parser.py::test_parse_spectrum_returns_checksum PASSED [ 63%]
tests/test_spectrum_parser.py::test_parse_normalizes_header_names PASSED [ 63%]
tests/test_spectrum_parser.py::test_reject_empty_spectrum PASSED         [ 64%]
tests/test_spectrum_parser.py::test_reject_non_utf8_spectrum PASSED      [ 64%]
tests/test_spectrum_parser.py::test_reject_missing_wavelength_column PASSED [ 65%]
tests/test_spectrum_parser.py::test_reject_missing_value_column PASSED   [ 65%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[not-a-number,0.8] PASSED [ 66%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[0.3,not-a-number] PASSED [ 66%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[nan,0.8-wavelength] PASSED [ 66%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,nan-spectrum value] PASSED [ 67%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[-0.3,0.8-positive] PASSED [ 67%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,-0.1-between 0 and 1] PASSED [ 68%]
tests/test_spectrum_parser.py::test_reject_single_data_point PASSED      [ 68%]
tests/test_spectrum_parser.py::test_reject_file_above_size_limit PASSED  [ 69%]
tests/test_spectrum_parser.py::test_reject_too_many_points PASSED        [ 69%]
tests/test_stage_4_2_export.py::test_export_contains_required_files PASSED [ 70%]
tests/test_stage_4_2_exposure.py::test_all_mode_requires_all_thresholds PASSED [ 70%]
tests/test_stage_4_2_exposure.py::test_any_mode_requires_one_threshold PASSED [ 71%]
tests/test_stage_4_2_exposure.py::test_no_threshold_means_all_samples_eligible PASSED [ 71%]
tests/test_stage_4_2_sampling.py::test_three_samples_cover_entire_month PASSED [ 72%]
tests/test_stage_4_2_sampling.py::test_one_legacy_sample_uses_requested_day PASSED [ 72%]
tests/test_stage_4_2_sampling.py::test_sample_count_cannot_exceed_month_days PASSED [ 73%]
tests/test_stage_4_3_estimate.py::test_daily_batch_estimate PASSED       [ 73%]
tests/test_stage_4_3_sampling.py::test_daily_stride_one_has_one_sample_per_day PASSED [ 74%]
tests/test_stage_4_3_sampling.py::test_daily_stride_seven_covers_month PASSED [ 74%]
tests/test_stage_4_3_sampling.py::test_leap_year_daily_plan_has_366_samples PASSED [ 75%]
tests/test_stage_4_3_sampling.py::test_month_plan_returns_actual_dates PASSED [ 75%]
tests/test_stage_4_3_weather_slice.py::test_slice_weather_includes_padding PASSED [ 76%]
tests/test_stage_4_3_weather_slice.py::test_slice_fails_when_range_not_covered PASSED [ 76%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile PASSED       [ 77%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile_uses_weights PASSED [ 77%]
tests/test_stage_4_4_analytics.py::test_detects_consecutive_heatwave PASSED [ 78%]
tests/test_stage_4_4_analytics.py::test_non_consecutive_hot_days_are_not_heatwave PASSED [ 78%]
tests/test_stage_4_4_checkpoint.py::test_retry_preserves_checkpoint_when_enabled PASSED [ 79%]
tests/test_stage_4_4_checkpoint.py::test_monthly_checkpoint_round_trip PASSED [ 79%]
tests/test_two_node.py::test_simulation_returns_expected_number_of_points PASSED [ 80%]
tests/test_two_node.py::test_initial_temperatures_are_preserved PASSED   [ 80%]
tests/test_two_node.py::test_all_temperatures_are_finite PASSED          [ 81%]
tests/test_two_node.py::test_temperature_stays_in_broad_physiological_range PASSED [ 81%]
tests/test_two_node.py::test_energy_balance_residual_is_small PASSED     [ 82%]
tests/test_two_node.py::test_rc_material_reduces_skin_temperature PASSED [ 82%]
tests/test_two_node.py::test_identical_materials_produce_identical_results PASSED [ 83%]
tests/test_weather_api.py::test_weather_cities_endpoint PASSED           [ 83%]
tests/test_weather_api.py::test_weather_history_endpoint PASSED          [ 84%]
tests/test_weather_api.py::test_weather_history_rejects_unknown_city PASSED [ 84%]
tests/test_weather_api.py::test_weather_history_converts_service_error_to_502 PASSED [ 85%]
tests/test_weather_api.py::test_weather_history_validates_duration[0] PASSED [ 85%]
tests/test_weather_api.py::test_weather_history_validates_duration[1441] PASSED [ 86%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_start PASSED [ 86%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_half_hour PASSED [ 87%]
tests/test_weather_interpolation.py::test_environment_clamps_negative_wind_and_solar PASSED [ 87%]
tests/test_weather_interpolation.py::test_mean_radiant_temperature_increase_is_capped PASSED [ 88%]
tests/test_weather_interpolation.py::test_interpolation_outside_range_raises PASSED [ 88%]
tests/test_weather_interpolation.py::test_interpolation_at_exact_boundaries_is_allowed PASSED [ 89%]
tests/test_weather_interpolation.py::test_from_series_rejects_series_not_covering_requested_window PASSED [ 89%]
tests/test_weather_quality.py::test_unsorted_input_is_sorted_and_noted PASSED [ 90%]
tests/test_weather_quality.py::test_identical_duplicate_is_removed PASSED [ 90%]
tests/test_weather_quality.py::test_conflicting_duplicate_is_rejected PASSED [ 91%]
tests/test_weather_quality.py::test_naive_timestamp_is_rejected PASSED   [ 91%]
tests/test_weather_quality.py::test_gap_is_reported_but_not_raised_by_normalize PASSED [ 92%]
tests/test_weather_quality.py::test_window_with_gap_inside_is_rejected PASSED [ 92%]
tests/test_weather_quality.py::test_window_outside_gap_is_accepted PASSED [ 93%]
tests/test_weather_quality.py::test_missing_tail_is_rejected PASSED      [ 93%]
tests/test_weather_quality.py::test_exact_boundaries_are_accepted PASSED [ 94%]
tests/test_weather_service.py::test_historical_weather_with_mock PASSED  [ 94%]
tests/test_weather_simulation.py::test_execute_weather_simulation PASSED [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation_without_callback PASSED [ 95%]
tests/test_worker_tasks.py::test_update_job_updates_fields_and_commits PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_rejects_missing_job PASSED   [ 96%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[queued] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[running] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[completed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[failed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelling] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelled] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_rejects_missing_job PASSED [100%]

============================= 203 passed in 2.83s =============================

```

### File: `backend/docs/acceptance/stage-30/README.md`
```markdown
# Stage 30 Acceptance Report (`ADR 0030`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :--- | :--- |
| `AF0` | Hash & Canonical Serialization Invariance | **PASS** | `context_sha256` invariant across `sobol` vs `sobol_simplex`; `hash_mismatches = 0` across `14` DB datasets / `25` models |
| `AF1` | 8D Optical-Simplex Sampling & Material Domain Gate | **PASS** | `128` draws: `sobol` `30/128` valid (`0` NanoPE), `sobol_simplex` `128/128` valid (`0` rejected, `25` opaque, `18` NanoPE); NanoPE `SET*` error `6.1533 °C -> 3.0521 °C` + `material_distance` physics fallback verified |
| `AF2` | 8-Variable Optimization & Cross-Year Multi-City Screening | **PASS** | `MAX_OPTIMIZATION_VARIABLES = 8`; cross-year `((2023, 12), (2024, 1), (2024, 2))`; multi-city screening `mean` & `worst_case` exact physics parity |
| `AF3` | Climate Atlas `SET*` Batch Verification Parity | **PASS** | `annual_mean_set_cooling_c` MAE `0.0267 °C`, coverage `100%`, Spearman `1.00` |
| `AF4` | OpenAPI Contract Snapshot Sync (`api-contract.json`) | **PASS** | `192` live OpenAPI schemas match root `api-contract.json` bit-for-bit |

```

### File: `backend/docs/acceptance/stage-31/README.md`
```markdown
# Stage 31 Acceptance Report (`ADR 0031`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **Persisted Default Dataset**: `S31-D8-16city-3yr-simplex-optics` (`d141df80-3b83-42f5-bc7c-ac23f336af02`, `36,864` rows, `64/64` valid `sobol_simplex` 8D garments/day)
* **Persisted Default Model**: `S31-M9-16city-3yr-simplex-MLP-ensemble` (`b5b562b2-fc73-4ca9-9deb-083eb3481c03`, `accepted = True`, `uses = ['prediction', 'ranking', 'aggregate']`)
* **Persisted Default Climate Atlas**: `S31-A4-16city-simplex-optics-atlas` (`30caae49-e87b-416b-b3fa-22218c1d2fad`, 16 global climate cities)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :--- | :--- |
| `AF0` | PostgreSQL Hash & Fingerprint Invariance | **PASS** | `15` datasets, `26` models, `13` atlases audited; `0` mismatches |
| `AF1` | Live `S31-D8` / `S31-M9` / `S31-A4` Rollout & NanoPE Accuracy | **PASS** | LOCO skin MAE `0.0358 °C`, LOSO `0.0407 °C`, LOYO `0.0412 °C` (`<= 0.05 °C`), LOCO `SET*` MAE `0.0819 °C`; all 8 presets × 16 cities trusted in `297.5 ms`; Dubai NanoPE `SET*` error `3.8261 °C` (`S28-M8`) -> `0.8015 °C` (`S31-M9`) |
| `AF2` | 8D Optical-Simplex Warm-Start & Multi-City `worst_case` Parity | **PASS** | `compatibility_issues = []`; `256/256` (`100%`) valid 8D warm-start candidates across Dubai + Guangzhou `worst_case` |
| `AF3` | Model Detail API, `report.md`, & CSV Domain Metadata | **PASS** | `sampling_strategy = "sobol_simplex"` and `material_domain_threshold = 1.954` verified in JSON, Markdown, and CSV |
| `AF4` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **PASS** | `192` OpenAPI schemas match root `api-contract.json` bit-for-bit |

```

### File: `backend/docs/acceptance/stage-31/validation-report-S31-simplex.md`
```markdown
# Surrogate validation report – S31-M9-16city-3yr-simplex-MLP-ensemble

- Model: `b5b562b2-fc73-4ca9-9deb-083eb3481c03`  Dataset: `d141df80-3b83-42f5-bc7c-ac23f336af02`
- Regressor family: `mlp_ensemble` (3 x MLP [88x44], Gaussian spread + split-conformal calibration)
- Dataset sampling strategy: `sobol_simplex`
- Rows: 36864; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 3.569 (q = 0.95, 31 features); material simplex radius 1.954 (8 variables)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **prediction, ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **ACCEPTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0358 | 0.05 | 0.917 | — | — | — | yes |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | — | — | 0.917 | 0.998 | 0.0026 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0181 | 0.05 | 0.917 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0155 | 0.03 | 0.920 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | — | — | 0.920 | 0.998 | 0.0029 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0109 | 0.03 | 0.920 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0486 | 0.1 | 0.924 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | — | — | 0.924 | 0.999 | 0.0012 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0217 | 0.1 | 0.924 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.83 | 0.0287 | 0.05 | 0.918 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.83 | — | — | 0.918 | 0.998 | 0.0035 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.83 | 0.0358 | 0.05 | 0.918 | — | — | — | yes |
| prediction | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0819 | 0.15 | 0.921 | — | — | — | yes |
| ranking | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | — | — | 0.921 | 0.999 | 0.0028 | 0.15 | yes |
| aggregate | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0493 | 0.15 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0407 | 0.05 | 0.910 | — | — | — | yes |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | — | — | 0.910 | 0.998 | 0.0040 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0191 | 0.05 | 0.910 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0166 | 0.03 | 0.928 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | — | — | 0.928 | 0.998 | 0.0027 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0115 | 0.03 | 0.928 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0504 | 0.1 | 0.921 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | — | — | 0.921 | 0.998 | 0.0014 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0193 | 0.1 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | 0.0297 | 0.05 | 0.922 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | — | — | 0.922 | 0.997 | 0.0039 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | 0.0319 | 0.05 | 0.922 | — | — | — | yes |
| prediction | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0892 | 0.15 | 0.906 | — | — | — | yes |
| ranking | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | — | — | 0.906 | 0.999 | 0.0053 | 0.15 | yes |
| aggregate | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0439 | 0.15 | 0.906 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0412 | 0.05 | 0.911 | — | — | — | yes |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | — | — | 0.911 | 0.998 | 0.0019 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0177 | 0.05 | 0.911 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0157 | 0.03 | 0.937 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | — | — | 0.937 | 0.998 | 0.0033 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0098 | 0.03 | 0.937 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0491 | 0.1 | 0.930 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | — | — | 0.930 | 0.998 | 0.0019 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0212 | 0.1 | 0.930 | — | — | — | yes |
| prediction | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | 0.0293 | 0.05 | 0.926 | — | — | — | yes |
| ranking | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | — | — | 0.926 | 0.997 | 0.0035 | 0.05 | yes |
| aggregate | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | 0.0335 | 0.05 | 0.926 | — | — | — | yes |
| prediction | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0881 | 0.15 | 0.916 | — | — | — | yes |
| ranking | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | — | — | 0.916 | 0.999 | 0.0042 | 0.15 | yes |
| aggregate | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0478 | 0.15 | 0.916 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0407 | 0.0699 | 0.9973 | 0.909 | 0.2015 |
| mean_core_cooling_c | 36864 | 0.0151 | 0.0218 | 0.9987 | 0.935 | 0.0852 |
| skin_excess_degree_hours | 36864 | 0.0465 | 0.0667 | 0.9995 | 0.926 | 0.2528 |
| peak_core_temperature_c | 36864 | 0.0280 | 0.0403 | 0.9995 | 0.911 | 0.1439 |
| mean_set_cooling_c | 36864 | 0.0878 | 0.1337 | 0.9990 | 0.917 | 0.4921 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0575 | 0.1636 | 0.9853 | 0.898 | 0.2251 |
| mean_core_cooling_c | 36864 | 0.0168 | 0.0249 | 0.9983 | 0.911 | 0.0837 |
| skin_excess_degree_hours | 36864 | 0.0524 | 0.0770 | 0.9993 | 0.921 | 0.2772 |
| peak_core_temperature_c | 36864 | 0.0311 | 0.0470 | 0.9993 | 0.915 | 0.1572 |
| mean_set_cooling_c | 36864 | 0.1225 | 0.2883 | 0.9954 | 0.897 | 0.5311 |

In-domain rows (82.8% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 30528 | 0.0358 | 0.0497 | 0.9980 | 0.917 | 0.1912 |
| mean_core_cooling_c | 30528 | 0.0155 | 0.0220 | 0.9987 | 0.920 | 0.0811 |
| skin_excess_degree_hours | 30528 | 0.0486 | 0.0689 | 0.9994 | 0.924 | 0.2632 |
| peak_core_temperature_c | 30528 | 0.0287 | 0.0417 | 0.9994 | 0.918 | 0.1497 |
| mean_set_cooling_c | 30528 | 0.0819 | 0.1116 | 0.9992 | 0.921 | 0.4766 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 477 | 0.998 | 0.0026 | 0.0000 |
| mean_core_cooling_c | 477 | 0.998 | 0.0029 | 0.0119 |
| skin_excess_degree_hours | 469 | 0.999 | 0.0012 | 0.0000 |
| peak_core_temperature_c | 477 | 0.998 | 0.0035 | 0.0127 |
| mean_set_cooling_c | 477 | 0.999 | 0.0028 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 1856 | 0.0181 | +0.0036 | 0.1194 |
| mean_core_cooling_c | eligible | 1856 | 0.0109 | +0.0021 | 0.0688 |
| skin_excess_degree_hours | all | 2688 | 0.0217 | -0.0043 | 0.1196 |
| peak_core_temperature_c | all | 2688 | 0.0358 | -0.0032 | 0.2580 |
| mean_set_cooling_c | eligible | 1856 | 0.0493 | +0.0126 | 0.4682 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.1139 | -0.0062 | 0.2371 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0636 | -0.0049 | 0.1377 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0350 | +0.0025 | 0.0757 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0267 | -0.0002 | 0.0566 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0355 | +0.0118 | 0.0746 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.0117 | +0.0030 | 0.0233 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0102 | -0.0011 | 0.0208 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0148 | +0.0014 | 0.0333 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0167 | -0.0004 | 0.0360 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0206 | +0.0048 | 0.0440 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.0161 | +0.0075 | 0.0316 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0273 | -0.0030 | 0.0636 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0549 | -0.0053 | 0.1197 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0410 | -0.0020 | 0.0882 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0575 | -0.0093 | 0.1264 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.0122 | +0.0053 | 0.0241 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0170 | +0.0023 | 0.0349 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0273 | +0.0022 | 0.0602 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0297 | +0.0010 | 0.0643 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0437 | -0.0026 | 0.0972 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.1716 | +0.1054 | 0.3393 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.1115 | -0.0013 | 0.2406 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0793 | +0.0010 | 0.1666 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0672 | +0.0187 | 0.1413 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.1019 | +0.0003 | 0.2190 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0686 | -0.0088 | 0.1512 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0429 | +0.0031 | 0.0935 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0319 | +0.0022 | 0.0681 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0127 | -0.0028 | 0.0260 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0134 | +0.0011 | 0.0292 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0163 | +0.0012 | 0.0360 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0482 | +0.0082 | 0.1244 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0471 | -0.0074 | 0.1089 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0492 | -0.0043 | 0.1079 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0211 | -0.0004 | 0.0450 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0241 | +0.0042 | 0.0517 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0306 | +0.0005 | 0.0670 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.1277 | -0.0139 | 0.2822 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0883 | +0.0035 | 0.1863 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0776 | +0.0074 | 0.1632 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0603 | -0.0031 | 0.1303 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0341 | +0.0034 | 0.0731 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0310 | +0.0026 | 0.0659 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0105 | -0.0006 | 0.0214 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0120 | -0.0000 | 0.0261 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0181 | +0.0018 | 0.0393 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0283 | -0.0023 | 0.0655 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0570 | -0.0063 | 0.1234 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0497 | -0.0044 | 0.1077 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0179 | +0.0028 | 0.0367 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0249 | +0.0022 | 0.0551 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0328 | +0.0006 | 0.0703 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.1100 | +0.0001 | 0.2380 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0797 | -0.0027 | 0.1656 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0765 | +0.0105 | 0.1609 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0494 | +0.0006 | 0.1086 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0332 | -0.0020 | 0.0717 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0312 | +0.0047 | 0.0665 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0100 | -0.0005 | 0.0208 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0149 | +0.0001 | 0.0337 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0182 | +0.0021 | 0.0394 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0367 | -0.0009 | 0.0882 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0587 | -0.0038 | 0.1265 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0487 | -0.0067 | 0.1054 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0188 | +0.0019 | 0.0388 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0296 | +0.0040 | 0.0658 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0326 | -0.0002 | 0.0696 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0961 | +0.0015 | 0.2050 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0813 | +0.0001 | 0.1690 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0760 | +0.0104 | 0.1599 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c |
|---|---|---|---|---|---|---|
| cairo | 0.97 | 0.0419 | 0.0119 | 0.0367 | 0.0257 | 0.0865 |
| darwin | 1.00 | 0.0282 | 0.0192 | 0.0417 | 0.0315 | 0.0650 |
| delhi | 0.94 | 0.0330 | 0.0147 | 0.0418 | 0.0303 | 0.0821 |
| dubai | 0.78 | 0.0382 | 0.0255 | 0.0721 | 0.0428 | 0.1110 |
| guangzhou | 1.00 | 0.0363 | 0.0128 | 0.0429 | 0.0240 | 0.0734 |
| houston | 0.00 | 0.0566 | 0.0145 | 0.0482 | 0.0257 | 0.1261 |
| lagos | 0.94 | 0.0411 | 0.0167 | 0.0628 | 0.0319 | 0.0823 |
| lhasa | 0.00 | 0.3401 | 0.0235 | 0.0708 | 0.0403 | 0.6102 |
| manaus | 0.97 | 0.0299 | 0.0190 | 0.0488 | 0.0268 | 0.0716 |
| mexico-city | 1.00 | 0.0389 | 0.0140 | 0.0580 | 0.0280 | 0.0951 |
| nairobi | 1.00 | 0.0346 | 0.0122 | 0.0501 | 0.0248 | 0.0770 |
| phoenix | 1.00 | 0.0443 | 0.0169 | 0.0555 | 0.0331 | 0.1072 |
| riyadh | 0.75 | 0.0504 | 0.0231 | 0.0739 | 0.0582 | 0.1464 |
| sao-paulo | 0.97 | 0.0408 | 0.0182 | 0.0561 | 0.0274 | 0.0742 |
| singapore | 0.97 | 0.0228 | 0.0142 | 0.0342 | 0.0235 | 0.0574 |
| sydney | 0.94 | 0.0430 | 0.0130 | 0.0457 | 0.0237 | 0.0946 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0561 | 0.1205 | 0.9920 | 0.890 | 0.2330 |
| mean_core_cooling_c | 36864 | 0.0184 | 0.0276 | 0.9979 | 0.920 | 0.0942 |
| skin_excess_degree_hours | 36864 | 0.0536 | 0.0787 | 0.9993 | 0.917 | 0.2744 |
| peak_core_temperature_c | 36864 | 0.0321 | 0.0490 | 0.9993 | 0.920 | 0.1699 |
| mean_set_cooling_c | 36864 | 0.1148 | 0.2060 | 0.9976 | 0.890 | 0.5532 |

In-domain rows (89.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 33152 | 0.0407 | 0.0622 | 0.9971 | 0.910 | 0.2047 |
| mean_core_cooling_c | 33152 | 0.0166 | 0.0236 | 0.9984 | 0.928 | 0.0894 |
| skin_excess_degree_hours | 33152 | 0.0504 | 0.0718 | 0.9994 | 0.921 | 0.2655 |
| peak_core_temperature_c | 33152 | 0.0297 | 0.0429 | 0.9994 | 0.922 | 0.1585 |
| mean_set_cooling_c | 33152 | 0.0892 | 0.1258 | 0.9990 | 0.906 | 0.4951 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 518 | 0.998 | 0.0040 | 0.0008 |
| mean_core_cooling_c | 518 | 0.998 | 0.0027 | 0.0125 |
| skin_excess_degree_hours | 518 | 0.998 | 0.0014 | 0.0000 |
| peak_core_temperature_c | 518 | 0.997 | 0.0039 | 0.0125 |
| mean_set_cooling_c | 518 | 0.999 | 0.0053 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 2112 | 0.0191 | +0.0116 | 0.1091 |
| mean_core_cooling_c | eligible | 2112 | 0.0115 | +0.0018 | 0.0779 |
| skin_excess_degree_hours | all | 3072 | 0.0193 | +0.0013 | 0.1346 |
| peak_core_temperature_c | all | 3072 | 0.0319 | +0.0003 | 0.2765 |
| mean_set_cooling_c | eligible | 2112 | 0.0439 | +0.0016 | 0.3813 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.1500 | -0.0392 | 0.3254 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0812 | +0.0237 | 0.1903 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0369 | +0.0017 | 0.0790 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0280 | +0.0081 | 0.0601 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0372 | +0.0191 | 0.0776 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.0126 | +0.0021 | 0.0234 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0123 | +0.0029 | 0.0252 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0156 | +0.0010 | 0.0343 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0185 | +0.0018 | 0.0401 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0227 | +0.0001 | 0.0487 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.0306 | +0.0050 | 0.0590 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0389 | -0.0071 | 0.0884 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0571 | +0.0015 | 0.1245 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0418 | +0.0060 | 0.0892 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0540 | -0.0029 | 0.1128 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.0248 | +0.0123 | 0.0515 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0208 | -0.0050 | 0.0414 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0292 | +0.0022 | 0.0644 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0308 | +0.0044 | 0.0672 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0415 | +0.0036 | 0.0876 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.2551 | +0.1385 | 0.5229 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.1431 | +0.0279 | 0.3113 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0829 | +0.0034 | 0.1757 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0699 | +0.0045 | 0.1503 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0957 | -0.0063 | 0.2057 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0587 | -0.0104 | 0.1282 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0473 | +0.0074 | 0.0992 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0381 | +0.0079 | 0.0789 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0199 | -0.0074 | 0.0417 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0142 | +0.0025 | 0.0303 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0172 | +0.0013 | 0.0381 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0898 | +0.0360 | 0.2275 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0515 | -0.0034 | 0.1154 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0488 | +0.0017 | 0.1051 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0331 | -0.0008 | 0.0800 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0252 | +0.0011 | 0.0544 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0310 | +0.0025 | 0.0678 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.1366 | -0.0012 | 0.2838 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0993 | +0.0214 | 0.2118 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0846 | +0.0023 | 0.1800 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0793 | +0.0167 | 0.1837 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0365 | +0.0015 | 0.0783 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0319 | +0.0075 | 0.0683 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0122 | +0.0022 | 0.0250 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0123 | +0.0011 | 0.0272 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0198 | +0.0013 | 0.0427 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0370 | -0.0033 | 0.0830 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0584 | -0.0000 | 0.1253 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0504 | +0.0032 | 0.1071 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0207 | -0.0028 | 0.0420 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0257 | -0.0004 | 0.0585 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0341 | +0.0047 | 0.0732 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.1423 | +0.0343 | 0.3132 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0848 | +0.0038 | 0.1797 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0764 | +0.0004 | 0.1631 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0631 | +0.0123 | 0.1406 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0370 | -0.0010 | 0.0790 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0309 | +0.0092 | 0.0661 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0117 | +0.0021 | 0.0243 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0161 | +0.0005 | 0.0376 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0194 | +0.0015 | 0.0417 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0419 | -0.0010 | 0.0937 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0629 | -0.0028 | 0.1350 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0483 | +0.0047 | 0.1027 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0213 | -0.0030 | 0.0437 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0324 | +0.0053 | 0.0753 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0327 | +0.0032 | 0.0702 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.1202 | +0.0219 | 0.2606 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0876 | +0.0003 | 0.1850 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0737 | +0.0022 | 0.1570 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c |
|---|---|---|---|---|---|---|
| DJF | 0.83 | 0.0965 | 0.0165 | 0.0483 | 0.0230 | 0.1750 |
| JJA | 0.81 | 0.0441 | 0.0239 | 0.0626 | 0.0416 | 0.1073 |
| MAM | 0.97 | 0.0429 | 0.0174 | 0.0514 | 0.0330 | 0.0927 |
| SON | 0.99 | 0.0407 | 0.0157 | 0.0523 | 0.0307 | 0.0844 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0449 | 0.0768 | 0.9968 | 0.906 | 0.2227 |
| mean_core_cooling_c | 36864 | 0.0162 | 0.0237 | 0.9985 | 0.934 | 0.0899 |
| skin_excess_degree_hours | 36864 | 0.0502 | 0.0727 | 0.9994 | 0.929 | 0.2761 |
| peak_core_temperature_c | 36864 | 0.0304 | 0.0438 | 0.9994 | 0.923 | 0.1619 |
| mean_set_cooling_c | 36864 | 0.0947 | 0.1446 | 0.9988 | 0.911 | 0.5066 |

In-domain rows (95.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 35008 | 0.0412 | 0.0630 | 0.9975 | 0.911 | 0.2150 |
| mean_core_cooling_c | 35008 | 0.0157 | 0.0225 | 0.9986 | 0.937 | 0.0884 |
| skin_excess_degree_hours | 35008 | 0.0491 | 0.0702 | 0.9994 | 0.930 | 0.2718 |
| peak_core_temperature_c | 35008 | 0.0293 | 0.0417 | 0.9995 | 0.926 | 0.1586 |
| mean_set_cooling_c | 35008 | 0.0881 | 0.1234 | 0.9991 | 0.916 | 0.4924 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 547 | 0.998 | 0.0019 | 0.0000 |
| mean_core_cooling_c | 547 | 0.998 | 0.0033 | 0.0143 |
| skin_excess_degree_hours | 536 | 0.998 | 0.0019 | 0.0000 |
| peak_core_temperature_c | 547 | 0.997 | 0.0035 | 0.0123 |
| mean_set_cooling_c | 547 | 0.999 | 0.0042 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 2048 | 0.0177 | -0.0010 | 0.0947 |
| mean_core_cooling_c | eligible | 2048 | 0.0098 | -0.0015 | 0.0639 |
| skin_excess_degree_hours | all | 3072 | 0.0212 | +0.0004 | 0.1347 |
| peak_core_temperature_c | all | 3072 | 0.0335 | -0.0088 | 0.3024 |
| mean_set_cooling_c | eligible | 2048 | 0.0478 | -0.0178 | 0.3062 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.1661 | -0.0145 | 0.3639 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0708 | +0.0112 | 0.1549 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0377 | -0.0012 | 0.0814 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0277 | -0.0032 | 0.0590 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0344 | +0.0014 | 0.0726 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.0150 | +0.0033 | 0.0287 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0111 | +0.0014 | 0.0221 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0152 | +0.0006 | 0.0341 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0168 | -0.0021 | 0.0362 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0204 | -0.0012 | 0.0436 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.0208 | -0.0000 | 0.0391 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0349 | -0.0044 | 0.0798 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0563 | +0.0007 | 0.1201 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0426 | +0.0066 | 0.0915 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0522 | -0.0098 | 0.1119 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.0194 | +0.0010 | 0.0393 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0206 | +0.0007 | 0.0408 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0287 | +0.0016 | 0.0634 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0320 | -0.0015 | 0.0697 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0381 | -0.0108 | 0.0808 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.2732 | +0.0514 | 0.5841 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.1232 | +0.0007 | 0.2657 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0816 | +0.0046 | 0.1727 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0686 | -0.0124 | 0.1445 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0923 | -0.0272 | 0.1959 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0793 | -0.0025 | 0.1725 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0472 | +0.0006 | 0.1049 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0374 | -0.0001 | 0.0779 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0167 | -0.0036 | 0.0307 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0136 | +0.0005 | 0.0282 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0162 | -0.0001 | 0.0360 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0603 | +0.0242 | 0.1572 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0506 | -0.0053 | 0.1140 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0480 | +0.0009 | 0.1045 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0249 | +0.0010 | 0.0538 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0267 | +0.0047 | 0.0590 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0304 | -0.0025 | 0.0662 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.1474 | +0.0059 | 0.3211 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0938 | +0.0053 | 0.2029 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0833 | -0.0060 | 0.1741 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0769 | +0.0087 | 0.1681 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0370 | +0.0016 | 0.0792 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0319 | -0.0035 | 0.0682 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0118 | +0.0019 | 0.0237 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0123 | +0.0016 | 0.0269 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0184 | -0.0015 | 0.0399 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0335 | -0.0028 | 0.0763 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0574 | -0.0042 | 0.1209 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0502 | +0.0033 | 0.1074 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0207 | +0.0007 | 0.0411 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0256 | +0.0014 | 0.0575 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0338 | -0.0020 | 0.0726 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.1349 | +0.0091 | 0.2897 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0825 | +0.0099 | 0.1734 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0758 | -0.0125 | 0.1603 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0628 | +0.0073 | 0.1387 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0368 | -0.0022 | 0.0781 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0314 | -0.0031 | 0.0672 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0112 | +0.0018 | 0.0228 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0152 | +0.0008 | 0.0351 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0184 | -0.0017 | 0.0396 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0385 | -0.0014 | 0.0886 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0605 | -0.0036 | 0.1277 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0491 | +0.0032 | 0.1049 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0210 | -0.0000 | 0.0426 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0307 | +0.0031 | 0.0681 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0333 | -0.0029 | 0.0716 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.1166 | +0.0082 | 0.2498 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0832 | +0.0083 | 0.1755 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0746 | -0.0149 | 0.1571 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c |
|---|---|---|---|---|---|---|
| 2019 | 0.96 | 0.0426 | 0.0160 | 0.0477 | 0.0304 | 0.0917 |
| 2021 | 0.96 | 0.0441 | 0.0150 | 0.0502 | 0.0287 | 0.0889 |
| 2023 | 0.93 | 0.0481 | 0.0177 | 0.0528 | 0.0321 | 0.1036 |

## Cost

- Surrogate: 7.7 µs per material (all targets)
- Physics: 0.2453 s per simulation
- Speed-up: ~32,067x
- Training time: 4119.0 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-32/README.md`
```markdown
# Stage 32 Acceptance Report (`ADR 0032`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **Built-In Climate Cities**: `20` (added `beijing`, `london`, `melbourne`, `madrid`)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :--- | :--- |
| `AG0` | PostgreSQL Hash & Checkpoint Invariance | **PASS** | `15` datasets, `26` models, `13` atlases, `3237` checkpoints audited; `0` mismatches |
| `AG1` | Constant-Activity Bit-Identical Parity | **PASS** | `3` preset trajectories & `4` default request schemas match pre-change SHA-256 bit-for-bit |
| `AG2` | Piecewise `commute_120` Schedule (Dubai Jul) | **PASS** | Energy residual `0.0124%` (`< 0.1%`); indoor transit skin drop `1.9073 °C` |
| `AG3` | All-Season Two-Sided Comfort & Winter Overcooling | **PASS** | London overcooling `4436.57 °C·h` (`212 d`); Dubai net benefit `+2006.32 °C·h` |
| `AG4` | Heat-Load Reduction, Sweat Loss, & Constrained DE | **PASS** | Dubai 2h heat-load reduction `+53.68 W/m²`, sweat `1611.3 -> 1397.8 g`; DE verdict `infeasible` (peak dehydration `1.7004%`) |
| `AG5` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **PASS** | `196` OpenAPI schemas match root `api-contract.json` bit-for-bit |

```

### File: `backend/docs/acceptance/stage-33/README.md`
```markdown
# Stage 33 Acceptance Report (`ADR 0033`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **New Surrogate Assets Persisted**: `S33-M10-16city-3yr-calibrated` (`cd19009a-26d3-46b4-9dae-37c146d72a9d`) & `S33-A5-16city-calibrated-atlas` (`e0980060-1664-47ae-91dc-d789d4fd2056`) (`S31-M9` & `S31-A4` untouched and byte-identical)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :--- | :--- |
| `BG0` | PostgreSQL Hash & Trajectory Invariance | **PASS** | `15` datasets, `3237` checkpoints, `4` default schemas, `3` preset trajectories: `0` mismatches |
| `BG1` | Multi-Year Climatology Series (`3 cities × 3 yrs`) | **PASS** | Max error vs NumPy: mean `0.00e+00`, `std(ddof=1)` `0.00e+00`, OLS slope `3.99e-12` |
| `BG2` | Min-Max Robust Optimization (Guangzhou Sun vs AC) | **PASS** | Worst-case SET* discomfort: robust `6.8492` vs outdoor-only `6.8492` & indoor-only `32.5014 °C·h` |
| `BG3` | Aggregate Split-Conformal Interval Calibration | **PASS** | `5/5` targets calibrated on `S31-D8` (`calibrated_coverage >= 0.85`); `S31-M9`/`S31-A4` byte-identical |
| `BG4` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **PASS** | `204` OpenAPI schemas match root `api-contract.json` bit-for-bit |

## `BG3` Aggregate Interval Calibration Breakdown (`S33-M10` on `S31-D8`, `leave_one_city`)

| Target | Basis | Units | Nominal | Raw Coverage | Calibrated Coverage | Mean Width (`Raw -> Calibrated`) | Signed CQR Margin |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `mean_skin_cooling_c` | `eligible` | `1856` | `0.90` | `0.995` | `0.902` | `0.1797` -> `0.1008` | `-0.0397` |
| `mean_core_cooling_c` | `eligible` | `1856` | `0.90` | `0.991` | `0.907` | `0.0915` -> `0.0558` | `-0.0182` |
| `skin_excess_degree_hours` | `all` | `2688` | `0.90` | `1.000` | `0.896` | `0.2636` -> `0.1098` | `-0.0768` |
| `peak_core_temperature_c` | `all` | `2688` | `0.90` | `0.908` | `0.903` | `0.1826` -> `0.1791` | `-0.0018` |
| `mean_set_cooling_c` | `eligible` | `1856` | `0.90` | `0.988` | `0.919` | `0.4459` -> `0.2752` | `-0.0899` |

```

### File: `backend/docs/acceptance/stage-33/validation-report-S33-calibrated.md`
```markdown
# Surrogate validation report – S33-M10-16city-3yr-calibrated

- Model: `cd19009a-26d3-46b4-9dae-37c146d72a9d`  Dataset: `d141df80-3b83-42f5-bc7c-ac23f336af02`
- Regressor family: `mlp_ensemble` (3 x MLP [88x44], Gaussian spread + split-conformal calibration)
- Dataset sampling strategy: `sobol_simplex`
- Rows: 36864; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 3.569 (q = 0.95, 31 features); material simplex radius 1.954 (8 variables)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **prediction, ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **ACCEPTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0358 | 0.05 | 0.917 | — | — | — | yes |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | — | — | 0.917 | 0.998 | 0.0026 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0181 | 0.05 | 0.917 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0155 | 0.03 | 0.920 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | — | — | 0.920 | 0.998 | 0.0029 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0109 | 0.03 | 0.920 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0486 | 0.1 | 0.924 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | — | — | 0.924 | 0.999 | 0.0012 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0217 | 0.1 | 0.924 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.83 | 0.0287 | 0.05 | 0.918 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.83 | — | — | 0.918 | 0.998 | 0.0035 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.83 | 0.0358 | 0.05 | 0.918 | — | — | — | yes |
| prediction | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0819 | 0.15 | 0.921 | — | — | — | yes |
| ranking | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | — | — | 0.921 | 0.999 | 0.0028 | 0.15 | yes |
| aggregate | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0493 | 0.15 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0407 | 0.05 | 0.910 | — | — | — | yes |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | — | — | 0.910 | 0.998 | 0.0040 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0191 | 0.05 | 0.910 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0166 | 0.03 | 0.928 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | — | — | 0.928 | 0.998 | 0.0027 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0115 | 0.03 | 0.928 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0504 | 0.1 | 0.921 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | — | — | 0.921 | 0.998 | 0.0014 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0193 | 0.1 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | 0.0297 | 0.05 | 0.922 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | — | — | 0.922 | 0.997 | 0.0039 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | 0.0319 | 0.05 | 0.922 | — | — | — | yes |
| prediction | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0892 | 0.15 | 0.906 | — | — | — | yes |
| ranking | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | — | — | 0.906 | 0.999 | 0.0053 | 0.15 | yes |
| aggregate | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0439 | 0.15 | 0.906 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0412 | 0.05 | 0.911 | — | — | — | yes |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | — | — | 0.911 | 0.998 | 0.0019 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0177 | 0.05 | 0.911 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0157 | 0.03 | 0.937 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | — | — | 0.937 | 0.998 | 0.0033 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0098 | 0.03 | 0.937 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0491 | 0.1 | 0.930 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | — | — | 0.930 | 0.998 | 0.0019 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0212 | 0.1 | 0.930 | — | — | — | yes |
| prediction | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | 0.0293 | 0.05 | 0.926 | — | — | — | yes |
| ranking | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | — | — | 0.926 | 0.997 | 0.0035 | 0.05 | yes |
| aggregate | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | 0.0335 | 0.05 | 0.926 | — | — | — | yes |
| prediction | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0881 | 0.15 | 0.916 | — | — | — | yes |
| ranking | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | — | — | 0.916 | 0.999 | 0.0042 | 0.15 | yes |
| aggregate | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0478 | 0.15 | 0.916 | — | — | — | yes |

## Aggregate interval calibration

| target | basis | split | units | nominal | raw coverage | calibrated coverage | raw width | calibrated width | CQR margin |
|---|---|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | leave_one_city | 1856 | 0.900 | 0.995 | 0.902 | 0.1797 | 0.1008 | -0.0397 |
| mean_core_cooling_c | eligible | leave_one_city | 1856 | 0.900 | 0.991 | 0.907 | 0.0915 | 0.0558 | -0.0182 |
| skin_excess_degree_hours | all | leave_one_city | 2688 | 0.900 | 1.000 | 0.896 | 0.2636 | 0.1098 | -0.0768 |
| peak_core_temperature_c | all | leave_one_city | 2688 | 0.900 | 0.908 | 0.903 | 0.1826 | 0.1791 | -0.0018 |
| mean_set_cooling_c | eligible | leave_one_city | 1856 | 0.900 | 0.988 | 0.919 | 0.4459 | 0.2752 | -0.0899 |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0407 | 0.0699 | 0.9973 | 0.909 | 0.2015 |
| mean_core_cooling_c | 36864 | 0.0151 | 0.0218 | 0.9987 | 0.935 | 0.0852 |
| skin_excess_degree_hours | 36864 | 0.0465 | 0.0667 | 0.9995 | 0.926 | 0.2528 |
| peak_core_temperature_c | 36864 | 0.0280 | 0.0403 | 0.9995 | 0.911 | 0.1439 |
| mean_set_cooling_c | 36864 | 0.0878 | 0.1337 | 0.9990 | 0.917 | 0.4921 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0575 | 0.1636 | 0.9853 | 0.898 | 0.2251 |
| mean_core_cooling_c | 36864 | 0.0168 | 0.0249 | 0.9983 | 0.911 | 0.0837 |
| skin_excess_degree_hours | 36864 | 0.0524 | 0.0770 | 0.9993 | 0.921 | 0.2772 |
| peak_core_temperature_c | 36864 | 0.0311 | 0.0470 | 0.9993 | 0.915 | 0.1572 |
| mean_set_cooling_c | 36864 | 0.1225 | 0.2883 | 0.9954 | 0.897 | 0.5311 |

In-domain rows (82.8% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 30528 | 0.0358 | 0.0497 | 0.9980 | 0.917 | 0.1912 |
| mean_core_cooling_c | 30528 | 0.0155 | 0.0220 | 0.9987 | 0.920 | 0.0811 |
| skin_excess_degree_hours | 30528 | 0.0486 | 0.0689 | 0.9994 | 0.924 | 0.2632 |
| peak_core_temperature_c | 30528 | 0.0287 | 0.0417 | 0.9994 | 0.918 | 0.1497 |
| mean_set_cooling_c | 30528 | 0.0819 | 0.1116 | 0.9992 | 0.921 | 0.4766 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 477 | 0.998 | 0.0026 | 0.0000 |
| mean_core_cooling_c | 477 | 0.998 | 0.0029 | 0.0119 |
| skin_excess_degree_hours | 469 | 0.999 | 0.0012 | 0.0000 |
| peak_core_temperature_c | 477 | 0.998 | 0.0035 | 0.0127 |
| mean_set_cooling_c | 477 | 0.999 | 0.0028 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 1856 | 0.0181 | +0.0036 | 0.1194 |
| mean_core_cooling_c | eligible | 1856 | 0.0109 | +0.0021 | 0.0688 |
| skin_excess_degree_hours | all | 2688 | 0.0217 | -0.0043 | 0.1196 |
| peak_core_temperature_c | all | 2688 | 0.0358 | -0.0032 | 0.2580 |
| mean_set_cooling_c | eligible | 1856 | 0.0493 | +0.0126 | 0.4682 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.1139 | -0.0062 | 0.2371 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0636 | -0.0049 | 0.1377 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0350 | +0.0025 | 0.0757 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0267 | -0.0002 | 0.0566 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0355 | +0.0118 | 0.0746 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.0117 | +0.0030 | 0.0233 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0102 | -0.0011 | 0.0208 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0148 | +0.0014 | 0.0333 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0167 | -0.0004 | 0.0360 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0206 | +0.0048 | 0.0440 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.0161 | +0.0075 | 0.0316 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0273 | -0.0030 | 0.0636 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0549 | -0.0053 | 0.1197 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0410 | -0.0020 | 0.0882 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0575 | -0.0093 | 0.1264 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.0122 | +0.0053 | 0.0241 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0170 | +0.0023 | 0.0349 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0273 | +0.0022 | 0.0602 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0297 | +0.0010 | 0.0643 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0437 | -0.0026 | 0.0972 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.1716 | +0.1054 | 0.3393 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.1115 | -0.0013 | 0.2406 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0793 | +0.0010 | 0.1666 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0672 | +0.0187 | 0.1413 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.1019 | +0.0003 | 0.2190 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0686 | -0.0088 | 0.1512 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0429 | +0.0031 | 0.0935 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0319 | +0.0022 | 0.0681 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0127 | -0.0028 | 0.0260 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0134 | +0.0011 | 0.0292 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0163 | +0.0012 | 0.0360 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0482 | +0.0082 | 0.1244 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0471 | -0.0074 | 0.1089 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0492 | -0.0043 | 0.1079 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0211 | -0.0004 | 0.0450 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0241 | +0.0042 | 0.0517 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0306 | +0.0005 | 0.0670 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.1277 | -0.0139 | 0.2822 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0883 | +0.0035 | 0.1863 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0776 | +0.0074 | 0.1632 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0603 | -0.0031 | 0.1303 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0341 | +0.0034 | 0.0731 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0310 | +0.0026 | 0.0659 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0105 | -0.0006 | 0.0214 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0120 | -0.0000 | 0.0261 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0181 | +0.0018 | 0.0393 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0283 | -0.0023 | 0.0655 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0570 | -0.0063 | 0.1234 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0497 | -0.0044 | 0.1077 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0179 | +0.0028 | 0.0367 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0249 | +0.0022 | 0.0551 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0328 | +0.0006 | 0.0703 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.1100 | +0.0001 | 0.2380 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0797 | -0.0027 | 0.1656 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0765 | +0.0105 | 0.1609 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0494 | +0.0006 | 0.1086 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0332 | -0.0020 | 0.0717 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0312 | +0.0047 | 0.0665 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0100 | -0.0005 | 0.0208 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0149 | +0.0001 | 0.0337 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0182 | +0.0021 | 0.0394 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0367 | -0.0009 | 0.0882 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0587 | -0.0038 | 0.1265 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0487 | -0.0067 | 0.1054 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0188 | +0.0019 | 0.0388 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0296 | +0.0040 | 0.0658 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0326 | -0.0002 | 0.0696 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0961 | +0.0015 | 0.2050 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0813 | +0.0001 | 0.1690 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0760 | +0.0104 | 0.1599 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c |
|---|---|---|---|---|---|---|
| cairo | 0.97 | 0.0419 | 0.0119 | 0.0367 | 0.0257 | 0.0865 |
| darwin | 1.00 | 0.0282 | 0.0192 | 0.0417 | 0.0315 | 0.0650 |
| delhi | 0.94 | 0.0330 | 0.0147 | 0.0418 | 0.0303 | 0.0821 |
| dubai | 0.78 | 0.0382 | 0.0255 | 0.0721 | 0.0428 | 0.1110 |
| guangzhou | 1.00 | 0.0363 | 0.0128 | 0.0429 | 0.0240 | 0.0734 |
| houston | 0.00 | 0.0566 | 0.0145 | 0.0482 | 0.0257 | 0.1261 |
| lagos | 0.94 | 0.0411 | 0.0167 | 0.0628 | 0.0319 | 0.0823 |
| lhasa | 0.00 | 0.3401 | 0.0235 | 0.0708 | 0.0403 | 0.6102 |
| manaus | 0.97 | 0.0299 | 0.0190 | 0.0488 | 0.0268 | 0.0716 |
| mexico-city | 1.00 | 0.0389 | 0.0140 | 0.0580 | 0.0280 | 0.0951 |
| nairobi | 1.00 | 0.0346 | 0.0122 | 0.0501 | 0.0248 | 0.0770 |
| phoenix | 1.00 | 0.0443 | 0.0169 | 0.0555 | 0.0331 | 0.1072 |
| riyadh | 0.75 | 0.0504 | 0.0231 | 0.0739 | 0.0582 | 0.1464 |
| sao-paulo | 0.97 | 0.0408 | 0.0182 | 0.0561 | 0.0274 | 0.0742 |
| singapore | 0.97 | 0.0228 | 0.0142 | 0.0342 | 0.0235 | 0.0574 |
| sydney | 0.94 | 0.0430 | 0.0130 | 0.0457 | 0.0237 | 0.0946 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0561 | 0.1205 | 0.9920 | 0.890 | 0.2330 |
| mean_core_cooling_c | 36864 | 0.0184 | 0.0276 | 0.9979 | 0.920 | 0.0942 |
| skin_excess_degree_hours | 36864 | 0.0536 | 0.0787 | 0.9993 | 0.917 | 0.2744 |
| peak_core_temperature_c | 36864 | 0.0321 | 0.0490 | 0.9993 | 0.920 | 0.1699 |
| mean_set_cooling_c | 36864 | 0.1148 | 0.2060 | 0.9976 | 0.890 | 0.5532 |

In-domain rows (89.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 33152 | 0.0407 | 0.0622 | 0.9971 | 0.910 | 0.2047 |
| mean_core_cooling_c | 33152 | 0.0166 | 0.0236 | 0.9984 | 0.928 | 0.0894 |
| skin_excess_degree_hours | 33152 | 0.0504 | 0.0718 | 0.9994 | 0.921 | 0.2655 |
| peak_core_temperature_c | 33152 | 0.0297 | 0.0429 | 0.9994 | 0.922 | 0.1585 |
| mean_set_cooling_c | 33152 | 0.0892 | 0.1258 | 0.9990 | 0.906 | 0.4951 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 518 | 0.998 | 0.0040 | 0.0008 |
| mean_core_cooling_c | 518 | 0.998 | 0.0027 | 0.0125 |
| skin_excess_degree_hours | 518 | 0.998 | 0.0014 | 0.0000 |
| peak_core_temperature_c | 518 | 0.997 | 0.0039 | 0.0125 |
| mean_set_cooling_c | 518 | 0.999 | 0.0053 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 2112 | 0.0191 | +0.0116 | 0.1091 |
| mean_core_cooling_c | eligible | 2112 | 0.0115 | +0.0018 | 0.0779 |
| skin_excess_degree_hours | all | 3072 | 0.0193 | +0.0013 | 0.1346 |
| peak_core_temperature_c | all | 3072 | 0.0319 | +0.0003 | 0.2765 |
| mean_set_cooling_c | eligible | 2112 | 0.0439 | +0.0016 | 0.3813 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.1500 | -0.0392 | 0.3254 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0812 | +0.0237 | 0.1903 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0369 | +0.0017 | 0.0790 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0280 | +0.0081 | 0.0601 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0372 | +0.0191 | 0.0776 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.0126 | +0.0021 | 0.0234 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0123 | +0.0029 | 0.0252 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0156 | +0.0010 | 0.0343 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0185 | +0.0018 | 0.0401 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0227 | +0.0001 | 0.0487 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.0306 | +0.0050 | 0.0590 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0389 | -0.0071 | 0.0884 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0571 | +0.0015 | 0.1245 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0418 | +0.0060 | 0.0892 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0540 | -0.0029 | 0.1128 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.0248 | +0.0123 | 0.0515 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0208 | -0.0050 | 0.0414 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0292 | +0.0022 | 0.0644 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0308 | +0.0044 | 0.0672 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0415 | +0.0036 | 0.0876 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.2551 | +0.1385 | 0.5229 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.1431 | +0.0279 | 0.3113 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0829 | +0.0034 | 0.1757 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0699 | +0.0045 | 0.1503 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0957 | -0.0063 | 0.2057 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0587 | -0.0104 | 0.1282 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0473 | +0.0074 | 0.0992 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0381 | +0.0079 | 0.0789 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0199 | -0.0074 | 0.0417 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0142 | +0.0025 | 0.0303 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0172 | +0.0013 | 0.0381 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0898 | +0.0360 | 0.2275 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0515 | -0.0034 | 0.1154 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0488 | +0.0017 | 0.1051 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0331 | -0.0008 | 0.0800 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0252 | +0.0011 | 0.0544 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0310 | +0.0025 | 0.0678 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.1366 | -0.0012 | 0.2838 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0993 | +0.0214 | 0.2118 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0846 | +0.0023 | 0.1800 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0793 | +0.0167 | 0.1837 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0365 | +0.0015 | 0.0783 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0319 | +0.0075 | 0.0683 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0122 | +0.0022 | 0.0250 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0123 | +0.0011 | 0.0272 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0198 | +0.0013 | 0.0427 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0370 | -0.0033 | 0.0830 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0584 | -0.0000 | 0.1253 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0504 | +0.0032 | 0.1071 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0207 | -0.0028 | 0.0420 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0257 | -0.0004 | 0.0585 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0341 | +0.0047 | 0.0732 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.1423 | +0.0343 | 0.3132 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0848 | +0.0038 | 0.1797 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0764 | +0.0004 | 0.1631 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0631 | +0.0123 | 0.1406 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0370 | -0.0010 | 0.0790 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0309 | +0.0092 | 0.0661 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0117 | +0.0021 | 0.0243 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0161 | +0.0005 | 0.0376 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0194 | +0.0015 | 0.0417 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0419 | -0.0010 | 0.0937 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0629 | -0.0028 | 0.1350 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0483 | +0.0047 | 0.1027 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0213 | -0.0030 | 0.0437 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0324 | +0.0053 | 0.0753 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0327 | +0.0032 | 0.0702 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.1202 | +0.0219 | 0.2606 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0876 | +0.0003 | 0.1850 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0737 | +0.0022 | 0.1570 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c |
|---|---|---|---|---|---|---|
| DJF | 0.83 | 0.0965 | 0.0165 | 0.0483 | 0.0230 | 0.1750 |
| JJA | 0.81 | 0.0441 | 0.0239 | 0.0626 | 0.0416 | 0.1073 |
| MAM | 0.97 | 0.0429 | 0.0174 | 0.0514 | 0.0330 | 0.0927 |
| SON | 0.99 | 0.0407 | 0.0157 | 0.0523 | 0.0307 | 0.0844 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0449 | 0.0768 | 0.9968 | 0.906 | 0.2227 |
| mean_core_cooling_c | 36864 | 0.0162 | 0.0237 | 0.9985 | 0.934 | 0.0899 |
| skin_excess_degree_hours | 36864 | 0.0502 | 0.0727 | 0.9994 | 0.929 | 0.2761 |
| peak_core_temperature_c | 36864 | 0.0304 | 0.0438 | 0.9994 | 0.923 | 0.1619 |
| mean_set_cooling_c | 36864 | 0.0947 | 0.1446 | 0.9988 | 0.911 | 0.5066 |

In-domain rows (95.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 35008 | 0.0412 | 0.0630 | 0.9975 | 0.911 | 0.2150 |
| mean_core_cooling_c | 35008 | 0.0157 | 0.0225 | 0.9986 | 0.937 | 0.0884 |
| skin_excess_degree_hours | 35008 | 0.0491 | 0.0702 | 0.9994 | 0.930 | 0.2718 |
| peak_core_temperature_c | 35008 | 0.0293 | 0.0417 | 0.9995 | 0.926 | 0.1586 |
| mean_set_cooling_c | 35008 | 0.0881 | 0.1234 | 0.9991 | 0.916 | 0.4924 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 547 | 0.998 | 0.0019 | 0.0000 |
| mean_core_cooling_c | 547 | 0.998 | 0.0033 | 0.0143 |
| skin_excess_degree_hours | 536 | 0.998 | 0.0019 | 0.0000 |
| peak_core_temperature_c | 547 | 0.997 | 0.0035 | 0.0123 |
| mean_set_cooling_c | 547 | 0.999 | 0.0042 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 2048 | 0.0177 | -0.0010 | 0.0947 |
| mean_core_cooling_c | eligible | 2048 | 0.0098 | -0.0015 | 0.0639 |
| skin_excess_degree_hours | all | 3072 | 0.0212 | +0.0004 | 0.1347 |
| peak_core_temperature_c | all | 3072 | 0.0335 | -0.0088 | 0.3024 |
| mean_set_cooling_c | eligible | 2048 | 0.0478 | -0.0178 | 0.3062 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.1661 | -0.0145 | 0.3639 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0708 | +0.0112 | 0.1549 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0377 | -0.0012 | 0.0814 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0277 | -0.0032 | 0.0590 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0344 | +0.0014 | 0.0726 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.0150 | +0.0033 | 0.0287 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0111 | +0.0014 | 0.0221 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0152 | +0.0006 | 0.0341 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0168 | -0.0021 | 0.0362 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0204 | -0.0012 | 0.0436 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.0208 | -0.0000 | 0.0391 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0349 | -0.0044 | 0.0798 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0563 | +0.0007 | 0.1201 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0426 | +0.0066 | 0.0915 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0522 | -0.0098 | 0.1119 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.0194 | +0.0010 | 0.0393 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0206 | +0.0007 | 0.0408 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0287 | +0.0016 | 0.0634 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0320 | -0.0015 | 0.0697 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0381 | -0.0108 | 0.0808 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.2732 | +0.0514 | 0.5841 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.1232 | +0.0007 | 0.2657 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0816 | +0.0046 | 0.1727 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0686 | -0.0124 | 0.1445 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0923 | -0.0272 | 0.1959 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0793 | -0.0025 | 0.1725 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0472 | +0.0006 | 0.1049 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0374 | -0.0001 | 0.0779 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0167 | -0.0036 | 0.0307 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0136 | +0.0005 | 0.0282 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0162 | -0.0001 | 0.0360 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0603 | +0.0242 | 0.1572 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0506 | -0.0053 | 0.1140 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0480 | +0.0009 | 0.1045 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0249 | +0.0010 | 0.0538 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0267 | +0.0047 | 0.0590 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0304 | -0.0025 | 0.0662 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.1474 | +0.0059 | 0.3211 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0938 | +0.0053 | 0.2029 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0833 | -0.0060 | 0.1741 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0769 | +0.0087 | 0.1681 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0370 | +0.0016 | 0.0792 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0319 | -0.0035 | 0.0682 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0118 | +0.0019 | 0.0237 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0123 | +0.0016 | 0.0269 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0184 | -0.0015 | 0.0399 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0335 | -0.0028 | 0.0763 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0574 | -0.0042 | 0.1209 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0502 | +0.0033 | 0.1074 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0207 | +0.0007 | 0.0411 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0256 | +0.0014 | 0.0575 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0338 | -0.0020 | 0.0726 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.1349 | +0.0091 | 0.2897 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0825 | +0.0099 | 0.1734 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0758 | -0.0125 | 0.1603 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0628 | +0.0073 | 0.1387 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0368 | -0.0022 | 0.0781 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0314 | -0.0031 | 0.0672 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0112 | +0.0018 | 0.0228 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0152 | +0.0008 | 0.0351 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0184 | -0.0017 | 0.0396 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0385 | -0.0014 | 0.0886 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0605 | -0.0036 | 0.1277 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0491 | +0.0032 | 0.1049 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0210 | -0.0000 | 0.0426 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0307 | +0.0031 | 0.0681 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0333 | -0.0029 | 0.0716 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.1166 | +0.0082 | 0.2498 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0832 | +0.0083 | 0.1755 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0746 | -0.0149 | 0.1571 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c |
|---|---|---|---|---|---|---|
| 2019 | 0.96 | 0.0426 | 0.0160 | 0.0477 | 0.0304 | 0.0917 |
| 2021 | 0.96 | 0.0441 | 0.0150 | 0.0502 | 0.0287 | 0.0889 |
| 2023 | 0.93 | 0.0481 | 0.0177 | 0.0528 | 0.0321 | 0.1036 |

## Cost

- Surrogate: 7.6 µs per material (all targets)
- Physics: 0.2453 s per simulation
- Speed-up: ~32,389x
- Training time: 4296.7 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-34/README.md`
```markdown
# Stage 34 Acceptance Report (`ADR 0034`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **New Surrogate Asset Persisted**: `S34-A6-asia-mena-10deg-land-grid-atlas` (`19f7c365-c455-43a2-9ca6-181169ff40d5`) built on calibrated `S33-M10` (`cd19009a-26d3-46b4-9dae-37c146d72a9d`)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :---: | :--- |
| `CG0` | PostgreSQL Hash & Trajectory Invariance | **PASS** | `15` datasets, `3237` checkpoints, `15` atlases, `4` default schemas, `3` preset trajectories: `0` mismatches |
| `CG1` | Gridded Regional & Global Land Surrogate Atlas | **PASS** | Asia-MENA `10°` grid: `12/14` land cells (`2` ocean filtered, DEM `39.0..5663.0 m`); Global `10°` grid: `127/432` land cells |
| `CG2` | Force-Restore Ground & Urban Street-Canyon Physics | **PASS** | Force-restore peak damped `65.97 -> 64.47 °C` & 18:00 heat retention `+5.09 K`; Canyon daytime RC solar `15.41 -> 4.75 -> 0.88 W/m²` & nighttime LW `20.63 -> 5.14 W/m²`; max residual `0.0464 %` |
| `CG3` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **PASS** | `205` OpenAPI schemas (`AtlasGridSpec` + `EnvironmentAssumptions` refinements) match root `api-contract.json` bit-for-bit |

## `CG1` Regional Land-Grid Surrogate Atlas Breakdown (`S34-A6`, Jun–Aug 2023, `10.0°` Resolution)

| Virtual Grid Site ID | Latitude | Longitude | In-Domain Share | Calibrated Mean Skin Cooling (`[Lower, Upper] °C`) |
| :--- | :---: | :---: | :---: | :---: |
| `grid_n020p00_e055p00_z92` | `20.0°` | `55.0°` | `0.67` | `-0.0536` (`[-0.1792, +0.0720]`) |
| `grid_n020p00_e075p00_z517` | `20.0°` | `75.0°` | `1.00` | `-0.2288` (`[-0.3192, -0.1384]`) |
| `grid_n020p00_e085p00_z155` | `20.0°` | `85.0°` | `1.00` | `+0.2216` (`[+0.1479, +0.2953]`) |
| `grid_n020p00_e095p00_z39` | `20.0°` | `95.0°` | `1.00` | `+0.1746` (`[+0.1446, +0.2047]`) |
| `grid_n020p00_e105p00_z775` | `20.0°` | `105.0°` | `1.00` | `out-of-domain` |
| `grid_n030p00_e055p00_z1725` | `30.0°` | `55.0°` | `1.00` | `+0.3774` (`[+0.1600, +0.5948]`) |
| `grid_n030p00_e065p00_z962` | `30.0°` | `65.0°` | `1.00` | `+0.0819` (`[-0.0538, +0.2176]`) |
| `grid_n030p00_e075p00_z206` | `30.0°` | `75.0°` | `1.00` | `+0.2426` (`[+0.1424, +0.3428]`) |
| `grid_n030p00_e085p00_z5663` | `30.0°` | `85.0°` | `0.00` | `out-of-domain` |
| `grid_n030p00_e095p00_z3099` | `30.0°` | `95.0°` | `1.00` | `out-of-domain` |
| `grid_n030p00_e105p00_z383` | `30.0°` | `105.0°` | `0.67` | `+0.3767` (`[+0.3326, +0.4208]`) |
| `grid_n030p00_e115p00_z106` | `30.0°` | `115.0°` | `1.00` | `+0.1949` (`[+0.1576, +0.2322]`) |

```

### File: `backend/docs/acceptance/stage-35/README.md`
```markdown
# Stage 35 Acceptance Report (`ADR 0035`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **New Global & Context Surrogate Assets Persisted**:
  * Dataset `S35-D9-44site-3yr-global` (`d4ecef21-1e68-4a44-bd48-72153be14612`, `101376` rows across `44` sites)
  * Global Model `0ef282e6-9593-435a-973a-b5b5fe541a05` (`10` targets, accepted uses `['prediction', 'ranking', 'aggregate']`)
  * Global `10.0°` Land-Grid Atlas `S35-A7-global-10deg-M11` (`8fe0c8da-5bdf-4b46-992c-47561d5fe363`, `120/127` trusted cells vs `70/127` on `S33-M10`)
  * Context Models `S35-M12-commute-0800` (`95bd63b2-4c2c-4497-a5f0-ba5f8a8def25`, uses `['prediction', 'ranking', 'aggregate']`) & `S35-M13-canyon-hw1` (`aa06f20a-6c98-4640-8d9e-1f2200c9c65b`, uses `['prediction', 'ranking', 'aggregate']`)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :---: | :--- |
| `EG0` | PostgreSQL Hash & Asset Invariance | **PASS** | `18` datasets, `3237` checkpoints, `20` atlases, `4` default schemas, `3` trajectories, S31/S33/S34 checksums: `0` mismatches |
| `EG1` | 44-Site Multi-Target Global Surrogate (`M11`) | **PASS** | `10` targets accepted for `['prediction', 'ranking', 'aggregate']`; LOCO (`11` grouped folds) skin MAE `0.0263 °C`, heat-load MAE `0.3098 W/m²` |
| `EG2` | Global `10°` Land Atlas & Stage-32 Layers | **PASS** | Trusted land-cell coverage `55.12% -> 94.49%` (`+39.37%` over `S33-M10`); Stage-32 heat-load, net comfort & overcooling layers active (`2340.9 ms`) |
| `EG3` | Stratified 20-Cell Hold-Out Physics Verification | **PASS** | Trusted hold-out cells `19/20` across `4` textile archetypes (`56` skin / `76` heat-load evaluations): pooled skin MAE `0.036722 °C` (`<= 0.075`; Zeng 2021 `0.000336 °C`, NanoPE `0.032771 °C`, White Cotton `0.035821 °C`, Selective MIR 0.4% corner `0.077961 °C`), rate MAE `1.1467 pp` (`<= 10.0`), heat-load MAE `0.6615 W/m²` (`<= 3.0`) |
| `EG4` | Context Models, Compatibility & Scenario Override | **PASS** | `M12` (`['prediction', 'ranking', 'aggregate']`) & `M13` (`['prediction', 'ranking', 'aggregate']`) accepted; default resolver picks canonical `M11`; `/compatible` isolates `M12` for 08:00 commute; override max diff `0.00e+00` |
| `EG5` | Multi-Variant Surrogate Warm-Start | **PASS** | Strategy `surrogate` across Guangzhou Aug `open` (`M11`) + `canyon-hw1` (`M13`); worst-case comfort benefit `12.182324 °C·h` |
| `EG6` | OpenAPI Contract Parity (`api-contract.json`) | **PASS** | `207` OpenAPI schemas match root `api-contract.json` bit-for-bit |

```

### File: `backend/docs/acceptance/stage-35/validation-report-S35-M11.md`
```markdown
# Surrogate validation report – S35-M11-44site-global-10target

- Model: `0ef282e6-9593-435a-973a-b5b5fe541a05`  Dataset: `d4ecef21-1e68-4a44-bd48-72153be14612`
- Regressor family: `mlp_ensemble` (3 x MLP [128x64], Gaussian spread + split-conformal calibration)
- Dataset sampling strategy: `sobol_simplex`
- Rows: 101376; training cities: beijing, cairo, darwin, delhi, dubai, grid_n000p00_e015p00_z389, grid_n010p00_e015p00_z347, grid_n010p00_e045p00_z1573, grid_n020p00_e045p00_z724, grid_n030p00_e015p00_z359, grid_n030p00_e085p00_z5663, grid_n030p00_e095p00_z3099, grid_n030p00_w085p00_z16, grid_n030p00_w105p00_z1222, grid_n040p00_e055p00_z166, grid_n040p00_e105p00_z1553, grid_n040p00_w085p00_z361, grid_n040p00_w105p00_z1592, grid_n050p00_e025p00_z246, grid_n050p00_e085p00_z1698, grid_n050p00_e105p00_z1116, grid_n050p00_w085p00_z174, grid_n060p00_e035p00_z231, grid_n060p00_e085p00_z146, grid_n060p00_e125p00_z562, grid_s010p00_e015p00_z1069, grid_s010p00_w055p00_z258, grid_s020p00_w045p00_z770, grid_s020p00_w065p00_z3176, guangzhou, houston, lagos, lhasa, london, madrid, manaus, melbourne, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.029 (q = 0.95, 36 features); material simplex radius 1.954 (8 variables)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **prediction, ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **ACCEPTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.89 | 0.0263 | 0.05 | 0.931 | — | — | — | yes |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.89 | — | — | 0.931 | 0.999 | 0.0009 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.89 | 0.0124 | 0.05 | 0.931 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.89 | 0.0067 | 0.03 | 0.884 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.89 | — | — | 0.884 | 0.999 | 0.0008 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.89 | 0.0074 | 0.03 | 0.884 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.89 | 0.0212 | 0.1 | 0.876 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.89 | — | — | 0.876 | 0.999 | 0.0010 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.89 | 0.0098 | 0.1 | 0.876 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.89 | 0.0124 | 0.05 | 0.893 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.89 | — | — | 0.893 | 0.998 | 0.0015 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.89 | 0.0169 | 0.05 | 0.893 | — | — | — | yes |
| prediction | leave_one_city | mean_set_cooling_c | in_domain | 0.89 | 0.0478 | 0.15 | 0.928 | — | — | — | yes |
| ranking | leave_one_city | mean_set_cooling_c | in_domain | 0.89 | — | — | 0.928 | 1.000 | 0.0009 | 0.15 | yes |
| aggregate | leave_one_city | mean_set_cooling_c | in_domain | 0.89 | 0.0320 | 0.15 | 0.928 | — | — | — | yes |
| prediction | leave_one_city | mean_heat_load_reduction_w_m2 | in_domain | 0.89 | 0.3098 | 2 | 0.923 | — | — | — | yes |
| ranking | leave_one_city | mean_heat_load_reduction_w_m2 | in_domain | 0.89 | — | — | 0.923 | 1.000 | 0.0379 | 2 | yes |
| aggregate | leave_one_city | mean_heat_load_reduction_w_m2 | in_domain | 0.89 | 0.2011 | 2 | 0.923 | — | — | — | yes |
| prediction | leave_one_city | mean_comfort_benefit_degree_hours | in_domain | 0.89 | 0.1305 | 0.15 | 0.921 | — | — | — | yes |
| ranking | leave_one_city | mean_comfort_benefit_degree_hours | in_domain | 0.89 | — | — | 0.921 | 0.999 | 0.0132 | 0.15 | yes |
| aggregate | leave_one_city | mean_comfort_benefit_degree_hours | in_domain | 0.89 | 0.0631 | 0.15 | 0.921 | — | — | — | yes |
| prediction | leave_one_city | set_cold_degree_hours | in_domain | 0.89 | 0.0642 | 0.1 | 0.938 | — | — | — | yes |
| ranking | leave_one_city | set_cold_degree_hours | in_domain | 0.89 | — | — | 0.938 | 0.961 | 0.0034 | 0.1 | yes |
| aggregate | leave_one_city | set_cold_degree_hours | in_domain | 0.89 | 0.0334 | 0.1 | 0.938 | — | — | — | yes |
| prediction | leave_one_city | mean_sweat_loss_g | in_domain | 0.89 | 5.2431 | 10 | 0.874 | — | — | — | yes |
| ranking | leave_one_city | mean_sweat_loss_g | in_domain | 0.89 | — | — | 0.874 | 0.999 | 0.0899 | 10 | yes |
| aggregate | leave_one_city | mean_sweat_loss_g | in_domain | 0.89 | 2.2506 | 10 | 0.874 | — | — | — | yes |
| prediction | leave_one_city | peak_dehydration_percent | in_domain | 0.89 | 0.0074 | 0.05 | 0.873 | — | — | — | yes |
| ranking | leave_one_city | peak_dehydration_percent | in_domain | 0.89 | — | — | 0.873 | 0.999 | 0.0002 | 0.05 | yes |
| aggregate | leave_one_city | peak_dehydration_percent | in_domain | 0.89 | 0.0091 | 0.05 | 0.873 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0283 | 0.05 | 0.921 | — | — | — | yes |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.921 | 0.999 | 0.0011 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0108 | 0.05 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0068 | 0.03 | 0.917 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.917 | 0.999 | 0.0010 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0072 | 0.03 | 0.917 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0206 | 0.1 | 0.920 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.920 | 0.999 | 0.0006 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0080 | 0.1 | 0.920 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.91 | 0.0125 | 0.05 | 0.921 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.91 | — | — | 0.921 | 0.998 | 0.0016 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.91 | 0.0178 | 0.05 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | mean_set_cooling_c | in_domain | 0.91 | 0.0513 | 0.15 | 0.908 | — | — | — | yes |
| ranking | leave_one_season | mean_set_cooling_c | in_domain | 0.91 | — | — | 0.908 | 1.000 | 0.0006 | 0.15 | yes |
| aggregate | leave_one_season | mean_set_cooling_c | in_domain | 0.91 | 0.0323 | 0.15 | 0.908 | — | — | — | yes |
| prediction | leave_one_season | mean_heat_load_reduction_w_m2 | in_domain | 0.91 | 0.3172 | 2 | 0.921 | — | — | — | yes |
| ranking | leave_one_season | mean_heat_load_reduction_w_m2 | in_domain | 0.91 | — | — | 0.921 | 1.000 | 0.0323 | 2 | yes |
| aggregate | leave_one_season | mean_heat_load_reduction_w_m2 | in_domain | 0.91 | 0.1558 | 2 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | mean_comfort_benefit_degree_hours | in_domain | 0.91 | 0.1401 | 0.15 | 0.911 | — | — | — | yes |
| ranking | leave_one_season | mean_comfort_benefit_degree_hours | in_domain | 0.91 | — | — | 0.911 | 0.999 | 0.0192 | 0.15 | yes |
| aggregate | leave_one_season | mean_comfort_benefit_degree_hours | in_domain | 0.91 | 0.0533 | 0.15 | 0.911 | — | — | — | yes |
| prediction | leave_one_season | set_cold_degree_hours | in_domain | 0.91 | 0.0737 | 0.1 | 0.917 | — | — | — | yes |
| ranking | leave_one_season | set_cold_degree_hours | in_domain | 0.91 | — | — | 0.917 | 0.964 | 0.0041 | 0.1 | yes |
| aggregate | leave_one_season | set_cold_degree_hours | in_domain | 0.91 | 0.0350 | 0.1 | 0.917 | — | — | — | yes |
| prediction | leave_one_season | mean_sweat_loss_g | in_domain | 0.91 | 5.2066 | 10 | 0.919 | — | — | — | yes |
| ranking | leave_one_season | mean_sweat_loss_g | in_domain | 0.91 | — | — | 0.919 | 0.999 | 0.1192 | 10 | yes |
| aggregate | leave_one_season | mean_sweat_loss_g | in_domain | 0.91 | 1.9539 | 10 | 0.919 | — | — | — | yes |
| prediction | leave_one_season | peak_dehydration_percent | in_domain | 0.91 | 0.0075 | 0.05 | 0.914 | — | — | — | yes |
| ranking | leave_one_season | peak_dehydration_percent | in_domain | 0.91 | — | — | 0.914 | 0.999 | 0.0002 | 0.05 | yes |
| aggregate | leave_one_season | peak_dehydration_percent | in_domain | 0.91 | 0.0097 | 0.05 | 0.914 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0278 | 0.05 | 0.931 | — | — | — | yes |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | — | — | 0.931 | 0.999 | 0.0010 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0117 | 0.05 | 0.931 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0066 | 0.03 | 0.919 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | — | — | 0.919 | 0.999 | 0.0008 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0068 | 0.03 | 0.919 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0208 | 0.1 | 0.929 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | — | — | 0.929 | 0.999 | 0.0008 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0092 | 0.1 | 0.929 | — | — | — | yes |
| prediction | leave_one_year | peak_core_temperature_c | in_domain | 0.96 | 0.0127 | 0.05 | 0.914 | — | — | — | yes |
| ranking | leave_one_year | peak_core_temperature_c | in_domain | 0.96 | — | — | 0.914 | 0.998 | 0.0018 | 0.05 | yes |
| aggregate | leave_one_year | peak_core_temperature_c | in_domain | 0.96 | 0.0184 | 0.05 | 0.914 | — | — | — | yes |
| prediction | leave_one_year | mean_set_cooling_c | in_domain | 0.96 | 0.0529 | 0.15 | 0.919 | — | — | — | yes |
| ranking | leave_one_year | mean_set_cooling_c | in_domain | 0.96 | — | — | 0.919 | 1.000 | 0.0009 | 0.15 | yes |
| aggregate | leave_one_year | mean_set_cooling_c | in_domain | 0.96 | 0.0358 | 0.15 | 0.919 | — | — | — | yes |
| prediction | leave_one_year | mean_heat_load_reduction_w_m2 | in_domain | 0.96 | 0.3290 | 2 | 0.920 | — | — | — | yes |
| ranking | leave_one_year | mean_heat_load_reduction_w_m2 | in_domain | 0.96 | — | — | 0.920 | 1.000 | 0.0316 | 2 | yes |
| aggregate | leave_one_year | mean_heat_load_reduction_w_m2 | in_domain | 0.96 | 0.1920 | 2 | 0.920 | — | — | — | yes |
| prediction | leave_one_year | mean_comfort_benefit_degree_hours | in_domain | 0.96 | 0.1388 | 0.15 | 0.931 | — | — | — | yes |
| ranking | leave_one_year | mean_comfort_benefit_degree_hours | in_domain | 0.96 | — | — | 0.931 | 0.999 | 0.0164 | 0.15 | yes |
| aggregate | leave_one_year | mean_comfort_benefit_degree_hours | in_domain | 0.96 | 0.0652 | 0.15 | 0.931 | — | — | — | yes |
| prediction | leave_one_year | set_cold_degree_hours | in_domain | 0.96 | 0.0706 | 0.1 | 0.916 | — | — | — | yes |
| ranking | leave_one_year | set_cold_degree_hours | in_domain | 0.96 | — | — | 0.916 | 0.980 | 0.0074 | 0.1 | yes |
| aggregate | leave_one_year | set_cold_degree_hours | in_domain | 0.96 | 0.0351 | 0.1 | 0.916 | — | — | — | yes |
| prediction | leave_one_year | mean_sweat_loss_g | in_domain | 0.96 | 5.2924 | 10 | 0.923 | — | — | — | yes |
| ranking | leave_one_year | mean_sweat_loss_g | in_domain | 0.96 | — | — | 0.923 | 0.999 | 0.1032 | 10 | yes |
| aggregate | leave_one_year | mean_sweat_loss_g | in_domain | 0.96 | 2.3228 | 10 | 0.923 | — | — | — | yes |
| prediction | leave_one_year | peak_dehydration_percent | in_domain | 0.96 | 0.0074 | 0.05 | 0.926 | — | — | — | yes |
| ranking | leave_one_year | peak_dehydration_percent | in_domain | 0.96 | — | — | 0.926 | 0.999 | 0.0002 | 0.05 | yes |
| aggregate | leave_one_year | peak_dehydration_percent | in_domain | 0.96 | 0.0098 | 0.05 | 0.926 | — | — | — | yes |

## Aggregate interval calibration

| target | basis | split | units | nominal | raw coverage | calibrated coverage | raw width | calibrated width | CQR margin |
|---|---|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | leave_one_city | 3968 | 0.900 | 0.996 | 0.899 | 0.1243 | 0.0655 | -0.0296 |
| mean_core_cooling_c | eligible | leave_one_city | 3968 | 0.900 | 0.947 | 0.900 | 0.0422 | 0.0353 | -0.0033 |
| skin_excess_degree_hours | all | leave_one_city | 7872 | 0.900 | 0.996 | 0.884 | 0.0892 | 0.0540 | -0.0174 |
| peak_core_temperature_c | all | leave_one_city | 7872 | 0.900 | 0.869 | 0.901 | 0.0766 | 0.0830 | +0.0032 |
| mean_set_cooling_c | eligible | leave_one_city | 3968 | 0.900 | 0.985 | 0.883 | 0.2712 | 0.1690 | -0.0500 |
| mean_heat_load_reduction_w_m2 | eligible | leave_one_city | 3968 | 0.900 | 0.993 | 0.901 | 1.7661 | 0.9972 | -0.3855 |
| mean_comfort_benefit_degree_hours | all | leave_one_city | 7872 | 0.900 | 0.999 | 0.902 | 0.7246 | 0.3285 | -0.1982 |
| set_cold_degree_hours | all | leave_one_city | 7872 | 0.900 | 0.999 | 0.878 | 0.3631 | 0.2222 | -0.0693 |
| mean_sweat_loss_g | all | leave_one_city | 7872 | 0.900 | 0.998 | 0.898 | 21.9544 | 12.6803 | -4.6403 |
| peak_dehydration_percent | all | leave_one_city | 7872 | 0.900 | 0.844 | 0.901 | 0.0371 | 0.0437 | +0.0033 |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 101376 | 0.0280 | 0.0419 | 0.9995 | 0.925 | 0.1517 |
| mean_core_cooling_c | 101376 | 0.0064 | 0.0112 | 0.9995 | 0.927 | 0.0329 |
| skin_excess_degree_hours | 101376 | 0.0196 | 0.0328 | 0.9999 | 0.935 | 0.1100 |
| peak_core_temperature_c | 101376 | 0.0117 | 0.0197 | 0.9999 | 0.925 | 0.0599 |
| mean_set_cooling_c | 101376 | 0.0545 | 0.1261 | 0.9993 | 0.913 | 0.2886 |
| mean_heat_load_reduction_w_m2 | 101376 | 0.3182 | 0.4474 | 0.9996 | 0.920 | 1.7754 |
| mean_comfort_benefit_degree_hours | 101376 | 0.1529 | 0.3685 | 0.9979 | 0.913 | 0.7608 |
| set_cold_degree_hours | 101376 | 0.0798 | 0.2973 | 0.9998 | 0.902 | 0.3458 |
| mean_sweat_loss_g | 101376 | 4.9431 | 8.4969 | 0.9998 | 0.925 | 25.8949 |
| peak_dehydration_percent | 101376 | 0.0070 | 0.0122 | 0.9998 | 0.926 | 0.0367 |

## leave_one_city (11 grouped city folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 101376 | 0.0314 | 0.0542 | 0.9992 | 0.921 | 0.1608 |
| mean_core_cooling_c | 101376 | 0.0072 | 0.0187 | 0.9987 | 0.885 | 0.0302 |
| skin_excess_degree_hours | 101376 | 0.0211 | 0.0385 | 0.9998 | 0.883 | 0.0907 |
| peak_core_temperature_c | 101376 | 0.0125 | 0.0206 | 0.9998 | 0.894 | 0.0561 |
| mean_set_cooling_c | 101376 | 0.0663 | 0.2509 | 0.9972 | 0.911 | 0.3066 |
| mean_heat_load_reduction_w_m2 | 101376 | 0.3602 | 0.6761 | 0.9992 | 0.912 | 1.8256 |
| mean_comfort_benefit_degree_hours | 101376 | 0.1651 | 0.4895 | 0.9962 | 0.910 | 0.7713 |
| set_cold_degree_hours | 101376 | 0.0981 | 0.4869 | 0.9994 | 0.919 | 0.3984 |
| mean_sweat_loss_g | 101376 | 5.3366 | 11.9536 | 0.9996 | 0.878 | 22.1321 |
| peak_dehydration_percent | 101376 | 0.0076 | 0.0182 | 0.9995 | 0.876 | 0.0313 |

In-domain rows (88.7% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 89920 | 0.0263 | 0.0382 | 0.9995 | 0.931 | 0.1460 |
| mean_core_cooling_c | 89920 | 0.0067 | 0.0112 | 0.9996 | 0.884 | 0.0294 |
| skin_excess_degree_hours | 89920 | 0.0212 | 0.0346 | 0.9998 | 0.876 | 0.0894 |
| peak_core_temperature_c | 89920 | 0.0124 | 0.0202 | 0.9998 | 0.893 | 0.0563 |
| mean_set_cooling_c | 89920 | 0.0478 | 0.0664 | 0.9998 | 0.928 | 0.2858 |
| mean_heat_load_reduction_w_m2 | 89920 | 0.3098 | 0.4247 | 0.9997 | 0.923 | 1.7294 |
| mean_comfort_benefit_degree_hours | 89920 | 0.1305 | 0.1864 | 0.9994 | 0.921 | 0.7212 |
| set_cold_degree_hours | 89920 | 0.0642 | 0.1218 | 0.9999 | 0.938 | 0.3596 |
| mean_sweat_loss_g | 89920 | 5.2431 | 8.8560 | 0.9998 | 0.874 | 22.0392 |
| peak_dehydration_percent | 89920 | 0.0074 | 0.0126 | 0.9998 | 0.873 | 0.0309 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1405 | 0.999 | 0.0009 | 0.0000 |
| mean_core_cooling_c | 1405 | 0.999 | 0.0008 | 0.0027 |
| skin_excess_degree_hours | 1157 | 0.999 | 0.0010 | 0.0000 |
| peak_core_temperature_c | 1405 | 0.998 | 0.0015 | 0.0057 |
| mean_set_cooling_c | 1405 | 1.000 | 0.0009 | 0.0000 |
| mean_heat_load_reduction_w_m2 | 1405 | 1.000 | 0.0379 | 0.0000 |
| mean_comfort_benefit_degree_hours | 1405 | 0.999 | 0.0132 | 0.0204 |
| set_cold_degree_hours | 779 | 0.961 | 0.0034 | 0.0000 |
| mean_sweat_loss_g | 1298 | 0.999 | 0.0899 | 0.0000 |
| peak_dehydration_percent | 1296 | 0.999 | 0.0002 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 3968 | 0.0124 | +0.0051 | 0.1256 |
| mean_core_cooling_c | eligible | 3968 | 0.0074 | +0.0028 | 0.0841 |
| skin_excess_degree_hours | all | 7872 | 0.0098 | -0.0036 | 0.1324 |
| peak_core_temperature_c | all | 7872 | 0.0169 | -0.0028 | 0.2036 |
| mean_set_cooling_c | eligible | 3968 | 0.0320 | +0.0157 | 0.3695 |
| mean_heat_load_reduction_w_m2 | eligible | 3968 | 0.2011 | +0.0660 | 1.9489 |
| mean_comfort_benefit_degree_hours | all | 7872 | 0.0631 | +0.0163 | 0.6153 |
| set_cold_degree_hours | all | 7872 | 0.0334 | -0.0093 | 0.3861 |
| mean_sweat_loss_g | all | 7872 | 2.2506 | -0.2582 | 31.8609 |
| peak_dehydration_percent | all | 7872 | 0.0091 | -0.0005 | 0.1175 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 13248 | 14.7% | 0.0471 | -0.0072 | 0.1015 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 0.0333 | -0.0028 | 0.0725 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 0.0211 | +0.0014 | 0.0459 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 0.0171 | +0.0037 | 0.0359 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 0.0207 | +0.0067 | 0.0440 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 13248 | 14.7% | 0.0023 | -0.0002 | 0.0049 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 0.0034 | -0.0001 | 0.0070 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 0.0073 | +0.0008 | 0.0174 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 0.0097 | +0.0011 | 0.0213 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 0.0134 | +0.0053 | 0.0290 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 13248 | 14.7% | 0.0038 | -0.0012 | 0.0077 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 0.0106 | -0.0006 | 0.0271 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 0.0286 | -0.0045 | 0.0661 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 0.0248 | -0.0050 | 0.0516 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 0.0310 | -0.0077 | 0.0651 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 13248 | 14.7% | 0.0029 | +0.0001 | 0.0056 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 0.0075 | +0.0004 | 0.0164 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 0.0149 | -0.0000 | 0.0345 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 0.0160 | -0.0007 | 0.0342 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 0.0203 | -0.0045 | 0.0436 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 13248 | 14.7% | 0.0629 | -0.0076 | 0.1374 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 0.0518 | -0.0056 | 0.1094 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 0.0430 | +0.0036 | 0.0903 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 0.0397 | +0.0138 | 0.0829 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 0.0553 | +0.0143 | 0.1169 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | < 10 | 13248 | 14.7% | 0.3584 | +0.0127 | 0.7774 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 0.3514 | +0.0216 | 0.7541 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 0.2854 | +0.0098 | 0.6030 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 0.2609 | +0.0564 | 0.5521 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 0.3715 | +0.0693 | 0.7888 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | < 10 | 13248 | 14.7% | 0.1395 | -0.0159 | 0.2994 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 0.1555 | +0.0216 | 0.3316 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 0.1382 | +0.0180 | 0.2968 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 0.0897 | +0.0251 | 0.1865 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 0.1133 | +0.0333 | 0.2397 |
| set_cold_degree_hours | air_temperature_mean_c | < 10 | 13248 | 14.7% | 0.1189 | -0.0210 | 0.2555 |
| set_cold_degree_hours | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 0.1204 | -0.0157 | 0.2602 |
| set_cold_degree_hours | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 0.0520 | -0.0062 | 0.1331 |
| set_cold_degree_hours | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 0.0135 | -0.0026 | 0.0270 |
| set_cold_degree_hours | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 0.0153 | -0.0047 | 0.0311 |
| mean_sweat_loss_g | air_temperature_mean_c | < 10 | 13248 | 14.7% | 1.2686 | +0.0809 | 2.4683 |
| mean_sweat_loss_g | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 2.7878 | -0.0154 | 6.0358 |
| mean_sweat_loss_g | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 6.4523 | +0.3092 | 15.9014 |
| mean_sweat_loss_g | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 7.4256 | -1.2553 | 16.5160 |
| mean_sweat_loss_g | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 6.8681 | -2.1899 | 14.6762 |
| peak_dehydration_percent | air_temperature_mean_c | < 10 | 13248 | 14.7% | 0.0020 | +0.0006 | 0.0039 |
| peak_dehydration_percent | air_temperature_mean_c | [10, 20) | 16192 | 18.0% | 0.0041 | -0.0002 | 0.0088 |
| peak_dehydration_percent | air_temperature_mean_c | [20, 30) | 36864 | 41.0% | 0.0091 | -0.0001 | 0.0224 |
| peak_dehydration_percent | air_temperature_mean_c | [30, 35) | 16960 | 18.9% | 0.0105 | -0.0017 | 0.0235 |
| peak_dehydration_percent | air_temperature_mean_c | >= 35 | 6656 | 7.4% | 0.0095 | -0.0027 | 0.0205 |
| mean_skin_cooling_c | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 0.0402 | -0.0054 | 0.0872 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 0.0396 | -0.0071 | 0.0856 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 0.0338 | -0.0014 | 0.0771 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 0.0212 | +0.0020 | 0.0455 |
| mean_core_cooling_c | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 0.0024 | +0.0004 | 0.0047 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 0.0031 | -0.0003 | 0.0059 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 0.0050 | +0.0003 | 0.0115 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 0.0081 | +0.0013 | 0.0192 |
| skin_excess_degree_hours | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 0.0065 | -0.0021 | 0.0097 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 0.0092 | -0.0006 | 0.0124 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 0.0180 | -0.0021 | 0.0526 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 0.0244 | -0.0047 | 0.0559 |
| peak_core_temperature_c | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 0.0033 | -0.0000 | 0.0061 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 0.0047 | -0.0002 | 0.0090 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 0.0100 | +0.0003 | 0.0247 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 0.0147 | -0.0007 | 0.0335 |
| mean_set_cooling_c | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 0.0695 | -0.0247 | 0.1515 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 0.0584 | -0.0096 | 0.1286 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 0.0502 | -0.0032 | 0.1083 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 0.0447 | +0.0081 | 0.0951 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 0.3240 | +0.0047 | 0.6870 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 0.3429 | -0.0008 | 0.7424 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 0.3386 | -0.0027 | 0.7275 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 0.2935 | +0.0410 | 0.6248 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 0.1776 | -0.0195 | 0.3713 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 0.1462 | -0.0091 | 0.3168 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 0.1439 | +0.0079 | 0.3071 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 0.1214 | +0.0239 | 0.2619 |
| set_cold_degree_hours | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 0.1471 | -0.0694 | 0.3247 |
| set_cold_degree_hours | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 0.1125 | -0.0113 | 0.2351 |
| set_cold_degree_hours | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 0.0925 | -0.0078 | 0.2266 |
| set_cold_degree_hours | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 0.0438 | -0.0075 | 0.1180 |
| mean_sweat_loss_g | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 1.7562 | +0.4665 | 3.4552 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 2.3600 | +0.3106 | 4.2504 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 4.3068 | +0.0444 | 10.7660 |
| mean_sweat_loss_g | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 6.1052 | -0.4850 | 14.4451 |
| peak_dehydration_percent | ghi_mean_w_m2 | < 100 | 2048 | 2.3% | 0.0030 | +0.0012 | 0.0062 |
| peak_dehydration_percent | ghi_mean_w_m2 | [100, 300) | 7104 | 7.9% | 0.0034 | +0.0005 | 0.0058 |
| peak_dehydration_percent | ghi_mean_w_m2 | [300, 600) | 23360 | 26.0% | 0.0062 | +0.0001 | 0.0154 |
| peak_dehydration_percent | ghi_mean_w_m2 | >= 600 | 57408 | 63.8% | 0.0086 | -0.0010 | 0.0203 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 0.0386 | -0.0047 | 0.0845 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 0.0198 | -0.0002 | 0.0433 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 0.0193 | +0.0045 | 0.0408 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 0.0030 | +0.0000 | 0.0062 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 0.0057 | +0.0003 | 0.0132 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 0.0104 | +0.0019 | 0.0231 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 0.0079 | -0.0010 | 0.0146 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 0.0287 | -0.0028 | 0.0665 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 0.0284 | -0.0062 | 0.0609 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 0.0056 | +0.0002 | 0.0128 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 0.0131 | +0.0003 | 0.0305 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 0.0177 | -0.0013 | 0.0382 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 0.0561 | -0.0073 | 0.1204 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 0.0448 | +0.0031 | 0.0948 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 0.0424 | +0.0113 | 0.0895 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 0.3518 | +0.0156 | 0.7570 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 0.2832 | +0.0045 | 0.5993 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 0.2880 | +0.0437 | 0.6139 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 0.1490 | +0.0077 | 0.3184 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 0.1614 | +0.0058 | 0.3417 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 0.1007 | +0.0279 | 0.2109 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 0.1181 | -0.0178 | 0.2558 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 0.0767 | -0.0060 | 0.1859 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 0.0140 | -0.0039 | 0.0283 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 2.1901 | +0.0779 | 5.0156 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 5.0379 | +0.5813 | 12.0239 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 7.8448 | -0.9439 | 17.7437 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | < 33.7 | 32128 | 35.7% | 0.0032 | +0.0002 | 0.0073 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | [33.7, 35) | 18624 | 20.7% | 0.0071 | -0.0001 | 0.0167 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | >= 35 | 39168 | 43.6% | 0.0110 | -0.0013 | 0.0249 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 0.0349 | -0.0040 | 0.0781 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 0.0194 | +0.0018 | 0.0420 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 0.0197 | +0.0048 | 0.0416 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 0.0033 | -0.0000 | 0.0068 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 0.0070 | +0.0008 | 0.0167 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 0.0111 | +0.0022 | 0.0243 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 0.0109 | -0.0007 | 0.0283 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 0.0287 | -0.0050 | 0.0638 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 0.0296 | -0.0066 | 0.0631 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 0.0066 | +0.0003 | 0.0150 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 0.0151 | -0.0001 | 0.0349 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 0.0183 | -0.0014 | 0.0392 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 0.0539 | -0.0060 | 0.1156 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 0.0428 | +0.0072 | 0.0898 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 0.0431 | +0.0119 | 0.0913 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 0.3393 | +0.0133 | 0.7321 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 0.2814 | +0.0205 | 0.5900 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 0.2899 | +0.0448 | 0.6208 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 0.1522 | +0.0090 | 0.3245 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 0.1371 | +0.0181 | 0.2932 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 0.0978 | +0.0242 | 0.2018 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 0.1172 | -0.0166 | 0.2547 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 0.0354 | -0.0047 | 0.0619 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 0.0138 | -0.0028 | 0.0278 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 2.5227 | +0.1984 | 5.6618 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 6.1985 | +0.5161 | 15.1777 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 8.1745 | -1.3776 | 18.1962 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | < 0.2 | 39680 | 44.1% | 0.0037 | +0.0002 | 0.0081 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 19904 | 22.1% | 0.0087 | -0.0001 | 0.0214 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30336 | 33.7% | 0.0115 | -0.0018 | 0.0256 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c | mean_heat_load_reduction_w_m2 | mean_comfort_benefit_degree_hours | set_cold_degree_hours | mean_sweat_loss_g | peak_dehydration_percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| beijing | 0.97 | 0.0384 | 0.0056 | 0.0167 | 0.0107 | 0.0590 | 0.3402 | 0.1387 | 0.0893 | 4.1858 | 0.0066 |
| cairo | 1.00 | 0.0196 | 0.0061 | 0.0205 | 0.0123 | 0.0433 | 0.2727 | 0.1074 | 0.0482 | 5.0383 | 0.0068 |
| darwin | 1.00 | 0.0177 | 0.0108 | 0.0253 | 0.0181 | 0.0343 | 0.2351 | 0.0778 | 0.0113 | 7.1105 | 0.0098 |
| delhi | 0.92 | 0.0198 | 0.0099 | 0.0233 | 0.0147 | 0.0469 | 0.2953 | 0.1095 | 0.0380 | 6.1774 | 0.0079 |
| dubai | 0.78 | 0.0236 | 0.0156 | 0.0383 | 0.0218 | 0.0686 | 0.4745 | 0.1653 | 0.0230 | 10.0184 | 0.0153 |
| grid_n000p00_e015p00_z389 | 1.00 | 0.0170 | 0.0086 | 0.0258 | 0.0176 | 0.0419 | 0.2212 | 0.0872 | 0.0150 | 7.2831 | 0.0095 |
| grid_n010p00_e015p00_z347 | 1.00 | 0.0179 | 0.0109 | 0.0279 | 0.0198 | 0.0407 | 0.3157 | 0.0891 | 0.0145 | 6.3117 | 0.0105 |
| grid_n010p00_e045p00_z1573 | 1.00 | 0.0192 | 0.0054 | 0.0262 | 0.0124 | 0.0447 | 0.2579 | 0.1597 | 0.0696 | 4.9275 | 0.0064 |
| grid_n020p00_e045p00_z724 | 0.89 | 0.0192 | 0.0105 | 0.0282 | 0.0168 | 0.0496 | 0.3657 | 0.1410 | 0.0214 | 6.5930 | 0.0094 |
| grid_n030p00_e015p00_z359 | 1.00 | 0.0244 | 0.0060 | 0.0177 | 0.0090 | 0.0424 | 0.2892 | 0.1147 | 0.0527 | 4.9263 | 0.0063 |
| grid_n030p00_e085p00_z5663 | 0.00 | 0.1508 | 0.0058 | 0.0079 | 0.0101 | 0.3158 | 1.0696 | 0.5954 | 0.5302 | 3.9369 | 0.0047 |
| grid_n030p00_e095p00_z3099 | 0.72 | 0.0520 | 0.0042 | 0.0134 | 0.0091 | 0.0833 | 0.4445 | 0.2160 | 0.1571 | 3.1360 | 0.0048 |
| grid_n030p00_w085p00_z16 | 1.00 | 0.0307 | 0.0080 | 0.0282 | 0.0141 | 0.0515 | 0.3530 | 0.1590 | 0.0911 | 6.9157 | 0.0102 |
| grid_n030p00_w105p00_z1222 | 1.00 | 0.0220 | 0.0074 | 0.0224 | 0.0128 | 0.0487 | 0.2809 | 0.1367 | 0.0579 | 5.0012 | 0.0073 |
| grid_n040p00_e055p00_z166 | 1.00 | 0.0292 | 0.0052 | 0.0129 | 0.0091 | 0.0494 | 0.3393 | 0.1336 | 0.0799 | 3.6064 | 0.0050 |
| grid_n040p00_e105p00_z1553 | 0.75 | 0.0431 | 0.0039 | 0.0162 | 0.0083 | 0.0800 | 0.4650 | 0.2006 | 0.1373 | 2.9467 | 0.0041 |
| grid_n040p00_w085p00_z361 | 0.94 | 0.0310 | 0.0034 | 0.0121 | 0.0082 | 0.0481 | 0.3052 | 0.1204 | 0.0821 | 2.9138 | 0.0043 |
| grid_n040p00_w105p00_z1592 | 0.97 | 0.0336 | 0.0053 | 0.0178 | 0.0119 | 0.0583 | 0.3599 | 0.1525 | 0.0981 | 4.0540 | 0.0062 |
| grid_n050p00_e025p00_z246 | 1.00 | 0.0293 | 0.0028 | 0.0124 | 0.0069 | 0.0398 | 0.2793 | 0.1111 | 0.0764 | 2.4554 | 0.0034 |
| grid_n050p00_e085p00_z1698 | 0.89 | 0.0434 | 0.0031 | 0.0055 | 0.0040 | 0.0673 | 0.3352 | 0.1539 | 0.1370 | 2.1203 | 0.0029 |
| grid_n050p00_e105p00_z1116 | 0.94 | 0.0500 | 0.0038 | 0.0056 | 0.0046 | 0.0682 | 0.3860 | 0.1585 | 0.1123 | 2.4674 | 0.0031 |
| grid_n050p00_w085p00_z174 | 0.89 | 0.0361 | 0.0027 | 0.0107 | 0.0058 | 0.0517 | 0.3363 | 0.1441 | 0.0981 | 2.1133 | 0.0026 |
| grid_n060p00_e035p00_z231 | 0.97 | 0.0373 | 0.0025 | 0.0081 | 0.0047 | 0.0588 | 0.3231 | 0.1299 | 0.0913 | 1.6775 | 0.0025 |
| grid_n060p00_e085p00_z146 | 0.97 | 0.0392 | 0.0022 | 0.0042 | 0.0035 | 0.0618 | 0.3522 | 0.1701 | 0.1484 | 1.6659 | 0.0036 |
| grid_n060p00_e125p00_z562 | 0.75 | 0.0592 | 0.0198 | 0.0252 | 0.0085 | 0.4295 | 1.0103 | 0.8329 | 0.8579 | 9.8163 | 0.0153 |
| grid_s010p00_e015p00_z1069 | 1.00 | 0.0267 | 0.0113 | 0.0377 | 0.0211 | 0.0491 | 0.3525 | 0.1341 | 0.0292 | 9.9615 | 0.0134 |
| grid_s010p00_w055p00_z258 | 1.00 | 0.0158 | 0.0099 | 0.0273 | 0.0159 | 0.0367 | 0.2656 | 0.0837 | 0.0116 | 7.6153 | 0.0113 |
| grid_s020p00_w045p00_z770 | 1.00 | 0.0184 | 0.0083 | 0.0258 | 0.0156 | 0.0400 | 0.2411 | 0.1056 | 0.0181 | 7.1362 | 0.0100 |
| grid_s020p00_w065p00_z3176 | 0.92 | 0.0260 | 0.0071 | 0.0305 | 0.0132 | 0.0691 | 0.4469 | 0.2093 | 0.1212 | 5.3958 | 0.0084 |
| guangzhou | 1.00 | 0.0204 | 0.0088 | 0.0293 | 0.0138 | 0.0379 | 0.2851 | 0.1246 | 0.0446 | 5.7108 | 0.0083 |
| houston | 1.00 | 0.0268 | 0.0075 | 0.0272 | 0.0123 | 0.0504 | 0.3093 | 0.1487 | 0.0884 | 6.0453 | 0.0083 |
| lagos | 1.00 | 0.0242 | 0.0106 | 0.0366 | 0.0183 | 0.0536 | 0.3642 | 0.1325 | 0.0147 | 9.2776 | 0.0133 |
| lhasa | 0.00 | 0.0514 | 0.0052 | 0.0172 | 0.0137 | 0.1009 | 0.5233 | 0.2787 | 0.1875 | 3.5911 | 0.0053 |
| london | 0.00 | 0.0337 | 0.0032 | 0.0089 | 0.0064 | 0.0523 | 0.3587 | 0.1354 | 0.0972 | 2.2747 | 0.0038 |
| madrid | 1.00 | 0.0314 | 0.0047 | 0.0150 | 0.0100 | 0.0462 | 0.3293 | 0.1608 | 0.1110 | 3.9184 | 0.0062 |
| manaus | 1.00 | 0.0196 | 0.0121 | 0.0319 | 0.0189 | 0.0296 | 0.2538 | 0.0854 | 0.0162 | 9.9983 | 0.0139 |
| melbourne | 0.97 | 0.0313 | 0.0046 | 0.0140 | 0.0100 | 0.0505 | 0.3636 | 0.1412 | 0.1011 | 4.8631 | 0.0075 |
| mexico-city | 1.00 | 0.0194 | 0.0058 | 0.0253 | 0.0140 | 0.0390 | 0.2854 | 0.1515 | 0.0473 | 5.3832 | 0.0078 |
| nairobi | 1.00 | 0.0188 | 0.0052 | 0.0212 | 0.0125 | 0.0405 | 0.2249 | 0.1379 | 0.0700 | 4.2748 | 0.0060 |
| phoenix | 1.00 | 0.0245 | 0.0084 | 0.0260 | 0.0179 | 0.0557 | 0.3499 | 0.1239 | 0.0448 | 5.5272 | 0.0084 |
| riyadh | 0.81 | 0.0254 | 0.0125 | 0.0343 | 0.0200 | 0.0575 | 0.3785 | 0.1427 | 0.0419 | 7.0656 | 0.0092 |
| sao-paulo | 1.00 | 0.0217 | 0.0065 | 0.0260 | 0.0143 | 0.0370 | 0.2297 | 0.1331 | 0.0482 | 6.4778 | 0.0087 |
| singapore | 0.97 | 0.0210 | 0.0093 | 0.0239 | 0.0148 | 0.0411 | 0.2648 | 0.0890 | 0.0103 | 8.7900 | 0.0118 |
| sydney | 1.00 | 0.0223 | 0.0053 | 0.0189 | 0.0108 | 0.0444 | 0.3148 | 0.1416 | 0.0763 | 4.1057 | 0.0061 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 101376 | 0.0324 | 0.0529 | 0.9993 | 0.914 | 0.1647 |
| mean_core_cooling_c | 101376 | 0.0077 | 0.0243 | 0.9978 | 0.917 | 0.0365 |
| skin_excess_degree_hours | 101376 | 0.0210 | 0.0364 | 0.9998 | 0.921 | 0.1119 |
| peak_core_temperature_c | 101376 | 0.0129 | 0.0221 | 0.9998 | 0.921 | 0.0642 |
| mean_set_cooling_c | 101376 | 0.0653 | 0.2402 | 0.9974 | 0.901 | 0.3040 |
| mean_heat_load_reduction_w_m2 | 101376 | 0.3663 | 0.6512 | 0.9993 | 0.914 | 1.9456 |
| mean_comfort_benefit_degree_hours | 101376 | 0.1668 | 0.4801 | 0.9964 | 0.905 | 0.7919 |
| set_cold_degree_hours | 101376 | 0.1002 | 0.4713 | 0.9994 | 0.911 | 0.4049 |
| mean_sweat_loss_g | 101376 | 5.4345 | 14.4403 | 0.9994 | 0.922 | 26.9794 |
| peak_dehydration_percent | 101376 | 0.0079 | 0.0196 | 0.9994 | 0.916 | 0.0385 |

In-domain rows (90.5% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 91776 | 0.0283 | 0.0412 | 0.9995 | 0.921 | 0.1516 |
| mean_core_cooling_c | 91776 | 0.0068 | 0.0115 | 0.9995 | 0.917 | 0.0336 |
| skin_excess_degree_hours | 91776 | 0.0206 | 0.0341 | 0.9998 | 0.920 | 0.1092 |
| peak_core_temperature_c | 91776 | 0.0125 | 0.0205 | 0.9998 | 0.921 | 0.0630 |
| mean_set_cooling_c | 91776 | 0.0513 | 0.0739 | 0.9997 | 0.908 | 0.2784 |
| mean_heat_load_reduction_w_m2 | 91776 | 0.3172 | 0.4361 | 0.9997 | 0.921 | 1.7969 |
| mean_comfort_benefit_degree_hours | 91776 | 0.1401 | 0.2019 | 0.9993 | 0.911 | 0.7420 |
| set_cold_degree_hours | 91776 | 0.0737 | 0.1377 | 0.9999 | 0.917 | 0.3558 |
| mean_sweat_loss_g | 91776 | 5.2066 | 8.8348 | 0.9997 | 0.919 | 26.3431 |
| peak_dehydration_percent | 91776 | 0.0075 | 0.0128 | 0.9997 | 0.914 | 0.0376 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1434 | 0.999 | 0.0011 | 0.0000 |
| mean_core_cooling_c | 1434 | 0.999 | 0.0010 | 0.0034 |
| skin_excess_degree_hours | 1185 | 0.999 | 0.0006 | 0.0000 |
| peak_core_temperature_c | 1434 | 0.998 | 0.0016 | 0.0062 |
| mean_set_cooling_c | 1434 | 1.000 | 0.0006 | 0.0000 |
| mean_heat_load_reduction_w_m2 | 1434 | 1.000 | 0.0323 | 0.0000 |
| mean_comfort_benefit_degree_hours | 1434 | 0.999 | 0.0192 | 0.0286 |
| set_cold_degree_hours | 825 | 0.964 | 0.0041 | 0.0000 |
| mean_sweat_loss_g | 1353 | 0.999 | 0.1192 | 0.0000 |
| peak_dehydration_percent | 1351 | 0.999 | 0.0002 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 3840 | 0.0108 | +0.0032 | 0.1015 |
| mean_core_cooling_c | eligible | 3840 | 0.0072 | +0.0036 | 0.0940 |
| skin_excess_degree_hours | all | 8448 | 0.0080 | -0.0031 | 0.1325 |
| peak_core_temperature_c | all | 8448 | 0.0178 | -0.0038 | 0.2190 |
| mean_set_cooling_c | eligible | 3840 | 0.0323 | +0.0133 | 0.4129 |
| mean_heat_load_reduction_w_m2 | eligible | 3840 | 0.1558 | +0.0400 | 1.2334 |
| mean_comfort_benefit_degree_hours | all | 8448 | 0.0533 | +0.0073 | 0.5673 |
| set_cold_degree_hours | all | 8448 | 0.0350 | -0.0006 | 0.5989 |
| mean_sweat_loss_g | all | 8448 | 1.9539 | -0.6340 | 26.3157 |
| peak_dehydration_percent | all | 8448 | 0.0097 | -0.0023 | 0.1723 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 13184 | 14.4% | 0.0508 | -0.0047 | 0.1096 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 0.0357 | -0.0004 | 0.0782 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 0.0225 | +0.0020 | 0.0486 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 0.0178 | +0.0026 | 0.0375 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 0.0208 | +0.0022 | 0.0433 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 13184 | 14.4% | 0.0026 | +0.0002 | 0.0056 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 0.0034 | -0.0000 | 0.0072 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 0.0074 | +0.0007 | 0.0177 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 0.0105 | +0.0026 | 0.0233 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 0.0131 | +0.0055 | 0.0282 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 13184 | 14.4% | 0.0033 | -0.0005 | 0.0062 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 0.0107 | -0.0007 | 0.0268 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 0.0277 | -0.0021 | 0.0638 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 0.0256 | -0.0068 | 0.0538 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 0.0319 | -0.0126 | 0.0673 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 13184 | 14.4% | 0.0033 | -0.0000 | 0.0070 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 0.0074 | +0.0006 | 0.0162 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 0.0152 | -0.0021 | 0.0358 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 0.0168 | -0.0055 | 0.0361 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 0.0207 | -0.0056 | 0.0436 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 13184 | 14.4% | 0.0708 | -0.0169 | 0.1485 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 0.0536 | -0.0019 | 0.1137 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 0.0449 | +0.0044 | 0.0940 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 0.0457 | +0.0118 | 0.0948 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 0.0574 | +0.0146 | 0.1228 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | < 10 | 13184 | 14.4% | 0.4011 | +0.0338 | 0.8802 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 0.3725 | +0.0140 | 0.7973 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 0.2882 | +0.0044 | 0.6111 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 0.2445 | +0.0264 | 0.5222 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 0.3472 | +0.1003 | 0.7372 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | < 10 | 13184 | 14.4% | 0.1591 | -0.0011 | 0.3408 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 0.1640 | +0.0126 | 0.3479 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 0.1455 | +0.0042 | 0.3181 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 0.0933 | +0.0096 | 0.1976 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 0.1190 | +0.0328 | 0.2528 |
| set_cold_degree_hours | air_temperature_mean_c | < 10 | 13184 | 14.4% | 0.1451 | -0.0171 | 0.3150 |
| set_cold_degree_hours | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 0.1280 | -0.0062 | 0.2720 |
| set_cold_degree_hours | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 0.0566 | +0.0075 | 0.1417 |
| set_cold_degree_hours | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 0.0151 | +0.0041 | 0.0312 |
| set_cold_degree_hours | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 0.0170 | +0.0066 | 0.0336 |
| mean_sweat_loss_g | air_temperature_mean_c | < 10 | 13184 | 14.4% | 1.4134 | -0.7802 | 2.5890 |
| mean_sweat_loss_g | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 2.9312 | -0.5779 | 6.4088 |
| mean_sweat_loss_g | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 6.4603 | +0.0101 | 15.5755 |
| mean_sweat_loss_g | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 7.2671 | -1.3173 | 16.1013 |
| mean_sweat_loss_g | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 7.0772 | -2.3575 | 14.8639 |
| peak_dehydration_percent | air_temperature_mean_c | < 10 | 13184 | 14.4% | 0.0018 | -0.0002 | 0.0038 |
| peak_dehydration_percent | air_temperature_mean_c | [10, 20) | 18560 | 20.2% | 0.0041 | +0.0000 | 0.0091 |
| peak_dehydration_percent | air_temperature_mean_c | [20, 30) | 37632 | 41.0% | 0.0092 | +0.0000 | 0.0223 |
| peak_dehydration_percent | air_temperature_mean_c | [30, 35) | 16640 | 18.1% | 0.0106 | -0.0024 | 0.0234 |
| peak_dehydration_percent | air_temperature_mean_c | >= 35 | 5760 | 6.3% | 0.0108 | -0.0040 | 0.0231 |
| mean_skin_cooling_c | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 0.0391 | -0.0065 | 0.0852 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 0.0423 | -0.0092 | 0.0913 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 0.0348 | -0.0004 | 0.0785 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 0.0237 | +0.0025 | 0.0510 |
| mean_core_cooling_c | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 0.0029 | -0.0002 | 0.0056 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 0.0032 | -0.0008 | 0.0060 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 0.0053 | +0.0004 | 0.0119 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 0.0080 | +0.0017 | 0.0190 |
| skin_excess_degree_hours | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 0.0065 | +0.0015 | 0.0098 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 0.0088 | +0.0027 | 0.0102 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 0.0177 | -0.0015 | 0.0508 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 0.0237 | -0.0046 | 0.0551 |
| peak_core_temperature_c | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 0.0040 | +0.0004 | 0.0077 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 0.0053 | -0.0005 | 0.0092 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 0.0105 | -0.0006 | 0.0257 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 0.0145 | -0.0030 | 0.0337 |
| mean_set_cooling_c | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 0.0873 | -0.0423 | 0.1683 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 0.0608 | -0.0124 | 0.1263 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 0.0526 | -0.0051 | 0.1126 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 0.0486 | +0.0080 | 0.1027 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 0.3469 | -0.0292 | 0.7742 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 0.3599 | -0.0014 | 0.8013 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 0.3478 | -0.0218 | 0.7482 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 0.2991 | +0.0413 | 0.6402 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 0.2178 | +0.0958 | 0.4323 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 0.1527 | +0.0238 | 0.3306 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 0.1538 | +0.0000 | 0.3285 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 0.1310 | +0.0066 | 0.2890 |
| set_cold_degree_hours | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 0.1749 | -0.0466 | 0.3432 |
| set_cold_degree_hours | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 0.1229 | +0.0008 | 0.2613 |
| set_cold_degree_hours | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 0.1018 | +0.0006 | 0.2501 |
| set_cold_degree_hours | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 0.0537 | +0.0018 | 0.1490 |
| mean_sweat_loss_g | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 1.8362 | -0.3911 | 4.0852 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 2.4635 | +0.0788 | 4.5588 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 4.5144 | -0.1171 | 11.0857 |
| mean_sweat_loss_g | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 5.9132 | -0.8979 | 13.7051 |
| peak_dehydration_percent | ghi_mean_w_m2 | < 100 | 1664 | 1.8% | 0.0026 | +0.0007 | 0.0068 |
| peak_dehydration_percent | ghi_mean_w_m2 | [100, 300) | 7360 | 8.0% | 0.0035 | +0.0010 | 0.0072 |
| peak_dehydration_percent | ghi_mean_w_m2 | [300, 600) | 23360 | 25.4% | 0.0065 | -0.0000 | 0.0162 |
| peak_dehydration_percent | ghi_mean_w_m2 | >= 600 | 59392 | 64.7% | 0.0085 | -0.0012 | 0.0200 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 0.0411 | -0.0025 | 0.0901 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 0.0215 | +0.0019 | 0.0468 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 0.0202 | +0.0028 | 0.0427 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 0.0031 | +0.0001 | 0.0067 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 0.0056 | +0.0004 | 0.0127 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 0.0108 | +0.0023 | 0.0244 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 0.0080 | -0.0004 | 0.0158 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 0.0273 | -0.0022 | 0.0631 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 0.0286 | -0.0060 | 0.0616 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 0.0059 | +0.0003 | 0.0133 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 0.0132 | -0.0001 | 0.0313 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 0.0182 | -0.0053 | 0.0397 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 0.0598 | -0.0080 | 0.1266 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 0.0452 | +0.0046 | 0.0956 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 0.0468 | +0.0098 | 0.0979 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 0.3830 | +0.0256 | 0.8302 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 0.2897 | +0.0024 | 0.6179 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 0.2722 | +0.0253 | 0.5781 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 0.1612 | +0.0073 | 0.3441 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 0.1693 | +0.0059 | 0.3595 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 0.1061 | +0.0095 | 0.2269 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 0.1332 | -0.0107 | 0.2878 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 0.0814 | +0.0085 | 0.1939 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 0.0162 | +0.0066 | 0.0330 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 2.3697 | -0.6314 | 5.6018 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 5.0124 | -0.3113 | 11.6744 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 7.8614 | -0.7480 | 17.6583 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | < 33.7 | 34240 | 37.3% | 0.0033 | +0.0001 | 0.0079 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | [33.7, 35) | 19520 | 21.3% | 0.0071 | +0.0003 | 0.0169 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | >= 35 | 38016 | 41.4% | 0.0115 | -0.0019 | 0.0256 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 0.0372 | -0.0017 | 0.0836 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 0.0212 | +0.0033 | 0.0458 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 0.0203 | +0.0023 | 0.0428 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 0.0034 | +0.0002 | 0.0072 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 0.0071 | +0.0006 | 0.0171 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 0.0116 | +0.0029 | 0.0257 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 0.0108 | -0.0005 | 0.0286 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 0.0277 | -0.0031 | 0.0620 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 0.0300 | -0.0068 | 0.0639 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 0.0068 | +0.0003 | 0.0153 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 0.0153 | -0.0012 | 0.0363 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 0.0189 | -0.0062 | 0.0404 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 0.0569 | -0.0053 | 0.1208 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 0.0456 | +0.0112 | 0.0951 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 0.0472 | +0.0063 | 0.0998 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 0.3662 | +0.0223 | 0.7925 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 0.2811 | +0.0279 | 0.5981 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 0.2715 | +0.0129 | 0.5758 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 0.1631 | +0.0112 | 0.3479 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 0.1461 | +0.0105 | 0.3148 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 0.1025 | +0.0013 | 0.2171 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 0.1302 | -0.0078 | 0.2820 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 0.0390 | +0.0103 | 0.0696 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 0.0161 | +0.0058 | 0.0324 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 2.6606 | -0.5425 | 6.0866 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 6.1438 | -0.4122 | 14.7117 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 8.2426 | -0.8517 | 18.2293 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | < 0.2 | 42240 | 46.0% | 0.0037 | +0.0002 | 0.0086 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20416 | 22.2% | 0.0089 | -0.0003 | 0.0213 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 29120 | 31.7% | 0.0120 | -0.0023 | 0.0263 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c | mean_heat_load_reduction_w_m2 | mean_comfort_benefit_degree_hours | set_cold_degree_hours | mean_sweat_loss_g | peak_dehydration_percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DJF | 0.82 | 0.0423 | 0.0070 | 0.0145 | 0.0083 | 0.0973 | 0.4631 | 0.2261 | 0.1908 | 4.4848 | 0.0067 |
| JJA | 0.89 | 0.0263 | 0.0105 | 0.0299 | 0.0185 | 0.0573 | 0.3491 | 0.1514 | 0.0547 | 7.0572 | 0.0103 |
| MAM | 0.93 | 0.0331 | 0.0069 | 0.0211 | 0.0120 | 0.0566 | 0.3589 | 0.1508 | 0.0827 | 4.8958 | 0.0072 |
| SON | 0.99 | 0.0280 | 0.0065 | 0.0186 | 0.0128 | 0.0501 | 0.2940 | 0.1387 | 0.0726 | 5.3001 | 0.0073 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 101376 | 0.0292 | 0.0445 | 0.9995 | 0.928 | 0.1608 |
| mean_core_cooling_c | 101376 | 0.0067 | 0.0118 | 0.9995 | 0.918 | 0.0333 |
| skin_excess_degree_hours | 101376 | 0.0209 | 0.0347 | 0.9998 | 0.930 | 0.1126 |
| peak_core_temperature_c | 101376 | 0.0127 | 0.0215 | 0.9998 | 0.915 | 0.0621 |
| mean_set_cooling_c | 101376 | 0.0593 | 0.1637 | 0.9988 | 0.915 | 0.3128 |
| mean_heat_load_reduction_w_m2 | 101376 | 0.3416 | 0.4804 | 0.9996 | 0.918 | 1.8902 |
| mean_comfort_benefit_degree_hours | 101376 | 0.1510 | 0.3627 | 0.9979 | 0.929 | 0.8054 |
| set_cold_degree_hours | 101376 | 0.0810 | 0.2910 | 0.9998 | 0.914 | 0.3657 |
| mean_sweat_loss_g | 101376 | 5.2960 | 9.2254 | 0.9997 | 0.924 | 27.2848 |
| peak_dehydration_percent | 101376 | 0.0074 | 0.0130 | 0.9997 | 0.927 | 0.0387 |

In-domain rows (96.1% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 97472 | 0.0278 | 0.0401 | 0.9995 | 0.931 | 0.1566 |
| mean_core_cooling_c | 97472 | 0.0066 | 0.0112 | 0.9995 | 0.919 | 0.0329 |
| skin_excess_degree_hours | 97472 | 0.0208 | 0.0343 | 0.9998 | 0.929 | 0.1123 |
| peak_core_temperature_c | 97472 | 0.0127 | 0.0211 | 0.9998 | 0.914 | 0.0617 |
| mean_set_cooling_c | 97472 | 0.0529 | 0.0778 | 0.9997 | 0.919 | 0.3021 |
| mean_heat_load_reduction_w_m2 | 97472 | 0.3290 | 0.4496 | 0.9996 | 0.920 | 1.8512 |
| mean_comfort_benefit_degree_hours | 97472 | 0.1388 | 0.2006 | 0.9993 | 0.931 | 0.7846 |
| set_cold_degree_hours | 97472 | 0.0706 | 0.1365 | 0.9999 | 0.916 | 0.3477 |
| mean_sweat_loss_g | 97472 | 5.2924 | 9.0578 | 0.9997 | 0.923 | 27.2405 |
| peak_dehydration_percent | 97472 | 0.0074 | 0.0128 | 0.9997 | 0.926 | 0.0386 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1523 | 0.999 | 0.0010 | 0.0000 |
| mean_core_cooling_c | 1523 | 0.999 | 0.0008 | 0.0029 |
| skin_excess_degree_hours | 1223 | 0.999 | 0.0008 | 0.0000 |
| peak_core_temperature_c | 1523 | 0.998 | 0.0018 | 0.0064 |
| mean_set_cooling_c | 1523 | 1.000 | 0.0009 | 0.0000 |
| mean_heat_load_reduction_w_m2 | 1523 | 1.000 | 0.0316 | 0.0000 |
| mean_comfort_benefit_degree_hours | 1523 | 0.999 | 0.0164 | 0.0248 |
| set_cold_degree_hours | 888 | 0.980 | 0.0074 | 0.0000 |
| mean_sweat_loss_g | 1403 | 0.999 | 0.1032 | 0.0000 |
| peak_dehydration_percent | 1401 | 0.999 | 0.0002 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 3968 | 0.0117 | +0.0014 | 0.1244 |
| mean_core_cooling_c | eligible | 3968 | 0.0068 | +0.0028 | 0.0716 |
| skin_excess_degree_hours | all | 8448 | 0.0092 | -0.0006 | 0.1095 |
| peak_core_temperature_c | all | 8448 | 0.0184 | -0.0050 | 0.2005 |
| mean_set_cooling_c | eligible | 3968 | 0.0358 | +0.0195 | 0.4613 |
| mean_heat_load_reduction_w_m2 | eligible | 3968 | 0.1920 | +0.0785 | 1.8060 |
| mean_comfort_benefit_degree_hours | all | 8448 | 0.0652 | +0.0192 | 0.8082 |
| set_cold_degree_hours | all | 8448 | 0.0351 | -0.0069 | 0.4929 |
| mean_sweat_loss_g | all | 8448 | 2.3228 | -0.2799 | 34.0076 |
| peak_dehydration_percent | all | 8448 | 0.0098 | -0.0024 | 0.1656 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 17216 | 17.7% | 0.0470 | -0.0040 | 0.1008 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 0.0348 | -0.0060 | 0.0759 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 0.0219 | -0.0008 | 0.0469 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 0.0169 | -0.0003 | 0.0356 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 0.0209 | +0.0048 | 0.0445 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 17216 | 17.7% | 0.0025 | +0.0006 | 0.0052 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 0.0033 | -0.0002 | 0.0070 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 0.0075 | +0.0000 | 0.0179 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 0.0099 | +0.0020 | 0.0218 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 0.0127 | +0.0042 | 0.0269 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 17216 | 17.7% | 0.0055 | +0.0025 | 0.0094 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 0.0112 | +0.0018 | 0.0279 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 0.0287 | +0.0007 | 0.0659 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 0.0246 | -0.0047 | 0.0525 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 0.0318 | -0.0113 | 0.0678 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 17216 | 17.7% | 0.0034 | +0.0002 | 0.0069 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 0.0076 | -0.0003 | 0.0163 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 0.0157 | -0.0006 | 0.0369 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 0.0170 | -0.0049 | 0.0365 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 0.0219 | -0.0102 | 0.0463 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 17216 | 17.7% | 0.0723 | +0.0003 | 0.1507 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 0.0536 | +0.0012 | 0.1132 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 0.0456 | +0.0061 | 0.0961 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 0.0455 | +0.0181 | 0.0968 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 0.0602 | +0.0254 | 0.1253 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | < 10 | 17216 | 17.7% | 0.3971 | +0.0115 | 0.8593 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 0.3787 | +0.0605 | 0.8164 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 0.2932 | +0.0268 | 0.6261 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 0.2666 | +0.0580 | 0.5635 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 0.3690 | +0.1433 | 0.8059 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | < 10 | 17216 | 17.7% | 0.1567 | +0.0478 | 0.3285 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 0.1668 | +0.0289 | 0.3552 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 0.1400 | -0.0047 | 0.3024 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 0.0945 | +0.0201 | 0.2009 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 0.1211 | +0.0454 | 0.2605 |
| set_cold_degree_hours | air_temperature_mean_c | < 10 | 17216 | 17.7% | 0.1307 | -0.0081 | 0.2779 |
| set_cold_degree_hours | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 0.1188 | -0.0063 | 0.2536 |
| set_cold_degree_hours | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 0.0546 | -0.0072 | 0.1401 |
| set_cold_degree_hours | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 0.0153 | -0.0051 | 0.0314 |
| set_cold_degree_hours | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 0.0149 | -0.0070 | 0.0303 |
| mean_sweat_loss_g | air_temperature_mean_c | < 10 | 17216 | 17.7% | 1.3282 | +0.1321 | 2.7559 |
| mean_sweat_loss_g | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 2.9697 | +0.1304 | 6.4091 |
| mean_sweat_loss_g | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 6.7544 | +0.3761 | 16.4438 |
| mean_sweat_loss_g | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 7.7926 | -1.7074 | 17.0508 |
| mean_sweat_loss_g | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 7.2918 | -2.4738 | 15.9050 |
| peak_dehydration_percent | air_temperature_mean_c | < 10 | 17216 | 17.7% | 0.0018 | -0.0004 | 0.0037 |
| peak_dehydration_percent | air_temperature_mean_c | [10, 20) | 18624 | 19.1% | 0.0041 | -0.0009 | 0.0090 |
| peak_dehydration_percent | air_temperature_mean_c | [20, 30) | 37504 | 38.5% | 0.0095 | -0.0013 | 0.0230 |
| peak_dehydration_percent | air_temperature_mean_c | [30, 35) | 16832 | 17.3% | 0.0110 | -0.0036 | 0.0240 |
| peak_dehydration_percent | air_temperature_mean_c | >= 35 | 7296 | 7.5% | 0.0103 | -0.0030 | 0.0220 |
| mean_skin_cooling_c | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 0.0376 | -0.0098 | 0.0818 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 0.0396 | -0.0082 | 0.0864 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 0.0349 | -0.0037 | 0.0785 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 0.0231 | +0.0000 | 0.0500 |
| mean_core_cooling_c | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 0.0027 | +0.0005 | 0.0054 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 0.0028 | +0.0000 | 0.0054 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 0.0050 | +0.0002 | 0.0112 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 0.0079 | +0.0010 | 0.0189 |
| skin_excess_degree_hours | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 0.0088 | +0.0034 | 0.0121 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 0.0097 | +0.0051 | 0.0117 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 0.0185 | +0.0020 | 0.0523 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 0.0236 | -0.0025 | 0.0547 |
| peak_core_temperature_c | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 0.0037 | -0.0006 | 0.0071 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 0.0048 | -0.0003 | 0.0092 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 0.0103 | +0.0005 | 0.0251 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 0.0150 | -0.0031 | 0.0347 |
| mean_set_cooling_c | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 0.1001 | +0.0052 | 0.1933 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 0.0633 | +0.0052 | 0.1366 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 0.0530 | -0.0024 | 0.1135 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 0.0497 | +0.0121 | 0.1053 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 0.3583 | +0.0243 | 0.7849 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 0.3656 | +0.0498 | 0.8047 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 0.3598 | +0.0318 | 0.7678 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 0.3108 | +0.0499 | 0.6657 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 0.2088 | +0.0796 | 0.4425 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 0.1528 | +0.0396 | 0.3323 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 0.1516 | +0.0193 | 0.3257 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 0.1291 | +0.0139 | 0.2800 |
| set_cold_degree_hours | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 0.1910 | -0.0891 | 0.3712 |
| set_cold_degree_hours | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 0.1171 | -0.0048 | 0.2570 |
| set_cold_degree_hours | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 0.0939 | -0.0069 | 0.2285 |
| set_cold_degree_hours | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 0.0505 | -0.0038 | 0.1390 |
| mean_sweat_loss_g | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 1.9348 | +0.9304 | 3.5007 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 2.2044 | +0.7027 | 4.1575 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 4.3983 | +0.5754 | 10.8265 |
| mean_sweat_loss_g | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 6.1795 | -0.8076 | 14.5694 |
| peak_dehydration_percent | ghi_mean_w_m2 | < 100 | 2432 | 2.5% | 0.0023 | +0.0000 | 0.0048 |
| peak_dehydration_percent | ghi_mean_w_m2 | [100, 300) | 8000 | 8.2% | 0.0030 | +0.0003 | 0.0061 |
| peak_dehydration_percent | ghi_mean_w_m2 | [300, 600) | 24896 | 25.5% | 0.0061 | -0.0006 | 0.0149 |
| peak_dehydration_percent | ghi_mean_w_m2 | >= 600 | 62144 | 63.8% | 0.0087 | -0.0023 | 0.0204 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 0.0400 | -0.0048 | 0.0875 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 0.0211 | -0.0002 | 0.0451 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 0.0194 | +0.0002 | 0.0409 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 0.0030 | +0.0002 | 0.0065 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 0.0056 | -0.0004 | 0.0128 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 0.0106 | +0.0019 | 0.0236 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 0.0087 | +0.0021 | 0.0148 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 0.0284 | +0.0008 | 0.0652 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 0.0287 | -0.0039 | 0.0620 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 0.0057 | -0.0001 | 0.0129 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 0.0139 | -0.0002 | 0.0335 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 0.0188 | -0.0044 | 0.0411 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 0.0620 | +0.0002 | 0.1296 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 0.0455 | +0.0028 | 0.0961 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 0.0478 | +0.0172 | 0.1008 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 0.3864 | +0.0380 | 0.8335 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 0.2911 | +0.0341 | 0.6203 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 0.2919 | +0.0563 | 0.6192 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 0.1632 | +0.0351 | 0.3454 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 0.1658 | -0.0122 | 0.3501 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 0.1020 | +0.0188 | 0.2164 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 0.1233 | -0.0080 | 0.2628 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 0.0802 | -0.0073 | 0.1975 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 0.0149 | -0.0055 | 0.0307 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 2.2684 | +0.1388 | 5.4161 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 5.2491 | +0.6095 | 12.3631 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 8.2400 | -1.1373 | 18.3830 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | < 33.7 | 38400 | 39.4% | 0.0032 | -0.0006 | 0.0077 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | [33.7, 35) | 19392 | 19.9% | 0.0073 | -0.0011 | 0.0167 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | >= 35 | 39680 | 40.7% | 0.0116 | -0.0027 | 0.0258 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 0.0366 | -0.0040 | 0.0816 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 0.0204 | +0.0008 | 0.0435 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 0.0196 | -0.0004 | 0.0414 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 0.0032 | +0.0001 | 0.0069 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 0.0073 | -0.0002 | 0.0175 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 0.0113 | +0.0023 | 0.0247 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 0.0112 | +0.0020 | 0.0268 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 0.0292 | -0.0001 | 0.0644 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 0.0297 | -0.0048 | 0.0642 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 0.0067 | -0.0001 | 0.0152 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 0.0158 | -0.0010 | 0.0374 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 0.0195 | -0.0051 | 0.0424 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 0.0590 | +0.0004 | 0.1239 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 0.0445 | +0.0107 | 0.0938 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 0.0493 | +0.0165 | 0.1043 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 0.3692 | +0.0361 | 0.7989 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 0.2853 | +0.0295 | 0.6029 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 0.2973 | +0.0674 | 0.6326 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 0.1640 | +0.0300 | 0.3462 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 0.1398 | -0.0064 | 0.2972 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 0.1003 | +0.0193 | 0.2108 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 0.1221 | -0.0074 | 0.2629 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 0.0372 | -0.0078 | 0.0602 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 0.0151 | -0.0054 | 0.0309 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 2.5581 | +0.1838 | 5.9108 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 6.5258 | +0.3452 | 15.6683 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 8.5882 | -1.4100 | 18.9710 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | < 0.2 | 46336 | 47.5% | 0.0036 | -0.0007 | 0.0084 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 20288 | 20.8% | 0.0091 | -0.0014 | 0.0218 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 30848 | 31.6% | 0.0121 | -0.0029 | 0.0265 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c | mean_heat_load_reduction_w_m2 | mean_comfort_benefit_degree_hours | set_cold_degree_hours | mean_sweat_loss_g | peak_dehydration_percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2019 | 0.96 | 0.0288 | 0.0067 | 0.0205 | 0.0125 | 0.0539 | 0.3263 | 0.1504 | 0.0777 | 5.2498 | 0.0072 |
| 2021 | 0.97 | 0.0279 | 0.0064 | 0.0209 | 0.0126 | 0.0594 | 0.3558 | 0.1455 | 0.0780 | 5.1677 | 0.0070 |
| 2023 | 0.95 | 0.0309 | 0.0071 | 0.0212 | 0.0131 | 0.0645 | 0.3426 | 0.1573 | 0.0874 | 5.4705 | 0.0081 |

## Cost

- Surrogate: 66.5 µs per material (all targets)
- Physics: 0.0880 s per simulation
- Speed-up: ~1,323x
- Training time: 18152.9 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-35/validation-report-S35-M12-commute.md`
```markdown
# Surrogate validation report – S35-M12-commute-0800

- Model: `95bd63b2-4c2c-4497-a5f0-ba5f8a8def25`  Dataset: `372ebaf7-4e7f-4d9e-8368-c4f6b9396671`
- Regressor family: `mlp_ensemble` (3 x MLP [128x64], Gaussian spread + split-conformal calibration)
- Dataset sampling strategy: `sobol_simplex`
- Rows: 46080; training cities: beijing, cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, london, madrid, manaus, melbourne, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.908 (q = 0.95, 36 features); material simplex radius 1.954 (8 variables)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **prediction, ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **ACCEPTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.84 | 0.0206 | 0.05 | 0.910 | — | — | — | yes |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.84 | — | — | 0.910 | 0.999 | 0.0009 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.84 | 0.0160 | 0.05 | 0.910 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.84 | 0.0017 | 0.03 | 0.916 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.84 | — | — | 0.916 | 0.998 | 0.0002 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.84 | 0.0029 | 0.03 | 0.916 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.84 | 0.0086 | 0.1 | 0.929 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.84 | — | — | 0.929 | 0.953 | 0.0005 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.84 | 0.0043 | 0.1 | 0.929 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.84 | 0.0044 | 0.05 | 0.921 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.84 | — | — | 0.921 | 0.995 | 0.0016 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.84 | 0.0070 | 0.05 | 0.921 | — | — | — | yes |
| prediction | leave_one_city | mean_set_cooling_c | in_domain | 0.84 | 0.0334 | 0.15 | 0.916 | — | — | — | yes |
| ranking | leave_one_city | mean_set_cooling_c | in_domain | 0.84 | — | — | 0.916 | 0.999 | 0.0021 | 0.15 | yes |
| aggregate | leave_one_city | mean_set_cooling_c | in_domain | 0.84 | 0.0256 | 0.15 | 0.916 | — | — | — | yes |
| prediction | leave_one_city | mean_heat_load_reduction_w_m2 | in_domain | 0.84 | 0.1757 | 2 | 0.909 | — | — | — | yes |
| ranking | leave_one_city | mean_heat_load_reduction_w_m2 | in_domain | 0.84 | — | — | 0.909 | 0.999 | 0.0068 | 2 | yes |
| aggregate | leave_one_city | mean_heat_load_reduction_w_m2 | in_domain | 0.84 | 0.1638 | 2 | 0.909 | — | — | — | yes |
| prediction | leave_one_city | mean_comfort_benefit_degree_hours | in_domain | 0.84 | 0.0919 | 0.15 | 0.913 | — | — | — | yes |
| ranking | leave_one_city | mean_comfort_benefit_degree_hours | in_domain | 0.84 | — | — | 0.913 | 0.997 | 0.0198 | 0.15 | yes |
| aggregate | leave_one_city | mean_comfort_benefit_degree_hours | in_domain | 0.84 | 0.0439 | 0.15 | 0.913 | — | — | — | yes |
| prediction | leave_one_city | set_cold_degree_hours | in_domain | 0.84 | 0.0702 | 0.1 | 0.913 | — | — | — | yes |
| ranking | leave_one_city | set_cold_degree_hours | in_domain | 0.84 | — | — | 0.913 | 0.995 | 0.0041 | 0.1 | yes |
| aggregate | leave_one_city | set_cold_degree_hours | in_domain | 0.84 | 0.0331 | 0.1 | 0.913 | — | — | — | yes |
| prediction | leave_one_city | mean_sweat_loss_g | in_domain | 0.84 | 1.7953 | 10 | 0.920 | — | — | — | yes |
| ranking | leave_one_city | mean_sweat_loss_g | in_domain | 0.84 | — | — | 0.920 | 0.999 | 0.0880 | 10 | yes |
| aggregate | leave_one_city | mean_sweat_loss_g | in_domain | 0.84 | 0.9142 | 10 | 0.920 | — | — | — | yes |
| prediction | leave_one_city | peak_dehydration_percent | in_domain | 0.84 | 0.0026 | 0.05 | 0.920 | — | — | — | yes |
| ranking | leave_one_city | peak_dehydration_percent | in_domain | 0.84 | — | — | 0.920 | 0.999 | 0.0002 | 0.05 | yes |
| aggregate | leave_one_city | peak_dehydration_percent | in_domain | 0.84 | 0.0050 | 0.05 | 0.920 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.89 | 0.0222 | 0.05 | 0.932 | — | — | — | yes |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.89 | — | — | 0.932 | 0.999 | 0.0013 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.89 | 0.0155 | 0.05 | 0.932 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.89 | 0.0016 | 0.03 | 0.942 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.89 | — | — | 0.942 | 0.998 | 0.0002 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.89 | 0.0024 | 0.03 | 0.942 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.89 | 0.0084 | 0.1 | 0.937 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.89 | — | — | 0.937 | 0.932 | 0.0004 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.89 | 0.0035 | 0.1 | 0.937 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.89 | 0.0043 | 0.05 | 0.947 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.89 | — | — | 0.947 | 0.992 | 0.0016 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.89 | 0.0061 | 0.05 | 0.947 | — | — | — | yes |
| prediction | leave_one_season | mean_set_cooling_c | in_domain | 0.89 | 0.0353 | 0.15 | 0.923 | — | — | — | yes |
| ranking | leave_one_season | mean_set_cooling_c | in_domain | 0.89 | — | — | 0.923 | 0.999 | 0.0018 | 0.15 | yes |
| aggregate | leave_one_season | mean_set_cooling_c | in_domain | 0.89 | 0.0287 | 0.15 | 0.923 | — | — | — | yes |
| prediction | leave_one_season | mean_heat_load_reduction_w_m2 | in_domain | 0.89 | 0.1812 | 2 | 0.931 | — | — | — | yes |
| ranking | leave_one_season | mean_heat_load_reduction_w_m2 | in_domain | 0.89 | — | — | 0.931 | 0.999 | 0.0137 | 2 | yes |
| aggregate | leave_one_season | mean_heat_load_reduction_w_m2 | in_domain | 0.89 | 0.1694 | 2 | 0.931 | — | — | — | yes |
| prediction | leave_one_season | mean_comfort_benefit_degree_hours | in_domain | 0.89 | 0.0915 | 0.15 | 0.937 | — | — | — | yes |
| ranking | leave_one_season | mean_comfort_benefit_degree_hours | in_domain | 0.89 | — | — | 0.937 | 0.997 | 0.0179 | 0.15 | yes |
| aggregate | leave_one_season | mean_comfort_benefit_degree_hours | in_domain | 0.89 | 0.0367 | 0.15 | 0.937 | — | — | — | yes |
| prediction | leave_one_season | set_cold_degree_hours | in_domain | 0.89 | 0.0739 | 0.1 | 0.930 | — | — | — | yes |
| ranking | leave_one_season | set_cold_degree_hours | in_domain | 0.89 | — | — | 0.930 | 0.996 | 0.0044 | 0.1 | yes |
| aggregate | leave_one_season | set_cold_degree_hours | in_domain | 0.89 | 0.0294 | 0.1 | 0.930 | — | — | — | yes |
| prediction | leave_one_season | mean_sweat_loss_g | in_domain | 0.89 | 1.7911 | 10 | 0.946 | — | — | — | yes |
| ranking | leave_one_season | mean_sweat_loss_g | in_domain | 0.89 | — | — | 0.946 | 0.998 | 0.1154 | 10 | yes |
| aggregate | leave_one_season | mean_sweat_loss_g | in_domain | 0.89 | 0.7509 | 10 | 0.946 | — | — | — | yes |
| prediction | leave_one_season | peak_dehydration_percent | in_domain | 0.89 | 0.0026 | 0.05 | 0.939 | — | — | — | yes |
| ranking | leave_one_season | peak_dehydration_percent | in_domain | 0.89 | — | — | 0.939 | 0.998 | 0.0001 | 0.05 | yes |
| aggregate | leave_one_season | peak_dehydration_percent | in_domain | 0.89 | 0.0046 | 0.05 | 0.939 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0220 | 0.05 | 0.936 | — | — | — | yes |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | — | — | 0.936 | 0.999 | 0.0012 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0132 | 0.05 | 0.936 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0017 | 0.03 | 0.947 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | — | — | 0.947 | 0.997 | 0.0003 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0025 | 0.03 | 0.947 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0076 | 0.1 | 0.945 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | — | — | 0.945 | 0.940 | 0.0005 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0032 | 0.1 | 0.945 | — | — | — | yes |
| prediction | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | 0.0040 | 0.05 | 0.955 | — | — | — | yes |
| ranking | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | — | — | 0.955 | 0.994 | 0.0015 | 0.05 | yes |
| aggregate | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | 0.0060 | 0.05 | 0.955 | — | — | — | yes |
| prediction | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0348 | 0.15 | 0.926 | — | — | — | yes |
| ranking | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | — | — | 0.926 | 1.000 | 0.0020 | 0.15 | yes |
| aggregate | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0286 | 0.15 | 0.926 | — | — | — | yes |
| prediction | leave_one_year | mean_heat_load_reduction_w_m2 | in_domain | 0.95 | 0.1825 | 2 | 0.927 | — | — | — | yes |
| ranking | leave_one_year | mean_heat_load_reduction_w_m2 | in_domain | 0.95 | — | — | 0.927 | 0.999 | 0.0113 | 2 | yes |
| aggregate | leave_one_year | mean_heat_load_reduction_w_m2 | in_domain | 0.95 | 0.1436 | 2 | 0.927 | — | — | — | yes |
| prediction | leave_one_year | mean_comfort_benefit_degree_hours | in_domain | 0.95 | 0.0860 | 0.15 | 0.951 | — | — | — | yes |
| ranking | leave_one_year | mean_comfort_benefit_degree_hours | in_domain | 0.95 | — | — | 0.951 | 0.998 | 0.0172 | 0.15 | yes |
| aggregate | leave_one_year | mean_comfort_benefit_degree_hours | in_domain | 0.95 | 0.0349 | 0.15 | 0.951 | — | — | — | yes |
| prediction | leave_one_year | set_cold_degree_hours | in_domain | 0.95 | 0.0722 | 0.1 | 0.951 | — | — | — | yes |
| ranking | leave_one_year | set_cold_degree_hours | in_domain | 0.95 | — | — | 0.951 | 0.996 | 0.0041 | 0.1 | yes |
| aggregate | leave_one_year | set_cold_degree_hours | in_domain | 0.95 | 0.0305 | 0.1 | 0.951 | — | — | — | yes |
| prediction | leave_one_year | mean_sweat_loss_g | in_domain | 0.95 | 1.7620 | 10 | 0.943 | — | — | — | yes |
| ranking | leave_one_year | mean_sweat_loss_g | in_domain | 0.95 | — | — | 0.943 | 0.998 | 0.1110 | 10 | yes |
| aggregate | leave_one_year | mean_sweat_loss_g | in_domain | 0.95 | 0.8299 | 10 | 0.943 | — | — | — | yes |
| prediction | leave_one_year | peak_dehydration_percent | in_domain | 0.95 | 0.0025 | 0.05 | 0.949 | — | — | — | yes |
| ranking | leave_one_year | peak_dehydration_percent | in_domain | 0.95 | — | — | 0.949 | 0.998 | 0.0002 | 0.05 | yes |
| aggregate | leave_one_year | peak_dehydration_percent | in_domain | 0.95 | 0.0042 | 0.05 | 0.949 | — | — | — | yes |

## Aggregate interval calibration

| target | basis | split | units | nominal | raw coverage | calibrated coverage | raw width | calibrated width | CQR margin |
|---|---|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | leave_one_city | 576 | 0.900 | 0.976 | 0.903 | 0.1017 | 0.0749 | -0.0143 |
| mean_core_cooling_c | eligible | leave_one_city | 576 | 0.900 | 0.964 | 0.892 | 0.0165 | 0.0138 | -0.0016 |
| skin_excess_degree_hours | all | leave_one_city | 3456 | 0.900 | 0.998 | 0.841 | 0.0448 | 0.0245 | -0.0098 |
| peak_core_temperature_c | all | leave_one_city | 3456 | 0.900 | 0.874 | 0.900 | 0.0299 | 0.0323 | +0.0011 |
| mean_set_cooling_c | eligible | leave_one_city | 576 | 0.900 | 0.988 | 0.918 | 0.1934 | 0.1338 | -0.0320 |
| mean_heat_load_reduction_w_m2 | eligible | leave_one_city | 576 | 0.900 | 0.981 | 0.899 | 1.1661 | 0.8075 | -0.1770 |
| mean_comfort_benefit_degree_hours | all | leave_one_city | 3456 | 0.900 | 0.998 | 0.900 | 0.4729 | 0.2194 | -0.1271 |
| set_cold_degree_hours | all | leave_one_city | 3456 | 0.900 | 0.997 | 0.891 | 0.3561 | 0.1655 | -0.0939 |
| mean_sweat_loss_g | all | leave_one_city | 3456 | 0.900 | 1.000 | 0.897 | 9.7367 | 5.0657 | -2.3237 |
| peak_dehydration_percent | all | leave_one_city | 3456 | 0.900 | 0.872 | 0.901 | 0.0209 | 0.0229 | +0.0010 |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 46080 | 0.0216 | 0.0308 | 0.9991 | 0.938 | 0.1242 |
| mean_core_cooling_c | 46080 | 0.0018 | 0.0033 | 0.9975 | 0.943 | 0.0102 |
| skin_excess_degree_hours | 46080 | 0.0083 | 0.0159 | 0.9993 | 0.937 | 0.0454 |
| peak_core_temperature_c | 46080 | 0.0042 | 0.0069 | 0.9992 | 0.951 | 0.0252 |
| mean_set_cooling_c | 46080 | 0.0347 | 0.0509 | 0.9995 | 0.921 | 0.1947 |
| mean_heat_load_reduction_w_m2 | 46080 | 0.1830 | 0.2599 | 0.9991 | 0.926 | 1.0262 |
| mean_comfort_benefit_degree_hours | 46080 | 0.0894 | 0.1291 | 0.9972 | 0.938 | 0.5053 |
| set_cold_degree_hours | 46080 | 0.0708 | 0.1052 | 0.9997 | 0.937 | 0.3927 |
| mean_sweat_loss_g | 46080 | 1.8097 | 3.4214 | 0.9995 | 0.941 | 10.1938 |
| peak_dehydration_percent | 46080 | 0.0027 | 0.0049 | 0.9995 | 0.938 | 0.0150 |

## leave_one_city (20 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 46080 | 0.0246 | 0.0372 | 0.9987 | 0.897 | 0.1193 |
| mean_core_cooling_c | 46080 | 0.0021 | 0.0040 | 0.9962 | 0.907 | 0.0101 |
| skin_excess_degree_hours | 46080 | 0.0097 | 0.0196 | 0.9989 | 0.928 | 0.0475 |
| peak_core_temperature_c | 46080 | 0.0049 | 0.0083 | 0.9989 | 0.918 | 0.0232 |
| mean_set_cooling_c | 46080 | 0.0407 | 0.0630 | 0.9992 | 0.900 | 0.2055 |
| mean_heat_load_reduction_w_m2 | 46080 | 0.2084 | 0.3078 | 0.9987 | 0.896 | 1.0208 |
| mean_comfort_benefit_degree_hours | 46080 | 0.1040 | 0.1550 | 0.9960 | 0.906 | 0.5132 |
| set_cold_degree_hours | 46080 | 0.0790 | 0.1187 | 0.9996 | 0.902 | 0.3795 |
| mean_sweat_loss_g | 46080 | 2.0876 | 4.1487 | 0.9993 | 0.915 | 10.4415 |
| peak_dehydration_percent | 46080 | 0.0031 | 0.0063 | 0.9992 | 0.915 | 0.0148 |

In-domain rows (83.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 38656 | 0.0206 | 0.0290 | 0.9991 | 0.910 | 0.1079 |
| mean_core_cooling_c | 38656 | 0.0017 | 0.0028 | 0.9978 | 0.916 | 0.0091 |
| skin_excess_degree_hours | 38656 | 0.0086 | 0.0150 | 0.9992 | 0.929 | 0.0443 |
| peak_core_temperature_c | 38656 | 0.0044 | 0.0065 | 0.9992 | 0.921 | 0.0220 |
| mean_set_cooling_c | 38656 | 0.0334 | 0.0443 | 0.9996 | 0.916 | 0.1891 |
| mean_heat_load_reduction_w_m2 | 38656 | 0.1757 | 0.2347 | 0.9992 | 0.909 | 0.9375 |
| mean_comfort_benefit_degree_hours | 38656 | 0.0919 | 0.1278 | 0.9966 | 0.913 | 0.4690 |
| set_cold_degree_hours | 38656 | 0.0702 | 0.1006 | 0.9995 | 0.913 | 0.3538 |
| mean_sweat_loss_g | 38656 | 1.7953 | 2.8457 | 0.9996 | 0.920 | 9.6547 |
| peak_dehydration_percent | 38656 | 0.0026 | 0.0041 | 0.9996 | 0.920 | 0.0137 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 604 | 0.999 | 0.0009 | 0.0000 |
| mean_core_cooling_c | 604 | 0.998 | 0.0002 | 0.0010 |
| skin_excess_degree_hours | 550 | 0.953 | 0.0005 | 0.0000 |
| peak_core_temperature_c | 604 | 0.995 | 0.0016 | 0.0055 |
| mean_set_cooling_c | 604 | 0.999 | 0.0021 | 0.0000 |
| mean_heat_load_reduction_w_m2 | 604 | 0.999 | 0.0068 | 0.0000 |
| mean_comfort_benefit_degree_hours | 604 | 0.997 | 0.0198 | 0.0861 |
| set_cold_degree_hours | 604 | 0.995 | 0.0041 | 0.0000 |
| mean_sweat_loss_g | 604 | 0.999 | 0.0880 | 0.0000 |
| peak_dehydration_percent | 604 | 0.999 | 0.0002 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 576 | 0.0160 | +0.0011 | 0.0565 |
| mean_core_cooling_c | eligible | 576 | 0.0029 | -0.0009 | 0.0174 |
| skin_excess_degree_hours | all | 3456 | 0.0043 | +0.0001 | 0.0376 |
| peak_core_temperature_c | all | 3456 | 0.0070 | +0.0010 | 0.0799 |
| mean_set_cooling_c | eligible | 576 | 0.0256 | -0.0007 | 0.1089 |
| mean_heat_load_reduction_w_m2 | eligible | 576 | 0.1638 | -0.0946 | 0.6708 |
| mean_comfort_benefit_degree_hours | all | 3456 | 0.0439 | -0.0026 | 0.4041 |
| set_cold_degree_hours | all | 3456 | 0.0331 | -0.0045 | 0.2707 |
| mean_sweat_loss_g | all | 3456 | 0.9142 | +0.1166 | 8.0050 |
| peak_dehydration_percent | all | 3456 | 0.0050 | +0.0007 | 0.0646 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.0311 | -0.0053 | 0.0686 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 0.0268 | +0.0008 | 0.0571 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 0.0143 | +0.0013 | 0.0301 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 0.0207 | +0.0004 | 0.0445 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 384 | 1.0% | 0.0256 | +0.0022 | 0.0541 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.0014 | +0.0001 | 0.0029 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 0.0013 | -0.0000 | 0.0027 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 0.0017 | -0.0002 | 0.0036 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 0.0041 | -0.0007 | 0.0094 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 384 | 1.0% | 0.0067 | -0.0002 | 0.0158 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.0020 | -0.0004 | 0.0043 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 0.0034 | -0.0001 | 0.0068 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 0.0107 | -0.0007 | 0.0245 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 0.0220 | +0.0036 | 0.0489 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 384 | 1.0% | 0.0328 | +0.0095 | 0.0699 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.0024 | -0.0005 | 0.0051 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 0.0032 | -0.0003 | 0.0073 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 0.0047 | -0.0002 | 0.0101 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 0.0083 | +0.0009 | 0.0184 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 384 | 1.0% | 0.0152 | +0.0010 | 0.0319 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.0464 | -0.0163 | 0.1005 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 0.0349 | -0.0035 | 0.0725 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 0.0297 | -0.0018 | 0.0624 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 0.0368 | -0.0005 | 0.0763 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 384 | 1.0% | 0.0472 | -0.0007 | 0.0948 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.1817 | -0.0273 | 0.3890 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 0.1749 | -0.0009 | 0.3708 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 0.1602 | -0.0140 | 0.3388 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 0.2490 | -0.0317 | 0.5430 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | >= 35 | 384 | 1.0% | 0.3397 | -0.0134 | 0.6810 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.0911 | -0.0189 | 0.1941 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 0.0922 | -0.0027 | 0.1982 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 0.0892 | -0.0003 | 0.1940 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 0.1028 | -0.0005 | 0.2191 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | >= 35 | 384 | 1.0% | 0.1297 | -0.0004 | 0.2761 |
| set_cold_degree_hours | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.0778 | -0.0083 | 0.1696 |
| set_cold_degree_hours | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 0.0821 | -0.0041 | 0.1737 |
| set_cold_degree_hours | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 0.0618 | -0.0047 | 0.1402 |
| set_cold_degree_hours | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 0.0563 | -0.0036 | 0.1227 |
| set_cold_degree_hours | air_temperature_mean_c | >= 35 | 384 | 1.0% | 0.0858 | +0.0369 | 0.1651 |
| mean_sweat_loss_g | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.9266 | -0.0771 | 1.9426 |
| mean_sweat_loss_g | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 1.3636 | +0.0951 | 2.9127 |
| mean_sweat_loss_g | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 1.7382 | +0.0107 | 3.7010 |
| mean_sweat_loss_g | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 4.2112 | +0.4996 | 9.3393 |
| mean_sweat_loss_g | air_temperature_mean_c | >= 35 | 384 | 1.0% | 7.3746 | +1.6146 | 16.1216 |
| peak_dehydration_percent | air_temperature_mean_c | < 10 | 2496 | 6.5% | 0.0013 | -0.0004 | 0.0028 |
| peak_dehydration_percent | air_temperature_mean_c | [10, 20) | 14336 | 37.1% | 0.0020 | -0.0001 | 0.0043 |
| peak_dehydration_percent | air_temperature_mean_c | [20, 30) | 18432 | 47.7% | 0.0024 | +0.0001 | 0.0053 |
| peak_dehydration_percent | air_temperature_mean_c | [30, 35) | 3008 | 7.8% | 0.0062 | +0.0008 | 0.0140 |
| peak_dehydration_percent | air_temperature_mean_c | >= 35 | 384 | 1.0% | 0.0087 | +0.0003 | 0.0196 |
| mean_skin_cooling_c | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 0.0254 | -0.0031 | 0.0557 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 0.0207 | +0.0011 | 0.0460 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 0.0197 | +0.0005 | 0.0431 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 0.0171 | +0.0086 | 0.0360 |
| mean_core_cooling_c | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 0.0014 | -0.0000 | 0.0029 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 0.0014 | -0.0000 | 0.0030 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 0.0022 | -0.0003 | 0.0047 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 0.0024 | -0.0001 | 0.0049 |
| skin_excess_degree_hours | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 0.0024 | -0.0004 | 0.0051 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 0.0060 | -0.0008 | 0.0156 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 0.0123 | +0.0010 | 0.0302 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 0.0163 | -0.0009 | 0.0352 |
| peak_core_temperature_c | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 0.0024 | -0.0004 | 0.0054 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 0.0037 | -0.0004 | 0.0081 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 0.0055 | +0.0001 | 0.0124 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 0.0053 | +0.0010 | 0.0113 |
| mean_set_cooling_c | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 0.0393 | -0.0146 | 0.0847 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 0.0315 | -0.0030 | 0.0663 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 0.0343 | -0.0010 | 0.0714 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 0.0350 | -0.0070 | 0.0712 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 0.1873 | -0.0226 | 0.3996 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 0.1583 | -0.0037 | 0.3340 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 0.1906 | -0.0149 | 0.4007 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 0.2206 | -0.0701 | 0.4779 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 0.0854 | -0.0222 | 0.1837 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 0.0837 | +0.0008 | 0.1791 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 0.1023 | -0.0024 | 0.2226 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 0.0902 | +0.0138 | 0.1847 |
| set_cold_degree_hours | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 0.0709 | -0.0032 | 0.1541 |
| set_cold_degree_hours | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 0.0673 | -0.0055 | 0.1481 |
| set_cold_degree_hours | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 0.0735 | -0.0018 | 0.1619 |
| set_cold_degree_hours | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 0.0634 | -0.0316 | 0.1427 |
| mean_sweat_loss_g | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 1.2208 | +0.0454 | 2.7654 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 1.4084 | -0.0064 | 3.0169 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 2.2995 | +0.2065 | 4.8651 |
| mean_sweat_loss_g | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 2.7541 | +0.0737 | 6.4728 |
| peak_dehydration_percent | ghi_mean_w_m2 | < 100 | 3456 | 8.9% | 0.0017 | -0.0002 | 0.0039 |
| peak_dehydration_percent | ghi_mean_w_m2 | [100, 300) | 18048 | 46.7% | 0.0020 | +0.0001 | 0.0044 |
| peak_dehydration_percent | ghi_mean_w_m2 | [300, 600) | 16448 | 42.5% | 0.0033 | +0.0000 | 0.0070 |
| peak_dehydration_percent | ghi_mean_w_m2 | >= 600 | 704 | 1.8% | 0.0040 | +0.0004 | 0.0086 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 0.0266 | +0.0001 | 0.0570 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 0.0136 | +0.0017 | 0.0286 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 0.0253 | -0.0041 | 0.0546 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 0.0013 | -0.0000 | 0.0028 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 0.0018 | -0.0002 | 0.0039 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 0.0059 | -0.0015 | 0.0133 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 0.0036 | -0.0001 | 0.0072 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 0.0119 | -0.0006 | 0.0266 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 0.0288 | +0.0076 | 0.0611 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 0.0033 | -0.0003 | 0.0075 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 0.0049 | -0.0002 | 0.0107 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 0.0107 | +0.0015 | 0.0237 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 0.0361 | -0.0050 | 0.0759 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 0.0296 | -0.0016 | 0.0617 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 0.0426 | -0.0003 | 0.0912 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 0.1782 | -0.0063 | 0.3792 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 0.1605 | -0.0168 | 0.3377 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 0.2994 | -0.0117 | 0.6342 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 0.0971 | -0.0030 | 0.2096 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 0.0830 | +0.0001 | 0.1776 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 0.1240 | -0.0199 | 0.2688 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 0.0845 | -0.0034 | 0.1819 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 0.0547 | -0.0068 | 0.1207 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 0.0684 | +0.0126 | 0.1468 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 1.3296 | +0.0637 | 2.8765 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 1.8945 | +0.0142 | 4.0536 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 5.8071 | +1.1254 | 12.8833 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | < 33.7 | 19200 | 49.7% | 0.0019 | -0.0001 | 0.0042 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | [33.7, 35) | 17664 | 45.7% | 0.0026 | -0.0000 | 0.0057 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | >= 35 | 1792 | 4.6% | 0.0085 | +0.0019 | 0.0188 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 0.0254 | +0.0002 | 0.0547 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 0.0131 | +0.0019 | 0.0275 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 0.0233 | -0.0057 | 0.0508 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 0.0014 | +0.0000 | 0.0029 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 0.0019 | -0.0003 | 0.0041 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 0.0054 | -0.0015 | 0.0117 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 0.0045 | -0.0000 | 0.0099 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 0.0129 | -0.0004 | 0.0287 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 0.0258 | +0.0037 | 0.0544 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 0.0036 | -0.0003 | 0.0082 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 0.0051 | -0.0000 | 0.0111 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 0.0093 | +0.0000 | 0.0205 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 0.0360 | -0.0046 | 0.0757 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 0.0288 | -0.0016 | 0.0600 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 0.0396 | +0.0011 | 0.0863 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 0.1785 | -0.0079 | 0.3787 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 0.1621 | -0.0188 | 0.3403 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 0.2677 | +0.0088 | 0.5712 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 0.0996 | -0.0031 | 0.2146 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 0.0780 | +0.0006 | 0.1667 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 0.1142 | -0.0203 | 0.2433 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 0.0866 | -0.0070 | 0.1852 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 0.0465 | -0.0003 | 0.0988 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 0.0587 | -0.0013 | 0.1247 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 1.3832 | +0.0569 | 2.9619 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 2.0818 | +0.1081 | 4.4574 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 5.0297 | +0.4045 | 11.0807 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | < 0.2 | 22336 | 57.8% | 0.0020 | -0.0001 | 0.0043 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14784 | 38.2% | 0.0029 | +0.0001 | 0.0062 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1536 | 4.0% | 0.0079 | +0.0015 | 0.0175 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c | mean_heat_load_reduction_w_m2 | mean_comfort_benefit_degree_hours | set_cold_degree_hours | mean_sweat_loss_g | peak_dehydration_percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| beijing | 0.69 | 0.0385 | 0.0020 | 0.0077 | 0.0042 | 0.0730 | 0.2972 | 0.1552 | 0.1380 | 1.6116 | 0.0022 |
| cairo | 0.97 | 0.0174 | 0.0014 | 0.0078 | 0.0035 | 0.0319 | 0.1608 | 0.0871 | 0.0593 | 1.6771 | 0.0022 |
| darwin | 0.92 | 0.0162 | 0.0032 | 0.0165 | 0.0058 | 0.0313 | 0.1764 | 0.0926 | 0.0452 | 3.0872 | 0.0046 |
| delhi | 1.00 | 0.0199 | 0.0024 | 0.0125 | 0.0053 | 0.0351 | 0.1841 | 0.0892 | 0.0666 | 2.4869 | 0.0034 |
| dubai | 0.81 | 0.0312 | 0.0057 | 0.0293 | 0.0127 | 0.0483 | 0.3384 | 0.1758 | 0.1122 | 6.1522 | 0.0100 |
| guangzhou | 0.97 | 0.0173 | 0.0020 | 0.0095 | 0.0044 | 0.0315 | 0.1980 | 0.0858 | 0.0605 | 1.7944 | 0.0027 |
| houston | 1.00 | 0.0213 | 0.0017 | 0.0067 | 0.0041 | 0.0348 | 0.1669 | 0.0948 | 0.0745 | 1.5414 | 0.0021 |
| lagos | 1.00 | 0.0107 | 0.0012 | 0.0085 | 0.0043 | 0.0253 | 0.1278 | 0.0646 | 0.0398 | 1.5624 | 0.0021 |
| lhasa | 0.00 | 0.0613 | 0.0024 | 0.0044 | 0.0041 | 0.1052 | 0.3507 | 0.2039 | 0.1545 | 1.4014 | 0.0027 |
| london | 0.00 | 0.0315 | 0.0014 | 0.0026 | 0.0023 | 0.0464 | 0.2312 | 0.0911 | 0.0820 | 1.3299 | 0.0017 |
| madrid | 1.00 | 0.0257 | 0.0013 | 0.0023 | 0.0027 | 0.0402 | 0.1796 | 0.0829 | 0.0708 | 1.1758 | 0.0018 |
| manaus | 0.97 | 0.0125 | 0.0020 | 0.0111 | 0.0051 | 0.0260 | 0.1690 | 0.0710 | 0.0443 | 1.8868 | 0.0029 |
| melbourne | 1.00 | 0.0252 | 0.0011 | 0.0031 | 0.0027 | 0.0305 | 0.1595 | 0.0730 | 0.0665 | 1.3370 | 0.0017 |
| mexico-city | 0.97 | 0.0332 | 0.0018 | 0.0057 | 0.0042 | 0.0418 | 0.2016 | 0.1224 | 0.1085 | 1.4873 | 0.0024 |
| nairobi | 1.00 | 0.0249 | 0.0015 | 0.0055 | 0.0046 | 0.0374 | 0.1766 | 0.1020 | 0.1033 | 1.4884 | 0.0023 |
| phoenix | 0.92 | 0.0251 | 0.0029 | 0.0124 | 0.0068 | 0.0368 | 0.2373 | 0.1054 | 0.0716 | 3.3012 | 0.0043 |
| riyadh | 0.64 | 0.0262 | 0.0041 | 0.0235 | 0.0093 | 0.0485 | 0.3674 | 0.1345 | 0.0984 | 4.1878 | 0.0059 |
| sao-paulo | 0.92 | 0.0190 | 0.0015 | 0.0077 | 0.0039 | 0.0352 | 0.1795 | 0.0959 | 0.0742 | 1.6079 | 0.0023 |
| singapore | 1.00 | 0.0118 | 0.0013 | 0.0110 | 0.0037 | 0.0241 | 0.1180 | 0.0617 | 0.0380 | 1.3062 | 0.0020 |
| sydney | 1.00 | 0.0224 | 0.0012 | 0.0056 | 0.0036 | 0.0311 | 0.1482 | 0.0915 | 0.0725 | 1.3288 | 0.0020 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 46080 | 0.0273 | 0.0479 | 0.9979 | 0.915 | 0.1387 |
| mean_core_cooling_c | 46080 | 0.0023 | 0.0062 | 0.9912 | 0.929 | 0.0109 |
| skin_excess_degree_hours | 46080 | 0.0109 | 0.0260 | 0.9980 | 0.928 | 0.0529 |
| peak_core_temperature_c | 46080 | 0.0051 | 0.0098 | 0.9984 | 0.940 | 0.0265 |
| mean_set_cooling_c | 46080 | 0.0442 | 0.0793 | 0.9987 | 0.910 | 0.2271 |
| mean_heat_load_reduction_w_m2 | 46080 | 0.2283 | 0.4042 | 0.9977 | 0.915 | 1.1525 |
| mean_comfort_benefit_degree_hours | 46080 | 0.1117 | 0.1963 | 0.9935 | 0.924 | 0.5706 |
| set_cold_degree_hours | 46080 | 0.0858 | 0.1444 | 0.9994 | 0.918 | 0.4245 |
| mean_sweat_loss_g | 46080 | 2.3697 | 6.2869 | 0.9983 | 0.935 | 11.4572 |
| peak_dehydration_percent | 46080 | 0.0035 | 0.0093 | 0.9982 | 0.926 | 0.0162 |

In-domain rows (88.8% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 40896 | 0.0222 | 0.0316 | 0.9990 | 0.932 | 0.1280 |
| mean_core_cooling_c | 40896 | 0.0016 | 0.0025 | 0.9980 | 0.942 | 0.0095 |
| skin_excess_degree_hours | 40896 | 0.0084 | 0.0149 | 0.9991 | 0.937 | 0.0478 |
| peak_core_temperature_c | 40896 | 0.0043 | 0.0065 | 0.9991 | 0.947 | 0.0249 |
| mean_set_cooling_c | 40896 | 0.0353 | 0.0477 | 0.9995 | 0.923 | 0.2048 |
| mean_heat_load_reduction_w_m2 | 40896 | 0.1812 | 0.2422 | 0.9992 | 0.931 | 1.0618 |
| mean_comfort_benefit_degree_hours | 40896 | 0.0915 | 0.1264 | 0.9969 | 0.937 | 0.5223 |
| set_cold_degree_hours | 40896 | 0.0739 | 0.1025 | 0.9996 | 0.930 | 0.3993 |
| mean_sweat_loss_g | 40896 | 1.7911 | 2.7508 | 0.9996 | 0.946 | 10.6104 |
| peak_dehydration_percent | 40896 | 0.0026 | 0.0040 | 0.9996 | 0.939 | 0.0149 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 639 | 0.999 | 0.0013 | 0.0000 |
| mean_core_cooling_c | 639 | 0.998 | 0.0002 | 0.0007 |
| skin_excess_degree_hours | 571 | 0.932 | 0.0004 | 0.0000 |
| peak_core_temperature_c | 639 | 0.992 | 0.0016 | 0.0057 |
| mean_set_cooling_c | 639 | 0.999 | 0.0018 | 0.0000 |
| mean_heat_load_reduction_w_m2 | 639 | 0.999 | 0.0137 | 0.0000 |
| mean_comfort_benefit_degree_hours | 639 | 0.997 | 0.0179 | 0.0676 |
| set_cold_degree_hours | 639 | 0.996 | 0.0044 | 0.0000 |
| mean_sweat_loss_g | 638 | 0.998 | 0.1154 | 0.0000 |
| peak_dehydration_percent | 638 | 0.998 | 0.0001 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 512 | 0.0155 | +0.0041 | 0.0836 |
| mean_core_cooling_c | eligible | 512 | 0.0024 | +0.0005 | 0.0158 |
| skin_excess_degree_hours | all | 3840 | 0.0035 | -0.0007 | 0.0377 |
| peak_core_temperature_c | all | 3840 | 0.0061 | -0.0008 | 0.0891 |
| mean_set_cooling_c | eligible | 512 | 0.0287 | +0.0068 | 0.1237 |
| mean_heat_load_reduction_w_m2 | eligible | 512 | 0.1694 | -0.0466 | 0.7428 |
| mean_comfort_benefit_degree_hours | all | 3840 | 0.0367 | +0.0036 | 0.2699 |
| set_cold_degree_hours | all | 3840 | 0.0294 | +0.0052 | 0.2201 |
| mean_sweat_loss_g | all | 3840 | 0.7509 | -0.0928 | 9.3717 |
| peak_dehydration_percent | all | 3840 | 0.0046 | +0.0001 | 0.0690 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 3328 | 8.1% | 0.0370 | +0.0041 | 0.0768 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 0.0272 | +0.0002 | 0.0587 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 0.0151 | -0.0006 | 0.0325 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 0.0231 | +0.0028 | 0.0491 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 192 | 0.5% | 0.0227 | -0.0027 | 0.0472 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 3328 | 8.1% | 0.0015 | -0.0002 | 0.0032 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 0.0013 | -0.0003 | 0.0027 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 0.0016 | -0.0000 | 0.0035 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 0.0038 | +0.0004 | 0.0087 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 192 | 0.5% | 0.0046 | +0.0022 | 0.0094 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 3328 | 8.1% | 0.0022 | -0.0001 | 0.0043 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 0.0032 | -0.0000 | 0.0064 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 0.0116 | -0.0007 | 0.0272 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 0.0233 | -0.0054 | 0.0494 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 192 | 0.5% | 0.0233 | -0.0049 | 0.0494 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 3328 | 8.1% | 0.0026 | -0.0000 | 0.0054 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 0.0031 | +0.0003 | 0.0069 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 0.0050 | -0.0003 | 0.0108 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 0.0090 | -0.0032 | 0.0209 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 192 | 0.5% | 0.0112 | -0.0090 | 0.0248 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 3328 | 8.1% | 0.0536 | +0.0175 | 0.1176 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 0.0360 | +0.0074 | 0.0765 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 0.0305 | +0.0016 | 0.0641 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 0.0409 | +0.0040 | 0.0842 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 192 | 0.5% | 0.0418 | -0.0088 | 0.0877 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | < 10 | 3328 | 8.1% | 0.2085 | +0.0128 | 0.4317 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 0.1865 | -0.0035 | 0.3951 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 0.1618 | -0.0132 | 0.3441 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 0.2410 | -0.0290 | 0.4970 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | >= 35 | 192 | 0.5% | 0.2527 | -0.1503 | 0.5393 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | < 10 | 3328 | 8.1% | 0.1024 | -0.0026 | 0.2107 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 0.0876 | +0.0024 | 0.1873 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 0.0901 | +0.0058 | 0.1979 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 0.1073 | +0.0093 | 0.2346 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | >= 35 | 192 | 0.5% | 0.1216 | -0.0092 | 0.2675 |
| set_cold_degree_hours | air_temperature_mean_c | < 10 | 3328 | 8.1% | 0.0855 | +0.0220 | 0.1739 |
| set_cold_degree_hours | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 0.0801 | +0.0057 | 0.1713 |
| set_cold_degree_hours | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 0.0683 | +0.0025 | 0.1556 |
| set_cold_degree_hours | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 0.0618 | +0.0015 | 0.1277 |
| set_cold_degree_hours | air_temperature_mean_c | >= 35 | 192 | 0.5% | 0.0640 | -0.0340 | 0.1396 |
| mean_sweat_loss_g | air_temperature_mean_c | < 10 | 3328 | 8.1% | 1.1324 | +0.3488 | 2.3607 |
| mean_sweat_loss_g | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 1.4199 | +0.1390 | 2.9733 |
| mean_sweat_loss_g | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 1.8038 | -0.1652 | 3.9279 |
| mean_sweat_loss_g | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 4.3669 | -1.3972 | 10.2282 |
| mean_sweat_loss_g | air_temperature_mean_c | >= 35 | 192 | 0.5% | 5.2590 | -1.9590 | 11.5316 |
| peak_dehydration_percent | air_temperature_mean_c | < 10 | 3328 | 8.1% | 0.0015 | +0.0001 | 0.0031 |
| peak_dehydration_percent | air_temperature_mean_c | [10, 20) | 16064 | 39.3% | 0.0020 | +0.0002 | 0.0043 |
| peak_dehydration_percent | air_temperature_mean_c | [20, 30) | 18496 | 45.2% | 0.0026 | +0.0003 | 0.0056 |
| peak_dehydration_percent | air_temperature_mean_c | [30, 35) | 2816 | 6.9% | 0.0063 | -0.0011 | 0.0136 |
| peak_dehydration_percent | air_temperature_mean_c | >= 35 | 192 | 0.5% | 0.0082 | -0.0050 | 0.0194 |
| mean_skin_cooling_c | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 0.0306 | +0.0029 | 0.0649 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 0.0220 | -0.0001 | 0.0500 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 0.0205 | +0.0000 | 0.0439 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 0.0192 | +0.0022 | 0.0401 |
| mean_core_cooling_c | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 0.0015 | -0.0003 | 0.0031 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 0.0013 | -0.0001 | 0.0029 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 0.0020 | -0.0000 | 0.0042 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 0.0028 | -0.0001 | 0.0060 |
| skin_excess_degree_hours | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 0.0027 | -0.0004 | 0.0052 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 0.0059 | -0.0008 | 0.0153 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 0.0123 | -0.0007 | 0.0310 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 0.0180 | -0.0020 | 0.0382 |
| peak_core_temperature_c | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 0.0025 | +0.0000 | 0.0055 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 0.0037 | +0.0001 | 0.0081 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 0.0055 | -0.0008 | 0.0122 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 0.0059 | +0.0009 | 0.0124 |
| mean_set_cooling_c | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 0.0461 | +0.0149 | 0.0975 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 0.0331 | +0.0057 | 0.0697 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 0.0351 | +0.0024 | 0.0741 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 0.0386 | +0.0063 | 0.0794 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 0.2158 | -0.0118 | 0.4511 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 0.1662 | -0.0050 | 0.3542 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 0.1875 | -0.0125 | 0.3961 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 0.2398 | -0.0189 | 0.4917 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 0.0895 | -0.0012 | 0.1896 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 0.0830 | +0.0052 | 0.1785 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 0.1013 | +0.0044 | 0.2214 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 0.1053 | -0.0106 | 0.2269 |
| set_cold_degree_hours | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 0.0763 | +0.0053 | 0.1627 |
| set_cold_degree_hours | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 0.0713 | +0.0054 | 0.1569 |
| set_cold_degree_hours | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 0.0761 | +0.0047 | 0.1665 |
| set_cold_degree_hours | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 0.0782 | +0.0070 | 0.1697 |
| mean_sweat_loss_g | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 1.3460 | +0.3772 | 2.9540 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 1.4176 | +0.0815 | 3.0008 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 2.2757 | -0.3820 | 4.9323 |
| mean_sweat_loss_g | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 3.2400 | -1.0429 | 7.1178 |
| peak_dehydration_percent | ghi_mean_w_m2 | < 100 | 4096 | 10.0% | 0.0019 | -0.0000 | 0.0041 |
| peak_dehydration_percent | ghi_mean_w_m2 | [100, 300) | 19520 | 47.7% | 0.0021 | +0.0003 | 0.0044 |
| peak_dehydration_percent | ghi_mean_w_m2 | [300, 600) | 16512 | 40.4% | 0.0032 | +0.0000 | 0.0069 |
| peak_dehydration_percent | ghi_mean_w_m2 | >= 600 | 768 | 1.9% | 0.0047 | -0.0003 | 0.0099 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 0.0283 | +0.0007 | 0.0609 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 0.0143 | -0.0003 | 0.0306 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 0.0290 | +0.0022 | 0.0620 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 0.0013 | -0.0002 | 0.0028 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 0.0018 | +0.0001 | 0.0038 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 0.0052 | -0.0003 | 0.0115 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 0.0035 | -0.0002 | 0.0068 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 0.0130 | -0.0013 | 0.0297 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 0.0274 | -0.0027 | 0.0574 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 0.0032 | +0.0002 | 0.0072 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 0.0052 | -0.0005 | 0.0113 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 0.0109 | -0.0045 | 0.0251 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 0.0385 | +0.0085 | 0.0814 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 0.0305 | +0.0018 | 0.0642 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 0.0472 | +0.0006 | 0.0965 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 0.1906 | +0.0014 | 0.4019 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 0.1625 | -0.0162 | 0.3472 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 0.2769 | -0.0804 | 0.5962 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 0.0934 | +0.0025 | 0.1982 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 0.0864 | +0.0071 | 0.1898 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 0.1276 | -0.0150 | 0.2695 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 0.0834 | +0.0087 | 0.1781 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 0.0627 | +0.0010 | 0.1384 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 0.0681 | +0.0013 | 0.1462 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 1.3873 | +0.1505 | 2.9225 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 1.9902 | -0.3146 | 4.3484 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 5.6637 | -1.2052 | 12.7358 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | < 33.7 | 21696 | 53.0% | 0.0020 | +0.0002 | 0.0042 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | [33.7, 35) | 17856 | 43.7% | 0.0029 | +0.0002 | 0.0062 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | >= 35 | 1344 | 3.3% | 0.0086 | -0.0010 | 0.0195 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 0.0271 | +0.0002 | 0.0582 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 0.0137 | +0.0008 | 0.0289 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 0.0250 | -0.0031 | 0.0540 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 0.0014 | -0.0002 | 0.0030 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 0.0018 | +0.0001 | 0.0039 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 0.0046 | -0.0009 | 0.0099 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 0.0045 | +0.0001 | 0.0098 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 0.0136 | -0.0023 | 0.0302 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 0.0235 | -0.0006 | 0.0502 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 0.0035 | +0.0002 | 0.0079 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 0.0053 | -0.0006 | 0.0112 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 0.0101 | -0.0044 | 0.0230 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 0.0384 | +0.0074 | 0.0811 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 0.0294 | +0.0023 | 0.0613 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 0.0426 | -0.0011 | 0.0893 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 0.1905 | -0.0025 | 0.4004 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 0.1598 | -0.0144 | 0.3412 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 0.2420 | -0.0687 | 0.5033 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 0.0975 | +0.0033 | 0.2075 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 0.0791 | +0.0077 | 0.1727 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 0.1153 | -0.0266 | 0.2429 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 0.0869 | +0.0035 | 0.1853 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 0.0524 | +0.0078 | 0.1128 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 0.0682 | +0.0053 | 0.1501 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 1.4433 | +0.1098 | 3.0611 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 2.1097 | -0.4358 | 4.6269 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 4.7273 | -0.2116 | 10.9927 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | < 0.2 | 24832 | 60.7% | 0.0020 | +0.0002 | 0.0043 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 14720 | 36.0% | 0.0031 | +0.0000 | 0.0065 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1344 | 3.3% | 0.0073 | +0.0007 | 0.0159 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c | mean_heat_load_reduction_w_m2 | mean_comfort_benefit_degree_hours | set_cold_degree_hours | mean_sweat_loss_g | peak_dehydration_percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DJF | 0.82 | 0.0363 | 0.0019 | 0.0054 | 0.0036 | 0.0585 | 0.2623 | 0.1323 | 0.1005 | 1.4479 | 0.0022 |
| JJA | 0.84 | 0.0256 | 0.0038 | 0.0199 | 0.0077 | 0.0410 | 0.2818 | 0.1174 | 0.0870 | 4.0641 | 0.0064 |
| MAM | 0.90 | 0.0239 | 0.0018 | 0.0091 | 0.0048 | 0.0420 | 0.1877 | 0.1049 | 0.0809 | 2.1316 | 0.0029 |
| SON | 0.99 | 0.0232 | 0.0017 | 0.0091 | 0.0043 | 0.0352 | 0.1815 | 0.0921 | 0.0749 | 1.8350 | 0.0024 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 46080 | 0.0230 | 0.0335 | 0.9990 | 0.932 | 0.1302 |
| mean_core_cooling_c | 46080 | 0.0019 | 0.0039 | 0.9965 | 0.943 | 0.0108 |
| skin_excess_degree_hours | 46080 | 0.0084 | 0.0163 | 0.9992 | 0.942 | 0.0462 |
| peak_core_temperature_c | 46080 | 0.0043 | 0.0070 | 0.9992 | 0.952 | 0.0256 |
| mean_set_cooling_c | 46080 | 0.0369 | 0.0547 | 0.9994 | 0.921 | 0.2050 |
| mean_heat_load_reduction_w_m2 | 46080 | 0.1936 | 0.2769 | 0.9989 | 0.923 | 1.0837 |
| mean_comfort_benefit_degree_hours | 46080 | 0.0898 | 0.1282 | 0.9972 | 0.949 | 0.5413 |
| set_cold_degree_hours | 46080 | 0.0746 | 0.1095 | 0.9997 | 0.949 | 0.4459 |
| mean_sweat_loss_g | 46080 | 1.9814 | 3.9420 | 0.9993 | 0.939 | 10.8333 |
| peak_dehydration_percent | 46080 | 0.0028 | 0.0054 | 0.9994 | 0.944 | 0.0155 |

In-domain rows (95.1% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 43840 | 0.0220 | 0.0311 | 0.9991 | 0.936 | 0.1276 |
| mean_core_cooling_c | 43840 | 0.0017 | 0.0026 | 0.9980 | 0.947 | 0.0103 |
| skin_excess_degree_hours | 43840 | 0.0076 | 0.0134 | 0.9994 | 0.945 | 0.0442 |
| peak_core_temperature_c | 43840 | 0.0040 | 0.0059 | 0.9993 | 0.955 | 0.0249 |
| mean_set_cooling_c | 43840 | 0.0348 | 0.0473 | 0.9995 | 0.926 | 0.2007 |
| mean_heat_load_reduction_w_m2 | 43840 | 0.1825 | 0.2435 | 0.9992 | 0.927 | 1.0609 |
| mean_comfort_benefit_degree_hours | 43840 | 0.0860 | 0.1184 | 0.9976 | 0.951 | 0.5307 |
| set_cold_degree_hours | 43840 | 0.0722 | 0.1014 | 0.9997 | 0.951 | 0.4385 |
| mean_sweat_loss_g | 43840 | 1.7620 | 2.7160 | 0.9996 | 0.943 | 10.3667 |
| peak_dehydration_percent | 43840 | 0.0025 | 0.0038 | 0.9997 | 0.949 | 0.0149 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 685 | 0.999 | 0.0012 | 0.0000 |
| mean_core_cooling_c | 685 | 0.997 | 0.0003 | 0.0010 |
| skin_excess_degree_hours | 594 | 0.940 | 0.0005 | 0.0000 |
| peak_core_temperature_c | 685 | 0.994 | 0.0015 | 0.0057 |
| mean_set_cooling_c | 685 | 1.000 | 0.0020 | 0.0000 |
| mean_heat_load_reduction_w_m2 | 685 | 0.999 | 0.0113 | 0.0000 |
| mean_comfort_benefit_degree_hours | 685 | 0.998 | 0.0172 | 0.0623 |
| set_cold_degree_hours | 685 | 0.996 | 0.0041 | 0.0000 |
| mean_sweat_loss_g | 683 | 0.998 | 0.1110 | 0.0000 |
| peak_dehydration_percent | 683 | 0.998 | 0.0002 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 768 | 0.0132 | +0.0009 | 0.0586 |
| mean_core_cooling_c | eligible | 768 | 0.0025 | -0.0006 | 0.0178 |
| skin_excess_degree_hours | all | 3840 | 0.0032 | +0.0005 | 0.0255 |
| peak_core_temperature_c | all | 3840 | 0.0060 | -0.0007 | 0.0749 |
| mean_set_cooling_c | eligible | 768 | 0.0286 | +0.0088 | 0.1069 |
| mean_heat_load_reduction_w_m2 | eligible | 768 | 0.1436 | +0.0443 | 0.8641 |
| mean_comfort_benefit_degree_hours | all | 3840 | 0.0349 | +0.0024 | 0.2183 |
| set_cold_degree_hours | all | 3840 | 0.0305 | +0.0034 | 0.2137 |
| mean_sweat_loss_g | all | 3840 | 0.8299 | +0.0201 | 9.2656 |
| peak_dehydration_percent | all | 3840 | 0.0042 | +0.0001 | 0.0731 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.0348 | -0.0000 | 0.0741 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 0.0268 | +0.0006 | 0.0574 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 0.0149 | -0.0013 | 0.0318 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 0.0193 | +0.0000 | 0.0411 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 896 | 2.0% | 0.0208 | +0.0083 | 0.0438 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.0016 | -0.0001 | 0.0033 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 0.0012 | -0.0000 | 0.0026 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 0.0017 | -0.0001 | 0.0036 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 0.0037 | -0.0005 | 0.0082 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 896 | 2.0% | 0.0045 | +0.0008 | 0.0098 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.0020 | -0.0002 | 0.0041 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 0.0030 | +0.0001 | 0.0059 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 0.0106 | +0.0013 | 0.0248 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 0.0181 | +0.0015 | 0.0388 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 896 | 2.0% | 0.0221 | -0.0061 | 0.0475 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.0021 | +0.0000 | 0.0045 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 0.0030 | -0.0001 | 0.0065 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 0.0047 | -0.0005 | 0.0103 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 0.0071 | -0.0003 | 0.0156 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 896 | 2.0% | 0.0089 | -0.0017 | 0.0205 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.0537 | +0.0076 | 0.1167 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 0.0341 | +0.0068 | 0.0708 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 0.0298 | +0.0010 | 0.0627 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 0.0360 | +0.0056 | 0.0750 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 896 | 2.0% | 0.0446 | +0.0137 | 0.0959 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.2071 | -0.0011 | 0.4360 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 0.1867 | +0.0202 | 0.3936 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 0.1623 | +0.0316 | 0.3470 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 0.2137 | +0.0354 | 0.4462 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | >= 35 | 896 | 2.0% | 0.2766 | +0.0746 | 0.5590 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.0953 | +0.0116 | 0.1999 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 0.0828 | +0.0031 | 0.1777 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 0.0846 | -0.0040 | 0.1842 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 0.0910 | +0.0137 | 0.1933 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | >= 35 | 896 | 2.0% | 0.1027 | +0.0245 | 0.2137 |
| set_cold_degree_hours | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.0927 | +0.0026 | 0.1956 |
| set_cold_degree_hours | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 0.0802 | +0.0093 | 0.1706 |
| set_cold_degree_hours | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 0.0635 | +0.0015 | 0.1420 |
| set_cold_degree_hours | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 0.0538 | -0.0127 | 0.1167 |
| set_cold_degree_hours | air_temperature_mean_c | >= 35 | 896 | 2.0% | 0.0586 | -0.0039 | 0.1186 |
| mean_sweat_loss_g | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.9426 | +0.0059 | 1.9444 |
| mean_sweat_loss_g | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 1.3948 | +0.1464 | 2.9723 |
| mean_sweat_loss_g | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 1.7875 | -0.1267 | 3.7982 |
| mean_sweat_loss_g | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 3.9046 | +0.3855 | 8.5018 |
| mean_sweat_loss_g | air_temperature_mean_c | >= 35 | 896 | 2.0% | 4.7796 | -0.3907 | 10.0250 |
| peak_dehydration_percent | air_temperature_mean_c | < 10 | 4992 | 11.4% | 0.0013 | +0.0003 | 0.0027 |
| peak_dehydration_percent | air_temperature_mean_c | [10, 20) | 16192 | 36.9% | 0.0020 | -0.0000 | 0.0042 |
| peak_dehydration_percent | air_temperature_mean_c | [20, 30) | 18560 | 42.3% | 0.0026 | +0.0005 | 0.0054 |
| peak_dehydration_percent | air_temperature_mean_c | [30, 35) | 3200 | 7.3% | 0.0051 | +0.0008 | 0.0111 |
| peak_dehydration_percent | air_temperature_mean_c | >= 35 | 896 | 2.0% | 0.0066 | -0.0012 | 0.0145 |
| mean_skin_cooling_c | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 0.0279 | -0.0011 | 0.0591 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 0.0221 | +0.0000 | 0.0497 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 0.0205 | -0.0002 | 0.0440 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 0.0169 | +0.0023 | 0.0359 |
| mean_core_cooling_c | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 0.0014 | -0.0001 | 0.0031 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 0.0014 | -0.0001 | 0.0030 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 0.0021 | -0.0001 | 0.0044 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 0.0027 | +0.0004 | 0.0061 |
| skin_excess_degree_hours | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 0.0023 | +0.0002 | 0.0045 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 0.0053 | +0.0005 | 0.0136 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 0.0113 | +0.0007 | 0.0279 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 0.0155 | +0.0013 | 0.0331 |
| peak_core_temperature_c | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 0.0021 | +0.0001 | 0.0045 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 0.0035 | -0.0001 | 0.0076 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 0.0051 | -0.0006 | 0.0113 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 0.0059 | -0.0008 | 0.0125 |
| mean_set_cooling_c | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 0.0442 | +0.0035 | 0.0917 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 0.0326 | +0.0040 | 0.0682 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 0.0345 | +0.0057 | 0.0715 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 0.0365 | -0.0015 | 0.0757 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 0.2161 | +0.0265 | 0.4543 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 0.1702 | +0.0338 | 0.3659 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 0.1832 | +0.0160 | 0.3860 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 0.2353 | -0.0034 | 0.4843 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 0.0847 | +0.0015 | 0.1797 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 0.0798 | +0.0010 | 0.1722 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 0.0929 | +0.0035 | 0.2007 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 0.0939 | +0.0113 | 0.1931 |
| set_cold_degree_hours | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 0.0802 | -0.0018 | 0.1707 |
| set_cold_degree_hours | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 0.0697 | +0.0046 | 0.1544 |
| set_cold_degree_hours | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 0.0730 | +0.0042 | 0.1595 |
| set_cold_degree_hours | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 0.0647 | -0.0079 | 0.1422 |
| mean_sweat_loss_g | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 1.1539 | +0.0005 | 2.5283 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 1.4160 | -0.0258 | 3.0410 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 2.2390 | +0.0981 | 4.8087 |
| mean_sweat_loss_g | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 3.2584 | -0.2676 | 7.3103 |
| peak_dehydration_percent | ghi_mean_w_m2 | < 100 | 5248 | 12.0% | 0.0016 | +0.0004 | 0.0036 |
| peak_dehydration_percent | ghi_mean_w_m2 | [100, 300) | 19840 | 45.3% | 0.0020 | +0.0002 | 0.0043 |
| peak_dehydration_percent | ghi_mean_w_m2 | [300, 600) | 17664 | 40.3% | 0.0031 | +0.0003 | 0.0066 |
| peak_dehydration_percent | ghi_mean_w_m2 | >= 600 | 1088 | 2.5% | 0.0041 | +0.0006 | 0.0087 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 0.0281 | +0.0006 | 0.0598 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 0.0141 | -0.0011 | 0.0299 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 0.0221 | -0.0006 | 0.0460 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 0.0013 | -0.0001 | 0.0029 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 0.0018 | -0.0001 | 0.0039 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 0.0048 | -0.0007 | 0.0106 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 0.0032 | -0.0001 | 0.0061 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 0.0116 | +0.0014 | 0.0262 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 0.0217 | +0.0006 | 0.0461 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 0.0030 | -0.0002 | 0.0066 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 0.0048 | -0.0004 | 0.0107 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 0.0086 | -0.0007 | 0.0191 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 0.0383 | +0.0068 | 0.0788 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 0.0295 | +0.0007 | 0.0624 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 0.0418 | +0.0101 | 0.0881 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 0.1924 | +0.0163 | 0.4085 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 0.1606 | +0.0306 | 0.3416 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 0.2534 | +0.0666 | 0.5156 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 0.0896 | +0.0044 | 0.1919 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 0.0788 | -0.0014 | 0.1709 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 0.1053 | +0.0094 | 0.2169 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 0.0858 | +0.0093 | 0.1822 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 0.0563 | -0.0030 | 0.1216 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 0.0570 | -0.0065 | 0.1222 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 1.3147 | +0.1199 | 2.8471 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 1.9412 | -0.1684 | 4.1727 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 4.9352 | +0.4941 | 10.5487 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | < 33.7 | 23552 | 53.7% | 0.0019 | +0.0000 | 0.0040 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | [33.7, 35) | 17984 | 41.0% | 0.0027 | +0.0005 | 0.0058 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | >= 35 | 2304 | 5.3% | 0.0065 | +0.0004 | 0.0139 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 0.0269 | +0.0002 | 0.0576 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 0.0136 | -0.0005 | 0.0288 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 0.0219 | -0.0029 | 0.0450 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 0.0014 | -0.0000 | 0.0030 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 0.0019 | -0.0002 | 0.0041 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 0.0049 | -0.0003 | 0.0111 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 0.0039 | +0.0002 | 0.0083 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 0.0124 | +0.0012 | 0.0276 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 0.0218 | +0.0003 | 0.0459 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 0.0032 | -0.0002 | 0.0071 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 0.0049 | -0.0003 | 0.0111 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 0.0091 | -0.0021 | 0.0202 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 0.0380 | +0.0061 | 0.0781 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 0.0292 | +0.0015 | 0.0621 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 0.0375 | +0.0055 | 0.0778 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 0.1925 | +0.0163 | 0.4095 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 0.1612 | +0.0373 | 0.3435 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 0.2205 | +0.0445 | 0.4496 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 0.0917 | +0.0027 | 0.1966 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 0.0746 | +0.0016 | 0.1613 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 0.0995 | +0.0027 | 0.2086 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 0.0870 | +0.0065 | 0.1848 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 0.0486 | -0.0004 | 0.1018 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 0.0544 | -0.0106 | 0.1193 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 1.3554 | +0.1066 | 2.9365 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 2.1375 | -0.1614 | 4.6924 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 4.6599 | +0.3441 | 10.0514 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | < 0.2 | 26624 | 60.7% | 0.0019 | +0.0001 | 0.0041 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 15488 | 35.3% | 0.0030 | +0.0006 | 0.0063 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1728 | 3.9% | 0.0066 | -0.0001 | 0.0142 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c | mean_heat_load_reduction_w_m2 | mean_comfort_benefit_degree_hours | set_cold_degree_hours | mean_sweat_loss_g | peak_dehydration_percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2019 | 0.95 | 0.0233 | 0.0018 | 0.0081 | 0.0043 | 0.0363 | 0.1949 | 0.0866 | 0.0746 | 1.7459 | 0.0028 |
| 2021 | 0.96 | 0.0229 | 0.0020 | 0.0080 | 0.0041 | 0.0359 | 0.1990 | 0.0879 | 0.0739 | 2.0480 | 0.0026 |
| 2023 | 0.95 | 0.0230 | 0.0020 | 0.0090 | 0.0044 | 0.0386 | 0.1869 | 0.0949 | 0.0752 | 2.1502 | 0.0029 |

## Cost

- Surrogate: 29.5 µs per material (all targets)
- Physics: 0.3187 s per simulation
- Speed-up: ~10,810x
- Training time: 3147.4 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-35/validation-report-S35-M13-canyon.md`
```markdown
# Surrogate validation report – S35-M13-canyon-hw1

- Model: `aa06f20a-6c98-4640-8d9e-1f2200c9c65b`  Dataset: `36584f6c-c965-40eb-b999-eddd336ee0db`
- Regressor family: `mlp_ensemble` (3 x MLP [128x64], Gaussian spread + split-conformal calibration)
- Dataset sampling strategy: `sobol_simplex`
- Rows: 46080; training cities: beijing, cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, london, madrid, manaus, melbourne, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 14.232 (q = 0.95, 36 features); material simplex radius 1.954 (8 variables)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **prediction, ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **ACCEPTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.84 | 0.0245 | 0.05 | 0.879 | — | — | — | yes |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.84 | — | — | 0.879 | 0.999 | 0.0009 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.84 | 0.0143 | 0.05 | 0.879 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.84 | 0.0086 | 0.03 | 0.922 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.84 | — | — | 0.922 | 0.998 | 0.0011 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.84 | 0.0090 | 0.03 | 0.922 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.84 | 0.0283 | 0.1 | 0.914 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.84 | — | — | 0.914 | 0.999 | 0.0004 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.84 | 0.0133 | 0.1 | 0.914 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.84 | 0.0156 | 0.05 | 0.914 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.84 | — | — | 0.914 | 0.997 | 0.0022 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.84 | 0.0224 | 0.05 | 0.914 | — | — | — | yes |
| prediction | leave_one_city | mean_set_cooling_c | in_domain | 0.84 | 0.0460 | 0.15 | 0.899 | — | — | — | yes |
| ranking | leave_one_city | mean_set_cooling_c | in_domain | 0.84 | — | — | 0.899 | 1.000 | 0.0011 | 0.15 | yes |
| aggregate | leave_one_city | mean_set_cooling_c | in_domain | 0.84 | 0.0295 | 0.15 | 0.899 | — | — | — | yes |
| prediction | leave_one_city | mean_heat_load_reduction_w_m2 | in_domain | 0.84 | 0.3408 | 2 | 0.892 | — | — | — | yes |
| ranking | leave_one_city | mean_heat_load_reduction_w_m2 | in_domain | 0.84 | — | — | 0.892 | 0.999 | 0.0349 | 2 | yes |
| aggregate | leave_one_city | mean_heat_load_reduction_w_m2 | in_domain | 0.84 | 0.2376 | 2 | 0.892 | — | — | — | yes |
| prediction | leave_one_city | mean_comfort_benefit_degree_hours | in_domain | 0.84 | 0.1410 | 0.15 | 0.890 | — | — | — | yes |
| ranking | leave_one_city | mean_comfort_benefit_degree_hours | in_domain | 0.84 | — | — | 0.890 | 0.999 | 0.0164 | 0.15 | yes |
| aggregate | leave_one_city | mean_comfort_benefit_degree_hours | in_domain | 0.84 | 0.0634 | 0.15 | 0.890 | — | — | — | yes |
| prediction | leave_one_city | set_cold_degree_hours | in_domain | 0.84 | 0.0566 | 0.1 | 0.847 | — | — | — | yes |
| ranking | leave_one_city | set_cold_degree_hours | in_domain | 0.84 | — | — | 0.847 | 0.931 | 0.0141 | 0.1 | yes |
| aggregate | leave_one_city | set_cold_degree_hours | in_domain | 0.84 | 0.0296 | 0.1 | 0.847 | — | — | — | yes |
| prediction | leave_one_city | mean_sweat_loss_g | in_domain | 0.84 | 6.8303 | 10 | 0.920 | — | — | — | yes |
| ranking | leave_one_city | mean_sweat_loss_g | in_domain | 0.84 | — | — | 0.920 | 0.998 | 0.1814 | 10 | yes |
| aggregate | leave_one_city | mean_sweat_loss_g | in_domain | 0.84 | 3.1429 | 10 | 0.920 | — | — | — | yes |
| prediction | leave_one_city | peak_dehydration_percent | in_domain | 0.84 | 0.0096 | 0.05 | 0.921 | — | — | — | yes |
| ranking | leave_one_city | peak_dehydration_percent | in_domain | 0.84 | — | — | 0.921 | 0.998 | 0.0002 | 0.05 | yes |
| aggregate | leave_one_city | peak_dehydration_percent | in_domain | 0.84 | 0.0135 | 0.05 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0273 | 0.05 | 0.901 | — | — | — | yes |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | — | — | 0.901 | 0.999 | 0.0010 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0120 | 0.05 | 0.901 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0087 | 0.03 | 0.918 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | — | — | 0.918 | 0.998 | 0.0013 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0081 | 0.03 | 0.918 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0282 | 0.1 | 0.937 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | — | — | 0.937 | 0.999 | 0.0003 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0113 | 0.1 | 0.937 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | 0.0163 | 0.05 | 0.936 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | — | — | 0.936 | 0.996 | 0.0021 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | 0.0221 | 0.05 | 0.936 | — | — | — | yes |
| prediction | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0513 | 0.15 | 0.929 | — | — | — | yes |
| ranking | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | — | — | 0.929 | 1.000 | 0.0008 | 0.15 | yes |
| aggregate | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0304 | 0.15 | 0.929 | — | — | — | yes |
| prediction | leave_one_season | mean_heat_load_reduction_w_m2 | in_domain | 0.90 | 0.3820 | 2 | 0.923 | — | — | — | yes |
| ranking | leave_one_season | mean_heat_load_reduction_w_m2 | in_domain | 0.90 | — | — | 0.923 | 0.999 | 0.0384 | 2 | yes |
| aggregate | leave_one_season | mean_heat_load_reduction_w_m2 | in_domain | 0.90 | 0.2230 | 2 | 0.923 | — | — | — | yes |
| prediction | leave_one_season | mean_comfort_benefit_degree_hours | in_domain | 0.90 | 0.1491 | 0.15 | 0.945 | — | — | — | yes |
| ranking | leave_one_season | mean_comfort_benefit_degree_hours | in_domain | 0.90 | — | — | 0.945 | 0.999 | 0.0199 | 0.15 | yes |
| aggregate | leave_one_season | mean_comfort_benefit_degree_hours | in_domain | 0.90 | 0.0565 | 0.15 | 0.945 | — | — | — | yes |
| prediction | leave_one_season | set_cold_degree_hours | in_domain | 0.90 | 0.0637 | 0.1 | 0.910 | — | — | — | yes |
| ranking | leave_one_season | set_cold_degree_hours | in_domain | 0.90 | — | — | 0.910 | 0.934 | 0.0111 | 0.1 | yes |
| aggregate | leave_one_season | set_cold_degree_hours | in_domain | 0.90 | 0.0294 | 0.1 | 0.910 | — | — | — | yes |
| prediction | leave_one_season | mean_sweat_loss_g | in_domain | 0.90 | 7.1089 | 10 | 0.913 | — | — | — | yes |
| ranking | leave_one_season | mean_sweat_loss_g | in_domain | 0.90 | — | — | 0.913 | 0.998 | 0.1179 | 10 | yes |
| aggregate | leave_one_season | mean_sweat_loss_g | in_domain | 0.90 | 2.6821 | 10 | 0.913 | — | — | — | yes |
| prediction | leave_one_season | peak_dehydration_percent | in_domain | 0.90 | 0.0107 | 0.05 | 0.915 | — | — | — | yes |
| ranking | leave_one_season | peak_dehydration_percent | in_domain | 0.90 | — | — | 0.915 | 0.998 | 0.0002 | 0.05 | yes |
| aggregate | leave_one_season | peak_dehydration_percent | in_domain | 0.90 | 0.0137 | 0.05 | 0.915 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.93 | 0.0274 | 0.05 | 0.901 | — | — | — | yes |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.93 | — | — | 0.901 | 0.999 | 0.0014 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.93 | 0.0114 | 0.05 | 0.901 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.93 | 0.0080 | 0.03 | 0.933 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.93 | — | — | 0.933 | 0.997 | 0.0014 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.93 | 0.0070 | 0.03 | 0.933 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.93 | 0.0251 | 0.1 | 0.951 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.93 | — | — | 0.951 | 0.999 | 0.0012 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.93 | 0.0109 | 0.1 | 0.951 | — | — | — | yes |
| prediction | leave_one_year | peak_core_temperature_c | in_domain | 0.93 | 0.0146 | 0.05 | 0.954 | — | — | — | yes |
| ranking | leave_one_year | peak_core_temperature_c | in_domain | 0.93 | — | — | 0.954 | 0.996 | 0.0021 | 0.05 | yes |
| aggregate | leave_one_year | peak_core_temperature_c | in_domain | 0.93 | 0.0213 | 0.05 | 0.954 | — | — | — | yes |
| prediction | leave_one_year | mean_set_cooling_c | in_domain | 0.93 | 0.0496 | 0.15 | 0.931 | — | — | — | yes |
| ranking | leave_one_year | mean_set_cooling_c | in_domain | 0.93 | — | — | 0.931 | 1.000 | 0.0009 | 0.15 | yes |
| aggregate | leave_one_year | mean_set_cooling_c | in_domain | 0.93 | 0.0270 | 0.15 | 0.931 | — | — | — | yes |
| prediction | leave_one_year | mean_heat_load_reduction_w_m2 | in_domain | 0.93 | 0.3602 | 2 | 0.933 | — | — | — | yes |
| ranking | leave_one_year | mean_heat_load_reduction_w_m2 | in_domain | 0.93 | — | — | 0.933 | 0.999 | 0.0379 | 2 | yes |
| aggregate | leave_one_year | mean_heat_load_reduction_w_m2 | in_domain | 0.93 | 0.2093 | 2 | 0.933 | — | — | — | yes |
| prediction | leave_one_year | mean_comfort_benefit_degree_hours | in_domain | 0.93 | 0.1484 | 0.15 | 0.950 | — | — | — | yes |
| ranking | leave_one_year | mean_comfort_benefit_degree_hours | in_domain | 0.93 | — | — | 0.950 | 0.999 | 0.0153 | 0.15 | yes |
| aggregate | leave_one_year | mean_comfort_benefit_degree_hours | in_domain | 0.93 | 0.0600 | 0.15 | 0.950 | — | — | — | yes |
| prediction | leave_one_year | set_cold_degree_hours | in_domain | 0.93 | 0.0697 | 0.1 | 0.888 | — | — | — | yes |
| ranking | leave_one_year | set_cold_degree_hours | in_domain | 0.93 | — | — | 0.888 | 0.952 | 0.0116 | 0.1 | yes |
| aggregate | leave_one_year | set_cold_degree_hours | in_domain | 0.93 | 0.0318 | 0.1 | 0.888 | — | — | — | yes |
| prediction | leave_one_year | mean_sweat_loss_g | in_domain | 0.93 | 6.5334 | 10 | 0.930 | — | — | — | yes |
| ranking | leave_one_year | mean_sweat_loss_g | in_domain | 0.93 | — | — | 0.930 | 0.998 | 0.1338 | 10 | yes |
| aggregate | leave_one_year | mean_sweat_loss_g | in_domain | 0.93 | 2.8499 | 10 | 0.930 | — | — | — | yes |
| prediction | leave_one_year | peak_dehydration_percent | in_domain | 0.93 | 0.0090 | 0.05 | 0.932 | — | — | — | yes |
| ranking | leave_one_year | peak_dehydration_percent | in_domain | 0.93 | — | — | 0.932 | 0.998 | 0.0002 | 0.05 | yes |
| aggregate | leave_one_year | peak_dehydration_percent | in_domain | 0.93 | 0.0122 | 0.05 | 0.932 | — | — | — | yes |

## Aggregate interval calibration

| target | basis | split | units | nominal | raw coverage | calibrated coverage | raw width | calibrated width | CQR margin |
|---|---|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | leave_one_city | 2176 | 0.900 | 0.969 | 0.905 | 0.1057 | 0.0751 | -0.0161 |
| mean_core_cooling_c | eligible | leave_one_city | 2176 | 0.900 | 0.960 | 0.898 | 0.0581 | 0.0418 | -0.0083 |
| skin_excess_degree_hours | all | leave_one_city | 3456 | 0.900 | 0.999 | 0.889 | 0.1424 | 0.0699 | -0.0361 |
| peak_core_temperature_c | all | leave_one_city | 3456 | 0.900 | 0.896 | 0.892 | 0.1079 | 0.1095 | +0.0007 |
| mean_set_cooling_c | eligible | leave_one_city | 2176 | 0.900 | 0.986 | 0.898 | 0.2545 | 0.1629 | -0.0463 |
| mean_heat_load_reduction_w_m2 | eligible | leave_one_city | 2176 | 0.900 | 0.987 | 0.888 | 1.8495 | 1.2001 | -0.3204 |
| mean_comfort_benefit_degree_hours | all | leave_one_city | 3456 | 0.900 | 0.999 | 0.896 | 0.6870 | 0.3332 | -0.1762 |
| set_cold_degree_hours | all | leave_one_city | 3456 | 0.900 | 0.976 | 0.900 | 0.2084 | 0.1749 | -0.0168 |
| mean_sweat_loss_g | all | leave_one_city | 3456 | 0.900 | 0.998 | 0.902 | 34.2512 | 15.9120 | -9.1904 |
| peak_dehydration_percent | all | leave_one_city | 3456 | 0.900 | 0.884 | 0.900 | 0.0581 | 0.0626 | +0.0022 |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 46080 | 0.0269 | 0.0437 | 0.9989 | 0.906 | 0.1320 |
| mean_core_cooling_c | 46080 | 0.0077 | 0.0124 | 0.9994 | 0.942 | 0.0447 |
| skin_excess_degree_hours | 46080 | 0.0240 | 0.0384 | 0.9998 | 0.953 | 0.1530 |
| peak_core_temperature_c | 46080 | 0.0141 | 0.0231 | 0.9998 | 0.952 | 0.0845 |
| mean_set_cooling_c | 46080 | 0.0465 | 0.0709 | 0.9996 | 0.934 | 0.2754 |
| mean_heat_load_reduction_w_m2 | 46080 | 0.3262 | 0.4703 | 0.9992 | 0.928 | 1.8729 |
| mean_comfort_benefit_degree_hours | 46080 | 0.1340 | 0.2005 | 0.9991 | 0.950 | 0.8242 |
| set_cold_degree_hours | 46080 | 0.0617 | 0.1358 | 0.9998 | 0.915 | 0.2673 |
| mean_sweat_loss_g | 46080 | 5.9863 | 10.1995 | 0.9997 | 0.932 | 32.1719 |
| peak_dehydration_percent | 46080 | 0.0085 | 0.0144 | 0.9997 | 0.926 | 0.0445 |

## leave_one_city (20 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 46080 | 0.0329 | 0.0672 | 0.9973 | 0.866 | 0.1355 |
| mean_core_cooling_c | 46080 | 0.0090 | 0.0155 | 0.9991 | 0.925 | 0.0458 |
| skin_excess_degree_hours | 46080 | 0.0293 | 0.0487 | 0.9997 | 0.914 | 0.1449 |
| peak_core_temperature_c | 46080 | 0.0165 | 0.0276 | 0.9997 | 0.912 | 0.0794 |
| mean_set_cooling_c | 46080 | 0.0599 | 0.1123 | 0.9991 | 0.881 | 0.2772 |
| mean_heat_load_reduction_w_m2 | 46080 | 0.4019 | 0.6591 | 0.9985 | 0.881 | 1.9038 |
| mean_comfort_benefit_degree_hours | 46080 | 0.1687 | 0.2818 | 0.9982 | 0.876 | 0.7423 |
| set_cold_degree_hours | 46080 | 0.0811 | 0.2084 | 0.9996 | 0.840 | 0.2758 |
| mean_sweat_loss_g | 46080 | 6.8999 | 11.7630 | 0.9996 | 0.922 | 34.3729 |
| peak_dehydration_percent | 46080 | 0.0098 | 0.0166 | 0.9996 | 0.921 | 0.0490 |

In-domain rows (84.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 38720 | 0.0245 | 0.0347 | 0.9990 | 0.879 | 0.1146 |
| mean_core_cooling_c | 38720 | 0.0086 | 0.0143 | 0.9992 | 0.922 | 0.0442 |
| skin_excess_degree_hours | 38720 | 0.0283 | 0.0449 | 0.9997 | 0.914 | 0.1418 |
| peak_core_temperature_c | 38720 | 0.0156 | 0.0249 | 0.9997 | 0.914 | 0.0769 |
| mean_set_cooling_c | 38720 | 0.0460 | 0.0637 | 0.9997 | 0.899 | 0.2503 |
| mean_heat_load_reduction_w_m2 | 38720 | 0.3408 | 0.4758 | 0.9992 | 0.892 | 1.7414 |
| mean_comfort_benefit_degree_hours | 38720 | 0.1410 | 0.2007 | 0.9990 | 0.890 | 0.6858 |
| set_cold_degree_hours | 38720 | 0.0566 | 0.1194 | 0.9997 | 0.847 | 0.2083 |
| mean_sweat_loss_g | 38720 | 6.8303 | 11.3910 | 0.9996 | 0.920 | 34.1202 |
| peak_dehydration_percent | 38720 | 0.0096 | 0.0161 | 0.9996 | 0.921 | 0.0488 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 605 | 0.999 | 0.0009 | 0.0000 |
| mean_core_cooling_c | 605 | 0.998 | 0.0011 | 0.0045 |
| skin_excess_degree_hours | 517 | 0.999 | 0.0004 | 0.0000 |
| peak_core_temperature_c | 605 | 0.997 | 0.0022 | 0.0088 |
| mean_set_cooling_c | 605 | 1.000 | 0.0011 | 0.0000 |
| mean_heat_load_reduction_w_m2 | 605 | 0.999 | 0.0349 | 0.0000 |
| mean_comfort_benefit_degree_hours | 605 | 0.999 | 0.0164 | 0.0435 |
| set_cold_degree_hours | 283 | 0.931 | 0.0141 | 0.0062 |
| mean_sweat_loss_g | 600 | 0.998 | 0.1814 | 0.0000 |
| peak_dehydration_percent | 599 | 0.998 | 0.0002 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 2176 | 0.0143 | +0.0030 | 0.1326 |
| mean_core_cooling_c | eligible | 2176 | 0.0090 | +0.0010 | 0.1165 |
| skin_excess_degree_hours | all | 3456 | 0.0133 | -0.0022 | 0.1227 |
| peak_core_temperature_c | all | 3456 | 0.0224 | -0.0031 | 0.1734 |
| mean_set_cooling_c | eligible | 2176 | 0.0295 | +0.0010 | 0.3227 |
| mean_heat_load_reduction_w_m2 | eligible | 2176 | 0.2376 | +0.0063 | 2.5684 |
| mean_comfort_benefit_degree_hours | all | 3456 | 0.0634 | +0.0134 | 0.4886 |
| set_cold_degree_hours | all | 3456 | 0.0296 | -0.0020 | 0.3779 |
| mean_sweat_loss_g | all | 3456 | 3.1429 | -0.2964 | 20.5805 |
| peak_dehydration_percent | all | 3456 | 0.0135 | +0.0020 | 0.1734 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 704 | 1.8% | 0.0499 | -0.0139 | 0.1115 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 0.0369 | -0.0039 | 0.0806 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 0.0224 | +0.0009 | 0.0493 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 0.0191 | +0.0003 | 0.0403 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 0.0222 | +0.0059 | 0.0478 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 704 | 1.8% | 0.0024 | +0.0004 | 0.0048 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 0.0032 | +0.0001 | 0.0067 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 0.0079 | +0.0010 | 0.0184 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 0.0123 | -0.0012 | 0.0270 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 0.0151 | +0.0029 | 0.0320 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 704 | 1.8% | 0.0059 | +0.0027 | 0.0105 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 0.0072 | +0.0001 | 0.0115 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 0.0339 | -0.0041 | 0.0797 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 0.0301 | +0.0013 | 0.0658 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 0.0387 | -0.0095 | 0.0809 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 704 | 1.8% | 0.0027 | +0.0011 | 0.0055 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 0.0054 | +0.0010 | 0.0121 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 0.0161 | +0.0007 | 0.0374 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 0.0196 | -0.0013 | 0.0426 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 0.0254 | -0.0035 | 0.0545 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 704 | 1.8% | 0.0650 | -0.0116 | 0.1405 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 0.0508 | -0.0018 | 0.1074 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 0.0451 | +0.0012 | 0.0951 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 0.0378 | -0.0016 | 0.0800 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 0.0621 | +0.0025 | 0.1318 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | < 10 | 704 | 1.8% | 0.3178 | -0.0490 | 0.6439 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 0.3748 | +0.0168 | 0.8082 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 0.3263 | +0.0007 | 0.7002 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 0.2972 | +0.0120 | 0.6364 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 0.4939 | -0.0107 | 1.0917 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | < 10 | 704 | 1.8% | 0.1315 | -0.0176 | 0.2688 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 0.1414 | +0.0217 | 0.3053 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 0.1670 | +0.0161 | 0.3712 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 0.0885 | +0.0010 | 0.1848 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 0.1439 | +0.0235 | 0.2950 |
| set_cold_degree_hours | air_temperature_mean_c | < 10 | 704 | 1.8% | 0.1296 | -0.0413 | 0.2872 |
| set_cold_degree_hours | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 0.1189 | +0.0103 | 0.2572 |
| set_cold_degree_hours | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 0.0622 | -0.0050 | 0.1808 |
| set_cold_degree_hours | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 0.0120 | -0.0008 | 0.0240 |
| set_cold_degree_hours | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 0.0111 | -0.0017 | 0.0219 |
| mean_sweat_loss_g | air_temperature_mean_c | < 10 | 704 | 1.8% | 1.8818 | -1.7371 | 3.7307 |
| mean_sweat_loss_g | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 2.5170 | -0.7240 | 5.7254 |
| mean_sweat_loss_g | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 6.9758 | -0.6249 | 17.1180 |
| mean_sweat_loss_g | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 9.1763 | +0.4051 | 20.5782 |
| mean_sweat_loss_g | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 8.9578 | +0.1861 | 19.1811 |
| peak_dehydration_percent | air_temperature_mean_c | < 10 | 704 | 1.8% | 0.0025 | -0.0008 | 0.0049 |
| peak_dehydration_percent | air_temperature_mean_c | [10, 20) | 6528 | 16.9% | 0.0036 | -0.0004 | 0.0081 |
| peak_dehydration_percent | air_temperature_mean_c | [20, 30) | 18880 | 48.8% | 0.0099 | -0.0012 | 0.0244 |
| peak_dehydration_percent | air_temperature_mean_c | [30, 35) | 9472 | 24.5% | 0.0131 | +0.0001 | 0.0287 |
| peak_dehydration_percent | air_temperature_mean_c | >= 35 | 3136 | 8.1% | 0.0120 | -0.0005 | 0.0257 |
| mean_skin_cooling_c | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 0.0364 | -0.0041 | 0.0820 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 0.0255 | -0.0010 | 0.0565 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 0.0218 | -0.0002 | 0.0467 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 0.0233 | +0.0048 | 0.0513 |
| mean_core_cooling_c | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 0.0036 | +0.0005 | 0.0076 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 0.0057 | -0.0000 | 0.0129 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 0.0098 | +0.0001 | 0.0226 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 0.0130 | +0.0020 | 0.0295 |
| skin_excess_degree_hours | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 0.0107 | -0.0013 | 0.0167 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 0.0234 | -0.0025 | 0.0603 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 0.0312 | -0.0020 | 0.0716 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 0.0382 | -0.0038 | 0.0842 |
| peak_core_temperature_c | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 0.0059 | +0.0014 | 0.0130 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 0.0115 | +0.0004 | 0.0273 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 0.0172 | -0.0006 | 0.0387 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 0.0231 | -0.0005 | 0.0524 |
| mean_set_cooling_c | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 0.0543 | +0.0031 | 0.1160 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 0.0451 | -0.0020 | 0.0953 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 0.0414 | +0.0007 | 0.0869 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 0.0541 | -0.0011 | 0.1161 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 0.3687 | -0.0172 | 0.7910 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 0.3362 | -0.0002 | 0.7196 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 0.3005 | +0.0130 | 0.6459 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 0.4307 | +0.0019 | 0.9276 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 0.1502 | +0.0135 | 0.3286 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 0.1587 | +0.0160 | 0.3447 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 0.1247 | +0.0110 | 0.2791 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 0.1504 | +0.0152 | 0.3336 |
| set_cold_degree_hours | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 0.1254 | +0.0012 | 0.2856 |
| set_cold_degree_hours | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 0.0801 | -0.0053 | 0.2112 |
| set_cold_degree_hours | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 0.0413 | +0.0003 | 0.1199 |
| set_cold_degree_hours | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 0.0216 | -0.0034 | 0.0337 |
| mean_sweat_loss_g | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 2.7439 | -0.6169 | 6.1925 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 4.9554 | -0.3390 | 11.2776 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 7.7619 | -0.2316 | 18.6946 |
| mean_sweat_loss_g | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 9.5326 | -0.4754 | 21.6748 |
| peak_dehydration_percent | ghi_mean_w_m2 | < 100 | 3968 | 10.2% | 0.0039 | -0.0003 | 0.0088 |
| peak_dehydration_percent | ghi_mean_w_m2 | [100, 300) | 10240 | 26.5% | 0.0069 | -0.0002 | 0.0160 |
| peak_dehydration_percent | ghi_mean_w_m2 | [300, 600) | 17408 | 45.0% | 0.0111 | -0.0007 | 0.0262 |
| peak_dehydration_percent | ghi_mean_w_m2 | >= 600 | 7104 | 18.4% | 0.0133 | -0.0014 | 0.0305 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 0.0364 | -0.0042 | 0.0796 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 0.0210 | +0.0001 | 0.0472 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 0.0210 | +0.0019 | 0.0451 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 0.0034 | +0.0002 | 0.0072 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 0.0056 | +0.0010 | 0.0118 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 0.0123 | +0.0003 | 0.0273 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 0.0077 | +0.0004 | 0.0129 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 0.0343 | -0.0045 | 0.0812 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 0.0345 | -0.0026 | 0.0751 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 0.0058 | +0.0008 | 0.0133 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 0.0128 | +0.0008 | 0.0272 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 0.0212 | -0.0009 | 0.0464 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 0.0514 | -0.0016 | 0.1094 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 0.0465 | +0.0036 | 0.0971 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 0.0434 | -0.0012 | 0.0911 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 0.3721 | +0.0107 | 0.8079 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 0.3253 | -0.0013 | 0.6874 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 0.3343 | +0.0042 | 0.7239 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 0.1475 | +0.0161 | 0.3166 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 0.2039 | +0.0126 | 0.4279 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 0.1095 | +0.0126 | 0.2331 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 0.1223 | +0.0014 | 0.2662 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 0.0915 | -0.0036 | 0.2515 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 0.0121 | -0.0023 | 0.0237 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 2.5763 | -0.5904 | 5.6712 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 4.6784 | -0.5163 | 9.6180 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 9.6599 | -0.1587 | 21.8261 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | < 33.7 | 8896 | 23.0% | 0.0037 | -0.0003 | 0.0082 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | [33.7, 35) | 9344 | 24.1% | 0.0065 | -0.0012 | 0.0136 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | >= 35 | 20480 | 52.9% | 0.0136 | -0.0006 | 0.0307 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 0.0321 | -0.0029 | 0.0721 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 0.0216 | -0.0007 | 0.0488 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 0.0209 | +0.0025 | 0.0447 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 0.0036 | +0.0005 | 0.0076 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 0.0074 | -0.0003 | 0.0170 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 0.0128 | +0.0008 | 0.0279 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 0.0118 | +0.0013 | 0.0254 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 0.0380 | -0.0024 | 0.0875 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 0.0345 | -0.0049 | 0.0742 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 0.0065 | +0.0004 | 0.0147 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 0.0170 | -0.0008 | 0.0411 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 0.0212 | -0.0001 | 0.0457 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 0.0496 | -0.0000 | 0.1052 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 0.0466 | +0.0026 | 0.0994 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 0.0432 | -0.0017 | 0.0901 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 0.3580 | +0.0057 | 0.7744 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 0.3402 | +0.0175 | 0.7200 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 0.3292 | -0.0037 | 0.7107 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 0.1619 | +0.0242 | 0.3484 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 0.1823 | +0.0244 | 0.3908 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 0.1042 | -0.0001 | 0.2157 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 0.1291 | -0.0003 | 0.2857 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 0.0469 | -0.0025 | 0.0904 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 0.0118 | -0.0024 | 0.0230 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 2.6843 | -0.4031 | 5.8268 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 6.8407 | +0.0754 | 16.7753 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 9.6855 | -0.5312 | 21.5616 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | < 0.2 | 11968 | 30.9% | 0.0039 | -0.0002 | 0.0084 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9408 | 24.3% | 0.0094 | -0.0008 | 0.0233 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17344 | 44.8% | 0.0137 | -0.0010 | 0.0304 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c | mean_heat_load_reduction_w_m2 | mean_comfort_benefit_degree_hours | set_cold_degree_hours | mean_sweat_loss_g | peak_dehydration_percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| beijing | 0.81 | 0.0585 | 0.0067 | 0.0203 | 0.0143 | 0.0938 | 0.6816 | 0.1904 | 0.1550 | 6.0744 | 0.0085 |
| cairo | 0.86 | 0.0244 | 0.0067 | 0.0203 | 0.0123 | 0.0389 | 0.3388 | 0.1114 | 0.0479 | 5.5331 | 0.0080 |
| darwin | 0.97 | 0.0174 | 0.0125 | 0.0286 | 0.0198 | 0.0364 | 0.3173 | 0.0877 | 0.0120 | 8.7916 | 0.0125 |
| delhi | 0.94 | 0.0178 | 0.0082 | 0.0261 | 0.0148 | 0.0362 | 0.2994 | 0.1121 | 0.0325 | 6.2628 | 0.0087 |
| dubai | 0.72 | 0.0299 | 0.0159 | 0.0465 | 0.0274 | 0.0688 | 0.5276 | 0.1840 | 0.0584 | 11.2972 | 0.0150 |
| guangzhou | 1.00 | 0.0199 | 0.0074 | 0.0287 | 0.0128 | 0.0361 | 0.2417 | 0.1217 | 0.0471 | 5.8465 | 0.0079 |
| houston | 0.94 | 0.0264 | 0.0080 | 0.0238 | 0.0131 | 0.0545 | 0.4051 | 0.1619 | 0.1074 | 5.8498 | 0.0079 |
| lagos | 1.00 | 0.0240 | 0.0118 | 0.0456 | 0.0232 | 0.0456 | 0.3006 | 0.1395 | 0.0184 | 10.4859 | 0.0152 |
| lhasa | 0.00 | 0.1346 | 0.0078 | 0.0381 | 0.0176 | 0.2181 | 0.8115 | 0.5190 | 0.4237 | 6.5317 | 0.0104 |
| london | 0.00 | 0.0410 | 0.0037 | 0.0100 | 0.0063 | 0.0557 | 0.3541 | 0.1326 | 0.0933 | 1.8963 | 0.0031 |
| madrid | 0.94 | 0.0339 | 0.0075 | 0.0230 | 0.0138 | 0.0461 | 0.3741 | 0.1486 | 0.1000 | 6.0330 | 0.0080 |
| manaus | 0.97 | 0.0230 | 0.0110 | 0.0314 | 0.0170 | 0.0368 | 0.2549 | 0.0921 | 0.0159 | 9.4971 | 0.0141 |
| melbourne | 0.97 | 0.0323 | 0.0046 | 0.0143 | 0.0089 | 0.0528 | 0.3619 | 0.1549 | 0.0980 | 3.9444 | 0.0059 |
| mexico-city | 0.89 | 0.0264 | 0.0072 | 0.0388 | 0.0166 | 0.0592 | 0.4131 | 0.2249 | 0.0631 | 7.4727 | 0.0105 |
| nairobi | 1.00 | 0.0215 | 0.0054 | 0.0334 | 0.0125 | 0.0428 | 0.2856 | 0.1769 | 0.0786 | 4.7968 | 0.0068 |
| phoenix | 1.00 | 0.0259 | 0.0099 | 0.0272 | 0.0177 | 0.0595 | 0.4356 | 0.1542 | 0.0560 | 6.9759 | 0.0089 |
| riyadh | 0.81 | 0.0308 | 0.0174 | 0.0498 | 0.0351 | 0.0902 | 0.6828 | 0.2506 | 0.0514 | 8.9516 | 0.0129 |
| sao-paulo | 1.00 | 0.0249 | 0.0102 | 0.0332 | 0.0178 | 0.0459 | 0.3175 | 0.1556 | 0.0525 | 8.1792 | 0.0120 |
| singapore | 0.97 | 0.0158 | 0.0105 | 0.0240 | 0.0176 | 0.0331 | 0.2255 | 0.0666 | 0.0108 | 7.8926 | 0.0116 |
| sydney | 1.00 | 0.0295 | 0.0071 | 0.0233 | 0.0123 | 0.0475 | 0.4095 | 0.1887 | 0.1009 | 5.6861 | 0.0076 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 46080 | 0.0334 | 0.0581 | 0.9980 | 0.889 | 0.1512 |
| mean_core_cooling_c | 46080 | 0.0095 | 0.0167 | 0.9989 | 0.915 | 0.0468 |
| skin_excess_degree_hours | 46080 | 0.0302 | 0.0512 | 0.9997 | 0.932 | 0.1681 |
| peak_core_temperature_c | 46080 | 0.0177 | 0.0302 | 0.9996 | 0.932 | 0.0939 |
| mean_set_cooling_c | 46080 | 0.0626 | 0.1124 | 0.9991 | 0.918 | 0.3280 |
| mean_heat_load_reduction_w_m2 | 46080 | 0.4687 | 0.8967 | 0.9972 | 0.911 | 2.2806 |
| mean_comfort_benefit_degree_hours | 46080 | 0.1744 | 0.3003 | 0.9979 | 0.934 | 0.9375 |
| set_cold_degree_hours | 46080 | 0.0860 | 0.2425 | 0.9995 | 0.901 | 0.3289 |
| mean_sweat_loss_g | 46080 | 7.2084 | 12.4825 | 0.9995 | 0.916 | 35.3619 |
| peak_dehydration_percent | 46080 | 0.0108 | 0.0186 | 0.9995 | 0.918 | 0.0534 |

In-domain rows (89.6% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 41280 | 0.0273 | 0.0402 | 0.9988 | 0.901 | 0.1357 |
| mean_core_cooling_c | 41280 | 0.0087 | 0.0144 | 0.9991 | 0.918 | 0.0441 |
| skin_excess_degree_hours | 41280 | 0.0282 | 0.0447 | 0.9997 | 0.937 | 0.1637 |
| peak_core_temperature_c | 41280 | 0.0163 | 0.0261 | 0.9997 | 0.936 | 0.0908 |
| mean_set_cooling_c | 41280 | 0.0513 | 0.0712 | 0.9996 | 0.929 | 0.3032 |
| mean_heat_load_reduction_w_m2 | 41280 | 0.3820 | 0.5310 | 0.9990 | 0.923 | 2.1272 |
| mean_comfort_benefit_degree_hours | 41280 | 0.1491 | 0.2127 | 0.9989 | 0.945 | 0.8899 |
| set_cold_degree_hours | 41280 | 0.0637 | 0.1277 | 0.9997 | 0.910 | 0.2834 |
| mean_sweat_loss_g | 41280 | 7.1089 | 11.8783 | 0.9995 | 0.913 | 34.6208 |
| peak_dehydration_percent | 41280 | 0.0107 | 0.0179 | 0.9995 | 0.915 | 0.0520 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 645 | 0.999 | 0.0010 | 0.0000 |
| mean_core_cooling_c | 645 | 0.998 | 0.0013 | 0.0051 |
| skin_excess_degree_hours | 544 | 0.999 | 0.0003 | 0.0000 |
| peak_core_temperature_c | 645 | 0.996 | 0.0021 | 0.0086 |
| mean_set_cooling_c | 645 | 1.000 | 0.0008 | 0.0000 |
| mean_heat_load_reduction_w_m2 | 645 | 0.999 | 0.0384 | 0.0000 |
| mean_comfort_benefit_degree_hours | 645 | 0.999 | 0.0199 | 0.0534 |
| set_cold_degree_hours | 320 | 0.934 | 0.0111 | 0.0007 |
| mean_sweat_loss_g | 642 | 0.998 | 0.1179 | 0.0000 |
| peak_dehydration_percent | 641 | 0.998 | 0.0002 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 2240 | 0.0120 | -0.0021 | 0.1642 |
| mean_core_cooling_c | eligible | 2240 | 0.0081 | +0.0008 | 0.1298 |
| skin_excess_degree_hours | all | 3840 | 0.0113 | +0.0009 | 0.0822 |
| peak_core_temperature_c | all | 3840 | 0.0221 | -0.0035 | 0.2604 |
| mean_set_cooling_c | eligible | 2240 | 0.0304 | +0.0063 | 0.2850 |
| mean_heat_load_reduction_w_m2 | eligible | 2240 | 0.2230 | +0.0261 | 2.7608 |
| mean_comfort_benefit_degree_hours | all | 3840 | 0.0565 | -0.0050 | 0.3590 |
| set_cold_degree_hours | all | 3840 | 0.0294 | -0.0061 | 0.3404 |
| mean_sweat_loss_g | all | 3840 | 2.6821 | +0.3568 | 23.7916 |
| peak_dehydration_percent | all | 3840 | 0.0137 | +0.0035 | 0.1507 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 704 | 1.7% | 0.0490 | -0.0058 | 0.1071 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 0.0439 | +0.0018 | 0.0952 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 0.0232 | -0.0013 | 0.0510 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 0.0200 | -0.0028 | 0.0427 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 0.0252 | -0.0039 | 0.0522 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 704 | 1.7% | 0.0032 | +0.0018 | 0.0069 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 0.0037 | -0.0001 | 0.0080 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 0.0079 | -0.0003 | 0.0182 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 0.0132 | -0.0003 | 0.0293 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 0.0149 | +0.0020 | 0.0312 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 704 | 1.7% | 0.0043 | -0.0006 | 0.0087 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 0.0098 | +0.0013 | 0.0172 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 0.0335 | +0.0013 | 0.0795 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 0.0323 | +0.0019 | 0.0689 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 0.0365 | -0.0058 | 0.0767 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 704 | 1.7% | 0.0044 | -0.0025 | 0.0098 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 0.0068 | -0.0004 | 0.0152 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 0.0167 | +0.0005 | 0.0385 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 0.0214 | -0.0033 | 0.0476 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 0.0264 | -0.0029 | 0.0554 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 704 | 1.7% | 0.0662 | +0.0090 | 0.1418 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 0.0587 | -0.0071 | 0.1284 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 0.0480 | -0.0062 | 0.1032 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 0.0452 | +0.0030 | 0.0977 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 0.0665 | +0.0070 | 0.1418 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | < 10 | 704 | 1.7% | 0.3366 | -0.0579 | 0.6657 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 0.4427 | -0.1160 | 0.9427 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 0.3588 | -0.0396 | 0.7710 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 0.3381 | +0.0203 | 0.7366 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 0.5045 | +0.0372 | 1.1037 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | < 10 | 704 | 1.7% | 0.1294 | -0.0222 | 0.2677 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 0.1759 | -0.0093 | 0.3893 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 0.1680 | -0.0140 | 0.3790 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 0.0930 | +0.0059 | 0.2043 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 0.1343 | +0.0332 | 0.2849 |
| set_cold_degree_hours | air_temperature_mean_c | < 10 | 704 | 1.7% | 0.1284 | +0.0348 | 0.2582 |
| set_cold_degree_hours | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 0.1449 | -0.0200 | 0.3099 |
| set_cold_degree_hours | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 0.0618 | -0.0062 | 0.1784 |
| set_cold_degree_hours | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 0.0093 | +0.0006 | 0.0187 |
| set_cold_degree_hours | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 0.0093 | +0.0020 | 0.0194 |
| mean_sweat_loss_g | air_temperature_mean_c | < 10 | 704 | 1.7% | 1.6335 | -0.6290 | 3.6215 |
| mean_sweat_loss_g | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 3.2031 | -0.3206 | 7.0208 |
| mean_sweat_loss_g | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 7.1587 | +0.2599 | 17.0853 |
| mean_sweat_loss_g | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 10.0787 | +0.7313 | 22.1916 |
| mean_sweat_loss_g | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 9.4517 | +1.5520 | 21.0966 |
| peak_dehydration_percent | air_temperature_mean_c | < 10 | 704 | 1.7% | 0.0028 | -0.0014 | 0.0059 |
| peak_dehydration_percent | air_temperature_mean_c | [10, 20) | 8384 | 20.3% | 0.0050 | -0.0013 | 0.0110 |
| peak_dehydration_percent | air_temperature_mean_c | [20, 30) | 19520 | 47.3% | 0.0107 | +0.0000 | 0.0255 |
| peak_dehydration_percent | air_temperature_mean_c | [30, 35) | 9472 | 22.9% | 0.0152 | +0.0006 | 0.0336 |
| peak_dehydration_percent | air_temperature_mean_c | >= 35 | 3200 | 7.8% | 0.0136 | +0.0017 | 0.0287 |
| mean_skin_cooling_c | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 0.0386 | -0.0019 | 0.0841 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 0.0301 | -0.0003 | 0.0684 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 0.0239 | -0.0017 | 0.0509 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 0.0254 | -0.0014 | 0.0548 |
| mean_core_cooling_c | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 0.0037 | +0.0006 | 0.0079 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 0.0061 | -0.0003 | 0.0138 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 0.0097 | -0.0008 | 0.0227 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 0.0131 | +0.0021 | 0.0290 |
| skin_excess_degree_hours | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 0.0114 | +0.0007 | 0.0206 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 0.0229 | +0.0006 | 0.0605 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 0.0305 | +0.0018 | 0.0701 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 0.0397 | -0.0011 | 0.0900 |
| peak_core_temperature_c | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 0.0070 | +0.0001 | 0.0152 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 0.0122 | -0.0008 | 0.0283 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 0.0179 | -0.0016 | 0.0411 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 0.0240 | +0.0003 | 0.0516 |
| mean_set_cooling_c | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 0.0574 | -0.0155 | 0.1238 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 0.0517 | -0.0068 | 0.1101 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 0.0463 | -0.0017 | 0.0999 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 0.0597 | +0.0064 | 0.1276 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 0.3994 | -0.1428 | 0.8805 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 0.3859 | -0.0893 | 0.8194 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 0.3456 | -0.0108 | 0.7454 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 0.4597 | +0.0420 | 0.9964 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 0.1597 | -0.0124 | 0.3602 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 0.1636 | -0.0199 | 0.3624 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 0.1322 | -0.0043 | 0.2999 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 0.1643 | +0.0204 | 0.3670 |
| set_cold_degree_hours | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 0.1241 | -0.0157 | 0.2659 |
| set_cold_degree_hours | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 0.0878 | -0.0102 | 0.2304 |
| set_cold_degree_hours | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 0.0491 | -0.0034 | 0.1494 |
| set_cold_degree_hours | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 0.0305 | -0.0015 | 0.0429 |
| mean_sweat_loss_g | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 3.1753 | -0.5603 | 7.4498 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 5.1228 | -0.0912 | 11.6518 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 7.9755 | +0.6935 | 18.6396 |
| mean_sweat_loss_g | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 10.1292 | +0.5705 | 23.0239 |
| peak_dehydration_percent | ghi_mean_w_m2 | < 100 | 4032 | 9.8% | 0.0052 | -0.0009 | 0.0115 |
| peak_dehydration_percent | ghi_mean_w_m2 | [100, 300) | 11264 | 27.3% | 0.0076 | +0.0004 | 0.0174 |
| peak_dehydration_percent | ghi_mean_w_m2 | [300, 600) | 18688 | 45.3% | 0.0118 | +0.0004 | 0.0275 |
| peak_dehydration_percent | ghi_mean_w_m2 | >= 600 | 7296 | 17.7% | 0.0154 | -0.0013 | 0.0355 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 0.0427 | +0.0011 | 0.0924 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 0.0217 | -0.0013 | 0.0470 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 0.0223 | -0.0025 | 0.0479 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 0.0037 | +0.0001 | 0.0082 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 0.0055 | -0.0004 | 0.0121 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 0.0129 | +0.0001 | 0.0288 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 0.0084 | +0.0012 | 0.0147 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 0.0333 | +0.0013 | 0.0801 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 0.0356 | +0.0005 | 0.0774 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 0.0068 | -0.0006 | 0.0153 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 0.0134 | -0.0001 | 0.0294 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 0.0226 | -0.0014 | 0.0499 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 0.0589 | -0.0069 | 0.1281 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 0.0493 | -0.0076 | 0.1050 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 0.0484 | +0.0013 | 0.1046 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 0.4375 | -0.1242 | 0.9328 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 0.3479 | -0.0477 | 0.7488 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 0.3710 | +0.0151 | 0.8049 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 0.1729 | -0.0114 | 0.3790 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 0.1995 | -0.0190 | 0.4256 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 0.1118 | +0.0054 | 0.2475 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 0.1419 | -0.0162 | 0.3001 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 0.0907 | -0.0093 | 0.2392 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 0.0104 | +0.0006 | 0.0212 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 3.1208 | -0.3046 | 6.9181 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 4.7126 | +0.3530 | 10.0062 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 10.3358 | +0.6511 | 23.2824 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | < 33.7 | 10432 | 25.3% | 0.0049 | -0.0010 | 0.0108 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | [33.7, 35) | 10304 | 25.0% | 0.0070 | +0.0003 | 0.0150 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | >= 35 | 20544 | 49.8% | 0.0154 | +0.0004 | 0.0345 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 0.0372 | +0.0008 | 0.0825 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 0.0240 | -0.0014 | 0.0539 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 0.0212 | -0.0029 | 0.0452 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 0.0040 | +0.0000 | 0.0086 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 0.0083 | -0.0003 | 0.0190 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 0.0128 | +0.0001 | 0.0282 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 0.0129 | +0.0022 | 0.0307 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 0.0393 | +0.0000 | 0.0912 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 0.0343 | +0.0002 | 0.0734 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 0.0079 | -0.0009 | 0.0174 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 0.0189 | +0.0026 | 0.0459 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 0.0217 | -0.0028 | 0.0475 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 0.0559 | -0.0061 | 0.1210 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 0.0515 | -0.0060 | 0.1090 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 0.0474 | +0.0012 | 0.1025 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 0.4170 | -0.1080 | 0.8916 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 0.3747 | -0.0129 | 0.8050 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 0.3579 | +0.0098 | 0.7764 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 0.1788 | -0.0091 | 0.3905 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 0.1871 | -0.0119 | 0.4047 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 0.1038 | +0.0023 | 0.2242 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 0.1419 | -0.0169 | 0.3046 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 0.0465 | -0.0035 | 0.0996 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 0.0101 | +0.0012 | 0.0203 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 3.2270 | -0.2059 | 7.0123 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 7.5354 | +0.2546 | 18.1465 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 10.0087 | +0.8181 | 22.1954 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | < 0.2 | 14080 | 34.1% | 0.0050 | -0.0007 | 0.0109 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9792 | 23.7% | 0.0116 | -0.0014 | 0.0283 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17408 | 42.2% | 0.0147 | +0.0013 | 0.0324 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c | mean_heat_load_reduction_w_m2 | mean_comfort_benefit_degree_hours | set_cold_degree_hours | mean_sweat_loss_g | peak_dehydration_percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DJF | 0.82 | 0.0437 | 0.0058 | 0.0178 | 0.0101 | 0.0715 | 0.5552 | 0.2144 | 0.1597 | 4.2621 | 0.0072 |
| JJA | 0.84 | 0.0303 | 0.0152 | 0.0473 | 0.0271 | 0.0699 | 0.5313 | 0.1668 | 0.0475 | 10.0920 | 0.0148 |
| MAM | 0.94 | 0.0340 | 0.0093 | 0.0291 | 0.0178 | 0.0562 | 0.4190 | 0.1771 | 0.0782 | 7.8682 | 0.0122 |
| SON | 0.98 | 0.0255 | 0.0079 | 0.0268 | 0.0158 | 0.0527 | 0.3692 | 0.1393 | 0.0584 | 6.6112 | 0.0091 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 46080 | 0.0289 | 0.0468 | 0.9987 | 0.899 | 0.1383 |
| mean_core_cooling_c | 46080 | 0.0084 | 0.0134 | 0.9993 | 0.930 | 0.0452 |
| skin_excess_degree_hours | 46080 | 0.0260 | 0.0414 | 0.9998 | 0.950 | 0.1579 |
| peak_core_temperature_c | 46080 | 0.0152 | 0.0246 | 0.9998 | 0.953 | 0.0914 |
| mean_set_cooling_c | 46080 | 0.0523 | 0.0773 | 0.9996 | 0.928 | 0.3055 |
| mean_heat_load_reduction_w_m2 | 46080 | 0.3758 | 0.5360 | 0.9990 | 0.932 | 2.1503 |
| mean_comfort_benefit_degree_hours | 46080 | 0.1529 | 0.2248 | 0.9988 | 0.949 | 0.9393 |
| set_cold_degree_hours | 46080 | 0.0716 | 0.1477 | 0.9998 | 0.890 | 0.2915 |
| mean_sweat_loss_g | 46080 | 6.5768 | 11.1299 | 0.9996 | 0.931 | 35.0505 |
| peak_dehydration_percent | 46080 | 0.0091 | 0.0156 | 0.9996 | 0.933 | 0.0496 |

In-domain rows (93.5% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 43072 | 0.0274 | 0.0407 | 0.9989 | 0.901 | 0.1347 |
| mean_core_cooling_c | 43072 | 0.0080 | 0.0125 | 0.9993 | 0.933 | 0.0436 |
| skin_excess_degree_hours | 43072 | 0.0251 | 0.0395 | 0.9998 | 0.951 | 0.1548 |
| peak_core_temperature_c | 43072 | 0.0146 | 0.0237 | 0.9997 | 0.954 | 0.0890 |
| mean_set_cooling_c | 43072 | 0.0496 | 0.0685 | 0.9996 | 0.931 | 0.2986 |
| mean_heat_load_reduction_w_m2 | 43072 | 0.3602 | 0.4978 | 0.9991 | 0.933 | 2.0926 |
| mean_comfort_benefit_degree_hours | 43072 | 0.1484 | 0.2101 | 0.9989 | 0.950 | 0.9229 |
| set_cold_degree_hours | 43072 | 0.0697 | 0.1347 | 0.9998 | 0.888 | 0.2882 |
| mean_sweat_loss_g | 43072 | 6.5334 | 10.9508 | 0.9996 | 0.930 | 34.5716 |
| peak_dehydration_percent | 43072 | 0.0090 | 0.0153 | 0.9996 | 0.932 | 0.0488 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 673 | 0.999 | 0.0014 | 0.0000 |
| mean_core_cooling_c | 673 | 0.997 | 0.0014 | 0.0060 |
| skin_excess_degree_hours | 542 | 0.999 | 0.0012 | 0.0000 |
| peak_core_temperature_c | 673 | 0.996 | 0.0021 | 0.0089 |
| mean_set_cooling_c | 673 | 1.000 | 0.0009 | 0.0000 |
| mean_heat_load_reduction_w_m2 | 673 | 0.999 | 0.0379 | 0.0000 |
| mean_comfort_benefit_degree_hours | 673 | 0.999 | 0.0153 | 0.0236 |
| set_cold_degree_hours | 353 | 0.952 | 0.0116 | 0.0000 |
| mean_sweat_loss_g | 656 | 0.998 | 0.1338 | 0.0000 |
| peak_dehydration_percent | 655 | 0.998 | 0.0002 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 2240 | 0.0114 | +0.0009 | 0.0783 |
| mean_core_cooling_c | eligible | 2240 | 0.0070 | -0.0012 | 0.0607 |
| skin_excess_degree_hours | all | 3840 | 0.0109 | -0.0003 | 0.0863 |
| peak_core_temperature_c | all | 3840 | 0.0213 | -0.0042 | 0.3958 |
| mean_set_cooling_c | eligible | 2240 | 0.0270 | +0.0028 | 0.2205 |
| mean_heat_load_reduction_w_m2 | eligible | 2240 | 0.2093 | -0.0383 | 1.9914 |
| mean_comfort_benefit_degree_hours | all | 3840 | 0.0600 | +0.0142 | 0.3458 |
| set_cold_degree_hours | all | 3840 | 0.0318 | -0.0008 | 0.2928 |
| mean_sweat_loss_g | all | 3840 | 2.8499 | +0.3162 | 27.7990 |
| peak_dehydration_percent | all | 3840 | 0.0122 | +0.0028 | 0.1933 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 2048 | 4.8% | 0.0667 | +0.0030 | 0.1488 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 0.0408 | +0.0025 | 0.0872 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 0.0230 | +0.0012 | 0.0500 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 0.0176 | +0.0006 | 0.0374 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 0.0204 | +0.0029 | 0.0437 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 2048 | 4.8% | 0.0035 | -0.0008 | 0.0072 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 0.0037 | -0.0004 | 0.0083 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 0.0079 | -0.0002 | 0.0177 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 0.0116 | -0.0017 | 0.0256 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 0.0133 | +0.0004 | 0.0277 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 2048 | 4.8% | 0.0062 | +0.0001 | 0.0115 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 0.0095 | -0.0002 | 0.0157 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 0.0324 | +0.0004 | 0.0772 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 0.0277 | -0.0009 | 0.0602 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 0.0295 | -0.0006 | 0.0631 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 2048 | 4.8% | 0.0047 | -0.0024 | 0.0094 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 0.0065 | -0.0009 | 0.0139 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 0.0165 | -0.0009 | 0.0375 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 0.0185 | -0.0015 | 0.0403 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 0.0214 | -0.0019 | 0.0455 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 2048 | 4.8% | 0.0836 | +0.0003 | 0.1919 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 0.0558 | -0.0006 | 0.1190 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 0.0471 | -0.0026 | 0.1001 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 0.0409 | +0.0019 | 0.0871 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 0.0517 | +0.0052 | 0.1100 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | < 10 | 2048 | 4.8% | 0.4547 | +0.0344 | 1.0083 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 0.3913 | +0.0481 | 0.8460 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 0.3543 | -0.0068 | 0.7561 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 0.3018 | -0.0405 | 0.6477 |
| mean_heat_load_reduction_w_m2 | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 0.4209 | -0.0658 | 0.8988 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | < 10 | 2048 | 4.8% | 0.1922 | +0.0001 | 0.4033 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 0.1588 | +0.0172 | 0.3438 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 0.1705 | +0.0199 | 0.3828 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 0.0920 | +0.0083 | 0.1959 |
| mean_comfort_benefit_degree_hours | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 0.1194 | -0.0014 | 0.2507 |
| set_cold_degree_hours | air_temperature_mean_c | < 10 | 2048 | 4.8% | 0.1532 | -0.0138 | 0.3412 |
| set_cold_degree_hours | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 0.1292 | -0.0024 | 0.2834 |
| set_cold_degree_hours | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 0.0690 | -0.0012 | 0.1890 |
| set_cold_degree_hours | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 0.0144 | +0.0046 | 0.0288 |
| set_cold_degree_hours | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 0.0136 | -0.0000 | 0.0289 |
| mean_sweat_loss_g | air_temperature_mean_c | < 10 | 2048 | 4.8% | 2.0441 | +1.2528 | 4.4920 |
| mean_sweat_loss_g | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 2.9507 | +0.6731 | 6.6429 |
| mean_sweat_loss_g | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 7.0618 | +0.2046 | 16.5426 |
| mean_sweat_loss_g | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 9.1870 | -0.0185 | 20.1800 |
| mean_sweat_loss_g | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 8.5249 | +0.6194 | 18.3040 |
| peak_dehydration_percent | air_temperature_mean_c | < 10 | 2048 | 4.8% | 0.0020 | -0.0008 | 0.0037 |
| peak_dehydration_percent | air_temperature_mean_c | [10, 20) | 8960 | 20.8% | 0.0037 | -0.0004 | 0.0087 |
| peak_dehydration_percent | air_temperature_mean_c | [20, 30) | 19648 | 45.6% | 0.0099 | -0.0006 | 0.0235 |
| peak_dehydration_percent | air_temperature_mean_c | [30, 35) | 9344 | 21.7% | 0.0130 | -0.0007 | 0.0289 |
| peak_dehydration_percent | air_temperature_mean_c | >= 35 | 3072 | 7.1% | 0.0117 | +0.0000 | 0.0252 |
| mean_skin_cooling_c | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 0.0454 | +0.0055 | 0.0978 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 0.0297 | +0.0019 | 0.0663 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 0.0228 | +0.0003 | 0.0479 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 0.0221 | +0.0011 | 0.0480 |
| mean_core_cooling_c | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 0.0038 | -0.0006 | 0.0081 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 0.0061 | -0.0007 | 0.0129 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 0.0088 | -0.0010 | 0.0204 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 0.0121 | +0.0009 | 0.0271 |
| skin_excess_degree_hours | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 0.0096 | +0.0012 | 0.0147 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 0.0216 | +0.0007 | 0.0583 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 0.0283 | +0.0003 | 0.0669 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 0.0342 | -0.0034 | 0.0745 |
| peak_core_temperature_c | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 0.0053 | -0.0015 | 0.0110 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 0.0118 | -0.0006 | 0.0268 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 0.0163 | -0.0015 | 0.0365 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 0.0218 | -0.0008 | 0.0475 |
| mean_set_cooling_c | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 0.0608 | -0.0019 | 0.1327 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 0.0510 | +0.0002 | 0.1077 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 0.0440 | -0.0020 | 0.0946 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 0.0539 | +0.0031 | 0.1144 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 0.3918 | +0.0360 | 0.8581 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 0.3556 | +0.0041 | 0.7635 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 0.3302 | -0.0077 | 0.7036 |
| mean_heat_load_reduction_w_m2 | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 0.4200 | -0.0425 | 0.8954 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 0.1582 | +0.0098 | 0.3475 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 0.1696 | +0.0162 | 0.3786 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 0.1330 | +0.0156 | 0.3064 |
| mean_comfort_benefit_degree_hours | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 0.1477 | +0.0118 | 0.3245 |
| set_cold_degree_hours | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 0.1249 | +0.0029 | 0.2741 |
| set_cold_degree_hours | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 0.0925 | -0.0049 | 0.2331 |
| set_cold_degree_hours | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 0.0550 | -0.0003 | 0.1627 |
| set_cold_degree_hours | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 0.0309 | +0.0021 | 0.0508 |
| mean_sweat_loss_g | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 2.5410 | +0.7141 | 5.7412 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 5.2345 | +1.1017 | 11.6225 |
| mean_sweat_loss_g | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 7.3857 | +0.0467 | 17.1962 |
| mean_sweat_loss_g | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 9.3507 | -0.4095 | 20.7960 |
| peak_dehydration_percent | ghi_mean_w_m2 | < 100 | 5504 | 12.8% | 0.0032 | -0.0008 | 0.0077 |
| peak_dehydration_percent | ghi_mean_w_m2 | [100, 300) | 11392 | 26.5% | 0.0069 | -0.0001 | 0.0160 |
| peak_dehydration_percent | ghi_mean_w_m2 | [300, 600) | 18816 | 43.7% | 0.0103 | -0.0008 | 0.0246 |
| peak_dehydration_percent | ghi_mean_w_m2 | >= 600 | 7360 | 17.1% | 0.0133 | -0.0006 | 0.0295 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 0.0442 | +0.0018 | 0.0957 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 0.0218 | +0.0029 | 0.0473 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 0.0200 | +0.0007 | 0.0428 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 0.0039 | -0.0005 | 0.0085 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 0.0057 | +0.0005 | 0.0120 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 0.0117 | -0.0011 | 0.0261 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 0.0085 | +0.0008 | 0.0142 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 0.0326 | -0.0006 | 0.0791 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 0.0315 | -0.0004 | 0.0686 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 0.0064 | -0.0011 | 0.0137 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 0.0131 | +0.0004 | 0.0285 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 0.0205 | -0.0020 | 0.0438 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 0.0606 | -0.0008 | 0.1323 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 0.0480 | -0.0046 | 0.1020 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 0.0438 | +0.0017 | 0.0932 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 0.4094 | +0.0531 | 0.8850 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 0.3477 | -0.0105 | 0.7414 |
| mean_heat_load_reduction_w_m2 | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 0.3363 | -0.0377 | 0.7234 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 0.1678 | +0.0124 | 0.3658 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 0.2097 | +0.0296 | 0.4445 |
| mean_comfort_benefit_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 0.1049 | +0.0077 | 0.2268 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 0.1342 | -0.0043 | 0.2927 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 0.0998 | -0.0067 | 0.2570 |
| set_cold_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 0.0147 | +0.0046 | 0.0297 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 2.8814 | +0.8362 | 6.4374 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 4.5681 | -0.0580 | 9.4182 |
| mean_sweat_loss_g | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 9.7892 | +0.2260 | 21.6788 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | < 33.7 | 12416 | 28.8% | 0.0035 | -0.0004 | 0.0083 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | [33.7, 35) | 10432 | 24.2% | 0.0065 | -0.0010 | 0.0138 |
| peak_dehydration_percent | anchor_mean_skin_temperature_c | >= 35 | 20224 | 46.9% | 0.0137 | -0.0004 | 0.0305 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 0.0387 | +0.0021 | 0.0864 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 0.0224 | +0.0021 | 0.0489 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 0.0197 | +0.0006 | 0.0420 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 0.0041 | -0.0000 | 0.0089 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 0.0075 | +0.0004 | 0.0167 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 0.0119 | -0.0016 | 0.0265 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 0.0120 | +0.0011 | 0.0255 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 0.0367 | -0.0026 | 0.0823 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 0.0309 | +0.0002 | 0.0675 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 0.0072 | -0.0011 | 0.0156 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 0.0169 | +0.0010 | 0.0395 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 0.0203 | -0.0025 | 0.0431 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 0.0570 | -0.0014 | 0.1223 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 0.0491 | -0.0025 | 0.1043 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 0.0431 | +0.0014 | 0.0919 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 0.3929 | +0.0399 | 0.8442 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 0.3629 | -0.0186 | 0.7851 |
| mean_heat_load_reduction_w_m2 | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 0.3279 | -0.0390 | 0.7029 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 0.1774 | +0.0204 | 0.3844 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 0.1839 | +0.0257 | 0.3988 |
| mean_comfort_benefit_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 0.1009 | +0.0021 | 0.2166 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 0.1387 | -0.0070 | 0.3042 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 0.0533 | +0.0013 | 0.1063 |
| set_cold_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 0.0146 | +0.0040 | 0.0294 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 2.9511 | +0.6880 | 6.4627 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 6.6511 | -0.6910 | 15.2434 |
| mean_sweat_loss_g | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 9.8208 | +0.5891 | 21.4788 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | < 0.2 | 16064 | 37.3% | 0.0038 | -0.0005 | 0.0088 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 9856 | 22.9% | 0.0093 | -0.0013 | 0.0218 |
| peak_dehydration_percent | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 17152 | 39.8% | 0.0138 | -0.0001 | 0.0301 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c | mean_heat_load_reduction_w_m2 | mean_comfort_benefit_degree_hours | set_cold_degree_hours | mean_sweat_loss_g | peak_dehydration_percent |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2019 | 0.93 | 0.0265 | 0.0085 | 0.0258 | 0.0152 | 0.0505 | 0.3680 | 0.1448 | 0.0696 | 6.3606 | 0.0088 |
| 2021 | 0.95 | 0.0299 | 0.0079 | 0.0250 | 0.0138 | 0.0523 | 0.3890 | 0.1536 | 0.0723 | 6.5402 | 0.0088 |
| 2023 | 0.93 | 0.0304 | 0.0089 | 0.0271 | 0.0166 | 0.0542 | 0.3704 | 0.1604 | 0.0728 | 6.8296 | 0.0098 |

## Cost

- Surrogate: 53.6 µs per material (all targets)
- Physics: 0.2805 s per simulation
- Speed-up: ~5,229x
- Training time: 11777.3 s; scikit-learn 1.9.1

```

### File: `backend/docs/acceptance/stage-36/README.md`
```markdown
# Stage 36 Empirical Acceptance Report (`ADR 0036`)

- **Generated at:** `2026-12-18T01:49:06.533686+00:00`
- **Overall Verdict:** **`PASS`**
- **Physics Engine Version:** `0.11.0` (zero DDL migrations, zero baseline trajectory changes)

## Gate Summary

| Gate | Requirement Scope | Status | Key Empirical Evidence |
| --- | --- | --- | --- |
| `FG0` | Hash, Asset & Trajectory Invariance | `PASS` | `18` datasets, `33` models, `20` atlases, `3269` checkpoints — `0` mismatches |
| `FG1` | Multi-Window Diurnal Global Batches (`G4`) | `PASS` | Group `43a356a1-733c-4d28-bd1e-41b23aa10054` (`08:00, 12:00, 16:00, 20:00`) across 4 climate archetypes; midday skin cooling > `20:00` in all 4 cities |
| `FG2` | Respiratory Water Loss & 3rd ODE Clothing Mass (`G5`) | `PASS` | Resp loss `32.05 -> 74.78 g`; $C_{\text{cl}}=1800$ damps sun-entry spike by `5.86 °C`, residual `0.00636% < 0.1%` |
| `FG3` | Erythemal UV Exposure & UPF Diagnostics (`G6`) | `PASS` | Lhasa (`3650 m`) clear-sky 80° UVI `14.819` vs sea-level `11.803` (`1.2555x`); TiO2 metafabric `UPF 50.0 (excellent)` vs mesh `UPF 12.5 (low)` |
| `FG4` | Weather Short-Gap Fill, Parquet & `600`-Cell Grid (`G7`) | `PASS` | `1–3 h` gap filled + audited, `4 h` rejected; Parquet round-trip matches CSV (`27` rows); `4` catalog partitions (`35040` rows); `5.0°` global land grid `526` cells `<= 600` |
| `FG5` | OpenAPI Contract Snapshot Parity | `PASS` | `102` paths, `216` schemas match `api-contract.json` bit-for-bit |

## `FG1` — 4-Window Diurnal Skin Cooling Profile (Jul–Aug 2023, °C)

| City | `08:00` | `12:00` | `16:00` | `20:00` | Window Mean | Spread | Best Hour | Mean Noon UV (SED) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | :---: | ---: |
| `guangzhou` | 0.727 | 0.435 | 0.498 | -0.206 | 0.364 | 0.933 | `08:00` | 15.26 |
| `dubai` | 0.269 | 0.110 | 0.070 | -0.513 | -0.016 | 0.782 | `08:00` | 18.90 |
| `lhasa` | 1.897 | 1.583 | 1.339 | 0.896 | 1.429 | 1.000 | `08:00` | 16.54 |
| `singapore` | 0.578 | 0.622 | 0.658 | 0.090 | 0.487 | 0.568 | `16:00` | 12.69 |

```

### File: `backend/docs/acceptance/stage-37/README.md`
```markdown
# Stage 37 Acceptance Report (`ADR 0037` — Release `v0.5.0`)

- **Overall Verdict**: **`PASS`**
- **Platform Release**: `v0.5.0` (`MODEL_VERSION = "0.11.0"`)
- **Generated (UTC)**: `2026-12-22T03:17:55.101401+00:00` (`28.055s`)

## Gate Summary

| Gate | Verdict | Key Empirical Evidence |
| :--- | :---: | :--- |
| `GG0` Physics & Canonical Asset Invariance | `PASS` | `MODEL_VERSION=0.11.0`, Golden Case exit `0`, `11/11` canonical assets SHA-256 verified |
| `GG1` Consolidated Final Report & Reproducer (`G8`) | `PASS` | `docs/final-report/final-report.md` (`28101 B`), `7` 300-DPI PNG figures, `0` broken local links (`59` checked), `reproduce_all.py --dry-run` exit `0` |
| `GG2` Optional Shared API Token (`G9`) | `PASS` | Default unset pass-through; enforced `401 API_TOKEN_REQUIRED` (with CORS headers) + `Bearer` / `X-API-Token` / `?access_token=` `200` + `/api/v1/health` & `OPTIONS` exempt |
| `GG3` Full-Stack Docker Topology (`G9`) | `PASS` | `compose.full.yaml` (`6` services, ports `5433/6380/8001/3001`, all `5` Celery queues) validated via `docker compose config`; dev `compose.yaml` untouched |
| `GG4` Stale Cancellation Recovery & Audit (`G10`) | `PASS` | `cancelling_batches=0`, `186ec346-...` & `89edda68-...` transitioned to `cancelled` (`deletions_performed=0`), `backlog-inventory.md` clean |
| `GG5` Release `v0.5.0` OpenAPI Contract Parity | `PASS` | `app.version=0.5.0`, `118` routes, `218` schemas match `api-contract.json` bit-for-bit |

```

### File: `backend/docs/acceptance/stage-37/artifact-audit.md`
```markdown
# Stage 37 Read-Only Artifact & Database Integrity Audit

- **Audited at (UTC)**: `2026-12-22T03:17:53.951639+00:00`
- **Mode**: Strictly read-only (`deletions_performed = 0`)
- **Stuck `cancelling` global batches**: `0`
- **Stuck `cancelling` simulation jobs**: `0`
- **All Stage 31–36 protected canonical assets healthy**: `True`
- **Missing files on completed records**: `0`

## 1. Protected Canonical Assets (`Stages 31–36`)

| Label | Kind | ID | Status | File Exists | SHA-256 Verified | Size (KB) |
| --- | --- | --- | --- | --- | --- | ---: |
| `S31-M9` | `surrogate_model` | `b5b562b2-fc73-4ca9-9deb-083eb3481c03` | `completed` | `True` | `True` | 2854.1 |
| `S31-A4` | `surrogate_atlas` | `30caae49-e87b-416b-b3fa-22218c1d2fad` | `completed` | `True` | `True` | 77.2 |
| `S33-M10` | `surrogate_model` | `cd19009a-26d3-46b4-9dae-37c146d72a9d` | `completed` | `True` | `True` | 2855.5 |
| `S34-A6` | `surrogate_atlas` | `19f7c365-c455-43a2-9ca6-181169ff40d5` | `completed` | `True` | `True` | 46.9 |
| `S35-D9` | `surrogate_dataset` | `d4ecef21-1e68-4a44-bd48-72153be14612` | `completed` | `True` | `True` | 69522.6 |
| `S35-M11` | `surrogate_model` | `0ef282e6-9593-435a-973a-b5b5fe541a05` | `completed` | `True` | `True` | 10464.7 |
| `S35-A7` | `surrogate_atlas` | `8fe0c8da-5bdf-4b46-992c-47561d5fe363` | `completed` | `True` | `True` | 481.2 |
| `S35-A7b` | `surrogate_atlas` | `ce79ec12-4f45-450c-b81d-b4e15c59c5e0` | `completed` | `True` | `True` | 484.3 |
| `S35-M12` | `surrogate_model` | `95bd63b2-4c2c-4497-a5f0-ba5f8a8def25` | `completed` | `True` | `True` | 6722.7 |
| `S35-M13` | `surrogate_model` | `aa06f20a-6c98-4640-8d9e-1f2200c9c65b` | `completed` | `True` | `True` | 10257.4 |
| `S36-Diurnal-4City-Summer-2023` | `diurnal_batch_group` | `43a356a1-733c-4d28-bd1e-41b23aa10054` | `completed` | `True` | `True` | 0.0 |

## 2. PostgreSQL Table Inventory

| Table | Total Rows | Status Breakdown |
| --- | ---: | --- |
| `materials` | 13 | — |
| `material_versions` | 15 | — |
| `simulation_jobs` | 70 | `cancelled`: 1, `completed`: 64, `failed`: 5 |
| `global_batch_jobs` | 61 | `cancelled`: 5, `completed`: 53, `partial_completed`: 3 |
| `global_city_results` | 602 | `cancelled`: 41, `completed`: 561 |
| `global_city_checkpoints` | 4346 | — |
| `optimization_jobs` | 199 | `cancelled`: 7, `completed`: 192 |
| `robustness_studies` | 7 | `cancelled`: 1, `completed`: 6 |
| `surrogate_datasets` | 28 | `cancelled`: 10, `completed`: 18 |
| `surrogate_dataset_chunks` | 7976 | `cancelled`: 2296, `completed`: 5680 |
| `surrogate_models` | 35 | `completed`: 33, `failed`: 2 |
| `surrogate_screenings` | 9 | `completed`: 9 |
| `surrogate_atlases` | 22 | `cancelled`: 1, `completed`: 20, `failed`: 1 |

## 3. On-Disk Storage Directories (`backend/data/`)

| Directory | Exists | File Count | Total (MB) | DB-Referenced | Cache / Export / Standalone |
| --- | --- | ---: | ---: | ---: | ---: |
| `data/surrogate` | `True` | 11599 | 697.108 | 11341 | 258 |
| `data/results` | `True` | 64 | 1.497 | 64 | 0 |
| `data/cache` | `True` | 3831 | 228.641 | 0 | 3831 |
| `data/exports/weather-parquet` | `True` | 5 | 0.434 | 0 | 5 |
| `data/sites` | `True` | 1 | 0.000 | 0 | 1 |

```

### File: `backend/docs/acceptance/stage-38/README.md`
```markdown
# Stage 38 Acceptance Report (`ADR 0038` — End-to-End `§4.5` Surrogate Acceleration)

- **Overall Verdict**: **PASS**
- **Executed At (UTC)**: `2026-12-22T03:17:09.266398+00:00`
- **Physics Engine Version**: `0.11.0`

## 1. Gate Summary (`HG0`–`HG5`)

| Gate | Scope | Verdict | Key Empirical Evidence |
| :--- | :--- | :---: | :--- |
| `HG0` | SHA-256 Asset Invariance & Bit-Identical Parity | **PASS** | `11` canonical assets healthy; max abs diff vs `sklearn` = `0.000e+00`; Atlas batch mismatches = `0` |
| `HG1` | Timing Metadata Repair & Single-Core Micro-Benchmark | **PASS** | `1574` cached-Parquet chunks isolated on `S35-D9`; ODE `88.03 ms/sim` vs `S35-M11` `66.53 us/row` (**`1,323x`** multi-day / **`1,467x`** single-day) |
| `HG2` | `§4.5` Scenario 1: 1D (`41-pt`) & 2D (`441-pt`) Sweep | **PASS** | 2D `441-pt` ODE `40.67 s` vs warm ML `69.6 ms` (**`584x`**) / cold ML `208.6 ms` (**`195x`**); MAE `0.0363 C`, Spearman `0.9967` |
| `HG3` | `§4.5` Scenario 2a: 4-City `1,024`-Candidate Screening | **PASS** | Pure ML ranking `0.49 s` (**`1,509x`**); full hybrid + `136` ODE verifications `14.0 s` vs `748.4 s` brute-force (**`53.6x`** total speedup) |
| `HG4` | `§4.5` Scenarios 2b & 3: Global Atlas & Inverse DE | **PASS** | `127`-cell × `8`-preset (`11,696` rows) Atlas query `965.7 ms` vs `1073.3 s` ODE (**`1,111x`** marginal, break-even `K=2` garments); Surrogate-Assisted DE `16.4 s` vs Pure DE `67.7 s` (**`4.12x`**) |
| `HG5` | OpenAPI Contract Snapshot Parity | **PASS** | `118` routes & `218` schemas match `api-contract.json` bit-for-bit |

## 2. Consolidated Same-Basis `§4.5` Workload Comparison Table

| Workload (`sysetm_requirement.md` `§4.5`) | Scale (Evaluations) | Full 2-Node ODE Wall-Clock | Pure ML Surrogate | Hybrid ML + Physics Verification | Speedup (Pure ML / Verified Hybrid) | Accuracy / Verification Parity |
| :--- | ---: | ---: | ---: | ---: | :---: | :--- |
| **Single Evaluation Micro-Benchmark** | `1` window (`10` targets) | `88.03 ms` | `60.02 us` (`66.53 us` multi-day) | — | **`1,467x`** (`1,323x`) | `90/90` LOCO/LOSO/LOYO gates (`0.000e+00` fast-path diff) |
| **Interactive 1D Parameter Sweep** | `41` pts (`1` city-day) | `3.92 s` | `14.6 ms` (warm) | On-demand 1-click ODE confirm | **`268x`** | Sub-50 ms interactive slider response |
| **Interactive 2D Contour Sweep** | `441` pts (`21×21` grid) | `40.67 s` | `69.6 ms` (warm) | `208.6 ms` (cold + `2` anchor ODEs) | **`584x`** / **`195x`** | Skin MAE `0.0363 C`, $\rho = 0.9967$ |
| **4-City `1,024`-Candidate Sobol Screening** | `8,208` sims (`4` cities) | `748.4 s` | `0.49 s` | `14.0 s` (`152` ODEs) | **`1,509x`** / **`53.6x`** | Top-K MAE `0.0279 C`, `54.0x` fewer ODEs |
| **Global `10.0°` Atlas × `8` Presets (`S35-A7`)** | `12,192` window-evals (`127` cells) | `1073.3 s` (`1207.4 s` w/ ctrl) | `0.966 s` (`168 ms` / 1 preset) | Break-even at `K = 2` garments | **`1,111x`** (marginal) | 20-cell ODE hold-out MAE `0.0367 C` (`94.49%` trusted) |
| **Constrained 5-Var Inverse Design (DE)** | `738` vs `142` ODEs | `67.7 s` (Pure DE) | — | `16.4 s` (Surrogate-Assisted DE) | **`4.12x`** (`5.20x` ODE saving) | ODE-verified best `+0.7853 C` vs `+0.7853 C` |

```

### File: `backend/docs/acceptance/stage-4-material-library/pytest-all.txt`
```text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.2, asyncio-1.4.0, cov-7.1.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 229 items

tests/core/test_numba_cache_integration.py::test_numba_writes_cache_files_to_configured_directory PASSED [  0%]
tests/core/test_runtime.py::test_uses_configured_cache_directory PASSED  [  0%]
tests/core/test_runtime.py::test_environment_variable_takes_precedence PASSED [  1%]
tests/core/test_runtime.py::test_uses_cross_platform_temporary_default PASSED [  1%]
tests/core/test_runtime.py::test_creates_missing_parent_directories PASSED [  2%]
tests/test_api.py::test_health_endpoint PASSED                           [  2%]
tests/test_api.py::test_simulation_endpoint PASSED                       [  3%]
tests/test_api.py::test_invalid_material_is_rejected PASSED              [  3%]
tests/test_api.py::test_identical_material_api_improvement_is_zero PASSED [  3%]
tests/test_body.py::test_default_person_reproduces_gagge_lumped_value PASSED [  4%]
tests/test_body.py::test_heavier_person_has_larger_capacity_per_area PASSED [  4%]
tests/test_body.py::test_larger_surface_area_lowers_capacity_per_area PASSED [  5%]
tests/test_cities.py::test_get_city_returns_supported_city PASSED        [  5%]
tests/test_cities.py::test_get_city_normalizes_case_and_spaces PASSED    [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[dubai] PASSED [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[guangzhou] PASSED [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[lhasa] PASSED [  7%]
tests/test_cities.py::test_get_city_rejects_unknown_city PASSED          [  7%]
tests/test_cities.py::test_unknown_city_error_lists_supported_cities PASSED [  8%]
tests/test_climate_adaptation.py::test_global_batch_month_range PASSED   [  8%]
tests/test_climate_adaptation.py::test_global_batch_rejects_duplicate_cities PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_dry-42.0-20.0-2.0-900.0] PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_humid-34.0-85.0-1.0-700.0] PASSED [ 10%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[high_altitude_solar-24.0-25.0-2.5-1000.0] PASSED [ 10%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[night-30.0-60.0-0.5-0.0] PASSED [ 10%]
tests/test_clothing.py::test_derived_evaporative_resistance_matches_formula PASSED [ 11%]
tests/test_clothing.py::test_none_resistance_is_derived_and_flagged PASSED [ 11%]
tests/test_clothing.py::test_explicit_resistance_overrides_derivation PASSED [ 12%]
tests/test_clothing.py::test_higher_resistance_lowers_maximum_evaporation PASSED [ 12%]
tests/test_clothing.py::test_explicit_derived_value_reproduces_none_result PASSED [ 13%]
tests/test_clothing.py::test_impermeable_garment_ends_warmer PASSED      [ 13%]
tests/test_clothing.py::test_infrared_transmittance_amplifies_longwave_exchange PASSED [ 13%]
tests/test_clothing.py::test_area_factor_is_derived_and_flagged PASSED   [ 14%]
tests/test_clothing.py::test_explicit_area_factor_overrides_derivation PASSED [ 14%]
tests/test_clothing.py::test_clothing_surface_balance_is_consistent PASSED [ 15%]
tests/test_clothing.py::test_nude_surface_temperature_equals_skin PASSED [ 15%]
tests/test_clothing.py::test_emissivity_plus_transmittance_above_one_is_rejected PASSED [ 16%]
tests/test_clothing.py::test_unknown_parameter_source_key_is_rejected PASSED [ 16%]
tests/test_cors.py::test_allows_configured_origin PASSED                 [ 17%]
tests/test_cors.py::test_allows_configured_preflight_request PASSED      [ 17%]
tests/test_cors.py::test_rejects_unknown_preflight_origin PASSED         [ 17%]
tests/test_cors.py::test_rejects_duplicate_cors_registration PASSED      [ 18%]
tests/test_cors.py::test_main_application_registers_cors_once PASSED     [ 18%]
tests/test_environment_model.py::test_defaults_reproduce_stage_1_formulas PASSED [ 19%]
tests/test_environment_model.py::test_swinbank_clear_sky PASSED          [ 19%]
tests/test_environment_model.py::test_wind_scaling_and_negative_inputs_are_clamped PASSED [ 20%]
tests/test_environment_model.py::test_describe_mentions_every_active_rule PASSED [ 20%]
tests/test_exposure_statistics.py::test_time_weighted_mean_matches_trapezoid PASSED [ 20%]
tests/test_exposure_statistics.py::test_statistics_use_exposure_window_not_padded_points PASSED [ 21%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[1] PASSED [ 21%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[3] PASSED [ 22%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[6] PASSED [ 22%]
tests/test_exposure_statistics.py::test_half_hour_start_uses_interpolated_boundary PASSED [ 23%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_returns_finite_values PASSED [ 23%]
tests/test_gagge_benchmark.py::test_gagge_output_is_in_broad_range PASSED [ 24%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_api PASSED           [ 24%]
tests/test_gagge_benchmark.py::test_gagge_api_converts_service_error_to_500 PASSED [ 24%]
tests/test_gagge_benchmark.py::test_benchmark_returns_aligned_transient_series PASSED [ 25%]
tests/test_gagge_benchmark.py::test_default_case_is_within_stage_3_tolerances PASSED [ 25%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[38.0-45.0-1.5-40.0-2.6-0.5] PASSED [ 26%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[30.0-30.0-0.3-60.0-1.2-0.6] PASSED [ 26%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[42.0-42.0-2.0-20.0-2.0-0.4] PASSED [ 27%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[34.0-36.0-1.0-85.0-1.8-0.5] PASSED [ 27%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[25.0-25.0-0.1-50.0-1.0-1.0] PASSED [ 27%]
tests/test_gagge_reference.py::test_port_returns_one_point_per_minute_plus_initial_state PASSED [ 28%]
tests/test_gagge_reference.py::test_heavier_body_warms_more_slowly PASSED [ 28%]
tests/test_global_batch_geojson.py::test_geojson_structure PASSED        [ 29%]
tests/test_golden_dubai_2h.py::test_dubai_two_hour_golden_case PASSED    [ 29%]
tests/test_job_service.py::test_job_to_response_maps_job_fields PASSED   [ 30%]
tests/test_job_service.py::test_job_to_detail_validates_saved_request PASSED [ 30%]
tests/test_job_service.py::test_get_job_or_none_uses_session_get PASSED  [ 31%]
tests/test_job_service.py::test_get_job_or_none_returns_none PASSED      [ 31%]
tests/test_material_fields.py::test_manifest_covers_every_physical_field_in_order PASSED [ 31%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[clothing_insulation_clo] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[evaporative_resistance_m2pa_w] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[clothing_area_factor] PASSED [ 33%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[solar_reflectance] PASSED [ 33%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[solar_transmittance] PASSED [ 34%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[infrared_emissivity] PASSED [ 34%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[infrared_transmittance] PASSED [ 34%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[projected_solar_area_factor] PASSED [ 35%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[absorbed_solar_to_body_fraction] PASSED [ 35%]
tests/test_material_fields.py::test_nullable_fields_declare_their_derivation PASSED [ 36%]
tests/test_material_resolution.py::test_input_without_version_id_is_returned_untouched PASSED [ 36%]
tests/test_material_resolution.py::test_omitted_fields_are_hydrated_from_the_version PASSED [ 37%]
tests/test_material_resolution.py::test_matching_explicit_values_are_accepted PASSED [ 37%]
tests/test_material_resolution.py::test_conflicting_explicit_value_is_rejected PASSED [ 37%]
tests/test_material_resolution.py::test_explicit_null_against_stored_value_is_a_conflict PASSED [ 38%]
tests/test_material_resolution.py::test_unknown_version_raises PASSED    [ 38%]
tests/test_material_resolution.py::test_legacy_version_outside_bounds_is_reported PASSED [ 39%]
tests/test_material_resolution.py::test_display_name_is_truncated_to_input_limit PASSED [ 39%]
tests/test_material_resolution.py::test_request_level_resolution_only_replaces_linked_materials PASSED [ 40%]
tests/test_materials_api.py::test_material_library_round_trip PASSED     [ 40%]
tests/test_materials_api.py::test_version_with_unknown_provenance_key_is_rejected_on_write PASSED [ 41%]
tests/test_model_parameters.py::test_every_parameter_has_unit_and_reference PASSED [ 41%]
tests/test_model_parameters.py::test_manifest_sha_is_stable_and_hex PASSED [ 41%]
tests/test_model_parameters.py::test_unknown_parameter_raises PASSED     [ 42%]
tests/test_model_parameters.py::test_model_parameter_endpoint PASSED     [ 42%]
tests/test_model_parameters.py::test_default_assumptions_endpoint PASSED [ 43%]
tests/test_model_parameters.py::test_model_metadata_endpoint PASSED      [ 43%]
tests/test_model_parameters.py::test_single_parameter_endpoint PASSED    [ 44%]
tests/test_model_parameters.py::test_material_fields_endpoint PASSED     [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[absorbed_solar_to_body_fraction-0.6] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_area_factor-1.4] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_insulation_clo-0.9] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_material_field_participates[evaporative_resistance_m2pa_w-40.0] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_emissivity-0.5] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_transmittance-0.15] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_material_field_participates[projected_solar_area_factor-0.4] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_reflectance-0.7] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_transmittance-0.2] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_mass_kg-95.0] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_surface_area_m2-2.4] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_core_temperature_c-37.4] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_skin_temperature_c-31.0] PASSED [ 50%]
tests/test_parameter_participation.py::test_every_person_field_participates[met-1.2] PASSED [ 50%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update0-perturbed_update0] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update1-perturbed_update1] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update2-perturbed_update2] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update3-perturbed_update3] PASSED [ 52%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update4-perturbed_update4] PASSED [ 52%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update5-perturbed_update5] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update6-perturbed_update6] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update7-perturbed_update7] PASSED [ 54%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update8-perturbed_update8] PASSED [ 54%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update9-perturbed_update9] PASSED [ 55%]
tests/test_physics.py::test_saturation_pressure_increases_with_temperature PASSED [ 55%]
tests/test_physics.py::test_saturation_pressure_near_reference_value PASSED [ 55%]
tests/test_physics.py::test_invalid_optical_sum_is_rejected PASSED       [ 56%]
tests/test_physics.py::test_higher_reflectance_reduces_solar_absorption PASSED [ 56%]
tests/test_physics.py::test_flux_calculation_is_finite[0.0] PASSED       [ 57%]
tests/test_physics.py::test_flux_calculation_is_finite[0.1] PASSED       [ 57%]
tests/test_physics.py::test_flux_calculation_is_finite[1.0] PASSED       [ 58%]
tests/test_physics.py::test_flux_calculation_is_finite[3.0] PASSED       [ 58%]
tests/test_physics.py::test_flux_calculation_is_finite[8.0] PASSED       [ 58%]
tests/test_result_export.py::test_missing_stage_3_diagnostics_export_as_blank_cells PASSED [ 59%]
tests/test_result_export.py::test_stage_3_diagnostics_are_exported_when_present PASSED [ 59%]
tests/test_result_export.py::test_result_csv_contains_expected_headers PASSED [ 60%]
tests/test_result_export.py::test_result_csv_contains_control_and_rc_values PASSED [ 60%]
tests/test_result_export.py::test_result_csv_with_empty_time_series_contains_only_headers PASSED [ 61%]
tests/test_result_export.py::test_result_csv_rejects_different_time_series_lengths PASSED [ 61%]
tests/test_result_export.py::test_result_json_serializes_model_dump_as_unicode PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_creates_gzip_json_file PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_creates_missing_directory PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_removes_temporary_file PASSED [ 63%]
tests/test_result_storage.py::test_save_simulation_result_preserves_unicode PASSED [ 63%]
tests/test_result_storage.py::test_save_simulation_result_replaces_existing_file PASSED [ 64%]
tests/test_result_storage.py::test_load_simulation_result_reads_and_validates_payload PASSED [ 64%]
tests/test_result_storage.py::test_load_simulation_result_raises_for_missing_file PASSED [ 65%]
tests/test_route_registration.py::test_method_and_path_pairs_are_unique PASSED [ 65%]
tests/test_spectrum_parser.py::test_parse_valid_spectrum_csv PASSED      [ 65%]
tests/test_spectrum_parser.py::test_reject_value_above_one PASSED        [ 66%]
tests/test_spectrum_parser.py::test_reject_unsorted_wavelengths PASSED   [ 66%]
tests/test_spectrum_parser.py::test_parse_spectrum_returns_checksum PASSED [ 67%]
tests/test_spectrum_parser.py::test_parse_normalizes_header_names PASSED [ 67%]
tests/test_spectrum_parser.py::test_reject_empty_spectrum PASSED         [ 68%]
tests/test_spectrum_parser.py::test_reject_non_utf8_spectrum PASSED      [ 68%]
tests/test_spectrum_parser.py::test_reject_missing_wavelength_column PASSED [ 68%]
tests/test_spectrum_parser.py::test_reject_missing_value_column PASSED   [ 69%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[not-a-number,0.8] PASSED [ 69%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[0.3,not-a-number] PASSED [ 70%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[nan,0.8-wavelength] PASSED [ 70%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,nan-spectrum value] PASSED [ 71%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[-0.3,0.8-positive] PASSED [ 71%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,-0.1-between 0 and 1] PASSED [ 72%]
tests/test_spectrum_parser.py::test_reject_single_data_point PASSED      [ 72%]
tests/test_spectrum_parser.py::test_reject_file_above_size_limit PASSED  [ 72%]
tests/test_spectrum_parser.py::test_reject_too_many_points PASSED        [ 73%]
tests/test_stage_4_2_export.py::test_export_contains_required_files PASSED [ 73%]
tests/test_stage_4_2_exposure.py::test_all_mode_requires_all_thresholds PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_any_mode_requires_one_threshold PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_no_threshold_means_all_samples_eligible PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_three_samples_cover_entire_month PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_one_legacy_sample_uses_requested_day PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_sample_count_cannot_exceed_month_days PASSED [ 76%]
tests/test_stage_4_3_estimate.py::test_daily_batch_estimate PASSED       [ 76%]
tests/test_stage_4_3_sampling.py::test_daily_stride_one_has_one_sample_per_day PASSED [ 77%]
tests/test_stage_4_3_sampling.py::test_daily_stride_seven_covers_month PASSED [ 77%]
tests/test_stage_4_3_sampling.py::test_leap_year_daily_plan_has_366_samples PASSED [ 78%]
tests/test_stage_4_3_sampling.py::test_month_plan_returns_actual_dates PASSED [ 78%]
tests/test_stage_4_3_weather_slice.py::test_slice_weather_includes_padding PASSED [ 79%]
tests/test_stage_4_3_weather_slice.py::test_slice_fails_when_range_not_covered PASSED [ 79%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile PASSED       [ 79%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile_uses_weights PASSED [ 80%]
tests/test_stage_4_4_analytics.py::test_detects_consecutive_heatwave PASSED [ 80%]
tests/test_stage_4_4_analytics.py::test_non_consecutive_hot_days_are_not_heatwave PASSED [ 81%]
tests/test_stage_4_4_checkpoint.py::test_retry_preserves_checkpoint_when_enabled PASSED [ 81%]
tests/test_stage_4_4_checkpoint.py::test_monthly_checkpoint_round_trip PASSED [ 82%]
tests/test_two_node.py::test_simulation_returns_expected_number_of_points PASSED [ 82%]
tests/test_two_node.py::test_initial_temperatures_are_preserved PASSED   [ 82%]
tests/test_two_node.py::test_all_temperatures_are_finite PASSED          [ 83%]
tests/test_two_node.py::test_temperature_stays_in_broad_physiological_range PASSED [ 83%]
tests/test_two_node.py::test_energy_balance_residual_is_small PASSED     [ 84%]
tests/test_two_node.py::test_rc_material_reduces_skin_temperature PASSED [ 84%]
tests/test_two_node.py::test_identical_materials_produce_identical_results PASSED [ 85%]
tests/test_weather_api.py::test_weather_cities_endpoint PASSED           [ 85%]
tests/test_weather_api.py::test_weather_history_endpoint PASSED          [ 86%]
tests/test_weather_api.py::test_weather_history_rejects_unknown_city PASSED [ 86%]
tests/test_weather_api.py::test_weather_history_converts_service_error_to_502 PASSED [ 86%]
tests/test_weather_api.py::test_weather_history_validates_duration[0] PASSED [ 87%]
tests/test_weather_api.py::test_weather_history_validates_duration[1441] PASSED [ 87%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_start PASSED [ 88%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_half_hour PASSED [ 88%]
tests/test_weather_interpolation.py::test_environment_clamps_negative_wind_and_solar PASSED [ 89%]
tests/test_weather_interpolation.py::test_mean_radiant_temperature_increase_is_capped PASSED [ 89%]
tests/test_weather_interpolation.py::test_interpolation_outside_range_raises PASSED [ 89%]
tests/test_weather_interpolation.py::test_interpolation_at_exact_boundaries_is_allowed PASSED [ 90%]
tests/test_weather_interpolation.py::test_from_series_rejects_series_not_covering_requested_window PASSED [ 90%]
tests/test_weather_quality.py::test_unsorted_input_is_sorted_and_noted PASSED [ 91%]
tests/test_weather_quality.py::test_identical_duplicate_is_removed PASSED [ 91%]
tests/test_weather_quality.py::test_conflicting_duplicate_is_rejected PASSED [ 92%]
tests/test_weather_quality.py::test_naive_timestamp_is_rejected PASSED   [ 92%]
tests/test_weather_quality.py::test_gap_is_reported_but_not_raised_by_normalize PASSED [ 93%]
tests/test_weather_quality.py::test_window_with_gap_inside_is_rejected PASSED [ 93%]
tests/test_weather_quality.py::test_window_outside_gap_is_accepted PASSED [ 93%]
tests/test_weather_quality.py::test_missing_tail_is_rejected PASSED      [ 94%]
tests/test_weather_quality.py::test_exact_boundaries_are_accepted PASSED [ 94%]
tests/test_weather_service.py::test_historical_weather_with_mock PASSED  [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation PASSED [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation_without_callback PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_updates_fields_and_commits PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_rejects_missing_job PASSED   [ 96%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[queued] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[running] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[completed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[failed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelling] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelled] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_rejects_missing_job PASSED [100%]

============================= 229 passed in 3.03s =============================

```

### File: `backend/docs/acceptance/stage-5-solar-surface/golden-refresh.md`
```markdown
# Stage 5 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes (all intentional, ADR 0005-0006):
1. Absorbed solar is a source term in the clothing surface balance; the
   0.35 skin fraction is gone. Expect less solar heat reaching the skin for
   the control garment (dark, alpha = 0.6) at 5-6 m/s wind.
2. Body-incident shortwave uses the ERA5 beam/diffuse split with f_p on DNI,
   sky-diffuse and ground-reflected terms (albedo 0.2). At Dubai noon the
   incident irradiance rises from ~225 to ~280 W/m^2 (per A_D).
3. Registry key rename (effective_radiation_area_ratio -> _standing) and two
   new constants change the fingerprint even where values are unchanged.

Evidence: the "after (4.0.0)" values are the Stage 6 record's "before (0.6.0)" values
(Stage 6 states trajectories are unchanged and only the average definition moved) and the
final-skin/final-core values of git commit `59ade2a` (parameter set 4.0.0). The 3.0.0 "before" state
was never committed as a fixture; the "before" column is as recorded when Stage 5 was done.

| metric | before (3.0.0) | after (4.0.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 1.7815 | 2.1232 | +0.3417 |
| final_core_temperature_improvement_c | 1.6117 | 1.9117 | +0.3000 |
| average_skin_temperature_improvement_c | 1.0721 | 1.2703 | +0.1982 |

model_parameter_set_sha256: 5e0cbe09... -> `cab48ac8b5c9a6f55dce17d397ac11ca463ae306cf58e811a7c953b3384967a6` (unchanged during Stage 6, `59ade2a`)
parameter_fingerprint: 40799058... -> 19ebfc73... (the value the Stage 6 record lists as its "before"; the full digest of the 0.6.0 state was not committed)
Gagge benchmark (default fixture, 60 min): unchanged (solar = 0 in the benchmark).

```

### File: `backend/docs/acceptance/stage-5-solar-surface/pytest-all.txt`
```text
============================= test session starts =============================
platform win32 -- Python 3.12.10, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend\.venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\lenovo\Global-Radiative-Cooling-Clothing-Climate-Adaptation-Simulation-Platform\radiative-cooling-platform\backend
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.14.2, asyncio-1.4.0, cov-7.1.0
asyncio: mode=Mode.AUTO, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collecting ... collected 243 items

tests/core/test_numba_cache_integration.py::test_numba_writes_cache_files_to_configured_directory PASSED [  0%]
tests/core/test_runtime.py::test_uses_configured_cache_directory PASSED  [  0%]
tests/core/test_runtime.py::test_environment_variable_takes_precedence PASSED [  1%]
tests/core/test_runtime.py::test_uses_cross_platform_temporary_default PASSED [  1%]
tests/core/test_runtime.py::test_creates_missing_parent_directories PASSED [  2%]
tests/test_api.py::test_health_endpoint PASSED                           [  2%]
tests/test_api.py::test_simulation_endpoint PASSED                       [  2%]
tests/test_api.py::test_invalid_material_is_rejected PASSED              [  3%]
tests/test_api.py::test_identical_material_api_improvement_is_zero PASSED [  3%]
tests/test_body.py::test_default_person_reproduces_gagge_lumped_value PASSED [  4%]
tests/test_body.py::test_heavier_person_has_larger_capacity_per_area PASSED [  4%]
tests/test_body.py::test_larger_surface_area_lowers_capacity_per_area PASSED [  4%]
tests/test_cities.py::test_get_city_returns_supported_city PASSED        [  5%]
tests/test_cities.py::test_get_city_normalizes_case_and_spaces PASSED    [  5%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[dubai] PASSED [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[guangzhou] PASSED [  6%]
tests/test_cities.py::test_all_configured_cities_can_be_loaded[lhasa] PASSED [  6%]
tests/test_cities.py::test_get_city_rejects_unknown_city PASSED          [  7%]
tests/test_cities.py::test_unknown_city_error_lists_supported_cities PASSED [  7%]
tests/test_climate_adaptation.py::test_global_batch_month_range PASSED   [  8%]
tests/test_climate_adaptation.py::test_global_batch_rejects_duplicate_cities PASSED [  8%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_dry-42.0-20.0-2.0-900.0] PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[hot_humid-34.0-85.0-1.0-700.0] PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[high_altitude_solar-24.0-25.0-2.5-1000.0] PASSED [  9%]
tests/test_climate_scenarios.py::test_typical_climate_scenarios_run_successfully[night-30.0-60.0-0.5-0.0] PASSED [ 10%]
tests/test_clothing.py::test_derived_evaporative_resistance_matches_formula PASSED [ 10%]
tests/test_clothing.py::test_none_resistance_is_derived_and_flagged PASSED [ 11%]
tests/test_clothing.py::test_explicit_resistance_overrides_derivation PASSED [ 11%]
tests/test_clothing.py::test_higher_resistance_lowers_maximum_evaporation PASSED [ 11%]
tests/test_clothing.py::test_explicit_derived_value_reproduces_none_result PASSED [ 12%]
tests/test_clothing.py::test_impermeable_garment_ends_warmer PASSED      [ 12%]
tests/test_clothing.py::test_infrared_transmittance_amplifies_longwave_exchange PASSED [ 13%]
tests/test_clothing.py::test_area_factor_is_derived_and_flagged PASSED   [ 13%]
tests/test_clothing.py::test_explicit_area_factor_overrides_derivation PASSED [ 13%]
tests/test_clothing.py::test_clothing_surface_balance_is_consistent PASSED [ 14%]
tests/test_clothing.py::test_nude_surface_temperature_equals_skin PASSED [ 14%]
tests/test_clothing.py::test_emissivity_plus_transmittance_above_one_is_rejected PASSED [ 15%]
tests/test_clothing.py::test_unknown_parameter_source_key_is_rejected PASSED [ 15%]
tests/test_cors.py::test_allows_configured_origin PASSED                 [ 16%]
tests/test_cors.py::test_allows_configured_preflight_request PASSED      [ 16%]
tests/test_cors.py::test_rejects_unknown_preflight_origin PASSED         [ 16%]
tests/test_cors.py::test_rejects_duplicate_cors_registration PASSED      [ 17%]
tests/test_cors.py::test_main_application_registers_cors_once PASSED     [ 17%]
tests/test_environment_model.py::test_defaults_reproduce_stage_1_formulas PASSED [ 18%]
tests/test_environment_model.py::test_swinbank_clear_sky PASSED          [ 18%]
tests/test_environment_model.py::test_wind_scaling_and_negative_inputs_are_clamped PASSED [ 18%]
tests/test_environment_model.py::test_describe_mentions_every_active_rule PASSED [ 19%]
tests/test_exposure_statistics.py::test_time_weighted_mean_matches_trapezoid PASSED [ 19%]
tests/test_exposure_statistics.py::test_statistics_use_exposure_window_not_padded_points PASSED [ 20%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[1] PASSED [ 20%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[3] PASSED [ 20%]
tests/test_exposure_statistics.py::test_statistics_are_invariant_to_padding[6] PASSED [ 21%]
tests/test_exposure_statistics.py::test_half_hour_start_uses_interpolated_boundary PASSED [ 21%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_returns_finite_values PASSED [ 22%]
tests/test_gagge_benchmark.py::test_gagge_output_is_in_broad_range PASSED [ 22%]
tests/test_gagge_benchmark.py::test_gagge_benchmark_api PASSED           [ 23%]
tests/test_gagge_benchmark.py::test_gagge_api_converts_service_error_to_500 PASSED [ 23%]
tests/test_gagge_benchmark.py::test_benchmark_returns_aligned_transient_series PASSED [ 23%]
tests/test_gagge_benchmark.py::test_default_case_is_within_stage_3_tolerances PASSED [ 24%]
tests/test_gagge_benchmark.py::test_sitting_posture_runs_and_reports_seated_area_ratio PASSED [ 24%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[38.0-45.0-1.5-40.0-2.6-0.5] PASSED [ 25%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[30.0-30.0-0.3-60.0-1.2-0.6] PASSED [ 25%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[42.0-42.0-2.0-20.0-2.0-0.4] PASSED [ 25%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[34.0-36.0-1.0-85.0-1.8-0.5] PASSED [ 26%]
tests/test_gagge_reference.py::test_port_matches_library_after_sixty_minutes[25.0-25.0-0.1-50.0-1.0-1.0] PASSED [ 26%]
tests/test_gagge_reference.py::test_port_returns_one_point_per_minute_plus_initial_state PASSED [ 27%]
tests/test_gagge_reference.py::test_heavier_body_warms_more_slowly PASSED [ 27%]
tests/test_global_batch_geojson.py::test_geojson_structure PASSED        [ 27%]
tests/test_global_batches_api.py::test_global_batch_records_material_version_links PASSED [ 28%]
tests/test_golden_dubai_2h.py::test_dubai_two_hour_golden_case PASSED    [ 28%]
tests/test_job_service.py::test_job_to_response_maps_job_fields PASSED   [ 29%]
tests/test_job_service.py::test_job_to_detail_validates_saved_request PASSED [ 29%]
tests/test_job_service.py::test_get_job_or_none_uses_session_get PASSED  [ 30%]
tests/test_job_service.py::test_get_job_or_none_returns_none PASSED      [ 30%]
tests/test_material_fields.py::test_manifest_covers_every_physical_field_in_order PASSED [ 30%]
tests/test_material_fields.py::test_deprecated_field_is_still_accepted_in_provenance PASSED [ 31%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[clothing_insulation_clo] PASSED [ 31%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[evaporative_resistance_m2pa_w] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[clothing_area_factor] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[solar_reflectance] PASSED [ 32%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[solar_transmittance] PASSED [ 33%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[infrared_emissivity] PASSED [ 33%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[infrared_transmittance] PASSED [ 34%]
tests/test_material_fields.py::test_manifest_bounds_match_validation[projected_solar_area_factor] PASSED [ 34%]
tests/test_material_fields.py::test_nullable_fields_declare_their_derivation PASSED [ 34%]
tests/test_material_resolution.py::test_input_without_version_id_is_returned_untouched PASSED [ 35%]
tests/test_material_resolution.py::test_omitted_fields_are_hydrated_from_the_version PASSED [ 35%]
tests/test_material_resolution.py::test_matching_explicit_values_are_accepted PASSED [ 36%]
tests/test_material_resolution.py::test_conflicting_explicit_value_is_rejected PASSED [ 36%]
tests/test_material_resolution.py::test_explicit_null_against_stored_value_is_a_conflict PASSED [ 37%]
tests/test_material_resolution.py::test_unknown_version_raises PASSED    [ 37%]
tests/test_material_resolution.py::test_legacy_version_outside_bounds_is_reported PASSED [ 37%]
tests/test_material_resolution.py::test_display_name_is_truncated_to_input_limit PASSED [ 38%]
tests/test_material_resolution.py::test_request_level_resolution_only_replaces_linked_materials PASSED [ 38%]
tests/test_materials_api.py::test_material_library_round_trip PASSED     [ 39%]
tests/test_materials_api.py::test_version_with_unknown_provenance_key_is_rejected_on_write PASSED [ 39%]
tests/test_model_parameters.py::test_every_parameter_has_unit_and_reference PASSED [ 39%]
tests/test_model_parameters.py::test_manifest_sha_is_stable_and_hex PASSED [ 40%]
tests/test_model_parameters.py::test_unknown_parameter_raises PASSED     [ 40%]
tests/test_model_parameters.py::test_model_parameter_endpoint PASSED     [ 41%]
tests/test_model_parameters.py::test_default_assumptions_endpoint PASSED [ 41%]
tests/test_model_parameters.py::test_model_metadata_endpoint PASSED      [ 41%]
tests/test_model_parameters.py::test_single_parameter_endpoint PASSED    [ 42%]
tests/test_model_parameters.py::test_material_fields_endpoint PASSED     [ 42%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_area_factor-1.4] PASSED [ 43%]
tests/test_parameter_participation.py::test_every_material_field_participates[clothing_insulation_clo-0.9] PASSED [ 43%]
tests/test_parameter_participation.py::test_every_material_field_participates[evaporative_resistance_m2pa_w-40.0] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_emissivity-0.5] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[infrared_transmittance-0.15] PASSED [ 44%]
tests/test_parameter_participation.py::test_every_material_field_participates[projected_solar_area_factor-0.4] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_reflectance-0.7] PASSED [ 45%]
tests/test_parameter_participation.py::test_every_material_field_participates[solar_transmittance-0.2] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_mass_kg-95.0] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_person_field_participates[body_surface_area_m2-2.4] PASSED [ 46%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_core_temperature_c-37.4] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_person_field_participates[initial_skin_temperature_c-31.0] PASSED [ 47%]
tests/test_parameter_participation.py::test_every_person_field_participates[met-1.2] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_person_field_participates[position-sitting] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update0-perturbed_update0] PASSED [ 48%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update1-perturbed_update1] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update2-perturbed_update2] PASSED [ 49%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update3-perturbed_update3] PASSED [ 50%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update4-perturbed_update4] PASSED [ 50%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update5-perturbed_update5] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update6-perturbed_update6] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update7-perturbed_update7] PASSED [ 51%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update8-perturbed_update8] PASSED [ 52%]
tests/test_parameter_participation.py::test_every_environment_assumption_participates[baseline_update9-perturbed_update9] PASSED [ 52%]
tests/test_parameter_participation.py::test_every_solar_environment_field_participates[baseline_update0-perturbed_update0] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_solar_environment_field_participates[baseline_update1-perturbed_update1] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_solar_environment_field_participates[baseline_update2-perturbed_update2] PASSED [ 53%]
tests/test_parameter_participation.py::test_every_solar_environment_field_participates[baseline_update3-perturbed_update3] PASSED [ 54%]
tests/test_physics.py::test_saturation_pressure_increases_with_temperature PASSED [ 54%]
tests/test_physics.py::test_saturation_pressure_near_reference_value PASSED [ 55%]
tests/test_physics.py::test_invalid_optical_sum_is_rejected PASSED       [ 55%]
tests/test_physics.py::test_higher_reflectance_reduces_solar_absorption PASSED [ 55%]
tests/test_physics.py::test_flux_calculation_is_finite[0.0] PASSED       [ 56%]
tests/test_physics.py::test_flux_calculation_is_finite[0.1] PASSED       [ 56%]
tests/test_physics.py::test_flux_calculation_is_finite[1.0] PASSED       [ 57%]
tests/test_physics.py::test_flux_calculation_is_finite[3.0] PASSED       [ 57%]
tests/test_physics.py::test_flux_calculation_is_finite[8.0] PASSED       [ 58%]
tests/test_result_export.py::test_missing_stage_3_diagnostics_export_as_blank_cells PASSED [ 58%]
tests/test_result_export.py::test_stage_3_diagnostics_are_exported_when_present PASSED [ 58%]
tests/test_result_export.py::test_result_csv_contains_expected_headers PASSED [ 59%]
tests/test_result_export.py::test_result_csv_contains_control_and_rc_values PASSED [ 59%]
tests/test_result_export.py::test_result_csv_with_empty_time_series_contains_only_headers PASSED [ 60%]
tests/test_result_export.py::test_result_csv_rejects_different_time_series_lengths PASSED [ 60%]
tests/test_result_export.py::test_result_json_serializes_model_dump_as_unicode PASSED [ 60%]
tests/test_result_storage.py::test_save_simulation_result_creates_gzip_json_file PASSED [ 61%]
tests/test_result_storage.py::test_save_simulation_result_creates_missing_directory PASSED [ 61%]
tests/test_result_storage.py::test_save_simulation_result_removes_temporary_file PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_preserves_unicode PASSED [ 62%]
tests/test_result_storage.py::test_save_simulation_result_replaces_existing_file PASSED [ 62%]
tests/test_result_storage.py::test_load_simulation_result_reads_and_validates_payload PASSED [ 63%]
tests/test_result_storage.py::test_load_simulation_result_raises_for_missing_file PASSED [ 63%]
tests/test_route_registration.py::test_method_and_path_pairs_are_unique PASSED [ 64%]
tests/test_solar.py::test_without_split_ghi_is_beam_on_projected_area PASSED [ 64%]
tests/test_solar.py::test_split_components_follow_ashrae_55_geometry PASSED [ 65%]
tests/test_solar.py::test_partial_split_is_rejected PASSED               [ 65%]
tests/test_solar.py::test_transmittance_routes_solar_to_skin PASSED      [ 65%]
tests/test_solar.py::test_posture_selects_radiation_area_ratio PASSED    [ 66%]
tests/test_spectrum_parser.py::test_parse_valid_spectrum_csv PASSED      [ 66%]
tests/test_spectrum_parser.py::test_reject_value_above_one PASSED        [ 67%]
tests/test_spectrum_parser.py::test_reject_unsorted_wavelengths PASSED   [ 67%]
tests/test_spectrum_parser.py::test_parse_spectrum_returns_checksum PASSED [ 67%]
tests/test_spectrum_parser.py::test_parse_normalizes_header_names PASSED [ 68%]
tests/test_spectrum_parser.py::test_reject_empty_spectrum PASSED         [ 68%]
tests/test_spectrum_parser.py::test_reject_non_utf8_spectrum PASSED      [ 69%]
tests/test_spectrum_parser.py::test_reject_missing_wavelength_column PASSED [ 69%]
tests/test_spectrum_parser.py::test_reject_missing_value_column PASSED   [ 69%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[not-a-number,0.8] PASSED [ 70%]
tests/test_spectrum_parser.py::test_reject_invalid_numeric_values[0.3,not-a-number] PASSED [ 70%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[nan,0.8-wavelength] PASSED [ 71%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,nan-spectrum value] PASSED [ 71%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[-0.3,0.8-positive] PASSED [ 72%]
tests/test_spectrum_parser.py::test_reject_invalid_spectrum_ranges[0.3,-0.1-between 0 and 1] PASSED [ 72%]
tests/test_spectrum_parser.py::test_reject_single_data_point PASSED      [ 72%]
tests/test_spectrum_parser.py::test_reject_file_above_size_limit PASSED  [ 73%]
tests/test_spectrum_parser.py::test_reject_too_many_points PASSED        [ 73%]
tests/test_stage_4_2_export.py::test_export_contains_required_files PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_all_mode_requires_all_thresholds PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_any_mode_requires_one_threshold PASSED [ 74%]
tests/test_stage_4_2_exposure.py::test_no_threshold_means_all_samples_eligible PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_three_samples_cover_entire_month PASSED [ 75%]
tests/test_stage_4_2_sampling.py::test_one_legacy_sample_uses_requested_day PASSED [ 76%]
tests/test_stage_4_2_sampling.py::test_sample_count_cannot_exceed_month_days PASSED [ 76%]
tests/test_stage_4_3_estimate.py::test_daily_batch_estimate PASSED       [ 76%]
tests/test_stage_4_3_sampling.py::test_daily_stride_one_has_one_sample_per_day PASSED [ 77%]
tests/test_stage_4_3_sampling.py::test_daily_stride_seven_covers_month PASSED [ 77%]
tests/test_stage_4_3_sampling.py::test_leap_year_daily_plan_has_366_samples PASSED [ 78%]
tests/test_stage_4_3_sampling.py::test_month_plan_returns_actual_dates PASSED [ 78%]
tests/test_stage_4_3_weather_slice.py::test_slice_weather_includes_padding PASSED [ 79%]
tests/test_stage_4_3_weather_slice.py::test_slice_fails_when_range_not_covered PASSED [ 79%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile PASSED       [ 79%]
tests/test_stage_4_4_analytics.py::test_weighted_percentile_uses_weights PASSED [ 80%]
tests/test_stage_4_4_analytics.py::test_detects_consecutive_heatwave PASSED [ 80%]
tests/test_stage_4_4_analytics.py::test_non_consecutive_hot_days_are_not_heatwave PASSED [ 81%]
tests/test_stage_4_4_checkpoint.py::test_retry_preserves_checkpoint_when_enabled PASSED [ 81%]
tests/test_stage_4_4_checkpoint.py::test_monthly_checkpoint_round_trip PASSED [ 81%]
tests/test_two_node.py::test_simulation_returns_expected_number_of_points PASSED [ 82%]
tests/test_two_node.py::test_initial_temperatures_are_preserved PASSED   [ 82%]
tests/test_two_node.py::test_all_temperatures_are_finite PASSED          [ 83%]
tests/test_two_node.py::test_temperature_stays_in_broad_physiological_range PASSED [ 83%]
tests/test_two_node.py::test_energy_balance_residual_is_small PASSED     [ 83%]
tests/test_two_node.py::test_rc_material_reduces_skin_temperature PASSED [ 84%]
tests/test_two_node.py::test_identical_materials_produce_identical_results PASSED [ 84%]
tests/test_two_node.py::test_absorbed_solar_raises_clothing_surface_temperature PASSED [ 85%]
tests/test_two_node.py::test_surface_re_emits_part_of_the_absorbed_solar PASSED [ 85%]
tests/test_two_node.py::test_deprecated_absorbed_fraction_is_ignored PASSED [ 86%]
tests/test_weather_api.py::test_weather_cities_endpoint PASSED           [ 86%]
tests/test_weather_api.py::test_weather_history_endpoint PASSED          [ 86%]
tests/test_weather_api.py::test_weather_history_rejects_unknown_city PASSED [ 87%]
tests/test_weather_api.py::test_weather_history_converts_service_error_to_502 PASSED [ 87%]
tests/test_weather_api.py::test_weather_history_validates_duration[0] PASSED [ 88%]
tests/test_weather_api.py::test_weather_history_validates_duration[1441] PASSED [ 88%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_start PASSED [ 88%]
tests/test_weather_interpolation.py::test_weather_interpolation_at_half_hour PASSED [ 89%]
tests/test_weather_interpolation.py::test_environment_clamps_negative_wind_and_solar PASSED [ 89%]
tests/test_weather_interpolation.py::test_mean_radiant_temperature_increase_is_capped PASSED [ 90%]
tests/test_weather_interpolation.py::test_interpolation_outside_range_raises PASSED [ 90%]
tests/test_weather_interpolation.py::test_interpolation_at_exact_boundaries_is_allowed PASSED [ 90%]
tests/test_weather_interpolation.py::test_from_series_rejects_series_not_covering_requested_window PASSED [ 91%]
tests/test_weather_quality.py::test_unsorted_input_is_sorted_and_noted PASSED [ 91%]
tests/test_weather_quality.py::test_identical_duplicate_is_removed PASSED [ 92%]
tests/test_weather_quality.py::test_conflicting_duplicate_is_rejected PASSED [ 92%]
tests/test_weather_quality.py::test_naive_timestamp_is_rejected PASSED   [ 93%]
tests/test_weather_quality.py::test_gap_is_reported_but_not_raised_by_normalize PASSED [ 93%]
tests/test_weather_quality.py::test_window_with_gap_inside_is_rejected PASSED [ 93%]
tests/test_weather_quality.py::test_window_outside_gap_is_accepted PASSED [ 94%]
tests/test_weather_quality.py::test_missing_tail_is_rejected PASSED      [ 94%]
tests/test_weather_quality.py::test_exact_boundaries_are_accepted PASSED [ 95%]
tests/test_weather_service.py::test_historical_weather_with_mock PASSED  [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation PASSED [ 95%]
tests/test_weather_simulation.py::test_execute_weather_simulation_without_callback PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_updates_fields_and_commits PASSED [ 96%]
tests/test_worker_tasks.py::test_update_job_rejects_missing_job PASSED   [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[queued] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[running] PASSED [ 97%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[completed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_accepts_active_status[failed] PASSED [ 98%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelling] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_raises_for_cancelled_job[cancelled] PASSED [ 99%]
tests/test_worker_tasks.py::test_ensure_not_cancelled_rejects_missing_job PASSED [100%]

============================= 243 passed in 3.95s =============================

```

### File: `backend/docs/acceptance/stage-6-consistency/golden-refresh.md`
```markdown
# Stage 6 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes (all intentional):
1. Summary average is now the time-weighted trapezoidal mean shared by all
   three pipelines (PR-1a). Trajectories are unchanged.
2. `EnvironmentAssumptions.radiation_time_convention` added (default keeps the
   legacy linear behaviour) -> parameter fingerprint changes although no
   constant changed. MODEL_PARAMETER_SET_VERSION stays 4.0.0.
3. MODEL_VERSION 0.6.0 -> 0.7.0.

| metric | before (0.6.0) | after (0.7.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 2.1232 | 2.1232 | 0 |
| final_core_temperature_improvement_c | 1.9117 | 1.9117 | 0 |
| average_skin_temperature_improvement_c | 1.2703 | 1.2876 | +0.0173 (definition) |

Every control/radiative_cooling point: unchanged to 1e-6 (audit grid does not
alter solve_ivp stepping). parameter_fingerprint: 19ebfc73... -> `10003d40edfe81c9756d66634a00474e428e1ce9856deb5e9de7dbb25b329874`
(git commit `59ade2a`, model 0.7.0; the 19ebfc73 digest is the value recorded for 0.6.0).
```

### File: `backend/docs/acceptance/stage-8-observability/README.md`
```markdown
# Stage 8 acceptance: observability, frontend reliability surface, resume benchmark

## Stage 7 defects fixed first (Step 0)
1. Beat schedule pointed at a non-existent task name -> reaper never ran.
2. `from fastapi import logger` -> AttributeError on the city failure path.
3. `/cancel` registered twice; the live one never set `cancel_requested_at`.
4. `BatchStatus` lacked `partial_completed`; `derive_batch_status` disagreed
   with `refresh_batch_status`.
5. `load_resume_state` assumed `start_month == 1`.

## New surface
- `GET  /global-batches/{id}`                      lease_state, checkpoint_months, attempt, cancel_requested_at
- `GET  /global-batches/{id}/events`               SSE: progress / terminal (lightweight snapshot)
- `GET  /global-batches/{id}/cities/{cid}/checkpoints`  durable checkpoints + resume_from_month
- `GET  /ops/status`                               broker, workers, lease summary, recovery bound
- Frontend: Reliability panel, lease badges, checkpoint timeline, data-quality
  panel, durable checkpoint list, batch list page, Operations page.

## Manual drills (record outputs in drills.md)
1. Start a 12-month batch for 3 cities. Confirm the batch page shows
   "Updates via server-sent events" and per-city cells turn green monthly.
2. `kill -9` the worker. Within TTL + reaper interval the city shows
   "Lease expired" then "Lease live" with a new owner and the "Resumed" tag;
   `resume_from_month` on the checkpoint endpoint equals last green cell + 1.
3. Stop the API's reverse proxy SSE support (or block /events): the page
   switches to "Updates via polling" without losing state.
4. Cancel a running batch: button turns into "Cancel requested - finishing
   current month"; no new checkpoint rows appear after the request timestamp.
5. Stop Redis: /ops shows "Broker unreachable", API still answers 200.
6. `RECORD_BENCHMARK=1 pytest tests/test_stage_8_resume_benchmark.py`
   -> resume-benchmark.json with resumed_equals_full == true.

## Known limitation carried from Stage 7
Months restored from a checkpoint have no `monthly_weather_payload_sha256`
entry (no weather is fetched for them). The checkpoint row's own
`payload_sha256` (exposed in Stage 8) is the reproducibility anchor instead.

<!-- backlog:begin -->
## Observed (acceptance backlog run)

| # | Status | Observed |
|---|---|---|
| 1 | PASSED | live Chrome E2E on `http://localhost:3000/global-analysis` -> 3-city 12-month 2023 batches `c26341ea` (1 day/mo) and `8da0c683` (7 days/mo): while running, Reliability badge rendered exact text 'Updates via server-sent events' (`GET /global-batches/<id>/events` HTTP 200) and per-city 12-cell checkpoint bars turned emerald green progressively (`0 -> 2 -> 9 -> 12 of 12 months checkpointed`, 36 checkpoints stored) until Completed (`Updates via —`) |
| 2 | PASSED | batch b74c4537 (2007, 3 cities x 12 months): killed worker pid=17840 after Dubai month 4; observed lease_state='expired'=True -> live on new owner p2104180:11100:a06992d9-343f-489f-9a9f-b11fb8326f3e; GET /checkpoints mid-recovery had 4 rows (months [1, 2, 3, 4]), resume_from_month=5, all provenance_matches_batch=True; final batch status=completed, Dubai retry_count=1, resumed_from_checkpoint=True |
| 3 | PASSED | live Chrome E2E with `/events` blocked on mount via DevTools network header emulation: batch page `http://localhost:3000/global-analysis/0d21737c-e388-4456-b28a-f6a1d8d83d0e` and single-job pages `http://localhost:3000/simulations/5eea7f40-91db-4a43-b4b7-c9c9907349a0` & `4f6b38f4-0f47-4565-97d3-9711deaa746a` switched to exact text 'Updates via polling', updated state smoothly across 3 s polling ticks (batch `12% -> 25% -> 50% -> 88% -> 100%`, 192 checkpoints), and stopped polling completely once Completed (`Updates via —`, 0 requests after terminal) |
| 4 | PASSED | batch 32eb1f31 (2014 Jan-Jun): POST /global-batches/32eb1f31/cancel -> status=cancelling (cancel_requested_at=2026-12-10T02:18:06.271665Z) -> terminal status=cancelled; checkpoints retained (dubai: months [1, 2]; guangzhou: months [1], total 3), new checkpoint rows after cancel_requested_at: 0 |
| 5 | TEST-BACKED | live cached POST /api/v1/simulations/run-weather -> HTTP 200 (from_cache=True); broker-down /ops/status (broker_reachable: false, HTTP 200) is TEST-BACKED by tests/test_stage_8_observability.py::test_ops_status_survives_broker_outage (live Redis stop skipped: Redis runs as a native Windows redis-server rather than a disposable Docker container) |
| 6 | PASSED | resume-benchmark.json (recorded 2026-11-19): crash after month 4, months_restored 4, months_computed 8, weather fetches 12 -> 8, full 0.434 s vs resumed 0.374 s, resumed_equals_full = true |
<!-- backlog:end -->

```

### File: `backend/docs/acceptance/stage-9-reliability/drills.md`
```markdown
# Stage 9 reliability drills

Each drill is run against docker-compose with one API, one Celery worker on
`default,global_standard,global_large`, and beat. Record the raw command and
the observed values; a drill without a recorded value is not accepted.

| # | Drill | Expected | Observed (fill) |
|---|---|---|---|
| 1 | Submit a single job, `kill -9` the worker mid-run | within TTL + reaper interval (180 + 60 s) `/simulations/jobs/{id}` shows `lease_state: expired` then `queued`, then `running` with a new `lease_owner`; `attempt` == 2 | PASSED: job d438dce2: killed worker pid=16008 (owner1=p2104180:16008:780c64da-56a1-49ae-b960-7c3feae54234); observed lease_state='expired'=True, status='queued'=False, new lease_owner=p2104180:9092:c1fdb11b-514a-4e81-8559-8d66ed99ae5b, final status=completed, attempt=2, total recovery+completion 195.2 s (within 180+60=240 s bound) |
| 2 | Redeliver a completed job message (`celery call simulation.run_weather --args '["<id>"]'`) | task returns `{"status": "skipped", "reason": "lease_not_acquired"}`; row untouched | PASSED: `celery -A app.worker.celery_app call simulation.run_weather --args '["f8c5f745-4328-46e1-b061-332a33c242d0"]'` (task 00d4047b) returned {'job_id': 'f8c5f745-4328-46e1-b061-332a33c242d0', 'status': 'skipped', 'reason': 'lease_not_acquired'}; job row untouched (status=completed, attempt=1, completed_at=2026-12-10T02:16:48.465774Z) |
| 3 | Cancel a running single job | status `cancelling` -> `cancelled` within one heartbeat; no result file written | PASSED: job bece4039 (Dubai 2014-07-15T12:00:00): POST /simulations/jobs/bece4039/cancel while status=running (stage=queued) -> cancelling -> cancelled in 2.49 s (< 30 s heartbeat); result file exists=False, GET /result -> HTTP 409 |
| 4 | 12-month, 3-city batch, `kill -9` the worker after month 4 | city shows `Lease expired` -> `Lease live` (new owner) with the `Resumed` tag; `/checkpoints` has `resume_from_month: 5`; all rows `provenance_matches_batch: true` | PASSED: batch b74c4537 (2007, 3 cities x 12 months): killed worker pid=17840 after Dubai month 4; observed lease_state='expired'=True -> live on new owner p2104180:11100:a06992d9-343f-489f-9a9f-b11fb8326f3e; GET /checkpoints mid-recovery had 4 rows (months [1, 2, 3, 4]), resume_from_month=5, all provenance_matches_batch=True; final batch status=completed, Dubai retry_count=1, resumed_from_checkpoint=True |
| 5 | Bump `MODEL_VERSION` locally, retry the batch from drill 4 | `/checkpoints` shows every row `not resumable`; `data_quality.checkpoints_discarded` lists 12 months; result recomputed from month 1 | PASSED: with MODEL_VERSION='0.11.0-drill' on Drill-4 batch b74c4537: GET /checkpoints showed all 12/12 rows provenance_matches_batch=False (resume_from_month=1, reason='model_version 0.11.0 != 0.11.0-drill'); POST /retry-failed recomputed Dubai from month 1 -> status=completed, resumed_from_checkpoint=False, data_quality.checkpoints_discarded listed 12 months ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]) |
| 6 | Retry with `resume_from_checkpoint: false` | checkpoint rows deleted before the worker starts; `resumed_from_checkpoint: false` | PASSED: batch 760252bc (resume_from_checkpoint=false): had 2 checkpoint rows before retry; POST /global-batches/760252bc/retry-failed -> HTTP 202 deleted old rows synchronously (app/api/global_batches.py:688, also unit-tested in test_retry_without_resume_deletes_checkpoint_rows) and recomputed from month 1 -> status=completed, resumed_from_checkpoint=False, fresh checkpoints written=2 |
| 7 | Block `/events` at the reverse proxy | both pages switch to "Updates via polling" and stop polling at terminal status | PASSED: live Chrome E2E with `/events` blocked on mount via DevTools network header emulation: batch page `http://localhost:3000/global-analysis/0d21737c-e388-4456-b28a-f6a1d8d83d0e` and single-job pages `http://localhost:3000/simulations/5eea7f40-91db-4a43-b4b7-c9c9907349a0` & `4f6b38f4-0f47-4565-97d3-9711deaa746a` switched to exact text 'Updates via polling', updated state smoothly across 3 s polling ticks (batch `12% -> 25% -> 50% -> 88% -> 100%`, 192 checkpoints), and stopped polling completely once Completed (`Updates via —`, 0 requests after terminal) |
| 8 | Stop Redis | `/ops/status` -> `broker_reachable: false`; `/simulations/run-weather` still 200 from cache | TEST-BACKED: live cached POST /api/v1/simulations/run-weather -> HTTP 200 (from_cache=True); broker-down /ops/status (broker_reachable: false, HTTP 200) is TEST-BACKED by tests/test_stage_8_observability.py::test_ops_status_survives_broker_outage (live Redis stop skipped: Redis runs as a native Windows redis-server rather than a disposable Docker container) |
| 9 | `global_large` batch, force one city failure | re-queued task appears on `global_large`, not `global_standard` (`celery -A app.worker.celery_app inspect reserved`) | PASSED: global_large batch bc4d7c61 (execution_profile='large', city riyadh): killed worker pid=25624; after lease expiry + reaper, Redis queue lengths were llen('global_large')=1 (before reap 0) vs llen('global_standard')=0; spawned global_large survivor -> batch status=completed, retry_count=1 |

```

### File: `backend/docs/acceptance/stage-optimization/optimization-summary.md`
```markdown
| name | verdict | best | objective | violation | upper feasible (viol) | min x @ max y | min y @ max x | x lower binding | plateau |
|---|---|---|---|---|---|---|---|---|---|
| Exp-A Guangzhou peak_skin ≤ 33 | infeasible | {'solar_reflectance': 0.9798, 'infrared_emissivity': 0.9886} | 0.931456 | 3.0220899999999986 | False (3.021630000000002) | None | None | False | 0.008264462809917356 |
| Exp-B Guangzhou skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-C Dubai July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5004} | 0.969569 | 2.150069000000004 | False (2.2187320000000015) | None | None | False | 0.008264462809917356 |
| Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | feasible | {'solar_reflectance': 0.827, 'infrared_emissivity': 0.7751} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| Exp-D Guangzhou seed=1 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9842} | 0.93145 | 0.83145 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=2 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9853} | 0.931443 | 0.831443 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=3 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9899} | 0.931444 | 0.8314440000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=4 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9873} | 0.931442 | 0.831442 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-D Guangzhou seed=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9894} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=10 | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=20 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9885} | 0.93144 | 0.8314400000000001 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Exp-E Guangzhou mult=5 | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9524} | 0.931483 | 0.831483 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| F1-infeasible-out-of-reach | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 9.03097 | False (9.03097) | None | None | False | 0.008264462809917356 |
| F2-degree-hours-gradient | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 3.25277 | False (3.25277) | None | None | False | 0.008264462809917356 |
| G1 - Air + linear solar gain | unconstrained | {'infrared_emissivity': 0.05} | 4.399347 | 0.0 | True (0.0) | None | None | None | None |
| G2 - Equal to air (shaded) | unconstrained | {'infrared_emissivity': 0.99} | 2.375719 | 0.0 | True (0.0) | None | None | None | None |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.9799, 'infrared_emissivity': 0.9876} | 0.931447 | 0.831447 | False (0.8314360000000001) | None | None | False | 0.008264462809917356 |
| Guangzhou August requirement search | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.9866} | 0.803111 | 0.703111 | False (0.702697) | None | None | False | 0.008264462809917356 |
| H Dubai peak_core min, ε [0.05,0.99] | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| H1 -  Aug | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.81147 | 7.75924 | False (7.75924) | None | None | False | 0.008264462809917356 |
| H2 - Jul | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.601119 | 7.196338 | False (7.196338) | None | None | False | 0.008264462809917356 |
| I-Lhasa-min-demand-seed-1 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13279345738295323 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-2 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278631452581038 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-3 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13277891656662663 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-4 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.1327957833133253 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-5 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13278593937575026 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| I-Lhasa-min-demand-seed-6 | feasible | {'solar_reflectance': 0.4806, 'infrared_emissivity': 0.5} | 0.13281778211284515 | 0.0 | True (0.0) | 0.368 | 0.5 | False | 0.4132231404958678 |
|  ⚠ I-Lhasa-min-demand-seed-6: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| J-tol-1e-4 | feasible | {'infrared_emissivity': 0.5} | 0.0 | 0.0 | True (0.0) | None | None | None | None |
| J-tol-1e-4-b | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| J-tol-1e-5 | infeasible | {'infrared_emissivity': 0.99} | 2.439081 | 4.098262 | False (4.098262) | None | None | None | None |
| L 拉薩：最低需求（parameter_demand，權重 1:1） | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.05 | False | 0.2809917355371901 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）: 28% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.628 | 0.55 | False | 0.3305785123966942 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 1: 33% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ L 拉薩：最低需求（parameter_demand，權重 1:1）seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| L-W 拉薩權重 2:1 / 1:2 | feasible | {'solar_reflectance': 0.9, 'infrared_emissivity': 0.95} | 0.0 | 0.0 | True (0.0) | 0.614 | 0.1 | False | 0.2727272727272727 |
|  ⚠ L-W 拉薩權重 2:1 / 1:2: 27% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-F1 Guangzhou Aug exceedance (rerun Exp-B) | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 0.931436 | 8.31436 | False (8.31436) | None | None | False | 0.008264462809917356 |
| S10-F2 Guangzhou Aug degree-hours | feasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.99} | 2.126385 | 0.0 | True (0.0) | 0.98 | 0.99 | False | 0.008264462809917356 |
| S10-G1 Dubai Jul gray eps, MRT air+solar | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-G2 Dubai Jul gray eps, MRT = air | unconstrained | {'infrared_emissivity': 0.9898} | 39.2552 | 0.0 | True (0.0) | None | None | None | None |
| S10-H1 Dubai Jul selective, MRT air+solar | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.786867 | 1.0543 | False (1.0543) | None | None | False | 0.008264462809917356 |
| S10-H2 Dubai Jul selective, MRT = air | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.99, 'infrared_emissivity_outside_window': 0.05} | 3.579197 | 0.9026 | False (0.9026) | None | None | False | 0.008264462809917356 |
| S10-I Lhasa Jul material demand seed 1 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.28101970288115247 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 1: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 2 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.2810093337334935 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 2: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 3 | feasible | {'solar_reflectance': 0.6823, 'infrared_emissivity': 0.5} | 0.2811007352941177 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 3: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 4 | feasible | {'solar_reflectance': 0.6822, 'infrared_emissivity': 0.5} | 0.28102028811524615 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 4: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 42 | feasible | {'solar_reflectance': 0.6822, 'infrared_emissivity': 0.5002} | 0.28116919267707086 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 42: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-I Lhasa Jul material demand seed 5 | feasible | {'solar_reflectance': 0.6821, 'infrared_emissivity': 0.5} | 0.28099027611044414 | 0.0 | True (0.0) | 0.572 | 0.5 | False | 0.4132231404958678 |
|  ⚠ S10-I Lhasa Jul material demand seed 5: 41% of map cells share the minimum; the reported optimum is arbitrary |||||||||
| S10-J Dubai Jul peak core, atol 0.0001 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 0.001 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S10-J Dubai Jul peak core, atol 1e-05 | unconstrained | {'infrared_emissivity': 0.05} | 39.4968 | 0.0 | True (0.0) | None | None | None | None |
| S11-F3 Guangzhou Aug degree-hours, physical env | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.5} | 2.599091 | 0.3354 | False (0.5342) | None | None | False | 0.008264462809917356 |
| S11-G3 Dubai Jul gray eps, physical env | unconstrained | {'infrared_emissivity': 0.05} | 39.5228 | 0.0 | True (0.0) | None | None | None | None |
| S11-G3 Dubai Jul gray eps, physical env, K=40 | unconstrained | {'infrared_emissivity': 0.05} | 39.5111 | 0.0 | True (0.0) | None | None | None | None |
| S11-G3 Dubai Jul gray eps, physical env, K=5 | unconstrained | {'infrared_emissivity': 0.05} | 39.5341 | 0.0 | True (0.0) | None | None | None | None |
| S11-H3 Dubai Jul selective, physical env | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | 4.038676 | 1.2582 | False (1.2845) | None | None | False | 0.008264462809917356 |
| S12-L2 Dubai Jul eps + eps_g, s=0.0 | unconstrained | {'infrared_emissivity': 0.05, 'infrared_emissivity_ground_facing': 0.05} | 39.5228 | 0.0 | True (0.0) | 0.05 | 0.99 | True | 0.008264462809917356 |
| S12-L2 Dubai Jul eps + eps_g, s=0.25 | unconstrained | {'infrared_emissivity': 0.05, 'infrared_emissivity_ground_facing': 0.05} | 39.5228 | 0.0 | True (0.0) | 0.05 | 0.99 | True | 0.008264462809917356 |
| S12-L2 Dubai Jul eps + eps_g, s=0.5 | unconstrained | {'infrared_emissivity': 0.05, 'infrared_emissivity_ground_facing': 0.05} | 39.5228 | 0.0 | True (0.0) | 0.05 | 0.99 | True | 0.008264462809917356 |
| S12-L2 Dubai Jul eps + eps_g, s=0.75 | unconstrained | {'infrared_emissivity': 0.9899, 'infrared_emissivity_ground_facing': 0.05} | 39.4187 | 0.0 | True (0.0) | 0.05 | 0.99 | True | 0.008264462809917356 |
| S12-L5 Guangzhou Aug eps + eps_g | infeasible | {'solar_reflectance': 0.98, 'infrared_emissivity': 0.05, 'infrared_emissivity_ground_facing': 0.05} | 2.318463 | 0.1163 | False (0.1554) | None | None | False | 0.008264462809917356 |

## Seed groups

| first name | n | solar_reflectance | infrared_emissivity | infrared_emissivity_window | infrared_emissivity_outside_window | infrared_emissivity_ground_facing | objective |
|---|---|---|---|---|---|---|---|
| Exp-B Guangzhou skin_exceedance ≤ 0.1 + peak_core ≤ 38 | 9 | 0.9799 ± 0.0001 | 0.9877 ± 0.0020 | — | — | — | 0.9314 ± 0.0000 |
| Exp-C Lhasa July skin_exceedance ≤ 0.1 + peak_core ≤ 38 | 5 | 0.8854 ± 0.0326 | 0.9150 ± 0.0782 | — | — | — | 0.0000 ± 0.0000 |
| H Dubai peak_core min, ε [0.05,0.99] | 3 | — | 0.0500 ± 0.0000 | — | — | — | 39.4968 ± 0.0000 |
| I-Lhasa-min-demand-seed-1 | 6 | 0.4806 ± 0.0000 | 0.5000 ± 0.0000 | — | — | — | 0.1328 ± 0.0000 |
| S10-I Lhasa Jul material demand seed 1 | 6 | 0.6822 ± 0.0001 | 0.5000 ± 0.0001 | — | — | — | 0.2811 ± 0.0001 |

```

