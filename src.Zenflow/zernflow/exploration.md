---
location: /Volumes/MacSSD/GitSources/src.Zernio/zernflow
repository: git@github.com:zernio-dev/zernflow.git
explored_at: 2026-12-26T15:56:32+00:00
revision: e33ed4699b90b788fbebd8be38df437feebe2935
language: TypeScript and React
---

# zernflow · Follow one reply through ZernFlow

**New to automation?** [Start with the practical course](markdown/18-start.md).

ZernFlow runs a conversation as a graph of actions. Zernio provides the connected social accounts and delivers messages. Supabase stores the workspace, graph and progress. A workspace groups a team's settings and data. A channel links that workspace to one Zernio account.

Take a shop that replies to `price` with `The pass costs $12`. Use the following invented identifiers throughout this guide. They show which system can interpret each value.

```mermaid
flowchart TD
    N0_0["Shop publishes price rule"] --> N0_1["Supabase stores graph and triggers"] --> N0_2["Next.js runs matching graph"] --> N0_3["Zernio sends reply"]
```


The example assumes a send node with `data.messages` containing `{"text":"The pass costs $12"}`. The bundled templates use a different shape. [Check the saved graph](markdown/10-editor.md) before testing a template.

## Prepare the rule

In workspace W1, enter the key issued by Zernio. Sync maps account A7 to channel C3. The editor saves a trigger node and a sendMessage node. An edge is a directed link. It tells the engine which action to run next. Publishing derives a searchable row for the keyword. The graph holds the actions. The trigger row selects the graph. Publishing enables the rule. A separate pause flag on each conversation can block automation.

`zernflow/app/api/v1/flows/[flowId]/publish/route.ts:72`

```ts
  // are reconciled together on every republish.
  const flowNodes = Array.isArray(flow.nodes) ? (flow.nodes as Array<Record<string, unknown>>) : [];
  const desiredTriggers = buildDesiredTriggers(flowNodes, flowId);
```


`zernflow/lib/flow-triggers.ts:64`

```ts
      const row: DesiredTrigger = {
        flow_id: flowId,
        channel_id: null,
        type: type as TriggerType,
        config,
        is_active: true,
        priority: typeof nodeConfig.priority === "number" ? nodeConfig.priority : 0,
      };
```


`zernflow/app/api/v1/channels/sync/route.ts:105`

```ts
          late_account_id: account._id,
          username: account.username || null,
          display_name: account.displayName || account.username || null,
          profile_picture: profilePic,
```


## Receive event E2

A webhook is a request from Zernio to the app. It carries the account, sender, conversation and message. The route finds channel C3 from A7. E2 identifies this event for duplicate checks. The handler can return success before it creates contact K4 or updates L9. The queued response means the server scheduled more work. Other successful responses can mean the server skipped an event. After acceptance, the handler uses C3 and sender S6 to find K4. It stores R8 in conversations.late_conversation_id on L9. When automation is enabled, a keyword match supplies the flow identifier.

`zernflow/app/api/webhooks/late/route.ts:147`

```ts
  // Look up channel by late_account_id
  const { data: channel } = await supabase
    .from("channels")
    .select("*")
    .eq("late_account_id", account.id)
    .eq("is_active", true)
    .single();

  if (!channel) {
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


`zernflow/app/api/webhooks/late/route.ts:292`

```ts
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
            channelId: channel.id,
            contactId,
            conversationId: conversation.id,
            workspaceId: channel.workspace_id,
            incomingMessage,
            lateConversationId: conv.id,
            lateAccountId: account.id,
```


```mermaid
flowchart TD
    N0_0["Account A7"] --> N0_1["Channel C3 plus sender S6"] --> N0_2["Contact K4 and local conversation L9"]
    N1_0["Zernio thread R8"] --> N1_1["Stored as late_conversation_id"] --> N1_2["Path for reply"]
```


## Send to R8

A session is one run of the selected flow for K4 on C3. Traversal means following the links between actions. Check analytics_events for flow_started and node_executed to see whether E2 led to a run. Correlate by contact, flow and time. The session insert has no event identifier.

The engine follows the first edge and formats the text. The Zernio application programming interface (API) takes R8 in the path and A7 in the body. L9 stays in Supabase. Look for an outbound message and its status there. In the local messages table, sent means the call succeeded. A failed row records a failed attempt. Neither establishes that the customer read the message. Open the inbox for L9 to fetch history from Zernio.

**Key insight** A completed session records the end of traversal. A failed send can also reach that end. Check the message outcome before counting successful replies.

`zernflow/lib/flow-engine/engine.ts:117`

```ts
  // Find the trigger node (entry point)
  const triggerNode = nodes.find((n) => n.type === "trigger");
  if (!triggerNode) return;

  // Get the first connected node
  const firstEdge = edges.find((e) => e.source === triggerNode.id);
  if (!firstEdge) return;

  const startNode = nodes.find((n) => n.id === firstEdge.target);
  if (!startNode) return;
```


`zernflow/lib/flow-engine/engine.ts:507`

```ts
      const body: Record<string, unknown> = {
        accountId: lateAccountId,
        message: text,
      };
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
        text,
        attachments: attachments || null,
        sent_by_flow_id: context.flowId,
        sent_by_node_id: null,
        platform_message_id: response.data?.data?.messageId || null,
        status: "sent",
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
```


`zernflow/lib/inbox-sync.ts:63`

```ts
}): Promise<{ contactId: string; existed: boolean } | null> {
  const { data: existingContactChannel } = await supabase
    .from("contact_channels")
    .select("contact_id")
    .eq("channel_id", channel.id)
    .eq("platform_sender_id", senderId)
    .single();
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
```


`zernflow/lib/flow-engine/engine.ts:93`

```ts
  // Create session
  const { data: session } = await supabase
    .from("flow_sessions")
    .insert({
      contact_id: context.contactId,
      flow_id: context.flowId,
      channel_id: context.channelId,
      status: "active",
      variables: context.variables || {},
    })
    .select("id")
    .single();

  if (!session) return;

  // Track flow_started
  await supabase.from("analytics_events").insert({
    workspace_id: context.workspaceId,
    flow_id: context.flowId,
    contact_id: context.contactId,
    event_type: "flow_started",
    metadata: { triggerId: context.triggerId },
```


`zernflow/app/api/v1/messages/route.ts:51`

```ts
    const zernio = createZernioClient(workspace.late_api_key_encrypted);
    const res = await zernio.messages.getInboxConversationMessages({
      path: { conversationId: conversation.late_conversation_id },
      query: { accountId: channel.late_account_id },
    });

    // The Zernio endpoint returns { success, messages: [...] } — NOT { data }.
    const zernioMessages =
```


## Hands-on course

- [Learn ZernFlow from your first reply to a working inbox](markdown/18-start.md)
- [1 · Open a practice shop](markdown/19-setup.md)
- [2 · Make PRICE answer once](markdown/20-first-reply.md)
- [3 · Turn a single reply into a useful menu](markdown/21-menu.md)
- [4 · Turn a public comment into a private answer](markdown/22-growth.md)
- [5 · Work the inbox as a team](markdown/23-people.md)
- [6 · Choose a delay, a sequence or a broadcast](markdown/24-follow-up.md)
- [7 · Design decisions, waiting and reusable steps](markdown/25-branches.md)
- [8 · Connect live data, an AI model and the messaging API](markdown/26-integrations.md)
- [9 · Operate the shop and recover from mistakes](markdown/27-operations.md)
- [10 · Design your own service](markdown/28-playbook.md)
- [11 · Turn a product into a TikTok video and an ad draft](markdown/29-tiktok-ads.md)

## Engineering reference

- [Follow one reply through ZernFlow](markdown/00-overview.md)
- [Separate browser actions, service work and remote calls](markdown/01-architecture.md)
- [Connect an account and prove that events can arrive](markdown/02-channels.md)
- [Turn a canvas into a rule the matcher can find](markdown/03-publishing.md)
- [Decide whether an incoming event can start work](markdown/04-events.md)
- [Follow branches, pauses and recovery](markdown/05-sessions.md)
- [Translate a reply for each platform](markdown/06-delivery.md)
- [Start a private conversation from a public comment](markdown/07-comments.md)
- [Use a service response in the next node](markdown/08-outputs.md)
- [Recover a delayed job without repeating a broadcast](markdown/09-scheduling.md)
- [Explain why a successful simulation can fail in production](markdown/10-editor.md)
- [Trace membership from login to a service action](markdown/11-workspaces.md)
- [Predict which state each action changes](markdown/12-actions.md)
- [Compare the two requests and diagnose missing replies](markdown/13-data-flow.md)
- [Local route reference](markdown/14-routes.md)
- [Read the flow data model](markdown/15-types.md)
- [Read the database in migration order](markdown/16-storage.md)
- [Plan a test without contacting customers](markdown/17-verification.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`e33ed4699b90b788fbebd8be38df437feebe2935` · TypeScript and React · MIT License

The source contains 162 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/zernflow`.
