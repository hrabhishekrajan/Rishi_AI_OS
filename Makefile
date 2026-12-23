.PHONY: check test

check:
	sh -n scripts/rishi-bootstrap.sh
	python3 -m compileall -q agents apps scripts tests
	python3 -m json.tool config/rishi-components.json >/dev/null
	python3 -m json.tool config/rishi-editions.json >/dev/null

test:
	python3 -m unittest discover -s tests -v
