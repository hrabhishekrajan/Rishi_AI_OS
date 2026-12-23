import { spawnSync } from "node:child_process";
import {
  chmodSync,
  existsSync,
  mkdirSync,
  readFileSync,
  rmSync,
  writeFileSync,
} from "node:fs";
import { join, resolve } from "node:path";
import process from "node:process";

type PackagePlatform = "linux" | "windows";
type BundlePackage = {
  platform: PackagePlatform;
  architecture: "x64";
  directory: string;
  executable: string;
  launcher: string;
  archive: string;
};

const desktopRoot = resolve(import.meta.dir, "..");
const repositoryRoot = resolve(desktopRoot, "..", "..");
const repositoryUrl = "https://github.com/hrabhishekrajan/Rishi_AI_OS/blob/main";
const distRoot = join(desktopRoot, "dist");
const packageDocuments = [
  ["LICENSE", "LICENSE"],
  ["NOTICE", "NOTICE"],
  ["THIRD_PARTY_NOTICES.md", "THIRD_PARTY_NOTICES.md"],
  ["docs/LICENSING.md", "LICENSING.md"],
] as const;
const requestedPlatform = process.argv[2];
if (
  requestedPlatform &&
  requestedPlatform !== "--linux" &&
  requestedPlatform !== "--windows"
) {
  throw new Error("usage: bun scripts/bundle.ts [--linux|--windows]");
}
const selectedPlatform = requestedPlatform?.slice(2) as
  | PackagePlatform
  | undefined;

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
Rishi-original code is Apache-2.0. See LICENSE, NOTICE, and THIRD_PARTY_NOTICES.md.
`;

const windowsReadme = `Rishi AI OS desktop launcher (Windows x64)

Run rishi-launcher.cmd [command] [args].
The launcher resolves the executable relative to this directory.
ONNX Runtime, OpenVINO, CPython, llama.cpp, and llamafile remain optional sidecars.
This bundle launches the existing CLI; it is not a signed graphical installer.
Rishi-original code is Apache-2.0. See LICENSE, NOTICE, and THIRD_PARTY_NOTICES.md.
`;

const packages: BundlePackage[] = [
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
].filter((pkg) => !selectedPlatform || pkg.platform === selectedPlatform);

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

for (const pkg of packages) {
  const packageRoot = join(distRoot, pkg.directory);
  rmSync(packageRoot, { recursive: true, force: true });
  mkdirSync(packageRoot, { recursive: true });
  build(
    pkg.platform === "linux" ? "bun-linux-x64" : "bun-windows-x64",
    join(packageRoot, pkg.executable),
  );
  writeFileSync(
    join(packageRoot, pkg.launcher),
    pkg.platform === "linux" ? linuxLauncher : windowsLauncher,
    "utf8",
  );
  writeFileSync(
    join(packageRoot, "README.txt"),
    pkg.platform === "linux" ? linuxReadme : windowsReadme,
    "utf8",
  );
  for (const [source, target] of packageDocuments) {
    const content = readFileSync(join(repositoryRoot, source), "utf8")
      .replaceAll("](vendor/README.md)", `](${repositoryUrl}/vendor/README.md)`)
      .replaceAll("](docs/LICENSING.md)", `](${repositoryUrl}/docs/LICENSING.md)`)
      .replaceAll("](../vendor/README.md)", `](${repositoryUrl}/vendor/README.md)`);
    writeFileSync(join(packageRoot, target), content, "utf8");
  }
  if (pkg.platform === "linux") {
    chmodSync(join(packageRoot, pkg.executable), 0o755);
    chmodSync(join(packageRoot, pkg.launcher), 0o755);
  }
}

const manifest = {
  schema_version: 1,
  name: "rishi-desktop",
  packages,
};
writeFileSync(
  join(distRoot, "bundle-manifest.json"),
  `${JSON.stringify(manifest, null, 2)}\n`,
  "utf8",
);

for (const pkg of packages) {
  const packageRoot = join(distRoot, pkg.directory);
  const archive = join(distRoot, pkg.archive);
  const files = [
    pkg.executable,
    pkg.launcher,
    "README.txt",
    ...packageDocuments.map(([, target]) => target),
  ];
  rmSync(archive, { force: true });
  if (pkg.platform === "linux") {
    run(
      "tar",
      ["-czf", archive, ...files],
      packageRoot,
    );
  } else if (process.platform === "win32") {
    run(
      "powershell",
      [
        "-NoProfile",
        "-Command",
        `Compress-Archive -Force -Path .\\* -DestinationPath ..\\${pkg.archive}`,
      ],
      packageRoot,
    );
  } else {
    run(
      "zip",
      ["-q", archive, ...files],
      packageRoot,
    );
  }
}

const artifacts = [join(distRoot, "bundle-manifest.json")];
for (const pkg of packages) {
  const packageRoot = join(distRoot, pkg.directory);
  artifacts.push(
    join(packageRoot, pkg.executable),
    join(packageRoot, pkg.launcher),
    join(packageRoot, "README.txt"),
    ...packageDocuments.map(([, target]) => join(packageRoot, target)),
    join(distRoot, pkg.archive),
  );
}
for (const artifact of artifacts) {
  if (!existsSync(artifact)) throw new Error(`Missing bundle artifact: ${artifact}`);
}

console.log(JSON.stringify(manifest, null, 2));
