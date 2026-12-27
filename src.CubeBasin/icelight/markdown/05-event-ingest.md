# event-ingest

Accepts individual and batch events. It waits for the Pipeline binding and returns a count. It has no read-after-write check.

Source `icelight/workers/event-ingest/package.json:1`. This page covers `workers/event-ingest` at `901cfdc5e6c8`.

## Trace the middleware order

Browser origin handling precedes the optional request limiter. The limiter uses the connecting address and falls back to unknown. A rejected write receives a retry hint. The body limit precedes authentication. Authentication precedes the health and ingest handlers.

Source `icelight/workers/event-ingest/src/handler.ts:58`

```ts
  app.use("*", async (c, next) => {
    if (c.env.RATE_LIMITER && c.req.method === "POST") {
      const key = c.req.header("CF-Connecting-IP") ?? "unknown";
      const { success } = await c.env.RATE_LIMITER.limit({ key });
      if (!success) {
        c.header("Retry-After", "60");
```

When authentication is enabled and the deployment has no token, the middleware returns a server error. When a caller omits the token, it returns an authentication error. A Basic credential contributes only its username. Treat the key as a sender credential. Never derive the customer identity from an unverified property.

Source `icelight/workers/event-ingest/src/auth.ts:57`

```ts

    if (!config.token) {
      return c.json(
        { success: false, message: 'Authentication is enabled but no token is configured' },
        500
      );
```

An accepted send returns the length of the flattened array. It does not return a snapshot identifier. Keep a separate visibility probe for the reporting system.

[Worked example](../../markdown/02-events.md)

## Where the code lives

`workers/event-ingest/src/index.ts`, `workers/event-ingest/src/auth.ts`, `workers/event-ingest/src/batch.ts`, `workers/event-ingest/src/handler.ts`.

Selected declarations and module names in source order include `AuthConfig`, `extractToken`, `authMiddleware`, `BatchResult`, `processSingleEvent`, `processBatch`, `EndpointType`, `getEndpointType`, `PipelineBinding`, `IngestEnv`, `IngestResponse`, `createIngestApp`.


```mermaid
flowchart TD
    N0["icelight source tree"] --> N1["workers/event-ingest"] --> N2["package.json"] --> N3["event-ingest"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@icelight/core`.

Declared dependencies include `@icelight/core`, `hono`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["event-ingest"] --> N1["@icelight/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [icelight / @icelight/core](03-icelight-core.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 8 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `workers/event-ingest/src/handler.ts` · 19 matches
- `workers/event-ingest/src/batch.ts` · 8 matches
- `workers/event-ingest/src/auth.ts` · 5 matches

## Read the implementation

Source `icelight/workers/event-ingest/src/index.ts:1`

```ts
import { createIngestApp } from './handler.js';

export default createIngestApp();
```

Source `icelight/workers/event-ingest/src/auth.ts:1`

```ts
import { createMiddleware } from 'hono/factory';
import type { Context, MiddlewareHandler } from 'hono';

export interface AuthConfig {
```

Source `icelight/workers/event-ingest/src/batch.ts:1`

```ts
import {
  type AnalyticsEvent,
  type AnalyticsBatch,
  type FlattenedEvent,
```

## Verification

Declared script names include `dev`, `deploy`, `typecheck`.

**Integration check.** Resolve `@icelight/core` in the environment that builds `event-ingest`. Record the version before comparing results across deployments.

## Continue

[icelight](00-overview.md) · [Local index](README.md) · [Next chapter](06-query-api.md)
