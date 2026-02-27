"""Token authentication for MCP servers.

Reads MCP_TOKEN from env. If set, requires Bearer token on all HTTP requests.
If not set, auth is disabled (all requests pass through).
"""

import os

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

MCP_TOKEN = os.environ.get("MCP_TOKEN", "")


class TokenAuthMiddleware(BaseHTTPMiddleware):
    """Bearer token authentication middleware for SSE/HTTP transport."""

    async def dispatch(self, request: Request, call_next):
        if MCP_TOKEN:
            auth = request.headers.get("Authorization", "")
            if not auth.startswith("Bearer ") or auth[7:] != MCP_TOKEN:
                return JSONResponse({"error": "Unauthorized"}, status_code=401)
        return await call_next(request)
