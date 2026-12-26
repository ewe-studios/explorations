---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/launch-kit
repository: git@github.com:rocketflare-dev/launch-kit.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# launch-kit — Check readiness before instrumentation

Launch Kit is a small application that implements the Launch host contract. It provides a useful place to distinguish process health from dependency health.

[All repositories](../README.md) · [rocketflare-launch](../rocketflare-launch/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The health route can return a release without a database. The readiness route checks the database. Sign-in and callback addresses form another part of the contract. Preserve these paths when adding analytics routes.

```mermaid
flowchart TD
    N0["Launch host"] --> N1["Health route"] --> N2["Release status"]
```

## What to check in a product

**Key insight.** Test a healthy process with an unavailable database. Add a separate freshness check for the event pipeline. A delayed analytics sink should mark reports stale without making a usable product fail its process probe.

```mermaid
flowchart TD
    N0["Ready route"] --> N1["Database check"] --> N2["Readiness"]
```

## Source evidence

Source `launch-kit/apps/web/src/app.ts:5`

```ts
 *
 *   GET /api/health   liveness: 200 with the release version, no database (`health.live`)
 *   GET /api/ready    readiness: 200 only when `SELECT 1` answers (`health.ready`)
 *   GET /auth/login   OIDC sign-in (`launchProvides.oidc`); `AUTH_OIDC_ONLY=true` makes it the only way
 *   GET /auth/callback  where sign-in returns (`launchProvides.oidc.callbackPath`, `auth/paths.ts`)
 *
```

Source `launch-kit/apps/web/src/app.ts:17`

```ts
import { z } from 'zod'
import { authorizationUrl, completeSignIn, randomToken } from './auth/oidc'
import { OIDC_CALLBACK_PATH } from './auth/paths'
import {
  endSession,
  readSession,
```

Source `launch-kit/apps/web/src/app.ts:55`

```ts

const noteInput = z.object({ body: z.string().trim().min(1).max(2000) })

export function createApp(
  deps: AppDeps = { openDatabase: env => openDatabase(env) }
): Hono<AppEnv> {
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/launch-kit`

Remote `git@github.com:rocketflare-dev/launch-kit.git`

Revision `36524010d22566610a17f970d313c89f2a5a7d4c` · 0.1.4 · JavaScript, TypeScript

Repository owner `rocketflare-dev` · License record `LICENSE`
