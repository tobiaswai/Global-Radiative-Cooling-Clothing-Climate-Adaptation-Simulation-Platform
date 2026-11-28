import type {
  GaggeBenchmarkRequest,
  GaggeBenchmarkResponse,
} from "@/types/benchmark";
import type {
  GeoJsonFeatureCollection,
  GlobalBatch,
  GlobalBatchCreate,
  GlobalBatchDetail,
  GlobalBatchEstimate,
  GlobalCity,
  CityCheckpointList,
  GlobalBatchListResponse,
} from "@/types/global-batch";

import type { OpsStatus } from "@/types/ops";

import type {
  OptimizationCreate,
  OptimizationEstimate,
  OptimizationJob,
  OptimizationJobDetail,
  OptimizationJobList,
} from "@/types/optimization";

import type {
  Material,
  MaterialCreate,
  MaterialListResponse,
  SpectrumBandSummary,
  MaterialVersionListResponse,
  MaterialUpdate,
  MaterialVersion,
  MaterialVersionInput,
} from "@/types/material";
import type {
  City,
  MaterialInput,
  SimulationJob,
  SimulationJobDetail,
  SimulationJobList,
  SimulationRequest,
  SimulationResponse,
  WeatherSimulationRequest,
  WeatherSimulationResponse,
  WeatherTimeSeries,
  MaterialFieldManifest,
  ModelMetadata,
  ModelParameterManifest,
} from "@/types/simulation";

import type {
  Paged,
  Screening,
  ScreeningCreate,
  ScreeningDetail,
  ScreeningEstimate,
  SurrogateDataset,
  SurrogateModel,
  SurrogateModelContext,
  SurrogateModelDetail,
  SurrogatePredictRequest,
  SurrogatePredictResponse,
  SurrogateTrainingCreate,
} from "@/types/surrogate";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

/**
 * 嘗試從後端回應中取得可讀的錯誤訊息。
 *
 * FastAPI 的 detail 可能是：
 * 1. 字串
 * 2. Pydantic 驗證錯誤陣列
 * 3. 其他 JSON 物件
 */
async function getErrorMessage(
  response: Response,
  fallbackMessage: string,
): Promise<string> {
  const errorBody: unknown = await response.json().catch(() => null);

  if (
    typeof errorBody === "object" &&
    errorBody !== null &&
    "detail" in errorBody
  ) {
    const detail = (
      errorBody as {
        detail?: unknown;
      }
    ).detail;

    if (typeof detail === "object" && detail !== null && "message" in detail) {
      const { code, message } = detail as { code?: string; message?: string };
      return code ? `${message} [${code}]` : String(message);
    }

    if (Array.isArray(detail)) {
      return (detail as Array<{ loc?: unknown[]; msg?: string }>)
        .map((item) => {
          const loc = (item.loc ?? [])
            .filter((part) => part !== "body")
            .join(".");
          return loc
            ? `${loc}: ${item.msg}`
            : String(item.msg ?? JSON.stringify(item));
        })
        .join("; ");
    }

    if (typeof detail === "string") {
      return detail;
    }

    if (detail !== undefined) {
      return JSON.stringify(detail);
    }
  }

  return `${fallbackMessage}：HTTP ${response.status}`;
}

export async function runSimulation(
  request: SimulationRequest,
): Promise<SimulationResponse> {
  const response = await fetch(`${API_BASE_URL}/api/v1/simulations/run`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Simulation request failed"),
    );
  }

  return response.json() as Promise<SimulationResponse>;
}

export async function getCities(): Promise<City[]> {
  const response = await fetch(`${API_BASE_URL}/api/v1/weather/cities`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(await getErrorMessage(response, "Failed to fetch city list"));
  }

  return response.json() as Promise<City[]>;
}

export async function getWeatherHistory(
  cityId: string,
  startTimeLocal: string,
  durationMinutes: number,
): Promise<WeatherTimeSeries> {
  const parameters = new URLSearchParams({
    city_id: cityId,
    start_time_local: startTimeLocal,
    duration_minutes: String(durationMinutes),
  });

  const response = await fetch(
    `${API_BASE_URL}/api/v1/weather/history?${parameters.toString()}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch weather history"),
    );
  }

  return response.json() as Promise<WeatherTimeSeries>;
}

export async function runWeatherSimulation(
  request: WeatherSimulationRequest,
): Promise<WeatherSimulationResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/simulations/run-weather`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(request),
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Weather simulation failed"),
    );
  }

  return response.json() as Promise<WeatherSimulationResponse>;
}

export async function createSimulationJob(
  request: WeatherSimulationRequest,
): Promise<SimulationJob> {
  const response = await fetch(`${API_BASE_URL}/api/v1/simulations/jobs`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to create simulation job"),
    );
  }

  return response.json() as Promise<SimulationJob>;
}

export async function getSimulationJob(
  jobId: string,
): Promise<SimulationJobDetail> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/simulations/jobs/${encodeURIComponent(jobId)}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch simulation job"),
    );
  }

  return response.json() as Promise<SimulationJobDetail>;
}

export async function getSimulationJobs(
  limit = 20,
  offset = 0,
  materialVersionId?: string,
): Promise<SimulationJobList> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });

  if (materialVersionId) {
    parameters.set("material_version_id", materialVersionId);
  }

  const response = await fetch(
    `${API_BASE_URL}/api/v1/simulations/jobs?${parameters.toString()}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch simulation job list"),
    );
  }

  return response.json() as Promise<SimulationJobList>;
}

export async function getSimulationResult(
  jobId: string,
): Promise<WeatherSimulationResponse> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/simulations/jobs/${encodeURIComponent(jobId)}/result`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch simulation result"),
    );
  }

  return response.json() as Promise<WeatherSimulationResponse>;
}

export async function cancelSimulationJob(
  jobId: string,
): Promise<SimulationJob> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/simulations/jobs/${encodeURIComponent(jobId)}/cancel`,
    {
      method: "POST",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to cancel simulation job"),
    );
  }

  return response.json() as Promise<SimulationJob>;
}

export function getSimulationEventsUrl(jobId: string): string {
  return (
    `${API_BASE_URL}/api/v1/simulations/jobs/` +
    `${encodeURIComponent(jobId)}/events`
  );
}

export async function getMaterials(
  search = "",
  includeArchived = false,
): Promise<MaterialListResponse> {
  const parameters = new URLSearchParams();
  if (search) parameters.set("search", search);
  if (includeArchived) parameters.set("include_archived", "true");

  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials?${parameters}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch material list"),
    );
  }

  return response.json() as Promise<MaterialListResponse>;
}

export async function updateMaterial(
  materialId: string,
  update: MaterialUpdate,
): Promise<Material> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/${encodeURIComponent(materialId)}`,
    {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(update),
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to update material"),
    );
  }

  return response.json() as Promise<Material>;
}

export async function deleteMaterial(materialId: string): Promise<void> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/${encodeURIComponent(materialId)}`,
    { method: "DELETE" },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to delete material"),
    );
  }
}

export async function createMaterialVersion(
  materialId: string,
  version: MaterialVersionInput,
): Promise<MaterialVersion> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/${encodeURIComponent(materialId)}/versions`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(version),
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to create material version"),
    );
  }

  return response.json() as Promise<MaterialVersion>;
}

export async function getMaterial(materialId: string): Promise<Material> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/${materialId}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error("Failed to fetch material");
  }

  return response.json();
}

export async function createMaterial(
  request: MaterialCreate,
): Promise<Material> {
  const response = await fetch(`${API_BASE_URL}/api/v1/materials`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    const body = await response.json().catch(() => null);

    throw new Error(body?.detail ?? "Failed to create material");
  }

  return response.json();
}

export async function uploadMaterialSpectrum(
  versionId: string,
  spectrumType: string,
  file: File,
) {
  const formData = new FormData();

  formData.append("spectrum_type", spectrumType);
  formData.append("file", file);

  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/versions/${versionId}/spectra`,
    {
      method: "POST",
      body: formData,
    },
  );

  if (!response.ok) {
    const body = await response.json().catch(() => null);

    throw new Error(body?.detail ?? "Failed to upload spectrum");
  }

  return response.json();
}

export async function getMaterialSimulationInput(
  versionId: string,
): Promise<MaterialInput> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/versions/${encodeURIComponent(versionId)}/simulation-input`,
    { cache: "no-store" },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(
        response,
        "Failed to fetch material simulation input",
      ),
    );
  }

  return response.json() as Promise<MaterialInput>;
}

export async function getMaterialFieldManifest(): Promise<MaterialFieldManifest> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/model/material-fields`,
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch material field manifest"),
    );
  }

  return response.json() as Promise<MaterialFieldManifest>;
}

export async function getModelMetadata(): Promise<ModelMetadata> {
  const response = await fetch(`${API_BASE_URL}/api/v1/model/metadata`);

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch model metadata"),
    );
  }

  return response.json() as Promise<ModelMetadata>;
}

export async function getModelParameters(): Promise<ModelParameterManifest> {
  const response = await fetch(`${API_BASE_URL}/api/v1/model/parameters`);

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch model parameters"),
    );
  }

  return response.json() as Promise<ModelParameterManifest>;
}

export function getSimulationExportUrl(
  jobId: string,
  format: "csv" | "json",
): string {
  return (
    `${API_BASE_URL}/api/v1/simulations/jobs/` +
    `${jobId}/export?format=${format}`
  );
}

export async function getGlobalCities(): Promise<GlobalCity[]> {
  const response = await fetch(`${API_BASE_URL}/api/v1/global-batches/cities`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error("Unable to load supported cities");
  }

  const body = await response.json();

  return body.items;
}

export async function createGlobalBatch(
  request: GlobalBatchCreate,
): Promise<GlobalBatch> {
  const response = await fetch(`${API_BASE_URL}/api/v1/global-batches`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    const body = await response.json().catch(() => null);

    throw new Error(body?.detail ?? "Unable to create global batch");
  }

  return response.json();
}

export async function estimateGlobalBatch(
  request: GlobalBatchCreate,
): Promise<GlobalBatchEstimate> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/global-batches/estimate`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(request),
    },
  );

  if (!response.ok) {
    const body = await response.json().catch(() => null);

    throw new Error(body?.detail ?? "Unable to estimate global batch");
  }

  return response.json();
}

export async function getGlobalBatch(
  batchId: string,
): Promise<GlobalBatchDetail> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/global-batches/${batchId}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error("Unable to load global batch");
  }

  return response.json();
}

export async function getGlobalBatchGeoJson(
  batchId: string,
): Promise<GeoJsonFeatureCollection> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/global-batches/${batchId}/geojson`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error("Unable to load global map data");
  }

  return response.json();
}

export async function cancelGlobalBatch(
  batchId: string,
): Promise<GlobalBatch> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/global-batches/${batchId}/cancel`,
    {
      method: "POST",
    },
  );

  if (!response.ok) {
    const body = await response.json().catch(() => null);

    throw new Error(body?.detail ?? "Unable to cancel global batch");
  }

  return response.json();
}

export async function retryFailedGlobalBatchCities(
  batchId: string,
): Promise<GlobalBatch> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/global-batches/${batchId}/retry-failed`,
    {
      method: "POST",
    },
  );

  if (!response.ok) {
    const body = await response.json().catch(() => null);

    throw new Error(body?.detail ?? "Unable to retry failed cities");
  }

  return response.json();
}

export function getGlobalBatchExportUrl(batchId: string): string {
  return `${API_BASE_URL}/api/v1/global-batches/${batchId}/export`;
}

export async function compareWithGagge(
  request: GaggeBenchmarkRequest,
): Promise<GaggeBenchmarkResponse> {
  const response = await fetch(`${API_BASE_URL}/api/v1/benchmarks/gagge`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(request),
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Gagge benchmark request failed"),
    );
  }

  return response.json() as Promise<GaggeBenchmarkResponse>;
}

export async function getMaterialVersions(
  includeArchived = false,
  limit = 200,
): Promise<MaterialVersionListResponse> {
  const parameters = new URLSearchParams({
    include_archived: String(includeArchived),
    limit: String(limit),
  });

  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/versions?${parameters}`,
    { cache: "no-store" },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch material versions"),
    );
  }

  return response.json() as Promise<MaterialVersionListResponse>;
}

export function getGlobalBatchEventsUrl(batchId: string): string {
  return `${API_BASE_URL}/api/v1/global-batches/${encodeURIComponent(batchId)}/events`;
}

export async function listGlobalBatches(
  limit = 20,
  offset = 0,
): Promise<GlobalBatchListResponse> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  const response = await fetch(
    `${API_BASE_URL}/api/v1/global-batches?${parameters}`,
    {
      cache: "no-store",
    },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load global batches"),
    );
  }

  return response.json() as Promise<GlobalBatchListResponse>;
}

export async function getGlobalBatchCityCheckpoints(
  batchId: string,
  cityResultId: string,
): Promise<CityCheckpointList> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/global-batches/${encodeURIComponent(batchId)}` +
      `/cities/${encodeURIComponent(cityResultId)}/checkpoints`,
    { cache: "no-store" },
  );

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load city checkpoints"),
    );
  }

  return response.json() as Promise<CityCheckpointList>;
}

export async function getOpsStatus(): Promise<OpsStatus> {
  const response = await fetch(`${API_BASE_URL}/api/v1/ops/status`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load operations status"),
    );
  }

  return response.json() as Promise<OpsStatus>;
}

async function postJson<T>(
  path: string,
  body: unknown,
  fallback: string,
): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

export function estimateOptimization(request: OptimizationCreate) {
  return postJson<OptimizationEstimate>(
    "/api/v1/optimizations/estimate",
    request,
    "Unable to estimate optimization",
  );
}

export function createOptimization(request: OptimizationCreate) {
  return postJson<OptimizationJob>(
    "/api/v1/optimizations",
    request,
    "Unable to create optimization",
  );
}

export async function cancelOptimization(id: string): Promise<OptimizationJob> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/optimizations/${encodeURIComponent(id)}/cancel`,
    { method: "POST" },
  );
  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to cancel optimization"),
    );
  }
  return response.json() as Promise<OptimizationJob>;
}

export async function listOptimizations(
  limit = 20,
  offset = 0,
): Promise<OptimizationJobList> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  const response = await fetch(
    `${API_BASE_URL}/api/v1/optimizations?${parameters}`,
    { cache: "no-store" },
  );
  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load optimizations"),
    );
  }
  return response.json() as Promise<OptimizationJobList>;
}

export async function getOptimization(
  id: string,
): Promise<OptimizationJobDetail> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/optimizations/${encodeURIComponent(id)}`,
    { cache: "no-store" },
  );
  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load optimization"),
    );
  }
  return response.json() as Promise<OptimizationJobDetail>;
}

export async function getSpectrumBandSummary(
  versionId: string,
  spectrumType: "mir_emissivity" | "mir_transmittance",
): Promise<SpectrumBandSummary> {
  const response = await fetch(
    `${API_BASE_URL}/api/v1/materials/versions/${encodeURIComponent(versionId)}` +
      `/spectra/${spectrumType}/band-summary`,
    { cache: "no-store" },
  );
  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to summarise spectrum"),
    );
  }
  return response.json() as Promise<SpectrumBandSummary>;
}

async function getJson<T>(path: string, fallback: string): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    cache: "no-store",
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

export const listSurrogateDatasets = () =>
  getJson<Paged<SurrogateDataset>>(
    "/api/v1/surrogate/datasets?limit=50",
    "Unable to load datasets",
  );

export const listSurrogateModels = () =>
  getJson<Paged<SurrogateModel>>(
    "/api/v1/surrogate/models?limit=50",
    "Unable to load models",
  );

export const getSurrogateModel = (id: string) =>
  getJson<SurrogateModelDetail>(
    `/api/v1/surrogate/models/${encodeURIComponent(id)}`,
    "Unable to load model",
  );

export const getSurrogateModelContext = (id: string) =>
  getJson<SurrogateModelContext>(
    `/api/v1/surrogate/models/${encodeURIComponent(id)}/context`,
    "Unable to load model context",
  );

export const trainSurrogateModel = (body: SurrogateTrainingCreate) =>
  postJson<SurrogateModel>(
    "/api/v1/surrogate/models",
    body,
    "Unable to start training",
  );

export const cancelSurrogateDataset = (id: string) =>
  postJson<SurrogateDataset>(
    `/api/v1/surrogate/datasets/${encodeURIComponent(id)}/cancel`,
    {},
    "Unable to cancel",
  );

export const backfillSurrogateAnchors = (id: string) =>
  postJson<SurrogateDataset>(
    `/api/v1/surrogate/datasets/${encodeURIComponent(id)}/backfill-anchors`,
    {},
    "Unable to start anchor backfill",
  );

export const predictSurrogate = (body: SurrogatePredictRequest) =>
  postJson<SurrogatePredictResponse>(
    "/api/v1/surrogate/predict",
    body,
    "Surrogate prediction failed",
  );

export function getSurrogateReportUrl(id: string): string {
  return `${API_BASE_URL}/api/v1/surrogate/models/${encodeURIComponent(id)}/report.md`;
}

export const estimateScreening = (body: ScreeningCreate) =>
  postJson<ScreeningEstimate>(
    "/api/v1/surrogate/screenings/estimate",
    body,
    "Unable to estimate screening",
  );

export const createScreening = (body: ScreeningCreate) =>
  postJson<Screening>(
    "/api/v1/surrogate/screenings",
    body,
    "Unable to create screening",
  );

export const listScreenings = () =>
  getJson<Paged<Screening>>(
    "/api/v1/surrogate/screenings?limit=50",
    "Unable to load screenings",
  );

export const getScreening = (id: string) =>
  getJson<ScreeningDetail>(
    `/api/v1/surrogate/screenings/${encodeURIComponent(id)}`,
    "Unable to load screening",
  );

export const cancelScreening = (id: string) =>
  postJson<Screening>(
    `/api/v1/surrogate/screenings/${encodeURIComponent(id)}/cancel`,
    {},
    "Unable to cancel screening",
  );

import type { BatchComparison } from "@/types/comparison";

function comparisonQuery(ids: string[], baseline?: string | null): string {
  const parameters = new URLSearchParams({ ids: ids.join(",") });
  if (baseline) parameters.set("baseline", baseline);
  return parameters.toString();
}

export const compareGlobalBatches = (
  ids: string[],
  baseline?: string | null,
) =>
  getJson<BatchComparison>(
    `/api/v1/comparisons/global-batches?${comparisonQuery(ids, baseline)}`,
    "Comparison failed",
  );

export function getComparisonExportUrl(
  ids: string[],
  baseline?: string | null,
): string {
  return `${API_BASE_URL}/api/v1/comparisons/global-batches/export?${comparisonQuery(ids, baseline)}`;
}

export function getOptimizationExportUrl(id: string): string {
  return `${API_BASE_URL}/api/v1/optimizations/${encodeURIComponent(id)}/export`;
}