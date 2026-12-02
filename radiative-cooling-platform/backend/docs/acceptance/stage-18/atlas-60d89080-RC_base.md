# Atlas verification – RC base

Atlas `60d89080-d945-4450-8f6d-26553dabd29f`, batch `6b675e5d-3b61-48e0-8304-88f3bbf83b4c` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 13 | 0.044259 | 0.043355 | 0.072847 | 0.9231 | 0.989 | 0.07500000000000001 | True |
| adaptation_rate_percent | 13 | 0.0 | 0.0 | 0.0 | 1.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 15 | 12.816753 | 9.04706 | 40.0674 | 0.8 | 0.9929 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.268024 | [1.177, 1.272] | 1.2739 | -0.005876 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 817.4572 | [783.934, 848.054] | 808.2673 | 9.1899 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.293152 | [1.214, 1.293] | 1.2595 | 0.033652 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 586.665 | [570.093, 624.315] | 572.784 | 13.881 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | adaptation_rate_percent | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | skin_excess_degree_hours_avoided | 292.0615 | [278.937, 306.386] | 245.2219 | None | atlas in-domain share below the minimum |
| singapore | annual_mean_skin_cooling_c | 1.341141 | [1.254, 1.341] | 1.3041 | 0.037041 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 799.6994 | [781.897, 856.261] | 799.3054 | 0.394 | True |
| delhi | annual_mean_skin_cooling_c | 1.378328 | [1.275, 1.381] | 1.3285 | 0.049828 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 766.3209 | [736.380, 796.297] | 735.2327 | 31.0882 | True |
| riyadh | annual_mean_skin_cooling_c | 1.007047 | [0.891, 1.007] | 0.9342 | 0.072847 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 549.7565 | [518.773, 569.806] | 539.0211 | 10.7354 | True |
| cairo | annual_mean_skin_cooling_c | 1.150402 | [1.062, 1.153] | 1.0965 | 0.053902 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 594.8489 | [572.198, 612.241] | 584.1528 | 10.6961 | True |
| lagos | annual_mean_skin_cooling_c | 1.351715 | [1.276, 1.352] | 1.3189 | 0.032815 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 800.4477 | [784.873, 857.120] | 805.664 | -5.2163 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 475.2954 | [458.231, 499.624] | 475.3666 | -0.0712 | True |
| phoenix | annual_mean_skin_cooling_c | 1.382855 | [1.267, 1.385] | 1.3235 | 0.059355 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 706.4906 | [677.654, 726.027] | 697.499 | 8.9916 | True |
| houston | annual_mean_skin_cooling_c | 1.564516 | [1.467, 1.565] | 1.5263 | 0.038216 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 664.315 | [646.691, 694.277] | 624.2476 | 40.0674 | True |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | skin_excess_degree_hours_avoided | 654.9555 | [640.517, 688.516] | 666.7636 | -11.8081 | True |
| manaus | annual_mean_skin_cooling_c | 1.582888 | [1.485, 1.583] | 1.5423 | 0.040588 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 967.3152 | [945.592, 1021.689] | 967.6597 | -0.3445 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.115216 | [1.033, 1.116] | 1.0565 | 0.058716 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 481.8153 | [465.029, 506.412] | 478.5458 | 3.2695 | True |
| darwin | annual_mean_skin_cooling_c | 1.43255 | [1.337, 1.434] | 1.4092 | 0.02335 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 960.0269 | [937.960, 1014.852] | 970.8595 | -10.8326 | True |
| sydney | annual_mean_skin_cooling_c | 1.263976 | [1.174, 1.264] | 1.1948 | 0.069176 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 390.9357 | [376.626, 409.010] | 355.2702 | 35.6655 | True |

