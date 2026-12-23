# Rishi_AI_OS Architecture

## 1. Goal

Rishi_AI_OS is a Linux-based AI operating system platform. It provides:

- hardware-aware bootstrap and deployment profiles;
- system services for devices, storage, network, security, and updates;
- an agent runtime for intent-driven autonomous workers;
- workspace applications and a local knowledge vault;
- optional local and cloud AI capabilities;
- a path toward commercial licensing and fleet management.

The initial implementation should build on an existing Linux distribution. A new kernel is not a prerequisite.

## 2. High-level architecture

```text
+------------------------------------------------------+
| User interfaces                                      |
| Intent / Voice / CLI / Web UI / Desktop shell        |
+---------------------------+--------------------------+
                            |
+---------------------------v--------------------------+
| Rishi Intent & Planner                               |
| intent parsing • decomposition • policy context      |
+---------------------------+--------------------------+
                            |
+---------------------------v--------------------------+
| Autonomous Worker Runtime                            |
| scheduler • tool registry • sandbox executor         |
| memory • verifier • evidence log                     |
+---------------------------+--------------------------+
                            |
+---------------------------v--------------------------+
| Rishi System Services                                |
| hardware • bootstrap • storage • network             |
| security policy • packages • updates • rollback      |
+---------------------------+--------------------------+
                            |
+---------------------------v--------------------------+
| Linux Base OS                                        |
| kernel • drivers • containers • filesystems          |
+---------------------------+--------------------------+
                            |
+---------------------------v--------------------------+
| Hardware / USB / Laptop / Desktop / VPS              |
+------------------------------------------------------+
```

## 3. Layers

### 3.1 Hardware and bootstrap

The bootstrap layer detects:

- CPU architecture, such as x86_64 or AArch64;
- firmware mode, such as UEFI or legacy BIOS;
- memory and storage capacity;
- GPU and accelerator availability;
- network interfaces;
- boot media and persistence options.

It then selects a deployment profile and a compatible base OS variant.

The Phase 1 detector in `scripts/rishi_detect.py` implements this as a read-only JSON manifest. The catalog in `config/rishi-components.json` inventories the requested runtimes, inference engines, container and VM tools, image features, memory and compression options, sync tools, sandboxes, and agent integrations. The detector does not install packages or drivers.

See [BOOTSTRAP.md](BOOTSTRAP.md) for usage and safety boundaries.

### 3.2 Linux base OS

The base OS provides the kernel, drivers, process model, filesystems, containers, and package management.

Candidate bases:

- **Alpine Linux** for small, lightweight portable and server images.
- **Debian** for broader desktop hardware compatibility.

The final choice should be driven by measured boot time, hardware support, package availability, and maintenance cost.

### 3.3 Rishi system services

System services manage:

- device discovery and driver policy;
- local and persistent storage;
- network and cloud connectivity;
- secrets and credentials;
- package installation and updates;
- sandbox lifecycle;
- backup and rollback.

### 3.4 Agent runtime

The agent runtime manages autonomous workers as first-class workloads.

Responsibilities:

- receive intent from users or other agents;
- decompose goals into tasks;
- schedule workers;
- register and invoke tools;
- enforce policy and sandbox boundaries;
- maintain worker memory and context;
- verify results;
- record evidence and audit logs.

### 3.5 Workspace and applications

Planned workspace capabilities include:

- office productivity and documents;
- files and notes;
- browser and research tools;
- development tools and project scaffolding;
- content creation workflows;
- local knowledge base, inventory, and vault.

The Phase 3 prototype in `apps/workspace` implements Markdown notes, local vault indexing and search, and basic project scaffolding. Office suites, research workflows, and content pipelines remain separate increments.

### 3.6 Local and cloud integration

- Local models and local storage are the default.
- Cloud APIs are optional and explicit.
- Cloud services may provide identity, billing, model routing, backup, and fleet management.
- Secrets must remain encrypted and must never be written to logs.

## 4. rishi-agent

`rishi-agent` is the initial autonomous worker.

```text
Intent
  │
  ▼
Parse and clarify
  │
  ▼
Plan tasks
  │
  ▼
Policy check and approval
  │
  ▼
Sandboxed execution
  │
  ▼
Verify result
  │
  ▼
Record evidence and learn
```

See [agents/rishi-agent/README.md](../agents/rishi-agent/README.md).

The Phase 2 runtime in `agents/rishi-agent/runtime.py` provides deterministic planning, an explicit approval workflow, a tool registry, workspace-confined file tools with approved writes, two-step list/read planning, verification, and audit logging. It does not register a shell or arbitrary command execution tool.

## 5. Safety model

Autonomy must be bounded.

- Default deny for privileged or destructive actions.
- Least-privilege tool permissions.
- Sandboxed execution for untrusted work.
- Human approval for root, deletion, overwrite, external side effects, and security-sensitive changes.
- No self-approval of agent actions.
- No exposure of secrets in logs or prompts.
- Verification before reporting success.
- Rollback path for system changes.
- Append-only audit evidence where practical.

A useful constitutional rule is: **AI proposes, the policy layer decides, and verified executors act.**

## 6. Deployment models

The same runtime should support:

- live USB without changing the host OS;
- USB with persistent storage;
- full installation on laptop or desktop;
- headless server or VPS deployment.

The Phase 4 prototype in `apps/portable` generates a reproducible image layout, persistence metadata, recovery metadata, and an optional ISO through `xorriso`. It does not flash devices or provide a bootable Rishi OS image yet.

See [DEPLOYMENT.md](DEPLOYMENT.md).

## 7. Commercial and fleet direction

A future commercial edition may add:

- employee and tenant workspaces;
- licensing and entitlements;
- centralized updates;
- remote fleet monitoring;
- support and backup services.

The local runtime should remain usable without these services.

The Phase 5 prototype in `apps/fleet` implements local tenant records, device inventory metadata, and edition-based entitlement checks. Real license enforcement, employee identity, centralized updates, and remote fleet management remain future work.

See [LICENSING.md](LICENSING.md).

## 8. Unified rishi-agent deployable

The model, memory, observability, deployment, and framework integrations are organized as adapter-based capabilities of the `rishi-agent` runtime. Device-aware model requirements are generated by the bootstrap detector, and the complete integration model is documented in [INTEGRATIONS.md](INTEGRATIONS.md).

The current increment catalogs and architectures these integrations. Native installers and runtime adapters remain separate approved implementation steps.
