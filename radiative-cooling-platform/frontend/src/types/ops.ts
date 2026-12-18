export type WorkerStatus = {
  name: string;
  active_task_count: number;
  reserved_task_count: number;
};

export type LeaseSummary = {
  running_cities: number;
  queued_cities: number;
  live_leases: number;
  expired_leases: number;
  running_batches: number;
  cancelling_batches: number;
};

export type OpsStatus = {
  checked_at: string;
  broker_reachable: boolean;
  worker_count: number;
  workers: WorkerStatus[];
  leases: LeaseSummary;
  lease_ttl_seconds: number;
  heartbeat_interval_seconds: number;
  reaper_interval_seconds: number;
  worst_case_recovery_seconds: number;
  auth_enabled?: boolean;
};

export type StaleCancellationRecoveryItem = {
  kind: "global_batch" | "simulation_job";
  id: string;
  previous_status: string;
  target_status: string;
  age_minutes: number;
  transitioned_city_count: number;
};

export type StaleCancellationRecoveryResponse = {
  checked_at: string;
  older_than_minutes: number;
  dry_run: boolean;
  recovered_batch_ids: string[];
  recovered_job_ids: string[];
  transitioned_city_count: number;
  skipped_live_lease_batch_ids: string[];
  skipped_live_lease_job_ids: string[];
  items: StaleCancellationRecoveryItem[];
};
