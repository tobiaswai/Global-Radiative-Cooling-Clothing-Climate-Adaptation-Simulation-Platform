# Surrogate validation report – S15-M3-anchored-physics_informed

- Model: `b8507ebe-f05b-4ede-8c19-2c063780947c`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Rows: 400000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Verdict: **REJECTED**

## Acceptance checks

| split | target | MAE | threshold | coverage | minimum | passed |
|---|---|---|---|---|---|---|
| leave_one_city | mean_skin_cooling_c | 0.1034 | 0.05 | 0.854 | 0.75 | NO |
| leave_one_city | mean_core_cooling_c | 0.0221 | 0.03 | 0.844 | 0.75 | yes |
| leave_one_city | skin_excess_degree_hours | 0.0803 | 0.1 | 0.879 | 0.75 | yes |
| leave_one_city | peak_core_temperature_c | 0.0508 | 0.05 | 0.834 | 0.75 | NO |
| leave_one_season | mean_skin_cooling_c | 0.0746 | 0.05 | 0.833 | 0.75 | NO |
| leave_one_season | mean_core_cooling_c | 0.0216 | 0.03 | 0.875 | 0.75 | yes |
| leave_one_season | skin_excess_degree_hours | 0.0775 | 0.1 | 0.883 | 0.75 | yes |
| leave_one_season | peak_core_temperature_c | 0.0487 | 0.05 | 0.874 | 0.75 | yes |

## grouped_kfold (5 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0619 | 0.1111 | 0.9854 | 0.857 | 0.2623 |
| mean_core_cooling_c | 400000 | 0.0197 | 0.0279 | 0.9936 | 0.888 | 0.0880 |
| skin_excess_degree_hours | 400000 | 0.0717 | 0.0965 | 0.9973 | 0.874 | 0.9074 |
| peak_core_temperature_c | 400000 | 0.0452 | 0.0683 | 0.9958 | 0.884 | 0.1916 |

## leave_one_city (16 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.1034 | 0.3584 | 0.8477 | 0.854 | 0.2788 |
| mean_core_cooling_c | 400000 | 0.0221 | 0.0320 | 0.9916 | 0.844 | 0.0887 |
| skin_excess_degree_hours | 400000 | 0.0803 | 0.1099 | 0.9965 | 0.879 | 1.0515 |
| peak_core_temperature_c | 400000 | 0.0508 | 0.0773 | 0.9946 | 0.834 | 0.1910 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| cairo | 0.0497 | 0.0209 | 0.0721 | 0.0478 |
| darwin | 0.0493 | 0.0291 | 0.0888 | 0.0695 |
| delhi | 0.0555 | 0.0260 | 0.0856 | 0.0585 |
| dubai | 0.0564 | 0.0311 | 0.1047 | 0.0657 |
| guangzhou | 0.0802 | 0.0187 | 0.0697 | 0.0420 |
| houston | 0.0632 | 0.0199 | 0.0736 | 0.0440 |
| lagos | 0.0445 | 0.0276 | 0.0829 | 0.0670 |
| lhasa | 0.8025 | 0.0177 | 0.0823 | 0.0285 |
| manaus | 0.0423 | 0.0264 | 0.0792 | 0.0658 |
| mexico-city | 0.0501 | 0.0153 | 0.0831 | 0.0347 |
| nairobi | 0.0509 | 0.0115 | 0.0633 | 0.0211 |
| phoenix | 0.0835 | 0.0233 | 0.0880 | 0.0529 |
| riyadh | 0.0712 | 0.0263 | 0.0933 | 0.0715 |
| sao-paulo | 0.0526 | 0.0208 | 0.0806 | 0.0492 |
| singapore | 0.0378 | 0.0236 | 0.0671 | 0.0609 |
| sydney | 0.0619 | 0.0161 | 0.0702 | 0.0335 |

## leave_one_season (4 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0746 | 0.1648 | 0.9678 | 0.833 | 0.2768 |
| mean_core_cooling_c | 400000 | 0.0216 | 0.0310 | 0.9921 | 0.875 | 0.0925 |
| skin_excess_degree_hours | 400000 | 0.0775 | 0.1050 | 0.9968 | 0.883 | 0.9401 |
| peak_core_temperature_c | 400000 | 0.0487 | 0.0742 | 0.9950 | 0.874 | 0.2040 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| DJF | 0.1292 | 0.0167 | 0.0720 | 0.0345 |
| JJA | 0.0523 | 0.0267 | 0.0842 | 0.0617 |
| MAM | 0.0607 | 0.0219 | 0.0837 | 0.0489 |
| SON | 0.0562 | 0.0210 | 0.0701 | 0.0495 |

## Cost

- Surrogate: 47.7 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~1,543x
- Training time: 7064.9 s; scikit-learn 1.9.1
