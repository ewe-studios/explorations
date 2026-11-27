# Critical assessment

The core stream design is coherent and has strong cost controls. The current commit also has deployment drift, an inactive fan-out deduplication path, incomplete expiry cleanup, and missing backpressure. These issues are visible in source and should be addressed before treating every package as production-ready.

## What the design does well

The server has clear ownership boundaries. One object sequences each stream. Domain functions sit below transport adapters. Hot writes commit before notifications and fan-out. Offsets survive rotation. Read responses have explicit cache rules. Realtime attachments preserve connection state across hibernation.

The cost mechanisms address real Cloudflare dimensions. WebSocket hibernation targets idle wall-clock duration. Cache and coalescing target repeated reads. SQLite and R2 divide hot and cold work. Fan-out batches and queues bound concurrency. The implementation does not hide these choices in infrastructure outside the application.

The test tree is broad. It covers ordinary behavior, restarts, faults, concurrent access, cache semantics, realtime framing, and subscription flows. Conformance tests provide an external protocol check. Load tools can compare Server-Sent Events and long polls through different network paths.

## High priority: fan-out deduplication is inactive

Production fan-out writes these headers.

```ts
// packages/server/src/http/v1/estuary/publish/fanout.ts:59-63
if (producerHeaders) {
  headers.set("X-Producer-Id", producerHeaders.producerId);
  headers.set("X-Producer-Epoch", producerHeaders.producerEpoch);
  headers.set("X-Producer-Seq", producerHeaders.producerSeq);
}
```

The append parser reads `Producer-Id`, `Producer-Epoch`, and `Producer-Seq`. No production translation exists. The fan-out sequence is persisted but unused by destination deduplication. Retries can append duplicates.

The test worker translates equivalent values into the expected unprefixed names. This creates a test-to-production gap. The fix should align production names and add a test through the real fan-out function and real append parser. A unit test of `evaluateProducer` alone cannot detect the transport mismatch.

The impact is correctness and cost. Duplicate destination messages consume row writes, storage, notifications, and reader bandwidth. Consumers may also process repeated business events.

## High priority: supplied class configuration does not match source

The Worker exports `StreamSubscribersDO`. The supplied Wrangler configuration uses `SubscriptionDO` in both binding and migration.

```toml
# packages/server/wrangler.toml:6-19
[durable_objects]
bindings = [
  { name = "STREAMS", class_name = "StreamDO" },
  { name = "SUBSCRIPTION_DO", class_name = "SubscriptionDO" },
  { name = "ESTUARY_DO", class_name = "EstuaryDO" },
]

[[migrations]]
tag = "v1"
new_sqlite_classes = ["StreamDO"]

[[migrations]]
tag = "v2"
new_sqlite_classes = ["SubscriptionDO"]
```

This is not only a naming preference. Wrangler must resolve the exported class and migration class. A deployment should use one consistent name across source export, binding, migration, tests, and administration interfaces. Existing deployed state also needs migration care when class identities change.

The older two-Worker architecture explains several related mismatches. The command-line setup imports absent `core` and `subscription` packages. Subscription administration expects `CORE` and `SUBSCRIPTION` services. Current source combines both capabilities in `server` and uses `EstuaryDO` rather than `SessionDO`.

```mermaid
flowchart TD
    O[Older names and templates] --> C[core and subscription packages]
    O --> D[SubscriptionDO and SessionDO]
    O --> E[CORE and SUBSCRIPTION services]
    N[Current implementation] --> S[server package]
    N --> F[StreamSubscribersDO and EstuaryDO]
    C -.Absent.-> S
    D -.Mismatch.-> F
    E -.Needs adapter.-> S
```

## High priority: local setup and load entry points are stale

The root `test:all` task references `packages/core` and `packages/subscription`. The setup wizard generates imports from those package names. The load runner sets `CORE_CWD` to `packages/core`.

```ts
// packages/loadtest/src/run.ts:57-58
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const CORE_CWD = path.resolve(__dirname, "..", "..", "core");
```

Those directories do not exist at the explored commit. Distributed load mode can still target a deployed URL. Local mode requires correction. The wizard needs new templates for the combined server or a deliberate restoration of the old packages.

The command-line project output also shows an older subscribe route and body. The generated client exposes an estuary management `POST` that the router does not register. Documentation and generated artifacts need a single regeneration and verification step.

## High priority: the write batch helper is not transactional

`StreamDoStorage.batch()` awaits deferred statements in sequence. It does not open a SQLite transaction or roll back earlier statements. The object gate prevents interleaving, but a later failure can leave partial operation, metadata, or producer writes.

```ts
// packages/server/src/storage/stream-do/queries.ts:48-52
async batch(operations: BatchOperation[]): Promise<void> {
  for (const op of operations) {
    await op();
  }
}
```

Create also inserts stream metadata before executing its initial-body batch. A later failure can leave a created stream without the intended body. Application recovery and tests should cover these partial-write cases. Code comments that call the batch atomic should not be treated as proof of rollback.

## High priority: one large operation can exceed the read chunk target

The hot reader stops before adding another operation when existing data would cross the target. That guard does not reject the first oversized operation. A single append can therefore return more than the nominal 262,144-byte target.

```ts
// packages/server/src/storage/stream-do/read.ts:65-69
for (const row of rows) {
  if (bytes + row.size_bytes > maxChunkBytes && bytes > 0) {
    reachedLimit = true;
    break;
  }
```

Clients must stream or bound response memory independently of the documented target. A stricter implementation would slice large binary operations or reject them under an explicit protocol limit.

## Medium priority: expiry leaves cold objects

Lazy stream expiry removes SQLite and registry records. It does not list or delete R2 objects.

```ts
// packages/server/src/http/v1/streams/index.ts:134-141
private async getStream(streamId: string): Promise<StreamMeta | null> {
  const result = await this.storage.getStream(streamId);

  if (!result) return null;
  if (isExpired(result)) {
    await this.deleteStreamData(streamId);
    return null;
  }
```

No access means no lazy deletion. Access after rotation can remove the segment index while leaving objects in R2. Explicit `DELETE` does remove cold objects. Estuary alarms use that explicit path.

A deployment that relies on expiry needs an R2 lifecycle rule or an external sweeper. The sweeper must not delete objects still referenced by live segment metadata. Monitoring should measure orphan count and storage bytes.

## Medium priority: live backpressure and limits are incomplete

WebSocket broadcasts call `ws.send` without checking `bufferedAmount`. Slow clients can accumulate outbound work until an error occurs. There is no per-connection drop, disconnect, or queue threshold in application code.

`MAX_SSE_CLIENTS_DEFAULT` is declared as 10,000 but is not enforced in current source. `SSE_RECONNECT_MS` is declared as 55,000 but only tests refer to an older timer. `MAX_INLINE_FANOUT` is declared in an environment type but not read by `StreamSubscribersDO`.

These unused constants can mislead operators into believing limits exist. Capacity controls should be implemented and tested, or removed from the configuration surface until they are real.

## Medium priority: long-poll request amplification

The four-second timeout is bounded, but continuous clients reconnect for the whole idle period. Timeout responses are `no-store`. Ten thousand continuously polling clients can produce 6.48 billion requests in a 30-day month before any other traffic.

Pre-caching helps only when a write produces data. It does not cache empty timeout loops. Long-poll users need backoff and monitoring. Server-Sent Events are the better fit for many idle readers on Workers Standard with hibernating objects.

The cost document derives an illustrative combined Worker and Durable Object request overage of $2,912.85 for that scenario. Actual cost depends on topology and current prices. The request volume itself is the primary warning.

## Medium priority: cross-object consistency is limited

Subscription creation updates three object families without one transaction. Rollback handles a forward-link failure for a new estuary. Later reverse-link or alarm failures can leave partial state. Expiry logs cleanup failures and still clears local records.

Source append and fan-out are also separate. A source commit can succeed while destination delivery fails or is skipped. Queue retries handle some failures. Circuit-open mode without a queue deliberately skips delivery. Metrics do not cover every fan-out branch.

Operators need reconciliation tools for forward and reverse links, destination offsets, and dead-letter messages. At-least-once language is not sufficient until the producer-header defect is fixed.

## Lower priority: initial estuary content is surprising

Subscription creates an estuary with a `PUT` body of `{"expiresAt":...}`. That body becomes initial stream content. It does not set the stream expiry header. The separate estuary alarm controls deletion.

This may be intentional metadata, but it appears in the same message log as source events. Clients that expect only source payloads must account for it. A cleaner design would use stream expiry metadata or a separate control record.

## Cost claims need measurements

The repository README includes monthly dollar comparisons. Those figures are not linked to reproducible benchmark output in the repository. The cost model depends on active object count, requests, rows, storage, cache topology, and fan-out.

The cost exploration therefore uses explicit formulas and official prices. It shows that connection count alone is insufficient. One object with 10,000 sockets differs from 10,000 active objects. A continuous long-poll fleet can also cost more than an idle hibernated fleet.

```mermaid
flowchart LR
    A[Protocol correctness] --> B[Header and route drift]
    C[Deployment correctness] --> D[Class and package drift]
    E[Retention correctness] --> F[Orphaned R2 objects]
    G[Scale correctness] --> H[Backpressure and request amplification]
    I[Cost correctness] --> J[Measure objects, requests, rows, and fan-out]
    B --> K[Required engineering follow-up]
    D --> K
    F --> K
    H --> K
    J --> K
```

## Recommended order of work

1. Align fan-out producer headers and add a production-path regression test.
2. Reconcile Durable Object class names in source and Wrangler configuration.
3. Update command-line, administration, root task, and local load-test package references.
4. Add cold-object retention cleanup and orphan monitoring.
5. Implement live connection limits and backpressure policy.
6. Add long-poll client backoff guidance and account-level request alerts.
7. Regenerate OpenAPI and client output, then compare every route.
8. Add fan-out reconciliation and complete metrics for inline, queued, and expiry paths.

**Aha:** The most serious issues are at composition boundaries. Individual stream functions are carefully structured. The larger risks appear where fan-out meets producer parsing, where old setup templates meet the combined server, and where lazy expiry meets a second storage system.

## Related documents and next step

Read [Estuary publish and subscribe](09-estuary-publish-subscribe.md) for the header defect. [Security and configuration](11-security-and-configuration.md) covers class bindings. [Cloudflare cost controls](10-cloudflare-cost-controls.md) provides the resource calculations. Continue to the [Glossary](16-glossary.md).

## Next document

Continue to the [Glossary](16-glossary.md).
