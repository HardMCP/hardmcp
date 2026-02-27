"""Attendee model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class Attendee(MCPBaseModel):
    email: str
    name: str = ""
    response_status: str = ""
    organizer: bool = False
    self_: bool = False
