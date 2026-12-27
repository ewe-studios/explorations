# Translate a reply for each platform

The engine converts each message before sending it. The adapter decides which interactive controls survive. The engine adds media from the original message and records the result.

```mermaid
flowchart TD
    N0_0["Rich content"] --> N0_1["Platform adapter"] --> N0_2["Interpolate text"] --> N0_3["Attach original media"] --> N0_4["Send to R8"] --> N0_5["Record outcome"]
```


## Check the controls before blaming transport

Facebook and Instagram share the Meta mapping. WhatsApp converts a carousel to text. A link button or more than three buttons or quick replies selects text formatting. Four choices can therefore arrive without buttons. Telegram maps buttons to an inline keyboard. Quick replies use a reply keyboard. Twitter, Bluesky and Reddit receive text. A typed digit is text unless some caller maps it back.

`zernflow/lib/flow-engine/platform-adapter.ts:70`

```ts
export function adaptMessage(
  content: MessageContent,
  platform: Platform
): AdaptedMessage {
  switch (platform) {
    case "facebook":
    case "instagram":
      return adaptForMeta(content);
    case "whatsapp":
      return adaptForWhatsApp(content);
    case "telegram":
      return adaptForTelegram(content);
    case "twitter":
    case "bluesky":
    case "reddit":
    default:
      return adaptForTextOnly(content);
  }
}
```


`zernflow/lib/flow-engine/platform-adapter.ts:96`

```ts
  // Carousel takes priority: send as generic template
  if (content.carousel?.elements?.length) {
    result.template = {
      type: "generic",
      elements: content.carousel.elements.map((el) => ({
        title: el.title,
        subtitle: el.subtitle,
        imageUrl: el.imageUrl,
        buttons: el.buttons?.map((btn) => ({
          type: btn.type,
          title: btn.title,
          url: btn.url,
          payload: btn.payload,
        })),
      })),
    };
    return result;
  }

  // Pass through buttons and quick replies for the SDK
```


`zernflow/lib/flow-engine/platform-adapter.ts:131`

```ts
function adaptForWhatsApp(content: MessageContent): AdaptedMessage {
  if (content.carousel?.elements?.length) {
    return adaptCarouselToText(
      content.carousel.elements,
      content.text || "",
      content.imageUrl
    );
  }

  const hasLinkButton = content.buttons?.some((btn) => btn.type === "url");
  const overflows =
    (content.buttons?.length ?? 0) > WHATSAPP_MAX_REPLY_BUTTONS ||
    (content.quickReplies?.length ?? 0) > WHATSAPP_MAX_REPLY_BUTTONS;

  return hasLinkButton || overflows
    ? adaptForTextOnly(content)
    : adaptForMeta(content);
}
```


`zernflow/lib/flow-engine/platform-adapter.ts:150`

```ts
function adaptForTelegram(content: MessageContent): AdaptedMessage {
  const text = content.text || "";

  // Carousel: fall back to text with numbered cards
  if (content.carousel?.elements?.length) {
    return adaptCarouselToText(content.carousel.elements, text, content.imageUrl);
  }

  // Convert buttons to inline keyboard format
  if (content.buttons?.length) {
    return {
      text,
      imageUrl: content.imageUrl,
      replyMarkup: {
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
  }

  // Convert quick replies to reply keyboard
  if (content.quickReplies?.length) {
    return {
      text,
      imageUrl: content.imageUrl,
      replyMarkup: {
        type: "reply_keyboard",
        keyboard: content.quickReplies.map((qr) => [{ text: qr.title }]),
        oneTime: true,
      },
    };
  }
```


`zernflow/lib/flow-engine/platform-adapter.ts:193`

```ts
function adaptForTextOnly(content: MessageContent): AdaptedMessage {
  let text = content.text || "";

  // Carousel: fall back to text with numbered cards
  if (content.carousel?.elements?.length) {
    return adaptCarouselToText(content.carousel.elements, text, content.imageUrl);
  }

  // Convert buttons/quick replies to numbered text options
  const options: Array<Button | QuickReply> =
    content.buttons || content.quickReplies || [];
  if (options.length) {
    const optionsList = options
      .map((opt, i) => {
        // Without this the link a URL button carries is dropped entirely.
        const link = "url" in opt && opt.url ? `: ${opt.url}` : "";
        return `${i + 1}. ${opt.title}${link}`;
      })
      .join("\n");
    text = text ? `${text}\n\n${optionsList}` : optionsList;
  }

  return { text, imageUrl: content.imageUrl };
}
```


## Compare a media send with the local record

For a video the engine uses mediaUrl and mediaType. The older imageUrl field supplies an image fallback. The local attachments array and remote attachmentUrl have different shapes. A stored attachment alone cannot prove that the request included it. Multiple messages introduce a 500 millisecond wait on each loop iteration.

`zernflow/lib/flow-engine/engine.ts:491`

```ts
  for (const msg of data.messages) {
    const adapted = adaptMessage(msg, context.platform!);
    const text = interpolateVariables(adapted.text, context.variables || {});

    try {
      // Media (image/video/audio) is platform-agnostic, so read it from the raw
      // message. `mediaUrl` + `mediaType` supersede the legacy image-only `imageUrl`.
      const rawMsg = msg as { mediaUrl?: string; mediaType?: string; imageUrl?: string };
      const mediaUrl = rawMsg.mediaUrl || rawMsg.imageUrl;
      const mediaType = rawMsg.mediaType || (rawMsg.imageUrl ? "image" : undefined);

      const attachments = mediaUrl
        ? [{ type: mediaType || "image", url: mediaUrl }]
        : undefined;
```


`zernflow/lib/flow-engine/engine.ts:507`

```ts
      const body: Record<string, unknown> = {
        accountId: lateAccountId,
        message: text,
      };
      // Actually send the media to the recipient. Previously the attachment was only
      // stored locally and never included in the send body, so flow media never
      // reached the contact.
      if (mediaUrl) {
        body.attachmentUrl = mediaUrl;
        body.attachmentType = mediaType || "image";
      }

      if (adapted.buttons?.length) {
        body.buttons = adapted.buttons;
      }
      if (adapted.quickReplies?.length) {
        body.quickReplies = adapted.quickReplies;
      }
      if (adapted.template) {
        body.template = adapted.template;
      }
      if (adapted.replyMarkup) {
        body.replyMarkup = adapted.replyMarkup;
      }

      const response = await zernio.messages.sendInboxMessage({
        path: { conversationId: lateConversationId },
        body: body as Parameters<typeof zernio.messages.sendInboxMessage>[0]["body"],
```


`zernflow/lib/flow-engine/engine.ts:538`

```ts
      await supabase.from("messages").insert({
        conversation_id: context.conversationId,
        direction: "outbound",
        text,
        attachments: attachments || null,
        sent_by_flow_id: context.flowId,
        sent_by_node_id: null,
        platform_message_id: response.data?.data?.messageId || null,
        status: "sent",
      });

      await supabase.from("analytics_events").insert({
        workspace_id: context.workspaceId,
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
        metadata: { error: error instanceof Error ? error.message : "Unknown error" },
      });
    }

    // Small delay between messages
    if (data.messages.length > 1) {
      await new Promise((resolve) => setTimeout(resolve, 500));
    }
```


```mermaid
flowchart TD
    N0_0["Facebook or Instagram"] --> N0_1["Generic carousel template"]
    N1_0["WhatsApp"] --> N1_1["Button limit and link check"] --> N1_2["Interactive reply or text"]
    N2_0["Telegram"] --> N2_1["Keyboard or text"]
    N3_0["Twitter or Bluesky or Reddit"] --> N3_1["Numbered text"]
```


## Reconcile the history response with the inbox display

Consider a remote history item with id M5, direction outgoing and deliveryStatus failed. The bundled contract uses the platform identifier as id. The webhook calls the same value message.platformMessageId. The history response has no platformMessageId field.

The local history handler uses messages first, then data, then an empty array. It compares direction with outbound. With the example input it produces the following result.

| Field | Version 1 history item | Local history item |
|---|---|---|
| id | M5 | M5 |
| direction | outgoing | inbound |
| platform_message_id | Outside the history schema | null |
| delivery state | deliveryStatus failed | status sent |

The handler sets sent on every mapped item and does not forward deliveryStatus. This follows from the code and contract. It assumes the installed transport passes that payload through unchanged. A local inbox bubble is insufficient evidence of delivery. Compare the raw upstream history, the automation row and the preview separately.


`zernio-python/openapi.yaml:83162`

```yaml
                        id:
                          type: string
                          description: |
                            The platform's own message id: the `wamid` on WhatsApp, the `mid` on Instagram and Facebook Messenger.

                            It is what `metadata.quotedMessageId` points at, the value to pass as `replyTo` on platforms that support quote-replies, and the `{messageId}` segment of the attachment-resolve URL.

                            Webhooks deliver the same value as `message.platformMessageId`; this response has no field by that name.
                        conversationId: { type: string }
                        accountId: { type: string }
                        platform: { type: string }
                        message: { type: [string, "null"] }
                        contentNotRetained: { type: boolean, description: 'True when this team does not retain content, so the content fields of this row are null. Identifiers and metadata stay.' }
                        senderId: { type: string }
                        senderName: { type: [string, "null"] }
                        senderVerifiedType:
                          type: [string, "null"]
                          enum: [blue, government, business, none]
                          description: X verified badge type. Only present for X messages.
                        direction: { type: string, enum: [incoming, outgoing] }
                        createdAt: { type: string, format: date-time }
```



`zernio-python/openapi.yaml:83272`

```yaml
                        deliveryStatus:
                          type: [string, "null"]
                          enum: [sent, delivered, read, played, failed, deleted]
                          description: Lifecycle status for outgoing messages. Not all platforms emit every state (see webhook support matrix).
                        deliveredAt:
                          type: [string, "null"]
```



`zernflow/app/api/v1/messages/route.ts:57`

```ts
    // The Zernio endpoint returns { success, messages: [...] } — NOT { data }.
    const zernioMessages =
      (res.data as { messages?: unknown[] })?.messages ??
      (res.data as { data?: unknown[] })?.data ??
      [];

    // Map Zernio messages to the shape the inbox UI expects
    const messages = zernioMessages.map((m: any) => ({
      id: m.id,
      conversation_id: conversationId,
      direction: m.direction === "outbound" ? "outbound" : "inbound",
      text: m.text ?? m.message ?? null,
      attachments: m.attachments?.length ? m.attachments : null,
      quick_reply_payload: null,
      postback_payload: null,
      callback_data: null,
      platform_message_id: m.platformMessageId ?? null,
      sent_by_flow_id: null,
      sent_by_node_id: null,
      sent_by_user_id: null,
      status: "sent",
      created_at: m.sentAt ?? m.createdAt ?? new Date().toISOString(),
    }));
```

## Read back the result

A manual reply uses the same external account and thread identifiers. It bypasses graph traversal. Compare the history read with the outgoing request for the same pair.

**Key insight** A successful manual reply tests credentials and addressing. It leaves trigger selection and rich content conversion untested.

`zernflow/app/api/v1/messages/route.ts:44`

```ts
  const channel = conversation.channels as { late_account_id: string } | null;
  if (!channel?.late_account_id) {
    return NextResponse.json({ error: "Channel not found" }, { status: 404 });
  }

  // Fetch messages from Zernio API
  try {
    const zernio = createZernioClient(workspace.late_api_key_encrypted);
    const res = await zernio.messages.getInboxConversationMessages({
      path: { conversationId: conversation.late_conversation_id },
      query: { accountId: channel.late_account_id },
    });

    // The Zernio endpoint returns { success, messages: [...] } — NOT { data }.
    const zernioMessages =
```


`zernflow/app/api/v1/messages/route.ts:124`

```ts
  if (!conversation.late_conversation_id) {
    return NextResponse.json(
      { error: "No Zernio conversation ID linked to this conversation" },
      { status: 400 }
    );
  }

  const channel = conversation.channels as { late_account_id: string } | null;
  if (!channel?.late_account_id) {
    return NextResponse.json({ error: "Channel not found or missing Zernio account ID" }, { status: 404 });
  }
```


`zernflow/app/api/v1/messages/route.ts:148`

```ts
    const zernio = createZernioClient(workspace.late_api_key_encrypted);
    const res = await zernio.messages.sendInboxMessage({
      path: { conversationId: conversation.late_conversation_id },
      body: { accountId: channel.late_account_id, message: text },
    });

    const messageId = (res.data as any)?.data?.messageId ?? null;

    // Update conversation's last message info (ZernFlow-specific metadata)
    await supabase
      .from("conversations")
```

## Compare a manual send with an automated one

The manual route accepts L9 and text. It updates the conversation preview. It returns a message-shaped object with status 201. The fallback identifier uses the current time if the remote response lacks a message identifier. A visible bubble can therefore precede a history read. This route does not insert the same local message row as executeSendMessage.

`zernflow/app/api/v1/messages/route.ts:104`

```ts
  const { conversationId, text } = body;

  if (!conversationId || !text) {
    return NextResponse.json(
      { error: "conversationId and text required" },
      { status: 400 }
    );
  }

  // Get conversation with channel info
```


`zernflow/app/api/v1/messages/route.ts:154`

```ts
    const messageId = (res.data as any)?.data?.messageId ?? null;

    // Update conversation's last message info (ZernFlow-specific metadata)
    await supabase
      .from("conversations")
      .update({
        last_message_at: new Date().toISOString(),
        last_message_preview: messagePreview(text),
      })
      .eq("id", conversationId);

    // Return a message-shaped response for the UI's optimistic update
    return NextResponse.json(
      {
        id: messageId ?? `sent-${Date.now()}`,
        conversation_id: conversationId,
        direction: "outbound",
        text,
        attachments: null,
        quick_reply_payload: null,
        postback_payload: null,
        callback_data: null,
        platform_message_id: messageId,
        sent_by_flow_id: null,
        sent_by_node_id: null,
        sent_by_user_id: user.id,
        status: "sent",
        created_at: new Date().toISOString(),
      },
      { status: 201 }
    );
```

## Why typing 2 can miss a button rule

Numbering the buttons changes what the person can send back. The helper parseNumberedResponse trims text and reads a decimal integer. It returns the option payload at index number minus one. A number outside the list returns null. The parser also accepts a numeric prefix such as 2x.

The engine exports this helper. The live webhook never calls it. A literal 2 arrives as text. For a text-only channel, test a keyword rule for 2 separately from a quick reply payload rule.


`zernflow/lib/flow-engine/platform-adapter.ts:252`

```ts
export function parseNumberedResponse(
  text: string,
  options: QuickReply[]
): string | null {
  const num = parseInt(text.trim(), 10);
  if (isNaN(num) || num < 1 || num > options.length) return null;
  return options[num - 1].payload;
}
```



`zernflow/lib/flow-engine/index.ts:1`

```ts
export { executeFlow } from "./engine";
export { matchTrigger } from "./trigger-matcher";
export { adaptMessage, parseNumberedResponse } from "./platform-adapter";
export type * from "./types";
```



`zernflow/lib/flow-engine/trigger-matcher.ts:56`

```ts
  // 2. Check quick_reply triggers
  if (message.quickReplyPayload) {
    const match = triggers.find(
      (t) =>
        t.type === "quick_reply" &&
        (t.config as { payload?: string })?.payload ===
          message.quickReplyPayload
    );
    if (match) return match;
  }

  // 3. Check keyword triggers
  if (message.text) {
    const text = message.text.toLowerCase().trim();

    for (const trigger of triggers.filter((t) => t.type === "keyword")) {
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Follow branches, pauses and recovery](05-sessions.md)

Next · [Start a private conversation from a public comment](07-comments.md)
