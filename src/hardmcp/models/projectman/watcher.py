"""Watcher model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Watcher(MCPBaseModel):
    account_id: str
    display_name: str = ""
