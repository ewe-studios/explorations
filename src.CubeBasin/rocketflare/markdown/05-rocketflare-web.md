# @rocketflare/web

Rocketflare web app: Hono API + React UI on Cloudflare Workers, Postgres (Neon serverless or Hyperdrive) + Drizzle

Source `rocketflare/apps/web/package.json:1`. This page covers `apps/web` at `9d7205085f79`.

## Where the code lives

`apps/web/src/app.ts`, `apps/web/src/worker.ts`, `apps/web/src/ui/main.tsx`, `apps/web/src/api/index.ts`, `apps/web/src/units/server.ts`, `apps/web/src/plugins/server.ts`.

Selected declarations and module names in source order include `APP_DOMAINS`, `NotificationsHub`, `AgentRunWorkflow`, `createApp`, `app`, `AppUnit`, `pluginUnit`, `serverUnits`, `SERVER_PLUGINS`, `serverPlugins`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["apps/web"] --> N2["package.json"] --> N3["@rocketflare/web"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-ui`, `@rocketflare/plugin-example-feature`, `@rocketflare/shared`.

Declared dependencies include `@ag-ui/core`, `@ag-ui/encoder`, `@ag-ui/proto`, `@anthropic-ai/sdk`, `@casl/ability`, `@fontsource-variable/ibm-plex-sans`, `@fontsource-variable/jetbrains-mono`, `@heroicons/react`, `@hono/zod-validator`, `@modelcontextprotocol/server`, `@neondatabase/serverless`, `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/web"] --> N1["@ag-ui/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [cfld / @cliftonc/cfld](../../cfld/markdown/02-cliftonc-cfld.md) · `devDependencies` · `^0.2.7`
- [echo / @rocketflare/kit-agents](../../echo/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](../../echo/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](../../echo/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](../../echo/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](../../echo/markdown/13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](../../echo/markdown/14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](../../echo/markdown/15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](../../echo/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](../../echo/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](../../echo/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](../../echo/markdown/19-rocketflare-kit-ui.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/plugin-example-feature](../../echo/markdown/20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/shared](../../echo/markdown/22-rocketflare-shared.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/plugin-example-feature](20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](21-rocketflare-shared.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 667 tracked paths outside nested package directories. The index found declarations in 438. The following files have the most matches. Counts include fields and test helpers.

- `apps/web/worker-configuration.d.ts` · 4401 matches
- `apps/web/tests/kit-only/config-type.test.ts` · 115 matches
- `apps/web/tests/kit-only/roles-golden.test.ts` · 46 matches
- `apps/web/tests/kit-only/replant-sort.test.ts` · 44 matches

## Read the implementation

Source `rocketflare/apps/web/src/app.ts:17`

```ts
import type { AnyServerDomain } from '@rocketflare/kit-sdk/plugin-types'

export const APP_DOMAINS = [] as const satisfies readonly AnyServerDomain[]
```

Source `rocketflare/apps/web/src/worker.ts:27`

```ts
import { createAgentRunWorkflow } from '@rocketflare/kit-platform-cloudflare/agent-run'
import { withInternalDispatch } from '@rocketflare/kit-platform-cloudflare/dispatch'
import { emailHandler } from '@rocketflare/kit-platform-cloudflare/email'
import { createNotificationsHub } from '@rocketflare/kit-platform-cloudflare/notifications-hub'
```

Source `rocketflare/apps/web/src/ui/main.tsx:1`

```tsx
import React from 'react'
import ReactDOM from 'react-dom/client'
// The self-hosted faces (OFL, variable): the body face and the code face. `--font-sans` /
// `--font-mono` in shared/theme-tokens.css name them; a rebrand swaps both lines together.
```

## Verification

Start with `apps/web/docker-compose.test.yml`, `apps/web/src/plugins/example-feature/tests/api/routes/assembly.test.ts`, `apps/web/src/plugins/example-feature/tests/api/routes/notes-order.test.ts`, `apps/web/src/plugins/example-feature/tests/api/routes/notes.test.ts`.

Declared script names include `dev`, `dev:stop`, `dev:status`, `dev:vite`, `dev:tunnel`, `cfld`, `dev:db:up`, `dev:db:down`, `dev:db:status`, `types`, `typecheck`, `lint`.

**Integration check.** Resolve `@ag-ui/core` in the environment that builds `@rocketflare/web`. Record the version before comparing results across deployments.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](06-rocketflare-kit-agents.md)
