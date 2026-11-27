# Streams package

The `streams` package adds durable subscriptions to a Durable Streams server. A **subscription** is a registered interest in one or more streams, with a wake address and a durable acknowledged position. A Durable Object **alarm** is a scheduled callback stored with that object. A **lease** is the time a subscriber has to acknowledge before the wake can be reissued. It stores subscription state outside stream payloads. Alarms retry delivery and expire leases. Callback tokens and wake generations reject stale acknowledgements. A **wake generation** is a counter that identifies one issue of a wake; a callback for an older generation is stale.

## Package surface and composition

`packages/streams/src/index.ts` exports the server composer, durable-state definitions, and subscriber helpers. An application supplies the underlying protocol handler and three Durable Object bindings.

```ts
// packages/streams/src/index.ts:1-11
export { createStreams, type StreamsOptions } from "./handler.ts";
export {
  subscriptionState,
  type SubscriptionOptions,
  type StreamsBindings,
} from "./subscription.ts";
export { directoryState } from "./directory.ts";
export { signingState } from "./signing.ts";
export { acknowledge, readOn, serverKeys, wakeIsSigned, type Wake } from "./subscriber.ts";
export type { PublicJwk } from "./keys.ts";
```

`StreamsOptions` has four fields. `root` mounts the protocol. `streams` is the wrapped server handler. `subscriptions`, `directory`, and `signing` are typed durable-state interfaces.

```ts
// packages/streams/src/handler.ts:26-35
export type StreamsOptions<Env> = {
  root: string;
  streams: (request: Request, env: Env) => Promise<Response>;
  subscriptions: DurableStateApi<SubscriptionMethods>;
  directory: DurableStateApi<DirectoryMethods>;
  signing: DurableStateApi<SigningMethods>;
};
```

The composer owns routes below `<root>/__ds`. Every other path goes to the underlying Durable Streams handler. The application remains responsible for authenticating the request before composition.

```mermaid
flowchart TD
    R[Request below root] --> C{Path starts with __ds?}
    C -->|Yes| X[Subscription control routes]
    C -->|No| P[Durable Streams handler]
    P --> T{Accepted create, append, or delete?}
    T -->|No| O[Return response]
    T -->|Yes| D[Directory lookup]
    D --> B[Subscription objects]
    B --> O
    X --> B
    X --> S[Signing object]
```

The stream write remains successful if subscription notification throws. `stream()` catches that error, logs it, and returns the original response. `recheck()` supplies the later repair path.

## Directory shards and stream patterns

The underlying stream server has no global list of stream objects. `directory.ts` adds that list and the links needed for subscription lookup.

Four tables exist in each directory object.

| Table | Key | Meaning |
|---|---|---|
| `followed` | `(id, path)` | An explicit subscription-to-stream link |
| `patterns` | `id` | A subscription's path pattern |
| `streams` | `path` | A currently known stream |
| `subscriptions` | `id` | The global registry, used only in the `~` shard |

```ts
// packages/streams/src/directory.ts:26-35
function tables(context: Context) {
  const sql = context.storage.sql;
  sql.exec(
    "CREATE TABLE IF NOT EXISTS followed (id TEXT NOT NULL, path TEXT NOT NULL, PRIMARY KEY (id, path))",
  );
  sql.exec("CREATE TABLE IF NOT EXISTS patterns (id TEXT PRIMARY KEY, pattern TEXT NOT NULL)");
  sql.exec("CREATE TABLE IF NOT EXISTS streams (path TEXT PRIMARY KEY)");
  sql.exec("CREATE TABLE IF NOT EXISTS subscriptions (id TEXT PRIMARY KEY)");
  return sql;
}
```

`shardOf()` uses the first path part. `events/signups` belongs to the `events` object. A missing first part or a wildcard in that part belongs to `~`.

```ts
// packages/streams/src/directory.ts:17-24
export const ANY = "~";

export function shardOf(pathOrPattern: string): string {
  const first = relative(pathOrPattern).split("/")[0] ?? "";
  return first === "" || first.includes("*") ? ANY : first;
}
```

Every write checks its ordinary shard and `~`. This prevents one object from holding every ordinary stream. Broad patterns still require the shared `~` lookup.

`globMatch()` gives `*` and `**` different meanings. `*` matches exactly one path part. `**` recursively matches zero or more parts. `relative()` removes leading and trailing slashes.

```ts
// packages/streams/src/glob.ts:8-22
function match(pattern: string[], pi: number, path: string[], si: number): boolean {
  while (pi < pattern.length && si < path.length) {
    const part = pattern[pi];
    if (part === "**") {
      for (let i = si; i <= path.length; i++) if (match(pattern, pi + 1, path, i)) return true;
      return false;
    }
    if (part !== "*" && part?.replace(/%2[Aa]/g, "*") !== path[si]) return false;
    pi++;
    si++;
  }
  while (pattern[pi] === "**") pi++;
  return pi === pattern.length && si === path.length;
}
```

For example, `events/*` matches `events/signups`. It does not match `events/shop/signups`. `events/**` matches both.

## Subscription input and idempotent creation

A subscription `PUT` addresses `<root>/__ds/subscriptions/{id}`. The caller chooses the identifier; it is the same identifier used in the configuration hash, the callback routes, and the Application's declaration. The first PUT returns 201. Repeating the same configuration returns 200. Reusing the identifier with a different configuration returns 409. It accepts `webhook` or `pull-wake`. It needs a non-empty `pattern` or at least one named stream. The lease defaults to 30,000 milliseconds. Its valid range is 1,000 through 600,000 milliseconds.

| Field | Required condition | Meaning |
|---|---|---|
| `type` | Always | `webhook` or `pull-wake` |
| `streams` | Unless a pattern exists | Explicit stream paths |
| `pattern` | Unless streams exist | Glob covering current and future streams |
| `webhook.url` | For `webhook` | Address that receives signed wakes |
| `wake_stream` | For `pull-wake` | Existing stream that receives wake events |
| `lease_ttl_ms` | Optional | Time before an unanswered wake expires |
| `description` | Optional | Operator-readable text |

A webhook address must use HyperText Transfer Protocol Secure. Plain HyperText Transfer Protocol is allowed only for local development. Private and link-local Internet Protocol version 4 addresses are rejected. Internet Protocol version 6 hosts are rejected.

The check does not resolve a public hostname into addresses. A hostname that later resolves to a private address is not rejected by this function.

Creation computes a configuration hash. Explicit stream order and duplicate entries do not change that hash. Repeating the same configuration returns 200. Changing an existing subscription's configuration returns 409.

```ts
// packages/streams/src/handler.ts:107-119
const configHash = (input: SubscriptionInput) =>
  sha256Hex(
    JSON.stringify({
      type: input.type,
      pattern: input.pattern,
      streams: [...new Set(input.streams)].sort(),
      webhook: input.webhook && { url: input.webhook.url },
      wake_stream: input.wake_stream,
      lease_ttl_ms: input.lease_ttl_ms,
      description: input.description,
    }),
  );
```

Existing streams linked during creation start at their current tails. Their earlier history is not replayed. This rule applies to explicit links and existing streams matched by a pattern.

```ts
// packages/streams/src/subscription.ts:480-488
state.signing = where.signing;
state.token_secret = newTokenSecret();
// Streams already there are followed from where they end now: their past isn't replayed.
for (const each of links) link(state, each.path, each.type, each.tail, each.tail);
context.state = state;
await context.deleteAlarm();
return { created: true, subscription: serialize(state) ?? {} };
```

A future stream first discovered through a pattern behaves differently. Its acknowledged offset starts at `-1`. Its existing events are pending when the first append introduces the link.

## State held by one subscription object

`SubscriptionState` is the complete durable record for one subscription identifier. It contains more than the public configuration.

| Field group | Fields | Purpose |
|---|---|---|
| Identity | `record`, `base`, `root` | Public configuration and callback locations |
| Secrets | `signing`, `token_secret` | Wake signature and callback-token verification |
| Progress | `streams` | Link types, acknowledged offsets, and observed tails |
| Fencing | `generation`, `wake_id`, `token` | Identity of the current wake |
| Claim | `holder`, `lease_until` | Pull-wake ownership and expiry |
| Snapshot | `wake_snapshot` | Tails covered by an immediate `done` response |
| Retry | `retry_count`, `deliver_at`, `next_attempt_at` | Webhook delivery timing and status |
| Pull delivery | `wake_events`, `wake_events_at` | Pending wake events and their write time |

The initial generation is zero. A new wake increments it. A new wake also receives a random identifier with 12 random bytes encoded as hexadecimal.

```ts
// packages/streams/src/subscription.ts:244-262
async function createWake(state: SubscriptionState, triggeredBy: string) {
  const record = state.record;
  if (!record) return;
  const now = Date.now();
  state.generation++;
  state.wake_id = `w_${randomHex(12)}`;
  state.wake_snapshot = Object.fromEntries(
    Object.entries(state.streams).map(([path, linked]) => [path, linked.tail_offset]),
  );
  if (record.type === "webhook") {
    state.token = await newToken(state.token_secret, subjectOf(state), state.generation);
    state.lease_until = now + record.lease_ttl_ms;
    state.deliver_at = now;
    return;
  }
  state.wake_events.push({ stream: triggeredBy, generation: state.generation, ts: now });
  state.wake_events_at ??= now;
}
```

One wake can cover several streams. `wake_snapshot` remembers their tails at wake creation. Later appends can advance current tails without changing that snapshot.

## How an append becomes a wake

`told()` runs after an accepted protocol write. Creation must return 201. Append must return 200 or 204. Deletion must return 204. Other responses do not notify subscriptions.

```ts
// packages/streams/src/handler.ts:267-292
async function told(request: Request, response: Response, path: string): Promise<string[]> {
  const created = request.method === "PUT" && response.status === 201;
  const appended =
    request.method === "POST" && (response.status === 200 || response.status === 204);
  const deleted = request.method === "DELETE" && response.status === 204;
  if (!created && !appended && !deleted) return [];
  const change = created ? "created" : deleted ? "deleted" : undefined;
  const shards = new Set([shardOf(path), ANY]);
  const ids = [
    ...new Set(
      (
        await Promise.all([...shards].map((shard) => directory.get(shard).written(path, change)))
      ).flat(),
    ),
  ];
  const tail = response.headers.get("stream-next-offset");
  const news = !deleted && tail !== null && tail > ZERO_OFFSET;
  await Promise.all(
    ids.map(async (id) => {
      if (deleted) await subscriptions.get(id).deleted(path);
      else if (news) await subscriptions.get(id).appended(path, tail);
    }),
  );
  return news ? ids : [];
}
```

An empty new stream has no news. It updates directory knowledge but creates no wake. A deleted stream is removed from subscription links.

`appended()` advances the observed tail only when the new value sorts later. Offset tokens have fixed-width, zero-padded decimal fields, so lexicographic order equals numeric order across each field. A later offset therefore compares correctly as a string. The method creates a wake only when no current wake or holder exists. The alarm is then armed for the earliest due action.

```mermaid
sequenceDiagram
    participant W as Writer
    participant P as Protocol handler
    participant D as Directory shards
    participant S as Subscription object
    participant A as Alarm
    participant R as Receiver
    W->>P: Append event
    P-->>W: Stream-Next-Offset
    P->>D: Find explicit and matching pattern links
    D-->>P: Subscription identifiers
    P->>S: Advance observed tail
    S->>S: Create wake if none is active
    S->>A: Arm immediate delivery
    A->>R: Signed wake before lease expiry
```

This flow is at-least-once notification. It does not move the acknowledged cursor. Only valid subscriber acknowledgement does that.

## Acknowledgement is validated before mutation

`applyAcks()` validates every acknowledgement before changing any cursor. An unknown stream, `-1`, regression, or offset beyond the observed tail returns `INVALID_OFFSET`. No earlier item in the request is applied after a later item fails.

```ts
// packages/streams/src/subscription.ts:303-321
function applyAcks(state: SubscriptionState, request: WakeRequest): Answer | null {
  if (!request.acks) return null;
  const moves: [Link, string][] = [];
  for (const ack of request.acks) {
    const linked = state.streams[relative(ack.stream ?? ack.path ?? "")];
    if (!linked)
      return failure(409, "INVALID_OFFSET", "Ack references an unknown subscription stream");
    if (ack.offset === BEFORE_FIRST)
      return failure(409, "INVALID_OFFSET", "Ack offset must not be -1");
    if (ack.offset < linked.acked_offset)
      return failure(409, "INVALID_OFFSET", "Ack offset regresses the committed cursor");
    if (ack.offset > linked.tail_offset)
      return failure(409, "INVALID_OFFSET", "Ack offset is beyond stream tail");
    moves.push([linked, ack.offset]);
  }
  for (const [linked, offset] of moves) linked.acked_offset = offset;
  return null;
}
```

The token, wake identifier, and generation are checked before cursor validation. A stale request receives `FENCED`. An invalid or expired token receives 401.

A valid acknowledgement extends the lease. `done: true` ends the current wake. Pending work then creates a new wake immediately. The response reports that fact as `next_wake`.

## Webhook delivery and retry

A webhook body includes the subscription identifier, wake identifier, generation, stream positions, callback address, and callback token. Its signature covers the timestamp and exact body.

Delivery has a 10,000 millisecond timeout. An unsuccessful response or thrown error increments `retry_count`. Delay doubles from one second and caps at 60 seconds. Random jitter varies it by up to 20 percent in either direction.

```ts
// packages/streams/src/subscription.ts:373-386
const retry = () => {
  state.retry_count++;
  const delay = Math.min(1000 * 2 ** Math.max(0, state.retry_count - 1), MAX_RETRY_MS);
  const jitter = delay * 0.2 * (Math.random() * 2 - 1);
  record.status = "failed";
  state.next_attempt_at = state.deliver_at = Date.now() + Math.max(0, Math.round(delay + jitter));
};
try {
  const send = options.deliver ?? ((_env, url, request) => fetch(url, request));
  const response = await send(context.env, record.webhook.url, init);
  if (!response.ok) return retry();
  record.status = "active";
  state.retry_count = 0;
  state.next_attempt_at = null;
```

A successful response with `{ "done": true }` acknowledges every stream at its wake snapshot. Other successful responses leave cursor changes to the callback. The lease continues during callback processing.

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> WakeDue: Linked tail passes acknowledged offset
    WakeDue --> Delivering: Alarm runs
    Delivering --> WaitingForCallback: Successful response without done
    Delivering --> RetryDue: Error or unsuccessful response
    RetryDue --> Delivering: Backoff alarm runs
    WaitingForCallback --> Idle: Valid done acknowledgement
    WaitingForCallback --> WakeDue: Lease expires with pending work
    Delivering --> Idle: Response done=true acknowledges snapshot
    WaitingForCallback --> WakeDue: New pending work after done
```

The same wake identifier is retained during delivery retry. Lease expiry creates a new generation. This distinction lets tests separate transport retry from abandoned-work recovery.

## Pull-wake claims and wake streams

A pull-wake subscription writes wake events to a separate stream. A worker then claims the subscription through `POST .../claim`. The worker name must be a non-empty string.

A claim fails with `ALREADY_CLAIMED` while a holder exists. It fails with `NO_PENDING_WORK` when every tail is acknowledged. A successful claim returns a callback token, current streams, generation, wake identifier, and lease duration.

`release` validates the same fencing data and returns 204. It acknowledges nothing. Pending work creates a replacement wake.

`writeWakeEvents()` removes events from memory before writing. A non-successful response other than 404 restores them and retries after 1,000 milliseconds. A missing wake stream logs a warning and drops those events.

The application must create the pull wake stream. The package does not create it automatically.

## Alarm scheduling

`arm()` considers `lease_until`, `deliver_at`, and `wake_events_at`. It selects the earliest timestamp. It deletes the alarm when no action is due.

```ts
// packages/streams/src/subscription.ts:271-279
async function arm(context: Context) {
  const state = context.state;
  const due = [state.lease_until, state.deliver_at, state.wake_events_at].filter(
    (at): at is number => at !== null,
  );
  if (due.length === 0) await context.deleteAlarm();
  else await context.setAlarm(Math.min(...due));
}
```

At alarm time, due pull events are written first. An expired lease then ends its wake and creates another when needed. Due webhook delivery runs last. The method arms the next alarm before returning.

Durable state and alarms replace the reference server's memory timers. Pending delivery therefore survives an application restart.

## Wake signatures and callback tokens

`Signing` lazily creates one persistent Ed25519 key pair. The public key identifier is a Secure Hash Algorithm 256 thumbprint of the canonical public-key fields. The private key stays in server state.

```ts
// packages/streams/src/keys.ts:72-84
export async function signWebhook(key: SigningKey, body: string): Promise<string> {
  const timestamp = Math.floor(Date.now() / 1000);
  const privateKey = await crypto.subtle.importKey("jwk", key.private, { name: "Ed25519" }, false, [
    "sign",
  ]);
  const signature = await crypto.subtle.sign(
    { name: "Ed25519" },
    privateKey,
    text.encode(`${timestamp}.${body}`),
  );
  return `t=${timestamp},kid=${key.public.kid},ed25519=${base64url(signature)}`;
}
```

The public key set is available at `<root>/__ds/jwks.json`. Its cache lifetime is 300 seconds. `wakeIsSigned()` accepts signatures within a 300-second clock tolerance.

Callback tokens use Hash-based Message Authentication Code with Secure Hash Algorithm 256. Each token contains the subscription subject, wake generation, expiry, and random identifier. Tokens expire after 3,600 seconds.

## Subscriber helper behavior

`readOn()` repeatedly reads pages until `stream-up-to-date` is `true`. It throws on any unsuccessful response. It returns all decoded events and the last `stream-next-offset`.

`acknowledge()` sends all stream offsets and `done: true`. It maps responses into three outcomes.

| Result | Condition | Caller interpretation |
|---|---|---|
| `done` | Successful response | Work and acknowledgement completed |
| `stale` | `FENCED` or subscription not found | A newer wake owns the work, or the subscription is gone |
| `ahead` | Offset beyond stream tail | No cursor moved; subscription state needs reconciliation |

Any other unsuccessful response throws with the subscription identifier, status, and body.

## Control-route errors

| Error code | Status | Typical cause |
|---|---:|---|
| `INVALID_REQUEST` | 400 | Bad body, wrong subscription type, or invalid worker name |
| `SUBSCRIPTION_NOT_FOUND` | 404 | Missing subscription or unknown control route |
| `SUBSCRIPTION_ALREADY_EXISTS` | 409 | Same identifier with different configuration |
| `WEBHOOK_URL_REJECTED` | 400 | Unsafe or unsupported webhook address |
| `TOKEN_INVALID` | 401 | Missing, malformed, or invalid callback token |
| `TOKEN_EXPIRED` | 401 | Callback token passed its expiry |
| `FENCED` | 409 | Wake identifier or generation is stale |
| `ALREADY_CLAIMED` | 409 | Another pull worker holds the wake |
| `NO_PENDING_WORK` | 409 | No tail exceeds its acknowledged offset |
| `INVALID_OFFSET` | 409 | Unknown, regressed, `-1`, or future acknowledgement |

Malformed JavaScript Object Notation in a control body becomes `INVALID_REQUEST`. Unsupported methods return 405 where a route exists.

**Aha:** Notification and progress are separate durable facts. The stream tail says data exists. The acknowledged offset says work completed. A wake is only a replaceable invitation to close that gap. This is why retries do not require duplicating events into another queue.

## Verification and limits

`conformance.test.ts` runs the external Durable Streams conformance suite with subscriptions enabled. `subscriptions.test.ts` adds six behavioral cases: lease expiry, delivery retry, named-stream starting offsets, broad patterns, deletion during a wake, and restart recovery.

Those tests need the package's real Void application under `vp dev`. They do not prove every deployment configuration. They also do not remove the operational need to monitor failed subscriptions and missed daily rechecks.

## Related documents

[Hub application](05-hub-application.md) shows the concrete bindings and daily recheck. [Stream routes and clients](14-stream-routes-clients.md) explains how applications subscribe and acknowledge. [Authentication and security](15-authentication-security.md) covers the trust boundaries around these tokens.

## Next document

Continue to [Domain and event models](08-domain-event-models.md) for the payloads carried by these streams.
