# Shop application

The shop is the example host. A **host** is an application that owns user identity and sells its own products. The shop owns sign-in, event pages, ticket Checkout, the selling Stripe account, and event email. It publishes domain events through a Cloudflare Queue. A **domain event** is a small record with a stream name, a type, and a data payload. The **hub** is the private Worker that stores streams. A **stream** is an ordered event log. A **subscription** registers a wake address for a stream. A **wake** is the hub's signed notification that new data exists. **Activity** is the shared package that records each request and queue message as a step of an action. **Void** is the application framework; a **service binding** is Cloudflare's private Worker-to-Worker connection.

The shop does not wait for the affiliate service during sign-up or Stripe webhook handling. It does wait during Checkout, because it needs attribution metadata before it creates the Stripe session.

## Identity and application setup

`auth.ts` combines Better Auth's administrator and Stripe plugins. `ADMIN_EMAILS` is a comma-separated set matched in lowercase. New users receive role `admin` or `user` before insertion. The service address joins `trustedOrigins`. `AUTH_COOKIE_DOMAIN` enables cross-subdomain cookies in deployment.

The Stripe plugin creates a customer at sign-up only when `STRIPE_SECRET_KEY` exists. Plugin configuration remains present without a key so schema generation is stable. Ticket Checkout is separate because the plugin handles subscriptions, not this one-off ticket flow.

```ts
// apps/shop/auth.ts:61-79
databaseHooks: {
  user: {
    create: {
      before: async (user) => ({
        data: { ...user, role: admins.has(user.email.toLowerCase()) ? "admin" : "user" },
      }),
      // Publish it (src/published.ts): the affiliate service follows new users. A sign-up never
      // waits on that or fails because of it.
      after: async (user, ctx) => {
        const { publish } = await import("./src/published.ts");
        await publish({
          stream: SIGNUPS_STREAM,
          type: "signed-up",
          data: { userId: user.id, ref: referralFrom(ctx?.headers?.get("cookie")) },
        });
      },
    },
  },
},
```

The after-create hook dynamically imports the publisher. This keeps Worker-only code out of Void's plain Node schema preparation. The referral value comes from the `affiliate_ref` cookie.

The Stripe `onEvent` hook publishes every received event to `events/stripe`. Better Auth verifies the webhook before this hook. Publishing uses the shop queue, so the external webhook does not wait for hub delivery.

## Publish queue

`Published` is a discriminated union of `signed-up` and `stripe-event`. Each variant fixes its stream and data type. `publish()` sends the union to `queues.published`. The consumer calls `write()`, which uses Activity's `publishNow()` helper.

```ts
// apps/shop/src/published.ts:15-25
/** What the shop publishes: the stream it goes to, what it's called, and what it says. */
export type Published =
  // A new user, with the referral cookie's value if their browser had one.
  | { stream: typeof SIGNUPS_STREAM; type: "signed-up"; data: Signup }
  // An event from Stripe's webhook (Better Auth's Stripe plugin has checked its signature).
  | { stream: typeof STRIPE_STREAM; type: "stripe-event"; data: Stripe.Event };

export const publish = (event: Published) => queues.published.send(event);

/** Write an event to its stream now (the queue's consumer). */
export const write = ({ stream, type, data }: Published) => publishNow(hub, stream, type, data);
```

`maxBatchTimeout` is zero. A message is handed over immediately instead of waiting for more messages. The consumer acknowledges only after `write()` succeeds. Failure leaves the queue retry path. Activity wrappers report each message as a step.

```mermaid
flowchart LR
    A[User creation or Stripe webhook] --> Q[Published queue]
    Q --> W[write]
    W --> H[Hub followed stream]
    H --> S[Subscriber wake]
    S --> R[Read, process, acknowledge]
```

## Event pages

`src/events.ts` asks the affiliate service for on-sale events. The affiliate service owns the event, venue, and organiser records; the shop renders them. The shop calls the affiliate service's `/api/host/events` route through its typed client (`apps/shop/src/affiliates.ts`). The service returns them soonest first. `eventOnSale(id)` finds one by identifier. Display helpers format time in Coordinated Universal Time and prices with `Intl.NumberFormat`.

The home page lists events. The event detail loader returns name, description, time, location, formatted price, sold-out state, sign-in state, payment availability, and ticket ownership. A missing event causes 404. Ticket ownership checks completed Stripe Checkout Sessions for the current customer, matching event metadata and paid status.

`ensureProduct` retrieves the event's Stripe product. A `resource_missing` error triggers creation with idempotency key `shop_product_{productId}`. The tax code is `txcd_10000000`. The source comments say Stripe must confirm whether the event qualifies for that category.

## Checkout flow

The buy action has explicit failure responses.

| Condition | Response |
|---|---|
| No signed-in user | 401 |
| No `STRIPE_SECRET_KEY` | 503 |
| Event not on sale | 404 |
| No places left | 409 |
| Stripe returns no Checkout address | 502 |

The action asks the affiliate service for attribution before creating Checkout. Input includes user identifier, referral cookie, an empty promotion code, client Internet Protocol address, and event identifier. The shop has no promotion-code input in this flow, so the value is always empty. Output includes metadata and an optional promotion code.

If the affiliate service is unavailable or returns an error, the client throws and the buy action fails before Stripe Checkout exists. The buyer receives a server error, not a charged session. This makes Checkout availability depend on the affiliate service.

```ts
// apps/shop/pages/events/[id].server.ts:105-129
const session = await stripe().checkout.sessions.create({
  mode: "payment",
  managed_payments: { enabled: true },
  ...(user.stripeCustomerId
    ? { customer: user.stripeCustomerId }
    : { customer_email: user.email }),
  line_items: [
    {
      quantity: 1,
      price_data: {
        currency: event.currency,
        unit_amount: event.priceCents,
        product: event.productId,
      },
    },
  ],
  metadata: { ...attribution.metadata, [EVENT_KEY]: event.id },
  ...(attribution.promotionCode
    ? { discounts: [{ promotion_code: attribution.promotionCode }] }
    : {}),
  success_url: here.toString(),
  cancel_url: here.toString(),
});
if (!session.url) throw new HTTPException(502, { message: "Stripe gave no checkout page" });
return c.redirect(session.url as Href, 303);
```

Checkout is payment mode with Managed Payments enabled. Quantity is one. `EVENT_KEY` is `shop_event`. Success and cancellation return to the same event page. A successful redirect uses status 303.

```mermaid
sequenceDiagram
    participant U as Buyer
    participant S as Shop
    participant A as Affiliates
    participant T as Stripe
    participant H as Hub
    U->>S: Buy ticket
    S->>S: Check user, payments, event, and capacity
    S->>A: Checkout attribution request
    A-->>S: Metadata and optional discount
    S->>T: Create one-off Managed Payments Checkout
    T-->>U: Checkout page
    T->>S: Verified Stripe event
    S->>H: Publish through queue
    H->>A: Wake subscriber
```

## Followed streams

`src/followed.ts` declares two shop subscriptions.

- `shop-on-sale` follows `events/on-sale`. The affiliate service writes that stream after a venue payment completes and the event becomes sellable. Each event queues the first email batch with `after: null`.
- `shop-demo-reset` follows `events/demo-reset`. Its work resets the shop's demo state.

The wake route verifies the hub signature and queues the wake. `queues/wakes.ts` calls `followed.deal` and acknowledges after processing. Unacknowledged events are read again after failure. This gives the shop one common delivery path for service-originated events.

## Event email batches

Each email message contains the event, shop site address, and last processed user identifier. `BATCH` is 50. The query selects users in ascending identifier order, excluding rows with an email opt-out. It applies `id > after` when continuing.

```ts
// apps/shop/queues/event-emails.ts:29-38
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

Every recipient gets event details, ticket link, and a signed unsubscribe link. If the batch has 50 users, the consumer queues another message with the final identifier. It then acknowledges the current message. A failed send throws before acknowledgement, so the batch retries. Duplicate email remains possible after a partial batch failure.

`EMAIL_LINK_SECRET` signs the user identifier with Hash-based Message Authentication Code and Secure Hash Algorithm 256. The unsubscribe address carries `u` and `s` query values. Verification uses Web Crypto's constant-time comparison. A user does not need to sign in to unsubscribe.

## Database and supporting files

The shop database contains Better Auth tables, Stripe plugin tables, and `email_opt_outs`. Five migrations build that state. `db/seed.ts` loads shared demo fixtures. `src/demo-accounts.ts` supports deterministic demo sign-in. `src/demo-reset.ts` restores shop state after a hub event.

Pages include home, event detail, unsubscribe, layout, and error rendering. The Activity middleware wraps application work. The stream route authorizes a viewer before passing reads to the hub. `void.config.ts` defines public address, service bindings, queues, email, and Cloudflare deployment settings.

**Aha:** The shop uses direct calls only when it needs an immediate answer. Checkout and event listing need response data. Sign-up and Stripe notifications need durable eventual processing. The code chooses a queue-backed stream for the second group instead of making users and Stripe wait.

## Related documents and next step

Read [Architecture](02-architecture.md) for Worker boundaries. [Referral attribution](09-referral-attribution.md) follows the cookie into the service. [Orders, refunds, and commissions](10-orders-refunds-commissions.md) continues the Stripe path. Continue to [Affiliates application](04-affiliates-application.md).

## Next document

Continue to [Affiliates application](04-affiliates-application.md).
