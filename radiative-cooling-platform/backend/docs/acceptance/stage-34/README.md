# Stage 34 Acceptance Report (`ADR 0034`)

* **Overall Verdict**: **PASS**
* **Physics Engine Version**: `0.11.0`
* **New Surrogate Asset Persisted**: `S34-A6-asia-mena-10deg-land-grid-atlas` (`19f7c365-c455-43a2-9ca6-181169ff40d5`) built on calibrated `S33-M10` (`cd19009a-26d3-46b4-9dae-37c146d72a9d`)

## Gate Summary

| Gate | Requirement | Verdict | Key Empirical Evidence |
| :--- | :--- | :---: | :--- |
| `CG0` | PostgreSQL Hash & Trajectory Invariance | **PASS** | `15` datasets, `3237` checkpoints, `15` atlases, `4` default schemas, `3` preset trajectories: `0` mismatches |
| `CG1` | Gridded Regional & Global Land Surrogate Atlas | **PASS** | Asia-MENA `10°` grid: `12/14` land cells (`2` ocean filtered, DEM `39.0..5663.0 m`); Global `10°` grid: `127/432` land cells |
| `CG2` | Force-Restore Ground & Urban Street-Canyon Physics | **PASS** | Force-restore peak damped `65.97 -> 64.47 °C` & 18:00 heat retention `+5.09 K`; Canyon daytime RC solar `15.41 -> 4.75 -> 0.88 W/m²` & nighttime LW `20.63 -> 5.14 W/m²`; max residual `0.0464 %` |
| `CG3` | OpenAPI Contract Snapshot Parity (`api-contract.json`) | **PASS** | `205` OpenAPI schemas (`AtlasGridSpec` + `EnvironmentAssumptions` refinements) match root `api-contract.json` bit-for-bit |

## `CG1` Regional Land-Grid Surrogate Atlas Breakdown (`S34-A6`, Jun–Aug 2023, `10.0°` Resolution)

| Virtual Grid Site ID | Latitude | Longitude | In-Domain Share | Calibrated Mean Skin Cooling (`[Lower, Upper] °C`) |
| :--- | :---: | :---: | :---: | :---: |
| `grid_n020p00_e055p00_z92` | `20.0°` | `55.0°` | `0.67` | `-0.0536` (`[-0.1792, +0.0720]`) |
| `grid_n020p00_e075p00_z517` | `20.0°` | `75.0°` | `1.00` | `-0.2288` (`[-0.3192, -0.1384]`) |
| `grid_n020p00_e085p00_z155` | `20.0°` | `85.0°` | `1.00` | `+0.2216` (`[+0.1479, +0.2953]`) |
| `grid_n020p00_e095p00_z39` | `20.0°` | `95.0°` | `1.00` | `+0.1746` (`[+0.1446, +0.2047]`) |
| `grid_n020p00_e105p00_z775` | `20.0°` | `105.0°` | `1.00` | `out-of-domain` |
| `grid_n030p00_e055p00_z1725` | `30.0°` | `55.0°` | `1.00` | `+0.3774` (`[+0.1600, +0.5948]`) |
| `grid_n030p00_e065p00_z962` | `30.0°` | `65.0°` | `1.00` | `+0.0819` (`[-0.0538, +0.2176]`) |
| `grid_n030p00_e075p00_z206` | `30.0°` | `75.0°` | `1.00` | `+0.2426` (`[+0.1424, +0.3428]`) |
| `grid_n030p00_e085p00_z5663` | `30.0°` | `85.0°` | `0.00` | `out-of-domain` |
| `grid_n030p00_e095p00_z3099` | `30.0°` | `95.0°` | `1.00` | `out-of-domain` |
| `grid_n030p00_e105p00_z383` | `30.0°` | `105.0°` | `0.67` | `+0.3767` (`[+0.3326, +0.4208]`) |
| `grid_n030p00_e115p00_z106` | `30.0°` | `115.0°` | `1.00` | `+0.1949` (`[+0.1576, +0.2322]`) |
