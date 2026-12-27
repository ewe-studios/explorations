# drizzle-databend source map

The Databend adapter connects a Drizzle query to a native driver connection or pool. It is an alternative execution target.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-databend`

Remote `git@github.com:cliftonc/drizzle-databend.git`

Revision `73227d94f095968d3f866c1318a730d424b50dd8` · 0.1.15 · TypeScript

Repository owner `cliftonc` · License record `LICENSE`

## Package boundaries

- [drizzle-databend](02-drizzle-databend.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 79 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-databend"] --> N1["package.json"] --> N2["drizzle-databend"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 55 |
| `test/` | 11 |
| `.github/` | 2 |
| `scripts/` | 1 |

## Verification targets

Test paths include `test/aggregates.test.ts`, `test/concurrent.test.ts`, `test/cte.test.ts`, `test/databend.test.ts`, `test/date-functions.test.ts`, `test/global-setup.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/client.ts:33"]
    N0 --> N2["src/client.ts:68"]
    N0 --> N3["src/client.ts:134"]
```

## Entry points

Source `drizzle-databend/src/client.ts:33`

```ts
export function prepareParams(params: unknown[], typings?: QueryTypingsValue[]): unknown[] {
  return params.map((param, i) => {
    if (param === undefined) return null;
```

Source `drizzle-databend/src/client.ts:68`

```ts
async function withRetry<T>(fn: () => Promise<T>, maxRetries = 2): Promise<T> {
  let lastError: unknown;
  for (let attempt = 0; attempt <= maxRetries; attempt++) {
```

Source `drizzle-databend/src/client.ts:134`

```ts
export async function executeArraysOnClient(
  client: DatabendClientLike,
  query: string,
```

## Continue

[First package](02-drizzle-databend.md) · [All repositories](../../README.md) · [bendsql](../../bendsql/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
