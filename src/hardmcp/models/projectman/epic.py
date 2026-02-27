"""Epic model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Epic(MCPBaseModel):
    id: str
    key: str = ""
    name: str
    summary: str = ""
    status: str = ""
    issue_count: int = 0
