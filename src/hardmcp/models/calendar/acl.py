"""ACL rule model."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class AclRule(MCPBaseModel):
    id: str
    scope_type: str = ""
    scope_value: str = ""
    role: str = ""
