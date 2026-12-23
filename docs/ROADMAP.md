# Rishi_AI_OS Roadmap

## Phase 0 — Foundation

- Project vision and architecture
- Deployment profiles
- Safety model
- `rishi-agent` worker contract
- Repository scaffold

## Phase 1 — Bootstrap prototype

Current increment:

- Read-only hardware and OS detection
- Base OS selection and read-only first-boot manifest fields
- Component requirements catalog and JSON manifest
- Detector unit tests and documentation

Remaining:

- Non-destructive live USB prototype

## Phase 2 — Agent runtime prototype

Current increment:

- Intent input through CLI
- Deterministic task planning
- Tool registry
- Explicit approval workflow
- Workspace-confined read and approved write execution
- Two-step list/read planning
- Verification and audit log
- `rishi-agent` implementation and tests
- Device-aware model requirements
- Model, memory, observability, deployment, and framework integration catalog

Remaining:

- Full command sandboxing
- Research tools
- Native model, memory, and deployment adapters
- General multi-step autonomous workflows

## Phase 3 — Workspace

Current increment:

- Markdown notes
- Local knowledge vault indexing and search
- Basic development project scaffolding
- Workspace backup and restore with path-safety checks
- Workspace unit tests

Remaining:

- Office productivity tools
- Research workflows
- Content creation pipelines
- Inventory and advanced knowledge base features

## Phase 4 — Portable image

Current increment:

- Reproducible image layout and hash manifest
- Persistence and recovery metadata
- Optional xorriso ISO builder
- Portable image unit tests

Remaining:

- Bootable Rishi OS image
- Persistent USB mounting
- Hardware compatibility testing
- Recovery and rollback testing
- Safe device flashing with explicit confirmation

## Phase 5 — Commercial and fleet

Current increment:

- Local tenant records
- Device inventory metadata
- Edition and entitlement policy prototype
- Fleet unit tests

Remaining:

- Employee identity and tenant workspaces
- Real licensing and entitlement enforcement
- Centralized updates
- Remote fleet monitoring
- Support services

## Phase 6 — Production readiness

Current increment:

- Repeatable make checks and tests
- GitHub Actions CI
- Security policy and pull request template
- Production readiness checklist
- Installation guide, FAQ, and third-party license inventory
- Apache-2.0 license for Rishi-original code with third-party exceptions

Remaining:

- Signed releases and SBOM
- Dependency and vulnerability scanning
- Real hardware and recovery testing
- Commercial legal review and license enforcement

## Phase 7 — Single-file desktop and channels

Current increment:

- FOSS comparative analysis
- Bun single-file Linux and Windows prototype
- Linux/Windows launcher bundles, manifest, and distribution archives
- `bun:sqlite` local database
- Chat and voice intake
- Telegram text and voice-file polling
- Local telemetry, tenants, and subscribers

Remaining:

- Speech-to-text adapter
- ONNX Runtime and OpenVINO native sidecars or WASM inference
- Multi-tenant serving API
- Opt-in remote telemetry
- Vellum-compatible memory and plugin adapters

## Phase 8 — MCP, ACP, and FastAPI integration

Current increment:

- Native FastAPI application and MCP server
- Minimal ACP v1 stdio adapter with session close/list
- Native autonomous preset with approval
- Optional bearer authentication and autonomous request metrics
- MetaMCP and Activepieces gateway and flow configuration
- API unit tests and CI integration

Remaining:

- Full ACP permissions
- Activepieces flow execution
- MetaMCP middleware and observability
- Remote gateway tenant isolation

## Phase 9 — Desktop hardening

Current increment:

- Single-instance locking with stale-lock recovery
- Telemetry field sanitization and `RISHI_TELEMETRY=0` opt-out
- Restrictive POSIX data, database, and lock permissions
- Cline Desktop pattern review
- Bun hardening tests

Remaining:

- Windows installer signing and process cleanup
- Sidecar HTTP/WebSocket transport
- OS secure storage for credentials

## Phase 10 — Completeness audit

Current increment:

- Phase-by-phase completeness review in `docs/COMPLETENESS.md`
- Feasible gap closure across bootstrap, agent runtime, API, desktop, and workspace backup

Remaining:

- Track the large platform and production items listed in `docs/COMPLETENESS.md`

Each phase should produce runnable, tested increments rather than only documentation.
