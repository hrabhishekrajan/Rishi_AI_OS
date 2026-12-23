# Rishi_AI_OS Comparative Analysis

## Method

This comparison reviews the FOSS projects discussed in this repository's architecture work. It separates proven capabilities from features that are only cataloged or planned in Rishi_AI_OS.

## Comparative lessons

| Project | Strong capabilities | Lesson adopted or considered for Rishi |
| --- | --- | --- |
| [AIOS — AI Agent Operating System](https://github.com/agiresearch/AIOS) | Agent kernel services for scheduling, memory, storage, tools, and SDKs | Keep agents as first-class OS workloads with a tool registry and runtime services |
| [rwnq8/AIOS](https://github.com/rwnq8/AIOS) | Lightweight Linux USB bootstrap, local models, and safety gates | Use read-only hardware detection and “AI proposes, approval decides” boundaries |
| [Flowork OS](https://floworkos.com/) | Non-destructive live USB desktop and autonomous task execution | Support portable profiles without host disk modification; require approval for execution |
| [Eliza](https://github.com/elizaOS/eliza) | Device agents with cloud identity, billing, and model services | Use a hybrid local-first runtime with optional cloud adapters |
| [AI-OS.NET](https://ai-os.net/) | Typed actions, policy decisions, verification, and append-only evidence | Preserve typed plans, approval, verification, and audit logging |
| [Vellum Assistant](https://github.com/vellum-ai/vellum-assistant) | Multiple input channels, persistent memory types, and plugin architecture | Use channel, memory, and plugin adapters rather than hard-coding one interface |
| [Cline Desktop](https://github.com/cline/cline/tree/main/apps/examples/desktop-app) | Bun sidecar, approval routing, sanitized telemetry, secure permissions, and Windows process cleanup | Add single-instance locking and telemetry field sanitization to the Rishi desktop prototype |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent), [Pinokio](https://beta.pinokio.co/), [Coolify](https://coolify.io/), [Dokploy](https://dokploy.com/) | One-click local and server deployment recipes | Provide deployment adapter candidates without automatically running installers |
| [smolagents](https://github.com/huggingface/smolagents), [PocketFlow](https://github.com/The-Pocket/PocketFlow), [IronClaw](https://github.com/nearai/ironclaw) | Agent composition, lightweight workflows, and security-focused agent runtimes | Keep framework adapters optional and preserve isolation boundaries |
| [llamafile](https://github.com/mozilla-ai/llamafile), [llama.cpp](https://github.com/ggml-org/llama.cpp), [Bifrost](https://github.com/maximhq/bifrost), [LiteLLM](https://github.com/BerriAI/litellm) | Single-file local inference, local model runtimes, and model gateways | Detect device capabilities and recommend local runtimes or gateways |
| [Hy-Memory 2.0](https://memory.hunyuan.tencent.com/en/) and [Weave](https://weave.chat/) | Long-term agent memory and observability | Add memory and telemetry adapter contracts with local-first defaults |

## Single-file desktop findings

- [Bun single-file executables](https://bun.com/docs/compiler/executables) support Linux x64/ARM64 and Windows x64/ARM64 cross-compilation.
- [`bun:sqlite`](https://bun.com/docs/runtime/sqlite) is built into Bun, so local SQL storage does not require an external SQLite package.
- [ONNX Runtime execution providers](https://onnxruntime.ai/docs/build/eps.html) such as OpenVINO use shared provider libraries. A single executable cannot honestly claim to contain every native runtime; Rishi uses explicit sidecar requirements or WASM where appropriate.
- CPython, llama.cpp, and llamafile are detected as optional external executables rather than embedded silently.
- Telegram Bot API supports text messages and voice-file download. Speech-to-text still requires a separate transcription adapter.
- Vellum's channel/runtime/memory/plugin pattern is the preferred integration model for chat, voice, Telegram, and future channels.

## Current Rishi coverage

| Capability | Status |
| --- | --- |
| Bun single-file Linux and Windows builds | Prototype implemented |
| `bun:sqlite` local database | Implemented |
| Local chat input | Implemented |
| Voice input intake | Implemented; transcription adapter pending |
| Telegram text and voice-file polling | Implemented; transcription adapter pending |
| Local telemetry | Implemented in SQLite; remote telemetry remains opt-in future work |
| Local tenants and subscribers | Implemented; multi-tenant serving API remains future work |
| WASM detection | Implemented |
| CPython and llama.cpp/llamafile detection | Implemented |
| ONNX Runtime and OpenVINO | Explicit sidecar requirements |
| Vellum-like memory and plugin adapters | Architecture defined; native adapters pending |

## Design boundaries

Do not copy unsafe autonomy, unbounded shell execution, silent telemetry, or unreviewed installers from other projects. Rishi keeps local-first defaults, explicit approval, audit evidence, and reproducible checks.

## Additional component evaluation

| Project | Decision | Reason |
| --- | --- | --- |
| PocketFlow | Reference | Useful minimal workflow pattern, but the repository is larger than needed for the current runtime |
| smolagents | Vendored | Small, active Apache-2.0 code-agent library with sandbox and MCP patterns |
| Hermes Agent | Reference | Very large repository and unclear license metadata for wholesale vendoring |
| nanoagent | Vendored | Tiny MIT-licensed Bun agent loop with immutable state and MCP helpers |
| PicoClaw | Reference | Larger Go/edge runtime that needs a separate compatibility review |
| zclaw | Reference | Contains device-flashing and credential-provisioning scripts that should not be executed automatically |
