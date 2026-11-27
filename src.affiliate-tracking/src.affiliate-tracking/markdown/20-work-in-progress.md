# Work-in-progress boundaries

The latest source commit calls hub event flow work in progress. Current code still implements four complete stream paths. Deployment, live Stripe setup, and several operational safeguards remain incomplete or unverified.

## System vocabulary for this status review

The example **shop** sells limited-capacity tickets to online venue events. The **affiliate service** tracks partners who refer buyers. It calculates their commission and manages payouts. A **venue** supplies event capacity and receives a booking payment.

The **hub** is a private Cloudflare Worker. It stores events in Durable Streams and notifies subscribed applications. Durable Streams are ordered event logs with resumable offsets. Durable Objects provide the stable, serialized object state used for those streams and subscriptions.

A **wake** is a signed notification that new stream data exists. A webhook subscription sends that notification to an application route. A pull-wake subscription instead writes a wake event to another stream for a worker to claim. The application still reads and acknowledges the business events separately.

**Activity** is the shared progress-reporting package and browser pane. It folds, or combines, timestamped events into actions and their work steps. An outcome sink is the package callback that publishes saved business records to separate state streams.

**Void** is the application framework used for routes, queues, schedules, databases, email, and deployment. A `void.lock.json` file records deployed Cloudflare resources and Durable Object identities. [System overview](00-overview.md) and [Architecture](02-architecture.md) give the complete component model.

## Status vocabulary

This document uses four categories.

- **Implemented:** Current source contains a complete execution path.
- **Test-only:** Code supports fixtures, Durable Streams protocol conformance, or local development rather than production use.
- **Work in progress:** Required deployment or integration work remains open.
- **Operational limitation:** A working path has a failure mode that callers must handle.

A passing implementation path does not prove a deployed integration. A test fixture does not prove production readiness.

## Implemented domain-stream paths

Current source wires four domain streams end to end.

| Stream | Producer path | Consumer path |
|---|---|---|
| `events/signups` | Better Auth after-create hook, shop publish queue | `affiliates-signups`, then `recordSignupReferral()` |
| `events/stripe` | Better Auth Stripe hook, shop publish queue | `affiliates-stripe`, then `stripeEvent()` |
| `events/on-sale` | `venuePaid()`, affiliate on-sale queue | `shop-on-sale`, then first email batch |
| `events/demo-reset` | Affiliate demo reset | `shop-demo-reset`, then shop cleanup |

```ts
// apps/affiliates/src/followed.ts:11-34
export const followed = follower({
  hub,
  wakeUrl: new URL("/api/hub/wake", env.AFFILIATES_SITE_URL).href,
  subscriptions: {
    "affiliates-signups": follows({
      stream: SIGNUPS_STREAM,
      data: SignupInput,
      title: "Sign-up recorded",
      description: "The affiliate service, told of each new user",
      work: async ({ userId, ref }) => {
        await recordSignupReferral(userId, ref);
      },
    }),
    "affiliates-stripe": follows({
      stream: STRIPE_STREAM,
      data: StripeEventInput,
      title: "Sales counted",
      description: "The affiliate service, told of each Stripe event",
      work: stripeEvent,
    }),
  },
});
```

The shop declares its two consumers in `apps/shop/src/followed.ts`. Every wake route verifies signatures, queues work, and acknowledges after processing. The shared implementation is in `packages/activity/src/bus.ts:94-165`. Application wake routes are `apps/shop/routes/api/hub/wake.ts:9-15` and `apps/affiliates/routes/api/hub/wake.ts:9-15`.

`recordSignupReferral()` creates one durable referral. `stripeEvent()` routes Stripe records into sale and refund handlers. `venuePaid()` marks events ready for sale. The shop's first on-sale email batch selects up to 50 eligible shop users.

`follower()` creates a registration helper. `follows()` attaches a payload schema and business handler. Application middleware calls `following()` once per Worker run to create or confirm the subscriptions.

The earlier hub plan records a stage where only sign-up crossed the hub (`plans/2026-11-24-02-hub.md:13-14`). Current source also publishes Stripe events and service-originated events.

```mermaid
flowchart LR
    S[Shop sign-up and Stripe hooks] --> Q1[Shop publish queue]
    Q1 --> H1[events/signups and events/stripe]
    H1 --> A[Affiliate wake queue]
    A --> B[Referral and money handlers]
    V[Affiliate venue-paid and demo-reset paths] --> Q2[Affiliate queues]
    Q2 --> H2[events/on-sale and events/demo-reset]
    H2 --> W[Shop wake queue]
    W --> E[Email and demo-reset handlers]
```

## Work in progress: hub deployment and lock migration

`plans/2026-11-24-02-hub.md` says the hub is not deployed. It also records that the shop lock file still references five moved Durable Objects.

The five objects moved from the shop into the new hub. The stale shop lock entries still describe resources that its source no longer defines. That disagreement prevents the documented local and deployment path from agreeing about ownership.

The plan's migration order is:

1. Deploy the hub with shared `HUB_TOKEN`, the Worker bearer credential.
2. Run `void deploy --platform cloudflare --atomic` for the shop. The flag applies Void's resource removal and lock update.
3. Deploy the affiliate service with `HUB_TOKEN` and `AFFILIATES_SITE_URL`, its public wake destination.

The plan is the authority for this one migration sequence (`plans/2026-11-24-02-hub.md:74-81`). Verify the resource removals before executing them.

Current repository state supports that distinction:

- `apps/hub` has no committed `void.lock.json`.
- Shop and affiliate applications have lock files.
- The hub configuration disables public addresses.
- End-to-end tests copy applications into an isolated `.e2e` directory. They omit deployment lock files because those copies use local resources instead.

Do not infer a working deployed hub from working local test paths.

## Work in progress: live Stripe

The deployment guide states that live Stripe settings and both webhooks are not configured.

Implemented Stripe code includes Checkout, webhooks, refunds, disputes, promotion codes, top-ups, and transfers. Real Stripe tests cover test mode only.

Live operation still needs account-specific secrets, webhook endpoints, and account configuration. Selling and payouts credentials must not be interchanged.

## Work in progress: production demo replacement

`scripts/demo-production.ts` predates venues and events in its table map. Current fixture export includes those tables (`apps/affiliates/db/seed.ts:251-268`). The script rejects unknown inserts while building the affiliate remote-execution file (`scripts/demo-production.ts:43-54`).

The rejection does not make the overall run atomic. The script processes the shop first. Its remote shop replacement can already have executed before affiliate validation fails. Local seed operations have also run. The result can be a replaced shop beside an unchanged affiliate service.

The deletion list must add `events` before `venues`, then `partners`. Events reference venues and partners. Sales reference all three. Reverse insertion then creates dependencies before dependent rows.

This is a current source defect, not an unfinished design proposal. The script remains unsafe to use unchanged.

## Test-only: public demo identities and reset

`DEMO_PASSWORD` and all fixture people are public examples. `AFFILIATES_DEMO` enables destructive reset for demonstrations and tests.

The affiliate reset deletes all business tables and reloads fixtures. The shop reset deletes non-demo accounts, sessions, account records, and every email opt-out. Clearing opt-outs can send event email again to people who previously unsubscribed. This is one reason the feature must never run on real data.

These features are intentionally implemented. They are not production behavior and must not be enabled on real data.

## Test-only: streams application

`packages/streams/app` exists for protocol conformance and subscription tests. Its configuration describes it as open to anyone and not deployed.

```ts
// packages/streams/app/void.config.ts:3-5
// The smallest Void app that serves Durable Streams with subscriptions (packages/streams), open to
// anyone: what the protocol's own conformance tests are run against (../test). Not deployed.
export default defineConfig({ cloudflare: { name: "streams-app" } });
```

The hub is the application with Worker-token authentication. The open test application must not be treated as its production security model.

## Test-only: signed development Stripe events

Development tests generate a random secret for each suite run. They use it to sign synthetic Stripe events accepted by the shop's real Better Auth webhook verifier. This exercises verification and asynchronous publication without Stripe network calls.

Real Stripe tests use test-mode keys only. Neither path proves live webhook configuration. The real test suite is selected by `vp run test:stripe` and documented in [Test strategy](18-test-strategy.md).

Void development endpoints invoke scheduled jobs and expose captured development email. Generated development tokens protect those local endpoints. They are test infrastructure, not public production administration routes.

## Operational limitation: publication is not idempotent

`publishNow()` generates a new random event identifier on every call. The hub `publish()` client has no producer idempotency tuple. A queue retry after an uncertain append can duplicate the event under a new identifier.

Signup and paid-sale handlers protect important records with unique constraints. Email and Activity side effects can still repeat.

The event identifier joins Activity steps across Workers. A step is one displayed unit of work inside an action. The identifier combines the published event and its subscriber step. It is not a stable publication idempotency key across retries.

## Operational limitation: multi-stream Activity append is not atomic

`POST /api/append` loops through stream names sequentially. Each append has its own stream-object commit. A later failure leaves earlier streams updated.

```ts
// apps/hub/routes/api/append.ts:6-9
export const POST = defineHandler.withValidator({ body: AppendInput })(async (_c, { body }) => {
  for (const stream of body.streams) await append(stream, body.events, body.mark);
  return AppendOutput.parse({ appended: true });
});
```

One Activity event can target a user stream and the shared `admins` stream. Each viewer has a separate stream. The `mark` option records the previous tail for bounded recent-history reads. A partial failure can therefore show an event to one viewer and not another. Reporting is best effort and does not roll back business work.

## Operational limitation: recent reads can be partial

Page middleware calls the hub's `recent()` operation to load Activity history. `recent()` uses `streamOf().since()` to read pages after the oldest retained mark. When a page response is unsuccessful, `since()` returns collected events and the current offset instead of throwing.

A page can render partial Activity history without an explicit error. Live events after connection can still arrive. This availability choice prevents hub failure from blocking every page.

## Operational limitation: subscription registration can fail silently to users

`followed.following()` logs registration errors and clears its cached promise for retry. It catches the error and does not fail the current application request (`packages/activity/src/bus.ts:100-112`).

Pages can therefore render while subscriptions are absent. Operators must monitor registration logs and subscription lag rather than treating a rendered page as proof of active delivery.

## Operational limitation: Activity is not an audit ledger

Activity and outcome sinks catch and log failures. They never undo saved business state. Out-of-order events are folded, but missing events cannot be reconstructed by the pane.

Activity is suitable for progress display and test synchronization. It is not proof that every business effect occurred. Outcome sinks publish saved records, but their failures are also logged rather than rolled back.

The `x-activity` request header carries an action identifier and viewer list between applications. Activity middleware parses it without independent authentication or schema validation. Forged trace metadata can pollute Activity streams even though it does not grant business permissions. The parsing path is `packages/activity/src/server.ts:183-205`.

## Operational limitation: click deduplication has a race

A partner can have several referral links. The service records a click with the partner, optional link, and a salted hash of the visitor's Internet Protocol address. The 24-hour click check performs a read before insert. The schema has no matching unique constraint. Concurrent requests with the same partner and address hash can both insert.

Deduplication is also per partner rather than per link. Link-level click totals do not represent every raw redirect.

## Operational limitation: Checkout capacity is not reserved

The shop checks `placesLeft` before creating Stripe Checkout. That value is venue capacity minus non-refunded ticket rows. Paid ticket counts change only after Stripe events reach the affiliate service.

Concurrent buyers can pass the check before any paid sale exists. `Math.max(0, capacity - sold)` prevents negative display values but does not prevent overselling.

A hard capacity guarantee needs a reservation or serialized inventory decision outside current code.

## Operational limitation: manual payout is a record, not payment proof

A partner without a Stripe Connect account, or without payouts Stripe configuration, receives payout status `manual`. Claimed sales become `paid`. No external transfer is created or verified.

Administrators need a separate process to pay and reconcile those partners. The status should not be interpreted as confirmed bank receipt.

## Operational limitation: renewal `netCents` is unset

The renewal insert computes commission from paid amount minus tax. It does not set the sale's `netCents` column at this commit.

The nullable field remains null. Code that later expects every paid renewal to have a stored before-tax amount must account for that behavior.

## Operational limitation: pull-wake stream loss

A pull-wake subscription requires an existing wake stream. If that stream is missing, `writeWakeEvents()` logs a warning and drops the events instead of retrying.

Current application subscriptions use `webhook`, not `pull-wake`. This limitation belongs to the shared package's public interface rather than the active application path.

## Operational limitation: a lost on-sale queue message is not repaired

`venuePaid()` sets `onSaleAt` before it sends the on-sale queue message. If the send fails, the daily rerun no longer selects that event because `onSaleAt` is already set. The shop therefore never receives the `OnSale` event. Current source has no separate repair for this case.

## Operational limitation: external resource transactions do not exist

Database batches, stream appends, queue sends, email, and Stripe calls have separate commit boundaries. A process failure can leave a completed earlier stage and an incomplete later stage.

The design handles this with idempotent records and scheduled repair. The affiliate daily job releases holds, resumes payouts, and rechecks venue publication. The hub daily job compares stream tails with acknowledged offsets and sends missed wakes. Neither creates an atomic cross-service transaction.

```mermaid
flowchart TD
    D[Database commit] --> Q[Queue send]
    Q --> S[Stream append]
    S --> W[Wake and business work]
    W --> X[External Stripe or email effect]
    D -. No shared transaction .- X
    S -. Missed wake repaired daily .- R[Recheck]
    Q -. Retry may repeat effect .- R
    X -. Idempotency and lookup required .- R
```

## Verified versus unverified summary

| Area | Current evidence | Remaining boundary |
|---|---|---|
| Four domain-stream flows | Complete producer, hub, wake, and consumer code | Deployment and uncertain-retry behavior |
| Development tests | Real local applications and streams | No production latency or deployment proof |
| Stripe tests | Real test-mode accounts and objects | Live accounts and webhooks unconfigured |
| Demo production | Destructive export and remote execution pipeline | Missing venue and event table mappings |
| Activity | Durable streams and browser projection | Best-effort reporting and unauthenticated trace metadata |
| Payouts | Persistent saga and test-mode verification | Manual reconciliation and live-operation checks |

A **persistent saga** here means a multi-stage payout whose durable state lets later attempts resume. The Stripe test suite verifies that behavior only in test mode (`e2e/stripe/stripe.test.ts:83-96`).

**Aha:** The largest remaining gaps are operational rather than conceptual. The source implements the main architecture. Deployment state, duplicate side effects, inventory races, and forged Activity metadata now determine whether that architecture is safe for a real program.

## Related documents

[Configuration and deployment](17-configuration-deployment.md) lists unfinished setup. [Critical assessment](21-critical-assessment.md) ranks the architectural consequences. [Test strategy](18-test-strategy.md) separates demonstrated behavior from untested cases.

## Next document

Continue to [Critical assessment](21-critical-assessment.md) for strengths, defects, and recommended priorities.
