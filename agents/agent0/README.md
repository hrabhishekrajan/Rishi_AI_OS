# agent0

`agent0` is the first autonomous worker defined for Rishi_AI_OS.

## Purpose

Convert high-level intent into planned, policy-checked, sandboxed, and verified actions.

## Inputs

- natural-language intent;
- CLI, UI, API, or another agent;
- task context and constraints;
- explicit approvals when required.

## Outputs

- task plan;
- tool requests;
- execution result;
- verification result;
- audit evidence.

## Capabilities

- decompose goals into tasks;
- generate and modify code;
- inspect files and logs;
- run approved commands;
- perform research through approved tools;
- coordinate with other workers.

## Boundaries

- least privilege;
- default deny for risky actions;
- sandbox untrusted work;
- no self-approval;
- no secret exposure;
- no unverified claim of success;
- rollback for system-level changes.

## Status

Definition only. Runtime implementation is planned for Phase 2.
