# Y4-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.6231 | 628 / 263 | 0.419 | surrogate_assisted (trust_region_converged, 8 rounds) | {'solar_reflectance': 0.890761, 'infrared_emissivity': 0.500024} | NO |
| 2 | feasible / feasible | +0.2167 | 626 / 252 | 0.403 | surrogate_assisted (stalled, 6 rounds) | {'solar_reflectance': 0.806891, 'infrared_emissivity': 0.520454} | NO |
| 3 | feasible / feasible | +0.6191 | 626 / 257 | 0.411 | surrogate_assisted (trust_region_converged, 7 rounds) | {'solar_reflectance': 0.889937, 'infrared_emissivity': 0.500196} | NO |
| 4 | feasible / feasible | +0.6210 | 626 / 270 | 0.431 | surrogate_assisted (trust_region_converged, 9 rounds) | {'solar_reflectance': 0.890272, 'infrared_emissivity': 0.500004} | NO |
| 5 | feasible / feasible | +0.6216 | 627 / 270 | 0.431 | surrogate_assisted (trust_region_converged, 9 rounds) | {'solar_reflectance': 0.889898, 'infrared_emissivity': 0.500407} | NO |

Median evaluation ratio: 0.419
**Verdict: FAILED**
