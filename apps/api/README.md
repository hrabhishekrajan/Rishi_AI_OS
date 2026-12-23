# Rishi Native API Layer

The Phase 8 API prototype provides native FastAPI, MCP, and ACP capabilities.

## Tests

```sh
make api-check
```

## Run the FastAPI and MCP server

```sh
uv run --project apps/api uvicorn apps.api.app:app --host 127.0.0.1 --port 8000
```

Endpoints:

- `GET /health`
- `POST /autonomous` with `{"intent": "echo hello", "approved": true}`
- `GET /gateways`
- MCP Streamable HTTP at `/mcp/mcp`

## ACP stdio adapter

```sh
printf '%s\n' '{"jsonrpc":"2.0","id":1,"method":"initialize"}' | uv run --project apps/api python -m apps.api.acp
```

The ACP adapter implements a minimal protocol-v1 JSON-RPC surface for `initialize`, `session/new`, `session/prompt`, and `session/cancel`.

See [docs/MCP.md](../docs/MCP.md) for MetaMCP, Activepieces, and gateway layering.
