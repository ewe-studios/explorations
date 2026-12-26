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

[drizby](00-overview.md) · [Local index](README.md) · [Next chapter](01-architecture.md)
