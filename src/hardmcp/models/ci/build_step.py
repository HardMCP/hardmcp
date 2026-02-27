"""Build step model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class BuildStep(MCPBaseModel):
    name: str
    status: str = ""
    duration: float = 0.0
    log_url: str = ""
