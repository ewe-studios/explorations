# sm-rocks

An example RocksDB-backed state machine for `openraft`.

Source `openraft/examples/sm-rocks/Cargo.toml:1`. This page covers `examples/sm-rocks` at `a327dcadfdf6`.


```mermaid
flowchart TD
    N0["openraft source tree"] --> N1["examples/sm-rocks"] --> N2["Cargo.toml"] --> N3["sm-rocks"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `openraft`, `types-kv`.

Other manifests here that declare this name include `raft-kv-rocksdb`, `openraft-jepsen-app`.

Declared dependencies include `openraft`, `types-kv`, `futures`, `rocksdb`, `serde`, `serde_json`, `tempfile`, `tracing`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["raft-kv-rocksdb"] --> N1["sm-rocks"] --> N2["openraft"]
```

## Related package pages

These Cargo references resolve to local directories. A workspace dependency can inherit its path from the root manifest. Development dependencies can be absent from a deployed binary.

### Dependencies declared here

- [openraft / dir-transfer](22-dir-transfer.md) · `dev-dependencies` · `../dir-transfer`
- [openraft / log-mem](24-log-mem.md) · `dev-dependencies` · `../log-mem`
- [openraft / log-rocks](25-log-rocks.md) · `dev-dependencies` · `../log-rocks`
- [openraft / openraft](08-openraft.md) · `dependencies` · `../../openraft`
- [openraft / types-kv](43-types-kv.md) · `dependencies` · `../types-kv`

### Manifests that reference this package

- [openraft / openraft-jepsen-app](44-openraft-jepsen-app.md) · `dependencies` · `../../examples/sm-rocks`
- [openraft / raft-kv-rocksdb](39-raft-kv-rocksdb.md) · `dependencies` · `../sm-rocks`

## Source coverage

This directory contains 16 tracked paths outside nested package directories. The index found declarations in 13. The following files have the most matches. Counts include fields and test helpers.

- `examples/sm-rocks/src/state_machine.rs` · 31 matches
- `examples/sm-rocks/src/state_machine/state_machine_test.rs` · 28 matches
- `examples/sm-rocks/src/state_machine/recovery_test.rs` · 21 matches
- `examples/sm-rocks/src/state_machine/fault.rs` · 20 matches

## Read the implementation

Source `openraft/examples/sm-rocks/Cargo.toml:1`

```toml
[package]
name = "sm-rocks"
description = "An example RocksDB-backed state machine for `openraft`."
readme = "README.md"
```

Source `openraft/examples/sm-rocks/Cargo.toml:13`

```toml
license = "MIT OR Apache-2.0"
repository = "https://github.com/databendlabs/openraft"

# See more keys and their definitions at https://doc.rust-lang.org/cargo/reference/manifest.html
```

Source `openraft/examples/sm-rocks/Cargo.toml:26`

```toml
tempfile   = { version = "3.4.0" }
tracing    = { version = "0.1.40" }

[dev-dependencies]
```

## Verification

Start with `examples/sm-rocks/src/state_machine/application_test.rs`, `examples/sm-rocks/src/state_machine/recovery_test.rs`, `examples/sm-rocks/src/state_machine/recovery_test/crash_test.rs`, `examples/sm-rocks/src/state_machine/state_machine_test.rs`.

**Change impact.** Check the contract in `raft-kv-rocksdb` when changing `sm-rocks`. A package test can pass while its caller still expects the earlier interface.

## Continue

[openraft](00-overview.md) · [Local index](README.md) · [Next chapter](43-types-kv.md)
