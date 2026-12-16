"use client";

import Link from "next/link";
import { useState } from "react";

import { getSolarSpectrumSummary, getVersionSpectralDerivation } from "@/lib/api-client";
import { formatNumber } from "@/lib/format";
import { buildNewVersionHrefFromDerivation } from "@/lib/simulation-comparison";
import type {
  SolarSpectrumBandSummary,
  SolarSpectrumType,
  SpectralOpticalDerivation,
} from "@/types/material";

export function SolarSpectrumPanel({
  materialId,
  versionId,
  spectrumType,
}: {
  materialId: string;
  versionId: string;
  spectrumType: SolarSpectrumType;
}) {
  const [summary, setSummary] = useState<SolarSpectrumBandSummary | null>(null);
  const [derivation, setDerivation] = useState<SpectralOpticalDerivation | null>(null);
  const [elevationM, setElevationM] = useState<number>(0);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function load(nextElevation = elevationM) {
    setLoading(true);
    setError("");
    try {
      const [solar, combined] = await Promise.all([
        getSolarSpectrumSummary(versionId, spectrumType, nextElevation),
        getVersionSpectralDerivation(versionId, undefined, nextElevation),
      ]);
      setSummary(solar);
      setDerivation(combined);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Unable to integrate solar spectrum");
    } finally {
      setLoading(false);
    }
  }

  const href = derivation ? buildNewVersionHrefFromDerivation(materialId, derivation) : null;
  const label = spectrumType === "solar_reflectance" ? "Solar reflectance" : "Solar transmittance";

  return (
    <div className="mt-3 rounded-lg border border-slate-800 bg-slate-950 p-4 text-sm">
      <div className="flex flex-wrap items-center gap-3">
        <select
          value={elevationM}
          onChange={(e) => {
            const val = Number(e.target.value);
            setElevationM(val);
            if (summary) void load(val);
          }}
          disabled={loading}
          aria-label="Solar reference elevation"
          className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-xs text-slate-200"
        >
          <option value={0}>Sea Level AM1.5G (0 m)</option>
          <option value={3650}>Lhasa Plateau UV-Enhanced AM1.5G (3650 m)</option>
        </select>
        <button
          type="button"
          onClick={() => void load()}
          disabled={loading}
          className="rounded-lg border border-cyan-800 px-3 py-1.5 text-cyan-300 disabled:opacity-50"
        >
          {loading ? "Integrating..." : `Derive ${label.toLowerCase()} (ASTM G173-03)`}
        </button>
      </div>

      {error && <p className="mt-2 text-red-300">{error}</p>}

      {summary && (
        <>
          <dl className="mt-3 grid gap-3 sm:grid-cols-5">
            <Pair
              label={`Full solar (${summary.solar_lower_um}-${summary.solar_upper_um} um)`}
              value={formatNumber(summary.solar_weighted_average, 4)}
            />
            <Pair label="UV (0.28-0.40 um)" value={formatNumber(summary.uv_average, 4)} />
            <Pair label="Visible (0.40-0.70 um)" value={formatNumber(summary.visible_average, 4)} />
            <Pair label="NIR (0.70-2.50 um)" value={formatNumber(summary.nir_average, 4)} />
            <Pair
              label="AM1.5G energy coverage"
              value={`${(summary.solar_coverage * 100).toFixed(1)} %`}
            />
          </dl>

          {!summary.usable_for_version && (
            <p className="mt-2 text-amber-300">
              Spectrum covers less than 90% of ASTM G173-03 AM1.5G solar irradiance; value is reported
              for diagnostics only and excluded from version creation.
            </p>
          )}

          {derivation && derivation.warnings.length > 0 && (
            <ul className="mt-2 list-inside list-disc text-xs text-amber-300">
              {derivation.warnings.map((w) => (
                <li key={w}>{w}</li>
              ))}
            </ul>
          )}

          {href && (
            <Link href={href} className="mt-3 inline-block text-cyan-300 underline">
              Create a new version from uploaded spectra ({Object.keys(derivation?.derived_fields ?? {}).join(", ")}) -&gt;
            </Link>
          )}
        </>
      )}
    </div>
  );
}

function Pair({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="text-xs text-slate-500">{label}</dt>
      <dd className="mt-1 font-mono text-cyan-300">{value}</dd>
    </div>
  );
}
