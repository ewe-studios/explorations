---
location: /Volumes/MacSSD/GitSources/src.Zernio/chat-sdk-adapter
repository: git@github.com:zernio-dev/chat-sdk-adapter.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 1e2e7757f141cd2dc397bde1f8cce986100c1919
language: TypeScript
---

# chat-sdk-adapter · Translate a chat thread into a version 2 message

This adapter connects the Chat software development kit (SDK) to Zernio. It supplies the webhook and message methods that a Chat application expects. ZernFlow implements its own receiver.

```mermaid
flowchart TD
    N0_0["Chat application"] --> N0_1["ZernioAdapter"] --> N0_2["ZernioApiClient"] --> N0_3["Version 2 messages"]
```

## Trace the boundary

An incoming request enters handleWebhook. For outbound traffic postMessage accepts a Chat thread and content. The client sends to /messages under the version 2 base. Compare the encoded thread with the conversation identifier used for transport. They serve different interfaces.

`chat-sdk-adapter/src/adapter.ts:132`

```ts
  async handleWebhook(
    request: Request,
    options?: WebhookOptions,
  ): Promise<Response> {
    // Read body as raw text first to preserve exact bytes for signature verification
    const rawBody = await request.text();

    // Verify signature if a webhook secret is configured
    if (!this.config.webhookSecret) {
      this.logger.warn(
        "No webhookSecret configured. Webhook payloads are not being verified. " +
        "Set ZERNIO_WEBHOOK_SECRET to enable HMAC-SHA256 signature verification.",
      );
    }
    if (this.config.webhookSecret) {
      const { signature } = extractWebhookHeaders(request);
      if (!signature || !verifyWebhookSignature(rawBody, signature, this.config.webhookSecret)) {
```


`chat-sdk-adapter/src/adapter.ts:398`

```ts
  async postMessage(
    threadId: string,
    message: AdapterPostableMessage,
  ): Promise<RawMessage<ZernioRawMessage>> {
    const thread = this.decodeThreadId(threadId);
    const { conversationId } = thread;
    const { target, recipientPlatform } = await this.sendTargetOf(thread);

    // Extract card and file content from the message
    const card = extractCard(message);
    const files = extractFiles(message);

    // Build the send body based on message type
    const body: ZernioSendMessageBody = { ...target };

    if (card) {
      // Map card to native Zernio rich message format (buttons, templates, or a
```


```mermaid
flowchart TD
    N0_0["Thread and content"] --> N0_1["Build message"] --> N0_2["Generate write key"] --> N0_3["POST messages"]
```

## What to check

**Key insight** The request helper adds a random Idempotency-Key when requested. Two separate helper calls can generate different keys. A repeated application action can therefore differ from replaying one prepared request. Test duplicate event handling at the caller as well.

`chat-sdk-adapter/src/api-client.ts:27`

```ts
export const DEFAULT_API_BASE_URL = "https://api.zernio.com/v2";
```


`chat-sdk-adapter/src/api-client.ts:120`

```ts
      path: `/accounts/${encodeURIComponent(accountId)}`,
    });
  }

  async sendMessage(body: ZernioSendMessageBody): Promise<ZernioSentMessage> {
    return this.request<ZernioSentMessage>({ method: "POST", path: "/messages", body, idempotent: true });
  }

  async sendInteractive({ conversationId, interactive, replyTo }: {
```


`chat-sdk-adapter/src/api-client.ts:275`

```ts

  private async request<T>({ method, path, body, idempotent }: ApiRequest): Promise<T> {
    const headers: Record<string, string> = {
      Authorization: `Bearer ${this.apiKey}`,
      "User-Agent": USER_AGENT,
    };
    if (body !== undefined) headers["Content-Type"] = "application/json";
    if (idempotent) headers["Idempotency-Key"] = randomUUID();

    let response: Response;
    try {
      response = await fetch(`${this.baseUrl}${path}`, {
        method,
```


## Reading order

- [Translate a chat thread into a version 2 message](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`1e2e7757f141cd2dc397bde1f8cce986100c1919` · TypeScript · MIT License

The source contains 26 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/chat-sdk-adapter`.
