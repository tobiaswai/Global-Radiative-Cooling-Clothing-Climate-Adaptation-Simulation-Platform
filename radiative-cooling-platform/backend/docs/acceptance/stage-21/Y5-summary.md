# Y5-dubai-3var: surrogate-assisted vs physics DE

Model `3d5b2a88-4809-4f82-b4f3-dfae035020a8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | infeasible / infeasible | +0.0000 | 941 / 136 | 0.145 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |
| 2 | infeasible / infeasible | +0.0000 | 940 / 132 | 0.140 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |
| 3 | infeasible / infeasible | +0.0000 | 942 / 132 | 0.140 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |
| 4 | infeasible / infeasible | +0.0000 | 941 / 140 | 0.149 | surrogate_assisted (stalled, 6 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |
| 5 | infeasible / infeasible | +0.0000 | 942 / 130 | 0.138 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.98, 'infrared_emissivity_window': 0.5, 'infrared_emissivity_outside_window': 0.05} | yes |

Median evaluation ratio: 0.140
**Verdict: PASSED**
