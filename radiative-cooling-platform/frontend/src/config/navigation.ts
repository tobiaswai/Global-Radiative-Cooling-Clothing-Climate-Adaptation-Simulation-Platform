export type NavLink = {
  href: string;
  label: string;
  description?: string;
  extraPrefixes?: string[];
};

export type NavGroup = {
  id: string;
  label: string;
  items: NavLink[];
};

export const NAV_GROUPS: NavGroup[] = [
  {
    id: "data-materials",
    label: "Data & Materials",
    items: [
      {
        href: "/materials",
        label: "Material Library",
        description: "Garment versions, provenance, and solar/MIR spectra",
      },
      {
        href: "/materials/new",
        label: "New Material",
        description: "Register a textile specification and initial version",
      },
      {
        href: "/weather",
        label: "Weather Pipeline",
        description: "ERA5 & NASA POWER catalog, custom sites, and prefetch",
      },
      {
        href: "/weather/compare",
        label: "Source Comparison",
        description: "Cross-source meteorology and sky-longwave diagnostics",
      },
    ],
  },
  {
    id: "simulation-analysis",
    label: "Simulation & Analysis",
    items: [
      {
        href: "/simulations",
        label: "Transient Jobs",
        description: "Browse runs and compare 2-6 multi-material or multi-city curves",
        extraPrefixes: ["/simulations/compare"],
      },
      {
        href: "/simulations/weather",
        label: "Weather Simulation",
        description: "Run dynamic 2-node heat transfer on historical weather",
      },
      {
        href: "/simulations/new",
        label: "Fixed-Scene Simulation",
        description: "Run constant-environment transient scenarios",
      },
      {
        href: "/global-analysis",
        label: "Global Analysis",
        description: "Multi-city climate adaptation and heat-stress maps",
      },
      {
        href: "/global-analysis/batches",
        label: "Global Batch List",
        description: "Inspect city checkpoints and compare global batches",
        extraPrefixes: ["/global-analysis/compare"],
      },
    ],
  },
  {
    id: "design-robustness",
    label: "Design & Robustness",
    items: [
      {
        href: "/optimizations",
        label: "Inverse Design",
        description: "Differential evolution and surrogate-assisted search",
      },
      {
        href: "/optimizations/new",
        label: "New Optimization",
        description: "Configure constraints, objectives, and requirement maps",
      },
      {
        href: "/robustness",
        label: "Robustness Studies",
        description: "Sensitivity across environment and weather-source variants",
      },
    ],
  },
  {
    id: "ml-surrogate",
    label: "ML Surrogate",
    items: [
      {
        href: "/surrogate",
        label: "Datasets & Models",
        description: "Generate Sobol datasets, train GBDT/MLP models, and validate",
        extraPrefixes: ["/surrogate/models", "/surrogate/datasets"],
      },
      {
        href: "/surrogate/sweep",
        label: "Interactive Sweep",
        description: "Millisecond parameter sweeps with physics fallback",
      },
      {
        href: "/surrogate/screenings",
        label: "Large-Space Screening",
        description: "Sobol screening with top-k physics verification",
      },
      {
        href: "/surrogate/atlases",
        label: "Climate Atlases",
        description: "Instant global city queries and batch verification",
      },
    ],
  },
  {
    id: "validation-ops",
    label: "Validation & Ops",
    items: [
      {
        href: "/benchmarks/gagge",
        label: "Gagge Benchmark",
        description: "ASHRAE 55 two-node reference parity check",
      },
      {
        href: "/ops",
        label: "Operations",
        description: "Workers, queues, leases, cache status, and recovery",
      },
    ],
  },
];

/** Flattened link list kept for backward compatibility. */
export const NAV_LINKS: NavLink[] = NAV_GROUPS.flatMap((group) => group.items);

function prefixScore(pathname: string, prefix: string): number {
  if (pathname === prefix) return prefix.length + 1000;
  if (pathname.startsWith(`${prefix}/`)) return prefix.length;
  return -1;
}

/**
 * Return the active group id and item href using longest-prefix matching so
 * child routes (e.g. `/simulations/weather`) do not also highlight `/simulations`.
 */
export function resolveActiveNav(
  pathname: string,
  groups: NavGroup[] = NAV_GROUPS,
): { groupId: string | null; itemHref: string | null } {
  let bestScore = -1;
  let bestGroupId: string | null = null;
  let bestItemHref: string | null = null;

  for (const group of groups) {
    for (const item of group.items) {
      const candidates = [item.href, ...(item.extraPrefixes ?? [])];
      for (const candidate of candidates) {
        const score = prefixScore(pathname, candidate);
        if (score > bestScore) {
          bestScore = score;
          bestGroupId = group.id;
          bestItemHref = item.href;
        }
      }
    }
  }

  return { groupId: bestGroupId, itemHref: bestItemHref };
}
