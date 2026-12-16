/**
 * Stage 22 (ADR 0022): pure helpers for the multi-source weather pipeline.
 * No React and no network access, so everything here is unit-tested.
 */
import type { EnvironmentAssumptions } from "@/types/simulation";
import type { CustomSiteCreate, WeatherPrefetchStatus, WeatherSourceId } from "@/types/weather";

/** Mirrors DEFAULT_WEATHER_SOURCE in the backend. */
export const DEFAULT_WEATHER_SOURCE: WeatherSourceId = "open_meteo_era5";

export const WEATHER_SOURCE_IDS: WeatherSourceId[] = [
  "open_meteo_era5",
  "nasa_power",
  "open_meteo_forecast",
];

export const WEATHER_SOURCE_LABELS: Record<WeatherSourceId, string> = {
  open_meteo_era5: "ERA5 via Open-Meteo (default)",
  nasa_power: "NASA POWER (MERRA-2 / CERES)",
  open_meteo_forecast: "Open-Meteo Forecast (near-real-time NWP)",
};

/** Label for any source id, including ids the frontend does not know yet. */
export function weatherSourceLabel(source: string | null | undefined): string {
  if (!source) return WEATHER_SOURCE_LABELS[DEFAULT_WEATHER_SOURCE];
  return WEATHER_SOURCE_LABELS[source as WeatherSourceId] ?? source;
}

/** The backend omits `weather_source` when it is the default; missing means ERA5. */
export function effectiveWeatherSource(
  assumptions: Partial<EnvironmentAssumptions> | null | undefined,
): WeatherSourceId {
  return assumptions?.weather_source ?? DEFAULT_WEATHER_SOURCE;
}

/**
 * Copy of `assumptions` with the given source. The key is removed for the default source so
 * that requests (and stored defaults) look exactly like those made before Stage 22.
 */
export function withWeatherSource<T extends Partial<EnvironmentAssumptions>>(
  assumptions: T,
  source: WeatherSourceId,
): T {
  const copy = { ...assumptions };
  if (source === DEFAULT_WEATHER_SOURCE) {
    delete copy.weather_source;
  } else {
    copy.weather_source = source;
  }
  return copy;
}

// ---------------------------------------------------------------------------
// Custom sites
// ---------------------------------------------------------------------------

export const SITE_ID_PATTERN = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
export const CLIMATE_TYPE_PATTERN = /^[a-z0-9_]{1,40}$/;
export const SITE_ID_MAX_LENGTH = 40;

/** "São Paulo (Centro)" -> "sao-paulo-centro"; at most 40 characters. */
export function slugifySiteId(name: string): string {
  return name
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, SITE_ID_MAX_LENGTH)
    .replace(/-+$/g, "");
}

/** Form state of the add-site form; numeric inputs are kept as strings while editing. */
export type SiteForm = {
  id: string;
  name: string;
  country: string;
  latitude: string;
  longitude: string;
  elevation_m: string;
  timezone: string;
  climate_type: string;
  note: string;
};

export type SiteFormErrors = Partial<Record<keyof SiteForm, string>>;

export const EMPTY_SITE_FORM: SiteForm = {
  id: "",
  name: "",
  country: "",
  latitude: "",
  longitude: "",
  elevation_m: "0",
  timezone: "",
  climate_type: "unspecified",
  note: "",
};

function parseNumber(raw: string): number | null {
  if (raw.trim() === "") return null;
  const value = Number(raw);
  return Number.isFinite(value) ? value : null;
}

function checkRange(
  raw: string,
  label: string,
  min: number,
  max: number,
): string | undefined {
  if (raw.trim() === "") return `${label} is required.`;
  const value = parseNumber(raw);
  if (value === null) return `${label} must be a number.`;
  if (value < min || value > max) return `${label} must be between ${min} and ${max}.`;
  return undefined;
}

/** Client-side mirror of CustomSiteCreate validation. Empty object = valid. */
export function validateSiteForm(form: SiteForm): SiteFormErrors {
  const errors: SiteFormErrors = {};
  const id = form.id.trim();

  if (!id) errors.id = "Site id is required.";
  else if (id.length < 2 || id.length > SITE_ID_MAX_LENGTH) {
    errors.id = `Site id must be 2–${SITE_ID_MAX_LENGTH} characters.`;
  } else if (!SITE_ID_PATTERN.test(id)) {
    errors.id = "Use lowercase letters and digits separated by single hyphens.";
  }

  if (!form.name.trim()) errors.name = "Name is required.";
  if (!form.country.trim()) errors.country = "Country is required.";

  const latitude = checkRange(form.latitude, "Latitude", -90, 90);
  if (latitude) errors.latitude = latitude;
  const longitude = checkRange(form.longitude, "Longitude", -180, 180);
  if (longitude) errors.longitude = longitude;
  const elevation = checkRange(form.elevation_m, "Elevation", -430, 8850);
  if (elevation) errors.elevation_m = elevation;

  const timezone = form.timezone.trim();
  if (!timezone) errors.timezone = "Timezone is required.";
  else if (!/^[A-Za-z_]+(?:\/[A-Za-z0-9_+-]+)*$/.test(timezone) && timezone !== "UTC") {
    errors.timezone = "Use an IANA timezone such as Europe/Berlin.";
  }

  const climate = form.climate_type.trim();
  if (climate && !CLIMATE_TYPE_PATTERN.test(climate)) {
    errors.climate_type = "Use lowercase letters, digits and underscores (max 40).";
  }

  return errors;
}

/** Converts a valid form into the request body. Call validateSiteForm first. */
export function siteFormToCreate(form: SiteForm): CustomSiteCreate {
  const note = form.note.trim();
  return {
    id: form.id.trim(),
    name: form.name.trim(),
    country: form.country.trim(),
    latitude: Number(form.latitude),
    longitude: Number(form.longitude),
    elevation_m: Number(form.elevation_m),
    timezone: form.timezone.trim(),
    climate_type: form.climate_type.trim() || "unspecified",
    note: note ? note : null,
  };
}

// ---------------------------------------------------------------------------
// Prefetch and catalog
// ---------------------------------------------------------------------------

export const PREFETCH_MAX_MONTHS = 24;
export const PREFETCH_MAX_CITIES = 30;

function parseMonth(value: string): number | null {
  const match = /^(\d{4})-(\d{2})$/.exec(value);
  if (!match) return null;
  const month = Number(match[2]);
  if (month < 1 || month > 12) return null;
  return Number(match[1]) * 12 + (month - 1);
}

/** Number of months in the inclusive range "YYYY-MM".."YYYY-MM"; 0 if invalid or reversed. */
export function monthRange(start: string, end: string): number {
  const a = parseMonth(start);
  const b = parseMonth(end);
  if (a === null || b === null || b < a) return 0;
  return b - a + 1;
}

/** 1536 -> "1.5 KB" (binary units). */
export function formatBytes(bytes: number | null | undefined): string {
  if (bytes == null || !Number.isFinite(bytes) || bytes < 0) return "—";
  const units = ["B", "KB", "MB", "GB", "TB"];
  let value = bytes;
  let unit = 0;
  while (value >= 1024 && unit < units.length - 1) {
    value /= 1024;
    unit += 1;
  }
  return unit === 0 ? `${value} B` : `${value.toFixed(1)} ${units[unit]}`;
}

const TERMINAL_PREFETCH_STATES = new Set(["SUCCESS", "FAILURE", "REVOKED"]);

export function isPrefetchTerminal(state: string | null | undefined): boolean {
  return !!state && TERMINAL_PREFETCH_STATES.has(state.toUpperCase());
}

/** Percent complete, 0–100. A finished task always reports 100. */
export function prefetchProgress(
  status: Pick<WeatherPrefetchStatus, "done" | "total" | "state"> | null | undefined,
): number {
  if (!status) return 0;
  if (isPrefetchTerminal(status.state) && status.state.toUpperCase() === "SUCCESS") return 100;
  if (!status.total || status.total <= 0) return 0;
  const percent = Math.round((status.done / status.total) * 100);
  return Math.min(100, Math.max(0, percent));
}

// ---------------------------------------------------------------------------
// Source comparison
// ---------------------------------------------------------------------------

export type AgreementTone = "good" | "fair" | "poor" | "none";

/** Classify agreement by |r|: ≥ 0.9 good, ≥ 0.7 fair, otherwise poor; no r -> none. */
export function agreementTone(row: { pearson_r: number | null | undefined }): AgreementTone {
  const r = row.pearson_r;
  if (r == null || !Number.isFinite(r)) return "none";
  const magnitude = Math.abs(r);
  if (magnitude >= 0.9) return "good";
  if (magnitude >= 0.7) return "fair";
  return "poor";
}

export const AGREEMENT_TONE_CLASS: Record<AgreementTone, string> = {
  good: "text-emerald-300",
  fair: "text-amber-300",
  poor: "text-red-300",
  none: "text-slate-500",
};

function pad(value: number): string {
  return String(value).padStart(2, "0");
}

/** July 1–31 of the previous calendar year: complete in every reanalysis source. */
export function defaultComparisonWindow(now: Date = new Date()): { start: string; end: string } {
  if (Number.isNaN(now.getTime())) throw new Error("Invalid date");
  const year = now.getFullYear() - 1;
  return { start: `${year}-07-01`, end: `${year}-07-31` };
}

/** Months of the previous calendar year for the prefetch form, e.g. 2025-06..2025-08. */
export function defaultPrefetchMonths(now: Date = new Date()): { start: string; end: string } {
  if (Number.isNaN(now.getTime())) throw new Error("Invalid date");
  const year = now.getFullYear() - 1;
  return { start: `${year}-${pad(6)}`, end: `${year}-${pad(8)}` };
}

/** Inclusive day count between two "YYYY-MM-DD" dates; 0 if invalid or reversed. */
export function daySpan(start: string, end: string): number {
  const a = Date.parse(`${start}T00:00:00Z`);
  const b = Date.parse(`${end}T00:00:00Z`);
  if (!Number.isFinite(a) || !Number.isFinite(b) || b < a) return 0;
  return Math.round((b - a) / 86_400_000) + 1;
}

export const COMPARISON_MAX_DAYS = 366;
