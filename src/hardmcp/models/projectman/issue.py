"""Issue model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel

class Issue(MCPBaseModel):
    id: str
    key: str = ""
    summary: str = ""
    description: str = ""
    status: str = ""
    priority: str = ""
    assignee: str = ""
    reporter: str = ""
    labels: list[str] = []
    components: list[str] = []
    epic_key: str = ""
    sprint_name: str = ""
    created: str = ""
    updated: str = ""
    resolved: str = ""
    url: str = ""
    issue_type: str = ""
