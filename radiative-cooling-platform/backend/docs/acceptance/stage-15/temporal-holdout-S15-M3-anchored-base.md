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
