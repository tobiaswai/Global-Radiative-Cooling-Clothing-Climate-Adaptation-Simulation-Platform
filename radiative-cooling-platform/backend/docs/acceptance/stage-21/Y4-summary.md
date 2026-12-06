# Y4-base: surrogate-assisted vs physics DE

Model `0e61a0c7-0dbe-47b0-b90c-dc2a48daaae8`, ranking `pessimistic`. Gates: objective Delta <= 0.05 scale units (violation Delta <= 0.05 when both infeasible), median evaluation ratio <= 0.35.

| seed | verdict physics / assisted | Delta objective | evaluations physics / assisted | ratio | search | assisted best | pass |
|---|---|---|---|---|---|---|---|
| 1 | feasible / feasible | +0.9906 | 628 / 105 | 0.167 | surrogate_assisted (stalled, 7 rounds) | {'solar_reflectance': 0.937518, 'infrared_emissivity': 0.502345} | NO |
| 2 | feasible / feasible | +0.1102 | 626 / 110 | 0.176 | surrogate_assisted (max_rounds, 8 rounds) | {'solar_reflectance': 0.809051, 'infrared_emissivity': 0.50846} | NO |
| 3 | feasible / feasible | +0.9794 | 626 / 105 | 0.168 | surrogate_assisted (stalled, 7 rounds) | {'solar_reflectance': 0.935893, 'infrared_emissivity': 0.502393} | NO |
| 4 | feasible / feasible | +0.0843 | 626 / 94 | 0.150 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.811459, 'infrared_emissivity': 0.504203} | NO |
| 5 | feasible / feasible | +0.0883 | 627 / 94 | 0.150 | surrogate_assisted (stalled, 4 rounds) | {'solar_reflectance': 0.811551, 'infrared_emissivity': 0.504603} | NO |

Median evaluation ratio: 0.167
**Verdict: FAILED**
