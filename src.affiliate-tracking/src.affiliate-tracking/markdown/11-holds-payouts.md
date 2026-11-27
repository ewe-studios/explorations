# Holds and payouts

Pending sales become approved through a daily hold release or an administrator decision. Payouts then settle approved commission into one currency, claim sales atomically, fund a transfer, and record completion. Persistent state lets every stage resume.

## Hold release is selective

`releaseHeldSales()` does nothing when `AFFILIATES_HOLD_DAYS` is undefined. In that configuration, an administrator must approve every sale.

When configured, the function updates only sales satisfying all conditions:

- Status is `pending`.
- `createdAt` is at least the configured number of days old.
- `fraudReason` is null.
- The partner is active.
- `reviewRequired` is false.
- No open dispute exists for the payment intent.

```ts
// apps/affiliates/src/hold.ts:10-47
const DAY_MS = 24 * 60 * 60 * 1000;

export async function releaseHeldSales(now = clock()): Promise<number> {
  const days = env.AFFILIATES_HOLD_DAYS;
  if (days === undefined) return 0;
  const eligiblePartners = db
    .select({ id: partners.id })
    .from(partners)
    .where(and(eq(partners.status, "active"), eq(partners.reviewRequired, false)));
  const released = await db
    .update(sales)
    .set({ status: "approved", approvedAt: now })
    .where(
      and(
        eq(sales.status, "pending"),
        lte(sales.createdAt, now - days * DAY_MS),
        isNull(sales.fraudReason),
        inArray(sales.partnerId, eligiblePartners),
        or(
          isNull(sales.paymentIntent),
          notExists(
            db
              .select({ paymentIntent: refundedPayments.paymentIntent })
              .from(refundedPayments)
              .where(
                and(
                  eq(refundedPayments.paymentIntent, sales.paymentIntent),
                  eq(refundedPayments.disputeStatus, "open"),
                ),
              ),
          ),
        ),
      ),
    )
    .returning({ id: sales.id });
  await salesWritten(released.map((sale) => sale.id));
  return released.length;
}
```

The daily schedule passes Cloudflare's `scheduledTime`. Direct calls default to the service clock. `approvedAt` uses the same timestamp as the eligibility calculation.

Fully refunded sales are excluded because their status is `refunded`, not `pending`. A partial refund can leave a pending sale eligible with reduced commission.

A closed dispute does not block release. A won dispute can also restore a previously refunded row to `pending` before payout.

## Administrators can change unpaid sales

The administrator's `changeSale` action accepts `pending`, `approved`, or `rejected`. It excludes clawbacks and requires the current row to be unpaid and not a clawback.

Approval sets `approvedAt`. Moving back to pending or rejected clears it. Invalid current states return 409.

Rejected and fully refunded sales earn nothing in the earnings summaries. Approved negative clawbacks still reduce the amount ready for payout.

## Payout stages and durable state

`payPartner()` has four stages: settle, claim, pay, and finish. A payout row coordinates every attempt.

| Payout field | Purpose |
|---|---|
| `status` | `pending`, `sent`, `failed`, or `manual` |
| `amountCents`, `currency` | Final claimed amount in payout currency |
| `batchKey` | Stable transfer idempotency key |
| `stripeAccountId` | Destination captured when claimed |
| `stripeTopupId` | Current or latest funding top-up |
| `stripeTransferId` | Completed transfer identifier |
| `transferStartedAt` | Point after which refunds become clawbacks |
| `lastError` | Latest wait or failure explanation |
| `paidAt` | Completion time |

Sale rows also change. `payoutId` links claimed sales. `payoutCurrency`, `payoutCents`, and `fxSource` preserve settlement evidence.

```mermaid
stateDiagram-v2
    [*] --> Approved: Sale eligible for payout
    Approved --> Settled: payoutCents calculated
    Settled --> Paying: Payout claims sale atomically
    Paying --> Waiting: Top-up pending
    Waiting --> Paying: Webhook or daily retry
    Paying --> Paid: Sent or manual finish
    Paying --> Approved: Refund before transfer releases payout
    Paid --> Paid: Later refund creates clawback
```

## Stage 1: settle payout-currency amounts

`settle()` targets lowercase `AFFILIATES_PAYOUT_CURRENCY`. It handles approved, unclaimed sales with null `payoutCents`.

Sales already in target currency receive `payoutCents = commissionCents` in one update.

Foreign-currency sales require a payment intent and the selling Stripe key. The function processes at most 100 matching rows per call.

```ts
// apps/affiliates/src/payouts.ts:33-57
async function settle(partnerId: string): Promise<void> {
  const target = env.AFFILIATES_PAYOUT_CURRENCY.toLowerCase();
  const unclaimed = and(
    eq(sales.partnerId, partnerId),
    eq(sales.status, "approved"),
    isNull(sales.payoutId),
    isNull(sales.payoutCents),
  );
  await db
    .update(sales)
    .set({ payoutCurrency: target, payoutCents: sql`${sales.commissionCents}` })
    .where(and(unclaimed, eq(sales.currency, target)));
  if (!hasSalesStripe()) return;
  const foreign = await db
    .select({
      id: sales.id,
      paymentIntent: sales.paymentIntent,
      currency: sales.currency,
      commissionCents: sales.commissionCents,
    })
    .from(sales)
    .where(and(unclaimed, ne(sales.currency, target), isNotNull(sales.paymentIntent)))
    .limit(100);
```

For each foreign sale, the service retrieves the payment intent with `latest_charge.balance_transaction` expanded.

Conversion proceeds only when all conditions hold:

- Charge and balance transaction exist.
- Charge currency equals sale currency.
- Balance-transaction currency equals target currency.
- Both amounts are positive.

The payout amount is `round(commissionCents * txn.amount / charge.amount)`. `fxSource` stores the balance-transaction identifier.

An ineligible conversion remains unsettled. It does not enter the next claim. Without a selling Stripe key, foreign-currency sales also remain unsettled.

## Stage 2: claim approved sales

`claim()` first returns an existing pending payout. Otherwise, it sums settled, approved, unclaimed sales in target currency.

The sum must be positive and at least `AFFILIATES_MIN_PAYOUT_CENTS`. Otherwise, no payout is created.

Negative approved clawbacks reduce the sum. A partner whose debt exceeds new commission receives no payout until later sales exceed the minimum.

```ts
// apps/affiliates/src/payouts.ts:95-140
async function claim(partnerId: string): Promise<Payout | null> {
  const pending = await pendingPayout(partnerId);
  if (pending) return pending;
  const target = env.AFFILIATES_PAYOUT_CURRENCY.toLowerCase();
  const claimable = and(
    eq(sales.partnerId, partnerId),
    eq(sales.status, "approved"),
    isNull(sales.payoutId),
    eq(sales.payoutCurrency, target),
  );
  const [owed] = await db
    .select({ cents: sum(sales.payoutCents) })
    .from(sales)
    .where(claimable);
  const cents = Number(owed?.cents ?? 0);
  if (cents <= 0 || cents < env.AFFILIATES_MIN_PAYOUT_CENTS) return null;
  const [partner] = await db
    .select({ stripeAccountId: partners.stripeAccountId })
    .from(partners)
    .where(eq(partners.id, partnerId));
  const id = crypto.randomUUID();
  await db.batch([
    db.insert(payouts).values({
      id,
      partnerId,
      amountCents: 0,
      currency: target,
      batchKey: id,
      stripeAccountId: partner?.stripeAccountId ?? null,
    }),
    db.update(sales).set({ status: "paying", payoutId: id }).where(claimable),
  ]);
  const [claimed] = await db
    .select({ cents: sum(sales.payoutCents).mapWith(Number) })
    .from(sales)
    .where(eq(sales.payoutId, id));
  await db
    .update(payouts)
    .set({ amountCents: claimed?.cents ?? 0 })
    .where(eq(payouts.id, id));
  return pendingPayout(partnerId);
}
```

The insertion and sale claim share one database batch. Sales become `paying` and receive the new payout identifier together.

A partial unique index permits only one `pending` payout per partner. A concurrent second claim fails instead of creating another active transfer. Its queue retry resumes the existing payout.

The final amount is recomputed from actually claimed sales. This covers a sale changing between the preliminary sum and the batch.

## Refund check before transfer starts

After claiming, `payPartner()` checks for unclaimed clawbacks linked to the payout's sales. This check runs only when `transferStartedAt` is null.

If one exists, `release()` cancels the pending payout before funding or transfer.

```ts
// apps/affiliates/src/payouts.ts:298-318
export async function payPartner(partnerId: string) {
  await settle(partnerId);
  const payout = await claim(partnerId);
  if (!payout) return { status: "nothing owed" };
  if (!payout.transferStartedAt && (await refundedSinceClaim(payout.id))) {
    await release(payout, "a sale in it was refunded before paying; run payouts again");
    return {
      status: "failed",
      payoutId: payout.id,
      reason: "a sale in it was refunded before paying",
    };
  }
  if (!payout.stripeAccountId || !hasPayoutsStripe()) {
    await finish(payout, "manual", null);
    return { status: "manual", payoutId: payout.id, amountCents: payout.amountCents };
  }
  if (!payout.transferStartedAt && !(await funded(payout))) {
    const reason = "waiting for the money added for it to arrive";
    await db.update(payouts).set({ lastError: reason }).where(eq(payouts.id, payout.id));
    return { status: "waiting", payoutId: payout.id, reason };
  }
```

The queue throws for this `failed` outcome after publishing outcomes. A retry can create a replacement payout from adjusted sales.

## Release returns sales to approval

`release()` performs one database batch with four effects:

1. Mark the pending payout `failed` and record the reason.
2. Delete unclaimed clawbacks linked to its sales.
3. Recalculate ordinary sale commission from gross and current refund totals.
4. Clear settlement fields and `payoutId`, while incrementing `refundVersion`.

Fully refunded ordinary sales become `refunded`. Other sales previously `paying` return to `approved`. Non-ordinary rows also leave the payout, with status adjusted according to the same guard.

```ts
// apps/affiliates/src/payouts.ts:195-224
return db
  .update(sales)
  .set(
    isSale
      ? {
          status,
          commissionCents:
            sale.grossCommissionCents -
            refundShare(sale.grossCommissionCents, sale.refundedCents, sale.amountCents),
          payoutCurrency: null,
          payoutCents: null,
          fxSource: null,
          refundVersion: sale.refundVersion + 1,
          payoutId: null,
        }
      : { status, refundVersion: sale.refundVersion + 1, payoutId: null },
  )
  .where(mine);
```

Each sale update requires the `refundVersion` read before the batch. A concurrent refund changes that version and causes its own outer refund loop to retry against the released state.

The failed payout remains as history. A later claim does not resume it because `pendingPayout()` selects only `pending` rows.

## Manual completion without Stripe Connect

A missing `stripeAccountId` or missing payouts Stripe key selects `finish(payout, "manual", null)`.

The payout status becomes `manual`. Claimed sales become `paid`. No transfer identifier is stored.

This status records that an administrator must pay outside Stripe Connect. It does not prove that an external bank or cash payment occurred. Operations need a separate reconciliation process for that action.

## Stage 3a: fund the payout account

`funded()` retrieves an existing top-up. A succeeded top-up returns `true`. A pending top-up returns `false` without creating another.

A failed or canceled top-up leads to a replacement. The idempotency key includes `batchKey` and the previous top-up identifier. The first attempt uses `first`.

```ts
// apps/affiliates/src/payouts.ts:250-272
async function funded(payout: Payout): Promise<boolean> {
  if (payout.stripeTopupId) {
    const topup = await payoutsStripe().topups.retrieve(payout.stripeTopupId);
    if (topup.status === "succeeded") return true;
    if (topup.status === "pending") return false;
  }
  const topup = await payoutsStripe().topups.create(
    {
      amount: payout.amountCents,
      currency: payout.currency,
      description: "Partner payout",
      metadata: { payout_id: payout.id, partner_id: payout.partnerId },
    },
    { idempotencyKey: `affiliates_topup_${payout.batchKey}_${payout.stripeTopupId ?? "first"}` },
  );
  await db.update(payouts).set({ stripeTopupId: topup.id }).where(eq(payouts.id, payout.id));
  return topup.status === "succeeded";
}
```

Top-up metadata includes `payout_id` and `partner_id`. The payouts-account webhook uses `partner_id` to queue the partner after `topup.succeeded`.

A waiting result is acknowledged by the payout queue because it is not `failed`. The webhook or daily schedule must queue the next attempt.

## Stage 3b: transfer with lookup and idempotency

When funding has arrived, `payPartner()` sets `transferStartedAt` only if it is null. It then calls `transfer()`.

`transferGroup()` returns `affiliates_payout_{payoutId}`. Before creating a transfer, the service lists one transfer in that group. An existing transfer identifier is reused.

```ts
// apps/affiliates/src/payouts.ts:274-291
async function transfer(payout: Payout, destination: string): Promise<string> {
  const group = transferGroup(payout.id);
  const existing = await payoutsStripe().transfers.list({ transfer_group: group, limit: 1 });
  const found = existing.data[0];
  if (found) return found.id;
  const made = await payoutsStripe().transfers.create(
    {
      amount: payout.amountCents,
      currency: payout.currency,
      destination,
      transfer_group: group,
      metadata: { partner_id: payout.partnerId, payout_id: payout.id },
    },
    { idempotencyKey: `affiliates_transfer_${payout.batchKey}` },
  );
  return made.id;
}
```

The lookup protects retries even after Stripe stops honoring the original idempotency key. The create call also uses stable key `affiliates_transfer_{batchKey}`.

A refund after `transferStartedAt` no longer releases the payout. It becomes a clawback for the next payout.

## Stage 4: finish and trigger on-sale work

`finish()` updates payout and sales in one database batch. The payout must still be `pending`. Claimed sales must still be `paying`.

```ts
// apps/affiliates/src/payouts.ts:229-248
async function finish(
  payout: Payout,
  status: "sent" | "manual",
  transferId: string | null,
): Promise<void> {
  const now = clock();
  await db.batch([
    db
      .update(payouts)
      .set({ status, stripeTransferId: transferId, paidAt: now, lastError: null })
      .where(and(eq(payouts.id, payout.id), eq(payouts.status, "pending"))),
    db
      .update(sales)
      .set({ status: "paid", paidAt: now })
      .where(and(eq(sales.payoutId, payout.id), eq(sales.status, "paying"))),
  ]);
  await venuePaid(payout.id);
}
```

Sent payouts store their transfer identifier. Manual payouts store null. Both clear `lastError` and set `paidAt`.

`venuePaid(payout.id)` then finds events whose venue sale was paid in this payout. It sets `onSaleAt` and queues host notification.

A failure after transfer creation but before `finish()` causes retry. The group lookup finds the existing transfer, then finish can run again.

## Recovery routes and partner selection

`queuePayouts()` sends one queue message per partner, sequentially.

`partnersToPay()` returns active partners with approved unclaimed sales plus every partner with a pending payout. It removes duplicate identifiers. The administrator uses this for broad payout runs.

`partnersWithPendingPayouts()` returns only pending payout owners. The daily schedule uses it to resume unfinished work.

The payouts-account webhook verifies Stripe's signature and handles only `topup.succeeded`. It queues `metadata.partner_id` and returns `{ received: true }`.

```mermaid
sequenceDiagram
    participant Q as Payout queue
    participant D as Affiliate database
    participant S as Stripe payouts account
    participant W as Stripe webhook
    participant C as Daily schedule
    Q->>D: Settle and claim sales
    Q->>S: Create or retrieve top-up
    S-->>Q: Pending
    Q-->>D: Keep payout pending with wait reason
    W->>S: Receive topup.succeeded
    W->>Q: Queue partner
    C->>Q: Also queue pending partners daily
    Q->>S: Find existing transfer group or create transfer
    Q->>D: Mark payout sent and sales paid
    Q->>D: Put paid venue events on sale
```

## Concrete recovery examples

**Pending top-up.** The first attempt creates a pending top-up and returns `waiting`. The queue acknowledges. A signed webhook later queues the partner. The next attempt retrieves the succeeded top-up and transfers.

**Unknown transfer result.** Stripe accepts a transfer, but the response is lost. The queue retries. `transfer()` lists the stable group and finds the transfer. It does not create another.

**Refund before transfer.** A refund creates an unclaimed clawback while `transferStartedAt` is null. The next attempt releases the payout. Adjusted sales return to approval for a future claim.

**Refund after transfer.** A refund after `transferStartedAt` creates a versioned clawback. The sent payout remains unchanged. The next claim includes the negative line.

**Aha:** The payout is a durable saga, not one Stripe call. Each stage records enough state to resume. The stable transfer group closes the uncertain-response window that an idempotency key alone cannot cover forever.

## Related documents

[Orders, refunds, and commissions](10-orders-refunds-commissions.md) explains sale and clawback calculations. [Queues and scheduled work](12-queues-scheduled-work.md) explains retry and daily recovery. [Authentication and security](15-authentication-security.md) explains webhook verification and Stripe account boundaries.

## Next document

Continue to [Queues and scheduled work](12-queues-scheduled-work.md) for the full asynchronous execution model.
