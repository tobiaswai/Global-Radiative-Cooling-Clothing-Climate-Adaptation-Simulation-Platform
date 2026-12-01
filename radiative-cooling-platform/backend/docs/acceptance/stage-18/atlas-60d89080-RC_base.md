# Atlas verification – RC base

Atlas `60d89080-d945-4450-8f6d-26553dabd29f`, batch `6b675e5d-3b61-48e0-8304-88f3bbf83b4c` (running). Verdict: **FAILED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 3 | 0.025523 | 0.021606 | 0.037041 | 0.6667 | 0.5 | 0.07500000000000001 | False |
| adaptation_rate_percent | 3 | 0.0 | 0.0 | 0.0 | 1.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 3 | 7.821633 | 7.821633 | 13.881 | 1.0 | 1.0 | None | None |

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
| delhi | annual_mean_skin_cooling_c | 1.378328 | [1.275, 1.381] | None | None | physics city is running |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is running |
| delhi | skin_excess_degree_hours_avoided | 766.3209 | [736.380, 796.297] | None | None | physics city is running |
| riyadh | annual_mean_skin_cooling_c | 1.007047 | [0.891, 1.007] | None | None | physics city is running |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is running |
| riyadh | skin_excess_degree_hours_avoided | 549.7565 | [518.773, 569.806] | None | None | physics city is running |
| cairo | annual_mean_skin_cooling_c | 1.150402 | [1.062, 1.153] | None | None | physics city is queued |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| cairo | skin_excess_degree_hours_avoided | 594.8489 | [572.198, 612.241] | None | None | physics city is queued |
| lagos | annual_mean_skin_cooling_c | 1.351715 | [1.276, 1.352] | None | None | physics city is queued |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| lagos | skin_excess_degree_hours_avoided | 800.4477 | [784.873, 857.120] | None | None | physics city is queued |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | physics city is queued |
| nairobi | adaptation_rate_percent | None | — | None | None | physics city is queued |
| nairobi | skin_excess_degree_hours_avoided | 475.2954 | [458.231, 499.624] | None | None | physics city is queued |
| phoenix | annual_mean_skin_cooling_c | 1.382855 | [1.267, 1.385] | None | None | physics city is queued |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| phoenix | skin_excess_degree_hours_avoided | 706.4906 | [677.654, 726.027] | None | None | physics city is queued |
| houston | annual_mean_skin_cooling_c | 1.564516 | [1.467, 1.565] | None | None | physics city is queued |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| houston | skin_excess_degree_hours_avoided | 664.315 | [646.691, 694.277] | None | None | physics city is queued |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | physics city is queued |
| mexico-city | adaptation_rate_percent | None | — | None | None | physics city is queued |
| mexico-city | skin_excess_degree_hours_avoided | 654.9555 | [640.517, 688.516] | None | None | physics city is queued |
| manaus | annual_mean_skin_cooling_c | 1.582888 | [1.485, 1.583] | None | None | physics city is queued |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| manaus | skin_excess_degree_hours_avoided | 967.3152 | [945.592, 1021.689] | None | None | physics city is queued |
| sao-paulo | annual_mean_skin_cooling_c | 1.115216 | [1.033, 1.116] | None | None | physics city is queued |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| sao-paulo | skin_excess_degree_hours_avoided | 481.8153 | [465.029, 506.412] | None | None | physics city is queued |
| darwin | annual_mean_skin_cooling_c | 1.43255 | [1.337, 1.434] | None | None | physics city is queued |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| darwin | skin_excess_degree_hours_avoided | 960.0269 | [937.960, 1014.852] | None | None | physics city is queued |
| sydney | annual_mean_skin_cooling_c | 1.263976 | [1.174, 1.264] | None | None | physics city is queued |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| sydney | skin_excess_degree_hours_avoided | 390.9357 | [376.626, 409.010] | None | None | physics city is queued |

- verification batch is running; comparison is provisional
