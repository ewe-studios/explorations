# fling documentation record

Fling publishes sites and collects view signals. The application separates a site observation from a public metadata read.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/fling`

Remote `git@github.com:nearform/fling.git`

Revision `22f3b9d0bb8045519b751820a6e54cabf2a1ddf5` · 0.29.0 · TypeScript, JavaScript

Repository owner `nearform` · License record `LICENSE`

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
    02-fling.md
    03-fling-edge.md
    04-fling-api.md
    05-nearform-fling.md
    06-fling-web.md
    07-fling-conformance.md
    08-fling-doc.md
    09-fling-e2e.md
    10-fling-shared.md
    11-fling-platform-aws.md
    12-fling-platform-azure.md
    13-fling-platform-cloudflare.md
    14-fling-platform-gcp.md
    15-fling-platform-node.md
    16-fling-platform-s3.md
    17-llm-proxy.md
    18-photo-board.md
    19-private-data.md
    20-workshop-quote.md
    21-fling-gcp-server.md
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
| Publish | [02-fling.md](markdown/02-fling.md) | DONE |
| Publish | [03-fling-edge.md](markdown/03-fling-edge.md) | DONE |
| Publish | [04-fling-api.md](markdown/04-fling-api.md) | DONE |
| Publish | [05-nearform-fling.md](markdown/05-nearform-fling.md) | DONE |
| Publish | [06-fling-web.md](markdown/06-fling-web.md) | DONE |
| Publish | [07-fling-conformance.md](markdown/07-fling-conformance.md) | DONE |
| Publish | [08-fling-doc.md](markdown/08-fling-doc.md) | DONE |
| Publish | [09-fling-e2e.md](markdown/09-fling-e2e.md) | DONE |
| Publish | [10-fling-shared.md](markdown/10-fling-shared.md) | DONE |
| Publish | [11-fling-platform-aws.md](markdown/11-fling-platform-aws.md) | DONE |
| Publish | [12-fling-platform-azure.md](markdown/12-fling-platform-azure.md) | DONE |
| Publish | [13-fling-platform-cloudflare.md](markdown/13-fling-platform-cloudflare.md) | DONE |
| Publish | [14-fling-platform-gcp.md](markdown/14-fling-platform-gcp.md) | DONE |
| Publish | [15-fling-platform-node.md](markdown/15-fling-platform-node.md) | DONE |
| Publish | [16-fling-platform-s3.md](markdown/16-fling-platform-s3.md) | DONE |
| Publish | [17-llm-proxy.md](markdown/17-llm-proxy.md) | DONE |
| Publish | [18-photo-board.md](markdown/18-photo-board.md) | DONE |
| Publish | [19-private-data.md](markdown/19-private-data.md) | DONE |
| Publish | [20-workshop-quote.md](markdown/20-workshop-quote.md) | DONE |
| Publish | [21-fling-gcp-server.md](markdown/21-fling-gcp-server.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 22/20 numbered chapters and 5479/30000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 20 package or workspace pages to the pinned tree. It checked 66 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 775 |
| Partial syntax | 0 |
| Pattern matches | 4 |
| Path only | 261 |
| Total | 1040 |

The index contains 11167 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
