# @rocketflare/kit-cli

Supplies web client and streaming support for command-line consumers.

Source `rocketflare/packages/kit-cli/package.json:1`. This page covers `packages/kit-cli` at `9d7205085f79`.

## Where the code lives

`packages/kit-cli/src/api.ts`, `packages/kit-cli/src/auth.ts`, `packages/kit-cli/src/config.ts`, `packages/kit-cli/src/errors.ts`, `packages/kit-cli/src/logger.ts`, `packages/kit-cli/src/output.ts`.

Selected declarations and module names in source order include `FetchLike`, `ApiClientOptions`, `QueryValue`, `STREAM_TIMEOUT_MS`, `HttpMethod`, `RequestOptions`, `ApiResponse`, `CliApiError`, `exitCodeForStatus`, `ApiClient`, `UploadFile`, `UploadOptions`, `buildUrl`, `createApiClient`.


```mermaid
flowchart TD
    N0["rocketflare source tree"] --> N1["packages/kit-cli"] --> N2["package.json"] --> N3["@rocketflare/kit-cli"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@rocketflare/kit-contracts`.

Other manifests here that declare this name include `@rocketflare/cli`, `@rocketflare/kit-examples`, `@rocketflare/kit-testkit`.

Declared dependencies include `@rocketflare/kit-contracts`, `chalk`, `commander`, `open`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@rocketflare/cli"] --> N1["@rocketflare/kit-cli"] --> N2["@rocketflare/kit-contracts"]
```

## Read the implementation

Source `rocketflare/packages/kit-cli/src/api.ts:7`

```ts
import { apiErrorSchema } from '@rocketflare/kit-contracts/errors'
import { pathOf } from '@rocketflare/kit-contracts/routes/contract'
import { confirmUploadRoute, createUploadRoute } from '@rocketflare/kit-contracts/routes/uploads'
import type { z } from 'zod'
```

Source `rocketflare/packages/kit-cli/src/api.ts:11`

```ts
import { CliError, EXIT_ERROR, EXIT_FORBIDDEN, EXIT_NOT_LOGGED_IN } from './errors'

export type FetchLike = (input: string, init?: RequestInit) => Promise<Response>
```

Source `rocketflare/packages/kit-cli/src/api.ts:15`

```ts
export interface ApiClientOptions {
  /** The app's command (`CliNames.bin`): the User-Agent and the sign-in hint name it. */
  bin: string
  /**
```

## Verification

Start with `packages/kit-cli/tests/cli/agents-audit.test.ts`, `packages/kit-cli/tests/cli/agents.test.ts`, `packages/kit-cli/tests/cli/api.test.ts`, `packages/kit-cli/tests/cli/commands.test.ts`.

Declared script names include `typecheck`.

**Change impact.** Check the contract in `@rocketflare/cli` when changing `@rocketflare/kit-cli`. A package test can pass while its caller still expects the earlier interface.

## Continue

[rocketflare](00-overview.md) · [Local index](README.md) · [Next chapter](09-rocketflare-kit-contracts.md)
