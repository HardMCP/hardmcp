"""Build model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class Build(MCPBaseModel):
    id: str
    pipeline_id: str = ""
    number: int = 0
    status: str = ""
    state: str = ""
    branch: str = ""
    commit: str = ""
    message: str = ""
    triggered_by: str = ""
    started_at: str = ""
    finished_at: str = ""
    duration: int = 0
    url: str = ""
    web_url: str = ""
