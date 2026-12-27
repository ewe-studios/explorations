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
    08-delivery.md
    09-read-contract.md
    10-state.md
    11-setup.md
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
| Publish | [08-delivery.md](markdown/08-delivery.md) | DONE |
| Publish | [09-read-contract.md](markdown/09-read-contract.md) | DONE |
| Publish | [10-state.md](markdown/10-state.md) | DONE |
| Publish | [11-setup.md](markdown/11-setup.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 12/10 numbered chapters and 6944/10000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 6 package or workspace pages to the pinned tree. It checked 109 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 121 |
| Partial syntax | 1 |
| Pattern matches | 1 |
| Path only | 51 |
| Total | 174 |

The index contains 1251 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
