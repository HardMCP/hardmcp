"""Unified pull request models (covers GitHub PRs and GitLab MRs)."""

from __future__ import annotations

from hardmcp.models.base import MCPBaseModel


class PullRequest(MCPBaseModel):
    id: int
    number: int  # GitHub PR number / GitLab MR iid
    title: str
    body: str = ""
    state: str = "open"
    source_branch: str = ""
    target_branch: str = ""
    author: str = ""
    created_at: str = ""
    web_url: str = ""
    changed_files: int | None = None
    additions: int = 0
    deletions: int = 0


class PRFile(MCPBaseModel):
    filename: str
    status: str = ""
    additions: int = 0
    deletions: int = 0
    patch: str = ""


class PRComment(MCPBaseModel):
    id: int
    body: str
    author: str = ""
    created_at: str = ""
