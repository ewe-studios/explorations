# @rocketflare/kit-platform-cloudflare

Connects portable host services to Cloudflare bindings.

Source `rocketflare/packages/kit-platform-cloudflare/package.json:1`. This page covers `packages/kit-platform-cloudflare` at `9d7205085f79`.

## Where the code lives

`packages/kit-platform-cloudflare/src/ai.ts`, `packages/kit-platform-cloudflare/src/jobs.ts`, `packages/kit-platform-cloudflare/src/runs.ts`, `packages/kit-platform-cloudflare/src/step.ts`, `packages/kit-platform-cloudflare/src/email.ts`, `packages/kit-platform-cloudflare/src/queue.ts`.

Selected declarations and module names in source order include `AiBindings`, `WORKERS_AI_CONVERTER_TYPES`, `cloudflareAi`, `cloudflareConverter`, `JobsBindings`, `cloudflareJobs`, `RunBindings`, `cloudflareRuns`, `cloudflareVersionId`, `cloudflareStep`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-platform-cloudflare"] --> N2["package.json"] --> N3["@rocketflare/kit-platform-cloudflare"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`.

Other manifests here that declare this name include `@rocketflare/evals`, `@rocketflare/web`, `@rocketflare/kit-evals`, `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-agents`, `@rocketflare/kit-ai`, `@rocketflare/kit-contracts`, `@rocketflare/kit-core`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/evals"] --> N1["@rocketflare/kit-platform-cloudflare"] --> N2["@rocketflare/kit-agents"]
```

## Read the implementation

Source `rocketflare/packages/kit-platform-cloudflare/src/ai.ts:11`

```ts
import { DOCUMENT_UPLOAD_TYPES } from '@rocketflare/kit-contracts/ai/embeddings'
import type {
  DocumentConverter,
  MarkdownConversion,
```

Source `rocketflare/packages/kit-platform-cloudflare/src/jobs.ts:8`

```ts
import type { JobsQueue } from '@rocketflare/kit-core/platform/types'

/** The producer binding as this file uses it. */
export interface JobsBindings {
```

Source `rocketflare/packages/kit-platform-cloudflare/src/runs.ts:8`

```ts
import type { RunEngine } from '@rocketflare/kit-core/platform/types'

/** The bindings this file reads. */
export interface RunBindings {
```

## Verification

Start with `packages/kit-platform-cloudflare/tests/api/deferred-close.test.ts`, `packages/kit-platform-cloudflare/tests/api/dispatch.test.ts`, `packages/kit-platform-cloudflare/tests/api/notifications-hub.test.ts`, `packages/kit-platform-cloudflare/tests/api/queue-dispatch.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/evals` when changing `@rocketflare/kit-platform-cloudflare`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](16-rocketflare-kit-sdk.md)
