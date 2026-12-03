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
