# fling source map

Fling publishes sites and collects view signals. The application separates a site observation from a public metadata read.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/fling`

Remote `git@github.com:nearform/fling.git`

Revision `22f3b9d0bb8045519b751820a6e54cabf2a1ddf5` · 0.29.0 · TypeScript, JavaScript

Repository owner `nearform` · License record `LICENSE`

## Package boundaries

- [fling](02-fling.md) — `package.json`
- [@fling/edge](03-fling-edge.md) — `edge/package.json`
- [@fling/api](04-fling-api.md) — `apps/api/package.json`
- [@nearform/fling](05-nearform-fling.md) — `apps/cli/package.json`
- [@fling/web](06-fling-web.md) — `apps/web/package.json`
- [@fling/conformance](07-fling-conformance.md) — `packages/conformance/package.json`
- [@fling/doc](08-fling-doc.md) — `packages/doc/package.json`
- [@fling/e2e](09-fling-e2e.md) — `packages/e2e/package.json`
- [@fling/shared](10-fling-shared.md) — `packages/shared/package.json`
- [@fling/platform-aws](11-fling-platform-aws.md) — `platforms/aws/package.json`
- [@fling/platform-azure](12-fling-platform-azure.md) — `platforms/azure/package.json`
- [@fling/platform-cloudflare](13-fling-platform-cloudflare.md) — `platforms/cloudflare/package.json`
- [@fling/platform-gcp](14-fling-platform-gcp.md) — `platforms/gcp/package.json`
- [@fling/platform-node](15-fling-platform-node.md) — `platforms/node/package.json`
- [@fling/platform-s3](16-fling-platform-s3.md) — `platforms/s3/package.json`
- [llm-proxy](17-llm-proxy.md) — `examples/site-servers/llm-proxy/package.json`
- [photo-board](18-photo-board.md) — `examples/site-servers/photo-board/package.json`
- [private-data](19-private-data.md) — `examples/site-servers/private-data/package.json`
- [workshop-quote](20-workshop-quote.md) — `examples/site-servers/workshop-quote/package.json`
- [fling-gcp-server](21-fling-gcp-server.md) — `platforms/gcp/server/package.json`

The inventory uses tracked files at the recorded revision. It counts 1040 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["fling"] --> N1["package.json"] --> N2["fling"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `apps/` | 548 |
| `platforms/` | 243 |
| `packages/` | 143 |
| `examples/` | 34 |
| `docs/` | 17 |
| `edge/` | 14 |
| `.claude/` | 8 |
| `scripts/` | 8 |
| `.github/` | 7 |
| `plugin/` | 3 |
| `.claude-plugin/` | 1 |
| `why/` | 1 |

## Verification targets

Test paths include `apps/api/tests/access.test.ts`, `apps/api/tests/admin.test.ts`, `apps/api/tests/archive-policy.test.ts`, `apps/api/tests/arrival.test.ts`, `apps/api/tests/audience.test.ts`, `apps/api/tests/auth.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["apps/api/src/app.ts:46"]
    N0 --> N2["apps/api/src/app.ts:65"]
    N0 --> N3["apps/api/src/app.ts:76"]
```

## Entry points

Source `fling/apps/api/src/app.ts:46`

```ts
export function createApp(deps: Deps, opts: AppOptions = {}) {
  const app = new Hono<AppEnv>()
  app.onError(errorHandler)
```

Source `fling/apps/api/src/app.ts:65`

```ts
    app.post(SITE_SEEN_PATH, async c => {
      const siteId = (c.req.header(SERVER_SITE_HEADER) ?? '').split('/')[0]
      if (siteId) {
```

Source `fling/apps/api/src/app.ts:76`

```ts
  app.get(INSTANCE_METADATA_PATH, c => {
    c.header('Cache-Control', `public, max-age=${INSTANCE_METADATA_MAX_AGE}`)
    c.header('Access-Control-Allow-Origin', '*')
```

## Continue

[First package](02-fling.md) · [All repositories](../../README.md) · [icelight](../../icelight/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
