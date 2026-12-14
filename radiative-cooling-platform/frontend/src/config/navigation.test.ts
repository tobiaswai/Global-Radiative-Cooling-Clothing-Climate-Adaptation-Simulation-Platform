import { describe, expect, it } from "vitest";

import { NAV_GROUPS, NAV_LINKS, resolveActiveNav } from "@/config/navigation";

describe("categorized navigation config", () => {
  it("organizes routes into 5 top-level categories with expected ordering and visibility", () => {
    expect(NAV_GROUPS).toHaveLength(5);
    const hrefs = NAV_LINKS.map((item) => item.href);
    expect(new Set(hrefs).size).toBe(hrefs.length);

    const simGroup = NAV_GROUPS.find((g) => g.id === "simulation-analysis");
    expect(simGroup?.items.map((i) => i.href)).toEqual([
      "/simulations/new",
      "/simulations",
      "/global-analysis/batches",
    ]);

    const surrogateGroup = NAV_GROUPS.find((g) => g.id === "ml-surrogate");
    expect(surrogateGroup?.items.map((i) => i.href)).toEqual([
      "/surrogate",
      "/surrogate/sweep",
      "/surrogate/screenings",
      "/surrogate/atlases",
    ]);

    const removedRoutes = [
      "/materials/new",
      "/weather/compare",
      "/simulations/weather",
      "/global-analysis",
      "/optimizations/new",
    ];
    for (const route of removedRoutes) {
      expect(hrefs).not.toContain(route);
    }
  });

  it("matches specific child routes without highlighting parent sibling links", () => {
    expect(resolveActiveNav("/simulations")).toEqual({
      groupId: "simulation-analysis",
      itemHref: "/simulations",
    });
    expect(resolveActiveNav("/simulations/abc-123")).toEqual({
      groupId: "simulation-analysis",
      itemHref: "/simulations",
    });
    expect(resolveActiveNav("/simulations/compare")).toEqual({
      groupId: "simulation-analysis",
      itemHref: "/simulations",
    });
    expect(resolveActiveNav("/simulations/weather")).toEqual({
      groupId: "simulation-analysis",
      itemHref: "/simulations",
    });
    expect(resolveActiveNav("/simulations/new")).toEqual({
      groupId: "simulation-analysis",
      itemHref: "/simulations/new",
    });
    expect(resolveActiveNav("/weather/compare")).toEqual({
      groupId: "data-materials",
      itemHref: "/weather",
    });
    expect(resolveActiveNav("/global-analysis")).toEqual({
      groupId: "simulation-analysis",
      itemHref: "/global-analysis/batches",
    });
    expect(resolveActiveNav("/surrogate/atlases/1ea8cb6b")).toEqual({
      groupId: "ml-surrogate",
      itemHref: "/surrogate/atlases",
    });
    expect(resolveActiveNav("/surrogate/screenings")).toEqual({
      groupId: "ml-surrogate",
      itemHref: "/surrogate/screenings",
    });
    expect(resolveActiveNav("/surrogate/sweep")).toEqual({
      groupId: "ml-surrogate",
      itemHref: "/surrogate/sweep",
    });
    expect(resolveActiveNav("/surrogate/models/0e61a0c7")).toEqual({
      groupId: "ml-surrogate",
      itemHref: "/surrogate",
    });
  });

  it("returns null for unmatched paths", () => {
    expect(resolveActiveNav("/unknown-route")).toEqual({
      groupId: null,
      itemHref: null,
    });
  });
});
