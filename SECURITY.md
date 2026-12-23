# Security Policy

## Supported versions

Security fixes are applied to the current `main` branch. Older prototypes should be treated as experimental.

## Reporting vulnerabilities

Do not open a public issue for a security vulnerability. Use GitHub private vulnerability reporting when available, or contact the repository owner directly.

## Current safety boundaries

- Bootstrap detection is read-only and does not install packages or drivers.
- `rishi-agent` requires explicit approval and currently provides only workspace-confined read-only file tools.
- Workspace writes stay inside the selected workspace.
- Portable image tooling does not flash or partition devices.
- Fleet and entitlement tooling is a local policy prototype, not real license enforcement.

## Secrets

Never commit credentials, API keys, private keys, tokens, or `.env` values. Remote model, memory, observability, and deployment services require explicit configuration and approval.
