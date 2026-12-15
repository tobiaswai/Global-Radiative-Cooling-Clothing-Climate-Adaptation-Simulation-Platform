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
