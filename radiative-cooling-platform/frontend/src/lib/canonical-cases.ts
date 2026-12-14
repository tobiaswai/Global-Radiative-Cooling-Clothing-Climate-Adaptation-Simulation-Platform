/**
 * Stage 25 (ADR 0025): Canonical case studies and four-climate benchmark scenes
 * defined directly from sysetm_requirement.md sections 2, 4.1, 4.2, 4.4, and 6.
 */
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS, withElevationPressure } from "@/lib/environment-assumptions";
import type { OptimizationCreate } from "@/types/optimization";
import type {
  EnvironmentInput,
  MaterialInput,
  PersonInput,
  WeatherSimulationRequest,
} from "@/types/simulation";

export const FOUR_TYPICAL_CLIMATE_CITIES = [
  "guangzhou",
  "singapore",
  "dubai",
  "lhasa",
] as const;

export type WeatherCaseId =
  | "dubai_2h_walk"
  | "four_climates_matrix"
  | "lhasa_plateau_altitude"
  | "custom";

export type OptimizationCaseId = "guangzhou_august";

export type RepresentativeClimateScene = {
  cityId: string;
  cityName: string;
  climateLabel: string;
  elevationM: number;
  environment: EnvironmentInput;
};

/**
 * Representative summer noon outdoor boundary conditions for the four canonical
 * climate zones in sysetm_requirement.md section 4.1:
 * - Guangzhou (Hot-Humid, 21 m)
 * - Singapore (Equatorial High-Humidity, 15 m)
 * - Dubai (Hot-Arid High-Solar, 16 m)
 * - Lhasa (High-Altitude Plateau Intense-Solar, 3650 m, P ~= 64482 Pa)
 */
export const FOUR_REPRESENTATIVE_CLIMATE_SCENES: readonly RepresentativeClimateScene[] = [
  {
    cityId: "guangzhou",
    cityName: "Guangzhou",
    climateLabel: "Hot-Humid Subtropical",
    elevationM: 21,
    environment: {
      air_temperature_c: 35.0,
      mean_radiant_temperature_c: 47.0,
      sky_temperature_c: 24.5,
      relative_humidity_percent: 72,
      wind_speed_m_s: 1.4,
      solar_radiation_w_m2: 860,
      direct_normal_irradiance_w_m2: 620,
      diffuse_horizontal_irradiance_w_m2: 260,
      ground_albedo: 0.2,
      sky_view_factor: 0.5,
      zone_view_separation: 0.5,
      atmospheric_pressure_pa: null,
    },
  },
  {
    cityId: "singapore",
    cityName: "Singapore",
    climateLabel: "Equatorial Humid",
    elevationM: 15,
    environment: {
      air_temperature_c: 32.5,
      mean_radiant_temperature_c: 44.5,
      sky_temperature_c: 23.0,
      relative_humidity_percent: 78,
      wind_speed_m_s: 1.6,
      solar_radiation_w_m2: 830,
      direct_normal_irradiance_w_m2: 560,
      diffuse_horizontal_irradiance_w_m2: 290,
      ground_albedo: 0.2,
      sky_view_factor: 0.5,
      zone_view_separation: 0.5,
      atmospheric_pressure_pa: null,
    },
  },
  {
    cityId: "dubai",
    cityName: "Dubai",
    climateLabel: "Hot-Arid High-Radiation",
    elevationM: 16,
    environment: {
      air_temperature_c: 41.5,
      mean_radiant_temperature_c: 56.0,
      sky_temperature_c: 22.0,
      relative_humidity_percent: 26,
      wind_speed_m_s: 2.1,
      solar_radiation_w_m2: 980,
      direct_normal_irradiance_w_m2: 840,
      diffuse_horizontal_irradiance_w_m2: 160,
      ground_albedo: 0.25,
      sky_view_factor: 0.5,
      zone_view_separation: 0.5,
      atmospheric_pressure_pa: null,
    },
  },
  {
    cityId: "lhasa",
    cityName: "Lhasa",
    climateLabel: "High-Altitude Plateau (3650 m)",
    elevationM: 3650,
    environment: {
      air_temperature_c: 24.5,
      mean_radiant_temperature_c: 41.0,
      sky_temperature_c: -2.0,
      relative_humidity_percent: 32,
      wind_speed_m_s: 2.2,
      solar_radiation_w_m2: 1080,
      direct_normal_irradiance_w_m2: 960,
      diffuse_horizontal_irradiance_w_m2: 140,
      ground_albedo: 0.22,
      sky_view_factor: 0.5,
      zone_view_separation: 0.5,
      atmospheric_pressure_pa: 64504.14,
    },
  },
];

export const DEFAULT_DEMO_PERSON: PersonInput = {
  met: 2.6,
  walking_speed_m_s: 1.1,
  body_mass_kg: 70,
  body_surface_area_m2: 1.8,
  initial_core_temperature_c: 36.8,
  initial_skin_temperature_c: 33.7,
  position: "standing",
};

export const DEFAULT_DEMO_CONTROL_MATERIAL: MaterialInput = {
  name: "Conventional Summer Shirt",
  clothing_insulation_clo: 0.5,
  clothing_area_factor: null,
  evaporative_resistance_m2pa_w: null,
  solar_reflectance: 0.35,
  solar_transmittance: 0.0,
  infrared_emissivity: 0.9,
  infrared_transmittance: 0.0,
  projected_solar_area_factor: 0.25,
};

export const DEFAULT_DEMO_RC_MATERIAL: MaterialInput = {
  name: "TiO2-PLA / PTFE Metafabric",
  clothing_insulation_clo: 0.4,
  clothing_area_factor: null,
  evaporative_resistance_m2pa_w: null,
  solar_reflectance: 0.92,
  solar_transmittance: 0.0,
  infrared_emissivity: 0.95,
  infrared_transmittance: 0.0,
  projected_solar_area_factor: 0.25,
};

export type CanonicalCaseCard = {
  id: string;
  badge: string;
  title: string;
  subtitle: string;
  href: string;
  highlights: string[];
};

export const CANONICAL_CASE_CARDS: readonly CanonicalCaseCard[] = [
  {
    id: "dubai_2h_walk",
    badge: "Forward Transient (§4.2)",
    title: "Dubai Summer Noon 2-Hour Street Walk",
    subtitle: "Hot-arid extreme solar load (met = 2.6, v_walk = 1.1 m/s, 120 min)",
    href: "/simulations/weather?case=dubai_2h_walk",
    highlights: ["ERA5 hourly DNI/DHI + ground balance", "Core/skin/SET* & heat-flux breakdown"],
  },
  {
    id: "guangzhou_august",
    badge: "Inverse Optimization (§4.4)",
    title: "Guangzhou August Minimum Optical Requirement Search",
    subtitle: "Minimum solar reflectance & IR emissivity keeping skin excess <= 0.5 °C·h",
    href: "/optimizations/new?case=guangzhou_august",
    highlights: ["Minimize material demand subject to thermal safety", "2D (rho_sol, eps_LW) requirement map"],
  },
  {
    id: "four_climates_matrix",
    badge: "4-Climate Batch (§4.1)",
    title: "Four Typical Climates Comparative Matrix",
    subtitle: "Guangzhou · Singapore · Dubai · Lhasa synchronized 2-hour batch run",
    href: "/simulations/weather?case=four_climates_matrix",
    highlights: ["Hot-humid vs equatorial vs hot-arid vs 3650 m plateau", "1-click multi-run trajectory overlay"],
  },
  {
    id: "lhasa_plateau_altitude",
    badge: "High-Altitude Physics (§1, §4.1)",
    title: "Lhasa 3650 m Hypobaric Solar Exposure",
    subtitle: "ISA barometric pressure (64.5 kPa) convection & Lewis relation correction",
    href: "/simulations/weather?case=lhasa_plateau_altitude",
    highlights: ["(P/P0)^0.55 reduced air convection", "Enhanced hypobaric sweat evaporation"],
  },
];

export function buildCustomMaterialQuery(
  caseId: WeatherCaseId,
  material: Pick<
    MaterialInput,
    | "name"
    | "solar_reflectance"
    | "infrared_emissivity"
    | "clothing_insulation_clo"
    | "evaporative_resistance_m2pa_w"
  >,
  cityId?: string,
): string {
  const params = new URLSearchParams({
    case: caseId,
    name: material.name,
    rho: String(material.solar_reflectance),
    eps: String(material.infrared_emissivity),
    clo: String(material.clothing_insulation_clo),
  });
  if (material.evaporative_resistance_m2pa_w != null) {
    params.set("re", String(material.evaporative_resistance_m2pa_w));
  }
  if (cityId) {
    params.set("city", cityId);
  }
  return `/simulations/weather?${params.toString()}`;
}

function clampFloat(raw: string | null, min: number, max: number): number | null {
  if (raw === null || raw.trim() === "") return null;
  const parsed = Number(raw);
  if (!Number.isFinite(parsed)) return null;
  return Math.min(max, Math.max(min, parsed));
}

export function applyMaterialOverridesFromParams(
  base: MaterialInput,
  params: {
    name?: string | null;
    rho?: string | null;
    eps?: string | null;
    clo?: string | null;
    re?: string | null;
  },
): MaterialInput {
  const rho = clampFloat(params.rho ?? null, 0, 1);
  const eps = clampFloat(params.eps ?? null, 0, 1);
  const clo = clampFloat(params.clo ?? null, 0, 5);
  const re = clampFloat(params.re ?? null, 0, 1000);
  const maxRho = 1 - (base.solar_transmittance ?? 0);
  const maxEps = 1 - (base.infrared_transmittance ?? 0);

  return {
    ...base,
    name: params.name?.trim() ? params.name.trim().slice(0, 100) : base.name,
    solar_reflectance: rho !== null ? Math.min(rho, maxRho) : base.solar_reflectance,
    infrared_emissivity: eps !== null ? Math.min(eps, maxEps) : base.infrared_emissivity,
    clothing_insulation_clo: clo !== null ? clo : base.clothing_insulation_clo,
    evaporative_resistance_m2pa_w:
      re !== null ? re : base.evaporative_resistance_m2pa_w ?? null,
    infrared_emissivity_window: null,
    material_version_id: null,
  };
}

export function applyWeatherCanonicalCase(
  base: WeatherSimulationRequest,
  caseId: string,
  overrides?: {
    city?: string | null;
    name?: string | null;
    rho?: string | null;
    eps?: string | null;
    clo?: string | null;
    re?: string | null;
  },
): {
  request: WeatherSimulationRequest;
  mode: "single" | "batch_cities";
  batchCities?: string[];
  banner: string;
} | null {
  const rcMaterial = applyMaterialOverridesFromParams(DEFAULT_DEMO_RC_MATERIAL, overrides ?? {});

  if (caseId === "dubai_2h_walk") {
    return {
      mode: "single",
      request: {
        ...base,
        city_id: "dubai",
        start_time_local: "2023-07-15T12:00",
        duration_minutes: 120,
        output_interval_minutes: 1,
        person: { ...DEFAULT_DEMO_PERSON },
        control_material: { ...DEFAULT_DEMO_CONTROL_MATERIAL },
        rc_material: rcMaterial,
        environment_assumptions: { ...DEFAULT_ENVIRONMENT_ASSUMPTIONS },
      },
      banner:
        'Loaded canonical case: "Dubai Summer Noon 2-Hour Street Walk" (met = 2.6, walking_speed = 1.1 m/s). Submit to compute 2-hour transient curves.',
    };
  }

  if (caseId === "four_climates_matrix") {
    return {
      mode: "batch_cities",
      batchCities: [...FOUR_TYPICAL_CLIMATE_CITIES],
      request: {
        ...base,
        city_id: "dubai",
        start_time_local: "2023-07-15T12:00",
        duration_minutes: 120,
        output_interval_minutes: 2,
        person: { ...DEFAULT_DEMO_PERSON },
        control_material: { ...DEFAULT_DEMO_CONTROL_MATERIAL },
        rc_material: rcMaterial,
        environment_assumptions: withElevationPressure(DEFAULT_ENVIRONMENT_ASSUMPTIONS, true),
      },
      banner:
        'Loaded canonical case: "Four Typical Climates Matrix" (Guangzhou, Singapore, Dubai, Lhasa with ISA elevation pressure enabled). Dispatch to compare all four climates.',
    };
  }

  if (caseId === "lhasa_plateau_altitude") {
    return {
      mode: "single",
      request: {
        ...base,
        city_id: "lhasa",
        start_time_local: "2023-07-15T13:00",
        duration_minutes: 120,
        output_interval_minutes: 1,
        person: { ...DEFAULT_DEMO_PERSON },
        control_material: { ...DEFAULT_DEMO_CONTROL_MATERIAL },
        rc_material: rcMaterial,
        environment_assumptions: withElevationPressure(DEFAULT_ENVIRONMENT_ASSUMPTIONS, true),
      },
      banner:
        'Loaded canonical case: "Lhasa 3650 m High-Altitude Plateau Solar Exposure" with ISA barometric pressure correction (P ~= 64.5 kPa).',
    };
  }

  if (caseId === "custom") {
    const cityId = overrides?.city?.trim().toLowerCase() || base.city_id;
    return {
      mode: "single",
      request: {
        ...base,
        city_id: cityId,
        start_time_local: "2023-07-15T12:00",
        duration_minutes: 120,
        person: { ...DEFAULT_DEMO_PERSON },
        control_material: { ...DEFAULT_DEMO_CONTROL_MATERIAL },
        rc_material: rcMaterial,
        environment_assumptions:
          cityId === "lhasa"
            ? withElevationPressure(DEFAULT_ENVIRONMENT_ASSUMPTIONS, true)
            : { ...DEFAULT_ENVIRONMENT_ASSUMPTIONS },
      },
      banner: `Closed-loop handoff from Home Workbench ("${rcMaterial.name}", rho=${rcMaterial.solar_reflectance}, eps=${rcMaterial.infrared_emissivity}, clo=${rcMaterial.clothing_insulation_clo}).`,
    };
  }

  return null;
}

export function applyOptimizationCanonicalCase(
  base: OptimizationCreate,
  caseId: string,
): { request: OptimizationCreate; banner: string } | null {
  if (caseId === "guangzhou_august") {
    return {
      request: {
        ...base,
        name: "Guangzhou August minimum optical requirement search",
        city_id: "guangzhou",
        year: 2023,
        months: [8],
        sample_days_per_month: 3,
        local_start_hour: 12,
        duration_minutes: 120,
        output_interval_minutes: 5,
        skin_threshold_c: 35.0,
        core_threshold_c: 38.0,
        objective: { metric: "material_demand", sense: "minimize" },
        constraints: [
          {
            metric: "skin_excess_degree_hours",
            operator: "<=",
            threshold: 0.5,
            scale: null,
          },
          {
            metric: "peak_core_temperature_c",
            operator: "<=",
            threshold: 38.0,
            scale: null,
          },
        ],
        requirement_map: {
          x_variable: "solar_reflectance",
          y_variable: "infrared_emissivity",
          resolution: 11,
        },
      },
      banner:
        'Loaded canonical inverse-design case (§4.4): "Guangzhou August Minimum Optical Requirement Search" — minimizes material manufacturing demand subject to skin excess <= 0.5 °C·h and peak core <= 38.0 °C.',
    };
  }
  return null;
}
