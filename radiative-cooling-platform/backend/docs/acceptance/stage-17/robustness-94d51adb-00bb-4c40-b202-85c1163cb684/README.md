# S17-U2 Dubai Jul selective

- Study `94d51adb-00bb-4c40-b202-85c1163cb684`, status completed, model 0.11.0
- City dubai, year 2023, months [7]
- Objective: minimize `skin_excess_degree_hours`
- Variants: reference, legacy, shaded, soil-k5, soil-k40

## Conclusions

- Verdict 'infeasible' in all 5 completed variants.
- Best solar_reflectance is stable across variants: 0.980–0.980 (0% of its search range).
- Best infrared_emissivity_window depends on the assumptions: 0.500 (reference) to 0.990 (legacy), 100% of its search range.
- Increasing infrared_emissivity_window raises skin_excess_degree_hours in reference, soil-k5 but lowers it in legacy, shaded, soil-k40: the direction of the material recommendation for infrared_emissivity_window is assumption-dependent.
- Best infrared_emissivity_outside_window is stable across variants: 0.050–0.050 (0% of its search range).
- No variant reaches a feasible infrared_emissivity_window on its requirement map.
- No variant reaches a feasible infrared_emissivity_outside_window on its requirement map.
- No candidate design is feasible in every variant; 'reference' (solar_reflectance = 0.980, infrared_emissivity_window = 0.500, infrared_emissivity_outside_window = 0.050) has the smallest worst-case constraint violation (1.3).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every number is a physics result; variants differ only in environment assumptions and person.
