import { describe, expect, it } from "vitest";

import { NAV_GROUPS, NAV_LINKS, resolveActiveNav } from "@/config/navigation";

describe("categorized navigation config", () => {
  it("organizes routes into 5 top-level categories with unique hrefs", () => {
    expect(NAV_GROUPS).toHaveLength(5);
    const hrefs = NAV_LINKS.map((item) => item.href);
    expect(new Set(hrefs).size).toBe(hrefs.length);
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
      itemHref: "/simulations/weather",
    });
    expect(resolveActiveNav("/weather/compare")).toEqual({
      groupId: "data-materials",
      itemHref: "/weather/compare",
    });
    expect(resolveActiveNav("/surrogate/atlases/1ea8cb6b")).toEqual({
      groupId: "ml-surrogate",
      itemHref: "/surrogate/atlases",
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
