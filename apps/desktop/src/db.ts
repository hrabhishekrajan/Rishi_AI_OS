import { Database } from "bun:sqlite";
import { chmodSync, mkdirSync } from "node:fs";
import { join } from "node:path";
import process from "node:process";
import { sanitizeTelemetry } from "./telemetry";

export function openDatabase(dataDir: string): Database {
  mkdirSync(dataDir, { recursive: true });
  const databasePath = join(dataDir, "rishi.db");
  if (process.platform !== "win32") chmodSync(dataDir, 0o700);
  const db = new Database(databasePath);
  if (process.platform !== "win32") chmodSync(databasePath, 0o600);
  db.exec(`
    CREATE TABLE IF NOT EXISTS tenants (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT NOT NULL UNIQUE,
      created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS subscribers (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      tenant_id INTEGER NOT NULL,
      name TEXT NOT NULL,
      UNIQUE(tenant_id, name),
      FOREIGN KEY(tenant_id) REFERENCES tenants(id)
    );
    CREATE TABLE IF NOT EXISTS messages (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      tenant_id INTEGER,
      channel TEXT NOT NULL,
      kind TEXT NOT NULL,
      content TEXT NOT NULL,
      created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    CREATE TABLE IF NOT EXISTS telemetry (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      event TEXT NOT NULL,
      data TEXT NOT NULL,
      created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
  `);
  return db;
}

export function addTenant(db: Database, name: string) {
  db.query("INSERT INTO tenants(name) VALUES (?)").run(name);
  const row = db
    .query("SELECT id, name FROM tenants WHERE name = ?")
    .get(name) as { id: number; name: string };
  return { success: true, ...row };
}

export function addSubscriber(db: Database, tenantId: number, name: string) {
  db.query("INSERT INTO subscribers(tenant_id, name) VALUES (?, ?)").run(
    tenantId,
    name,
  );
  const row = db
    .query(
      "SELECT id, tenant_id, name FROM subscribers WHERE tenant_id = ? AND name = ?",
    )
    .get(tenantId, name) as { id: number; tenant_id: number; name: string };
  return { success: true, ...row };
}

export function addMessage(
  db: Database,
  tenantId: number | null,
  channel: string,
  kind: string,
  content: string,
) {
  db.query(
    "INSERT INTO messages(tenant_id, channel, kind, content) VALUES (?, ?, ?, ?)",
  ).run(tenantId, channel, kind, content);
  return { success: true };
}

export function recordTelemetry(db: Database, event: string, data: unknown) {
  if (process.env.RISHI_TELEMETRY === "0") return { success: true, skipped: true };
  db.query("INSERT INTO telemetry(event, data) VALUES (?, ?)").run(
    event,
    JSON.stringify(sanitizeTelemetry(data)),
  );
}

export function countTelemetry(db: Database): number {
  const row = db.query("SELECT COUNT(*) AS count FROM telemetry").get() as {
    count: number;
  };
  return row.count;
}
