# Warm start – S15-W1

| seed | LHS final | surrogate final | evals LHS -> target | evals surrogate -> target | init used |
|---|---|---|---|---|---|
| 1 | -1.57226 | -1.57257 | 299 | 281 | surrogate |
| 2 | -1.57229 | -1.57259 | 440 | 361 | surrogate |
| 3 | -1.57240 | -1.57258 | 481 | 361 | surrogate |
| 4 | -1.57230 | -1.57245 | 460 | 459 | surrogate |
| 5 | -1.57229 | -1.57257 | 501 | 260 | surrogate |

Median evaluation ratio (surrogate / LHS) to reach the LHS final: **0.82** over 5 seed(s).
Acceptance Q5: median ratio <= 0.7 and surrogate final <= LHS final + tolerance in every seed.
