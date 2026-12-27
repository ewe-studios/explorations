# openraft documentation record

OpenRaft supplies the consensus machinery for a replicated application. The host supplies the storage and networking implementations.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/openraft`

Remote `git@github.com:databendlabs/openraft.git`

Revision `a327dcadfdf61c36a93a329e968890517bd56caa` · use revision for version · Rust, Python

Repository owner `databendlabs` · License record `LICENSE-APACHE`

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
    02-openraft.md
    03-openraft-legacy.md
    04-openraft-macros.md
    05-openraft-membership.md
    06-openraft-metrics-otel.md
    07-openraft-multi.md
    08-openraft.md
    09-openraft-rt-compio.md
    10-openraft-rt-monoio.md
    11-openraft-rt-sim.md
    12-openraft-rt-tokio.md
    13-openraft-rt.md
    14-tests-turmoil.md
    15-tests.md
    16-bench-compio-idle-spin.md
    17-bench-durable.md
    18-bench-grpc-groups.md
    19-bench-idle-groups.md
    20-bench-minimal.md
    21-app-http.md
    22-dir-transfer.md
    23-log-fjall.md
    24-log-mem.md
    25-log-rocks.md
    26-log-wal.md
    27-multi-raft-kv.md
    28-network-v1-http.md
    29-network-v2-http.md
    30-raft-kv-log-wal-sm-mem.md
    31-raft-kv-memstore-dedup.md
    32-raft-kv-memstore-grpc.md
    33-raft-kv-memstore-network-v1.md
    34-raft-kv-memstore-opendal-snapshot-data.md
    35-raft-kv-memstore-single-threaded.md
    36-raft-kv-memstore-weighted-membership.md
    37-raft-kv-memstore.md
    38-raft-kv-rkyv.md
    39-raft-kv-rocksdb.md
    40-sm-fjall.md
    41-sm-mem.md
    42-sm-rocks.md
    43-types-kv.md
    44-openraft-jepsen-app.md
    45-openraft-memstore-custom-node-id.md
    46-openraft-memstore.md
    47-openraft-golden-gen.md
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
| Publish | [02-openraft.md](markdown/02-openraft.md) | DONE |
| Publish | [03-openraft-legacy.md](markdown/03-openraft-legacy.md) | DONE |
| Publish | [04-openraft-macros.md](markdown/04-openraft-macros.md) | DONE |
| Publish | [05-openraft-membership.md](markdown/05-openraft-membership.md) | DONE |
| Publish | [06-openraft-metrics-otel.md](markdown/06-openraft-metrics-otel.md) | DONE |
| Publish | [07-openraft-multi.md](markdown/07-openraft-multi.md) | DONE |
| Publish | [08-openraft.md](markdown/08-openraft.md) | DONE |
| Publish | [09-openraft-rt-compio.md](markdown/09-openraft-rt-compio.md) | DONE |
| Publish | [10-openraft-rt-monoio.md](markdown/10-openraft-rt-monoio.md) | DONE |
| Publish | [11-openraft-rt-sim.md](markdown/11-openraft-rt-sim.md) | DONE |
| Publish | [12-openraft-rt-tokio.md](markdown/12-openraft-rt-tokio.md) | DONE |
| Publish | [13-openraft-rt.md](markdown/13-openraft-rt.md) | DONE |
| Publish | [14-tests-turmoil.md](markdown/14-tests-turmoil.md) | DONE |
| Publish | [15-tests.md](markdown/15-tests.md) | DONE |
| Publish | [16-bench-compio-idle-spin.md](markdown/16-bench-compio-idle-spin.md) | DONE |
| Publish | [17-bench-durable.md](markdown/17-bench-durable.md) | DONE |
| Publish | [18-bench-grpc-groups.md](markdown/18-bench-grpc-groups.md) | DONE |
| Publish | [19-bench-idle-groups.md](markdown/19-bench-idle-groups.md) | DONE |
| Publish | [20-bench-minimal.md](markdown/20-bench-minimal.md) | DONE |
| Publish | [21-app-http.md](markdown/21-app-http.md) | DONE |
| Publish | [22-dir-transfer.md](markdown/22-dir-transfer.md) | DONE |
| Publish | [23-log-fjall.md](markdown/23-log-fjall.md) | DONE |
| Publish | [24-log-mem.md](markdown/24-log-mem.md) | DONE |
| Publish | [25-log-rocks.md](markdown/25-log-rocks.md) | DONE |
| Publish | [26-log-wal.md](markdown/26-log-wal.md) | DONE |
| Publish | [27-multi-raft-kv.md](markdown/27-multi-raft-kv.md) | DONE |
| Publish | [28-network-v1-http.md](markdown/28-network-v1-http.md) | DONE |
| Publish | [29-network-v2-http.md](markdown/29-network-v2-http.md) | DONE |
| Publish | [30-raft-kv-log-wal-sm-mem.md](markdown/30-raft-kv-log-wal-sm-mem.md) | DONE |
| Publish | [31-raft-kv-memstore-dedup.md](markdown/31-raft-kv-memstore-dedup.md) | DONE |
| Publish | [32-raft-kv-memstore-grpc.md](markdown/32-raft-kv-memstore-grpc.md) | DONE |
| Publish | [33-raft-kv-memstore-network-v1.md](markdown/33-raft-kv-memstore-network-v1.md) | DONE |
| Publish | [34-raft-kv-memstore-opendal-snapshot-data.md](markdown/34-raft-kv-memstore-opendal-snapshot-data.md) | DONE |
| Publish | [35-raft-kv-memstore-single-threaded.md](markdown/35-raft-kv-memstore-single-threaded.md) | DONE |
| Publish | [36-raft-kv-memstore-weighted-membership.md](markdown/36-raft-kv-memstore-weighted-membership.md) | DONE |
| Publish | [37-raft-kv-memstore.md](markdown/37-raft-kv-memstore.md) | DONE |
| Publish | [38-raft-kv-rkyv.md](markdown/38-raft-kv-rkyv.md) | DONE |
| Publish | [39-raft-kv-rocksdb.md](markdown/39-raft-kv-rocksdb.md) | DONE |
| Publish | [40-sm-fjall.md](markdown/40-sm-fjall.md) | DONE |
| Publish | [41-sm-mem.md](markdown/41-sm-mem.md) | DONE |
| Publish | [42-sm-rocks.md](markdown/42-sm-rocks.md) | DONE |
| Publish | [43-types-kv.md](markdown/43-types-kv.md) | DONE |
| Publish | [44-openraft-jepsen-app.md](markdown/44-openraft-jepsen-app.md) | DONE |
| Publish | [45-openraft-memstore-custom-node-id.md](markdown/45-openraft-memstore-custom-node-id.md) | DONE |
| Publish | [46-openraft-memstore.md](markdown/46-openraft-memstore.md) | DONE |
| Publish | [47-openraft-golden-gen.md](markdown/47-openraft-golden-gen.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 48/25 numbered chapters and 12716/50000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 46 package or workspace pages to the pinned tree. It checked 144 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 1369 |
| Partial syntax | 1 |
| Pattern matches | 38 |
| Path only | 699 |
| Total | 2107 |

The index contains 16012 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
