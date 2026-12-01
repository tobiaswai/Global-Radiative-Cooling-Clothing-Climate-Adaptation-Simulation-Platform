# app/api/router.py
"""Top-level API router. The only place routers are aggregated."""

from fastapi import APIRouter

from app.api import (atlases, benchmarks, comparisons, global_batches, materials, model, ops, optimizations,
                     robustness, simulations, surrogates, weather)

api_router = APIRouter()

for router in (
    atlases.router,
    simulations.router,
    benchmarks.router,
    weather.router,
    materials.router,
    global_batches.router,
    model.router,
    ops.router,
    optimizations.router,
    surrogates.router,
    comparisons.router,
    robustness.router,
):
    api_router.include_router(router)