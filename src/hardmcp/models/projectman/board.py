"""Board model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Board(MCPBaseModel):
    id: str
    name: str
    type: str = ""
    project_key: str = ""
