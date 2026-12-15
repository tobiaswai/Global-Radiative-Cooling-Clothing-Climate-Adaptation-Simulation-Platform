/**
 * Stage 22 (ADR 0022): multi-source weather pipeline.
 * Mirrors app/schemas/weather_pipeline.py, site.py and weather_comparison.py.
 */
import type { City, EnvironmentAssumptions } from "@/types/simulation";

export type WeatherSourceId = "open_meteo_era5" | "nasa_power" | "open_meteo_forecast";

export type WeatherSourceInfo = {
  id: WeatherSourceId;
  label: string;
  short_label: string;
  provider: string;
  dataset: string;
  model: string;
  attribution: string;
  first_date: string | null;
  latency_days: number;
  native_resolution: string;
  time_convention: string;
  provides_longwave: boolean;
  notes: string[];
  default: boolean;
};

export type CustomSite = {
  id: string;
  name: string;
  country: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  climate_type: string;
  note: string | null;
  created_at: string;
  archived_at: string | null;
};

export type CustomSiteCreate = {
  id: string;
  name: string;
  country: string;
  latitude: number;
  longitude: number;
  elevation_m: number;
  timezone: string;
  climate_type: string;
  note?: string | null;
};

export type CustomSiteCreated = CustomSite & { warnings: string[] };

export type CustomSiteList = { sites: CustomSite[] };

export type WeatherCatalogEntry = {
  cache_file: string;
  source: string;
  city_id: string;
  start_date: string | null;
  end_date: string | null;
  variables: string[];
  payload_sha256: string | null;
  point_count: number;
  gap_count: number;
  missing_steps: number;
  first_timestamp: string | null;
  last_timestamp: string | null;
  byte_size: number;
  recorded_at: string;
};

export type WeatherCatalogResponse = {
  entries: WeatherCatalogEntry[];
  total_bytes: number;
  unindexed_payloads: number;
};

export type WeatherCatalogFilters = {
  cityId?: string;
  source?: string;
};

export type PrefetchEnvironmentPreset = "open_ground_physical" | "legacy_stage1";

export type WeatherPrefetchCreate = {
  city_ids: string[];
  source: WeatherSourceId;
  /** "YYYY-MM" */
  start_month: string;
  /** "YYYY-MM" */
  end_month: string;
  environment_preset?: PrefetchEnvironmentPreset;
  local_start_hour?: number;
  duration_minutes?: number;
};

export type WeatherPrefetchSubmitted = {
  task_id: string;
  total_items: number;
};

export type WeatherPrefetchItemStatus = "downloaded" | "cached" | "failed";

export type WeatherPrefetchItem = {
  city_id: string;
  source: string;
  year: number;
  month: number;
  status: WeatherPrefetchItemStatus;
  point_count: number | null;
  gap_count: number | null;
  payload_sha256: string | null;
  error: string | null;
};

export type WeatherPrefetchSummary = {
  total?: number;
  downloaded?: number;
  cached?: number;
  failed?: number;
};

export type WeatherPrefetchStatus = {
  task_id: string;
  /** Celery state: PENDING, STARTED, PROGRESS, SUCCESS, FAILURE, REVOKED, ... */
  state: string;
  done: number;
  total: number;
  items: WeatherPrefetchItem[];
  summary: WeatherPrefetchSummary;
  error: string | null;
};

export type WeatherComparisonCreate = {
  city_id: string;
  /** "YYYY-MM-DD" */
  start_date: string;
  /** "YYYY-MM-DD", at most 62 days after start_date. */
  end_date: string;
  sources?: [WeatherSourceId, WeatherSourceId];
  environment_assumptions?: EnvironmentAssumptions;
};

export type VariableAgreement = {
  variable: string;
  unit: string;
  n: number;
  mean_a: number | null;
  mean_b: number | null;
  bias_b_minus_a: number | null;
  mae: number | null;
  rmse: number | null;
  pearson_r: number | null;
  note: string | null;
};

export type LagCorrelation = {
  lag_hours: number;
  n: number;
  pearson_r: number | null;
};

export type SkyLongwaveCheck = {
  source: string;
  sky_method: string;
  n: number;
  mean_model_w_m2: number | null;
  mean_reference_w_m2: number | null;
  bias_w_m2: number | null;
  rmse_w_m2: number | null;
  pearson_r: number | null;
};

export type WeatherComparisonResponse = {
  city: City;
  start_date: string;
  end_date: string;
  sources: string[];
  aligned_hours: number;
  variables: VariableAgreement[];
  ghi_lag: LagCorrelation[];
  ghi_best_lag_hours: number | null;
  reference_longwave_source: string | null;
  sky_longwave: SkyLongwaveCheck[];
  payload_sha256: Record<string, string | null>;
  substitutions: Record<string, string[]>;
  warnings: string[];
};

export const MAX_WEATHER_HISTORY_MINUTES = 527040;
export const WEATHER_BEAT_POLL_SECONDS = 300;
export type WeatherRefreshMode = "latest_complete_month" | "recent_7d";

export type WeatherRefreshConfigResponse = {
  scheduled_enabled: boolean;
  interval_seconds: number;
  configured_city_ids: string[];
  configured_sources: string[];
  default_on_demand_city_ids: string[];
  latest_complete_month_by_source: Record<string, string>;
  recent_window_days: number;
  override_active?: boolean;
  last_scheduled_refresh_at?: string | null;
  beat_poll_seconds?: number;
};

export type WeatherRefreshConfigUpdate = {
  scheduled_enabled: boolean;
  interval_seconds: number;
  configured_city_ids: string[];
  configured_sources: WeatherSourceId[];
};

export type WeatherRefreshCreate = {
  city_ids?: string[] | null;
  sources: WeatherSourceId[];
  mode?: WeatherRefreshMode;
  environment_preset?: PrefetchEnvironmentPreset;
  force_overwrite?: boolean;
};

export type WeatherRefreshResponse = {
  mode: WeatherRefreshMode;
  refreshed_at: string;
  items: WeatherPrefetchItem[];
  summary: WeatherPrefetchSummary;
};
