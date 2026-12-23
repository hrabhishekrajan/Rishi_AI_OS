.PHONY: check test desktop-check

check:
	sh -n scripts/rishi-bootstrap.sh
	python3 -m compileall -q agents apps scripts tests
	python3 -m json.tool config/rishi-components.json >/dev/null
	python3 -m json.tool config/rishi-editions.json >/dev/null

test:
	python3 -m unittest discover -s tests -v

desktop-check:
	bun test apps/desktop/tests
	bun build --compile --target=bun-linux-x64 apps/desktop/src/index.ts --outfile /tmp/rishi-desktop
	bun build --compile --target=bun-windows-x64 apps/desktop/src/index.ts --outfile /tmp/rishi-desktop.exe
