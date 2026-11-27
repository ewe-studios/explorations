# Queues and scheduled work

Six instrumented queues move work out of requests. Two daily schedules repair time-dependent state and missed stream transitions. Queue acknowledgement happens only after each handler finishes, but external side effects still require idempotency.

## The common execution contract

Every consumer imports `defineQueue` from its application's `src/activity.ts`. That wrapper adds tracing and changes the default message decision.

1. The handler runs as one Activity step.
2. Explicit `msg.ack()` or `msg.retry()` records a decision.
3. Successful return without a decision acknowledges automatically.
4. A thrown error without a decision retries automatically.

All six consumers set `maxBatchTimeout` to zero. Messages do not wait up to five seconds for a larger batch. Handlers still iterate sequentially over the messages supplied in one batch.

```ts
// apps/shop/queues/published.ts:7-23
export const maxBatchTimeout = 0;

export default defineQueue<Published>(
  async (batch) => {
    for (const msg of batch.messages) {
      await write(msg.body);
      msg.ack();
    }
  },
  {
    step: (event) =>
      event.type === "stripe-event" ? `Stripe ${event.data.type}` : `publish: ${event.type}`,
  },
);
```

A failure after an external call but before `msg.ack()` can repeat that call. Queue delivery is therefore at least once. The business operation must tolerate repetition.

```mermaid
flowchart TD
    S[Producer sends traced message] --> Q[Queue]
    Q --> H[Consumer handler]
    H --> E{Success and explicit ack?}
    E -->|Yes| A[Message acknowledged]
    E -->|No, throws| R[Message retried]
    R --> H
    H --> X[External side effect]
    X --> F{Crash before ack?}
    F -->|Yes| R
    F -->|No| A
```

## Queue inventory

| Application | Queue | Input | Work before acknowledgement |
|---|---|---|---|
| Shop | `published` | `Published` union | Append one sign-up or Stripe event to its hub stream |
| Shop | `wakes` | Signed `Wake` | Read, process, and acknowledge followed streams |
| Shop | `event-emails` | Event snapshot, site address, cursor | Send up to 50 emails and queue the next batch |
| Affiliates | `on-sale` | `eventId` | Publish a current on-sale snapshot when eligible |
| Affiliates | `payouts` | `partnerId` | Create or resume a payout and publish its outcome |
| Affiliates | `wakes` | Signed `Wake` | Read, process, and acknowledge followed streams |

The queue definitions do not set retry counts or backoff values in application source. Those limits belong to the Void and Cloudflare queue configuration.

## Shop publication queue

`publish()` accepts a discriminated union with two variants. `signed-up` goes to `events/signups`. `stripe-event` goes to `events/stripe`.

The consumer calls `write()`, which invokes `publishNow()`. The Activity step names Stripe events with their actual Stripe type. Other events use `publish: {type}`.

A hub error prevents acknowledgement and triggers queue retry. A retry calls `publishNow()` again. That creates a new random envelope identifier, so publication itself is not idempotent.

Sign-up insertion and Stripe event handling have their own database checks. Those checks are necessary because a queue retry can duplicate a stream event.

## Shared wake queues

Both wake queues have the same implementation. They call `followed.deal(msg.body)` and acknowledge afterward.

```ts
// apps/shop/queues/wakes.ts:10-20
export const maxBatchTimeout = 0;

export default defineQueue<Wake>(
  async (batch) => {
    for (const msg of batch.messages) {
      await followed.deal(msg.body);
      msg.ack();
    }
  },
  { step: () => "Wake: read and acknowledge" },
);
```

The hub wake route already verified the signature and queued the body. The consumer then performs four stages:

1. Read every pending stream from its acknowledged offset.
2. Validate the common envelope and stream-specific payload.
3. Run application work for every event.
4. Acknowledge final stream offsets with `done: true`.

An error before hub acknowledgement causes queue retry. Events already handled but not acknowledged can run again.

A crash after hub acknowledgement but before queue acknowledgement can also repeat the queue message. Subsequent reads may return no pending events, but this depends on a newer wake not arriving meanwhile.

## Event-email cursor batches

The shop starts email with `after: null`. Every message selects up to 50 eligible users in ascending identifier order. Users with an `email_opt_outs` row are excluded.

```ts
// apps/shop/queues/event-emails.ts:23-38
const BATCH = 50;

export default defineQueue<Message>(async (batch) => {
  for (const msg of batch.messages) {
    const { event, siteUrl, after } = msg.body;
    const users = await db
      .select({ id: userTable.id, email: userTable.email, name: userTable.name })
      .from(userTable)
      .leftJoin(emailOptOuts, eq(emailOptOuts.userId, userTable.id))
      .where(and(isNull(emailOptOuts.userId), after ? gt(userTable.id, after) : undefined))
      .orderBy(asc(userTable.id))
      .limit(BATCH);
```

The `after` value is the last user identifier from the previous batch. The next query uses `id > after`. This is cursor pagination, not an offset count.

Each recipient receives event details, ticket address, and signed unsubscribe address. Sends occur sequentially.

```ts
// apps/shop/queues/event-emails.ts:60-68
// A request that failed outright is retried by the queue, the whole batch again. A single
// address refused shows as a failed email step, and the rest still go.
if (!result.ok && "error" in result)
  throw new Error(`${result.error.code}: ${result.error.message}`);
}
const last = users.at(-1);
if (users.length === BATCH && last)
  await queues["event-emails"].send({ event, siteUrl, after: last.id });
msg.ack();
```

The source constructs the complete event message before this error check. Each text line includes event details, a ticket link, and a signed unsubscribe link.

A request-level email error throws. The entire batch retries. Recipients before the error can receive duplicate email. An unsuccessful result without an `error` field adds a failed Activity email step but does not throw here.

When exactly 50 users are selected, the consumer queues another message before acknowledging the current one. A later batch can be empty if users were removed or opted out meanwhile. That empty batch acknowledges without queueing more work.

```mermaid
sequenceDiagram
    participant W as Shop wake consumer
    participant Q as Email queue
    participant D as Shop database
    participant E as Email service
    W->>Q: Event, site address, after=null
    Q->>D: First 50 eligible users by id
    D-->>Q: Users 1 through 50
    Q->>E: Send sequentially
    Q->>Q: Queue after=user-50
    Q->>Q: Acknowledge first message
    Q->>D: Users with id greater than user-50
    D-->>Q: Next 50 or fewer
    Q->>E: Send sequentially
    Q->>Q: Acknowledge when next cursor is unnecessary
```

There is no per-user delivery record. The cursor tracks batches, not successful individual recipients.

## Affiliate on-sale queue

`venuePaid()` queues one `eventId` after setting `onSaleAt`. The consumer reloads `eventOnSale()`.

```ts
// apps/affiliates/queues/on-sale.ts:14-23
export const maxBatchTimeout = 0;

export default defineQueue<Message>(async (batch) => {
  for (const msg of batch.messages) {
    const event = await eventOnSale(msg.body.eventId);
    if (event) await publishOnSale({ event });
    msg.ack();
  }
});
```

If the event is ended or no longer on sale, the consumer acknowledges without publishing. Otherwise, it sends a complete `OnSale` snapshot to the shop's followed stream.

A hub publish error retries the queue message. Repeating `venuePaid()` does not normally queue another message because `onSaleAt` is already set. Queue retry is therefore the main publication recovery path.

## Affiliate payout queue

The payout queue receives one `partnerId`. `payPartner()` creates a new payout or resumes an unfinished one. The consumer then publishes the payout and affected sales as outcomes.

```ts
// apps/affiliates/queues/payouts.ts:14-25
export const maxBatchTimeout = 0;

export default defineQueue<Message>(async (batch) => {
  for (const msg of batch.messages) {
    const outcome = await payPartner(msg.body.partnerId);
    await payoutWritten(msg.body.partnerId, "payoutId" in outcome ? outcome.payoutId : undefined);
    if (outcome.status === "failed") throw new Error(outcome.reason);
    msg.ack();
  }
});
```

A failed outcome still publishes its current state before throwing. The queue then retries. Persistent payout state and idempotency keys let `payPartner()` resume instead of blindly starting another transfer.

The daily schedule also queues partners with pending payouts. This covers work left after queue retries or a process failure.

## Daily affiliate repair

The affiliate schedule runs at 03:17 every day. Its title in Activity is `Daily job`.

```ts
// apps/affiliates/crons/daily.ts:11-19
export const cron = "17 3 * * *";

export default defineScheduled("Daily job", async (controller) => {
  await releaseHeldSales(controller.scheduledTime);
  const pending = await partnersWithPendingPayouts();
  if (pending.length) await queuePayouts(pending);
  await venuePaid();
});
```

The stages run in order:

1. `releaseHeldSales(controller.scheduledTime)` approves eligible held sales as of the scheduled timestamp.
2. `partnersWithPendingPayouts()` finds unfinished payouts.
3. `queuePayouts(pending)` queues those partners when any exist.
4. `venuePaid()` moves events with paid venue sales onto sale and queues notifications.

An error stops the remaining stages. The schedule wrapper records a failed action. The next daily run retries the complete sequence, while individual functions use their own idempotency rules.

The scheduled timestamp, not the execution start time, controls hold release. Development triggers can supply the same field.

## Daily hub recheck

The hub schedule runs at 03:23 every day. It calls `recheckAll()` for every registered subscription.

```ts
// apps/hub/crons/daily.ts:7-9
export const cron = "23 3 * * *";

export default defineScheduled(() => recheckAll());
```

Recheck compares current named-stream tails with acknowledged offsets. It creates a wake when pending data exists. This repairs a failure between an accepted stream write and subscriber notification.

It does not scan payload contents or invoke business handlers itself. Subscribers still read, process, and acknowledge normally.

The two schedules are six minutes apart. Their order has no business dependency because they belong to independent Workers.

## End-to-end timing example

Suppose an administrator books an event at 12:00.

1. The event and approved venue sale commit immediately.
2. The venue payout queue starts or resumes payment.
3. A successful payout calls `venuePaid(payoutId)`.
4. The event receives `onSaleAt`, and the on-sale queue receives its identifier.
5. The affiliate publisher appends `OnSale` to `events/on-sale`.
6. The hub wakes `shop-on-sale`.
7. The shop wake queue reads and validates the event.
8. The first email queue message starts with `after: null`.
9. Email batches continue until fewer than 50 users remain.
10. Stream offsets and queue messages are acknowledged at their respective boundaries.

If step four fails after payment, the 03:17 affiliate schedule can repair it. If step five succeeds without a wake, the 03:23 hub schedule can repair notification.

**Aha:** The queues form a chain of small commit points rather than one distributed transaction. Each stage is independently retryable. The design works because database constraints, stable payout keys, offset acknowledgement, and idempotent handlers absorb repeated execution.

## Operational boundaries

- Queue retry can duplicate hub events, emails, and business-handler calls.
- A full email batch retries all recipients after a request-level failure.
- On-sale publication relies mainly on its own queue after `onSaleAt` is set.
- Payout outcomes are emitted before a failed result triggers retry.
- Daily schedules are repair mechanisms, not low-latency guarantees.
- Application source does not define the platform's maximum retry count.

## Related documents

[Activity package](06-activity-package.md) explains automatic acknowledgement and Activity steps. [Holds and payouts](11-holds-payouts.md) details payout resumption. [Hub application](05-hub-application.md) explains daily recheck and notification repair.

## Next document

Continue to [Database schemas and migrations](13-database-migrations.md) for the durable records behind these queues.
