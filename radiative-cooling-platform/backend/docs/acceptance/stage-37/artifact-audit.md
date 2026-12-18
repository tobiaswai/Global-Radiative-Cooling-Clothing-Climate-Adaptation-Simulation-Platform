# Stage 37 Read-Only Artifact & Database Integrity Audit

- **Audited at (UTC)**: `2026-12-18T03:29:10.242319+00:00`
- **Mode**: Strictly read-only (`deletions_performed = 0`)
- **Stuck `cancelling` global batches**: `0`
- **Stuck `cancelling` simulation jobs**: `0`
- **All Stage 31–36 protected canonical assets healthy**: `True`
- **Missing files on completed records**: `1`

## 1. Protected Canonical Assets (`Stages 31–36`)

| Label | Kind | ID | Status | File Exists | SHA-256 Verified | Size (KB) |
| --- | --- | --- | --- | --- | --- | ---: |
| `S31-M9` | `surrogate_model` | `b5b562b2-fc73-4ca9-9deb-083eb3481c03` | `completed` | `True` | `True` | 2854.1 |
| `S31-A4` | `surrogate_atlas` | `30caae49-e87b-416b-b3fa-22218c1d2fad` | `completed` | `True` | `True` | 77.2 |
| `S33-M10` | `surrogate_model` | `cd19009a-26d3-46b4-9dae-37c146d72a9d` | `completed` | `True` | `True` | 2855.5 |
| `S34-A6` | `surrogate_atlas` | `19f7c365-c455-43a2-9ca6-181169ff40d5` | `completed` | `True` | `True` | 46.9 |
| `S35-D9` | `surrogate_dataset` | `d4ecef21-1e68-4a44-bd48-72153be14612` | `completed` | `True` | `True` | 69522.6 |
| `S35-M11` | `surrogate_model` | `0ef282e6-9593-435a-973a-b5b5fe541a05` | `completed` | `True` | `True` | 10464.7 |
| `S35-A7` | `surrogate_atlas` | `8fe0c8da-5bdf-4b46-992c-47561d5fe363` | `completed` | `True` | `True` | 481.2 |
| `S35-A7b` | `surrogate_atlas` | `ce79ec12-4f45-450c-b81d-b4e15c59c5e0` | `completed` | `True` | `True` | 484.3 |
| `S35-M12` | `surrogate_model` | `95bd63b2-4c2c-4497-a5f0-ba5f8a8def25` | `completed` | `True` | `True` | 6722.7 |
| `S35-M13` | `surrogate_model` | `aa06f20a-6c98-4640-8d9e-1f2200c9c65b` | `completed` | `True` | `True` | 10257.4 |
| `S36-Diurnal-4City-Summer-2023` | `diurnal_batch_group` | `43a356a1-733c-4d28-bd1e-41b23aa10054` | `completed` | `True` | `True` | 0.0 |

## 2. PostgreSQL Table Inventory

| Table | Total Rows | Status Breakdown |
| --- | ---: | --- |
| `materials` | 13 | — |
| `material_versions` | 15 | — |
| `simulation_jobs` | 70 | `cancelled`: 1, `completed`: 64, `failed`: 5 |
| `global_batch_jobs` | 61 | `cancelled`: 5, `completed`: 53, `partial_completed`: 3 |
| `global_city_results` | 602 | `cancelled`: 41, `completed`: 561 |
| `global_city_checkpoints` | 4346 | — |
| `optimization_jobs` | 199 | `cancelled`: 7, `completed`: 192 |
| `robustness_studies` | 7 | `cancelled`: 1, `completed`: 6 |
| `surrogate_datasets` | 28 | `cancelled`: 10, `completed`: 18 |
| `surrogate_dataset_chunks` | 7976 | `cancelled`: 2296, `completed`: 5680 |
| `surrogate_models` | 35 | `completed`: 33, `failed`: 2 |
| `surrogate_screenings` | 9 | `completed`: 9 |
| `surrogate_atlases` | 22 | `cancelled`: 1, `completed`: 20, `failed`: 1 |

## 3. On-Disk Storage Directories (`backend/data/`)

| Directory | Exists | File Count | Total (MB) | DB-Referenced | Cache / Export / Standalone |
| --- | --- | ---: | ---: | ---: | ---: |
| `data/surrogate` | `True` | 11599 | 697.108 | 11341 | 258 |
| `data/results` | `True` | 63 | 1.472 | 63 | 0 |
| `data/cache` | `True` | 3829 | 228.638 | 0 | 3829 |
| `data/exports/weather-parquet` | `True` | 5 | 0.434 | 0 | 5 |
| `data/sites` | `True` | 1 | 0.000 | 0 | 1 |
