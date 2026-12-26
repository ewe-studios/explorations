# mailflare documentation record

Mailflare handles inbound mail, outgoing queues and webhook retries. These paths have different business meanings.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/mailflare`

Remote `git@github.com:coworkinc/mailflare.git`

Revision `6bd59fee315775aa9ff8c59474d6c45e390f45d8` · 0.6.5 · TypeScript, JavaScript, Python

Repository owner `coworkinc` · License record `LICENSE`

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
    02-mailflare.md
    03-mailflare-email-relay.md
    04-mailflare-plugin-sdk.md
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
| Publish | [02-mailflare.md](markdown/02-mailflare.md) | DONE |
| Publish | [03-mailflare-email-relay.md](markdown/03-mailflare-email-relay.md) | DONE |
| Publish | [04-mailflare-plugin-sdk.md](markdown/04-mailflare-plugin-sdk.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Verify source names, values and flow before expanding coverage. Publication status tracks generated pages only. The package references sample declarations. Exhaustive private function, failure path and field review remains open. Resume at the pinned source lines. Recheck the related consumer after version changes.
