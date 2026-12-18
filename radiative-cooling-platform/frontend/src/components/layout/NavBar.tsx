"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useMemo, useRef, useState } from "react";

import { ApiTokenControl } from "@/components/auth/api-token-dialog";
import { NAV_GROUPS, resolveActiveNav } from "@/config/navigation";

export function NavBar() {
  const pathname = usePathname();
  const [openGroupId, setOpenGroupId] = useState<string | null>(null);
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const headerRef = useRef<HTMLElement | null>(null);

  const active = useMemo(() => resolveActiveNav(pathname), [pathname]);

  useEffect(() => {
    function handlePointerDown(event: MouseEvent) {
      if (headerRef.current && !headerRef.current.contains(event.target as Node)) {
        setOpenGroupId(null);
      }
    }

    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") {
        setOpenGroupId(null);
        setIsMobileMenuOpen(false);
      }
    }

    document.addEventListener("mousedown", handlePointerDown);
    document.addEventListener("keydown", handleKeyDown);
    return () => {
      document.removeEventListener("mousedown", handlePointerDown);
      document.removeEventListener("keydown", handleKeyDown);
    };
  }, []);

  function closeAll() {
    setOpenGroupId(null);
    setIsMobileMenuOpen(false);
  }

  return (
    <header
      ref={headerRef}
      className="sticky top-0 z-40 border-b border-slate-800 bg-slate-950/95 backdrop-blur"
    >
      <nav
        aria-label="Primary navigation"
        className="mx-auto flex min-h-16 max-w-[95rem] items-center justify-between gap-4 px-4 sm:px-6 lg:px-8"
      >
        <Link
          href="/"
          onClick={closeAll}
          className="flex items-center gap-3 text-white transition hover:opacity-90"
        >
          <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-lg border border-cyan-500/40 bg-cyan-950 font-mono text-xs font-bold text-cyan-300">
            RC
          </span>
          <span className="flex flex-col">
            <span className="text-sm font-semibold leading-tight sm:text-base">
              Radiative Cooling Climate Platform
            </span>
            <span className="hidden text-xs text-slate-400 xl:inline">
              Heat-Transfer Simulation · Inverse Design · ML Surrogate
            </span>
          </span>
        </Link>

        {/* Desktop categorized dropdown navigation */}
        <div className="hidden items-center gap-1.5 lg:flex">
          <Link
            href="/"
            aria-current={pathname === "/" ? "page" : undefined}
            onClick={closeAll}
            className={`rounded-lg px-3 py-2 text-sm font-medium transition ${
              pathname === "/"
                ? "bg-cyan-950/70 text-cyan-300 ring-1 ring-cyan-800/70"
                : "text-slate-300 hover:bg-slate-900 hover:text-white"
            }`}
          >
            Workbench
          </Link>
          {NAV_GROUPS.map((group) => {
            const isOpen = openGroupId === group.id;
            const isGroupActive = active.groupId === group.id;

            return (
              <div
                key={group.id}
                className="relative"
                onMouseEnter={() => {
                  if (openGroupId !== null && openGroupId !== group.id) {
                    setOpenGroupId(group.id);
                  }
                }}
              >
                <button
                  type="button"
                  aria-haspopup="menu"
                  aria-expanded={isOpen}
                  onClick={() =>
                    setOpenGroupId((current) => (current === group.id ? null : group.id))
                  }
                  className={`flex items-center gap-1.5 rounded-lg px-3 py-2 text-sm font-medium transition ${
                    isGroupActive
                      ? "bg-cyan-950/70 text-cyan-300 ring-1 ring-cyan-800/70"
                      : isOpen
                        ? "bg-slate-900 text-white"
                        : "text-slate-300 hover:bg-slate-900 hover:text-white"
                  }`}
                >
                  <span>{group.label}</span>
                  <svg
                    aria-hidden="true"
                    viewBox="0 0 20 20"
                    fill="currentColor"
                    className={`h-4 w-4 text-slate-400 transition-transform ${
                      isOpen ? "rotate-180 text-cyan-300" : ""
                    }`}
                  >
                    <path
                      fillRule="evenodd"
                      d="M5.23 7.21a.75.75 0 011.06.02L10 11.168l3.71-3.938a.75.75 0 111.08 1.04l-4.25 4.5a.75.75 0 01-1.08 0l-4.25-4.5a.75.75 0 01.02-1.06z"
                      clipRule="evenodd"
                    />
                  </svg>
                </button>

                {isOpen && (
                  <div
                    role="menu"
                    aria-label={group.label}
                    className="absolute right-0 mt-2 w-80 rounded-xl border border-slate-800 bg-slate-900/95 p-2 shadow-2xl shadow-black/60 backdrop-blur"
                  >
                    <p className="px-3 py-1.5 text-[11px] font-semibold uppercase tracking-wider text-slate-500">
                      {group.label}
                    </p>
                    <div className="mt-1 space-y-0.5">
                      {group.items.map((item) => {
                        const isItemActive = active.itemHref === item.href;

                        return (
                          <Link
                            key={item.href}
                            href={item.href}
                            role="menuitem"
                            aria-current={isItemActive ? "page" : undefined}
                            onClick={closeAll}
                            className={`block rounded-lg px-3 py-2.5 transition ${
                              isItemActive
                                ? "bg-cyan-950/80 text-cyan-300"
                                : "text-slate-200 hover:bg-slate-800/80 hover:text-white"
                            }`}
                          >
                            <div className="flex items-center justify-between">
                              <span className="text-sm font-medium">{item.label}</span>
                              {isItemActive && (
                                <span className="h-1.5 w-1.5 rounded-full bg-cyan-400" />
                              )}
                            </div>
                            {item.description && (
                              <p className="mt-0.5 text-xs text-slate-400">
                                {item.description}
                              </p>
                            )}
                          </Link>
                        );
                      })}
                    </div>
                  </div>
                )}
              </div>
            );
          })}
          <div className="ml-1.5 border-l border-slate-800 pl-2.5">
            <ApiTokenControl />
          </div>
        </div>

        {/* Mobile / tablet menu button */}
        <div className="flex items-center gap-2 lg:hidden">
          <ApiTokenControl />
          <button
            type="button"
            className="rounded-lg border border-slate-700 px-3 py-2 text-sm text-slate-200 hover:bg-slate-900"
            aria-label="Toggle navigation menu"
            aria-expanded={isMobileMenuOpen}
            onClick={() => {
              setIsMobileMenuOpen((current) => !current);
              setOpenGroupId(null);
            }}
          >
            {isMobileMenuOpen ? "Close" : "Menu"}
          </button>
        </div>
      </nav>

      {/* Mobile / tablet grouped drawer */}
      {isMobileMenuOpen && (
        <div className="max-h-[80vh] overflow-y-auto border-t border-slate-800 bg-slate-950 px-4 py-4 lg:hidden">
          <div className="mb-4">
            <Link
              href="/"
              aria-current={pathname === "/" ? "page" : undefined}
              onClick={closeAll}
              className={`block rounded-lg px-3 py-2 text-sm transition ${
                pathname === "/"
                  ? "bg-cyan-950/70 font-semibold text-cyan-300"
                  : "text-slate-200 hover:bg-slate-900 hover:text-white"
              }`}
            >
              Workbench &amp; Canonical Cases
              <span className="block text-xs font-normal text-slate-500">
                Fast closed-loop garment preview, 4-climate trajectories, and instant Atlas query
              </span>
            </Link>
          </div>
          <div className="grid gap-5 sm:grid-cols-2">
            {NAV_GROUPS.map((group) => (
              <div key={group.id}>
                <p className="px-2 text-xs font-semibold uppercase tracking-wider text-cyan-400/90">
                  {group.label}
                </p>
                <div className="mt-1.5 flex flex-col gap-1">
                  {group.items.map((item) => {
                    const isItemActive = active.itemHref === item.href;

                    return (
                      <Link
                        key={item.href}
                        href={item.href}
                        aria-current={isItemActive ? "page" : undefined}
                        onClick={closeAll}
                        className={`rounded-lg px-3 py-2 transition ${
                          isItemActive
                            ? "bg-cyan-950/70 font-semibold text-cyan-300"
                            : "text-slate-300 hover:bg-slate-900 hover:text-white"
                        }`}
                      >
                        <span className="block text-sm">{item.label}</span>
                        {item.description && (
                          <span className="block text-xs text-slate-500">
                            {item.description}
                          </span>
                        )}
                      </Link>
                    );
                  })}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </header>
  );
}
