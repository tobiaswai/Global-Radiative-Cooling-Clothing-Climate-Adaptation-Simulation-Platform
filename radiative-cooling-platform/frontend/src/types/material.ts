import type { ParameterSource } from "@/types/simulation";

export type MaterialMode =
  | "ordinary"
  | "opaque_emitter"
  | "infrared_transparent"
  | "hybrid";

export type SpectrumType =
  | "solar_reflectance"
  | "solar_transmittance"
  | "mir_emissivity"
  | "mir_transmittance";

export type SpectrumPoint = {
  wavelength_um: number;
  value: number;
};

export type InitialSpectrumPayload = {
  spectrum_type: SpectrumType;
  points: SpectrumPoint[];
  minimum_wavelength_um: number;
  maximum_wavelength_um: number;
  original_filename: string;
  file_checksum_sha256: string;
};

export type MaterialVersionInput = {
  mode: MaterialMode;
  clothing_insulation_clo: number;
  /** Stage 3: f_cl in [1, 2]; `null` = derived from clo by the backend. */
  clothing_area_factor: number | null;
  evaporative_resistance_m2pa_w: number | null;
  solar_reflectance: number;
  solar_transmittance: number;
  infrared_emissivity: number;
  infrared_transmittance: number;
  projected_solar_area_factor: number;
  absorbed_solar_to_body_fraction?: number;
  areal_density_g_m2: number | null;
  specific_heat_j_kgk: number | null;
  source_type: string;
  source_reference: string | null;
  notes: string | null;
  parameter_sources?: Record<string, ParameterSource> | null;
  infrared_emissivity_window?: number | null;
  infrared_emissivity_ground_facing?: number | null;
  copy_spectra_from_version_id?: string | null;
};

export type MaterialCreate = {
  name: string;
  slug: string;
  description: string | null;
  institution: string | null;
  initial_version: MaterialVersionInput;
  initial_spectra?: InitialSpectrumPayload[] | null;
};

export type SpectrumSummary = {
  id: string;
  spectrum_type: string;
  wavelength_unit: string;
  point_count: number;
  minimum_wavelength_um: number;
  maximum_wavelength_um: number;
  original_filename: string;
  file_checksum_sha256: string;
  created_at: string;
};

export type MaterialVersion = MaterialVersionInput & {
  id: string;
  material_id: string;
  version_number: number;
  created_at: string;
  spectra: SpectrumSummary[];
};

export type Material = {
  id: string;
  name: string;
  slug: string;
  description: string | null;
  institution: string | null;
  is_archived: boolean;
  created_at: string;
  updated_at: string;
  versions: MaterialVersion[];
};

export type MaterialListItem = {
  id: string;
  name: string;
  slug: string;
  institution: string | null;
  is_archived: boolean;
  latest_version_number: number | null;
  created_at: string;
  latest_mode?: string | null;
  clothing_insulation_clo?: number | null;
  solar_reflectance?: number | null;
  infrared_emissivity?: number | null;
  infrared_emissivity_window?: number | null;
  infrared_transmittance?: number | null;
};

export type MaterialListResponse = {
  items: MaterialListItem[];
  total: number;
  limit: number;
  offset: number;
};

export type MaterialVersionListItem = {
  id: string;
  material_id: string;
  material_name: string;
  material_slug: string;
  version_number: number;
  mode: string;
  clothing_insulation_clo: number;
  evaporative_resistance_m2pa_w: number | null;
  clothing_area_factor: number | null;
  solar_reflectance: number;
  solar_transmittance: number;
  infrared_emissivity: number;
  infrared_transmittance: number;
  source_type: string;
  is_archived: boolean;
  created_at: string;
  infrared_emissivity_window?: number | null;
  infrared_emissivity_ground_facing?: number | null;
};

export type MaterialVersionListResponse = {
  items: MaterialVersionListItem[];
  total: number;
  limit: number;
  offset: number;
};

/** PATCH /materials/{id}. Omit a key to keep it; null clears optional text. */
export type MaterialUpdate = {
  name?: string;
  description?: string | null;
  institution?: string | null;
  is_archived?: boolean;
};

export type SpectrumBandSummary = {
  spectrum_type: string;
  temperature_k: number;
  window_lower_um: number;
  window_upper_um: number;
  measured_lower_um: number;
  measured_upper_um: number;
  window_average: number | null;
  window_coverage: number;
  broadband_average: number | null;
  broadband_coverage: number;
  outside_window_average: number | null;
};

export type SolarSpectrumType = "solar_reflectance" | "solar_transmittance";

export type SolarSpectrumBandSummary = {
  spectrum_type: SolarSpectrumType;
  reference_spectrum: string;
  solar_lower_um: number;
  solar_upper_um: number;
  measured_lower_um: number;
  measured_upper_um: number;
  solar_weighted_average: number | null;
  solar_coverage: number;
  uv_average: number | null;
  uv_coverage: number;
  visible_average: number | null;
  visible_coverage: number;
  nir_average: number | null;
  nir_coverage: number;
  usable_for_version: boolean;
};

export type SpectralOpticalDerivation = {
  material_version_id: string;
  version_number: number;
  temperature_k: number;
  minimum_solar_coverage: number;
  minimum_ir_window_coverage: number;
  solar_reflectance_summary: SolarSpectrumBandSummary | null;
  solar_transmittance_summary: SolarSpectrumBandSummary | null;
  mir_emissivity_summary: SpectrumBandSummary | null;
  mir_transmittance_summary: SpectrumBandSummary | null;
  derived_fields: Record<string, number>;
  derived_provenance: Record<string, ParameterSource>;
  usable: boolean;
  warnings: string[];
};

export type StandaloneSpectralDerivationResponse = {
  derivation: SpectralOpticalDerivation;
  spectra: InitialSpectrumPayload[];
};

export type MaterialPresetCategory = "baseline" | "radiative_cooling";

export type MaterialPresetItem = {
  slug: string;
  name: string;
  category: MaterialPresetCategory;
  institution: string;
  citation: string;
  description: string;
  initial_version: MaterialVersionInput;
};

export type MaterialPresetSeedResponse = {
  created_count: number;
  existing_count: number;
  created_slugs: string[];
  existing_slugs: string[];
  items: MaterialListItem[];
};