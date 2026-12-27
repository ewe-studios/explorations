# log-rocks

An example RocksDB-backed log storage for `openraft`.

Source `openraft/examples/log-rocks/Cargo.toml:1`. This page covers `examples/log-rocks` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/log-rocks"] --> N2["Cargo.toml"] --> N3["log-rocks"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`.

Other manifests here that declare this name include `raft-kv-rocksdb`, `openraft-jepsen-app`.

Declared dependencies include `openraft`, `byteorder`, `futures-util`, `rocksdb`, `serde`, `serde_json`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-rocksdb"] --> N1["log-rocks"] --> N2["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / openraft-memstore](46-openraft-memstore.md) · `dev-dependencies` · `../../stores/memstore`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / openraft](08-openraft.md) · `dev-dependencies` · `../../openraft`

### Manifests that reference this package

- [openraft / openraft-jepsen-app](44-openraft-jepsen-app.md) · `dependencies` · `../../examples/log-rocks`
- [openraft / raft-kv-rocksdb](39-raft-kv-rocksdb.md) · `dependencies` · `../log-rocks`
- [openraft / sm-rocks](42-sm-rocks.md) · `dev-dependencies` · `../log-rocks`

## Source coverage

This directory contains 6 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `examples/log-rocks/src/lib.rs` · 27 matches
- `examples/log-rocks/benches/entries_stream.rs` · 27 matches
- `examples/log-rocks/src/test.rs` · 18 matches
- `examples/log-rocks/src/range_entries.rs` · 8 matches

## Read the implementation

Source `openraft/examples/log-rocks/Cargo.toml:1`

```toml
[package]
name = "log-rocks"
version = "0.1.0"
readme = "README.md"
```

Source `openraft/examples/log-rocks/Cargo.toml:14`

```toml
repository = "https://github.com/databendlabs/openraft"

[dependencies]
openraft = { path = "../../openraft", version = "0.10.2", features = ["serde", "type-alias"] }
```

Source `openraft/examples/log-rocks/Cargo.toml:27`

```toml
openraft = { path = "../../openraft", version = "0.10.2", default-features = false, features = ["proptest"] }
criterion         = { version = "0.8.2" }
openraft-memstore = { path = "../../stores/memstore", version = "0.10.2" }
tempfile          = { version = "3.4.0" }
```

## Verification

**Change impact.** Check the contract in `raft-kv-rocksdb` when changing `log-rocks`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](26-log-wal.md)
