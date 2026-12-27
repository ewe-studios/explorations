# databend source map

Databend includes a native Iceberg storage implementation. This is a second engine to evaluate when a workload needs another query path.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend`

Remote `git@github.com:databendlabs/databend`

Revision `7b08e8480d1cc203cf7c4977957fdf8618362a6e` · use revision for version · Rust, Python, JavaScript

Repository owner `databendlabs` · License record `LICENSE`

## Package boundaries

- [databend](02-databend.md) — `Cargo.toml`
- [databend-benchmark](03-databend-benchmark.md) — `benchmark/Cargo.toml`
- [benchmark](04-benchmark.md) — `benchmark/pyproject.toml`
- [databend-test-helper](05-databend-test-helper.md) — `scripts/databend_test_helper/pyproject.toml`
- [databend-bendsave](06-databend-bendsave.md) — `src/bendsave/Cargo.toml`
- [databend-binaries](07-databend-binaries.md) — `src/binaries/Cargo.toml`
- [cloud-control-server](08-cloud-control-server.md) — `tests/cloud_control_server/pyproject.toml`
- [nox](09-nox.md) — `tests/nox/pyproject.toml`
- [databend-sqllogictests](10-databend-sqllogictests.md) — `tests/sqllogictests/Cargo.toml`
- [udf-server](11-udf-server.md) — `tests/udf/pyproject.toml`
- [databend-common-base](12-databend-common-base.md) — `src/common/base/Cargo.toml`
- [databend-common-building](13-databend-common-building.md) — `src/common/building/Cargo.toml`
- [databend-common-cache](14-databend-common-cache.md) — `src/common/cache/Cargo.toml`
- [databend-common-cloud-control](15-databend-common-cloud-control.md) — `src/common/cloud_control/Cargo.toml`
- [databend-common-column](16-databend-common-column.md) — `src/common/column/Cargo.toml`
- [databend-common-compress](17-databend-common-compress.md) — `src/common/compress/Cargo.toml`
- [databend-common-exception](18-databend-common-exception.md) — `src/common/exception/Cargo.toml`
- [databend-common-frozen-api](19-databend-common-frozen-api.md) — `src/common/frozen_api/Cargo.toml`
- [databend-common-grpc](20-databend-common-grpc.md) — `src/common/grpc/Cargo.toml`
- [databend-common-hashtable](21-databend-common-hashtable.md) — `src/common/hashtable/Cargo.toml`
- [databend-common-http](22-databend-common-http.md) — `src/common/http/Cargo.toml`
- [databend-common-io](23-databend-common-io.md) — `src/common/io/Cargo.toml`
- [databend-common-license](24-databend-common-license.md) — `src/common/license/Cargo.toml`
- [databend-common-metrics](25-databend-common-metrics.md) — `src/common/metrics/Cargo.toml`
- [databend-common-statistics](26-databend-common-statistics.md) — `src/common/statistics/Cargo.toml`
- [databend-common-storage](27-databend-common-storage.md) — `src/common/storage/Cargo.toml`
- [databend-common-timezone](28-databend-common-timezone.md) — `src/common/timezone/Cargo.toml`
- [databend-common-tracing](29-databend-common-tracing.md) — `src/common/tracing/Cargo.toml`
- [databend-common-vector](30-databend-common-vector.md) — `src/common/vector/Cargo.toml`
- [databend-common-version](31-databend-common-version.md) — `src/common/version/Cargo.toml`
- [databend-meta-admin](32-databend-meta-admin.md) — `src/meta/admin/Cargo.toml`
- [databend-common-meta-api](33-databend-common-meta-api.md) — `src/meta/api/Cargo.toml`
- [databend-common-meta-app-storage](34-databend-common-meta-app-storage.md) — `src/meta/app-storage/Cargo.toml`
- [databend-common-meta-app](35-databend-common-meta-app.md) — `src/meta/app/Cargo.toml`
- [databend-meta-binaries](36-databend-meta-binaries.md) — `src/meta/binaries/Cargo.toml`
- [databend-meta-cli-config](37-databend-meta-cli-config.md) — `src/meta/cli-config/Cargo.toml`
- [databend-common-meta-control](38-databend-common-meta-control.md) — `src/meta/control/Cargo.toml`
- [databend-meta-kv-tests](39-databend-meta-kv-tests.md) — `src/meta/kv-tests/Cargo.toml`
- [databend-common-meta-process](40-databend-common-meta-process.md) — `src/meta/process/Cargo.toml`
- [databend-common-proto-conv](41-databend-common-proto-conv.md) — `src/meta/proto-conv/Cargo.toml`
- [databend-common-protos](42-databend-common-protos.md) — `src/meta/protos/Cargo.toml`
- [databend-meta-runtime](43-databend-meta-runtime.md) — `src/meta/runtime/Cargo.toml`
- [databend-common-meta-schema-api-test-suite](44-databend-common-meta-schema-api-test-suite.md) — `src/meta/schema-api-test-suite/Cargo.toml`
- [databend-common-meta-schema-api-tests](45-databend-common-meta-schema-api-tests.md) — `src/meta/schema-api-tests/Cargo.toml`
- [databend-common-meta-store](46-databend-common-meta-store.md) — `src/meta/store/Cargo.toml`
- [databend-meta-ver](47-databend-meta-ver.md) — `src/meta/ver/Cargo.toml`
- [databend-common-ast](48-databend-common-ast.md) — `src/query/ast/Cargo.toml`
- [databend-common-catalog](49-databend-common-catalog.md) — `src/query/catalog/Cargo.toml`
- [databend-codegen](50-databend-codegen.md) — `src/query/codegen/Cargo.toml`
- [databend-common-config](51-databend-common-config.md) — `src/query/config/Cargo.toml`
- [databend-common-datavalues](52-databend-common-datavalues.md) — `src/query/datavalues/Cargo.toml`
- [databend-enterprise-query](53-databend-enterprise-query.md) — `src/query/ee/Cargo.toml`
- [databend-enterprise-features](54-databend-enterprise-features.md) — `src/query/ee_features/Cargo.toml`
- [databend-common-expression](55-databend-common-expression.md) — `src/query/expression/Cargo.toml`
- [databend-common-formats](56-databend-common-formats.md) — `src/query/formats/Cargo.toml`
- [databend-common-functions](57-databend-common-functions.md) — `src/query/functions/Cargo.toml`
- [databend-common-management](58-databend-common-management.md) — `src/query/management/Cargo.toml`
- [databend-common-pipeline](59-databend-common-pipeline.md) — `src/query/pipeline/Cargo.toml`
- [databend-common-script](60-databend-common-script.md) — `src/query/script/Cargo.toml`
- [databend-query-script-udf-support](61-databend-query-script-udf-support.md) — `src/query/script_udf_support/Cargo.toml`
- [databend-query](62-databend-query.md) — `src/query/service/Cargo.toml`
- [databend-common-settings](63-databend-common-settings.md) — `src/query/settings/Cargo.toml`
- [databend-common-sql](64-databend-common-sql.md) — `src/query/sql/Cargo.toml`
- [databend-query-storage-stage-support](65-databend-query-storage-stage-support.md) — `src/query/storage_stage_support/Cargo.toml`
- [databend-query-task-support](66-databend-query-task-support.md) — `src/query/task_support/Cargo.toml`
- [databend-common-users](67-databend-common-users.md) — `src/query/users/Cargo.toml`
- [databend-planner-replay](68-databend-planner-replay.md) — `src/tests/planner_replay/Cargo.toml`
- [scripts](69-scripts.md) — `tests/sqllogictests/scripts/pyproject.toml`
- [databend-meta-plugin-cache](70-databend-meta-plugin-cache.md) — `src/meta/plugins/cache/Cargo.toml`
- [databend-meta-plugin-semaphore](71-databend-meta-plugin-semaphore.md) — `src/meta/plugins/semaphore/Cargo.toml`
- [databend-common-ast-visit-derive](72-databend-common-ast-visit-derive.md) — `src/query/ast/visit_derive/Cargo.toml`
- [databend-common-component](73-databend-common-component.md) — `src/query/common/component/Cargo.toml`
- [databend-common-expression-test-support](74-databend-common-expression-test-support.md) — `src/query/expression/test-support/Cargo.toml`
- [databend-common-pipeline-transforms](75-databend-common-pipeline-transforms.md) — `src/query/pipeline/transforms/Cargo.toml`
- [databend-common-sql-test-support](76-databend-common-sql-test-support.md) — `src/query/sql/test-support/Cargo.toml`
- [databend-common-storages-basic](77-databend-common-storages-basic.md) — `src/query/storages/basic/Cargo.toml`
- [databend-common-storages-factory](78-databend-common-storages-factory.md) — `src/query/storages/factory/Cargo.toml`
- [databend-common-storages-fuse](79-databend-common-storages-fuse.md) — `src/query/storages/fuse/Cargo.toml`
- [databend-common-storages-iceberg](80-databend-common-storages-iceberg.md) — `src/query/storages/iceberg/Cargo.toml`
- [databend-common-storages-information-schema](81-databend-common-storages-information-schema.md) — `src/query/storages/information_schema/Cargo.toml`
- [databend-common-storages-orc](82-databend-common-storages-orc.md) — `src/query/storages/orc/Cargo.toml`
- [databend-common-storages-paimon](83-databend-common-storages-paimon.md) — `src/query/storages/paimon/Cargo.toml`
- [databend-common-storages-parquet](84-databend-common-storages-parquet.md) — `src/query/storages/parquet/Cargo.toml`
- [databend-common-storages-stage](85-databend-common-storages-stage.md) — `src/query/storages/stage/Cargo.toml`
- [databend-common-storages-stream](86-databend-common-storages-stream.md) — `src/query/storages/stream/Cargo.toml`
- [databend-common-storages-system](87-databend-common-storages-system.md) — `src/query/storages/system/Cargo.toml`
- [databend-storages-common-blocks](88-databend-storages-common-blocks.md) — `src/query/storages/common/blocks/Cargo.toml`
- [databend-storages-common-cache](89-databend-storages-common-cache.md) — `src/query/storages/common/cache/Cargo.toml`
- [databend-storages-common-index](90-databend-storages-common-index.md) — `src/query/storages/common/index/Cargo.toml`
- [databend-storages-common-io](91-databend-storages-common-io.md) — `src/query/storages/common/io/Cargo.toml`
- [databend-storages-common-pruner](92-databend-storages-common-pruner.md) — `src/query/storages/common/pruner/Cargo.toml`
- [databend-storages-common-session](93-databend-storages-common-session.md) — `src/query/storages/common/session/Cargo.toml`
- [databend-storages-common-stage](94-databend-storages-common-stage.md) — `src/query/storages/common/stage/Cargo.toml`
- [databend-storages-common-table-meta](95-databend-storages-common-table-meta.md) — `src/query/storages/common/table_meta/Cargo.toml`
- [databend-functions-scalar-arithmetic](96-databend-functions-scalar-arithmetic.md) — `src/query/functions/src/scalars/arithmetic/Cargo.toml`
- [databend-functions-scalar-decimal](97-databend-functions-scalar-decimal.md) — `src/query/functions/src/scalars/decimal/Cargo.toml`
- [databend-functions-scalar-geo](98-databend-functions-scalar-geo.md) — `src/query/functions/src/scalars/geographic/Cargo.toml`
- [databend-functions-scalar-integer-basic-arithmetic](99-databend-functions-scalar-integer-basic-arithmetic.md) — `src/query/functions/src/scalars/integer_arithmetic/Cargo.toml`
- [databend-functions-scalar-math](100-databend-functions-scalar-math.md) — `src/query/functions/src/scalars/mathematics/Cargo.toml`
- [databend-functions-scalar-numeric-basic-arithmetic](101-databend-functions-scalar-numeric-basic-arithmetic.md) — `src/query/functions/src/scalars/numeric_basic_arithmetic/Cargo.toml`
- [databend-functions-scalar-datetime](102-databend-functions-scalar-datetime.md) — `src/query/functions/src/scalars/timestamp/Cargo.toml`

The inventory uses tracked files at the recorded revision. It counts 7584 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["databend"] --> N1["Cargo.toml"] --> N2["databend"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 4897 |
| `tests/` | 2308 |
| `benchmark/` | 118 |
| `scripts/` | 113 |
| `.github/` | 97 |
| `docker/` | 12 |
| `.config/` | 8 |
| `docs/` | 8 |
| `.cargo/` | 2 |
| `.devcontainer/` | 2 |
| `.oss-scanner/` | 2 |
| `licenses/` | 2 |

## Verification targets

Test paths include `src/bendsave/tests/fixtures/databend_meta_config.toml`, `src/bendsave/tests/fixtures/databend_query_config.toml`, `src/binaries/tests/table_meta_inspector.rs`, `src/common/base/tests/it/executor_stats.rs`, `src/common/base/tests/it/ext.rs`, `src/common/base/tests/it/fixed_heap.rs`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/query/storages/iceberg/src/table.rs:102"]
    N0 --> N2["src/query/storages/iceberg/src/table.rs:119"]
    N0 --> N3["src/query/storages/iceberg/src/table.rs:148"]
```

## Entry points

Source `databend/src/query/storages/iceberg/src/table.rs:102`

```rs
    /// create a new table on the table directory
    pub fn try_create(info: TableInfo) -> Result<Box<dyn Table>> {
        let (table, statistics) = Self::parse_engine_options(&info.meta.engine_options)?;
```

Source `databend/src/query/storages/iceberg/src/table.rs:119`

```rs
    fn parse_snapshot_id(options: &BTreeMap<String, String>) -> Result<Option<i64>> {
        options
            .get(ICEBERG_SNAPSHOT_ID_OPT)
```

Source `databend/src/query/storages/iceberg/src/table.rs:148`

```rs
    pub async fn load_iceberg_table(
        ctl: Arc<dyn iceberg::Catalog>,
        database: &str,
```

## Continue

[First package](02-databend.md) · [All repositories](../../README.md) · [databend-meta](../../databend-meta/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
