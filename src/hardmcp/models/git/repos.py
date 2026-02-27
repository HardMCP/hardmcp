"""Unified repository models."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class Repo(MCPBaseModel):
    id: int
    name: str
    full_name: str
    description: str = ""
    private: bool = False
    default_branch: str = ""
    language: str = ""
    stars: int = 0
    forks: int = 0
    web_url: str = ""
    created_at: str = ""


class Branch(MCPBaseModel):
    name: str
    sha: str = ""
    protected: bool = False


class FileContent(MCPBaseModel):
    name: str
    path: str
    content: str = ""
    encoding: str = ""
    size: int = 0
    sha: str = ""


class TreeItem(MCPBaseModel):
    path: str
    type: str
    size: int | None = None
    sha: str = ""
