"""Queue item model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class QueueItem(MCPBaseModel):
    id: str
    pipeline: str = ""
    branch: str = ""
    queued_at: str = ""
    reason: str = ""
