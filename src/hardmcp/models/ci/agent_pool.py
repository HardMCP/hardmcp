"""Agent pool model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class AgentPool(MCPBaseModel):
    id: str
    name: str
    agent_count: int = 0
