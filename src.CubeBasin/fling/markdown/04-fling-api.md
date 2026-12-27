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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [fling / @fling/doc](08-fling-doc.md) · `dependencies` · `workspace:*`
- [fling / @fling/edge](03-fling-edge.md) · `devDependencies` · `workspace:*`
- [fling / @fling/shared](10-fling-shared.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [fling / @fling/conformance](07-fling-conformance.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-aws](11-fling-platform-aws.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-azure](12-fling-platform-azure.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-cloudflare](13-fling-platform-cloudflare.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-gcp](14-fling-platform-gcp.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-node](15-fling-platform-node.md) · `dependencies` · `workspace:*`
- [fling / @fling/platform-s3](16-fling-platform-s3.md) · `dependencies` · `workspace:*`
- [fling / @nearform/fling](05-nearform-fling.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 213 tracked paths outside nested package directories. The index found declarations in 207. The following files have the most matches. Counts include fields and test helpers.

- `apps/api/src/store/types.ts` · 617 matches
- `apps/api/src/store/records.ts` · 215 matches
- `apps/api/src/servers/site-data/store.ts` · 172 matches
- `apps/api/src/config.ts` · 136 matches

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
