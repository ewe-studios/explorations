# CubeBasin documentation record

The collection connects a booking example, a semantic compiler and an event warehouse with product integration patterns.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin`. The [repository map](README.md) links to individual revisions and package inventories.

## Rust revision

The [Rust revision](rust-revision.md) includes a compilable documentation example. Verify it with `python3 check_rust_guide.py` and the optional `--worker` run. The three follow-on chapters cover the proposed full port. Live Cloudflare performance and historical execution remain unmeasured.

## Storefront introduction

[Three retail chapters](markdown/20-store.md) use synthetic order, delivery and checkout data. Run `node shop/run.mjs` for local SQL checks and `node contracts.mjs` for the example cube requests and Icelight ingest batch. The exercise prepares its own SQLite views. Moving events from a live Iceberg table into those reporting views remains product integration work.

## Classroom

The [course](markdown/README.md) adds six ordered lessons. The first HTML chapter embeds the offline controls from classroom.html and classroom.js. The contract suite checks all 20 selections against the booking handler. The historical transport remains simulated. The local Wrangler recipe and cloud rehearsal require their own environment checks.

## Reader outcomes

1. Identify the code that owns a result.
2. Trace its dependencies and distinguish local code from proposed integration.
3. Select a check before using that result in a product.

## Publication tree

```text
exploration.md
rust-revision.md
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
    14-start.md
    15-queries.md
    16-collect.md
    17-journeys.md
    18-ship.md
    19-operate.md
    20-store.md
    21-friction.md
    22-loyalty.md
    23-rust-model.md
    24-rust-cloud.md
    25-rust-performance.md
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
| Publish | [14-start.md](markdown/14-start.md) | DONE |
| Publish | [15-queries.md](markdown/15-queries.md) | DONE |
| Publish | [16-collect.md](markdown/16-collect.md) | DONE |
| Publish | [17-journeys.md](markdown/17-journeys.md) | DONE |
| Publish | [18-ship.md](markdown/18-ship.md) | DONE |
| Publish | [19-operate.md](markdown/19-operate.md) | DONE |
| Publish | [20-store.md](markdown/20-store.md) | DONE |
| Publish | [21-friction.md](markdown/21-friction.md) | DONE |
| Publish | [22-loyalty.md](markdown/22-loyalty.md) | DONE |
| Publish | [rust-revision.md](rust-revision.md) | DONE |
| Publish | [23-rust-model.md](markdown/23-rust-model.md) | DONE |
| Publish | [24-rust-cloud.md](markdown/24-rust-cloud.md) | DONE |
| Publish | [25-rust-performance.md](markdown/25-rust-performance.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../markdown_engineering/documentation_directive.md). See the [repository evidence table](README.md) and [executable checks](markdown/10-verification.md).

## Grandfather review status

- Names and counts. The inventory covers 41 pinned repositories, 476 package pages and 38,439 tracked paths. The audit checked 3,686 selected names counted separately per repository. Spelling matches can occur in unrelated code.
- Source evidence. The 1,896 quoted blocks in numbered chapters have 1,729 distinct starting positions across 1,098 files. The check compares source lines with trailing whitespace removed.
- Flows. The local contracts exercise booking and event handlers. The ledger example checks a proposed integration. Cloud provisioning, physical delivery and a deployed historical query still require a live rehearsal.
- Omissions. Each review record distinguishes syntax, partial parses, patterns and paths. Signatures alone cannot describe all error branches or prove exhaustive coverage of private helpers, fields or commands.
- Fresh reading. The combined history chapter received independent feedback on cutoffs, opening state, corrections and cache consistency. The full publication still needs chapter-by-chapter fresh reading and verification of all unquoted claims. The DONE labels above track publication only.
