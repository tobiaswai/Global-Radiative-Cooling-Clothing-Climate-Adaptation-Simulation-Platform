# Surrogate validation report – S20-M6-D1-regime_informed

- Model: `2040712e-4ef4-4659-91e0-5d01d5c7f46e`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Rows: 200000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2023; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.279 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0517 | 0.05 | 0.885 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.885 | 0.995 | 0.0090 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.91 | 0.0270 | 0.05 | 0.885 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0185 | 0.03 | 0.855 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.855 | 0.995 | 0.0069 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.91 | 0.0140 | 0.03 | 0.855 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0716 | 0.1 | 0.891 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.891 | 0.994 | 0.0083 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.91 | 0.0317 | 0.1 | 0.891 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | 0.0395 | 0.05 | 0.842 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | — | — | 0.842 | 0.992 | 0.0142 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.91 | 0.0507 | 0.05 | 0.842 | — | — | — | NO |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0544 | 0.05 | 0.862 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | — | — | 0.862 | 0.995 | 0.0092 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.91 | 0.0252 | 0.05 | 0.862 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0183 | 0.03 | 0.859 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | — | — | 0.859 | 0.995 | 0.0069 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.91 | 0.0132 | 0.03 | 0.859 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0709 | 0.1 | 0.882 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | — | — | 0.882 | 0.995 | 0.0088 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.91 | 0.0284 | 0.1 | 0.882 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.91 | 0.0390 | 0.05 | 0.850 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.91 | — | — | 0.850 | 0.992 | 0.0136 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.91 | 0.0498 | 0.05 | 0.850 | — | — | — | yes |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 200000 | 0.0579 | 0.1006 | 0.9878 | 0.862 | 0.2589 |
| mean_core_cooling_c | 200000 | 0.0177 | 0.0249 | 0.9949 | 0.865 | 0.0773 |
| skin_excess_degree_hours | 200000 | 0.0657 | 0.0894 | 0.9977 | 0.902 | 1.0619 |
| peak_core_temperature_c | 200000 | 0.0381 | 0.0571 | 0.9971 | 0.851 | 0.1622 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 200000 | 0.0999 | 0.3580 | 0.8452 | 0.857 | 0.2709 |
| mean_core_cooling_c | 200000 | 0.0194 | 0.0275 | 0.9938 | 0.841 | 0.0793 |
| skin_excess_degree_hours | 200000 | 0.0742 | 0.1018 | 0.9970 | 0.889 | 1.0701 |
| peak_core_temperature_c | 200000 | 0.0406 | 0.0607 | 0.9967 | 0.833 | 0.1665 |

In-domain rows (91.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 182100 | 0.0517 | 0.0792 | 0.9866 | 0.885 | 0.2167 |
| mean_core_cooling_c | 182100 | 0.0185 | 0.0261 | 0.9943 | 0.855 | 0.0785 |
| skin_excess_degree_hours | 182100 | 0.0716 | 0.0957 | 0.9970 | 0.891 | 1.0908 |
| peak_core_temperature_c | 182100 | 0.0395 | 0.0586 | 0.9966 | 0.842 | 0.1671 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 874 | 0.995 | 0.0090 | 0.0332 |
| mean_core_cooling_c | 874 | 0.995 | 0.0069 | 0.0227 |
| skin_excess_degree_hours | 855 | 0.994 | 0.0083 | 0.0267 |
| peak_core_temperature_c | 874 | 0.992 | 0.0142 | 0.0446 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 10374 | 0.0270 | -0.0028 | 0.1706 |
| mean_core_cooling_c | eligible | 10374 | 0.0140 | +0.0007 | 0.1298 |
| skin_excess_degree_hours | all | 16061 | 0.0317 | +0.0004 | 0.2391 |
| peak_core_temperature_c | all | 16061 | 0.0507 | -0.0039 | 0.4637 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.3271 | +0.1439 | 0.7372 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.1186 | +0.0059 | 0.2608 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0445 | -0.0002 | 0.0933 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0410 | -0.0049 | 0.0864 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0482 | +0.0006 | 0.1005 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.0097 | +0.0017 | 0.0210 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.0121 | -0.0007 | 0.0250 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0157 | -0.0006 | 0.0367 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0237 | +0.0002 | 0.0514 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0260 | +0.0010 | 0.0541 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.0159 | -0.0088 | 0.0301 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.0455 | +0.0037 | 0.1134 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0738 | -0.0029 | 0.1582 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0715 | +0.0052 | 0.1542 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0856 | -0.0034 | 0.1794 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 191 | 0.1% | 0.0135 | -0.0098 | 0.0252 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 18262 | 10.0% | 0.0182 | -0.0009 | 0.0377 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 96985 | 53.3% | 0.0341 | +0.0016 | 0.0856 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 46675 | 25.6% | 0.0506 | +0.0001 | 0.1113 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 19987 | 11.0% | 0.0597 | -0.0062 | 0.1260 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0864 | +0.0024 | 0.2095 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0587 | +0.0039 | 0.1264 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0481 | -0.0019 | 0.0985 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0126 | -0.0020 | 0.0270 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0155 | +0.0003 | 0.0349 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0196 | -0.0003 | 0.0450 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0566 | +0.0091 | 0.1338 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0643 | -0.0014 | 0.1447 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0743 | -0.0003 | 0.1600 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 6758 | 3.7% | 0.0258 | +0.0021 | 0.0576 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 37396 | 20.5% | 0.0313 | +0.0011 | 0.0766 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 137946 | 75.8% | 0.0424 | -0.0003 | 0.1010 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.1191 | +0.0068 | 0.2588 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0457 | -0.0006 | 0.0956 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0426 | -0.0018 | 0.0898 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.0122 | -0.0006 | 0.0253 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0101 | +0.0001 | 0.0206 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0229 | -0.0003 | 0.0505 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.0438 | +0.0052 | 0.1102 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0759 | -0.0034 | 0.1626 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0747 | +0.0001 | 0.1593 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 19890 | 10.9% | 0.0180 | +0.0004 | 0.0375 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45151 | 24.8% | 0.0193 | -0.0006 | 0.0390 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 117059 | 64.3% | 0.0509 | +0.0003 | 0.1148 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0763 | +0.0020 | 0.1689 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0442 | -0.0034 | 0.0938 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0409 | +0.0004 | 0.0858 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0103 | -0.0004 | 0.0215 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0180 | -0.0002 | 0.0419 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0253 | -0.0001 | 0.0530 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0597 | +0.0055 | 0.1392 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0792 | -0.0009 | 0.1689 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0728 | -0.0038 | 0.1545 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 49284 | 27.1% | 0.0169 | -0.0001 | 0.0347 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 67320 | 37.0% | 0.0403 | +0.0002 | 0.0998 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 65496 | 36.0% | 0.0557 | +0.0001 | 0.1187 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| cairo | 0.97 | 0.0480 | 0.0180 | 0.0679 | 0.0400 |
| darwin | 0.98 | 0.0463 | 0.0261 | 0.0818 | 0.0556 |
| delhi | 0.92 | 0.0495 | 0.0214 | 0.0765 | 0.0448 |
| dubai | 0.80 | 0.0526 | 0.0271 | 0.0990 | 0.0574 |
| guangzhou | 0.95 | 0.0731 | 0.0169 | 0.0634 | 0.0344 |
| houston | 1.00 | 0.0600 | 0.0186 | 0.0662 | 0.0366 |
| lagos | 1.00 | 0.0418 | 0.0222 | 0.0746 | 0.0525 |
| lhasa | 0.28 | 0.8109 | 0.0179 | 0.0798 | 0.0262 |
| manaus | 1.00 | 0.0403 | 0.0246 | 0.0685 | 0.0552 |
| mexico-city | 0.96 | 0.0495 | 0.0129 | 0.0826 | 0.0268 |
| nairobi | 0.98 | 0.0456 | 0.0105 | 0.0617 | 0.0178 |
| phoenix | 0.98 | 0.0737 | 0.0202 | 0.0781 | 0.0429 |
| riyadh | 0.80 | 0.0687 | 0.0208 | 0.0839 | 0.0484 |
| sao-paulo | 0.97 | 0.0503 | 0.0176 | 0.0773 | 0.0351 |
| singapore | 0.98 | 0.0348 | 0.0212 | 0.0611 | 0.0492 |
| sydney | 0.98 | 0.0581 | 0.0139 | 0.0646 | 0.0266 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 200000 | 0.0730 | 0.1732 | 0.9638 | 0.846 | 0.2756 |
| mean_core_cooling_c | 200000 | 0.0191 | 0.0272 | 0.9939 | 0.847 | 0.0800 |
| skin_excess_degree_hours | 200000 | 0.0721 | 0.0985 | 0.9972 | 0.883 | 0.9400 |
| peak_core_temperature_c | 200000 | 0.0403 | 0.0605 | 0.9967 | 0.843 | 0.1700 |

In-domain rows (91.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 181984 | 0.0544 | 0.0898 | 0.9852 | 0.862 | 0.2249 |
| mean_core_cooling_c | 181984 | 0.0183 | 0.0258 | 0.9943 | 0.859 | 0.0786 |
| skin_excess_degree_hours | 181984 | 0.0709 | 0.0959 | 0.9970 | 0.882 | 0.9484 |
| peak_core_temperature_c | 181984 | 0.0390 | 0.0581 | 0.9965 | 0.850 | 0.1683 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 874 | 0.995 | 0.0092 | 0.0331 |
| mean_core_cooling_c | 874 | 0.995 | 0.0069 | 0.0226 |
| skin_excess_degree_hours | 863 | 0.995 | 0.0088 | 0.0276 |
| peak_core_temperature_c | 874 | 0.992 | 0.0136 | 0.0399 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 10263 | 0.0252 | -0.0030 | 0.1486 |
| mean_core_cooling_c | eligible | 10263 | 0.0132 | +0.0001 | 0.1036 |
| skin_excess_degree_hours | all | 16373 | 0.0284 | +0.0020 | 0.2004 |
| peak_core_temperature_c | all | 16373 | 0.0498 | -0.0026 | 0.5047 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.2758 | -0.0068 | 0.5838 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.1242 | +0.0287 | 0.2981 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0431 | +0.0017 | 0.0901 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0412 | -0.0052 | 0.0870 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0478 | +0.0024 | 0.0994 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.0119 | -0.0013 | 0.0257 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.0128 | -0.0018 | 0.0267 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0155 | -0.0002 | 0.0359 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0234 | -0.0009 | 0.0507 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0264 | +0.0021 | 0.0553 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.0262 | +0.0012 | 0.0522 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.0530 | +0.0110 | 0.1290 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0737 | -0.0031 | 0.1581 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0705 | +0.0083 | 0.1511 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0812 | +0.0003 | 0.1712 |
| peak_core_temperature_c | air_temperature_mean_c | < 10 | 2499 | 1.4% | 0.0194 | +0.0034 | 0.0438 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 18151 | 10.0% | 0.0201 | +0.0004 | 0.0418 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 96551 | 53.0% | 0.0332 | +0.0012 | 0.0829 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 45836 | 25.2% | 0.0517 | +0.0027 | 0.1150 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 18947 | 10.4% | 0.0590 | -0.0103 | 0.1246 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0538 | -0.0082 | 0.1113 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0585 | +0.0090 | 0.1241 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0534 | +0.0013 | 0.1029 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0147 | -0.0046 | 0.0326 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0150 | +0.0009 | 0.0334 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0193 | -0.0004 | 0.0440 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0778 | +0.0258 | 0.1638 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0638 | -0.0005 | 0.1440 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0726 | +0.0013 | 0.1577 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 5066 | 2.8% | 0.0286 | +0.0073 | 0.0662 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 36949 | 20.3% | 0.0307 | +0.0003 | 0.0731 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 139969 | 76.9% | 0.0416 | +0.0001 | 0.1003 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.1415 | +0.0240 | 0.3453 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0442 | +0.0023 | 0.0924 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0421 | -0.0013 | 0.0885 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.0129 | -0.0019 | 0.0269 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0103 | +0.0005 | 0.0211 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0225 | -0.0003 | 0.0498 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.0486 | +0.0111 | 0.1213 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0774 | -0.0033 | 0.1679 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0726 | +0.0018 | 0.1549 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 21650 | 11.9% | 0.0200 | +0.0021 | 0.0417 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 45369 | 24.9% | 0.0186 | -0.0015 | 0.0361 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 114965 | 63.2% | 0.0507 | +0.0007 | 0.1159 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0861 | +0.0122 | 0.1955 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0433 | -0.0024 | 0.0915 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0407 | +0.0002 | 0.0854 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0108 | -0.0009 | 0.0231 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0178 | +0.0001 | 0.0417 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0249 | -0.0002 | 0.0527 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0635 | +0.0053 | 0.1506 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0763 | -0.0003 | 0.1614 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0713 | +0.0007 | 0.1514 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 51262 | 28.2% | 0.0175 | +0.0005 | 0.0363 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 66869 | 36.7% | 0.0395 | -0.0007 | 0.0987 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 63853 | 35.1% | 0.0559 | +0.0014 | 0.1206 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| DJF | 0.85 | 0.1379 | 0.0149 | 0.0674 | 0.0282 |
| JJA | 0.84 | 0.0458 | 0.0234 | 0.0804 | 0.0532 |
| MAM | 0.96 | 0.0548 | 0.0193 | 0.0758 | 0.0408 |
| SON | 0.99 | 0.0535 | 0.0186 | 0.0648 | 0.0391 |

## Cost

- Surrogate: 92.1 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~800x
- Training time: 5402.4 s; scikit-learn 1.9.1
