# Production Readiness

## Current practice

- `make check` validates shell syntax, Python compilation, and JSON configuration.
- `make test` runs the complete unit test suite.
- GitHub Actions runs both checks on pushes and pull requests.
- Pull requests use a summary, verification, and safety checklist.

## Release engineering

Before production release:

- Pin and review external dependencies.
- Generate and attach an SBOM.
- Sign release tags and artifacts.
- Record build provenance and reproducible hashes.
- Test upgrades and rollback on real hardware.
- Keep vulnerability and dependency scanning enabled.

## Security and privacy

- Keep secrets out of source, logs, images, and audit records.
- Require approval for privileged, destructive, or external actions.
- Use sandboxes for untrusted code and repositories.
- Keep local model, memory, and workspace data local by default.
- Document remote endpoints and obtain explicit consent before use.

## Commercial readiness

- Complete legal review before selecting open-source or commercial terms.
- Implement real license signing and enforcement before sale.
- Add employee identity, tenant isolation, support, backup, and fleet monitoring.
- Test centralized updates and rollback before fleet deployment.

## Current limitations

The repository contains prototypes, not a production bootable OS or commercial licensing system. Production readiness requires the remaining roadmap items and real-device validation.
