"""Thread model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class Thread(MCPBaseModel):
    id: str
    subject: str = ""
    message_count: int = 0
    snippet: str = ""
    messages: list[dict] = []
