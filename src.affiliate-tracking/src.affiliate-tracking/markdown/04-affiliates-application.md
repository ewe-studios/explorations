# Affiliates application

The affiliate service owns the program, not host identity. The **program** means partner membership, referral links, click and sale attribution, commission rules, and payouts. A **host** is an application that owns user identity. The service resolves shop sessions through a **service binding**, Cloudflare's private Worker-to-Worker connection. It stores business data in its own **D1** database, Cloudflare's SQLite database service. Its routes cover referrals, host queries, hub wakes, Stripe payout webhooks, and stream reads. The **hub** is the private Worker that stores streams. A **stream** is an ordered event log. A **wake** is the hub's signed notification that new data exists. **Activity** is the shared action and step reporting package. Its two pages serve partners and administrators.

## Request identity and access

`middleware/01.user.ts` skips user resolution for authentication forwarding, referral links, host calls, Stripe webhooks, and hub wakes. Other requests call `currentUser` once. That function forwards `/api/auth/get-session` to the shop with the original cookie headers.

A missing cookie or unsuccessful response produces no user. Page requests without a user redirect to the shop with a `redirect` return address. `/admin` requires role `admin` and returns 403 otherwise. Better Auth impersonation lets an administrator view as another user.

```ts
// apps/affiliates/src/access.ts:10-24
export function requireUser(c: CloudContext): User {
  const user = c.get("shopUser");
  if (!user) throw new HTTPException(401, { message: "Sign in first" });
  return user;
}

/** The signed-in user's partner record, active; its IP is remembered for the self-referral check. */
export async function requirePartner(c: CloudContext): Promise<{ user: User; partner: Partner }> {
  const user = requireUser(c);
  const partner = await partnerForUser(user.id);
  if (!partner || partner.status !== "active")
    throw new HTTPException(403, { message: "Not an active partner" });
  await notePartnerIp(partner.id, await requestIpHash(c.req.raw));
  return { user, partner };
}
```

`requirePartner` also records the current salted Internet Protocol hash. The fraud logic can compare later buyer hashes with known partner hashes. Middleware places recent Activity data into shared page state. Hub failure returns null rather than preventing the page from rendering.

## Host client and host routes

The client code lives in the `affiliates` package, but the shop Worker uses it. The affiliate Worker owns the `/api/host/*` routes. This section covers both sides of that one boundary: the client the host calls, and the routes this application exposes.

`affiliates(binding, token)` creates a typed host client. It sends JavaScript Object Notation with a bearer token and Activity trace headers. Input is parsed before the request. Output is parsed after a successful response. Errors include path, status, and response text. There is no retry or timeout in this client; a slow or unavailable affiliate service fails the caller.

Only two direct operations remain in the client.

- `checkout()` calls `/api/host/checkout`.
- `events()` calls `/api/host/events` with an empty object.

`middleware/01.host-api.ts` applies Hono bearer authentication only to `/api/host/*`. The same `AFFILIATES_HOST_TOKEN` must exist in both applications. Other routes use their own trust checks.

The events route returns `eventsOnSale()` soonest first. These events have paid venues and remaining capacity. The checkout route resolves a partner, event metadata, buyer hash, link identifier, and discount.

```ts
// apps/affiliates/routes/api/host/checkout.ts:16-54
export const POST = defineHandler.withValidator({ body: CheckoutInput })(async (_c, { body }) => {
  const referral = parseReferral(body.ref);
  const fromUser = body.userId ? await referringPartner(body.userId) : null;
  const fromCookie = !fromUser && referral ? await activePartner(referral.partnerId) : null;
  const [typed] = body.promoCode
    ? await db
        .select()
        .from(partners)
        .where(
          and(
            eq(partners.promoCode, body.promoCode.toUpperCase()),
            eq(partners.status, "active"),
            eq(partners.role, "affiliate"),
          ),
        )
        .limit(1)
    : [];
  const partner: Partner | null = typed ?? fromUser ?? fromCookie;

  const metadata: Record<string, string> = {};
  if (body.userId) metadata[META.userId] = body.userId;
  // The event it's for: its organiser's share (src/sales.ts), whoever brought the buyer.
  if (body.eventId && (await ticketTerms(body.eventId))) metadata[META.eventId] = body.eventId;
  if (!partner) return { metadata, promotionCode: null } satisfies CheckoutOutput;
  metadata[META.partnerId] = partner.id;
  metadata[META.source] = typed ? "promo_code" : fromUser ? "referral" : "cookie";
  const ipHash = await hashIp(body.ip);
  if (ipHash) metadata[META.buyerIpHash] = ipHash;
  if (fromCookie && referral?.linkId) {
    const [link] = await db
      .select({ id: links.id })
      .from(links)
      .where(and(eq(links.id, referral.linkId), eq(links.partnerId, partner.id)))
      .limit(1);
    if (link) metadata[META.linkId] = link.id;
  }
  // The partner's buyer discount, made when they were approved: pass as discounts[0].promotion_code.
  return { metadata, promotionCode: partner.promoCodeId } satisfies CheckoutOutput;
});
```

Attribution priority is typed promotion code, existing user referral, then referral cookie. The event is included only when `ticketTerms` finds it. The webhook later checks actual paid values instead of trusting metadata alone.

Two event keys coexist. The shop adds `shop_event` for its own ticket-ownership checks. The affiliate service adds `affiliate_event_id` only when ticket terms exist. Sale handling reads the affiliate key to create the organiser share. When no terms exist, the affiliate sale is still recorded but no organiser share is created.

## Referral redirect

`/r/{slug}` first looks for an active short link whose partner is active. It then tries an active partner code. Unknown or inactive links redirect to the host home. The destination retains original query values unless the target already defines a key.

Automated previews and crawlers do not record clicks or receive a referral cookie. Human requests record at most one click per Internet Protocol hash, partner, and 24-hour period. Missing hashes do not participate in that deduplication lookup.

```ts
// apps/affiliates/routes/r/[slug].ts:73-95
export const GET = defineHandler(async (c) => {
  const url = new URL(c.req.url);
  const found = await resolve(c.req.param("slug") ?? "");
  const target = new URL(found?.destination ?? "/", env.HOST_SITE_URL);
  for (const [key, value] of url.searchParams)
    if (!target.searchParams.has(key)) target.searchParams.append(key, value);
  c.header("cache-control", "private, no-store");
  c.header("referrer-policy", "strict-origin-when-cross-origin");
  if (found && !isAutomated(c.req.raw)) {
    // Counted before the visitor is sent on (one small write), so it's there when they arrive.
    await recordClick(c.req.raw, found);
    // 30 days, for the parent domain so the host's site gets it too.
    setCookie(c, REF_COOKIE, referralValue(found), {
      path: "/",
      maxAge: 60 * 60 * 24 * 30,
      sameSite: "Lax",
      httpOnly: true,
      secure: url.protocol === "https:",
      domain: env.AFFILIATES_COOKIE_DOMAIN,
    });
  }
  return c.redirect(target.toString() as Href, 302);
});
```

The cookie lasts 30 days. Browser JavaScript cannot read it. It uses SameSite Lax and is secure on HyperText Transfer Protocol Secure addresses. Its literal name is `affiliate_ref`, and its value is `partnerId` or `partnerId.linkId`. The parent domain lets the shop read it. The response uses `private, no-store` and `strict-origin-when-cross-origin`.

```mermaid
sequenceDiagram
    participant V as Visitor
    participant A as Affiliates
    participant D as D1
    participant S as Shop
    V->>A: Open /r/partner-code
    A->>D: Resolve active partner or link
    A->>D: Record click if new for hash and day
    A-->>V: Referral cookie and 302
    V->>S: Follow redirect with cookie
    S->>A: Sign-up or checkout carries referral value
```

## Partner page

The root page loads the signed-in user's partner record, links, 30-day statistics, earnings, payout countries, and payee event totals. An administrator without a partner record or impersonation goes to `/admin`. Only active partners record their current Internet Protocol hash.

The `apply` action inserts a pending affiliate with a generated code and terms version `2026-11-22`. An existing affiliate returns 409. An organiser or venue contact cannot also apply.

Other actions are `createLink`, `archiveLink`, and `connect`. Link actions require an active partner. Connect requires payout Stripe configuration. It validates the two-letter country against available payout countries. Account creation uses idempotency key `affiliates_account_{partnerId}`. Stripe Express onboarding returns to the partner page.

## Administrator page

The administrator loader runs its main queries concurrently. It returns affiliates, other payees, up to 200 sales, up to 200 payouts, commission rules, 30-day statistics, event figures, booking choices, and optional short links. A `partner` query filters sales and payouts. A `links` query loads one partner's links.

| Action | Effect |
|---|---|
| `resetDemo` | Restores service fixtures and publishes the shop reset event on a demo site |
| `bookEvent` | Creates an event and queues venue payment |
| `addOrganiser` | Finds a shop user by email and adds an organiser |
| `addVenue` | Finds the contact and adds a venue |
| `changePartner` | Updates status or terms and ensures a promotion code after activation |
| `changeSale` | Moves an unpaid non-clawback sale among pending, approved, and rejected |
| `bonus` | Inserts an approved bonus in payout currency |
| `addRule` | Adds a global or partner-specific commission rule |
| `retireRule` | Deactivates a rule without changing past commission |
| `runPayouts` | Queues one payout per selected or eligible partner |

```ts
// apps/affiliates/pages/admin/index.server.ts:130-136
changePartner: defineHandler.withValidator({ body: partnerChange })(async (c, { body }) => {
  const { id, ...change } = body;
  const [row] = await db.update(partners).set(change).where(eq(partners.id, id)).returning();
  if (!row) throw new HTTPException(404, { message: "No such partner" });
  if (change.status === "active") await ensurePromotionCode(row);
  await partnersWritten([row.id]);
}),
```

Sale changes exclude clawbacks and only allow pending, approved, or rejected current states. Approval sets `approvedAt`. Other transitions clear it. Invalid transitions return 409.

## Followed work and supporting components

`src/followed.ts` declares `affiliates-signups` and `affiliates-stripe`. Sign-up work calls `recordSignupReferral`, which stores the user-to-partner mapping used later at Checkout. Stripe work calls `stripeEvent`, which creates sales, computes commission, and applies refunds or clawbacks. Both use the shared wake and acknowledgement path.

The service also has queues for on-sale publication, payouts, and wakes. `venuePaid()` writes `events/on-sale` after a venue payment completes and the event becomes sellable. The daily cron handles holds and unfinished payouts. A hold is the waiting period before a pending sale becomes payable; unset `AFFILIATES_HOLD_DAYS` means an administrator approves every sale. Components cover charts, copy buttons, impersonation, actions, badges, forms, tables, and tabs. `outcomes.ts` publishes state changes used by tests and pages.

```mermaid
flowchart TD
    U[Shop-authenticated user] --> P{Role and partner state}
    P -->|Admin| A[Admin actions]
    P -->|Active partner| B[Partner links, statistics, and payout setup]
    P -->|Other user| C[Application page]
    A --> D[(Program D1)]
    B --> D
    C --> D
    H[Hub events] --> F[Followed sign-up and Stripe work]
    F --> D
```

**Aha:** The service has no local identity database but still has fine-grained roles. Better Auth supplies user and administrator identity. The service's `partners` table supplies program membership and status. Keeping those concerns separate lets suspension affect earning without disabling the host account.

## Related documents and next step

Read [Shop application](03-shop-application.md) for host calls. [Referral attribution](09-referral-attribution.md) expands the referral lifecycle. [Authentication and security](15-authentication-security.md) covers every trust boundary. Continue to [Hub application](05-hub-application.md).

## Next document

Continue to [Hub application](05-hub-application.md).
