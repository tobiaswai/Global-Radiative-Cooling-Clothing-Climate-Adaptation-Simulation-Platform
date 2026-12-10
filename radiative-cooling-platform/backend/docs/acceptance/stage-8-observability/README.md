# Stage 8 acceptance: observability, frontend reliability surface, resume benchmark

## Stage 7 defects fixed first (Step 0)
1. Beat schedule pointed at a non-existent task name -> reaper never ran.
2. `from fastapi import logger` -> AttributeError on the city failure path.
3. `/cancel` registered twice; the live one never set `cancel_requested_at`.
4. `BatchStatus` lacked `partial_completed`; `derive_batch_status` disagreed
   with `refresh_batch_status`.
5. `load_resume_state` assumed `start_month == 1`.

## New surface
- `GET  /global-batches/{id}`                      lease_state, checkpoint_months, attempt, cancel_requested_at
- `GET  /global-batches/{id}/events`               SSE: progress / terminal (lightweight snapshot)
- `GET  /global-batches/{id}/cities/{cid}/checkpoints`  durable checkpoints + resume_from_month
- `GET  /ops/status`                               broker, workers, lease summary, recovery bound
- Frontend: Reliability panel, lease badges, checkpoint timeline, data-quality
  panel, durable checkpoint list, batch list page, Operations page.

## Manual drills (record outputs in drills.md)
1. Start a 12-month batch for 3 cities. Confirm the batch page shows
   "Updates via server-sent events" and per-city cells turn green monthly.
2. `kill -9` the worker. Within TTL + reaper interval the city shows
   "Lease expired" then "Lease live" with a new owner and the "Resumed" tag;
   `resume_from_month` on the checkpoint endpoint equals last green cell + 1.
3. Stop the API's reverse proxy SSE support (or block /events): the page
   switches to "Updates via polling" without losing state.
4. Cancel a running batch: button turns into "Cancel requested - finishing
   current month"; no new checkpoint rows appear after the request timestamp.
5. Stop Redis: /ops shows "Broker unreachable", API still answers 200.
6. `RECORD_BENCHMARK=1 pytest tests/test_stage_8_resume_benchmark.py`
   -> resume-benchmark.json with resumed_equals_full == true.

## Known limitation carried from Stage 7
Months restored from a checkpoint have no `monthly_weather_payload_sha256`
entry (no weather is fetched for them). The checkpoint row's own
`payload_sha256` (exposed in Stage 8) is the reproducibility anchor instead.

<!-- backlog:begin -->
## Observed (acceptance backlog run)

| # | Status | Observed |
|---|---|---|
| 1 | PASSED | live Chrome E2E on `http://localhost:3000/global-analysis` -> 3-city 12-month 2023 batches `c26341ea` (1 day/mo) and `8da0c683` (7 days/mo): while running, Reliability badge rendered exact text 'Updates via server-sent events' (`GET /global-batches/<id>/events` HTTP 200) and per-city 12-cell checkpoint bars turned emerald green progressively (`0 -> 2 -> 9 -> 12 of 12 months checkpointed`, 36 checkpoints stored) until Completed (`Updates via —`) |
| 2 | PASSED | batch b74c4537 (2007, 3 cities x 12 months): killed worker pid=17840 after Dubai month 4; observed lease_state='expired'=True -> live on new owner p2104180:11100:a06992d9-343f-489f-9a9f-b11fb8326f3e; GET /checkpoints mid-recovery had 4 rows (months [1, 2, 3, 4]), resume_from_month=5, all provenance_matches_batch=True; final batch status=completed, Dubai retry_count=1, resumed_from_checkpoint=True |
| 3 | PASSED | live Chrome E2E with `/events` blocked on mount via DevTools network header emulation: batch page `http://localhost:3000/global-analysis/0d21737c-e388-4456-b28a-f6a1d8d83d0e` and single-job pages `http://localhost:3000/simulations/5eea7f40-91db-4a43-b4b7-c9c9907349a0` & `4f6b38f4-0f47-4565-97d3-9711deaa746a` switched to exact text 'Updates via polling', updated state smoothly across 3 s polling ticks (batch `12% -> 25% -> 50% -> 88% -> 100%`, 192 checkpoints), and stopped polling completely once Completed (`Updates via —`, 0 requests after terminal) |
| 4 | PASSED | batch 32eb1f31 (2014 Jan-Jun): POST /global-batches/32eb1f31/cancel -> status=cancelling (cancel_requested_at=2026-12-10T02:18:06.271665Z) -> terminal status=cancelled; checkpoints retained (dubai: months [1, 2]; guangzhou: months [1], total 3), new checkpoint rows after cancel_requested_at: 0 |
| 5 | TEST-BACKED | live cached POST /api/v1/simulations/run-weather -> HTTP 200 (from_cache=True); broker-down /ops/status (broker_reachable: false, HTTP 200) is TEST-BACKED by tests/test_stage_8_observability.py::test_ops_status_survives_broker_outage (live Redis stop skipped: Redis runs as a native Windows redis-server rather than a disposable Docker container) |
| 6 | PASSED | resume-benchmark.json (recorded 2026-11-19): crash after month 4, months_restored 4, months_computed 8, weather fetches 12 -> 8, full 0.434 s vs resumed 0.374 s, resumed_equals_full = true |
<!-- backlog:end -->
