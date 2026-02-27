"""Pipeline model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class Pipeline(MCPBaseModel):
    id: str
    name: str
    project: str = ""
    description: str = ""
    url: str = ""
    enabled: bool = True
    type: str = ""
    default_branch: str = ""
