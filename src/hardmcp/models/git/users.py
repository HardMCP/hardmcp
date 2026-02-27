"""Unified user models."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class User(MCPBaseModel):
    id: int
    username: str
    name: str = ""
    email: str = ""
    bio: str = ""
    web_url: str = ""


class Organization(MCPBaseModel):
    id: int
    name: str
    description: str = ""
    web_url: str = ""
