# Rust 2. Connect the Cloudflare runtime

Follow one buyer from checkout through the historical report. Ada starts at 09:45, encounters a payment block at 09:47 and pays at 10:00. The order system must remember the payment immediately. The historical system may see three events later and in a different order. A Rust port has to preserve both clocks and the different guarantees behind them.

## Assign each binding to its owner

Create separate Worker configurations. The same binding name can refer to entirely different resources in different applications. Resolve them from the request’s environment. Keep configuration and credentials outside the compiled binary.

| Worker | Resource | How to use it |
|---|---|---|
| Live | DB | Use `env.d1("DB")` for the booking database or the separate shop schema. Prepare statements, bind scope first and decode results by alias. |
| Live | Static assets | Serve the existing built UI. Run the Worker first for API and MCP routes so a missing route never becomes a successful HTML response. |
| Ingest | RATE_LIMITER, AUTH_ENABLED, AUTH_TOKEN, ALLOWED_ORIGINS | Reproduce middleware order, CORS and the configured write policy. |
| Ingest | PIPELINE | Hand the entire validated batch to the bound publisher and await its outcome. |
| Historical | CF_ACCOUNT_ID, WAREHOUSE_NAME, CF_API_TOKEN | Construct the upstream query from trusted deployment values. Keep the storage credential on the server. |
| Historical | API_TOKEN, RATE_LIMITER, DEMO_INGEST_RATE_LIMITER, PUBLIC_DEMO | Separate inbound API authorization, expensive reads and demo traffic. |
| Historical | INGEST_API, INGEST_AUTH_TOKEN | Proxy eligible events to the ingest service through a service binding with the writer’s credential. |
| Historical | CACHE | Optional KV provider for eligible semantic results. |
| Historical | DB | Dashboard configuration database with its own migrations. |
| Historical | Scheduled trigger | Keep the simulator and fixed dashboard reset confined to the demo environment. |

For SDK 0.8.7 the relevant accessors include `Env::d1`, `Env::kv`, `Env::service`, `Env::secret` and `Env::rate_limiter`. The D1 feature must be enabled in Cargo. The [SDK environment source](https://docs.rs/worker/0.8.7/src/worker/env.rs.html) is the place to check exact binding access. Use Worker futures and the host’s fetch implementation. A native socket pool or multithreaded Tokio server in the Wasm binary adds the wrong execution model.

```mermaid
sequenceDiagram
 participant P as Product
 participant R as Rust ingest
 participant A as Binding adapter
 participant S as Pipeline
 participant H as Iceberg history
 P->>R: Batch with stable message IDs
 R->>R: Rate, size, authorization and validation
 R->>A: Validated records
 A->>S: Await send
 S-->>A: Accepted or error
 A-->>R: Outcome
 R-->>P: Count or failure
 S->>H: Asynchronous table commit
```

## Port the writer without changing the delivery contract

Support the prefixed and unprefixed paths for batch, track, identify, page, screen, group and alias. Use a tagged Rust enum after validating the incoming object. Validate a batch into a temporary vector before any send. Preserve indexed diagnostics. One invalid record must prevent the send. Sorting, deduplicating or splitting the vector changes the original contract. A separately versioned ingestion protocol could introduce partial success with explicit retry keys.

Source `icelight/workers/event-ingest/src/handler.ts:57`

```ts
  // Per-IP rate limit, before auth so floods of bad tokens are limited too
  app.use("*", async (c, next) => {
    if (c.env.RATE_LIMITER && c.req.method === "POST") {
      const key = c.req.header("CF-Connecting-IP") ?? "unknown";
      const { success } = await c.env.RATE_LIMITER.limit({ key });
      if (!success) {
        c.header("Retry-After", "60");
        return c.json({ success: false, message: "Too many requests, try again in a minute" }, 429);
      }
    }
```

The original writer applies a POST limiter before auth, uses the connecting IP with an unknown fallback, and supplies a retry interval on rejection. The direct body limit is 2,097,152 bytes. The demo proxy limit is 65,536 bytes. Check declared length early, then count streamed bytes before buffering or parsing. A declared length can be absent. The original tests distinguish an oversized body without length returning 400 from a declared oversized request returning 413. A consistent 413 is a deliberate API change. Decide and document it.

Source `icelight/packages/core/src/validation.ts:34`

```ts
  // Type-specific validation
  if (e.type === 'track' && !e.event) {
    errors.push('Track events must have an event name');
  }

  if (e.type === 'group' && !e.groupId) {
    errors.push('Group events must have a groupId');
  }

  if (e.type === 'alias' && !e.previousId) {
    errors.push('Alias events must have a previousId');
  }

  if (e.type === 'screen' && !e.name) {
    errors.push('Screen events must have a name');
  }
```

Decode the identity requirements and event-specific values before projection. Keep wire names in camel case and emit the existing snake case storage fields. Read a single receipt time per batch. Normalize numeric milliseconds and valid timestamps, populate missing message IDs and retain repeated IDs. Test body type versus endpoint type explicitly. A page body sent to the sample track route survives as a page. Blindly overriding the body from the path changes historical counts.

Group and alias illustrate why a Rust struct can be too helpful. The validator requires groupId or previousId, but the current flattened shape omits them. The batch envelope’s sent time also needs explicit propagation if the new schema should retain it. Preserve the current projection in the compatibility path. Introduce additional fields through an additive schema migration, validate old and new readers, then enable the new writer. A successful alias request alone cannot stitch users.

Source `icelight/packages/core/src/validation.ts:131`

```ts
  return {
    message_id: event.messageId || generateMessageId(),
    type: event.type,
    user_id: event.userId || null,
    anonymous_id: event.anonymousId || null,
    event: 'event' in event ? event.event : null,
    name: 'name' in event ? event.name || null : null,
    properties: 'properties' in event ? event.properties || null : null,
    traits: 'traits' in event ? event.traits || null : null,
    context: event.context || null,
    timestamp: toIsoString(event.timestamp) || receivedAtIso,
    sent_at: toIsoString(event.sentAt),
    received_at: receivedAtIso,
  };
```

### Cross the Pipeline binding once

The inspected SDK has no dedicated `Env::pipeline` accessor. Preserve the existing binding at the JavaScript boundary. One option is a small module imported through wasm-bindgen, with an asynchronous function that receives the actual binding and the already converted records. The following is the proposed module body. Binding injection and Wasm packaging remain integration work.

```js
export async function publish(binding, records) {
  await binding.send(records)
  return records.length
}
```

Pass real JavaScript objects and arrays. Configure map serialization to yield ordinary objects for nested properties. Verify a string order ID and numeric revenue at the receiving binding. Encoding the entire batch as a JSON string would introduce a second serialization step and the wrong argument type. Map promise rejections to a writer error. Return the count only after success. Avoid acknowledging first and scheduling the only delivery in a background task.

A lower-risk migration keeps the original ingest Worker reachable through a private service binding while the historical reader moves to Rust. That preserves its entire HTTP contract and introduces a service call only where one did not already exist. Measure both designs. Never invoke both publishers for the same live input. Use an isolated capture sink for differential tests.

## Read the committed table

Keep the existing sink and catalog. The Worker does not download all Parquet files, run an embedded engine or choose snapshots by object listing. The historical adapter executes through the same HTTP service as Icelight. This design retains server-side projection and filtering. A new storage engine would require a separate compatibility and performance study.

Source `icelight/workers/query-api/src/query/basin-sql.ts:78`

```ts
  const bucketName = bucketFromWarehouse(config.warehouseName);
  // Accept a bare bucket name too (bucket names cannot contain underscores)
  const warehouse = config.warehouseName.includes('_')
    ? config.warehouseName
    : `${config.accountId}_${config.warehouseName}`;
  const url = `https://api.sql.cloudflarestorage.com/api/v1/accounts/${config.accountId}/basin-sql/query/${bucketName}`;
  const start = Date.now();

  try {
    const response = await fetch(url, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${config.apiToken}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ warehouse, query: sql }),
    });
```

Build the URL from the configured account and bucket. An account named acct and bucket named sales produce warehouse `acct_sales`. For a qualified warehouse verify that the prefix belongs to the selected account. The request body contains warehouse and query. Handle a non-success HTTP status and a successful transport whose JSON reports failure separately. Parse the returned column schema before mapping rows. Use column order for positional consumers even if object keys arrive reversed. Track missing properties separately from explicit SQL nulls until the response policy resolves them.

```mermaid
flowchart TD
 A[Validated plan] --> B{Backend}
 B -->|D1| C[SQLite statement and bound parameters]
 B -->|Basin| D[Dialect renderer and typed literals]
 D --> E[Authenticated HTTP query]
 E --> F[Check status and body]
 F --> G[Map schema and scan metrics]
 C --> H[Return named results]
 G --> H
```

### Implement two emitters

D1 accepts bound parameters. The pinned Basin proxy sends a complete statement. Build it by walking typed expression nodes. Emit identifiers only from registered definitions. Emit values according to type and never substitute placeholders with a global string replacement. A dollar-number inside a quoted string is data. Validate expected parameter count and reject missing values before transport.

Source `icelight/workers/query-api/src/query/basin-drizzle.ts:24`

```ts
  if (typeof value === 'bigint') {
    return value.toString();
  }
  if (typeof value === 'boolean') {
    return value ? 'TRUE' : 'FALSE';
  }
  if (value instanceof Date) {
    return `TIMESTAMP '${value.toISOString()}'`;
  }
  if (Array.isArray(value)) {
    return `make_array(${value.map(formatValue).join(', ')})`;
  }
  if (typeof value === 'object') {
    return quoteString(JSON.stringify(value));
  }
  return quoteString(String(value));
}

function quoteString(value: string): string {
  return `'${value.replace(/'/g, "''")}'`;
```

The source quotes apostrophes by doubling them, formats booleans as SQL constants, converts dates to timestamp literals and constructs arrays recursively. It maps non-finite JavaScript numbers to SQL NULL. Decide how a Rust decoder represents this distinction before it reaches the emitter. Test the exact service with strings containing apostrophes, backslashes, Unicode, empty arrays and nested JSON. A hard-coded quoting rule is not a substitute for validating the actual dialect.

The proxy rewrites a trailing limit and offset into a larger limit and drops rows on return. For page size 25 at offset 100, fetch 125 and skip 100. Use checked addition and an upper bound on rows fetched. Offset alone can produce an unbounded historical fetch in the original. Refuse excessive work under a versioned product policy or offer cursor pagination over a unique, stable order. A cursor changes the API. Do not silently substitute it for a numbered page.

Raw SQL and table inspection require separate handling. The example restricts namespace discovery to analytics. The query handler configures SELECT-only validation, a length limit, a mandatory limit on nonaggregates and a maximum explicit limit.

Source `icelight/workers/query-api/src/query/handler.ts:210`

```ts
  // Validate SQL for security
  const validation = validateSql(body.sql, {
    selectOnly: true,
    maxQueryLength: 50000,
    requireLimitForNonAggregated: true,
    maxLimit: 10000,
  });
```

Preserve the existing validator behind the operator route until equivalent statement parsing and authorization are demonstrated. Compare length in the original JavaScript string units and separately enforce a byte budget. Restrict raw access to an isolated operator scope. A syntactically valid SELECT can still return records a tenant should never see.

### Match the operator’s export

The pinned `icelight/workers/query-api/src/query/formatter.ts` provides JSON and CSV. On the ordinary query execution path the handler returns 200 on success and 400 for an unsuccessful upstream result. Preserve JSON fields for success, data, metadata and error when present. For CSV use the schema column names in order, falling back to keys of the first row. The source returns an empty CSV body for an empty result or execution failure. Inspect status before treating an empty export as a successful report.

Test a null, a comma, an embedded quote, a line feed and a nested object. The formatter maps null to an empty field, serializes objects as JSON and doubles quotes in quoted fields. Join records with a line feed. Compare raw bytes to the reference for the compatibility endpoint. For a separate spreadsheet download policy, decide how to treat formula-like user text and disclose any cell transformation. Recheck authorization when producing the file and use the same scope as the dashboard.

## Reproduce the stateful surfaces

**Dashboard storage.** Keep D1 IDs, serialized portlets, active flags, display order, default selection and timestamps. Capture list, get, create, update, delete, default lookup, reset, default config and set-default requests. Test the first default read on an empty database because it can create state. Require scoped reads and writes for production. Use an atomic update strategy for changing defaults and verify two simultaneous promotions cannot leave multiple active defaults. A layout references a query. The current viewer must still be authorized to execute it.

**MCP and browser clients.** Preserve the advertised tool names and input schemas, JSON-RPC request IDs, supported Accept headers, streaming behavior and interactive app route. Test initialize, listing, discovery, a real load, an invalid member and a denied tool. Where the selected release enables sessions, exercise POST dispatch, the GET stream, session headers and DELETE termination. Verify that reconnecting with an expired session cannot revive an old authorization context. Optional agent chat and event endpoints in the library require their own enabled handlers. Keep the booking UI’s disabled AI setting until a compatible service exists. A tool listing does not prove a tool invocation works.

**Scheduled work.** The demo generates events, attempts delivery and resets the fixed dashboard. A send failure in the source can still lead to reset. Reproduce that behavior in demo tests only. Production report refreshes instead need an idempotent key for tenant, period and definition version. A partial table failure must leave the previous generation visible.

Source `icelight/workers/query-api/src/cron/handler.ts:157`

```ts
  // 2. Send events to ingest API
  console.log('Sending events to ingest API...');
  const sendResult = await sendEvents(result.events, env);

  if (sendResult.success) {
    console.log(`Successfully sent ${sendResult.sent} events`);
  } else {
    console.error(`Failed to send some events. Sent: ${sendResult.sent}, Errors: ${sendResult.errors.join('; ')}`);
  }

  // 3. Reset default dashboard
  console.log('Resetting default dashboard...');
  const resetResult = await resetDefaultDashboard(env);
```

**Live plus history.** Apply the [ordered ledger protocol](08-live-history.md) only to equivalent business facts. A current order row and a purchase event are different records. For adjusted value, read the certified prefix and the remaining signed changes under one report generation. Use checked integer minor units and currency grouping. For values outside JavaScript’s safe integer range, test transport precisely and introduce a documented decimal string contract where required. Using an i64 internally cannot repair precision already lost at the binding.

[Previous — Query planning](23-rust-model.md) · [Next — Performance and rollout](25-rust-performance.md)
