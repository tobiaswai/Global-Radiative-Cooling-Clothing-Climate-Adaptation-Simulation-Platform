# Atlas verification – Conventional-like optics

Atlas `1ea8cb6b-69f9-4302-a167-4911fe7e017a`, batch `4df94b7f-b7b7-4645-8ed0-94aec55fcda5` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.021555 | -0.005408 | 0.090858 | 1.0 | 0.9341 | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 7.5862 | -7.5862 | 42.5595 | 0.8571 | 0.953 | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 7.780581 | 6.633944 | 14.0346 | 1.0 | 0.9735 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.280399 | [0.200, 0.353] | 0.2704 | 0.009999 | True |
| dubai | adaptation_rate_percent | 73.9316 | [73.932, 82.906] | 87.1795 | -13.2479 | True |
| dubai | skin_excess_degree_hours_avoided | 166.455 | [84.555, 803.972] | 154.1109 | 12.3441 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.31862 | [0.216, 0.407] | 0.3285 | -0.00988 | True |
| guangzhou | adaptation_rate_percent | 93.8272 | [62.963, 100.000] | 100.0 | -6.1728 | True |
| guangzhou | skin_excess_degree_hours_avoided | 149.1063 | [64.790, 575.423] | 145.6384 | 3.4679 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 50.0947 | [6.300, 225.007] | 46.3137 | 3.781 | True |
| singapore | annual_mean_skin_cooling_c | 0.364311 | [0.292, 0.405] | 0.3387 | 0.025611 | True |
| singapore | adaptation_rate_percent | 100.0 | [90.984, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 259.7277 | [180.405, 946.869] | 245.6931 | 14.0346 | True |
| delhi | annual_mean_skin_cooling_c | 0.298289 | [0.209, 0.378] | 0.2981 | 0.000189 | True |
| delhi | adaptation_rate_percent | 79.902 | [70.098, 95.098] | 85.2941 | -5.3921 | True |
| delhi | skin_excess_degree_hours_avoided | 170.0293 | [78.383, 727.495] | 161.1005 | 8.9288 | True |
| riyadh | annual_mean_skin_cooling_c | 0.202302 | [0.084, 0.322] | 0.269 | -0.066698 | True |
| riyadh | adaptation_rate_percent | 62.8866 | [21.134, 78.350] | 78.3505 | -15.4639 | True |
| riyadh | skin_excess_degree_hours_avoided | 139.2591 | [28.289, 577.814] | 140.6754 | -1.4163 | True |
| cairo | annual_mean_skin_cooling_c | 0.288544 | [0.205, 0.363] | 0.2785 | 0.010044 | True |
| cairo | adaptation_rate_percent | 72.6776 | [67.213, 83.607] | 79.2746 | -6.597 | True |
| cairo | skin_excess_degree_hours_avoided | 156.5401 | [77.396, 670.830] | 144.6731 | 11.867 | True |
| lagos | annual_mean_skin_cooling_c | 0.369099 | [0.301, 0.413] | 0.3537 | 0.015399 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 243.0952 | [155.577, 873.408] | 240.6254 | 2.4698 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 96.1711 | [20.037, 409.541] | 82.5556 | 13.6155 | True |
| phoenix | annual_mean_skin_cooling_c | 0.275994 | [0.183, 0.366] | 0.2722 | 0.003794 | True |
| phoenix | adaptation_rate_percent | 82.7586 | [53.448, 88.506] | 83.6957 | -0.9371 | True |
| phoenix | skin_excess_degree_hours_avoided | 147.0222 | [73.765, 627.787] | 136.4602 | 10.562 | True |
| houston | annual_mean_skin_cooling_c | 0.333411 | [0.261, 0.407] | 0.3216 | 0.011811 | True |
| houston | adaptation_rate_percent | 91.0714 | [82.143, 100.000] | 100.0 | -8.9286 | True |
| houston | skin_excess_degree_hours_avoided | 151.6412 | [65.481, 596.171] | 155.4242 | -3.783 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.061566 | [0.035, 0.201] | 0.0828 | -0.021234 | True |
| mexico-city | adaptation_rate_percent | 0.0 | [0.000, 100.000] | 0.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 83.6425 | [19.985, 590.745] | 70.625 | 13.0175 | True |
| manaus | annual_mean_skin_cooling_c | 0.361589 | [0.288, 0.406] | 0.3336 | 0.027989 | True |
| manaus | adaptation_rate_percent | 100.0 | [94.505, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 240.2303 | [146.124, 935.937] | 227.7673 | 12.463 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.364088 | [0.266, 0.428] | 0.3559 | 0.008188 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [80.769, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 132.2581 | [61.351, 586.647] | 129.0811 | 3.177 | True |
| darwin | annual_mean_skin_cooling_c | 0.308327 | [0.213, 0.377] | 0.3084 | -7.3e-05 | True |
| darwin | adaptation_rate_percent | 83.2237 | [66.118, 93.421] | 90.1316 | -6.9079 | True |
| darwin | skin_excess_degree_hours_avoided | 226.6665 | [115.200, 924.358] | 221.0785 | 5.588 | True |
| sydney | annual_mean_skin_cooling_c | 0.192042 | [0.128, 0.305] | 0.2829 | -0.090858 | True |
| sydney | adaptation_rate_percent | 31.25 | [31.250, 65.625] | 73.8095 | -42.5595 | True |
| sydney | skin_excess_degree_hours_avoided | 81.0536 | [12.739, 353.388] | 85.0274 | -3.9738 | True |

