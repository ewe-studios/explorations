# Database schemas and migrations

The shop and affiliate service use separate D1 databases. Their final schemas come from ordered migrations, not from a single initialization file. Unique constraints and guarded updates provide most retry safety.

## Shared schema conventions

Affiliate tables use `id()` for random universally unique identifier primary keys. `now()` supplies integer milliseconds from the service clock. Database column names are snake case through Void configuration. TypeScript fields use camel case.

```ts
// apps/affiliates/db/schema/columns.ts:5-15
export const id = () =>
  text()
    .primaryKey()
    .$defaultFn(() => crypto.randomUUID());

export const now = () =>
  integer()
    .notNull()
    .$defaultFn(() => clock());
```

Money fields use integer minor currency units. Percentages use real numbers. Boolean columns use integer mode. JavaScript Object Notation fields use text with a structured TypeScript type.

The affiliate schema exports 11 table modules. It stores host user identifiers but no passwords or sessions. The shop owns Better Auth identity tables.

```mermaid
flowchart LR
    S[Shop D1] --> U[user, session, account, verification]
    S --> E[email_opt_outs]
    A[Affiliate D1] --> P[partners and partner_ip_hashes]
    A --> L[links and clicks]
    A --> R[referrals]
    A --> C[commission_rules]
    A --> V[venues and events]
    A --> X[sales and refunded_payments]
    A --> Y[payouts]
    P --> L
    P --> R
    P --> C
    P --> V
    P --> X
    P --> Y
    Y --> X
```

Foreign keys in affiliate tables use no action on update and deletion. Application code does not rely on cascading removal of business records.

## `partners`: one payee per host user

`partners` represents affiliates, organisers, and venue contacts. `userId` is unique, so one host user has one payee role.

| Fields | Type, default, and purpose |
|---|---|
| `id` | Text primary key with random identifier default |
| `role` | Required text enum: `affiliate`, `organiser`, `venue`; default `affiliate` |
| `userId` | Required unique text host-user identifier |
| `email` | Required text |
| `name` | Nullable text |
| `code` | Required unique lowercase referral code |
| `status` | Required enum: `pending`, `active`, `suspended`; default `pending` |
| `commissionPct` | Required real; default 20 |
| `recurringMonths` | Nullable integer override |
| `reviewRequired` | Required integer boolean; default false |
| `promoCode` | Nullable text with case-insensitive uniqueness in the final schema |
| `promoCodeId` | Nullable Stripe promotion-code identifier |
| `stripeAccountId` | Nullable Connect account identifier |
| `termsVersion`, `termsAcceptedAt` | Nullable text and integer acceptance evidence |
| `application` | Nullable application text |
| `createdAt` | Required integer service timestamp |

`partnerApplication` requires a name of one through 100 characters and literal `acceptTerms: true`. Application text is limited to 2,000 characters.

`partnerChange` permits commission from zero through 100 and recurring months from zero through 1,200. An administrator cannot return a partner to `pending` through that validator.

## `links` and `clicks`: acquisition evidence

`links` has these fields:

| Fields | Type, default, and purpose |
|---|---|
| `id` | Text primary key |
| `partnerId` | Required partner reference |
| `slug` | Required lowercase slug with unique index |
| `destination` | Required host-site path |
| `campaign` | Nullable text |
| `status` | `active` or `archived`; default `active` |
| `createdAt` | Required integer timestamp |

Indexes cover `(partnerId, status)` and slug lookup. `newLink` limits destinations to 512 characters and campaigns to 100 characters.

`clicks` has these fields:

| Fields | Type, default, and purpose |
|---|---|
| `id` | Text primary key |
| `partnerId` | Required partner reference |
| `linkId` | Nullable link reference |
| `ipHash` | Nullable salted hash text |
| `country` | Nullable two-letter text |
| `device` | Nullable `mobile`, `tablet`, or `desktop` |
| `referrerHost` | Nullable hostname text |
| `createdAt` | Required integer timestamp |

Indexes cover `(partnerId, ipHash, createdAt)`, `linkId`, and `createdAt`. There is no unique constraint enforcing the 24-hour application-level click rule.

## `referrals` and `partner_ip_hashes`: durable attribution

`referrals` has these fields:

| Fields | Type, default, and purpose |
|---|---|
| `id` | Text primary key |
| `userId` | Required unique host-user identifier |
| `partnerId` | Required partner reference |
| `source` | Required `signup`, `promo_code`, or `checkout` |
| `stripeCustomerId` | Nullable Stripe customer identifier |
| `createdAt` | Required integer timestamp |
| `convertedAt` | Nullable first-paid-sale timestamp |

Indexes cover `(partnerId, createdAt)` and `stripeCustomerId`. Unique `userId` makes repeated sign-up delivery harmless.

`partner_ip_hashes` has a composite primary key `(partnerId, ipHash)`. `lastSeenAt` is a required integer. Repeated dashboard visits update that timestamp instead of adding rows.

## `commission_rules`: versioned calculation inputs

| Fields | Type, default, and purpose |
|---|---|
| `id` | Text primary key |
| `partnerId` | Nullable partner reference; null means every partner |
| `productId` | Nullable Stripe product or price identifier |
| `kind` | Required `percent` or `fixed` |
| `percent` | Nullable real percentage |
| `fixedCents` | Nullable integer per unit |
| `currency` | Nullable three-letter currency |
| `minMonthlySales` | Required integer; default zero |
| `capPerCustomerCents` | Nullable integer cap |
| `active` | Required integer boolean; default true |
| `createdAt` | Required integer timestamp |

An index covers `(partnerId, active)`. Validation requires `percent` for percentage rules. Fixed rules require `fixedCents` and `currency`.

Rules are retired by setting `active` false. Existing sales retain `commissionDetail`, so retirement does not rewrite earned commission.

## `sales`: shares, adjustments, and settlement evidence

`sales` is the central ledger. It covers six kinds: `checkout`, `renewal`, `organiser`, `venue`, `bonus`, and `clawback`.

| Field group | Fields and exact types |
|---|---|
| Identity and ownership | `id` text primary key; `partnerId` required partner reference; `kind` required text enum |
| Status | `status` required enum: `pending`, `approved`, `rejected`, `paying`, `paid`, `refunded`; default `pending` |
| Stripe identifiers | Nullable unique `stripeSessionId`; nullable unique `stripeInvoiceId`; nullable `stripeEventId`; nullable `paymentIntent`; nullable `stripeCustomerId`; nullable `stripeSubscriptionId` |
| Attribution | Nullable `userId`; nullable `linkId`; nullable `customerEmail`; nullable `customerCountry`; nullable `eventId` |
| Amounts | Required integer `amountCents`; nullable integer `netCents`; required text `currency` |
| Commission | Required integer `commissionCents`; required integer `grossCommissionCents`; nullable real `commissionPct`; nullable JavaScript Object Notation `commissionDetail` |
| Reversal | Integer `refundedCents` default zero; integer `refundVersion` default zero; nullable `refundOf` |
| Items | JavaScript Object Notation `items`, required with default `[]` |
| Review | Nullable `fraudReason` enum `self_email` or `self_ip`; nullable `bonusNote` |
| Settlement | Nullable `payoutCurrency`; nullable integer `payoutCents`; nullable `fxSource`; nullable `payoutId` reference |
| Time | Required integer `createdAt`; nullable integer `approvedAt`; nullable integer `paidAt` |

`CommissionLine` contains `ruleId`, `productId`, `baseCents`, and `commissionCents`. `SaleItem` contains `productId`, `name`, `variant`, and `quantity`.

Unique indexes protect Checkout sessions, invoices, and `(refundOf, refundVersion)` for clawbacks. Ordinary indexes support partner, status, creation, payment, payout, customer, subscription, link, user, and event queries.

```sql
-- apps/affiliates/db/migrations/20261122112355_high_hardball.sql:155-166
CREATE UNIQUE INDEX `sales_stripeSessionId_unique` ON `sales` (`stripe_session_id`);--> statement-breakpoint
CREATE UNIQUE INDEX `sales_stripeInvoiceId_unique` ON `sales` (`stripe_invoice_id`);--> statement-breakpoint
CREATE INDEX `sales_partner` ON `sales` (`partner_id`,`status`);--> statement-breakpoint
CREATE INDEX `sales_payment_intent` ON `sales` (`payment_intent`);--> statement-breakpoint
CREATE INDEX `sales_payout` ON `sales` (`payout_id`);--> statement-breakpoint
CREATE UNIQUE INDEX `sales_one_clawback_per_refund` ON `sales` (`refund_of`,`refund_version`) WHERE "sales"."refund_of" IS NOT NULL;
```

The event and net-value columns arrive later. `net_cents` is nullable, which permits older rows and other sale kinds without a price-before-tax value.

## `refunded_payments`: payment-level running totals

| Fields | Type, default, and purpose |
|---|---|
| `paymentIntent` | Text primary key |
| `refundedCents` | Required integer; default zero |
| `disputedCents` | Required integer; default zero |
| `disputeStatus` | Nullable `open`, `won`, or `lost` |
| `createdAt` | Required integer timestamp |

This table exists independently of sales. Refund or dispute events can therefore arrive before their corresponding Checkout or renewal records.

## `payouts`: durable transfer state

| Fields | Type, default, and purpose |
|---|---|
| `id` | Text primary key |
| `partnerId` | Required partner reference |
| `amountCents` | Required integer claimed total |
| `currency` | Required payout currency |
| `status` | `pending`, `sent`, `failed`, or `manual`; default `pending` |
| `batchKey` | Required unique transfer idempotency key |
| `stripeTransferId` | Nullable transfer identifier |
| `stripeTopupId` | Nullable top-up identifier added by a later migration |
| `stripeAccountId` | Nullable destination captured at claim time |
| `transferStartedAt` | Nullable transfer-start timestamp |
| `lastError` | Nullable latest error |
| `createdAt` | Required integer timestamp |
| `paidAt` | Nullable completion timestamp |

A partial unique index allows one pending payout per partner.

```sql
-- apps/affiliates/db/migrations/20261122112355_high_hardball.sql:92-93
CREATE UNIQUE INDEX `payouts_batchKey_unique` ON `payouts` (`batch_key`);--> statement-breakpoint
CREATE UNIQUE INDEX `payouts_one_pending` ON `payouts` (`partner_id`) WHERE "payouts"."status" = 'pending';--> statement-breakpoint
```

The index predicate uses a literal because SQLite does not permit a bound parameter there.

## `venues` and `events`: ticket topology

`venues` fields are:

- `id` text primary key.
- Required `name` and `location` text.
- Required integer `capacity` and `priceCents`.
- Required `currency` text with default `usd`.
- Required `payeeId` partner reference.
- Required integer `createdAt`.

`events` fields are:

- `id` text primary key.
- Required unique `productId` text.
- Required `name` and `description` text.
- Required `venueId` and `organiserId` references.
- Required real `organiserPct`.
- Required integer `priceCents`, `startsAt`, `endsAt`, and `bookedAt`.
- Required `currency` text with default `usd`.
- Nullable integer `onSaleAt`.

The final affiliate migration adds these tables and three related changes: partner `role`, sale `net_cents`, and sale `event_id`.

```sql
-- apps/affiliates/db/migrations/20261123061814_nifty_giant_girl.sql:31-35
CREATE UNIQUE INDEX `events_productId_unique` ON `events` (`product_id`);--> statement-breakpoint
ALTER TABLE `partners` ADD `role` text DEFAULT 'affiliate' NOT NULL;--> statement-breakpoint
ALTER TABLE `sales` ADD `net_cents` integer;--> statement-breakpoint
ALTER TABLE `sales` ADD `event_id` text;--> statement-breakpoint
CREATE INDEX `sales_event` ON `sales` (`event_id`,`kind`);
```

`eventBooking` requires at least 100 minor units and a duration from 0.5 through 24 hours. `newVenue` requires capacity of at least one and nonnegative price.

## Affiliate migration history

Seven migrations produce the final affiliate schema.

| Migration | Main effect |
|---|---|
| `20261122112355_high_hardball` | Create the initial partner, referral, click, commission, sale, refund, and payout model |
| `20261122134358_woozy_dragon_man` | Create Better Auth account, session, user, and verification tables during an authentication experiment |
| `20261122144200_mixed_darkhawk` | Drop those four identity tables because the service uses host identity |
| `20261122150521_past_deadpool` | Replace case-insensitive slug and promotion indexes with binary indexes |
| `20261122152354_store_codes_and_emails_in_one_case` | Normalize slugs to lowercase, promotion codes to uppercase, and customer email to lowercase |
| `20261123055015_public_captain_cross` | Add `payouts.stripe_topup_id` |
| `20261123061814_nifty_giant_girl` | Add venues, events, partner roles, net amounts, and event attribution |

The case-normalization migration follows the index replacement. Application code then preserves one case at write time.

```sql
-- apps/affiliates/db/migrations/20261122152354_store_codes_and_emails_in_one_case.sql:5-7
UPDATE `links` SET `slug` = lower(`slug`);--> statement-breakpoint
UPDATE `partners` SET `promo_code` = upper(`promo_code`) WHERE `promo_code` IS NOT NULL;--> statement-breakpoint
UPDATE `sales` SET `customer_email` = lower(`customer_email`) WHERE `customer_email` IS NOT NULL;
```

Several migrations carry `void:allow-destructive`. Dropped authentication tables belong to removed experiments. Index replacement drops and recreates indexes without dropping their tables.

Migration `meta/` directories contain the journal and snapshots. They describe migration history for tooling. They are not additional runtime tables.

## Shop final identity tables

The shop's Better Auth migration creates `user`, `session`, `account`, and `verification`.

| Table | Important final fields and relationships |
|---|---|
| `user` | `id`, `name`, unique `email`, `emailVerified`, `image`, `role`, ban fields, `stripeCustomerId`, and timestamps |
| `session` | `id`, unique `token`, expiry, Internet Protocol address, user agent, `userId`, `impersonatedBy`, and timestamps |
| `account` | Provider and account identifiers, tokens, expiry, scope, password, `userId`, and timestamps |
| `verification` | `identifier`, `value`, `expiresAt`, and timestamps |

Session and account user references cascade on deletion. Session token and user email have unique indexes.

The shop also creates `subscription` during initial Stripe-plugin setup. A later migration drops it because the shop sells one-off tickets only.

## Removed shop authentication experiments

The second shop migration creates Open Authorization provider tables: `jwks`, `oauthAccessToken`, `oauthClientAssertion`, `oauthClientResource`, `oauthClient`, `oauthConsent`, `oauthRefreshToken`, and `oauthResource`.

The third migration drops all eight. The source comments identify this as removal of an Open Authorization sign-in attempt.

The fourth migration drops `subscription`. Its comment says the live shop had taken no payments at that point.

Current shop identity therefore uses Better Auth email and password behavior. It does not retain the removed Open Authorization or subscription tables.

## `email_opt_outs`: the shop-specific addition

The final shop migration adds one application-owned table.

```sql
-- apps/shop/db/migrations/20261123062517_soft_human_fly.sql:1-4
CREATE TABLE `email_opt_outs` (
  `userId` text PRIMARY KEY NOT NULL,
  `createdAt` integer NOT NULL
);
```

```ts
// apps/shop/db/schema.ts:4-8
export const emailOptOuts = sqliteTable("email_opt_outs", {
  userId: text().primaryKey(),
  createdAt: integer().notNull(),
});
```

The email query left-joins this table and keeps only users without a matching row. Unsubscription inserts one row per user identifier.

## Seeds and fixture identity

The affiliate seed loads partners, venues, events, links, clicks, referrals, payouts, sales, refunds, and rules. It uses deterministic `fixtureId()` values from labels. Tests and both application seeds share `apps/affiliates/demo.ts`.

D1 limits statements to 100 bound values in the source's operational assumptions. The seed calculates batch size from column count and uses at most 99 values per insertion.

```ts
// apps/affiliates/db/seed.ts:56-64
async function insert<T extends Record<string, unknown>>(
  put: (rows: T[]) => Promise<unknown>,
  rows: T[],
) {
  const columns = Math.max(1, ...rows.map((row) => Object.keys(row).length));
  const size = Math.max(1, Math.floor(99 / columns));
  for (let i = 0; i < rows.length; i += size) await put(rows.slice(i, i + size));
}
```

The seed writes every timestamp explicitly. Default `now()` belongs to Worker runtime and is not available in the same way during seed execution.

The shop seed creates Better Auth users through `auth.api.createUser`. Their identifiers match the shared fixture people. `DEMO_PASSWORD` is public demo data, not a production secret.

## Atomicity map

```mermaid
flowchart TD
    A[Signup referral insert on conflict] --> B[One referral per user]
    C[Checkout unique session] --> D[One affiliate sale]
    E[Organiser deterministic id] --> F[One organiser share]
    G[Renewal unique invoice] --> H[One renewal]
    I[Refund version guard] --> J[One commission transition]
    J --> K[Unique clawback per sale and version]
    L[Payout and sales batch] --> M[Atomic claim]
    N[Unique pending payout] --> O[One active payout per partner]
    P[Finish payout and sales batch] --> Q[Atomic completion record]
```

Not every business flow is one batch. Organiser and affiliate insertion are separate. Hub publication and database commits are separate. Stripe calls and database updates are separate. Constraints close retry windows without creating distributed transactions.

**Aha:** The schema is part of the concurrency design. Application prechecks improve error messages, but unique indexes and version guards make the final decision. Removing these constraints would make duplicate queue and webhook delivery unsafe.

## Related documents

[Referral attribution](09-referral-attribution.md) uses the referral and click constraints. [Orders, refunds, and commissions](10-orders-refunds-commissions.md) uses sale and refund invariants. [Holds and payouts](11-holds-payouts.md) uses payout state and partial uniqueness.

## Next document

Continue to [Stream routes and clients](14-stream-routes-clients.md) for the durable event transport around these databases.
