# Turn a canvas into a rule the matcher can find

Publishing creates two representations. A version preserves the graph for restoration. Active trigger rows give incoming messages a way to find it.

```mermaid
flowchart TD
    N0_0["Saved nodes"] --> N0_1["Increment version"] --> N0_2["Write snapshot"] --> N0_3["Rebuild trigger rows"] --> N0_4["Activate remaining rules"]
```


## Know what the publish response proves

The handler reads one workspace membership for the signed-in user. It checks the flow in that workspace. For version 6 it writes 7 and stores the nodes, edges, viewport and name. These writes are separate. The response spreads the original row and replaces its version. Read back status and triggers before attributing a silent flow to delivery.

`zernflow/app/api/v1/flows/[flowId]/publish/route.ts:18`

```ts
  const { data: membership } = await supabase
    .from("workspace_members")
    .select("workspace_id")
    .eq("user_id", user.id)
    .limit(1)
    .single();

  if (!membership)
    return NextResponse.json({ error: "No workspace" }, { status: 404 });

  // Get current flow
  const { data: flow, error } = await supabase
    .from("flows")
    .select("*")
    .eq("id", flowId)
    .eq("workspace_id", membership.workspace_id)
```


`zernflow/app/api/v1/flows/[flowId]/publish/route.ts:42`

```ts
  // Update flow status to published and increment version
  const newVersion = flow.version + 1;
  await supabase
    .from("flows")
    .update({
      status: "published",
      published_at: new Date().toISOString(),
      version: newVersion,
    })
    .eq("id", flowId);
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


`zernflow/app/api/v1/flows/[flowId]/publish/route.ts:100`

```ts
  return NextResponse.json({ ...flow, version: newVersion });
```


## Preserve the Growth rules

Builder rules have a null channel. The delete filters by flow, null channel and supported type. Channel-specific rules survive. A comment trigger can add a second rule for direct messages. That copy loses the post filter and public reply. An insertion error is logged. The handler still tries to activate remaining rows.

`zernflow/lib/flow-triggers.ts:45`

```ts
      const type = (data.triggerType ?? "keyword") as string;
      if (!isBuilderTriggerType(type)) return [];

      // The trigger panel stores keywords as data.keywords ([{ value, matchType }]);
      // template-seeded nodes store data.config.keywords ([string]). The matcher
      // accepts both shapes, so pass through whichever the node carries.
      const config: Record<string, any> = {};
      if (type === "keyword" || type === "comment_keyword") {
        config.keywords = data.keywords ?? nodeConfig.keywords ?? [];
        if (nodeConfig.matchType) config.matchType = nodeConfig.matchType;
        const postIds = data.postIds ?? nodeConfig.postIds;
        if (Array.isArray(postIds) && postIds.length > 0) config.postIds = postIds;
```


`zernflow/lib/flow-triggers.ts:75`

```ts
      if (type === "comment_keyword" && data.alsoMatchInDms === true && config.keywords?.length) {
        const { postIds: _postIds, replyText: _replyText, ...dmConfig } = config;
        return [row, { ...row, type: "keyword" as TriggerType, config: dmConfig }];
      }
```


`zernflow/app/api/v1/flows/[flowId]/publish/route.ts:82`

```ts
    .delete()
    .eq("flow_id", flowId)
    .is("channel_id", null)
    .in("type", [...BUILDER_TRIGGER_TYPES]);

  if (desiredTriggers.length > 0) {
    const { error: insertError } = await supabase.from("triggers").insert(desiredTriggers);
    if (insertError) {
      console.error("[publish] Failed to sync triggers from flow nodes:", insertError);
    }
  }

  // Activate any remaining triggers for this flow (e.g. comment_keyword managed elsewhere).
```


```mermaid
flowchart TD
    N0_0["Comment keyword price on P5"] --> N0_1["Comment rule scoped to P5"]
    N1_0["Also match in direct messages"] --> N1_1["Keyword rule without post or public reply"]
```


## Trace a restore

Restoration copies graph data back and sets draft status. Publish again to make it eligible. The matcher joins published flows and checks the workspace even for null channels.

**Key insight** Multiple trigger rows can select one flow. The execution entry point still finds the first trigger node in the array. A matching row alone cannot select a different start edge.

`zernflow/app/api/v1/flows/[flowId]/versions/[versionId]/restore/route.ts:39`

```ts
  // Restore: copy nodes/edges/viewport back, set status to draft
  const { error } = await supabase
    .from("flows")
    .update({
      nodes: version.nodes,
      edges: version.edges,
      viewport: version.viewport,
      status: "draft",
      updated_at: new Date().toISOString(),
    })
    .eq("id", flowId)
    .eq("workspace_id", membership.workspace_id);
```


`zernflow/lib/flow-engine/trigger-matcher.ts:34`

```ts
  const { data: triggers } = await supabase
    .from("triggers")
    .select("*, flows!inner(status, workspace_id)")
    .or(`channel_id.eq.${channelId},channel_id.is.null`)
    .eq("is_active", true)
    .eq("flows.status", "published")
    .eq("flows.workspace_id", workspaceId)
    .order("priority", { ascending: false });
```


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

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Connect an account and prove that events can arrive](02-channels.md)

Next · [Decide whether an incoming event can start work](04-events.md)
