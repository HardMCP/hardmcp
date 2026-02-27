"""Unified search result models."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class CodeResult(MCPBaseModel):
    name: str
    path: str
    repo_full_name: str = ""
    score: float = 0.0
    text_matches: str = ""
