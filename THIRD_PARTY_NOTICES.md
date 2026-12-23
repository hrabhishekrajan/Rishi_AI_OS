# Third-Party Notices

Vendored components, source commits, and integration status are documented in [vendor/README.md](vendor/README.md). The full attribution and distribution checklist is in [docs/LICENSING.md](docs/LICENSING.md).

## Vendored components

- **zx** — Apache-2.0; package author Anton Medvedev. Preserve `vendor/zx/LICENSE` and `vendor/zx/build/3rd-party-licenses`.
- **icode-dive** — Apache-2.0; the upstream license states `Copyright 2026 OpenSky contributors`. Preserve `vendor/icode-dive/LICENSE` and `vendor/icode-dive/THIRD_PARTY_NOTICES.md`.
- **smolagents** — Apache-2.0; package author Aymeric Roucher. Preserve `vendor/smolagents/LICENSE`.
- **nanoagent** — MIT; `vendor/nanoagent/LICENSE.copying` states `Copyright (c) 2025 Henri Binsztok`. Preserve the copyright and permission notice.

Upstream notices may identify additional dependencies. Review the actual artifact and its dependencies before distribution; the presence of a notice does not prove that every dependency has been cleared.

The current desktop archives contain the Rishi executable, launcher, and README, not the `vendor/` source trees. The compiled executable still includes the Bun runtime, which requires artifact-specific review.

No upstream license or notice has been removed or rebranded. Rishi branding applies to the original integration; upstream names and notices remain for attribution and license compliance. Rishi-original code is Apache-2.0; see `LICENSE` and `NOTICE`, which do not relicense upstream code.
