"""Filter rule model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class FilterRule(MCPBaseModel):
    id: str
    criteria: dict = {}
    action: dict = {}
