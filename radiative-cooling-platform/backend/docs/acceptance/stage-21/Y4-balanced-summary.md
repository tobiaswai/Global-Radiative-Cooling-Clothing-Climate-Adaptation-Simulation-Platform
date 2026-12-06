# Y4-base-balanced: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.0347 | 628 / 195 | 0.311 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.810733, 'infrared_emissivity': 0.50002} | yes |
| 2 | feasible / feasible | +0.0105 | 626 / 196 | 0.313 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.806873, 'infrared_emissivity': 0.500256} | yes |
| 3 | feasible / feasible | +0.0215 | 626 / 193 | 0.308 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.808576, 'infrared_emissivity': 0.500262} | yes |
| 4 | feasible / feasible | +0.0195 | 626 / 196 | 0.313 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.806575, 'infrared_emissivity': 0.501371} | yes |
| 5 | feasible / feasible | +0.0227 | 627 / 196 | 0.313 | surrogate_assisted (stalled, 3 rounds) | {'solar_reflectance': 0.808133, 'infrared_emissivity': 0.500641} | yes |

Median evaluation ratio: 0.313
**Verdict: PASSED**
