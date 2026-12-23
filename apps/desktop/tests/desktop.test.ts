import { expect, test } from "bun:test";
import { mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { detectCapabilities } from "../src/capabilities";
import {
  addMessage,
  addSubscriber,
  addTenant,
  countTelemetry,
  openDatabase,
  recordTelemetry,
} from "../src/db";

test("database supports tenants, subscribers, messages, and telemetry", () => {
  const directory = mkdtempSync(join(tmpdir(), "rishi-desktop-"));
  const db = openDatabase(directory);
  try {
    const tenant = addTenant(db, "Acme");
    const subscriber = addSubscriber(db, tenant.id, "user");
    addMessage(db, tenant.id, "cli", "text", "hello");
    recordTelemetry(db, "test.event", {});
    expect(subscriber.tenant_id).toBe(tenant.id);
    expect(countTelemetry(db)).toBe(1);
  } finally {
    db.close();
    rmSync(directory, { recursive: true, force: true });
  }
});

test("capabilities include bun sqlite and wasm with native sidecar requirements", () => {
  const capabilities = detectCapabilities();
  expect(capabilities.bunSqlite).toBeTrue();
  expect(capabilities.wasm).toBeTrue();
  expect(capabilities.onnxRuntime).toBe("sidecar-required");
  expect(capabilities.openvino).toBe("sidecar-required");
});
