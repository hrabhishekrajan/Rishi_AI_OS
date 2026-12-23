.PHONY: check test desktop-check desktop-bundle api-check

check:
	sh -n scripts/rishi-bootstrap.sh
	python3 -m compileall -q agents apps scripts tests
	python3 -m json.tool config/rishi-components.json >/dev/null
	python3 -m json.tool config/rishi-editions.json >/dev/null
	python3 -m json.tool config/mcp-gateway.json >/dev/null
	python3 -m json.tool apps/desktop/package.json >/dev/null
	python3 -m json.tool config/activepieces-flow.json >/dev/null

test:
	python3 -m unittest discover -s tests -v

desktop-bundle:
	bun apps/desktop/scripts/bundle.ts

desktop-check: desktop-bundle
	bun test apps/desktop/tests
	RISHI_DATA_DIR=/tmp/rishi-data apps/desktop/dist/linux/rishi-launcher.sh capabilities

api-check:
	uv run --project apps/api --extra test python -m unittest discover -s apps/api/tests -v
	uv run --project apps/api python -c "from apps.api.app import app; print(app.title)"
