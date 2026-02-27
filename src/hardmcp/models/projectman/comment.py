"""Comment model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Comment(MCPBaseModel):
    id: str
    issue_id: str = ""
    author: str = ""
    body: str = ""
    created: str = ""
    updated: str = ""
