"""Label model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Label(MCPBaseModel):
    id: str
    name: str
