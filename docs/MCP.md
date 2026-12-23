# MCP, ACP, FastAPI, MetaMCP, and Activepieces

## Native layer

Rishi now includes a native API package in `apps/api`:

- FastAPI application with health, autonomous preset, gateway, and metrics endpoints.
- MCP server mounted at `/mcp/mcp` using the official MCP Python SDK.
- Minimal ACP v1 JSON-RPC stdio adapter with session create, prompt, close, list, and cancel methods.
- Native autonomous preset with explicit approval before execution.
- Optional bearer authentication through `RISHI_API_TOKEN` for `/autonomous`, `/gateways`, and `/metrics`.

## MetaMCP

[MetaMCP](https://github.com/metatool-ai/metamcp) is an MCP aggregator, orchestrator, middleware, and gateway. Rishi treats it as an optional external sidecar rather than vendoring its Docker application.

The native Rishi MCP endpoint can be registered as one upstream server, and MetaMCP can expose a unified endpoint to other clients.

## Activepieces

[Activepieces](https://github.com/activepieces/activepieces) exposes automation pieces as MCP servers. Rishi keeps Activepieces as an external gateway configured with `ACTIVEPIECES_MCP_URL`.

Activepieces is not vendored because of repository size and license metadata. No Activepieces credentials are read or logged by Rishi.

`config/activepieces-flow.json` defines the `rishi-autonomous` MCP-tool flow with a required approval step before the echo action. It is configuration only; Activepieces flow execution remains external.

## Gateway configuration

`config/mcp-gateway.json` describes the conceptual gateway layers:

1. Rishi FastAPI MCP server.
2. Optional MetaMCP aggregation through `METAMCP_URL`.
3. Optional Activepieces automation through `ACTIVEPIECES_MCP_URL`.

The `GET /gateways` endpoint reports configured gateway names and URLs without tokens.

## ACP

The ACP adapter follows the Agent Client Protocol JSON-RPC model used by editors and coding agents. It currently supports a minimal protocol-v1 surface and does not implement filesystem or terminal permissions.

## Profile repository review

- `agent-client-protocol`: ACP schema and protocol reference.
- `mistral-vibe`: approval and safe coding-agent runtime patterns.
- `knolo-core`: knowledge-image and evidence patterns; too large for this integration increment.
- `wrenly`: license metadata is unclear, so it was not vendored.
- `nod`, `Skills`, `livekit`, `agents`, and `vellum-assistant`: reviewed as larger voice/agent references, not merged wholesale.

## Safety

- Remote gateways are opt-in through environment variables.
- Autonomous execution requires explicit approval.
- No tokens are written to logs or gateway responses.
- Vendored and external components still require adapter review before production use.
