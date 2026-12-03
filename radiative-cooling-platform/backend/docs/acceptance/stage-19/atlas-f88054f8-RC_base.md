# Atlas verification – RC base

Atlas `f88054f8-5241-4cf3-b749-3d426a2ca4a5`, batch `ae09635b-c59c-4dfc-b466-6b6d7fc255af` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 13 | 0.034686 | 0.023307 | 0.0686 | 0.9231 | 0.9505 | 0.167106 | True | 0.07500000000000001 | True |
| adaptation_rate_percent | 13 | 0.0 | 0.0 | 0.0 | 1.0 | None | 0.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 10.04175 | 4.529262 | 21.7594 | 0.875 | 0.9882 | 196.654945 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.247753 | [1.178, 1.279] | 1.2739 | -0.026147 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 811.8131 | [787.545, 839.621] | 808.2673 | 3.5458 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.290941 | [1.231, 1.309] | 1.2595 | 0.031441 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 594.5434 | [574.916, 613.783] | 572.784 | 21.7594 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 263.4661 | [252.231, 273.807] | 245.2219 | 18.2442 | True |
| singapore | annual_mean_skin_cooling_c | 1.330334 | [1.266, 1.346] | 1.3041 | 0.026234 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 813.7628 | [792.623, 838.779] | 799.3054 | 14.4574 | True |
| delhi | annual_mean_skin_cooling_c | 1.299381 | [1.231, 1.321] | 1.3285 | -0.029119 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 718.6811 | [695.267, 736.366] | 735.2327 | -16.5516 | True |
| riyadh | annual_mean_skin_cooling_c | 0.995747 | [0.904, 1.013] | 0.9342 | 0.061547 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 549.8268 | [522.846, 561.471] | 539.0211 | 10.8057 | True |
| cairo | annual_mean_skin_cooling_c | 1.153933 | [1.059, 1.168] | 1.0965 | 0.057433 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 594.6249 | [576.086, 606.191] | 584.1528 | 10.4721 | True |
| lagos | annual_mean_skin_cooling_c | 1.337819 | [1.276, 1.349] | 1.3189 | 0.018919 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 811.6203 | [794.878, 842.065] | 805.664 | 5.9563 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 474.1813 | [454.629, 493.264] | 475.3666 | -1.1853 | True |
| phoenix | annual_mean_skin_cooling_c | 1.366591 | [1.279, 1.405] | 1.3235 | 0.043091 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 703.091 | [676.990, 723.679] | 697.499 | 5.592 | True |
| houston | annual_mean_skin_cooling_c | 1.533685 | [1.463, 1.560] | 1.5263 | 0.007385 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 628.2749 | [614.459, 648.655] | 624.2476 | 4.0273 | True |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | skin_excess_degree_hours_avoided | 657.151 | [632.762, 683.498] | 666.7636 | -9.6126 | True |
| manaus | annual_mean_skin_cooling_c | 1.545347 | [1.491, 1.573] | 1.5423 | 0.003047 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 974.103 | [949.634, 1009.830] | 967.6597 | 6.4433 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.11576 | [1.033, 1.119] | 1.0565 | 0.05926 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 482.844 | [466.845, 497.368] | 478.5458 | 4.2982 | True |
| darwin | annual_mean_skin_cooling_c | 1.390505 | [1.321, 1.412] | 1.4092 | -0.018695 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 954.1091 | [930.655, 989.585] | 970.8595 | -16.7504 | True |
| sydney | annual_mean_skin_cooling_c | 1.2634 | [1.173, 1.278] | 1.1948 | 0.0686 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 366.2366 | [353.502, 379.672] | 355.2702 | 10.9664 | True |

