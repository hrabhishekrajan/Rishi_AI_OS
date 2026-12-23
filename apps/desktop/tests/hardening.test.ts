import { expect, test } from "bun:test";
import { mkdtempSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { countTelemetry, openDatabase, recordTelemetry } from "../src/db";
import { acquireInstanceLock } from "../src/instance";
import { sanitizeTelemetry } from "../src/telemetry";

test("instance lock rejects an active process and replaces a stale lock", () => {
  const directory = mkdtempSync(join(tmpdir(), "rishi-instance-"));
  try {
    const lockPath = join(directory, "instance.lock");
    writeFileSync(lockPath, String(process.pid));
    expect(() => acquireInstanceLock(directory)).toThrow("already running");
    writeFileSync(lockPath, "999999");
    const release = acquireInstanceLock(directory);
    expect(readFileSync(lockPath, "utf8")).toBe(String(process.pid));
    release();
    expect(() => readFileSync(lockPath, "utf8")).toThrow();
  } finally {
    rmSync(directory, { recursive: true, force: true });
  }
});

test("telemetry sanitization strips paths and URLs", () => {
  const sanitized = sanitizeTelemetry({
    channel: "cli",
    path: "/secret",
    url: "https://example.com",
    count: 2,
  });
  expect(sanitized).toEqual({ channel: "cli", count: "2" });
});

test("telemetry can be disabled with an environment flag", () => {
  const directory = mkdtempSync(join(tmpdir(), "rishi-telemetry-off-"));
  const db = openDatabase(directory);
  const previous = process.env.RISHI_TELEMETRY;
  process.env.RISHI_TELEMETRY = "0";
  try {
    recordTelemetry(db, "chat.message", { channel: "cli" });
    expect(countTelemetry(db)).toBe(0);
  } finally {
    if (previous === undefined) delete process.env.RISHI_TELEMETRY;
    else process.env.RISHI_TELEMETRY = previous;
    db.close();
    rmSync(directory, { recursive: true, force: true });
  }
});

test("data directory and database use restrictive permissions on POSIX", () => {
  if (process.platform === "win32") return;
  const directory = mkdtempSync(join(tmpdir(), "rishi-permissions-"));
  const db = openDatabase(directory);
  try {
    expect(statSync(directory).mode & 0o777).toBe(0o700);
    expect(statSync(join(directory, "rishi.db")).mode & 0o777).toBe(0o600);
  } finally {
    db.close();
    rmSync(directory, { recursive: true, force: true });
  }
});

test("database telemetry stores sanitized data", () => {
  const directory = mkdtempSync(join(tmpdir(), "rishi-telemetry-"));
  const db = openDatabase(directory);
  try {
    recordTelemetry(db, "chat.message", { channel: "cli", path: "/secret" });
    const row = db.query("SELECT data FROM telemetry").get() as { data: string };
    expect(row.data).not.toContain("/secret");
    expect(row.data).toContain("cli");
  } finally {
    db.close();
    rmSync(directory, { recursive: true, force: true });
  }
});
