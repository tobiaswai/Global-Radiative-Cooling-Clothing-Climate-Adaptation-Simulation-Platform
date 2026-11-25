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
