# Stage 18 verifications re-scored under ADR 0019

Same physics batches; only the city rank gate differs.

| atlas | material | n | MAE | limit | Spearman | physics spread | rank gated | Stage 18 | ADR 0019 |
|---|---|---|---|---|---|---|---|---|---|
| 60d89080 | RC base | 13 | 0.044259 | 0.07500000000000001 | 0.989 | 0.167106 | True | PASSED | PASSED |
| 60d89080 | Conventional-like optics | 13 | 0.031172 | 0.07500000000000001 | 0.3791 | 0.029997 | False | FAILED | PASSED |
| 1ea8cb6b | RC base | 14 | 0.058193 | 0.07500000000000001 | 0.9429 | 0.184944 | True | PASSED | PASSED |
| 1ea8cb6b | Conventional-like optics | 14 | 0.021555 | 0.07500000000000001 | 0.9341 | 0.065318 | False | PASSED | PASSED |
