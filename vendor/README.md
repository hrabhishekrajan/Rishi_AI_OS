# Vendored Repositories

These directories contain complete source trees, excluding `.git`, for later adapter review and integration.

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

## Review requirements

- Vendored code is not built or executed by the Rishi CI checks.
- Review and adapt code before enabling any integration.
- Do not run upstream installers or scripts automatically.
- Preserve all license and notice files.
- Cline, OpenCode, OpenClaw, Goose, Grok Build, PawWork, PowerShell, Astro, and knolo-core remain research references because of size and compatibility constraints.
