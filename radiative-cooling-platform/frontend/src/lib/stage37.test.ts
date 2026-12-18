import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";

import {
  getGlobalBatchEventsUrl,
  getSimulationEventsUrl,
  getWeatherHistoryExportUrl,
} from "@/lib/api-client";
import {
  API_TOKEN_STORAGE_KEY,
  apiFetch,
  getStoredApiToken,
  mergeAuthHeaders,
  setStoredApiToken,
  subscribeApiToken,
  withAccessToken,
} from "@/lib/api-fetch";

describe("Stage 37 optional API access token transport", () => {
  const store = new Map<string, string>();

  beforeEach(() => {
    store.clear();
    vi.stubGlobal("window", {
      localStorage: {
        getItem: (key: string) => store.get(key) ?? null,
        setItem: (key: string, val: string) => {
          store.set(key, val);
        },
        removeItem: (key: string) => {
          store.delete(key);
        },
      },
      dispatchEvent: vi.fn(),
      addEventListener: vi.fn(),
      removeEventListener: vi.fn(),
    });
  });

  afterEach(() => {
    vi.unstubAllGlobals();
    vi.restoreAllMocks();
  });

  it("acts as a strict pass-through when no token is configured", () => {
    expect(getStoredApiToken()).toBe("");
    const plainUrl = "http://localhost:8000/api/v1/global-batches/abc/events";
    expect(withAccessToken(plainUrl)).toBe(plainUrl);

    const originalHeaders = { "Content-Type": "application/json" };
    expect(mergeAuthHeaders(originalHeaders)).toBe(originalHeaders);
    expect(getSimulationEventsUrl("job-123")).toBe(
      "http://localhost:8000/api/v1/simulations/jobs/job-123/events",
    );
  });

  it("attaches Bearer headers and ?access_token= query params when configured", async () => {
    const listener = vi.fn();
    const unsubscribe = subscribeApiToken(listener);

    setStoredApiToken("  lab-shared-secret-2026  ");
    expect(store.get(API_TOKEN_STORAGE_KEY)).toBe("lab-shared-secret-2026");
    expect(getStoredApiToken()).toBe("lab-shared-secret-2026");
    expect(listener).toHaveBeenCalledTimes(1);

    expect(getGlobalBatchEventsUrl("batch-1")).toBe(
      "http://localhost:8000/api/v1/global-batches/batch-1/events?access_token=lab-shared-secret-2026",
    );
    expect(
      getWeatherHistoryExportUrl(
        "lhasa",
        "2023-07-15T12:00",
        180,
        "open_meteo_era5",
        "parquet",
      ),
    ).toContain("&access_token=lab-shared-secret-2026");

    // Hash fragment preservation
    expect(withAccessToken("http://localhost:8000/export#section")).toBe(
      "http://localhost:8000/export?access_token=lab-shared-secret-2026#section",
    );

    const fetchMock = vi.fn().mockResolvedValue(new Response("{}", { status: 200 }));
    vi.stubGlobal("fetch", fetchMock);

    await apiFetch("http://localhost:8000/api/v1/ops/status", {
      headers: { "X-Custom": "1" },
    });
    expect(fetchMock).toHaveBeenCalledTimes(1);
    const [, passedInit] = fetchMock.mock.calls[0] as [string, RequestInit];
    const headersRecord = passedInit.headers as Record<string, string>;
    expect(headersRecord.authorization).toBe("Bearer lab-shared-secret-2026");
    expect(headersRecord["x-custom"]).toBe("1");

    setStoredApiToken(null);
    expect(getStoredApiToken()).toBe("");
    unsubscribe();
  });
});
