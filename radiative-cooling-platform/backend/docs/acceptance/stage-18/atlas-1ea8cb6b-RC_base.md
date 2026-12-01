# Atlas verification – RC base

Atlas `1ea8cb6b-69f9-4302-a167-4911fe7e017a`, batch `8ecceb41-206e-4425-a175-3ce0f05519a9` (running). Verdict: **PASSED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 10 | 0.050456 | 0.050401 | 0.09492 | 0.9 | 0.9636 | 0.07500000000000001 | True |
| adaptation_rate_percent | 10 | 0.0 | 0.0 | 0.0 | 1.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 12 | 9.242292 | 7.213608 | 25.2503 | 0.9167 | 1.0 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.339834 | [1.238, 1.341] | 1.2785 | 0.061334 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 814.9465 | [778.416, 846.328] | 800.2994 | 14.6471 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.223756 | [1.153, 1.225] | 1.1886 | 0.035156 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 577.343 | [555.569, 611.198] | 571.7072 | 5.6358 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 228.3933 | [214.750, 234.107] | 203.143 | 25.2503 | True |
| singapore | annual_mean_skin_cooling_c | 1.469857 | [1.395, 1.470] | 1.4409 | 0.028957 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 945.2819 | [919.666, 1005.965] | 943.1964 | 2.0855 | True |
| delhi | annual_mean_skin_cooling_c | 1.291829 | [1.209, 1.294] | 1.2515 | 0.040329 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 730.6945 | [705.944, 766.965] | 711.69 | 19.0045 | True |
| riyadh | annual_mean_skin_cooling_c | 1.045415 | [0.929, 1.046] | 0.972 | 0.073415 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 578.9414 | [550.455, 598.880] | 574.1418 | 4.7996 | True |
| cairo | annual_mean_skin_cooling_c | 1.28162 | [1.192, 1.283] | 1.1867 | 0.09492 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 673.7017 | [650.649, 698.841] | 654.7877 | 18.914 | True |
| lagos | annual_mean_skin_cooling_c | 1.562579 | [1.471, 1.564] | 1.5358 | 0.026779 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 862.2653 | [846.460, 919.591] | 869.7352 | -7.4699 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 408.3445 | [392.443, 425.151] | 405.3368 | 3.0077 | True |
| phoenix | annual_mean_skin_cooling_c | 1.295922 | [1.181, 1.297] | 1.2192 | 0.076722 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 634.4322 | [605.726, 653.934] | 629.0413 | 5.3909 | True |
| houston | annual_mean_skin_cooling_c | 1.465426 | [1.368, 1.467] | 1.4657 | -0.000274 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 600.2577 | [577.396, 624.600] | 601.0226 | -0.7649 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.912372 | [0.835, 0.912] | 0.8457 | 0.066672 | True |
| mexico-city | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 587.2818 | [571.034, 614.120] | 591.2191 | -3.9373 | True |
| manaus | annual_mean_skin_cooling_c | 1.526567 | [1.434, 1.527] | None | None | physics city is running |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is running |
| manaus | skin_excess_degree_hours_avoided | 935.7394 | [911.556, 983.604] | None | None | physics city is running |
| sao-paulo | annual_mean_skin_cooling_c | 1.36723 | [1.276, 1.367] | None | None | physics city is running |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is running |
| sao-paulo | skin_excess_degree_hours_avoided | 585.8121 | [568.321, 616.060] | None | None | physics city is running |
| darwin | annual_mean_skin_cooling_c | 1.390104 | [1.288, 1.391] | None | None | physics city is queued |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| darwin | skin_excess_degree_hours_avoided | 931.0722 | [901.592, 977.801] | None | None | physics city is queued |
| sydney | annual_mean_skin_cooling_c | 1.091761 | [0.996, 1.092] | None | None | physics city is queued |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| sydney | skin_excess_degree_hours_avoided | 355.2812 | [339.519, 369.849] | None | None | physics city is queued |

- verification batch is running; comparison is provisional
