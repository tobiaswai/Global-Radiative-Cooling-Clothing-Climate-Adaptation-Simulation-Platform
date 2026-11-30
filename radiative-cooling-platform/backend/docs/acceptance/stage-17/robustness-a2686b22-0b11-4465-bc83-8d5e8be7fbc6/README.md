# S17-U3 Lhasa Jul material demand

- Study `a2686b22-0b11-4465-bc83-8d5e8be7fbc6`, status completed, model 0.11.0
- City lhasa, year 2023, months [7]
- Objective: minimize `material_demand`
- Variants: reference, legacy, shaded, canyon, standing

## Conclusions

- Verdict 'feasible' in all 5 completed variants.
- Best solar_reflectance depends on the assumptions: 0.300 (standing) to 0.600 (canyon), 44% of its search range.
- Best infrared_emissivity is stable across variants: 0.500–0.500 (0% of its search range).
- Increasing infrared_emissivity raises skin_excess_degree_hours in canyon but lowers it in reference, legacy, shaded, standing: the direction of the material recommendation for infrared_emissivity is assumption-dependent.
- solar_reflectance ≥ 0.640 meets the map constraints in all variants (most demanding of the per-variant readings).
- infrared_emissivity ≥ 0.500 meets the map constraints in all variants (most demanding of the per-variant readings).
- Robust design: 'canyon' (solar_reflectance = 0.600, infrared_emissivity = 0.500) is feasible in every variant with the smallest worst-case regret (2.21 objective-scale units).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors
- objective is material_demand: regret compares material demand only; the physics enters through feasibility

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every number is a physics result; variants differ only in environment assumptions and person.
