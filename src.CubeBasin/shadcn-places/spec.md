# shadcn-places documentation record

The places project supplies geographic lookup and localized labels. It can enrich an analytics dimension outside the event write path.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/shadcn-places`

Remote `git@github.com:joeblew999/shadcn-places.git`

Revision `ff2eb9dcc63e048fb2dc76430f0e4713ee58b2fd` · 0.1.0 · TypeScript

Repository owner `joeblew999` · License record `LICENSE`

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
    02-shadcn-places.md
    03-shadcn-places-example.md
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
| Publish | [02-shadcn-places.md](markdown/02-shadcn-places.md) | DONE |
| Publish | [03-shadcn-places-example.md](markdown/03-shadcn-places-example.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 4/10 numbered chapters and 742/10000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 2 package or workspace pages to the pinned tree. It checked 12 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 57 |
| Partial syntax | 0 |
| Pattern matches | 4 |
| Path only | 46 |
| Total | 107 |

The index contains 528 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
