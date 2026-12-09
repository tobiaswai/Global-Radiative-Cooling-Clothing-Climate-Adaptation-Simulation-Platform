# Z6: one weather simulation per source

Command: `python scripts/run_stage22_experiments.py simulate --base experiments\z6-dubai-2h.json`

| source | provider / model | substitutions | summary |
|---|---|---|---|
| open_meteo_era5 | Open-Meteo / ERA5 | - | `{"final_skin_temperature_improvement_c": 2.1358, "final_core_temperature_improvement_c": 1.9066, "average_skin_temperature_improvement_c": 1.2716, "averaging_method": "time_weighted_trapezoid"}` |
| nasa_power | NASA POWER / MERRA-2 / CERES SYN1deg | soil_temperature_c <- NASA POWER TS (earth skin temperature); ERA5 provides the 0-7 cm soil layer | `{"final_skin_temperature_improvement_c": 1.6477, "final_core_temperature_improvement_c": 1.4435, "average_skin_temperature_improvement_c": 0.9227, "averaging_method": "time_weighted_trapezoid"}` |
