"""Workflow model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class Workflow(MCPBaseModel):
    id: str
    pipeline_id: str = ""
    name: str = ""
    status: str = ""
    created_at: str = ""
    stopped_at: str = ""
    jobs: list[str] = []
