# Expose Crisp conversations to a tool client

This Model Context Protocol (MCP) server provides tools over Crisp. It uses Crisp configuration and session identifiers. It runs independently of ZernFlow.

```mermaid
flowchart TD
    N0_0["Tool request"] --> N0_1["Server dispatcher"] --> N0_2["CrispClient"] --> N0_3["Website conversation"]
```

## Trace the boundary

The server reads the identifier, key and website setting. A conversation lookup uses a Crisp session. A Zernio conversation such as R8 has no defined translation here. For a history question check whether the caller requests a page or the helper for all messages.

`crisp-mcp/src/index.ts:40`

```ts
const CRISP_IDENTIFIER = process.env.CRISP_IDENTIFIER;
const CRISP_KEY = process.env.CRISP_KEY;
const CRISP_WEBSITE_ID = process.env.CRISP_WEBSITE_ID;

if (!CRISP_IDENTIFIER || !CRISP_KEY || !CRISP_WEBSITE_ID) {
  console.error(
    "Error: CRISP_IDENTIFIER, CRISP_KEY, and CRISP_WEBSITE_ID environment variables are required",
  );
  process.exit(1);
```


`crisp-mcp/src/crisp-client.ts:483`

```ts
  async getConversation(sessionId: string): Promise<Conversation> {
    return this.request<Conversation>(
      "GET",
      `/website/${this.websiteId}/conversation/${sessionId}`,
    );
  }

  async getMessages(
    sessionId: string,
    timestampBefore?: number,
  ): Promise<Message[]> {
    const path = `/website/${this.websiteId}/conversation/${sessionId}/messages`;
    return this.request<Message[]>(
      "GET",
      path,
      undefined,
      timestampBefore ? { timestamp_before: timestampBefore } : undefined,
    );
  }
```


```mermaid
flowchart TD
    N0_0["One session"] --> N0_1["Message page"]
    N1_0["History helper"] --> N1_1["Collect pages"] --> N1_2["Tool result"]
```

## What to check

**Key insight** An empty first result and a complete history are different observations. Check the selected site, session and paging behavior. The common word conversation supplies no cross-service identity.

`crisp-mcp/src/crisp-client.ts:508`

```ts
  async getAllMessages(
    sessionId: string,
    maxBatches = 10,
    maxAgeHours?: number,
  ): Promise<Message[]> {
    const allMessages: Message[] = [];
    let oldestTimestamp: number | undefined;
    const cutoffTime = maxAgeHours
      ? Date.now() - maxAgeHours * 60 * 60 * 1000
      : undefined;

    for (let batch = 0; batch < maxBatches; batch++) {
      const messages = await this.getMessages(sessionId, oldestTimestamp);
      if (messages.length === 0) break;

      const filtered = cutoffTime
        ? messages.filter((m) => m.timestamp >= cutoffTime)
        : messages;
      allMessages.push(...filtered);

      // If the cutoff filtered anything out, we've walked past the window.
      if (filtered.length < messages.length) break;

      oldestTimestamp = Math.min(...messages.map((m) => m.timestamp));
    }
```


`crisp-mcp/src/index.ts:543`

```ts
function jsonResult(data: unknown): { content: [{ type: "text"; text: string }] } {
  return {
    content: [{ type: "text", text: JSON.stringify(data, null, 2) }],
  };
}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernflow](../../zernflow/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)
