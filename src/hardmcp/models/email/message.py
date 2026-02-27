"""Message model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class Message(MCPBaseModel):
    id: str
    thread_id: str = ""
    folder_id: str = ""
    subject: str = ""
    from_: str = ""
    to: list[str] = []
    cc: list[str] = []
    bcc: list[str] = []
    date: str = ""
    snippet: str = ""
    body_text: str = ""
    body_html: str = ""
    has_attachments: bool = False
    is_read: bool = False
    is_flagged: bool = False
    labels: list[str] = []
