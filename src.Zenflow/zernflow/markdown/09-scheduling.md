# Recover a delayed job without repeating a broadcast

The scheduled job queue handles delayed flows and broadcasts. Sequences use a separate enrollment cursor. Both routes run every minute in vercel.json.

```mermaid
flowchart TD
    N0_0["Due pending job"] --> N0_1["Conditional claim"] --> N0_2["Process"] --> N0_3["Complete or retry"]
    N1_0["Stale processing claim"] --> N1_1["Recheck state"] --> N1_2["Recover or settle"]
```


## Calculate the next attempt

The jobs route selects up to 20 due rows. The stale threshold is five minutes. If a claim response is lost the update may still have committed. A later invocation can reclaim it. An ordinary failure schedules a retry after 10 seconds and then 20 seconds. The third failure exhausts the budget. Actual execution waits for a clock tick. A recently changed session can require a recheck. This branch restores the attempt count.

`zernflow/app/api/cron/jobs/route.ts:25`

```ts
const STALE_INVOCATION_MS = 5 * 60 * 1000;

function wasSessionWrittenRecently(updatedAt: string): boolean {
  return new Date(updatedAt).getTime() > Date.now() - STALE_INVOCATION_MS;
}
```


`zernflow/app/api/cron/jobs/route.ts:65`

```ts
  const { data: jobs, error } = await supabase
    .from("scheduled_jobs")
    .select("*")
    .or(
      `status.eq.pending,and(status.eq.processing,or(claimed_at.lt.${staleClaimCutoff},claimed_at.is.null))`
    )
    .lte("run_at", new Date().toISOString())
    .order("run_at", { ascending: true })
    .limit(20);

  if (error || !jobs) {
    return NextResponse.json({ error: "Failed to fetch jobs" }, { status: 500 });
  }

  let processed = 0;
  let failed = 0;
  const maxAttempts = 3;
```


`zernflow/app/api/cron/jobs/route.ts:122`

```ts
    // the claim (overlapping cron runs would otherwise both process the job).
    // Matching attempts too makes this a CAS: once another run bumps attempts,
    // a stale snapshot can never re-claim the job, even after that run
    // requeues it as pending, so backoff and the attempt count are respected.
    const { data: claimed, error: claimError } = await supabase
      .from("scheduled_jobs")
      .update({
        status: "processing",
        attempts: job.attempts + 1,
        claimed_at: new Date().toISOString(),
      })
      .eq("id", job.id)
      .eq("status", job.status) // Optimistic lock (pending, or stale-claim reclaim)
      .eq("attempts", job.attempts)
      .select();

    if (claimError) {
      // Unknown outcome: the UPDATE may have committed with only the response
      // lost. Skip; if it did commit, the stale-claim reclaim above picks the
      // job up again once claimed_at ages past the cutoff.
      console.error(`Failed to claim job ${job.id}:`, claimError);
      continue;
    }
    if (!claimed || claimed.length === 0) continue; // Claim lost to another run
```


`zernflow/app/api/cron/jobs/route.ts:155`

```ts
      const errorMessage = err instanceof Error ? err.message : String(err);

      if (err instanceof SessionRecheckError) {
        // Requeue past the recency window and undo the claim's attempts bump:
        // a recheck is not a failure, and letting rechecks exhaust attempts
        // would route a possibly-live session into the terminal cancel below.
        await supabase
          .from("scheduled_jobs")
          .update({
            status: "pending",
            run_at: new Date(Date.now() + STALE_INVOCATION_MS).toISOString(),
            attempts: job.attempts,
            last_error: errorMessage,
          })
          .eq("id", job.id);
      } else if (job.attempts + 1 >= maxAttempts || err instanceof SessionCancelError) {
        await failJobAndSettleSession({ supabase, job, errorMessage });
      } else {
        // Retry with backoff
        const backoffMs = Math.pow(2, job.attempts + 1) * 5000;
        const retryAt = new Date(Date.now() + backoffMs).toISOString();
        await supabase
          .from("scheduled_jobs")
          .update({
            status: "pending",
```


## Recover a run that moved past the delay

Suppose job J2 points to delay D and the session now points to action A. Repeating D could send the same message twice. A new wait or follow-up job can explain the change. An active run with no wait or successor needs more evidence.

The worker checks how recently the session changed. A recent write can mean another worker is still running. It schedules another check and restores the previous attempt count. An old, stranded run leads to cancellation. If loading the flow failed before any progress, FlowLoadError permits a retry.


`zernflow/app/api/cron/jobs/route.ts:402`

```ts
            `flow session ${payload.sessionId} could not be loaded: ${sessionError.message}`
          );
        }
        return;
      }

      // The session moved past the delay node. That alone does not mean the
      // resume succeeded (duplicate jobs left by the old restart bug): a
      // resume whose invocation died mid-traversal (maxDuration, hung fetch,
      // OOM) ALSO moved past it, after advancing current_node_id but before
      // parking the session. Disambiguate before treating the job as
      // satisfied; a stranded session would otherwise sit active forever
      // with no job and no log line.
      if (payload.nodeId && session.current_node_id !== payload.nodeId) {
        const parked = await isSessionParkedRecoverably({
          supabase,
          session,
          excludeJobId: job.id,
        });
        if (parked) return;
        // Not parked, but written to within the stale window: a concurrent
        // webhook resume may be mid-traversal (it clears waiting_for_input
        // before traversing, so the snapshot above shows no markers even for
        // a healthy live run). Cancelling now would kill it; look again once
        // the window has passed and the state is decidable.
        if (wasSessionWrittenRecently(session.updated_at)) {
          throw new SessionRecheckError(
            `session ${payload.sessionId} moved past delay node ${payload.nodeId} and is not parked, but was written recently; a concurrent resume may be mid-traversal`
          );
        }
        // This reclaimed job is the only evidence of the crash; route to the
        // failed + settle branch (which cancels the session) instead of
        // completing the job and discarding it.
        throw new SessionCancelError(
          `session ${payload.sessionId} moved past delay node ${payload.nodeId} to ${session.current_node_id} but is not waiting and has no scheduled job; a resume invocation died mid-traversal`
        );
      }
```


`zernflow/app/api/cron/jobs/route.ts:442`

```ts
      // because incomingMessage is empty.
      try {
        await resumeSession(supabase, session, {
          triggerId: "",
          flowId: session.flow_id,
          channelId: payload.channelId,
          contactId: payload.contactId,
          conversationId: payload.conversationId,
          workspaceId: payload.workspaceId,
          lateConversationId: payload.lateConversationId || undefined,
          lateAccountId: payload.lateAccountId || undefined,
          variables: payload.variables || undefined,
          incomingMessage: {},
        });
      } catch (err) {
        // A FlowLoadError is thrown before resumeSession advances
        // current_node_id, so the retry cannot hit the stale-node guard
        // above; leave the session active and let the cron backoff retry
        // recover from the transient failure.
        if (err instanceof FlowLoadError) throw err;

        // Any other throw may have advanced current_node_id past the delay
        // node; the retry would then hit the stale-node guard above and
        // complete, stranding the session as active with no pending job.
        // Cancel it so the failure is explicit.
        const { error: cancelError } = await supabase
          .from("flow_sessions")
          .update({ status: "cancelled" })
```

## Separate a recipient from its job

The send route inserts recipients in groups of 500. The scheduler inserts jobs in groups of 100. Requested times differ by 100 milliseconds. This spacing cannot guarantee network pacing with minute polling. A worker changes the recipient from pending to sending before calling Zernio. If it dies after sending, recovery sees an uncertain result.

**Key insight** The recovered worker records failure to avoid a duplicate. A failed count can include a message the customer received. Reconcile history before sending again.

`zernflow/app/api/v1/broadcasts/[broadcastId]/send/route.ts:138`

```ts
  // Create broadcast_recipients
  const recipientRows = recipientPairs.map((r) => ({
    broadcast_id: broadcastId,
    contact_id: r.contactId,
    channel_id: r.channelId,
    status: "pending",
  }));

  // Insert in batches of 500
  const recipientIds: string[] = [];
  for (let i = 0; i < recipientRows.length; i += 500) {
    const batch = recipientRows.slice(i, i + 500);
    const { data: inserted, error: insertErr } = await supabase
      .from("broadcast_recipients")
      .insert(batch)
      .select("id");

    if (insertErr) {
```


`zernflow/lib/scheduler.ts:38`

```ts
  }

  const jobs = recipientIds.map((recipientId, index) => ({
    type: "send_broadcast",
    payload: { broadcastId, recipientId } as unknown as Json,
    run_at: new Date(Date.now() + index * 100).toISOString(),
    status: "pending" as const,
  }));

  // Insert in batches of 100
  const batchSize = 100;
  for (let i = 0; i < jobs.length; i += batchSize) {
    const batch = jobs.slice(i, i + batchSize);
    const { error } = await supabase.from("scheduled_jobs").insert(batch);
    if (error) throw new Error(`Failed to schedule jobs: ${error.message}`);
  }

  // Update broadcast status
  await supabase
    .from("broadcasts")
    .update({
      status: "sending",
      total_recipients: recipientIds.length,
    })
    .eq("id", broadcastId);
```


`zernflow/app/api/cron/jobs/route.ts:514`

```ts
      // A 'sending' row means a previous invocation of this job died between
      // claiming the recipient and recording the outcome (the stale-claim
      // reclaim resurrects such jobs). The message may or may not have
      // reached the contact, so mark it failed instead of re-sending: a
      // duplicate customer-visible message is worse than a false failure.
      if (recipient.status === "sending") {
        const { data: settled, error: settleError } = await supabase
          .from("broadcast_recipients")
          .update({
            status: "failed",
            error_message: "Interrupted mid-send; delivery outcome unknown",
          })
          .eq("id", payload.recipientId)
          .eq("status", "sending")
          .select();
        if (settleError) {
          // Unknown outcome: throw so the job retries; incrementing the
          // failed counter now could count a recipient still stuck in
          // 'sending', and completing the job would strand it forever.
          throw new Error(
            `failed to settle interrupted broadcast recipient ${payload.recipientId}: ${settleError.message}`
          );
        }
        if (!settled || settled.length === 0) return; // Another run settled it
        await supabase.rpc("increment_broadcast_failed", {
```


`zernflow/app/api/cron/jobs/route.ts:578`

```ts
      // CAS to 'sending' before the API call so a crash between the send and
      // the 'sent' write cannot cause a re-send when the job is reclaimed
      // (the 'sending' branch above settles it as failed instead).
      const { data: sendClaim, error: sendClaimError } = await supabase
        .from("broadcast_recipients")
        .update({ status: "sending" })
        .eq("id", payload.recipientId)
        .eq("status", "pending")
        .select();
      if (sendClaimError) {
        // Unknown outcome: throw so the job retries; if the CAS committed,
        // the retry finds 'sending' and settles the recipient as failed.
        throw new Error(
          `failed to claim broadcast recipient ${payload.recipientId}: ${sendClaimError.message}`
        );
      }
      if (!sendClaim || sendClaim.length === 0) return;

      try {
        await zernio.messages.sendInboxMessage({
          path: { conversationId: conv.late_conversation_id },
          body: { accountId: channel.late_account_id, message: messageContent?.text || "" },
        });

        await supabase
          .from("broadcast_recipients")
          .update({ status: "sent", sent_at: new Date().toISOString() })
          .eq("id", payload.recipientId);

        // Increment broadcast sent count
        await supabase.rpc("increment_broadcast_sent", {
```


`zernflow/app/api/cron/jobs/route.ts:637`

```ts
async function settleBroadcastIfDone(
  supabase: Awaited<ReturnType<typeof createServiceClient>>,
  broadcastId: string
) {
  const { count } = await supabase
    .from("broadcast_recipients")
    .select("id", { count: "exact", head: true })
    .eq("broadcast_id", broadcastId)
    .in("status", ["pending", "sending"]);

  if (count === 0) {
    await supabase
      .from("broadcasts")
      .update({ status: "completed" })
      .eq("id", broadcastId)
      .eq("status", "sending");
  }
```


```mermaid
flowchart TD
    N0_0["Pending recipient"] --> N0_1["Mark sending"] --> N0_2["Remote send"] --> N0_3["Record sent or failed"]
    N1_0["Reclaimed sending recipient"] --> N1_1["Unknown outcome"] --> N1_2["Record failure without resend"]
```


## Trace a sequence independently

The sequence processor selects up to 50 active due enrollments. A delay step spends its time waiting for next_step_at. A message step finds the workspace, account and conversation. Its helper can log a failed message and return normally. The caller then advances the cursor. Inspect the message row even if the enrollment completed.

`zernflow/lib/sequence-processor.ts:12`

```ts
  // Fetch enrollments that are due
  const { data: enrollments, error } = await supabase
    .from("sequence_enrollments")
    .select("*, sequences(*)")
    .eq("status", "active")
    .lte("next_step_at", new Date().toISOString())
    .limit(50);

  if (error || !enrollments) {
    console.error("Failed to fetch sequence enrollments:", error);
    return { processed: 0, failed: 0 };
  }
```


`zernflow/lib/sequence-processor.ts:85`

```ts
  const currentStep = steps[stepIndex];

  if (currentStep.type === "message") {
    await sendSequenceMessage(
      supabase,
      sequence.workspace_id,
      enrollment.contact_id,
      enrollment.channel_id,
      currentStep.content || ""
    );
  }
  // Delay steps don't need action; they just waited until next_step_at

  // Advance to next step
  const nextIndex = stepIndex + 1;

  if (nextIndex >= steps.length) {
    // Completed
    await supabase
      .from("sequence_enrollments")
      .update({
        current_step_index: nextIndex,
        status: "completed",
        completed_at: new Date().toISOString(),
```


`zernflow/lib/sequence-processor.ts:115`

```ts
  // Calculate next_step_at based on the next step
  const nextStep = steps[nextIndex];
  let nextStepAt: string;

  if (nextStep.type === "delay" && nextStep.delayMinutes) {
    nextStepAt = new Date(
      Date.now() + nextStep.delayMinutes * 60 * 1000
    ).toISOString();
  } else {
    // Next step is a message, execute it on the next cron tick
    nextStepAt = new Date().toISOString();
  }

  await supabase
    .from("sequence_enrollments")
    .update({
      current_step_index: nextIndex,
      next_step_at: nextStepAt,
    })
    .eq("id", enrollment.id);
}
```


`zernflow/lib/sequence-processor.ts:188`

```ts
  try {
    const response = await zernio.messages.sendInboxMessage({
      path: { conversationId: conversation.late_conversation_id },
      body: { accountId: channel.late_account_id, message: text },
    });

    // Store outbound message
    await supabase.from("messages").insert({
      conversation_id: conversation.id,
      direction: "outbound",
      text,
      status: "sent",
      platform_message_id: response.data?.data?.messageId || null,
    });
  } catch (err) {
    console.error("Failed to send sequence message:", err);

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

## Separate queue insertion from enrollment

The generic scheduleJob helper returns an inserted identifier or throws a reported database error. The delay path inserts directly. It can proceed to mark the session waiting without checking the insert result. If a flow appears frozen, compare waiting_until with an actual resume_flow job for that node.

The sequence worker reads due rows and calls processEnrollment. It does not use the jobs route's conditional claim. Two overlapping invocations can read the same step before either updates its index. This is a possible duplicate, not an observed delivery.


`zernflow/lib/scheduler.ts:7`

```ts
export async function scheduleJob(
  supabase: SupabaseClient<Database>,
  type: string,
  payload: Record<string, unknown>,
  runAt: Date
) {
  const { data, error } = await supabase
    .from("scheduled_jobs")
    .insert({
      type,
      payload: payload as unknown as Json,
      run_at: runAt.toISOString(),
    })
    .select("id")
    .single();

  if (error) throw error;
  return data;
}
```



`zernflow/lib/sequence-processor.ts:9`

```ts
export async function processSequenceSteps() {
  const supabase = await createServiceClient();

  // Fetch enrollments that are due
  const { data: enrollments, error } = await supabase
    .from("sequence_enrollments")
    .select("*, sequences(*)")
    .eq("status", "active")
    .lte("next_step_at", new Date().toISOString())
    .limit(50);

  if (error || !enrollments) {
    console.error("Failed to fetch sequence enrollments:", error);
    return { processed: 0, failed: 0 };
  }

  let processed = 0;
  let failed = 0;

  for (const enrollment of enrollments) {
    try {
      await processEnrollment(supabase, enrollment);
      processed++;
    } catch (err) {
      console.error(
        `Failed to process enrollment ${enrollment.id}:`,
        err instanceof Error ? err.message : err
      );
      failed++;
    }
```

## Continue reading

[Repository index](README.md) · [All repositories](../../README.md) · [zernio-node](../../zernio-node/markdown/README.md) · [zernio-api](../../zernio-api/markdown/README.md)

Previous · [Use a service response in the next node](08-outputs.md)

Next · [Explain why a successful simulation can fail in production](10-editor.md)
