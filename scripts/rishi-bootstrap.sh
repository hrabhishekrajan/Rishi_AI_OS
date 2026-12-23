#!/usr/bin/env sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if command -v python3 >/dev/null 2>&1; then
    exec python3 "$SCRIPT_DIR/rishi_detect.py" "$@"
fi

if command -v python >/dev/null 2>&1; then
    exec python "$SCRIPT_DIR/rishi_detect.py" "$@"
fi

if command -v uv >/dev/null 2>&1; then
    exec uv run --no-project python "$SCRIPT_DIR/rishi_detect.py" "$@"
fi

echo "error: Python 3, Python, or uv is required" >&2
exit 1
