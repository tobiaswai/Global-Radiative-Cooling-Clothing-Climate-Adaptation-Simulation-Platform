export type NavLink = {
  href: string;
  label: string;
};

export const NAV_LINKS: NavLink[] = [
  { href: "/simulations", label: "Simulations" },
  { href: "/materials", label: "Materials" },
  { href: "/global-analysis", label: "Global Analysis" },
  { href: "/benchmarks/gagge", label: "Gagge Benchmark" },
  { href: "/optimizations", label: "Inverse Design" },
  { href: "/surrogate", label: "Surrogate" },
  { href: "/robustness", label: "Robustness" },
  { href: "/ops", label: "Operations" },
];