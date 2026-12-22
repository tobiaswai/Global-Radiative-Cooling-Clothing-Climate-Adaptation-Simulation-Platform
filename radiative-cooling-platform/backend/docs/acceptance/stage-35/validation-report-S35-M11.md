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
