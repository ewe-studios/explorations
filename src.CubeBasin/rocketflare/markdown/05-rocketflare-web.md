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
