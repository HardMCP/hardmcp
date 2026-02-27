"""Attachment model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class Attachment(MCPBaseModel):
    id: str
    message_id: str = ""
    filename: str = ""
    mime_type: str = ""
    size: int = 0
