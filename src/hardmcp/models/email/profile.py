"""Profile model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class Profile(MCPBaseModel):
    email: str
    name: str = ""
    history_id: str = ""
