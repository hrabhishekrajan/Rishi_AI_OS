# Contributing

This repository is in the bootstrap, agent runtime, workspace, portable image, and commercial fleet phases.

- Keep changes focused and scoped.
- Run `make check` and `make test` before committing.
- Run `make desktop-check` when changing the Bun desktop prototype.
- Run `make api-check` when changing the FastAPI, MCP, or ACP layer.
- Use the pull request template in `.github/PULL_REQUEST_TEMPLATE.md`.
- Add tests for runtime behavior.
- Update architecture and roadmap docs when design decisions change.
- Do not commit secrets, credentials, build artifacts, or generated ISO images.
- Use pull requests for changes after the initial foundation commit.
