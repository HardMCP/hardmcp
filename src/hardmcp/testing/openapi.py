"""OpenAPI -> WireMock stub generator and coverage checker.

CLI usage:
    # Generate base WireMock stubs from OpenAPI spec
    uv run python -m hardmcp.testing.openapi generate --spec specs/portainer.yaml --output tests/wiremock/mappings/portainer/

    # Check provider coverage against spec
    uv run python -m hardmcp.testing.openapi coverage --spec specs/portainer.yaml --mappings tests/wiremock/mappings/portainer/
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml


def _load_spec(spec_path: str | Path) -> dict:
    """Load an OpenAPI spec (YAML or JSON)."""
    path = Path(spec_path)
    text = path.read_text()
    if path.suffix in (".yaml", ".yml"):
        return yaml.safe_load(text)
    return json.loads(text)


def _method_to_wiremock(method: str) -> str:
    """Map HTTP method to WireMock request method."""
    return method.upper()


def generate_stubs(spec_path: str | Path, output_dir: str | Path) -> list[str]:
    """Generate WireMock mapping stubs from an OpenAPI spec.

    Creates one JSON file per operation (path + method).

    Args:
        spec_path: Path to the OpenAPI spec file.
        output_dir: Directory to write WireMock mapping files.

    Returns:
        List of generated file paths.
    """
    spec = _load_spec(spec_path)
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    generated = []
    paths = spec.get("paths", {})
    for path, methods in paths.items():
        for method, operation in methods.items():
            if method in ("parameters", "servers", "summary", "description"):
                continue

            operation_id = operation.get("operationId", f"{method}_{path}")
            safe_name = operation_id.replace("/", "_").replace("{", "").replace("}", "")
            filename = f"{safe_name}.json"

            # Pick first success response
            responses = operation.get("responses", {})
            status = 200
            response_body = {}
            for code, resp_def in responses.items():
                if code.startswith("2"):
                    status = int(code)
                    # Try to extract example from response schema
                    content = resp_def.get("content", {})
                    json_content = content.get("application/json", {})
                    schema = json_content.get("schema", {})
                    if "example" in schema:
                        response_body = schema["example"]
                    break

            mapping = {
                "request": {
                    "method": _method_to_wiremock(method),
                    "urlPathPattern": path.replace("{", "([^/]+").replace("}", ")"),
                },
                "response": {
                    "status": status,
                    "headers": {"Content-Type": "application/json"},
                    "jsonBody": response_body,
                },
            }

            filepath = output / filename
            filepath.write_text(json.dumps(mapping, indent=2) + "\n")
            generated.append(str(filepath))

    return generated


def check_coverage(
    spec_path: str | Path,
    mappings_dir: str | Path,
) -> dict[str, list[str]]:
    """Check WireMock mapping coverage against an OpenAPI spec.

    Returns:
        Dict with "covered" and "missing" lists of "METHOD /path" strings.
    """
    spec = _load_spec(spec_path)
    mappings_path = Path(mappings_dir)

    # Collect all operations from spec
    all_operations: set[str] = set()
    paths = spec.get("paths", {})
    for path, methods in paths.items():
        for method in methods:
            if method not in ("parameters", "servers", "summary", "description"):
                all_operations.add(f"{method.upper()} {path}")

    # Collect covered operations from mappings
    covered: set[str] = set()
    if mappings_path.exists():
        for mapping_file in mappings_path.glob("*.json"):
            try:
                mapping = json.loads(mapping_file.read_text())
                req = mapping.get("request", {})
                method = req.get("method", "GET")
                url_pattern = req.get("urlPathPattern", req.get("url", ""))
                covered.add(f"{method} {url_pattern}")
            except (json.JSONDecodeError, KeyError):
                continue

    missing = all_operations - covered
    return {
        "covered": sorted(covered),
        "missing": sorted(missing),
    }


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage: python -m hardmcp.testing.openapi <generate|coverage> [options]")
        sys.exit(1)

    command = sys.argv[1]

    if command == "generate":
        import argparse

        parser = argparse.ArgumentParser()
        parser.add_argument("--spec", required=True)
        parser.add_argument("--output", required=True)
        args = parser.parse_args(sys.argv[2:])
        generated = generate_stubs(args.spec, args.output)
        print(f"Generated {len(generated)} WireMock stubs")
        for f in generated:
            print(f"  {f}")

    elif command == "coverage":
        import argparse

        parser = argparse.ArgumentParser()
        parser.add_argument("--spec", required=True)
        parser.add_argument("--mappings", required=True)
        args = parser.parse_args(sys.argv[2:])
        result = check_coverage(args.spec, args.mappings)
        print(f"Covered: {len(result['covered'])}")
        print(f"Missing: {len(result['missing'])}")
        for op in result["missing"]:
            print(f"  {op}")


if __name__ == "__main__":
    main()
