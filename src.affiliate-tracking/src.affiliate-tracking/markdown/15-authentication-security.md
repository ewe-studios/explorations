# Authentication and security

The system has separate trust mechanisms for browser sessions, Worker calls, hub wakes, Stripe webhooks, referral links, and unsubscribe links. No single token grants every capability. Each boundary has different failure behavior.

## Trust-boundary inventory

| Boundary | Credential or check | Failure result |
|---|---|---|
| Browser to shop | Better Auth session cookie | Sign-in redirect or no current user |
| Affiliate page to shop identity | Parent-domain cookie forwarded through `HOST` binding | No user, sign-in redirect, or 403 |
| Shop to affiliate host routes | `AFFILIATES_HOST_TOKEN` bearer token | 401 |
| Worker to hub | `HUB_TOKEN` bearer token | 401 |
| Hub wake to application | Ed25519 body signature and timestamp | 401 before queueing |
| Subscriber callback to hub | Wake-specific Hash-based Message Authentication Code token and generation | 401 or `FENCED` |
| Stripe to shop | Better Auth Stripe webhook verification | No accepted `onEvent` publication |
| Stripe payouts account to affiliate service | `STRIPE_PAYOUTS_WEBHOOK_SECRET` signature | 400, or 503 without configuration |
| Browser to Activity streams | `mayRead()` with host identity | 403 |
| Visitor to referral route | Active link and partner; automated-client exclusion | Default redirect without attribution |
| Email recipient to unsubscribe action | User identifier signed with `EMAIL_LINK_SECRET` | 400 for invalid signature |
| Administrator to demo reset | Admin role plus `AFFILIATES_DEMO` | Error when demo mode is off |

The affiliate service stores no passwords or session records. The shop remains the identity authority.

## Shop identity and administrator assignment

`apps/shop/auth.ts` combines Better Auth's administrator and Stripe plugins. `ADMIN_EMAILS` is split on commas, trimmed, and lowercased. A new user receives `admin` only when their lowercase email is in that set. Other new users receive `user`.

```ts
// apps/shop/auth.ts:21-28
export default defineAuth(({ defaults, env }) => {
  const admins = new Set(
    text(env.ADMIN_EMAILS)
      .split(",")
      .map((email) => email.trim().toLowerCase())
      .filter(Boolean),
  );
  const cookieDomain = text(env.AUTH_COOKIE_DOMAIN);
```

The actual role assignment occurs in the user-creation hook.

```ts
// apps/shop/auth.ts:63-76
before: async (user) => ({
  data: { ...user, role: admins.has(user.email.toLowerCase()) ? "admin" : "user" },
}),
after: async (user, ctx) => {
  const { publish } = await import("./src/published.ts");
  await publish({
    stream: SIGNUPS_STREAM,
    type: "signed-up",
    data: { userId: user.id, ref: referralFrom(ctx?.headers?.get("cookie")) },
  });
},
```

Changing `ADMIN_EMAILS` affects users created afterward. It does not retroactively rewrite every existing user's role. Administrator tooling can change roles separately.

`trustedOrigins` includes `AFFILIATES_SITE_URL`, defaulting to `http://localhost:5174`. This lets affiliate pages call Better Auth through their own origin.

## Parent-domain sessions and identity forwarding

When `AUTH_COOKIE_DOMAIN` is set, Better Auth enables cross-subdomain cookies for that domain. The affiliate service receives the same session cookie on its subdomain.

`currentUser()` returns null immediately without a cookie. Otherwise, it forwards `/api/auth/get-session` to the shop through `HOST`. The request includes original headers so Better Auth sees the session, origin, and client address.

```ts
// apps/affiliates/src/user.ts:19-46
export function toShop(c: CloudContext, request: Request = c.req.raw): Promise<Response> {
  const url = new URL(request.url);
  return c.env.HOST.fetch(
    new Request(new URL(url.pathname + url.search, env.HOST_SITE_URL), request),
  );
}

export async function currentUser(c: CloudContext): Promise<User | null> {
  if (!c.req.header("cookie")) return null;
  const res = await toShop(
    c,
    new Request(new URL("/api/auth/get-session", c.req.url), { headers: c.req.raw.headers }),
  );
  if (!res.ok) return null;
  const body = (await res.json()) as {
    user: UserWithRole;
    session: SessionWithImpersonatedBy;
  } | null;
  if (!body) return null;
  const { id, email, name, role } = body.user;
  return {
    id,
    email,
    name,
    role: role ?? null,
    impersonatedBy: body.session.impersonatedBy ?? null,
  };
}
```

The returned user contains identifier, email, name, role, and `impersonatedBy`. The affiliate service does not create a second session.

`/api/auth/*` on the affiliate service forwards every `GET` and `POST` to the shop. Better Auth clients can therefore sign out, read a session, or manage impersonation through the affiliate origin.

## Page and action access rules

`middleware/01.user.ts` skips local user resolution for authentication forwarding, referrals, host calls, Stripe webhooks, and hub wakes. Those routes have their own checks.

For other routes, middleware sets `shopUser` once. `/` and `/admin` redirect anonymous users to the shop with a `redirect` return address. `/admin` requires role `admin` and returns 403 otherwise.

`requireUser()` returns the current user or throws 401. `requirePartner()` additionally requires an active partner row for that user.

```ts
// apps/affiliates/src/access.ts:10-24
export function requireUser(c: CloudContext): User {
  const user = c.get("shopUser");
  if (!user) throw new HTTPException(401, { message: "Sign in first" });
  return user;
}

export async function requirePartner(c: CloudContext): Promise<{ user: User; partner: Partner }> {
  const user = requireUser(c);
  const partner = await partnerForUser(user.id);
  if (!partner || partner.status !== "active")
    throw new HTTPException(403, { message: "Not an active partner" });
  await notePartnerIp(partner.id, await requestIpHash(c.req.raw));
  return { user, partner };
}
```

A suspended partner retains their host account but loses active-partner capabilities. Administrator impersonation uses Better Auth's `impersonatedBy` session field. The affiliate service treats the impersonated user as current for page behavior.

`shopUserByEmail()` forwards the signed-in administrator's session to Better Auth's user-list operation. It searches up to 10 results and selects an exact case-insensitive email match. Better Auth enforces the administrator permission on that operation.

## Host-route bearer authentication

The shop's typed client sends `AFFILIATES_HOST_TOKEN` as a bearer token on every direct host call. It also sends JavaScript Object Notation and any current Activity trace header.

```ts
// apps/affiliates/client.ts:53-64
const res = await binding.fetch(new URL(path, "https://affiliates.internal"), {
  method: "POST",
  headers: {
    "content-type": "application/json",
    authorization: `Bearer ${token}`,
    ...activityHeaders(),
  },
  body: JSON.stringify(input.parse(body)),
});
if (!res.ok) throw new Error(`affiliates ${path}: ${res.status} ${await res.text()}`);
return output.parse(await res.json());
```

`middleware/01.host-api.ts` applies Hono bearer authentication only below `/api/host/`. A missing or wrong token receives 401. Other routes do not accept this token as a substitute for their own identity checks.

The synthetic `affiliates.internal` origin is used only to construct request paths. Production traffic can use the service binding without exposing the token to browsers.

## Hub Worker token and callback exceptions

Ordinary hub requests require `HUB_TOKEN`. This includes stream reads, writes, subscription creation, and key retrieval.

Only three `POST` answer paths bypass the shared token: `callback`, `ack`, and `release` below `/streams/__ds/subscriptions/{id}`.

```ts
// apps/hub/middleware/01.workers.ts:9-15
const ANSWER = /^\/streams\/__ds\/subscriptions\/[^/]+\/(callback|ack|release)$/;

export default defineMiddleware(async (c, next) => {
  if (c.req.method === "POST" && ANSWER.test(c.req.path)) return next();
  return bearerAuth({ token: env.HUB_TOKEN })(c, next);
});
```

The subscription still requires its wake-specific callback token on those paths. The token is signed with a secret unique to the subscription. It contains subject, generation, expiry, and random identifier.

Callback tokens expire after 3,600 seconds. Applications configure a 60,000 millisecond wake lease. Token expiry and lease expiry are separate controls.

The callback must also match current `wake_id` and `generation`. An old valid token cannot acknowledge a newer generation.

## Wake signature verification

The hub signs `${timestamp}.${body}` with Ed25519. The header contains timestamp, key identifier, and signature. Public keys come from `/streams/__ds/jwks.json` through the authenticated hub client.

`wakeIsSigned()` enforces a strict header shape, a 300-second timestamp tolerance, matching key identifier, and valid signature.

```ts
// packages/streams/src/subscriber.ts:37-65
export async function wakeIsSigned(
  body: string,
  signature: string | null,
  keys: PublicJwk[],
): Promise<boolean> {
  const match = signature?.match(/^t=(\d+),kid=([^,]+),ed25519=([A-Za-z0-9_-]+)$/);
  if (!match) return false;
  const [, timestamp = "", kid, signed = ""] = match;
  if (Math.abs(Math.floor(Date.now() / 1000) - Number(timestamp)) > TOLERANCE_SECONDS) return false;
  const jwk = keys.find((key) => key.kid === kid);
  if (!jwk) return false;
  try {
    const key = await crypto.subtle.importKey(
      "jwk",
      { kty: jwk.kty, crv: jwk.crv, x: jwk.x },
      { name: "Ed25519" },
      false,
      ["verify"],
    );
    return await crypto.subtle.verify(
      { name: "Ed25519" },
      key,
      fromBase64url(signed),
      text.encode(`${timestamp}.${body}`),
    );
  } catch {
    return false;
  }
}
```

The application tries its cached keys and then refreshes once. This handles key changes without accepting unknown keys indefinitely.

A wake is queued only after verification. Signature validation protects the wake route, but replayed valid wakes remain possible within the delivery model. Idempotent event handlers are still required.

## Wake and callback credentials cross in opposite directions

```mermaid
sequenceDiagram
    participant H as Hub subscription
    participant A as Application wake route
    participant Q as Application queue
    H->>H: Create generation and callback token
    H->>A: Signed body, wake id, generation, callback token
    A->>A: Verify Ed25519 signature and timestamp
    A->>Q: Queue verified wake
    Q->>H: Callback token, wake id, generation, offsets
    H->>H: Verify token and fence generation
    H-->>Q: Acknowledge current offsets
```

The hub's private signing key never reaches the application. The subscription's token secret never reaches the browser. Each credential authorizes only its own direction.

## Activity stream authorization

The hub does not know browser users. Each application protects its own `/streams/{path}` route.

`mayRead()` allows a user to read `{userId}` and `state/{userId}`. Administrators can read those streams for any viewer. It rejects anonymous users, empty names, additional path parts, and `__ds` paths.

```ts
// packages/activity/src/model.ts:129-134
export function mayRead(reader: Reader | null, stream: string): boolean {
  if (reader === null) return false;
  const viewer = stream.startsWith("state/") ? stream.slice("state/".length) : stream;
  if (viewer === "" || viewer.includes("/") || viewer.startsWith("__ds")) return false;
  return viewer === reader.id || reader.role === "admin";
}
```

The hub proxy forwards only `accept`, `if-none-match`, and `last-event-id`. Browser cookies and `HUB_TOKEN` are not exposed to the browser or forwarded accidentally.

Authorization occurs when a Server-Sent Events connection opens. A later session change does not reauthorize that already-open read in the Activity client.

## Stripe has two independent webhook boundaries

The shop's Better Auth Stripe plugin receives selling-account events. It uses `STRIPE_SECRET_KEY` and `STRIPE_WEBHOOK_SECRET`. Its `onEvent` hook runs after plugin verification and queues publication to the hub.

The payouts-account webhook has a separate implementation and secret.

```ts
// apps/affiliates/routes/api/stripe/payouts.ts:11-32
export const POST = defineHandler(async (c) => {
  const secret = env.STRIPE_PAYOUTS_WEBHOOK_SECRET;
  if (!secret) throw new HTTPException(503, { message: "STRIPE_PAYOUTS_WEBHOOK_SECRET isn't set" });
  const payload = await c.req.text();
  let event: Stripe.Event;
  try {
    event = await Stripe.webhooks.constructEventAsync(
      payload,
      c.req.header("stripe-signature") ?? "",
      secret,
      undefined,
      Stripe.createSubtleCryptoProvider(),
    );
  } catch {
    throw new HTTPException(400, { message: "Not signed by Stripe for this webhook" });
  }
  if (event.type === "topup.succeeded") {
    const partnerId = event.data.object.metadata?.partner_id;
    if (partnerId) await queuePayouts([partnerId]);
  }
  return c.json({ received: true });
});
```

Verification uses the raw body and `stripe-signature`. Missing configuration returns 503. Invalid signature returns 400. Other valid event types are acknowledged without work.

The sales and payouts Stripe clients use different keys. The selling account reads sales and creates promotion codes. The payouts account creates Connect accounts, top-ups, and transfers. Sharing one key across those roles would break the intended boundary.

## Referral-cookie and redirect protections

Browser JavaScript cannot read `affiliate_ref`. It uses SameSite Lax, parent-domain scope, and secure transport on HyperText Transfer Protocol Secure addresses. It lasts 30 days.

Cookie values contain universally unique identifiers, not signed claims. The service therefore validates partner and link state in the database before using them.

Short-link destinations must be paths on the configured host. This prevents open redirects to arbitrary external sites. Unknown and inactive links redirect home without setting attribution.

Visitor Internet Protocol addresses are hashed with `AFFILIATES_IP_SALT` and Secure Hash Algorithm 256. Raw addresses are not stored in click or sale metadata. Changing the salt breaks comparisons with earlier hashes.

## Unsubscribe links require a state-changing action

`EMAIL_LINK_SECRET` signs the user identifier with Hash-based Message Authentication Code and Secure Hash Algorithm 256. The unsubscribe address carries `u` and `s` query parameters.

Opening the page does not unsubscribe. This protects against mail scanners that follow links. The `stop` action verifies the signature before insertion.

```ts
// apps/shop/pages/unsubscribe.server.ts:25-35
export const actions = {
  stop: defineHandler.withValidator({ body: link })(async (c, { body }) => {
    if (!(await signedBy(body.u, body.s)))
      throw new HTTPException(400, { message: "That link isn't valid" });
    await db
      .insert(emailOptOuts)
      .values({ userId: body.u, createdAt: Date.now() })
      .onConflictDoNothing();
    return c.redirect("/unsubscribe?done", 303);
  }),
};
```

The signature has no timestamp or expiry. Changing `EMAIL_LINK_SECRET` invalidates previously sent links. Repeated valid submissions are idempotent through the primary key and conflict handler.

## Activity trace headers are not an identity boundary

`activityMiddleware()` trusts a parsed `x-activity` header to select `actionId` and viewers. The host client adds this header for internal calls. Current middleware does not independently authenticate or schema-check it.

A caller who can reach a mutating application route can supply forged trace metadata. That can pollute viewer Activity streams with attacker-selected action identifiers and step reports. It does not grant administrator database permissions by itself.

The header must not be used for authorization decisions. Deployments that require trustworthy observability should restrict or validate it at the application boundary.

Malformed header JavaScript Object Notation can also fail a request before its business handler.

## Demo reset is destructive and explicitly gated

`resetDemo()` requires `AFFILIATES_DEMO` to be set. It deletes all affiliate business tables in dependency-aware order, reloads fixtures, and publishes a shop reset.

The shop subscriber deletes sessions, accounts, and users not in the demo set. It also clears every email opt-out. Demo accounts themselves remain.

This operation must never be enabled on a real program. The admin role alone is not enough when demo mode is off; `resetDemo()` throws `Not a demo site`.

## Security flow summary

```mermaid
flowchart TD
    B[Browser] -->|Session cookie| S[Shop Better Auth]
    B -->|Same parent-domain cookie| A[Affiliate middleware]
    A -->|Forwarded get-session| S
    S -->|Host service call| T[AFFILIATES_HOST_TOKEN]
    S -->|Hub call| H[HUB_TOKEN]
    A -->|Hub call| H
    H -->|Signed wake| W[Application wake route]
    W -->|Wake callback token| H
    X[Stripe] -->|Selling webhook signature| S
    Y[Stripe payouts] -->|Separate webhook signature| A
    B -->|mayRead| V[Viewer streams]
```

**Aha:** Identity and delivery credentials deliberately differ. A stolen referral cookie cannot create an active partner by itself. A valid hub wake cannot acknowledge without its callback token. A valid callback token cannot read arbitrary streams without the Worker token.

## Related documents

[Stream routes and clients](14-stream-routes-clients.md) explains signature and callback flows. [Configuration and deployment](17-configuration-deployment.md) lists every secret and address. [Work-in-progress boundaries](20-work-in-progress.md) separates implemented controls from deployment work.

## Next document

Continue to [End-to-end flows](16-end-to-end-flows.md) for concrete traces across these checks.
