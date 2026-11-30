# S17-U1 Guangzhou Aug degree-hours

- Study `aa4b4892-a712-4ee3-b4fd-11029c691eb1`, status completed, model 0.11.0
- City guangzhou, year 2023, months [8]
- Objective: minimize `skin_excess_degree_hours`
- Variants: reference, legacy, shaded, canyon, standing

## Conclusions

- The verdict depends on the assumptions: feasible in legacy, shaded, standing; infeasible in reference, canyon.
- Best solar_reflectance is stable across variants: 0.980–0.980 (0% of its search range).
- Best infrared_emissivity depends on the assumptions: 0.500 (reference) to 0.990 (legacy), 100% of its search range.
- Increasing infrared_emissivity raises skin_excess_degree_hours in reference, canyon, standing but lowers it in legacy, shaded: the direction of the material recommendation for infrared_emissivity is assumption-dependent.
- solar_reflectance ≥ 0.980 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.
- infrared_emissivity ≥ 0.990 meets the map constraints in every variant where they are reachable; not reachable in canyon, reference.
- No candidate design is feasible in every variant; 'reference' (solar_reflectance = 0.980, infrared_emissivity = 0.500) has the smallest worst-case constraint violation (0.493).

## Warnings

- requirement maps fix the other variables at each variant's own optimum; the envelope combines maps with different anchors

Files: variants.csv, parameters.csv, cross-evaluation.csv (if run), result.json.
Every number is a physics result; variants differ only in environment assumptions and person.
