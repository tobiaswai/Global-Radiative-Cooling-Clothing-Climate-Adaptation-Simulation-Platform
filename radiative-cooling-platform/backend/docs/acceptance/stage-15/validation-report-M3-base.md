# Surrogate validation report – S15-M3-anchored-base

- Model: `96363618-e6df-416d-a67e-70d18c471124`  Dataset: `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- Rows: 400000; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Verdict: **REJECTED**

## Acceptance checks

| split | target | MAE | threshold | coverage | minimum | passed |
|---|---|---|---|---|---|---|
| leave_one_city | mean_skin_cooling_c | 0.1066 | 0.05 | 0.855 | 0.75 | NO |
| leave_one_city | mean_core_cooling_c | 0.0216 | 0.03 | 0.842 | 0.75 | yes |
| leave_one_city | skin_excess_degree_hours | 0.0792 | 0.1 | 0.885 | 0.75 | yes |
| leave_one_city | peak_core_temperature_c | 0.0501 | 0.05 | 0.833 | 0.75 | NO |
| leave_one_season | mean_skin_cooling_c | 0.0775 | 0.05 | 0.832 | 0.75 | NO |
| leave_one_season | mean_core_cooling_c | 0.0208 | 0.03 | 0.877 | 0.75 | yes |
| leave_one_season | skin_excess_degree_hours | 0.0781 | 0.1 | 0.893 | 0.75 | yes |
| leave_one_season | peak_core_temperature_c | 0.0487 | 0.05 | 0.870 | 0.75 | yes |

## grouped_kfold (5 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0629 | 0.1127 | 0.9849 | 0.852 | 0.2696 |
| mean_core_cooling_c | 400000 | 0.0193 | 0.0275 | 0.9938 | 0.888 | 0.0867 |
| skin_excess_degree_hours | 400000 | 0.0709 | 0.0954 | 0.9974 | 0.892 | 1.0513 |
| peak_core_temperature_c | 400000 | 0.0450 | 0.0676 | 0.9959 | 0.883 | 0.1927 |

## leave_one_city (16 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.1066 | 0.3668 | 0.8405 | 0.855 | 0.2918 |
| mean_core_cooling_c | 400000 | 0.0216 | 0.0312 | 0.9920 | 0.842 | 0.0864 |
| skin_excess_degree_hours | 400000 | 0.0792 | 0.1074 | 0.9967 | 0.885 | 1.0495 |
| peak_core_temperature_c | 400000 | 0.0501 | 0.0771 | 0.9947 | 0.833 | 0.1873 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| cairo | 0.0520 | 0.0206 | 0.0717 | 0.0459 |
| darwin | 0.0503 | 0.0277 | 0.0874 | 0.0677 |
| delhi | 0.0563 | 0.0251 | 0.0872 | 0.0570 |
| dubai | 0.0538 | 0.0296 | 0.1005 | 0.0643 |
| guangzhou | 0.0797 | 0.0189 | 0.0691 | 0.0420 |
| houston | 0.0717 | 0.0194 | 0.0762 | 0.0444 |
| lagos | 0.0444 | 0.0273 | 0.0865 | 0.0689 |
| lhasa | 0.8191 | 0.0161 | 0.0653 | 0.0232 |
| manaus | 0.0439 | 0.0254 | 0.0723 | 0.0680 |
| mexico-city | 0.0523 | 0.0151 | 0.0888 | 0.0328 |
| nairobi | 0.0565 | 0.0118 | 0.0660 | 0.0211 |
| phoenix | 0.0912 | 0.0226 | 0.0830 | 0.0526 |
| riyadh | 0.0714 | 0.0258 | 0.0910 | 0.0708 |
| sao-paulo | 0.0563 | 0.0206 | 0.0823 | 0.0480 |
| singapore | 0.0372 | 0.0229 | 0.0677 | 0.0620 |
| sydney | 0.0670 | 0.0161 | 0.0724 | 0.0337 |

## leave_one_season (4 folds)

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 400000 | 0.0775 | 0.1747 | 0.9638 | 0.832 | 0.2807 |
| mean_core_cooling_c | 400000 | 0.0208 | 0.0300 | 0.9927 | 0.877 | 0.0916 |
| skin_excess_degree_hours | 400000 | 0.0781 | 0.1064 | 0.9967 | 0.893 | 0.9557 |
| peak_core_temperature_c | 400000 | 0.0487 | 0.0742 | 0.9950 | 0.870 | 0.2003 |

| held-out group | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|
| DJF | 0.1399 | 0.0166 | 0.0765 | 0.0340 |
| JJA | 0.0509 | 0.0257 | 0.0817 | 0.0611 |
| MAM | 0.0634 | 0.0211 | 0.0844 | 0.0501 |
| SON | 0.0556 | 0.0199 | 0.0698 | 0.0496 |

## Cost

- Surrogate: 81.0 µs per material (all targets)
- Physics: 0.0736 s per simulation
- Speed-up: ~909x
- Training time: 6930.2 s; scikit-learn 1.9.1
