"""Draft model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel
from hardmcp.models.email.message import Message


class Draft(MCPBaseModel):
    id: str
    message: Message | None = None
