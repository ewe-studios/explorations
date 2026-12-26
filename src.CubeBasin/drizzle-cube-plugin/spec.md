# drizzle-cube-plugin documentation record

The plugin presents cube operations to an agent. Some calls use ordinary web endpoints. Others can use a remote Model Context Protocol session.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-plugin`

Remote `git@github.com:cliftonc/drizzle-cube-plugin.git`

Revision `bb0a8f857ef8865f28481c7a2a891a62a7d1b1bb` · 3.0.0 · TypeScript, Python, JavaScript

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
    02-drizzle-cube-plugin.md
    03-drizzle-cube-plugin-eval-fixture.md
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
| Publish | [02-drizzle-cube-plugin.md](markdown/02-drizzle-cube-plugin.md) | DONE |
| Publish | [03-drizzle-cube-plugin-eval-fixture.md](markdown/03-drizzle-cube-plugin-eval-fixture.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Verify source names, values and flow before expanding coverage. Publication status tracks generated pages only. The package references sample declarations. Exhaustive private function, failure path and field review remains open. Resume at the pinned source lines. Recheck the related consumer after version changes.
