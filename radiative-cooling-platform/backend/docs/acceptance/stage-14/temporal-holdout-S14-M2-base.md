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
