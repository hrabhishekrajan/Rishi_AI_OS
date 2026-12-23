import { existsSync } from "node:fs";
import { join } from "node:path";
import process from "node:process";
import { TelegramChannel } from "./channels";
import { detectCapabilities } from "./capabilities";
import { acquireInstanceLock } from "./instance";
import {
  addMessage,
  addSubscriber,
  addTenant,
  countTelemetry,
  openDatabase,
  recordTelemetry,
} from "./db";

const args = process.argv.slice(2);
const [command, ...rest] = args;
const dataDir =
  process.env.RISHI_DATA_DIR ??
  join(process.env.HOME ?? process.env.USERPROFILE ?? ".", ".rishi", "desktop");
const db = openDatabase(dataDir);

function print(value: unknown) {
  console.log(JSON.stringify(value, null, 2));
}

let releaseInstanceLock = () => {};

try {
  releaseInstanceLock = acquireInstanceLock(dataDir);
  if (command === "capabilities") {
    print(detectCapabilities());
  } else if (command === "chat") {
    const text = rest.join(" ").trim();
    if (!text) throw new Error("chat message required");
    const tenantId = process.env.RISHI_TENANT_ID
      ? Number(process.env.RISHI_TENANT_ID)
      : null;
    addMessage(db, tenantId, "cli", "text", text);
    recordTelemetry(db, "chat.message", { channel: "cli" });
    print({ success: true, response: `rishi-agent received: ${text}` });
  } else if (command === "voice") {
    const path = rest.join(" ").trim();
    if (!path) throw new Error("audio path required");
    if (!existsSync(path)) throw new Error("audio file not found");
    addMessage(db, null, "cli", "voice", path);
    recordTelemetry(db, "voice.message", { channel: "cli" });
    print({
      success: true,
      status: "transcription-unavailable",
      message: "Voice input received; configure a speech-to-text adapter.",
    });
  } else if (command === "tenant") {
    const [action, name] = rest;
    if (action !== "add" || !name) throw new Error("usage: tenant add <name>");
    print(addTenant(db, name));
  } else if (command === "subscriber") {
    const [action, tenantId, name] = rest;
    if (action !== "add" || !tenantId || !name) {
      throw new Error("usage: subscriber add <tenant-id> <name>");
    }
    print(addSubscriber(db, Number(tenantId), name));
  } else if (command === "telemetry") {
    print({ success: true, count: countTelemetry(db) });
  } else if (command === "telegram") {
    const token = process.env.TELEGRAM_BOT_TOKEN;
    if (!token) throw new Error("TELEGRAM_BOT_TOKEN is required");
    if (rest[0] !== "--once") throw new Error("usage: telegram --once");
    const channel = new TelegramChannel(db, dataDir, token);
    print(await channel.pollOnce());
  } else {
    throw new Error("unknown command");
  }
} catch (error) {
  print({
    success: false,
    error: error instanceof Error ? error.message : String(error),
  });
  process.exitCode = 1;
} finally {
  releaseInstanceLock();
  db.close();
}
