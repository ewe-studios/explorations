# houston documentation record

Houston analyzes logs, spans and metrics. Its telemetry model is useful when a product owner wants to explain a change in conversion with a change in service behavior.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/houston`

Remote `git@github.com:rocketflare-dev/houston.git`

Revision `15edbd4545ab7ad3f9c4215a9680ffbe45776726` · 0.1.0 · TypeScript, JavaScript

Repository owner `rocketflare-dev` · License record `LICENSE`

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
    02-houston.md
    03-rocketflare-houston.md
    04-rocketflare-houston-otel.md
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
| Publish | [02-houston.md](markdown/02-houston.md) | DONE |
| Publish | [03-rocketflare-houston.md](markdown/03-rocketflare-houston.md) | DONE |
| Publish | [04-rocketflare-houston-otel.md](markdown/04-rocketflare-houston-otel.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Verify source names, values and flow before expanding coverage. Publication status tracks generated pages only. The package references sample declarations. Exhaustive private function, failure path and field review remains open. Resume at the pinned source lines. Recheck the related consumer after version changes.
