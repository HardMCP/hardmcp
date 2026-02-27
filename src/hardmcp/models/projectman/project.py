"""Project model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Project(MCPBaseModel):
    id: str
    key: str = ""
    name: str
    description: str = ""
    lead: str = ""
    url: str = ""
    type: str = ""
