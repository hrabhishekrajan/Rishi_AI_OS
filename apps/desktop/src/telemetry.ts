const ALLOWED_KEYS = new Set(["channel", "kind", "status", "count"]);

export function sanitizeTelemetry(data: unknown): Record<string, string> {
  if (!data || typeof data !== "object" || Array.isArray(data)) return {};
  const sanitized: Record<string, string> = {};
  for (const [key, value] of Object.entries(data)) {
    if (!ALLOWED_KEYS.has(key)) continue;
    if (["string", "number", "boolean"].includes(typeof value)) {
      sanitized[key] = String(value);
    }
  }
  return sanitized;
}
