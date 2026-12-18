"use client";

import { useEffect, useRef, useState } from "react";

import {
  getStoredApiToken,
  setStoredApiToken,
  subscribeApiToken,
} from "@/lib/api-fetch";

export function ApiTokenControl({
  compact = false,
}: {
  compact?: boolean;
}) {
  const [isOpen, setIsOpen] = useState(false);
  const [activeToken, setActiveToken] = useState("");
  const [draft, setDraft] = useState("");
  const [showSecret, setShowSecret] = useState(false);
  const containerRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    const sync = () => {
      const current = getStoredApiToken();
      setActiveToken(current);
      setDraft(current);
    };
    sync();
    return subscribeApiToken(sync);
  }, []);

  useEffect(() => {
    if (!isOpen) return;

    function onPointerDown(event: MouseEvent) {
      if (
        containerRef.current &&
        !containerRef.current.contains(event.target as Node)
      ) {
        setIsOpen(false);
      }
    }

    function onKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") {
        setIsOpen(false);
      }
    }

    document.addEventListener("mousedown", onPointerDown);
    document.addEventListener("keydown", onKeyDown);
    return () => {
      document.removeEventListener("mousedown", onPointerDown);
      document.removeEventListener("keydown", onKeyDown);
    };
  }, [isOpen]);

  const hasToken = activeToken.length > 0;

  function handleSave(event: React.FormEvent) {
    event.preventDefault();
    setStoredApiToken(draft);
    setIsOpen(false);
  }

  function handleClear() {
    setDraft("");
    setStoredApiToken(null);
    setIsOpen(false);
  }

  return (
    <div ref={containerRef} className="relative">
      <button
        type="button"
        onClick={() => {
          setDraft(getStoredApiToken());
          setIsOpen((prev) => !prev);
        }}
        aria-haspopup="dialog"
        aria-expanded={isOpen}
        title={
          hasToken
            ? "Optional API access token is configured in this browser"
            : "Configure optional shared API access token (API_ACCESS_TOKEN)"
        }
        className={`flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
          hasToken
            ? "border-emerald-700/70 bg-emerald-950/60 text-emerald-300 hover:bg-emerald-950"
            : "border-slate-800 bg-slate-900/80 text-slate-300 hover:border-slate-700 hover:text-white"
        } ${compact ? "w-full justify-center py-2" : ""}`}
      >
        <span
          className={`h-1.5 w-1.5 rounded-full ${
            hasToken ? "bg-emerald-400" : "bg-slate-500"
          }`}
        />
        <span>{hasToken ? "Token Active" : "API Token"}</span>
      </button>

      {isOpen && (
        <div
          role="dialog"
          aria-label="API Access Token Configuration"
          className="absolute right-0 z-50 mt-2 w-80 rounded-xl border border-slate-800 bg-slate-900/95 p-4 text-left shadow-2xl shadow-black/70 backdrop-blur"
        >
          <div className="flex items-center justify-between">
            <h3 className="text-sm font-semibold text-white">
              Optional API Access Token
            </h3>
            <span
              className={`rounded px-1.5 py-0.5 text-[10px] font-semibold uppercase ${
                hasToken
                  ? "bg-emerald-950 text-emerald-300 ring-1 ring-emerald-800"
                  : "bg-slate-800 text-slate-400"
              }`}
            >
              {hasToken ? "Configured" : "Not set"}
            </span>
          </div>
          <p className="mt-1.5 text-xs leading-relaxed text-slate-400">
            Leave empty in default local development. Set this only when the
            FastAPI server enforces{" "}
            <code className="rounded bg-slate-800 px-1 py-0.5 font-mono text-[11px] text-cyan-300">
              API_ACCESS_TOKEN
            </code>
            .
          </p>

          <form onSubmit={handleSave} className="mt-3 space-y-3">
            <div>
              <label
                htmlFor="rc-api-token-input"
                className="block text-[11px] font-medium text-slate-300"
              >
                Shared Bearer / Access Token
              </label>
              <div className="mt-1 flex gap-1.5">
                <input
                  id="rc-api-token-input"
                  type={showSecret ? "text" : "password"}
                  value={draft}
                  onChange={(event) => setDraft(event.target.value)}
                  placeholder="Paste API_ACCESS_TOKEN…"
                  autoComplete="off"
                  className="w-full rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1.5 font-mono text-xs text-slate-100 placeholder:text-slate-600 focus:border-cyan-500 focus:outline-none"
                />
                <button
                  type="button"
                  onClick={() => setShowSecret((prev) => !prev)}
                  className="rounded-lg border border-slate-700 bg-slate-800 px-2 py-1 text-[11px] text-slate-300 hover:bg-slate-700"
                >
                  {showSecret ? "Hide" : "Show"}
                </button>
              </div>
            </div>

            <div className="flex items-center justify-between gap-2 pt-1">
              <button
                type="button"
                onClick={handleClear}
                className="rounded-lg border border-slate-700 px-2.5 py-1.5 text-xs text-slate-300 hover:bg-slate-800"
              >
                Clear
              </button>
              <div className="flex gap-1.5">
                <button
                  type="button"
                  onClick={() => setIsOpen(false)}
                  className="rounded-lg px-2.5 py-1.5 text-xs text-slate-400 hover:text-slate-200"
                >
                  Cancel
                </button>
                <button
                  type="submit"
                  className="rounded-lg bg-cyan-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-cyan-500"
                >
                  Save
                </button>
              </div>
            </div>
          </form>
        </div>
      )}
    </div>
  );
}
