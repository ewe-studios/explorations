# Explain why a successful simulation can fail in production

The editor, simulator and live matcher read different representations. Use one test string to isolate where they diverge.

```mermaid
flowchart TD
    N0_0["Canvas nodes"] --> N0_1["Save graph"] --> N0_2["Publish stored graph"] --> N0_3["Rebuild trigger rows"]
```


## Read the saved graph before trusting the preview

Suppose the shop wants to mark a customer as a lead, test their platform and send a price. Three different failures can look like the same missing reply. Inspect the stored JSON in traversal order. Each row below isolates one step so an earlier failure cannot hide a later one.

| Stored value | What happens in the engine | Working comparison |
|---|---|---|
| `type: "action"` with `data.actionType: "addTag"` | Records the visit and skips the tag operation | Use the concrete type and supply the operation below |
| `type: "addTag"` with only a tag name and label | Requests deletion of the contact association | Include `data.action: "add"` |
| Condition edges named `yes` and `no` | Completes without taking either edge | Use `true` and `false` as strings |
| Ordinary inbox send with `data.text` alone | Throws before the client call | Supply `data.messages` as an array of message objects |

These comparisons describe inputs to the runtime. They do not imply the editor supports entering every shape. [Reproduce the cases offline](17-verification.md).

## Why a completed session can skip a tag

The drag payload carries both a generic type and a specific operation. The canvas preserves the generic type and puts the operation inside data. Saving writes the arrays directly. The simulator reads the nested operation and can display “Add tag: lead”.


`zernflow/components/flow-builder/node-palette.tsx:82`

```tsx
      {
        type: "action",
        nodeType: "addTag",
        label: "Add Tag",
        icon: Tag,
        actionType: "addTag",
      },
```



`zernflow/components/flow-builder/node-palette.tsx:149`

```tsx
function onDragStart(event: DragEvent, item: PaletteItem) {
  const data = JSON.stringify({
    type: item.type,
    nodeType: item.nodeType,
    actionType: item.actionType,
  });
  event.dataTransfer.setData("application/reactflow", data);
  event.dataTransfer.effectAllowed = "move";
}
```



`zernflow/components/flow-builder/flow-canvas.tsx:69`

```tsx
    case "aiResponse":
      return { systemPrompt: "", model: "openai/gpt-4o-mini", temperature: 0.7, maxTokens: 500, contextMessages: 10 };
    case "action":
      return { actionType: actionType || "addTag" };
    default:
```



`zernflow/components/flow-builder/flow-canvas.tsx:136`

```tsx
      const { type, nodeType, actionType } = JSON.parse(raw) as {
        type: string;
        nodeType: string;
        actionType?: string;
      };

      const position = screenToFlowPosition({
        x: event.clientX,
        y: event.clientY,
      });

      const newNode: Node = {
        id: getNodeId(),
        type,
        position,
        data: getDefaultData(type, actionType || nodeType),
      };
```



`zernflow/components/flow-builder/flow-canvas.tsx:202`

```tsx
      try {
        const update: Database["public"]["Tables"]["flows"]["Update"] = {
          name: flowName,
          nodes: nodes as unknown as Json,
          edges: edges as unknown as Json,
          updated_at: new Date().toISOString(),
        };
```



`zernflow/lib/flow-engine/simulator.ts:311`

```ts
      case "action": {
        const actionType = (data.actionType as string) || "unknown";
        const tagName = (data.tagName as string) || "";
        const fieldSlug = (data.fieldSlug as string) || "";
        const fieldValue = (data.value as string) || "";
        let detail = actionType;
        if (actionType === "addTag") detail = `Add tag: ${tagName}`;
        else if (actionType === "removeTag") detail = `Remove tag: ${tagName}`;
        else if (actionType === "setCustomField")
          detail = `Set ${fieldSlug} = ${fieldValue}`;
        steps.push({
          nodeId: node.id,
          nodeType: "action",
          nodeLabel: label,
          result: { type: "action", actionType, detail },
```


The engine dispatches on the outer type. The default returns without an operation. Traversal then follows the first outgoing edge or completes at a leaf. A node_executed event proves the visit. Check contact_tags to establish the effect.

This affects all 11 generic palette choices in this checkout. They are abSplit, smartDelay, addTag, removeTag, setCustomField, httpRequest, goToFlow, humanTakeover, subscribe, unsubscribe and enrollSequence. For example, skipping smartDelay lets the next step run immediately.


`zernflow/lib/flow-engine/engine.ts:329`

```ts
async function executeNode(
  supabase: SupabaseClient<Database>,
  node: FlowNode,
  context: FlowExecutionContext,
  sessionId: string
): Promise<string | void> {
  switch (node.type) {
    case "sendMessage":
      return executeSendMessage(supabase, node.data as SendMessageNodeData, context);
    case "condition":
      return executeCondition(supabase, node.data as ConditionNodeData, context);
    case "delay":
      return executeDelay(supabase, node.data as DelayNodeData, sessionId, node.id, context);
    case "addTag":
    case "removeTag":
      return executeTag(supabase, node.data as TagNodeData, context);
    case "setCustomField":
      return executeSetField(supabase, node.data as SetFieldNodeData, context);
    case "httpRequest":
      return executeHttpRequest(node.data as HttpRequestNodeData, context);
    case "goToFlow":
      return executeGoToFlow(supabase, node.data as GoToFlowNodeData, context, sessionId);
    case "humanTakeover":
      return executeHumanTakeover(supabase, context, sessionId);
    case "subscribe":
    case "unsubscribe":
      return executeSubscription(supabase, node.type, context);
    case "commentReply":
      return executeCommentReply(supabase, node.data as CommentReplyNodeData, context);
    case "privateReply":
      return executePrivateReply(supabase, node.data as PrivateReplyNodeData, context);
    case "aiResponse":
      return executeAiResponse(supabase, node.data as AiResponseNodeData, context, sessionId);
    case "abSplit":
      return executeABSplit(node.data as ABSplitNodeData);
    case "smartDelay":
      // Wait for next input
      await supabase
        .from("flow_sessions")
        .update({ waiting_for_input: true, current_node_id: node.id })
        .eq("id", sessionId);
      return "pause";
    case "enrollSequence":
      return executeEnrollSequence(supabase, node.data as EnrollSequenceNodeData, context);
    default:
      return;
  }
}
```


## Why both condition outcomes can stop

Draw the positive edge first and the negative edge second. The canvas retains the handle identifiers supplied by the condition component. For an Instagram contact, test whether the platform equals reddit. The simulator tries the false handle, then an unlabeled edge, then the first edge. With only yes and no it shows the positive branch. The engine finds no matching handle and ends the session. Reversing the edge order changes the fallback in the preview.

The template below uses the strings the engine expects. With those handles the same false result reaches the negative branch.


`zernflow/components/flow-builder/nodes/condition-node.tsx:78`

```tsx
      <Handle
        type="source"
        position={Position.Bottom}
        id="yes"
        style={{ left: "30%" }}
        className="!h-3 !w-3 !border-2 !border-emerald-500 !bg-white"
      />
      <Handle
        type="source"
        position={Position.Bottom}
        id="no"
        style={{ left: "70%" }}
        className="!h-3 !w-3 !border-2 !border-red-500 !bg-white"
      />
```



`zernflow/components/flow-builder/flow-canvas.tsx:108`

```tsx
  const onConnect = useCallback(
    (connection: Connection) => {
      setEdges((eds) =>
        addEdge(
          {
            ...connection,
            animated: true,
            style: { stroke: "var(--border)", strokeWidth: 2 },
          },
          eds
        )
      );
    },
    [setEdges]
```



`zernflow/lib/flow-engine/engine.ts:627`

```ts
  const passed =
    data.logic === "and" ? results.every(Boolean) : results.some(Boolean);

  return passed ? "handle:true" : "handle:false";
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
```



`zernflow/lib/flow-engine/simulator.ts:490`

```ts

    if (shouldPause) break;

    // Find next edge
    let nextEdge: Edge | undefined;
    if (nextHandle) {
      nextEdge = edges.find(
        (e) => e.source === node.id && e.sourceHandle === nextHandle
      );
    }
    if (!nextEdge) {
      nextEdge = edges.find(
        (e) => e.source === node.id && !e.sourceHandle
      );
    }
    if (!nextEdge) {
      // Try any edge from this source (fallback)
      nextEdge = edges.find((e) => e.source === node.id);
    }

    if (!nextEdge) {
```



`zernflow/app/(dashboard)/dashboard/flows/templates/templates-view.tsx:162`

```tsx
      {
        id: "e2",
        source: "condition-1",
        target: "msg-help",
        sourceHandle: "true",
      },
      {
        id: "e3",
        source: "condition-1",
        target: "msg-faq",
        sourceHandle: "false",
      },
```


## Why a template can fail before sending

The template creation request passes its graph to the flows route. That route stores the supplied nodes. Six send nodes across three templates put text directly under data. The preview yields an empty message. With a configured workspace and an existing remote thread, the ordinary send path tries to iterate an absent messages array. The failure happens before the per-message error handler and before any network call.


`zernflow/app/(dashboard)/dashboard/flows/templates/templates-view.tsx:197`

```tsx
        id: "msg-name",
        type: "sendMessage",
        position: { x: 250, y: 120 },
        data: {
          label: "Ask name",
          text: "Great, I'd love to help! What's your name?",
        },
      },
```



`zernflow/app/(dashboard)/dashboard/flows/templates/templates-view.tsx:288`

```tsx
    try {
      const res = await fetch("/api/v1/flows", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          name: template.name,
          description: template.description,
          nodes: template.nodes,
          edges: template.edges,
        }),
      });
```



`zernflow/app/api/v1/flows/route.ts:47`

```ts
  const body = await request.json();

  const { data: flow, error } = await supabase
    .from("flows")
    .insert({
      workspace_id: membership.workspace_id,
      name: body.name || "Untitled Flow",
      description: body.description || null,
      nodes: body.nodes || [],
      edges: body.edges || [],
    })
    .select("id, name, status")
    .single();
```



`zernflow/lib/flow-engine/simulator.ts:198`

```ts

    switch (node.type) {
      case "sendMessage": {
        const messages = (data.messages as Array<{ type?: string; text?: string; imageUrl?: string }>) || [];
        const texts = messages
          .filter((m) => m.text)
          .map((m) => interpolate(m.text!, variables));
        const buttons = (data.buttons as Array<{ title: string }>) || [];
        const quickReplies = (data.quickReplies as Array<{ title: string }>) || [];
        steps.push({
          nodeId: node.id,
          nodeType: "sendMessage",
          nodeLabel: label,
          result: {
            type: "message",
            texts: texts.length > 0 ? texts : ["(empty message)"],
            buttons: buttons.length > 0 ? buttons : undefined,
            quickReplies: quickReplies.length > 0 ? quickReplies : undefined,
          },
```



`zernflow/lib/flow-engine/engine.ts:490`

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
```


For the same step, this data object reached the test client with account A7 and thread R8.

```json
{"messages":[{"text":"The pass costs $12"}]}
```

## Why the template can remove a lead

Test the tag step independently because a preceding send can fail first. This template uses the concrete addTag type and omits action. Both tag types share one handler. It creates or retrieves the workspace tag, then checks action. Only the literal add writes the association. Every other value requests deletion. A tag can therefore exist in the workspace while the contact has lost it.


`zernflow/app/(dashboard)/dashboard/flows/templates/templates-view.tsx:255`

```tsx
        id: "tag-lead",
        type: "addTag",
        position: { x: 250, y: 840 },
        data: {
          label: 'Add "lead" tag',
          tagName: "lead",
        },
      },
```



`zernflow/lib/flow-engine/types.ts:86`

```ts
export interface TagNodeData {
  action: "add" | "remove";
  tagName: string;
}
```



`zernflow/lib/flow-engine/engine.ts:703`

```ts
async function executeTag(
  supabase: SupabaseClient<Database>,
  data: TagNodeData,
  context: FlowExecutionContext
) {
  // Find or create tag
  const { data: tag } = await supabase
    .from("tags")
    .upsert(
      { workspace_id: context.workspaceId, name: data.tagName },
      { onConflict: "workspace_id,name" }
    )
    .select("id")
    .single();

  if (!tag) return;

  if (data.action === "add") {
    await supabase
      .from("contact_tags")
      .upsert({ contact_id: context.contactId, tag_id: tag.id })
      .select();
  } else {
    await supabase
      .from("contact_tags")
      .delete()
      .eq("contact_id", context.contactId)
      .eq("tag_id", tag.id);
  }
}
```

## Try an exact price rule

Set the keyword value to price and the match type to exact. Supply price today. The simulator reduces objects to strings and checks for a substring. It reports a match. The live exact comparison rejects that rule. A default trigger could still run. Empty keywords also pass the simulator test. Check the runtime matcher separately.

`zernflow/lib/flow-engine/simulator.ts:114`

```ts
export function simulateFlow(
  nodes: Node[],
  edges: Edge[],
  config: SimulationConfig
): SimulationResult {
  const steps: SimulationStep[] = [];
  const errors: string[] = [];
  const variables: Record<string, string> = {
    message: config.incomingMessage,
  };

  // 1. Find trigger node
  const triggerNode = nodes.find((n) => n.type === "trigger");
  if (!triggerNode) {
    errors.push("No trigger node found");
    return { steps, errors, completed: false };
  }
```


`zernflow/lib/flow-engine/simulator.ts:136`

```ts
  // older flows / templates may store plain strings. Normalize to strings up front
  // so matching, the result payload, and the error log render real keywords instead
  // of "[object Object]".
  const rawKeywords =
    (triggerData.keywords as Array<string | { value: string }>) || [];
  const keywords = rawKeywords
    .map((k) => (typeof k === "string" ? k : k?.value ?? ""))
    .filter((k) => k.length > 0);
  let triggerMatched = false;

  if (triggerType === "keyword") {
    const msg = config.incomingMessage.toLowerCase();
    triggerMatched =
      keywords.length === 0 ||
      keywords.some((k) => msg.includes(k.toLowerCase()));
  } else if (triggerType === "welcome" || triggerType === "default") {
    triggerMatched = true;
  }
```


`zernflow/lib/flow-engine/trigger-matcher.ts:69`

```ts
    const text = message.text.toLowerCase().trim();

    for (const trigger of triggers.filter((t) => t.type === "keyword")) {
      const config = trigger.config as {
        keywords?: Array<string | { value: string; matchType?: "exact" | "contains" | "startsWith" }>;
        matchType?: "exact" | "contains" | "startsWith";
      };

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


## Look for two writes

The editor writes the name, nodes and edges directly. Its publish callback awaits saveFlow and then makes a separate request. A reported save error sets the error display and returns normally. The caller can proceed to publish the previous graph. Inspect saved nodes alongside the version snapshot.

`zernflow/components/flow-builder/flow-canvas.tsx:194`

```tsx
  const saveFlow = useCallback(
    async (status?: FlowStatus) => {
      if (status === "published") {
        setPublishing(true);
      } else {
        setSaving(true);
      }

      try {
        const update: Database["public"]["Tables"]["flows"]["Update"] = {
          name: flowName,
          nodes: nodes as unknown as Json,
          edges: edges as unknown as Json,
          updated_at: new Date().toISOString(),
        };

        if (status) {
```


`zernflow/components/flow-builder/flow-canvas.tsx:217`

```tsx
        const { error } = await supabase
          .from("flows")
          .update(update)
          .eq("id", flow.id);

        if (error) {
          console.error("Failed to save flow:", error);
          setSaveError("Failed to save");
          setTimeout(() => setSaveError(null), 3000);
          return;
        }

        setSaveError(null);
        setLastSaved(new Date());
```


`zernflow/components/flow-builder/flow-canvas.tsx:261`

```tsx
  const handlePublish = useCallback(async () => {
    setPublishing(true);
    try {
      // First save the current state
      await saveFlow();
      // Then call the publish API which increments version and saves snapshot
      const res = await fetch(`/api/v1/flows/${flow.id}/publish`, {
        method: "POST",
      });
      if (!res.ok) {
        console.error("Failed to publish flow");
        setSaveError("Failed to publish");
        setTimeout(() => setSaveError(null), 3000);
        return;
      }
      setSaveError(null);
```


`zernflow/app/api/v1/flows/[flowId]/publish/route.ts:54`

```ts
  await supabase.from("flow_versions").insert({
    flow_id: flowId,
    version: newVersion,
    nodes: flow.nodes,
    edges: flow.edges,
    viewport: flow.viewport,
    name: flow.name,
    published_by: user.id,
  });
```


```mermaid
flowchart TD
    N0_0["Simulator"] --> N0_1["Extract words"] --> N0_2["Substring test"]
    N1_0["Live matcher"] --> N1_1["Read active rule"] --> N1_2["Apply exact or prefix or substring"]
```


## Check a live edit

A regular save supplies no status. A published row can keep that status while its graph changes. The trigger rows still reflect the last publication. Deleting a node also removes connected edges in the canvas. A paused run may reference that removed node.

**Key insight** The simulator can confirm the graph on screen while a real sender reaches another graph. Compare the canvas, flows, flow_versions and triggers for the same flow identifier.

`zernflow/components/flow-builder/flow-canvas.tsx:185`

```tsx
  const deleteNode = useCallback(
    (nodeId: string) => {
      setNodes((nds) => nds.filter((n) => n.id !== nodeId));
      setEdges((eds) => eds.filter((e) => e.source !== nodeId && e.target !== nodeId));
      setSelectedNodeId(null);
    },
    [setNodes, setEdges]
  );
```


`zernflow/components/flow-builder/flow-canvas.tsx:209`

```tsx

        if (status) {
          update.status = status;
          if (status === "published") {
            update.published_at = new Date().toISOString();
          }
        }

        const { error } = await supabase
          .from("flows")
          .update(update)
```


`zernflow/lib/flow-engine/engine.ts:55`

```ts
  // Load flow
  const { data: flow } = await supabase
    .from("flows")
    .select("*")
    .eq("id", context.flowId)
    .eq("status", "published")
    .single();

  if (!flow) return;

  const nodes = flow.nodes as unknown as FlowNode[];
  const edges = flow.edges as unknown as FlowEdge[];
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
```

## Read simulator output without treating it as a delivery log

SimulationStepResult distinguishes a selected branch, a preview message, a skipped model and a local error. The result also reports completion separately from individual steps. The display utilities have a narrower role. platformLabel can format an unsupported platform string. The cn helper merges style classes. Neither makes an account eligible for sync.


`zernflow/lib/flow-engine/simulator.ts:11`

```ts
export interface SimulationStep {
  nodeId: string;
  nodeType: string;
  nodeLabel: string;
  result: SimulationStepResult;
}

export type SimulationStepResult =
  | {
      type: "trigger";
      matched: boolean;
      triggerType: string;
      keywords?: string[];
    }
  | {
      type: "message";
      texts: string[];
      buttons?: { title: string }[];
      quickReplies?: { title: string }[];
    }
  | { type: "condition"; conditions: string[]; result: boolean; path: string }
  | { type: "delay"; duration: number; unit: string }
  | { type: "action"; actionType: string; detail: string }
  | { type: "ai_response"; mode: "skipped" | "generated"; text?: string }
  | { type: "split"; selectedPath: string; weight: number }
  | { type: "smart_delay" }
  | { type: "human_takeover" }
  | { type: "go_to_flow"; flowId: string }
  | { type: "enroll_sequence"; sequenceId: string }
  | { type: "comment_reply"; text: string }
  | { type: "private_reply"; text: string }
  | { type: "subscribe" | "unsubscribe" }
  | { type: "http_request"; method: string; url: string }
  | { type: "error"; message: string }
  | { type: "flow_end" };

export interface SimulationConfig {
  incomingMessage: string;
  mockContact?: {
    tags?: string[];
    customFields?: Record<string, string>;
    isSubscribed?: boolean;
  };
}

export interface SimulationResult {
  steps: SimulationStep[];
  errors: string[];
  completed: boolean;
```



`zernflow/lib/platforms.ts:34`

```ts
export function platformLabel(platform: string): string {
  return isSupportedPlatform(platform)
    ? PLATFORM_LABELS[platform]
    : platform.charAt(0).toUpperCase() + platform.slice(1);
}
```



`zernflow/lib/utils.ts:1`

```ts
import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Recover a delayed job without repeating a broadcast](09-scheduling.md)

Next · [Trace membership from login to a service action](11-workspaces.md)
