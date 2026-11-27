# Domain and event models

The repository uses three event families with different purposes. Domain events drive business work. Activity events explain progress. Outcome changes expose saved results. Their envelopes, delivery guarantees, and audiences are not interchangeable.

## The four domain streams

`apps/affiliates/src/host-contract.ts` owns stream names and payload schemas shared with the shop. The module imports only Zod and Stripe types. The shop can type-check against it without importing service runtime code.

| Stream | Producer | Consumer | Payload purpose |
|---|---|---|---|
| `events/signups` | Shop | Affiliate service | Connect a new host user to a referring partner |
| `events/stripe` | Shop | Affiliate service | Process a verified Stripe event |
| `events/on-sale` | Affiliate service | Shop | Tell users that an event can sell tickets |
| `events/demo-reset` | Affiliate service | Shop | Restore the shop's demo state |

```ts
// apps/affiliates/src/host-contract.ts:16-35
export const SignupInput = z.object({ userId, ref });
export const SIGNUPS_STREAM = "events/signups";
export const STRIPE_STREAM = "events/stripe";
export const ON_SALE_STREAM = "events/on-sale";
export const DEMO_RESET_STREAM = "events/demo-reset";
export const DemoReset = z.object({});
export type DemoReset = z.output<typeof DemoReset>;
```

`userId` contains one through 255 characters. `ref` is nullable and limited to 512 characters. The referral cookie name is `affiliate_ref`.

The shop publishes the first two streams. The affiliate service publishes the second two. No stream has multiple business producers in current source.

## The common published envelope

Business payloads do not go onto followed streams alone. `publishNow()` wraps each one in a `Published` envelope.

| Field | Type | Meaning |
|---|---|---|
| `id` | String | Random event identifier generated for this publish attempt |
| `type` | String | Business event name, such as `signed-up` |
| `data` | Unknown | Stream-specific payload |
| `activity` | Nullable object | Original `actionId` and viewer identifiers |

```ts
// packages/activity/src/bus.ts:24-43
const Published = z.object({
  id: z.string(),
  type: z.string(),
  data: z.unknown(),
  activity: z.object({ actionId: z.string(), viewers: z.array(z.string()) }).nullable(),
});

export async function publishNow(hub: Hub, stream: string, type: string, data: unknown) {
  const id = crypto.randomUUID();
  const event: z.input<typeof Published> = { id, type, data, activity: currentTrace() };
  const { subscribers } = await hub.publish(stream, event);
  for (const subscription of subscribers)
    await waiting(`${id}:${subscription}`, `${type}: ${subscription}`);
}
```

The identifier also names the subscriber's waiting Activity step. It joins published work to the original action.

The hub does not validate this envelope. `follower().deal()` validates it when the subscriber reads. A malformed event fails processing before application work and acknowledgement.

```mermaid
flowchart LR
    D[Stream-specific data] --> E[Published envelope]
    I[Random event id] --> E
    T[Nullable activity trace] --> E
    E --> H[Followed stream]
    H --> V[Subscriber validates envelope]
    V --> Z[Stream-specific Zod schema]
    Z --> W[Application work]
```

### Retry changes the envelope identifier

`publishNow()` generates its identifier on every call. The shop's `write()` calls it again when a queue retries publication. A retry after an uncertain hub response can therefore append a second event with a new identifier.

The hub's typed `publish()` method does not accept a Durable Streams producer tuple. Current publication does not provide transport-level idempotency.

Applications must not assume that `Published.id` deduplicates publish retries. Database constraints and idempotent handlers provide the effective protection.

## Sign-up events

A sign-up carries `userId` and the referral cookie value as `ref`. Better Auth's after-create hook queues this event. The affiliate service later calls `recordSignupReferral()`.

```ts
// apps/shop/src/published.ts:15-25
export type Published =
  | { stream: typeof SIGNUPS_STREAM; type: "signed-up"; data: Signup }
  | { stream: typeof STRIPE_STREAM; type: "stripe-event"; data: Stripe.Event };

export const publish = (event: Published) => queues.published.send(event);
export const write = ({ stream, type, data }: Published) => publishNow(hub, stream, type, data);
```

The shop-side union fixes which `type` and `data` can go to each stream. A sign-up uses type `signed-up`. A Stripe notification uses type `stripe-event`.

The subscriber validates `SignupInput` before calling its work function. `recordSignupReferral()` is idempotent when the same user arrives again.

```mermaid
sequenceDiagram
    participant U as New user
    participant S as Shop
    participant Q as Publish queue
    participant H as events/signups
    participant A as Affiliate subscriber
    U->>S: Account created
    S->>Q: signed-up with userId and ref
    Q->>H: Published envelope
    H->>A: Wake
    A->>H: Read from acknowledged offset
    A->>A: Validate SignupInput
    A->>A: Record referral if absent
    A->>H: Acknowledge processed offset
```

User creation does not wait for the hub or affiliate database. A publication failure retries through the shop queue.

## Stripe events

The host's Better Auth Stripe plugin verifies incoming webhook signatures before its `onEvent` hook publishes. `StripeEventInput` then performs only an outline check.

```ts
// apps/affiliates/src/host-contract.ts:54-66
export const StripeEventInput = z.custom<Stripe.Event>(
  (value) =>
    typeof value === "object" &&
    value !== null &&
    typeof Reflect.get(value, "id") === "string" &&
    typeof Reflect.get(value, "type") === "string" &&
    typeof Reflect.get(value, "data") === "object",
  "a Stripe event",
);
```

The schema requires string `id`, string `type`, and object `data`. It does not validate every nested Stripe object. `stripeEvent()` must handle each supported event type and its own required fields.

The original signature verification belongs to the shop. The hub and affiliate subscriber do not verify Stripe's signature again. They trust the shop-to-hub Worker boundary and the hub wake signature.

`stripeEventId` on a sale supports event-level deduplication where the handler records it. Database uniqueness on sessions and invoices supplies additional protection for relevant sale kinds.

## Event listings and on-sale snapshots

`Event` is the public host-facing event model. It combines service event fields with venue location and remaining capacity.

| Field | Meaning |
|---|---|
| `id` | Service event identifier |
| `productId` | Stripe product identifier in the selling account |
| `name`, `description` | Display content |
| `startsAt`, `endsAt` | Milliseconds since 1970 |
| `location` | Venue access information |
| `priceCents` | Price before tax in minor currency units |
| `currency` | Currency code |
| `placesLeft` | Venue capacity minus non-refunded organiser ticket rows |

```ts
// apps/affiliates/src/host-contract.ts:68-88
export const Event = z.object({
  id: z.string(),
  productId: z.string(),
  name: z.string(),
  description: z.string(),
  startsAt: z.number(),
  endsAt: z.number(),
  location: z.string(),
  priceCents: z.number(),
  currency: z.string(),
  placesLeft: z.number(),
});
export const EventsOutput = z.object({ events: z.array(Event) });
export const OnSale = z.object({ event: Event });
```

`EventsOutput` responds to the direct host query. `OnSale` is the followed-stream payload. It contains a complete snapshot rather than only an event identifier.

The shop's on-sale subscriber queues email with that snapshot. Later email messages therefore use the event data captured at publication time.

`eventsOnSale()` includes only rows with non-null `onSaleAt` and `endsAt` after the service clock. Results sort by `startsAt`. Remaining capacity never falls below zero.

```ts
// apps/affiliates/src/events.ts:29-50
export async function eventsOnSale(): Promise<Event[]> {
  const rows = await db
    .select({ event: events, venue: venues })
    .from(events)
    .innerJoin(venues, eq(venues.id, events.venueId))
    .where(and(isNotNull(events.onSaleAt), gt(events.endsAt, clock())))
    .orderBy(asc(events.startsAt));
  const sold = await ticketsSold();
  return rows.map(({ event, venue }) => ({
    id: event.id,
    productId: event.productId,
    name: event.name,
    description: event.description,
    startsAt: event.startsAt,
    endsAt: event.endsAt,
    location: venue.location,
    priceCents: event.priceCents,
    currency: event.currency,
    placesLeft: Math.max(0, venue.capacity - (sold.get(event.id) ?? 0)),
  }));
}
```

## Booking-to-publication state changes

`bookEvent()` writes an event and an approved `venue` sale in one database batch. The event has no `onSaleAt`. The venue payee enters the payout queue.

`venuePaid()` finds events with a paid venue sale and null `onSaleAt`. It updates all ready events, writes outcomes, and queues one on-sale message per event. Repeating it finds no already-published event unless another condition resets `onSaleAt`.

```ts
// apps/affiliates/src/events.ts:137-146
const ready = await db
  .update(events)
  .set({ onSaleAt: clock() })
  .where(and(isNull(events.onSaleAt), inArray(events.id, paidVenueSales)))
  .returning({ id: events.id });
await eventsWritten(ready.map((event) => event.id));
for (const { id } of ready) {
  await queues["on-sale"].send({ eventId: id });
}
return ready.length;
```

The on-sale consumer reads the current public event. It publishes only when the event still qualifies. An ended or no-longer-on-sale event produces no notification and is acknowledged.

```mermaid
stateDiagram-v2
    [*] --> Booked: Event and approved venue sale committed
    Booked --> VenuePaying: Venue payout queued
    VenuePaying --> OnSale: Paid venue sale found
    OnSale --> PublishQueued: on-sale queue message
    PublishQueued --> HostNotified: OnSale snapshot appended
    PublishQueued --> DoneWithoutNotify: Event no longer qualifies
    HostNotified --> EmailQueued: Shop subscriber queues batch
```

Database update, outcome append, queue send, hub publish, and shop email are separate steps. They do not share one transaction.

The daily schedule reruns `venuePaid()` to repair a failure before the update, such as a crash after payment but before `onSaleAt` was set. It does not repair a failed on-sale queue send after `onSaleAt` is set, because the rerun no longer selects that event. A lost queue message after the update therefore has no automatic recovery in current source.

## Activity events are not domain events

Activity events describe work rather than business facts. They use `started` and `step` types. Their `actionId` joins steps across applications.

| Property | Domain event | Activity event |
|---|---|---|
| Main identity | Random `Published.id` | Random `actionId` plus step `id` |
| Consumer | Business handler | Activity pane |
| Stream | Named `events/*` stream | Viewer identifier stream |
| Completion | Hub acknowledgement | Derived action state |
| Payload validation | `Published`, then stream schema | `ActivityEvent` |
| Audit guarantee | Durable, with retry caveats | Best-effort reporting |

The Activity sink appends directly to read streams. It does not wake business subscribers. `started` events are marked for recent-history reads.

## Outcome changes expose saved records

`outcomes` is a Durable State schema for six record types. Each definition uses the table's selection schema and `id` primary key.

```ts
// apps/affiliates/src/outcomes.ts:13-21
export const outcomes = createStateSchema({
  sales: { schema: createSelectSchema(sales), type: "sale", primaryKey: "id" },
  payouts: { schema: createSelectSchema(payouts), type: "payout", primaryKey: "id" },
  partners: { schema: createSelectSchema(partners), type: "partner", primaryKey: "id" },
  links: { schema: createSelectSchema(links), type: "link", primaryKey: "id" },
  referrals: { schema: createSelectSchema(referrals), type: "referral", primaryKey: "id" },
  events: { schema: createSelectSchema(events), type: "event", primaryKey: "id" },
});
```

Helpers query rows after saving and emit upserts. `salesOfPaymentWritten()` also selects clawbacks linked to the payment's sales. `payoutWritten()` includes the payout and affected sales. `eventsWritten()` includes the event and its venue sale.

Outcome changes go to `state/{viewer}` streams. They are written before the surrounding step reports done. A browser can refresh from the stream's saved result rather than issue a new business query.

Outcome delivery is best effort. A failure is logged and does not undo the saved row. The Activity pane currently refreshes router data after completion; the state streams provide an additional result channel.

## Money and time conventions

The schema uses integer minor currency units. Field names end in `Cents`, even when the currency is not United States dollars. Commission percentages use floating-point numbers.

Times are integer milliseconds since 1970. `src/clock.ts` supplies service time so tests can pin it. Database column names use snake case through Void configuration. TypeScript fields use camel case.

`SaleItem` records product identifier, optional name and variant, and quantity. `CommissionLine` records rule identifier, product identifier, calculation base, and commission. These JavaScript Object Notation arrays preserve calculation evidence on a sale.

**Aha:** The system separates the fact, the progress report, and the result projection. A domain event can succeed while its Activity report fails. An outcome can be missing while its database row is correct. Readers must use the database as business truth and streams as delivery or projection mechanisms.

## Related documents

[Activity package](06-activity-package.md) explains action folding and reporting. [Referral attribution](09-referral-attribution.md) follows sign-up data into referrals. [Orders, refunds, and commissions](10-orders-refunds-commissions.md) explains Stripe-driven records.

## Next document

Continue to [Referral attribution](09-referral-attribution.md) for the path from click to attributed customer.
