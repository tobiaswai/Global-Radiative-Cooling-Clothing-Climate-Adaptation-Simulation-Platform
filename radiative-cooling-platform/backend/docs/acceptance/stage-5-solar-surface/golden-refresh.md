# Stage 5 golden refresh (Dubai 2023-07-15 12:00, 2 h)

Causes (all intentional, ADR 0005-0006):
1. Absorbed solar is a source term in the clothing surface balance; the
   0.35 skin fraction is gone. Expect less solar heat reaching the skin for
   the control garment (dark, alpha = 0.6) at 5-6 m/s wind.
2. Body-incident shortwave uses the ERA5 beam/diffuse split with f_p on DNI,
   sky-diffuse and ground-reflected terms (albedo 0.2). At Dubai noon the
   incident irradiance rises from ~225 to ~280 W/m^2 (per A_D).
3. Registry key rename (effective_radiation_area_ratio -> _standing) and two
   new constants change the fingerprint even where values are unchanged.

Evidence: the "after (4.0.0)" values are the Stage 6 record's "before (0.6.0)" values
(Stage 6 states trajectories are unchanged and only the average definition moved) and the
final-skin/final-core values of git commit `59ade2a` (parameter set 4.0.0). The 3.0.0 "before" state
was never committed as a fixture; the "before" column is as recorded when Stage 5 was done.

| metric | before (3.0.0) | after (4.0.0) | delta |
|---|---|---|---|
| final_skin_temperature_improvement_c | 1.7815 | 2.1232 | +0.3417 |
| final_core_temperature_improvement_c | 1.6117 | 1.9117 | +0.3000 |
| average_skin_temperature_improvement_c | 1.0721 | 1.2703 | +0.1982 |

model_parameter_set_sha256: 5e0cbe09... -> `cab48ac8b5c9a6f55dce17d397ac11ca463ae306cf58e811a7c953b3384967a6` (unchanged during Stage 6, `59ade2a`)
parameter_fingerprint: 40799058... -> 19ebfc73... (the value the Stage 6 record lists as its "before"; the full digest of the 0.6.0 state was not committed)
Gagge benchmark (default fixture, 60 min): unchanged (solar = 0 in the benchmark).
