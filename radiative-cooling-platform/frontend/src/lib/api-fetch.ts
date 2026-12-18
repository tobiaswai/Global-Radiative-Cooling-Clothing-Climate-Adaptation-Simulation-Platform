/**
 * Centralized optional API access token storage and transport helpers (Stage 37 / ADR 0037).
 *
 * When no token is configured in localStorage or NEXT_PUBLIC_API_ACCESS_TOKEN,
 * `apiFetch` and `withAccessToken` behave as strict pass-throughs with zero
 * header or query-string mutation.
 */

export const API_TOKEN_STORAGE_KEY = "rc_api_access_token";
export const API_TOKEN_CHANGED_EVENT = "rc:api-token-changed";

const listeners = new Set<() => void>();

function readLocalStorageToken(): string {
  if (typeof window === "undefined") {
    return "";
  }
  try {
    return (window.localStorage?.getItem(API_TOKEN_STORAGE_KEY) ?? "").trim();
  } catch {
    return "";
  }
}

export function getStoredApiToken(): string {
  const stored = readLocalStorageToken();
  if (stored) {
    return stored;
  }
  return (process.env.NEXT_PUBLIC_API_ACCESS_TOKEN ?? "").trim();
}

export function hasCustomStoredApiToken(): boolean {
  return readLocalStorageToken().length > 0;
}

export function setStoredApiToken(token: string | null | undefined): void {
  const trimmed = (token ?? "").trim();
  if (typeof window !== "undefined") {
    try {
      if (trimmed) {
        window.localStorage?.setItem(API_TOKEN_STORAGE_KEY, trimmed);
      } else {
        window.localStorage?.removeItem(API_TOKEN_STORAGE_KEY);
      }
      window.dispatchEvent(new CustomEvent(API_TOKEN_CHANGED_EVENT));
    } catch {
      // Ignore storage write failures in restricted environments.
    }
  }
  for (const listener of listeners) {
    listener();
  }
}

export function subscribeApiToken(listener: () => void): () => void {
  listeners.add(listener);
  const onStorage = (event: StorageEvent) => {
    if (event.key === null || event.key === API_TOKEN_STORAGE_KEY) {
      listener();
    }
  };
  if (typeof window !== "undefined") {
    window.addEventListener("storage", onStorage);
  }
  return () => {
    listeners.delete(listener);
    if (typeof window !== "undefined") {
      window.removeEventListener("storage", onStorage);
    }
  };
}

export function withAccessToken(
  url: string,
  explicitToken?: string | null,
): string {
  const token =
    explicitToken !== undefined
      ? (explicitToken ?? "").trim()
      : getStoredApiToken();
  if (!token) {
    return url;
  }

  const hashIndex = url.indexOf("#");
  const base = hashIndex >= 0 ? url.slice(0, hashIndex) : url;
  const hash = hashIndex >= 0 ? url.slice(hashIndex) : "";
  const separator = base.includes("?") ? "&" : "?";
  return `${base}${separator}access_token=${encodeURIComponent(token)}${hash}`;
}

export function mergeAuthHeaders(
  headers?: HeadersInit,
  explicitToken?: string | null,
): Record<string, string> | HeadersInit | undefined {
  const token =
    explicitToken !== undefined
      ? (explicitToken ?? "").trim()
      : getStoredApiToken();
  if (!token) {
    return headers;
  }

  const merged = new Headers(headers ?? undefined);
  if (!merged.has("Authorization")) {
    merged.set("Authorization", `Bearer ${token}`);
  }
  const plain: Record<string, string> = {};
  merged.forEach((value, key) => {
    plain[key] = value;
  });
  return plain;
}

export function apiFetch(
  input: RequestInfo | URL,
  init?: RequestInit,
): Promise<Response> {
  const token = getStoredApiToken();
  if (!token) {
    return init === undefined ? fetch(input) : fetch(input, init);
  }

  const headers = mergeAuthHeaders(init?.headers, token);
  return fetch(input, {
    ...init,
    headers,
  });
}
