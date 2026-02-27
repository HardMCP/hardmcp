"""Component model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Component(MCPBaseModel):
    id: str
    name: str
    description: str = ""
    lead: str = ""
    assignee_type: str = ""
