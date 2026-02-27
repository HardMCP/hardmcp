"""Test result model."""
from __future__ import annotations
from hardmcp.models.base import MCPBaseModel


class TestResult(MCPBaseModel):
    name: str
    status: str = ""
    duration: float = 0.0
    message: str = ""
