# Predict which state each action changes

A node can change the current run, a durable contact record or the entire conversation. The difference determines what the next incoming message sees.

The diagram assumes a recognized node type. A saved `action` node bypasses the operation even when its preview looks correct. [Compare the editor and engine](10-editor.md).

```mermaid
flowchart TD
    N0_0["Tag action"] --> N0_1["Workspace tag"] --> N0_2["Contact association"]
    N1_0["Custom field"] --> N1_1["Definition"] --> N1_2["Stored contact value"]
    N2_0["Subscription"] --> N2_1["Contact flag"]
```


## Compare contact data with run variables

For a returning customer, add a tag when the next run must see it. A tag action locates or creates the tag and changes the association. A custom field needs a definition before storing the value. An unknown field can leave no value. Subscription writes the contact flag. A broadcast audience query uses that flag.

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


`zernflow/lib/flow-engine/engine.ts:734`

```ts
async function executeSetField(
  supabase: SupabaseClient<Database>,
  data: SetFieldNodeData,
  context: FlowExecutionContext
) {
  // Find field definition
  const { data: fieldDef } = await supabase
    .from("custom_field_definitions")
    .select("id")
    .eq("workspace_id", context.workspaceId)
    .eq("slug", data.fieldSlug)
    .single();

  if (!fieldDef) return;

  const value = interpolateVariables(data.value, context.variables || {});

  await supabase.from("contact_custom_fields").upsert(
    {
      contact_id: context.contactId,
      field_id: fieldDef.id,
      value,
    },
    { onConflict: "contact_id,field_id" }
  );
```


`zernflow/lib/flow-engine/engine.ts:833`

```ts
async function executeSubscription(
  supabase: SupabaseClient<Database>,
  action: string,
  context: FlowExecutionContext
) {
  await supabase
    .from("contacts")
    .update({ is_subscribed: action === "subscribe" })
    .eq("id", context.contactId);
}
```


`zernflow/app/api/v1/broadcasts/[broadcastId]/send/route.ts:196`

```ts
  if (!filter || !filter.groups?.length) {
    const { data } = await supabase
      .from("contacts")
      .select("id")
      .eq("workspace_id", workspaceId)
      .eq("is_subscribed", true)
      .limit(10000);
    return (data ?? []).map((c) => c.id);
  }

  // Start with all subscribed contacts
  const { data: allContacts } = await supabase
    .from("contacts")
    .select("id")
    .eq("workspace_id", workspaceId)
    .eq("is_subscribed", true)
    .limit(10000);
```


## Hand off or stop

A goToFlow action calls executeFlow for the target and returns pause. The returnAfter comment describes a possible continuation. The current implementation stops here. Human takeover sets a flag on the conversation and completes the session. New inbound messages can update the thread while the automation branch stays closed.

`zernflow/lib/flow-engine/engine.ts:794`

```ts
async function executeGoToFlow(
  supabase: SupabaseClient<Database>,
  data: GoToFlowNodeData,
  context: FlowExecutionContext,
  _sessionId: string
) {
  // Execute the target flow
  await executeFlow(supabase, {
    ...context,
    flowId: data.flowId,
  });
  // If returnAfter is true, the current flow will continue after the target flow completes
  // For now, we just stop the current traversal
  return "pause";
}
```


`zernflow/lib/flow-engine/engine.ts:810`

```ts
async function executeHumanTakeover(
  supabase: SupabaseClient<Database>,
  context: FlowExecutionContext,
  sessionId: string
) {
  // Pause automation on the conversation
  await supabase
    .from("conversations")
    .update({ is_automation_paused: true })
    .eq("id", context.conversationId);

  // Mark session
  await supabase
    .from("flow_sessions")
    .update({
      human_takeover_at: new Date().toISOString(),
      status: "completed",
    })
    .eq("id", sessionId);

  return "pause";
}
```


`zernflow/app/api/webhooks/late/route.ts:267`

```ts
  // Messages are stored by Zernio (source of truth) — no local insert needed.

  // ── Flow engine ───────────────────────────────────────────────────────────

  if (!conversation.is_automation_paused) {
    const incomingMessage = {
      text: msg.text || undefined,
      postbackPayload: metadata?.postbackPayload || undefined,
      quickReplyPayload: metadata?.quickReplyPayload || undefined,
      callbackData: metadata?.callbackData || undefined,
```


```mermaid
flowchart TD
    N0_0["Go to flow"] --> N0_1["Execute target"] --> N0_2["Pause current traversal"]
    N1_0["Human takeover"] --> N1_1["Pause conversation"] --> N1_2["Complete current session"]
    N2_0["Enroll"] --> N2_1["Sequence cursor"] --> N2_2["Scheduled processor"]
```


## Start a sequence

Enrollment checks the sequence and computes when the first step becomes due. Later steps run in the sequence processor. The enrollment holds the contact and channel. It can outlive the graph run.

**Key insight** A completed flow does not cancel an enrollment. Inspect both records before concluding that a customer should receive no more scheduled messages.

`zernflow/lib/flow-engine/engine.ts:1016`

```ts
async function executeEnrollSequence(
  supabase: SupabaseClient<Database>,
  data: EnrollSequenceNodeData,
  context: FlowExecutionContext
) {
  if (!data.sequenceId) {
    console.error("enrollSequence node missing sequenceId");
    return;
  }

  // Verify sequence exists and is active
  const { data: sequence } = await supabase
    .from("sequences")
    .select("id, steps, status")
    .eq("id", data.sequenceId)
    .single();

  if (!sequence || sequence.status !== "active") {
    console.error("Sequence not found or not active:", data.sequenceId);
    return;
  }

  const steps = (sequence.steps as Array<{ type: string; delayMinutes?: number }>) || [];
  if (steps.length === 0) return;
```


`zernflow/lib/flow-engine/engine.ts:1041`

```ts
  // Calculate next_step_at based on first step
  let nextStepAt: string;
  const firstStep = steps[0];
  if (firstStep.type === "delay" && firstStep.delayMinutes) {
    nextStepAt = new Date(
      Date.now() + firstStep.delayMinutes * 60 * 1000
    ).toISOString();
  } else {
    nextStepAt = new Date().toISOString();
  }

  // Create enrollment (ignore duplicate errors)
  const { error } = await supabase
    .from("sequence_enrollments")
    .insert({
      sequence_id: data.sequenceId,
      contact_id: context.contactId,
      channel_id: context.channelId,
      next_step_at: nextStepAt,
    });

  if (error && error.code !== "23505") {
    console.error("Failed to enroll contact in sequence:", error);
```


`zernflow/lib/actions/sequences.ts:134`

```ts
export async function cancelEnrollment(enrollmentId: string) {
  const { workspace, supabase } = await getWorkspace();

  // Verify the enrollment belongs to a sequence in this workspace
  const { data: enrollment } = await supabase
    .from("sequence_enrollments")
    .select("id, sequence_id, sequences!inner(workspace_id)")
    .eq("id", enrollmentId)
    .single();

  if (!enrollment) return { error: "Enrollment not found" };

  const seq = enrollment.sequences as unknown as { workspace_id: string };
  if (seq.workspace_id !== workspace.id) {
    return { error: "Enrollment not found" };
  }

  const { error } = await supabase
    .from("sequence_enrollments")
    .update({ status: "cancelled" })
    .eq("id", enrollmentId);

  if (error) return { error: error.message };
```


`zernflow/lib/sequence-processor.ts:60`

```ts
  const sequence = enrollment.sequences;
  if (!sequence || sequence.status !== "active") {
    // Sequence was paused/deleted, cancel enrollment
    await supabase
      .from("sequence_enrollments")
      .update({ status: "cancelled" })
      .eq("id", enrollment.id);
    return;
  }

  const steps = (sequence.steps as SequenceStep[]) || [];
  const stepIndex = enrollment.current_step_index;

  if (stepIndex >= steps.length) {
    // No more steps, complete the enrollment
    await supabase
      .from("sequence_enrollments")
      .update({
        status: "completed",
        completed_at: new Date().toISOString(),
      })
      .eq("id", enrollment.id);
    return;
```

## Compare manual and automatic enrollment

createSequence trims the name. updateSequence checks workspace ownership before saving changes. deleteSequence includes the workspace in its delete filter. enrollContact requires an active sequence with steps. A message first step becomes due immediately. The scheduled worker still has to run. A delay first step moves the due time forward.

For a duplicate enrollment the manual action returns an error to the person. The engine ignores database error 23505. That difference explains how an enrollment action can appear to run without creating another schedule.


`zernflow/lib/actions/sequences.ts:7`

```ts
export async function createSequence(name: string) {
  const { workspace, supabase } = await getWorkspace();

  const trimmed = name.trim();
  if (!trimmed) return { error: "Name is required" };

  const { data, error } = await supabase
    .from("sequences")
    .insert({ workspace_id: workspace.id, name: trimmed })
    .select()
    .single();

  if (error) return { error: error.message };

  revalidatePath("/dashboard/sequences");
  return { ok: true, sequence: data };
}
```



`zernflow/lib/actions/sequences.ts:25`

```ts
export async function updateSequence(
  sequenceId: string,
  updates: {
    name?: string;
    description?: string | null;
    steps?: SequenceStep[];
    status?: "draft" | "active" | "paused";
  }
) {
  const { workspace, supabase } = await getWorkspace();

  // Verify ownership
  const { data: existing } = await supabase
    .from("sequences")
    .select("id")
    .eq("id", sequenceId)
    .eq("workspace_id", workspace.id)
    .single();

  if (!existing) return { error: "Sequence not found" };

  const { data, error } = await supabase
    .from("sequences")
    .update({
      ...updates,
      steps: updates.steps ? JSON.parse(JSON.stringify(updates.steps)) : undefined,
      updated_at: new Date().toISOString(),
    })
    .eq("id", sequenceId)
    .select()
    .single();

  if (error) return { error: error.message };
```



`zernflow/lib/actions/sequences.ts:64`

```ts
export async function deleteSequence(sequenceId: string) {
  const { workspace, supabase } = await getWorkspace();

  const { error } = await supabase
    .from("sequences")
    .delete()
    .eq("id", sequenceId)
    .eq("workspace_id", workspace.id);

  if (error) return { error: error.message };

  revalidatePath("/dashboard/sequences");
  return { ok: true };
}
```



`zernflow/lib/actions/sequences.ts:79`

```ts
export async function enrollContact(
  sequenceId: string,
  contactId: string,
  channelId: string
) {
  const { workspace, supabase } = await getWorkspace();

  // Verify sequence ownership
  const { data: sequence } = await supabase
    .from("sequences")
    .select("id, steps, status")
    .eq("id", sequenceId)
    .eq("workspace_id", workspace.id)
    .single();

  if (!sequence) return { error: "Sequence not found" };
  if (sequence.status !== "active") return { error: "Sequence is not active" };

  const steps = (sequence.steps as unknown as SequenceStep[]) || [];
  if (steps.length === 0) return { error: "Sequence has no steps" };

  // Calculate next_step_at based on first step
  let nextStepAt: string;
  const firstStep = steps[0];
  if (firstStep.type === "delay" && firstStep.delayMinutes) {
    nextStepAt = new Date(
      Date.now() + firstStep.delayMinutes * 60 * 1000
    ).toISOString();
  } else {
    // Message step: execute now
    nextStepAt = new Date().toISOString();
  }

  const { data, error } = await supabase
    .from("sequence_enrollments")
    .insert({
      sequence_id: sequenceId,
      contact_id: contactId,
      channel_id: channelId,
      next_step_at: nextStepAt,
    })
    .select()
    .single();

  if (error) {
    if (error.code === "23505") {
      return { error: "Contact is already enrolled in this sequence" };
    }
    return { error: error.message };
  }

  revalidatePath(`/dashboard/sequences/${sequenceId}`);
  return { ok: true, enrollment: data };
```



`zernflow/lib/flow-engine/engine.ts:1052`

```ts
  // Create enrollment (ignore duplicate errors)
  const { error } = await supabase
    .from("sequence_enrollments")
    .insert({
      sequence_id: data.sequenceId,
      contact_id: context.contactId,
      channel_id: context.channelId,
      next_step_at: nextStepAt,
    });

  if (error && error.code !== "23505") {
    console.error("Failed to enroll contact in sequence:", error);
  }
}
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Trace membership from login to a service action](11-workspaces.md)

Next · [Compare the two requests and diagnose missing replies](13-data-flow.md)
