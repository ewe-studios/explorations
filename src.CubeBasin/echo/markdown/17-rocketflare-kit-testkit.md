# @rocketflare/kit-testkit

Supplies conformance checks shared by applications built from the kit.

Source `echo/packages/kit-testkit/package.json:1`. This page covers `packages/kit-testkit` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-testkit/kit-app/shared/app.ts`, `packages/kit-testkit/src/conformance/index.ts`, `packages/kit-testkit/kit-app/web/src/app.ts`, `packages/kit-testkit/kit-app/web/src/worker.ts`, `packages/kit-testkit/kit-app/shared/plugins/index.ts`, `packages/kit-testkit/kit-app/web/src/api/index.ts`.

Selected declarations and module names in source order include `SHARED_DOMAINS`, `sharedDomains`, `ConformanceSuite`, `ConformanceOptions`, `conformance`, `whenComposed`, `contractOf`, `APP_DOMAINS`, `NotificationsHub`, `AgentRunWorkflow`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-testkit"] --> N2["package.json"] --> N3["@rocketflare/kit-testkit"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-examples`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-tools`, `@rocketflare/kit-ui`.

Other manifests here that declare this name include `@echo/evals`, `@rocketflare/kit-evals`.

Declared dependencies include `@iarna/toml`, `@modelcontextprotocol/client`, `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-cli`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`, `@rocketflare/kit-examples`, `@rocketflare/kit-integrations`, `@rocketflare/kit-mcp`, `@rocketflare/kit-platform-cloudflare`, `@rocketflare/kit-sdk`, `@rocketflare/kit-tools`, `@rocketflare/kit-ui`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/evals"] --> N1["@rocketflare/kit-testkit"] --> N2["@iarna/toml"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-cli](08-rocketflare-kit-cli.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-examples](12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-cli](../../rocketflare/markdown/08-rocketflare-kit-cli.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-examples](../../rocketflare/markdown/12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](../../rocketflare/markdown/19-rocketflare-kit-ui.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/cli](03-echo-cli.md) · `devDependencies` · `workspace:*`
- [echo / @echo/evals](04-echo-evals.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](05-echo-web.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-evals](11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-examples](12-rocketflare-kit-examples.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/plugin-example-feature](20-rocketflare-plugin-example-feature.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/plugin-global-search](21-rocketflare-plugin-global-search.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/cli](../../rocketflare/markdown/03-rocketflare-cli.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](../../rocketflare/markdown/04-rocketflare-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-evals](../../rocketflare/markdown/11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-examples](../../rocketflare/markdown/12-rocketflare-kit-examples.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](../../rocketflare/markdown/19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/plugin-example-feature](../../rocketflare/markdown/20-rocketflare-plugin-example-feature.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-analytics](../../rocketflare-plugins/markdown/03-rocketflare-plugin-analytics.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-connectors](../../rocketflare-plugins/markdown/04-rocketflare-plugin-connectors.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-freeagent](../../rocketflare-plugins/markdown/05-rocketflare-plugin-freeagent.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-global-search](../../rocketflare-plugins/markdown/06-rocketflare-plugin-global-search.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-inbox](../../rocketflare-plugins/markdown/08-rocketflare-plugin-inbox.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-m365](../../rocketflare-plugins/markdown/10-rocketflare-plugin-m365.md) · `devDependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-web-knowledge](../../rocketflare-plugins/markdown/11-rocketflare-plugin-web-knowledge.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 320 tracked paths outside nested package directories. The index found declarations in 238. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-testkit/kit-app/web/worker-configuration.d.ts` · 84 matches
- `packages/kit-testkit/src/unit.ts` · 80 matches
- `packages/kit-testkit/src/integrations.ts` · 67 matches
- `packages/kit-testkit/src/conformance/routes/host.ts` · 58 matches

## Read the implementation

Source `echo/packages/kit-testkit/kit-app/shared/app.ts:2`

```ts
import type { SharedDomain } from '@rocketflare/kit-contracts/plugins/types'
import { exampleAgentsShared } from '@rocketflare/kit-examples/example-agents/shared'
import { exampleHrShared } from '@rocketflare/kit-examples/example-hr/shared'
import { exampleSalesShared } from '@rocketflare/kit-examples/example-sales/shared'
```

Source `echo/packages/kit-testkit/src/conformance/index.ts:29`

```ts
import { afterAll, beforeEach, describe, it } from 'vitest'
import { composes } from '../fixtures/composition'
import { generatedRouteCase, ROUTE_CASE_ALIASES, ROUTE_CASES } from './routes/cases'
import { type CaseCatalogue, caseIdOf, planWaivers, staleWaivers, type Waivable } from './waivers'
```

Source `echo/packages/kit-testkit/kit-app/web/src/app.ts:3`

```ts
import { exampleAgents } from '@rocketflare/kit-examples/example-agents/web'
import { exampleHr } from '@rocketflare/kit-examples/example-hr/web'
import { exampleSales } from '@rocketflare/kit-examples/example-sales/web'
import type { AnyServerDomain } from '@rocketflare/kit-sdk/plugin-types'
```

## Verification

Start with `packages/kit-testkit/checks/api/agent-recordings.test.ts`, `packages/kit-testkit/checks/api/api-prefixes.test.ts`, `packages/kit-testkit/checks/api/middleware-once.test.ts`, `packages/kit-testkit/checks/api/rls-coverage.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/evals` when changing `@rocketflare/kit-testkit`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](18-rocketflare-kit-tools.md)
