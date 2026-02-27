"""Transition model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Transition(MCPBaseModel):
    id: str
    name: str
    to_status: str = ""
