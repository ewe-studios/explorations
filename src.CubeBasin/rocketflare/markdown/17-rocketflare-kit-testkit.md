# @rocketflare/kit-testkit

Supplies conformance checks shared by applications built from the kit.

Source `rocketflare/packages/kit-testkit/package.json:1`. This page covers `packages/kit-testkit` at `9d7205085f79`.

## Where the code lives

`packages/kit-testkit/kit-app/shared/app.ts`, `packages/kit-testkit/src/conformance/index.ts`, `packages/kit-testkit/kit-app/web/src/app.ts`, `packages/kit-testkit/kit-app/web/src/worker.ts`, `packages/kit-testkit/kit-app/shared/plugins/index.ts`, `packages/kit-testkit/kit-app/web/src/api/index.ts`.

Selected declarations and module names in source order include `SHARED_DOMAINS`, `sharedDomains`, `ConformanceSuite`, `ConformanceOptions`, `conformance`, `whenComposed`, `contractOf`, `APP_DOMAINS`, `NotificationsHub`, `AgentRunWorkflow`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-testkit"] --> N2["package.json"] --> N3["@rocketflare/kit-testkit"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-examples`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-tools`, `@rocketflare/kit-ui`.

Other manifests here that declare this name include `@rocketflare/evals`, `@rocketflare/kit-evals`.

Declared dependencies include `@iarna/toml`, `@modelcontextprotocol/client`, `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-examples`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-tools`, `@rocketflare/kit-ui`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/evals"] --> N1["@rocketflare/kit-testkit"] --> N2["@iarna/toml"]
```

## Read the implementation

Source `rocketflare/packages/kit-testkit/kit-app/shared/app.ts:2`

```ts
import type { SharedDomain } from '@rocketflare/kit-contracts/plugins/types'
import { exampleAgentsShared } from '@rocketflare/kit-examples/example-agents/shared'
import { exampleHrShared } from '@rocketflare/kit-examples/example-hr/shared'
import { exampleSalesShared } from '@rocketflare/kit-examples/example-sales/shared'
```

Source `rocketflare/packages/kit-testkit/src/conformance/index.ts:29`

```ts
import { afterAll, beforeEach, describe, it } from 'vitest'
import { composes } from '../fixtures/composition'
import { generatedRouteCase, ROUTE_CASE_ALIASES, ROUTE_CASES } from './routes/cases'
import { type CaseCatalogue, caseIdOf, planWaivers, staleWaivers, type Waivable } from './waivers'
```

Source `rocketflare/packages/kit-testkit/kit-app/web/src/app.ts:3`

```ts
import { exampleAgents } from '@rocketflare/kit-examples/example-agents/web'
import { exampleHr } from '@rocketflare/kit-examples/example-hr/web'
import { exampleSales } from '@rocketflare/kit-examples/example-sales/web'
import type { AnyServerDomain } from '@rocketflare/kit-sdk/plugin-types'
```

## Verification

Start with `packages/kit-testkit/checks/api/agent-recordings.test.ts`, `packages/kit-testkit/checks/api/api-prefixes.test.ts`, `packages/kit-testkit/checks/api/middleware-once.test.ts`, `packages/kit-testkit/checks/api/rls-coverage.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/evals` when changing `@rocketflare/kit-testkit`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](18-rocketflare-kit-tools.md)
