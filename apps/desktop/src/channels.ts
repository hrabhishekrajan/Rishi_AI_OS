import type { Database } from "bun:sqlite";
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { addMessage, recordTelemetry } from "./db";

type TelegramMessage = {
  chat: { id: number };
  text?: string;
  voice?: { file_id: string };
};

type TelegramUpdate = { message?: TelegramMessage };

type TelegramResponse<T> = {
  ok: boolean;
  result: T;
};

export class TelegramChannel {
  constructor(
    private db: Database,
    private dataDir: string,
    private token: string,
  ) {}

  private endpoint(method: string): string {
    return `https://api.telegram.org/bot${this.token}/${method}`;
  }

  async pollOnce() {
    const response = await fetch(this.endpoint("getUpdates"), { method: "POST" });
    const payload = (await response.json()) as TelegramResponse<TelegramUpdate[]>;
    if (!response.ok || !payload.ok) {
      throw new Error(`Telegram getUpdates failed: ${response.status}`);
    }
    let received = 0;
    let replied = 0;
    for (const update of payload.result) {
      const message = update.message;
      if (!message || (!message.text && !message.voice)) continue;
      received += 1;
      const kind = message.voice ? "voice" : "text";
      const content = message.voice
        ? await this.downloadVoice(message.voice.file_id)
        : (message.text ?? "");
      addMessage(this.db, null, "telegram", kind, content);
      recordTelemetry(this.db, "telegram.message", { kind });
      const reply =
        kind === "voice"
          ? "Voice received. Transcription runtime is not configured."
          : `rishi-agent received: ${content}`;
      await this.sendMessage(message.chat.id, reply);
      replied += 1;
    }
    return { success: true, received, replied };
  }

  private async downloadVoice(fileId: string): Promise<string> {
    const fileResponse = await fetch(this.endpoint("getFile"), {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ file_id: fileId }),
    });
    const filePayload = (await fileResponse.json()) as TelegramResponse<{
      file_path?: string;
    }>;
    if (!fileResponse.ok || !filePayload.ok || !filePayload.result.file_path) {
      throw new Error("Telegram getFile failed");
    }
    const download = await fetch(
      `https://api.telegram.org/file/bot${this.token}/${filePayload.result.file_path}`,
    );
    if (!download.ok) {
      throw new Error(`Telegram file download failed: ${download.status}`);
    }
    const bytes = new Uint8Array(await download.arrayBuffer());
    if (bytes.byteLength > 10 * 1024 * 1024) {
      throw new Error("voice file exceeds 10 MB limit");
    }
    mkdirSync(this.dataDir, { recursive: true });
    const safeId = fileId.replace(/[^a-zA-Z0-9_-]/g, "_");
    const target = join(this.dataDir, `voice-${safeId}.ogg`);
    writeFileSync(target, bytes);
    return target;
  }

  private async sendMessage(chatId: number, text: string) {
    const response = await fetch(this.endpoint("sendMessage"), {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ chat_id: chatId, text }),
    });
    if (!response.ok) {
      throw new Error(`Telegram sendMessage failed: ${response.status}`);
    }
  }
}
