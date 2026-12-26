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

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](02-echo.md)
