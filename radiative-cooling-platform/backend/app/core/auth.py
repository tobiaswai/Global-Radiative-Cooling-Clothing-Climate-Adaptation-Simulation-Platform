"""Optional shared API access token middleware (Stage 37 / ADR 0037).

Pure ASGI middleware (streaming-safe for SSE endpoints) that enforces a single
shared access token ONLY when ``settings.api_access_token`` is configured to a
non-empty value. When unset or empty, all requests pass through with zero
overhead.
"""

from __future__ import annotations

import secrets
from urllib.parse import parse_qs

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from starlette.types import ASGIApp, Receive, Scope, Send

from app.core.config import get_settings


EXEMPT_PATHS: frozenset[str] = frozenset({"/api/v1/health"})


def _extract_request_token(scope: Scope) -> str | None:
    """Extract an access token from Authorization Bearer, X-API-Token, or ?access_token=."""
    raw_headers: list[tuple[bytes, bytes]] = scope.get("headers") or []
    auth_header: str | None = None
    api_token_header: str | None = None

    for raw_key, raw_val in raw_headers:
        key_lower = raw_key.decode("latin-1").lower()
        if key_lower == "authorization" and auth_header is None:
            auth_header = raw_val.decode("latin-1").strip()
        elif key_lower == "x-api-token" and api_token_header is None:
            api_token_header = raw_val.decode("latin-1").strip()

    if auth_header:
        parts = auth_header.split(None, 1)
        if len(parts) == 2 and parts[0].lower() == "bearer" and parts[1].strip():
            return parts[1].strip()

    if api_token_header:
        return api_token_header

    raw_qs: bytes = scope.get("query_string") or b""
    if raw_qs:
        parsed = parse_qs(raw_qs.decode("latin-1"), keep_blank_values=False)
        values = parsed.get("access_token")
        if values and values[0].strip():
            return values[0].strip()

    return None


class ApiTokenMiddleware:
    """Enforce ``API_ACCESS_TOKEN`` across HTTP routes when configured."""

    def __init__(self, app: ASGIApp) -> None:
        self.app = app

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        if scope.get("type") != "http":
            await self.app(scope, receive, send)
            return

        expected = (get_settings().api_access_token or "").strip()
        if not expected:
            await self.app(scope, receive, send)
            return

        method = (scope.get("method") or "").upper()
        path = scope.get("path") or ""
        if method == "OPTIONS" or path in EXEMPT_PATHS:
            await self.app(scope, receive, send)
            return

        candidate = _extract_request_token(scope)
        if candidate is not None and secrets.compare_digest(
            candidate.encode("utf-8"),
            expected.encode("utf-8"),
        ):
            await self.app(scope, receive, send)
            return

        response = JSONResponse(
            status_code=401,
            headers={"WWW-Authenticate": "Bearer"},
            content={
                "detail": {
                    "code": "API_TOKEN_REQUIRED",
                    "message": "Valid API access token required.",
                }
            },
        )
        await response(scope, receive, send)


def add_api_token_middleware(app: FastAPI) -> None:
    """Register the optional API access token middleware on a FastAPI app."""
    app.add_middleware(ApiTokenMiddleware)
