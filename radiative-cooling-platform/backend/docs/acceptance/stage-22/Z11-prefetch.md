# Z11: prefetch, cache hits and catalog

Command: `python scripts/run_stage22_experiments.py prefetch --cities dubai,guangzhou --start 2023-06 --end 2023-08`

| source | run | state | downloaded | cached | failed |
|---|---|---|---|---|---|
| open_meteo_era5 | 1 | SUCCESS | 0 | 6 | 0 |
| open_meteo_era5 | 2 | SUCCESS | 0 | 6 | 0 |
| nasa_power | 1 | SUCCESS | 6 | 0 | 0 |
| nasa_power | 2 | SUCCESS | 0 | 6 | 0 |

Catalog entries: 24; total 2477256 bytes; unindexed payloads: 3064

**Verdict: PASSED** (second run must be all cached)
