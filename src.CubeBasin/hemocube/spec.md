# hemocube documentation record

Hemocube implements a separate semantic model in Blood. It offers a useful comparison for agent queries. The TypeScript Worker does not import this planner.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/hemocube`

Remote `git@github.com:cliftonc/hemocube.git`

Revision `e67e6217b0add544e3aa9f97029edadd97ce7c26` · use revision for version · Blood, Python, JavaScript, TypeScript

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
    02-hemocube-app.md
    03-company-server.md
    04-company-web.md
    05-company.md
    06-start.md
    07-hemocube.md
    08-hemocube-file.md
    09-hemocube-host.md
    10-hemocube-mcp.md
    11-hemocube-tests.md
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
| Publish | [02-hemocube-app.md](markdown/02-hemocube-app.md) | DONE |
| Publish | [03-company-server.md](markdown/03-company-server.md) | DONE |
| Publish | [04-company-web.md](markdown/04-company-web.md) | DONE |
| Publish | [05-company.md](markdown/05-company.md) | DONE |
| Publish | [06-start.md](markdown/06-start.md) | DONE |
| Publish | [07-hemocube.md](markdown/07-hemocube.md) | DONE |
| Publish | [08-hemocube-file.md](markdown/08-hemocube-file.md) | DONE |
| Publish | [09-hemocube-host.md](markdown/09-hemocube-host.md) | DONE |
| Publish | [10-hemocube-mcp.md](markdown/10-hemocube-mcp.md) | DONE |
| Publish | [11-hemocube-tests.md](markdown/11-hemocube-tests.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 12/10 numbered chapters and 1933/10000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 10 package or workspace pages to the pinned tree. It checked 36 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 14 |
| Partial syntax | 0 |
| Pattern matches | 48 |
| Path only | 41 |
| Total | 103 |

The index contains 484 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
