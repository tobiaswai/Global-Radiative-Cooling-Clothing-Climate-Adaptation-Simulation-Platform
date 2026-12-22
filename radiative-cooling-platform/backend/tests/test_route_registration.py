"""Tests for duplicate API route registration."""

from collections import Counter

from fastapi import routing as fastapi_routing
from fastapi.routing import APIRoute

from app.main import app


def test_method_and_path_pairs_are_unique() -> None:
    route_pairs: list[tuple[str, str]] = []

    if hasattr(fastapi_routing, "iter_route_contexts"):
        for ctx in fastapi_routing.iter_route_contexts(app.routes):
            if not isinstance(ctx.original_route, APIRoute):
                continue

            for method in ctx.methods or set():
                if method in {"HEAD", "OPTIONS"}:
                    continue

                route_pairs.append((method, ctx.path))
    else:
        for route in app.routes:
            if not isinstance(route, APIRoute):
                continue

            for method in route.methods or set():
                if method in {"HEAD", "OPTIONS"}:
                    continue

                route_pairs.append((method, route.path))

    assert len(route_pairs) >= 100, (
        f"Expected included API routers to be enumerated, got only {len(route_pairs)} route(s)"
    )

    counts = Counter(route_pairs)

    duplicates = sorted(
        route_pair
        for route_pair, count in counts.items()
        if count > 1
    )

    assert not duplicates, (
        f"Duplicate route registrations were found: {duplicates}"
    )