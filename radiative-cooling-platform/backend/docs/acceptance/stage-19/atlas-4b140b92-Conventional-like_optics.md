# Atlas verification – Conventional-like optics

Atlas `4b140b92-4ccc-4e7a-819a-0db6e4e90d26`, batch `dad18416-b8ea-48bc-9180-c28ca52c81da` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.027902 | -0.025254 | 0.083242 | 1.0 | 0.8022 | 0.034673 | False | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 8.596257 | -8.182886 | 26.1905 | 0.7857 | 0.8212 | 10.573714 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 15.847381 | -15.763331 | 27.6902 | 1.0 | 0.9912 | 58.693057 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.312054 | [0.258, 0.372] | 0.3226 | -0.010546 | True |
| dubai | adaptation_rate_percent | 91.0714 | [81.250, 100.000] | 95.9184 | -4.847 | True |
| dubai | skin_excess_degree_hours_avoided | 151.3018 | [125.169, 863.278] | 177.8664 | -26.5646 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.273852 | [0.223, 0.366] | 0.3132 | -0.039348 | True |
| guangzhou | adaptation_rate_percent | 91.129 | [65.323, 91.129] | 100.0 | -8.871 | True |
| guangzhou | skin_excess_degree_hours_avoided | 136.8529 | [63.067, 555.985] | 144.6498 | -7.7969 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 47.6936 | [3.146, 268.822] | 47.0212 | 0.6724 | True |
| singapore | annual_mean_skin_cooling_c | 0.32016 | [0.301, 0.382] | 0.3422 | -0.02204 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 239.2589 | [188.803, 917.716] | 254.2605 | -15.0016 | True |
| delhi | annual_mean_skin_cooling_c | 0.280278 | [0.214, 0.365] | 0.3196 | -0.039322 | True |
| delhi | adaptation_rate_percent | 84.375 | [63.021, 94.792] | 95.7265 | -11.3515 | True |
| delhi | skin_excess_degree_hours_avoided | 155.3155 | [106.996, 730.210] | 181.5648 | -26.2493 | True |
| riyadh | annual_mean_skin_cooling_c | 0.234388 | [0.088, 0.283] | 0.242 | -0.007612 | True |
| riyadh | adaptation_rate_percent | 68.0 | [31.556, 77.333] | 65.1064 | 2.8936 | True |
| riyadh | skin_excess_degree_hours_avoided | 119.166 | [49.717, 604.864] | 142.2314 | -23.0654 | True |
| cairo | annual_mean_skin_cooling_c | 0.311612 | [0.235, 0.369] | 0.323 | -0.011388 | True |
| cairo | adaptation_rate_percent | 86.2745 | [73.203, 92.811] | 92.8105 | -6.536 | True |
| cairo | skin_excess_degree_hours_avoided | 125.0819 | [78.794, 665.196] | 141.219 | -16.1371 | True |
| lagos | annual_mean_skin_cooling_c | 0.31976 | [0.279, 0.386] | 0.3398 | -0.02004 | True |
| lagos | adaptation_rate_percent | 100.0 | [82.099, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 195.2312 | [124.808, 842.544] | 222.9214 | -27.6902 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 70.1051 | [28.956, 497.597] | 74.7495 | -4.6444 | True |
| phoenix | annual_mean_skin_cooling_c | 0.28273 | [0.168, 0.331] | 0.2697 | 0.01303 | True |
| phoenix | adaptation_rate_percent | 79.2208 | [39.610, 85.714] | 87.3563 | -8.1355 | True |
| phoenix | skin_excess_degree_hours_avoided | 125.8779 | [64.435, 637.974] | 142.4313 | -16.5534 | True |
| houston | annual_mean_skin_cooling_c | 0.304093 | [0.269, 0.384] | 0.324 | -0.019907 | True |
| houston | adaptation_rate_percent | 100.0 | [74.390, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 119.6907 | [67.075, 564.876] | 125.1493 | -5.4586 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.239008 | [0.078, 0.292] | 0.2335 | 0.005508 | True |
| mexico-city | adaptation_rate_percent | 60.7843 | [0.000, 80.392] | 80.3922 | -19.6079 | True |
| mexico-city | skin_excess_degree_hours_avoided | 79.9145 | [38.592, 653.136] | 91.4322 | -11.5177 | True |
| manaus | annual_mean_skin_cooling_c | 0.323988 | [0.292, 0.381] | 0.3356 | -0.011612 | True |
| manaus | adaptation_rate_percent | 100.0 | [95.868, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 210.3555 | [169.272, 1007.522] | 232.4558 | -22.1003 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.224158 | [0.107, 0.325] | 0.3074 | -0.083242 | True |
| sao-paulo | adaptation_rate_percent | 50.0 | [0.000, 100.000] | 76.1905 | -26.1905 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 100.4077 | [46.966, 541.557] | 111.6604 | -11.2527 | True |
| darwin | annual_mean_skin_cooling_c | 0.27925 | [0.220, 0.366] | 0.3225 | -0.04325 | True |
| darwin | adaptation_rate_percent | 89.7959 | [69.048, 100.000] | 96.7105 | -6.9146 | True |
| darwin | skin_excess_degree_hours_avoided | 202.0938 | [133.488, 957.374] | 228.9493 | -26.8555 | True |
| sydney | annual_mean_skin_cooling_c | 0.283115 | [0.208, 0.385] | 0.3469 | -0.063785 | True |
| sydney | adaptation_rate_percent | 75.0 | [50.000, 100.000] | 100.0 | -25.0 | True |
| sydney | skin_excess_degree_hours_avoided | 91.6562 | [41.693, 391.199] | 103.6542 | -11.998 | True |

- city rank agreement of annual_mean_skin_cooling_c is reported, not gated: physics spread across cities 0.035 °C < 2 x MAE limit 0.075 (ADR 0019)
