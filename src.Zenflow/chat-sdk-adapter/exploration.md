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


## Choose a thread target before sending

Use zernio:A7:507f1f77bcf86cd799439014 as a shape example. Decoding takes the second part as the account. It joins all remaining parts again. The last component here matches the 24-character hexadecimal test. The adapter sends a conversationId.

Substituting the guide's shorthand R8 changes the branch. The adapter looks up the account platform and builds a recipient target. A comment thread also contains a colon and its own prefix. Encoding an incoming comment is a separate step from posting a public comment reply. Do not infer the public comment endpoint from the thread encoding.

Additional files can generate further sends. In the ordinary attachment loop a failure after the first send is caught and skipped. One returned message cannot confirm every attachment.


`chat-sdk-adapter/src/adapter.ts:58`

```ts
const ZERNIO_CONVERSATION_ID = /^[a-f0-9]{24}$/i;
```



`chat-sdk-adapter/src/adapter.ts:226`

```ts
  ): Response {
    const threadId = this.encodeThreadId({
      accountId: payload.account.id,
      conversationId: `comment:${payload.comment.postId}`,
    });
```



`chat-sdk-adapter/src/adapter.ts:312`

```ts
  encodeThreadId(data: ZernioThreadId): string {
    return `${THREAD_PREFIX}:${data.accountId}:${data.conversationId}`;
  }

  /**
   * Decode a thread ID string back to platform data.
   * Validates the prefix and format.
   */
  decodeThreadId(threadId: string): ZernioThreadId {
    const parts = threadId.split(":");
    if (parts.length < 3 || parts[0] !== THREAD_PREFIX) {
      throw new ValidationError(
        "zernio",
        `Invalid Zernio thread ID format: "${threadId}". Expected "zernio:{accountId}:{conversationId}".`,
      );
    }
    return {
      accountId: parts[1],
      // Join remaining parts in case conversationId contains colons (unlikely but safe)
      conversationId: parts.slice(2).join(":"),
    };
  }
```



`chat-sdk-adapter/src/adapter.ts:484`

```ts
  private async sendTargetOf(thread: ZernioThreadId): Promise<{ target: ZernioSendTarget; recipientPlatform?: string }> {
    const { accountId, conversationId } = thread;
    if (ZERNIO_CONVERSATION_ID.test(conversationId)) return { target: { conversationId } };
    const platform = await this.accountPlatformOf(accountId);
    return { target: recipientTargetOf({ platform, accountId, recipient: conversationId }), recipientPlatform: platform };
  }

  private async accountPlatformOf(accountId: string): Promise<string> {
    const known = this.platformsByAccount.get(accountId);
    if (known) return known;
    const { platform } = await this.api.getAccount(accountId);
    this.platformsByAccount.set(accountId, platform);
    return platform;
  }
```



`chat-sdk-adapter/src/adapter.ts:446`

```ts
    const result = await this.api.sendMessage(body);
    const messageId = result.messageId ?? "";
    const sentConversationId = result.conversationId ?? conversationId;

    // Send additional file attachments as separate messages (one per request)
    for (let i = 1; i < files.length; i++) {
      try {
        const uploaded = await this.api.uploadMedia(files[i].data, files[i].mimeType, files[i].filename);
        await this.api.sendMessage({
          ...target,
          attachmentUrl: uploaded.url,
          attachmentType: uploaded.attachmentType,
        });
      } catch {
        // Skip failed uploads for additional attachments
      }
    }
```

## Reading order

- [Translate a chat thread into a version 2 message](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`1e2e7757f141cd2dc397bde1f8cce986100c1919` · TypeScript · MIT License

The source contains 26 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/chat-sdk-adapter`.
