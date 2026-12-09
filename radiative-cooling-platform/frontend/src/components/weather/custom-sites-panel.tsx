"use client";

import { useEffect, useState } from "react";

import { TextField } from "@/components/forms/text-field";
import { archiveCustomSite, createCustomSite, getCustomSites } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import {
  EMPTY_SITE_FORM,
  siteFormToCreate,
  slugifySiteId,
  validateSiteForm,
  type SiteForm,
} from "@/lib/weather-sources";
import type { CustomSite } from "@/types/weather";

type Props = {
  /** Called after a site was registered or archived, so city lists can be refreshed. */
  onSitesChanged: () => void;
};

/** Stage 22: user-registered sites (list, register, archive). */
export function CustomSitesPanel({ onSitesChanged }: Props) {
  const [includeArchived, setIncludeArchived] = useState(false);
  const [version, setVersion] = useState(0);
  const [sites, setSites] = useState<CustomSite[] | null>(null);
  const [listError, setListError] = useState("");

  const [form, setForm] = useState<SiteForm>(EMPTY_SITE_FORM);
  const [idEdited, setIdEdited] = useState(false);
  const [showErrors, setShowErrors] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState("");
  const [created, setCreated] = useState<{ id: string; warnings: string[] } | null>(null);
  const [archiving, setArchiving] = useState<string | null>(null);

  useEffect(() => {
    let disposed = false;
    getCustomSites(includeArchived)
      .then((response) => {
        if (disposed) return;
        setSites(response.sites);
        setListError("");
      })
      .catch((caught: unknown) => {
        if (!disposed) setListError(caught instanceof Error ? caught.message : "Unable to load sites");
      });
    return () => {
      disposed = true;
    };
  }, [includeArchived, version]);

  const errors = validateSiteForm(form);
  const valid = Object.keys(errors).length === 0;
  const visibleErrors = showErrors ? errors : {};

  function update<K extends keyof SiteForm>(key: K, value: SiteForm[K]) {
    setForm((current) => {
      const next = { ...current, [key]: value };
      if (key === "name" && !idEdited) next.id = slugifySiteId(String(value));
      return next;
    });
  }

  async function submit() {
    setShowErrors(true);
    setSubmitError("");
    setCreated(null);
    if (!valid) return;
    setSubmitting(true);
    try {
      const response = await createCustomSite(siteFormToCreate(form));
      setCreated({ id: response.id, warnings: response.warnings ?? [] });
      setForm(EMPTY_SITE_FORM);
      setIdEdited(false);
      setShowErrors(false);
      setVersion((value) => value + 1);
      onSitesChanged();
    } catch (caught) {
      setSubmitError(caught instanceof Error ? caught.message : "Unable to register site");
    } finally {
      setSubmitting(false);
    }
  }

  async function archive(site: CustomSite) {
    const confirmed = window.confirm(
      `Archive site "${site.name}" (${site.id})? It disappears from lists, but stored jobs that ` +
        "reference it keep resolving.",
    );
    if (!confirmed) return;
    setArchiving(site.id);
    setListError("");
    try {
      await archiveCustomSite(site.id);
      setVersion((value) => value + 1);
      onSitesChanged();
    } catch (caught) {
      setListError(caught instanceof Error ? caught.message : "Unable to archive site");
    } finally {
      setArchiving(null);
    }
  }

  return (
    <div className="space-y-6">
      <div>
        <div className="flex flex-wrap items-center justify-between gap-3">
          <h3 className="text-lg font-semibold">Registered sites</h3>
          <label className="flex items-center gap-2 text-sm text-slate-300">
            <input
              type="checkbox"
              checked={includeArchived}
              onChange={(event) => setIncludeArchived(event.target.checked)}
              className="h-4 w-4 accent-cyan-400"
            />
            Show archived
          </label>
        </div>

        {listError && (
          <div role="alert" className="mt-3 rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
            {listError}
          </div>
        )}

        {sites === null ? (
          <p className="mt-3 text-sm text-slate-400">Loading…</p>
        ) : sites.length === 0 ? (
          <p className="mt-3 text-sm text-slate-400">No custom sites registered yet.</p>
        ) : (
          <div className="mt-3 overflow-x-auto">
            <table className="w-full min-w-200 text-left text-sm">
              <thead className="border-b border-slate-700 text-slate-400">
                <tr>
                  <th className="px-3 py-2">Site</th>
                  <th className="px-3 py-2">Country</th>
                  <th className="px-3 py-2">Lat / lon</th>
                  <th className="px-3 py-2">Elevation</th>
                  <th className="px-3 py-2">Timezone</th>
                  <th className="px-3 py-2">Climate</th>
                  <th className="px-3 py-2">Created</th>
                  <th className="px-3 py-2" />
                </tr>
              </thead>
              <tbody>
                {sites.map((site) => (
                  <tr key={site.id} className="border-b border-slate-800 align-top">
                    <td className="px-3 py-2">
                      <span className="block text-slate-200">{site.name}</span>
                      <span className="block font-mono text-xs text-slate-500">{site.id}</span>
                      {site.note && <span className="block text-xs text-slate-500">{site.note}</span>}
                    </td>
                    <td className="px-3 py-2 text-slate-300">{site.country}</td>
                    <td className="px-3 py-2 font-mono text-slate-300">
                      {site.latitude.toFixed(4)}, {site.longitude.toFixed(4)}
                    </td>
                    <td className="px-3 py-2 text-slate-300">{site.elevation_m} m</td>
                    <td className="px-3 py-2 text-slate-300">{site.timezone}</td>
                    <td className="px-3 py-2 text-slate-300">{site.climate_type}</td>
                    <td className="px-3 py-2 text-slate-400">{formatRelativeTime(site.created_at)}</td>
                    <td className="px-3 py-2 text-right">
                      {site.archived_at ? (
                        <span className="text-xs text-slate-500">
                          archived {formatRelativeTime(site.archived_at)}
                        </span>
                      ) : (
                        <button
                          type="button"
                          onClick={() => void archive(site)}
                          disabled={archiving === site.id}
                          className="rounded-lg border border-slate-700 px-3 py-1 text-xs text-slate-300 hover:border-red-700 hover:text-red-300 disabled:opacity-50"
                        >
                          {archiving === site.id ? "Archiving…" : "Archive"}
                        </button>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>

      <form
        className="rounded-xl border border-slate-800 bg-slate-950/50 p-5"
        onSubmit={(event) => {
          event.preventDefault();
          void submit();
        }}
      >
        <h3 className="text-lg font-semibold">Register a site</h3>
        <p className="mt-1 text-sm text-slate-400">
          A custom site can be used wherever a built-in city id is accepted. Ids cannot collide with
          built-in cities or existing sites.
        </p>

        <div className="mt-4 grid gap-5 md:grid-cols-2 lg:grid-cols-3">
          <TextField label="Name" value={form.name} error={visibleErrors.name}
            placeholder="Rooftop test site" onChange={(v) => update("name", v)} />
          <TextField label="Site id" value={form.id} error={visibleErrors.id}
            hint={idEdited ? "Edited manually." : "Derived from the name until you edit it."}
            onChange={(v) => {
              setIdEdited(true);
              update("id", v);
            }} />
          <TextField label="Country" value={form.country} error={visibleErrors.country}
            onChange={(v) => update("country", v)} />
          <TextField label="Latitude (°)" type="number" value={form.latitude} step="any"
            min={-90} max={90} error={visibleErrors.latitude} onChange={(v) => update("latitude", v)} />
          <TextField label="Longitude (°)" type="number" value={form.longitude} step="any"
            min={-180} max={180} error={visibleErrors.longitude} onChange={(v) => update("longitude", v)} />
          <TextField label="Elevation (m)" type="number" value={form.elevation_m} step="any"
            min={-430} max={8850} error={visibleErrors.elevation_m} onChange={(v) => update("elevation_m", v)} />
          <TextField label="Timezone (IANA)" value={form.timezone} error={visibleErrors.timezone}
            placeholder="Europe/Berlin" onChange={(v) => update("timezone", v)} />
          <TextField label="Climate type" value={form.climate_type} error={visibleErrors.climate_type}
            hint="Free tag, e.g. hot_arid. Defaults to unspecified." onChange={(v) => update("climate_type", v)} />
          <TextField label="Note (optional)" value={form.note} onChange={(v) => update("note", v)} />
        </div>

        {submitError && (
          <div role="alert" className="mt-4 rounded-lg border border-red-900 bg-red-950 p-3 text-sm text-red-300">
            {submitError}
          </div>
        )}

        {created && (
          <div className="mt-4 rounded-lg border border-emerald-900 bg-emerald-950/40 p-3 text-sm text-emerald-300">
            Registered site <span className="font-mono">{created.id}</span>.
            {created.warnings.length > 0 && (
              <ul className="mt-2 list-inside list-disc space-y-1 text-amber-300">
                {created.warnings.map((warning) => (
                  <li key={warning}>{warning}</li>
                ))}
              </ul>
            )}
          </div>
        )}

        <button
          type="submit"
          disabled={submitting || (showErrors && !valid)}
          className="mt-5 rounded-xl bg-cyan-400 px-6 py-2.5 font-semibold text-slate-950 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {submitting ? "Registering…" : "Register site"}
        </button>
      </form>
    </div>
  );
}
