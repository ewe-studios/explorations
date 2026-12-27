# databend documentation record

Databend includes a native Iceberg storage implementation. This is a second engine to evaluate when a workload needs another query path.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend`

Remote `git@github.com:databendlabs/databend`

Revision `7b08e8480d1cc203cf7c4977957fdf8618362a6e` · use revision for version · Rust, Python, JavaScript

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
    02-databend.md
    03-databend-benchmark.md
    04-benchmark.md
    05-databend-test-helper.md
    06-databend-bendsave.md
    07-databend-binaries.md
    08-cloud-control-server.md
    09-nox.md
    10-databend-sqllogictests.md
    100-databend-functions-scalar-math.md
    101-databend-functions-scalar-numeric-basic-arithmetic.md
    102-databend-functions-scalar-datetime.md
    11-udf-server.md
    12-databend-common-base.md
    13-databend-common-building.md
    14-databend-common-cache.md
    15-databend-common-cloud-control.md
    16-databend-common-column.md
    17-databend-common-compress.md
    18-databend-common-exception.md
    19-databend-common-frozen-api.md
    20-databend-common-grpc.md
    21-databend-common-hashtable.md
    22-databend-common-http.md
    23-databend-common-io.md
    24-databend-common-license.md
    25-databend-common-metrics.md
    26-databend-common-statistics.md
    27-databend-common-storage.md
    28-databend-common-timezone.md
    29-databend-common-tracing.md
    30-databend-common-vector.md
    31-databend-common-version.md
    32-databend-meta-admin.md
    33-databend-common-meta-api.md
    34-databend-common-meta-app-storage.md
    35-databend-common-meta-app.md
    36-databend-meta-binaries.md
    37-databend-meta-cli-config.md
    38-databend-common-meta-control.md
    39-databend-meta-kv-tests.md
    40-databend-common-meta-process.md
    41-databend-common-proto-conv.md
    42-databend-common-protos.md
    43-databend-meta-runtime.md
    44-databend-common-meta-schema-api-test-suite.md
    45-databend-common-meta-schema-api-tests.md
    46-databend-common-meta-store.md
    47-databend-meta-ver.md
    48-databend-common-ast.md
    49-databend-common-catalog.md
    50-databend-codegen.md
    51-databend-common-config.md
    52-databend-common-datavalues.md
    53-databend-enterprise-query.md
    54-databend-enterprise-features.md
    55-databend-common-expression.md
    56-databend-common-formats.md
    57-databend-common-functions.md
    58-databend-common-management.md
    59-databend-common-pipeline.md
    60-databend-common-script.md
    61-databend-query-script-udf-support.md
    62-databend-query.md
    63-databend-common-settings.md
    64-databend-common-sql.md
    65-databend-query-storage-stage-support.md
    66-databend-query-task-support.md
    67-databend-common-users.md
    68-databend-planner-replay.md
    69-scripts.md
    70-databend-meta-plugin-cache.md
    71-databend-meta-plugin-semaphore.md
    72-databend-common-ast-visit-derive.md
    73-databend-common-component.md
    74-databend-common-expression-test-support.md
    75-databend-common-pipeline-transforms.md
    76-databend-common-sql-test-support.md
    77-databend-common-storages-basic.md
    78-databend-common-storages-factory.md
    79-databend-common-storages-fuse.md
    80-databend-common-storages-iceberg.md
    81-databend-common-storages-information-schema.md
    82-databend-common-storages-orc.md
    83-databend-common-storages-paimon.md
    84-databend-common-storages-parquet.md
    85-databend-common-storages-stage.md
    86-databend-common-storages-stream.md
    87-databend-common-storages-system.md
    88-databend-storages-common-blocks.md
    89-databend-storages-common-cache.md
    90-databend-storages-common-index.md
    91-databend-storages-common-io.md
    92-databend-storages-common-pruner.md
    93-databend-storages-common-session.md
    94-databend-storages-common-stage.md
    95-databend-storages-common-table-meta.md
    96-databend-functions-scalar-arithmetic.md
    97-databend-functions-scalar-decimal.md
    98-databend-functions-scalar-geo.md
    99-databend-functions-scalar-integer-basic-arithmetic.md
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
| Publish | [02-databend.md](markdown/02-databend.md) | DONE |
| Publish | [03-databend-benchmark.md](markdown/03-databend-benchmark.md) | DONE |
| Publish | [04-benchmark.md](markdown/04-benchmark.md) | DONE |
| Publish | [05-databend-test-helper.md](markdown/05-databend-test-helper.md) | DONE |
| Publish | [06-databend-bendsave.md](markdown/06-databend-bendsave.md) | DONE |
| Publish | [07-databend-binaries.md](markdown/07-databend-binaries.md) | DONE |
| Publish | [08-cloud-control-server.md](markdown/08-cloud-control-server.md) | DONE |
| Publish | [09-nox.md](markdown/09-nox.md) | DONE |
| Publish | [10-databend-sqllogictests.md](markdown/10-databend-sqllogictests.md) | DONE |
| Publish | [100-databend-functions-scalar-math.md](markdown/100-databend-functions-scalar-math.md) | DONE |
| Publish | [101-databend-functions-scalar-numeric-basic-arithmetic.md](markdown/101-databend-functions-scalar-numeric-basic-arithmetic.md) | DONE |
| Publish | [102-databend-functions-scalar-datetime.md](markdown/102-databend-functions-scalar-datetime.md) | DONE |
| Publish | [11-udf-server.md](markdown/11-udf-server.md) | DONE |
| Publish | [12-databend-common-base.md](markdown/12-databend-common-base.md) | DONE |
| Publish | [13-databend-common-building.md](markdown/13-databend-common-building.md) | DONE |
| Publish | [14-databend-common-cache.md](markdown/14-databend-common-cache.md) | DONE |
| Publish | [15-databend-common-cloud-control.md](markdown/15-databend-common-cloud-control.md) | DONE |
| Publish | [16-databend-common-column.md](markdown/16-databend-common-column.md) | DONE |
| Publish | [17-databend-common-compress.md](markdown/17-databend-common-compress.md) | DONE |
| Publish | [18-databend-common-exception.md](markdown/18-databend-common-exception.md) | DONE |
| Publish | [19-databend-common-frozen-api.md](markdown/19-databend-common-frozen-api.md) | DONE |
| Publish | [20-databend-common-grpc.md](markdown/20-databend-common-grpc.md) | DONE |
| Publish | [21-databend-common-hashtable.md](markdown/21-databend-common-hashtable.md) | DONE |
| Publish | [22-databend-common-http.md](markdown/22-databend-common-http.md) | DONE |
| Publish | [23-databend-common-io.md](markdown/23-databend-common-io.md) | DONE |
| Publish | [24-databend-common-license.md](markdown/24-databend-common-license.md) | DONE |
| Publish | [25-databend-common-metrics.md](markdown/25-databend-common-metrics.md) | DONE |
| Publish | [26-databend-common-statistics.md](markdown/26-databend-common-statistics.md) | DONE |
| Publish | [27-databend-common-storage.md](markdown/27-databend-common-storage.md) | DONE |
| Publish | [28-databend-common-timezone.md](markdown/28-databend-common-timezone.md) | DONE |
| Publish | [29-databend-common-tracing.md](markdown/29-databend-common-tracing.md) | DONE |
| Publish | [30-databend-common-vector.md](markdown/30-databend-common-vector.md) | DONE |
| Publish | [31-databend-common-version.md](markdown/31-databend-common-version.md) | DONE |
| Publish | [32-databend-meta-admin.md](markdown/32-databend-meta-admin.md) | DONE |
| Publish | [33-databend-common-meta-api.md](markdown/33-databend-common-meta-api.md) | DONE |
| Publish | [34-databend-common-meta-app-storage.md](markdown/34-databend-common-meta-app-storage.md) | DONE |
| Publish | [35-databend-common-meta-app.md](markdown/35-databend-common-meta-app.md) | DONE |
| Publish | [36-databend-meta-binaries.md](markdown/36-databend-meta-binaries.md) | DONE |
| Publish | [37-databend-meta-cli-config.md](markdown/37-databend-meta-cli-config.md) | DONE |
| Publish | [38-databend-common-meta-control.md](markdown/38-databend-common-meta-control.md) | DONE |
| Publish | [39-databend-meta-kv-tests.md](markdown/39-databend-meta-kv-tests.md) | DONE |
| Publish | [40-databend-common-meta-process.md](markdown/40-databend-common-meta-process.md) | DONE |
| Publish | [41-databend-common-proto-conv.md](markdown/41-databend-common-proto-conv.md) | DONE |
| Publish | [42-databend-common-protos.md](markdown/42-databend-common-protos.md) | DONE |
| Publish | [43-databend-meta-runtime.md](markdown/43-databend-meta-runtime.md) | DONE |
| Publish | [44-databend-common-meta-schema-api-test-suite.md](markdown/44-databend-common-meta-schema-api-test-suite.md) | DONE |
| Publish | [45-databend-common-meta-schema-api-tests.md](markdown/45-databend-common-meta-schema-api-tests.md) | DONE |
| Publish | [46-databend-common-meta-store.md](markdown/46-databend-common-meta-store.md) | DONE |
| Publish | [47-databend-meta-ver.md](markdown/47-databend-meta-ver.md) | DONE |
| Publish | [48-databend-common-ast.md](markdown/48-databend-common-ast.md) | DONE |
| Publish | [49-databend-common-catalog.md](markdown/49-databend-common-catalog.md) | DONE |
| Publish | [50-databend-codegen.md](markdown/50-databend-codegen.md) | DONE |
| Publish | [51-databend-common-config.md](markdown/51-databend-common-config.md) | DONE |
| Publish | [52-databend-common-datavalues.md](markdown/52-databend-common-datavalues.md) | DONE |
| Publish | [53-databend-enterprise-query.md](markdown/53-databend-enterprise-query.md) | DONE |
| Publish | [54-databend-enterprise-features.md](markdown/54-databend-enterprise-features.md) | DONE |
| Publish | [55-databend-common-expression.md](markdown/55-databend-common-expression.md) | DONE |
| Publish | [56-databend-common-formats.md](markdown/56-databend-common-formats.md) | DONE |
| Publish | [57-databend-common-functions.md](markdown/57-databend-common-functions.md) | DONE |
| Publish | [58-databend-common-management.md](markdown/58-databend-common-management.md) | DONE |
| Publish | [59-databend-common-pipeline.md](markdown/59-databend-common-pipeline.md) | DONE |
| Publish | [60-databend-common-script.md](markdown/60-databend-common-script.md) | DONE |
| Publish | [61-databend-query-script-udf-support.md](markdown/61-databend-query-script-udf-support.md) | DONE |
| Publish | [62-databend-query.md](markdown/62-databend-query.md) | DONE |
| Publish | [63-databend-common-settings.md](markdown/63-databend-common-settings.md) | DONE |
| Publish | [64-databend-common-sql.md](markdown/64-databend-common-sql.md) | DONE |
| Publish | [65-databend-query-storage-stage-support.md](markdown/65-databend-query-storage-stage-support.md) | DONE |
| Publish | [66-databend-query-task-support.md](markdown/66-databend-query-task-support.md) | DONE |
| Publish | [67-databend-common-users.md](markdown/67-databend-common-users.md) | DONE |
| Publish | [68-databend-planner-replay.md](markdown/68-databend-planner-replay.md) | DONE |
| Publish | [69-scripts.md](markdown/69-scripts.md) | DONE |
| Publish | [70-databend-meta-plugin-cache.md](markdown/70-databend-meta-plugin-cache.md) | DONE |
| Publish | [71-databend-meta-plugin-semaphore.md](markdown/71-databend-meta-plugin-semaphore.md) | DONE |
| Publish | [72-databend-common-ast-visit-derive.md](markdown/72-databend-common-ast-visit-derive.md) | DONE |
| Publish | [73-databend-common-component.md](markdown/73-databend-common-component.md) | DONE |
| Publish | [74-databend-common-expression-test-support.md](markdown/74-databend-common-expression-test-support.md) | DONE |
| Publish | [75-databend-common-pipeline-transforms.md](markdown/75-databend-common-pipeline-transforms.md) | DONE |
| Publish | [76-databend-common-sql-test-support.md](markdown/76-databend-common-sql-test-support.md) | DONE |
| Publish | [77-databend-common-storages-basic.md](markdown/77-databend-common-storages-basic.md) | DONE |
| Publish | [78-databend-common-storages-factory.md](markdown/78-databend-common-storages-factory.md) | DONE |
| Publish | [79-databend-common-storages-fuse.md](markdown/79-databend-common-storages-fuse.md) | DONE |
| Publish | [80-databend-common-storages-iceberg.md](markdown/80-databend-common-storages-iceberg.md) | DONE |
| Publish | [81-databend-common-storages-information-schema.md](markdown/81-databend-common-storages-information-schema.md) | DONE |
| Publish | [82-databend-common-storages-orc.md](markdown/82-databend-common-storages-orc.md) | DONE |
| Publish | [83-databend-common-storages-paimon.md](markdown/83-databend-common-storages-paimon.md) | DONE |
| Publish | [84-databend-common-storages-parquet.md](markdown/84-databend-common-storages-parquet.md) | DONE |
| Publish | [85-databend-common-storages-stage.md](markdown/85-databend-common-storages-stage.md) | DONE |
| Publish | [86-databend-common-storages-stream.md](markdown/86-databend-common-storages-stream.md) | DONE |
| Publish | [87-databend-common-storages-system.md](markdown/87-databend-common-storages-system.md) | DONE |
| Publish | [88-databend-storages-common-blocks.md](markdown/88-databend-storages-common-blocks.md) | DONE |
| Publish | [89-databend-storages-common-cache.md](markdown/89-databend-storages-common-cache.md) | DONE |
| Publish | [90-databend-storages-common-index.md](markdown/90-databend-storages-common-index.md) | DONE |
| Publish | [91-databend-storages-common-io.md](markdown/91-databend-storages-common-io.md) | DONE |
| Publish | [92-databend-storages-common-pruner.md](markdown/92-databend-storages-common-pruner.md) | DONE |
| Publish | [93-databend-storages-common-session.md](markdown/93-databend-storages-common-session.md) | DONE |
| Publish | [94-databend-storages-common-stage.md](markdown/94-databend-storages-common-stage.md) | DONE |
| Publish | [95-databend-storages-common-table-meta.md](markdown/95-databend-storages-common-table-meta.md) | DONE |
| Publish | [96-databend-functions-scalar-arithmetic.md](markdown/96-databend-functions-scalar-arithmetic.md) | DONE |
| Publish | [97-databend-functions-scalar-decimal.md](markdown/97-databend-functions-scalar-decimal.md) | DONE |
| Publish | [98-databend-functions-scalar-geo.md](markdown/98-databend-functions-scalar-geo.md) | DONE |
| Publish | [99-databend-functions-scalar-integer-basic-arithmetic.md](markdown/99-databend-functions-scalar-integer-basic-arithmetic.md) | DONE |
| Publish | [README.md](markdown/README.md) | DONE |

## Review and resume

Run `python3 build.py` from `src.CubeBasin` with Python 3.11 or later. The parent repository supplies the converter and theme. Diagrams load Mermaid from a content delivery network.

Apply the [documentation directive](../../markdown_engineering/documentation_directive.md). Publication status records rendered pages.

## Source review

The size check reports 103/25 numbered chapters and 35746/50000 words outside fenced blocks against the source-size targets. The count includes tables and link text. It is an upper estimate of explanatory prose.

The audit matched 101 package or workspace pages to the pinned tree. It checked 309 excerpts from this repository across the library, including any quoted in the product guide. Open the source search from the HTML edition to find a file by path or a declaration by name.

| Index result | Files |
|---|---|
| Parsed syntax | 4487 |
| Partial syntax | 17 |
| Pattern matches | 444 |
| Path only | 2636 |
| Total | 7584 |

The index contains 86244 declaration matches. A declaration can appear more than once. Compare partial matches and pattern matches with the original files before relying on them. Path-only entries have no extracted declarations.

The [audit procedure](../README.md) checks package inventory, selected spellings, quoted source and tracked counts. The remaining review covers unquoted defaults, execution branches, omissions in declarations and independent reading of each chapter. Publication alone does not certify those checks.
