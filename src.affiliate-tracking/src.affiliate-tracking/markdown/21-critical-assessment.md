# Critical assessment

The repository has a coherent service split and strong retry-aware data models. Its main risks sit at external side effects, inventory control, deployment state, and observability trust. It should not be treated as production-ready solely because development tests pass.

## Overall judgment

The architecture is well suited to a host-attached affiliate service. Identity remains in the host. Program state remains in the affiliate service. Stream state remains in the hub. Typed contracts make those boundaries explicit.

The money implementation is more mature than a typical demonstration. It handles organiser shares, rule-specific commission, renewals, refunds, disputes, exchange rates, payout recovery, and clawbacks.

Current gaps are concrete. Live Stripe is unconfigured. The hub deployment is unfinished. Ticket inventory is not serialized. The production demo script has schema drift. Publication retries can duplicate side effects.

## What the design does well

### Clear ownership boundaries

The shop owns users and ticket sales. The affiliate service owns partners and money. The hub owns opaque stream data. No component needs a second copy of another component's primary records.

This reduces schema coupling. Suspension can disable earning without disabling host identity. New event types do not require hub schema changes.

### Typed contracts at both ends

Host and hub operations use shared Zod input and output schemas. Clients parse before sending and after receiving. Routes validate with the same definitions.

The host contract also isolates stream names and event payloads. The shop can type-check without importing affiliate runtime code.

### Retry safety through database invariants

Unique user referrals, Checkout sessions, invoices, and pending payouts close important duplicate windows. Refund versions and unique clawbacks protect concurrent reversal handling.

The payout transfer group provides recovery after an uncertain Stripe response. This is stronger than relying only on an idempotency key.

```ts
// apps/affiliates/src/payouts.ts:274-291
async function transfer(payout: Payout, destination: string): Promise<string> {
  const group = transferGroup(payout.id);
  const existing = await payoutsStripe().transfers.list({ transfer_group: group, limit: 1 });
  const found = existing.data[0];
  if (found) return found.id;
  const made = await payoutsStripe().transfers.create(
    {
      amount: payout.amountCents,
      currency: payout.currency,
      destination,
      transfer_group: group,
      metadata: { partner_id: payout.partnerId, payout_id: payout.id },
    },
    { idempotencyKey: `affiliates_transfer_${payout.batchKey}` },
  );
  return made.id;
}
```

### Convergent refund processing

Stripe running totals replace per-event increment logic. Older refund events cannot move totals backward. Dispute closure rules resist late open events.

Refund application rereads after version races. Clawback insertion and cleanup share a batch with guarded sale changes.

### Real integration tests

Development tests run real applications, migrations, identity, queues, streams, and email. Most assertions wait on public Activity and outcome streams rather than private mocks.

Stripe tests use real test accounts and Checkout. Protocol tests run against a real Void application with external conformance cases.

### Resource-conscious stream topology

One stream maps to one Durable Object. Directory state shards by the first path part. Broad patterns use a separate catch-all shard.

High-volume Activity writes bypass subscription lookup. Recent reads use 30 marks instead of requiring complete history. These choices limit unnecessary object coordination.

```ts
// apps/hub/src/streams.ts:92-106
export async function append(name: string, events: unknown[], mark: boolean) {
  const stream = streamOf(name);
  if (mark) await Marks.get(name).mark(await stream.end());
  let added = await stream.add(events);
  if (added.status === 404) {
    await stream.create();
    added = await stream.add(events);
  }
  if (!added.ok) throw new Error(`Stream ${name}: ${added.status} ${await added.text()}`);
}
```

The design still creates many objects for many viewers and streams. Its sharding reduces coordination but does not eliminate platform request or storage charges.

## Highest-priority defect: ticket inventory is not serialized

The shop checks capacity before creating Checkout. Paid sales are counted later in the affiliate service. No reservation ties a Checkout to one available place.

Two buyers can see one remaining place and both pay. Clamping `placesLeft` to zero hides negative display values but does not prevent overselling.

This is the most important business correctness gap for limited-capacity events. A production deployment needs an explicit inventory policy:

- Reject overselling with an atomic reservation and expiry.
- Allow overselling deliberately and report it as policy.
- Serialize Checkout creation and payment confirmation through one inventory owner.

The current source implements none of those complete policies.

## High-priority gap: publication retries can duplicate effects

`publishNow()` creates a fresh identifier on every call. The hub publish path has no producer idempotency key. A lost response can therefore produce two different appended envelopes.

Database-backed sign-up and sale handlers absorb many duplicates. Email, Activity, and other external effects do not necessarily absorb them.

A stable event identifier must be created before queueing and reused on retry for end-to-end deduplication. Alternatively, the hub needs producer-based idempotency and consumers need their own deduplication records.

## High-priority operational gap: deployment evidence is incomplete

The hub plan says deployment has not occurred. The shop lock file still records moved objects. Live Stripe settings and webhooks are absent.

Local test success does not close these gaps. Deployment order, secret presence, public wake addresses, and live webhook signatures require verification in the target environment.

Production readiness needs a deployment checklist with observed results, not only source commands.

## High-priority tooling defect: production demo script has schema drift

The script rejects `venues` and `events` because its table map omits them. The same script deletes live data when used.

The destructive command should remain unavailable until its table inventory is generated or updated and tested against the current schema. Dependency order must be verified explicitly.

## Medium-priority risk: a lost on-sale message has no repair

The event update and the on-sale queue send are separate commits. `venuePaid()` sets `onSaleAt` before sending the queue message. If that send fails, the daily rerun no longer selects the event, and the shop never publishes the on-sale email. The fix is to enqueue before marking, or to select events whose notification was never confirmed.

## Medium-priority risk: Activity trace metadata is forgeable

`x-activity` selects action identifiers and viewers without independent authentication or schema validation. Any caller reaching a covered mutation can attempt to inject false Activity steps.

This does not directly grant administrator privileges. It undermines the pane as a trustworthy operational view and can target other viewers' streams.

Activity middleware should accept trace metadata only across authenticated internal calls or validate it against a signed trace credential. Public requests should receive a fresh server-owned trace.

## Medium-priority risk: Activity delivery can diverge across viewers

One Activity event can be appended to several viewer streams. The hub writes those streams sequentially without a cross-stream transaction. Sink errors are logged and swallowed.

A viewer can therefore miss an action that another viewer sees. Recent reads can also return partial history without throwing.

This is acceptable only if Activity is explicitly treated as best-effort observability. It must not become an authorization or audit source.

## Medium-priority risk: click deduplication is not atomic

The application checks for an existing click before insertion. No unique key enforces one click per partner, hash, and rolling 24-hour period. Concurrent requests can create duplicates.

A fixed Coordinated Universal Time day bucket could support a uniqueness constraint, but it would change the rolling-window semantics. The desired counting policy should be decided before changing the schema.

## Medium-priority risk: registration failure is decoupled from page health

Subscription registration failures are logged and swallowed. Pages continue to render without active consumers. This improves availability but can hide a stopped event pipeline.

Deployment health checks should inspect subscription presence and lag. Logs need alerting because the page itself does not expose registration failure consistently.

## Lower-priority correctness gaps

### Renewal net amount is missing

`recordRenewal()` calculates commission before tax but does not set `netCents`. Consumers expecting a complete financial record must handle null. The column should be populated consistently if later reporting depends on it.

### Pull-wake events can be dropped

A missing pull-wake stream logs a warning and drops wake events. Other unsuccessful writes restore and retry. Applications using pull-wake need provisioning and monitoring for the required stream.

Current applications use webhook subscriptions, so this is a shared-package risk rather than an active application failure.

### Manual payout completion needs reconciliation

Manual status marks sales paid without proving an external transfer. Operations need a separate confirmation and reconciliation record if manual payment is used.

### Foreign-currency settlement can lag

Settlement processes at most 100 foreign-currency rows per partner per attempt and skips missing conversion evidence. Unsettled rows remain outside the claim. Monitoring should report unsettled approved balances rather than treating every payout run as complete coverage.

## Transaction-boundary assessment

```mermaid
flowchart TD
    A[Local D1 batch] --> B[Queue]
    B --> C[Hub stream]
    C --> D[Wake]
    D --> E[Business database]
    E --> F[Stripe or email]
    A -. Not atomic with .- F
    B -. Retry .- B
    C -. Daily recheck .- D
    E -. Idempotency and version guards .- E
    F -. Stable external lookup required .- F
```

The system does not have distributed atomicity. It relies on convergence. That is appropriate for this architecture when every handler is idempotent and every external call has a stable lookup.

The weakest points are handlers without stable deduplication and side effects without reconciliation.

## Priority matrix

| Priority | Area | Why it matters | Required direction |
|---|---|---|---|
| 1 | Ticket inventory | Real customers can be charged beyond capacity | Choose and implement an explicit reservation or overselling policy |
| 1 | Hub and live Stripe deployment | Production paths are not verified | Deploy in order and verify real settings and wakes |
| 1 | Production demo script | Destructive command fails against current schema | Fix table coverage and dependency order before use |
| 2 | Publication idempotency | Retries can duplicate emails and events | Reuse stable event identity and deduplicate at transport or consumer |
| 2 | Activity trace trust | Operational data can be forged or fragmented | Authenticate traces and define best-effort semantics |
| 2 | Inventory and integration testing | Current tests do not exercise critical races | Add concurrent inventory and publication-failure cases |
| 3 | Click counting | Concurrent duplicate counts distort analytics | Decide rolling-window policy and enforce it atomically |
| 3 | Subscription observability | Pages can look healthy while consumers are absent | Add lag and registration health checks |
| 3 | Schema consistency | Renewal and settlement fields can be incomplete | Backfill invariants and expose unsettled balances |

## Recommended production gates

```mermaid
flowchart TD
    G1[Deploy hub and verify bindings] --> G2[Verify Stripe test and live configuration]
    G2 --> G3[Resolve inventory policy]
    G3 --> G4[Stabilize publication identity]
    G4 --> G5[Fix destructive demo tooling]
    G5 --> G6[Add race and failure-injection tests]
    G6 --> G7[Monitor subscription lag and unsettled balances]
    G7 --> G8[Reconcile manual payouts]
```

Before real ticket sales, the first three gates are essential. Publication identity and destructive-tool safety should follow before broad operational use. Remaining work improves integrity and operability.

## Final assessment

The source demonstrates strong architectural instincts. The service boundaries are clear. The money model preserves useful evidence. The test strategy exercises real systems rather than shallow mocks.

The remaining work is not a rewrite. It is a set of explicit correctness and operational gates. Inventory, idempotent publication, deployment verification, and destructive-tool repair deserve attention first.

**Aha:** The code already handles the hardest distributed-system problems in several places. Its transfer lookup and refund versions show the right pattern. Applying that same rigor to inventory and publication would address the largest remaining inconsistencies.

## Related documents

[Work-in-progress boundaries](20-work-in-progress.md) lists current implementation status. [End-to-end flows](16-end-to-end-flows.md) shows where each risk occurs. [Test strategy](18-test-strategy.md) defines which claims have direct test evidence.

## Next document

Continue to [Glossary](22-glossary.md) for the domain and platform terms used throughout the exploration.
