# Surrogate validation report – S20-M6-D4-regime_informed

- Model: `7201fb88-0d14-4e85-9e03-b0b3792ac0e4`  Dataset: `11ded729-9c53-43b5-8297-f40c4f1e35ef`
- Rows: 250000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.084 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0507 | 0.05 | 0.881 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.881 | 0.996 | 0.0077 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0268 | 0.05 | 0.881 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0179 | 0.03 | 0.854 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.854 | 0.995 | 0.0075 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0140 | 0.03 | 0.854 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0679 | 0.1 | 0.868 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.868 | 0.995 | 0.0086 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0309 | 0.1 | 0.868 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | 0.0389 | 0.05 | 0.848 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | — | — | 0.848 | 0.993 | 0.0127 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | 0.0501 | 0.05 | 0.848 | — | — | — | NO |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | 0.0535 | 0.05 | 0.853 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | — | — | 0.853 | 0.995 | 0.0087 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | 0.0250 | 0.05 | 0.853 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | 0.0174 | 0.03 | 0.864 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | — | — | 0.864 | 0.995 | 0.0073 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | 0.0129 | 0.03 | 0.864 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | 0.0674 | 0.1 | 0.880 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | — | — | 0.880 | 0.995 | 0.0090 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | 0.0285 | 0.1 | 0.880 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.92 | 0.0382 | 0.05 | 0.866 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.92 | — | — | 0.866 | 0.993 | 0.0129 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.92 | 0.0490 | 0.05 | 0.866 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0553 | 0.05 | 0.863 | — | — | — | NO |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | — | — | 0.863 | 0.996 | 0.0085 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0252 | 0.05 | 0.863 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0173 | 0.03 | 0.875 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | — | — | 0.875 | 0.995 | 0.0071 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0132 | 0.03 | 0.875 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0642 | 0.1 | 0.888 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | — | — | 0.888 | 0.995 | 0.0074 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0280 | 0.1 | 0.888 | — | — | — | yes |
| prediction | leave_one_year | peak_core_temperature_c | in_domain | 0.96 | 0.0370 | 0.05 | 0.873 | — | — | — | yes |
| ranking | leave_one_year | peak_core_temperature_c | in_domain | 0.96 | — | — | 0.873 | 0.993 | 0.0124 | 0.05 | yes |
| aggregate | leave_one_year | peak_core_temperature_c | in_domain | 0.96 | 0.0479 | 0.05 | 0.873 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 250000 | 0.0568 | 0.1035 | 0.9878 | 0.858 | 0.2522 |
| mean_core_cooling_c | 250000 | 0.0168 | 0.0239 | 0.9953 | 0.869 | 0.0739 |
| skin_excess_degree_hours | 250000 | 0.0637 | 0.0872 | 0.9978 | 0.892 | 1.0308 |
| peak_core_temperature_c | 250000 | 0.0370 | 0.0559 | 0.9972 | 0.870 | 0.1593 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 250000 | 0.0933 | 0.3432 | 0.8660 | 0.857 | 0.2761 |
| mean_core_cooling_c | 250000 | 0.0186 | 0.0265 | 0.9943 | 0.840 | 0.0752 |
| skin_excess_degree_hours | 250000 | 0.0700 | 0.0965 | 0.9973 | 0.872 | 1.0272 |
| peak_core_temperature_c | 250000 | 0.0395 | 0.0596 | 0.9968 | 0.839 | 0.1597 |

In-domain rows (91.4% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 228379 | 0.0507 | 0.0772 | 0.9874 | 0.881 | 0.2094 |
| mean_core_cooling_c | 228379 | 0.0179 | 0.0253 | 0.9947 | 0.854 | 0.0747 |
| skin_excess_degree_hours | 228379 | 0.0679 | 0.0914 | 0.9973 | 0.868 | 1.0532 |
| peak_core_temperature_c | 228379 | 0.0389 | 0.0585 | 0.9965 | 0.848 | 0.1612 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1053 | 0.996 | 0.0077 | 0.0292 |
| mean_core_cooling_c | 1053 | 0.995 | 0.0075 | 0.0239 |
| skin_excess_degree_hours | 1023 | 0.995 | 0.0086 | 0.0250 |
| peak_core_temperature_c | 1053 | 0.993 | 0.0127 | 0.0369 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 14401 | 0.0268 | -0.0011 | 0.1653 |
| mean_core_cooling_c | eligible | 14401 | 0.0140 | +0.0013 | 0.1029 |
| skin_excess_degree_hours | all | 23993 | 0.0309 | +0.0007 | 0.2483 |
| peak_core_temperature_c | all | 23993 | 0.0501 | -0.0029 | 0.3845 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 455 | 0.2% | 0.2628 | -0.1096 | 0.5597 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 25132 | 11.0% | 0.1046 | +0.0069 | 0.2231 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 119194 | 52.2% | 0.0444 | +0.0007 | 0.0927 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 60538 | 26.5% | 0.0405 | -0.0024 | 0.0859 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 23060 | 10.1% | 0.0470 | +0.0014 | 0.0990 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 455 | 0.2% | 0.0125 | +0.0019 | 0.0248 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 25132 | 11.0% | 0.0114 | -0.0004 | 0.0233 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 119194 | 52.2% | 0.0150 | -0.0003 | 0.0346 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 60538 | 26.5% | 0.0229 | +0.0002 | 0.0491 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 23060 | 10.1% | 0.0268 | +0.0031 | 0.0576 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 455 | 0.2% | 0.0147 | -0.0057 | 0.0313 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 25132 | 11.0% | 0.0401 | +0.0005 | 0.1042 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 119194 | 52.2% | 0.0705 | -0.0006 | 0.1525 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 60538 | 26.5% | 0.0690 | +0.0034 | 0.1481 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 23060 | 10.1% | 0.0828 | -0.0024 | 0.1773 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 455 | 0.2% | 0.0110 | -0.0051 | 0.0223 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 25132 | 11.0% | 0.0177 | -0.0012 | 0.0373 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 119194 | 52.2% | 0.0330 | +0.0026 | 0.0824 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 60538 | 26.5% | 0.0518 | -0.0011 | 0.1141 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 23060 | 10.1% | 0.0591 | -0.0059 | 0.1259 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 9942 | 4.3% | 0.0848 | -0.0046 | 0.1835 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 48138 | 21.1% | 0.0569 | +0.0087 | 0.1181 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 170299 | 74.6% | 0.0470 | -0.0016 | 0.0967 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 9942 | 4.3% | 0.0135 | -0.0009 | 0.0289 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 48138 | 21.1% | 0.0152 | +0.0008 | 0.0338 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 170299 | 74.6% | 0.0189 | +0.0001 | 0.0433 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 9942 | 4.3% | 0.0448 | +0.0049 | 0.1205 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 48138 | 21.1% | 0.0611 | -0.0040 | 0.1432 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 170299 | 74.6% | 0.0712 | +0.0014 | 0.1536 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 9942 | 4.3% | 0.0244 | +0.0069 | 0.0521 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 48138 | 21.1% | 0.0329 | +0.0009 | 0.0818 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 170299 | 74.6% | 0.0415 | -0.0002 | 0.0999 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 30451 | 13.3% | 0.1039 | +0.0013 | 0.2196 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 55760 | 24.4% | 0.0441 | +0.0020 | 0.0916 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 142168 | 62.3% | 0.0419 | -0.0004 | 0.0882 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 30451 | 13.3% | 0.0113 | -0.0002 | 0.0234 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 55760 | 24.4% | 0.0099 | +0.0004 | 0.0200 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 142168 | 62.3% | 0.0224 | +0.0002 | 0.0494 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 30451 | 13.3% | 0.0383 | +0.0032 | 0.0979 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 55760 | 24.4% | 0.0718 | +0.0008 | 0.1551 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 142168 | 62.3% | 0.0727 | -0.0004 | 0.1557 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 30451 | 13.3% | 0.0169 | +0.0001 | 0.0355 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 55760 | 24.4% | 0.0192 | -0.0005 | 0.0386 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 142168 | 62.3% | 0.0513 | +0.0007 | 0.1169 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 66269 | 29.0% | 0.0719 | +0.0017 | 0.1507 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80328 | 35.2% | 0.0453 | -0.0027 | 0.0960 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 81782 | 35.8% | 0.0388 | +0.0024 | 0.0812 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 66269 | 29.0% | 0.0099 | -0.0001 | 0.0208 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80328 | 35.2% | 0.0182 | +0.0003 | 0.0426 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 81782 | 35.8% | 0.0240 | +0.0003 | 0.0508 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 66269 | 29.0% | 0.0540 | +0.0042 | 0.1302 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80328 | 35.2% | 0.0784 | +0.0005 | 0.1680 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 81782 | 35.8% | 0.0689 | -0.0029 | 0.1459 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 66269 | 29.0% | 0.0166 | +0.0004 | 0.0346 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80328 | 35.2% | 0.0406 | +0.0001 | 0.1031 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 81782 | 35.8% | 0.0553 | +0.0006 | 0.1188 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| cairo | 0.96 | 0.0510 | 0.0175 | 0.0714 | 0.0364 |
| darwin | 1.00 | 0.0436 | 0.0256 | 0.0741 | 0.0532 |
| delhi | 0.94 | 0.0477 | 0.0197 | 0.0695 | 0.0407 |
| dubai | 0.78 | 0.0496 | 0.0244 | 0.0898 | 0.0537 |
| guangzhou | 0.95 | 0.0612 | 0.0157 | 0.0577 | 0.0325 |
| houston | 0.96 | 0.0654 | 0.0167 | 0.0628 | 0.0342 |
| lagos | 0.99 | 0.0402 | 0.0213 | 0.0763 | 0.0456 |
| lhasa | 0.29 | 0.7126 | 0.0172 | 0.0733 | 0.0273 |
| manaus | 1.00 | 0.0368 | 0.0210 | 0.0652 | 0.0575 |
| mexico-city | 0.96 | 0.0499 | 0.0127 | 0.0770 | 0.0266 |
| nairobi | 1.00 | 0.0421 | 0.0104 | 0.0638 | 0.0196 |
| phoenix | 0.93 | 0.0742 | 0.0204 | 0.0776 | 0.0443 |
| riyadh | 0.90 | 0.0619 | 0.0225 | 0.0814 | 0.0467 |
| sao-paulo | 1.00 | 0.0511 | 0.0165 | 0.0650 | 0.0342 |
| singapore | 1.00 | 0.0325 | 0.0214 | 0.0575 | 0.0529 |
| sydney | 0.97 | 0.0710 | 0.0141 | 0.0576 | 0.0273 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 250000 | 0.0685 | 0.1538 | 0.9731 | 0.839 | 0.2673 |
| mean_core_cooling_c | 250000 | 0.0181 | 0.0259 | 0.9945 | 0.852 | 0.0755 |
| skin_excess_degree_hours | 250000 | 0.0688 | 0.0941 | 0.9975 | 0.880 | 0.9150 |
| peak_core_temperature_c | 250000 | 0.0391 | 0.0590 | 0.9968 | 0.860 | 0.1647 |

In-domain rows (92.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 229875 | 0.0535 | 0.0872 | 0.9868 | 0.853 | 0.2178 |
| mean_core_cooling_c | 229875 | 0.0174 | 0.0246 | 0.9949 | 0.864 | 0.0750 |
| skin_excess_degree_hours | 229875 | 0.0674 | 0.0909 | 0.9974 | 0.880 | 0.9223 |
| peak_core_temperature_c | 229875 | 0.0382 | 0.0572 | 0.9967 | 0.866 | 0.1640 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1060 | 0.995 | 0.0087 | 0.0310 |
| mean_core_cooling_c | 1060 | 0.995 | 0.0073 | 0.0236 |
| skin_excess_degree_hours | 1029 | 0.995 | 0.0090 | 0.0294 |
| peak_core_temperature_c | 1060 | 0.993 | 0.0129 | 0.0354 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 14132 | 0.0250 | -0.0015 | 0.1504 |
| mean_core_cooling_c | eligible | 14132 | 0.0129 | +0.0006 | 0.0888 |
| skin_excess_degree_hours | all | 24542 | 0.0285 | -0.0008 | 0.1744 |
| peak_core_temperature_c | all | 24542 | 0.0490 | -0.0010 | 0.5043 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 3458 | 1.5% | 0.2856 | +0.0245 | 0.5950 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 26471 | 11.5% | 0.1089 | +0.0204 | 0.2379 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 117917 | 51.3% | 0.0426 | +0.0000 | 0.0893 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 59211 | 25.8% | 0.0402 | -0.0029 | 0.0853 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 22818 | 9.9% | 0.0453 | +0.0011 | 0.0938 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 3458 | 1.5% | 0.0119 | -0.0001 | 0.0244 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 26471 | 11.5% | 0.0117 | -0.0008 | 0.0244 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 117917 | 51.3% | 0.0147 | -0.0001 | 0.0334 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 59211 | 25.8% | 0.0223 | +0.0001 | 0.0475 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 22818 | 9.9% | 0.0255 | +0.0011 | 0.0545 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 3458 | 1.5% | 0.0299 | -0.0100 | 0.0551 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 26471 | 11.5% | 0.0469 | +0.0012 | 0.1184 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 117917 | 51.3% | 0.0708 | -0.0031 | 0.1531 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 59211 | 25.8% | 0.0675 | +0.0044 | 0.1430 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 22818 | 9.9% | 0.0792 | -0.0032 | 0.1681 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 3458 | 1.5% | 0.0210 | -0.0011 | 0.0492 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 26471 | 11.5% | 0.0190 | -0.0007 | 0.0396 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 117917 | 51.3% | 0.0326 | +0.0018 | 0.0808 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 59211 | 25.8% | 0.0516 | -0.0007 | 0.1135 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 22818 | 9.9% | 0.0570 | -0.0028 | 0.1224 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 8665 | 3.8% | 0.0942 | +0.0088 | 0.2021 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 47068 | 20.5% | 0.0600 | +0.0097 | 0.1231 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 174142 | 75.8% | 0.0498 | -0.0003 | 0.0998 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 8665 | 3.8% | 0.0140 | -0.0021 | 0.0286 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 47068 | 20.5% | 0.0149 | +0.0009 | 0.0331 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 174142 | 75.8% | 0.0182 | -0.0002 | 0.0416 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 8665 | 3.8% | 0.0487 | +0.0062 | 0.1281 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 47068 | 20.5% | 0.0622 | -0.0046 | 0.1429 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 174142 | 75.8% | 0.0698 | -0.0001 | 0.1509 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 8665 | 3.8% | 0.0282 | +0.0100 | 0.0639 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 47068 | 20.5% | 0.0319 | +0.0000 | 0.0795 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 174142 | 75.8% | 0.0404 | -0.0000 | 0.0965 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 32595 | 14.2% | 0.1265 | +0.0150 | 0.2865 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57117 | 24.9% | 0.0425 | +0.0013 | 0.0888 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 140163 | 61.0% | 0.0411 | -0.0006 | 0.0865 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 32595 | 14.2% | 0.0119 | -0.0007 | 0.0250 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57117 | 24.9% | 0.0098 | +0.0006 | 0.0202 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 140163 | 61.0% | 0.0217 | -0.0001 | 0.0477 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 32595 | 14.2% | 0.0418 | +0.0025 | 0.1050 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 57117 | 24.9% | 0.0732 | -0.0032 | 0.1592 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 140163 | 61.0% | 0.0710 | -0.0005 | 0.1512 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 32595 | 14.2% | 0.0188 | -0.0003 | 0.0399 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57117 | 24.9% | 0.0188 | -0.0016 | 0.0374 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 140163 | 61.0% | 0.0505 | +0.0013 | 0.1144 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 69981 | 30.4% | 0.0825 | +0.0080 | 0.1847 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 79014 | 34.4% | 0.0426 | -0.0027 | 0.0900 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 80880 | 35.2% | 0.0392 | +0.0017 | 0.0821 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 69981 | 30.4% | 0.0103 | -0.0002 | 0.0220 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 79014 | 34.4% | 0.0175 | +0.0003 | 0.0408 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 80880 | 35.2% | 0.0233 | -0.0001 | 0.0493 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 69981 | 30.4% | 0.0574 | -0.0004 | 0.1381 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 79014 | 34.4% | 0.0759 | -0.0002 | 0.1608 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 80880 | 35.2% | 0.0679 | -0.0017 | 0.1440 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 69981 | 30.4% | 0.0174 | -0.0002 | 0.0366 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 79014 | 34.4% | 0.0401 | +0.0001 | 0.1009 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 80880 | 35.2% | 0.0541 | +0.0011 | 0.1162 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| DJF | 0.88 | 0.1117 | 0.0150 | 0.0620 | 0.0283 |
| JJA | 0.87 | 0.0472 | 0.0224 | 0.0775 | 0.0499 |
| MAM | 0.94 | 0.0617 | 0.0173 | 0.0680 | 0.0399 |
| SON | 0.98 | 0.0534 | 0.0175 | 0.0675 | 0.0385 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 250000 | 0.0594 | 0.1049 | 0.9875 | 0.857 | 0.2552 |
| mean_core_cooling_c | 250000 | 0.0174 | 0.0248 | 0.9950 | 0.872 | 0.0764 |
| skin_excess_degree_hours | 250000 | 0.0644 | 0.0878 | 0.9978 | 0.889 | 1.0257 |
| peak_core_temperature_c | 250000 | 0.0370 | 0.0557 | 0.9972 | 0.872 | 0.1627 |

In-domain rows (95.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 239683 | 0.0553 | 0.0918 | 0.9881 | 0.863 | 0.2307 |
| mean_core_cooling_c | 239683 | 0.0173 | 0.0245 | 0.9950 | 0.875 | 0.0765 |
| skin_excess_degree_hours | 239683 | 0.0642 | 0.0867 | 0.9977 | 0.888 | 1.0376 |
| peak_core_temperature_c | 239683 | 0.0370 | 0.0554 | 0.9971 | 0.873 | 0.1635 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1105 | 0.996 | 0.0085 | 0.0301 |
| mean_core_cooling_c | 1105 | 0.995 | 0.0071 | 0.0231 |
| skin_excess_degree_hours | 1065 | 0.995 | 0.0074 | 0.0206 |
| peak_core_temperature_c | 1105 | 0.993 | 0.0124 | 0.0334 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 14634 | 0.0252 | -0.0017 | 0.1814 |
| mean_core_cooling_c | eligible | 14634 | 0.0132 | +0.0006 | 0.0907 |
| skin_excess_degree_hours | all | 24557 | 0.0280 | -0.0001 | 0.1647 |
| peak_core_temperature_c | all | 24557 | 0.0479 | -0.0033 | 0.4344 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 5433 | 2.3% | 0.2829 | +0.0510 | 0.6006 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 27536 | 11.5% | 0.1071 | +0.0131 | 0.2449 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 119396 | 49.8% | 0.0428 | +0.0015 | 0.0899 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 60335 | 25.2% | 0.0402 | -0.0042 | 0.0848 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 26983 | 11.3% | 0.0458 | +0.0020 | 0.0940 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 5433 | 2.3% | 0.0126 | -0.0020 | 0.0263 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 27536 | 11.5% | 0.0111 | -0.0012 | 0.0230 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 119396 | 49.8% | 0.0146 | -0.0003 | 0.0337 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 60335 | 25.2% | 0.0223 | -0.0002 | 0.0475 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 26983 | 11.3% | 0.0254 | +0.0019 | 0.0536 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 5433 | 2.3% | 0.0264 | -0.0073 | 0.0479 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 27536 | 11.5% | 0.0418 | +0.0013 | 0.1090 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 119396 | 49.8% | 0.0675 | -0.0014 | 0.1455 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 60335 | 25.2% | 0.0666 | +0.0046 | 0.1426 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 26983 | 11.3% | 0.0747 | -0.0048 | 0.1588 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 5433 | 2.3% | 0.0183 | -0.0007 | 0.0407 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 27536 | 11.5% | 0.0169 | -0.0007 | 0.0359 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 119396 | 49.8% | 0.0318 | +0.0017 | 0.0785 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 60335 | 25.2% | 0.0501 | -0.0002 | 0.1107 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 26983 | 11.3% | 0.0547 | -0.0074 | 0.1171 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 9502 | 4.0% | 0.0771 | -0.0096 | 0.1698 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 48150 | 20.1% | 0.0562 | +0.0083 | 0.1179 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 182031 | 75.9% | 0.0540 | +0.0017 | 0.1040 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 9502 | 4.0% | 0.0129 | -0.0016 | 0.0270 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 48150 | 20.1% | 0.0153 | +0.0007 | 0.0343 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 182031 | 75.9% | 0.0181 | -0.0003 | 0.0414 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 9502 | 4.0% | 0.0434 | +0.0025 | 0.1234 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 48150 | 20.1% | 0.0583 | -0.0040 | 0.1362 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 182031 | 75.9% | 0.0668 | +0.0008 | 0.1449 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 9502 | 4.0% | 0.0264 | +0.0039 | 0.0570 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 48150 | 20.1% | 0.0307 | -0.0006 | 0.0758 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 182031 | 75.9% | 0.0392 | -0.0003 | 0.0944 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 36252 | 15.1% | 0.1314 | +0.0139 | 0.3171 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57543 | 24.0% | 0.0436 | +0.0037 | 0.0916 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 145888 | 60.9% | 0.0410 | -0.0007 | 0.0861 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 36252 | 15.1% | 0.0114 | -0.0014 | 0.0236 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57543 | 24.0% | 0.0095 | +0.0001 | 0.0196 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 145888 | 60.9% | 0.0219 | +0.0000 | 0.0480 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 36252 | 15.1% | 0.0370 | +0.0020 | 0.0936 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 57543 | 24.0% | 0.0684 | +0.0004 | 0.1480 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 145888 | 60.9% | 0.0693 | -0.0008 | 0.1472 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 36252 | 15.1% | 0.0167 | +0.0002 | 0.0354 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 57543 | 24.0% | 0.0189 | -0.0008 | 0.0384 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 145888 | 60.9% | 0.0491 | -0.0000 | 0.1110 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 73853 | 30.8% | 0.0876 | +0.0094 | 0.1988 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80788 | 33.7% | 0.0431 | -0.0021 | 0.0911 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 85042 | 35.5% | 0.0389 | +0.0010 | 0.0809 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 73853 | 30.8% | 0.0100 | -0.0008 | 0.0210 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80788 | 33.7% | 0.0175 | +0.0003 | 0.0411 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 85042 | 35.5% | 0.0235 | -0.0001 | 0.0494 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 73853 | 30.8% | 0.0513 | +0.0034 | 0.1256 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80788 | 33.7% | 0.0737 | +0.0001 | 0.1572 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 85042 | 35.5% | 0.0663 | -0.0033 | 0.1400 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 73853 | 30.8% | 0.0164 | +0.0003 | 0.0345 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 80788 | 33.7% | 0.0390 | +0.0008 | 0.0974 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 85042 | 35.5% | 0.0530 | -0.0014 | 0.1135 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| 2019 | 0.96 | 0.0592 | 0.0173 | 0.0656 | 0.0371 |
| 2021 | 0.96 | 0.0603 | 0.0170 | 0.0630 | 0.0357 |
| 2023 | 0.96 | 0.0588 | 0.0181 | 0.0645 | 0.0381 |

## Cost

- Surrogate: 52.3 µs per material (all targets)
- Physics: 0.0794 s per simulation
- Speed-up: ~1,519x
- Training time: 5947.0 s; scikit-learn 1.9.1
