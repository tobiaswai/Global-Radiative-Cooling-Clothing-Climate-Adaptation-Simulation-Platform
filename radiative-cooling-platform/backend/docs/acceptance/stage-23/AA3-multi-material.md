# AA3: 4-material transient comparison in Dubai (2023-07-15 12:00, 2 h walk)

Command: `python scripts/run_stage23_experiments.py multi-material`

| Rank | Candidate Garment | Mean Skin Cooling (C) | Final Core Cooling (C) | RC Skin Excess (C*h) | Skin Excess Avoided (C*h) |
|---|---|---|---|---|---|
| A | White Cotton (rho=0.70, eps=0.90) | 0.8990 | 1.2911 | 6.2770 | 1.7943 |
| B | Broadband RC (rho=0.94, eps=0.95) | 1.5161 | 2.1981 | 5.0457 | 3.0256 |
| C | Selective Window RC (rho=0.94, eps_W=0.95, eps=0.45) | 1.7655 | 2.5587 | 4.5491 | 3.5223 |
| D | Two-Zone Asymmetric RC (rho=0.94, eps=0.95, eps_ground=0.15) | 1.7732 | 2.5765 | 4.5338 | 3.5375 |

**Verdict: PASSED**
