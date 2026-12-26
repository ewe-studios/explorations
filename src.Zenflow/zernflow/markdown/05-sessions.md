# Follow branches, pauses and recovery

A flow session records one run. Its current node tells the worker where to continue. Its variables carry values between actions. Its status describes execution progress.

```mermaid
flowchart TD
    N0_0["Enter node"] --> N0_1["Record position and analytic event"] --> N0_2["Run action"] --> N0_3["Save selected outputs"] --> N0_4["Choose one edge"] --> N0_5["Enter target"]
```


## Separate session status from the reason for a pause

The two waiting states in this diagram are logical states. Both keep status active in storage. A time wait sets waiting_until. An input wait sets waiting_for_input. A takeover completes the session while pausing the conversation.

```mermaid
stateDiagram-v2
    [*] --> Running
    Running --> WaitingForTime: delay
    WaitingForTime --> Running: due job
    Running --> WaitingForInput: smartDelay
    WaitingForInput --> Running: dispatch reaches executeFlow
    WaitingForInput --> Cancelled: saved node missing
    WaitingForTime --> Cancelled: saved node missing
    Running --> Completed: last edge or takeover
    Running --> Cancelled: model failure
    Completed --> [*]
    Cancelled --> [*]
```

## Resolve a branch

A condition can inspect platform, subscription, a tag, a variable or a custom field. With `and` logic every comparison must pass. The result selects a source handle, the label on an outgoing edge. For a true test the engine searches for the label `true`. A split draws a random number against cumulative weights and returns a path name. Repeated visits can choose different paths.

`zernflow/lib/flow-engine/engine.ts:598`

```ts
    if (condition.field === "platform") {
      fieldValue = context.platform;
    } else if (condition.field === "is_subscribed") {
      fieldValue = String(contact.is_subscribed);
    } else if (condition.field.startsWith("tag:")) {
      const tagName = condition.field.replace("tag:", "");
      const hasTags = Array.isArray(contact.contact_tags);
      const hasTag = hasTags && (contact.contact_tags as Array<{ tags: { name: string } | null }>).some(
        (ct) => ct.tags?.name === tagName
      );
      fieldValue = String(hasTag);
    } else if (condition.field.startsWith("variable:")) {
      const varName = condition.field.replace("variable:", "");
      fieldValue = context.variables?.[varName];
    } else {
```


`zernflow/lib/flow-engine/engine.ts:627`

```ts
  const passed =
    data.logic === "and" ? results.every(Boolean) : results.some(Boolean);

  return passed ? "handle:true" : "handle:false";
}

function evaluateCondition(
  actual: string | undefined,
  operator: string,
  expected: string
): boolean {
  switch (operator) {
    case "equals":
      return actual === expected;
    case "not_equals":
      return actual !== expected;
    case "contains":
      return actual?.includes(expected) || false;
    case "exists":
      return actual !== undefined && actual !== null && actual !== "";
    case "gt":
      return Number(actual) > Number(expected);
    case "lt":
      return Number(actual) < Number(expected);
```


`zernflow/lib/flow-engine/engine.ts:844`

```ts
function executeABSplit(data: ABSplitNodeData): string {
  const totalWeight = data.paths.reduce((sum, p) => sum + p.weight, 0);
  const random = Math.random() * totalWeight;

  let cumulative = 0;
  for (let i = 0; i < data.paths.length; i++) {
    cumulative += data.paths[i].weight;
    if (random <= cumulative) {
      return `handle:${data.paths[i].name}`;
    }
  }

  return `handle:${data.paths[0].name}`;
}
```


`zernflow/lib/flow-engine/engine.ts:303`

```ts

  if (result && typeof result === "string" && result.startsWith("handle:")) {
    // Condition/split nodes specify which handle to follow
    const handle = result.replace("handle:", "");
    nextEdge = edges.find(
      (e) => e.source === node.id && e.sourceHandle === handle
    );
  } else {
    nextEdge = edges.find((e) => e.source === node.id);
  }

  if (!nextEdge) {
    await completeSession(supabase, sessionId);
    return;
  }

  const nextNode = nodes.find((n) => n.id === nextEdge!.target);
  if (!nextNode) {
    await completeSession(supabase, sessionId);
    return;
  }

  // Continue to next node
```


## Distinguish input from time

A smart delay sets the input flag. The webhook still needs a trigger match to enter executeFlow. A matching event checks for an active input wait by contact and channel before starting the selected flow. An ordinary delay schedules a resume job and writes a time. It leaves the session active. A reply can refresh the message variable. A clock resume with empty text preserves it.

`zernflow/lib/flow-engine/engine.ts:41`

```ts
  // Check for active session waiting for input
  const { data: activeSession } = await supabase
    .from("flow_sessions")
    .select("*")
    .eq("contact_id", context.contactId)
    .eq("channel_id", context.channelId)
    .eq("status", "active")
    .eq("waiting_for_input", true)
    .single();

  if (activeSession) {
    return resumeSession(supabase, activeSession, context);
  }
```


`zernflow/lib/flow-engine/engine.ts:364`

```ts
    case "smartDelay":
      // Wait for next input
      await supabase
        .from("flow_sessions")
        .update({ waiting_for_input: true, current_node_id: node.id })
        .eq("id", sessionId);
      return "pause";
```


`zernflow/lib/flow-engine/engine.ts:673`

```ts
  // Schedule a job to resume the flow
  await supabase.from("scheduled_jobs").insert({
    type: "resume_flow",
    payload: {
      sessionId,
      nodeId,
      flowId: context.flowId,
      channelId: context.channelId,
      contactId: context.contactId,
      conversationId: context.conversationId,
      workspaceId: context.workspaceId,
      lateConversationId: context.lateConversationId || null,
      lateAccountId: context.lateAccountId || null,
      variables: context.variables || {},
    },
    run_at: runAt,
  });

  // Update session to waiting
  await supabase
    .from("flow_sessions")
    .update({
      waiting_until: runAt,
      current_node_id: nodeId,
    })
    .eq("id", sessionId);
```


`zernflow/lib/flow-engine/engine.ts:194`

```ts
  context.variables = (session.variables as Record<string, string>) || {};

  // The resume is driven by a fresh reply; make {{message}} reflect it.
  if (context.incomingMessage.text) {
    context.variables.message = context.incomingMessage.text;
  }

  // Update session
  await supabase
    .from("flow_sessions")
    .update({ waiting_for_input: false, waiting_until: null })
    .eq("id", session.id);

  // Continue from current node
  const currentNode = nodes.find((n) => n.id === session.current_node_id);
  if (!currentNode) {
    // The flow was edited and the paused-on node removed; the session can
```


```mermaid
flowchart TD
    N0_0["Input wait"] --> N0_1["Matching event"] --> N0_2["Resume after saved node"]
    N1_0["Timed wait"] --> N1_1["Due job"] --> N1_2["Resume after saved node"]
    N2_0["Human takeover"] --> N2_1["Pause conversation"] --> N2_2["Complete session"]
```


## Inspect the stop condition

A missing initial trigger or edge can return after session creation. During traversal a missing next edge or target completes the run. The depth guard stops at 50. A missing saved node on resume cancels the session. A temporary database error when loading the flow raises FlowLoadError for recovery.

**Key insight** Resume reloads the current graph. A version snapshot does not pin the running session. Removing a wait node can invalidate existing runs.

`zernflow/lib/flow-engine/engine.ts:131`

```ts
const MAX_TRAVERSAL_DEPTH = 50;

// Thrown before resumeSession advances current_node_id, so callers may retry
// without cancelling the session.
```


`zernflow/lib/flow-engine/engine.ts:265`

```ts
) {
  if (depth >= MAX_TRAVERSAL_DEPTH) {
    console.error(`Flow traversal exceeded max depth (${MAX_TRAVERSAL_DEPTH}), stopping. Flow: ${context.flowId}`);
    await completeSession(supabase, sessionId);
    return;
  }
  // Update current node
  await supabase
    .from("flow_sessions")
    .update({ current_node_id: node.id })
```


`zernflow/lib/flow-engine/engine.ts:143`

```ts
    .from("flows")
    .select("*")
    .eq("id", session.flow_id)
    .single();

  if (!flow) {
    // postgrest-js swallows transient failures into { data: null, error }, it
    // does not throw. Only PGRST116 (zero rows) means the flow row is genuinely
    // gone; anything else is a transient DB/network blip, so throw and let the
    // caller recover (cron retry with backoff, or the contact's next message on
    // the webhook path) instead of permanently cancelling the session.
    if (flowError && flowError.code !== "PGRST116") {
      throw new FlowLoadError(
        `flow ${session.flow_id} could not be loaded: ${flowError.message}`
      );
    }
    await cancelUnresumableSession(
      supabase,
      session.id,
      `flow ${session.flow_id} no longer exists`
    );
    return;
```


`zernflow/lib/flow-engine/engine.ts:208`

```ts
  const currentNode = nodes.find((n) => n.id === session.current_node_id);
  if (!currentNode) {
    // The flow was edited and the paused-on node removed; the session can
    // never advance, so settle it instead of leaving it active forever.
    await cancelUnresumableSession(
      supabase,
      session.id,
      `node ${session.current_node_id} no longer exists in flow ${session.flow_id}`
    );
    return;
  }

  // Get next node after the current one
```


`zernflow/lib/flow-engine/engine.ts:987`

```ts
  // Only an active session can complete: a concurrent cancel (e.g. the cron's
  // stranded-session settle) must not be overwritten to completed. Zero rows
  // matched also skips the flow_completed analytics event below.
  const { data: session } = await supabase
    .from("flow_sessions")
    .update({ status: "completed" })
    .eq("id", sessionId)
    .eq("status", "active")
    .select("flow_id, contact_id, channel_id")
    .single();

  if (session) {
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Decide whether an incoming event can start work](04-events.md)

Next · [Translate a reply for each platform](06-delivery.md)
