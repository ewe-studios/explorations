# Referral attribution

Attribution starts with a partner link and ends with a durable referral or paid-sale commission. The implementation separates click tracking, cookie transport, signup recording, checkout metadata, and actual Stripe discounts.

## Links and partner codes

A partner has a default code in `/r/{code}`. `codeFor()` converts the name to lowercase letters, digits, and dashes. It takes at most 20 characters and adds eight hexadecimal characters from a random identifier.

Partners can also create short links. Each link has a unique lowercase slug, a host-site destination, an optional campaign, and `active` or `archived` status.

`createLink()` permits at most 100 active links per partner. A generated slug uses the partner code and another eight-character random suffix. A supplied slug must contain two through 64 lowercase letters, digits, or dashes.

```ts
// apps/affiliates/src/links.ts:60-76
export async function createLink(
  partner: { id: string; code: string },
  input: z.output<typeof newLink>,
) {
  const slug = (input.slug ?? `${partner.code}-${crypto.randomUUID().slice(0, 8)}`).toLowerCase();
  const [active] = await db
    .select({ n: count() })
    .from(links)
    .where(and(eq(links.partnerId, partner.id), eq(links.status, "active")));
  if ((active?.n ?? 0) >= MAX_ACTIVE_LINKS)
    throw new HTTPException(409, { message: `Up to ${MAX_ACTIVE_LINKS} active links` });
  const [taken] = await db
    .select({ id: links.id })
    .from(links)
    .where(eq(links.slug, slug))
    .limit(1);
  if (taken) throw new HTTPException(409, { message: "That short name is taken" });
```

The destination validator requires one leading slash and rejects a double leading slash (`//`), whitespace, and backslashes. Nested paths such as `/a/b` are allowed. This keeps redirects on the configured host. Archiving updates only a link owned by the requesting partner.

The slug uniqueness check and insertion are separate. The database's unique slug index remains the final protection against concurrent creation.

## Resolution order at the redirect route

`GET /r/{slug}` first looks for an active short link whose partner is active. If none exists, it looks for an active partner code.

An unknown slug, archived link, suspended partner, or inactive partner produces the default destination `/`. It does not produce a referral cookie or click.

```ts
// apps/affiliates/routes/r/[slug].ts:24-44
async function resolve(slug: string): Promise<(Referral & { destination: string }) | null> {
  const [link] = await db
    .select({ partnerId: links.partnerId, linkId: links.id, destination: links.destination })
    .from(links)
    .innerJoin(partners, eq(partners.id, links.partnerId))
    .where(
      and(
        eq(links.slug, slug.toLowerCase()),
        eq(links.status, "active"),
        eq(partners.status, "active"),
      ),
    )
    .limit(1);
  if (link) return link;
  const [partner] = await db
    .select({ partnerId: partners.id })
    .from(partners)
    .where(and(eq(partners.code, slug.toLowerCase()), eq(partners.status, "active")))
    .limit(1);
  return partner ? { partnerId: partner.partnerId, linkId: null, destination: "/" } : null;
}
```

A short-link destination can include its own query values. Incoming query values are appended only when the destination does not already define that key. The response redirects with status 302.

The route sets `cache-control: private, no-store` and `referrer-policy: strict-origin-when-cross-origin`.

## Automated requests do not create attribution

`isAutomated()` checks Cloudflare verified-bot metadata and a user-agent expression. It covers common crawlers, previews, command-line clients, and headless browsers.

Automated requests still receive the redirect. They do not create clicks or receive a referral cookie.

For other requests, the route records the click before redirecting. It then sets `affiliate_ref` for 30 days.

```ts
// apps/affiliates/routes/r/[slug].ts:81-94
if (found && !isAutomated(c.req.raw)) {
  await recordClick(c.req.raw, found);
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
```

Browser JavaScript cannot read the cookie. It uses SameSite Lax. It is secure on HyperText Transfer Protocol Secure addresses. Its parent domain lets the shop read it during signup and checkout.

## Click records minimize visitor data

A click stores partner and optional link identifiers. It also stores a salted Internet Protocol hash, country, device class, external referrer host, and timestamp.

The raw Internet Protocol address is not stored. The full referring address is not stored. `referrerHost()` keeps at most 253 hostname characters and discards same-host referrers.

```ts
// apps/affiliates/src/visitor.ts:12-20
export async function hashIp(ip: string | null | undefined): Promise<string | null> {
  if (!ip) return null;
  const digest = await crypto.subtle.digest("SHA-256", encoder.encode(ip + env.AFFILIATES_IP_SALT));
  return [...new Uint8Array(digest)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

export function requestIpHash(request: Request): Promise<string | null> {
  return hashIp(request.headers.get("cf-connecting-ip"));
}
```

The same salt supports later self-referral checks. Country must match two uppercase letters. Device classification distinguishes tablet, mobile, and desktop from the user agent.

## Click deduplication is time-based

`recordClick()` looks for the same partner and Internet Protocol hash within the previous 24 hours. It skips insertion when one exists. Missing hashes always insert a click.

```ts
// apps/affiliates/routes/r/[slug].ts:46-71
async function recordClick(request: Request, referral: Referral): Promise<void> {
  const ipHash = await requestIpHash(request);
  const since = clock() - DAY_MS;
  if (ipHash) {
    const [seen] = await db
      .select({ id: clicks.id })
      .from(clicks)
      .where(
        and(
          eq(clicks.partnerId, referral.partnerId),
          eq(clicks.ipHash, ipHash),
          gt(clicks.createdAt, since),
        ),
      )
      .limit(1);
    if (seen) return;
  }
  await db.insert(clicks).values({
    partnerId: referral.partnerId,
    linkId: referral.linkId,
    ipHash,
    country: country(request),
    device: deviceClass(request.headers.get("user-agent")),
    referrerHost: referrerHost(request),
  });
}
```

Deduplication is per partner, not per link. Two links from one partner produce one click for that hash and day. Different links can therefore have uneven click counts even when both were opened.

The schema has an index but no uniqueness constraint for this 24-hour rule. Concurrent requests can pass the lookup together. The intended at-most-one behavior is not race-proof.

## Cookie format and validation

`referralValue()` stores `partnerId` for a default code. It stores `partnerId.linkId` for a short link. Both identifiers are universally unique identifiers.

```ts
// apps/affiliates/src/referral-cookie.ts:13-24
export function referralValue(referral: Referral): string {
  return referral.linkId ? `${referral.partnerId}.${referral.linkId}` : referral.partnerId;
}

export function parseReferral(value: string | null | undefined): Referral | null {
  if (!value) return null;
  const [partnerId, linkId, extra] = value.split(".");
  if (extra !== undefined || !partnerId || !UUID.test(partnerId)) return null;
  if (linkId !== undefined && !UUID.test(linkId)) return null;
  return { partnerId, linkId: linkId ?? null };
}
```

Parsing rejects missing identifiers, extra components, and invalid identifier formats. It does not prove that the partner or link exists. Database lookups enforce activity and ownership.

## Signup creates at most one referral

The shop publishes `userId` and `ref` after user creation. `recordSignupReferral()` parses the cookie and finds an active affiliate.

It refuses attribution when the partner's own host `userId` equals the new user's identifier. This blocks direct self-referral.

```ts
// apps/affiliates/src/referrals.ts:10-21
export async function recordSignupReferral(userId: string, ref: string | null): Promise<boolean> {
  const referral = parseReferral(ref);
  const partner = referral ? await activePartner(referral.partnerId) : null;
  if (!partner || partner.userId === userId) return false;
  const inserted = await db
    .insert(referrals)
    .values({ userId, partnerId: partner.id, source: "signup" })
    .onConflictDoNothing({ target: referrals.userId })
    .returning({ id: referrals.id });
  if (inserted.length > 0) await referralWritten(userId);
  return inserted.length > 0;
}
```

`referrals.userId` is unique. A duplicate sign-up event changes nothing. The function returns `true` only for a new row.

The referral source is `signup`. Later purchases can retain this partner after the cookie expires. `referringPartner()` returns the partner only while that partner remains an active affiliate.

## Checkout chooses metadata before payment

The direct checkout operation receives the signed-in user identifier, cookie value, optional typed promotion code, buyer Internet Protocol address, and event identifier.

Partner selection has three levels:

1. An active affiliate owning the typed promotion code.
2. The active affiliate already linked to the user.
3. The active affiliate named by a valid referral cookie.

```ts
// apps/affiliates/routes/api/host/checkout.ts:16-33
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
```

Metadata includes `affiliate_partner_id`, `affiliate_source`, and optional `affiliate_link_id`. It also includes user and event identifiers when available. Buyer Internet Protocol data is stored only as `affiliate_buyer_ip_hash`.

A cookie link is included only when its identifier belongs to the selected partner. The response also returns the partner's Stripe `promotionCodeId` for the Checkout discount.

```mermaid
flowchart TD
    C[Checkout input] --> T{Typed active partner code?}
    T -->|Yes| P[Select typed-code partner]
    T -->|No| U{Existing active user referral?}
    U -->|Yes| P
    U -->|No| K{Valid cookie and active partner?}
    K -->|Yes| P
    K -->|No| N[No affiliate metadata]
    P --> M[Metadata and optional Stripe promotion code]
    M --> S[Shop creates Checkout]
```

## Paid discounts override carried metadata

`recordCheckoutSale()` does not trust checkout metadata alone. `promotionPartner()` examines actual session discounts when `amount_discount` is nonzero.

It resolves each Stripe promotion code to an active affiliate. Different partners owning discounts on one session cause an error. One actual paid promotion partner takes priority over the metadata partner.

```ts
// apps/affiliates/src/sales.ts:169-176
const metadata = session.metadata ?? {};
const byPromotion = await promotionPartner(session);
const carried = metadata[META.partnerId]
  ? await activePartner(metadata[META.partnerId] ?? "")
: null;
const partner = byPromotion ?? carried;
if (!partner) return { recorded: false, reason: "no partner" };
const source = byPromotion ? "promo_code" : "checkout";
```

A link identifier survives only when the carried partner is also the final partner. A different paid promotion partner does not inherit the cookie's link.

This creates two sources for referral settlement: `promo_code` or `checkout`. Signup uses the separate `signup` source.

## Referral settlement after the first paid sale

`settleReferral()` runs after an affiliate sale with a host user identifier. Its database batch has four ordered effects.

1. Insert the user and partner when no referral exists.
2. For `promo_code`, replace the partner and source only while `convertedAt` is null.
3. Save the first non-null Stripe customer identifier.
4. Set `convertedAt` only while it is null.

```ts
// apps/affiliates/src/referrals.ts:48-61
const mine = eq(referrals.userId, sale.userId);
const notConverted = and(mine, isNull(referrals.convertedAt));
// One batch, which D1 runs as a unit (Void's Batch Operations), in this order:
await db.batch([
  // A user with no referral yet: this sale's partner.
  db
    .insert(referrals)
    .values({
      userId: sale.userId,
      partnerId: sale.partnerId,
      source: sale.source,
      createdAt: sale.at,
    })
    .onConflictDoNothing({ target: referrals.userId }),
```

The remaining batch operations follow in the source. A `promo_code` update replaces the partner only before conversion. A Stripe customer update fills only a null customer identifier. The final update sets `convertedAt` under the same unconverted condition.

A promotion code can therefore replace a signup referral before conversion. It cannot replace attribution after the first paid affiliate sale. Later checkout commissions can still select a different actual promotion partner for an individual sale.

## Fraud flags require manual review

`selfReferralReason()` compares normalized buyer and partner email addresses. A match returns `self_email`.

Otherwise, it compares the buyer hash with hashes recorded from the partner's dashboard requests. A match returns `self_ip`.

```ts
// apps/affiliates/src/fraud.ts:17-24
const normal = (value: string | null) => value?.trim().toLowerCase() ?? "";
if (normal(buyer.email) && normal(buyer.email) === normal(partner.email)) return "self_email";
if (!buyer.ipHash) return null;
const used = await db
  .select({ ipHash: partnerIpHashes.ipHash })
  .from(partnerIpHashes)
  .where(eq(partnerIpHashes.partnerId, partner.id));
return used.some((row) => row.ipHash === buyer.ipHash) ? "self_ip" : null;
```

`requirePartner()` records dashboard hashes with `notePartnerIp()`. The composite key `(partnerId, ipHash)` makes repeated visits updates rather than duplicates.

A flagged sale remains pending. The daily hold job excludes every non-null fraud reason. An administrator must decide whether to approve or reject it.

## Referral attribution states

```mermaid
stateDiagram-v2
    [*] --> Cookie: Human follows active link
    Cookie --> Signup: New host user
    Signup --> Converted: First paid affiliate sale
    Cookie --> Checkout: Existing user or direct purchase
    Checkout --> Converted: Paid sale with user id
    Signup --> Reassigned: Promotion code before conversion
    Reassigned --> Converted: First paid sale
    Converted --> Converted: Later rules cannot rewrite first conversion
```

The cookie is temporary transport. The referral row is durable attribution. `convertedAt` marks the boundary where promotion-code reassignment stops.

## Concrete attribution example

Suppose a visitor opens `/r/spring-sale` with `utm_source=newsletter`.

1. The route finds an active link and active partner.
2. It records one click for that partner and hash within 24 hours.
3. It sets `affiliate_ref=partner-uuid.link-uuid`.
4. It redirects to the link destination and preserves `utm_source`.
5. The visitor signs up. The shop queues `signed-up` with that cookie value.
6. The affiliate service inserts a `signup` referral once.
7. At checkout, the existing referral takes priority over the cookie.
8. If the buyer actually uses another partner's promotion code, that partner wins the sale.
9. A `promo_code` sale can replace the unconverted referral partner.
10. Email or Internet Protocol matches mark the sale for review instead of automatic release.

**Aha:** The cookie is only a hint until money moves. Signup makes attribution durable. Actual Stripe discounts make the final partner decision. This ordering lets promotion codes work without trusting browser metadata or a cookie after conversion.

## Related documents

[Affiliates application](04-affiliates-application.md) describes the public route and pages. [Orders, refunds, and commissions](10-orders-refunds-commissions.md) explains paid-sale insertion. [Authentication and security](15-authentication-security.md) covers cookie and token boundaries.

## Next document

Continue to [Orders, refunds, and commissions](10-orders-refunds-commissions.md) for sale calculation and reversal behavior.
