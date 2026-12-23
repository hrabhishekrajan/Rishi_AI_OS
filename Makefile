.PHONY: check test desktop-check api-check

check:
	sh -n scripts/rishi-bootstrap.sh
	python3 -m compileall -q agents apps scripts tests
	python3 -m json.tool config/rishi-components.json >/dev/null
	python3 -m json.tool config/rishi-editions.json >/dev/null
	python3 -m json.tool config/mcp-gateway.json >/dev/null
	python3 -m json.tool config/activepieces-flow.json >/dev/null

test:
	python3 -m unittest discover -s tests -v

desktop-check:
	bun test apps/desktop/tests
	bun build --compile --target=bun-linux-x64 apps/desktop/src/index.ts --outfile /tmp/rishi-desktop
	bun build --compile --target=bun-windows-x64 apps/desktop/src/index.ts --outfile /tmp/rishi-desktop.exe

api-check:
	uv run --project apps/api --extra test python -m unittest discover -s apps/api/tests -v
	uv run --project apps/api python -c "from apps.api.app import app; print(app.title)"
