# Surrogate validation report – S13-M1

- Model: `e9a245a1-e53a-4bc3-bb7e-ee6f9fc8e1ca`  Dataset: `8c1eb022-8f22-43a9-872f-4c8f9a6810e7`
- Rows: 983040; training cities: cairo, darwin, delhi, dubai, guangzhou, houston, lagos, lhasa, manaus, mexico-city, nairobi, phoenix, riyadh, sao-paulo, singapore, sydney
- Weather years: —; temporal validation: not evaluated (single year: every other year is an unvalidated extrapolation, ADR 0019)
- Interval: quantiles 0.1–0.9 (nominal coverage 80%)
- Acceptance basis: `all`; minimum in-domain share 0.5; context radius — (q = 0.95, 0 features)
- Aggregate rule: T_air >= 30.0 C; GHI >= 300.0 W/m² (mode `all`); factor 1 x MAE threshold
- Feature set: `base`; target mode: `absolute`
- Accepted for: **none** (prediction = trusted per-day values; aggregate = trusted Atlas city-year means; ranking = screening and warm start, always followed by physics)
- Verdict (prediction): **REJECTED**

## Acceptance checks

| use | split | target | basis | in-domain share | MAE | limit | coverage | Spearman | top-1 regret | regret limit | passed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| prediction | leave_one_city | mean_skin_cooling_c | all | — | 0.1117 | 0.05 | 0.850 | — | — | — | NO |
| prediction | leave_one_city | mean_core_cooling_c | all | — | 0.0382 | 0.03 | 0.855 | — | — | — | NO |
| prediction | leave_one_city | skin_excess_degree_hours | all | — | 0.1840 | 0.1 | 0.786 | — | — | — | NO |
| prediction | leave_one_city | peak_core_temperature_c | all | — | 0.1144 | 0.05 | 0.829 | — | — | — | NO |
| prediction | leave_one_season | mean_skin_cooling_c | all | — | 0.0956 | 0.05 | 0.851 | — | — | — | NO |
| prediction | leave_one_season | mean_core_cooling_c | all | — | 0.0367 | 0.03 | 0.884 | — | — | — | NO |
| prediction | leave_one_season | skin_excess_degree_hours | all | — | 0.1670 | 0.1 | 0.785 | — | — | — | NO |
| prediction | leave_one_season | peak_core_temperature_c | all | — | 0.1024 | 0.05 | 0.858 | — | — | — | NO |

## grouped_kfold (5 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 983040 | 0.0812 | 0.1405 | 0.9765 | 0.866 | 0.3610 |
| mean_core_cooling_c | 983040 | 0.0329 | 0.0477 | 0.9813 | 0.912 | 0.1588 |
| skin_excess_degree_hours | 983040 | 0.1408 | 0.1942 | 0.9891 | 0.890 | 1.8065 |
| peak_core_temperature_c | 983040 | 0.0848 | 0.1320 | 0.9844 | 0.913 | 0.3869 |

## leave_one_city (16 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 983040 | 0.1117 | 0.3099 | 0.8857 | 0.850 | 0.3625 |
| mean_core_cooling_c | 983040 | 0.0382 | 0.0558 | 0.9745 | 0.855 | 0.1533 |
| skin_excess_degree_hours | 983040 | 0.1840 | 0.2839 | 0.9766 | 0.786 | 1.6196 |
| peak_core_temperature_c | 983040 | 0.1144 | 0.2014 | 0.9637 | 0.829 | 0.3643 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| cairo | — | 0.0748 | 0.0369 | 0.1457 | 0.0856 |
| darwin | — | 0.0655 | 0.0465 | 0.1950 | 0.1503 |
| delhi | — | 0.0738 | 0.0508 | 0.1898 | 0.1238 |
| dubai | — | 0.0815 | 0.0468 | 0.4527 | 0.3219 |
| guangzhou | — | 0.1018 | 0.0338 | 0.1579 | 0.1069 |
| houston | — | 0.0877 | 0.0339 | 0.1549 | 0.0849 |
| lagos | — | 0.0622 | 0.0409 | 0.1548 | 0.1085 |
| lhasa | — | 0.6083 | 0.0317 | 0.2269 | 0.0716 |
| manaus | — | 0.0633 | 0.0426 | 0.2062 | 0.1434 |
| mexico-city | — | 0.0675 | 0.0297 | 0.1384 | 0.0479 |
| nairobi | — | 0.0706 | 0.0211 | 0.1183 | 0.0371 |
| phoenix | — | 0.1297 | 0.0541 | 0.2087 | 0.1620 |
| riyadh | — | 0.0910 | 0.0473 | 0.1788 | 0.1290 |
| sao-paulo | — | 0.0733 | 0.0330 | 0.1568 | 0.0931 |
| singapore | — | 0.0493 | 0.0337 | 0.1336 | 0.1107 |
| sydney | — | 0.0866 | 0.0279 | 0.1249 | 0.0537 |

## leave_one_season (4 folds)

All rows:

| target | n | MAE | RMSE | R² | coverage | mean width |
|---|---|---|---|---|---|---|
| mean_skin_cooling_c | 983040 | 0.0956 | 0.1833 | 0.9600 | 0.851 | 0.3811 |
| mean_core_cooling_c | 983040 | 0.0367 | 0.0533 | 0.9767 | 0.884 | 0.1627 |
| skin_excess_degree_hours | 983040 | 0.1670 | 0.2358 | 0.9839 | 0.785 | 1.3541 |
| peak_core_temperature_c | 983040 | 0.1024 | 0.1644 | 0.9758 | 0.858 | 0.4057 |

| held-out group | in-domain share | mean_skin_cooling_c | mean_core_cooling_c | skin_excess_degree_hours | peak_core_temperature_c |
|---|---|---|---|---|---|
| DJF | — | 0.1386 | 0.0286 | 0.1342 | 0.0624 |
| JJA | — | 0.0716 | 0.0419 | 0.2159 | 0.1478 |
| MAM | — | 0.0977 | 0.0401 | 0.1711 | 0.1111 |
| SON | — | 0.0747 | 0.0363 | 0.1467 | 0.0883 |

## Cost

- Surrogate: 45.9 µs per material (all targets)
- Physics: 0.0697 s per simulation
- Speed-up: ~1,519x
- Training time: 7662.1 s; scikit-learn 1.9.1
