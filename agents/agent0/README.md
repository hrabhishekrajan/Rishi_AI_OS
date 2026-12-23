# agent0

`agent0` is the first autonomous worker defined for Rishi_AI_OS.

## Purpose

Convert high-level intent into planned, policy-checked, verified actions.

## Phase 2 prototype

The current runtime provides:

- natural-language intent input through a CLI;
- deterministic planning for `list files` and `read <path>`;
- a tool registry;
- explicit `--approve` approval before execution;
- workspace-confined read-only file tools;
- result verification and JSON output;
- a JSONL audit log that excludes file contents.

No shell or arbitrary command execution tool is registered in Phase 2. Workspace confinement is not a substitute for a full OS sandbox.

## Usage

```sh
python3 agents/agent0/cli.py "list files" --workspace .
python3 agents/agent0/cli.py "list files" --workspace . --approve
python3 agents/agent0/cli.py "read README.md" --workspace . --approve
```

Without `--approve`, the runtime returns `awaiting_approval`. Unsupported intents return `needs_clarification`. The default audit log is `.rishi/agent0-audit.jsonl` in the workspace.

## Inputs

- natural-language intent;
- CLI, UI, API, or another agent;
- task context and constraints;
- explicit approval.

## Outputs

- task plan;
- tool requests;
- execution result;
- verification result;
- audit evidence.

## Boundaries

- least privilege;
- default deny for risky actions;
- workspace confinement for Phase 2 file tools;
- no self-approval;
- no secret exposure in audit logs;
- no unverified claim of success;
- rollback for system-level changes.

## Status

Phase 2 prototype implemented. Full command sandboxing, write tools, research tools, and multi-step autonomous workflows remain future work.
