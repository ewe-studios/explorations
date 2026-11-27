# Security and configuration

Project signing keys and stream privacy live in **KV**, Cloudflare's Key-Value store. Stream mutations require a write or manage token. Private reads require any unexpired project token. Public reads bypass token requirements. Configuration routes require a manage token whose subject equals the project identifier.

The server verifies tokens but does not issue them. A caller holding the project signing secret creates an HS256 token with the desired subject and scope. Possession of that secret is therefore equivalent to full project authority. Treat the secret, the project configuration response, and any logs containing either as highly sensitive.

## Registry records

The registry has two key forms.

| Key | Value |
|---|---|
| `{projectId}` | Signing secrets, optional Cross-Origin Resource Sharing origins, and optional project public flag |
| `{projectId}/{streamId}` | Public flag, content type, creation time, and optional reader key |

`ProjectEntry.signingSecrets` requires at least one string. Legacy `signingSecret` data is normalized into the array on read. `StreamEntry.created_at` is preserved by metadata merge helpers. KV writes do not set expiration.

```ts
// packages/server/src/storage/registry.ts:24-37
const projectEntrySchema = type({
  signingSecrets: "string[] >= 1",
  "corsOrigins?": "string[]",
  "isPublic?": "boolean",
  // Legacy field for migration
  "signingSecret?": "string",
});

const streamEntrySchema = type({
  public: "boolean",
  content_type: "string",
  created_at: "number",
  "readerKey?": "string",
});
```

The registry contains signing secrets. Its access control must be private. The Worker source comments explicitly require this. The project configuration response also returns signing secrets to an authorized manage caller. Protect that route and its logs accordingly.

## Token verification

The token uses the `Authorization: Bearer` header. Hono, the web framework used by the Worker, verifies Hash-based Message Authentication Code with Secure Hash Algorithm 256, identified as `HS256`. The signing secret is selected from the project named in the request path; the token itself does not identify the project. Claims have `sub`, `scope`, `exp`, and optional `stream_id`. The `sub` claim is the project identifier used by configuration routes. Scope is `read`, `write`, or `manage`.

```ts
// packages/server/src/http/middleware/authentication.ts:61-74
export async function verifyProjectJwt(
  token: string,
  signingSecret: string,
): Promise<ProjectJwtClaims | null> {
  try {
    const payload = await verify(token, signingSecret, "HS256");

    const claims = jwtClaimsSchema(payload);
    if (claims instanceof type.errors) return null;
    return claims;
  } catch {
    return null;
  }
}
```

`verifyProjectJwtMultiKey` tries each project secret and uses the first valid result. This supports key rotation. Authentication middleware records null claims when a token is missing, malformed, expired, or has no matching project configuration. It then continues. Authorization or configuration handlers make the final rejection.

Expiration uses `Date.now() >= claims.exp * 1000`. The `stream_id` claim is validated for shape but is not checked by stream authorization. At this commit, token authority is project-wide for the operation scope. A read token is not restricted to one stream by this field.

## Stream authorization

`GET` and `HEAD` are reads. Other stream methods are mutations.

```ts
// packages/server/src/http/middleware/authorization.ts:68-83
const isStreamRead = method === "GET" || method === "HEAD";

let streamMeta: StreamMeta | null = null;
if (isStreamRead) {
  streamMeta = await getStreamMeta(c.env.REGISTRY, doKey);
  if (!streamMeta?.public) {
    if (!jwtClaims)
      return wrapAuthorizationError(401, ErrorCode.UNAUTHORIZED, "unauthorized", corsOrigin);
  }
} else {
  if (!jwtClaims)
    return wrapAuthorizationError(401, ErrorCode.UNAUTHORIZED, "unauthorized", corsOrigin);
  if (jwtClaims.scope !== "write" && jwtClaims.scope !== "manage") {
    return wrapAuthorizationError(403, ErrorCode.FORBIDDEN, "forbidden", corsOrigin);
  }
}
```

The read branch checks only that valid claims exist. It does not require scope `read`. A valid write or manage token also passes. The mutation branch accepts `write` and `manage`, but rejects `read`.

Missing stream metadata makes `streamMeta?.public` false. A private or unknown stream therefore requires claims. The Durable Object later returns 404 if the stream does not exist. Public metadata allows anonymous reads even before object metadata is loaded.

A successful `HEAD` response includes `Stream-Reader-Key` when the registry entry has one. For a private stream, the key makes cache addresses harder to guess. For a public stream, `HEAD` is anonymous, so the key is visible to anyone who asks. It is a cache-address component, not a secret and not a replacement for token authorization.

```mermaid
flowchart TD
    A[Stream request] --> B{GET or HEAD?}
    B -->|Yes| C[Load stream registry metadata]
    C -->|Public| OK[Continue]
    C -->|Private or missing| D{Valid project claims?}
    D -->|No| E1[401 unauthorized]
    D -->|Yes| OK
    B -->|Mutation| E{Valid project claims?}
    E -->|No| E1
    E -->|Yes| F{Scope write or manage?}
    F -->|No| E2[403 forbidden]
    F -->|Yes| OK
```

## Project configuration routes

`GET /v1/config/{projectId}` and `PUT` at the same path require claims with `sub === projectId` and `scope === "manage"`. Missing claims return 401. Wrong subject or scope returns 403. An unknown project on `GET` returns 404.

A `PUT` body has `signingSecrets`, optional `corsOrigins`, and optional `isPublic`. The handler writes the complete project entry. A `GET` returns secrets, origins defaulting to an empty array, and public state defaulting to false.

```ts
// packages/server/src/http/v1/config/index.ts:65-82
export async function putConfig(c: any): Promise<Response> {
  const jwtClaims = c.get("jwtClaims");
  if (!jwtClaims) {
    return errorResponse(401, ErrorCode.UNAUTHORIZED, "unauthorized");
  }
  const { projectId } = c.req.valid("param");
  if (jwtClaims.sub !== projectId || jwtClaims.scope !== "manage") {
    return errorResponse(403, ErrorCode.FORBIDDEN, "forbidden");
  }
  const body = c.req.valid("json");
  await putProjectEntry(c.env.REGISTRY, projectId, {
    signingSecrets: body.signingSecrets,
    corsOrigins: body.corsOrigins,
    isPublic: body.isPublic,
  });
  const data: PutConfigResponse = { ok: true };
  return c.json(data);
}
```

Registry helpers also create projects, add and remove signing keys, manage origins, update privacy, list projects and streams, rotate reader keys, and delete entries. `removeSigningKey` refuses to remove the final secret. Callers must use these helpers so merges preserve existing fields.

## Cross-Origin Resource Sharing

The allowed origin list combines project origins and global `CORS_ORIGINS`. The global variable is comma-separated. A wildcard entry returns `*`. Otherwise, the request `Origin` must match an entry.

If no origin is configured and the address has `?public=true`, the middleware selects `*`. This enables browser creation and reading of public streams. Authorization still applies to the operation.

Allowed methods are `GET`, `POST`, `PUT`, `DELETE`, `HEAD`, and `OPTIONS`. Allowed headers include content type, stream metadata, producer headers, conditional read, and authorization. Exposed headers include offsets, cursors, closed state, entity tags, location, producer responses, and Server-Sent Events encoding.

## Required bindings and variables

`packages/server/wrangler.toml` is the deployment reference.

| Binding or variable | Required state | Purpose |
|---|---|---|
| `STREAMS` | Required | Maps stream names to `StreamDO` |
| `SUBSCRIPTION_DO` | Required by estuary routes | Maps source names to subscriber state |
| `ESTUARY_DO` | Required by estuary routes | Maps estuary names to reverse links and alarms |
| `REGISTRY` | Required for normal authentication | Project and stream metadata |
| `R2` | Optional in code | Cold segment storage; rotation is disabled without it |
| `METRICS` | Optional | Analytics Engine datapoints |
| `FANOUT_QUEUE` | Optional | Queue delivery above threshold or during open circuit |
| `ESTUARY_TTL_SECONDS` | Defaults to 86400 | Session lifetime |
| `FANOUT_QUEUE_THRESHOLD` | Defaults to 200 | Subscriber count for queue selection |
| `SEGMENT_MAX_MESSAGES` | Defaults to 1000 | Rotation message threshold |
| `SEGMENT_MAX_BYTES` | Defaults to 4194304 | Rotation byte threshold |
| `DO_STORAGE_QUOTA_BYTES` | Defaults to 10737418240 | Database quota used by the 90-percent write guard |
| `R2_DELETE_OPS` | Defaults to enabled deletion | Set to `0` to retain hot operations after rotation |
| `CORS_ORIGINS` | Optional | Global allowed browser origins |
| `DEBUG_COALESCE` | Optional | Enables debug statistics with the matching request header |
| `DEBUG_TIMING` | Optional type declaration | Timing-related configuration surface |
| `MAX_INLINE_FANOUT` | Declared but unused | No current effect |

```toml
# packages/server/wrangler.toml:6-23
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

[[migrations]]
tag = "v3"
new_sqlite_classes = ["EstuaryDO"]
```

The source exports `StreamSubscribersDO`, not `SubscriptionDO`. The binding and version two migration use `SubscriptionDO`. A deployment must reconcile this class name before treating the supplied configuration as valid. The binding name `SUBSCRIPTION_DO` is consistent; the class name is not.

## Queue and observability configuration

The queue producer targets `subscription-fanout`. Its consumer allows ten messages per batch, one second of batching delay, and three retries. The dead-letter queue is `subscription-fanout-dlq`. Without the producer binding, fan-out is inline unless the circuit is open.

Analytics Engine uses dataset `durable_streams_metrics`. Observability is enabled. The Structured Query Language migration rule imports `**/*.sql` as text with fallthrough. The compatibility date is 2026-02-02 and no compatibility flags are set.

```mermaid
flowchart LR
    W[Server Worker] --> K[(REGISTRY KV)]
    W --> A[Analytics Engine]
    W --> Q[Fan-out Queue]
    W --> S[StreamDO]
    W --> B[StreamSubscribersDO]
    W --> E[EstuaryDO]
    S --> R[(R2)]
    Q --> F[Queue consumer in same Worker]
```

**Aha:** Authentication deliberately does not reject requests. It converts every failed verification into null claims. Authorization then applies different rules to public reads, private reads, mutations, and configuration. This keeps token parsing separate from route policy.

## Related documents and next step

Read [System architecture](02-system-architecture.md) for middleware order. [Cloudflare cost controls](10-cloudflare-cost-controls.md) explains the price of registry and resource usage. Continue to [Client, command line, and proxy](12-client-command-line-and-proxy.md) for setup and access tools.

## Next document

Continue to [Client, command line, and proxy](12-client-command-line-and-proxy.md).
