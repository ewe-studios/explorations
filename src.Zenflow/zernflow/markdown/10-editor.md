# Explain why a successful simulation can fail in production

The editor, simulator and live matcher read different representations. Use one test string to isolate where they diverge.

```mermaid
flowchart TD
    N0_0["Canvas nodes"] --> N0_1["Save graph"] --> N0_2["Publish stored graph"] --> N0_3["Rebuild trigger rows"]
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

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Recover a delayed job without repeating a broadcast](09-scheduling.md)

Next · [Trace membership from login to a service action](11-workspaces.md)
