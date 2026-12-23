# Rishi Workspace Prototype

The Phase 3 workspace provides local Markdown notes, a searchable knowledge vault, and simple project scaffolding.

## Usage

```sh
python3 apps/workspace/cli.py --workspace . notes add "My Note" "alpha beta"
python3 apps/workspace/cli.py --workspace . notes list
python3 apps/workspace/cli.py --workspace . vault index
python3 apps/workspace/cli.py --workspace . vault search beta
python3 apps/workspace/cli.py --workspace . project init "Demo App"
```

Notes are written to `notes/` in the selected workspace. The vault index is written to `.rishi/workspace/vault-index.json`.

## Safety

- All writes stay inside the selected workspace.
- Note and project names are slugified to prevent path traversal.
- Existing notes are not overwritten unless `--force` is explicit.
- Vault indexing skips hidden runtime data, dependencies, build output, and symlinked files outside the workspace.

## Status

Phase 3 prototype includes notes, vault indexing and search, and basic project scaffolding. Office productivity suites, research workflows, and content pipelines remain future increments.
