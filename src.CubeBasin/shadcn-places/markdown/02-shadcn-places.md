# shadcn-places

Countries, states and cities in every language the open data has — API, data and a cascading shadcn picker.

Source `shadcn-places/package.json:1`. This page covers `.` at `ff2eb9dcc63e`.

## Where the code lives

`src/index.ts`, `drizzle.config.ts`, `src/client.ts`, `src/refresh.ts`, `scripts/places.ts`, `src/etl/zip.ts`.

Selected declarations and module names in source order include `PlacesClient`, `PlacesClientOptions`, `createPlacesClient`, `RefreshNames`, `ZipEntry`, `parseCentralDirectory`, `dataOffset`, `inflate`, `entriesFromUrl`, `openEntry`.


```mermaid
flowchart TD
    N0["shadcn-places source tree"] --> N1["Root"] --> N2["package.json"] --> N3["shadcn-places"]
```

## Dependency boundary

Other manifests here that declare this name include `shadcn-places-example`.



```mermaid
flowchart TD
    N0["shadcn-places-example"] --> N1["shadcn-places"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [shadcn-places / shadcn-places-example](03-shadcn-places-example.md) · `dependencies` · `link:shadcn-places`

## Source coverage

This directory contains 96 tracked paths outside nested package directories. The index found declarations in 52. The following files have the most matches. Counts include fields and test helpers.

- `src/web/places-picker.tsx` · 44 matches
- `src/index.ts` · 34 matches
- `src/web/places-coverage.tsx` · 26 matches
- `scripts/places/diff.ts` · 24 matches

## Read the implementation

Source `shadcn-places/src/index.ts:17`

```ts
import { implement, onError } from "@orpc/server"
import type { StandardHandlerInterceptor } from "@orpc/server/standard"
import { RPCHandler } from "@orpc/server/fetch"
import { CORSHandlerPlugin, BatchHandlerPlugin } from "@orpc/server/plugins"
```

Source `shadcn-places/src/index.ts:21`

```ts
import { OpenAPIReferenceHandlerPlugin } from "@orpc/openapi/plugins"
import { SmartCoercionHandlerPlugin } from "@orpc/json-schema"
import { EvlogHandlerPlugin } from "@orpc/evlog"
import { experimental_CloudflareTracer as CloudflareTracer } from "@orpc/cloudflare"
```

Source `shadcn-places/src/index.ts:25`

```ts
import { OpenAPIGenerator } from "@orpc/openapi"
import { OpenAPIHandler } from "@orpc/openapi/fetch"
import { ZodToJsonSchemaConverter } from "@orpc/zod"
import { contract } from "./api/contract.ts"
```

## Verification

Start with `tests/api/install.test.ts`, `tests/api/service.test.ts`, `tests/api/zip-live.test.ts`, `tests/repo/d1-import.test.ts`.

Declared script names include `places`, `types`, `typecheck`, `test`, `check`, `check:install`.

**Change impact.** Check the contract in `shadcn-places-example` when changing `shadcn-places`. A package test can pass while its caller still expects the earlier interface.

## Continue

[shadcn-places](00-overview.md) · [Local index](README.md) · [Next chapter](03-shadcn-places-example.md)
