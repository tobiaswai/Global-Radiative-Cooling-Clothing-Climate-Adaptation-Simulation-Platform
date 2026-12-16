import type { GlobalCityStatus } from "@/types/global-batch";

export type CheckpointCellState = "outside" | "checkpointed" | "running" | "pending";

export type CheckpointCell = {
  month: number;
  state: CheckpointCellState;
};

/**
 * Contiguous execution order of months in [startMonth, endMonth], supporting
 * cross-year Southern Hemisphere seasonal spans when startMonth > endMonth (e.g. 12..2 -> [12, 1, 2]).
 */
export function orderedBatchMonths(startMonth: number, endMonth: number): number[] {
  const s = Math.min(12, Math.max(1, Math.trunc(startMonth)));
  const e = Math.min(12, Math.max(1, Math.trunc(endMonth)));
  if (s <= e) {
    return Array.from({ length: e - s + 1 }, (_, i) => s + i);
  }
  const tail = Array.from({ length: 12 - s + 1 }, (_, i) => s + i);
  const head = Array.from({ length: e }, (_, i) => i + 1);
  return [...tail, ...head];
}

export function isMonthInWindow(month: number, startMonth: number, endMonth: number): boolean {
  if (startMonth <= endMonth) {
    return month >= startMonth && month <= endMonth;
  }
  return month >= startMonth || month <= endMonth;
}

/**
 * Twelve cells, one per calendar month. Months outside [startMonth, endMonth]
 * (including cross-year spans where startMonth > endMonth) are "outside";
 * months with a durable checkpoint are "checkpointed"; for a running city the
 * first missing month in execution order is "running"; the rest are "pending".
 */
export function buildCheckpointCells(
  startMonth: number,
  endMonth: number,
  checkpointMonths: readonly number[],
  status: GlobalCityStatus | string,
): CheckpointCell[] {
  const done = new Set(checkpointMonths);
  const executionOrder = orderedBatchMonths(startMonth, endMonth);
  const runningMonth =
    status === "running" ? (executionOrder.find((m) => !done.has(m)) ?? null) : null;

  return Array.from({ length: 12 }, (_, index) => {
    const month = index + 1;

    if (!isMonthInWindow(month, startMonth, endMonth)) {
      return { month, state: "outside" as const };
    }
    if (done.has(month)) {
      return { month, state: "checkpointed" as const };
    }
    if (runningMonth === month) {
      return { month, state: "running" as const };
    }
    return { month, state: "pending" as const };
  });
}

export function monthsFromCheckpoint(
  checkpointMonths: readonly number[],
  resumedFromCheckpoint: boolean,
  completedMonthCount: number,
): { restored: number; computed: number } {
  if (!resumedFromCheckpoint) return { restored: 0, computed: completedMonthCount };
  const restored = Math.min(checkpointMonths.length, completedMonthCount);
  return { restored, computed: Math.max(0, completedMonthCount - restored) };
}