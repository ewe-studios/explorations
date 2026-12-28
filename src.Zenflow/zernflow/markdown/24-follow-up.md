# 6 · Choose a delay, a sequence or a broadcast

The shop needs three different kinds of follow-up. Choose by asking whose clock starts the work.

| Request | Use | Clock starts when |
|---|---|---|
| Send directions five minutes after someone asks | Delay inside a flow | That run reaches the delay |
| Teach each new participant two lessons over time | Sequence | Each person enrolls |
| Tell today's selected participants about a room change | Broadcast | An operator sends to a chosen group |

Use test accounts only. Leave real outreach disabled until you can verify enrollment, opt-out handling and delivery for each network.

## Lab A · Wait five minutes

**Dashboard** · Create an exact `map` trigger, then join four boxes in order.

```mermaid
flowchart LR
    A[MAP] --> B[Send acknowledgment] --> C[Delay five minutes] --> D[Send directions]
```

Use “I'll send the entrance details shortly.” Choose **Delay → Wait for duration → 5 min**. Add “Use the blue door opposite the library.” Save and publish. Send MAP once. Write down when the first message arrives. Expect the second only after the scheduled job becomes due and a worker runs.

Use duration for this exercise. The panel also offers a date option. The engine calculates time from `duration` and `unit`. It does not use the panel's `waitUntil` field in this calculation.

If nothing follows, check for a `resume_flow` row in `scheduled_jobs`, its `run_at` and the session's `waiting_until`. The time when a job becomes eligible differs from the time a worker picks it up. Repeating MAP starts more work.

## Lab B · Teach two lessons

**Dashboard for authoring, runtime for enrollment.** In **Sequences** create a sequence called **First visit**. Use the add controls to insert **Message**, **Wait**, **Message**. Enter the following steps. Save the draft, reopen it, choose **Activate**, select **Save** again and verify its saved status.

| Step | Content | What a successful run looks like |
|---|---|---|
| 1 | Bring your confirmation to reception. | The next worker pass attempts this message. |
| 2 | Wait 5 minutes | A due time is recorded. Processing this step advances the index. |
| 3 | The lockers are beside reception. | A subsequent worker pass attempts this message. |

Activating the sequence makes it available. Enrollment creates a separate progress record for one contact and one channel. The runtime expects a concrete `enrollSequence` node with a valid `sequenceId` and an active nonempty sequence. The editor can save a generic action instead. Check the enrollment list for the person's name, current step and status. If empty, stop there. Waiting longer cannot process a missing record.

For an existing practice enrollment, use **Cancel enrollment** to stop that individual's remaining steps. Choose **Pause** and **Save** on a separate practice sequence too. When the worker encounters a due enrollment under an inactive sequence, it cancels the enrollment. Reactivating the sequence does not revive that cancelled record.

The processor may catch a send error and still advance. It also lacks a fresh subscription check in the send helper. Compare actual receipts with each step. Cancel outstanding enrollments separately when a person opts out.

## Lab C · Send one announcement

**Dashboard** · Rehearse in a workspace containing only consenting testers. If you have no such workspace, complete the audience exercise on paper and stop at the draft.

1. Write the list of intended recipients from [lesson 5](23-people.md). Expect Jo alone. Check the active channel and existing conversation for each tester.
2. Open **Broadcasts → Create Broadcast**, name it **Saturday room change** and enable **Target specific contacts**. Recreate the AND group before creating the draft. An absent filter or empty groups list starts with all subscribed contacts.
3. Open the draft. Enter “Saturday's workshop has moved to Room B. Start time is unchanged.” Inspect the stored segment filter. If the filter is missing or unclear, stop and create a corrected draft.
4. Only in the isolated rehearsal, select **Send Now** once. Check the recipient, sent and failed counts. Compare Jo's phone with the other three. A completed batch can contain failures.
5. If counts disagree, inspect recipient rows before retrying. A request can reach a provider just before the worker loses its connection. Blindly repeating the broadcast risks duplicates.

The send route requests up to 10,000 subscribed contacts before evaluating the groups. It selects one channel link per contact, the first it encounters. A Platform filter can qualify a person through one link while the chosen delivery link differs. Test a person with two accounts before using that filter. An eligibility check at preparation time cannot withdraw an already queued message.

## Give the clocks a worker

A scheduler is a service that calls a URL periodically. This checkout's `vercel.json` requests both routes every minute. For another host configure authenticated GET calls with `Authorization: Bearer YOUR_CRON_SECRET`. Keep the actual value in the scheduler's private settings. Running the development server alone does not schedule these calls.

| Route | Work | What to inspect |
|---|---|---|
| `/api/cron/jobs` | Flow resumes and broadcast jobs | Due rows, claims, attempts and recipient state |
| `/api/cron/sequences` | Up to 50 due active enrollments per query | Current index, next time and status |

Use one scheduler during rehearsal. A second worker can observe the same due sequence step. Compare the [recovery rules](09-scheduling.md) before increasing concurrency. Always verify that the channel still permits a delayed send. A successful immediate reply is a poor test of tomorrow's permissions.

**Source trail** · `components/sequences/sequence-editor.tsx` · `lib/sequence-processor.ts` · `app/api/v1/broadcasts/[broadcastId]/send/route.ts` · [Local routes](14-routes.md).

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [5 · Work the inbox as a team](23-people.md)

Next · [7 · Design decisions, waiting and reusable steps](25-branches.md)
