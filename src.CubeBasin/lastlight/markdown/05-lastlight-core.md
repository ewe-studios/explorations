# lastlight-core

GitHub repository maintenance agent — Agent SDK harness

Source `lastlight/apps/server/package.json:1`. This page covers `apps/server` at `d3fc2143434c`.

## Where the code lives

`apps/server/src/index.ts`, `apps/server/src/server.ts`, `apps/server/src/admin/index.ts`, `apps/server/src/notify/index.ts`, `apps/server/src/sandbox/index.ts`, `apps/server/src/telemetry/index.ts`.

Selected declarations and module names in source order include `HARNESS_OWNED_VARS`, `StartServerOptions`, `ServerHandle`, `startServer`, `ADMIN_SECURITY_HEADERS`, `PUBLIC_ARTIFACT_MAX_BYTES`, `PUBLIC_ARTIFACT_MAX_CONCURRENT`, `PUBLIC_ARTIFACT_STREAM_DEADLINE_MS`, `mountAdmin`, `cleanupOrphanedSandboxes`, `sandboxAvailable`, `repoCacheFor`, `pkgCacheFor`, `setupTaskWorktree`, `createTaskSandbox`, `WorkspaceBusyError`.


```mermaid
flowchart TD
    N0["lastlight source tree"] --> N1["apps/server"] --> N2["package.json"] --> N3["lastlight-core"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `agentic-pi`, `lastlight-shared`, `lastlight-workflow-engine`.

Other manifests here that declare this name include `lastlight-evals`.

Declared dependencies include `@aws-sdk/client-s3`, `@aws-sdk/lib-storage`, `@earendil-works/pi-ai`, `@earendil-works/pi-mcp`, `@hono/node-server`, `@kubernetes/client-node`, `@libsql/client`, `@neondatabase/serverless`, `@octokit/auth-app`, `@opentelemetry/api`, `@opentelemetry/exporter-logs-otlp-http`, `@opentelemetry/exporter-metrics-otlp-http`, `@opentelemetry/exporter-metrics-otlp-proto`, `@opentelemetry/exporter-trace-otlp-http`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lastlight-evals"] --> N1["lastlight-core"] --> N2["@aws-sdk/client-s3"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [lastlight / agentic-pi](07-agentic-pi.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-shared](10-lastlight-shared.md) · `dependencies` · `workspace:*`
- [lastlight / lastlight-workflow-engine](11-lastlight-workflow-engine.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [lastlight / @lastlight/evals-dashboard](12-lastlight-evals-dashboard.md) · `devDependencies` · `workspace:*`
- [lastlight / lastlight-evals](04-lastlight-evals.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 1173 tracked paths outside nested package directories. The index found declarations in 789. The following files have the most matches. Counts include fields and test helpers.

- `apps/server/src/engine/github/github.ts` · 286 matches
- `apps/server/src/config/config.ts` · 275 matches
- `apps/server/src/sandbox/sandbox.ts` · 169 matches
- `apps/server/src/workflows/handlers/survey-units.ts` · 163 matches

## Read the implementation

Source `lastlight/apps/server/src/index.ts:6`

```ts
import { startServer } from "./server.js";
import { logger } from "./logging/logger.js";

startServer()
```

Source `lastlight/apps/server/src/server.ts:1`

```ts
import { existsSync, mkdirSync, readFileSync } from "fs";
import { resolve } from "path";
import { randomUUID } from "crypto";
import { Hono } from "hono";
```

Source `lastlight/apps/server/src/server.ts:5`

```ts
import { serve } from "@hono/node-server";
import {
  loadConfig,
  resolveModel,
```

## Verification

Start with `apps/server/deploy/aws/terraform/modules/lastlight-ec2/tests/module.tftest.hcl`, `apps/server/tests/admin/activity-read.test.ts`, `apps/server/tests/admin/activity-write.test.ts`, `apps/server/tests/admin/admin-secret.test.ts`.

Declared script names include `test`, `test:e2e`, `typecheck:test`, `build`, `build:dashboard`, `build:all`, `start`, `dev`, `dev:server`, `dev:dashboard`, `dev:postgres`, `dev:db:up`.

**Change impact.** Check the contract in `lastlight-evals` when changing `lastlight-core`. A package test can pass while its caller still expects the earlier interface.

## Continue

[lastlight](00-overview.md) · [Local index](README.md) · [Next chapter](06-lastlight-www.md)
