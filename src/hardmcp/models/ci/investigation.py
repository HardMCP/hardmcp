"""Investigation model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class Investigation(MCPBaseModel):
    id: str
    assignee: str = ""
    state: str = ""
    target: str = ""
    resolution: str = ""
