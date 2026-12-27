# @rocketflare/kit-cli

Supplies web client and streaming support for command-line consumers.

Source `echo/packages/kit-cli/package.json:1`. This page covers `packages/kit-cli` at `68a5dd9c3f3d`.

## Where the code lives

`packages/kit-cli/src/api.ts`, `packages/kit-cli/src/auth.ts`, `packages/kit-cli/src/config.ts`, `packages/kit-cli/src/errors.ts`, `packages/kit-cli/src/logger.ts`, `packages/kit-cli/src/output.ts`.

Selected declarations and module names in source order include `FetchLike`, `ApiClientOptions`, `QueryValue`, `STREAM_TIMEOUT_MS`, `HttpMethod`, `RequestOptions`, `ApiResponse`, `CliApiError`, `exitCodeForStatus`, `ApiClient`, `UploadFile`, `UploadOptions`, `buildUrl`, `createApiClient`.


```mermaid
flowchart TD
    N0["echo source tree"] --> N1["packages/kit-cli"] --> N2["package.json"] --> N3["@rocketflare/kit-cli"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`.

Other manifests here that declare this name include `@echo/cli`, `@rocketflare/kit-examples`, `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-contracts`, `chalk`, `commander`, `open`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@echo/cli"] --> N1["@rocketflare/kit-cli"] --> N2["@rocketflare/kit-contracts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [echo / @rocketflare/kit-contracts](09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/shared](22-rocketflare-shared.md) · `devDependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-contracts](../../rocketflare/markdown/09-rocketflare-kit-contracts.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/shared](../../rocketflare/markdown/21-rocketflare-shared.md) · `devDependencies` · `workspace:*`

### Manifests that reference this package

- [echo / @echo/cli](03-echo-cli.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-examples](12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [echo / @rocketflare/kit-testkit](17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/cli](../../rocketflare/markdown/03-rocketflare-cli.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-examples](../../rocketflare/markdown/12-rocketflare-kit-examples.md) · `dependencies` · `workspace:*`
- [rocketflare / @rocketflare/kit-testkit](../../rocketflare/markdown/17-rocketflare-kit-testkit.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 54 tracked paths outside nested package directories. The index found declarations in 49. The following files have the most matches. Counts include fields and test helpers.

- `packages/kit-cli/src/api.ts` · 51 matches
- `packages/kit-cli/src/auth.ts` · 41 matches
- `packages/kit-cli/src/config.ts` · 32 matches
- `packages/kit-cli/src/commands/agents.ts` · 29 matches

## Read the implementation

Source `echo/packages/kit-cli/src/api.ts:7`

```ts
import { apiErrorSchema } from '@rocketflare/kit-contracts/errors'
import { pathOf } from '@rocketflare/kit-contracts/routes/contract'
import { confirmUploadRoute, createUploadRoute } from '@rocketflare/kit-contracts/routes/uploads'
import type { z } from 'zod'
```

Source `echo/packages/kit-cli/src/api.ts:11`

```ts
import { CliError, EXIT_ERROR, EXIT_FORBIDDEN, EXIT_NOT_LOGGED_IN } from './errors'

export type FetchLike = (input: string, init?: RequestInit) => Promise<Response>
```

Source `echo/packages/kit-cli/src/api.ts:15`

```ts
export interface ApiClientOptions {
  /** The app's command (`CliNames.bin`): the User-Agent and the sign-in hint name it. */
  bin: string
  /**
```

## Verification

Start with `packages/kit-cli/tests/cli/agents-audit.test.ts`, `packages/kit-cli/tests/cli/agents.test.ts`, `packages/kit-cli/tests/cli/api.test.ts`, `packages/kit-cli/tests/cli/commands.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@echo/cli` when changing `@rocketflare/kit-cli`. A package test can pass while its caller still expects the earlier interface.

## Continue

[echo](00-overview.md) · [Local index](README.md) · [Next chapter](09-rocketflare-kit-contracts.md)
