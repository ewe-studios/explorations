# End-to-end flows

The system is easiest to understand as a sequence of small commit points. These flows follow concrete visitors, administrators, events, and payments from browser input to durable records and side effects.

## Flow 1: referral click becomes durable attribution

Assume partner `p1` has active link `l1` pointing to `/events/e1`.

1. A visitor requests `/r/l1?utm_source=mail`.
2. The service confirms that link and partner are active.
3. `isAutomated()` excludes previews and crawlers.
4. `recordClick()` checks the same partner and Internet Protocol hash for 24 hours.
5. The service inserts click data when no matching recent click exists.
6. The response sets `affiliate_ref=p1.l1` for 30 days.
7. The visitor receives a 302 to `/events/e1?utm_source=mail`.

The cookie has no signature. Its universally unique identifiers are validated through database lookups on later use.

The visitor then creates a shop account with user identifier `u1`.

1. Better Auth assigns role `admin` or `user` before insertion.
2. The after-create hook reads only `affiliate_ref` from the cookie header.
3. `publish()` queues a `signed-up` union value.
4. The publication queue calls `publishNow()` with stream `events/signups`.
5. The hub appends a `Published` envelope and wakes `affiliates-signups`.
6. The affiliate wake route verifies the hub signature and queues the wake.
7. The consumer reads from the acknowledged offset.
8. `SignupInput` validates `userId` and `ref`.
9. `recordSignupReferral()` inserts `{ userId: u1, partnerId: p1, source: signup }` on conflict-do-nothing.
10. The consumer acknowledges the stream offset and queue message.

```ts
// apps/affiliates/src/host-contract.ts:16-27
export const SignupInput = z.object({ userId, ref });
export const SIGNUPS_STREAM = "events/signups";
export const STRIPE_STREAM = "events/stripe";
```

A duplicate sign-up event finds the unique user referral and changes nothing. A suspended partner or self-signup returns `false`.

```mermaid
sequenceDiagram
    participant V as Visitor
    participant R as Referral route
    participant S as Shop
    participant H as Hub
    participant A as Affiliate consumer
    participant D as Affiliate D1
    V->>R: Open /r/l1
    R-->>V: Cookie and redirect
    V->>S: Create account u1
    S->>H: Queue then publish signed-up
    H->>A: Signed wake
    A->>H: Read pending sign-up
    A->>D: Insert referral once
    A->>H: Acknowledge offset
```

## Flow 2: administrator books an event

Assume venue `v1` costs 50,000 cents and has capacity 100. Organiser `o1` is active. The administrator enters a future start, two-hour duration, and 10,000-cent ticket price.

`bookEvent()` performs these checks:

- Venue exists.
- Organiser exists with role `organiser` and active status.
- Parsed start is later than the service clock.

It generates event `e1` and product identifier from that identifier. `endsAt` is start plus two hours.

One database batch inserts:

- An event with null `onSaleAt`, organiser percentage, price, currency, venue, and times.
- An approved `venue` sale for 50,000 cents to the venue payee.

The service then writes event and venue-sale outcomes and queues the venue payee for payout.

The event is not yet visible through `eventsOnSale()`. The shop cannot sell it until a paid venue sale exists.

```ts
// apps/affiliates/src/events.ts:85-118
const id = crypto.randomUUID();
const now = clock();
await db.batch([
  db.insert(events).values({
    id,
    productId: `prod_${id.replaceAll("-", "")}`,
    name: booking.name,
    description: booking.description,
    venueId: venue.id,
    organiserId: organiser.id,
    organiserPct: booking.organiserPct,
    priceCents: booking.priceCents,
    currency: venue.currency,
    startsAt,
    endsAt: startsAt + booking.hours * 60 * 60 * 1000,
    bookedAt: now,
  }),
  db.insert(sales).values({
    partnerId: venue.payeeId,
    kind: "venue",
    status: "approved",
    eventId: id,
    amountCents: venue.priceCents,
    netCents: venue.priceCents,
    currency: venue.currency,
    commissionCents: venue.priceCents,
    grossCommissionCents: venue.priceCents,
    createdAt: now,
    approvedAt: now,
  }),
]);
await eventsWritten([id]);
await queuePayouts([venue.payeeId]);
```

## Flow 3: venue payment puts the event on sale

The payout queue calls `payPartner()` for the venue payee.

For this example, assume a Connect account and payouts Stripe key exist.

1. `settle()` sets payout currency and amount for the approved venue sale.
2. `claim()` creates one pending payout and marks the sale `paying`.
3. `funded()` creates or retrieves a top-up.
4. A pending top-up returns `waiting`; webhook or daily retry resumes later.
5. `transfer()` finds or creates a transfer in `affiliates_payout_{payoutId}`.
6. `finish()` marks payout `sent` and sale `paid` in one batch.
7. `venuePaid(payoutId)` sets `onSaleAt` for the event.
8. The on-sale queue loads the current public event.
9. `publishOnSale()` appends an `OnSale` snapshot to `events/on-sale`.
10. The shop wake queues the first email batch.

`eventsOnSale()` now returns the event when its end is in the future. `placesLeft` is capacity minus non-refunded organiser ticket rows.

The daily affiliate schedule can repair a missed `venuePaid()` transition. The daily hub schedule can repair a missed wake.

## Flow 4: visitor buys one ticket

Assume `e1` costs 10,000 cents with no tax. Its organiser percentage is 15. Affiliate `p1` has default commission 20 and no overriding rule.

The buy action checks these conditions in order:

| Condition | Result |
|---|---|
| No signed-in user | 401 |
| No shop Stripe key | 503 |
| Event absent or not on sale | 404 |
| `placesLeft <= 0` | 409 |
| Stripe gives no Checkout address | 502 |

The shop calls `/api/host/checkout` with `u1`, referral cookie, empty typed code, buyer address, and `e1`.

The existing referral selects `p1`. The service returns metadata and `p1`'s optional promotion-code identifier.

```ts
// apps/affiliates/src/sales.ts:20-28
export const META = {
  partnerId: "affiliate_partner_id",
  source: "affiliate_source",
  linkId: "affiliate_link_id",
  userId: "affiliate_user_id",
  buyerIpHash: "affiliate_buyer_ip_hash",
  eventId: "affiliate_event_id",
} as const;
```

The shop creates a payment-mode Checkout with Managed Payments enabled. Quantity is one. Metadata includes `shop_event=e1` and attribution values. Success and cancellation return to the event page. A Checkout address produces a 303 redirect.

Capacity is checked before Stripe Checkout creation. There is no ticket-reservation row in the shop database. Concurrent buyers can pass the capacity check before paid sales are recorded.

## Flow 5: Stripe completion creates two shares

Stripe sends `checkout.session.completed` to the shop. Better Auth verifies the webhook. Its hook queues the event for `events/stripe`.

The affiliate consumer validates the envelope and calls `recordCheckoutSale()`.

For the example:

- `amountCents = 10000`.
- `netCents = 10000` because tax is zero.
- Organiser share is `round(10000 * 15 / 100) = 1500`.
- Affiliate commission is `round(10000 * 20 / 100) = 2000`.
- Both new rows begin with status `pending`.

The organiser row uses deterministic identifier from `organiser:{sessionId}`. The affiliate row uses unique `stripeSessionId`.

```ts
// apps/affiliates/src/sales.ts:135-151
const terms = sale.eventId ? await ticketTerms(sale.eventId) : null;
if (!terms) return null;
const share = Math.round((sale.netCents * terms.event.organiserPct) / 100);
const [row] = await db
  .insert(sales)
  .values({
    ...sale,
    id: await idFrom(`organiser:${session.id}`),
    partnerId: terms.organiser.id,
    kind: "organiser",
    stripeEventId: event.id,
    commissionCents: share,
    grossCommissionCents: share,
    commissionPct: terms.event.organiserPct,
  })
  .onConflictDoNothing()
  .returning({ id: sales.id });
```

Actual paid promotion codes can replace the metadata affiliate. If `p2` owns the applied code, `p2` receives the affiliate sale. A `promo_code` settlement can replace `u1`'s unconverted referral.

After insertion, earlier refund state is applied. Outcomes expose the resulting rows. The stream offset is acknowledged only after all event work succeeds.

## Flow 6: a partial refund before payout

Now suppose Stripe reports 5,000 refunded cents before either share enters a payout.

`noteRefund()` stores the running total for the payment intent. `applyRefunds()` selects `checkout`, `renewal`, and `organiser` sales for that payment.

For each sale, `refundShare()` computes half of gross commission:

- Affiliate reduction is 1,000, leaving 1,000.
- Organiser reduction is 750, leaving 750.

`refundedCents` becomes 5,000. `refundVersion` increments once. Settlement fields clear. Status remains `pending` because the refund is partial.

A repeated event with the same total finds equal `refundedCents` and changes nothing. An out-of-order lower total cannot replace the stored running total.

For a full 10,000-cent refund, commission becomes zero. Pending or approved rows become `refunded`. They no longer count as sold tickets or hold-release candidates.

## Flow 7: a partial refund after payout

Suppose instead that both shares were already paid. Their payout-currency values equal sale-currency commission in this example.

The original payouts do not change. The refund handler creates approved clawbacks:

- Affiliate clawback is -1,000.
- Organiser clawback is -750.

Each clawback names the original sale and new refund version. The unique `(refundOf, refundVersion)` index prevents duplicate adjustments.

The next payout claim sums positive approved sales and negative clawbacks. A partner with 3,000 new commission and a -1,000 clawback has 2,000 available before the minimum threshold.

If the original payout is still pending and transfer has not started, `payPartner()` releases it instead. It deletes unclaimed clawbacks, recalculates original sales, and returns them to approval or refunded status.

## Flow 8: payout survives uncertain Stripe responses

Assume a pending payout needs 20,000 cents.

```mermaid
sequenceDiagram
    participant Q as Payout worker
    participant D as Affiliate D1
    participant S as Stripe payouts account
    participant W as Webhook or daily schedule
    Q->>D: Claim sales and create payout
    Q->>S: Create top-up with stable key
    S-->>Q: Pending
    Q->>D: Save top-up id and waiting reason
    W->>Q: Resume partner
    Q->>S: Retrieve succeeded top-up
    Q->>D: Set transferStartedAt once
    Q->>S: Create transfer in stable group
    Note over Q,S: Response is lost
    W->>Q: Retry partner
    Q->>S: List transfers by group
    S-->>Q: Existing transfer id
    Q->>D: Finish payout and sales
```

The stable transfer group is the final deduplication mechanism. The idempotency key also protects immediate retries.

A refund after `transferStartedAt` cannot release the payout. It becomes a clawback.

A manual payout follows the same claim and finish path but stores status `manual` and no transfer identifier. Sales become `paid` even though external payment still requires administrator reconciliation.

## Flow 9: on-sale publication reaches email recipients

The shop's `shop-on-sale` consumer receives one validated `OnSale` event. It queues `{ event, siteUrl, after: null }` and acknowledges the hub stream only after that queue send succeeds.

The email consumer selects up to 50 users without opt-outs, ordered by identifier.

For each user it sends one message with event details, ticket link, and signed unsubscribe link. A request-level failure retries the whole batch. Earlier recipients can receive duplicates.

When the batch has 50 users, the next message uses the final identifier as `after`. The original message acknowledges after queueing that next message.

An unsubscribe page `GET` does nothing. Its `stop` action verifies the signed identifier and inserts `email_opt_outs` once. Future batches exclude that user.

## Flow 10: Activity follows the same action across Workers

Consider an administrator booking `e1`.

1. The request creates `actionId=A` with viewers administrator identifier and `admins`.
2. The book-event request reports running, then done or failed.
3. The payout queue carries `A` in its message envelope.
4. On-sale publication leaves a waiting subscriber step.
5. The shop wake reads an event containing `activity.actionId=A`.
6. `runStep()` reports shop work under the same action and step identifier.
7. Email queue messages continue carrying `A`.
8. Each application appends Activity events to the relevant viewer streams.
9. The pane folds events and derives action state.
10. Completion refreshes router data unless the action changed the session.

Outcome changes go to `state/{viewer}` before the corresponding step reports done. Reporting failures are logged without undoing business work.

```mermaid
flowchart LR
    A[Admin request action A] --> B[Affiliate booking step]
    B --> C[Venue payout step]
    C --> D[On-sale publish step]
    D --> E[Waiting shop subscriber step]
    E --> F[Shop email batch steps]
    B --> V[Viewer activity streams]
    C --> V
    D --> V
    E --> V
    F --> V
    V --> P[Activity pane folds and refreshes]
```

## Flow 11: daily repair after partial failure

Suppose the venue transfer finished, but the process stopped before `venuePaid()`.

At 03:17, the affiliate daily job:

1. Releases eligible held sales.
2. Queues pending payouts.
3. Finds the paid venue sale with null `onSaleAt`.
4. Sets `onSaleAt` and queues publication.

Suppose publication then succeeds, but the hub cannot notify the shop.

At 03:23, the hub daily job compares stream tails with acknowledged offsets. It creates a new wake for `shop-on-sale`. The shop reads and processes the same event.

No stage needs to roll back the venue transfer. Each repair moves durable state toward completion.

**Aha:** The end-to-end guarantee comes from convergence, not a global transaction. Database identifiers prevent duplicate records. Stream offsets prevent acknowledged work from being lost. Queues and schedules retry unfinished transitions.

## Related documents

[Referral attribution](09-referral-attribution.md) explains partner selection. [Holds and payouts](11-holds-payouts.md) explains transfer recovery. [Activity package](06-activity-package.md) explains trace projection and refresh behavior.

## Next document

Continue to [Configuration and deployment](17-configuration-deployment.md) for the resources these flows require.
