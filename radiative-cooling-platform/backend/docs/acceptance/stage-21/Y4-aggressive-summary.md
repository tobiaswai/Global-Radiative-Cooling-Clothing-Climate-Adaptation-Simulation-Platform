# Y4-base-aggressive: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | -0.0010 | 628 / 373 | 0.594 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.805798, 'infrared_emissivity': 0.500085} | yes |
| 2 | feasible / feasible | +0.0007 | 626 / 373 | 0.596 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.805864, 'infrared_emissivity': 0.500019} | yes |
| 3 | feasible / feasible | -0.0014 | 626 / 369 | 0.589 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.805819, 'infrared_emissivity': 0.500001} | yes |
| 4 | feasible / feasible | +0.0000 | 626 / 375 | 0.599 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.8058, 'infrared_emissivity': 0.500022} | yes |
| 5 | feasible / feasible | +0.0034 | 627 / 376 | 0.600 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.806162, 'infrared_emissivity': 0.50017} | yes |

Median evaluation ratio: 0.596
**Verdict: FAILED**
