"""Worklog model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Worklog(MCPBaseModel):
    id: str
    issue_id: str = ""
    author: str = ""
    time_spent: str = ""
    started: str = ""
    comment: str = ""
