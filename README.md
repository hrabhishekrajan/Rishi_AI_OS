# Rishi_AI_OS

**A new kind of AIOS:** a lightweight, Linux-based operating system with intent-driven autonomous workers.

Rishi_AI_OS is being designed as a family of deployment profiles for portable USB drives, laptops, desktops, and headless servers/VPS instances. The goal is a fast, stable local foundation with a local-first AI agent ecosystem and optional cloud services.

> **Status:** Foundation, read-only bootstrap detection, agent/workspace/portable-image/fleet prototypes, a single-file desktop prototype, and native API prototypes. This repository defines the vision, architecture, roadmap, worker contract, host requirements inventory, and integration catalog. It is not a bootable OS image yet.

## Vision

- Accept high-level intent and turn it into planned, verified work.
- Auto-detect hardware and select an appropriate deployment profile.
- Run offline and locally where possible, with optional cloud sync, models, and commercial services.
- Provide desktop productivity, development tools, content creation, research, and a personal knowledge vault.
- Support personal/home use, employee workspaces, and future commercial licensing.

## Design principles

1. **Linux is the execution substrate.** Use a proven kernel, drivers, scheduler, containers, and filesystems rather than starting with a new kernel.
2. **Local-first.** Keep files, memory, models, and sensitive work on the device by default.
3. **Intent-driven autonomy.** Users describe goals; workers produce plans and execute approved actions.
4. **Safe autonomy.** Default deny, least privilege, sandboxing, human approval for risky actions, verification, rollback, and audit evidence.
5. **Portable by design.** Support live USB, persistent USB, full disk install, and headless server images.
6. **Hybrid cloud.** Cloud services are optional and separated from the local runtime.

## Deployment profiles

- **Portable USB:** live boot with optional persistent storage.
- **Desktop / laptop:** full installation with workspace apps and local AI services.
- **Server / VPS:** headless agent runtime, APIs, workers, and services.

See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## Architecture

The high-level flow is:

```text
Intent / Voice / CLI / Web UI
            │
            ▼
   Rishi Intent & Planner
            │
            ▼
 Autonomous Worker Runtime
   scheduling • memory • tools • verification
            │
            ▼
 Rishi System Services
 device • storage • network • security • updates
            │
            ▼
       Linux Base OS
 Alpine / Debian • containers • sandboxes
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Bootstrap detection

Run the read-only detector to inventory the host, driver hints, and requested components in a requirements manifest:

```sh
./scripts/rishi-bootstrap.sh --profile auto
```

The component catalog covers the requested runtimes, inference engines, local model runtimes and gateways, container tools, VM and image features, memory/compression options, sync tools, sandboxes, memory and observability systems, deployment platforms, and agent frameworks. See [docs/BOOTSTRAP.md](docs/BOOTSTRAP.md) and [docs/INTEGRATIONS.md](docs/INTEGRATIONS.md).

## rishi-agent

`rishi-agent` is the first autonomous worker in this repository. Its Phase 2 prototype converts intent into planned, explicitly approved, workspace-confined file actions with verification and audit logging.

```sh
python3 agents/rishi-agent/cli.py "list files" --workspace . --approve
```

See [agents/rishi-agent/README.md](agents/rishi-agent/README.md) and [agents/rishi-agent/AGENTS.md](agents/rishi-agent/AGENTS.md).

## Workspace prototype

The Phase 3 workspace provides local Markdown notes, a searchable knowledge vault, and project scaffolding:

```sh
python3 apps/workspace/cli.py --workspace . notes add "My Note" "alpha beta"
python3 apps/workspace/cli.py --workspace . vault search beta
python3 apps/workspace/cli.py --workspace . backup create /tmp/rishi-workspace.zip
```

See [apps/workspace/README.md](apps/workspace/README.md).

## Portable image prototype

The Phase 4 portable image prototype generates a reproducible layout and optional ISO:

```sh
python3 apps/portable/cli.py layout --output /tmp/rishi-image --profile portable
python3 apps/portable/cli.py iso --output /tmp/rishi-image
```

See [apps/portable/README.md](apps/portable/README.md).

## Fleet and licensing prototype

The Phase 5 prototype provides local tenant records, device inventory, and edition-based entitlement checks:

```sh
python3 apps/fleet/cli.py --workspace . tenant add "Acme" --edition community
python3 apps/fleet/cli.py --workspace . license check acme local-models
```

See [apps/fleet/README.md](apps/fleet/README.md).

## Production readiness

Run the repeatable checks and tests locally:

```sh
make check
make test
```

GitHub Actions runs the same checks on pushes and pull requests. See [docs/PRODUCTION.md](docs/PRODUCTION.md) and [SECURITY.md](SECURITY.md).

## Single-file desktop prototype

The Phase 7 desktop prototype builds single-file Linux and Windows executables with Bun and `bun:sqlite`, plus platform launchers and distributable archives:

```sh
make desktop-bundle
make desktop-check
```

The bundles are written to `apps/desktop/dist` with a manifest and Linux `.tar.gz` and Windows `.zip` archives. They include local chat, voice intake, Telegram polling, local telemetry, tenants, subscribers, single-instance locking, and sanitized telemetry. See [apps/desktop/README.md](apps/desktop/README.md) and [docs/COMPARISON.md](docs/COMPARISON.md).

## Native MCP, ACP, and FastAPI layer

The Phase 8 API prototype adds a native FastAPI application, MCP server, ACP stdio adapter, autonomous preset, and MetaMCP/Activepieces gateway configuration:

```sh
make api-check
```

See [apps/api/README.md](apps/api/README.md) and [docs/MCP.md](docs/MCP.md).

## Repository map

```text
README.md                 Project overview
 LICENSE                   Apache-2.0 for Rishi-original code
 NOTICE                    Copyright and license scope
 Makefile                  Repeatable check and test commands
 SECURITY.md               Security policy
 .github/
  workflows/ci.yml         GitHub Actions CI
  PULL_REQUEST_TEMPLATE.md Pull request checklist
 config/
  rishi-components.json   Bootstrap component catalog
  rishi-editions.json     Edition and entitlement policy
  mcp-gateway.json        MCP and external gateway configuration
  activepieces-flow.json  Activepieces flow configuration
 docs/
  ARCHITECTURE.md          System architecture and safety model
  BOOTSTRAP.md             Read-only detector usage and safety
  INTEGRATIONS.md          Unified model, memory, and deployment architecture
  COMPARISON.md            FOSS comparison and single-file findings
  COMPLETENESS.md          Phase-by-phase completeness audit
  INSTALL.md               Installation and Windows/Linux quick-start
  FAQ.md                   User troubleshooting and frequently asked questions
  LICENSING.md             License inventory and distribution requirements
  MCP.md                   Native MCP, ACP, FastAPI, MetaMCP, and Activepieces layer
  PRODUCTION.md            Production readiness checklist
  DEPLOYMENT.md            Hardware detection and deployment profiles
  ROADMAP.md               Phased implementation plan
 scripts/
  rishi-bootstrap.sh       Shell entry point
  rishi_detect.py          Host and component detector
 apps/
  api/
    README.md              Native API usage and boundaries
    app.py                 FastAPI and MCP application
    autonomous.py          Native autonomous preset
    acp.py                 ACP stdio adapter
    activepieces.py        External gateway configuration
  desktop/
    README.md              Single-file desktop usage and boundaries
    scripts/bundle.ts      Linux/Windows launcher bundle builder
    src/                   Bun desktop runtime and channels
    tests/                 Bun desktop tests
  workspace/
    README.md              Workspace usage and safety
    workspace.py           Notes, vault, and project scaffolding
    cli.py                 Workspace CLI
  portable/
    README.md              Portable image usage and safety
    image.py               Image layout and optional ISO builder
    cli.py                 Portable image CLI
  fleet/
    README.md              Fleet and licensing usage and safety
    fleet.py               Tenant, device, and entitlement records
    cli.py                 Fleet CLI
 agents/
  rishi-agent/
    README.md              rishi-agent worker contract and usage
    AGENTS.md              rishi-agent operating instructions
    runtime.py             Phase 2 agent runtime
    cli.py                 Phase 2 CLI
 tests/
  test_rishi_detect.py     Detector unit tests
  test_rishi_agent_runtime.py   rishi-agent runtime unit tests
  test_workspace.py             Workspace unit tests
  test_portable_image.py        Portable image unit tests
  test_fleet.py                 Fleet and entitlement unit tests
```

## Roadmap

1. Foundation and architecture
2. Bootstrap and hardware detection prototype
3. Agent runtime prototype
4. Workspace apps and knowledge vault
5. Portable ISO and persistent USB image
6. Commercial licensing and fleet management

See [docs/ROADMAP.md](docs/ROADMAP.md).

## User guides

- [Installation and Windows quick-start](docs/INSTALL.md)
- [FAQ and troubleshooting](docs/FAQ.md)
- [Licensing and distribution](docs/LICENSING.md)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Rishi-original code is licensed under the Apache License, Version 2.0; see [LICENSE](LICENSE) and [NOTICE](NOTICE). Third-party components retain their upstream licenses and notices. See [docs/LICENSING.md](docs/LICENSING.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for the inventory and distribution requirements; legal review and artifact-specific SBOM work remain release gates.
