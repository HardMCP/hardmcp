"""Status model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Status(MCPBaseModel):
    id: str
    name: str
    category: str = ""
