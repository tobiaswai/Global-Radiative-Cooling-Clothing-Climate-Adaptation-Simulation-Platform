# Surrogate validation report – S28-M8-16city-3yr-full-MLP-ensemble

- Model: `a05ea9e7-6955-466f-b3b7-00e9e5ec1044`  Dataset: `65369577-191c-4556-a769-5ec1b7e33038`
- Regressor family: `mlp_ensemble` (5 x MLP [96x48], Gaussian spread + split-conformal calibration)
- Rows: 17856; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 3.569 (q = 0.95, 31 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **prediction, ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **ACCEPTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0369 | 0.05 | 0.927 | — | — | — | yes |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | — | — | 0.927 | 0.998 | 0.0031 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0159 | 0.05 | 0.927 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0170 | 0.03 | 0.928 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | — | — | 0.928 | 0.998 | 0.0030 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0104 | 0.03 | 0.928 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0532 | 0.1 | 0.926 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | — | — | 0.926 | 0.998 | 0.0030 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0228 | 0.1 | 0.926 | — | — | — | yes |
| prediction | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0829 | 0.15 | 0.920 | — | — | — | yes |
| ranking | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | — | — | 0.920 | 0.999 | 0.0073 | 0.15 | yes |
| aggregate | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0442 | 0.15 | 0.920 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0419 | 0.05 | 0.938 | — | — | — | yes |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | — | — | 0.938 | 0.997 | 0.0038 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0180 | 0.05 | 0.938 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0179 | 0.03 | 0.927 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | — | — | 0.927 | 0.997 | 0.0037 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0110 | 0.03 | 0.927 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0588 | 0.1 | 0.935 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | — | — | 0.935 | 0.998 | 0.0026 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0227 | 0.1 | 0.935 | — | — | — | yes |
| prediction | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0901 | 0.15 | 0.921 | — | — | — | yes |
| ranking | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | — | — | 0.921 | 0.999 | 0.0032 | 0.15 | yes |
| aggregate | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0424 | 0.15 | 0.921 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0402 | 0.05 | 0.936 | — | — | — | yes |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | — | — | 0.936 | 0.998 | 0.0041 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0147 | 0.05 | 0.936 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0175 | 0.03 | 0.936 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | — | — | 0.936 | 0.997 | 0.0030 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0098 | 0.03 | 0.936 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0563 | 0.1 | 0.941 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | — | — | 0.941 | 0.998 | 0.0030 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0228 | 0.1 | 0.941 | — | — | — | yes |
| prediction | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0857 | 0.15 | 0.925 | — | — | — | yes |
| ranking | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | — | — | 0.925 | 0.999 | 0.0067 | 0.15 | yes |
| aggregate | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0408 | 0.15 | 0.925 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 17856 | 0.0451 | 0.0796 | 0.9962 | 0.923 | 0.2264 |
| mean_core_cooling_c | 17856 | 0.0171 | 0.0246 | 0.9986 | 0.933 | 0.0900 |
| skin_excess_degree_hours | 17856 | 0.0553 | 0.0787 | 0.9993 | 0.932 | 0.2918 |
| mean_set_cooling_c | 17856 | 0.0947 | 0.1465 | 0.9988 | 0.913 | 0.4903 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 17856 | 0.0648 | 0.2125 | 0.9728 | 0.912 | 0.2450 |
| mean_core_cooling_c | 17856 | 0.0202 | 0.0317 | 0.9976 | 0.917 | 0.0953 |
| skin_excess_degree_hours | 17856 | 0.0583 | 0.0848 | 0.9992 | 0.926 | 0.2978 |
| mean_set_cooling_c | 17856 | 0.1346 | 0.3498 | 0.9933 | 0.901 | 0.5475 |

In-domain rows (82.8% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 14787 | 0.0369 | 0.0529 | 0.9977 | 0.927 | 0.1930 |
| mean_core_cooling_c | 14787 | 0.0170 | 0.0241 | 0.9986 | 0.928 | 0.0885 |
| skin_excess_degree_hours | 14787 | 0.0532 | 0.0749 | 0.9993 | 0.926 | 0.2739 |
| mean_set_cooling_c | 14787 | 0.0829 | 0.1155 | 0.9992 | 0.920 | 0.4516 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 477 | 0.998 | 0.0031 | 0.0036 |
| mean_core_cooling_c | 477 | 0.998 | 0.0030 | 0.0126 |
| skin_excess_degree_hours | 462 | 0.998 | 0.0030 | 0.0000 |
| mean_set_cooling_c | 477 | 0.999 | 0.0073 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 899 | 0.0159 | +0.0005 | 0.1143 |
| mean_core_cooling_c | eligible | 899 | 0.0104 | +0.0016 | 0.0661 |
| skin_excess_degree_hours | all | 1302 | 0.0228 | -0.0021 | 0.1285 |
| mean_set_cooling_c | eligible | 899 | 0.0442 | +0.0141 | 0.4218 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 31 | 0.2% | 0.1991 | -0.0528 | 0.4016 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 1457 | 9.8% | 0.0636 | -0.0016 | 0.1398 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 7657 | 51.8% | 0.0375 | +0.0030 | 0.0831 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 3999 | 27.0% | 0.0258 | -0.0016 | 0.0551 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1643 | 11.1% | 0.0341 | +0.0039 | 0.0745 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 31 | 0.2% | 0.0159 | +0.0039 | 0.0282 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 1457 | 9.8% | 0.0118 | -0.0007 | 0.0247 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 7657 | 51.8% | 0.0170 | +0.0007 | 0.0374 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 3999 | 27.0% | 0.0171 | -0.0001 | 0.0371 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1643 | 11.1% | 0.0215 | +0.0037 | 0.0483 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 31 | 0.2% | 0.0262 | +0.0210 | 0.0450 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 1457 | 9.8% | 0.0415 | +0.0032 | 0.0933 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 7657 | 51.8% | 0.0612 | -0.0065 | 0.1344 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 3999 | 27.0% | 0.0414 | +0.0021 | 0.0887 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1643 | 11.1% | 0.0554 | +0.0021 | 0.1192 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 31 | 0.2% | 0.2387 | -0.0360 | 0.4841 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 1457 | 9.8% | 0.1157 | -0.0015 | 0.2456 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 7657 | 51.8% | 0.0805 | -0.0060 | 0.1764 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 3999 | 27.0% | 0.0662 | +0.0082 | 0.1410 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 1643 | 11.1% | 0.1022 | +0.0321 | 0.2308 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 527 | 3.6% | 0.0753 | +0.0047 | 0.1544 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 3503 | 23.7% | 0.0466 | +0.0021 | 0.1023 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 10757 | 72.8% | 0.0318 | +0.0008 | 0.0685 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 527 | 3.6% | 0.0156 | -0.0012 | 0.0334 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 3503 | 23.7% | 0.0158 | +0.0006 | 0.0338 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 10757 | 72.8% | 0.0175 | +0.0008 | 0.0387 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 527 | 3.6% | 0.0660 | +0.0219 | 0.1673 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 3503 | 23.7% | 0.0583 | -0.0031 | 0.1308 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 10757 | 72.8% | 0.0509 | -0.0031 | 0.1119 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 527 | 3.6% | 0.1313 | -0.0357 | 0.3048 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 3503 | 23.7% | 0.0905 | -0.0094 | 0.1937 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 10757 | 72.8% | 0.0780 | +0.0082 | 0.1687 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2015 | 13.6% | 0.0625 | -0.0006 | 0.1360 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 3782 | 25.6% | 0.0372 | +0.0001 | 0.0830 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 8990 | 60.8% | 0.0310 | +0.0022 | 0.0666 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2015 | 13.6% | 0.0120 | -0.0003 | 0.0257 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 3782 | 25.6% | 0.0146 | -0.0011 | 0.0310 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 8990 | 60.8% | 0.0192 | +0.0016 | 0.0428 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 2015 | 13.6% | 0.0449 | +0.0036 | 0.1029 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 3782 | 25.6% | 0.0632 | -0.0103 | 0.1401 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 8990 | 60.8% | 0.0508 | -0.0001 | 0.1116 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2015 | 13.6% | 0.1185 | -0.0038 | 0.2508 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 3782 | 25.6% | 0.0828 | -0.0108 | 0.1762 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 8990 | 60.8% | 0.0749 | +0.0094 | 0.1623 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3317 | 22.4% | 0.0525 | +0.0013 | 0.1138 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 3906 | 26.4% | 0.0364 | -0.0035 | 0.0799 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7564 | 51.1% | 0.0302 | +0.0037 | 0.0651 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3317 | 22.4% | 0.0117 | -0.0001 | 0.0247 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 3906 | 26.4% | 0.0183 | -0.0018 | 0.0411 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7564 | 51.1% | 0.0187 | +0.0023 | 0.0413 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 3317 | 22.4% | 0.0485 | +0.0038 | 0.1088 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 3906 | 26.4% | 0.0637 | -0.0064 | 0.1391 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7564 | 51.1% | 0.0498 | -0.0027 | 0.1100 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3317 | 22.4% | 0.1021 | -0.0036 | 0.2218 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 3906 | 26.4% | 0.0814 | -0.0036 | 0.1806 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7564 | 51.1% | 0.0752 | +0.0083 | 0.1612 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | mean_set_cooling_c |
|---|---|---|---|---|---|
| cairo | 0.97 | 0.0376 | 0.0143 | 0.0389 | 0.0813 |
| darwin | 1.00 | 0.0267 | 0.0182 | 0.0431 | 0.0662 |
| delhi | 0.94 | 0.0318 | 0.0161 | 0.0457 | 0.0756 |
| dubai | 0.78 | 0.0436 | 0.0304 | 0.0724 | 0.1171 |
| guangzhou | 1.00 | 0.0449 | 0.0150 | 0.0426 | 0.0843 |
| houston | 0.00 | 0.0620 | 0.0171 | 0.0619 | 0.1359 |
| lagos | 0.94 | 0.0395 | 0.0192 | 0.0720 | 0.0855 |
| lhasa | 0.00 | 0.4341 | 0.0475 | 0.0846 | 0.7599 |
| manaus | 0.97 | 0.0295 | 0.0194 | 0.0500 | 0.0602 |
| mexico-city | 1.00 | 0.0439 | 0.0172 | 0.0683 | 0.0877 |
| nairobi | 1.00 | 0.0359 | 0.0146 | 0.0548 | 0.0844 |
| phoenix | 1.00 | 0.0463 | 0.0189 | 0.0576 | 0.1213 |
| riyadh | 0.75 | 0.0475 | 0.0278 | 0.0821 | 0.1573 |
| sao-paulo | 0.97 | 0.0460 | 0.0195 | 0.0717 | 0.0902 |
| singapore | 0.97 | 0.0228 | 0.0132 | 0.0332 | 0.0543 |
| sydney | 0.94 | 0.0452 | 0.0144 | 0.0540 | 0.0930 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 17856 | 0.0621 | 0.1488 | 0.9866 | 0.922 | 0.2625 |
| mean_core_cooling_c | 17856 | 0.0202 | 0.0315 | 0.9976 | 0.922 | 0.0988 |
| skin_excess_degree_hours | 17856 | 0.0640 | 0.0939 | 0.9991 | 0.933 | 0.3302 |
| mean_set_cooling_c | 17856 | 0.1167 | 0.2122 | 0.9975 | 0.907 | 0.5534 |

In-domain rows (89.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 16058 | 0.0419 | 0.0650 | 0.9967 | 0.938 | 0.2244 |
| mean_core_cooling_c | 16058 | 0.0179 | 0.0259 | 0.9983 | 0.927 | 0.0926 |
| skin_excess_degree_hours | 16058 | 0.0588 | 0.0826 | 0.9992 | 0.935 | 0.3085 |
| mean_set_cooling_c | 16058 | 0.0901 | 0.1306 | 0.9990 | 0.921 | 0.4938 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 518 | 0.997 | 0.0038 | 0.0065 |
| mean_core_cooling_c | 518 | 0.997 | 0.0037 | 0.0138 |
| skin_excess_degree_hours | 510 | 0.998 | 0.0026 | 0.0000 |
| mean_set_cooling_c | 518 | 0.999 | 0.0032 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 1023 | 0.0180 | -0.0007 | 0.1118 |
| mean_core_cooling_c | eligible | 1023 | 0.0110 | +0.0013 | 0.0488 |
| skin_excess_degree_hours | all | 1488 | 0.0227 | -0.0064 | 0.1254 |
| mean_set_cooling_c | eligible | 1023 | 0.0424 | -0.0054 | 0.3369 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 124 | 0.8% | 0.1379 | -0.0354 | 0.2928 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 1922 | 12.0% | 0.0833 | +0.0165 | 0.1919 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 8277 | 51.5% | 0.0391 | -0.0013 | 0.0867 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 4216 | 26.2% | 0.0281 | -0.0018 | 0.0605 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1519 | 9.5% | 0.0350 | +0.0019 | 0.0751 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 124 | 0.8% | 0.0142 | +0.0020 | 0.0279 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 1922 | 12.0% | 0.0143 | +0.0015 | 0.0304 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 8277 | 51.5% | 0.0178 | -0.0004 | 0.0401 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 4216 | 26.2% | 0.0182 | +0.0006 | 0.0405 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1519 | 9.5% | 0.0223 | +0.0033 | 0.0497 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 124 | 0.8% | 0.0402 | +0.0082 | 0.0738 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 1922 | 12.0% | 0.0639 | -0.0223 | 0.1407 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 8277 | 51.5% | 0.0657 | -0.0034 | 0.1425 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 4216 | 26.2% | 0.0445 | -0.0046 | 0.0968 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1519 | 9.5% | 0.0556 | -0.0097 | 0.1189 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 124 | 0.8% | 0.2084 | -0.0341 | 0.4259 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 1922 | 12.0% | 0.1491 | -0.0281 | 0.3337 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 8277 | 51.5% | 0.0841 | +0.0003 | 0.1781 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 4216 | 26.2% | 0.0695 | -0.0037 | 0.1504 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 1519 | 9.5% | 0.0951 | -0.0070 | 0.2015 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 372 | 2.3% | 0.0707 | -0.0131 | 0.1467 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 3782 | 23.5% | 0.0515 | +0.0047 | 0.1097 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 11904 | 74.1% | 0.0379 | -0.0001 | 0.0796 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 372 | 2.3% | 0.0249 | -0.0097 | 0.0581 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 3782 | 23.5% | 0.0158 | +0.0004 | 0.0349 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 11904 | 74.1% | 0.0183 | +0.0008 | 0.0408 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 372 | 2.3% | 0.1207 | +0.0443 | 0.2824 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 3782 | 23.5% | 0.0664 | -0.0116 | 0.1456 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 11904 | 74.1% | 0.0544 | -0.0065 | 0.1178 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 372 | 2.3% | 0.1403 | -0.0280 | 0.3273 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 3782 | 23.5% | 0.1025 | -0.0049 | 0.2224 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 11904 | 74.1% | 0.0846 | -0.0044 | 0.1828 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2573 | 16.0% | 0.0805 | +0.0087 | 0.1845 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 26.8% | 0.0389 | +0.0006 | 0.0877 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9176 | 57.1% | 0.0325 | -0.0015 | 0.0694 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2573 | 16.0% | 0.0138 | +0.0015 | 0.0296 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 26.8% | 0.0146 | -0.0003 | 0.0315 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9176 | 57.1% | 0.0206 | +0.0005 | 0.0456 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 2573 | 16.0% | 0.0635 | -0.0166 | 0.1402 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 26.8% | 0.0668 | -0.0061 | 0.1435 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 9176 | 57.1% | 0.0537 | -0.0039 | 0.1172 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 2573 | 16.0% | 0.1448 | -0.0236 | 0.3297 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 26.8% | 0.0882 | -0.0002 | 0.1881 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9176 | 57.1% | 0.0756 | -0.0022 | 0.1643 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4123 | 25.7% | 0.0654 | +0.0079 | 0.1470 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4154 | 25.9% | 0.0379 | -0.0059 | 0.0847 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7781 | 48.5% | 0.0315 | +0.0004 | 0.0678 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4123 | 25.7% | 0.0134 | +0.0019 | 0.0292 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4154 | 25.9% | 0.0194 | -0.0016 | 0.0452 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7781 | 48.5% | 0.0195 | +0.0008 | 0.0424 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 4123 | 25.7% | 0.0611 | -0.0107 | 0.1321 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4154 | 25.9% | 0.0705 | -0.0052 | 0.1538 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7781 | 48.5% | 0.0513 | -0.0050 | 0.1103 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4123 | 25.7% | 0.1244 | -0.0132 | 0.2719 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4154 | 25.9% | 0.0856 | +0.0002 | 0.1865 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 7781 | 48.5% | 0.0742 | -0.0036 | 0.1605 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | mean_set_cooling_c |
|---|---|---|---|---|---|
| DJF | 0.83 | 0.1181 | 0.0175 | 0.0650 | 0.1714 |
| JJA | 0.81 | 0.0471 | 0.0256 | 0.0746 | 0.1207 |
| MAM | 0.97 | 0.0407 | 0.0199 | 0.0580 | 0.0892 |
| SON | 0.99 | 0.0425 | 0.0179 | 0.0586 | 0.0854 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 17856 | 0.0447 | 0.0828 | 0.9959 | 0.933 | 0.2271 |
| mean_core_cooling_c | 17856 | 0.0181 | 0.0262 | 0.9984 | 0.935 | 0.0960 |
| skin_excess_degree_hours | 17856 | 0.0576 | 0.0827 | 0.9993 | 0.941 | 0.3102 |
| mean_set_cooling_c | 17856 | 0.0937 | 0.1491 | 0.9988 | 0.922 | 0.4976 |

In-domain rows (95.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 16957 | 0.0402 | 0.0632 | 0.9973 | 0.936 | 0.2164 |
| mean_core_cooling_c | 16957 | 0.0175 | 0.0249 | 0.9985 | 0.936 | 0.0941 |
| skin_excess_degree_hours | 16957 | 0.0563 | 0.0799 | 0.9993 | 0.941 | 0.3045 |
| mean_set_cooling_c | 16957 | 0.0857 | 0.1230 | 0.9991 | 0.925 | 0.4760 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 547 | 0.998 | 0.0041 | 0.0039 |
| mean_core_cooling_c | 547 | 0.997 | 0.0030 | 0.0127 |
| skin_excess_degree_hours | 528 | 0.998 | 0.0030 | 0.0000 |
| mean_set_cooling_c | 547 | 0.999 | 0.0067 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 992 | 0.0147 | -0.0020 | 0.0743 |
| mean_core_cooling_c | eligible | 992 | 0.0098 | -0.0004 | 0.0563 |
| skin_excess_degree_hours | all | 1488 | 0.0228 | +0.0010 | 0.1338 |
| mean_set_cooling_c | eligible | 992 | 0.0408 | -0.0101 | 0.3065 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 279 | 1.7% | 0.1743 | +0.0015 | 0.3582 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 2201 | 13.0% | 0.0674 | +0.0075 | 0.1487 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 8339 | 49.2% | 0.0377 | -0.0017 | 0.0843 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 4247 | 25.1% | 0.0263 | -0.0032 | 0.0590 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1891 | 11.2% | 0.0310 | -0.0006 | 0.0689 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 279 | 1.7% | 0.0159 | +0.0045 | 0.0320 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 2201 | 13.0% | 0.0132 | +0.0007 | 0.0280 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 8339 | 49.2% | 0.0178 | +0.0002 | 0.0390 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 4247 | 25.1% | 0.0177 | -0.0005 | 0.0397 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1891 | 11.2% | 0.0211 | -0.0004 | 0.0462 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 279 | 1.7% | 0.0406 | +0.0101 | 0.0687 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 2201 | 13.0% | 0.0516 | -0.0017 | 0.1145 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 8339 | 49.2% | 0.0648 | +0.0002 | 0.1407 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 4247 | 25.1% | 0.0444 | +0.0026 | 0.0972 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1891 | 11.2% | 0.0532 | +0.0016 | 0.1204 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 279 | 1.7% | 0.2557 | +0.0335 | 0.5421 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 2201 | 13.0% | 0.1189 | +0.0026 | 0.2570 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 8339 | 49.2% | 0.0805 | +0.0039 | 0.1715 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 4247 | 25.1% | 0.0672 | -0.0108 | 0.1441 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 1891 | 11.2% | 0.0864 | -0.0074 | 0.1879 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 620 | 3.7% | 0.0889 | -0.0042 | 0.1916 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 3937 | 23.2% | 0.0490 | +0.0024 | 0.1090 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 12400 | 73.1% | 0.0349 | -0.0016 | 0.0742 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 620 | 3.7% | 0.0210 | -0.0032 | 0.0404 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 3937 | 23.2% | 0.0166 | +0.0004 | 0.0358 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 12400 | 73.1% | 0.0177 | +0.0002 | 0.0389 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 620 | 3.7% | 0.0839 | +0.0343 | 0.2256 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 3937 | 23.2% | 0.0635 | -0.0059 | 0.1395 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 12400 | 73.1% | 0.0526 | +0.0014 | 0.1145 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 620 | 3.7% | 0.1525 | +0.0137 | 0.3458 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 3937 | 23.2% | 0.0935 | +0.0091 | 0.1981 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 12400 | 73.1% | 0.0799 | -0.0046 | 0.1701 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 3038 | 17.9% | 0.0749 | +0.0044 | 0.1698 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 25.4% | 0.0384 | -0.0014 | 0.0883 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9610 | 56.7% | 0.0300 | -0.0021 | 0.0650 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 3038 | 17.9% | 0.0136 | +0.0009 | 0.0287 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 25.4% | 0.0153 | +0.0007 | 0.0327 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9610 | 56.7% | 0.0198 | -0.0004 | 0.0442 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 3038 | 17.9% | 0.0537 | +0.0014 | 0.1206 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 25.4% | 0.0666 | -0.0033 | 0.1442 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 9610 | 56.7% | 0.0525 | +0.0026 | 0.1134 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 3038 | 17.9% | 0.1326 | +0.0102 | 0.2853 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 4309 | 25.4% | 0.0823 | +0.0068 | 0.1714 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 9610 | 56.7% | 0.0724 | -0.0075 | 0.1562 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4588 | 27.1% | 0.0624 | +0.0038 | 0.1369 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4185 | 24.7% | 0.0373 | -0.0062 | 0.0830 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 8184 | 48.3% | 0.0292 | -0.0005 | 0.0633 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4588 | 27.1% | 0.0132 | +0.0013 | 0.0281 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4185 | 24.7% | 0.0189 | -0.0000 | 0.0414 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 8184 | 48.3% | 0.0193 | -0.0005 | 0.0428 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 4588 | 27.1% | 0.0546 | +0.0042 | 0.1209 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4185 | 24.7% | 0.0684 | -0.0017 | 0.1502 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 8184 | 48.3% | 0.0510 | +0.0003 | 0.1121 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 4588 | 27.1% | 0.1146 | +0.0084 | 0.2477 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4185 | 24.7% | 0.0807 | +0.0051 | 0.1692 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 8184 | 48.3% | 0.0721 | -0.0088 | 0.1556 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | mean_set_cooling_c |
|---|---|---|---|---|---|
| 2019 | 0.96 | 0.0452 | 0.0185 | 0.0541 | 0.0914 |
| 2021 | 0.96 | 0.0405 | 0.0169 | 0.0586 | 0.0883 |
| 2023 | 0.93 | 0.0482 | 0.0190 | 0.0600 | 0.1015 |

## Cost

- Surrogate: 21.9 µs per material (all targets)
- Physics: 0.2448 s per simulation
- Speed-up: ~11,197x
- Training time: 3228.9 s; scikit-learn 1.9.1
