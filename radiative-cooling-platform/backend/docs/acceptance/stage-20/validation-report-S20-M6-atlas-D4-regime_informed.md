# Surrogate validation report – S20-M6-atlas-D4-regime_informed

- Model: `b44592c4-d879-45e9-9ed6-d5d585e95b8f`  Dataset: `11ded729-9c53-43b5-8297-f40c4f1e35ef`
- Rows: 80000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: 2019, 2021, 2023; temporal validation: leave-one-year evaluated (part of acceptance)
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Acceptance basis: `in_domain`; minimum in-domain share 0.5; context radius 2.084 (q = 0.95, 29 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `regime_informed`; target mode: `anchored_residual`
- Accepted for: **ranking, aggregate** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | in_domain | 0.92 | 0.0573 | 0.05 | 0.883 | — | — | — | NO |
| ranking | leave_one_city | mean_skin_cooling_c | in_domain | 0.92 | — | — | 0.883 | 0.993 | 0.0091 | 0.05 | yes |
| aggregate | leave_one_city | mean_skin_cooling_c | in_domain | 0.92 | 0.0341 | 0.05 | 0.883 | — | — | — | yes |
| prediction | leave_one_city | mean_core_cooling_c | in_domain | 0.92 | 0.0201 | 0.03 | 0.855 | — | — | — | yes |
| ranking | leave_one_city | mean_core_cooling_c | in_domain | 0.92 | — | — | 0.855 | 0.992 | 0.0063 | 0.03 | yes |
| aggregate | leave_one_city | mean_core_cooling_c | in_domain | 0.92 | 0.0179 | 0.03 | 0.855 | — | — | — | yes |
| prediction | leave_one_city | skin_excess_degree_hours | in_domain | 0.92 | 0.0744 | 0.1 | 0.866 | — | — | — | yes |
| ranking | leave_one_city | skin_excess_degree_hours | in_domain | 0.92 | — | — | 0.866 | 0.993 | 0.0079 | 0.1 | yes |
| aggregate | leave_one_city | skin_excess_degree_hours | in_domain | 0.92 | 0.0443 | 0.1 | 0.866 | — | — | — | yes |
| prediction | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | 0.0605 | 0.05 | 0.857 | — | — | — | NO |
| ranking | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | — | — | 0.857 | 0.992 | 0.0101 | 0.05 | yes |
| aggregate | leave_one_season | mean_skin_cooling_c | in_domain | 0.92 | 0.0305 | 0.05 | 0.857 | — | — | — | yes |
| prediction | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | 0.0198 | 0.03 | 0.868 | — | — | — | yes |
| ranking | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | — | — | 0.868 | 0.992 | 0.0060 | 0.03 | yes |
| aggregate | leave_one_season | mean_core_cooling_c | in_domain | 0.92 | 0.0163 | 0.03 | 0.868 | — | — | — | yes |
| prediction | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | 0.0758 | 0.1 | 0.877 | — | — | — | yes |
| ranking | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | — | — | 0.877 | 0.992 | 0.0074 | 0.1 | yes |
| aggregate | leave_one_season | skin_excess_degree_hours | in_domain | 0.92 | 0.0433 | 0.1 | 0.877 | — | — | — | yes |
| prediction | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0621 | 0.05 | 0.866 | — | — | — | NO |
| ranking | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | — | — | 0.866 | 0.993 | 0.0088 | 0.05 | yes |
| aggregate | leave_one_year | mean_skin_cooling_c | in_domain | 0.96 | 0.0317 | 0.05 | 0.866 | — | — | — | yes |
| prediction | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0195 | 0.03 | 0.875 | — | — | — | yes |
| ranking | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | — | — | 0.875 | 0.993 | 0.0061 | 0.03 | yes |
| aggregate | leave_one_year | mean_core_cooling_c | in_domain | 0.96 | 0.0167 | 0.03 | 0.875 | — | — | — | yes |
| prediction | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0728 | 0.1 | 0.893 | — | — | — | yes |
| ranking | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | — | — | 0.893 | 0.993 | 0.0069 | 0.1 | yes |
| aggregate | leave_one_year | skin_excess_degree_hours | in_domain | 0.96 | 0.0427 | 0.1 | 0.893 | — | — | — | yes |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 80000 | 0.0970 | 0.3287 | 0.8756 | 0.861 | 0.3410 |
| mean_core_cooling_c | 80000 | 0.0206 | 0.0292 | 0.9930 | 0.847 | 0.0899 |
| skin_excess_degree_hours | 80000 | 0.0767 | 0.1053 | 0.9968 | 0.869 | 1.0450 |

In-domain rows (91.5% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 73229 | 0.0573 | 0.0824 | 0.9856 | 0.883 | 0.2552 |
| mean_core_cooling_c | 73229 | 0.0201 | 0.0283 | 0.9933 | 0.855 | 0.0889 |
| skin_excess_degree_hours | 73229 | 0.0744 | 0.1001 | 0.9968 | 0.866 | 1.0691 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1053 | 0.993 | 0.0091 | 0.0358 |
| mean_core_cooling_c | 1053 | 0.992 | 0.0063 | 0.0232 |
| skin_excess_degree_hours | 1017 | 0.993 | 0.0079 | 0.0170 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 3346 | 0.0341 | -0.0015 | 0.2245 |
| mean_core_cooling_c | eligible | 3346 | 0.0179 | -0.0007 | 0.1075 |
| skin_excess_degree_hours | all | 14280 | 0.0443 | +0.0012 | 0.3582 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 141 | 0.2% | 0.1925 | +0.0155 | 0.3715 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 8082 | 11.0% | 0.1125 | +0.0078 | 0.2441 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 38245 | 52.2% | 0.0510 | +0.0016 | 0.1069 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 19251 | 26.3% | 0.0468 | -0.0035 | 0.0975 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 7510 | 10.3% | 0.0547 | +0.0022 | 0.1140 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 141 | 0.2% | 0.0133 | +0.0019 | 0.0271 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 8082 | 11.0% | 0.0127 | -0.0009 | 0.0258 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 38245 | 52.2% | 0.0169 | -0.0001 | 0.0386 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 19251 | 26.3% | 0.0259 | -0.0007 | 0.0549 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 7510 | 10.3% | 0.0294 | +0.0019 | 0.0625 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 141 | 0.2% | 0.0141 | -0.0076 | 0.0287 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 8082 | 11.0% | 0.0438 | -0.0005 | 0.1133 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 38245 | 52.2% | 0.0774 | -0.0001 | 0.1659 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 19251 | 26.3% | 0.0751 | +0.0040 | 0.1616 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 7510 | 10.3% | 0.0907 | +0.0009 | 0.1920 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 3240 | 4.4% | 0.0975 | +0.0007 | 0.2093 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 15429 | 21.1% | 0.0637 | +0.0065 | 0.1371 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 54560 | 74.5% | 0.0531 | -0.0005 | 0.1099 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 3240 | 4.4% | 0.0153 | -0.0009 | 0.0317 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 15429 | 21.1% | 0.0172 | +0.0011 | 0.0380 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 54560 | 74.5% | 0.0212 | -0.0004 | 0.0484 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 3240 | 4.4% | 0.0502 | +0.0075 | 0.1347 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 15429 | 21.1% | 0.0671 | -0.0039 | 0.1562 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 54560 | 74.5% | 0.0779 | +0.0021 | 0.1675 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 9832 | 13.4% | 0.1100 | +0.0027 | 0.2363 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18041 | 24.6% | 0.0518 | +0.0032 | 0.1087 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 45356 | 61.9% | 0.0481 | -0.0002 | 0.1005 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 9832 | 13.4% | 0.0128 | -0.0006 | 0.0263 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18041 | 24.6% | 0.0112 | +0.0005 | 0.0226 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 45356 | 61.9% | 0.0252 | -0.0003 | 0.0552 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 9832 | 13.4% | 0.0419 | +0.0025 | 0.1048 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 18041 | 24.6% | 0.0795 | +0.0030 | 0.1702 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 45356 | 61.9% | 0.0794 | -0.0000 | 0.1692 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 21427 | 29.3% | 0.0793 | +0.0039 | 0.1688 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25675 | 35.1% | 0.0513 | -0.0024 | 0.1084 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 26127 | 35.7% | 0.0453 | +0.0021 | 0.0940 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 21427 | 29.3% | 0.0113 | -0.0003 | 0.0236 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25675 | 35.1% | 0.0202 | +0.0002 | 0.0470 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 26127 | 35.7% | 0.0271 | -0.0003 | 0.0571 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 21427 | 29.3% | 0.0597 | +0.0057 | 0.1430 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25675 | 35.1% | 0.0848 | +0.0008 | 0.1796 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 26127 | 35.7% | 0.0762 | -0.0025 | 0.1625 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| cairo | 0.96 | 0.0583 | 0.0197 | 0.0749 |
| darwin | 1.00 | 0.0486 | 0.0287 | 0.0801 |
| delhi | 0.95 | 0.0538 | 0.0228 | 0.0791 |
| dubai | 0.78 | 0.0576 | 0.0256 | 0.0964 |
| guangzhou | 0.94 | 0.0695 | 0.0181 | 0.0667 |
| houston | 0.96 | 0.0686 | 0.0187 | 0.0660 |
| lagos | 0.98 | 0.0475 | 0.0236 | 0.0810 |
| lhasa | 0.30 | 0.6810 | 0.0176 | 0.0820 |
| manaus | 1.00 | 0.0420 | 0.0246 | 0.0720 |
| mexico-city | 0.96 | 0.0596 | 0.0139 | 0.0881 |
| nairobi | 1.00 | 0.0500 | 0.0114 | 0.0706 |
| phoenix | 0.94 | 0.0744 | 0.0222 | 0.0851 |
| riyadh | 0.91 | 0.0692 | 0.0251 | 0.0884 |
| sao-paulo | 1.00 | 0.0564 | 0.0181 | 0.0697 |
| singapore | 1.00 | 0.0422 | 0.0240 | 0.0636 |
| sydney | 0.97 | 0.0798 | 0.0164 | 0.0623 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 80000 | 0.0752 | 0.1614 | 0.9700 | 0.846 | 0.3505 |
| mean_core_cooling_c | 80000 | 0.0205 | 0.0293 | 0.9929 | 0.857 | 0.0909 |
| skin_excess_degree_hours | 80000 | 0.0771 | 0.1051 | 0.9968 | 0.878 | 0.9384 |

In-domain rows (92.0% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 73617 | 0.0605 | 0.0955 | 0.9837 | 0.857 | 0.2794 |
| mean_core_cooling_c | 73617 | 0.0198 | 0.0278 | 0.9934 | 0.868 | 0.0902 |
| skin_excess_degree_hours | 73617 | 0.0758 | 0.1018 | 0.9967 | 0.877 | 0.9453 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1060 | 0.992 | 0.0101 | 0.0355 |
| mean_core_cooling_c | 1060 | 0.992 | 0.0060 | 0.0224 |
| skin_excess_degree_hours | 1022 | 0.992 | 0.0074 | 0.0125 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 3228 | 0.0305 | -0.0031 | 0.1830 |
| mean_core_cooling_c | eligible | 3228 | 0.0163 | -0.0004 | 0.0939 |
| skin_excess_degree_hours | all | 14419 | 0.0433 | +0.0005 | 0.3281 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 1085 | 1.5% | 0.3024 | -0.0534 | 0.6395 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 8473 | 11.5% | 0.1163 | +0.0176 | 0.2550 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 37874 | 51.4% | 0.0500 | +0.0002 | 0.1049 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 18817 | 25.6% | 0.0466 | -0.0042 | 0.0988 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 7368 | 10.0% | 0.0505 | -0.0002 | 0.1043 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 1085 | 1.5% | 0.0126 | -0.0008 | 0.0258 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 8473 | 11.5% | 0.0136 | -0.0010 | 0.0286 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 37874 | 51.4% | 0.0167 | +0.0003 | 0.0381 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 18817 | 25.6% | 0.0255 | -0.0005 | 0.0547 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 7368 | 10.0% | 0.0291 | +0.0025 | 0.0612 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 1085 | 1.5% | 0.0346 | -0.0052 | 0.0644 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 8473 | 11.5% | 0.0520 | +0.0013 | 0.1307 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 37874 | 51.4% | 0.0790 | -0.0016 | 0.1700 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 18817 | 25.6% | 0.0775 | +0.0054 | 0.1659 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 7368 | 10.0% | 0.0887 | -0.0044 | 0.1887 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 2833 | 3.9% | 0.1086 | +0.0173 | 0.2301 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 15089 | 20.5% | 0.0651 | +0.0080 | 0.1373 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 55695 | 75.7% | 0.0568 | -0.0027 | 0.1141 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 2833 | 3.9% | 0.0158 | -0.0021 | 0.0320 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 15089 | 20.5% | 0.0169 | +0.0012 | 0.0385 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 55695 | 75.7% | 0.0207 | -0.0000 | 0.0474 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 2833 | 3.9% | 0.0573 | +0.0099 | 0.1499 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 15089 | 20.5% | 0.0678 | -0.0043 | 0.1550 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 55695 | 75.7% | 0.0789 | +0.0009 | 0.1709 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 10463 | 14.2% | 0.1357 | +0.0063 | 0.2981 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18493 | 25.1% | 0.0499 | +0.0011 | 0.1042 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 44661 | 60.7% | 0.0473 | -0.0015 | 0.0996 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 10463 | 14.2% | 0.0138 | -0.0010 | 0.0291 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18493 | 25.1% | 0.0111 | +0.0008 | 0.0224 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 44661 | 60.7% | 0.0247 | +0.0001 | 0.0545 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 10463 | 14.2% | 0.0471 | +0.0029 | 0.1166 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 18493 | 25.1% | 0.0804 | +0.0005 | 0.1751 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 44661 | 60.7% | 0.0806 | -0.0006 | 0.1715 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 22564 | 30.6% | 0.0908 | +0.0039 | 0.1991 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25271 | 34.3% | 0.0494 | -0.0035 | 0.1052 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 25782 | 35.0% | 0.0449 | +0.0008 | 0.0941 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 22564 | 30.6% | 0.0119 | -0.0004 | 0.0251 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25271 | 34.3% | 0.0198 | +0.0004 | 0.0465 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 25782 | 35.0% | 0.0266 | +0.0003 | 0.0560 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 22564 | 30.6% | 0.0634 | +0.0027 | 0.1523 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25271 | 34.3% | 0.0852 | +0.0007 | 0.1795 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 25782 | 35.0% | 0.0775 | -0.0025 | 0.1656 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| DJF | 0.88 | 0.1227 | 0.0166 | 0.0688 |
| JJA | 0.87 | 0.0527 | 0.0259 | 0.0875 |
| MAM | 0.95 | 0.0650 | 0.0195 | 0.0766 |
| SON | 0.98 | 0.0603 | 0.0202 | 0.0756 |

## leave_one_year (3 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 80000 | 0.0666 | 0.1161 | 0.9845 | 0.862 | 0.3357 |
| mean_core_cooling_c | 80000 | 0.0196 | 0.0277 | 0.9937 | 0.873 | 0.0901 |
| skin_excess_degree_hours | 80000 | 0.0728 | 0.0991 | 0.9972 | 0.894 | 1.0633 |

In-domain rows (95.9% of all):

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 76724 | 0.0621 | 0.1024 | 0.9846 | 0.866 | 0.2988 |
| mean_core_cooling_c | 76724 | 0.0195 | 0.0274 | 0.9938 | 0.875 | 0.0901 |
| skin_excess_degree_hours | 76724 | 0.0728 | 0.0983 | 0.9971 | 0.893 | 1.0759 |

Within-day ranking:

| target | days | median Spearman | mean top-1 regret | p90 top-1 regret |
|---|---|---|---|---|
| mean_skin_cooling_c | 1105 | 0.993 | 0.0088 | 0.0326 |
| mean_core_cooling_c | 1105 | 0.993 | 0.0061 | 0.0228 |
| skin_excess_degree_hours | 1057 | 0.993 | 0.0069 | 0.0102 |

City x year x material aggregates (out-of-fold):

| target | basis | units | MAE | bias | max abs error |
|---|---|---|---|---|---|
| mean_skin_cooling_c | eligible | 3649 | 0.0317 | -0.0024 | 0.1799 |
| mean_core_cooling_c | eligible | 3649 | 0.0167 | -0.0003 | 0.1035 |
| skin_excess_degree_hours | all | 15182 | 0.0427 | +0.0008 | 0.3513 |

Error by regime (acceptance-basis rows):

| target | feature | bin | count | share | MAE | bias | p90 abs |
|---|---|---|---|---|---|---|---|
| mean_skin_cooling_c | air_temperature_mean_c | < 10 | 1670 | 2.2% | 0.3138 | +0.0211 | 0.6493 |
| mean_skin_cooling_c | air_temperature_mean_c | [10, 20) | 8828 | 11.5% | 0.1185 | +0.0091 | 0.2611 |
| mean_skin_cooling_c | air_temperature_mean_c | [20, 30) | 38325 | 50.0% | 0.0491 | -0.0007 | 0.1030 |
| mean_skin_cooling_c | air_temperature_mean_c | [30, 35) | 19189 | 25.0% | 0.0456 | -0.0039 | 0.0953 |
| mean_skin_cooling_c | air_temperature_mean_c | >= 35 | 8712 | 11.3% | 0.0503 | +0.0008 | 0.1046 |
| mean_core_cooling_c | air_temperature_mean_c | < 10 | 1670 | 2.2% | 0.0139 | -0.0016 | 0.0283 |
| mean_core_cooling_c | air_temperature_mean_c | [10, 20) | 8828 | 11.5% | 0.0122 | -0.0014 | 0.0252 |
| mean_core_cooling_c | air_temperature_mean_c | [20, 30) | 38325 | 50.0% | 0.0165 | -0.0003 | 0.0380 |
| mean_core_cooling_c | air_temperature_mean_c | [30, 35) | 19189 | 25.0% | 0.0254 | -0.0006 | 0.0533 |
| mean_core_cooling_c | air_temperature_mean_c | >= 35 | 8712 | 11.3% | 0.0283 | +0.0017 | 0.0606 |
| skin_excess_degree_hours | air_temperature_mean_c | < 10 | 1670 | 2.2% | 0.0295 | -0.0063 | 0.0563 |
| skin_excess_degree_hours | air_temperature_mean_c | [10, 20) | 8828 | 11.5% | 0.0457 | +0.0021 | 0.1166 |
| skin_excess_degree_hours | air_temperature_mean_c | [20, 30) | 38325 | 50.0% | 0.0756 | -0.0005 | 0.1645 |
| skin_excess_degree_hours | air_temperature_mean_c | [30, 35) | 19189 | 25.0% | 0.0766 | +0.0045 | 0.1618 |
| skin_excess_degree_hours | air_temperature_mean_c | >= 35 | 8712 | 11.3% | 0.0880 | -0.0011 | 0.1870 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [100, 300) | 3101 | 4.0% | 0.0938 | -0.0150 | 0.2111 |
| mean_skin_cooling_c | ghi_mean_w_m2 | [300, 600) | 15434 | 20.1% | 0.0659 | +0.0085 | 0.1388 |
| mean_skin_cooling_c | ghi_mean_w_m2 | >= 600 | 58189 | 75.8% | 0.0594 | -0.0011 | 0.1153 |
| mean_core_cooling_c | ghi_mean_w_m2 | [100, 300) | 3101 | 4.0% | 0.0145 | -0.0015 | 0.0290 |
| mean_core_cooling_c | ghi_mean_w_m2 | [300, 600) | 15434 | 20.1% | 0.0167 | +0.0013 | 0.0376 |
| mean_core_cooling_c | ghi_mean_w_m2 | >= 600 | 58189 | 75.8% | 0.0205 | -0.0006 | 0.0465 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [100, 300) | 3101 | 4.0% | 0.0518 | +0.0016 | 0.1428 |
| skin_excess_degree_hours | ghi_mean_w_m2 | [300, 600) | 15434 | 20.1% | 0.0645 | -0.0041 | 0.1512 |
| skin_excess_degree_hours | ghi_mean_w_m2 | >= 600 | 58189 | 75.8% | 0.0761 | +0.0021 | 0.1652 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 11615 | 15.1% | 0.1446 | +0.0026 | 0.3316 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18613 | 24.3% | 0.0502 | +0.0034 | 0.1051 |
| mean_skin_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 46496 | 60.6% | 0.0463 | -0.0016 | 0.0967 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | < 33.7 | 11615 | 15.1% | 0.0128 | -0.0013 | 0.0264 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | [33.7, 35) | 18613 | 24.3% | 0.0107 | +0.0003 | 0.0218 |
| mean_core_cooling_c | anchor_mean_skin_temperature_c | >= 35 | 46496 | 60.6% | 0.0247 | -0.0002 | 0.0540 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | < 33.7 | 11615 | 15.1% | 0.0408 | +0.0018 | 0.1001 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | [33.7, 35) | 18613 | 24.3% | 0.0765 | +0.0009 | 0.1666 |
| skin_excess_degree_hours | anchor_mean_skin_temperature_c | >= 35 | 46496 | 60.6% | 0.0793 | +0.0006 | 0.1687 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 23782 | 31.0% | 0.0975 | +0.0044 | 0.2166 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25821 | 33.7% | 0.0481 | -0.0043 | 0.1007 |
| mean_skin_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 27121 | 35.4% | 0.0445 | +0.0010 | 0.0927 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | < 0.2 | 23782 | 31.0% | 0.0113 | -0.0009 | 0.0236 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25821 | 33.7% | 0.0195 | -0.0001 | 0.0457 |
| mean_core_cooling_c | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 27121 | 35.4% | 0.0268 | +0.0001 | 0.0557 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | < 0.2 | 23782 | 31.0% | 0.0576 | +0.0039 | 0.1407 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.2, 0.4) | 25821 | 33.7% | 0.0830 | +0.0027 | 0.1775 |
| skin_excess_degree_hours | anchor_state_skin_wettedness_mean | [0.4, 0.6) | 27121 | 35.4% | 0.0764 | -0.0036 | 0.1611 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours |
|---|---|---|---|---|
| 2019 | 0.96 | 0.0670 | 0.0199 | 0.0730 |
| 2021 | 0.96 | 0.0676 | 0.0190 | 0.0714 |
| 2023 | 0.96 | 0.0653 | 0.0200 | 0.0741 |

## Cost

- Surrogate: 16.5 µs per material (all targets)
- Physics: 0.0794 s per simulation
- Speed-up: ~4,814x
- Training time: 644.6 s; scikit-learn 1.9.1
