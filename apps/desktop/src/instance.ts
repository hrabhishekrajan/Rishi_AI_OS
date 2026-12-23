import { chmodSync, closeSync, mkdirSync, openSync, readFileSync, unlinkSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import process from "node:process";

function errorCode(error: unknown): string | undefined {
  return (error as { code?: string }).code;
}

function isProcessRunning(pid: number): boolean {
  try {
    process.kill(pid, 0);
    return true;
  } catch {
    return false;
  }
}

export function acquireInstanceLock(dataDir: string): () => void {
  mkdirSync(dataDir, { recursive: true });
  const lockPath = join(dataDir, "instance.lock");
  for (let attempt = 0; attempt < 2; attempt += 1) {
    try {
      const descriptor = openSync(lockPath, "wx");
      try {
        writeFileSync(descriptor, String(process.pid));
      } finally {
        closeSync(descriptor);
      }
      if (process.platform !== "win32") chmodSync(lockPath, 0o600);
      return () => {
        try {
          unlinkSync(lockPath);
        } catch {}
      };
    } catch (error) {
      if (errorCode(error) !== "EEXIST") throw error;
      const existing = readFileSync(lockPath, "utf8").trim();
      const pid = Number(existing);
      if (Number.isInteger(pid) && pid > 0 && !isProcessRunning(pid)) {
        unlinkSync(lockPath);
        continue;
      }
      throw new Error("another desktop instance is already running");
    }
  }
  throw new Error("could not acquire desktop instance lock");
}
