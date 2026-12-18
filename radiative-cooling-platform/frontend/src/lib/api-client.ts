import type {
  GaggeBenchmarkRequest,
  GaggeBenchmarkResponse,
} from "@/types/benchmark";
import type { BatchComparison, SimulationComparison } from "@/types/comparison";
import type {
  GeoJsonFeatureCollection,
  GlobalBatch,
  GlobalBatchCreate,
  GlobalBatchDetail,
  GlobalBatchEstimate,
  GlobalCity,
  CityCheckpointList,
  GlobalBatchListResponse,
  GlobalBatchSeriesCreate,
  GlobalBatchSeriesDetail,
  GlobalBatchSeriesListResponse,
  GlobalBatchDiurnalCreate,
  GlobalBatchDiurnalDetail,
  GlobalBatchDiurnalListResponse,
} from "@/types/global-batch";
import type {
  Material,
  MaterialCreate,
  MaterialListResponse,
  SpectrumBandSummary,
  SolarSpectrumBandSummary,
  SolarSpectrumType,
  SpectralOpticalDerivation,
  StandaloneSpectralDerivationResponse,
  SpectrumType,
  MaterialVersionListResponse,
  MaterialUpdate,
  MaterialVersion,
  MaterialVersionInput,
} from "@/types/material";
import type {
  OptimizationCreate,
  OptimizationEstimate,
  OptimizationJob,
  OptimizationJobDetail,
  OptimizationJobList,
} from "@/types/optimization";
import { apiFetch, withAccessToken } from "@/lib/api-fetch";
import type {
  OpsStatus,
  StaleCancellationRecoveryResponse,
} from "@/types/ops";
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
  ModelCompatibility,
  Paged,
  Screening,
  ScreeningCreate,
  ScreeningDetail,
  ScreeningEstimate,
  SurrogateDataset,
  SurrogateDatasetCreate,
  SurrogateDatasetDetail,
  SurrogateDatasetEstimate,
  SurrogateModel,
  SurrogateModelContext,
  SurrogateModelDetail,
  SurrogatePredictRequest,
  SurrogatePredictResponse,
  SurrogateTrainingCreate,
} from "@/types/surrogate";

export function resolveApiBaseUrl(
  raw: string | undefined = process.env.NEXT_PUBLIC_API_BASE_URL,
): string {
  if (raw === undefined) {
    return "http://localhost:8000";
  }
  const trimmed = raw.trim();
  if (trimmed === "" || trimmed === "same-origin" || trimmed === "/") {
    return "";
  }
  return trimmed.replace(/\/+$/, "");
}

const API_BASE_URL = resolveApiBaseUrl();

/**
 * Extract a human-readable error message from a FastAPI error response.
 *
 * FastAPI `detail` may be:
 * 1. A plain string
 * 2. A Pydantic validation error array
 * 3. A structured JSON object (`{code, message}`)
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

  return `${fallbackMessage}: HTTP ${response.status}`;
}

async function ensureOk(
  response: Response,
  fallback: string,
): Promise<Response> {
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response;
}

async function postJson<T>(
  path: string,
  body: unknown,
  fallback: string,
): Promise<T> {
  const response = await apiFetch(`${API_BASE_URL}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

async function putJson<T>(
  path: string,
  body: unknown,
  fallback: string,
): Promise<T> {
  const response = await apiFetch(`${API_BASE_URL}${path}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

async function getJson<T>(path: string, fallback: string): Promise<T> {
  const response = await apiFetch(`${API_BASE_URL}${path}`, {
    cache: "no-store",
  });
  if (!response.ok) throw new Error(await getErrorMessage(response, fallback));
  return response.json() as Promise<T>;
}

export async function runSimulation(
  request: SimulationRequest,
): Promise<SimulationResponse> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/simulations/run`, {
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
  const response = await apiFetch(`${API_BASE_URL}/api/v1/weather/cities`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch city list"),
    );
  }

  return response.json() as Promise<City[]>;
}

export async function getWeatherHistory(
  cityId: string,
  startTimeLocal: string,
  durationMinutes: number,
  options?: {
    source?: WeatherSourceId;
    includePhysicalExtras?: boolean;
  },
): Promise<WeatherTimeSeries> {
  const parameters = new URLSearchParams({
    city_id: cityId,
    start_time_local: startTimeLocal,
    duration_minutes: String(durationMinutes),
  });
  if (options?.source) {
    parameters.set("source", options.source);
  }
  if (options?.includePhysicalExtras) {
    parameters.set("include_physical_extras", "true");
  }

  const response = await apiFetch(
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

export function getWeatherHistoryExportUrl(
  cityId: string,
  startTimeLocal: string,
  durationMinutes: number,
  source: WeatherSourceId = "open_meteo_era5",
  format: "csv" | "json" | "parquet" = "csv",
): string {
  const parameters = new URLSearchParams({
    city_id: cityId,
    start_time_local: startTimeLocal,
    duration_minutes: String(durationMinutes),
    source,
    format,
  });
  return withAccessToken(
    `${API_BASE_URL}/api/v1/weather/history/export?${parameters.toString()}`,
  );
}

export async function runWeatherSimulation(
  request: WeatherSimulationRequest,
): Promise<WeatherSimulationResponse> {
  const response = await apiFetch(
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
  const response = await apiFetch(`${API_BASE_URL}/api/v1/simulations/jobs`, {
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
  const response = await apiFetch(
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

  const response = await apiFetch(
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
  const response = await apiFetch(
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
  const response = await apiFetch(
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
  return withAccessToken(
    `${API_BASE_URL}/api/v1/simulations/jobs/` +
      `${encodeURIComponent(jobId)}/events`,
  );
}

export async function getMaterials(
  search = "",
  includeArchived = false,
): Promise<MaterialListResponse> {
  const parameters = new URLSearchParams();
  if (search) parameters.set("search", search);
  if (includeArchived) parameters.set("include_archived", "true");

  const response = await apiFetch(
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
  const response = await apiFetch(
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
  const response = await apiFetch(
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
  const response = await apiFetch(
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
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/${encodeURIComponent(materialId)}`,
    { cache: "no-store" },
  );
  await ensureOk(response, "Failed to fetch material");
  return response.json() as Promise<Material>;
}

export async function createMaterial(
  request: MaterialCreate,
): Promise<Material> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/materials`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(request),
  });
  await ensureOk(response, "Failed to create material");
  return response.json() as Promise<Material>;
}

export async function uploadMaterialSpectrum(
  versionId: string,
  spectrumType: string,
  file: File,
) {
  const formData = new FormData();
  formData.append("spectrum_type", spectrumType);
  formData.append("file", file);
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/materials/versions/${encodeURIComponent(versionId)}/spectra`,
    { method: "POST", body: formData },
  );
  await ensureOk(response, "Failed to upload spectrum");
  return response.json();
}

export async function getMaterialSimulationInput(
  versionId: string,
): Promise<MaterialInput> {
  const response = await apiFetch(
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
  const response = await apiFetch(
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
  const response = await apiFetch(`${API_BASE_URL}/api/v1/model/metadata`);

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch model metadata"),
    );
  }

  return response.json() as Promise<ModelMetadata>;
}

export async function getModelParameters(): Promise<ModelParameterManifest> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/model/parameters`);

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Failed to fetch model parameters"),
    );
  }

  return response.json() as Promise<ModelParameterManifest>;
}

export function getSimulationExportUrl(
  jobId: string,
  format: "csv" | "weather_csv" | "json",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/simulations/jobs/` +
      `${jobId}/export?format=${format}`,
  );
}

export async function getGlobalCities(): Promise<GlobalCity[]> {
  const response = await apiFetch(
    `${API_BASE_URL}/api/v1/global-batches/cities`,
    { cache: "no-store" },
  );
  await ensureOk(response, "Unable to load supported cities");
  return (await response.json()).items as GlobalCity[];
}

export async function createGlobalBatch(
  request: GlobalBatchCreate,
): Promise<GlobalBatch> {
  return postJson<GlobalBatch>(
    "/api/v1/global-batches",
    request,
    "Unable to create global batch",
  );
}

export async function estimateGlobalBatch(
  request: GlobalBatchCreate,
): Promise<GlobalBatchEstimate> {
  return postJson<GlobalBatchEstimate>(
    "/api/v1/global-batches/estimate",
    request,
    "Unable to estimate global batch",
  );
}

export async function getGlobalBatch(
  batchId: string,
): Promise<GlobalBatchDetail> {
  return getJson<GlobalBatchDetail>(
    `/api/v1/global-batches/${encodeURIComponent(batchId)}`,
    "Unable to load global batch",
  );
}

export async function getGlobalBatchGeoJson(
  batchId: string,
): Promise<GeoJsonFeatureCollection> {
  return getJson<GeoJsonFeatureCollection>(
    `/api/v1/global-batches/${encodeURIComponent(batchId)}/geojson`,
    "Unable to load global map data",
  );
}

export async function cancelGlobalBatch(
  batchId: string,
): Promise<GlobalBatch> {
  return postJson<GlobalBatch>(
    `/api/v1/global-batches/${encodeURIComponent(batchId)}/cancel`,
    {},
    "Unable to cancel global batch",
  );
}

export async function retryFailedGlobalBatchCities(
  batchId: string,
): Promise<GlobalBatch> {
  return postJson<GlobalBatch>(
    `/api/v1/global-batches/${encodeURIComponent(batchId)}/retry-failed`,
    {},
    "Unable to retry failed cities",
  );
}

export function getGlobalBatchExportUrl(batchId: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/global-batches/${batchId}/export`,
  );
}

export async function createGlobalBatchSeries(
  request: GlobalBatchSeriesCreate,
): Promise<GlobalBatchSeriesDetail> {
  return postJson<GlobalBatchSeriesDetail>(
    "/api/v1/global-batches/series",
    request,
    "Unable to create multi-year global batch series",
  );
}

export async function listGlobalBatchSeries(
  limit = 20,
  offset = 0,
): Promise<GlobalBatchSeriesListResponse> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  return getJson<GlobalBatchSeriesListResponse>(
    `/api/v1/global-batches/series?${parameters.toString()}`,
    "Unable to load multi-year batch series",
  );
}

export async function getGlobalBatchSeries(
  seriesId: string,
): Promise<GlobalBatchSeriesDetail> {
  return getJson<GlobalBatchSeriesDetail>(
    `/api/v1/global-batches/series/${encodeURIComponent(seriesId)}`,
    "Unable to load multi-year batch series detail",
  );
}

export async function getGlobalBatchSeriesGeoJson(
  seriesId: string,
): Promise<GeoJsonFeatureCollection> {
  return getJson<GeoJsonFeatureCollection>(
    `/api/v1/global-batches/series/${encodeURIComponent(seriesId)}/geojson`,
    "Unable to load multi-year series map data",
  );
}

export function getGlobalBatchSeriesExportUrl(
  seriesId: string,
  format: "csv" | "json" = "csv",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/global-batches/series/${encodeURIComponent(seriesId)}/export?format=${format}`,
  );
}

export async function createGlobalBatchDiurnal(
  request: GlobalBatchDiurnalCreate,
): Promise<GlobalBatchDiurnalDetail> {
  return postJson<GlobalBatchDiurnalDetail>(
    "/api/v1/global-batches/diurnal",
    request,
    "Unable to create multi-window diurnal profile group",
  );
}

export async function listGlobalBatchDiurnal(
  limit = 20,
  offset = 0,
): Promise<GlobalBatchDiurnalListResponse> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  return getJson<GlobalBatchDiurnalListResponse>(
    `/api/v1/global-batches/diurnal?${parameters.toString()}`,
    "Unable to load multi-window diurnal profile groups",
  );
}

export async function getGlobalBatchDiurnal(
  groupId: string,
): Promise<GlobalBatchDiurnalDetail> {
  return getJson<GlobalBatchDiurnalDetail>(
    `/api/v1/global-batches/diurnal/${encodeURIComponent(groupId)}`,
    "Unable to load multi-window diurnal profile detail",
  );
}

export async function getGlobalBatchDiurnalGeoJson(
  groupId: string,
): Promise<GeoJsonFeatureCollection> {
  return getJson<GeoJsonFeatureCollection>(
    `/api/v1/global-batches/diurnal/${encodeURIComponent(groupId)}/geojson`,
    "Unable to load diurnal profile map data",
  );
}

export function getGlobalBatchDiurnalExportUrl(
  groupId: string,
  format: "csv" | "json" = "csv",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/global-batches/diurnal/${encodeURIComponent(groupId)}/export?format=${format}`,
  );
}

export async function compareWithGagge(
  request: GaggeBenchmarkRequest,
): Promise<GaggeBenchmarkResponse> {
  const response = await apiFetch(`${API_BASE_URL}/api/v1/benchmarks/gagge`, {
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

  const response = await apiFetch(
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
  return withAccessToken(
    `${API_BASE_URL}/api/v1/global-batches/${encodeURIComponent(batchId)}/events`,
  );
}

export async function listGlobalBatches(
  limit = 20,
  offset = 0,
): Promise<GlobalBatchListResponse> {
  const parameters = new URLSearchParams({
    limit: String(limit),
    offset: String(offset),
  });
  const response = await apiFetch(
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
  const response = await apiFetch(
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
  const response = await apiFetch(`${API_BASE_URL}/api/v1/ops/status`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(
      await getErrorMessage(response, "Unable to load operations status"),
    );
  }

  return response.json() as Promise<OpsStatus>;
}

export function recoverStaleCancellations(
  olderThanMinutes = 30,
  dryRun = false,
): Promise<StaleCancellationRecoveryResponse> {
  const parameters = new URLSearchParams({
    older_than_minutes: String(olderThanMinutes),
    dry_run: dryRun ? "true" : "false",
  });
  return postJson<StaleCancellationRecoveryResponse>(
    `/api/v1/ops/recover-stale-cancellations?${parameters.toString()}`,
    {},
    "Unable to recover stale cancelling jobs",
  );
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

export async function cancelOptimization(
  id: string,
): Promise<OptimizationJob> {
  const response = await apiFetch(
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
  const response = await apiFetch(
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
  const response = await apiFetch(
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
  const response = await apiFetch(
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

export const getSolarSpectrumSummary = (
  versionId: string,
  spectrumType: SolarSpectrumType,
  elevationM?: number,
) =>
  getJson<SolarSpectrumBandSummary>(
    `/api/v1/materials/versions/${encodeURIComponent(versionId)}/spectra/${spectrumType}/solar-summary` +
      (elevationM != null && elevationM > 0 ? `?elevation_m=${elevationM}` : ""),
    "Unable to summarise solar spectrum",
  );

export const getVersionSpectralDerivation = (
  versionId: string,
  temperatureK?: number,
  elevationM?: number,
) => {
  const params = new URLSearchParams();
  if (temperatureK != null) params.set("temperature_k", String(temperatureK));
  if (elevationM != null && elevationM > 0) params.set("elevation_m", String(elevationM));
  const qs = params.toString();
  return getJson<SpectralOpticalDerivation>(
    `/api/v1/materials/versions/${encodeURIComponent(versionId)}/spectral-derivation` +
      (qs ? `?${qs}` : ""),
    "Unable to derive optical parameters from spectra",
  );
};

export async function deriveStandaloneSpectra(options: {
  files: Partial<Record<SpectrumType, File>>;
  temperatureK?: number;
  elevationM?: number;
  existingSolarReflectance?: number;
  existingSolarTransmittance?: number;
  existingInfraredEmissivity?: number;
  existingInfraredTransmittance?: number;
}): Promise<StandaloneSpectralDerivationResponse> {
  const formData = new FormData();
  for (const [specType, file] of Object.entries(options.files)) {
    if (file) formData.append(specType, file);
  }
  if (options.temperatureK != null) formData.append("temperature_k", String(options.temperatureK));
  if (options.elevationM != null) formData.append("elevation_m", String(options.elevationM));
  if (options.existingSolarReflectance != null) {
    formData.append("existing_solar_reflectance", String(options.existingSolarReflectance));
  }
  if (options.existingSolarTransmittance != null) {
    formData.append("existing_solar_transmittance", String(options.existingSolarTransmittance));
  }
  if (options.existingInfraredEmissivity != null) {
    formData.append("existing_infrared_emissivity", String(options.existingInfraredEmissivity));
  }
  if (options.existingInfraredTransmittance != null) {
    formData.append("existing_infrared_transmittance", String(options.existingInfraredTransmittance));
  }
  const response = await apiFetch(`${API_BASE_URL}/api/v1/materials/derive-spectra`, {
    method: "POST",
    body: formData,
  });
  await ensureOk(response, "Unable to derive optical parameters from uploaded CSV spectra");
  return response.json() as Promise<StandaloneSpectralDerivationResponse>;
}

export const estimateSurrogateDataset = (body: SurrogateDatasetCreate) =>
  postJson<SurrogateDatasetEstimate>(
    "/api/v1/surrogate/datasets/estimate",
    body,
    "Unable to estimate surrogate dataset",
  );

export const createSurrogateDataset = (body: SurrogateDatasetCreate) =>
  postJson<SurrogateDataset>(
    "/api/v1/surrogate/datasets",
    body,
    "Unable to create surrogate dataset",
  );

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

export const listCompatibleSurrogateModels = (body: OptimizationCreate) =>
  postJson<ModelCompatibility[]>(
    "/api/v1/surrogate/models/compatible",
    body,
    "Unable to check surrogate compatibility",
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

export const getSurrogateDataset = (id: string) =>
  getJson<SurrogateDatasetDetail>(
    `/api/v1/surrogate/datasets/${encodeURIComponent(id)}`,
    "Unable to load dataset",
  );

export const backfillSurrogateAnchors = (id: string, includeState = false) =>
  postJson<SurrogateDataset>(
    `/api/v1/surrogate/datasets/${encodeURIComponent(id)}/backfill-anchors` +
      (includeState ? "?include_state=true" : ""),
    {},
    includeState ? "Unable to start state anchor backfill" : "Unable to start anchor backfill",
  );

export const predictSurrogate = (body: SurrogatePredictRequest) =>
  postJson<SurrogatePredictResponse>(
    "/api/v1/surrogate/predict",
    body,
    "Surrogate prediction failed",
  );

export function getSurrogateReportUrl(id: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/surrogate/models/${encodeURIComponent(id)}/report.md`,
  );
}

export function getSurrogateModelExportUrl(
  id: string,
  format: "csv" | "json" = "csv",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/surrogate/models/${encodeURIComponent(id)}/export?format=${format}`,
  );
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
  return withAccessToken(
    `${API_BASE_URL}/api/v1/comparisons/global-batches/export?${comparisonQuery(ids, baseline)}`,
  );
}

function simulationComparisonQuery(
  ids: string[],
  options?: {
    baseline?: string | null;
    skinThresholdC?: number;
    coreThresholdC?: number;
    kind?: "timeseries" | "summary" | "json";
  },
): string {
  const parameters = new URLSearchParams({ ids: ids.join(",") });
  if (options?.baseline) parameters.set("baseline", options.baseline);
  if (options?.skinThresholdC != null) {
    parameters.set("skin_threshold_c", String(options.skinThresholdC));
  }
  if (options?.coreThresholdC != null) {
    parameters.set("core_threshold_c", String(options.coreThresholdC));
  }
  if (options?.kind) parameters.set("kind", options.kind);
  return parameters.toString();
}

export const compareSimulations = (
  ids: string[],
  options?: {
    baseline?: string | null;
    skinThresholdC?: number;
    coreThresholdC?: number;
  },
) =>
  getJson<SimulationComparison>(
    `/api/v1/comparisons/simulations?${simulationComparisonQuery(ids, options)}`,
    "Simulation comparison failed",
  );

export function getSimulationComparisonExportUrl(
  ids: string[],
  kind: "timeseries" | "summary" | "json",
  options?: {
    baseline?: string | null;
    skinThresholdC?: number;
    coreThresholdC?: number;
  },
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/comparisons/simulations/export?${simulationComparisonQuery(ids, {
      ...options,
      kind,
    })}`,
  );
}

export function getOptimizationExportUrl(id: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/optimizations/${encodeURIComponent(id)}/export`,
  );
}

import type {
  RobustnessEstimate, RobustnessStudy, RobustnessStudyCreate, RobustnessStudyDetail,
  RobustnessStudyList, VariantPresetCatalog,
} from "@/types/robustness";

export const getVariantPresets = () =>
  getJson<VariantPresetCatalog>("/api/v1/robustness-studies/variant-presets", "Unable to load variant presets");

export const estimateRobustnessStudy = (body: RobustnessStudyCreate) =>
  postJson<RobustnessEstimate>("/api/v1/robustness-studies/estimate", body, "Unable to estimate study");

export const createRobustnessStudy = (body: RobustnessStudyCreate) =>
  postJson<RobustnessStudy>("/api/v1/robustness-studies", body, "Unable to create study");

export const listRobustnessStudies = () =>
  getJson<RobustnessStudyList>("/api/v1/robustness-studies?limit=50", "Unable to load studies");

export const getRobustnessStudy = (id: string) =>
  getJson<RobustnessStudyDetail>(`/api/v1/robustness-studies/${encodeURIComponent(id)}`, "Unable to load study");

export const cancelRobustnessStudy = (id: string) =>
  postJson<RobustnessStudy>(`/api/v1/robustness-studies/${encodeURIComponent(id)}/cancel`, {}, "Unable to cancel study");

export function getRobustnessExportUrl(id: string): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/robustness-studies/${encodeURIComponent(id)}/export`,
  );
}

import type {
  Atlas,
  AtlasCreate,
  AtlasDetail,
  AtlasEstimate,
  AtlasMaterial,
  AtlasQueryResponse,
  AtlasVerificationComparison,
  AtlasVerificationRecord,
} from "@/types/atlas";

const ATLASES = "/api/v1/surrogate/atlases";
const atlasPath = (id: string, suffix = "") => `${ATLASES}/${encodeURIComponent(id)}${suffix}`;

export const listAtlases = (limit = 50, offset = 0) =>
  getJson<Paged<Atlas>>(`${ATLASES}?limit=${limit}&offset=${offset}`, "Unable to load atlases");

export const getAtlas = (id: string) =>
  getJson<AtlasDetail>(atlasPath(id), "Unable to load atlas");

export const estimateAtlas = (body: AtlasCreate) =>
  postJson<AtlasEstimate>(`${ATLASES}/estimate`, body, "Unable to estimate atlas");

export const createAtlas = (body: AtlasCreate) =>
  postJson<Atlas>(ATLASES, body, "Unable to create atlas");

export const cancelAtlas = (id: string) =>
  postJson<Atlas>(atlasPath(id, "/cancel"), {}, "Unable to cancel atlas");

export const queryAtlas = (id: string, materials: AtlasMaterial[]) =>
  postJson<AtlasQueryResponse>(atlasPath(id, "/query"), { materials }, "Atlas query failed");

/** POST, so it cannot be a plain href like the other exports. */
export async function exportAtlasQuery(
  id: string,
  materials: AtlasMaterial[],
  format: "csv" | "json" = "csv",
): Promise<Blob> {
  const response = await apiFetch(
    `${API_BASE_URL}${atlasPath(id, `/query/export?format=${encodeURIComponent(format)}`)}`,
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ materials }),
    },
  );
  await ensureOk(response, "Atlas export failed");
  return response.blob();
}

export const verifyAtlasMaterial = (id: string, material: AtlasMaterial, cityIds?: string[]) =>
  postJson<AtlasVerificationRecord>(
    atlasPath(id, "/verify"),
    { material, city_ids: cityIds ?? null },
    "Unable to start physics verification",
  );

export const getAtlasVerification = (id: string, batchId: string) =>
  getJson<AtlasVerificationComparison>(
    atlasPath(id, `/verifications/${encodeURIComponent(batchId)}`),
    "Unable to load verification",
  );

// Stage 22 (ADR 0022): multi-source weather pipeline.
import type {
  CustomSite,
  CustomSiteCreate,
  CustomSiteCreated,
  CustomSiteList,
  WeatherCatalogFilters,
  WeatherCatalogResponse,
  WeatherComparisonCreate,
  WeatherComparisonResponse,
  WeatherPrefetchCreate,
  WeatherPrefetchStatus,
  WeatherPrefetchSubmitted,
  WeatherSourceInfo,
} from "@/types/weather";

const WEATHER = "/api/v1/weather";

export const getWeatherSources = () =>
  getJson<WeatherSourceInfo[]>(`${WEATHER}/sources`, "Unable to load weather sources");

export const getCustomSites = (includeArchived = false) =>
  getJson<CustomSiteList>(
    `${WEATHER}/sites?include_archived=${includeArchived ? "true" : "false"}`,
    "Unable to load custom sites",
  );

export const createCustomSite = (body: CustomSiteCreate) =>
  postJson<CustomSiteCreated>(`${WEATHER}/sites`, body, "Unable to register site");

export async function archiveCustomSite(siteId: string): Promise<CustomSite> {
  const response = await apiFetch(
    `${API_BASE_URL}${WEATHER}/sites/${encodeURIComponent(siteId)}`,
    { method: "DELETE" },
  );
  await ensureOk(response, "Unable to archive site");
  return response.json() as Promise<CustomSite>;
}

export function getWeatherCatalog(filters: WeatherCatalogFilters = {}) {
  const parameters = new URLSearchParams();
  if (filters.cityId) parameters.set("city_id", filters.cityId);
  if (filters.source) parameters.set("source", filters.source);
  const query = parameters.toString();
  return getJson<WeatherCatalogResponse>(
    `${WEATHER}/catalog${query ? `?${query}` : ""}`,
    "Unable to load weather catalog",
  );
}

export const startWeatherPrefetch = (body: WeatherPrefetchCreate) =>
  postJson<WeatherPrefetchSubmitted>(`${WEATHER}/prefetch`, body, "Unable to start prefetch");

export const getWeatherPrefetch = (taskId: string) =>
  getJson<WeatherPrefetchStatus>(
    `${WEATHER}/prefetch/${encodeURIComponent(taskId)}`,
    "Unable to load prefetch status",
  );

export const compareWeatherSources = (body: WeatherComparisonCreate) =>
  postJson<WeatherComparisonResponse>(`${WEATHER}/compare`, body, "Weather source comparison failed");

// Stage 24 (ADR 0024): literature material presets, batch simulation matrix,
// screening raw exports, and on-demand weather refresh.
import type {
  MaterialPresetItem,
  MaterialPresetSeedResponse,
} from "@/types/material";
import type { BatchSimulationSubmitted } from "@/types/simulation";
import type {
  WeatherRefreshConfigResponse,
  WeatherRefreshConfigUpdate,
  WeatherRefreshCreate,
  WeatherRefreshResponse,
  WeatherSourceId,
} from "@/types/weather";

export const getMaterialPresets = () =>
  getJson<MaterialPresetItem[]>(
    "/api/v1/materials/presets",
    "Unable to load literature material presets",
  );

export const seedMaterialPresets = () =>
  postJson<MaterialPresetSeedResponse>(
    "/api/v1/materials/seed-presets",
    {},
    "Unable to seed literature material presets",
  );

export const createSimulationJobBatch = (requests: WeatherSimulationRequest[]) =>
  postJson<BatchSimulationSubmitted>(
    "/api/v1/simulations/jobs/batch",
    { requests },
    "Unable to create batch simulation jobs",
  );

export function getScreeningExportUrl(
  screeningId: string,
  format: "csv" | "json" = "csv",
): string {
  return withAccessToken(
    `${API_BASE_URL}/api/v1/surrogate/screenings/${encodeURIComponent(screeningId)}/export?format=${format}`,
  );
}

export const getWeatherRefreshConfig = () =>
  getJson<WeatherRefreshConfigResponse>(
    `${WEATHER}/refresh-config`,
    "Unable to load weather refresh configuration",
  );

export const updateWeatherRefreshConfig = (body: WeatherRefreshConfigUpdate) =>
  putJson<WeatherRefreshConfigResponse>(
    `${WEATHER}/refresh-config`,
    body,
    "Unable to save scheduled weather refresh configuration",
  );

export const triggerWeatherRefresh = (body: WeatherRefreshCreate) =>
  postJson<WeatherRefreshResponse>(
    `${WEATHER}/refresh`,
    body,
    "On-demand weather refresh failed",
  );