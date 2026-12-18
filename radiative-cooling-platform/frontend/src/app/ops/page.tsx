"use client";

import { useCallback, useEffect, useState } from "react";

import { getOpsStatus, recoverStaleCancellations } from "@/lib/api-client";
import { formatRelativeTime } from "@/lib/relative-time";
import type {
  OpsStatus,
  StaleCancellationRecoveryResponse,
} from "@/types/ops";

const REFRESH_MS = 10000;

export default function OperationsPage() {
  const [status, setStatus] = useState<OpsStatus | null>(null);
  const [error, setError] = useState("");
  const [olderThanMinutes, setOlderThanMinutes] = useState(30);
  const [recoveryLoading, setRecoveryLoading] = useState(false);
  const [recoveryResult, setRecoveryResult] =
    useState<StaleCancellationRecoveryResponse | null>(null);
  const [recoveryError, setRecoveryError] = useState("");

  const loadStatus = useCallback(async () => {
    const response = await getOpsStatus();
    setStatus(response);
    setError("");
  }, []);

  useEffect(() => {
    let disposed = false;

    async function load() {
      try {
        const response = await getOpsStatus();
        if (!disposed) {
          setStatus(response);
          setError("");
        }
      } catch (caught) {
        if (!disposed)
          setError(
            caught instanceof Error ? caught.message : "Unable to load status.",
          );
      }
    }

    void load();
    const timer = window.setInterval(load, REFRESH_MS);

    return () => {
      disposed = true;
      window.clearInterval(timer);
    };
  }, []);

  async function handleRecover(dryRun: boolean) {
    setRecoveryLoading(true);
    setRecoveryError("");
    try {
      const result = await recoverStaleCancellations(olderThanMinutes, dryRun);
      setRecoveryResult(result);
      if (!dryRun) {
        await loadStatus();
      }
    } catch (caught) {
      setRecoveryError(
        caught instanceof Error
          ? caught.message
          : "Stale cancellation recovery failed.",
      );
    } finally {
      setRecoveryLoading(false);
    }
  }

  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <div className="mx-auto max-w-6xl px-6 py-10">
        <header className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <p className="text-sm text-cyan-400">Operations</p>
            <h1 className="mt-2 text-3xl font-bold">Pipeline Health</h1>
            <p className="mt-3 max-w-3xl text-slate-400">
              Celery workers, lease state, authentication enforcement, and
              non-destructive recovery for the global analysis pipeline.
              Refreshes every {REFRESH_MS / 1000} seconds.
            </p>
          </div>
          {status && (
            <div
              className={`rounded-full border px-3.5 py-1.5 text-xs font-medium ${
                status.auth_enabled
                  ? "border-emerald-800 bg-emerald-950/70 text-emerald-300"
                  : "border-slate-800 bg-slate-900 text-slate-400"
              }`}
            >
              API Token Enforcement:{" "}
              <span className="font-semibold text-white">
                {status.auth_enabled ? "Enabled" : "Disabled (Local Dev)"}
              </span>
            </div>
          )}
        </header>

        {error && (
          <div className="mt-6 rounded-lg border border-red-900 bg-red-950 p-4 text-red-300">
            {error}
          </div>
        )}

        {!status ? (
          <p className="mt-8 text-slate-400">Loading…</p>
        ) : (
          <>
            <section className="mt-8 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
              <Card
                label="Broker"
                value={status.broker_reachable ? "Reachable" : "Unreachable"}
                tone={status.broker_reachable ? "emerald" : "red"}
              />
              <Card
                label="Workers"
                value={String(status.worker_count)}
                tone={status.worker_count > 0 ? "emerald" : "red"}
              />
              <Card
                label="Expired leases"
                value={String(status.leases.expired_leases)}
                tone={status.leases.expired_leases > 0 ? "red" : "slate"}
              />
              <Card
                label="Live leases"
                value={String(status.leases.live_leases)}
                tone="cyan"
              />
              <Card
                label="Running cities"
                value={String(status.leases.running_cities)}
              />
              <Card
                label="Queued cities"
                value={String(status.leases.queued_cities)}
              />
              <Card
                label="Running batches"
                value={String(status.leases.running_batches)}
              />
              <Card
                label="Cancelling batches"
                value={String(status.leases.cancelling_batches)}
                tone={status.leases.cancelling_batches > 0 ? "amber" : "slate"}
              />
            </section>

            <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <h2 className="text-xl font-semibold">
                    Stale Cancellation Recovery
                  </h2>
                  <p className="mt-1 text-xs text-slate-400">
                    Transition orphaned{" "}
                    <span className="font-mono text-amber-300">cancelling</span>{" "}
                    batches and simulation jobs (with no active worker lease) to
                    terminal{" "}
                    <span className="font-mono text-slate-200">cancelled</span>{" "}
                    /{" "}
                    <span className="font-mono text-slate-200">
                      partial_completed
                    </span>{" "}
                    without deleting any historical database rows.
                  </p>
                </div>

                <div className="flex flex-wrap items-center gap-2.5">
                  <label className="flex items-center gap-2 text-xs text-slate-300">
                    <span>Older than (min):</span>
                    <input
                      type="number"
                      min={1}
                      max={43200}
                      value={olderThanMinutes}
                      onChange={(event) =>
                        setOlderThanMinutes(
                          Math.max(1, Number(event.target.value) || 30),
                        )
                      }
                      className="w-20 rounded-lg border border-slate-700 bg-slate-950 px-2.5 py-1.5 font-mono text-xs text-white"
                    />
                  </label>
                  <button
                    type="button"
                    disabled={recoveryLoading}
                    onClick={() => void handleRecover(true)}
                    className="rounded-lg border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-medium text-slate-200 hover:bg-slate-700 disabled:opacity-50"
                  >
                    Dry-Run Preview
                  </button>
                  <button
                    type="button"
                    disabled={recoveryLoading}
                    onClick={() => void handleRecover(false)}
                    className="rounded-lg bg-amber-600 px-3.5 py-1.5 text-xs font-semibold text-white hover:bg-amber-500 disabled:opacity-50"
                  >
                    Recover Stale Cancelling Jobs
                  </button>
                </div>
              </div>

              {recoveryError && (
                <div className="mt-4 rounded-lg border border-red-900 bg-red-950/80 p-3 text-xs text-red-300">
                  {recoveryError}
                </div>
              )}

              {recoveryResult && (
                <div className="mt-4 rounded-xl border border-slate-800 bg-slate-950/80 p-4 text-xs">
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className="font-semibold text-cyan-300">
                      {recoveryResult.dry_run
                        ? "Dry-Run Preview Result"
                        : "Recovery Executed"}
                    </span>
                    <span className="text-slate-400">
                      Batches: {recoveryResult.recovered_batch_ids.length} ·
                      Jobs: {recoveryResult.recovered_job_ids.length} ·
                      Transitioned cities:{" "}
                      {recoveryResult.transitioned_city_count}
                    </span>
                  </div>
                  {recoveryResult.items.length === 0 ? (
                    <p className="mt-2 text-slate-400">
                      No stale cancelling batches or simulation jobs older than{" "}
                      {recoveryResult.older_than_minutes} minutes were found.
                    </p>
                  ) : (
                    <ul className="mt-2 space-y-1 font-mono text-slate-300">
                      {recoveryResult.items.map((item) => (
                        <li key={`${item.kind}-${item.id}`}>
                          [{item.kind}] {item.id}: {item.previous_status} →{" "}
                          {item.target_status} ({item.age_minutes} min old,{" "}
                          {item.transitioned_city_count} cities)
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
              )}
            </section>

            <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <h2 className="text-xl font-semibold">Recovery Bounds</h2>
              <dl className="mt-4 grid gap-4 text-sm sm:grid-cols-2 lg:grid-cols-4">
                <Pair
                  label="Lease TTL"
                  value={`${status.lease_ttl_seconds} s`}
                />
                <Pair
                  label="Heartbeat interval"
                  value={`${status.heartbeat_interval_seconds} s`}
                />
                <Pair
                  label="Reaper interval"
                  value={`${status.reaper_interval_seconds} s`}
                />
                <Pair
                  label="Worst-case recovery after kill -9"
                  value={`${status.worst_case_recovery_seconds} s`}
                />
              </dl>
              <p className="mt-4 text-xs text-slate-500">
                A city whose worker dies is re-queued no later than lease TTL +
                reaper interval after its last heartbeat, and resumes from its
                last durable monthly checkpoint.
              </p>
            </section>

            <section className="mt-8 rounded-2xl border border-slate-800 bg-slate-900 p-6">
              <div className="flex items-baseline justify-between">
                <h2 className="text-xl font-semibold">Workers</h2>
                <span className="text-xs text-slate-500">
                  checked {formatRelativeTime(status.checked_at)}
                </span>
              </div>

              {status.workers.length === 0 ? (
                <p className="mt-4 text-sm text-red-300">
                  No worker answered the ping. Jobs will stay queued; expired
                  leases will not be reaped until a worker consuming the{" "}
                  <span className="font-mono">default</span> queue is up.
                </p>
              ) : (
                <table className="mt-4 w-full text-left text-sm">
                  <thead className="border-b border-slate-700 text-slate-400">
                    <tr>
                      <th className="px-3 py-2">Worker</th>
                      <th className="px-3 py-2">Active</th>
                      <th className="px-3 py-2">Reserved</th>
                    </tr>
                  </thead>
                  <tbody>
                    {status.workers.map((worker) => (
                      <tr
                        key={worker.name}
                        className="border-b border-slate-800"
                      >
                        <td className="px-3 py-2 font-mono text-slate-200">
                          {worker.name}
                        </td>
                        <td className="px-3 py-2">
                          {worker.active_task_count}
                        </td>
                        <td className="px-3 py-2">
                          {worker.reserved_task_count}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </section>
          </>
        )}
      </div>
    </main>
  );
}

function Card({
  label,
  value,
  tone = "slate",
}: {
  label: string;
  value: string;
  tone?: "slate" | "emerald" | "cyan" | "amber" | "red";
}) {
  const color = {
    slate: "text-slate-100",
    emerald: "text-emerald-300",
    cyan: "text-cyan-300",
    amber: "text-amber-300",
    red: "text-red-300",
  }[tone];

  return (
    <div className="rounded-xl border border-slate-800 bg-slate-900 p-5">
      <p className="text-sm text-slate-400">{label}</p>
      <p className={`mt-2 text-2xl font-semibold ${color}`}>{value}</p>
    </div>
  );
}

function Pair({ label, value }: { label: string; value: string }) {
  return (
    <div>
      <dt className="text-slate-500">{label}</dt>
      <dd className="mt-1 font-mono text-slate-200">{value}</dd>
    </div>
  );
}
