import type { WeatherSourceInfo } from "@/types/weather";

/** Stage 22: registered reanalysis sources, as reported by GET /weather/sources. */
export function WeatherSourcesTable({ sources }: { sources: WeatherSourceInfo[] }) {
  if (sources.length === 0) {
    return <p className="text-sm text-slate-400">No weather sources reported.</p>;
  }

  return (
    <div className="space-y-4">
      <div className="overflow-x-auto">
        <table className="w-full min-w-200 text-left text-sm">
          <thead className="border-b border-slate-700 text-slate-400">
            <tr>
              <th className="px-3 py-2">Source</th>
              <th className="px-3 py-2">Provider / model</th>
              <th className="px-3 py-2">Dataset</th>
              <th className="px-3 py-2">Resolution</th>
              <th className="px-3 py-2">First date</th>
              <th className="px-3 py-2">Latency</th>
              <th className="px-3 py-2">Longwave ↓</th>
            </tr>
          </thead>
          <tbody>
            {sources.map((source) => (
              <tr key={source.id} className="border-b border-slate-800 align-top">
                <td className="px-3 py-2">
                  <span className="block text-slate-200">
                    {source.label}
                    {source.default && (
                      <span className="ml-2 rounded-full border border-cyan-800 px-2 py-0.5 text-xs text-cyan-300">
                        default
                      </span>
                    )}
                  </span>
                  <span className="block font-mono text-xs text-slate-500">{source.id}</span>
                </td>
                <td className="px-3 py-2 text-slate-300">
                  {source.provider} / {source.model}
                </td>
                <td className="px-3 py-2 text-slate-300">{source.dataset}</td>
                <td className="px-3 py-2 text-slate-300">{source.native_resolution}</td>
                <td className="px-3 py-2 font-mono text-slate-300">{source.first_date ?? "—"}</td>
                <td className="px-3 py-2 text-slate-300">{source.latency_days} d</td>
                <td className="px-3 py-2">
                  {source.provides_longwave ? (
                    <span className="text-emerald-300">Provided</span>
                  ) : (
                    <span className="text-slate-500">Not provided</span>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="grid gap-4 md:grid-cols-2">
        {sources.map((source) => (
          <div key={source.id} className="rounded-lg border border-slate-800 bg-slate-950/50 p-4 text-xs">
            <p className="font-semibold text-slate-300">{source.short_label}</p>
            <p className="mt-1 text-slate-500">Time convention: {source.time_convention}</p>
            {source.notes.length > 0 && (
              <ul className="mt-2 list-inside list-disc space-y-1 text-slate-400">
                {source.notes.map((note) => (
                  <li key={note}>{note}</li>
                ))}
              </ul>
            )}
            <p className="mt-2 text-slate-500">{source.attribution}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
