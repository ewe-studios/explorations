# @fling/api

The cloud-agnostic API core: the Hono app, its ports (Table, Blobs, RouteTable), Records (the domain persistence over Table), the data migrations and the dev/test adapters. Platforms (platforms/*) bundle it with their own entry point and adapters. Consumed as TypeScript source.

Source `fling/apps/api/package.json:1`. This page covers `apps/api` at `22f3b9d0bb80`.

## Where the code lives

`apps/api/src/app.ts`, `apps/api/src/auth/cli.ts`, `apps/api/src/mcp/server.ts`, `apps/api/src/routes/api.ts`, `apps/api/src/servers/api.ts`, `apps/api/src/runtime/index.ts`.

Selected declarations and module names in source order include `AppOptions`, `createApp`, `App`, `validateCliRedirectUri`, `cliKeyName`, `SERVER_VERSION`, `describeError`, `createRemoteMcpServer`, `apiRoutes`, `requireServers`, `startAwaiting`, `siteSecrets`, `putSiteSecret`, `deleteSiteSecret`, `siteLogs`, `AdminServerRequestSchema`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["apps/api"] --> N2["package.json"] --> N3["@fling/api"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/doc`, `@fling/shared`.

Other manifests here that declare this name include `@fling/conformance`, `@fling/platform-aws`, `@fling/platform-azure`, `@fling/platform-cloudflare`, `@fling/platform-gcp`, `@fling/platform-node`, `@fling/platform-s3`.

Declared dependencies include `@fling/doc`, `@fling/shared`, `@hono/node-server`, `@modelcontextprotocol/sdk`, `hono`, `jose`, `oauth4webapi`, `ws`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/conformance"] --> N1["@fling/api"] --> N2["@fling/doc"]
```

## Read the implementation

Source `fling/apps/api/src/app.ts:2`

```ts
import {
  INSTANCE_METADATA_MAX_AGE,
  INSTANCE_METADATA_PATH,
  MAX_FILE_BYTES,
```

Source `fling/apps/api/src/auth/cli.ts:7`

```ts
export function validateCliRedirectUri(value: string | undefined): URL | null {
  if (!value) return null
  let url: URL
  try {
```

Source `fling/apps/api/src/mcp/server.ts:9`

```ts
import {
  type AccessLevel,
  accessChangeHint,
  checkFormsConfig,
```

## Verification

Start with `apps/api/tests/access.test.ts`, `apps/api/tests/admin.test.ts`, `apps/api/tests/archive-policy.test.ts`, `apps/api/tests/arrival.test.ts`.

Declared script names include `dev`, `build`, `typecheck`, `test`.

**Change impact.** Check the contract in `@fling/conformance` when changing `@fling/api`. A package test can pass while its caller still expects the earlier interface.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](05-nearform-fling.md)
