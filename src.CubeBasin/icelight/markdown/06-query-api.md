# query-api

Serves the semantic and raw query paths. It also serves dashboard definitions from D1. Treat those as three authorization decisions.

Source `icelight/workers/query-api/package.json:1`. This page covers `workers/query-api` at `901cfdc5e6c8`.

## Remove synthetic traffic before launch

The checked-in Worker configuration schedules a job. The exported scheduled handler generates activity for the prior day. It sends the events and attempts to reset the built-in dashboard by fixed identifier. The reset can run even when the send reports partial failure. Check the deployed trigger list and remove the demo schedule from any product environment.

Source `icelight/workers/query-api/wrangler.jsonc:49`

```jsonc
  // Cron triggers for scheduled event generation
  // Runs at 2 AM UTC daily to generate demo events and reset dashboard
  "triggers": {
    "crons": ["0 2 * * *"]
  },

```

Source `icelight/workers/query-api/src/cron/handler.ts:149`

```ts
  console.log(`Cron triggered at ${new Date().toISOString()}, cron: ${controller.cron}`);

  // 1. Generate events for the prior 24 hours
  console.log('Generating daily events...');
  const result = generateDailyEvents(100, 66); // ~3,000 events, matching the seeded history
  console.log(`Generated ${result.events.length} events for ${result.userCount} users across ${result.sessionCount} sessions`);
```

## Define nested dimensions once

The deployment merges custom arrays after defaults. For the path `$.items[0].sku`, jsonPathToKeys produces the keys items, zero and sku. The extraction helper selects a string, number or Boolean function. Dimension creation defaults the display title to the member name and visibility to true.

Source `icelight/workers/query-api/src/query/cubes/json-helpers.ts:43`

```ts
): SQL {
  const col = events[column];
  const keys = jsonPathToKeys(path)
    .map((key) => (typeof key === 'number' ? String(key) : `'${key.replace(/'/g, "''")}'`))
    .join(', ');
  const keyArgs = sql.raw(keys);
```

**Key insight.** The dimension builder assigns entries by name, so a later duplicate wins. The revenue measure chooses the first property named revenue. A duplicate name can make the displayed dimension and the measure read different paths. Reject duplicate names across properties, context, traits and fixed members. See `workers/query-api/src/query/cubes/events.ts:22` and `workers/query-api/src/query/cubes/json-helpers.ts:98`.

[Worked example](../../markdown/05-basin-sql.md)

## Where the code lives

`workers/query-api/src/index.ts`, `workers/query-api/src/db/index.ts`, `workers/query-api/src/query/index.ts`, `workers/query-api/src/event-generator/index.ts`, `workers/query-api/drizzle.config.ts`, `workers/query-api/src/cube-config.ts`.

Selected declarations and module names in source order include `Database`, `createDb`, `cubeConfig`, `dashboards`, `Dashboard`, `NewDashboard`, `CronEnv`, `handleScheduled`, `CacheProviderFactory`, `QueryEnv`, `QueryRequest`, `QueryResponse`, `CacheOptions`, `QueryAppOptions`, `createQueryApp`.


```mermaid
flowchart TD
    N0["icelight source tree"] --> N1["workers/query-api"] --> N2["package.json"] --> N3["query-api"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@icelight/core`, `@icelight/sql-guard`.

Declared dependencies include `@icelight/core`, `@icelight/sql-guard`, `drizzle-cube`, `drizzle-orm`, `hono`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["query-api"] --> N1["@icelight/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.10.1`
- [icelight / @icelight/core](03-icelight-core.md) · `dependencies` · `workspace:*`
- [icelight / @icelight/sql-guard](04-icelight-sql-guard.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 30 tracked paths outside nested package directories. The index found declarations in 23. The following files have the most matches. Counts include fields and test helpers.

- `workers/query-api/src/query/handler.ts` · 39 matches
- `workers/query-api/src/dashboards/types.ts` · 29 matches
- `workers/query-api/src/query/basin-sql.ts` · 25 matches
- `workers/query-api/src/event-generator/types.ts` · 25 matches

## Read the implementation

Source `icelight/workers/query-api/src/index.ts:1`

```ts
import { Hono } from 'hono';
import { createQueryApp, createEventsCube } from './query/index.js';
import type { QueryEnv } from './query/index.js';
import { cubeConfig } from './cube-config.js';
```

Source `icelight/workers/query-api/src/db/index.ts:4`

```ts
import { drizzle } from 'drizzle-orm/d1';
import * as schema from './schema.js';

export type Database = ReturnType<typeof createDb>;
```

Source `icelight/workers/query-api/src/query/index.ts:2`

```ts
export { createQueryApp } from './handler.js';

// Types
export type { QueryEnv, QueryRequest, QueryResponse, QueryAppOptions, CacheOptions, CacheProviderFactory } from './handler.js';
```

## Verification

Declared script names include `dev`, `dev:ui`, `build:ui`, `deploy`, `typecheck`, `db:generate`, `db:migrate`.

**Integration check.** Resolve `@icelight/core` in the environment that builds `query-api`. Record the version before comparing results across deployments.

## Continue

[icelight](00-overview.md) · [Local index](README.md) · [Next chapter](07-query-api-ui.md)
