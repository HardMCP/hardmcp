"""WireMock docker compose helpers for integration testing."""

from __future__ import annotations

import subprocess
import time
from pathlib import Path

import httpx


def start_wiremock(
    compose_dir: str | Path,
    *,
    service: str = "wiremock",
    timeout: int = 30,
) -> str:
    """Start WireMock via docker compose and wait for readiness.

    Args:
        compose_dir: Directory containing compose.yaml with WireMock service.
        service: Docker compose service name.
        timeout: Seconds to wait for WireMock to become ready.

    Returns:
        Base URL of the running WireMock instance.
    """
    compose_dir = Path(compose_dir)
    subprocess.run(
        ["docker", "compose", "up", "-d", service],
        cwd=compose_dir,
        check=True,
        capture_output=True,
    )

    # Get the mapped port
    result = subprocess.run(
        ["docker", "compose", "port", service, "8080"],
        cwd=compose_dir,
        check=True,
        capture_output=True,
        text=True,
    )
    host_port = result.stdout.strip()
    base_url = f"http://{host_port}"

    # Wait for readiness
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            resp = httpx.get(f"{base_url}/__admin/mappings", timeout=2)
            if resp.status_code == 200:
                return base_url
        except httpx.ConnectError:
            pass
        time.sleep(0.5)

    raise TimeoutError(f"WireMock did not start within {timeout}s at {base_url}")


def stop_wiremock(compose_dir: str | Path) -> None:
    """Stop WireMock via docker compose."""
    subprocess.run(
        ["docker", "compose", "down"],
        cwd=Path(compose_dir),
        check=True,
        capture_output=True,
    )
