"""Artifact model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class Artifact(MCPBaseModel):
    name: str
    path: str = ""
    size: int = 0
    url: str = ""
