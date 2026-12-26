---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-help
repository: git@github.com:cliftonc/drizzle-cube-help.git
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, TypeScript
---
# drizzle-cube-help — Serve the documentation site

The help repository publishes documentation and examples. Its Worker resolves page addresses. It does not compile a measure.

[All repositories](../README.md) · [drizzle-cube](../drizzle-cube/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The asset binding handles files and the site root directly. For a clean page path the Worker constructs a directory index address. It preserves the request when constructing the index request. This permits direct links to nested guides.

```mermaid
flowchart TD
    N0["Reader"] --> N1["Worker"] --> N2["Static asset"]
```

## What to check in a product

**Key insight.** Test the same article with and without a trailing slash. Then compare an example with the metadata of the running server. A published example can target a newer client than the installed Worker.

```mermaid
flowchart TD
    N0["Extensionless path"] --> N1["Directory index"] --> N2["Asset fetch"]
```

## Source evidence

Source `drizzle-cube-help/src/worker.ts:10`

```ts
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);

    // Handle routing for static site
    try {
      // Try to fetch the asset first (for files with extensions)
```

Source `drizzle-cube-help/src/worker.ts:16`

```ts
      if (url.pathname.includes('.') || url.pathname === '/') {
        const assetResponse = await env.ASSETS.fetch(request.url);
        if (assetResponse.status < 400) {
          return assetResponse;
        }
      }
```

Source `drizzle-cube-help/src/worker.ts:24`

```ts
      if (!url.pathname.includes('.') && url.pathname !== '/') {
        const indexPath = url.pathname.endsWith('/')
          ? `${url.pathname}index.html`
          : `${url.pathname}/index.html`;
        const indexRequest = new Request(new URL(indexPath, request.url).toString(), request);
        const indexResponse = await env.ASSETS.fetch(indexRequest);
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-help`

Remote `git@github.com:cliftonc/drizzle-cube-help.git`

Revision `ca6a46a77177ef87f78f9b80a963dc14fc2f9bc9` · 0.0.1 · JavaScript, TypeScript

Repository owner `cliftonc` · License record `No top-level license located`
