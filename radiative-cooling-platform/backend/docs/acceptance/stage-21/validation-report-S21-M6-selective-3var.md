# Surrogate validation report – S21-M6-selective-3var

- Model: `3d5b2a88-4809-4f82-b4f3-dfae035020a8`  Dataset: `0e2dd735-23e8-4f90-82eb-b2aa778280c5`
- Rows: 6144; training cities: cairo, delhi, dubai, guangzhou, phoenix, riyadh, singapore, sydney
- Weather years: 2023; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.05–0.95 (nominal coverage 90%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 3.000 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.75 | 0.0596 | 0.05 | 0.916 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.75 | — | — | 0.916 | 0.999 | 0.0013 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.75 | 0.0165 | 0.05 | 0.916 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.75 | 0.0167 | 0.03 | 0.971 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.75 | — | — | 0.971 | 0.999 | 0.0028 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.75 | 0.0095 | 0.03 | 0.971 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.75 | 0.0805 | 0.1 | 0.966 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.75 | — | — | 0.966 | 0.999 | 0.0028 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.75 | 0.0284 | 0.1 | 0.966 | — | — | — | yes |
| prediction | leave_one_city | peak_core_temperature_c | in_domain | 0.75 | 0.0317 | 0.05 | 0.937 | — | — | — | yes |
| ranking | leave_one_city | peak_core_temperature_c | in_domain | 0.75 | — | — | 0.937 | 0.998 | 0.0033 | 0.05 | yes |
| aggregate | leave_one_city | peak_core_temperature_c | in_domain | 0.75 | 0.0339 | 0.05 | 0.937 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.58 | 0.0594 | 0.05 | 0.845 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.58 | — | — | 0.845 | 0.999 | 0.0009 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.58 | 0.0221 | 0.05 | 0.845 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.58 | 0.0178 | 0.03 | 0.992 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.58 | — | — | 0.992 | 0.998 | 0.0019 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.58 | 0.0099 | 0.03 | 0.992 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.58 | 0.0892 | 0.1 | 0.943 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.58 | — | — | 0.943 | 0.999 | 0.0033 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.58 | 0.0382 | 0.1 | 0.943 | — | — | — | yes |
| prediction | leave_one_season | peak_core_temperature_c | in_domain | 0.58 | 0.0358 | 0.05 | 0.956 | — | — | — | yes |
| ranking | leave_one_season | peak_core_temperature_c | in_domain | 0.58 | — | — | 0.956 | 0.998 | 0.0038 | 0.05 | yes |
| aggregate | leave_one_season | peak_core_temperature_c | in_domain | 0.58 | 0.0425 | 0.05 | 0.956 | — | — | — | yes |

## leave_one_city (8 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 6144 | 0.0845 | 0.1790 | 0.9204 | 0.912 | 0.4293 |
| mean_core_cooling_c | 6144 | 0.0194 | 0.0319 | 0.9920 | 0.957 | 0.1675 |
| skin_excess_degree_hours | 6144 | 0.0834 | 0.1584 | 0.9925 | 0.963 | 1.0834 |
| peak_core_temperature_c | 6144 | 0.0342 | 0.0612 | 0.9960 | 0.923 | 0.2932 |

In-domain rows (75.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 4608 | 0.0596 | 0.1002 | 0.9663 | 0.916 | 0.3829 |
| mean_core_cooling_c | 4608 | 0.0167 | 0.0252 | 0.9943 | 0.971 | 0.1595 |
| skin_excess_degree_hours | 4608 | 0.0805 | 0.1590 | 0.9898 | 0.966 | 1.1004 |
| peak_core_temperature_c | 4608 | 0.0317 | 0.0555 | 0.9951 | 0.937 | 0.2863 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 72 | 0.999 | 0.0013 | 0.0051 |
| mean_core_cooling_c | 72 | 0.999 | 0.0028 | 0.0093 |
| skin_excess_degree_hours | 64 | 0.999 | 0.0028 | 0.0103 |
| peak_core_temperature_c | 72 | 0.998 | 0.0033 | 0.0101 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 320 | 0.0165 | -0.0012 | 0.0614 |
| mean_core_cooling_c | eligible | 320 | 0.0095 | -0.0006 | 0.0404 |
| skin_excess_degree_hours | all | 512 | 0.0284 | -0.0018 | 0.1357 |
| peak_core_temperature_c | all | 512 | 0.0339 | +0.0026 | 0.2719 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.1154 | +0.0522 | 0.2743 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.0618 | -0.0071 | 0.1275 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0415 | -0.0106 | 0.0955 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0364 | +0.0003 | 0.0788 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.0105 | -0.0038 | 0.0321 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.0153 | -0.0005 | 0.0423 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0199 | -0.0024 | 0.0503 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0197 | -0.0036 | 0.0439 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.0146 | +0.0031 | 0.0222 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.1205 | -0.0109 | 0.3125 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0620 | +0.0012 | 0.1394 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0681 | +0.0030 | 0.1332 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 640 | 13.9% | 0.0113 | +0.0038 | 0.0343 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 1920 | 41.7% | 0.0231 | -0.0014 | 0.0607 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 1472 | 31.9% | 0.0454 | +0.0134 | 0.1225 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 576 | 12.5% | 0.0478 | +0.0039 | 0.1241 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0608 | -0.0541 | 0.1271 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0869 | -0.0341 | 0.1807 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0527 | +0.0116 | 0.1114 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0175 | +0.0045 | 0.0456 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0105 | +0.0048 | 0.0244 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0182 | -0.0039 | 0.0460 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0726 | -0.0668 | 0.2554 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0792 | -0.0507 | 0.2283 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0811 | +0.0107 | 0.1723 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 128 | 2.8% | 0.0392 | -0.0147 | 0.1103 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 896 | 19.4% | 0.0177 | -0.0043 | 0.0529 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 3584 | 77.8% | 0.0349 | +0.0077 | 0.0859 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.1187 | -0.0080 | 0.3020 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.0640 | +0.0367 | 0.1313 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0375 | -0.0019 | 0.0842 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.0153 | -0.0051 | 0.0472 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.0125 | +0.0035 | 0.0261 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0179 | -0.0018 | 0.0442 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.0762 | +0.0256 | 0.1940 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.1963 | -0.0456 | 0.5387 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0624 | -0.0067 | 0.1355 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 1088 | 23.6% | 0.0178 | +0.0021 | 0.0524 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 512 | 11.1% | 0.0188 | +0.0037 | 0.0482 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 3008 | 65.3% | 0.0389 | +0.0059 | 0.1051 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.1119 | +0.0007 | 0.2623 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0394 | +0.0061 | 0.0946 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0367 | -0.0043 | 0.0797 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.0146 | -0.0049 | 0.0409 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0118 | +0.0007 | 0.0264 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0236 | -0.0022 | 0.0547 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.0948 | +0.0425 | 0.2603 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0843 | -0.0275 | 0.1897 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0646 | -0.0169 | 0.1397 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 1344 | 29.2% | 0.0170 | +0.0033 | 0.0487 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 36.1% | 0.0198 | +0.0034 | 0.0437 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1600 | 34.7% | 0.0564 | +0.0073 | 0.1404 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| cairo | 1.00 | 0.0502 | 0.0151 | 0.0634 | 0.0294 |
| delhi | 0.83 | 0.1299 | 0.0138 | 0.0550 | 0.0282 |
| dubai | 0.67 | 0.0460 | 0.0155 | 0.0790 | 0.0314 |
| guangzhou | 0.83 | 0.1246 | 0.0137 | 0.0402 | 0.0221 |
| phoenix | 0.33 | 0.1093 | 0.0222 | 0.0708 | 0.0300 |
| riyadh | 0.58 | 0.0763 | 0.0226 | 0.0903 | 0.0401 |
| singapore | 0.92 | 0.0400 | 0.0247 | 0.0640 | 0.0553 |
| sydney | 0.83 | 0.0998 | 0.0276 | 0.2046 | 0.0370 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 6144 | 0.1060 | 0.2337 | 0.8644 | 0.822 | 0.3186 |
| mean_core_cooling_c | 6144 | 0.0239 | 0.0369 | 0.9893 | 0.937 | 0.1961 |
| skin_excess_degree_hours | 6144 | 0.0916 | 0.1442 | 0.9938 | 0.927 | 0.8733 |
| peak_core_temperature_c | 6144 | 0.0395 | 0.0683 | 0.9951 | 0.921 | 0.4827 |

In-domain rows (58.3% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 3584 | 0.0594 | 0.0925 | 0.9655 | 0.845 | 0.2455 |
| mean_core_cooling_c | 3584 | 0.0178 | 0.0254 | 0.9941 | 0.992 | 0.2011 |
| skin_excess_degree_hours | 3584 | 0.0892 | 0.1461 | 0.9892 | 0.943 | 0.9335 |
| peak_core_temperature_c | 3584 | 0.0358 | 0.0650 | 0.9916 | 0.956 | 0.5357 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 56 | 0.999 | 0.0009 | 0.0011 |
| mean_core_cooling_c | 56 | 0.998 | 0.0019 | 0.0043 |
| skin_excess_degree_hours | 50 | 0.999 | 0.0033 | 0.0124 |
| peak_core_temperature_c | 56 | 0.998 | 0.0038 | 0.0122 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 320 | 0.0221 | -0.0169 | 0.0852 |
| mean_core_cooling_c | eligible | 320 | 0.0099 | -0.0005 | 0.0407 |
| skin_excess_degree_hours | all | 512 | 0.0382 | -0.0124 | 0.2137 |
| peak_core_temperature_c | all | 512 | 0.0425 | -0.0051 | 0.2465 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.1628 | +0.0864 | 0.3572 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.0548 | +0.0123 | 0.1299 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0461 | -0.0131 | 0.1070 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0411 | -0.0225 | 0.0925 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.0126 | -0.0070 | 0.0331 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.0159 | +0.0008 | 0.0369 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0204 | +0.0023 | 0.0448 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0206 | -0.0027 | 0.0465 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.0221 | +0.0196 | 0.0597 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.1142 | -0.0593 | 0.3273 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0837 | +0.0004 | 0.1958 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0706 | +0.0390 | 0.1764 |
| peak_core_temperature_c | air_temperature_mean_c | [10, 20) | 320 | 8.9% | 0.0175 | +0.0119 | 0.0464 |
| peak_core_temperature_c | air_temperature_mean_c | [20, 30) | 1536 | 42.9% | 0.0303 | +0.0060 | 0.0575 |
| peak_core_temperature_c | air_temperature_mean_c | [30, 35) | 1152 | 32.1% | 0.0397 | -0.0062 | 0.1000 |
| peak_core_temperature_c | air_temperature_mean_c | >= 35 | 576 | 16.1% | 0.0527 | -0.0025 | 0.1242 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.0788 | -0.0710 | 0.1550 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0843 | +0.0174 | 0.1861 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0543 | +0.0063 | 0.1176 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.0250 | +0.0205 | 0.0864 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0188 | +0.0114 | 0.0483 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0173 | -0.0028 | 0.0384 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.0858 | -0.0820 | 0.3002 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0989 | -0.0486 | 0.3266 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0876 | -0.0090 | 0.2131 |
| peak_core_temperature_c | ghi_mean_w_m2 | [100, 300) | 128 | 3.6% | 0.1286 | +0.1205 | 0.4773 |
| peak_core_temperature_c | ghi_mean_w_m2 | [300, 600) | 512 | 14.3% | 0.0278 | +0.0041 | 0.0646 |
| peak_core_temperature_c | ghi_mean_w_m2 | >= 600 | 2944 | 82.1% | 0.0331 | -0.0044 | 0.0819 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.1520 | +0.0264 | 0.3263 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.0665 | +0.0484 | 0.1413 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0428 | -0.0056 | 0.0994 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.0168 | -0.0041 | 0.0438 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.0132 | +0.0021 | 0.0292 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0187 | +0.0004 | 0.0430 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.0296 | +0.0250 | 0.0662 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.2100 | -0.1168 | 0.5504 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0790 | -0.0077 | 0.1969 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | < 33.7 | 448 | 12.5% | 0.0220 | +0.0061 | 0.0579 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | [33.7, 35) | 448 | 12.5% | 0.0157 | -0.0009 | 0.0342 |
| peak_core_temperature_c | anchor_mean_skin_temperature_c | >= 35 | 2688 | 75.0% | 0.0414 | +0.0008 | 0.1038 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.1260 | +0.0277 | 0.2748 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.0521 | +0.0111 | 0.1243 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0358 | -0.0138 | 0.0838 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.0159 | -0.0047 | 0.0383 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.0132 | +0.0029 | 0.0309 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0247 | -0.0014 | 0.0576 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.0545 | +0.0411 | 0.1620 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.1180 | -0.0437 | 0.2979 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0690 | -0.0120 | 0.1571 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | < 0.2 | 640 | 17.9% | 0.0200 | +0.0065 | 0.0530 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 1664 | 46.4% | 0.0192 | -0.0057 | 0.0463 |
| peak_core_temperature_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 1280 | 35.7% | 0.0652 | +0.0077 | 0.1584 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| DJF | 0.38 | 0.2385 | 0.0204 | 0.0697 | 0.0262 |
| JJA | 0.33 | 0.0534 | 0.0391 | 0.0952 | 0.0683 |
| MAM | 0.67 | 0.0820 | 0.0190 | 0.1053 | 0.0342 |
| SON | 0.96 | 0.0499 | 0.0170 | 0.0964 | 0.0292 |

## Cost

- Surrogate: 27.9 µs per material (all targets)
- Physics: 0.1817 s per simulation
- Speed-up: ~6,516x
- Training time: 265.3 s; scikit-learn 1.9.1
