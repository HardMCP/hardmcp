"""Configuration — single-provider-per-deployment env-based config.

Env vars:
    MCP_PROVIDER_TYPE  — provider type (e.g. "portainer", "github")
    MCP_PROVIDER_URL   — base URL
    MCP_PROVIDER_TOKEN — API token
    MCP_PROVIDER_*     — any extra fields (lowercased, stripped of prefix)
"""

from __future__ import annotations

import os
from dataclasses import dataclass, field


@dataclass(frozen=True)
class ProviderConfig:
    """Single-provider configuration loaded from env vars."""

    provider_type: str
    base_url: str = ""
    token: str = ""
    extra: dict[str, str] = field(default_factory=dict)


def load_provider_config(prefix: str = "MCP_PROVIDER") -> ProviderConfig:
    """Load provider config from env vars with the given prefix.

    Reads:
        {prefix}_TYPE  -> provider_type
        {prefix}_URL   -> base_url
        {prefix}_TOKEN -> token
        {prefix}_*     -> extra dict (key = lowercase suffix after prefix_)
    """
    provider_type = os.environ.get(f"{prefix}_TYPE", "")
    base_url = os.environ.get(f"{prefix}_URL", "")
    token = os.environ.get(f"{prefix}_TOKEN", "")

    # Collect extra fields: any env var starting with prefix_ that isn't TYPE/URL/TOKEN
    known = {f"{prefix}_TYPE", f"{prefix}_URL", f"{prefix}_TOKEN"}
    extra: dict[str, str] = {}
    prefix_under = f"{prefix}_"
    for key, value in os.environ.items():
        if key.startswith(prefix_under) and key not in known:
            field_name = key[len(prefix_under) :].lower()
            extra[field_name] = value

    return ProviderConfig(
        provider_type=provider_type,
        base_url=base_url,
        token=token,
        extra=extra,
    )
