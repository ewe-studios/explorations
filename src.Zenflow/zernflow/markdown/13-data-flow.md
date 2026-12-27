# Compare the two requests and diagnose missing replies

The same customer reply crosses different interfaces. Use the identifiers from the first chapter. These are illustrative requests. The first one mirrors the ZernFlow send. The second one shows the separate version 2 contract.

```mermaid
sequenceDiagram
    participant P as Person
    participant Z as Zernio
    participant W as Webhook
    participant D as Supabase
    participant F as Flow engine
    P->>Z: price on account A7
    Z->>W: message.received E2 with R8 and S6
    W->>D: Find channel and secret then claim E2
    W-->>Z: 200 queued
    W->>D: Resolve K4 and L9 then find trigger
    W->>F: Start flow with A7 and R8
    F->>D: Record session and node
    F->>Z: Send to R8 for A7
    Z-->>F: Result
    F->>D: Record send outcome
```

## Version 1 from the graph

Send the key in the Authorization header. The request uses the Zernio conversation identifier verbatim. Keep the channel account in the body.

```http
POST /api/v1/inbox/conversations/R8/messages HTTP/1.1
Host: zernio.com
Authorization: Bearer EXAMPLE
Content-Type: application/json

{"accountId":"A7","message":"The pass costs $12"}
```


`zernflow/lib/flow-engine/engine.ts:507`

```ts
      const body: Record<string, unknown> = {
        accountId: lateAccountId,
        message: text,
      };
      // Actually send the media to the recipient. Previously the attachment was only
```


`zernflow/lib/flow-engine/engine.ts:532`

```ts
      const response = await zernio.messages.sendInboxMessage({
        path: { conversationId: lateConversationId },
        body: body as Parameters<typeof zernio.messages.sendInboxMessage>[0]["body"],
      });

      // Store outbound message
      await supabase.from("messages").insert({
        conversation_id: context.conversationId,
        direction: "outbound",
```


`zernio-node/src/generated/sdk.gen.ts:10205`

```ts
export const sendInboxMessage = <ThrowOnError extends boolean = false>(options: OptionsLegacyParser<SendInboxMessageData, ThrowOnError>) => {
    return (options?.client ?? client).post<SendInboxMessageResponse, SendInboxMessageError, ThrowOnError>({
        ...options,
        url: '/v1/inbox/conversations/{conversationId}/messages'
    });
};
```

## Version 2 for a separate caller

Use one stable write key for one logical send. The version 2 client declares the key requirement. Keep it distinct from E2, which identifies an incoming event. An event can cause several messages.

```http
POST /v2/messages HTTP/1.1
Host: api.zernio.com
Authorization: Bearer EXAMPLE
Idempotency-Key: 9d0d422e-8bf7-41c4-8f09-e980f48cc40c
Content-Type: application/json

{"conversationId":"R8","message":"The pass costs $12"}
```


`zernio-api/rules/inbox.md:59`

```md
# Reply in a conversation: plain text + quick replies (Meta)
curl -X POST https://api.zernio.com/v2/messages \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Idempotency-Key: $(uuidgen)" \
  -H "Content-Type: application/json" \
  -d '{
    "conversationId": "CONVERSATION_ID",
    "message": "Pick an option",
    "quickReplies": [
      { "title": "Pricing", "payload": "PRICING" },
      { "title": "Support", "payload": "SUPPORT" }
    ]
  }'
```


`zernio-node/src/v2/generated/operations.gen.ts:1097`

```ts
  sendMessage: { method: 'POST', path: '/messages', idempotencyRequired: true },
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
```

## Isolate a missing reply

| Observation | Next check | Reason |
|---|---|---|
| Old threads only | Registration logs and callback host | Import and webhook delivery are independent |
| Duplicate event result | First claim and processing logs | A claim precedes contact creation |
| Conversation updated without a run | Pause flag, subscription keyword, trigger rows | Each can stop dispatch |
| Run started without a node | First trigger and its outgoing edge | Session creation precedes entry validation |
| Node ran without a message | Account, key and remote thread | The sender has early returns |
| Session completed with a failed row | Remote response and thread history | Traversal can continue after a failed send |
| Sequence completed | Each outbound status | Enrollment advancement has separate semantics |

**Key insight** There are several independent records of progress. No single success flag answers whether a customer saw a reply.


```mermaid
flowchart TD
    N0_0["Event identifier"] --> N0_1["Claim record"]
    N1_0["Contact and flow"] --> N1_1["Session and analytics"]
    N2_0["Local conversation"] --> N2_1["Message status"]
    N3_0["Remote thread"] --> N3_1["History"]
```


`zernflow/app/api/webhooks/late/route.ts:183`

```ts
  if (!(await claimWebhookEvent(supabase, eventId))) {
    return NextResponse.json({ ok: true, skipped: true, reason: "duplicate_event" });
  }

  // Ack immediately and process after the response: Zernio aborts deliveries
  // at 5s and retries, so contact upserts + flow execution (Zernio sends, AI
  // nodes) must never run before the 200 goes out.
  after(async () => {
    try {
      await processMessageEvent(supabase, payload, channel);
    } catch (err) {
      console.error("Webhook message processing error:", err);
    }
```


`zernflow/lib/flow-engine/engine.ts:441`

```ts
  const { data: workspace } = await supabase
    .from("workspaces")
    .select("late_api_key_encrypted")
    .eq("id", context.workspaceId)
    .single();

  if (!workspace?.late_api_key_encrypted) return;

  const zernio = createZernioClient(workspace.late_api_key_encrypted);

  // Resolve late_account_id from channel if not in context
```


`zernflow/lib/flow-engine/engine.ts:556`

```ts
      console.error("Failed to send message:", error);
      await supabase.from("messages").insert({
        conversation_id: context.conversationId,
        direction: "outbound",
        text,
        sent_by_flow_id: context.flowId,
        status: "failed",
      });

      await supabase.from("analytics_events").insert({
        workspace_id: context.workspaceId,
        flow_id: context.flowId,
        contact_id: context.contactId,
        event_type: "message_failed",
```


`zernflow/lib/sequence-processor.ts:205`

```ts
    // Store failed message
    await supabase.from("messages").insert({
      conversation_id: conversation.id,
      direction: "outbound",
      text,
      status: "failed",
    });
  }
}
```

## Decide whether a second send is safe

The version 1 contract makes the idempotency header optional. The same key and body can replay a result. A changed body can yield 422. An in-progress request can yield 409. The flow call below passes only path and body. It supplies no explicit stable write key. An inbound event claim cannot replace a write key for a remote send.

`zernio-python/openapi.yaml:1263`

```yaml
    IdempotencyKeyHeader:
      name: Idempotency-Key
      in: header
      required: false
      schema: { type: string, maxLength: 255 }
      description: |
        Optional client-generated unique key (e.g. a UUID) that makes retries safe.

        - Same key + same body: replays the original response.
        - Same key + different body: 422.
        - Key still processing: 409.
```


`zernflow/lib/flow-engine/engine.ts:532`

```ts
      const response = await zernio.messages.sendInboxMessage({
        path: { conversationId: lateConversationId },
        body: body as Parameters<typeof zernio.messages.sendInboxMessage>[0]["body"],
      });
```

## Check each identifier at the receiving boundary

R8 and A7 are shorthand labels. Do not send them as actual account identifiers. The Chat adapter requires 24 hexadecimal characters to recognize a conversation target. The ZernFlow history display also translates a remote outgoing value into a local inbound value under the bundled contract.

For a failed reply, inspect [the history mapping](06-delivery.md) and [the Chat target selection](../../chat-sdk-adapter/markdown/00-overview.md). For a reply during human control, check [the standby flag](04-events.md). For a run attributed to the wrong rule, check [session resumption](05-sessions.md).

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Predict which state each action changes](12-actions.md)

Next · [Local route reference](14-routes.md)
