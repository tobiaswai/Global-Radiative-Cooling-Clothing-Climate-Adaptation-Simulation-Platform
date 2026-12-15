# Surrogate validation report – S27-M7-D1-GBDT-L1

- Model: `96f8aebd-6a50-47d2-b7b1-8c83011279c8`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Regressor family: `gradient_boosting`
- Rows: 12000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2023; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.279 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0661 | 0.05 | 0.966 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.966 | 0.984 | 0.0079 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0310 | 0.05 | 0.966 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0242 | 0.03 | 0.926 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.926 | 0.984 | 0.0031 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0218 | 0.03 | 0.926 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0852 | 0.1 | 0.906 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.906 | 0.982 | 0.0063 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0570 | 0.1 | 0.906 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0770 | 0.05 | 0.924 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.924 | 0.983 | 0.0067 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0314 | 0.05 | 0.924 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0242 | 0.03 | 0.910 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.910 | 0.983 | 0.0032 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0192 | 0.03 | 0.910 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0863 | 0.1 | 0.887 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.887 | 0.979 | 0.0086 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0538 | 0.1 | 0.887 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 12000 | 0.0834 | 0.1818 | 0.9612 | 0.935 | 0.6134 |
| mean_core_cooling_c | 12000 | 0.0231 | 0.0355 | 0.9895 | 0.919 | 0.2157 |
| skin_excess_degree_hours | 12000 | 0.0819 | 0.1179 | 0.9959 | 0.905 | 0.6520 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 12000 | 0.1328 | 0.4754 | 0.7351 | 0.941 | 1.0574 |
| mean_core_cooling_c | 12000 | 0.0248 | 0.0378 | 0.9881 | 0.925 | 0.2271 |
| skin_excess_degree_hours | 12000 | 0.0861 | 0.1221 | 0.9956 | 0.908 | 0.6930 |

In-domain rows (90.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 10911 | 0.0661 | 0.1204 | 0.9688 | 0.966 | 0.9855 |
| mean_core_cooling_c | 10911 | 0.0242 | 0.0365 | 0.9886 | 0.926 | 0.2285 |
| skin_excess_degree_hours | 10911 | 0.0852 | 0.1183 | 0.9954 | 0.906 | 0.6902 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 812 | 0.984 | 0.0079 | 0.0042 |
| mean_core_cooling_c | 812 | 0.984 | 0.0031 | 0.0120 |
| skin_excess_degree_hours | 784 | 0.982 | 0.0063 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 59 | 0.0310 | +0.0029 | 0.1057 |
| mean_core_cooling_c | eligible | 59 | 0.0218 | -0.0023 | 0.0621 |
| skin_excess_degree_hours | all | 510 | 0.0570 | +0.0060 | 0.2734 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 9 | 0.1% | 0.6332 | +0.3961 | 1.2623 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 1119 | 10.3% | 0.1896 | +0.0011 | 0.4259 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 5802 | 53.2% | 0.0532 | -0.0032 | 0.1122 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 2784 | 25.5% | 0.0463 | -0.0033 | 0.0994 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1197 | 11.0% | 0.0549 | -0.0012 | 0.1213 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 9 | 0.1% | 0.0099 | -0.0052 | 0.0159 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 1119 | 10.3% | 0.0132 | -0.0023 | 0.0298 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 5802 | 53.2% | 0.0190 | +0.0004 | 0.0475 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 2784 | 25.5% | 0.0330 | +0.0004 | 0.0741 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1197 | 11.0% | 0.0393 | -0.0002 | 0.0846 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 9 | 0.1% | 0.0035 | +0.0011 | 0.0080 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 1119 | 10.3% | 0.0457 | -0.0014 | 0.1358 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 5802 | 53.2% | 0.0865 | +0.0002 | 0.1889 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 2784 | 25.5% | 0.0886 | +0.0088 | 0.1884 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1197 | 11.0% | 0.1083 | +0.0011 | 0.2341 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 412 | 3.8% | 0.1623 | -0.0009 | 0.3993 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 2224 | 20.4% | 0.0803 | +0.0039 | 0.1772 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 8275 | 75.8% | 0.0575 | -0.0040 | 0.1180 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 412 | 3.8% | 0.0120 | -0.0022 | 0.0274 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 2224 | 20.4% | 0.0190 | +0.0011 | 0.0467 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 8275 | 75.8% | 0.0263 | -0.0001 | 0.0644 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 412 | 3.8% | 0.0570 | +0.0149 | 0.1700 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 2224 | 20.4% | 0.0747 | +0.0006 | 0.1818 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 8275 | 75.8% | 0.0894 | +0.0022 | 0.1943 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1181 | 10.8% | 0.1972 | +0.0033 | 0.4229 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 2774 | 25.4% | 0.0574 | -0.0035 | 0.1214 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 6956 | 63.7% | 0.0473 | -0.0027 | 0.1022 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1181 | 10.8% | 0.0138 | -0.0020 | 0.0299 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 2774 | 25.4% | 0.0105 | +0.0004 | 0.0220 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 6956 | 63.7% | 0.0315 | +0.0003 | 0.0732 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 1181 | 10.8% | 0.0434 | +0.0004 | 0.1299 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 2774 | 25.4% | 0.0844 | +0.0021 | 0.1892 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 6956 | 63.7% | 0.0926 | +0.0028 | 0.1974 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 2980 | 27.3% | 0.1159 | -0.0005 | 0.2585 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4104 | 37.6% | 0.0483 | -0.0076 | 0.1060 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3827 | 35.1% | 0.0463 | +0.0020 | 0.1000 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 2980 | 27.3% | 0.0111 | -0.0011 | 0.0248 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4104 | 37.6% | 0.0227 | -0.0002 | 0.0580 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3827 | 35.1% | 0.0361 | +0.0013 | 0.0787 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 2980 | 27.3% | 0.0629 | +0.0055 | 0.1615 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4104 | 37.6% | 0.0950 | +0.0061 | 0.2024 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3827 | 35.1% | 0.0920 | -0.0041 | 0.1971 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| cairo | 0.97 | 0.0546 | 0.0222 | 0.0821 |
| darwin | 0.99 | 0.0497 | 0.0376 | 0.1019 |
| delhi | 0.93 | 0.0605 | 0.0283 | 0.0963 |
| dubai | 0.79 | 0.0607 | 0.0333 | 0.1180 |
| guangzhou | 0.96 | 0.0990 | 0.0221 | 0.0682 |
| houston | 1.00 | 0.0819 | 0.0234 | 0.0847 |
| lagos | 1.00 | 0.0468 | 0.0301 | 0.0940 |
| lhasa | 0.28 | 1.0454 | 0.0170 | 0.0620 |
| manaus | 1.00 | 0.0423 | 0.0327 | 0.0868 |
| mexico-city | 0.96 | 0.0539 | 0.0159 | 0.0949 |
| nairobi | 0.99 | 0.0639 | 0.0117 | 0.0677 |
| phoenix | 0.99 | 0.1131 | 0.0287 | 0.0963 |
| riyadh | 0.81 | 0.0795 | 0.0289 | 0.0999 |
| sao-paulo | 0.96 | 0.0645 | 0.0182 | 0.0772 |
| singapore | 0.99 | 0.0399 | 0.0322 | 0.0769 |
| sydney | 0.98 | 0.0865 | 0.0163 | 0.0749 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 12000 | 0.1083 | 0.2990 | 0.8952 | 0.910 | 0.6159 |
| mean_core_cooling_c | 12000 | 0.0252 | 0.0391 | 0.9872 | 0.907 | 0.2261 |
| skin_excess_degree_hours | 12000 | 0.0873 | 0.1242 | 0.9955 | 0.886 | 0.6872 |

In-domain rows (91.4% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 10973 | 0.0770 | 0.1560 | 0.9572 | 0.924 | 0.5332 |
| mean_core_cooling_c | 10973 | 0.0242 | 0.0368 | 0.9881 | 0.910 | 0.2238 |
| skin_excess_degree_hours | 10973 | 0.0863 | 0.1204 | 0.9952 | 0.887 | 0.6843 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 811 | 0.983 | 0.0067 | 0.0033 |
| mean_core_cooling_c | 811 | 0.983 | 0.0032 | 0.0135 |
| skin_excess_degree_hours | 784 | 0.979 | 0.0086 | 0.0000 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 55 | 0.0314 | +0.0012 | 0.1431 |
| mean_core_cooling_c | eligible | 55 | 0.0192 | -0.0021 | 0.1032 |
| skin_excess_degree_hours | all | 495 | 0.0538 | +0.0046 | 0.3500 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 163 | 1.5% | 0.5167 | +0.0923 | 1.0560 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 1150 | 10.5% | 0.2183 | -0.0159 | 0.5222 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 5779 | 52.7% | 0.0535 | -0.0018 | 0.1149 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 2732 | 24.9% | 0.0480 | -0.0081 | 0.1038 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 1149 | 10.5% | 0.0600 | -0.0009 | 0.1276 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 163 | 1.5% | 0.0131 | -0.0066 | 0.0308 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 1150 | 10.5% | 0.0144 | -0.0031 | 0.0323 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 5779 | 52.7% | 0.0188 | -0.0000 | 0.0470 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 2732 | 24.9% | 0.0335 | -0.0005 | 0.0740 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 1149 | 10.5% | 0.0411 | -0.0030 | 0.0874 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 163 | 1.5% | 0.0120 | +0.0040 | 0.0253 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 1150 | 10.5% | 0.0503 | +0.0045 | 0.1377 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 5779 | 52.7% | 0.0890 | -0.0043 | 0.1941 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 2732 | 24.9% | 0.0898 | +0.0135 | 0.1972 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 1149 | 10.5% | 0.1107 | -0.0016 | 0.2416 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 299 | 2.7% | 0.0758 | -0.0132 | 0.1548 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 2212 | 20.2% | 0.0826 | +0.0059 | 0.1870 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 8462 | 77.1% | 0.0756 | -0.0054 | 0.1397 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 299 | 2.7% | 0.0136 | -0.0034 | 0.0301 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 2212 | 20.2% | 0.0184 | +0.0001 | 0.0437 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 8462 | 77.1% | 0.0262 | -0.0010 | 0.0640 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 299 | 2.7% | 0.0787 | +0.0189 | 0.1996 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 2212 | 20.2% | 0.0758 | -0.0067 | 0.1839 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 8462 | 77.1% | 0.0893 | +0.0030 | 0.1997 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1338 | 12.2% | 0.2576 | -0.0052 | 0.6311 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 2789 | 25.4% | 0.0600 | +0.0003 | 0.1287 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 6846 | 62.4% | 0.0486 | -0.0045 | 0.1043 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1338 | 12.2% | 0.0147 | -0.0037 | 0.0325 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 2789 | 25.4% | 0.0107 | +0.0010 | 0.0232 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 6846 | 62.4% | 0.0316 | -0.0011 | 0.0725 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 1338 | 12.2% | 0.0424 | +0.0012 | 0.1206 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 2789 | 25.4% | 0.0875 | -0.0029 | 0.1960 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 6846 | 62.4% | 0.0944 | +0.0033 | 0.2042 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3152 | 28.7% | 0.1475 | -0.0013 | 0.3515 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4087 | 37.2% | 0.0493 | -0.0076 | 0.1082 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3734 | 34.0% | 0.0478 | -0.0004 | 0.1011 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 3152 | 28.7% | 0.0118 | -0.0015 | 0.0262 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4087 | 37.2% | 0.0227 | +0.0001 | 0.0595 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3734 | 34.0% | 0.0365 | -0.0014 | 0.0782 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 3152 | 28.7% | 0.0636 | +0.0027 | 0.1650 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 4087 | 37.2% | 0.0971 | +0.0054 | 0.2090 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 3734 | 34.0% | 0.0936 | -0.0039 | 0.2048 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| DJF | 0.86 | 0.2231 | 0.0186 | 0.0750 |
| JJA | 0.84 | 0.0583 | 0.0336 | 0.1022 |
| MAM | 0.96 | 0.0881 | 0.0241 | 0.0907 |
| SON | 0.99 | 0.0679 | 0.0244 | 0.0812 |

## Cost

- Surrogate: 25.3 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~2,913x
- Training time: 1016.6 s; scikit-learn 1.9.1
