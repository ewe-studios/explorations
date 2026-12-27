# @rocketflare/shared

Private shared contracts: zod schemas, error envelope, pagination, permission types. Consumed as TypeScript source by apps/web (API + UI) and apps/cli via the workspace link — no build step.

Source `echo/packages/shared/package.json:1`. This page covers `packages/shared` at `68a5dd9c3f3d`.

## Where the code lives

`packages/shared/src/app.ts`, `packages/shared/src/files/index.ts`, `packages/shared/src/search/index.ts`, `packages/shared/src/at-echo/index.ts`, `packages/shared/src/joining/index.ts`, `packages/shared/src/plugins/index.ts`.

Selected declarations and module names in source order include `SHARED_DOMAINS`, `sharedDomains`, `MESSAGE_FILE_TARGET`, `MESSAGE_FILE_MAX_BYTES`, `MESSAGE_FILES_MAX`, `UNSENT_FILE_HOURS`, `INLINE_IMAGE_TYPES`, `isInlineImage`, `messageFileFieldsSchema`, `MessageFileFields`, `messageFileSchema`, `MessageFile`, `fileUrl`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/shared"] --> N2["package.json"] --> N3["@rocketflare/shared"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`, `@rocketflare/plugin-example-feature`, `@rocketflare/plugin-global-search`.

Other manifests here that declare this name include `@echo/cli`, `@echo/evals`, `@echo/web`.

Declared dependencies include `@ag-ui/core`, `@casl/ability`, `@rocketflare/kit-contracts`, `@rocketflare/plugin-example-feature`, `@rocketflare/plugin-global-search`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/cli"] --> N1["@rocketflare/shared"] --> N2["@ag-ui/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/plugin-example-feature](20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/plugin-global-search](21-rocketflare-plugin-global-search.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/plugin-example-feature](../../rocketflare/markdown/20-rocketflare-plugin-example-feature.md) · `dependencies` · `workspace:*`
- [rocketflare-plugins / @rocketflare/plugin-global-search](../../rocketflare-plugins/markdown/06-rocketflare-plugin-global-search.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/cli](03-echo-cli.md) · `dependencies` · `workspace:*`
- [echo / @echo/evals](04-echo-evals.md) · `dependencies` · `workspace:*`
- [echo / @echo/web](05-echo-web.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-agents](06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ai](07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-cli](08-rocketflare-kit-cli.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-core](10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-integrations](13-rocketflare-kit-integrations.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-mcp](14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-platform-cloudflare](15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-sdk](16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-tools](18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [echo / @rocketflare/kit-ui](19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/cli](../../rocketflare/markdown/03-rocketflare-cli.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/evals](../../rocketflare/markdown/04-rocketflare-evals.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-agents](../../rocketflare/markdown/06-rocketflare-kit-agents.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ai](../../rocketflare/markdown/07-rocketflare-kit-ai.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-cli](../../rocketflare/markdown/08-rocketflare-kit-cli.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-core](../../rocketflare/markdown/10-rocketflare-kit-core.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-integrations](../../rocketflare/markdown/13-rocketflare-kit-integrations.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-mcp](../../rocketflare/markdown/14-rocketflare-kit-mcp.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-platform-cloudflare](../../rocketflare/markdown/15-rocketflare-kit-platform-cloudflare.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-sdk](../../rocketflare/markdown/16-rocketflare-kit-sdk.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-tools](../../rocketflare/markdown/18-rocketflare-kit-tools.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-ui](../../rocketflare/markdown/19-rocketflare-kit-ui.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/web](../../rocketflare/markdown/05-rocketflare-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 28 tracked paths outside nested package directories. The index found declarations in 23. The following files have the most matches. Counts include fields and test helpers.

- `packages/shared/src/channels/index.ts` · 30 matches
- `packages/shared/src/notifications/index.ts` · 25 matches
- `packages/shared/src/messages/index.ts` · 25 matches
- `packages/shared/src/messaging/index.ts` · 22 matches

## Read the implementation

Source `echo/packages/shared/src/app.ts:19`

```ts
import type { SharedDomain } from '@rocketflare/kit-contracts/plugins/types'
import { askEchoShared } from './ask-echo/index'
import { joiningShared } from './joining/index'
import { messagingShared } from './messaging/index'
```

Source `echo/packages/shared/src/files/index.ts:18`

```ts
import { z } from 'zod'

/** The upload target, and the `scope` of the kit's `files` rows. */
export const MESSAGE_FILE_TARGET = 'messaging.file'
```

Source `echo/packages/shared/src/app.ts:24`

```ts
export const SHARED_DOMAINS = [
  messagingShared,
  joiningShared,
  askEchoShared,
```

## Verification

Declared script names include `typecheck`, `test`, `build`, `clean`.

**Change impact.** Check the contract in `@echo/cli` when changing `@rocketflare/shared`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Repository review](../spec.md)
