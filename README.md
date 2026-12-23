# Rishi_AI_OS

**A new kind of AIOS:** a lightweight, Linux-based operating system with intent-driven autonomous workers.

Rishi_AI_OS is being designed as a family of deployment profiles for portable USB drives, laptops, desktops, and headless servers/VPS instances. The goal is a fast, stable local foundation with a local-first AI agent ecosystem and optional cloud services.

> **Status:** Foundation plus a read-only bootstrap detector. This repository defines the vision, architecture, roadmap, initial `agent0` worker contract, and host requirements inventory. It is not a bootable OS image yet.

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

The component catalog covers the requested runtimes, inference engines, container tools, VM and image features, memory/compression options, sync tools, sandboxes, and agent integrations. See [docs/BOOTSTRAP.md](docs/BOOTSTRAP.md).

## agent0

`agent0` is the first autonomous worker in this repository. Its Phase 2 prototype converts intent into planned, explicitly approved, workspace-confined read-only actions with verification and audit logging.

```sh
python3 agents/agent0/cli.py "list files" --workspace . --approve
```

See [agents/agent0/README.md](agents/agent0/README.md) and [agents/agent0/AGENTS.md](agents/agent0/AGENTS.md).

## Repository map

```text
README.md                 Project overview
 config/
  rishi-components.json   Bootstrap component catalog
 docs/
  ARCHITECTURE.md          System architecture and safety model
  BOOTSTRAP.md             Read-only detector usage and safety
  DEPLOYMENT.md            Hardware detection and deployment profiles
  ROADMAP.md               Phased implementation plan
  LICENSING.md             Draft commercial licensing strategy
 scripts/
  rishi-bootstrap.sh       Shell entry point
  rishi_detect.py          Host and component detector
 agents/
  agent0/
    README.md              agent0 worker contract and usage
    AGENTS.md              agent0 operating instructions
    runtime.py             Phase 2 agent runtime
    cli.py                 Phase 2 CLI
 tests/
  test_rishi_detect.py     Detector unit tests
  test_agent0_runtime.py   agent0 runtime unit tests
```

## Roadmap

1. Foundation and architecture
2. Bootstrap and hardware detection prototype
3. Agent runtime prototype
4. Workspace apps and knowledge vault
5. Portable ISO and persistent USB image
6. Commercial licensing and fleet management

See [docs/ROADMAP.md](docs/ROADMAP.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

No open-source license has been selected yet. The draft commercial licensing strategy is in [docs/LICENSING.md](docs/LICENSING.md).
