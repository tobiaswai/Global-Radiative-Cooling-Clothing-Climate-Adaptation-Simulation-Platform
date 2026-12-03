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
