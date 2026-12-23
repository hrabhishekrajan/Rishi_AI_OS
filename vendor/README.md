# Vendored Repositories

These directories contain complete source trees, excluding `.git`, for later adapter review and integration. See [Third-Party Notices](../THIRD_PARTY_NOTICES.md) and [Licensing and Distribution](../docs/LICENSING.md) before redistributing them.

## zx

- Upstream: https://github.com/google/zx
- Cloned through: https://github.com/hrabhishekrajan/zx
- Commit: `3b04a6ae3e34b1a7ee6b925f1efcceb901f0d8a5`
- License: Apache-2.0; see `zx/LICENSE`
- Integration candidate: cross-platform scripting and shell adapters for Linux, Windows, Bun, Node.js, and PowerShell

## icode-dive

- Upstream: https://github.com/icodehq/icode-dive
- Cloned through: https://github.com/hrabhishekrajan/icode-dive
- Commit: `8a41be4401f1a5265e2c8c67314a42a1f34f6063`
- License: Apache-2.0; see `icode-dive/LICENSE` and `icode-dive/THIRD_PARTY_NOTICES.md`
- Integration candidate: voice-first computer-use harness, approval policy, local journal, and agent integration patterns

## smolagents

- Upstream: https://github.com/huggingface/smolagents
- Commit: `536e43b8d73c1f2b40ac70df0458df3eefd2152b`
- License: Apache-2.0; see `smolagents/LICENSE`
- Integration candidate: code agents, sandboxed execution examples, MCP tools, multimodal inputs, and model-agnostic runtimes

## nanoagent

- Upstream: https://github.com/hbbio/nanoagent
- Commit: `106eb9b76cfc5022e3593ceeb14cea984478a1e1`
- License: MIT; see `nanoagent/LICENSE.copying`
- Integration candidate: tiny deterministic Bun agent loop, immutable state, JSON-schema tools, workflows, and MCP client/server helpers

## Review requirements

- Vendored code is not built or executed by the Rishi CI checks.
- Review and adapt code before enabling any integration.
- Do not run upstream installers or scripts automatically.
- Preserve all license and notice files.
- Cline, OpenCode, OpenClaw, Goose, Grok Build, PawWork, PowerShell, Astro, knolo-core, PocketFlow, PicoClaw, Hermes Agent, and zclaw remain research references because of size, compatibility, license, or device-flashing constraints.
