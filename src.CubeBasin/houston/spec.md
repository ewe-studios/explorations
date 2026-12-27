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

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 5/15 numbered chapters and 1122/20000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 3 package or workspace pages to the pinned tree. It checked 18 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 374 |
| Partial syntax | 1 |
| Pattern matches | 19 |
| Path only | 73 |
| Total | 467 |

The index contains 9130 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
