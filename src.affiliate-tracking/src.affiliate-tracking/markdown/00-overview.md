# System overview

This document answers one question: what does this repository implement? It describes the three Workers, three user roles, deployed topology, money model, and control plane. It also separates implemented behavior, test-only behavior, and work in progress. Source: commit `0448ca2907a1a730317ed85576341f206408802b`.

## What the repository implements

The repository holds an affiliate program you can add to any application on Cloudflare. A **Worker** is Cloudflare's serverless application runtime. **Durable Objects** are named Cloudflare objects with serialized state. A **stream** is an ordered, append-only log of events that readers resume by position. A **subscription** stores a read position and a wake address for one consumer. **Better Auth** is the sign-in library the shop uses.

Partners share links. When a link brings a sale, the partner earns commission. Partners are paid through Stripe. The applications are built with **Void**, a framework for Cloudflare applications. Its command-line tool is `vp`, and its task definitions live in `vite.config.ts`.

The repository contains three Workers and two shared packages.

- **The service** (`apps/affiliates`) is the affiliate program itself. It holds partners, referrals, commission, sales, refunds, and payouts. It has no users of its own.
- **The example shop** (`apps/shop`) is a host. A host is an application that sells tickets to events and calls the service. The shop keeps its own users, its own sign-in, and its own Stripe accounts.
- **The hub** (`apps/hub`) is a third Worker. It holds the streams that the shop and the service both write to and follow. It has no public address.
- **The activity package** (`packages/activity`) is the control plane. Its wrappers make the applications' work report itself.
- **The streams package** (`packages/streams`) adds subscriptions in front of the external Durable Streams server package, `@durable-streams/server-cloudflare`.

The source README states the split in one sentence: the service and the host, and a third Worker that holds the streams they both write to (`README.md:5-8`).

## The three user roles

Three roles use the system. Each role signs in through the shop, not through the service.

1. **The admin.** The admin is the host's admin. The admin approves partners, sets commission, books events, and pays venues and organisers.
2. **The partner.** A partner is a host user who applied and was approved. The partner shares referral links and earns commission on sales.
3. **The visitor and customer.** A visitor clicks a referral link and lands on the shop. The visitor becomes a customer when they buy a ticket.

The service has no user table and no passwords. On each request it asks the host's Better Auth who is signed in. Admins are the host's admins. A partner is a host user who applied. This is stated at `README.md:41-43`.

## Deployed topology

One domain carries two public addresses. The shop is `shop.ubuntusoftware.net`. The service is `affiliates.shop.ubuntusoftware.net`. The hub has no public address at all (`README.md:44-46`, `README.md:89-93`). Each application has its own **D1** database, Cloudflare's SQLite database service.

Both applications set their cookies for the shop's parent domain. So each application sees the other's cookies. The service sees who is signed in. The shop sees the referral cookie.

```mermaid
flowchart LR
    U[Browser: admin, partner, visitor] -->|HTTPS| SHOP[Shop Worker<br/>shop.ubuntusoftware.net]
    U -->|HTTPS| AFF[Affiliates Worker<br/>affiliates.shop.ubuntusoftware.net]
    SHOP -->|Service binding, shared token| AFF
    SHOP -->|Service binding, HUB_TOKEN| HUB[Hub Worker<br/>no public address]
    AFF -->|Service binding, HUB_TOKEN| HUB
    HUB -->|Signed wake| SHOP
    HUB -->|Signed wake| AFF
    AFF --> D1A[(Affiliates D1 database)]
    SHOP --> D1S[(Shop D1 database)]
    HUB --> DO[Durable Objects: streams, subscriptions]
```

The applications run on one Cloudflare account (`README.md:208-209`). Each application's address is set in its `void.config.ts`. The hub has none.

The worker-to-worker calls are defined once and checked at both ends. The service's host calls carry a shared secret:

```ts
// apps/affiliates/env.ts:6
  AFFILIATES_HOST_TOKEN: string(),
```

```ts
// apps/affiliates/env.ts:12
  HUB_TOKEN: string(),
```

A hub client calls the hub with `HUB_TOKEN`. Each such call is defined once in the hub's contract, checked by the hub's routes and typed by its client:

```ts
// apps/hub/src/contract.ts:17-22
export const AppendInput = z.object({
  streams: z.array(Stream).min(1),
  events: z.array(z.unknown()).min(1),
  mark: z.boolean().default(false),
});
export const AppendOutput = z.object({ appended: z.literal(true) });
```

The `mark` option retains the stream's previous tail before an append. Recent-history reads then start from the oldest retained mark instead of the stream start.

The publish call answers with the subscriptions it told. That is how a writing Worker learns who was woken:

```ts
// apps/hub/src/contract.ts:32-33
export const PublishInput = z.object({ stream: Stream, event: z.unknown() });
export const PublishOutput = z.object({ offset: z.string(), subscribers: z.array(z.string()) });
```

## The money model

Money moves over two Stripe accounts of one business. This split is forced by Stripe, not chosen. **Managed Payments** is Stripe's merchant-of-record mode: Stripe takes the sale and handles tax. **Stripe Connect** is Stripe's feature for paying third parties. Stripe will not allow Managed Payments on an account that pays partners through Stripe Connect (`README.md:59-65`, `apps/affiliates/env.ts:22-25`).

- **The selling account** is the host's. It has Managed Payments turned on. It takes the ticket money and handles all the tax. It also provides partner buyer-discount codes and the settled exchange rates used to convert payouts.
- **The payouts account** is the Stripe Connect platform. It holds no sales. Before each payout, the service adds the payout's money from the business's bank. Then it transfers the money to the partner's Stripe account.

Both keys are optional in the service's settings. Without them, there are no discount codes, no settled exchange rates, and every payout is manual (`apps/affiliates/env.ts:24-31`).

Commission is calculated on the price, not on the tax Stripe adds. A partner without a Stripe account gets a manual payout, paid by hand by the admin (`README.md:66-67`).

## The control plane: the Activity pane

Every page of both applications shows an Activity pane. The pane shows the actions the viewer started and each step they caused, in either application. A step can be running, done, or failed in red with its error. Admins see everyone's actions, Stripe's webhooks, and the daily affiliate job. That job releases held sales and resumes unfinished payouts (`apps/affiliates/crons/daily.ts:11-19`).

The steps report themselves. The applications use the wrappers in `packages/activity` instead of the platform's own queue and email helpers. Nothing announces anything by hand.

The control plane itself is a stream of events per viewer, held in the hub. A page starts with its viewer's latest actions, then stays connected for new events at its own application's `/streams/<viewer>`. That application knows who is signed in, decides who may read which stream, and passes the read on to the hub.

## Current boundaries

The boundaries matter more than the features. Three are called out here.

1. **The hub event flow is work in progress.** Current source wires sign-up, Stripe, on-sale, and demo-reset events through the hub. The shop and service follow their respective streams, process events, and acknowledge offsets. The latest commit still identifies the complete integration as work in progress. The hub plan records an earlier stage, when only sign-up crossed the hub (`plans/2026-11-24-02-hub.md:13-14`).
2. **Live Stripe is not set up.** The Stripe settings and both webhooks in Stripe are not configured on the live site (`README.md:229`). Stripe behavior is proven only in test mode, against Stripe's test accounts (`README.md:166-172`).
3. **The hub is not deployed yet.** The plan says so plainly: "Not deployed yet, and local `vp run dev` of the shop needs the deploy" (`plans/2026-11-24-02-hub.md:74`). The shop's lock file is its record of deployed Cloudflare resources. It still lists the five Durable Objects that moved to the hub, so the recorded deployment disagrees with the current source.

The diagram below shows the four implemented stream paths. "On-sale" means a venue payment completed, so the event can sell tickets. "Demo-reset" restores the example shop's fixture data.

```mermaid
flowchart LR
    U[New shop user] --> S[events/signups]
    X[Verified Stripe event] --> T[events/stripe]
    S --> A[Affiliate service]
    T --> A
    V[Venue paid] --> O[events/on-sale]
    D[Demo reset] --> R[events/demo-reset]
    O --> H[Shop]
    R --> H
```

Test-only behavior is separate from unfinished behavior. The demo fixtures, the pinned clock (`AFFILIATES_NOW`, `apps/affiliates/env.ts:52-56`), and the Reset demo button exist for tests and the demo site. The pinned clock keeps hold periods, ready-to-pay totals, and 30-day figures identical on every run. These features are not unfinished, but they are not production behavior either.

The check-and-test workflow runs on every push. It formats, lints, type-checks, then runs the stream tests and the development tests:

```yaml
# .github/workflows/ci.yml:29-33
      - run: vp check
      - run: vp run check:types
      - run: vp run install:browser
      - run: vp run test:streams
      - run: vp run test:dev
```

## The service owns no identity, and that is the point

**Aha:** The non-obvious design decision is that the affiliate service has no users of its own. The obvious design would be a service with its own account system. Instead, the service asks the host who is signed in on every request. This works because both applications share one cookie domain. It also means the service can never disagree with the host about who someone is. The cost is that the service cannot exist without a host. That trade is deliberate: the service is a product you attach to an application, not a product people sign into. The same idea repeats in the hub, which knows no users, no stream names, and no bindings to anyone (`README.md:89-93`). Every Worker introduces itself to the hub by subscribing with its own address. So adding a Worker to the bus changes nothing in the hub.

A second insight hides in the money model. A business might want one Stripe account that sells and pays partners. Stripe forbids that combination. The repository turns the restriction into a clean boundary: the selling account never pays anyone, and the payouts account never holds sales. Commission on the price, not the tax, follows directly from keeping the accounts separate.

## Where to read next

This document is the first of the set. The [Repository map](01-repository-map.md) walks every directory and says what lives where. The [Architecture](02-architecture.md) document explains how the Workers and packages communicate. The [Work-in-progress boundaries](20-work-in-progress.md) document keeps the status vocabulary honest: implemented, test-only, planned, and work in progress.

## Next document

Continue to the [Repository map](01-repository-map.md) for the directory structure and what each folder holds.
