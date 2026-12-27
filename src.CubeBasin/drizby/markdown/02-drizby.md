# drizby

Configurable BI platform powered by drizzle-cube

Source `drizby/package.json:1`. This page covers `.` at `d2d7c70e54ba`.

## Where the code lives

`app.ts`, `src/index.ts`, `src/db/index.ts`, `client/src/main.tsx`, `client/src/types/index.ts`, `schema.ts`.

Selected declarations and module names in source order include `invalidateCubeAppCache`, `initializeConnections`, `db`, `runMigrations`, `Connection`, `VisibilityGroup`, `AnalyticsPage`, `CreateAnalyticsPageRequest`, `UpdateAnalyticsPageRequest`, `Notebook`, `CreateNotebookRequest`, `UpdateNotebookRequest`.


```mermaid
flowchart TD
    N0["drizby source tree"] --> N1["Root"] --> N2["package.json"] --> N3["drizby"]
```

## Dependency boundary

Declared dependencies include `@anthropic-ai/sdk`, `@aws-sdk/client-rds-data`, `@aws-sdk/credential-providers`, `@aws/aurora-dsql-node-postgres-connector`, `@casl/ability`, `@electric-sql/pglite`, `@hono/node-server`, `@jmondi/oauth2-server`, `@libsql/client`, `@monaco-editor/react`, `@neondatabase/serverless`, `@nivo/heatmap`, `@planetscale/database`, `@rocketflare/houston-otel`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["drizby"] --> N1["@anthropic-ai/sdk"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [bendsql / databend-driver](../../bendsql/markdown/10-databend-driver.md) · `dependencies` · `^0.33.6`
- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.15.3`
- [drizzle-databend / drizzle-databend](../../drizzle-databend/markdown/02-drizzle-databend.md) · `dependencies` · `^0.1.14`
- [drizzle-snowflake / drizzle-snowflake](../../drizzle-snowflake/markdown/02-drizzle-snowflake.md) · `dependencies` · `^0.1.13`
- [houston / @rocketflare/houston-otel](../../houston/markdown/04-rocketflare-houston-otel.md) · `dependencies` · `^0.3.0`

## Source coverage

This directory contains 203 tracked paths outside nested package directories. The index found declarations in 137. The following files have the most matches. Counts include fields and test helpers.

- `client/src/pages/SchemaEditorPage.tsx` · 86 matches
- `src/services/metabase-parser.ts` · 70 matches
- `client/src/types/index.ts` · 61 matches
- `client/src/pages/settings/GitHubAppPage.tsx` · 52 matches

## Read the implementation

Source `drizby/app.ts:6`

```ts
import { serveStatic } from '@hono/node-server/serve-static'
import { houstonMiddleware } from '@rocketflare/houston-otel/hono'
import { createCubeApp } from 'drizzle-cube/adapters/hono'
import type { DrizzleDatabase } from 'drizzle-cube/server'
```

Source `drizby/app.ts:10`

```ts
import { and, count, eq, max } from 'drizzle-orm'
import { Hono } from 'hono'
import { cors } from 'hono/cors'
import { logger } from 'hono/logger'
```

Source `drizby/app.ts:14`

```ts
import { secureHeaders } from 'hono/secure-headers'
import { settings, users } from './schema'
import { authMiddleware } from './src/auth/middleware'
import { extractSecurityContext, validateOAuthBearer } from './src/auth/security-context'
```

## Verification

Start with `tests/CLAUDE.md`, `tests/connection-masking.test.ts`, `tests/cube-compiler.test.ts`, `tests/fixtures/metabase-cards.json`.

Declared script names include `dev`, `dev:server`, `dev:client`, `build`, `build:client`, `build:server`, `start`, `db:generate`, `db:migrate`, `db:seed`, `setup`, `test`.

**Integration check.** Resolve `@anthropic-ai/sdk` in the environment that builds `drizby`. Record the version before comparing results across deployments.

## Continue

[drizby](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
