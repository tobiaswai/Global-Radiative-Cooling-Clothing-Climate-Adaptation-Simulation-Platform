# Atlas verification – RC base

Atlas `4b140b92-4ccc-4e7a-819a-0db6e4e90d26`, batch `e7dee29f-2d38-46dc-85fe-0356b3437937` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.033629 | 0.033225 | 0.130322 | 0.9286 | 0.978 | 0.19843 | True | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 0.0 | 0.0 | 0.0 | 1.0 | None | 0.0 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 15.346406 | 9.441331 | 40.5537 | 0.6875 | 0.9882 | 206.422907 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 1.39481 | [1.340, 1.432] | 1.3843 | 0.01051 | True |
| dubai | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| dubai | skin_excess_degree_hours_avoided | 866.4586 | [840.770, 899.043] | 873.3961 | -6.9375 | True |
| guangzhou | annual_mean_skin_cooling_c | 1.277787 | [1.220, 1.292] | 1.2329 | 0.044887 | True |
| guangzhou | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| guangzhou | skin_excess_degree_hours_avoided | 558.9734 | [541.143, 578.996] | 549.8247 | 9.1487 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 270.3029 | [258.857, 272.942] | 229.7492 | 40.5537 | True |
| singapore | annual_mean_skin_cooling_c | 1.440074 | [1.380, 1.448] | 1.4167 | 0.023374 | True |
| singapore | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 926.9352 | [904.501, 958.056] | 916.4132 | 10.522 | True |
| delhi | annual_mean_skin_cooling_c | 1.244264 | [1.184, 1.270] | 1.2165 | 0.027764 | True |
| delhi | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| delhi | skin_excess_degree_hours_avoided | 734.5383 | [713.049, 754.416] | 745.452 | -10.9137 | True |
| riyadh | annual_mean_skin_cooling_c | 1.017749 | [0.925, 1.038] | 0.9639 | 0.053849 | True |
| riyadh | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| riyadh | skin_excess_degree_hours_avoided | 609.8455 | [583.312, 626.144] | 602.6584 | 7.1871 | True |
| cairo | annual_mean_skin_cooling_c | 1.332046 | [1.262, 1.363] | 1.3161 | 0.015946 | True |
| cairo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| cairo | skin_excess_degree_hours_avoided | 663.9586 | [645.107, 687.559] | 663.893 | 0.0656 | True |
| lagos | annual_mean_skin_cooling_c | 1.509635 | [1.438, 1.525] | 1.488 | 0.021635 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 851.9393 | [827.581, 879.808] | 841.2419 | 10.6974 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 490.5429 | [471.398, 513.186] | 496.2617 | -5.7188 | True |
| phoenix | annual_mean_skin_cooling_c | 1.304676 | [1.223, 1.345] | 1.3075 | -0.002824 | True |
| phoenix | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| phoenix | skin_excess_degree_hours_avoided | 644.756 | [617.013, 660.036] | 665.6257 | -20.8697 | True |
| houston | annual_mean_skin_cooling_c | 1.58084 | [1.505, 1.604] | 1.5616 | 0.01924 | True |
| houston | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| houston | skin_excess_degree_hours_avoided | 569.7686 | [552.368, 586.897] | 531.1961 | 38.5725 | True |
| mexico-city | annual_mean_skin_cooling_c | 1.064622 | [0.939, 1.065] | 0.9343 | 0.130322 | True |
| mexico-city | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 656.7708 | [629.021, 678.384] | 659.5717 | -2.8009 | True |
| manaus | annual_mean_skin_cooling_c | 1.551871 | [1.495, 1.581] | 1.5488 | 0.003071 | True |
| manaus | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 1012.2792 | [990.903, 1049.828] | 984.8899 | 27.3893 | True |
| sao-paulo | annual_mean_skin_cooling_c | 1.058291 | [0.977, 1.076] | 1.0076 | 0.050691 | True |
| sao-paulo | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 544.5045 | [525.447, 561.058] | 525.493 | 19.0115 | True |
| darwin | annual_mean_skin_cooling_c | 1.437074 | [1.356, 1.460] | 1.4254 | 0.011674 | True |
| darwin | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| darwin | skin_excess_degree_hours_avoided | 972.1701 | [940.854, 1000.607] | 949.768 | 22.4021 | True |
| sydney | annual_mean_skin_cooling_c | 1.268312 | [1.183, 1.278] | 1.2133 | 0.055012 | True |
| sydney | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| sydney | skin_excess_degree_hours_avoided | 391.8339 | [380.283, 403.238] | 379.0819 | 12.752 | True |

