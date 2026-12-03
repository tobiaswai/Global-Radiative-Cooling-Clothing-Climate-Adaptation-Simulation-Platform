# Atlas verification – Conventional-like optics

Atlas `840f6aaa-b76d-4b03-9ff0-a77df21f8d36`, batch `d797f4fc-dda5-46d8-8db9-fa1a43109cc5` (completed). Verdict: **PASSED**

| metric | n | MAE | bias | max abs error | coverage | Spearman | physics spread | rank gated | limit | pass |
|---|---|---|---|---|---|---|---|---|---|---|
| annual_mean_skin_cooling_c | 14 | 0.025762 | -0.017026 | 0.049704 | 1.0 | 0.9077 | 0.065318 | False | 0.07500000000000001 | True |
| adaptation_rate_percent | 14 | 7.478771 | -3.737271 | 26.1905 | 0.7857 | 0.5679 | 25.070401 | None | 10.0 | True |
| skin_excess_degree_hours_avoided | 16 | 19.962931 | -19.962931 | 34.4311 | 1.0 | 0.9529 | 58.739612 | None | None | None |

| city | metric | atlas | interval | physics | error | compared |
|---|---|---|---|---|---|---|
| dubai | annual_mean_skin_cooling_c | 0.255313 | [0.193, 0.329] | 0.2704 | -0.015087 | True |
| dubai | adaptation_rate_percent | 81.3084 | [71.495, 85.981] | 87.1795 | -5.8711 | True |
| dubai | skin_excess_degree_hours_avoided | 126.7213 | [78.437, 787.019] | 154.1109 | -27.3896 | True |
| guangzhou | annual_mean_skin_cooling_c | 0.278796 | [0.221, 0.370] | 0.3285 | -0.049704 | True |
| guangzhou | adaptation_rate_percent | 81.4815 | [62.963, 100.000] | 100.0 | -18.5185 | True |
| guangzhou | skin_excess_degree_hours_avoided | 127.3815 | [72.365, 586.960] | 145.6384 | -18.2569 | True |
| lhasa | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| lhasa | skin_excess_degree_hours_avoided | 38.684 | [1.236, 226.064] | 46.3137 | -7.6297 | True |
| singapore | annual_mean_skin_cooling_c | 0.311228 | [0.296, 0.380] | 0.3387 | -0.027472 | True |
| singapore | adaptation_rate_percent | 100.0 | [90.984, 100.000] | 100.0 | 0.0 | True |
| singapore | skin_excess_degree_hours_avoided | 226.9135 | [184.987, 944.495] | 245.6931 | -18.7796 | True |
| delhi | annual_mean_skin_cooling_c | 0.276195 | [0.204, 0.354] | 0.2981 | -0.021905 | True |
| delhi | adaptation_rate_percent | 84.456 | [68.394, 94.819] | 85.2941 | -0.8381 | True |
| delhi | skin_excess_degree_hours_avoided | 137.7151 | [78.820, 727.206] | 161.1005 | -23.3854 | True |
| riyadh | annual_mean_skin_cooling_c | 0.228134 | [0.071, 0.300] | 0.269 | -0.040866 | True |
| riyadh | adaptation_rate_percent | 73.1959 | [15.979, 73.196] | 78.3505 | -5.1546 | True |
| riyadh | skin_excess_degree_hours_avoided | 106.2443 | [32.781, 575.441] | 140.6754 | -34.4311 | True |
| cairo | annual_mean_skin_cooling_c | 0.289587 | [0.205, 0.334] | 0.2785 | 0.011087 | True |
| cairo | adaptation_rate_percent | 72.6776 | [72.678, 83.607] | 79.2746 | -6.597 | True |
| cairo | skin_excess_degree_hours_avoided | 134.6654 | [87.226, 668.457] | 144.6731 | -10.0077 | True |
| lagos | annual_mean_skin_cooling_c | 0.326261 | [0.293, 0.401] | 0.3537 | -0.027439 | True |
| lagos | adaptation_rate_percent | 100.0 | [100.000, 100.000] | 100.0 | 0.0 | True |
| lagos | skin_excess_degree_hours_avoided | 219.3078 | [163.015, 871.034] | 240.6254 | -21.3176 | True |
| nairobi | annual_mean_skin_cooling_c | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | adaptation_rate_percent | None | — | None | None | no atlas value (no eligible in-domain day, or target not modelled) |
| nairobi | skin_excess_degree_hours_avoided | 76.5051 | [27.174, 406.636] | 82.5556 | -6.0505 | True |
| phoenix | annual_mean_skin_cooling_c | 0.255809 | [0.168, 0.320] | 0.2722 | -0.016391 | True |
| phoenix | adaptation_rate_percent | 80.5195 | [53.896, 80.519] | 83.6957 | -3.1762 | True |
| phoenix | skin_excess_degree_hours_avoided | 116.2246 | [70.502, 608.938] | 136.4602 | -20.2356 | True |
| houston | annual_mean_skin_cooling_c | 0.302249 | [0.251, 0.370] | 0.3216 | -0.019351 | True |
| houston | adaptation_rate_percent | 91.0714 | [82.143, 100.000] | 100.0 | -8.9286 | True |
| houston | skin_excess_degree_hours_avoided | 126.0872 | [69.597, 593.797] | 155.4242 | -29.337 | True |
| mexico-city | annual_mean_skin_cooling_c | 0.126717 | [0.043, 0.201] | 0.0828 | 0.043917 | True |
| mexico-city | adaptation_rate_percent | 0.0 | [0.000, 100.000] | 0.0 | 0.0 | True |
| mexico-city | skin_excess_degree_hours_avoided | 64.2924 | [25.757, 588.373] | 70.625 | -6.3326 | True |
| manaus | annual_mean_skin_cooling_c | 0.30858 | [0.283, 0.378] | 0.3336 | -0.02502 | True |
| manaus | adaptation_rate_percent | 100.0 | [94.505, 100.000] | 100.0 | 0.0 | True |
| manaus | skin_excess_degree_hours_avoided | 203.9098 | [157.181, 933.563] | 227.7673 | -23.8575 | True |
| sao-paulo | annual_mean_skin_cooling_c | 0.327398 | [0.257, 0.391] | 0.3559 | -0.028502 | True |
| sao-paulo | adaptation_rate_percent | 80.7692 | [80.769, 100.000] | 100.0 | -19.2308 | True |
| sao-paulo | skin_excess_degree_hours_avoided | 112.5368 | [67.323, 600.695] | 129.0811 | -16.5443 | True |
| darwin | annual_mean_skin_cooling_c | 0.28062 | [0.201, 0.355] | 0.3084 | -0.02778 | True |
| darwin | adaptation_rate_percent | 79.9342 | [66.118, 93.421] | 90.1316 | -10.1974 | True |
| darwin | skin_excess_degree_hours_avoided | 187.0526 | [118.202, 921.984] | 221.0785 | -34.0259 | True |
| sydney | annual_mean_skin_cooling_c | 0.289052 | [0.166, 0.360] | 0.2829 | 0.006152 | True |
| sydney | adaptation_rate_percent | 100.0 | [47.619, 100.000] | 73.8095 | 26.1905 | True |
| sydney | skin_excess_degree_hours_avoided | 63.2015 | [23.726, 356.239] | 85.0274 | -21.8259 | True |

- city rank agreement of annual_mean_skin_cooling_c is reported, not gated: physics spread across cities 0.065 °C < 2 x MAE limit 0.075 (ADR 0019)
