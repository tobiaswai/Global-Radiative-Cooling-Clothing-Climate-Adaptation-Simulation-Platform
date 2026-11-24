export type BatchComparisonMember = {
  id: string; name: string; status: string; created_at: string; completed_city_count: number;
  environment_label: string; model_version: string | null; rc_material_name: string;
  met: number; walking_speed_m_s: number;
};

export type ComparisonRow = {
  city_id: string; city_name: string; country: string; metric: string;
  values: (number | null)[]; deltas: (number | null)[];
};

export type BatchComparison = {
  baseline_batch_id: string;
  members: BatchComparisonMember[];
  metrics: string[];
  common_city_ids: string[];
  missing_city_ids: Record<string, string[]>;
  rows: ComparisonRow[];
  summary: { metric: string; batch_id: string; city_count: number; mean: number | null; mean_delta: number | null }[];
  rank_agreement: { metric: string; batch_id: string; city_count: number; spearman: number | null }[];
  request_differences: { field: string; values: unknown[] }[];
  warnings: string[];
};