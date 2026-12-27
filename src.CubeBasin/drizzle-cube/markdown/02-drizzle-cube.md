# drizzle-cube

Drizzle ORM-first semantic layer with Cube.js compatibility. Type-safe analytics and dashboards with SQL injection protection.

Source `drizzle-cube/package.json:1`. This page covers `.` at `66e9366bb507`.

## Follow a load request through the common handler

A POST can supply a query object directly or inside a query property. A GET must carry a query parameter with valid serialized data. The GET handler rejects missing or malformed input before resolving the context. Both paths reach runLoad. That function resolves the context, adds the request locale and validates the query without building a statement.

Source `drizzle-cube/src/adapters/core/cube-http-handler.ts:94`

```ts
    const securityContext = await resolveSecurityContext(getBaseSecurityContext, (n) => port.getHeader(n))

    const validation = semanticLayer.validateQuery(query, securityContext, { buildSQL: false })
    if (!validation.isValid) {
      return port.send(400, formatErrorResponse(
        `Query validation failed: ${validation.errors.join(', ')}`,
```

The common handler reads cache options after validation. It calls executeMultiCubeQuery and formats the result. The compiler resolves a cube set for the supplied context. It passes the matching map and a cube set key into the executor. A set controls which definitions exist. The predicates on each definition control which rows those definitions read.

Source `drizzle-cube/src/server/compiler.ts:630`

```ts
    const executor = this.createQueryExecutor(true)
    const setId = this.resolveSetId(securityContext)
    return executor.execute(this.cubeSetId2Cubes(setId), query, securityContext, {
      ...options,
      cubeSetKey: this.cubeSetCacheKey(setId)
    })
```

```mermaid
sequenceDiagram
    participant H as Hono
    participant R as Request handler
    participant C as Compiler
    participant E as Executor
    H->>R: Load request and context function
    R->>C: Validate members with resolved context
    alt Invalid
      R-->>H: Validation errors
    else Valid
      R->>C: Execute with cache options
      C->>E: Cube set and query
      E-->>C: Result and annotations
      C-->>R: Query result
      R-->>H: Formatted response
    end
```

## Decide when two answers can share a cache

The key builder normalizes the query. It includes the context by default and appends a cube set key when present. A custom context serializer must preserve every attribute that can change the answer. For example, a role that masks a field must affect this key if both roles use the same cube set.

Source `drizzle-cube/src/server/cache-utils.ts:55`

```ts
  if (config.includeSecurityContext !== false) {
    const ctxString = config.securityContextSerializer
      ? config.securityContextSerializer(securityContext)
      : JSON.stringify(sortObject(securityContext))
    const ctxHash = strongHash(ctxString)
    key += `:ctx:${ctxHash}`
```

The normalizer records ungrouped and total separately in `src/server/cache-utils.ts:89`. Those flags change the returned shape. The core reads x-cache-max-age in seconds and x-cache-control for no-cache in `src/adapters/core/cache-options.ts:28`. Review both headers if upgrading an anonymous deployment that previously removed only one. The application must decide who can force fresh work.

## Keep batch scope consistent

The handler at `src/adapters/core/rest-handlers.ts:228` expects a nonempty queries array. It resolves one context for the entire batch. Use separate requests when a viewer switches workspaces. Test the returned payload for each query and keep failed cards distinct from legitimate empty groups.

[Worked example](../../markdown/04-compiler.md)

## Where the code lives

`src/cli/index.ts`, `dev/server/app.ts`, `src/i18n/index.ts`, `dev/server/index.ts`, `src/client/index.ts`, `src/server/index.ts`.

Selected declarations and module names in source order include `createDrizzleSemanticLayer`, `ThemeColorTokens`, `ThemeConfig`, `getThemeVariable`, `setThemeVariable`, `applyTheme`, `resetTheme`, `Theme`, `getTheme`, `setTheme`, `isDarkMode`, `watchThemeChanges`, `THEME_PRESETS`.


```mermaid
flowchart TD
    N0["drizzle-cube source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizzle-cube"]
```

## Dependency boundary

Declared dependencies include `@iconify/types`, `@tanstack/react-query`, `zustand`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizzle-cube"] --> N1["@iconify/types"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [bendsql / databend-driver](../../bendsql/markdown/10-databend-driver.md) · `devDependencies` · `^0.35.0`
- [drizzle-databend / drizzle-databend](../../drizzle-databend/markdown/02-drizzle-databend.md) · `devDependencies` · `^0.1.12`
- [drizzle-snowflake / drizzle-snowflake](../../drizzle-snowflake/markdown/02-drizzle-snowflake.md) · `devDependencies` · `^0.1.13`

### Manifests that reference this package

- [basin-cube / basin-cube](../../basin-cube/markdown/02-basin-cube.md) · `dependencies` · `0.12.2`
- [drizby / drizby](../../drizby/markdown/02-drizby.md) · `dependencies` · `^0.15.3`
- [drizzle-cube-express / drizzle-cube-express-example](../../drizzle-cube-express/markdown/02-drizzle-cube-express-example.md) · `dependencies` · `^0.19.0`
- [drizzle-cube-fastify / drizzle-cube-fastify-example](../../drizzle-cube-fastify/markdown/02-drizzle-cube-fastify-example.md) · `dependencies` · `^0.19.0`
- [drizzle-cube-help / drizzle-cube-help-site-starlight](../../drizzle-cube-help/markdown/02-drizzle-cube-help-site-starlight.md) · `dependencies` · `^0.15.3`
- [drizzle-cube-hono / drizzle-cube-hono](../../drizzle-cube-hono/markdown/02-drizzle-cube-hono.md) · `dependencies` · `^0.19.0`
- [drizzle-cube-nextjs / drizzle-cube-nextjs-example](../../drizzle-cube-nextjs/markdown/02-drizzle-cube-nextjs-example.md) · `dependencies` · `^0.15.0`
- [drizzle-cube-plugin / drizzle-cube-plugin-eval-fixture](../../drizzle-cube-plugin/markdown/03-drizzle-cube-plugin-eval-fixture.md) · `dependencies` · `^0.13.0`
- [drizzle-cube-try-site / drizzle-cube-try-site](../../drizzle-cube-try-site/markdown/02-drizzle-cube-try-site.md) · `dependencies` · `^0.17.0`
- [houston / houston](../../houston/markdown/02-houston.md) · `dependencies` · `^0.15.5`
- [icelight / query-api-ui](../../icelight/markdown/07-query-api-ui.md) · `dependencies` · `^0.10.1`
- [icelight / query-api](../../icelight/markdown/06-query-api.md) · `dependencies` · `^0.10.1`
- [rocketflare-launch / @launch/web](../../rocketflare-launch/markdown/05-launch-web.md) · `dependencies` · `0.8.3`
- [rocketflare-plugins / @rocketflare/plugin-analytics](../../rocketflare-plugins/markdown/03-rocketflare-plugin-analytics.md) · `dependencies` · `0.17.2`

## Source coverage

This directory contains 1425 tracked paths outside nested package directories. The index found declarations in 1051. The following files have the most matches. Counts include fields and test helpers.

- `src/client/types.ts` · 504 matches
- `src/client/components/AnalysisBuilder/types.ts` · 353 matches
- `src/client/stores/analysisBuilderStore.tsx` · 223 matches
- `src/server/types/cube.ts` · 140 matches

## Read the implementation

Source `drizzle-cube/src/cli/index.ts:15`

```ts
import { parseArgs } from 'node:util'
import { chartsInit, chartsList } from './commands/charts.js'
import { dbtGenerate, printDbtHelp } from './commands/dbt.js'
import { ossieExport, ossieImport, printOssieHelp } from './commands/ossie.js'
```

Source `drizzle-cube/dev/server/app.ts:6`

```ts
import { Hono } from 'hono'
import { logger } from 'hono/logger'
import { cors } from 'hono/cors'
import { drizzle } from 'drizzle-orm/postgres-js'
```

Source `drizzle-cube/dev/server/app.ts:10`

```ts
import { drizzle as drizzleNeon } from 'drizzle-orm/neon-http'
import postgres from 'postgres'
import { neon } from '@neondatabase/serverless'
import { createCubeApp } from '../../src/adapters/hono/index.js'
```

## Verification

Start with `tests/CLAUDE.md`, `tests/adapters/core-mcp-handler.test.ts`, `tests/adapters/cors-headers.test.ts`, `tests/adapters/cors-preflight.test.ts`.

Declared script names include `dev`, `dev:server`, `dev:client`, `dev:build`, `dev:build-server`, `dev:build-client`, `dev:mcp-app`, `prebuild`, `build`, `build:mcp-app`, `build:server`, `build:client`.

**Integration check.** Resolve `@iconify/types` in the environment that builds `drizzle-cube`. Record the version before comparing results across deployments.

## Continue

[drizzle-cube](00-overview.md) · [Local index](README.md) · [Next chapter](03-consumer-server-express.md)
