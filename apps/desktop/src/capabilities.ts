import { existsSync } from "node:fs";
import { delimiter, join } from "node:path";
import process from "node:process";

export function findExecutable(name: string): string | null {
  const extensions = process.platform === "win32" ? ["", ".exe", ".cmd", ".bat"] : [""];
  for (const directory of (process.env.PATH ?? "").split(delimiter)) {
    if (!directory) continue;
    for (const extension of extensions) {
      const candidate = join(directory, `${name}${extension}`);
      if (existsSync(candidate)) return candidate;
    }
  }
  return null;
}

export function detectCapabilities() {
  return {
    bunSqlite: true,
    wasm: typeof WebAssembly === "object",
    cpython: findExecutable("python3") ?? findExecutable("python"),
    llamaCpp: findExecutable("llama-cli") ?? findExecutable("llama-server"),
    llamafile: findExecutable("llamafile"),
    onnxRuntime: "sidecar-required",
    openvino: "sidecar-required",
  };
}
