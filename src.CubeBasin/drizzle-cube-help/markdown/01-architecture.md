# drizzle-cube-help source map

The help repository publishes documentation and examples. Its Worker resolves page addresses. It does not compile a measure.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-help`

Remote `git@github.com:cliftonc/drizzle-cube-help.git`

Revision `ca6a46a77177ef87f78f9b80a963dc14fc2f9bc9` · 0.0.1 · JavaScript, TypeScript

Repository owner `cliftonc` · License record `No top-level license located`

## Package boundaries

- [drizzle-cube-help-site-starlight](02-drizzle-cube-help-site-starlight.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 1628 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-cube-help"] --> N1["package.json"] --> N2["drizzle-cube-help-site-starlight"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `public/` | 1505 |
| `src/` | 91 |
| `.lastlight/` | 14 |
| `.vscode/` | 2 |
| `scripts/` | 2 |

## Verification targets

Test paths include `src/data/chartDemoRegistry.test.ts`, `src/lib/llms.test.ts`, `src/worker.test.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/worker.ts:10"]
    N0 --> N2["src/worker.ts:16"]
    N0 --> N3["src/worker.ts:24"]
```

## Entry points

Source `drizzle-cube-help/src/worker.ts:10`

```ts
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);
```

Source `drizzle-cube-help/src/worker.ts:16`

```ts
      if (url.pathname.includes('.') || url.pathname === '/') {
        const assetResponse = await env.ASSETS.fetch(request.url);
        if (assetResponse.status < 400) {
```

Source `drizzle-cube-help/src/worker.ts:24`

```ts
      if (!url.pathname.includes('.') && url.pathname !== '/') {
        const indexPath = url.pathname.endsWith('/')
          ? `${url.pathname}index.html`
```

## Continue

[First package](02-drizzle-cube-help-site-starlight.md) · [All repositories](../../README.md) · [drizzle-cube](../../drizzle-cube/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
