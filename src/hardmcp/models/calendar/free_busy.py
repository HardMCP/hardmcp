"""Free/busy models."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class FreeBusySlot(MCPBaseModel):
    start: str
    end: str


class FreeBusyResponse(MCPBaseModel):
    calendars: dict[str, list[dict]] = {}
