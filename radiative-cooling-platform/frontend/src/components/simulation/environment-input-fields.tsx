"use client";

import {
  NumberField,
  OptionalNumberField,
} from "@/components/forms/number-field";
import type { EnvironmentInput } from "@/types/simulation";

type EnvironmentInputFieldsProps = {
  environment: EnvironmentInput;
  disabled?: boolean;
  onChange: (environment: EnvironmentInput) => void;
};

export function EnvironmentInputFields({
  environment,
  disabled = false,
  onChange,
}: EnvironmentInputFieldsProps) {
  function update<K extends keyof EnvironmentInput>(
    key: K,
    value: EnvironmentInput[K],
  ) {
    onChange({ ...environment, [key]: value });
  }

  return (
    <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-4">
      <NumberField
        label="Air Temperature"
        suffix="°C"
        value={environment.air_temperature_c}
        min={-50}
        max={70}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("air_temperature_c", value)}
      />

      <NumberField
        label="Mean Radiant Temperature"
        suffix="°C"
        value={environment.mean_radiant_temperature_c}
        min={-50}
        max={150}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("mean_radiant_temperature_c", value)}
      />

      <OptionalNumberField
        label="Sky Temperature"
        suffix="°C"
        value={environment.sky_temperature_c}
        placeholder="Derived by backend"
        min={-100}
        max={70}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("sky_temperature_c", value)}
      />

      <NumberField
        label="Relative Humidity"
        suffix="%"
        value={environment.relative_humidity_percent}
        min={0}
        max={100}
        step={1}
        disabled={disabled}
        onChange={(value) => update("relative_humidity_percent", value)}
      />

      <NumberField
        label="Wind Speed"
        suffix="m/s"
        value={environment.wind_speed_m_s}
        min={0}
        max={30}
        step={0.1}
        disabled={disabled}
        onChange={(value) => update("wind_speed_m_s", value)}
      />

      <NumberField
        label="Global Horizontal Irradiance"
        suffix="W/m²"
        value={environment.solar_radiation_w_m2}
        min={0}
        max={1500}
        step={10}
        disabled={disabled}
        onChange={(value) => update("solar_radiation_w_m2", value)}
      />

      <OptionalNumberField
        label="Direct Normal Irradiance"
        suffix="W/m²"
        value={environment.direct_normal_irradiance_w_m2}
        placeholder="Not split"
        min={0} max={1500} step={10}
        disabled={disabled}
        hint="Supply DNI and DHI together; leave both empty to treat GHI as beam."
        onChange={(value) => update("direct_normal_irradiance_w_m2", value)}
      />

      <OptionalNumberField
        label="Diffuse Horizontal Irradiance"
        suffix="W/m²"
        value={environment.diffuse_horizontal_irradiance_w_m2}
        placeholder="Not split"
        min={0} max={1500} step={10}
        disabled={disabled}
        onChange={(value) => update("diffuse_horizontal_irradiance_w_m2", value)}
      />

      <NumberField
        label="Ground Albedo"
        value={environment.ground_albedo}
        min={0} max={1} step={0.05}
        disabled={disabled}
        onChange={(value) => update("ground_albedo", value)}
      />

      <NumberField
        label="Sky View Factor"
        value={environment.sky_view_factor}
        min={0}
        max={1}
        step={0.05}
        disabled={disabled}
        onChange={(value) => update("sky_view_factor", value)}
      />

      <NumberField
        label="Zone View Separation"
        value={environment.zone_view_separation ?? 0.5}
        min={0} max={1} step={0.05}
        disabled={disabled}
        hint="Used only when the garment has a ground-facing emissivity (ADR 0010)."
        onChange={(value) => update("zone_view_separation", value)}
      />

      <OptionalNumberField
        label="Atmospheric Pressure"
        suffix="Pa"
        value={environment.atmospheric_pressure_pa ?? null}
        placeholder="101325 (sea level)"
        min={30000}
        max={110000}
        step={100}
        disabled={disabled}
        hint="Optional hypobaric setting (e.g. 64482 Pa for Lhasa 3650 m, ADR 0025)."
        onChange={(value) => update("atmospheric_pressure_pa", value)}
      />

      <OptionalNumberField
        label="Solar Altitude Angle"
        suffix="°"
        value={environment.solar_altitude_deg ?? null}
        placeholder="Fixed f_p (zenith-independent)"
        min={0}
        max={90}
        step={1}
        disabled={disabled}
        hint="Optional ASHRAE 55 Table C-1 posture-projected area f_p(γ) (ADR 0028)."
        onChange={(value) => update("solar_altitude_deg", value)}
      />

      <label className="flex items-start gap-3 rounded-xl border border-slate-800 bg-slate-950/60 p-3.5 md:col-span-2 lg:col-span-3">
        <input
          type="checkbox"
          checked={Boolean(environment.account_for_clothing_pumping)}
          disabled={disabled}
          onChange={(e) => update("account_for_clothing_pumping", e.target.checked)}
          className="mt-0.5 h-4 w-4 accent-cyan-400"
        />
        <span className="text-xs leading-5 text-slate-300">
          <strong className="block text-sm font-medium text-white">
            Account for Dynamic Clothing Pumping (ISO 9920)
          </strong>
          Adjusts intrinsic thermal and evaporative clothing resistances (R_cl, R_ecl) for walking speed and relative air motion (opt-in, ADR 0028).
        </span>
      </label>
    </div>
  );
}