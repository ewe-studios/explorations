# 9 · Operate the shop and recover from mistakes

Your job on launch day is to answer three questions. Did the message arrive? Did the intended work happen once? Can a person recover if it went wrong?

## Make a scorecard before launch

Open **Analytics**. Pick Last 7 days, Last 30 days, Last 90 days or Custom. Write the date range alongside your numbers. Compare Contact Growth, Message Volume and Flow Performance. Use one row per flow and keep a separate count of actual outcomes such as confirmed bookings.

| Signal | What the checkout counts | What to verify separately |
|---|---|---|
| Total Contacts and Total Flows | Workspace records | Which were added during the period |
| Starts | Recorded flow_started events | Which visitor and which rule |
| Completions | Recorded flow_completed events | Whether the desired branch ran |
| Messages Sent and Messages Failed | Recorded message_sent and message_failed events | Receipt on a device and sends from other paths |
| Growth activity | Logged comments, matches and DM flags | The actual private reply |
| Broadcast counters | Batch and recipient progress | Correct recipients and any uncertain sends |

For example, 100 starts and 80 completions give a displayed drop-off of 20%. If 20 visitors are still waiting for the five-minute job, investigate again after it runs. A run can start yesterday and finish today. The dashboard counts events inside the interval. It does not pair each completion with a start from the same window.

If 18 people later book, report 18 verified bookings and explain how you associated them with this campaign. Dividing by all starts can count repeat visitors more than once. To measure visitor conversion, count unique eligible visitors in the same group and period.

## Diagnose the earliest missing piece

```mermaid
flowchart TD
    A[Send a new test keyword] --> B{New inbound visible?}
    B -->|No| C[Check account and webhook]
    B -->|Yes| D{Run started?}
    D -->|No| E[Check workspace, pause and trigger]
    D -->|Yes| F{Expected step visited?}
    F -->|No| G[Inspect edges and waiting session]
    F -->|Yes| H{Send attempted?}
    H -->|No| I[Check type and message data]
    H -->|Yes| J[Compare remote thread and receiving device]
```

Ask the tester for the approximate time, channel, test text and expected answer. Keep customer details and secrets out of the incident note. Work from left to right.

1. **Receipt.** Check the active channel, event name and webhook URL. A successful web response may describe an ignored event or previously claimed event. Compare the event ID with `webhook_events`. A fresh test message gets a fresh ID. Replaying an old one can stop at duplicate detection.
2. **Authentication.** For rejected events compare the configured subscription secret and the signature header name. This checkout reads `x-late-signature` while the bundled service guide describes `X-Zernio-Signature`. Check what actually arrives. Preserve signature verification.
3. **Selection.** Check the workspace, `is_automation_paused`, Global Keywords, published flow and active `triggers`. Compare the sender's exact text with the saved match type. A first-message welcome can lose to a keyword.
4. **Execution.** Look at `flow_sessions` and the sequence of `node_executed` events. A waiting session may have resumed instead of starting a new one. For a delay inspect the due job. For a condition inspect the outgoing handle. For an action inspect the outer type.
5. **Dispatch.** Compare the local conversation and its remote thread ID. Verify account, content, platform conversion and the client's response. Check history before sending again. Work through the [two-request comparison](13-data-flow.md) if the IDs are confusing.

## Practice three incidents

| Symptom | First hypothesis | Safe rehearsal |
|---|---|---|
| Every text stopped after Settings changed | Global keyword strings broke the receiver's object lookup | In the test workspace return Global Keywords to empty, save and send a fresh PRICE. |
| The preview branches correctly but the live run completes at the condition | Exit names disagree | Export the flow and inspect `sourceHandle`. Reproduce with the offline test. |
| Two customers see different versions of the price | Saved graph, trigger records, account or prior session differ | Compare each flow ID, active rule, session and send timestamp before editing the price again. |

A fourth common case is a broadcast stuck in sending. Look for pending recipients, an in-flight claim and the scheduler's last run. Recovery can mark an uncertain send failed to avoid an automatic repeat. Treat the provider history as evidence before deciding whether a manual resend is warranted.

## Change a live answer safely

Saving changes to a published graph can affect live execution before another publish. The runtime reads the current graph while the matcher reads separately maintained trigger rows. A version snapshot is a recovery point.

1. Export the known-good flow from Flows. Record the current version, keyword, campaign rules and test outcomes. Protect the file like other operational configuration.
2. Import a copy into an isolated practice workspace. Check the destination carefully if your login belongs to multiple workspaces. Some handlers resolve a first membership independently of the switcher.
3. Edit the copy. Change the example price to $14. Simulate, reopen and verify both positive and negative messages with the test account.
4. Arrange a staffed change window. Apply the reviewed change to the intended flow. Save, reopen, publish and verify the actual answer. Check Growth rule activation again.
5. If it goes wrong, open **History**, select the known-good version and confirm restore. The route copies nodes, edges and viewport, then sets the status to draft. Review and publish again to rebuild the rules. Send a fresh test. An earlier report of “restored” alone is insufficient.

Restoring the graph cannot unsend a message, undo contact edits, withdraw a broadcast or cancel existing enrollments. Check each separately. Deleting a flow can remove its history. Avoid using Delete as a pause button.

## Decide whether to go live

| Gate | Evidence required for this workshop |
|---|---|
| Correct scope | Only the intended shop and test accounts took part. No overlapping default rule. |
| Correct wording | PRICE, HOURS and HELP each sent one approved reply. Punctuation and unrelated text followed the plan. |
| People | A named responder saw HELP, answered once and completed the stop-request drill. |
| Timing | Every enabled delay or sequence reached the receiving device and a cancelled test stayed silent. |
| Recovery | A second operator restored the previous answer, republished it and checked campaign triggers. |
| Measurement | A reviewer can distinguish a recorded completion from an actual receipt or booking. |

Enable only the paths that pass. A useful three-keyword desk can run while an unproven campaign remains a draft.

**Source trail** · [Event intake](04-events.md) · [Recovery](09-scheduling.md) · [Session checks](17-verification.md) · `app/(dashboard)/dashboard/analytics/page.tsx` · `app/api/v1/flows/[flowId]/versions/[versionId]/restore/route.ts`.

## Continue reading

[Course map](18-start.md) · [Engineering index](README.md)

Previous · [8 · Connect live data, an AI model and the messaging API](26-integrations.md)

Next · [10 · Design your own service](28-playbook.md)
