"""CI project model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class CIProject(MCPBaseModel):
    id: str
    name: str
    description: str = ""
    url: str = ""
    pipeline_count: int = 0
