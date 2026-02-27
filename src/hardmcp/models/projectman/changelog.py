"""Changelog entry model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class ChangelogEntry(MCPBaseModel):
    id: str
    author: str = ""
    created: str = ""
    field: str = ""
    from_value: str = ""
    to_value: str = ""
