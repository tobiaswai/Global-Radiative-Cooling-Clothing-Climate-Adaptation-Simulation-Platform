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
