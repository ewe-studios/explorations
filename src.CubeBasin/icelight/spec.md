# icelight documentation record

Icelight writes behavioral events and reads them through a separate Worker. The read side also stores dashboard definitions in D1. Those records describe charts. They do not contain the event history.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/icelight`

Remote `git@github.com:cliftonc/icelight.git`

Revision `901cfdc5e6c84cc66a88d6f0ddc6a33bd3e4488a` · 0.1.0 · TypeScript, JavaScript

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
    02-icelight.md
    03-icelight-core.md
    04-icelight-sql-guard.md
    05-event-ingest.md
    06-query-api.md
    07-query-api-ui.md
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
| Publish | [02-icelight.md](markdown/02-icelight.md) | DONE |
| Publish | [03-icelight-core.md](markdown/03-icelight-core.md) | DONE |
| Publish | [04-icelight-sql-guard.md](markdown/04-icelight-sql-guard.md) | DONE |
| Publish | [05-event-ingest.md](markdown/05-event-ingest.md) | DONE |
| Publish | [06-query-api.md](markdown/06-query-api.md) | DONE |
| Publish | [07-query-api-ui.md](markdown/07-query-api-ui.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Verify source names, values and flow before expanding coverage. Publication status tracks generated pages only. The package references sample declarations. Exhaustive private function, failure path and field review remains open. Resume at the pinned source lines. Recheck the related consumer after version changes.
