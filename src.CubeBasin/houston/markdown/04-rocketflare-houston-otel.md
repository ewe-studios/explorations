# @rocketflare/houston-otel

Logs, request spans, outbound HTTP, SQL and gen_ai spans from Cloudflare Workers and Node to houston over OTLP/HTTP JSON, with request, HTTP client, SQL and gen_ai metrics (durations, tokens, cost), with no runtime dependencies

Source `houston/otel/package.json:1`. This page covers `otel` at `15edbd4545ab`.

## Where the code lives

`otel/src/index.ts`, `otel/build.mjs`, `otel/src/ids.ts`, `otel/src/sql.ts`, `otel/src/hono.ts`, `otel/src/http.ts`.

Selected declarations and module names in source order include `newTraceId`, `newSpanId`, `isTraceId`, `isSpanId`, `SpanContext`, `parseTraceparent`, `formatTraceparent`, `SqlOptions`, `SqlQuery`, `DEFAULT_MAX_QUERY_TEXT`, `serverAddressOf`, `dbErrorAttributes`, `traceQuery`, `traceTransaction`, `PostgresJsLike`, `instrumentPostgresJs`.


```mermaid
flowchart TD
    N0["houston source tree"] --> N1["otel"] --> N2["package.json"] --> N3["@rocketflare/houston-otel"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["@rocketflare/houston-otel"] --> N1["Selected code"] --> N2["index.ts"]
```

## Read the implementation

Source `houston/otel/src/index.ts:3`

```ts
export { errorMessage, exceptionAttributes, flatten } from './attributes.ts'
export {
  createHouston,
  disabledHouston,
```

Source `houston/otel/build.mjs:3`

```mjs
import { execFileSync } from 'node:child_process'
import { readdir, readFile, rm, writeFile } from 'node:fs/promises'
import { createRequire } from 'node:module'
import { dirname, join } from 'node:path'
```

Source `houston/otel/src/ids.ts:13`

```ts
export const newTraceId = (): string => randomHex(16)
/** A random 8-byte span id as 16 lowercase hex characters. */
export const newSpanId = (): string => randomHex(8)
```

## Verification

Start with `otel/test/contract.test.ts`, `otel/test/fetch.test.ts`, `otel/test/genai.test.ts`, `otel/test/helpers.ts`.

Declared script names include `build`, `prepublishOnly`.

**Scope check.** Use `otel/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[houston](00-overview.md) · [Local index](README.md) · [Next chapter](02-houston.md)
