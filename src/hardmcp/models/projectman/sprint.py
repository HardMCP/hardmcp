"""Sprint model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Sprint(MCPBaseModel):
    id: str
    name: str
    state: str = ""
    board_id: str = ""
    start_date: str = ""
    end_date: str = ""
    goal: str = ""
