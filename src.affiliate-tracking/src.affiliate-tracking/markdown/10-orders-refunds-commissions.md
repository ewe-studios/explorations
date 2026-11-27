# Orders, refunds, and commissions

Stripe events create organiser shares, affiliate sales, renewals, refund adjustments, and clawbacks. Database constraints make repeated event handling safe. Commission rules are evaluated at sale time and stored with the resulting row.

## Supported Stripe event types

`stripeEvent()` handles six Stripe event types. Other event types return without effects.

| Stripe type | Handler | Result |
|---|---|---|
| `checkout.session.completed` | `recordCheckoutSale()` | Organiser and affiliate records for a paid Checkout |
| `checkout.session.async_payment_succeeded` | `recordCheckoutSale()` | Same flow after delayed payment succeeds |
| `invoice.paid` | `recordRenewal()` | Commission for an eligible subscription renewal |
| `charge.refunded` | `noteRefund()` | Store Stripe's running refunded total and apply it |
| `charge.dispute.created` | `noteDispute()` | Store an open dispute and apply it |
| `charge.dispute.closed` | `noteDispute()` | Treat lost as taken and other closed states as won |

```ts
// apps/affiliates/src/stripe-events.ts:12-42
export async function stripeEvent(event: Stripe.Event): Promise<void> {
  switch (event.type) {
    case "checkout.session.completed":
    case "checkout.session.async_payment_succeeded":
      await recordCheckoutSale(event.data.object, event);
      break;
    case "invoice.paid":
      await recordRenewal(event.data.object, event);
      break;
    case "charge.refunded": {
      const charge = event.data.object;
      const paymentIntent = idOf(charge.payment_intent);
      if (paymentIntent) await noteRefund(paymentIntent, charge.amount_refunded);
      break;
    }
    case "charge.dispute.created":
    case "charge.dispute.closed": {
      const dispute = event.data.object;
      const paymentIntent = await disputedPaymentIntent(dispute);
      const status =
        event.type === "charge.dispute.created"
          ? "open"
          : dispute.status === "lost"
            ? "lost"
            : "won";
      if (paymentIntent) await noteDispute(paymentIntent, dispute.amount, status);
      break;
    }
  }
}
```

There is no global Stripe-event table. Idempotency is specific to each handler: session and invoice identifiers, monotonic refund totals, refund versions, and deterministic organiser identifiers.

The shop verifies Stripe's webhook signature before publishing. The affiliate service trusts that verified event through the Worker and hub boundaries.

## Checkout values and payment identity

`recordCheckoutSale()` ignores `payment_status === "unpaid"`. Any other status proceeds through record selection and insertion.

`amountCents` is `amount_total`, defaulting to zero when absent. `netCents` subtracts `total_details.amount_tax`. Commission and organiser shares use `netCents`, not the tax-inclusive total.

```ts
// apps/affiliates/src/sales.ts:74-105
export async function recordCheckoutSale(session: Stripe.Checkout.Session, event: Stripe.Event) {
  if (session.payment_status === "unpaid") return { recorded: false, reason: "not paid" };
  const metadata = session.metadata ?? {};
  const amountCents = session.amount_total ?? 0;
  const netCents = amountCents - (session.total_details?.amount_tax ?? 0);
  const currency = (session.currency ?? "usd").toLowerCase();
  const paymentIntent =
    idOf(session.payment_intent) ??
    (session.invoice ? await invoicePaymentIntent(session.invoice) : null);
  const at = event.created * 1000;
  const customerEmail = session.customer_details?.email?.toLowerCase() ?? null;
  const eventId = metadata[META.eventId] ?? null;
  const lines = await lineItems(session);
  const items = lines.map(itemOf);
  const sale = {
    paymentIntent,
    stripeCustomerId: idOf(session.customer),
    userId: metadata[META.userId] ?? null,
    customerEmail,
    customerCountry: session.customer_details?.address?.country ?? null,
    amountCents,
    netCents,
    currency,
    eventId,
    items,
    createdAt: at,
  };
```

A one-off Checkout uses its own payment intent. A subscription Checkout may not have one. The service finds the first invoice's payment intent through `invoicePaymentIntent()`.

Customer email is lowercase for counting and per-customer commission caps. Currency is also lowercase. Event time is Stripe's `event.created` multiplied by 1,000.

`lineItems()` fetches up to 100 lines with expanded products when the sales Stripe key exists. Without that key, the item list is empty and product-specific rules cannot be derived from Checkout lines.

## Organiser share is deterministic

An event identifier enters Checkout metadata only when `ticketTerms()` finds an on-sale event and organiser. The paid-sale handler checks those terms again.

The share is `round(netCents * organiserPct / 100)`. Its deterministic identifier comes from `organiser:{sessionId}`.

```ts
// apps/affiliates/src/sales.ts:129-153
async function recordOrganiserShare(
  session: Stripe.Checkout.Session,
  sale: SaleBase,
  event: Stripe.Event,
) {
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
  return row?.id ?? null;
}
```

`idFrom()` hashes the name with Secure Hash Algorithm 256. It uses the first 16 bytes and formats them as a universally unique identifier. Repeating the same Checkout therefore targets the same organiser row.

The organiser insert occurs before affiliate insertion. They are not in one database batch. A failure between them can leave only the organiser share. Retry skips that existing share and continues with the affiliate sale.

## Affiliate sale insertion and idempotency

`recordAffiliateSale()` first checks `stripeSessionId`. An existing row returns `already recorded` before partner or commission work.

The final partner is the actual paid promotion partner, then the active metadata partner. No partner returns `no partner` without inserting an affiliate row.

```ts
// apps/affiliates/src/sales.ts:196-224
const [row] = await db
  .insert(sales)
  .values({
    ...sale,
    partnerId: partner.id,
    kind: "checkout",
    stripeSessionId: session.id,
    stripeEventId: event.id,
    stripeSubscriptionId: idOf(session.subscription),
    stripeInvoiceId: idOf(session.invoice),
    linkId,
    commissionCents: commission.commissionCents,
    grossCommissionCents: commission.commissionCents,
    commissionPct: commission.commissionPct,
    commissionDetail: commission.detail,
    fraudReason,
  })
  .onConflictDoNothing({ target: sales.stripeSessionId })
  .returning({ id: sales.id });
if (!row) return { recorded: false, reason: "already recorded" };
if (sale.userId)
  await settleReferral({
    userId: sale.userId,
    partnerId: partner.id,
    source,
    stripeCustomerId: sale.stripeCustomerId,
    at: sale.createdAt,
  });
return { recorded: true, saleId: row.id };
```

The unique `stripeSessionId` index closes the race between the preliminary read and insertion. `onConflictDoNothing()` returns no row for the loser.

New sales use default status `pending`. `commissionCents` and `grossCommissionCents` start equal. Refunds later reduce the current value but retain the gross value.

After organiser and affiliate work, `recordCheckoutSale()` applies any refund or dispute recorded before the sale arrived. It then emits outcomes for both records.

## Rule selection for each sale item

`computeCommission()` first loads active rules that are global or belong to the partner. Product filtering happens during selection.

Rules have four specificity levels:

1. Partner and product.
2. Product only.
3. Partner only.
4. Global.

Within equal specificity, a higher reached `minMonthlySales` wins. Earlier `createdAt`, then lexicographically smaller `id`, breaks remaining ties.

```ts
// apps/affiliates/src/commission.ts:24-52
const specificity = (rule: Rule) =>
  (rule.partnerId !== null ? 1 : 0) + (rule.productId !== null ? 2 : 0);

function pickRule(
  rules: readonly Rule[],
  partnerId: string,
  productIds: readonly string[],
  salesThisMonth: number,
): Rule | null {
  const matching = rules.filter(
    (rule) =>
      (rule.partnerId === null || rule.partnerId === partnerId) &&
      (rule.productId === null || productIds.includes(rule.productId)) &&
      rule.minMonthlySales <= salesThisMonth,
  );
  matching.sort(
    (a, b) =>
      specificity(b) - specificity(a) ||
      b.minMonthlySales - a.minMonthlySales ||
      a.createdAt - b.createdAt ||
      a.id.localeCompare(b.id),
  );
  return matching[0] ?? null;
}
```

The monthly count includes non-refunded, non-bonus sales from the start of the current Coordinated Universal Time month through the sale timestamp. This count is computed before the new affiliate sale is inserted.

A product rule can match either a Stripe product identifier or price identifier.

## Item amounts decide whether product rules can apply

Per-item processing requires three conditions:

- At least one item exists.
- Every amount is a safe integer.
- Item amounts sum exactly to the sale's commission base.

Otherwise, the function creates one synthetic line with null product and price identifiers. Only non-product rules can match that line.

```ts
// apps/affiliates/src/commission.ts:95-112
const amounts = sale.items.map((item) => item.amountCents);
const priced =
  sale.items.length > 0 &&
  amounts.every((cents) => cents !== null && Number.isSafeInteger(cents)) &&
  amounts.reduce<number>((sum, cents) => sum + (cents ?? 0), 0) === sale.amountCents;
const lines = priced
  ? sale.items.map((item) => ({ ...item, amountCents: item.amountCents ?? 0 }))
  : [{ productId: null, priceId: null, quantity: 1, amountCents: sale.amountCents }];

const detail: CommissionLine[] = [];
for (const line of lines) {
  const productIds = [line.productId, line.priceId].filter((id): id is string => id !== null);
  const rule = pickRule(rules, partner.id, productIds, salesThisMonth);
  let commissionCents = rule
    ? ruleCommission(rule, line.amountCents, line.quantity, sale.currency)
    : Math.round((line.amountCents * partner.commissionPct) / 100);
```

`recordAffiliateSale()` passes `sale.netCents` as the commission base. Inside `computeCommission()`, the parameter named `amountCents` therefore holds the before-tax value. For Checkout, each item base is that line's `amount_total` minus its `amount_tax`; their sum equals the sale's `netCents`. For renewals, only inclusive tax is subtracted from each line amount. The overall renewal base subtracts all `total_taxes`.

## Percentage, fixed, and fallback calculations

A percentage rule rounds `baseCents * percent / 100`. A fixed rule multiplies `fixedCents` by quantity only when rule and sale currencies match. A mismatched fixed rule yields zero.

Without any active partner-applicable rules, the function immediately uses the partner's default `commissionPct`. It returns no detail array.

With rules present, each line can still fall back to the partner percentage when no rule matches. `commissionDetail` records that fallback with `ruleId: null`.

The returned `commissionPct` is descriptive:

- Partner percentage when every line uses fallback.
- Rule percentage when every line uses one percentage rule.
- Null for mixed rules or a fixed rule.

Total commission is the sum of line commissions.

## Per-customer caps use stored calculation evidence

A cap applies only when the matched rule has `capPerCustomerCents` and the sale has an email. Earlier non-refunded rows for that partner and lowercase email supply their `commissionDetail` arrays.

Only lines with the same rule identifier count. Lines already calculated in the current sale also count.

```ts
// apps/affiliates/src/commission.ts:126-143
const earned = earlier
  .flatMap((row) => row.detail ?? [])
  .filter((d) => d.ruleId === rule.id)
  .reduce((sum, d) => sum + d.commissionCents, 0);
const alreadyInSale = detail
  .filter((d) => d.ruleId === rule.id)
  .reduce((sum, d) => sum + d.commissionCents, 0);
commissionCents = Math.max(
  0,
  Math.min(commissionCents, rule.capPerCustomerCents - earned - alreadyInSale),
);
detail.push({
  ruleId: rule?.id ?? null,
  productId: line.productId,
  baseCents: line.amountCents,
  commissionCents,
});
```

For example, suppose a rule caps one customer at 2,000 cents. Earlier lines earned 1,200. The current line calculates 600. It remains 600 because 1,200 + 600 is below the cap. A following 500-cent line becomes 200.

Stored detail makes old commission auditable after rule edits. Retiring a rule does not recalculate previous rows.

## Subscription renewals

`recordRenewal()` ignores the first subscription invoice, unpaid invoices, and invoices without identifiers. It finds the original `checkout` sale by subscription or customer, preferring an exact subscription match.

The original partner must still be active. Renewal uses that partner's current rules and default percentage, not a frozen copy of every old rule.

```ts
// apps/affiliates/src/renewals.ts:41-76
export async function recordRenewal(invoice: Stripe.Invoice, event: Stripe.Event) {
  if (!invoice.id) return { recorded: false, reason: "no invoice id" };
  if (invoice.billing_reason === "subscription_create")
    return { recorded: false, reason: "first invoice: the checkout sale" };
  if (!invoice.amount_paid || invoice.amount_paid <= 0)
    return { recorded: false, reason: "nothing paid" };
  const subscription = subscriptionOf(invoice);
  const customer = idOf(invoice.customer);
  if (!subscription && !customer) return { recorded: false, reason: "no subscription or customer" };

  const candidates = await db
    .select({ sale: sales, partner: partners })
    .from(sales)
    .innerJoin(partners, eq(partners.id, sales.partnerId))
    .where(
      and(
        eq(sales.kind, "checkout"),
        or(
          subscription ? eq(sales.stripeSubscriptionId, subscription) : undefined,
          customer ? eq(sales.stripeCustomerId, customer) : undefined,
        ),
      ),
    )
    .orderBy(asc(sales.createdAt));
  const first =
    candidates.find((row) => subscription && row.sale.stripeSubscriptionId === subscription) ??
    candidates[0];
  if (!first) return { recorded: false, reason: "no first sale" };
  if (first.partner.status !== "active") return { recorded: false, reason: "partner not active" };

  const paidAt = (invoice.status_transitions.paid_at ?? event.created) * 1000;
  if (paidAt >= addMonths(first.sale.createdAt, recurringMonths(first.partner))) {
    return { recorded: false, reason: "past the partner's recurring months" };
  }
```

`recurringMonths` comes from the partner override or `AFFILIATES_RECURRING_MONTHS`. Its default is 12. Renewal is allowed strictly before that calendar-month boundary.

`addMonths()` preserves the day when possible. It clamps to the destination month's last day when needed.

The renewal copies user, link, and fraud reason from the first sale. Its unique `stripeInvoiceId` prevents duplicate insertion. It calls `applyRefunds()` after insertion.

At this commit, the renewal insert does not set `netCents`. That nullable column remains null even though commission uses the paid amount minus tax.

## Refund totals are stored before sales arrive

`refunded_payments` has one row per payment intent. It stores refunded cents, disputed cents, and dispute status. A sale handler can therefore apply a refund that arrived before the sale.

`noteRefund()` writes Stripe's running total. An update occurs only when the new total is greater. Out-of-order refund events cannot move the total backward.

```ts
// apps/affiliates/src/refunds.ts:27-39
export async function noteRefund(paymentIntent: string, refundedCents: number): Promise<number> {
  await db
    .insert(refundedPayments)
    .values({ paymentIntent, refundedCents })
    .onConflictDoUpdate({
      target: refundedPayments.paymentIntent,
      set: { refundedCents },
      setWhere: lt(refundedPayments.refundedCents, refundedCents),
    });
  return applyRefunds(paymentIntent);
}
```

`noteDispute()` allows an open update only when the current status is null or open. A closed result wins over a late open event. Lost and won statuses both call `applyRefunds()`.

The amount taken is `refundedCents + disputedCents`, except a won dispute contributes zero disputed cents. Each sale caps the applied amount at its own `amountCents`.

## Unpaid-sale adjustments reduce current commission

For a sale without `payoutId`, `applyToSale()` recalculates from `grossCommissionCents`.

`refundShare()` rounds `commission * min(refunded, amount) / amount`. Nonpositive amount or refund returns zero.

```ts
// apps/affiliates/src/refunds.ts:104-127
if (!sale.payoutId) {
  const full = refundedCents >= sale.amountCents;
  const status =
    full && (sale.status === "pending" || sale.status === "approved")
      ? "refunded"
      : !full && sale.status === "refunded"
        ? "pending" // a won dispute: back through the hold period
        : sale.status;
  const updated = await db
    .update(sales)
    .set({
      refundedCents,
      refundVersion: version,
      status,
      commissionCents: gross - refundShare(gross, refundedCents, sale.amountCents),
      payoutCurrency: null,
      payoutCents: null,
      fxSource: null,
    })
    .where(and(unchangedSince, isNull(sales.payoutId)))
    .returning({ id: sales.id });
  return updated.length ? "changed" : "raced";
}
```

A full refund changes pending or approved status to `refunded`. A won dispute can move a fully refunded row back to `pending`. Other statuses remain unchanged while commission is recalculated.

Payout settlement fields are cleared so a later payout uses the new commission and exchange rate.

The update requires the old `refundVersion` and null `payoutId`. A concurrent change produces `raced`. `applyRefunds()` rereads all payment sales and retries until no race remains.

## Paid-sale adjustments become clawbacks

When a sale already has `payoutId`, the original payout must remain unchanged. The handler instead creates an approved negative `clawback` row.

It computes old and new refund shares in sale currency. It converts their difference using `payoutCents / commissionCents` from the settled payout.

```ts
// apps/affiliates/src/refunds.ts:129-166
const takenBefore = refundShare(gross, sale.refundedCents, sale.amountCents);
const takenNow = refundShare(gross, refundedCents, sale.amountCents);
const clawCents =
  sale.payoutCents && sale.commissionCents
    ? Math.round(((takenNow - takenBefore) * sale.payoutCents) / sale.commissionCents)
    : 0;
const update = db
  .update(sales)
  .set({ refundedCents, refundVersion: version })
  .where(and(unchangedSince, eq(sales.payoutId, sale.payoutId)))
  .returning({ id: sales.id });
if (clawCents === 0) return (await update).length ? "changed" : "raced";
const now = clock();
const current = alias(sales, "current");
const [, updated] = await db.batch([
  db
    .insert(sales)
    .values({
      partnerId: sale.partnerId,
      kind: "clawback",
      status: "approved",
      userId: sale.userId,
      linkId: sale.linkId,
      customerEmail: sale.customerEmail,
      customerCountry: sale.customerCountry,
      amountCents: 0,
      currency: sale.payoutCurrency ?? sale.currency,
      commissionCents: -clawCents,
      grossCommissionCents: -clawCents,
      refundOf: sale.id,
      refundVersion: version,
      payoutCurrency: sale.payoutCurrency,
      payoutCents: -clawCents,
      createdAt: now,
      approvedAt: now,
    })
    .onConflictDoNothing(),
```

The clawback uses the original refund version plus one. A unique partial index on `(refundOf, refundVersion)` prevents two clawbacks for the same transition.

The same database batch updates the sale and deletes an unclaimed clawback when the guarded sale update did not occur. A race therefore cannot leave an unsupported clawback.

A won dispute can make `clawCents` negative. Inserting `-clawCents` then creates a positive adjustment that restores commission in the next payout.

```mermaid
flowchart TD
    E[Refund or dispute event] --> P[Store payment running totals]
    P --> S[Load checkout, renewal, and organiser sales]
    S --> C{Sale has payoutId?}
    C -->|No| U[Recalculate current commission]
    U --> V{Fully refunded and pending or approved?}
    V -->|Yes| R[Status refunded]
    V -->|No| H[Keep or restore hold status]
    C -->|Yes| K[Create versioned clawback]
    K --> N[Next payout nets adjustment]
    U --> G[Guard refundVersion and null payoutId]
    G -->|Race| S
```

## Commission lifecycle

```mermaid
stateDiagram-v2
    [*] --> Pending: Checkout or renewal inserted
    Pending --> Approved: Hold released or admin approved
    Pending --> Rejected: Admin rejected
    Pending --> Refunded: Fully refunded before payout
    Approved --> Refunded: Fully refunded before payout
    Refunded --> Pending: Dispute won before payout
    Approved --> Paying: Payout claims sale
    Paying --> Paid: Transfer or manual finish
    Paying --> Approved: Refund releases pending payout
    Paid --> Paid: Later adjustment creates clawback
    Pending --> Pending: Partial refund reduces commission
    Approved --> Approved: Partial refund reduces commission
```

**Aha:** Refund handling is a convergent state calculation, not an event counter. Stripe supplies running totals. Each sale moves toward the commission implied by the latest total. Version guards and unique clawbacks make repeated delivery safe without a global event ledger.

## Related documents

[Referral attribution](09-referral-attribution.md) explains final partner selection. [Holds and payouts](11-holds-payouts.md) explains claiming and payout-currency conversion. [Database schemas and migrations](13-database-migrations.md) lists the constraints behind these flows.

## Next document

Continue to [Holds and payouts](11-holds-payouts.md) for approval, settlement, transfer, and recovery.
