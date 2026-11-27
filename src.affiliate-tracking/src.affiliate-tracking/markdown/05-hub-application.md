# Hub application

The hub is a private stream service for the other Workers. It stores stream events in Durable Objects. It does not know users, orders, partners, or the public addresses of its callers.

A **Worker** is Cloudflare's serverless application runtime. A **Durable Object** is a named, single-location object with serialized access to its own SQLite storage. A **service binding** lets one Worker call another without a public address. The applications use **Void**, the Cloudflare application framework; `defineConfig` and `workers_dev` are its deployment settings. `@durable-streams/server-cloudflare` is the external package that implements the open Durable Streams protocol.

## A private Worker with five object roles

`apps/hub/void.config.ts` disables the development address and preview addresses. Other Workers reach the hub through service bindings. `apps/hub/env.ts` requires one shared `HUB_TOKEN`.

```ts
// apps/hub/void.config.ts:5-12
export default defineConfig({
  cloudflare: {
    name: "hub",
    // No address of its own: workers call it through their bindings to it.
    workers_dev: false,
    preview_urls: false,
  },
});
```

The hub has five Durable Object roles. Each role has a narrow owner.

| Binding class | Implementation | State and responsibility |
|---|---|---|
| `Streams` | `StreamObject` from `@durable-streams/server-cloudflare` | One object per stream, with events in its own SQLite database |
| `Directory` | `directoryState` | Stream names, subscription links, patterns, and the subscription registry |
| `Subscriptions` | `subscriptionState()` | One object per subscription, with cursors, leases, retries, and alarms |
| `Signing` | `signingState` | The persistent Ed25519 wake-signing key pair |
| `Marks` | Local durable state | Up to 30 earlier offsets for each read stream |

The first four classes are small adapters. A **durable-state interface** is Void's typed wrapper around one object's saved value and SQLite tables. An adapter exposes that interface as a Durable Object binding. `Marks` is the only hub-specific state machine. It is its own object, one per stream name.

```mermaid
flowchart TD
    W[Calling Worker] --> M[Bearer-token middleware]
    M --> R[Hub route]
    R --> S[Stream object]
    R --> D[Directory object]
    R --> B[Subscription object]
    B --> K[Signing object]
    R --> A[Marks object]
    S --> Q[(Object SQLite)]
    D --> DQ[(Shard SQLite)]
    B --> BQ[(Subscription SQLite)]
```

The hub therefore separates payload storage from delivery state. A stream object does not scan every other stream. The directory finds candidate subscriptions. Each subscription object then decides whether work is pending.

## Two stream modes: read and followed

`apps/hub/src/streams.ts` defines two modes. A **read stream** receives high-volume events that clients read directly. A **followed stream** represents domain work that subscribers must process.

| Operation | Mode | Subscriber lookup | Purpose |
|---|---|---|---|
| `append(name, events, mark)` | Read | No | Add an event array to one stream directly; `mark` records the previous tail for recent reads |
| `publish(stream, event)` | Followed | Yes | Add one event and wake interested subscriptions |
| `recent(name)` | Read | No | Read from the oldest retained mark |
| `recheckAll()` | Followed | Yes | Repair missed wake delivery |

The `mark` flag matters only to read streams. A marked append stores the tail observed before the new events. `recent()` starts from the oldest stored mark, so it returns a bounded recent window instead of the entire history.

The read path avoids subscription work. The followed path uses `createStreams().append`, which combines the protocol write with subscription notification.

```ts
// apps/hub/src/streams.ts:42-47
export const publish = (stream: string, event: unknown) =>
  streams.append(bindings, ORIGIN, stream, event);

/** Wake every subscriber whose stream has gone past what it has acknowledged. */
export const recheckAll = () => streams.recheckAll(bindings, ORIGIN);
```

Both modes use the reserved mount path `/streams`. The synthetic origin is `https://hub`. Only the path matters during service-binding calls. The origin still gives subscription callbacks a valid absolute address.

```ts
// apps/hub/src/streams.ts:17-35
export const ROOT = "/streams";
export const ORIGIN = "https://hub";

const streams = createStreams({
  root: ROOT,
  streams: createStreamsHandler({ cors: false, auth: () => undefined }),
  subscriptions: Subscriptions,
  directory: Directory,
  signing: Signing,
});
```

Cross-Origin Resource Sharing is disabled because browsers do not call the hub directly. The inner authentication callback returns `undefined`. The outer Worker middleware has already authenticated the caller.

## The three typed hub operations

`apps/hub/src/contract.ts` defines each input and output once. Routes validate with those schemas. The client uses the same schemas for static types and runtime parsing.

A stream name contains slash-separated path parts. It cannot contain `?`, `#`, or empty parts. Names beginning with `__ds` are reserved for the stream control protocol.

| Route | Input | Output | Effect |
|---|---|---|---|
| `POST /api/append` | At least one stream and event; optional `mark` | `{ appended: true }` | Append the same ordered events to every named read stream |
| `POST /api/recent` | One stream | Events and final offset | Read from the oldest retained mark |
| `POST /api/publish` | One stream and one event | Tail offset and subscriber identifiers | Append and notify subscriptions |

```ts
// apps/hub/src/contract.ts:17-33
export const AppendInput = z.object({
  streams: z.array(Stream).min(1),
  events: z.array(z.unknown()).min(1),
  mark: z.boolean().default(false),
});
export const AppendOutput = z.object({ appended: z.literal(true) });

export const RecentInput = z.object({ stream: Stream });
export const RecentOutput = z.object({ events: z.array(z.unknown()), offset: z.string() });

export const PublishInput = z.object({ stream: Stream, event: z.unknown() });
export const PublishOutput = z.object({ offset: z.string(), subscribers: z.array(z.string()) });
```

The append route processes stream names sequentially. It does not provide one transaction across those streams. A later failure can leave earlier streams appended.

```ts
// apps/hub/routes/api/append.ts:6-9
export const POST = defineHandler.withValidator({ body: AppendInput })(async (_c, { body }) => {
  for (const stream of body.streams) await append(stream, body.events, body.mark);
  return AppendOutput.parse({ appended: true });
});
```

A queue retry after such a failure must therefore tolerate duplicate events. The hub contract does not supply idempotency keys for this multi-stream operation.

## Direct append, creation, and paged reads

`streamOf(name)` builds a direct client for one stream object. Creation uses `PUT` and sets `stream-ttl` to 2,592,000 seconds. That is 30 days. Append sends a JavaScript Object Notation array. The stream server stores each array item as a separate event.

```ts
// apps/hub/src/streams.ts:51-68
const UNUSED_SECONDS = 30 * 24 * 60 * 60;

function streamOf(name: string) {
  const path = `${ROOT}/${name}`;
  const url = `${ORIGIN}${path}`;
  const object = Streams.get(path);
  return {
    create: () =>
      object.fetch(url, {
        method: "PUT",
        headers: { ...JSON_TYPE, "stream-ttl": String(UNUSED_SECONDS) },
      }),
    add: (events: unknown[]) =>
      object.fetch(url, { method: "POST", headers: JSON_TYPE, body: JSON.stringify(events) }),
```

The first append can receive 404 because the stream does not exist. The helper creates it and retries once. Any remaining unsuccessful status throws with the stream name, status, and response body.

`since(offset)` loops until `stream-up-to-date` is `true`. It appends each page's events and advances to `stream-next-offset`. An unsuccessful read returns the events collected so far and the last offset. It does not throw.

`since()` is the internal paged reader. `recent()` is the hub operation that chooses a starting mark and calls it. `readOn()` in the streams package is the consumer-side equivalent for followed streams. All three follow the same page protocol but serve different callers.

```ts
// apps/hub/src/streams.ts:75-87
async since(offset: string): Promise<{ events: unknown[]; offset: string }> {
  const events: unknown[] = [];
  let at = offset;
  for (;;) {
    const read = await object.fetch(`${url}?offset=${encodeURIComponent(at)}`);
    if (!read.ok) return { events, offset: at };
    events.push(...((await read.json()) as unknown[]));
    at = read.headers.get("stream-next-offset") ?? at;
    if (read.headers.get("stream-up-to-date") === "true") return { events, offset: at };
  }
}
```

This difference matters. A failed `recent()` read can return a partial result. The caller must not treat that result as proof of a complete history.

## Marks bound recent-history reads

A full activity history can grow without limit. `Marks` keeps the 30 offsets that preceded the latest marked appends. `recent()` starts at the oldest retained mark, not necessarily at the stream start.

```ts
// apps/hub/durable-objects/marks.ts:6-21
const KEPT = 30;

export const Marks = defineDurableState({
  initialState: { offsets: [] as string[] },
  methods: {
    mark(context, offset: string) {
      context.state.offsets = [...context.state.offsets, offset].slice(-KEPT);
    },
    from(context) {
      return context.state.offsets[0] ?? "-1";
    },
  },
});
```

The mark is the stream tail **before** the new events. For example, suppose marked appends end at offsets 10, 20, and 30. The marks before those appends could be 0, 10, and 20. A later recent read starts at 0. It includes all three appends.

When more than 30 marks exist, older marks disappear. A recent read returns only the retained window. With no marks, `from()` returns `-1`, so the read starts at the beginning.

```mermaid
sequenceDiagram
    participant C as Caller
    participant H as Hub append route
    participant M as Marks object
    participant S as Stream object
    C->>H: Append events with mark=true
    H->>S: HEAD for current tail
    S-->>H: Offset 20
    H->>M: Keep offset 20 among last 30 marks
    H->>S: Append new events
    C->>H: Recent
    H->>M: Oldest retained offset
    M-->>H: Offset 0
    H->>S: Read pages from offset 0
    S-->>H: Events and current tail
```

Marking and appending are separate operations. A failure between them can leave a mark without its intended events. The next recent read can include that earlier region again. Consumers need event-level idempotency if duplicates matter.

## Empty streams and catch-all protocol routing

`routes/streams/[...path].ts` forwards `GET`, `POST`, `PUT`, and `DELETE` to the composed stream handler. Void sends `HEAD` through the `GET` export.

A `GET` for a missing one-part stream name receives special treatment. The route creates the stream and repeats the request. This lets a reader wait before the first write.

```ts
// apps/hub/routes/streams/[...path].ts:6-15
const handle = defineHandler(async (c) => {
  const found = await serve(c.req.raw);
  const path = c.req.param("path") ?? "";
  const waitable = c.req.method === "GET" && path !== "" && !path.includes("/");
  if (found.status !== 404 || !waitable) return found;
  await create(path);
  return serve(c.req.raw);
});
```

The exception applies only to one-part names. It does not create a missing nested path such as `events/signups`. Explicit append and publish operations create those streams when needed.

## Bearer checks and wake-answer exceptions

Every ordinary hub request requires `Authorization: Bearer <HUB_TOKEN>`. Hono's bearer middleware compares the token. An invalid or missing token receives 401.

Three subscription-answer routes bypass that Worker token. They still require the wake-specific callback token inside the subscription implementation.

```ts
// apps/hub/middleware/01.workers.ts:9-15
const ANSWER = /^\/streams\/__ds\/subscriptions\/[^/]+\/(callback|ack|release)$/;

export default defineMiddleware(async (c, next) => {
  if (c.req.method === "POST" && ANSWER.test(c.req.path)) return next();
  return bearerAuth({ token: env.HUB_TOKEN })(c, next);
});
```

The exception is deliberately narrow. It covers only `POST` requests for `callback`, `ack`, and `release`. Subscription creation, stream reads, and key retrieval still require the shared Worker token.

## Daily repair after a missed notification

A protocol write and its subscriber notification are separate steps. `createStreams` preserves a successful write if notification fails. The daily schedule calls `recheckAll()` to compare stored tails with acknowledged offsets.

```ts
// apps/hub/crons/daily.ts:7-9
export const cron = "23 3 * * *";

export default defineScheduled(() => recheckAll());
```

The schedule runs at 03:23 every day. Recheck covers named stream links. It does not replace prompt notification after ordinary appends. A missed wake can therefore remain idle until the next write or daily repair.

**Aha:** The hub removes business knowledge without removing authorization. Callers prove Worker identity with one token. Each application still decides what its own browser users may read. The hub stores opaque names and payloads, so new application event types do not require hub changes.

## Failure and completeness boundaries

- Multi-stream append is sequential, not atomic.
- Recent reads can return partial results after an unsuccessful page.
- Marks bound history but do not form a transaction with appends.
- Notification failure does not roll back a stream write.
- Daily recheck is repair, not a continuous delivery guarantee.
- The shared token authenticates Workers, not individual browser users.

## Related documents

[Architecture](02-architecture.md) places the hub between the applications. [Streams package](07-streams-package.md) explains directory lookup, cursors, leases, and alarms. [Stream routes and clients](14-stream-routes-clients.md) traces the typed client and browser proxies.

## Next document

Continue to [Activity package](06-activity-package.md) to see how high-volume progress events use read streams.
