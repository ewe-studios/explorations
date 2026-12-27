# finius documentation record

Finius tracks coding tool usage and cost. Its Hono service accepts signals through OpenTelemetry Protocol routes.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/finius`

Remote `git@github.com:cliftonc/finius.git`

Revision `37c9a160d215dab3e296b3facce167cc2afe3789` · 0.1.15 · TypeScript, JavaScript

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
    02-cliftonc-finius.md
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
| Publish | [02-cliftonc-finius.md](markdown/02-cliftonc-finius.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 3/10 numbered chapters and 489/10000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 1 package or workspace pages to the pinned tree. It checked 9 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 133 |
| Partial syntax | 0 |
| Pattern matches | 3 |
| Path only | 29 |
| Total | 165 |

The index contains 1405 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
