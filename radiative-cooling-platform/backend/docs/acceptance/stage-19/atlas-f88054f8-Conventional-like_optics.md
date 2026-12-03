# Atlas verification – Conventional-like optics

Atlas `f88054f8-5241-4cf3-b749-3d426a2ca4a5`, batch `7a3c8bf3-37c7-474e-8232-3339f1f58f09` (running). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 2 | 0.014894 | -0.014894 | 0.017953 | 1.0 | None | 0.0037 | False | 0.07500000000000001 | True |
| adaptation_rate_percent | 2 | 4.27385 | -4.27385 | 6.993 | 1.0 | None | 1.81425 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 2 | 10.88965 | -10.10645 | 20.9961 | 1.0 | None | 16.4746 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.290866 | [0.198, 0.347] | 0.3027 | -0.011834 | True |
| dubai | adaptation_rate_percent | 87.1245 | [60.515, 91.416] | 88.6792 | -1.5547 | True |
| dubai | skin_excess_degree_hours_avoided | 165.7641 | [121.547, 810.386] | 186.7602 | -20.9961 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.292147 | [0.249, 0.369] | 0.3101 | -0.017953 | True |
| guangzhou | adaptation_rate_percent | 85.3147 | [78.322, 92.308] | 92.3077 | -6.993 | True |
| guangzhou | skin_excess_degree_hours_avoided | 154.5942 | [96.131, 590.259] | 153.811 | 0.7832 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | physics city is running |
| lhasa | adaptation_rate_percent | None | — | None | None | physics city is running |
| lhasa | skin_excess_degree_hours_avoided | 36.7363 | [3.663, 264.889] | None | None | physics city is running |
| singapore | annual_mean_skin_cooling_c | 0.298509 | [0.249, 0.385] | None | None | physics city is running |
| singapore | adaptation_rate_percent | 100.0 | [72.807, 100.000] | None | None | physics city is running |
| singapore | skin_excess_degree_hours_avoided | 213.8194 | [126.010, 800.604] | None | None | physics city is running |
| delhi | annual_mean_skin_cooling_c | 0.298887 | [0.215, 0.358] | None | None | physics city is queued |
| delhi | adaptation_rate_percent | 88.587 | [77.717, 94.565] | None | None | physics city is queued |
| delhi | skin_excess_degree_hours_avoided | 155.6791 | [104.826, 713.186] | None | None | physics city is queued |
| riyadh | annual_mean_skin_cooling_c | 0.232903 | [0.079, 0.287] | None | None | physics city is queued |
| riyadh | adaptation_rate_percent | 68.0412 | [21.134, 73.196] | None | None | physics city is queued |
| riyadh | skin_excess_degree_hours_avoided | 119.1962 | [39.700, 541.188] | None | None | physics city is queued |
| cairo | annual_mean_skin_cooling_c | 0.275734 | [0.168, 0.332] | None | None | physics city is queued |
| cairo | adaptation_rate_percent | 76.3006 | [46.821, 82.081] | None | None | physics city is queued |
| cairo | skin_excess_degree_hours_avoided | 134.138 | [82.094, 588.837] | None | None | physics city is queued |
| lagos | annual_mean_skin_cooling_c | 0.267871 | [0.239, 0.345] | None | None | physics city is queued |
| lagos | adaptation_rate_percent | 74.6835 | [74.683, 100.000] | None | None | physics city is queued |
| lagos | skin_excess_degree_hours_avoided | 202.3302 | [146.996, 806.963] | None | None | physics city is queued |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | physics city is queued |
| nairobi | adaptation_rate_percent | None | — | None | None | physics city is queued |
| nairobi | skin_excess_degree_hours_avoided | 76.5345 | [27.453, 476.667] | None | None | physics city is queued |
| phoenix | annual_mean_skin_cooling_c | 0.276691 | [0.182, 0.338] | None | None | physics city is queued |
| phoenix | adaptation_rate_percent | 77.5956 | [61.202, 83.607] | None | None | physics city is queued |
| phoenix | skin_excess_degree_hours_avoided | 114.1854 | [68.563, 698.798] | None | None | physics city is queued |
| houston | annual_mean_skin_cooling_c | 0.294027 | [0.240, 0.366] | None | None | physics city is queued |
| houston | adaptation_rate_percent | 83.7398 | [83.740, 100.000] | None | None | physics city is queued |
| houston | skin_excess_degree_hours_avoided | 120.7477 | [71.634, 625.582] | None | None | physics city is queued |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | physics city is queued |
| mexico-city | adaptation_rate_percent | None | — | None | None | physics city is queued |
| mexico-city | skin_excess_degree_hours_avoided | 75.2912 | [43.181, 662.670] | None | None | physics city is queued |
| manaus | annual_mean_skin_cooling_c | 0.318622 | [0.287, 0.379] | None | None | physics city is queued |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | None | None | physics city is queued |
| manaus | skin_excess_degree_hours_avoided | 211.979 | [160.841, 968.959] | None | None | physics city is queued |
| sao-paulo | annual_mean_skin_cooling_c | 0.219867 | [0.120, 0.333] | None | None | physics city is queued |
| sao-paulo | adaptation_rate_percent | 65.5172 | [0.000, 100.000] | None | None | physics city is queued |
| sao-paulo | skin_excess_degree_hours_avoided | 96.6863 | [45.755, 479.845] | None | None | physics city is queued |
| darwin | annual_mean_skin_cooling_c | 0.27322 | [0.212, 0.357] | None | None | physics city is queued |
| darwin | adaptation_rate_percent | 85.1449 | [66.667, 92.391] | None | None | physics city is queued |
| darwin | skin_excess_degree_hours_avoided | 184.9738 | [125.252, 946.261] | None | None | physics city is queued |
| sydney | annual_mean_skin_cooling_c | 0.326035 | [0.185, 0.355] | None | None | physics city is queued |
| sydney | adaptation_rate_percent | 100.0 | [50.000, 100.000] | None | None | physics city is queued |
| sydney | skin_excess_degree_hours_avoided | 68.8415 | [24.909, 366.577] | None | None | physics city is queued |

- verification batch is running; comparison is provisional
- city rank agreement needs at least 3 compared cities
