# Rishi AI OS FAQ

## Installation and runtime

### Is Rishi AI OS a bootable operating system now?

No. The repository currently contains architecture, read-only bootstrap detection, prototypes, and desktop/API applications. The portable-image work generates a layout and an optional ISO; it does not yet produce a tested bootable Rishi OS image.

### Which Windows versions and architectures are supported by the current bundle?

The current bundle target is **Windows x64**. Windows ARM64 is not built by the current script. The Linux target is **Linux x64**. A Windows host is required to execute and validate the Windows launcher; cross-compilation alone is not a Windows runtime test.

### Do I need Bun installed to run a prebuilt executable?

No. The prebuilt executable contains the Bun runtime needed by this prototype. Bun is needed when building from source.

### Why does the launcher say `unknown command`?

The current desktop application is a CLI, not a graphical UI. Pass a command such as `capabilities`, `chat "hello"`, `tenant add Acme`, or `telemetry`.

### Where are my files and settings stored?

The default data directory is `~/.rishi/desktop` on Linux and `%USERPROFILE%\.rishi\desktop` on Windows. Set `RISHI_DATA_DIR` to choose another location. The desktop database is `rishi.db`, and the single-instance lock is `instance.lock`.

### How do I disable telemetry?

Set `RISHI_TELEMETRY=0` before launching the application. On Windows PowerShell:

```powershell
$env:RISHI_TELEMETRY = "0"
```

On Linux:

```sh
export RISHI_TELEMETRY=0
```

Telemetry is local in this prototype; remote telemetry is not implemented.

### Why is voice input not transcribed?

Voice intake is implemented, but speech-to-text is not. The application reports `transcription-unavailable` and expects a speech-to-text adapter.

### Are ONNX Runtime and OpenVINO included?

No. They are reported as `sidecar-required`. Native inference libraries, model files, and their licenses must be supplied and reviewed separately. WASM and CPython/llama.cpp/llamafile detection does not mean those runtimes are bundled.

### How do Telegram and tenant commands work?

Telegram polling requires `TELEGRAM_BOT_TOKEN` in the environment and makes outbound requests to Telegram. Do not commit the token. Tenant and subscriber commands create local prototype records; they do not provide employee identity, multi-user authentication, or commercial license enforcement.

## Windows troubleshooting

### The `.cmd` launcher does not start

Run it from the extracted bundle directory:

```powershell
cd .\rishi-windows
.\rishi-launcher.cmd capabilities
```

For diagnosis, run the executable directly:

```powershell
.\rishi-desktop.exe capabilities
```

Confirm that you are using the Windows x64 package and that your Windows user can execute files from the extraction directory.

### The build cannot find Bun or PowerShell

Install Bun 1.4.0 or a compatible newer release and verify `bun --version`. Use Windows PowerShell for `bun run bundle:windows`; Windows PowerShell is used to create the ZIP archive. Do not substitute an unverified remote install script.

### Windows SmartScreen or antivirus warnings appear

The current executable is not signed by a release signing process. Use only an official, reviewed build and follow your organization's security policy. Do not disable security controls or bypass warnings as a routine installation step. Signing remains future work.

## Licensing and redistribution

### Is the whole repository open source?

No repo-wide open-source license has been selected. The commercial licensing document is still a draft. Third-party components have their own licenses, which remain applicable regardless of the Rishi license decision.

### Can upstream FOSS names or license notices be removed or rebranded?

Not while distributing the upstream code in a way that violates its license. Rishi branding applies to the original integration and `rishi-agent`; upstream project names, copyright holders, license texts, and notices must remain. A proprietary-only or fully rebranded distribution requires a separate removal/replacement and legal review.

### Is this repository legally cleared for commercial distribution?

Not yet. The repository provides a license inventory and release checklist, not a legal compliance certification. Complete the SBOM/dependency review, preserve notices and source obligations, choose the Rishi license deliberately, and obtain legal review before public or commercial distribution. See [docs/LICENSING.md](LICENSING.md).
