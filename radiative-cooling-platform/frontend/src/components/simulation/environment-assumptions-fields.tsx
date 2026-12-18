"use client";

import { NumberField, OptionalNumberField } from "@/components/forms/number-field";
import { SelectField } from "@/components/forms/select-field";
import type {
  EnvironmentAssumptions,
  GroundModel,
  SkyTemperatureMethod,
} from "@/types/simulation";
import type { WeatherSourceId } from "@/types/weather";
import {
  ENVIRONMENT_PRESETS,
  type EnvironmentPresetName,
  applyPreset,
  matchPreset,
  withClothingPumping,
  withElevationPressure,
  withGroundModel,
  withSolarAltitude,
  withUrbanCanyonAspectRatio,
  withWeatherGapFillHours,
} from "@/lib/environment-assumptions";
import {
  WEATHER_SOURCE_IDS,
  WEATHER_SOURCE_LABELS,
  effectiveWeatherSource,
  withWeatherSource,
} from "@/lib/weather-sources";

type Props = {
  value: EnvironmentAssumptions;
  disabled?: boolean;
  onChange: (value: EnvironmentAssumptions) => void;
};

/** Rules that turn reanalysis variables into model boundary conditions (Stage 2, 5, 11, 22, 25, 26). */
export function EnvironmentAssumptionsFields({ value, disabled = false, onChange }: Props) {
  function update<K extends keyof EnvironmentAssumptions>(key: K, next: EnvironmentAssumptions[K]) {
    onChange({ ...value, [key]: next });
  }

  const mrt = value.mean_radiant_temperature_method;
  const sky = value.sky_temperature_method;
  const weatherSource = effectiveWeatherSource(value);
  const elevationPressure = Boolean(value.account_for_elevation_pressure);
  const solarAltitude = Boolean(value.account_for_solar_altitude);
  const clothingPumping = Boolean(value.account_for_clothing_pumping);

  function handleSkyMethodChange(nextSky: SkyTemperatureMethod) {
    const updated: EnvironmentAssumptions = { ...value, sky_temperature_method: nextSky };
    if (nextSky === "reanalysis_longwave" && weatherSource !== "nasa_power") {
      onChange(withWeatherSource(updated, "nasa_power"));
      return;
    }
    onChange(updated);
  }

  return (
    <details className="rounded-xl border border-slate-800 bg-slate-950/50 p-5">
      <summary className="cursor-pointer text-lg font-semibold">Environment assumptions</summary>

      <p className="mt-2 text-sm text-slate-400">
        Which reanalysis supplies the weather, and how its variables become the longwave
        temperatures of the sky and of the non-sky surroundings, and body-height wind. The default
        is ERA5 with the open-ground physical environment (ADR 0009); choose the legacy preset only
        to reproduce results stored before Stage 12.
      </p>

      {weatherSource === "nasa_power" && (
        <p className="mt-2 rounded-lg border border-amber-800 bg-amber-950/40 p-3 text-sm text-amber-300">
          NASA POWER has no 0-7 cm soil layer; the ground balance uses the POWER earth skin
          temperature (TS) as a proxy, while CERES provides direct all-sky downwelling longwave
          (ALLSKY_SFC_LW_DWN). Surrogate models trained on ERA5 do not apply to NASA POWER requests.
        </p>
      )}

      {sky === "reanalysis_longwave" && weatherSource !== "nasa_power" && (
        <p className="mt-2 rounded-lg border border-red-800 bg-red-950/50 p-3 text-sm text-red-200">
          Reanalysis downwelling longwave (T_sky = (L_down / sigma)^0.25) requires a weather source
          that supplies all-sky downwelling longwave irradiance (select NASA POWER).
        </p>
      )}

      {mrt === "air_plus_solar_linear" && (
        <p className="mt-2 text-sm text-amber-300">
          The legacy surroundings rule adds a GHI term although body shortwave is computed
          explicitly, so the sun is counted twice (ADR 0008). Prefer the ground energy balance
          for infrared material studies.
        </p>
      )}

      <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-4">
        <SelectField<WeatherSourceId>
          label="Weather data source"
          value={weatherSource}
          disabled={disabled}
          options={WEATHER_SOURCE_IDS.map((id) => ({ value: id, label: WEATHER_SOURCE_LABELS[id] }))}
          hint="Hourly reanalysis behind the run; recorded in the weather provenance."
          onChange={(next) => onChange(withWeatherSource(value, next))}
        />
        <SelectField<EnvironmentPresetName | "custom">
          label="Preset"
          value={matchPreset(value)}
          disabled={disabled}
          options={[
            ...(Object.keys(ENVIRONMENT_PRESETS) as EnvironmentPresetName[]).map((name) => ({
              value: name,
              label: ENVIRONMENT_PRESETS[name].label,
            })),
            { value: "custom" as const, label: "Custom (edited below)" },
          ]}
          onChange={(name) => {
            if (name !== "custom") onChange(applyPreset(name, value));
          }}
        />
        <SelectField
          label="Non-sky surroundings temperature"
          value={mrt}
          disabled={disabled}
          options={[
            { value: "air_plus_solar_linear", label: "Air + linear solar gain (legacy)" },
            { value: "equal_to_air", label: "Equal to air (shaded)" },
            { value: "ground_energy_balance", label: "Ground surface energy balance" },
          ]}
          onChange={(v) => update("mean_radiant_temperature_method", v)}
        />

        {mrt === "air_plus_solar_linear" && (
          <>
            <NumberField label="Solar MRT gain" suffix="K/(W/m²)" value={value.solar_mrt_gain_k_per_w_m2}
              min={0} max={0.05} step={0.001} disabled={disabled}
              onChange={(v) => update("solar_mrt_gain_k_per_w_m2", v)} />
            <NumberField label="Solar MRT cap" suffix="K" value={value.solar_mrt_gain_cap_k}
              min={0} max={40} step={0.5} disabled={disabled}
              onChange={(v) => update("solar_mrt_gain_cap_k", v)} />
          </>
        )}

        {mrt === "ground_energy_balance" && (
          <>
            <SelectField<GroundModel>
              label="Ground thermal model (Stage 34)"
              value={value.ground_model ?? "steady"}
              disabled={disabled}
              options={[
                { value: "steady", label: "Steady surface flux balance (default)" },
                {
                  value: "force_restore",
                  label: "Deardorff force-restore diurnal thermal inertia",
                },
              ]}
              hint="Force-restore pre-integrates a 24 h pavement/soil thermal-inertia slab (afternoon peak lag)."
              onChange={(m) => onChange(withGroundModel(value, m))}
            />
            <NumberField label="Ground emissivity" value={value.ground_emissivity}
              min={0.8} max={1} step={0.01} disabled={disabled}
              onChange={(v) => update("ground_emissivity", v)} />
            <NumberField label="Surface–soil conductance" suffix="W/(m²·K)"
              value={value.ground_soil_conductance_w_m2k} min={2} max={200} step={1} disabled={disabled}
              hint={
                weatherSource === "nasa_power"
                  ? "Couples the surface to the POWER earth skin temperature (TS proxy). Assumed, not measured."
                  : "Couples the surface to ERA5 0–7 cm soil temperature. Assumed, not measured."
              }
              onChange={(v) => update("ground_soil_conductance_w_m2k", v)} />
          </>
        )}

        <SelectField<SkyTemperatureMethod>
          label="Sky temperature"
          value={sky}
          disabled={disabled}
          options={[
            { value: "humidity_offset", label: "Humidity-dependent offset" },
            { value: "fixed_offset", label: "Fixed offset" },
            { value: "swinbank", label: "Swinbank clear sky" },
            { value: "brutsaert_cloud", label: "Brutsaert + reanalysis cloud cover" },
            { value: "reanalysis_longwave", label: "Reanalysis downwelling longwave (CERES)" },
          ]}
          onChange={handleSkyMethodChange}
        />

        {sky === "humidity_offset" && (
          <>
            <NumberField label="Sky offset at 100 % RH" suffix="K" value={value.sky_offset_base_k}
              min={0} max={40} step={0.5} disabled={disabled}
              onChange={(v) => update("sky_offset_base_k", v)} />
            <NumberField label="Extra offset at 0 % RH" suffix="K" value={value.sky_offset_humidity_range_k}
              min={0} max={40} step={0.5} disabled={disabled}
              onChange={(v) => update("sky_offset_humidity_range_k", v)} />
          </>
        )}

        {sky === "fixed_offset" && (
          <NumberField label="Fixed sky offset" suffix="K" value={value.fixed_sky_offset_k}
            min={0} max={50} step={0.5} disabled={disabled}
            onChange={(v) => update("fixed_sky_offset_k", v)} />
        )}

        <NumberField label="Sky view factor" value={value.sky_view_factor}
          min={0} max={1} step={0.05} disabled={disabled}
          onChange={(v) => update("sky_view_factor", v)} />

        <NumberField label="Ground albedo" value={value.ground_albedo}
          min={0} max={1} step={0.05} disabled={disabled}
          hint="Reflected shortwave on the body and, with the ground balance, absorbed shortwave of the ground."
          onChange={(v) => update("ground_albedo", v)} />

        <SelectField
          label="Hourly irradiance convention"
          value={value.radiation_time_convention}
          disabled={disabled}
          options={[
            { value: "preceding_hour_mean_step", label: "Preceding-hour mean (energy-conserving)" },
            { value: "instantaneous_linear", label: "Instantaneous, linear (legacy approximation)" },
          ]}
          hint="Every source is re-stamped so each hourly value is the mean over the preceding hour."
          onChange={(v) => update("radiation_time_convention", v)}
        />

        <NumberField label="Wind scaling (10 m → body)" value={value.wind_speed_scaling_factor}
          min={0.05} max={1.5} step={0.01} disabled={disabled}
          hint="0.67 ≈ logarithmic profile to 1.1 m over open terrain."
          onChange={(v) => update("wind_speed_scaling_factor", v)} />

        <NumberField label="Zone view separation" value={value.zone_view_separation}
          min={0} max={1} step={0.05} disabled={disabled}
          hint="Two-zone garments only: 0 = zones see the same field, 1 = sky zone sees only sky."
          onChange={(v) => update("zone_view_separation", v)} />

        <OptionalNumberField
          label="Urban canyon H/W aspect ratio (Stage 34)"
          value={value.urban_canyon_aspect_ratio ?? null}
          placeholder="Open site (none)"
          min={0.2}
          max={3.0}
          step={0.1}
          disabled={disabled}
          hint="Oke (1987) street canyon (0.2–3.0): scales sky view by √(1+(H/W)²)-(H/W) and shades direct beam."
          onChange={(r) => onChange(withUrbanCanyonAspectRatio(value, r))}
        />
        <NumberField
          label="Short-gap weather fill (Stage 36)"
          suffix="hours"
          value={value.weather_gap_fill_hours ?? 0}
          min={0}
          max={3}
          step={1}
          disabled={disabled}
          hint="0 = strict gap rejection (default). 1–3 linearly interpolates short missing hourly steps with audit note."
          onChange={(hrs) => onChange(withWeatherGapFillHours(value, hrs))}
        />
      </div>

      <div className="mt-5 space-y-3 rounded-xl border border-slate-800 bg-slate-900/60 p-4">
        <label className="flex items-start gap-3 text-sm">
          <input
            type="checkbox"
            checked={elevationPressure}
            disabled={disabled}
            onChange={(e) => onChange(withElevationPressure(value, e.target.checked))}
            className="mt-1 h-4 w-4 accent-cyan-400"
          />
          <span>
            <span className="font-medium text-slate-200">
              Account for elevation barometric pressure (ISA hypobaric correction, ADR 0025)
            </span>
            <span className="mt-1 block text-xs text-slate-400">
              Derives atmospheric pressure P(z) from site elevation (e.g. Lhasa 3650 m -&gt; 64.5 kPa),
              scaling convective heat transfer by (P/P0)^0.55 and evaporative mass transfer via
              LR(P) = LR0 * (P0/P) (Nishi &amp; Gagge 1977). Leave unchecked when matching sea-level-trained
              surrogate contexts.
            </span>
          </span>
        </label>

        <label className="flex items-start gap-3 border-t border-slate-800 pt-3 text-sm">
          <input
            type="checkbox"
            checked={solarAltitude}
            disabled={disabled}
            onChange={(e) => onChange(withSolarAltitude(value, e.target.checked))}
            className="mt-1 h-4 w-4 accent-cyan-400"
          />
          <span>
            <span className="font-medium text-slate-200">
              Account for solar altitude angle in projected body area f_p(beta) (ASHRAE 55 Table C-1, ADR 0028)
            </span>
            <span className="mt-1 block text-xs text-slate-400">
              Replaces constant f_p with dynamic Spencer (1971) solar altitude interpolation for standing/seated
              posture (e.g. standing f_p drops from 0.317 at low sun to 0.082 near overhead zenith).
            </span>
          </span>
        </label>

        <label className="flex items-start gap-3 border-t border-slate-800 pt-3 text-sm">
          <input
            type="checkbox"
            checked={clothingPumping}
            disabled={disabled}
            onChange={(e) => onChange(withClothingPumping(value, e.target.checked))}
            className="mt-1 h-4 w-4 accent-cyan-400"
          />
          <span>
            <span className="font-medium text-slate-200">
              Account for dynamic clothing pumping with walking and wind (ISO 9920:2007, ADR 0028)
            </span>
            <span className="mt-1 block text-xs text-slate-400">
              Applies ISO 9920 dynamic dry insulation and evaporative resistance reduction factors driven by
              walking speed and body-height wind ventilation through the garment microclimate.
            </span>
          </span>
        </label>
      </div>
    </details>
  );
}
