---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend
repository: git@github.com:databendlabs/databend
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, Python, Rust
---
# databend — Read Iceberg through another engine

Databend includes a native Iceberg storage implementation. This is a second engine to evaluate when a workload needs another query path.

[All repositories](../README.md) · [databend-meta](../databend-meta/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

IcebergTable constructs its state from table information. Its parser handles an optional snapshot identifier. The loader uses an Iceberg catalog to resolve the table. Predicate, partition and Parquet schema logic live in separate files under the same storage directory.

```mermaid
flowchart TD
    N0["Table information"] --> N1["Engine options"] --> N2["Snapshot selection"]
```

## What to check in a product

**Key insight.** First establish catalog authentication and object access in a test environment. Compare a fixed snapshot, time zone and projection with the primary reader. A successful catalog lookup alone cannot prove object access. This checkout supplies no end-to-end proof for the target account.

```mermaid
flowchart TD
    N0["Catalog"] --> N1["Iceberg table"] --> N2["Schema"]
```

## Source evidence

Source `databend/src/query/storages/iceberg/src/table.rs:102`

```rs
    /// create a new table on the table directory
    pub fn try_create(info: TableInfo) -> Result<Box<dyn Table>> {
        let (table, statistics) = Self::parse_engine_options(&info.meta.engine_options)?;
        let snapshot_id = Self::parse_snapshot_id(&info.meta.engine_options)?;
        let catalog = IcebergMutableCatalog::try_create(info.catalog_info.clone())?;
        let catalog = catalog.iceberg_catalog()?;
```

Source `databend/src/query/storages/iceberg/src/table.rs:119`

```rs
    fn parse_snapshot_id(options: &BTreeMap<String, String>) -> Result<Option<i64>> {
        options
            .get(ICEBERG_SNAPSHOT_ID_OPT)
            .map(|id| {
                id.parse::<i64>().map_err(|err| {
                    ErrorCode::ReadTableDataError(format!(
```

Source `databend/src/query/storages/iceberg/src/table.rs:148`

```rs
    pub async fn load_iceberg_table(
        ctl: Arc<dyn iceberg::Catalog>,
        database: &str,
        table_name: &str,
    ) -> Result<iceberg::table::Table> {
        let db_ident = iceberg::NamespaceIdent::new(database.to_string());
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/databend`

Remote `git@github.com:databendlabs/databend`

Revision `7b08e8480d1cc203cf7c4977957fdf8618362a6e` · use revision for version · Rust, Python, JavaScript

Repository owner `databendlabs` · License record `LICENSE`
