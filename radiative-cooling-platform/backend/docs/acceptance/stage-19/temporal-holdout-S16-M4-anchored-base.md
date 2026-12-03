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
