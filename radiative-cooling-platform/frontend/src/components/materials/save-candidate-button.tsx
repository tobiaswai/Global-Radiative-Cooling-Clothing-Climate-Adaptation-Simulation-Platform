"use client";

import Link from "next/link";
import { useState } from "react";

import { createMaterial } from "@/lib/api-client";
import {
  candidateToMaterialCreate,
  slugifyMaterialName,
} from "@/lib/simulation-comparison";
import type { Material } from "@/types/material";
import type { MaterialInput } from "@/types/simulation";

type SaveCandidateButtonProps = {
  baseMaterial: MaterialInput;
  parameters: Record<string, number>;
  defaultName: string;
  sourceReference: string;
  buttonLabel?: string;
};

/**
 * Stage 24 (ADR 0024): closed-loop persistence of any sweep, screening,
 * optimization, or robustness candidate directly into the Material Library.
 */
export function SaveCandidateButton({
  baseMaterial,
  parameters,
  defaultName,
  sourceReference,
  buttonLabel = "Save to Material Library",
}: SaveCandidateButtonProps) {
  const [open, setOpen] = useState(false);
  const [name, setName] = useState(defaultName);
  const [saving, setSaving] = useState(false);
  const [saved, setSaved] = useState<Material | null>(null);
  const [error, setError] = useState("");

  async function handleSave() {
    if (saving || !name.trim()) return;
    setSaving(true);
    setError("");
    const shortSuffix = Math.random().toString(36).slice(2, 6);
    const slug = slugifyMaterialName(name, shortSuffix);
    try {
      const payload = candidateToMaterialCreate({
        baseMaterial,
        parameters,
        name: name.trim(),
        slug,
        sourceReference,
      });
      const created = await createMaterial(payload);
      setSaved(created);
      setOpen(false);
    } catch (caught) {
      setError(
        caught instanceof Error ? caught.message : "Failed to save candidate material",
      );
    } finally {
      setSaving(false);
    }
  }

  if (saved) {
    return (
      <Link
        href={`/materials/${saved.id}`}
        className="rounded-lg border border-emerald-700 bg-emerald-950/50 px-3.5 py-2 text-xs font-semibold text-emerald-300 hover:bg-emerald-900/60"
      >
        Saved: {saved.name} →
      </Link>
    );
  }

  return (
    <div className="inline-flex flex-col items-start gap-2">
      {!open ? (
        <button
          type="button"
          onClick={() => {
            setName(defaultName);
            setOpen(true);
          }}
          className="rounded-lg border border-slate-700 px-3.5 py-2 text-xs font-medium text-slate-200 hover:bg-slate-800"
        >
          {buttonLabel}
        </button>
      ) : (
        <div className="flex flex-wrap items-center gap-2 rounded-xl border border-slate-700 bg-slate-950 p-2">
          <input
            type="text"
            value={name}
            maxLength={180}
            onChange={(e) => setName(e.target.value)}
            placeholder="Material name"
            className="w-56 rounded-md border border-slate-700 bg-slate-900 px-2.5 py-1.5 text-xs text-white outline-none focus:border-cyan-500"
          />
          <button
            type="button"
            disabled={saving || !name.trim()}
            onClick={() => void handleSave()}
            className="rounded-md bg-cyan-400 px-3 py-1.5 text-xs font-semibold text-slate-950 disabled:opacity-50"
          >
            {saving ? "Saving..." : "Confirm"}
          </button>
          <button
            type="button"
            disabled={saving}
            onClick={() => {
              setOpen(false);
              setError("");
            }}
            className="rounded-md border border-slate-700 px-2.5 py-1.5 text-xs text-slate-400 hover:text-white"
          >
            Cancel
          </button>
        </div>
      )}
      {error && <span className="text-xs text-red-300">{error}</span>}
    </div>
  );
}
