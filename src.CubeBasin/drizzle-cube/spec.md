# drizzle-cube documentation record

Drizzle Cube translates business names into database operations. The host supplies tables, cube definitions, a database adapter and a function that resolves access for each caller.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube`

Remote `git@github.com:cliftonc/drizzle-cube.git`

Revision `66e9366bb507f947248874c7c01c64f174390c67` · 0.19.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `LICENSE`

## Reader outcomes

1. Identify the code that owns a result.
2. Trace its dependencies and distinguish local code from proposed integration.
3. Select a check before using that result in a product.

## Publication tree

```text
exploration.md
spec.md
markdown/
    00-overview.md
    01-architecture.md
    02-drizzle-cube.md
    03-consumer-server-express.md
    04-consumer-server-only.md
    05-consumer-vite-full-peers.md
    06-consumer-vite-minimal.md
    07-consumer-vite-react18.md
    08-consumer-vite-runtime.md
    09-consumer-webpack-full-peers.md
    10-consumer-webpack-minimal.md
    README.md
html/
    index.html
    styles.css
    One HTML page per Markdown file
```

## Publication status

| Stage | Document | Status |
|---|---|---|
| Publish | [00-overview.md](markdown/00-overview.md) | DONE |
| Publish | [01-architecture.md](markdown/01-architecture.md) | DONE |
| Publish | [02-drizzle-cube.md](markdown/02-drizzle-cube.md) | DONE |
| Publish | [03-consumer-server-express.md](markdown/03-consumer-server-express.md) | DONE |
| Publish | [04-consumer-server-only.md](markdown/04-consumer-server-only.md) | DONE |
| Publish | [05-consumer-vite-full-peers.md](markdown/05-consumer-vite-full-peers.md) | DONE |
| Publish | [06-consumer-vite-minimal.md](markdown/06-consumer-vite-minimal.md) | DONE |
| Publish | [07-consumer-vite-react18.md](markdown/07-consumer-vite-react18.md) | DONE |
| Publish | [08-consumer-vite-runtime.md](markdown/08-consumer-vite-runtime.md) | DONE |
| Publish | [09-consumer-webpack-full-peers.md](markdown/09-consumer-webpack-full-peers.md) | DONE |
| Publish | [10-consumer-webpack-minimal.md](markdown/10-consumer-webpack-minimal.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Verify source names, values and flow before expanding coverage. Publication status tracks generated pages only. The package references sample declarations. Exhaustive private function, failure path and field review remains open. Resume at the pinned source lines. Recheck the related consumer after version changes.
