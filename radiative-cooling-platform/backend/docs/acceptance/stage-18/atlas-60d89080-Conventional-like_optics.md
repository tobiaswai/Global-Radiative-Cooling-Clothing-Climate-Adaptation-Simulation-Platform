# Atlas verification – Conventional-like optics

Atlas `60d89080-d945-4450-8f6d-26553dabd29f`, batch `89146012-4ced-4b36-a499-5063ced5cec4` (completed). Verdict: **FAILED**

| metric | n | MAE | bias | max |err| | coverage | Spearman | limit | pass |
|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 13 | 0.031172 | -0.019813 | 0.139719 | 1.0 | 0.3791 | 0.07500000000000001 | False |
| adaptation_rate_percent | 13 | 8.347715 | -8.347715 | 65.5172 | 0.9231 | 0.5967 | 10.0 | True |
| skin_excess_degree_hours_avoided | 15 | 11.449473 | 11.449473 | 23.9638 | 1.0 | 0.9786 | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.285491 | [0.203, 0.378] | 0.3027 | -0.017209 | True |
| dubai | adaptation_rate_percent | 82.4034 | [65.236, 95.708] | 88.6792 | -6.2758 | True |
| dubai | skin_excess_degree_hours_avoided | 204.7721 | [123.022, 812.790] | 186.7602 | 18.0119 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.322443 | [0.241, 0.395] | 0.3101 | 0.012343 | True |
| guangzhou | adaptation_rate_percent | 92.3077 | [78.322, 92.308] | 92.3077 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 171.3118 | [97.770, 591.805] | 153.811 | 17.5008 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | adaptation_rate_percent | None | — | None | None | atlas in-domain share below the minimum |
| lhasa | skin_excess_degree_hours_avoided | 46.3836 | [-2.163, 292.656] | 43.8857 | None | atlas in-domain share below the minimum |
| singapore | annual_mean_skin_cooling_c | 0.334032 | [0.246, 0.422] | 0.3432 | -0.009168 | True |
| singapore | adaptation_rate_percent | 100.0 | [63.158, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 243.2484 | [123.063, 802.978] | 238.9077 | 4.3407 | True |
| delhi | annual_mean_skin_cooling_c | 0.308042 | [0.220, 0.410] | 0.3132 | -0.005158 | True |
| delhi | adaptation_rate_percent | 95.3271 | [71.495, 95.327] | 95.3271 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 190.3058 | [103.076, 759.616] | 176.8791 | 13.4267 | True |
| riyadh | annual_mean_skin_cooling_c | 0.203133 | [0.080, 0.305] | 0.2452 | -0.042067 | True |
| riyadh | adaptation_rate_percent | 57.0093 | [28.505, 71.028] | 71.028 | -14.0187 | True |
| riyadh | skin_excess_degree_hours_avoided | 142.5499 | [37.419, 545.671] | 138.5936 | 3.9563 | True |
| cairo | annual_mean_skin_cooling_c | 0.26521 | [0.170, 0.358] | 0.3102 | -0.04499 | True |
| cairo | adaptation_rate_percent | 82.0809 | [46.821, 82.081] | 82.0809 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 161.7906 | [71.200, 587.871] | 147.7668 | 14.0238 | True |
| lagos | annual_mean_skin_cooling_c | 0.315471 | [0.245, 0.385] | 0.3136 | 0.001871 | True |
| lagos | adaptation_rate_percent | 74.6835 | [74.683, 100.000] | 74.6835 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 235.3515 | [148.735, 809.337] | 219.3032 | 16.0483 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 92.1068 | [23.226, 479.263] | 79.4751 | 12.6317 | True |
| phoenix | annual_mean_skin_cooling_c | 0.282477 | [0.203, 0.365] | 0.2768 | 0.005677 | True |
| phoenix | adaptation_rate_percent | 77.5956 | [61.202, 83.607] | 83.6066 | -6.011 | True |
| phoenix | skin_excess_degree_hours_avoided | 139.3889 | [61.398, 701.172] | 138.3488 | 1.0401 | True |
| houston | annual_mean_skin_cooling_c | 0.337483 | [0.272, 0.375] | 0.3184 | 0.019083 | True |
| houston | adaptation_rate_percent | 83.7398 | [83.740, 91.870] | 100.0 | -16.2602 | True |
| houston | skin_excess_degree_hours_avoided | 156.4351 | [73.866, 664.108] | 147.995 | 8.4401 | True |
| mexico-city | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| mexico-city | skin_excess_degree_hours_avoided | 92.5363 | [27.553, 663.145] | 68.5725 | 23.9638 | True |
| manaus | annual_mean_skin_cooling_c | 0.363153 | [0.296, 0.406] | 0.3368 | 0.026353 | True |
| manaus | adaptation_rate_percent | 100.0 | [95.556, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 252.8144 | [159.010, 971.332] | 232.7614 | 20.053 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.205381 | [0.138, 0.378] | 0.3451 | -0.139719 | True |
| sao-paulo | adaptation_rate_percent | 34.4828 | [0.000, 100.000] | 100.0 | -65.5172 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 117.8687 | [38.154, 482.218] | 116.4403 | 1.4284 | True |
| darwin | annual_mean_skin_cooling_c | 0.312209 | [0.229, 0.377] | 0.3037 | 0.008509 | True |
| darwin | adaptation_rate_percent | 85.6643 | [67.832, 92.657] | 86.1017 | -0.4374 | True |
| darwin | skin_excess_degree_hours_avoided | 222.1933 | [112.923, 961.810] | 213.6145 | 8.5788 | True |
| sydney | annual_mean_skin_cooling_c | 0.295309 | [0.210, 0.404] | 0.3684 | -0.073091 | True |
| sydney | adaptation_rate_percent | 100.0 | [50.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 91.421 | [23.480, 390.758] | 83.1233 | 8.2977 | True |

