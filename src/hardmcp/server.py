"""MCP server factory and permission-aware tool registration.

Usage in each MCP's server.py:

    from hardmcp.server import create_mcp_server
    from mcp_container.providers import create_client
    from mcp_container.tools import register_all

    mcp, main = create_mcp_server("mcp-container", register_all, create_client, lambda c: c.close())
"""

from __future__ import annotations

import os
from collections.abc import Awaitable, Callable
from contextlib import asynccontextmanager
from typing import Any, AsyncIterator

from fastmcp import FastMCP

from hardmcp.config import ProviderConfig, load_provider_config
from hardmcp.permissions import (
    PermissionCategory,
    PermissionConfig,
    is_tool_permitted,
    load_permission_config,
)


def tool_with_permission(
    mcp: FastMCP,
    permission_config: PermissionConfig,
    category: PermissionCategory,
):
    """Conditionally register a tool based on permissions.

    If the tool is denied, the function is returned undecorated (not visible to MCP clients).
    """

    def decorator(func):
        if is_tool_permitted(func.__name__, category, permission_config):
            return mcp.tool()(func)
        return func  # Not registered, but function still exists for testing

    return decorator


def create_mcp_server(
    name: str,
    register_tools: Callable[
        [FastMCP, ProviderConfig, PermissionConfig, Any], None
    ],
    create_client: Callable[[ProviderConfig], Any],
    close_client: Callable[[Any], Awaitable[None]] | None = None,
    *,
    config_prefix: str = "MCP_PROVIDER",
) -> tuple[FastMCP, Callable[[], None]]:
    """Create a standardized MCP server with lifespan, auth, and transport selection.

    Args:
        name: Server name (e.g. "mcp-container").
        register_tools: Function(mcp, provider_config, permission_config, client) that registers all tools.
        create_client: Function(provider_config) -> client instance.
        close_client: Optional async function(client) to clean up on shutdown.
        config_prefix: Env var prefix for provider config.

    Returns:
        (mcp, main) tuple. Call main() to run the server.
    """
    provider_config = load_provider_config(config_prefix)
    permission_config = load_permission_config()

    client = create_client(provider_config)

    @asynccontextmanager
    async def lifespan(app: FastMCP) -> AsyncIterator[None]:
        try:
            yield
        finally:
            if close_client:
                await close_client(client)

    mcp = FastMCP(name, lifespan=lifespan)

    register_tools(mcp, provider_config, permission_config, client)

    def main():
        """Run the MCP server."""
        transport = os.environ.get("MCP_TRANSPORT", "stdio")
        if transport in ("sse", "streamable-http"):
            from hardmcp.auth import TokenAuthMiddleware

            app = mcp.http_app(transport=transport)
            app.add_middleware(TokenAuthMiddleware)

            import uvicorn

            host = os.environ.get("MCP_HOST", "0.0.0.0")
            port = int(os.environ.get("MCP_PORT", "8000"))
            uvicorn.run(app, host=host, port=port)
        else:
            mcp.run()

    return mcp, main
