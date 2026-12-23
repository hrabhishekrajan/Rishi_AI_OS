# rishi-agent Model, Memory, and Deployment Integrations

## Goal

Provide one deployable and installable `rishi-agent` runtime that can use local models, memory systems, observability tools, deployment platforms, and agent frameworks through explicit adapters.

The current increment defines the catalog and architecture. It does not install external projects, download models, or execute remote learning.

## Unified architecture

```text
rishi-agent
  intent planner
  tool registry
  approval workflow
  verification and audit
            │
            ├── Model runtime adapters
            │     llamafile • llama.cpp • ONNX Runtime • OpenVINO
            ├── Model gateway adapters
            │     Bifrost • LiteLLM • local and cloud models
            ├── Memory adapters
            │     Vellum assistant • Hy-Memory 2.0 • local memory
            ├── Observability adapters
            │     Weave
            └── Deployment and framework adapters
                  Pinokio • Coolify • Dokploy • Hermes Agent
                  smolagents • PocketFlow • IronClaw
```

The deployable unit is the `rishi-agent` runtime plus its adapter registry and configuration. External installers remain separate, approved steps.

## Device-aware model requirements

`scripts/rishi_detect.py` detects CPU architecture, RAM, GPUs, and virtualization, then emits `model_requirements` in the JSON manifest.

- CPU and limited RAM: prefer `llamafile` or CPU `llama.cpp` with a small language model.
- NVIDIA GPU: recommend CUDA-enabled `llama.cpp` or ONNX Runtime.
- Intel GPU: recommend OpenVINO where model support exists.
- AMD GPU: recommend ROCm-compatible builds where available.
- ARM64: require ARM64-compatible runtime builds.
- Gateways: Bifrost and LiteLLM can route local and cloud models behind one interface.

The manifest uses `installation.mode = recommend_only` and `installation.auto_install = false`. Automatic installation requires a separate approved installer.

## Memory and observability

| Project | Integration pattern | Required adapter contract |
| --- | --- | --- |
| Vellum assistant | Memory adapter | Namespaced episodic, semantic, and procedural memory with retention controls |
| Tencent Hy-Memory 2.0 | Memory writer adapter | Long-term memory write, update, and recall interface |
| Weave | Observability adapter | Trace export, evaluation hooks, and local or approved remote destinations |

Memory data must remain local by default. Remote memory or observability services require explicit configuration and approval.

## Deployment and framework adapters

| Project | Integration pattern | Purpose |
| --- | --- | --- |
| Pinokio | Local recipe adapter | Import or reproduce one-click local application recipes |
| Coolify | Deployment adapter | Server application deployment configuration |
| Dokploy | Deployment adapter | Server application deployment configuration |
| Hermes Agent | Runtime adapter | Agent runtime compatibility and workflow recipes |
| smolagents | Framework adapter | Agent and tool composition through the smolagents API |
| PocketFlow | Framework adapter | Lightweight node-based agent workflow compatibility |
| IronClaw | Security-focused Agent OS adapter | Privacy, isolation, and extension boundaries |

“Learning from” these projects means importing compatible recipes, skills, memory schemas, and adapter contracts. It does not mean automatically executing their installation scripts or copying untrusted code.

## Adapter security rules

- No credentials are read by the detector.
- No external side effects occur without approval.
- External installers must be reviewed and pinned.
- Remote model, memory, and observability endpoints are opt-in.
- Adapter failures must not silently disable audit or approval controls.

## Desktop channels

The Phase 7 single-file desktop prototype applies the channel/runtime/memory/plugin pattern to local chat, voice intake, and Telegram polling. See [COMPARISON.md](COMPARISON.md) and `apps/desktop/README.md`.

## MCP and ACP

The native FastAPI, MCP, and ACP layer is documented in [MCP.md](MCP.md). MetaMCP and Activepieces are configured as external gateways rather than vendored monoliths.

## Status

Cataloged and architected. Native installers and runtime adapters are pending implementation.
