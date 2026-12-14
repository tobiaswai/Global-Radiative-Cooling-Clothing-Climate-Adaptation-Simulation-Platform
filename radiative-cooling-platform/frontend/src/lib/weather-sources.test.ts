import { describe, expect, it } from "vitest";

import {
  DEFAULT_WEATHER_SOURCE,
  EMPTY_SITE_FORM,
  WEATHER_SOURCE_LABELS,
  agreementTone,
  daySpan,
  defaultComparisonWindow,
  defaultPrefetchMonths,
  effectiveWeatherSource,
  formatBytes,
  isPrefetchTerminal,
  monthRange,
  prefetchProgress,
  siteFormToCreate,
  slugifySiteId,
  validateSiteForm,
  weatherSourceLabel,
  withWeatherSource,
  type SiteForm,
} from "@/lib/weather-sources";
import { DEFAULT_ENVIRONMENT_ASSUMPTIONS } from "@/lib/environment-assumptions";

const VALID_FORM: SiteForm = {
  ...EMPTY_SITE_FORM,
  id: "test-site",
  name: "Test Site",
  country: "Germany",
  latitude: "52.5",
  longitude: "13.4",
  elevation_m: "34",
  timezone: "Europe/Berlin",
};

describe("weather source selection", () => {
  it("defaults to ERA5 via Open-Meteo", () => {
    expect(DEFAULT_WEATHER_SOURCE).toBe("open_meteo_era5");
    expect(WEATHER_SOURCE_LABELS.nasa_power).toContain("NASA POWER");
  });

  it("treats a missing weather_source as the default", () => {
    expect(effectiveWeatherSource(DEFAULT_ENVIRONMENT_ASSUMPTIONS)).toBe("open_meteo_era5");
    expect(effectiveWeatherSource(null)).toBe("open_meteo_era5");
    expect(effectiveWeatherSource({ weather_source: "nasa_power" })).toBe("nasa_power");
  });

  it("adds the key for non-default sources and removes it for the default", () => {
    const nasa = withWeatherSource(DEFAULT_ENVIRONMENT_ASSUMPTIONS, "nasa_power");
    expect(nasa.weather_source).toBe("nasa_power");
    expect(DEFAULT_ENVIRONMENT_ASSUMPTIONS).not.toHaveProperty("weather_source");

    const back = withWeatherSource(nasa, "open_meteo_era5");
    expect(back).not.toHaveProperty("weather_source");
    expect(nasa.weather_source).toBe("nasa_power");
    expect(back).toEqual(DEFAULT_ENVIRONMENT_ASSUMPTIONS);
  });

  it("labels unknown sources with their id", () => {
    expect(weatherSourceLabel(undefined)).toBe(WEATHER_SOURCE_LABELS.open_meteo_era5);
    expect(weatherSourceLabel("nasa_power")).toBe(WEATHER_SOURCE_LABELS.nasa_power);
    expect(weatherSourceLabel("future_source")).toBe("future_source");
  });
});

describe("slugifySiteId", () => {
  it("lowercases, strips accents and joins words with hyphens", () => {
    expect(slugifySiteId("São Paulo (Centro)")).toBe("sao-paulo-centro");
    expect(slugifySiteId("  Rooftop #2  ")).toBe("rooftop-2");
    expect(slugifySiteId("Zürich--Oerlikon")).toBe("zurich-oerlikon");
  });

  it("truncates to 40 characters without a trailing hyphen", () => {
    const slug = slugifySiteId(`${"a".repeat(39)} b`);
    expect(slug.length).toBeLessThanOrEqual(40);
    expect(slug.endsWith("-")).toBe(false);
  });

  it("returns an empty string when nothing usable remains", () => {
    expect(slugifySiteId("\u6771\u4eac")).toBe("");
  });
});

describe("validateSiteForm", () => {
  it("accepts a valid form", () => {
    expect(validateSiteForm(VALID_FORM)).toEqual({});
  });

  it("requires id, name, country, coordinates and timezone", () => {
    const errors = validateSiteForm({ ...EMPTY_SITE_FORM, elevation_m: "" });
    expect(Object.keys(errors).sort()).toEqual(
      ["country", "elevation_m", "id", "latitude", "longitude", "name", "timezone"].sort(),
    );
  });

  it("enforces the id pattern and length", () => {
    expect(validateSiteForm({ ...VALID_FORM, id: "Bad_Id" }).id).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, id: "a--b" }).id).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, id: "-ab" }).id).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, id: "a" }).id).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, id: "a".repeat(41) }).id).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, id: "ab-12" }).id).toBeUndefined();
  });

  it("enforces coordinate and elevation bounds", () => {
    expect(validateSiteForm({ ...VALID_FORM, latitude: "90.1" }).latitude).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, latitude: "-90" }).latitude).toBeUndefined();
    expect(validateSiteForm({ ...VALID_FORM, longitude: "-180.5" }).longitude).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, longitude: "abc" }).longitude).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, elevation_m: "-431" }).elevation_m).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, elevation_m: "8851" }).elevation_m).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, elevation_m: "8850" }).elevation_m).toBeUndefined();
  });

  it("checks timezone and climate type shape", () => {
    expect(validateSiteForm({ ...VALID_FORM, timezone: "Not a zone" }).timezone).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, timezone: "UTC" }).timezone).toBeUndefined();
    expect(
      validateSiteForm({ ...VALID_FORM, timezone: "America/Argentina/Buenos_Aires" }).timezone,
    ).toBeUndefined();
    expect(validateSiteForm({ ...VALID_FORM, climate_type: "Hot Arid" }).climate_type).toBeDefined();
    expect(validateSiteForm({ ...VALID_FORM, climate_type: "hot_arid" }).climate_type).toBeUndefined();
  });

  it("converts a valid form into a request body", () => {
    expect(siteFormToCreate({ ...VALID_FORM, climate_type: "", note: "  " })).toEqual({
      id: "test-site",
      name: "Test Site",
      country: "Germany",
      latitude: 52.5,
      longitude: 13.4,
      elevation_m: 34,
      timezone: "Europe/Berlin",
      climate_type: "unspecified",
      note: null,
    });
  });
});

describe("monthRange", () => {
  it("counts months inclusively across years", () => {
    expect(monthRange("2025-06", "2025-08")).toBe(3);
    expect(monthRange("2024-11", "2025-02")).toBe(4);
    expect(monthRange("2025-01", "2025-01")).toBe(1);
  });

  it("returns 0 for reversed or malformed input", () => {
    expect(monthRange("2025-08", "2025-06")).toBe(0);
    expect(monthRange("2025-13", "2026-01")).toBe(0);
    expect(monthRange("", "2025-01")).toBe(0);
  });
});

describe("formatBytes", () => {
  it("uses binary units", () => {
    expect(formatBytes(0)).toBe("0 B");
    expect(formatBytes(512)).toBe("512 B");
    expect(formatBytes(1536)).toBe("1.5 KB");
    expect(formatBytes(5 * 1024 * 1024)).toBe("5.0 MB");
    expect(formatBytes(3 * 1024 ** 3)).toBe("3.0 GB");
  });

  it("returns a dash for missing or invalid values", () => {
    expect(formatBytes(null)).toBe("—");
    expect(formatBytes(-1)).toBe("—");
    expect(formatBytes(Number.NaN)).toBe("—");
  });
});

describe("prefetch status", () => {
  it("recognises terminal Celery states", () => {
    expect(isPrefetchTerminal("SUCCESS")).toBe(true);
    expect(isPrefetchTerminal("FAILURE")).toBe(true);
    expect(isPrefetchTerminal("REVOKED")).toBe(true);
    expect(isPrefetchTerminal("PROGRESS")).toBe(false);
    expect(isPrefetchTerminal("PENDING")).toBe(false);
    expect(isPrefetchTerminal(undefined)).toBe(false);
  });

  it("computes a clamped percentage", () => {
    expect(prefetchProgress(null)).toBe(0);
    expect(prefetchProgress({ state: "PENDING", done: 0, total: 0 })).toBe(0);
    expect(prefetchProgress({ state: "PROGRESS", done: 1, total: 3 })).toBe(33);
    expect(prefetchProgress({ state: "PROGRESS", done: 5, total: 3 })).toBe(100);
    expect(prefetchProgress({ state: "SUCCESS", done: 0, total: 0 })).toBe(100);
    expect(prefetchProgress({ state: "FAILURE", done: 1, total: 4 })).toBe(25);
  });
});

describe("agreementTone", () => {
  it("classifies by the magnitude of Pearson r", () => {
    expect(agreementTone({ pearson_r: 0.95 })).toBe("good");
    expect(agreementTone({ pearson_r: -0.92 })).toBe("good");
    expect(agreementTone({ pearson_r: 0.9 })).toBe("good");
    expect(agreementTone({ pearson_r: 0.75 })).toBe("fair");
    expect(agreementTone({ pearson_r: 0.7 })).toBe("fair");
    expect(agreementTone({ pearson_r: 0.4 })).toBe("poor");
    expect(agreementTone({ pearson_r: null })).toBe("none");
  });
});

describe("date windows", () => {
  it("uses July of the previous year for comparisons", () => {
    expect(defaultComparisonWindow(new Date("2026-03-01T00:00:00"))).toEqual({
      start: "2025-07-01",
      end: "2025-07-31",
    });
  });

  it("uses summer months of the previous year for prefetch", () => {
    expect(defaultPrefetchMonths(new Date("2026-03-01T00:00:00"))).toEqual({
      start: "2025-06",
      end: "2025-08",
    });
  });

  it("counts days inclusively", () => {
    expect(daySpan("2025-07-01", "2025-07-31")).toBe(31);
    expect(daySpan("2025-07-01", "2025-07-01")).toBe(1);
    expect(daySpan("2025-07-02", "2025-07-01")).toBe(0);
    expect(daySpan("bad", "2025-07-01")).toBe(0);
  });

  it("rejects invalid dates", () => {
    expect(() => defaultComparisonWindow(new Date("nope"))).toThrow();
  });
});
