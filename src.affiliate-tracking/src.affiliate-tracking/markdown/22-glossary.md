# Glossary

This glossary defines the domain, stream, money, security, and development terms used in the exploration. Definitions reflect behavior at commit `0448ca2907a1a730317ed85576341f206408802b`.

## Application and architecture terms

| Term | Definition |
|---|---|
| **Host** | An application that owns users and sells products. The example shop is the host. |
| **Affiliate service** | The Worker that owns partners, referrals, commission, refunds, and payouts. It has no independent identity database. |
| **Shop** | The example host Worker. It owns Better Auth, event pages, ticket Checkout, and event email. |
| **Hub** | The private Worker that owns stream content, subscriptions, marks, and wake signing. It has no public address. |
| **Worker** | A Cloudflare compute application that handles requests and bindings. The repository has shop, affiliate, and hub Workers. |
| **Service binding** | A Cloudflare connection through which one Worker calls another without a public browser address. |
| **D1** | Cloudflare's SQLite database service used by the shop and affiliate service for separate business databases. |
| **Durable Object** | A Cloudflare object with a stable identity and serialized state access. Streams and subscription records use Durable Objects. |
| **Durable state** | Void's typed state abstraction backed by an object's SQLite storage. Directory and subscription methods use it. |
| **Void** | The application framework used for routes, identity, queues, schedules, email, databases, and deployment. |
| **Zod** | The schema library used for runtime input and output validation and TypeScript type inference. |
| **Drizzle** | The Object-Relational Mapping layer used to declare schemas and construct D1 statements. |
| **Activity pane** | The browser interface that folds Activity events into actions and steps. |
| **Control plane** | The Activity and outcome streams that explain work and saved results. It is separate from business payload streams. |
| **Data plane** | The business operations and records that implement referrals, ticket sales, and payouts. |

## Identity and security terms

| Term | Definition |
|---|---|
| **Better Auth** | The shop's authentication framework. It owns users, sessions, administrator roles, impersonation, and Stripe hooks. |
| **Administrator** | A host user with role `admin`. Administrator status comes from Better Auth, not from a partner row. |
| **Partner** | A host user with a `partners` row. Active status controls referral and payout capabilities. |
| **Affiliate** | A partner with role `affiliate` who can receive credit for bringing buyers. |
| **Organiser** | A partner with role `organiser` who receives a percentage of tickets for their event. |
| **Venue contact** | A partner with role `venue` who receives payment for hosting an event. |
| **Impersonation** | Better Auth's administrator feature for viewing the program as another user. `impersonatedBy` records the administrator. |
| **Bearer token** | A credential carried in an `Authorization: Bearer` header. Host and hub Worker calls use shared bearer tokens. |
| **`AFFILIATES_HOST_TOKEN`** | The shared secret for direct shop-to-affiliate `/api/host/*` calls. |
| **`HUB_TOKEN`** | The shared secret for ordinary Worker-to-hub calls. It does not identify a browser user. |
| **Callback token** | A subscription-specific signed token required for wake acknowledgement. It carries generation and expiry claims. |
| **Wake generation** | A monotonically increasing subscription number used to reject stale callbacks. |
| **Ed25519** | The public-key signature algorithm used to sign hub wake bodies. |
| **Hash-based Message Authentication Code** | The keyed authentication mechanism used for callback tokens and unsubscribe signatures. |
| **Secure Hash Algorithm 256** | The hash function used for callback tokens, configuration hashes, Internet Protocol hashes, and deterministic identifiers. |
| **Internet Protocol hash** | A salted Secure Hash Algorithm 256 digest of an address. Raw addresses are not stored in click or attribution records. |
| **Referral cookie** | The `affiliate_ref` cookie containing a partner identifier and optional link identifier. It lasts 30 days. |
| **SameSite Lax** | The cookie mode used for referral attribution. Browser JavaScript cannot read the cookie. Secure addresses require secure transport. |
| **Unsubscribe signature** | A keyed signature of a shop user identifier. It authorizes the `stop` action without requiring sign-in. |

## Stream and subscription terms

| Term | Definition |
|---|---|
| **Durable Streams** | The append-only stream protocol used for domain events, Activity events, and outcome changes. |
| **Stream** | An ordered sequence of events addressed by a path. One hub `Streams` object owns each stream. |
| **Read stream** | A stream read directly by pages or Workers. Activity append does not perform subscriber lookup. |
| **Followed stream** | A stream whose appends notify subscriptions. Domain events use followed streams. |
| **Offset** | An opaque position token used to resume reads and acknowledgements. `-1` means the stream start. |
| **Tail offset** | The offset after the latest event currently observed by a stream or subscription. |
| **Acknowledged offset** | The position through which a subscriber has completed and acknowledged work. |
| **Zero offset** | The fixed token representing an empty stream tail. |

```ts
// packages/streams/src/subscription.ts:16-25
export const DEFAULT_LEASE_MS = 30_000;
export const MIN_LEASE_MS = 1_000;
export const MAX_LEASE_MS = 10 * 60_000;
export const ZERO_OFFSET = "0000000000000000_0000000000000000";
const BEFORE_FIRST = "-1";
const MAX_RETRY_MS = 60_000;
const DELIVERY_MS = 10_000;
```

| Term | Definition |
|---|---|
| **Subscription** | Durable configuration and cursor state connecting one consumer to one or more streams. |
| **Explicit link** | A subscription link to a stream named directly in configuration. Existing history starts at the current tail. |
| **Glob link** | A subscription link created by a pattern. A newly discovered stream starts with earlier events pending. |
| **Glob `*`** | A pattern operator matching exactly one path part. |
| **Glob `**`** | A pattern operator matching zero or more path parts recursively. |
| **Directory shard** | A Durable Object holding links for one first path segment. Broad patterns use the `~` shard. |
| **Wake** | A replaceable notification that a subscription has pending stream data. It does not carry the business payload itself. |
| **Webhook subscription** | A subscription that sends signed wakes to an application-supplied HyperText Transfer Protocol address. |
| **Pull-wake subscription** | A subscription that writes wake events to a separate stream for workers to claim. |
| **Lease** | The period during which a wake holder must acknowledge or renew work before another wake can start. |
| **Wake snapshot** | The stream tails captured when a wake was created. An immediate `done` response acknowledges these positions. |
| **Fencing** | Rejection of an old wake identifier or generation so stale work cannot advance current cursors. |
| **Ahead outcome** | An acknowledgement failure caused by reading beyond the subscription's observed tail. The client retries with the wake snapshot. |
| **Stale outcome** | An acknowledgement result indicating that a newer wake owns the work or the subscription is gone. |
| **Recheck** | Daily comparison of named-stream tails with acknowledged offsets to repair missed notifications. |
| **Mark** | A saved stream tail before a marked append. The hub retains 30 marks for bounded recent reads. |
| **Recent read** | A read from the oldest retained mark, or from `-1` when no marks exist. |
| **Server-Sent Events** | The browser live-read mode used by the Activity pane. Authorization occurs when the connection opens. |
| **Long poll** | A read that waits for new data before completing. It is supported by the underlying stream protocol. |

## Event and Activity terms

| Term | Definition |
|---|---|
| **Domain event** | A business fact carried in a `Published` envelope on a followed stream. |
| **`Published` envelope** | The common event shape with `id`, `type`, `data`, and nullable `activity`. |
| **Activity trace** | The `actionId` and viewer identifiers carried through requests, queues, and published events. |
| **Action** | A user-, Stripe-, or clock-initiated unit of work composed of one or more steps. |
| **Step** | One request, queue message, scheduled run, email failure, or subscriber unit within an action. |
| **Queued step** | Work accepted for later execution. A late queued event cannot replace a later step state in the pane. |
| **Running step** | Work currently executing. Any queued or running step makes the action running. |
| **Failed step** | Work that threw or returned a failed response. Any failed step makes the action failed until retry updates it. |
| **Outcome** | A Durable State upsert of a saved sale, payout, partner, link, referral, or event. |
| **State stream** | The `state/{viewer}` stream carrying outcome changes for one viewer. |

```ts
// packages/activity/src/model.ts:11-12,43-58
export const StepStatus = z.enum(["queued", "running", "done", "failed"]);
export type StepStatus = z.infer<typeof StepStatus>;
```

Activity events use `started` and `step`. They are not domain facts. Their delivery is best effort.

## Attribution and sales terms

| Term | Definition |
|---|---|
| **Click** | A recorded visit through an active partner link. Automated requests do not create clicks. |
| **Click deduplication** | The application rule allowing one click per partner and Internet Protocol hash within 24 hours. |
| **Campaign** | Optional text attached to a short link for organization and reporting. |
| **Referral** | The durable link between one host user and one partner. `referrals.userId` is unique. |
| **Referral source** | `signup`, `promo_code`, or `checkout`, describing how attribution was established. |
| **Conversion** | The first paid affiliate sale that sets `convertedAt` on a referral. |
| **Promotion code** | A Stripe code created for an approved partner. Actual paid usage takes priority over metadata attribution. |
| **Self-referral** | A sale whose buyer email or Internet Protocol hash matches the partner. It remains pending for review. |
| **Sale** | A ledger row representing Checkout, renewal, organiser share, venue cost, bonus, or clawback. |
| **Checkout sale** | A `checkout` row created from a paid Stripe Checkout Session. Its session identifier is unique. |
| **Renewal sale** | A `renewal` row created from an eligible paid invoice. Its invoice identifier is unique. |
| **Organiser share** | An `organiser` row calculated from ticket price before tax and event `organiserPct`. |
| **Venue sale** | A `venue` row created during event booking and approved immediately for the venue payee. |
| **Bonus** | An administrator-created approved positive commission row with a required note. |
| **Clawback** | An approved positive or negative adjustment linked to a refunded sale and refund version. Usually negative after a refund. |
| **Pending sale** | A sale waiting for hold release or administrator review. |
| **Approved sale** | A sale eligible for settlement and a future payout claim. |
| **Paying sale** | A sale claimed by one pending payout. |
| **Paid sale** | A sale whose payout finished as sent or manual. Manual status does not prove external receipt. |
| **Refunded sale** | A fully refunded ordinary sale before payout. It no longer counts as a sold ticket. |
| **Rejected sale** | A sale rejected by an administrator and excluded from payable commission. |

## Commission and money terms

| Term | Definition |
|---|---|
| **Minor currency units** | Integer amounts such as cents. Field names use `Cents` even for currencies other than United States dollars. |
| **`amountCents`** | What the customer paid after discounts, including tax when Stripe added it. |
| **`netCents`** | The price before collected tax. Commission and organiser shares use this base for Checkout sales. |
| **`commissionCents`** | Current commission after unpaid-sale refund adjustments. |
| **`grossCommissionCents`** | Commission before refund adjustments. It remains the recalculation base. |
| **Commission rule** | An active percentage or fixed calculation selected for one sale item. |
| **Specificity** | Rule priority based on partner and product matching. Partner plus product is most specific. |
| **Monthly tier** | A rule activated when `minMonthlySales` is reached in the current Coordinated Universal Time month. |
| **Per-customer cap** | A maximum commission earned under one rule for one lowercase customer email. |
| **`commissionDetail`** | Stored line-level evidence containing rule, product, base, and resulting commission. |
| **Recurring months** | The period after the first sale during which renewals can earn commission. The default is 12. |
| **Hold period** | `AFFILIATES_HOLD_DAYS`, the age before eligible pending sales become approved automatically. |
| **Review required** | A partner setting that prevents automatic hold release for every sale. |
| **Open dispute** | A dispute that reduces or holds commission until closed. A won dispute contributes zero taken amount. |
| **Refund version** | A counter incremented whenever a sale's refunded amount changes. It guards concurrent reversal updates. |

## Payout terms

| Term |Definition |
|---|---|
| **Payout** | One persistent transfer or manual-payment record covering claimed sales for one partner. |
| **Payout currency** | `AFFILIATES_PAYOUT_CURRENCY`, the target currency used for settlement and transfer. |
| **Settlement** | Conversion of approved commission into `payoutCents` and `payoutCurrency`. |
| **`fxSource`** | The Stripe balance transaction supplying the settled exchange rate for a foreign-currency sale. |
| **Minimum payout** | `AFFILIATES_MIN_PAYOUT_CENTS`, the minimum positive settled sum required for a new payout. |
| **Claim** | The database batch that creates a payout and marks its sales `paying`. |
| **Pending payout** | The single active payout allowed for one partner by the partial unique index. |
| **Top-up** | Money added to the payouts Stripe account before a Connect transfer. |
| **Transfer group** | `affiliates_payout_{payoutId}`, used to find an earlier transfer before creating another. |
| **`batchKey`** | The stable payout key used in Stripe idempotency keys. |
| **Transfer start** | `transferStartedAt`, after which refunds create clawbacks instead of releasing the payout. |
| **Sent payout** | A payout with a completed Stripe transfer. |
| **Failed payout** | A payout released before transfer because a claimed sale was refunded. Its sales return for later claiming. |
| **Manual payout** | A payout completed without Connect or a payouts key. An administrator must pay externally. |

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

These metadata keys connect a host Checkout to later affiliate and organiser sale handling.

## Event and venue terms

| Term | Definition |
|---|---|
| **Venue** | The online event location with capacity and booking price. |
| **Event** | A scheduled offering linked to one venue, organiser, product, price, and time range. |
| **Booking** | Creation of an event and its approved venue sale in one database batch. |
| **On sale** | An event with non-null `onSaleAt` and an end later than the service clock. |
| **`placesLeft`** | Venue capacity minus non-refunded organiser ticket rows, clamped to zero. |
| **On-sale event** | The `OnSale` payload containing a complete public event snapshot for shop email. |
| **Capacity race** | Concurrent Checkout creation after a stale availability check. Current code has no reservation. |

## Development and operations terms

| Term | Definition |
|---|---|
| **`vp`** | The Vite+ command used for tasks, development servers, checks, and tests. |
| **`pnpm`** | The workspace package manager, pinned to version 12.18.0. |
| **Continuous Integration** | The automated check workflow that runs lint, type checks, streams tests, and development tests. |
| **Development test project** | The 31 tests using real local applications, streams, queues, and fixtures. |
| **Streams test project** | External protocol conformance plus six repository subscription behavior tests. |
| **Stripe test project** | Four tests using real Stripe test accounts and webhooks. |
| **Fixture** | Shared deterministic demo data in `apps/affiliates/demo.ts`. |
| **`fixtureId()`** | The deterministic fixture-only identifier function based on Fowler–Noll–Vo hashing. |
| **Demo reset** | Destructive restoration of fixture state, enabled only by `AFFILIATES_DEMO` or test setup. |
| **`.e2e` copy** | The retained application copy used to speed repeated test runs while isolating local data. |
| **`void.lock.json`** | The deployment resource record committed after Cloudflare deployment changes. |
| **Atomic deployment flag** | The shop-specific `--atomic` step in the hub migration plan for removing moved Durable Objects. |

## Model relationships at a glance

```mermaid
flowchart TD
    U[Host user] --> R[Referral]
    P[Partner] --> R
    P --> L[Link]
    L --> C[Click]
    R --> S[Checkout sale]
    S --> D[Commission detail]
    S --> K[Clawback]
    S --> Y[Payout]
    E[Event] --> O[Organiser share]
    V[Venue] --> E
    E --> O
    Y --> O
    O --> K
```

## Status relationships at a glance

```mermaid
stateDiagram-v2
    [*] --> Pending
    Pending --> Approved: Hold release or administrator
    Pending --> Rejected: Administrator
    Pending --> Refunded: Full refund
    Approved --> Paying: Payout claim
    Paying --> Paid: Sent or manual finish
    Paying --> Approved: Release before transfer
    Refunded --> Pending: Won dispute before payout
    Paid --> Paid: Later adjustment uses clawback
```

**Aha:** An offset and a payout serve the same architectural purpose at different layers. Each records how far durable work has progressed. Retries resume from that record instead of assuming that one process completed every side effect.

## Related documents

[System overview](00-overview.md) introduces the main components. [Domain and event models](08-domain-event-models.md) explains event families. [Orders, refunds, and commissions](10-orders-refunds-commissions.md) defines the financial state transitions.

## Next document

Return to the [reading index](README.md) to revisit any document with these terms in place.
