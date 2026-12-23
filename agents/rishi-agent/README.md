# rishi-agent

`rishi-agent` is the autonomous worker for Rishi_AI_OS. It preserves the agent0 concept and architecture while using a distinct agent identity.

## Purpose

Convert high-level intent into planned, policy-checked, verified actions.

## Phase 2 prototype

The current runtime provides:

- natural-language intent input through a CLI;
- deterministic planning for `list files`, `read <path>`, `write <path> <content>`, and two-step list/read workflows;
- a tool registry;
- explicit `--approve` approval before execution;
- workspace-confined file tools with approved writes;
- result verification and JSON output;
- a JSONL audit log that excludes file contents and redacts write intents.

No shell or arbitrary command execution tool is registered in Phase 2. Workspace confinement is not a substitute for a full OS sandbox.

## Usage

```sh
python3 agents/rishi-agent/cli.py "list files" --workspace .
python3 agents/rishi-agent/cli.py "list files" --workspace . --approve
python3 agents/rishi-agent/cli.py "read README.md" --workspace . --approve
python3 agents/rishi-agent/cli.py "write notes/example.txt hello" --workspace . --approve
```

Without `--approve`, the runtime returns `awaiting_approval`. Unsupported intents return `needs_clarification`. The default audit log is `.rishi/rishi-agent-audit.jsonl` in the workspace.

## Model and integration architecture

The unified deployable design adds device-aware local model runtimes, memory adapters, and deployment/framework adapters. The catalog and architecture are in:

- `config/rishi-components.json`
- `docs/INTEGRATIONS.md`

Supported integration patterns are adapter-based. They do not imply that every external project is installed or natively supported yet.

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

Phase 2 prototype implemented under the `rishi-agent` name. Full command sandboxing, research tools, model installation, memory adapters, deployment adapters, and general multi-step autonomous workflows remain future work.
