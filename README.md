# Rishi_AI_OS

**A new kind of AIOS:** a lightweight, Linux-based operating system with intent-driven autonomous workers.

Rishi_AI_OS is being designed as a family of deployment profiles for portable USB drives, laptops, desktops, and headless servers/VPS instances. The goal is a fast, stable local foundation with a local-first AI agent ecosystem and optional cloud services.

> **Status:** Foundation / architecture. This repository currently defines the vision, architecture, roadmap, and the initial `agent0` worker contract. It is not a bootable OS image yet.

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

## agent0

`agent0` is the first autonomous worker definition in this repository. Its responsibility is to convert intent into planned, policy-checked, verified actions.

See [agents/agent0/README.md](agents/agent0/README.md) and [agents/agent0/AGENTS.md](agents/agent0/AGENTS.md).

## Repository map

```text
README.md                 Project overview
 docs/
  ARCHITECTURE.md          System architecture and safety model
  DEPLOYMENT.md            Hardware detection and deployment profiles
  ROADMAP.md               Phased implementation plan
  LICENSING.md             Draft commercial licensing strategy
 agents/
  agent0/
    README.md              agent0 worker contract
    AGENTS.md              agent0 operating instructions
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
