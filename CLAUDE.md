# hardmcp — Shared Core Library for MCP Servers

Shared core library providing base classes, configuration, permissions, and models for the hardmcp MCP server ecosystem.

## Repository Structure

```
src/hardmcp/
  __init__.py
  config.py                       # ProviderConfig, load_provider_config()
  permissions.py                  # PermissionCategory, PermissionConfig, is_tool_permitted()
  auth.py                         # TokenAuthMiddleware
  client.py                       # BaseClient, BaseHttpClient
  server.py                       # create_mcp_server(), tool_with_permission()
  models/
    base.py                       # MCPBaseModel (=== delimited __str__)
    calendar/                     # Calendar domain models
    ci/                           # CI/CD domain models
    container/                    # Container domain models
    email/                        # Email domain models
    git/                          # Git domain models
    projectman/                   # Project management domain models
  testing/
    wiremock.py                   # WireMock compose helpers
    openapi.py                    # OpenAPI → WireMock generator
```

## MCP Servers (separate repos)

Each MCP server lives in its own repo under `gitlab.com/hardmcp/`:

| Repo | Description |
|------|-------------|
| mcp-container | Portainer provider |
| mcp-git | GitHub, GitLab, Bitbucket, Gitea providers |
| mcp-calendar | Google Calendar, Outlook, CalDAV providers |
| mcp-ci | TeamCity, Jenkins, CircleCI, Buildkite, Azure DevOps providers |
| mcp-email | IMAP/SMTP, Gmail, Outlook providers |
| mcp-projectman | Jira, Linear providers |
| mcp-arr | Sonarr, Radarr, Lidarr, Readarr, Prowlarr, Bazarr providers |
| mcp-plex | Plex + Tautulli providers |
| mcp-todo | Todoist, TickTick, CalDAV VTODO providers |
| mcp-unraid | Unraid, TrueNAS providers |
| mcp-ynab | YNAB provider |

## Architecture

### Single Provider Per Deployment

Each MCP deployment serves ONE provider. Multiple providers = multiple deployments.

### Permission System

Layered meta + atomic overrides. Denied tools are never registered.

```bash
MCP_PERMISSIONS_READ=true     # Default: true
MCP_PERMISSIONS_WRITE=true    # Default: true
MCP_PERMISSIONS_DELETE=false   # Default: false
MCP_TOOL_ALLOW=tool1,tool2    # Atomic allow (overrides meta)
MCP_TOOL_DENY=tool3           # Atomic deny (overrides everything)
```

Resolution: atomic deny > atomic allow > meta category.

### MCP Internal Layout

Each MCP server repo follows this structure:

```
mcp-{name}/
  pyproject.toml                  # depends on "hardmcp" (git source)
  src/mcp_{name}/
    server.py                     # ~10 lines: create_mcp_server() + main()
    client.py                     # Domain-specific ABC
    providers/
      __init__.py                 # REGISTRY + create_client() + get_client()
      {provider}.py               # Concrete implementation
    tools/
      __init__.py                 # register_all(mcp, config, perms, client)
      {resource}.py               # Tools grouped by resource
```

## Development

```bash
# Install
uv sync

# Run tests
uv run pytest

# Use as dependency in an MCP
# In pyproject.toml:
#   [tool.uv.sources]
#   hardmcp = { git = "https://gitlab.com/hardmcp/hardmcp.git" }
```

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `MCP_PROVIDER_TYPE` | Provider type (e.g. "portainer", "github") | Required |
| `MCP_PROVIDER_URL` | Provider base URL | Provider default |
| `MCP_PROVIDER_TOKEN` | API token | Required |
| `MCP_PROVIDER_*` | Extra provider-specific fields | — |
| `MCP_PERMISSIONS_READ` | Enable read tools | `true` |
| `MCP_PERMISSIONS_WRITE` | Enable write tools | `true` |
| `MCP_PERMISSIONS_DELETE` | Enable delete tools | `false` |
| `MCP_TOOL_ALLOW` | Comma-separated tool allow list | — |
| `MCP_TOOL_DENY` | Comma-separated tool deny list | — |
| `MCP_TRANSPORT` | Transport: stdio, sse, streamable-http | `stdio` |
| `MCP_HOST` | HTTP bind host | `0.0.0.0` |
| `MCP_PORT` | HTTP bind port | `8000` |
| `MCP_TOKEN` | Bearer token for HTTP auth | — |
