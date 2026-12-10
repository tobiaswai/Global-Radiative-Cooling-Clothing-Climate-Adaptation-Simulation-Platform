# Stage 20 acceptance: regime-aware surrogate and aggregate acceptance (ADR 0020)

Physics unchanged (MODEL_VERSION 0.11.0, parameter set 6.0.0). Record commands and values.

| # | Experiment | Expected | Observed |
|---|---|---|---|
| X9 | frontend: `npm test`, `npm run lint`, `npm run build`; `pytest tests/test_frontend_mirrors.py` | green | `npm test`: 50 passed; lint passed; build passed; frontend mirror: 8 passed |
| F-1 | training form: absolute target hides regime_informed | as specified | Implemented |
| F-2/F-3 | chunk panel shows anchor_format; state backfill polls until N/N | as specified | Implemented |
| F-4 | regime training without state anchors | 409 message shown | Backend/API connected |
| F-5 | model detail page: per-day vs aggregate, acceptance by use, aggregate and regime tables | as specified | Implemented |
| F-6 | aggregate-only model badges and links | aggregate + ranking; no trusted /predict | Implemented |
| F-7 | atlas form pre-fills model aggregate rules; mismatch note and reset | as specified | Implemented |
| F-8 | atlas query badge "values trusted (aggregate use)" and mismatch warning | as specified | Implemented |

## Backend Experimental Results (`bundle_format = 5` / `regime_informed`)

State-anchor backfills (`anchor_format = 2`) were verified across `S13-D1` (`b9046f14`, 192/192 chunks), `S19-D4` (`11ded729`, 576/576 chunks), and 3-variable selective dataset `S21-D6-selective-3var` (`0e2dd735`, 32/32 chunks). Trained Stage 20 `regime_informed` models:

| Model | Dataset | Years | Targets | `bundle_format` | `accepted` (`prediction`) | `accepted_uses` | `temporal_validated_uses` | Report |
|---|---|---|---|---|---|---|---|---|
| `S20-M6-D1-regime_informed` (`2040712e`) | `b9046f14` (200k rows) | `2023` | 4 default targets | `5` | `False` | `['ranking']` (`peak_core` max-agg LOCO `0.0507 > 0.05`) | `[]` | `validation-report-S20-M6-D1-regime_informed.md` |
| `S20-M6-D4-regime_informed` (`7201fb88`) | `11ded729` (250k rows) | `2019, 2021, 2023` | 4 default targets | `5` | `False` | `['ranking']` (`peak_core` max-agg LOCO `0.0501 > 0.05`) | `['ranking', 'aggregate']` | `validation-report-S20-M6-D4-regime_informed.md` |
| `S20-M6-atlas-D1-regime_informed` (`14c18b0a`) | `b9046f14` (200k rows) | `2023` | 3 Atlas targets (`mean_skin_cooling_c`, `mean_core_cooling_c`, `skin_excess_degree_hours`) | `5` | `False` (per-day skin MAE `0.0517–0.0544 > 0.05`) | `['ranking', 'aggregate']` (agg skin MAE `0.0252–0.0270 <= 0.05`) | `[]` | `validation-report-S20-M6-atlas-D1-regime_informed.md` |
| `S20-M6-atlas-D4-regime_informed` (`b44592c4`) | `11ded729` (80k rows) | `2019, 2021, 2023` | 3 Atlas targets (`mean_skin_cooling_c`, `mean_core_cooling_c`, `skin_excess_degree_hours`) | `5` | `False` (per-day skin MAE `0.0573–0.0621 > 0.05`) | `['ranking', 'aggregate']` (agg skin MAE `0.0305–0.0341 <= 0.05`) | `['ranking', 'aggregate']` (LOYO agg skin MAE `0.0317 <= 0.05`) | `validation-report-S20-M6-atlas-D4-regime_informed.md` |
| `S21-M6-selective-3var` (`3d5b2a88`) | `0e2dd735` (6,144 rows, 3 selective vars) | `2023` | 4 default targets | `5` | `False` (per-day skin MAE `0.0594–0.0596 > 0.05`) | `['ranking', 'aggregate']` (agg skin MAE `0.0165–0.0221 <= 0.05`) | `[]` | `../stage-21/validation-report-S21-M6-selective-3var.md` |
