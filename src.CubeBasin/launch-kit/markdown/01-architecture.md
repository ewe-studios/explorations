# launch-kit source map

Launch Kit is a small application that implements the Launch host contract. It provides a useful place to distinguish process health from dependency health.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/launch-kit`

Remote `git@github.com:rocketflare-dev/launch-kit.git`

Revision `36524010d22566610a17f970d313c89f2a5a7d4c` · 0.1.4 · JavaScript, TypeScript

Repository owner `rocketflare-dev` · License record `LICENSE`

## Package boundaries

- [launch-kit](02-launch-kit.md) — `package.json`
- [@launch-kit/web](03-launch-kit-web.md) — `apps/web/package.json`

The inventory uses tracked files at the recorded revision. It counts 91 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["launch-kit"] --> N1["package.json"] --> N2["launch-kit"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `scripts/` | 33 |
| `apps/` | 31 |
| `docs/` | 6 |
| `.github/` | 3 |
| `.claude/` | 2 |

## Verification targets

Test paths include `apps/web/tests/global-setup.ts`, `apps/web/tests/health.test.ts`, `apps/web/tests/helpers.ts`, `apps/web/tests/notes.test.ts`, `apps/web/tests/oidc.test.ts`, `docker-compose.test.yml`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["apps/web/src/app.ts:5"]
    N0 --> N2["apps/web/src/app.ts:17"]
    N0 --> N3["apps/web/src/app.ts:55"]
```

## Entry points

Source `launch-kit/apps/web/src/app.ts:5`

```ts
 *
 *   GET /api/health   liveness: 200 with the release version, no database (`health.live`)
 *   GET /api/ready    readiness: 200 only when `SELECT 1` answers (`health.ready`)
```

Source `launch-kit/apps/web/src/app.ts:17`

```ts
import { z } from 'zod'
import { authorizationUrl, completeSignIn, randomToken } from './auth/oidc'
import { OIDC_CALLBACK_PATH } from './auth/paths'
```

Source `launch-kit/apps/web/src/app.ts:55`

```ts

const noteInput = z.object({ body: z.string().trim().min(1).max(2000) })
```

## Continue

[First package](02-launch-kit.md) · [All repositories](../../README.md) · [rocketflare-launch](../../rocketflare-launch/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
