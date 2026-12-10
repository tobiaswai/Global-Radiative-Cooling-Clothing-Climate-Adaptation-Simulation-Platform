# Surrogate model evidence (generated from the database)

## S13-M1 (`e9a245a1-e53a-4bc3-bb7e-ee6f9fc8e1ca`)

- accepted `False`, accepted_uses `[]`, bundle format `None`, model_version `0.11.0`, dataset `8c1eb022-8f22-43a9-872f-4c8f9a6810e7`
- feature_set `None`, target_mode `None`, acceptance_basis `None`, report passed `False`
- conformal_margins `None`
- training_seconds `7662.062`, physics s/simulation `0.069695`, prediction µs/row `45.894`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1117 | 0.05 | 0.850 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0382 | 0.03 | 0.855 | - | - | - | False |
| leave_one_city | - | skin_excess_degree_hours | all | 0.1840 | 0.1 | 0.786 | - | - | - | False |
| leave_one_city | - | peak_core_temperature_c | all | 0.1144 | 0.05 | 0.829 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0956 | 0.05 | 0.851 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0367 | 0.03 | 0.884 | - | - | - | False |
| leave_one_season | - | skin_excess_degree_hours | all | 0.1670 | 0.1 | 0.785 | - | - | - | False |
| leave_one_season | - | peak_core_temperature_c | all | 0.1024 | 0.05 | 0.858 | - | - | - | False |

## S14-M2-base (`074c8bff-42a4-499a-9d40-87335c7e80b0`)

- accepted `False`, accepted_uses `[]`, bundle format `2`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `base`, target_mode `None`, acceptance_basis `None`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.02822, 'mean_skin_cooling_c': 0.030663, 'peak_core_temperature_c': 0.064773, 'skin_excess_degree_hours': 0.00662}`
- training_seconds `5822.628`, physics s/simulation `0.073643`, prediction µs/row `129.186`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1104 | 0.05 | 0.851 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0381 | 0.03 | 0.853 | - | - | - | False |
| leave_one_city | - | skin_excess_degree_hours | all | 0.1838 | 0.1 | 0.813 | - | - | - | False |
| leave_one_city | - | peak_core_temperature_c | all | 0.1128 | 0.05 | 0.822 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0950 | 0.05 | 0.850 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0368 | 0.03 | 0.885 | - | - | - | False |
| leave_one_season | - | skin_excess_degree_hours | all | 0.1676 | 0.1 | 0.763 | - | - | - | False |
| leave_one_season | - | peak_core_temperature_c | all | 0.1026 | 0.05 | 0.861 | - | - | - | False |

## S14-M2-physics_informed (`fa261ec6-7484-4fc0-9307-0c6d8dc30f4d`)

- accepted `False`, accepted_uses `[]`, bundle format `2`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `physics_informed`, target_mode `None`, acceptance_basis `None`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.028984, 'mean_skin_cooling_c': 0.030457, 'peak_core_temperature_c': 0.06397, 'skin_excess_degree_hours': 0.0}`
- training_seconds `5968.544`, physics s/simulation `0.073643`, prediction µs/row `46.63`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1121 | 0.05 | 0.844 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0386 | 0.03 | 0.856 | - | - | - | False |
| leave_one_city | - | skin_excess_degree_hours | all | 0.1815 | 0.1 | 0.842 | - | - | - | False |
| leave_one_city | - | peak_core_temperature_c | all | 0.1142 | 0.05 | 0.828 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0961 | 0.05 | 0.845 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0372 | 0.03 | 0.891 | - | - | - | False |
| leave_one_season | - | skin_excess_degree_hours | all | 0.1648 | 0.1 | 0.830 | - | - | - | False |
| leave_one_season | - | peak_core_temperature_c | all | 0.1012 | 0.05 | 0.861 | - | - | - | False |

## S15-M3-anchored-physics_informed (`b8507ebe-f05b-4ede-8c19-2c063780947c`)

- accepted `False`, accepted_uses `[]`, bundle format `3`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `physics_informed`, target_mode `anchored_residual`, acceptance_basis `None`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.007554, 'mean_skin_cooling_c': 0.013809, 'peak_core_temperature_c': 0.018104, 'skin_excess_degree_hours': 0.008842}`
- training_seconds `7064.904`, physics s/simulation `0.073643`, prediction µs/row `47.719`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1034 | 0.05 | 0.854 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0221 | 0.03 | 0.844 | - | - | - | True |
| leave_one_city | - | skin_excess_degree_hours | all | 0.0803 | 0.1 | 0.879 | - | - | - | True |
| leave_one_city | - | peak_core_temperature_c | all | 0.0508 | 0.05 | 0.834 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0746 | 0.05 | 0.833 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0216 | 0.03 | 0.875 | - | - | - | True |
| leave_one_season | - | skin_excess_degree_hours | all | 0.0775 | 0.1 | 0.883 | - | - | - | True |
| leave_one_season | - | peak_core_temperature_c | all | 0.0487 | 0.05 | 0.874 | - | - | - | True |

## S15-M3-anchored-base (`96363618-e6df-416d-a67e-70d18c471124`)

- accepted `False`, accepted_uses `[]`, bundle format `3`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `base`, target_mode `anchored_residual`, acceptance_basis `None`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.007952, 'mean_skin_cooling_c': 0.014668, 'peak_core_temperature_c': 0.014881, 'skin_excess_degree_hours': 0.010062}`
- training_seconds `6930.198`, physics s/simulation `0.073643`, prediction µs/row `81.041`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | - | mean_skin_cooling_c | all | 0.1066 | 0.05 | 0.855 | - | - | - | False |
| leave_one_city | - | mean_core_cooling_c | all | 0.0216 | 0.03 | 0.842 | - | - | - | True |
| leave_one_city | - | skin_excess_degree_hours | all | 0.0792 | 0.1 | 0.885 | - | - | - | True |
| leave_one_city | - | peak_core_temperature_c | all | 0.0501 | 0.05 | 0.833 | - | - | - | False |
| leave_one_season | - | mean_skin_cooling_c | all | 0.0775 | 0.05 | 0.832 | - | - | - | False |
| leave_one_season | - | mean_core_cooling_c | all | 0.0208 | 0.03 | 0.877 | - | - | - | True |
| leave_one_season | - | skin_excess_degree_hours | all | 0.0781 | 0.1 | 0.893 | - | - | - | True |
| leave_one_season | - | peak_core_temperature_c | all | 0.0487 | 0.05 | 0.870 | - | - | - | True |

## S16-M4-anchored-base (`a98e5b18-38fe-42bc-a9ac-419870089a91`)

- accepted `False`, accepted_uses `['ranking']`, bundle format `4`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `base`, target_mode `anchored_residual`, acceptance_basis `in_domain`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.007952, 'mean_skin_cooling_c': 0.014668, 'peak_core_temperature_c': 0.014881, 'skin_excess_degree_hours': 0.010062}`
- training_seconds `6994.849`, physics s/simulation `0.073643`, prediction µs/row `85.398`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | prediction | mean_skin_cooling_c | in_domain | 0.0576 | 0.05 | 0.883 | 0.924 | - | - | False |
| leave_one_city | ranking | mean_skin_cooling_c | in_domain | - | - | 0.883 | 0.924 | 0.995 | 0.0141 | True |
| leave_one_city | prediction | mean_core_cooling_c | in_domain | 0.0209 | 0.03 | 0.853 | 0.924 | - | - | True |
| leave_one_city | ranking | mean_core_cooling_c | in_domain | - | - | 0.853 | 0.924 | 0.995 | 0.0083 | True |
| leave_one_city | prediction | skin_excess_degree_hours | in_domain | 0.0782 | 0.1 | 0.884 | 0.924 | - | - | True |
| leave_one_city | ranking | skin_excess_degree_hours | in_domain | - | - | 0.884 | 0.924 | 0.994 | 0.0101 | True |
| leave_one_city | prediction | peak_core_temperature_c | in_domain | 0.0498 | 0.05 | 0.836 | 0.924 | - | - | True |
| leave_one_city | ranking | peak_core_temperature_c | in_domain | - | - | 0.836 | 0.924 | 0.991 | 0.0160 | True |
| leave_one_season | prediction | mean_skin_cooling_c | in_domain | 0.0580 | 0.05 | 0.847 | 0.914 | - | - | False |
| leave_one_season | ranking | mean_skin_cooling_c | in_domain | - | - | 0.847 | 0.914 | 0.995 | 0.0133 | True |
| leave_one_season | prediction | mean_core_cooling_c | in_domain | 0.0203 | 0.03 | 0.883 | 0.914 | - | - | True |
| leave_one_season | ranking | mean_core_cooling_c | in_domain | - | - | 0.883 | 0.914 | 0.994 | 0.0085 | True |
| leave_one_season | prediction | skin_excess_degree_hours | in_domain | 0.0773 | 0.1 | 0.891 | 0.914 | - | - | True |
| leave_one_season | ranking | skin_excess_degree_hours | in_domain | - | - | 0.891 | 0.914 | 0.994 | 0.0105 | True |
| leave_one_season | prediction | peak_core_temperature_c | in_domain | 0.0477 | 0.05 | 0.874 | 0.914 | - | - | True |
| leave_one_season | ranking | peak_core_temperature_c | in_domain | - | - | 0.874 | 0.914 | 0.990 | 0.0174 | True |

## S16-M4-anchored-physics_informed (`b523cd56-68d9-4bc4-b2ba-94a286d9d942`)

- accepted `False`, accepted_uses `['ranking']`, bundle format `4`, model_version `0.11.0`, dataset `b9046f14-8789-4fa7-bc4a-b2da3402fb89`
- feature_set `physics_informed`, target_mode `anchored_residual`, acceptance_basis `in_domain`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.007554, 'mean_skin_cooling_c': 0.013809, 'peak_core_temperature_c': 0.018104, 'skin_excess_degree_hours': 0.008842}`
- training_seconds `7079.651`, physics s/simulation `0.073643`, prediction µs/row `44.405`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | prediction | mean_skin_cooling_c | in_domain | 0.0550 | 0.05 | 0.882 | 0.924 | - | - | False |
| leave_one_city | ranking | mean_skin_cooling_c | in_domain | - | - | 0.882 | 0.924 | 0.995 | 0.0115 | True |
| leave_one_city | prediction | mean_core_cooling_c | in_domain | 0.0214 | 0.03 | 0.856 | 0.924 | - | - | True |
| leave_one_city | ranking | mean_core_cooling_c | in_domain | - | - | 0.856 | 0.924 | 0.994 | 0.0091 | True |
| leave_one_city | prediction | skin_excess_degree_hours | in_domain | 0.0779 | 0.1 | 0.878 | 0.924 | - | - | True |
| leave_one_city | ranking | skin_excess_degree_hours | in_domain | - | - | 0.878 | 0.924 | 0.994 | 0.0116 | True |
| leave_one_city | prediction | peak_core_temperature_c | in_domain | 0.0502 | 0.05 | 0.839 | 0.924 | - | - | False |
| leave_one_city | ranking | peak_core_temperature_c | in_domain | - | - | 0.839 | 0.924 | 0.990 | 0.0175 | True |
| leave_one_season | prediction | mean_skin_cooling_c | in_domain | 0.0572 | 0.05 | 0.847 | 0.914 | - | - | False |
| leave_one_season | ranking | mean_skin_cooling_c | in_domain | - | - | 0.847 | 0.914 | 0.995 | 0.0135 | True |
| leave_one_season | prediction | mean_core_cooling_c | in_domain | 0.0209 | 0.03 | 0.882 | 0.914 | - | - | True |
| leave_one_season | ranking | mean_core_cooling_c | in_domain | - | - | 0.882 | 0.914 | 0.994 | 0.0092 | True |
| leave_one_season | prediction | skin_excess_degree_hours | in_domain | 0.0767 | 0.1 | 0.883 | 0.914 | - | - | True |
| leave_one_season | ranking | skin_excess_degree_hours | in_domain | - | - | 0.883 | 0.914 | 0.994 | 0.0105 | True |
| leave_one_season | prediction | peak_core_temperature_c | in_domain | 0.0478 | 0.05 | 0.878 | 0.914 | - | - | True |
| leave_one_season | ranking | peak_core_temperature_c | in_domain | - | - | 0.878 | 0.914 | 0.990 | 0.0163 | True |

## S19-M5-anchored-base (`0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`)

- accepted `False`, accepted_uses `['ranking']`, bundle format `4`, model_version `0.11.0`, dataset `11ded729-9c53-43b5-8297-f40c4f1e35ef`
- feature_set `base`, target_mode `anchored_residual`, acceptance_basis `in_domain`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.005213, 'mean_skin_cooling_c': 0.015132, 'peak_core_temperature_c': 0.01424, 'skin_excess_degree_hours': 0.003559}`
- training_seconds `7608.066`, physics s/simulation `0.079383`, prediction µs/row `77.935`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | prediction | mean_skin_cooling_c | in_domain | 0.0562 | 0.05 | 0.876 | 0.925 | - | - | False |
| leave_one_city | ranking | mean_skin_cooling_c | in_domain | - | - | 0.876 | 0.925 | 0.995 | 0.0111 | True |
| leave_one_city | prediction | mean_core_cooling_c | in_domain | 0.0199 | 0.03 | 0.846 | 0.925 | - | - | True |
| leave_one_city | ranking | mean_core_cooling_c | in_domain | - | - | 0.846 | 0.925 | 0.995 | 0.0086 | True |
| leave_one_city | prediction | skin_excess_degree_hours | in_domain | 0.0743 | 0.1 | 0.863 | 0.925 | - | - | True |
| leave_one_city | ranking | skin_excess_degree_hours | in_domain | - | - | 0.863 | 0.925 | 0.994 | 0.0093 | True |
| leave_one_city | prediction | peak_core_temperature_c | in_domain | 0.0468 | 0.05 | 0.841 | 0.925 | - | - | True |
| leave_one_city | ranking | peak_core_temperature_c | in_domain | - | - | 0.841 | 0.925 | 0.991 | 0.0135 | True |
| leave_one_season | prediction | mean_skin_cooling_c | in_domain | 0.0569 | 0.05 | 0.853 | 0.927 | - | - | False |
| leave_one_season | ranking | mean_skin_cooling_c | in_domain | - | - | 0.853 | 0.927 | 0.995 | 0.0115 | True |
| leave_one_season | prediction | mean_core_cooling_c | in_domain | 0.0198 | 0.03 | 0.876 | 0.927 | - | - | True |
| leave_one_season | ranking | mean_core_cooling_c | in_domain | - | - | 0.876 | 0.927 | 0.995 | 0.0088 | True |
| leave_one_season | prediction | skin_excess_degree_hours | in_domain | 0.0730 | 0.1 | 0.876 | 0.927 | - | - | True |
| leave_one_season | ranking | skin_excess_degree_hours | in_domain | - | - | 0.876 | 0.927 | 0.995 | 0.0100 | True |
| leave_one_season | prediction | peak_core_temperature_c | in_domain | 0.0455 | 0.05 | 0.880 | 0.927 | - | - | True |
| leave_one_season | ranking | peak_core_temperature_c | in_domain | - | - | 0.880 | 0.927 | 0.991 | 0.0140 | True |
| leave_one_year | prediction | mean_skin_cooling_c | in_domain | 0.0598 | 0.05 | 0.857 | 0.963 | - | - | False |
| leave_one_year | ranking | mean_skin_cooling_c | in_domain | - | - | 0.857 | 0.963 | 0.995 | 0.0102 | True |
| leave_one_year | prediction | mean_core_cooling_c | in_domain | 0.0192 | 0.03 | 0.880 | 0.963 | - | - | True |
| leave_one_year | ranking | mean_core_cooling_c | in_domain | - | - | 0.880 | 0.963 | 0.995 | 0.0085 | True |
| leave_one_year | prediction | skin_excess_degree_hours | in_domain | 0.0692 | 0.1 | 0.884 | 0.963 | - | - | True |
| leave_one_year | ranking | skin_excess_degree_hours | in_domain | - | - | 0.884 | 0.963 | 0.995 | 0.0082 | True |
| leave_one_year | prediction | peak_core_temperature_c | in_domain | 0.0445 | 0.05 | 0.876 | 0.963 | - | - | True |
| leave_one_year | ranking | peak_core_temperature_c | in_domain | - | - | 0.876 | 0.963 | 0.992 | 0.0137 | True |

## S19-M5-anchored-physics_informed (`f4a625e3-8e03-4649-abad-35a89ceda61d`)

- accepted `False`, accepted_uses `['ranking']`, bundle format `4`, model_version `0.11.0`, dataset `11ded729-9c53-43b5-8297-f40c4f1e35ef`
- feature_set `physics_informed`, target_mode `anchored_residual`, acceptance_basis `in_domain`, report passed `False`
- conformal_margins `{'mean_core_cooling_c': 0.005659, 'mean_skin_cooling_c': 0.013345, 'peak_core_temperature_c': 0.013654, 'skin_excess_degree_hours': 0.005248}`
- training_seconds `7998.293`, physics s/simulation `0.079383`, prediction µs/row `47.304`

| split | use | target | basis | MAE | threshold | coverage | in-domain share | Spearman | regret | passed |
|---|---|---|---|---|---|---|---|---|---|---|
| leave_one_city | prediction | mean_skin_cooling_c | in_domain | 0.0538 | 0.05 | 0.876 | 0.925 | - | - | False |
| leave_one_city | ranking | mean_skin_cooling_c | in_domain | - | - | 0.876 | 0.925 | 0.995 | 0.0098 | True |
| leave_one_city | prediction | mean_core_cooling_c | in_domain | 0.0201 | 0.03 | 0.849 | 0.925 | - | - | True |
| leave_one_city | ranking | mean_core_cooling_c | in_domain | - | - | 0.849 | 0.925 | 0.994 | 0.0084 | True |
| leave_one_city | prediction | skin_excess_degree_hours | in_domain | 0.0734 | 0.1 | 0.862 | 0.925 | - | - | True |
| leave_one_city | ranking | skin_excess_degree_hours | in_domain | - | - | 0.862 | 0.925 | 0.995 | 0.0087 | True |
| leave_one_city | prediction | peak_core_temperature_c | in_domain | 0.0468 | 0.05 | 0.845 | 0.925 | - | - | True |
| leave_one_city | ranking | peak_core_temperature_c | in_domain | - | - | 0.845 | 0.925 | 0.991 | 0.0134 | True |
| leave_one_season | prediction | mean_skin_cooling_c | in_domain | 0.0556 | 0.05 | 0.853 | 0.927 | - | - | False |
| leave_one_season | ranking | mean_skin_cooling_c | in_domain | - | - | 0.853 | 0.927 | 0.995 | 0.0101 | True |
| leave_one_season | prediction | mean_core_cooling_c | in_domain | 0.0202 | 0.03 | 0.872 | 0.927 | - | - | True |
| leave_one_season | ranking | mean_core_cooling_c | in_domain | - | - | 0.872 | 0.927 | 0.994 | 0.0085 | True |
| leave_one_season | prediction | skin_excess_degree_hours | in_domain | 0.0733 | 0.1 | 0.878 | 0.927 | - | - | True |
| leave_one_season | ranking | skin_excess_degree_hours | in_domain | - | - | 0.878 | 0.927 | 0.995 | 0.0075 | True |
| leave_one_season | prediction | peak_core_temperature_c | in_domain | 0.0460 | 0.05 | 0.877 | 0.927 | - | - | True |
| leave_one_season | ranking | peak_core_temperature_c | in_domain | - | - | 0.877 | 0.927 | 0.991 | 0.0129 | True |
| leave_one_year | prediction | mean_skin_cooling_c | in_domain | 0.0575 | 0.05 | 0.856 | 0.963 | - | - | False |
| leave_one_year | ranking | mean_skin_cooling_c | in_domain | - | - | 0.856 | 0.963 | 0.996 | 0.0090 | True |
| leave_one_year | prediction | mean_core_cooling_c | in_domain | 0.0194 | 0.03 | 0.879 | 0.963 | - | - | True |
| leave_one_year | ranking | mean_core_cooling_c | in_domain | - | - | 0.879 | 0.963 | 0.995 | 0.0082 | True |
| leave_one_year | prediction | skin_excess_degree_hours | in_domain | 0.0700 | 0.1 | 0.888 | 0.963 | - | - | True |
| leave_one_year | ranking | skin_excess_degree_hours | in_domain | - | - | 0.888 | 0.963 | 0.995 | 0.0079 | True |
| leave_one_year | prediction | peak_core_temperature_c | in_domain | 0.0446 | 0.05 | 0.883 | 0.963 | - | - | True |
| leave_one_year | ranking | peak_core_temperature_c | in_domain | - | - | 0.883 | 0.963 | 0.992 | 0.0126 | True |
