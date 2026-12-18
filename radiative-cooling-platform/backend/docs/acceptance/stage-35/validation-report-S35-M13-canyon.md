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
