# Rishi Single-File Desktop Prototype

The Phase 7 desktop prototype is a Bun/TypeScript single-file application for Linux and Windows laptops.

## Tests and builds

```sh
bun test apps/desktop/tests
bun build --compile --target=bun-linux-x64 apps/desktop/src/index.ts --outfile /tmp/rishi-desktop
bun build --compile --target=bun-windows-x64 apps/desktop/src/index.ts --outfile /tmp/rishi-desktop.exe
```

Or run `make desktop-check` after installing Bun 1.4.0.

## Usage

```sh
RISHI_DATA_DIR=/tmp/rishi-data /tmp/rishi-desktop capabilities
RISHI_DATA_DIR=/tmp/rishi-data /tmp/rishi-desktop chat "hello"
RISHI_DATA_DIR=/tmp/rishi-data /tmp/rishi-desktop voice /tmp/voice.ogg
RISHI_DATA_DIR=/tmp/rishi-data /tmp/rishi-desktop tenant add Acme
RISHI_DATA_DIR=/tmp/rishi-data /tmp/rishi-desktop subscriber add 1 user
RISHI_DATA_DIR=/tmp/rishi-data /tmp/rishi-desktop telemetry
TELEGRAM_BOT_TOKEN=<token> RISHI_DATA_DIR=/tmp/rishi-data /tmp/rishi-desktop telegram --once
```

## Desktop hardening

- A single-instance lock prevents concurrent desktop processes and recovers stale locks.
- Telemetry records only allowlisted primitive fields; paths, URLs, tokens, and free-form content are excluded.
- Set `RISHI_TELEMETRY=0` to disable local telemetry recording.
- On POSIX systems, the data directory, database, and instance lock use restrictive `0700`/`0600` permissions.
- The lock is released when the CLI exits.

## Capabilities and boundaries

- `bun:sqlite` stores tenants, subscribers, messages, and local telemetry.
- Chat and voice intake are implemented.
- Telegram text and voice-file polling is implemented through the Bot API.
- Voice transcription is not implemented; a speech-to-text adapter is required.
- ONNX Runtime and OpenVINO require native sidecar libraries.
- WASM and CPython/llama.cpp/llamafile detection are reported by `capabilities`.
- Telemetry remains local. Remote telemetry, model inference, and multi-tenant serving APIs are future work.
- The Telegram token is read from the environment and is not written to logs.

See [docs/COMPARISON.md](../docs/COMPARISON.md) for the FOSS comparison and single-file constraints.
