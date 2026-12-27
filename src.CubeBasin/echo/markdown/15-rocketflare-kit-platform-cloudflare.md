# @rocketflare/kit-platform-cloudflare

Connects portable host services to Cloudflare bindings.

Source `echo/packages/kit-platform-cloudflare/package.json:1`. This page covers `packages/kit-platform-cloudflare` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-platform-cloudflare/src/ai.ts`, `packages/kit-platform-cloudflare/src/jobs.ts`, `packages/kit-platform-cloudflare/src/runs.ts`, `packages/kit-platform-cloudflare/src/step.ts`, `packages/kit-platform-cloudflare/src/email.ts`, `packages/kit-platform-cloudflare/src/queue.ts`.

Selected declarations and module names in source order include `AiBindings`, `WORKERS_AI_CONVERTER_TYPES`, `cloudflareAi`, `cloudflareConverter`, `JobsBindings`, `cloudflareJobs`, `RunBindings`, `cloudflareRuns`, `cloudflareVersionId`, `cloudflareStep`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-platform-cloudflare"] --> N2["package.json"] --> N3["@rocketflare/kit-platform-cloudflare"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`.

Other manifests here that declare this name include `@echo/evals`, `@echo/web`, `@rocketflare/kit-evals`, `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/evals"] --> N1["@rocketflare/kit-platform-cloudflare"] --> N2["@rocketflare/kit-agents"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/evals](04-echo-evals.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-evals](11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](../../rocketflare/markdown/04-rocketflare-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-evals](../../rocketflare/markdown/11-rocketflare-kit-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 46 tracked paths outside nested package directories. The index found declarations in 36. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-platform-cloudflare/worker-runtime.d.ts` · 4120 matches
- `packages/kit-platform-cloudflare/src/testing/internal/bindings.ts` · 138 matches
- `packages/kit-platform-cloudflare/src/testing/internal/cloudflare-workers.ts` · 37 matches
- `packages/kit-platform-cloudflare/src/storage.ts` · 18 matches

## Read the implementation

Source `echo/packages/kit-platform-cloudflare/src/ai.ts:11`

```ts
import { DOCUMENT_UPLOAD_TYPES } from '@rocketflare/kit-contracts/ai/embeddings'
import type {
  DocumentConverter,
  MarkdownConversion,
```

Source `echo/packages/kit-platform-cloudflare/src/jobs.ts:8`

```ts
import type { JobsQueue } from '@rocketflare/kit-core/platform/types'

/** The producer binding as this file uses it. */
export interface JobsBindings {
```

Source `echo/packages/kit-platform-cloudflare/src/runs.ts:8`

```ts
import type { RunEngine } from '@rocketflare/kit-core/platform/types'

/** The bindings this file reads. */
export interface RunBindings {
```

## Verification

Start with `packages/kit-platform-cloudflare/tests/api/deferred-close.test.ts`, `packages/kit-platform-cloudflare/tests/api/dispatch.test.ts`, `packages/kit-platform-cloudflare/tests/api/notifications-hub.test.ts`, `packages/kit-platform-cloudflare/tests/api/queue-dispatch.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/evals` when changing `@rocketflare/kit-platform-cloudflare`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](16-rocketflare-kit-sdk.md)
