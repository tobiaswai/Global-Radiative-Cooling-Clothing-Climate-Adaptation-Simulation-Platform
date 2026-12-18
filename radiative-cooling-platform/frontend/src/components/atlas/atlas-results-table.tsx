import { formatInterval } from "@/lib/atlas";
import { formatNumber } from "@/lib/format";
import type { AtlasCityPrediction, AtlasMaterialResult } from "@/types/atlas";

export function AtlasResultsTable({ materials }: { materials: AtlasMaterialResult[] }) {
  const withCities = materials.filter((m) => m.cities.length > 0);
  if (withCities.length === 0) return null;

  const lookups = withCities.map((m) => new Map(m.cities.map((c) => [c.city_id, c])));
  const rows = withCities[0].cities;

  return (
    <section className="overflow-x-auto rounded-2xl border border-slate-800 bg-slate-900">
      <div className="p-5">
        <h2 className="text-xl font-semibold">City × material</h2>
        <p className="mt-1 text-sm text-slate-400">
          Intervals are weighted means of per-day surrogate intervals, not calibrated annual intervals.
          * = degree-hours scaled up from in-domain days.
        </p>
      </div>
      <table className="w-full min-w-[60rem] text-left text-sm">
        <thead className="bg-slate-950 text-xs uppercase tracking-wide text-slate-500">
          <tr>
            <th className="px-4 py-3">City</th>
            <th className="px-4 py-3">In-domain</th>
            {withCities.map((m) => <th key={m.label} className="px-4 py-3">{m.label}</th>)}
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.city_id} className="border-t border-slate-800 align-top">
              <td className="px-4 py-3">
                {row.city_name}
                <p className="text-xs text-slate-500">{row.country}</p>
              </td>
              <td className="px-4 py-3">
                {(row.in_domain_share * 100).toFixed(0)} %
                {row.source === "physics_required" && <p className="text-xs text-amber-300">physics required</p>}
              </td>
              {lookups.map((lookup, j) => (
                <Cell key={withCities[j].label} city={lookup.get(row.city_id)} />
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}

function Cell({ city }: { city: AtlasCityPrediction | undefined }) {
  if (!city) return <td className="px-4 py-3 text-slate-600">—</td>;
  const trusted = city.source === "surrogate";
  return (
    <td className={`px-4 py-3 font-mono text-xs ${trusted ? "text-slate-200" : "text-slate-500"}`}>
      <p>ΔT_sk {formatInterval(city.annual_mean_skin_cooling_c)} °C</p>
      {city.annual_mean_set_cooling_c && (
        <p className="text-emerald-300/90">ΔSET* {formatInterval(city.annual_mean_set_cooling_c)} °C</p>
      )}
      <p>
        rate {formatNumber(city.adaptation_rate_percent, 0)} % [{formatNumber(city.adaptation_rate_lower_percent, 0)},{" "}
        {formatNumber(city.adaptation_rate_upper_percent, 0)}]
      </p>
      <p>
        °C·h avoided {formatNumber(city.skin_excess_degree_hours_avoided?.value, 1)}
        {city.degree_hours_extrapolated && " *"}
      </p>
      {city.annual_mean_heat_load_reduction_w_m2 && (
        <p className="text-sky-300/90">
          ΔQ_load {formatInterval(city.annual_mean_heat_load_reduction_w_m2, 1)} W/m²
        </p>
      )}
      {city.net_comfort_benefit_degree_hours && (
        <p className="text-teal-300/90">
          net SET* {formatInterval(city.net_comfort_benefit_degree_hours, 1)} °C·h
        </p>
      )}
      {city.overcooling_degree_hours && (
        <p className="text-amber-300/90">
          overcool {formatInterval(city.overcooling_degree_hours, 1)} °C·h
        </p>
      )}
      {(city.rc_mean_sweat_loss_g || city.peak_dehydration_percent) && (
        <p className="text-slate-400">
          {city.rc_mean_sweat_loss_g ? `sweat ${formatNumber(city.rc_mean_sweat_loss_g.value, 0)} g` : ""}
          {city.rc_mean_sweat_loss_g && city.peak_dehydration_percent ? " · " : ""}
          {city.peak_dehydration_percent
            ? `peak dehyd. ${formatNumber(city.peak_dehydration_percent.value, 2)} %`
            : ""}
        </p>
      )}
      {city.rank !== null && <p className="mt-1 font-semibold text-cyan-300">rank {city.rank}</p>}
    </td>
  );
}