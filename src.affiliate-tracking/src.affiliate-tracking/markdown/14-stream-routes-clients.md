# Stream routes and clients

The applications reach the hub through one typed client. Browser reads pass through application-owned authorization routes. Domain wakes pass through signature checks, queues, event handlers, and acknowledgement helpers.

## One service-binding client

Both applications construct the same client with their `HUB` service binding and shared `HUB_TOKEN`.

```ts
// apps/shop/src/hub.ts:4-8
import { env as bindings } from "cloudflare:workers";
import { hub as client } from "hub/client";
import { env } from "void/env";

export const hub = client(bindings.HUB, env.HUB_TOKEN);
```

The client's `send()` function keeps only the pathname and query from the supplied address. It creates a new request against `https://hub/streams`. The synthetic host never requires public Domain Name System resolution.

An existing `authorization` header is preserved. Otherwise, the client adds the shared Worker bearer token. Preserving the header is necessary for wake callback tokens.

```ts
// apps/hub/client.ts:19-27
export function hub(binding: Pick<Fetcher, "fetch">, token: string) {
  function send(url: string | URL, init: RequestInit = {}): Promise<Response> {
    const { pathname, search } = new URL(url, STREAMS);
    const headers = new Headers(init.headers);
    if (!headers.has("authorization")) headers.set("authorization", `Bearer ${token}`);
    return binding.fetch(new Request(new URL(pathname + search, STREAMS), { ...init, headers }));
  }
```

The generic `call()` helper parses input, sends JavaScript Object Notation, checks the response status, and parses output. An unsuccessful response throws with the route, status, and body.

```ts
// apps/hub/client.ts:29-42
async function call<I extends z.ZodType, O extends z.ZodType>(
  path: string,
  input: I,
  output: O,
  body: z.input<I>,
): Promise<z.output<O>> {
  const res = await send(path, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(input.parse(body)),
  });
  if (!res.ok) throw new Error(`hub ${path}: ${res.status} ${await res.text()}`);
  return output.parse(await res.json());
}
```

The returned `Hub` interface has six members.

| Member | Input | Result or purpose |
|---|---|---|
| `streams` | Address and request options | Raw stream protocol responses for subscriber helpers |
| `read` | Browser request and stream name | Authorized proxy response from the hub |
| `append` | Stream names, event array, optional mark | `{ appended: true }` |
| `recent` | One stream name | Recent events and final offset |
| `publish` | Stream name and one event | Tail offset and notified subscription identifiers |
| `subscribe` | Identifier and follow configuration | Idempotent webhook subscription creation |

The route and client import the same Zod schemas. A type mismatch can therefore be caught before deployment. Runtime parsing also rejects invalid data at either boundary.

## Subscription registration happens once per Worker run

`follower()` retains one `said` promise. `following()` starts all declared subscriptions in parallel and caches that promise. Later calls in the same Worker instance reuse it.

```ts
// packages/activity/src/bus.ts:94-113
following(): Promise<unknown> {
  return (said ??= Promise.all(
    Object.entries(subscriptions).map(([id, one]) =>
      hub.subscribe(id, {
        streams: [one.stream],
        wake: wakeUrl,
        description: one.description,
      }),
    ),
  ).catch((error: unknown) => {
    said = undefined;
    console.error("hub: couldn't subscribe", error);
  }));
},
```

A registration failure is logged and swallowed. The cached promise is cleared so a later request retries. The current application request continues even when the hub is unavailable.

This improves page availability. It also means a running application can serve requests without active subscriptions. Operators must watch registration errors and stream lag.

`hub.subscribe()` sends a webhook configuration with a 60,000 millisecond lease. The wake address belongs to the subscribing application. The hub does not need a binding back to that application.

```ts
// apps/hub/client.ts:84-100
async subscribe(id: string, follow: { streams: string[]; wake: string; description: string }) {
  const res = await send(`/streams/__ds/subscriptions/${encodeURIComponent(id)}`, {
    method: "PUT",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({
      type: "webhook",
      streams: follow.streams,
      webhook: { url: follow.wake },
      lease_ttl_ms: 60_000,
      description: follow.description,
    }),
  });
  if (!res.ok) throw new Error(`hub subscription ${id}: ${res.status} ${await res.text()}`);
}
```

The affiliate service calls `followed.following()` in `middleware/00.hub.ts`. The shop calls it in `middleware/00.activity.ts`. Registration therefore occurs before ordinary request work in each new Worker run.

## Declared producers and consumers

The shop publishes sign-up and Stripe events through `src/published.ts`. The affiliate service publishes on-sale and demo-reset events through `src/hub.ts`.

```ts
// apps/affiliates/src/hub.ts:17-24
export const hub = client(bindings.HUB, env.HUB_TOKEN);

export const publishOnSale = (data: OnSale) => publishNow(hub, ON_SALE_STREAM, "on-sale", data);

export const publishDemoReset = (data: DemoReset) =>
  publishNow(hub, DEMO_RESET_STREAM, "demo-reset", data);
```

Four subscriptions connect the applications.

| Subscription | Stream | Consumer work |
|---|---|---|
| `affiliates-signups` | `events/signups` | Record an idempotent signup referral |
| `affiliates-stripe` | `events/stripe` | Process a validated Stripe event |
| `shop-on-sale` | `events/on-sale` | Queue the first event-email batch |
| `shop-demo-reset` | `events/demo-reset` | Restore shop demo state |

Each declaration uses `follows()`. That helper parses event data before calling the application handler. A schema failure rejects processing and prevents acknowledgement of that event batch.

```ts
// packages/activity/src/bus.ts:59-70
export const follows = <Data>(one: {
  stream: string;
  data: z.ZodType<Data>;
  title: string;
  description: string;
  work: (data: Data) => Promise<void>;
}): Followed => ({
  stream: one.stream,
  title: one.title,
  description: one.description,
  handle: (data) => one.work(one.data.parse(data)),
});
```

The work contract is idempotent processing. A wake can be retried after failure. An event before the last acknowledged offset can therefore be handled again.

## Wake routes verify before queuing

Both applications expose `POST /api/hub/wake`. The route reads the raw body and `webhook-signature` header. It does not trust JavaScript Object Notation fields before signature verification.

`wakeFrom()` tries cached public keys first. It refreshes those keys and retries if the first verification fails. A valid body is then parsed as a `Wake`.

```ts
// packages/activity/src/bus.ts:115-123
async wakeFrom(request: Request): Promise<Wake | null> {
  const body = await request.text();
  const signature = request.headers.get("webhook-signature");
  const signed =
    (await wakeIsSigned(body, signature, await hubKeys())) ||
    (await wakeIsSigned(body, signature, await hubKeys(true)));
  return signed ? (JSON.parse(body) as Wake) : null;
},
```

The key promise is cached. A failed key request clears the cache. This allows later requests to recover from a temporary key-fetch failure.

An invalid signature receives 401. A valid wake is queued, and the route returns an empty JavaScript Object Notation object. That response means **accepted for processing**, not **completed**.

```ts
// apps/shop/routes/api/hub/wake.ts:9-15
export const POST = defineHandler(async (c) => {
  const wake = await followed.wakeFrom(c.req.raw);
  if (!wake) return c.json({ error: "Not signed by the hub" }, 401);
  await queues.wakes.send(wake);
  // Taken, not finished: the consumer acknowledges once it has dealt with what's new.
  return c.json({});
});
```

The route does not return `{ done: true }`. The hub therefore keeps the wake lease open until the queue consumer acknowledges progress.

```mermaid
sequenceDiagram
    participant H as Hub
    participant R as Application wake route
    participant Q as Wake queue
    participant F as Follower
    participant S as Hub subscription
    H->>R: Signed wake
    R->>R: Verify timestamp, key, and body signature
    R->>Q: Queue wake
    R-->>H: 200 without done
    Q->>F: Process wake
    F->>S: Read from acknowledged offsets
    S-->>F: Events and final offsets
    F->>F: Validate and handle each event
    F->>S: Acknowledge offsets with done=true
    Q->>Q: Acknowledge queue message
```

## Queue consumers acknowledge last

Both wake queues set `maxBatchTimeout` to zero. Messages do not wait for a larger batch. Each message is processed sequentially within the received batch.

```ts
// apps/affiliates/queues/wakes.ts:10-20
export const maxBatchTimeout = 0;

export default defineQueue<Wake>(
  async (batch) => {
    for (const msg of batch.messages) {
      await followed.deal(msg.body);
      msg.ack();
    }
  },
  { step: () => "Wake: read and acknowledge" },
);
```

`followed.deal()` must finish before `msg.ack()`. A thrown error prevents queue acknowledgement. Queue retry can then call `deal()` again.

A queue message can be acknowledged after the hub callback succeeded. If the process stops between those two operations, retry can repeat already acknowledged stream work. Application handlers still need idempotency.

## Reading, processing, and acknowledging a wake

`deal()` first selects the declaration matching `wake.subscription_id`. An unknown identifier returns without stream work. The queue message can then be acknowledged.

For each pending stream, it reads from `acked_offset`. Every raw event must match the common `Published` envelope. That envelope has `id`, `type`, `data`, and nullable `activity` trace data.

```ts
// packages/activity/src/bus.ts:131-152
async deal(wake: Wake): Promise<void> {
  const one = subscriptions[wake.subscription_id];
  if (!one) return;
  const acks: { stream: string; offset: string }[] = [];
  for (const stream of wake.streams) {
    if (!stream.has_pending) continue;
    const { events, offset } = await readOn<unknown>(
      hub.streams,
      `${STREAMS}/${stream.path}`,
      stream.acked_offset,
    );
    for (const raw of events) {
      const event = Published.parse(raw);
      const work = () => one.handle(event.data);
      if (event.activity)
        await runStep(event.activity, `${event.id}:${wake.subscription_id}`, one.title, work);
      else await work();
    }
    acks.push({ stream: stream.path, offset });
  }
  const outcome = await acknowledge(hub.streams, wake.callback_url, wake, acks);
```

Offsets are collected only after every event for that stream has been handled. A failure in event three prevents acknowledgement of events one and two from the same read. Those earlier events can run again during retry.

If reading advances beyond the subscription's observed tail, acknowledgement returns `ahead`. `deal()` retries with the wake's own `tail_offset` values. A later wake covers events beyond that snapshot.

```ts
// packages/activity/src/bus.ts:152-163
const outcome = await acknowledge(hub.streams, wake.callback_url, wake, acks);
if (outcome === "ahead")
  await acknowledge(
    hub.streams,
    wake.callback_url,
    wake,
    wake.streams
      .filter((stream) => stream.has_pending)
      .map((stream) => ({ stream: stream.path, offset: stream.tail_offset })),
  );
```

A `stale` outcome requires no further action in this helper. A newer wake owns the remaining work. Other callback failures throw and trigger queue retry.

## Browser stream reads are application-authorized

The hub accepts any valid Worker token for any stream. It must not decide browser access. Each public application therefore exposes its own `/streams/{path}` route.

The shop gets the current Better Auth user. The affiliate service uses the `shopUser` resolved by its middleware. Both call `mayRead()` before proxying.

```ts
// apps/affiliates/routes/streams/[...path].ts:9-13
export const GET = defineHandler((c) => {
  const stream = c.req.param("path") ?? "";
  if (!mayRead(c.get("shopUser"), stream)) return c.text("Not yours", 403);
  return hub.read(c.req.raw, stream);
});
```

`mayRead()` permits an ordinary user to read their identifier stream and `state/{identifier}` stream. An administrator can read any viewer's two streams. Anonymous users receive no access. Empty names, nested names, and `__ds` control paths are rejected.

```ts
// packages/activity/src/model.ts:129-134
export function mayRead(reader: Reader | null, stream: string): boolean {
  if (reader === null) return false;
  const viewer = stream.startsWith("state/") ? stream.slice("state/".length) : stream;
  if (viewer === "" || viewer.includes("/") || viewer.startsWith("__ds")) return false;
  return viewer === reader.id || reader.role === "admin";
}
```

The hub client forwards only three browser request headers: `accept`, `if-none-match`, and `last-event-id`. It preserves the query and request signal. Cookies and other browser headers do not cross into the hub.

```ts
// apps/hub/client.ts:56-66
read(request: Request, stream: string): Promise<Response> {
  const headers = new Headers();
  for (const name of ["accept", "if-none-match", "last-event-id"]) {
    const value = request.headers.get(name);
    if (value) headers.set(name, value);
  }
  return send(`/streams/${stream}${new URL(request.url).search}`, {
    headers,
    signal: request.signal,
  });
},
```

```mermaid
flowchart LR
    B[Browser] --> A[Application stream route]
    A --> U{mayRead allows viewer?}
    U -->|No| F[403 Not yours]
    U -->|Yes| H[Hub client read]
    H --> X[Forward query and three headers]
    X --> S[Hub stream object]
    S --> A
    A --> B
```

This design supports long-poll and Server-Sent Events reads without exposing `HUB_TOKEN` to the browser. Disconnecting the browser also propagates the request signal to the service-binding read.

**Aha:** The wake route deliberately answers before business work finishes. The queue owns retry, while the hub cursor owns durable progress. Slow email or Stripe processing does not hold the public request open. The tradeoff is that a 200 wake response never proves business completion.

## Failure checklist

- Subscription registration failures are logged and retried later, not returned to page readers.
- Wake signature failure returns 401 before queueing.
- Event validation failure prevents hub and queue acknowledgement.
- Partial event processing can repeat earlier events after retry.
- `ahead` acknowledgement falls back to the wake snapshot.
- `stale` acknowledgement leaves work to the current generation.
- Browser authorization failure returns 403 before any hub request.
- Queue acknowledgement after hub acknowledgement leaves a small duplicate-processing window.

## Related documents

[Streams package](07-streams-package.md) defines offsets, generations, leases, and signatures. [Activity package](06-activity-package.md) explains the common event envelope and trace steps. [Queues and scheduled work](12-queues-scheduled-work.md) covers the surrounding retry model.

## Next document

Continue to [Authentication and security](15-authentication-security.md) for every identity and token boundary.
