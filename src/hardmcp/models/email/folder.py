"""Folder model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class Folder(MCPBaseModel):
    id: str
    name: str
    parent_id: str = ""
    message_count: int = 0
    unread_count: int = 0
    type: str = ""
