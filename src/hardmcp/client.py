"""Base client abstractions for provider implementations."""

from __future__ import annotations

from abc import ABC, abstractmethod

import httpx

from hardmcp.config import ProviderConfig


class BaseClient(ABC):
    """Abstract base for all provider clients."""

    def __init__(self, config: ProviderConfig):
        self._config = config

    @property
    def config(self) -> ProviderConfig:
        return self._config

    @abstractmethod
    async def close(self) -> None: ...


class BaseHttpClient(BaseClient):
    """httpx.AsyncClient wrapper with convenience methods.

    Subclasses should set up self._http in __init__ after calling super().
    """

    def __init__(
        self,
        config: ProviderConfig,
        *,
        base_url: str = "",
        headers: dict[str, str] | None = None,
        timeout: float = 30.0,
    ):
        super().__init__(config)
        self._http = httpx.AsyncClient(
            base_url=base_url or config.base_url,
            headers=headers or {},
            timeout=timeout,
        )

    async def get(self, path: str, **kwargs) -> dict | list:
        resp = await self._http.get(path, **kwargs)
        resp.raise_for_status()
        return resp.json()

    async def post(self, path: str, **kwargs) -> dict | list:
        resp = await self._http.post(path, **kwargs)
        resp.raise_for_status()
        return resp.json()

    async def put(self, path: str, **kwargs) -> dict | list:
        resp = await self._http.put(path, **kwargs)
        resp.raise_for_status()
        return resp.json()

    async def delete(self, path: str, **kwargs) -> dict | list | None:
        resp = await self._http.delete(path, **kwargs)
        resp.raise_for_status()
        if resp.status_code == 204:
            return None
        return resp.json()

    async def patch(self, path: str, **kwargs) -> dict | list:
        resp = await self._http.patch(path, **kwargs)
        resp.raise_for_status()
        return resp.json()

    async def get_text(self, path: str, **kwargs) -> str:
        resp = await self._http.get(path, **kwargs)
        resp.raise_for_status()
        return resp.text

    async def close(self) -> None:
        await self._http.aclose()
