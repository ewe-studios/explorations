# Start a private conversation from a public comment

A comment provides a post and a comment identifier. The first private response can use that pair before a remote conversation exists.

```mermaid
flowchart TD
    N0_0["Comment C8 on post P5"] --> N0_1["Reject own comment"] --> N0_2["Check event identifier"] --> N0_3["Check channel and comment"] --> N0_4["Match rule"]
```


## Apply both duplicate checks

A second event identifier can describe the same comment. The processor checks the channel and platform comment in comment_logs. A prior row stops it. The lookup precedes action and logging. Simultaneous requests can both pass that read. The event ledger and the comment log answer different questions.

`zernflow/app/api/webhooks/late/route.ts:341`

```ts
  // Prevent loops: our own comments (e.g. the configured public reply) also
  // arrive as comment.received and must never re-trigger a flow.
  if (
    payload.comment.author?.username &&
    payload.comment.author.username === channel.username
  ) {
    return NextResponse.json({ ok: true, skipped: true, reason: "own_comment" });
  }

  const secret = await resolveWebhookSecret(supabase, channel);
  if (secret && !verifyWebhookSignature(secret, rawBody, signature)) {
    return NextResponse.json({ error: "Invalid signature" }, { status: 401 });
  }

  if (!(await claimWebhookEvent(supabase, eventId))) {
    return NextResponse.json({ ok: true, skipped: true, reason: "duplicate_event" });
  }
```


`zernflow/lib/comment-processor.ts:98`

```ts
  const { data: alreadyLogged } = await supabase
    .from("comment_logs")
    .select("id")
    .eq("channel_id", channel.id)
    .eq("platform_comment_id", comment.id)
    .maybeSingle();

  if (alreadyLogged) return { matched: false, skipped: "already_processed" };

  const triggers = await getActiveCommentTriggers(supabase, {
    channelId: channel.id,
    workspaceId: channel.workspace_id,
  });
  const matchedTrigger = matchCommentTrigger(triggers, comment);
```


`zernflow/lib/comment-processor.ts:302`

```ts
  await supabase.from("comment_logs").upsert(
    {
      channel_id: channel.id,
      workspace_id: channel.workspace_id,
      post_id: comment.postId,
      platform_comment_id: comment.id,
      author_id: comment.author.id || null,
      author_name: comment.author.name || null,
      author_username: comment.author.username || null,
      comment_text: comment.text,
      matched_trigger_id: triggerId,
      dm_sent: dmSent,
      reply_sent: replySent,
      ...(error ? { error } : {}),
    },
```


## Keep post scope and reply scope distinct

For keyword price limited to P5, the same text on P6 fails before keyword comparison. The comment matcher reads each keyword object's value. The direct message matcher also handles plain strings. Check the saved shape when a template works only in direct messages. A configured public reply uses the post path and comment identifier in the body.

`zernflow/lib/comment-processor.ts:35`

```ts
): Trigger | null {
  const text = comment.text.toLowerCase().trim();
  if (!text) return null;

  for (const trigger of triggers) {
    const config = trigger.config as unknown as CommentKeywordConfig;
    if (!config.keywords?.length) continue;
    if (config.postIds?.length && !config.postIds.includes(comment.postId)) continue;

    for (const kw of config.keywords) {
      const keyword = kw.value.toLowerCase();
      const matchType = kw.matchType || "contains";
      if (matchType === "exact" && text === keyword) return trigger;
      if (matchType === "contains" && text.includes(keyword)) return trigger;
      if (matchType === "startsWith" && text.startsWith(keyword)) return trigger;
    }
  }
```


`zernflow/lib/comment-processor.ts:60`

```ts
  // Null channel_id means workspace-wide, NOT global — pin to the channel's
  // workspace so one tenant's triggers never run on another tenant's channels.
  const { data: triggers } = await supabase
    .from("triggers")
    .select("*, flows!inner(status, workspace_id)")
    .eq("type", "comment_keyword")
    .or(`channel_id.eq.${channelId},channel_id.is.null`)
    .eq("is_active", true)
    .eq("flows.status", "published")
    .eq("flows.workspace_id", workspaceId)
    .order("priority", { ascending: false });

  return (triggers as Trigger[] | null) ?? [];
```


`zernflow/lib/comment-processor.ts:172`

```ts
      const { data: workspace } = await supabase
        .from("workspaces")
        .select("late_api_key_encrypted")
        .eq("id", channel.workspace_id)
        .single();

      if (workspace?.late_api_key_encrypted) {
        try {
          const zernio = createZernioClient(workspace.late_api_key_encrypted);
          await zernio.comments.replyToInboxPost({
            path: { postId: comment.postId },
            body: {
              accountId: channel.late_account_id,
              message: config.replyText,
              commentId: comment.id,
            },
          });
          replySent = true;
        } catch (err) {
```


`zernflow/lib/comment-processor.ts:217`

```ts
    if (conversation) {
      try {
        await executeFlow(supabase, {
          triggerId: matchedTrigger.id,
          flowId: matchedTrigger.flow_id,
          channelId: channel.id,
          contactId,
          conversationId: conversation.id,
          workspaceId: channel.workspace_id,
          lateAccountId: channel.late_account_id,
          incomingMessage: {
            text: comment.text,
            sender: {
              id: senderId,
              name: comment.author.name,
              username: comment.author.username,
            },
          },
          variables: {
            comment_id: comment.id,
            comment_text: comment.text,
            commenter_name: senderName,
            post_id: comment.postId,
          },
        });
        dmSent = true;
```


```mermaid
flowchart TD
    N0_0["Optional public text"] --> N0_1["Reply under P5"]
    N1_0["Graph receives P5 and C8"] --> N1_1["Private reply endpoint"] --> N1_2["Local result"]
```


## Choose the first private send

The processor seeds comment_id and post_id. A privateReply node uses both in the path. A regular send without a remote thread can also use the first-message helper when the comment context is present. The helper handles the first message separately.

**Key insight** Returning from executeFlow can set the processor's dmSent flag even after a contained send failure. Verify the outbound row and remote thread.

`zernflow/lib/flow-engine/engine.ts:471`

```ts
      .from("conversations")
      .select("late_conversation_id")
      .eq("id", context.conversationId)
      .single();

    if (!conversation?.late_conversation_id) {
      // Comment-triggered flows have no DM conversation yet. Instagram allows
      // exactly one private reply per comment, so deliver the first message via
      // the private-reply endpoint instead of silently dropping the whole node
      // (users build comment flows with plain Send Message nodes, not Private Reply).
      if (context.variables?.comment_id && context.variables?.post_id && lateAccountId) {
        await sendFirstMessageAsPrivateReply(supabase, zernio, data, context, lateAccountId);
        return;
      }
      console.error("No late_conversation_id found for conversation:", context.conversationId);
      return;
    }
```


`zernflow/lib/flow-engine/engine.ts:378`

```ts
async function sendFirstMessageAsPrivateReply(
  supabase: SupabaseClient<Database>,
  zernio: ReturnType<typeof createZernioClient>,
  data: SendMessageNodeData,
  context: FlowExecutionContext,
  lateAccountId: string
) {
  const first = data.messages[0];
  if (!first) return;

  const text = interpolateVariables(
    adaptMessage(first, context.platform ?? "instagram").text,
    context.variables || {}
  );

  try {
    await zernio.comments.sendPrivateReplyToComment({
      path: {
        postId: String(context.variables!.post_id),
        commentId: String(context.variables!.comment_id),
      },
      body: { accountId: lateAccountId, message: text },
    });
```


`zernflow/lib/flow-engine/engine.ts:950`

```ts
    return;
  }

  const text = interpolateVariables(data.text, context.variables || {});

  try {
    await zernio.comments.sendPrivateReplyToComment({
      path: { postId, commentId },
      body: { accountId: lateAccountId, message: text },
    });

    await supabase.from("messages").insert({
      conversation_id: context.conversationId,
      direction: "outbound",
      text,
      attachments: data.imageUrl
        ? [{ type: "image", url: data.imageUrl }]
        : null,
      sent_by_flow_id: context.flowId,
      status: "sent",
    });
  } catch (error) {
    console.error("Failed to send private reply:", error);
    await supabase.from("messages").insert({
      conversation_id: context.conversationId,
      direction: "outbound",
      text,
      sent_by_flow_id: context.flowId,
```


`zernflow/lib/comment-processor.ts:236`

```ts
            comment_id: comment.id,
            comment_text: comment.text,
            commenter_name: senderName,
            post_id: comment.postId,
          },
        });
        dmSent = true;
      } catch (err) {
        console.error("Failed to execute comment flow:", err);
      }
    }

    await supabase.from("analytics_events").insert({
```

## Account for a native post

If the post originated outside Zernio, postId can be null. The webhook then passes platformPostId to the processor. Check the identifier in a post-specific rule against the actual fallback value.

`zernflow/app/api/webhooks/late/route.ts:363`

```ts
    try {
      await processComment({
        supabase,
        channel,
        comment: {
          id: payload.comment.id,
          // Native posts (not published through Zernio) have a null postId; fall
          // back to the platform post id so flows still run. Zernio's private-reply
          // endpoint only needs the comment id, so the placeholder is harmless.
          postId: payload.comment.postId || payload.comment.platformPostId,
          text: payload.comment.text,
          author: payload.comment.author,
        },
      });
    } catch (err) {
      console.error("Webhook comment processing error:", err);
```

## Check who wrote the comment

The contract can supply author.isOwnAccount. The route instead compares a nonempty author username with the channel username. Missing usernames defeat that particular comparison. Check both fields before concluding that every self-reply gets filtered.

IncomingComment carries an identifier, post, text and author. CommentForMatching keeps only the post and text. ProcessCommentResult distinguishes a previous log entry from a match with an error. A nonmatch also writes a log. Replaying that comment after adding a keyword can therefore produce already_processed.


`zernio-python/openapi.yaml:12177`

```yaml
                isOwnAccount:
                  type: boolean
                  description: |
                    True when this comment was authored by the connected account itself. Absent means not evaluated, never "not the account".

                    - Instagram and Facebook realtime webhooks: populated (Meta re-delivers the account's own replies as comments events).
                    - TikTok: TikTok's own owner flag when Zernio can read the new comment back on arrival (the same read fills username, name and picture).
```



`zernflow/app/api/webhooks/late/route.ts:341`

```ts
  // Prevent loops: our own comments (e.g. the configured public reply) also
  // arrive as comment.received and must never re-trigger a flow.
  if (
    payload.comment.author?.username &&
    payload.comment.author.username === channel.username
  ) {
    return NextResponse.json({ ok: true, skipped: true, reason: "own_comment" });
```



`zernflow/lib/comment-processor.ts:9`

```ts
export interface IncomingComment {
  id: string;
  postId: string;
  text: string;
  author: { id?: string; name?: string; username?: string };
}

export type CommentForMatching = Pick<IncomingComment, "postId"> & { text: string };
```



`zernflow/lib/comment-processor.ts:75`

```ts
export interface ProcessCommentResult {
  matched: boolean;
  skipped?: "already_processed";
  triggerId?: string;
  error?: string;
}
```



`zernflow/lib/comment-processor.ts:111`

```ts
  const matchedTrigger = matchCommentTrigger(triggers, comment);

  if (!matchedTrigger) {
    await logComment({ supabase, channel, comment, triggerId: null });
    return { matched: false };
  }
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Translate a reply for each platform](06-delivery.md)

Next · [Use a service response in the next node](08-outputs.md)
