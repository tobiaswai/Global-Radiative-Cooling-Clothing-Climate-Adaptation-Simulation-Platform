# Y4-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `point`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.4321 | 628 / 243 | 0.387 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864646, 'infrared_emissivity': 0.500119} | NO |
| 2 | feasible / feasible | +0.4322 | 626 / 246 | 0.393 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.86449, 'infrared_emissivity': 0.500065} | NO |
| 3 | feasible / feasible | +0.4334 | 626 / 245 | 0.391 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864608, 'infrared_emissivity': 0.500245} | NO |
| 4 | feasible / feasible | +0.4326 | 626 / 246 | 0.393 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864652, 'infrared_emissivity': 0.500005} | NO |
| 5 | feasible / feasible | +0.4308 | 627 / 243 | 0.388 | surrogate_assisted (stalled, 5 rounds) | {'solar_reflectance': 0.864488, 'infrared_emissivity': 0.500021} | NO |

Median evaluation ratio: 0.391
**Verdict: FAILED**
