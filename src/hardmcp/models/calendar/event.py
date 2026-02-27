"""Event model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class Event(MCPBaseModel):
    id: str
    calendar_id: str = ""
    title: str = ""
    description: str = ""
    location: str = ""
    start: str = ""
    end: str = ""
    all_day: bool = False
    recurring: bool = False
    recurrence: list[str] = []
    status: str = ""
    organizer: str = ""
    attendees: list[str] = []
    reminders: list[str] = []
    html_link: str = ""
    created: str = ""
    updated: str = ""
