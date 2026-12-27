# rocketflare-plugins documentation record

The analytics plugin contributes a service, dashboard contracts and cube tools to a host. Its service is a model for connecting application permissions to the query compiler.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/rocketflare-plugins`

Remote `git@github.com:rocketflare-dev/rocketflare-plugins.git`

Revision `032711337618e1d01de8c87596da21b432dbc959` · use revision for version · TypeScript, JavaScript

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
    02-rocketflare-plugins.md
    03-rocketflare-plugin-analytics.md
    04-rocketflare-plugin-connectors.md
    05-rocketflare-plugin-freeagent.md
    06-rocketflare-plugin-global-search.md
    07-rocketflare-plugin-guide.md
    08-rocketflare-plugin-inbox.md
    09-rocketflare-plugin-issue-reports.md
    10-rocketflare-plugin-m365.md
    11-rocketflare-plugin-web-knowledge.md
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
| Publish | [02-rocketflare-plugins.md](markdown/02-rocketflare-plugins.md) | DONE |
| Publish | [03-rocketflare-plugin-analytics.md](markdown/03-rocketflare-plugin-analytics.md) | DONE |
| Publish | [04-rocketflare-plugin-connectors.md](markdown/04-rocketflare-plugin-connectors.md) | DONE |
| Publish | [05-rocketflare-plugin-freeagent.md](markdown/05-rocketflare-plugin-freeagent.md) | DONE |
| Publish | [06-rocketflare-plugin-global-search.md](markdown/06-rocketflare-plugin-global-search.md) | DONE |
| Publish | [07-rocketflare-plugin-guide.md](markdown/07-rocketflare-plugin-guide.md) | DONE |
| Publish | [08-rocketflare-plugin-inbox.md](markdown/08-rocketflare-plugin-inbox.md) | DONE |
| Publish | [09-rocketflare-plugin-issue-reports.md](markdown/09-rocketflare-plugin-issue-reports.md) | DONE |
| Publish | [10-rocketflare-plugin-m365.md](markdown/10-rocketflare-plugin-m365.md) | DONE |
| Publish | [11-rocketflare-plugin-web-knowledge.md](markdown/11-rocketflare-plugin-web-knowledge.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 12/15 numbered chapters and 3174/20000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 10 package or workspace pages to the pinned tree. It checked 41 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 382 |
| Partial syntax | 1 |
| Pattern matches | 1 |
| Path only | 294 |
| Total | 678 |

The index contains 3081 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
