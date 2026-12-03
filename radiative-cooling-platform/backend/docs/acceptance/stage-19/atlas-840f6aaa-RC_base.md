# Atlas verification – RC base

Atlas `840f6aaa-b76d-4b03-9ff0-a77df21f8d36`, batch `8ad351c6-c486-4bf8-966a-72fd3e50a009` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.033957 | 0.03054 | 0.103859 | 0.8571 | 0.9604 | 0.184944 | True | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 0.0 | 0.0 | 0.0 | 1.0 | None | 0.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 12.149056 | 7.074606 | 24.9298 | 0.6875 | 0.9794 | 204.438707 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.300587 | [1.229, 1.332] | 1.2785 | 0.022087 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 796.988 | [768.884, 821.784] | 800.2994 | -3.3114 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.225109 | [1.166, 1.234] | 1.1886 | 0.036509 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 596.637 | [576.578, 612.477] | 571.7072 | 24.9298 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 227.3913 | [219.012, 232.994] | 203.143 | 24.2483 | True |
| singapore | annual_mean_skin_cooling_c | 1.462606 | [1.404, 1.472] | 1.4409 | 0.021706 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 954.2267 | [932.596, 985.334] | 943.1964 | 11.0303 | True |
| delhi | annual_mean_skin_cooling_c | 1.278021 | [1.214, 1.303] | 1.2515 | 0.026521 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 734.0562 | [711.875, 754.896] | 711.69 | 22.3662 | True |
| riyadh | annual_mean_skin_cooling_c | 1.02799 | [0.922, 1.041] | 0.972 | 0.05599 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 583.4962 | [555.440, 597.061] | 574.1418 | 9.3544 | True |
| cairo | annual_mean_skin_cooling_c | 1.274177 | [1.194, 1.295] | 1.1867 | 0.087477 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 670.049 | [649.308, 690.724] | 654.7877 | 15.2613 | True |
| lagos | annual_mean_skin_cooling_c | 1.543781 | [1.474, 1.562] | 1.5358 | 0.007981 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 874.825 | [857.123, 907.594] | 869.7352 | 5.0898 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 406.2206 | [389.231, 416.958] | 405.3368 | 0.8838 | True |
| phoenix | annual_mean_skin_cooling_c | 1.237888 | [1.153, 1.274] | 1.2192 | 0.018688 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 616.478 | [588.575, 633.765] | 629.0413 | -12.5633 | True |
| houston | annual_mean_skin_cooling_c | 1.441777 | [1.377, 1.465] | 1.4657 | -0.023923 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 600.8505 | [581.314, 615.959] | 601.0226 | -0.1721 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.949559 | [0.844, 0.950] | 0.8457 | 0.103859 | True |
| mexico-city | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 588.7605 | [565.641, 608.185] | 591.2191 | -2.4586 | True |
| manaus | annual_mean_skin_cooling_c | 1.49113 | [1.443, 1.523] | 1.4893 | 0.00183 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 940.9769 | [919.933, 972.317] | 932.264 | 8.7129 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.349288 | [1.280, 1.370] | 1.3166 | 0.032688 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 602.623 | [586.315, 623.660] | 582.9745 | 19.6485 | True |
| darwin | annual_mean_skin_cooling_c | 1.371184 | [1.288, 1.396] | 1.341 | 0.030184 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 932.9493 | [906.604, 964.533] | 920.6853 | 12.264 | True |
| sydney | annual_mean_skin_cooling_c | 1.270862 | [1.162, 1.281] | 1.2649 | 0.005962 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 357.8095 | [344.260, 367.663] | 379.8997 | -22.0902 | True |

