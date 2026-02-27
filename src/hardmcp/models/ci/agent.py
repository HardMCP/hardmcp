"""Agent model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class Agent(MCPBaseModel):
    id: str
    name: str
    pool: str = ""
    status: str = ""
    enabled: bool = True
    os: str = ""
    ip: str = ""
