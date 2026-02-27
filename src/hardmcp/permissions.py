"""Permission system — meta categories + atomic overrides.

Env vars:
    MCP_PERMISSIONS_READ=true     (default: true)
    MCP_PERMISSIONS_WRITE=true    (default: true)
    MCP_PERMISSIONS_DELETE=false   (default: false)
    MCP_TOOL_ALLOW=tool1,tool2    (atomic allow list)
    MCP_TOOL_DENY=tool3           (atomic deny list)

Resolution order: atomic deny > atomic allow > meta category.
Denied tools are never registered — invisible to MCP clients.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from enum import Enum


class PermissionCategory(str, Enum):
    READ = "read"
    WRITE = "write"
    DELETE = "delete"


@dataclass(frozen=True)
class PermissionConfig:
    """Loaded permission configuration."""

    read: bool = True
    write: bool = True
    delete: bool = False
    allow_tools: frozenset[str] = field(default_factory=frozenset)
    deny_tools: frozenset[str] = field(default_factory=frozenset)


def load_permission_config() -> PermissionConfig:
    """Load permission config from env vars."""

    def _bool(key: str, default: bool) -> bool:
        val = os.environ.get(key, "").lower()
        if val in ("true", "1", "yes"):
            return True
        if val in ("false", "0", "no"):
            return False
        return default

    def _set(key: str) -> frozenset[str]:
        val = os.environ.get(key, "").strip()
        if not val:
            return frozenset()
        return frozenset(t.strip() for t in val.split(",") if t.strip())

    return PermissionConfig(
        read=_bool("MCP_PERMISSIONS_READ", True),
        write=_bool("MCP_PERMISSIONS_WRITE", True),
        delete=_bool("MCP_PERMISSIONS_DELETE", False),
        allow_tools=_set("MCP_TOOL_ALLOW"),
        deny_tools=_set("MCP_TOOL_DENY"),
    )


def is_tool_permitted(
    tool_name: str,
    category: PermissionCategory,
    config: PermissionConfig,
) -> bool:
    """Check if a tool is permitted given the permission config.

    Resolution: atomic deny > atomic allow > meta category.
    """
    # Atomic deny always wins
    if tool_name in config.deny_tools:
        return False

    # Atomic allow overrides meta category
    if tool_name in config.allow_tools:
        return True

    # Fall back to meta category
    if category == PermissionCategory.READ:
        return config.read
    if category == PermissionCategory.WRITE:
        return config.write
    if category == PermissionCategory.DELETE:
        return config.delete

    return False
