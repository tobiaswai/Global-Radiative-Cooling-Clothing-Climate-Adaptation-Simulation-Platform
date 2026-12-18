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
