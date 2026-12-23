# Rishi Single-File Desktop Prototype

The Phase 7 desktop prototype is a Bun/TypeScript single-file application for Linux and Windows laptops.

## Tests and builds

```sh
make desktop-bundle
make desktop-check
```

`make desktop-bundle` uses Bun 1.4.0 to create both packages. From `apps/desktop`, use `bun run bundle:windows` for a Windows-only build, `bun run bundle:linux` for a Linux-only build, or `bun run bundle` for both. Archive creation uses `tar` for Linux and `zip` or PowerShell for Windows; install those tools if your host does not provide them. A Windows-only build uses PowerShell and does not require `tar` or `zip`.

The generated files are:

- `dist/linux/rishi-desktop` and `dist/linux/rishi-launcher.sh`.
- `dist/windows/rishi-desktop.exe` and `dist/windows/rishi-launcher.cmd`.
- `dist/rishi-desktop-linux-x64.tar.gz` and `dist/rishi-desktop-windows-x64.zip`.
- `dist/bundle-manifest.json` describing both packages.
- Every package also includes `LICENSE`, `NOTICE`, `THIRD_PARTY_NOTICES.md`, and `LICENSING.md`.

Each launcher resolves its executable relative to the bundle directory, so it can be launched from another working directory. CI smoke-tests the Linux launcher and validates both archives; running the Windows launcher requires a Windows host.

## Usage

Linux:

```sh
RISHI_DATA_DIR=/tmp/rishi-data apps/desktop/dist/linux/rishi-launcher.sh capabilities
RISHI_DATA_DIR=/tmp/rishi-data apps/desktop/dist/linux/rishi-launcher.sh chat "hello"
RISHI_DATA_DIR=/tmp/rishi-data apps/desktop/dist/linux/rishi-launcher.sh voice /tmp/voice.ogg
RISHI_DATA_DIR=/tmp/rishi-data apps/desktop/dist/linux/rishi-launcher.sh tenant add Acme
RISHI_DATA_DIR=/tmp/rishi-data apps/desktop/dist/linux/rishi-launcher.sh subscriber add 1 user
RISHI_DATA_DIR=/tmp/rishi-data apps/desktop/dist/linux/rishi-launcher.sh telemetry
TELEGRAM_BOT_TOKEN=<token> RISHI_DATA_DIR=/tmp/rishi-data apps/desktop/dist/linux/rishi-launcher.sh telegram --once
```

Windows, from the repository root:

```bat
set RISHI_DATA_DIR=%TEMP%\rishi-data
apps\desktop\dist\windows\rishi-launcher.cmd capabilities
apps\desktop\dist\windows\rishi-launcher.cmd chat "hello"
```

## Desktop hardening

- A single-instance lock prevents concurrent desktop processes and recovers stale locks.
- Telemetry records only allowlisted primitive fields; paths, URLs, tokens, and free-form content are excluded.
- Set `RISHI_TELEMETRY=0` to disable local telemetry recording.
- On POSIX systems, the data directory, database, and instance lock use restrictive `0700`/`0600` permissions.
- The lock is released when the CLI exits.

## Capabilities and boundaries

- `bun:sqlite` stores tenants, subscribers, messages, and local telemetry.
- The bundles launch the existing CLI; they do not include a graphical UI or signed installer.
- Chat and voice intake are implemented.
- Telegram text and voice-file polling is implemented through the Bot API.
- Voice transcription is not implemented; a speech-to-text adapter is required.
- ONNX Runtime and OpenVINO require native sidecar libraries.
- WASM and CPython/llama.cpp/llamafile detection are reported by `capabilities`.
- Telemetry remains local. Remote telemetry, model inference, and multi-tenant serving APIs are future work.
- The Telegram token is read from the environment and is not written to logs.

See [docs/COMPARISON.md](../../docs/COMPARISON.md) for the FOSS comparison and single-file constraints, [docs/INSTALL.md](../../docs/INSTALL.md) for the Windows and Linux quick-start, [docs/FAQ.md](../../docs/FAQ.md) for troubleshooting, and [docs/LICENSING.md](../../docs/LICENSING.md) for license and distribution status.
