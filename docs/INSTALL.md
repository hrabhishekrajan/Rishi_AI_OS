# Install and Run Rishi AI OS

This guide covers the current desktop CLI prototype. It is not a bootable operating-system installer, a graphical desktop application, or a signed Windows installer.

## Choose an installation path

- **Windows:** build the Windows x64 package from source, or extract a Windows x64 archive supplied by an official Rishi release.
- **Linux:** build the Linux x64 package from source, or extract a Linux x64 archive supplied by an official Rishi release.
- **API/server:** use the separate instructions in [apps/api/README.md](../apps/api/README.md); the desktop bundle does not start the FastAPI server.

Do not run an archive or installer from an untrusted source.

## Prerequisites

For building from source:

- Git.
- Bun 1.4.0, or a compatible newer Bun release.
- Windows 10/11 x64 for the Windows package, or Linux x64 for the Linux package.
- PowerShell on Windows for Windows archive creation.
- `tar` for Linux archive creation and `zip` when building the Windows archive on a non-Windows host.

Bun is needed to build the executables. A prebuilt Bun-compiled executable does not require Bun to be installed separately.

Install Bun from the [official Bun installation guide](https://bun.sh/docs/installation), then verify it:

```sh
bun --version
```

## Windows: build and run from source

Open **PowerShell** in the repository location or clone the repository:

```powershell
git clone https://github.com/hrabhishekrajan/Rishi_AI_OS.git
cd Rishi_AI_OS
```

Build only the Windows package. This command does not require `make`, `tar`, or `zip`:

```powershell
cd apps\desktop
bun run bundle:windows
cd ..\..
```

The command creates:

```text
apps/desktop/dist/windows/rishi-desktop.exe
apps/desktop/dist/windows/rishi-launcher.cmd
apps/desktop/dist/windows/README.txt
apps/desktop/dist/rishi-desktop-windows-x64.zip
apps/desktop/dist/bundle-manifest.json
```

Each package directory also contains `LICENSE`, `NOTICE`, `THIRD_PARTY_NOTICES.md`, and `LICENSING.md`.

Run the launcher from its bundle directory:

```powershell
cd apps\desktop\dist\windows
.\rishi-launcher.cmd capabilities
.\rishi-launcher.cmd chat "hello"
.\rishi-launcher.cmd tenant add Acme
.\rishi-launcher.cmd subscriber add 1 user
.\rishi-launcher.cmd telemetry
```

The tenant command prints the local tenant ID. Replace `1` in the subscriber command with the ID printed by `tenant add` if it differs. These are local prototype records, not employee identity or commercial license enforcement.

To use a separate data directory, set it before running the launcher:

```powershell
$env:RISHI_DATA_DIR = "$env:LOCALAPPDATA\Rishi"
.\rishi-launcher.cmd capabilities
```

To disable local telemetry recording:

```powershell
$env:RISHI_TELEMETRY = "0"
.\rishi-launcher.cmd chat "hello"
```

To try Telegram polling, set a bot token in the environment rather than committing it:

```powershell
$env:TELEGRAM_BOT_TOKEN = "REPLACE_WITH_YOUR_BOT_TOKEN"
.\rishi-launcher.cmd telegram --once
```

Voice intake accepts a local audio file but does not transcribe it yet:

```powershell
.\rishi-launcher.cmd voice "C:\path\to\voice.ogg"
```

## Windows: use a prebuilt archive

If you have received `rishi-desktop-windows-x64.zip` from an official Rishi distribution, extract it in PowerShell:

```powershell
Expand-Archive .\rishi-desktop-windows-x64.zip -DestinationPath .\rishi-windows
cd .\rishi-windows
.\rishi-launcher.cmd capabilities
```

The archive contains the executable, launcher, usage notes, license, and third-party notices at its root. No Bun installation is needed to run the extracted executable.

## Linux: build and run from source

From the repository root:

```sh
cd apps/desktop
bun run bundle:linux
cd ../..
```

Then run:

```sh
./apps/desktop/dist/linux/rishi-launcher.sh capabilities
./apps/desktop/dist/linux/rishi-launcher.sh chat "hello"
./apps/desktop/dist/linux/rishi-launcher.sh tenant add Acme
./apps/desktop/dist/linux/rishi-launcher.sh subscriber add 1 user
./apps/desktop/dist/linux/rishi-launcher.sh telemetry
```

To build both packages, run `bun run bundle` from `apps/desktop`; that mode requires the archive tools listed above. `make desktop-bundle` and `make desktop-check` are optional conveniences when `make` is installed.

## Data, configuration, and verification

- The default desktop data directory is `~/.rishi/desktop` on Linux and `%USERPROFILE%\.rishi\desktop` on Windows.
- Set `RISHI_DATA_DIR` to override it.
- Set `RISHI_TELEMETRY=0` to disable local telemetry recording.
- The desktop database is `rishi.db` in the data directory; the single-instance lock is `instance.lock`.
- ONNX Runtime and OpenVINO are sidecar requirements, not embedded inference engines.
- CPython, llama.cpp, and llamafile are detected as optional external executables.

From the repository root, run the desktop tests with Bun installed:

```sh
bun test apps/desktop/tests
```

If Python 3 and `make` are also installed, run the repository checks:

```sh
make check
make test
```

See [docs/FAQ.md](FAQ.md) for troubleshooting and [docs/LICENSING.md](LICENSING.md) for license and distribution status.
