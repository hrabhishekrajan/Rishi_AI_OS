import { spawnSync } from "node:child_process";
import {
  chmodSync,
  existsSync,
  mkdirSync,
  rmSync,
  writeFileSync,
} from "node:fs";
import { join, resolve } from "node:path";
import process from "node:process";

const desktopRoot = resolve(import.meta.dir, "..");
const distRoot = join(desktopRoot, "dist");
const linuxRoot = join(distRoot, "linux");
const windowsRoot = join(distRoot, "windows");
const linuxArchive = join(distRoot, "rishi-desktop-linux-x64.tar.gz");
const windowsArchive = join(distRoot, "rishi-desktop-windows-x64.zip");

const linuxLauncher = `#!/usr/bin/env sh
set -eu
SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
exec "$SCRIPT_DIR/rishi-desktop" "$@"
`;

const windowsLauncher = [
  "@echo off",
  "setlocal",
  '"%~dp0rishi-desktop.exe" %*',
  "exit /b %ERRORLEVEL%",
  "",
].join("\r\n");

const linuxReadme = `Rishi AI OS desktop launcher (Linux x64)

Run ./rishi-launcher.sh [command] [args].
The launcher resolves the executable relative to this directory.
ONNX Runtime, OpenVINO, CPython, llama.cpp, and llamafile remain optional sidecars.
This bundle launches the existing CLI; it is not a graphical installer.
`;

const windowsReadme = `Rishi AI OS desktop launcher (Windows x64)

Run rishi-launcher.cmd [command] [args].
The launcher resolves the executable relative to this directory.
ONNX Runtime, OpenVINO, CPython, llama.cpp, and llamafile remain optional sidecars.
This bundle launches the existing CLI; it is not a signed graphical installer.
`;

function run(command: string, args: string[], cwd: string) {
  const result = spawnSync(command, args, { cwd, stdio: "inherit" });
  if (result.error) throw result.error;
  if (result.status !== 0) {
    throw new Error(`${command} exited with status ${result.status}`);
  }
}

function build(target: string, output: string) {
  run(
    "bun",
    [
      "build",
      "--compile",
      `--target=${target}`,
      join(desktopRoot, "src", "index.ts"),
      "--outfile",
      output,
    ],
    desktopRoot,
  );
}

mkdirSync(linuxRoot, { recursive: true });
mkdirSync(windowsRoot, { recursive: true });

build("bun-linux-x64", join(linuxRoot, "rishi-desktop"));
build("bun-windows-x64", join(windowsRoot, "rishi-desktop.exe"));

writeFileSync(join(linuxRoot, "rishi-launcher.sh"), linuxLauncher, "utf8");
writeFileSync(join(windowsRoot, "rishi-launcher.cmd"), windowsLauncher, "utf8");
writeFileSync(join(linuxRoot, "README.txt"), linuxReadme, "utf8");
writeFileSync(join(windowsRoot, "README.txt"), windowsReadme, "utf8");
chmodSync(join(linuxRoot, "rishi-desktop"), 0o755);
chmodSync(join(linuxRoot, "rishi-launcher.sh"), 0o755);

const manifest = {
  schema_version: 1,
  name: "rishi-desktop",
  packages: [
    {
      platform: "linux",
      architecture: "x64",
      directory: "linux",
      executable: "rishi-desktop",
      launcher: "rishi-launcher.sh",
      archive: "rishi-desktop-linux-x64.tar.gz",
    },
    {
      platform: "windows",
      architecture: "x64",
      directory: "windows",
      executable: "rishi-desktop.exe",
      launcher: "rishi-launcher.cmd",
      archive: "rishi-desktop-windows-x64.zip",
    },
  ],
};
writeFileSync(
  join(distRoot, "bundle-manifest.json"),
  `${JSON.stringify(manifest, null, 2)}\n`,
  "utf8",
);

rmSync(windowsArchive, { force: true });
run(
  "tar",
  [
    "-czf",
    linuxArchive,
    "rishi-desktop",
    "rishi-launcher.sh",
    "README.txt",
  ],
  linuxRoot,
);
if (process.platform === "win32") {
  run(
    "powershell",
    [
      "-NoProfile",
      "-Command",
      "Compress-Archive -Force -Path .\\* -DestinationPath ..\\rishi-desktop-windows-x64.zip",
    ],
    windowsRoot,
  );
} else {
  run(
    "zip",
    [
      "-q",
      windowsArchive,
      "rishi-desktop.exe",
      "rishi-launcher.cmd",
      "README.txt",
    ],
    windowsRoot,
  );
}

for (const artifact of [
  join(linuxRoot, "rishi-desktop"),
  join(linuxRoot, "rishi-launcher.sh"),
  join(windowsRoot, "rishi-desktop.exe"),
  join(windowsRoot, "rishi-launcher.cmd"),
  linuxArchive,
  windowsArchive,
  join(distRoot, "bundle-manifest.json"),
]) {
  if (!existsSync(artifact)) throw new Error(`Missing bundle artifact: ${artifact}`);
}

console.log(JSON.stringify(manifest, null, 2));
