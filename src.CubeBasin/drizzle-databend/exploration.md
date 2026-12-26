---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-databend
repository: git@github.com:cliftonc/drizzle-databend.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript
---
# drizzle-databend — Bind values to Databend

The Databend adapter connects a Drizzle query to a native driver connection or pool. It is an alternative execution target.

[All repositories](../README.md) · [bendsql](../bendsql/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

Parameter preparation converts values for the driver. The driver owns escaping. The client has a retry helper for transient errors and an array result path. The latter separates the column list from the row cells. That separation matters for joined columns with the same name.

```mermaid
flowchart TD
    N0["Drizzle parameters"] --> N1["prepareParams"] --> N2["Databend driver"]
```

## What to check in a product

**Key insight.** Compare a string containing an apostrophe and a large integer across adapters. Pre-escaping the string can change its value. Check aliases before mapping arrays to objects. Keep retries on repeatable reads unless a write has an independent idempotency rule.

```mermaid
flowchart TD
    N0["Array result"] --> N1["Column names"] --> N2["Ordered cells"]
```

## Source evidence

Source `drizzle-databend/src/client.ts:33`

```ts
export function prepareParams(params: unknown[], typings?: QueryTypingsValue[]): unknown[] {
  return params.map((param, i) => {
    if (param === undefined) return null;
    if (param === null) return null;
    // JSON has no Date type: send an ISO string for the server to bind to TIMESTAMP.
    if (param instanceof Date) return param.toISOString();
```

Source `drizzle-databend/src/client.ts:68`

```ts
async function withRetry<T>(fn: () => Promise<T>, maxRetries = 2): Promise<T> {
  let lastError: unknown;
  for (let attempt = 0; attempt <= maxRetries; attempt++) {
    try { return await fn(); }
    catch (error) {
      lastError = error;
```

Source `drizzle-databend/src/client.ts:134`

```ts
export async function executeArraysOnClient(
  client: DatabendClientLike,
  query: string,
  params: unknown[],
  typings?: QueryTypingsValue[]
): Promise<ExecuteArraysResult> {
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-databend`

Remote `git@github.com:cliftonc/drizzle-databend.git`

Revision `73227d94f095968d3f866c1318a730d424b50dd8` · 0.1.15 · TypeScript

Repository owner `cliftonc` · License record `LICENSE`
