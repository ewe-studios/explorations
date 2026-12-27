# . documentation record

The collection connects a booking example, a semantic compiler and an event warehouse with product integration patterns.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin`. The [repository map](README.md) links to individual revisions and package inventories.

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
    02-events.md
    03-iceberg.md
    04-compiler.md
    05-basin-sql.md
    06-api.md
    07-metrics.md
    08-live-history.md
    09-operations.md
    10-verification.md
    11-contributions.md
    12-dashboard.md
    13-engine-parity.md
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
| Publish | [02-events.md](markdown/02-events.md) | DONE |
| Publish | [03-iceberg.md](markdown/03-iceberg.md) | DONE |
| Publish | [04-compiler.md](markdown/04-compiler.md) | DONE |
| Publish | [05-basin-sql.md](markdown/05-basin-sql.md) | DONE |
| Publish | [06-api.md](markdown/06-api.md) | DONE |
| Publish | [07-metrics.md](markdown/07-metrics.md) | DONE |
| Publish | [08-live-history.md](markdown/08-live-history.md) | DONE |
| Publish | [09-operations.md](markdown/09-operations.md) | DONE |
| Publish | [10-verification.md](markdown/10-verification.md) | DONE |
| Publish | [11-contributions.md](markdown/11-contributions.md) | DONE |
| Publish | [12-dashboard.md](markdown/12-dashboard.md) | DONE |
| Publish | [13-engine-parity.md](markdown/13-engine-parity.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../markdown_engineering/documentation_directive.md). See the [repository evidence table](README.md) and [executable checks](markdown/10-verification.md).

## Grandfather review status

- Names and counts. The inventory covers 41 pinned repositories, 476 package pages and 38,439 tracked paths. The audit checked 3,686 selected names counted separately per repository. Spelling matches can occur in unrelated code.
- Source evidence. The 1,839 quoted blocks in numbered chapters have 1,698 distinct starting positions across 1,092 files. The check compares source lines with trailing whitespace removed.
- Flows. The local contracts exercise booking and event handlers. The ledger example checks a proposed integration. Cloud provisioning, physical delivery and a deployed historical query still require a live rehearsal.
- Omissions. Each review record distinguishes syntax, partial parses, patterns and paths. Signatures alone cannot describe all error branches or prove exhaustive coverage of private helpers, fields or commands.
- Fresh reading. The combined history chapter received independent feedback on cutoffs, opening state, corrections and cache consistency. The full publication still needs chapter-by-chapter fresh reading and verification of all unquoted claims. The DONE labels above track publication only.
