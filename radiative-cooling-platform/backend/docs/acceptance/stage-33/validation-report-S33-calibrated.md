# Surrogate validation report – S33-M10-16city-3yr-calibrated

- Model: `cd19009a-26d3-46b4-9dae-37c146d72a9d`  Dataset: `d141df80-3b83-42f5-bc7c-ac23f336af02`
- Regressor family: `mlp_ensemble` (3 x MLP [88x44], Gaussian spread + split-conformal calibration)
- Dataset sampling strategy: `sobol_simplex`
- Rows: 36864; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 3.569 (q = 0.95, 31 features); material simplex radius 1.954 (8 variables)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **prediction, ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **ACCEPTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0358 | 0.05 | 0.917 | — | — | — | yes |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | — | — | 0.917 | 0.998 | 0.0026 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.83 | 0.0181 | 0.05 | 0.917 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0155 | 0.03 | 0.920 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | — | — | 0.920 | 0.998 | 0.0029 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.83 | 0.0109 | 0.03 | 0.920 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0486 | 0.1 | 0.924 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | — | — | 0.924 | 0.999 | 0.0012 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.83 | 0.0217 | 0.1 | 0.924 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.83 | 0.0287 | 0.05 | 0.918 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.83 | — | — | 0.918 | 0.998 | 0.0035 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.83 | 0.0358 | 0.05 | 0.918 | — | — | — | yes |
| prediction | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0819 | 0.15 | 0.921 | — | — | — | yes |
| ranking | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | — | — | 0.921 | 0.999 | 0.0028 | 0.15 | yes |
| aggregate | leave_one_city | mean_set_cooling_c | in_domain | 0.83 | 0.0493 | 0.15 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0407 | 0.05 | 0.910 | — | — | — | yes |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | — | — | 0.910 | 0.998 | 0.0040 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.90 | 0.0191 | 0.05 | 0.910 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0166 | 0.03 | 0.928 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | — | — | 0.928 | 0.998 | 0.0027 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.90 | 0.0115 | 0.03 | 0.928 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0504 | 0.1 | 0.921 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | — | — | 0.921 | 0.998 | 0.0014 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.90 | 0.0193 | 0.1 | 0.921 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | 0.0297 | 0.05 | 0.922 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | — | — | 0.922 | 0.997 | 0.0039 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.90 | 0.0319 | 0.05 | 0.922 | — | — | — | yes |
| prediction | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0892 | 0.15 | 0.906 | — | — | — | yes |
| ranking | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | — | — | 0.906 | 0.999 | 0.0053 | 0.15 | yes |
| aggregate | leave_one_season | mean_set_cooling_c | in_domain | 0.90 | 0.0439 | 0.15 | 0.906 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0412 | 0.05 | 0.911 | — | — | — | yes |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | — | — | 0.911 | 0.998 | 0.0019 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.95 | 0.0177 | 0.05 | 0.911 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0157 | 0.03 | 0.937 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | — | — | 0.937 | 0.998 | 0.0033 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.95 | 0.0098 | 0.03 | 0.937 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0491 | 0.1 | 0.930 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | — | — | 0.930 | 0.998 | 0.0019 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.95 | 0.0212 | 0.1 | 0.930 | — | — | — | yes |
| prediction | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | 0.0293 | 0.05 | 0.926 | — | — | — | yes |
| ranking | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | — | — | 0.926 | 0.997 | 0.0035 | 0.05 | yes |
| aggregate | leave_one_year | peak_core_temperature_c | in_domain | 0.95 | 0.0335 | 0.05 | 0.926 | — | — | — | yes |
| prediction | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0881 | 0.15 | 0.916 | — | — | — | yes |
| ranking | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | — | — | 0.916 | 0.999 | 0.0042 | 0.15 | yes |
| aggregate | leave_one_year | mean_set_cooling_c | in_domain | 0.95 | 0.0478 | 0.15 | 0.916 | — | — | — | yes |

## Aggregate interval calibration

| target | basis | split | units | nominal | raw coverage | calibrated coverage | raw width | calibrated width | CQR margin |
|---|---|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | leave_one_city | 1856 | 0.900 | 0.995 | 0.902 | 0.1797 | 0.1008 | -0.0397 |
| mean_core_cooling_c | eligible | leave_one_city | 1856 | 0.900 | 0.991 | 0.907 | 0.0915 | 0.0558 | -0.0182 |
| skin_excess_degree_hours | all | leave_one_city | 2688 | 0.900 | 1.000 | 0.896 | 0.2636 | 0.1098 | -0.0768 |
| peak_core_temperature_c | all | leave_one_city | 2688 | 0.900 | 0.908 | 0.903 | 0.1826 | 0.1791 | -0.0018 |
| mean_set_cooling_c | eligible | leave_one_city | 1856 | 0.900 | 0.988 | 0.919 | 0.4459 | 0.2752 | -0.0899 |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0407 | 0.0699 | 0.9973 | 0.909 | 0.2015 |
| mean_core_cooling_c | 36864 | 0.0151 | 0.0218 | 0.9987 | 0.935 | 0.0852 |
| skin_excess_degree_hours | 36864 | 0.0465 | 0.0667 | 0.9995 | 0.926 | 0.2528 |
| peak_core_temperature_c | 36864 | 0.0280 | 0.0403 | 0.9995 | 0.911 | 0.1439 |
| mean_set_cooling_c | 36864 | 0.0878 | 0.1337 | 0.9990 | 0.917 | 0.4921 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0575 | 0.1636 | 0.9853 | 0.898 | 0.2251 |
| mean_core_cooling_c | 36864 | 0.0168 | 0.0249 | 0.9983 | 0.911 | 0.0837 |
| skin_excess_degree_hours | 36864 | 0.0524 | 0.0770 | 0.9993 | 0.921 | 0.2772 |
| peak_core_temperature_c | 36864 | 0.0311 | 0.0470 | 0.9993 | 0.915 | 0.1572 |
| mean_set_cooling_c | 36864 | 0.1225 | 0.2883 | 0.9954 | 0.897 | 0.5311 |

In-domain rows (82.8% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 30528 | 0.0358 | 0.0497 | 0.9980 | 0.917 | 0.1912 |
| mean_core_cooling_c | 30528 | 0.0155 | 0.0220 | 0.9987 | 0.920 | 0.0811 |
| skin_excess_degree_hours | 30528 | 0.0486 | 0.0689 | 0.9994 | 0.924 | 0.2632 |
| peak_core_temperature_c | 30528 | 0.0287 | 0.0417 | 0.9994 | 0.918 | 0.1497 |
| mean_set_cooling_c | 30528 | 0.0819 | 0.1116 | 0.9992 | 0.921 | 0.4766 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 477 | 0.998 | 0.0026 | 0.0000 |
| mean_core_cooling_c | 477 | 0.998 | 0.0029 | 0.0119 |
| skin_excess_degree_hours | 469 | 0.999 | 0.0012 | 0.0000 |
| peak_core_temperature_c | 477 | 0.998 | 0.0035 | 0.0127 |
| mean_set_cooling_c | 477 | 0.999 | 0.0028 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 1856 | 0.0181 | +0.0036 | 0.1194 |
| mean_core_cooling_c | eligible | 1856 | 0.0109 | +0.0021 | 0.0688 |
| skin_excess_degree_hours | all | 2688 | 0.0217 | -0.0043 | 0.1196 |
| peak_core_temperature_c | all | 2688 | 0.0358 | -0.0032 | 0.2580 |
| mean_set_cooling_c | eligible | 1856 | 0.0493 | +0.0126 | 0.4682 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.1139 | -0.0062 | 0.2371 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0636 | -0.0049 | 0.1377 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0350 | +0.0025 | 0.0757 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0267 | -0.0002 | 0.0566 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0355 | +0.0118 | 0.0746 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.0117 | +0.0030 | 0.0233 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0102 | -0.0011 | 0.0208 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0148 | +0.0014 | 0.0333 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0167 | -0.0004 | 0.0360 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0206 | +0.0048 | 0.0440 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.0161 | +0.0075 | 0.0316 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0273 | -0.0030 | 0.0636 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0549 | -0.0053 | 0.1197 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0410 | -0.0020 | 0.0882 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0575 | -0.0093 | 0.1264 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.0122 | +0.0053 | 0.0241 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.0170 | +0.0023 | 0.0349 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0273 | +0.0022 | 0.0602 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0297 | +0.0010 | 0.0643 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.0437 | -0.0026 | 0.0972 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 64 | 0.2% | 0.1716 | +0.1054 | 0.3393 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 3008 | 9.8% | 0.1115 | -0.0013 | 0.2406 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 15808 | 51.8% | 0.0793 | +0.0010 | 0.1666 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 8256 | 27.0% | 0.0672 | +0.0187 | 0.1413 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3392 | 11.1% | 0.1019 | +0.0003 | 0.2190 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0686 | -0.0088 | 0.1512 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0429 | +0.0031 | 0.0935 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0319 | +0.0022 | 0.0681 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0127 | -0.0028 | 0.0260 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0134 | +0.0011 | 0.0292 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0163 | +0.0012 | 0.0360 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0482 | +0.0082 | 0.1244 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0471 | -0.0074 | 0.1089 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0492 | -0.0043 | 0.1079 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.0211 | -0.0004 | 0.0450 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0241 | +0.0042 | 0.0517 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0306 | +0.0005 | 0.0670 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 1088 | 3.6% | 0.1277 | -0.0139 | 0.2822 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 7232 | 23.7% | 0.0883 | +0.0035 | 0.1863 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 22208 | 72.8% | 0.0776 | +0.0074 | 0.1632 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0603 | -0.0031 | 0.1303 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0341 | +0.0034 | 0.0731 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0310 | +0.0026 | 0.0659 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0105 | -0.0006 | 0.0214 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0120 | -0.0000 | 0.0261 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0181 | +0.0018 | 0.0393 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0283 | -0.0023 | 0.0655 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0570 | -0.0063 | 0.1234 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0497 | -0.0044 | 0.1077 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.0179 | +0.0028 | 0.0367 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0249 | +0.0022 | 0.0551 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0328 | +0.0006 | 0.0703 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 4160 | 13.6% | 0.1100 | +0.0001 | 0.2380 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 7808 | 25.6% | 0.0797 | -0.0027 | 0.1656 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18560 | 60.8% | 0.0765 | +0.0105 | 0.1609 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0494 | +0.0006 | 0.1086 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0332 | -0.0020 | 0.0717 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0312 | +0.0047 | 0.0665 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0100 | -0.0005 | 0.0208 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0149 | +0.0001 | 0.0337 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0182 | +0.0021 | 0.0394 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0367 | -0.0009 | 0.0882 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0587 | -0.0038 | 0.1265 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0487 | -0.0067 | 0.1054 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0188 | +0.0019 | 0.0388 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0296 | +0.0040 | 0.0658 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0326 | -0.0002 | 0.0696 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 6848 | 22.4% | 0.0961 | +0.0015 | 0.2050 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8064 | 26.4% | 0.0813 | +0.0001 | 0.1690 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 15616 | 51.1% | 0.0760 | +0.0104 | 0.1599 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c |
|---|---|---|---|---|---|---|
| cairo | 0.97 | 0.0419 | 0.0119 | 0.0367 | 0.0257 | 0.0865 |
| darwin | 1.00 | 0.0282 | 0.0192 | 0.0417 | 0.0315 | 0.0650 |
| delhi | 0.94 | 0.0330 | 0.0147 | 0.0418 | 0.0303 | 0.0821 |
| dubai | 0.78 | 0.0382 | 0.0255 | 0.0721 | 0.0428 | 0.1110 |
| guangzhou | 1.00 | 0.0363 | 0.0128 | 0.0429 | 0.0240 | 0.0734 |
| houston | 0.00 | 0.0566 | 0.0145 | 0.0482 | 0.0257 | 0.1261 |
| lagos | 0.94 | 0.0411 | 0.0167 | 0.0628 | 0.0319 | 0.0823 |
| lhasa | 0.00 | 0.3401 | 0.0235 | 0.0708 | 0.0403 | 0.6102 |
| manaus | 0.97 | 0.0299 | 0.0190 | 0.0488 | 0.0268 | 0.0716 |
| mexico-city | 1.00 | 0.0389 | 0.0140 | 0.0580 | 0.0280 | 0.0951 |
| nairobi | 1.00 | 0.0346 | 0.0122 | 0.0501 | 0.0248 | 0.0770 |
| phoenix | 1.00 | 0.0443 | 0.0169 | 0.0555 | 0.0331 | 0.1072 |
| riyadh | 0.75 | 0.0504 | 0.0231 | 0.0739 | 0.0582 | 0.1464 |
| sao-paulo | 0.97 | 0.0408 | 0.0182 | 0.0561 | 0.0274 | 0.0742 |
| singapore | 0.97 | 0.0228 | 0.0142 | 0.0342 | 0.0235 | 0.0574 |
| sydney | 0.94 | 0.0430 | 0.0130 | 0.0457 | 0.0237 | 0.0946 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0561 | 0.1205 | 0.9920 | 0.890 | 0.2330 |
| mean_core_cooling_c | 36864 | 0.0184 | 0.0276 | 0.9979 | 0.920 | 0.0942 |
| skin_excess_degree_hours | 36864 | 0.0536 | 0.0787 | 0.9993 | 0.917 | 0.2744 |
| peak_core_temperature_c | 36864 | 0.0321 | 0.0490 | 0.9993 | 0.920 | 0.1699 |
| mean_set_cooling_c | 36864 | 0.1148 | 0.2060 | 0.9976 | 0.890 | 0.5532 |

In-domain rows (89.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 33152 | 0.0407 | 0.0622 | 0.9971 | 0.910 | 0.2047 |
| mean_core_cooling_c | 33152 | 0.0166 | 0.0236 | 0.9984 | 0.928 | 0.0894 |
| skin_excess_degree_hours | 33152 | 0.0504 | 0.0718 | 0.9994 | 0.921 | 0.2655 |
| peak_core_temperature_c | 33152 | 0.0297 | 0.0429 | 0.9994 | 0.922 | 0.1585 |
| mean_set_cooling_c | 33152 | 0.0892 | 0.1258 | 0.9990 | 0.906 | 0.4951 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 518 | 0.998 | 0.0040 | 0.0008 |
| mean_core_cooling_c | 518 | 0.998 | 0.0027 | 0.0125 |
| skin_excess_degree_hours | 518 | 0.998 | 0.0014 | 0.0000 |
| peak_core_temperature_c | 518 | 0.997 | 0.0039 | 0.0125 |
| mean_set_cooling_c | 518 | 0.999 | 0.0053 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 2112 | 0.0191 | +0.0116 | 0.1091 |
| mean_core_cooling_c | eligible | 2112 | 0.0115 | +0.0018 | 0.0779 |
| skin_excess_degree_hours | all | 3072 | 0.0193 | +0.0013 | 0.1346 |
| peak_core_temperature_c | all | 3072 | 0.0319 | +0.0003 | 0.2765 |
| mean_set_cooling_c | eligible | 2112 | 0.0439 | +0.0016 | 0.3813 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.1500 | -0.0392 | 0.3254 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0812 | +0.0237 | 0.1903 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0369 | +0.0017 | 0.0790 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0280 | +0.0081 | 0.0601 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0372 | +0.0191 | 0.0776 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.0126 | +0.0021 | 0.0234 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0123 | +0.0029 | 0.0252 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0156 | +0.0010 | 0.0343 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0185 | +0.0018 | 0.0401 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0227 | +0.0001 | 0.0487 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.0306 | +0.0050 | 0.0590 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0389 | -0.0071 | 0.0884 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0571 | +0.0015 | 0.1245 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0418 | +0.0060 | 0.0892 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0540 | -0.0029 | 0.1128 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.0248 | +0.0123 | 0.0515 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.0208 | -0.0050 | 0.0414 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0292 | +0.0022 | 0.0644 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0308 | +0.0044 | 0.0672 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0415 | +0.0036 | 0.0876 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 256 | 0.8% | 0.2551 | +0.1385 | 0.5229 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 3968 | 12.0% | 0.1431 | +0.0279 | 0.3113 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 17088 | 51.5% | 0.0829 | +0.0034 | 0.1757 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 8704 | 26.2% | 0.0699 | +0.0045 | 0.1503 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3136 | 9.5% | 0.0957 | -0.0063 | 0.2057 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0587 | -0.0104 | 0.1282 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0473 | +0.0074 | 0.0992 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0381 | +0.0079 | 0.0789 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0199 | -0.0074 | 0.0417 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0142 | +0.0025 | 0.0303 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0172 | +0.0013 | 0.0381 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0898 | +0.0360 | 0.2275 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0515 | -0.0034 | 0.1154 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0488 | +0.0017 | 0.1051 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.0331 | -0.0008 | 0.0800 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0252 | +0.0011 | 0.0544 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0310 | +0.0025 | 0.0678 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 768 | 2.3% | 0.1366 | -0.0012 | 0.2838 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 7808 | 23.5% | 0.0993 | +0.0214 | 0.2118 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 24576 | 74.1% | 0.0846 | +0.0023 | 0.1800 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0793 | +0.0167 | 0.1837 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0365 | +0.0015 | 0.0783 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0319 | +0.0075 | 0.0683 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0122 | +0.0022 | 0.0250 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0123 | +0.0011 | 0.0272 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0198 | +0.0013 | 0.0427 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0370 | -0.0033 | 0.0830 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0584 | -0.0000 | 0.1253 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0504 | +0.0032 | 0.1071 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.0207 | -0.0028 | 0.0420 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0257 | -0.0004 | 0.0585 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0341 | +0.0047 | 0.0732 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 5312 | 16.0% | 0.1423 | +0.0343 | 0.3132 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 26.8% | 0.0848 | +0.0038 | 0.1797 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 18944 | 57.1% | 0.0764 | +0.0004 | 0.1631 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0631 | +0.0123 | 0.1406 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0370 | -0.0010 | 0.0790 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0309 | +0.0092 | 0.0661 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0117 | +0.0021 | 0.0243 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0161 | +0.0005 | 0.0376 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0194 | +0.0015 | 0.0417 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0419 | -0.0010 | 0.0937 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0629 | -0.0028 | 0.1350 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0483 | +0.0047 | 0.1027 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.0213 | -0.0030 | 0.0437 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0324 | +0.0053 | 0.0753 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0327 | +0.0032 | 0.0702 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 8512 | 25.7% | 0.1202 | +0.0219 | 0.2606 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8576 | 25.9% | 0.0876 | +0.0003 | 0.1850 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16064 | 48.5% | 0.0737 | +0.0022 | 0.1570 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c |
|---|---|---|---|---|---|---|
| DJF | 0.83 | 0.0965 | 0.0165 | 0.0483 | 0.0230 | 0.1750 |
| JJA | 0.81 | 0.0441 | 0.0239 | 0.0626 | 0.0416 | 0.1073 |
| MAM | 0.97 | 0.0429 | 0.0174 | 0.0514 | 0.0330 | 0.0927 |
| SON | 0.99 | 0.0407 | 0.0157 | 0.0523 | 0.0307 | 0.0844 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 36864 | 0.0449 | 0.0768 | 0.9968 | 0.906 | 0.2227 |
| mean_core_cooling_c | 36864 | 0.0162 | 0.0237 | 0.9985 | 0.934 | 0.0899 |
| skin_excess_degree_hours | 36864 | 0.0502 | 0.0727 | 0.9994 | 0.929 | 0.2761 |
| peak_core_temperature_c | 36864 | 0.0304 | 0.0438 | 0.9994 | 0.923 | 0.1619 |
| mean_set_cooling_c | 36864 | 0.0947 | 0.1446 | 0.9988 | 0.911 | 0.5066 |

In-domain rows (95.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 35008 | 0.0412 | 0.0630 | 0.9975 | 0.911 | 0.2150 |
| mean_core_cooling_c | 35008 | 0.0157 | 0.0225 | 0.9986 | 0.937 | 0.0884 |
| skin_excess_degree_hours | 35008 | 0.0491 | 0.0702 | 0.9994 | 0.930 | 0.2718 |
| peak_core_temperature_c | 35008 | 0.0293 | 0.0417 | 0.9995 | 0.926 | 0.1586 |
| mean_set_cooling_c | 35008 | 0.0881 | 0.1234 | 0.9991 | 0.916 | 0.4924 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 547 | 0.998 | 0.0019 | 0.0000 |
| mean_core_cooling_c | 547 | 0.998 | 0.0033 | 0.0143 |
| skin_excess_degree_hours | 536 | 0.998 | 0.0019 | 0.0000 |
| peak_core_temperature_c | 547 | 0.997 | 0.0035 | 0.0123 |
| mean_set_cooling_c | 547 | 0.999 | 0.0042 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 2048 | 0.0177 | -0.0010 | 0.0947 |
| mean_core_cooling_c | eligible | 2048 | 0.0098 | -0.0015 | 0.0639 |
| skin_excess_degree_hours | all | 3072 | 0.0212 | +0.0004 | 0.1347 |
| peak_core_temperature_c | all | 3072 | 0.0335 | -0.0088 | 0.3024 |
| mean_set_cooling_c | eligible | 2048 | 0.0478 | -0.0178 | 0.3062 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.1661 | -0.0145 | 0.3639 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0708 | +0.0112 | 0.1549 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0377 | -0.0012 | 0.0814 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0277 | -0.0032 | 0.0590 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0344 | +0.0014 | 0.0726 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.0150 | +0.0033 | 0.0287 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0111 | +0.0014 | 0.0221 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0152 | +0.0006 | 0.0341 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0168 | -0.0021 | 0.0362 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0204 | -0.0012 | 0.0436 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.0208 | -0.0000 | 0.0391 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0349 | -0.0044 | 0.0798 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0563 | +0.0007 | 0.1201 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0426 | +0.0066 | 0.0915 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0522 | -0.0098 | 0.1119 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.0194 | +0.0010 | 0.0393 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.0206 | +0.0007 | 0.0408 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0287 | +0.0016 | 0.0634 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0320 | -0.0015 | 0.0697 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0381 | -0.0108 | 0.0808 |
| mean_set_cooling_c | air_temperature_mean_c | < 10 | 576 | 1.7% | 0.2732 | +0.0514 | 0.5841 |
| mean_set_cooling_c | air_temperature_mean_c | [10, 20) | 4544 | 13.0% | 0.1232 | +0.0007 | 0.2657 |
| mean_set_cooling_c | air_temperature_mean_c | [20, 30) | 17216 | 49.2% | 0.0816 | +0.0046 | 0.1727 |
| mean_set_cooling_c | air_temperature_mean_c | [30, 35) | 8768 | 25.1% | 0.0686 | -0.0124 | 0.1445 |
| mean_set_cooling_c | air_temperature_mean_c | >= 35 | 3904 | 11.2% | 0.0923 | -0.0272 | 0.1959 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0793 | -0.0025 | 0.1725 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0472 | +0.0006 | 0.1049 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0374 | -0.0001 | 0.0779 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0167 | -0.0036 | 0.0307 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0136 | +0.0005 | 0.0282 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0162 | -0.0001 | 0.0360 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0603 | +0.0242 | 0.1572 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0506 | -0.0053 | 0.1140 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0480 | +0.0009 | 0.1045 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.0249 | +0.0010 | 0.0538 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0267 | +0.0047 | 0.0590 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0304 | -0.0025 | 0.0662 |
| mean_set_cooling_c | ghi_mean_w_m2 | [100, 300) | 1280 | 3.7% | 0.1474 | +0.0059 | 0.3211 |
| mean_set_cooling_c | ghi_mean_w_m2 | [300, 600) | 8128 | 23.2% | 0.0938 | +0.0053 | 0.2029 |
| mean_set_cooling_c | ghi_mean_w_m2 | >= 600 | 25600 | 73.1% | 0.0833 | -0.0060 | 0.1741 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0769 | +0.0087 | 0.1681 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0370 | +0.0016 | 0.0792 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0319 | -0.0035 | 0.0682 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0118 | +0.0019 | 0.0237 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0123 | +0.0016 | 0.0269 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0184 | -0.0015 | 0.0399 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0335 | -0.0028 | 0.0763 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0574 | -0.0042 | 0.1209 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0502 | +0.0033 | 0.1074 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.0207 | +0.0007 | 0.0411 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0256 | +0.0014 | 0.0575 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0338 | -0.0020 | 0.0726 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 6272 | 17.9% | 0.1349 | +0.0091 | 0.2897 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 8896 | 25.4% | 0.0825 | +0.0099 | 0.1734 |
| mean_set_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 19840 | 56.7% | 0.0758 | -0.0125 | 0.1603 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0628 | +0.0073 | 0.1387 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0368 | -0.0022 | 0.0781 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0314 | -0.0031 | 0.0672 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0112 | +0.0018 | 0.0228 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0152 | +0.0008 | 0.0351 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0184 | -0.0017 | 0.0396 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0385 | -0.0014 | 0.0886 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0605 | -0.0036 | 0.1277 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0491 | +0.0032 | 0.1049 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.0210 | -0.0000 | 0.0426 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0307 | +0.0031 | 0.0681 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0333 | -0.0029 | 0.0716 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 9472 | 27.1% | 0.1166 | +0.0082 | 0.2498 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 8640 | 24.7% | 0.0832 | +0.0083 | 0.1755 |
| mean_set_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 16896 | 48.3% | 0.0746 | -0.0149 | 0.1571 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c | mean_set_cooling_c |
|---|---|---|---|---|---|---|
| 2019 | 0.96 | 0.0426 | 0.0160 | 0.0477 | 0.0304 | 0.0917 |
| 2021 | 0.96 | 0.0441 | 0.0150 | 0.0502 | 0.0287 | 0.0889 |
| 2023 | 0.93 | 0.0481 | 0.0177 | 0.0528 | 0.0321 | 0.1036 |

## Cost

- Surrogate: 7.6 µs per material (all targets)
- Physics: 0.2453 s per simulation
- Speed-up: ~32,389x
- Training time: 4296.7 s; scikit-learn 1.9.1
