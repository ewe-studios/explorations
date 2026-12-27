# Decide whether an incoming event can start work

The webhook first classifies the event. Only a subset of successful responses mean the handler scheduled work. Even those responses precede the business outcome.

```mermaid
flowchart TD
    N0_0["Raw body"] --> N0_1["Parse event"] --> N0_2["Message or comment"] --> N0_3["Channel lookup"] --> N0_4["Check configured secret"] --> N0_5["Claim identifier"] --> N0_6["Respond"] --> N0_7["Deferred work"]
```


## Separate ignored events from rejected requests

Invalid JSON syntax returns 400. The handler casts the parsed object without validating its shape. A missing message on a message.received event can reach the outer 500 handler. The direction check skips the literal value `outbound`. Unrelated event names get a successful skip. Another connected sender can also trigger a loop guard. An unknown channel returns 404. With a secret, the route checks a keyed message authentication code over the original body. A mismatch returns 401. It prefers the workspace secret and accepts a legacy channel fallback. With neither value the conditional check is skipped. Verify secret provisioning explicitly.

`zernflow/app/api/webhooks/late/route.ts:113`

```ts
async function handleWebhook(request: NextRequest) {
  const body = await request.text();
  const signature = request.headers.get("x-late-signature");
  const headerEventId = request.headers.get("x-late-event-id");

  let parsed: { event?: string; id?: string };
  try {
    parsed = JSON.parse(body);
  } catch {
    return NextResponse.json({ error: "Invalid JSON" }, { status: 400 });
  }

  const eventId = parsed.id || headerEventId;

  if (parsed.event === "comment.received") {
    return handleCommentWebhook(parsed as CommentWebhookPayload, body, signature, eventId);
```


`zernflow/app/api/webhooks/late/route.ts:140`

```ts
  // Ignore outbound messages (sent by the bot itself) to prevent loops
  if (msg.direction === "outbound") {
    return NextResponse.json({ ok: true, skipped: true });
  }

  const supabase = await createServiceClient();

  // Look up channel by late_account_id
  const { data: channel } = await supabase
    .from("channels")
    .select("*")
    .eq("late_account_id", account.id)
    .eq("is_active", true)
    .single();

  if (!channel) {
```


`zernflow/app/api/webhooks/late/route.ts:162`

```ts
  if (msg.sender.username) {
    const { data: senderChannel } = await supabase
      .from("channels")
      .select("id")
      .eq("workspace_id", channel.workspace_id)
      .eq("username", msg.sender.username)
      .eq("is_active", true)
      .maybeSingle();

    if (senderChannel) {
      return NextResponse.json({ ok: true, skipped: true, reason: "sender_is_own_account" });
    }
```


`zernflow/lib/zernio-webhook.ts:148`

```ts
  const expected = createHmac("sha256", secret).update(body).digest("hex");
  const sigBuf = Buffer.from(signature);
  const expBuf = Buffer.from(expected);
  if (sigBuf.length !== expBuf.length) return false;
  return timingSafeEqual(sigBuf, expBuf);
}
```


`zernflow/app/api/webhooks/late/route.ts:178`

```ts
  const secret = await resolveWebhookSecret(supabase, channel);
  if (secret && !verifyWebhookSignature(secret, body, signature)) {
    return NextResponse.json({ error: "Invalid signature" }, { status: 401 });
  }

  if (!(await claimWebhookEvent(supabase, eventId))) {
    return NextResponse.json({ ok: true, skipped: true, reason: "duplicate_event" });
  }
```


## Check direction and control before diagnosing the trigger

The bundled version 1 contract uses `incoming` and `outgoing`. The ZernFlow handler tests `outbound`, the word used in local message rows. The Chat adapter instead requires `incoming`. These conditions differ. A normal message.sent event already stops at the event filter. This mismatch alone does not prove that replies loop.

A stronger counterexample uses a valid incoming event. Suppose S6 sends price while another app controls R8. The contract marks the message with `metadata.standby`. Its instructions say to skip automation. The route copies selected metadata fields and checks the local conversation pause flag. It never checks standby. A matching rule on an unpaused conversation can therefore run during handover.

| Input after channel lookup | Local effect if other checks pass |
|---|---|
| Incoming price, local pause true | Update the conversation and bypass automation |
| Incoming price, standby true, local pause false | Still eligible for a trigger |
| Body identifier missing, only X-Zernio-Event-Id present | The route looks for x-late-event-id and can process without a claim |
| Body identifier present | Use that value even if the legacy header differs |

The contract requires the body identifier. The missing-identifier case describes recovery from an incomplete request. It is outside the declared payload.


`zernio-python/openapi.yaml:13805`

```yaml
    WebhookPayloadMessage:
      type: object
      description: Webhook payload for message received events
      required: [id, event, message, conversation, account, timestamp]
      properties:
        id:
          type: string
          description: 'Stable webhook event ID: the dedupe key, also sent as the X-Zernio-Event-Id header and identical on every retry and redelivery. It identifies the event only, never an account or other resource.'
        profiles: { $ref: '#/components/schemas/WebhookProfiles' }
        test:
          type: boolean
          description: 'Always true when present: only a sample sent by POST /v1/webhooks/test with an event carries it. Real deliveries never do.'
        truncated:
```



`zernio-python/openapi.yaml:13838`

```yaml
              description: Platform's message ID
            direction:
              type: string
              enum: [incoming, outgoing]
            text:
```



`zernio-python/openapi.yaml:33714`

```yaml
  message.received:
    post:
      operationId: onMessageReceived
      summary: Message received event
      description: |
        A new message arrived in the inbox; `message.text`, `message.attachments[]` and `message.sender` describe it.

        ### Standby

        While another app owns the conversation it carries `metadata.standby: true`. Zernio runs no workflow or keyword automation on it. A bot must skip standby messages, or on WhatsApp it takes the conversation from the agent.
```



`chat-sdk-adapter/src/adapter.ts:194`

```ts
    // Skip outgoing messages to prevent infinite loops (bot's own replies echoed back)
    if (payload.message.direction !== "incoming") {
      return new Response("OK", { status: 200 });
    }

    const threadId = this.encodeThreadId({
      accountId: payload.account.id,
      conversationId: payload.message.conversationId,
    });
```



`zernflow/app/api/webhooks/late/route.ts:80`

```ts
export async function POST(request: NextRequest) {
  try {
    return await handleWebhook(request);
  } catch (err) {
    console.error("Webhook handler error:", err);
    return NextResponse.json(
      { error: err instanceof Error ? err.message : "Internal server error" },
      { status: 500 }
    );
  }
}
```



`zernflow/app/api/webhooks/late/route.ts:269`

```ts
  // ── Flow engine ───────────────────────────────────────────────────────────

  if (!conversation.is_automation_paused) {
    const incomingMessage = {
      text: msg.text || undefined,
      postbackPayload: metadata?.postbackPayload || undefined,
      quickReplyPayload: metadata?.quickReplyPayload || undefined,
      callbackData: metadata?.callbackData || undefined,
      sender: {
        id: msg.sender.id,
        name: msg.sender.name,
        username: msg.sender.username || undefined,
      },
    };
```

## Compare the webhook versions before changing a client

The local Zernio guide keeps message and comment deliveries on version 1. Its documented header is X-Zernio-Signature. ZernFlow reads x-late-signature. The Chat adapter tries both names. Header names ignore capitalization. The words Zernio and Late still name different headers.

For a configured secret and an active inbound channel, a request with only X-Zernio-Signature can therefore fail the ZernFlow check with 401. This is a conditional compatibility finding. The source cannot tell us which headers a live deployment sends. Confirm the header names in a controlled delivery without logging secrets or message bodies.

The version 2 webhook format signs an identifier, timestamp and body. Its registration response also treats the secret differently. The current registration helper compares the returned secret with the stored value. A change to the send operation does not automatically migrate the receiver.


`zernio-api/rules/webhooks.md:7`

```md
| `GET` | `/v2/webhooks` | List webhooks (cursor, at most 50 per team) |
| `POST` | `/v2/webhooks` | Create a webhook; the answer carries its signing `secret`, once (`Idempotency-Key` required) |
| `GET` | `/v2/webhooks/{webhookId}` | Get a webhook (no secret: `hasSecret`) |
| `PATCH` | `/v2/webhooks/{webhookId}` | Update it (`isActive: true` turns an auto-disabled webhook back on) |
```


`zernio-api/rules/webhooks.md:72`

```md
**Still on v1:** account events (`account.connected`, `account.disconnected`), message, comment, review, call, phone number, WhatsApp and the other v1 events are delivered only to v1 webhooks (`/v1/webhooks/settings` on `https://zernio.com/api/v1`, v1 payload, `X-Zernio-Signature`). Existing v1 webhooks keep their v1 payloads; nothing is converted. A messaging integration keeps its v1 webhook.
```


`zernio-api/rules/webhooks.md:110`

```md
v2 webhooks are signed with [Standard Webhooks](https://www.standardwebhooks.com) headers: `webhook-id`, `webhook-timestamp` and `webhook-signature` (`v1,` plus the base64 HMAC-SHA256 of `{webhook-id}.{webhook-timestamp}.{raw body}`). The key is the base64 part of the secret after `whsec_`.
```


`chat-sdk-adapter/src/webhook.ts:48`

```ts
export function extractWebhookHeaders(request: Request): {
  signature: string | null;
  event: string | null;
} {
  return {
    signature:
      request.headers.get("x-zernio-signature") ??
      request.headers.get("x-late-signature"),
    event:
      request.headers.get("x-zernio-event") ??
      request.headers.get("x-late-event"),
  };
```


`zernflow/app/api/webhooks/late/route.ts:113`

```ts
async function handleWebhook(request: NextRequest) {
  const body = await request.text();
  const signature = request.headers.get("x-late-signature");
  const headerEventId = request.headers.get("x-late-event-id");
```


`zernflow/lib/zernio-webhook.ts:97`

```ts
  // after the webhook was first registered) never reaches Zernio and every
  // delivery fails signature verification from then on.
  const secretOk = (mine.secret || "") === opts.secret;
  if (mine.url !== url || !eventsOk || !secretOk) {
    await zernio.webhooks.updateWebhookSettings({
      body: { _id: mine._id!, name: WEBHOOK_NAME, url, secret: opts.secret, events: opts.events },
    });
    return { action: "updated" };
  }
```

## Follow the claim for E2

The body identifier takes precedence over the header. A duplicate insert returns database code 23505 and suppresses a second attempt. Missing identifiers and other insert errors allow processing. The jobs route removes records older than 48 hours.

**Key insight** The claim precedes deferred processing. If contact creation then fails, another E2 can be skipped. A claim proves receipt only. Check contact_channels, conversations and analytics_events in that order.

`zernflow/app/api/webhooks/late/route.ts:98`

```ts
async function claimWebhookEvent(
  supabase: Awaited<ReturnType<typeof createServiceClient>>,
  eventId: string | null | undefined
): Promise<boolean> {
  if (!eventId) return true;
  const { error } = await supabase
    .from("webhook_events")
    .insert({ event_id: eventId });
  if (!error) return true;
  if (error.code === "23505") return false;
  // Table missing / transient DB error: fail open so deliveries keep working.
  console.error("webhook_events claim failed:", error);
  return true;
}
```


`zernflow/app/api/webhooks/late/route.ts:187`

```ts
  // Ack immediately and process after the response: Zernio aborts deliveries
  // at 5s and retries, so contact upserts + flow execution (Zernio sends, AI
  // nodes) must never run before the 200 goes out.
  after(async () => {
    try {
      await processMessageEvent(supabase, payload, channel);
    } catch (err) {
      console.error("Webhook message processing error:", err);
    }
  });

  return NextResponse.json({ ok: true, queued: true });
```


`zernflow/app/api/cron/jobs/route.ts:49`

```ts
  // Prune the webhook idempotency ledger; ids only matter for Zernio's retry
  // window (hours), so anything older than 48h is dead weight.
  await supabase
    .from("webhook_events")
    .delete()
    .lt("received_at", new Date(Date.now() - 48 * 60 * 60 * 1000).toISOString());
```


`zernflow/app/api/webhooks/late/route.ts:235`

```ts
    .from("conversations")
    .upsert(
      {
        workspace_id: channel.workspace_id,
        channel_id: channel.id,
        contact_id: contactId,
        platform: channel.platform,
        late_conversation_id: conv.id,
        status: "open",
        last_message_at: new Date().toISOString(),
        last_message_preview: preview,
        unread_count: 1,
      },
      { onConflict: "channel_id,contact_id" }
    )
    .select("id, is_automation_paused")
    .single();
```


```mermaid
flowchart TD
    N0_0["Global subscription action"] --> N0_1["Update contact and stop"]
    N1_0["Other text"] --> N1_1["Postback then quick reply"] --> N1_2["Keyword then welcome"] --> N1_3["Default or no match"]
```


## Predict which trigger wins

If L9 is paused, the message updates the inbox without starting automation. A configured global unsubscribe keyword changes the contact first. Other messages go to the matcher. Within each category it visits higher priorities first. A matching keyword beats welcome even for a new sender. For `price today`, exact `price` fails and a prefix rule succeeds. Without an explicit match type the keyword uses containment. The webhook supplies first-contact status from the contact lookup.

`zernflow/app/api/webhooks/late/route.ts:287`

```ts
      contactId,
      msg.text || undefined
    );

    if (!handled) {
      const trigger = await matchTrigger(supabase, {
        channelId: channel.id,
        workspaceId: channel.workspace_id,
        conversationId: conversation.id,
        message: incomingMessage,
        isFirstMessage: !contact.existed,
      });
      if (trigger) {
        try {
          await executeFlow(supabase, {
            triggerId: trigger.id,
            flowId: trigger.flow_id,
```


`zernflow/app/api/webhooks/late/route.ts:409`

```ts
  const normalizedText = text.toLowerCase().trim();

  for (const kw of keywords) {
    if (normalizedText === kw.keyword.toLowerCase()) {
      if (kw.action === "unsubscribe") {
        await supabase
          .from("contacts")
          .update({ is_subscribed: false })
          .eq("id", contactId);
        return true;
      }
      if (kw.action === "subscribe") {
        await supabase
          .from("contacts")
          .update({ is_subscribed: true })
          .eq("id", contactId);
        return true;
      }
      return false;
    }
```


`zernflow/lib/flow-engine/trigger-matcher.ts:45`

```ts
  // Priority order: postback > quick_reply > keyword > welcome > default
  // 1. Check postback triggers
  if (message.postbackPayload) {
    const match = triggers.find(
      (t) =>
        t.type === "postback" &&
        (t.config as { payload?: string })?.payload === message.postbackPayload
    );
    if (match) return match;
  }

  // 2. Check quick_reply triggers
  if (message.quickReplyPayload) {
    const match = triggers.find(
      (t) =>
        t.type === "quick_reply" &&
        (t.config as { payload?: string })?.payload ===
          message.quickReplyPayload
    );
    if (match) return match;
```


`zernflow/lib/flow-engine/trigger-matcher.ts:77`

```ts
      if (!config.keywords) continue;

      for (const kw of config.keywords) {
        // Support both formats: plain string or { value, matchType } object
        const keyword = (typeof kw === "string" ? kw : kw.value).toLowerCase();
        const matchType =
          (typeof kw === "object" && kw.matchType) || config.matchType || "contains";

        if (matchType === "exact" && text === keyword) return trigger;
        if (matchType === "contains" && text.includes(keyword)) return trigger;
        if (matchType === "startsWith" && text.startsWith(keyword))
          return trigger;
      }
    }
```


`zernflow/lib/flow-engine/trigger-matcher.ts:93`

```ts
  // 4. Check welcome trigger (first inbound message for this contact on this channel)
  let firstMessage = isFirstMessage;
  if (firstMessage === undefined) {
    const { count } = await supabase
      .from("messages")
      .select("*", { count: "exact", head: true })
      .eq("conversation_id", conversationId)
      .eq("direction", "inbound");
    firstMessage = count === 1;
  }

  if (firstMessage) {
    const welcomeTrigger = triggers.find((t) => t.type === "welcome");
    if (welcomeTrigger) return welcomeTrigger;
  }

  // 5. Default trigger
  const defaultTrigger = triggers.find((t) => t.type === "default");
```

## Check the Telegram payload

The adapter emits callbackData for an inline button. The webhook copies that value into the incoming message. The matcher tests postbackPayload and quickReplyPayload. It has no separate callbackData match here. Check which fields the provider populated before assuming the callback will select a rule.

`zernflow/lib/flow-engine/platform-adapter.ts:164`

```ts
        type: "inline_keyboard",
        keyboard: content.buttons.map((btn) => [
          {
            text: btn.title,
            ...(btn.type === "url"
              ? { url: btn.url }
              : { callbackData: btn.payload }),
          },
        ]),
      },
    };
```


`zernflow/app/api/webhooks/late/route.ts:272`

```ts
    const incomingMessage = {
      text: msg.text || undefined,
      postbackPayload: metadata?.postbackPayload || undefined,
      quickReplyPayload: metadata?.quickReplyPayload || undefined,
      callbackData: metadata?.callbackData || undefined,
      sender: {
        id: msg.sender.id,
        name: msg.sender.name,
        username: msg.sender.username || undefined,
```


`zernflow/lib/flow-engine/trigger-matcher.ts:47`

```ts
  if (message.postbackPayload) {
    const match = triggers.find(
      (t) =>
        t.type === "postback" &&
        (t.config as { payload?: string })?.payload === message.postbackPayload
    );
    if (match) return match;
  }

  // 2. Check quick_reply triggers
  if (message.quickReplyPayload) {
    const match = triggers.find(
      (t) =>
        t.type === "quick_reply" &&
        (t.config as { payload?: string })?.payload ===
          message.quickReplyPayload
    );
    if (match) return match;
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Turn a canvas into a rule the matcher can find](03-publishing.md)

Next · [Follow branches, pauses and recovery](05-sessions.md)
