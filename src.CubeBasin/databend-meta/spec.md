# databend-meta documentation record

Databend Meta maintains replicated state for the database. Its state machine applies log entries and exposes reads over a leveled map.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend-meta`

Remote `git@github.com:databendlabs/databend-meta.git`

Revision `84ad247d07afd0b5492888535e4593e144d0d7a5` · use revision for version · Rust, Python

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
    02-databend-meta.md
    03-databend-meta-benchmark.md
    04-databend-meta-client-base.md
    05-databend-meta-client.md
    06-databend-meta-kvapi-test-suite.md
    07-databend-meta-kvapi-tests.md
    08-databend-meta-kvapi.md
    09-databend-meta-client-types.md
    10-databend-meta-proto.md
    11-databend-meta-runtime-api.md
    12-databend-meta-test-harness.md
    13-databend-meta-version.md
    14-databend-meta-base.md
    15-databend-meta-grpc-types.md
    16-databend-meta-leveled-store.md
    17-databend-meta-metrics.md
    18-databend-meta-raft-config.md
    19-databend-meta-raft-log.md
    20-databend-meta-raft-types.md
    21-databend-meta.md
    22-databend-meta-sled-store.md
    23-databend-meta-snapshot-db.md
    24-databend-meta-snapshot-store.md
    25-databend-meta-state-machine.md
    26-databend-meta-storage-types.md
    27-databend-meta-store-compat.md
    28-databend-meta-types.md
    29-databend-meta-compat-new.md
    30-databend-meta-compat-v1-2-873.md
    31-databend-meta-compat-old.md
    32-databend-meta-compat-v260629-12-0.md
    33-databend-meta-compat-v260629-7-0.md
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
| Publish | [02-databend-meta.md](markdown/02-databend-meta.md) | DONE |
| Publish | [03-databend-meta-benchmark.md](markdown/03-databend-meta-benchmark.md) | DONE |
| Publish | [04-databend-meta-client-base.md](markdown/04-databend-meta-client-base.md) | DONE |
| Publish | [05-databend-meta-client.md](markdown/05-databend-meta-client.md) | DONE |
| Publish | [06-databend-meta-kvapi-test-suite.md](markdown/06-databend-meta-kvapi-test-suite.md) | DONE |
| Publish | [07-databend-meta-kvapi-tests.md](markdown/07-databend-meta-kvapi-tests.md) | DONE |
| Publish | [08-databend-meta-kvapi.md](markdown/08-databend-meta-kvapi.md) | DONE |
| Publish | [09-databend-meta-client-types.md](markdown/09-databend-meta-client-types.md) | DONE |
| Publish | [10-databend-meta-proto.md](markdown/10-databend-meta-proto.md) | DONE |
| Publish | [11-databend-meta-runtime-api.md](markdown/11-databend-meta-runtime-api.md) | DONE |
| Publish | [12-databend-meta-test-harness.md](markdown/12-databend-meta-test-harness.md) | DONE |
| Publish | [13-databend-meta-version.md](markdown/13-databend-meta-version.md) | DONE |
| Publish | [14-databend-meta-base.md](markdown/14-databend-meta-base.md) | DONE |
| Publish | [15-databend-meta-grpc-types.md](markdown/15-databend-meta-grpc-types.md) | DONE |
| Publish | [16-databend-meta-leveled-store.md](markdown/16-databend-meta-leveled-store.md) | DONE |
| Publish | [17-databend-meta-metrics.md](markdown/17-databend-meta-metrics.md) | DONE |
| Publish | [18-databend-meta-raft-config.md](markdown/18-databend-meta-raft-config.md) | DONE |
| Publish | [19-databend-meta-raft-log.md](markdown/19-databend-meta-raft-log.md) | DONE |
| Publish | [20-databend-meta-raft-types.md](markdown/20-databend-meta-raft-types.md) | DONE |
| Publish | [21-databend-meta.md](markdown/21-databend-meta.md) | DONE |
| Publish | [22-databend-meta-sled-store.md](markdown/22-databend-meta-sled-store.md) | DONE |
| Publish | [23-databend-meta-snapshot-db.md](markdown/23-databend-meta-snapshot-db.md) | DONE |
| Publish | [24-databend-meta-snapshot-store.md](markdown/24-databend-meta-snapshot-store.md) | DONE |
| Publish | [25-databend-meta-state-machine.md](markdown/25-databend-meta-state-machine.md) | DONE |
| Publish | [26-databend-meta-storage-types.md](markdown/26-databend-meta-storage-types.md) | DONE |
| Publish | [27-databend-meta-store-compat.md](markdown/27-databend-meta-store-compat.md) | DONE |
| Publish | [28-databend-meta-types.md](markdown/28-databend-meta-types.md) | DONE |
| Publish | [29-databend-meta-compat-new.md](markdown/29-databend-meta-compat-new.md) | DONE |
| Publish | [30-databend-meta-compat-v1-2-873.md](markdown/30-databend-meta-compat-v1-2-873.md) | DONE |
| Publish | [31-databend-meta-compat-old.md](markdown/31-databend-meta-compat-old.md) | DONE |
| Publish | [32-databend-meta-compat-v260629-12-0.md](markdown/32-databend-meta-compat-v260629-12-0.md) | DONE |
| Publish | [33-databend-meta-compat-v260629-7-0.md](markdown/33-databend-meta-compat-v260629-7-0.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 34/15 numbered chapters and 9218/20000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 32 package or workspace pages to the pinned tree. It checked 102 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 476 |
| Partial syntax | 0 |
| Pattern matches | 6 |
| Path only | 122 |
| Total | 604 |

The index contains 6598 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
