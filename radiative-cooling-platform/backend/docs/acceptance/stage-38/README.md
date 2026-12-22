# Stage 38 Acceptance Report (`ADR 0038` — End-to-End `§4.5` Surrogate Acceleration)

- **Overall Verdict**: **PASS**
- **Executed At (UTC)**: `2026-12-22T03:17:09.266398+00:00`
- **Physics Engine Version**: `0.11.0`

## 1. Gate Summary (`HG0`–`HG5`)

| Gate | Scope | Verdict | Key Empirical Evidence |
| :--- | :--- | :---: | :--- |
| `HG0` | SHA-256 Asset Invariance & Bit-Identical Parity | **PASS** | `11` canonical assets healthy; max abs diff vs `sklearn` = `0.000e+00`; Atlas batch mismatches = `0` |
| `HG1` | Timing Metadata Repair & Single-Core Micro-Benchmark | **PASS** | `1574` cached-Parquet chunks isolated on `S35-D9`; ODE `88.03 ms/sim` vs `S35-M11` `66.53 us/row` (**`1,323x`** multi-day / **`1,467x`** single-day) |
| `HG2` | `§4.5` Scenario 1: 1D (`41-pt`) & 2D (`441-pt`) Sweep | **PASS** | 2D `441-pt` ODE `40.67 s` vs warm ML `69.6 ms` (**`584x`**) / cold ML `208.6 ms` (**`195x`**); MAE `0.0363 C`, Spearman `0.9967` |
| `HG3` | `§4.5` Scenario 2a: 4-City `1,024`-Candidate Screening | **PASS** | Pure ML ranking `0.49 s` (**`1,509x`**); full hybrid + `136` ODE verifications `14.0 s` vs `748.4 s` brute-force (**`53.6x`** total speedup) |
| `HG4` | `§4.5` Scenarios 2b & 3: Global Atlas & Inverse DE | **PASS** | `127`-cell × `8`-preset (`11,696` rows) Atlas query `965.7 ms` vs `1073.3 s` ODE (**`1,111x`** marginal, break-even `K=2` garments); Surrogate-Assisted DE `16.4 s` vs Pure DE `67.7 s` (**`4.12x`**) |
| `HG5` | OpenAPI Contract Snapshot Parity | **PASS** | `118` routes & `218` schemas match `api-contract.json` bit-for-bit |

## 2. Consolidated Same-Basis `§4.5` Workload Comparison Table

| Workload (`sysetm_requirement.md` `§4.5`) | Scale (Evaluations) | Full 2-Node ODE Wall-Clock | Pure ML Surrogate | Hybrid ML + Physics Verification | Speedup (Pure ML / Verified Hybrid) | Accuracy / Verification Parity |
| :--- | ---: | ---: | ---: | ---: | :---: | :--- |
| **Single Evaluation Micro-Benchmark** | `1` window (`10` targets) | `88.03 ms` | `60.02 us` (`66.53 us` multi-day) | — | **`1,467x`** (`1,323x`) | `90/90` LOCO/LOSO/LOYO gates (`0.000e+00` fast-path diff) |
| **Interactive 1D Parameter Sweep** | `41` pts (`1` city-day) | `3.92 s` | `14.6 ms` (warm) | On-demand 1-click ODE confirm | **`268x`** | Sub-50 ms interactive slider response |
| **Interactive 2D Contour Sweep** | `441` pts (`21×21` grid) | `40.67 s` | `69.6 ms` (warm) | `208.6 ms` (cold + `2` anchor ODEs) | **`584x`** / **`195x`** | Skin MAE `0.0363 C`, $\rho = 0.9967$ |
| **4-City `1,024`-Candidate Sobol Screening** | `8,208` sims (`4` cities) | `748.4 s` | `0.49 s` | `14.0 s` (`152` ODEs) | **`1,509x`** / **`53.6x`** | Top-K MAE `0.0279 C`, `54.0x` fewer ODEs |
| **Global `10.0°` Atlas × `8` Presets (`S35-A7`)** | `12,192` window-evals (`127` cells) | `1073.3 s` (`1207.4 s` w/ ctrl) | `0.966 s` (`168 ms` / 1 preset) | Break-even at `K = 2` garments | **`1,111x`** (marginal) | 20-cell ODE hold-out MAE `0.0367 C` (`94.49%` trusted) |
| **Constrained 5-Var Inverse Design (DE)** | `738` vs `142` ODEs | `67.7 s` (Pure DE) | — | `16.4 s` (Surrogate-Assisted DE) | **`4.12x`** (`5.20x` ODE saving) | ODE-verified best `+0.7853 C` vs `+0.7853 C` |
