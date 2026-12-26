# state-machine-api documentation record

This Rust interface defines the state operations a storage implementation must supply. It separates normal keys from expiration bookkeeping.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/state-machine-api`

Remote `git@github.com:databendlabs/state-machine-api.git`

Revision `c8fa356e111df76ff0d38a392b0a8fde64e9ddcd` · 0.4.1 · Rust

Repository owner `databendlabs` · License record `LICENSE`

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
    02-state-machine-api.md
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
| Publish | [02-state-machine-api.md](markdown/02-state-machine-api.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Verify source names, values and flow before expanding coverage. Publication status tracks generated pages only. The package references sample declarations. Exhaustive private function, failure path and field review remains open. Resume at the pinned source lines. Recheck the related consumer after version changes.
