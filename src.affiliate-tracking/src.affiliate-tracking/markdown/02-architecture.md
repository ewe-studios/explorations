# Architecture

The system has three trust zones. Each zone boundary has its own credential. Browser requests to either public application rely on the shared parent-domain session cookie. Direct shop-to-service host calls carry `AFFILIATES_HOST_TOKEN`. Every Worker-to-hub call carries `HUB_TOKEN`, except a subscriber answering a wake with that wake's own callback token.

The shop owns host identity and ticket sales. The affiliate service owns program records and money rules. The hub owns streams and subscriptions without application knowledge. Typed contracts and shared tokens connect the zones.

## Component boundaries

| Component | Owns | Deliberately does not own |
|---|---|---|
| `apps/shop` | Users, Better Auth, events pages, ticket Checkout, selling Stripe account, and event email | Partner ledgers, commissions, and subscription storage |
| `apps/affiliates` | Partners, referrals, sales, refunds, disputes, commissions, holds, payouts, and program pages | Host users, passwords, ticket money, and stream storage |
| `apps/hub` | Durable streams, marks, subscription cursors, wake signing, and rechecks | Users, orders, partner rules, and application bindings |
| `packages/activity` | Action model, progress wrappers, viewer authorization, event bus, and Activity pane | Business state and durable ledgers |
| `packages/streams` | Stream protocol composition, subscriptions, glob matching, wake verification, and leases | Application event meaning |

The shop and affiliate service have separate D1 databases. The hub uses Durable Objects instead. Service bindings connect the Workers. Public browser traffic reaches the shop and affiliate service. The hub has no public address.

```mermaid
flowchart LR
    B[Browser] --> S[Shop Worker]
    B --> A[Affiliates Worker]
    S -->|Typed host calls and shared token| A
    S -->|Hub token and service binding| H[Hub Worker]
    A -->|Hub token and service binding| H
    H -->|Signed wake| S
    H -->|Signed wake| A
    S --> SD[(Shop D1)]
    A --> AD[(Affiliates D1)]
    H --> O[Durable Objects]
```

The two public applications share a parent cookie domain. The affiliate service can ask the shop's Better Auth who owns a session. The shop can also read the referral cookie set by the affiliate service.

## Two different call contracts

The host contract defines calls between shop and affiliate service. `AFFILIATES_HOST_TOKEN` protects direct `/api/host/*` calls. The contract uses Zod schemas, so routes and client share input and output types.

```ts
// apps/affiliates/src/host-contract.ts:37-52
export const CheckoutInput = z.object({
  userId: userId.nullable(),
  ref,
  /** A promotion code the customer typed, if the host lets them. */
  promoCode: z.string().trim().max(64).nullable(),
  /** The buyer's IP, for the self-referral check (only its salted hash is kept). */
  ip: z.string().max(64).nullable(),
  /** The event the ticket is for (events()): its organiser gets their share of it. */
  eventId: z.string().max(64).nullable().default(null),
});
export const CheckoutOutput = z.object({
  /** Add to the Checkout Session's metadata (and a subscription's). */
  metadata: z.record(z.string(), z.string()),
  /** The partner's buyer discount: a Stripe promotion code id for discounts[0].promotion_code. */
  promotionCode: z.string().nullable(),
});
```

`ref` carries the referral cookie value. `userId` is nullable because a direct caller can request attribution without a signed-in user. The example shop passes the signed-in user identifier. The comment's "subscription" covers hosts that use Stripe subscription Checkout; this shop sells one-off tickets.

The hub contract is separate. It defines append, recent, and publish. Every hub call uses `HUB_TOKEN`, unless it is a subscriber answering a wake with the wake's own credential. A **wake** is a signed hub-originated call to a subscriber route saying that a followed stream has data past the subscriber's acknowledged position. The wake does not carry the business payload.

```ts
// apps/hub/src/contract.ts:17-33
export const AppendInput = z.object({
  streams: z.array(Stream).min(1),
  events: z.array(z.unknown()).min(1),
  mark: z.boolean().default(false),
});
export const AppendOutput = z.object({ appended: z.literal(true) });

/** A stream from its oldest mark kept (its start if it has none) to where it ends now. */
export const RecentInput = z.object({ stream: Stream });
export const RecentOutput = z.object({ events: z.array(z.unknown()), offset: z.string() });

/**
 * Add one event to a stream others follow, made if it isn't there, and tell its subscribers.
 * Answers with where the stream now ends and the subscriptions told.
 */
export const PublishInput = z.object({ stream: Stream, event: z.unknown() });
export const PublishOutput = z.object({ offset: z.string(), subscribers: z.array(z.string()) });
```

Append writes the same event array to one or more **read streams**. A read stream is written for direct readers and skips subscriber lookup. Publish appends one event to a **followed stream** and identifies notified subscriptions. A followed stream is written for consumers that follow it. The distinction is which function the writer calls, not a stream flag.

A **mark** is a retained earlier tail offset. Recent reads start at the oldest retained mark, which bounds their history.

## Streams inside the hub

The hub composes `@durable-streams/server-cloudflare` with the shared subscription package. Cross-Origin Resource Sharing is disabled because browsers never call the hub directly. Authentication returns undefined because the outer middleware already checks the Worker token.

```ts
// apps/hub/src/streams.ts:27-40
// Who may call is decided by the middleware (the workers' token). Saying so here also stops
// anything caching what's read.
const streams = createStreams({
  root: ROOT,
  streams: createStreamsHandler({ cors: false, auth: () => undefined }),
  subscriptions: Subscriptions,
  directory: Directory,
  signing: Signing,
});

const bindings = env as never;

/** A request to the streams, already allowed. */
export const serve = (request: Request) => streams.handle(request, bindings);
```

The hub has five Durable Object classes. `Streams` stores stream content. `Directory` resolves names and patterns. `Subscriptions` stores cursors and deliveries. `Signing` stores wake-signing keys. `Marks` stores positions for recent reads.

A read stream bypasses subscriber lookup. This matters for high-volume Activity updates. A followed stream uses `streams.append`, which finds subscriptions whose acknowledged offsets are behind. Pattern matching is a glob over path parts: a subscription to `events/*` matches `events/signups` but not `events/shop/signups`.

## Event flow versus direct calls

Sign-up no longer uses a direct host call. The shop publishes to `events/signups`. The affiliate service subscribes, receives a signed wake, reads new events, records referrals, and acknowledges. Current source wires Stripe events through the same pattern. On-sale and demo-reset events travel from the affiliate service to the shop. The latest commit still marks the complete hub integration as work in progress.

Checkout remains a direct call because the shop needs an immediate answer. It asks for metadata and an optional promotion code before creating Stripe Checkout. Event listing is also a direct query because pages need current events.

```mermaid
sequenceDiagram
    participant U as Host user
    participant S as Shop
    participant H as Hub
    participant A as Affiliates
    U->>S: Sign up
    S->>H: Publish events/signups
    H-->>S: Offset and subscribers told
    H->>A: Signed wake
    A->>H: Read after acknowledged offset
    H-->>A: New sign-up events
    A->>A: Record referral
    A->>H: Acknowledge new offset
```

The wake is not the business payload. The hub stores the payload until the subscriber reads it. The subscriber acknowledges through the subscription's own callback route, not through the append, recent, or publish operations. A wake holds a **lease**: a limited time in which the subscriber must acknowledge or renew. An unacknowledged wake can be sent again after its lease expires. A daily recheck looks for subscribers whose acknowledged offsets lag behind stream tails.

## Activity control plane

The Activity package wraps queues, scheduled work, and email. Those wrappers emit action and step events. Pages read an initial set of actions and follow a viewer stream for changes. Each application decides which streams the signed-in viewer may read before passing the read to the hub.

The hub does not know viewers. It sees stream names and a valid Worker token. Authorization therefore belongs to the application route. An administrator can have a broader view than an ordinary viewer without giving the hub any user model.

## Money and external service boundaries

The shop's selling Stripe account handles ticket payments and tax. The affiliate service's payout Stripe account handles Connect top-ups and transfers. Commission uses ticket price rather than added tax. This split comes from Stripe's Managed Payments and Connect constraint.

Stripe events cross the shop's Better Auth webhook first. That webhook belongs to the `@better-auth/stripe` plugin, which verifies the selling account's Stripe signature. Development tests hold the run's webhook secret locally and sign synthetic events with it. Stripe test mode produces real test-mode events. Live Stripe keys and webhooks are not configured at the explored commit.

**Aha:** The hub protocol separates notification from payload transfer. A wake tells a Worker that its acknowledged position is behind. The Worker still reads and acknowledges through the stream protocol. This makes delivery progress durable and gives one recovery path for process failure and restart.

## Related documents and next step

Read the [Repository map](01-repository-map.md) for package ownership. [Hub application](05-hub-application.md) details the stream objects. [Streams package](07-streams-package.md) explains subscriptions. Continue to [Shop application](03-shop-application.md) for the host side.

## Next document

Continue to [Shop application](03-shop-application.md).
