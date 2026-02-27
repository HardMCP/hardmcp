"""Calendar model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class Calendar(MCPBaseModel):
    id: str
    name: str
    description: str = ""
    timezone: str = ""
    color: str = ""
    primary: bool = False
    access_role: str = ""
